"""Deck C3_2: calculates every number of the slides and of the chapter again.  Results: C3_part2_numbers.json

    .venv/bin/python C3/C3_part2_numbers.py                 everything (about 15 minutes, 3 processes)
    .venv/bin/python C3/C3_part2_numbers.py door bayes      only these parts
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import contextlib, io, json, math
from math import cos, sin, pi, sqrt, erfc, hypot
import numpy as np

PF = ROOT + '/C3/C3_part2_numbers.json'
J = json.load(open(PF)) if os.path.exists(PF) else {}
PARTS = {}


def part(f):
    PARTS[f.__name__] = f
    return f


gauss = lambda x, m, s: np.exp(-0.5 * ((np.asarray(x) - m) / s) ** 2) / s / sqrt(2 * pi)
pool = lambda: __import__('multiprocessing').get_context('fork').Pool(3)


# ───────────────────────── opening and C3.2
@part
def door():
    """door 90 cm, robot 50 cm: 20 cm free on each side. How often does it touch the frame?"""
    p = {s: erfc(20 / s / sqrt(2)) for s in (5, 10, 20)}
    return dict(p={str(k): v for k, v in p.items()}, one_in={str(k): 1 / v for k, v in p.items()})


@part
def bell():
    """2000 measurements of a wall at 200 cm, sigma 3 cm, about 1 % detours (same random numbers as the chart)"""
    r = np.random.default_rng(1)
    z = 200 + r.normal(size=2000) * 3
    k = r.random(2000) < 0.01
    z[k] += r.uniform(12, 30, k.sum())
    e = np.arange(185.5, 235.5, 1.0)
    return dict(
        x=[int(a + 0.5) for a in e[:-1]],
        h=np.histogram(z, e)[0].tolist(),
        in1=float((np.abs(z - 200) < 3).mean()),
        in2=float((np.abs(z - 200) < 6).mean()),
        far=int((z > 212).sum()),
        detours=int(k.sum()),
        max=float(z.max()),
        bell1=1 - erfc(1 / sqrt(2)),
        bell2=1 - erfc(2 / sqrt(2)),
        bell3=1 - erfc(3 / sqrt(2)),
        expected_far=2000 * erfc(4 / sqrt(2)) / 2,
        std=float(z.std()),
        std_without=float(z[~k].std()),
        mean=float(z.mean()),
    )


@part
def walk():
    """100 steps: random error 1 cm per step against 3 mm that are always too long"""
    r = np.random.default_rng(3)
    p = np.cumsum(r.normal(size=(60, 100)), 1)
    q = np.random.default_rng(4).normal(size=(200000, 100)).sum(1)
    n = np.arange(1, 101)
    return dict(
        rule=10.0,
        std60=float(p[:, -1].std()),
        inside60=float((np.abs(p[:, -1]) < 20).mean()),
        std_many=float(q.std()),
        constant=30.0,
        overtakes=int(n[0.3 * n > np.sqrt(n)][0]),
        quiz=(sqrt(400) * 0.5, 400 * 0.5),
    )


@part
def bayes():
    """one fifth of the places are doors, 80 % found, 10 % false alarms"""
    f = lambda prior, hit=0.8, false=0.1: hit * prior / (hit * prior + false * (1 - prior))
    a = f(0.2)
    return dict(first=a, second=f(a), third=f(f(a)), rare=f(0.01), silent=0.2 * 0.2 / (0.2 * 0.2 + 0.9 * 0.8), quiz=f(0.1, 0.9, 0.3))


N, L = 400, 10.0
XS = (np.arange(N) + 0.5) * L / N
DOORS = (2.0, 3.5, 8.0)


def corridor_look(b, door, half=0.32):
    at = np.min(np.abs(XS[:, None] - np.array(DOORS)), 1) < half
    b = b * np.where(at == door, 0.8 if door else 0.9, 0.1 if door else 0.2)  # P(ring | door) = 0.8, P(ring | wall) = 0.1
    return b / b.sum()


def corridor_move(b, d, s):
    m = int(round(d * N / L))
    sh = np.zeros(N)
    sh[m:] = b[: N - m]
    k = np.exp(-0.5 * (np.arange(-60, 61) * L / N / s) ** 2)
    b = np.convolve(sh, k / k.sum(), 'same')
    return b / b.sum()


@part
def corridor():
    """the corridor with three doors. The robot starts at 2.0 m. Belief = share within 35 cm of the true place"""
    b, pos, out = np.ones(N) / N, 2.0, []

    def note(name):
        k = np.where(np.abs(XS - pos) < 0.35)[0]
        w = len(k)
        sums = np.concatenate([[0], np.cumsum(b)])
        sums = sums[w:] - sums[:-w]  # the belief in every window of w cells
        i = np.arange(len(sums))
        rivals = np.where((i + w <= k[0]) | (i > k[-1]), sums, 0)  # windows with the same number of cells that do not touch the right one
        j = int(rivals.argmax())
        out.append(dict(name=name, pos=pos, here=float(b[k].sum()), second=float(rivals[j]), at=float((XS[j] + XS[j + w - 1]) / 2), b=(b * N / L).round(4).tolist()))

    note('start')
    b = corridor_look(b, True); note('door')
    b, pos = corridor_move(b, 1.5, 0.2), 3.5; note('move')
    b = corridor_look(b, True); note('door again')
    b, pos = corridor_move(b, 1.5, 0.2), 5.0; note('move')
    b = corridor_look(b, False); note('wall')
    return out


@part
def places():
    """the short program: ten places in a ring"""
    world = np.array([0, 0, 1, 0, 1, 0, 0, 0, 1, 0])

    def look(b, door, found=0.8):
        p = np.where(world == 1, found, 0.1)  # how likely is a ring at each place?
        b = b * (p if door else 1 - p)
        return b / b.sum()

    def move(b, n):
        b = np.roll(b, n)
        return 0.8 * b + 0.1 * np.roll(b, 1) + 0.1 * np.roll(b, -1)

    b1 = look(np.ones(10) / 10, 1)
    b2 = move(b1, 2)
    b3 = look(b2, 1)
    # never write a zero: the robot stands in front of a door (place 4); the second of six answers is wrong (silence)
    # found = 0.8: the program knows that the sensor misses one door in five. found = 1: "it never misses a door"
    zero, end = {}, {}
    for f in (0.8, 1.0):
        b, o = b3.copy(), [float(b3[4])]
        for a in (1, 0, 1, 1, 1, 1):
            b = look(b, a, f)
            o.append(float(b[4]))
        zero[str(f)], end[str(f)] = o, b.tolist()
    # the same mistake (found = 1), but now the robot drives after the wrong silence: the zeros are filled again
    wrong = look(look(b3, 1, 1.0), 0, 1.0)
    driven = {}
    for n in (2, 4):  # 4 places further, at place 8, there is a door again
        c = move(wrong, n)
        d = look(c, 1, 1.0)
        driven[str(n)] = dict(doors_before=float(c[world == 1].sum()), doors_after_ring=float(d[world == 1].sum()), b=d.tolist())
    return dict(b1=b1.tolist(), b2=b2.tolist(), b3=b3.tolist(), zero=zero, end=end, driven=driven)


@part
def memory():
    a = 200 * 200 * 72
    return dict(robot=a, drone=200 * 200 * 100 * 72**3, kalman=3 + 6, megabyte=a * 4 / 1e6)


# ───────────────────────── C3.3 with one number
@part
def two():
    """2.00 m with 10 cm, 2.12 m with 5 cm. Four measurements with 10 cm are worth one with 5 cm"""
    K = 0.10**2 / (0.10**2 + 0.05**2)
    r = np.random.default_rng(0)
    a, b = 2.1 + r.normal(size=400000) * 0.10, 2.1 + r.normal(size=400000) * 0.05
    f, m = a + K * (b - a), (a + b) / 2
    s = lambda x: float((x - 2.1).std())
    x = np.arange(1.6, 2.505, 0.01)
    return dict(
        K=K, x=2.0 + K * 0.12, s=sqrt(1 - K) * 0.10, five=0.10 / sqrt(5), four=0.10 / sqrt(4),
        sim_weighted=s(f), sim_average=s(m), fusion_worse_than_laser=float((abs(f - 2.1) > abs(b - 2.1)).mean()),
        chart=dict(x=x.round(2).tolist(), a=gauss(x, 2.0, 0.10).round(3).tolist(), b=gauss(x, 2.12, 0.05).round(3).tolist(), c=gauss(x, 2.0 + K * 0.12, sqrt(1 - K) * 0.10).round(3).tolist()),
        quiz=(5 + 0.9 * 0.4, sqrt(0.1) * 30),
    )


@part
def gain():
    return [(a, b, a * a / (a * a + b * b)) for a, b in ((10, 50), (20, 20), (50, 10))]


@part
def rounds():
    """a cart: driving adds 25 cm, the sensor has 35 cm. Width after each step; from round 9 to 12 the sensor is silent"""
    s, line, gains = 0.12, [], []
    for k in range(1, 17):
        s = sqrt(s * s + 0.25**2)
        line.append((k - 0.5, 100 * s, 'drive'))
        if not 9 <= k <= 12:
            K = s * s / (s * s + 0.35**2)
            s = sqrt(1 - K) * s
            gains.append((k, K))
        line.append((k, 100 * s, 'look'))
    P = (0.25**2 + sqrt(0.25**4 + 4 * 0.25**2 * 0.35**2)) / 2  # steady state before looking
    return dict(line=line, gains=gains, steady=(100 * sqrt(P), P / (P + 0.35**2), 100 * sqrt(P * 0.35**2 / (P + 0.35**2))))


@part
def eightlines():
    """the program on the slide"""
    x, P, o = 0.0, 1.0, []
    for step, z in [(1, 1.2), (1, 1.9), (1, 3.1)]:
        x, P = x + step, P + 0.2**2
        K = P / (P + 0.3**2)
        x = x + K * (z - x)
        P = (1 - K) * P
        o.append((x, sqrt(P), K))
    return o


def kf_v(z, dt, q, r):
    """place and speed from the place only. q: how fast the speed may change (m/s²), r: noise of the sensor (m)"""
    x, P = np.zeros(2), np.diag([1.0, 1.0])
    F, Q = np.array([[1, dt], [0, 1]]), q * q * np.array([[dt**4 / 4, dt**3 / 2], [dt**3 / 2, dt**2]])
    o = []
    for y in z:
        x, P = F @ x, F @ P @ F.T + Q
        S = P[0, 0] + r * r
        K = P[:, 0] / S
        nis = (y - x[0]) ** 2 / S
        x = x + K * (y - x[0])
        P = P - np.outer(K, P[0])
        o.append((x[0], x[1], sqrt(P[0, 0]), sqrt(P[1, 1]), nis))
    return np.array(o)


def cart(seed=2, T=10, dt=0.1, sig=0.05):
    t = np.arange(0, T + dt / 2, dt)
    v = np.interp(t, [0, 1, 2.5, 5, 6, 7.5, 8.5, 10], [0, 0, 1, 1, 0.3, 0.3, 0.9, 0.9])
    x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * dt)])
    return t, x, v, x + np.random.default_rng(seed).normal(size=len(t)) * sig


@part
def speed():
    """speed and place of the cart: one drive for the picture, 500 drives for the numbers"""
    rm = lambda a: float(np.sqrt(np.mean(a[10:] ** 2)))
    R = dict(diff=[], kf=[], raw=[], average=[], place=[])
    for s in range(500):
        t, x, v, z = cart(s)
        o = kf_v(z, 0.1, 1.0, 0.05)
        m = np.array([z[max(0, i - 9) : i + 1].mean() for i in range(len(z))])
        for k, e in (('diff', np.concatenate([[0], np.diff(z) / 0.1]) - v), ('kf', o[:, 1] - v), ('raw', z - x), ('average', m - x), ('place', o[:, 0] - x)):
            R[k].append(rm(e))
        if s == 2:
            one = dict(t=t.round(2).tolist(), v=v.round(3).tolist(), d=np.concatenate([[0], np.diff(z) / 0.1]).round(3).tolist(), kv=o[:, 1].round(3).tolist(), x=x.round(3).tolist(), m=m.round(3).tolist(), kx=o[:, 0].round(3).tolist())
    qs = [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100]
    tune = []
    for q in qs:
        E = []
        for s in range(200):
            t, x, v, z = cart(s)
            o = kf_v(z, 0.1, q, 0.05)
            E.append((rm(o[:, 0] - x), rm(o[:, 1] - v), np.mean(np.abs(o[10:, 0] - x[10:]) < 1.96 * o[10:, 2])))
        tune.append((q, *np.mean(E, 0).tolist()))
    three = {str(q): kf_v(cart(2)[3], 0.1, q, 0.05)[:, 1].round(3).tolist() for q in (0.05, 1.0, 30)}
    both = kf_v(cart(2)[3], 0.1, 10.0, 0.5)[-1, 0] - kf_v(cart(2)[3], 0.1, 1.0, 0.05)[-1, 0]
    return dict(mean={k: float(np.mean(a)) for k, a in R.items()}, sd={k: float(np.std(a)) for k, a in R.items()}, one=one, tune=tune, three=three, ten_times_both=float(both))


# ───────────────────────── C3.3 with several numbers
@part
def together():
    """500 robots with an unknown direction (sigma 4 degrees) drive 4 m. One look at the place also corrects the direction"""
    r = np.random.default_rng(4)
    n = 200000
    th = r.normal(size=n) * math.radians(4)
    y = r.normal(size=n) * 0.03 + 4 * np.sin(th)
    C = np.cov(np.vstack([y, th]))
    K = C[1, 0] / (C[0, 0] + 0.10**2)
    return dict(
        rho=float(C[0, 1] / sqrt(C[0, 0] * C[1, 1])), before=math.degrees(sqrt(C[1, 1])), after=math.degrees(sqrt(C[1, 1] - K * C[0, 1])),
        side=float(sqrt(C[0, 0])), per10=math.degrees(K * 0.10),
    )


@part
def banana():
    """the straight line of the extended filter against the real cloud, and the unscented filter"""
    r = np.random.default_rng(1)
    n = 400000
    out = {}
    for sg in (5, 10, 15, 20, 30):
        a = math.radians(sg)
        th, d = r.normal(size=n) * a, 4 + r.normal(size=n) * 0.10
        px, py = d * np.cos(th), d * np.sin(th)
        C = np.cov(np.vstack([px, py]))
        e = lambda m, S: float((np.einsum('ij,ij->j', np.vstack([px, py]) - np.array(m)[:, None], np.linalg.solve(S, np.vstack([px, py]) - np.array(m)[:, None])) < 5.991).mean())
        ekf = np.diag([0.10**2, (4 * a) ** 2])
        # unscented: 2n+1 points of (distance, angle), n = 2, kappa = 1 (weights 1/3 and 1/6)
        c = sqrt(3)
        pts = [(4, 0), (4 + c * 0.10, 0), (4 - c * 0.10, 0), (4, c * a), (4, -c * a)]
        w = np.array([1 / 3] + [1 / 6] * 4)
        Y = np.array([(p * cos(q), p * sin(q)) for p, q in pts])
        m = w @ Y
        S = (w[:, None] * (Y - m)).T @ (Y - m)
        out[str(sg)] = dict(
            mean=(float(px.mean()), float(py.mean())), sd=(float(sqrt(C[0, 0])), float(sqrt(C[1, 1]))),
            ekf=dict(mean=(4.0, 0.0), sd=(0.10, 4 * a), inside=e((4, 0), ekf)),
            ukf=dict(mean=m.tolist(), sd=(float(sqrt(S[0, 0])), float(sqrt(S[1, 1]))), inside=e(m, S), points=Y.tolist()),
        )
    return out


def gyro_run(seed, dt=0.02, T=60, always=False):
    t = np.arange(0, T, dt)
    r = np.random.default_rng(seed)
    w = np.full(len(t), pi / 2 / 1.6 if always else 0.0)  # always: the robot turns all the time as fast as in the six turns
    for a, d, s in [] if always else [(8, 1.6, 1), (16, 1.6, 1), (24, 1.6, -1), (33, 1.6, 1), (41, 1.6, 1), (50, 1.6, 1)]:
        k = (t >= a) & (t < a + d)
        w[k] += s * (pi / 2 / d)
    turning = np.abs(w) > 0.1
    gy = w + math.radians(0.5) + r.normal(size=len(t)) * math.radians(0.3)
    wh = w * np.where(turning, 1.08, 1) + r.normal(size=len(t)) * math.radians(1.0) * np.where(turning, 3, 1)
    th = np.cumsum(w) * dt
    x, P, o, bs, sg = np.zeros(2), np.diag([1e-6, math.radians(1) ** 2]), [], [], []
    H = np.array([0, -1.0])
    for i in range(len(t)):
        F = np.array([[1, -dt], [0, 1]])
        x = np.array([x[0] + (gy[i] - x[1]) * dt, x[1]])
        P = F @ P @ F.T + np.diag([(math.radians(0.3) * dt) ** 2, math.radians(0.002) ** 2 * dt])
        R = math.radians(1.0) ** 2 if abs(wh[i]) < 0.12 else math.radians(60) ** 2  # the wheels are only trusted while driving straight
        S = H @ P @ H + R + math.radians(0.3) ** 2
        K = P @ H / S
        x = x + K * (wh[i] - (gy[i] - x[1]))
        P = P - np.outer(K, H @ P)
        o.append(x[0])
        bs.append(x[1])
        sg.append(sqrt(P[1, 1]))
    d = np.degrees
    return t, d(np.cumsum(gy) * dt - th), d(np.cumsum(wh) * dt - th), d(np.array(o) - th), d(np.array(bs)), d(np.array(sg))


@part
def gyro():
    """one minute, six turns of 90 degrees; 100 runs"""
    R = [gyro_run(s) for s in range(100)]
    end = lambda k: np.array([abs(q[k][-1]) for q in R])
    t, g, w, f, *_ = R[6]
    k = np.arange(0, len(t), 25)
    return dict(
        gyro=(float(end(1).mean()), float(end(1).std())), wheels=(float(end(2).mean()), float(end(2).std())),
        both=(float(end(3).mean()), float(end(3).max())), both_worst=float(max(np.abs(q[3]).max() for q in R)), both_worst_median=float(np.median([np.abs(q[3]).max() for q in R])),
        bias10=float(np.mean([q[4][500] for q in R])), bias_end=float(np.mean([q[4][-1] for q in R])),
        one=dict(t=t[k].round(1).tolist(), g=g[k].round(2).tolist(), w=w[k].round(2).tolist(), f=f[k].round(2).tolist()),
    )


@part
def turning():
    """the same filter, but the robot turns for the whole minute and never drives straight; 100 runs"""
    E = np.array([[q[k][-1] for k in (4, 5, 3, 1, 2)] for q in (gyro_run(s, always=True) for s in range(100))])
    m = E.mean(0).tolist()
    return dict(true_bias=0.5, bias=m[0], sigma_start=1.0, sigma=m[1], error=m[2], gyro=m[3], wheels=m[4])


SETTINGS = {
    '1': {},
    '2': dict(USE_BEACONS=True),
    '3a': dict(USE_BEACONS=True, RANGE_NOISE=0.01),
    '3b': dict(USE_BEACONS=True, RANGE_NOISE=1.0),
    '4': dict(USE_BEACONS=True, WHEEL_NOISE=0.001),
    '5': dict(USE_BEACONS=True, LISTEN_TO=[0]),
    '6': dict(USE_BEACONS=True, REFLECTIONS=True),
    '7': dict(USE_BEACONS=True, REFLECTIONS=True, GATE=3),
}


def one_exercise(job):
    from C3_part2_exercise_without_webots import run

    name, seed, wheel = job
    with contextlib.redirect_stdout(io.StringIO()):
        tr = run(rr=wheel, seed=seed, **SETTINGS[name])[20:]
    e, ins, area = [], 0, []
    for tx, ty, x, y, big, small, tn in tr:
        dx, dy = tx - x, ty - y
        al, ac = dx * cos(tn) + dy * sin(tn), -dx * sin(tn) + dy * cos(tn)
        ins += (al / big) ** 2 + (ac / small) ** 2 <= 1
        e.append(hypot(dx, dy))
    return name, float(np.mean(e)), float(np.max(e)), ins / len(tr)


@part
def many_laps():
    """the program of the exercise, without Webots, with 200 different noise sequences. The right wheel is 0.5 % larger, as in Webots"""
    out = {}
    with pool() as p:
        R = p.map(one_exercise, [(k, s, 0.0402) for k in SETTINGS for s in range(1000, 1200)], chunksize=10)
    for k in SETTINGS:
        a = np.array([q[1:] for q in R if q[0] == k])
        out[k] = dict(
            mean=float(a[:, 0].mean()), low=float(np.percentile(a[:, 0], 5)), high=float(np.percentile(a[:, 0], 95)), worst=float(a[:, 1].max()), worst_median=float(np.median(a[:, 1])),
            inside=float(a[:, 2].mean()), inside_low=float(np.percentile(a[:, 2], 5)), inside_high=float(np.percentile(a[:, 2], 95)), all=(100 * a[:, 0]).round(2).tolist(), ins=(100 * a[:, 2]).round(1).tolist(),
        )
        print('   ', k, {q: round(v, 3) for q, v in out[k].items() if not isinstance(v, list)})
    return out


def one_wrong_start(job):
    from C3_part2_exercise_without_webots import run

    gate, seed = job
    with contextlib.redirect_stdout(io.StringIO()):
        tr = run(seed=seed, beside=1.0, USE_BEACONS=True, GATE=gate)
    return gate, [hypot(q[0] - q[2], q[1] - q[3]) for q in tr]


@part
def wrong_start():
    """the filter of the exercise starts one metre beside the robot and reports +- 1 cm. 100 noise sequences, with and without the gate"""
    out = {}
    with pool() as p:
        R = p.map(one_wrong_start, [(g, s) for g in (0, 3) for s in range(1000, 1100)], chunksize=10)
    for g in (0, 3):
        E = np.array([e for k, e in R if k == g])
        t = np.arange(1, E.shape[1] + 1) * 0.096
        late = E[:, t > 50].mean(1)
        first = [float(t[np.argmax(e < 0.1)]) if (e < 0.1).any() else None for e in E]
        out[str(g)] = dict(at={str(k): float(np.median(E[:, np.searchsorted(t, k)])) for k in (5, 10, 20, 30, 59)}, late_median=float(np.median(late)), late_low=float(late.min()), late_high=float(late.max()), found=int((late < 0.1).sum()), first=float(np.median([f if f else 99 for f in first])))
        print('   ', g, out[str(g)])
    return out


def main():
    want = sys.argv[1:] or list(PARTS)
    for k in want:
        v = PARTS[k]()
        J[k] = v
        s = json.dumps(v)
        print(f'## {k}: {PARTS[k].__doc__ or ""}\n   ', s if len(s) < 1500 else s[:700] + ' ...')
        json.dump(J, open(PF, 'w'))


if __name__ == '__main__':
    from C3_part2_numbers_2 import PARTS as MORE

    PARTS.update(MORE)
    main()
