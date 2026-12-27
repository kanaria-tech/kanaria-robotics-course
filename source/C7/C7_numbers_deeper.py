"""Calculated numbers of the Go deeper part of lecture C7.   .venv/bin/python C7/C7_numbers_deeper.py [part ...]
Writes C7/C7_numbers_deeper.json."""
import json
import random
import sys
from math import cosh, degrees, exp, hypot, sqrt
from pathlib import Path
from statistics import mean
from time import perf_counter

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from C7_numbers import DT, FIXED, G, ROBOT, SIZE, WAY, Plan, bowl, cafe, down_the_map, drive, improve, many, planner, prices, rounds_of, summary  # noqa: E402

OUT = HERE / 'C7_numbers_deeper.json'
parts = {}


def part(f):
    parts[f.__name__] = f
    return f


def on_the_way(seconds):
    """State of the delivered robot after this time, empty café"""
    log = []
    bowl(random.Random(1), log=log, trolley='none')
    return log[round(seconds / DT)][1:6]


@part
def limit():
    """The 4 m of C7.1 (one point per second, push squared) with a limit m for the push. The best push over time: at the limit, then a straight line, then
    at the limit. t1: how long it stays at the limit at each end. The price of the limit is the slope of the points with m."""
    d = 4.0

    def push_points(m, T):
        if 6 * d / T**2 <= m:
            return 12 * d * d / T**3, 0.0
        way = lambda t: m * t * t + m * t * (T - 2 * t) + m * (T - 2 * t) ** 2 / 6
        lo, hi = 0.0, T / 2
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if way(mid) < d else (lo, mid)
        return m * m * 2 * lo + m * m * (T - 2 * lo) / 3, lo

    def best(m):
        lo, hi = 2 * sqrt(d / m) + 1e-9, 12.0
        f = lambda T: T + push_points(m, T)[0]
        for _ in range(120):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
        return dict(T=lo, points=f(lo), t1=push_points(m, lo)[1])
    out = {f'{m:g}': best(m) for m in [1.0] + [k / 50 for k in range(49, 14, -1)]}
    for m, r in out.items():
        r['price'] = (best(float(m) - 1e-3)['points'] - best(float(m) + 1e-3)['points']) / 2e-3
        r['quickest'] = 2 * sqrt(d / float(m))
    return out


class ExactWay:
    """The same map, with the exact slope of the table. The planner uses a direction of length 1 instead, because the true distance grows by 1 m per metre."""
    goal = WAY.goal

    def __call__(self, x, y, h=1e-7):
        return WAY(x, y)[0], (WAY(x + h, y)[0] - WAY(x - h, y)[0]) / 2 / h, (WAY(x, y + h)[0] - WAY(x, y - h)[0]) / 2 / h


@part
def slopes():
    """All 50 slopes: by nudging (51 runs) and by one run forwards and one backwards. The backward run is done with the exact slope of the map and with
    the direction of length 1 that the planner uses."""
    a, b = _slopes(ExactWay()), _slopes(WAY)
    robot, pl = on_the_way(3.0), prices()
    pushes = [(0.0, 0.0)] * 25
    places, ms = drive(robot, pushes), []
    for _ in range(300):
        begin = perf_counter()
        planner.backwards(places, pushes, pl, 1e-3)
        ms.append(1000 * (perf_counter() - begin))
    rounds = [0.0]                                                  # how long do 1, 2, 3 ... rounds of iterative LQR take, counted in runs forwards?
    for k in range(1, 5):
        each = []
        for _ in range(60):
            begin = perf_counter()
            improve(robot, pushes, pl, rounds=k)
            each.append(1000 * (perf_counter() - begin))
        rounds.append(min(each) / b['ms_run'])
    return b | dict(largest_difference_exact=a['largest_difference'], ms_back_of_ilqr=min(ms), ilqr_back_in_runs=min(ms) / b['ms_run'], rounds_in_runs=rounds)


@part
def only_slopes():
    """How many rounds does plain descent need (change = - step x slope, the same step in every round)? First guess: no push at all. Counted until the
    points are within a thousandth of the result of iterative LQR. None: not within 600 rounds, or the points explode."""
    pl, out = prices(), {}
    for name, robot in (('at the start', ROBOT), ('in the bend', on_the_way(3.0))):
        guess = [(0.0, 0.0)] * 25
        rounds = [r[0] for r in rounds_of(robot, guess, pl, 8)]
        points, need = lambda u: pl.total(drive(robot, u), u), {}
        for step in (0.02, 0.05, 0.1, 0.2, 0.3, 0.6, 1.0):
            u, need[f'{step:g}'] = [list(p) for p in guess], None
            for n in range(1, 601):
                slope = []
                for k in range(25):
                    for i in (0, 1):
                        b = [list(p) for p in u]
                        b[k][i] += 1e-5
                        up = points(b)
                        b[k][i] -= 2e-5
                        slope.append((up - points(b)) / 2e-5)
                for k in range(25):
                    for i in (0, 1):
                        u[k][i] -= step * slope[2 * k + i]
                now = points(u)
                if not now < 1000:
                    break
                if now < 1.001 * rounds[-1]:
                    need[f'{step:g}'] = n
                    break
        out[name] = dict(ilqr=rounds[:5], need=need)
    return out


def _slopes(way):
    robot, pl = on_the_way(3.0), prices()
    pl.way = way
    pushes = down_the_map(robot, 25, WAY)
    places = drive(robot, pushes)
    f0, h = pl.total(places, pushes), 1e-6
    nudged = []
    for k in range(25):
        for i in (0, 1):
            b = [list(p) for p in pushes]
            b[k][i] += h
            up = pl.total(drive(robot, b), b)
            b[k][i] -= 2 * h
            nudged.append((up - pl.total(drive(robot, b), b)) / 2 / h)
    t_nudge = 1e9
    for _ in range(20):                                             # the time for 51 runs: the plan itself and one nudge for each number
        begin = perf_counter()
        pl.total(drive(robot, pushes), pushes)
        for k in range(25):
            for i in (0, 1):
                b = list(pushes)
                b[k] = (b[k][0] + h, b[k][1]) if i == 0 else (b[k][0], b[k][1] + h)
                pl.total(drive(robot, b), b)
        t_nudge = min(t_nudge, perf_counter() - begin)
    # backwards: V is the slope of all later points with the state
    from math import cos, sin
    t_back = 1e9
    for _ in range(300):
        begin = perf_counter()
        x, y = places[-1][:2]
        _, dx, dy = way(x, y)
        V, back = [planner.END * dx, planner.END * dy, 0.0, 0.0, 0.0], []
        for k in range(24, -1, -1):
            (gx, gy, *_), (gv, gw, *_), (gp, gt, *_) = pl.slopes(places[k + 1], pushes[k], k + 1)
            V = [V[0] + DT * gx, V[1] + DT * gy, V[2], V[3] + DT * gv, V[4] + DT * gw]
            _, _, heading, speed, turning = places[k]
            push, turn = pushes[k]
            m, a = speed + push * DT / 2, heading + turning * DT / 2
            c, s, hh = cos(a) * DT, sin(a) * DT, DT / 2
            back[:0] = [DT * gp + V[0] * c * hh + V[1] * s * hh + V[3] * DT, DT * gt + V[2] * DT * hh + V[4] * DT]
            V = [V[0], V[1], -m * s * V[0] + m * c * V[1] + V[2], c * V[0] + s * V[1] + V[3], -m * s * hh * V[0] + m * c * hh * V[1] + DT * V[2] + V[4]]
        t_back = min(t_back, perf_counter() - begin)
    t_run = 1e9
    for _ in range(300):
        begin = perf_counter()
        pl.total(drive(robot, pushes), pushes)
        t_run = min(t_run, perf_counter() - begin)
    return dict(largest_slope=max(map(abs, nudged)), largest_difference=max(abs(a - b) for a, b in zip(nudged, back)), ms_run=1000 * t_run, ms_nudge=1000 * t_nudge, ms_back=1000 * t_back,
                back_in_runs=t_back / t_run)


def cart(N, h=0.1):
    A, B = np.array([[1, h], [0, 1.0]]), np.array([[h * h / 2], [h]])
    return A, B


def riccati(A, B, Q, R, P, N):
    gains = []
    for _ in range(N):
        K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)
        P = Q + A.T @ P @ (A - B @ K)
        gains.append(K.ravel().copy())
    return P, gains


def stacked(A, B, Q, R, P, N):
    """x = Sx x0 + Su u, cost = 1/2 u'Hu + (F x0)'u"""
    n = A.shape[0]
    Sx = np.vstack([np.linalg.matrix_power(A, k + 1) for k in range(N)])
    Su = np.zeros((n * N, N))
    for k in range(N):
        for j in range(k + 1):
            Su[n * k:n * k + n, j:j + 1] = np.linalg.matrix_power(A, k - j) @ B
    QQ = np.kron(np.eye(N), Q)
    QQ[-n:, -n:] = P
    return Sx, Su, 2 * (Su.T @ QQ @ Su + np.kron(np.eye(N), R)), 2 * Su.T @ QQ @ Sx


@part
def lqr():
    """A cart on a line (place, speed), one push per 0.1 s. Points: place^2 + 0.5 x push^2, per second."""
    A, B = cart(1)
    Q, R = np.diag([1.0, 0.0]) * DT, np.array([[0.5]]) * DT
    none = np.zeros((2, 2))                                         # no price at the end of the plan
    P, gains = riccati(A, B, Q, R, none, 400)
    K = gains[-1]
    out = dict(gain=K.tolist(), gain_after={str(n): gains[n - 1].tolist() for n in (3, 5, 10, 20, 30, 40, 60)})
    out['steps until 1 percent'] = next(n for n in range(400) if all(np.abs(np.array(g) - K).max() < 0.01 * np.abs(K).max() for g in gains[n:])) + 1
    for N in (5, 25):
        for name, end in (('no end price', none), ('right end price', P)):
            Sx, Su, H, F = stacked(A, B, Q, R, end, N)
            first = -np.linalg.solve(H, F)[0]
            out[f'plan {N} steps, {name}'] = (-first).tolist()
    # braking on a slippery floor before a line at 0: 0.5 m/s2 at most, robot comes with 1.2 m/s
    def go(control, x, seconds=12.0):
        x, path = np.array(x, float), []
        for _ in range(round(seconds / DT)):
            u = float(np.clip(control(x), -0.5, 0.5))
            path.append((*x, u))
            x = A @ x + B.ravel() * u
        return np.array(path)
    start = (-1.7, 1.2)                                              # needs 1.44 m to stop
    a = go(lambda x: -K @ x, start)
    out['clipped'] = dict(past=float(a[:, 0].max()), path=a[:, 0].tolist(), push=a[:, 2].tolist())
    N, warm, its, line = 40, None, [], True
    Sx, Su, H, F = stacked(A, B, Q, R, P, N)
    place = Su[0::2]

    def plan(x):
        nonlocal warm
        C = np.vstack([np.eye(N), place]) if line else np.eye(N)
        lo = np.concatenate([-0.5 * np.ones(N), -1e9 * np.ones(N)])[:len(C)]
        hi = np.concatenate([0.5 * np.ones(N), -Sx[0::2] @ x])[:len(C)]
        u, y, z, rho, n = admm(H, F @ x, C, lo, hi, warm)
        warm = (u, y, z, rho)
        its.append(n)
        return u[0]
    b = go(plan, start)
    out['planned'] = dict(past=float(b[:, 0].max()), path=b[:, 0].tolist(), push=b[:, 2].tolist(), rounds=its[:5])
    line, warm = False, None                                         # the plan knows the floor, but nobody told it that the line is a limit
    b = go(plan, start)
    out['planned, only the floor'] = dict(past=float(b[:, 0].max()), path=b[:, 0].tolist(), push=b[:, 2].tolist())
    return out


def admm(H, g, C, lo, hi, warm=None, tol=1e-4, most=20000):
    """min 1/2 u'Hu + g'u with lo <= C u <= hi. The idea of OSQP: solve one linear system, cut at the limits, correct the prices y, repeat.
    From OSQP: rows of equal size, a much larger step for equations, and a step rho that is adapted now and then."""
    size = np.linalg.norm(C, axis=1)
    C, lo, hi = C / size[:, None], lo / size, hi / size
    weight = np.where(hi - lo < 1e-9, 1000.0, 1.0)
    u, y, z, rho = warm if warm else (np.zeros(H.shape[0]), np.zeros(len(C)), np.zeros(len(C)), np.trace(H) / len(H))
    make = lambda rho: np.linalg.inv(H + 1e-9 * np.eye(len(H)) + C.T @ ((rho * weight)[:, None] * C))
    L = make(rho)
    for k in range(1, most + 1):
        r = rho * weight
        u = L @ (C.T @ (r * z - y) - g)
        Cu = C @ u
        old, z = z, np.clip(Cu + y / r, lo, hi)
        y = y + r * (Cu - z)
        primal, dual = np.abs(Cu - z).max(), np.abs(C.T @ (r * (z - old))).max()
        big = max(np.abs(H @ u).max(), np.abs(C.T @ y).max(), np.abs(g).max(), 1e-9)
        if primal < tol and dual < tol * big:
            break
        if k % 25 == 0:
            f = np.sqrt((primal / max(np.abs(Cu).max(), 1e-9)) / max(dual / big, 1e-12))
            if f > 5 or f < 0.2:
                rho *= float(np.clip(f, 0.1, 10))
                L = make(rho)
    return u, y, z, rho, k


@part
def qp():
    """The 4 m of C7.1 as a quadratic program: 50 pushes, place 4 and speed 0 at the end, push at most 0.9 m/s2, speed at most 1.15 m/s.
    'impossible': 0.8 m/s2 and 1.1 m/s need 1.1/0.8 + 4/1.1 = 5.01 s, there are only 4.9 s."""
    N, h = 49, 0.1
    A, B = cart(1)
    Sx, Su, _, _ = stacked(A, B, np.eye(2), np.eye(1), np.eye(2), N)
    place, speed = Su[0::2], Su[1::2]
    H, g = 2 * h * np.eye(N), np.zeros(N)
    C = np.vstack([np.eye(N), speed, place[-1:], speed[-1:]])
    out = {}
    warm = None
    for name, a, v, w in (('free', 9.0, 9.0, None), ('with limits', 0.9, 1.15, None), ('again from the old answer', 0.9, 1.14, 'warm'), ('again from zero', 0.9, 1.14, None), ('impossible', 0.8, 1.1, None)):
        lo = np.concatenate([-a * np.ones(N), -9 * np.ones(N), [4.0], [0.0]])
        hi = np.concatenate([a * np.ones(N), v * np.ones(N), [4.0], [0.0]])
        ms = []
        for _ in range(5):
            begin = perf_counter()
            u, y, z, rho, k = admm(H, g, C, lo, hi, warm if w else None)
            ms.append(1000 * (perf_counter() - begin))
        if name == 'with limits':
            warm = (u, y, z, rho)
        out[name] = dict(cost=float(h * u @ u), rounds=k, ms=min(ms), most_push=float(np.abs(u).max()), most_speed=float((speed @ u).max()), end=float(place[-1] @ u), push=u.tolist(), speed=(speed @ u).tolist())
    out['exact without limits'] = 12 * 16 / 4.9**3
    return out


@part
def shooting():
    """A light stick of 1 m with a weight at its top stands on its end: a small angle at rest grows like cosh(t sqrt(g/l)). One long run against short pieces."""
    w = sqrt(G / 1.0)
    out = dict(rate=w, whole=cosh(2.5 * w), one_second=cosh(w), pieces={str(n): cosh(2.5 / n * w) for n in (5, 10, 25)})
    # trapezoid collocation of the 4 m movement: N pieces, all places, speeds and pushes unknown, equality constraints only: one linear system
    d, T = 4.0, 4.9
    for N in (4, 10, 25, 50):
        h, n = T / N, N + 1
        rows, rhs = [], []
        for k in range(N):
            r = np.zeros(3 * n); r[k + 1], r[k], r[n + k], r[n + k + 1] = 1, -1, -h / 2, -h / 2; rows.append(r); rhs.append(0)
            r = np.zeros(3 * n); r[n + k + 1], r[n + k], r[2 * n + k], r[2 * n + k + 1] = 1, -1, -h / 2, -h / 2; rows.append(r); rhs.append(0)
        for i, v in ((0, 0), (n, 0), (n - 1, d), (2 * n - 1, 0)):
            r = np.zeros(3 * n); r[i] = 1; rows.append(r); rhs.append(v)
        E, W = np.array(rows), np.zeros(3 * n)
        W[2 * n:] = h
        W[2 * n] = W[-1] = h / 2
        KKT = np.block([[np.diag(2 * W), E.T], [E, np.zeros((len(E), len(E)))]])
        z = np.linalg.lstsq(KKT, np.concatenate([np.zeros(3 * n), rhs]), rcond=None)[0][:3 * n]
        out[f'collocation {N}'] = dict(unknowns=3 * n, cost=float(W @ z**2), entries=float((np.abs(E) > 0).mean()))
    out['exact'] = 12 * d * d / T**3
    return out


@part
def dice():
    """One plan at second 3 (the robot comes to the end of the counter): slopes against dice. Counted in simulated movements."""
    robot, pl, steps = on_the_way(3.0), prices(), 25
    first = [(0.0, 0.0)] * steps
    f = lambda u: pl.total(drive(robot, u), u)
    out = dict(first=f(first), slopes=[improve(robot, first, pl, rounds=k)[0] for k in range(9)])
    lim = np.array([planner.MOTOR, planner.TWIST])

    def mppi(seed, n, rounds, temperature, spread, smooth):
        """spread: of push and turn; smooth: how much of the last dice throw stays in the next step (0 to 1)"""
        r, base, res = np.random.default_rng(seed), np.zeros((steps, 2)), []
        for _ in range(rounds):
            e = r.normal(size=(n, steps, 2))
            noise = e.copy()
            for k in range(1, steps):
                noise[:, k] = smooth * noise[:, k - 1] + sqrt(1 - smooth * smooth) * e[:, k]
            u = np.clip(base + noise * spread, -lim, lim)
            c = np.array([f([tuple(q) for q in s]) for s in u])
            w = np.exp(-(c - c.min()) / temperature)
            base = (w[:, None, None] * u).sum(0) / w.sum()
            res.append(f([tuple(q) for q in base]))
        return res

    def cem(seed, n, rounds, keep):
        r, base, spread, res = np.random.default_rng(seed), np.zeros((steps, 2)), np.ones((steps, 2)) * (0.8, 2.0), []
        for _ in range(rounds):
            u = np.clip(base + r.normal(size=(n, steps, 2)) * spread, -lim, lim)
            c = np.array([f([tuple(q) for q in s]) for s in u])
            e = u[np.argsort(c)[:keep]]
            base, spread = e.mean(0), e.std(0) + 0.02
            res.append(f([tuple(q) for q in base]))
        return res
    # 18 settings were tried (spread, temperature, smooth; two starts each): this is the best one and one with four times the spread
    m = np.array([mppi(s, 500, 12, 0.1, (0.15, 0.4), 0.8) for s in range(10)])
    b = np.array([mppi(s, 500, 12, 0.1, (0.6, 1.5), 0.8) for s in range(10)])
    out['mppi wide'] = dict(mean=b.mean(0).tolist(), low=b.min(0).tolist(), high=b.max(0).tolist())
    c = np.array([cem(s, 200, 30, 20) for s in range(10)])
    out['mppi 500'] = dict(mean=m.mean(0).tolist(), low=m.min(0).tolist(), high=m.max(0).tolist())
    out['cem 200'] = dict(mean=c.mean(0).tolist(), low=c.min(0).tolist(), high=c.max(0).tolist())
    return out


@part
def belief():
    """Slippery floor (0.05): what the plan assumes, 100 bowls each, trolley crosses, a plan every 0.1 s."""
    return {f'{g:g}': summary(many(100, floor='slippery', grip=g)) for g in (0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.2, 0.6)}


@part
def one_round():
    """Only the old plan as first guess, 1, 2 or 8 rounds of improving. 100 bowls, hesitating colleague."""
    original, out = Plan.__init__, {}
    times = []
    for rounds in (1, 2, 8):
        def init(self, robot, pl, grip, seconds, old=None, rounds=rounds):
            if old is None:
                return original(self, robot, pl, grip, seconds, old)
            steps = round(seconds / DT)
            begin = perf_counter()
            self.points, self.pushes, self.places = improve(robot, (old.pushes[old.age:] + [(0.0, 0.0)] * steps)[:steps], pl, rounds=rounds)
            times.append(1000 * (perf_counter() - begin))
            self.age = 0
        Plan.__init__ = init
        times.clear()
        try:
            out[str(rounds)] = summary(many(100, trolley='hesitates')) | dict(ms=mean(times), longest=max(times))
        finally:
            Plan.__init__ = original
    return out


@part
def contact():
    """A finger moves by u. The cup stands 0.10 m away and shall move 0.05 m. Points: (place of the cup - 0.05)^2."""
    hard = lambda u: max(0.0, u - 0.10)
    soft = lambda u, s=0.02: s * np.log1p(np.exp((u - 0.10) / s))
    slope = lambda f, u: ((f(u + 1e-6) - 0.05)**2 - (f(u - 1e-6) - 0.05)**2) / 2e-6
    return {name: {f'{u:g}': slope(f, u) for u in (0.0, 0.05, 0.08, 0.12)} for name, f in (('hard', hard), ('soft', soft))}


if __name__ == '__main__':
    for name in sys.argv[1:] or parts:
        begin = perf_counter()
        r = parts[name]()
        found = json.loads(OUT.read_text()) if OUT.exists() else {}
        found[name] = r
        OUT.write_text(json.dumps(found, indent=1, default=float))
        print(f'{name} ({perf_counter() - begin:.0f} s)', json.dumps(r, default=float)[:1500], flush=True)
