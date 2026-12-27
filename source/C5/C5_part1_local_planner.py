"""A small local planner for C5, part 1, with all its scenes. The pictures and the numbers use the same functions.
Every 0.1 s it tries 6 forward speeds x 17 turning speeds = 102 movements, calculates each one for 2 s, throws away those that come
closer than 3 cm to an obstacle, gives points to the others and drives the first 0.1 s of the best one.
    python C5/C5_part1_local_planner.py       prints the numbers and keeps them in C5_part1_numbers_all.json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math
import numpy as np
from numba import njit
from C5_shared_planning_library import astar

R = 0.20  # radius of the robot, m
TH, NT = 2.0, 20  # calculates 2 s ahead in 20 steps
MARGIN = 0.03  # a movement that comes closer than this is thrown away
VS = np.array([0, 0.12, 0.24, 0.36, 0.48, 0.6])
WS = np.linspace(-1.5, 1.5, 17)
SPEED_UP, SLOW_DOWN, TURN_UP = 0.6, 1.0, 3.0  # m/s², m/s², rad/s²
AHEAD = 26  # the point on the global path that the movement should reach: 26 points ahead. The points are 5 to 10 cm apart, so this is 1.3 to 1.8 m


@njit(cache=True)
def sd(W, dim, x, y):
    """distance from a point to the nearest obstacle or to the border"""
    d = min(x, y, dim[0] - x, dim[1] - y)
    for k in range(W.shape[0]):
        if W[k, 0] == 0:
            q = math.hypot(max(W[k, 1] - x, 0, x - W[k, 1] - W[k, 3]), max(W[k, 2] - y, 0, y - W[k, 2] - W[k, 4]))
        else:
            q = math.hypot(x - W[k, 1], y - W[k, 2]) - W[k, 3]
        d = min(d, q)
    return d


@njit(cache=True)
def step(s, v, w, dt):
    s = s.copy()
    s[3] += min(max(v - s[3], -SLOW_DOWN * dt), SPEED_UP * dt)
    s[4] += min(max(w - s[4], -TURN_UP * dt), TURN_UP * dt)
    s[2] += s[4] * dt
    s[0] += s[3] * math.cos(s[2]) * dt
    s[1] += s[3] * math.sin(s[2]) * dt
    return s


@njit(cache=True)
def dwa(W, dim, P, s, M, pred, wt, VS, WS):
    """P: path points, M: moving things x, y, vx, vy, r. Returns the movements and their points: progress, distance, speed, sum.
    Progress: how much nearer the movement comes to the point ahead, in metres (distance now minus distance after 2 s)"""
    n = len(VS) * len(WS)
    T = np.zeros((n, NT + 1, 2))
    Q = np.zeros((n, 4))
    bi, bd = 0, 1e9
    for i in range(len(P)):
        d = math.hypot(P[i, 0] - s[0], P[i, 1] - s[1])
        if d < bd:
            bd, bi = d, i
    gi = min(len(P) - 1, bi + AHEAD)
    now = math.hypot(P[gi, 0] - s[0], P[gi, 1] - s[1])
    k = -1
    for v in VS:
        for w in WS:
            k += 1
            q = s.copy()
            T[k, 0] = q[:2]
            cl = 1e9
            for t in range(NT):
                q = step(q, v, w, TH / NT)
                T[k, t + 1] = q[:2]
                c = sd(W, dim, q[0], q[1])
                for m in range(M.shape[0]):
                    e = (t + 1) * TH / NT * pred
                    c = min(c, math.hypot(M[m, 0] + M[m, 2] * e - q[0], M[m, 1] + M[m, 3] * e - q[1]) - M[m, 4])
                cl = min(cl, c)
            cl -= R
            Q[k, 0] = now - math.hypot(P[gi, 0] - q[0], P[gi, 1] - q[1])
            Q[k, 1] = min(cl, 0.5)
            Q[k, 2] = v
            Q[k, 3] = -1e9 if cl < MARGIN else wt[0] * Q[k, 0] + wt[1] * Q[k, 1] + wt[2] * Q[k, 2]
    return T, Q


def dense(P, d=0.05):
    o = []
    for a, b in zip(P, P[1:]):
        n = max(1, int(math.dist(a, b) / d))
        o += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    return np.array(o + [P[-1]], float)


def plan(W, dim, a, b, r=0.34, q=0.1, cf=2.0):
    """global planner: A* on cells of 10 cm, walls grown by r, cells near walls cost more, then smoothed"""
    nx, ny = int(round(dim[0] / q)), int(round(dim[1] / q))
    f = np.array([[sd(W, dim, (x + 0.5) * q, (y + 0.5) * q) > r for x in range(nx)] for y in range(ny)])
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    c = lambda p: (int(p[0] / q), int(p[1] / q))
    d = np.array([[max(0, 0.9 - sd(W, dim, (x + 0.5) * q, (y + 0.5) * q)) for x in range(nx)] for y in range(ny)])
    p, _, _ = astar(f, c(a), c(b), 'octile', cost=1 + cf * d)
    if p is None:
        return None
    p = np.array([((x + 0.5) * q, (y + 0.5) * q) for x, y in p])
    k = np.ones(9) / 9
    if len(p) > 12:
        z = np.vstack([np.repeat(p[:1], 4, 0), p, np.repeat(p[-1:], 4, 0)])
        p = np.stack([np.convolve(z[:, i], k, 'valid') for i in (0, 1)], 1)
    return dense([tuple(a)] + [tuple(v) for v in p[1:-1]] + [tuple(b)])


def sim(W, dim, P, s, movers=(), pred=0, wt=(1, 0.8, 0.3), tmax=40, dt=0.1, hook=None, keep=True):
    """movers: functions t -> (x, y, vx, vy, r). Returns the log, the smallest gap (looked at every 0.01 s) and the time"""
    s = np.array(s, float)
    L, t, near = [], 0.0, 9.0
    while t < tmax - 1e-9:
        M = np.array([m(t) for m in movers], float).reshape(-1, 5)
        T, Q = dwa(W, dim, P, s, M, float(pred), np.array(wt, float), VS, WS)
        b = int(Q[:, 3].argmax())
        ok = Q[b, 3] > -1e8
        v, w = (VS[b // len(WS)], WS[b % len(WS)]) if ok else (0, 0)
        L.append((t, s.copy(), T, Q, b if ok else -1, M, P) if keep else (t, s.copy()))
        if math.dist(s[:2], P[-1]) < 0.18:
            break
        for i in range(10):
            s = step(s, v, w, dt / 10)
            u = t + (i + 1) * dt / 10
            near = min(near, sd(W, dim, s[0], s[1]) - R, *[math.hypot(m(u)[0] - s[0], m(u)[1] - s[1]) - m(u)[4] - R for m in movers])
        t += dt
        if hook:
            n = hook(t, s, L)
            if n is not None:
                P = n
    return L, near, t


# ───────────── the scenes
DIM = np.array([12.4, 5.4])
A1, B1 = (0.8, 4.5), (11.6, 1.0)
START = (0.8, 4.5, -0.3, 0, 0)
W_CAT = np.array([(0, 3.2, 0, 0.3, 2.2), (0, 3.2, 3.9, 0.3, 1.5), (1, 6.0, 1.5, 0.6, 0), (0, 6.9, 3.3, 1.5, 0.7), (1, 9.6, 1.9, 0.5, 0), (0, 10.2, 3.9, 0.7, 0.7)], float)


def cat(t):
    """the cat runs into the way, sits down, walks on"""
    u, v = max(0, min(1, (t - 8.6) / 3.2)), max(0, min(1, (t - 17.5) / 2.0))
    return (8.55, 5.0 - 3.72 * u + 2.2 * v, 0.0, -3.72 / 3.2 if 0 < u < 1 else 2.2 / 2.0 if 0 < v < 1 else 0.0, 0.17)


W_WEIGHTS = np.array([(0, 4.2, 0, 0.3, 2.35), (0, 4.2, 3.05, 0.3, 2.35), (1, 2.1, 3.25, 0.45, 0), (1, 7.3, 2.0, 0.75, 0), (0, 9.4, 2.9, 0.3, 2.5)], float)

W_ROOM = np.array([(0, 2.6, 0, 0.3, 1.9), (0, 2.6, 3.6, 0.3, 1.8), (0, 9.3, 0, 0.3, 1.6), (0, 9.3, 3.6, 0.3, 1.8)], float)
W_SHELVES = np.array([(0, 6.2, 1.5, 0.3, 2.4), (0, 4.2, 1.35, 2.0, 0.28), (0, 4.2, 3.75, 2.0, 0.28)], float)

D_HALL = np.array([6.0, 5.6])
W_HALL = np.array([(0, 0, 0, 0.2, 5.6), (0, 5.8, 0, 0.2, 5.6)], float)


def person(delay=1.0, speed=0.7, sigma=0.0):
    return lambda t: (0.75 + speed * max(0, t - delay), 2.6, speed if t > delay else 0, 0, 0.26)


def run_cat(**k):
    return sim(W_CAT, DIM, plan(W_CAT, DIM, A1, B1), START, [cat], 0, **k)


def run_weights(wd, tmax=600, **k):
    return sim(W_WEIGHTS, DIM, plan(W_WEIGHTS, DIM, A1, B1, 0.24, cf=0.0), START, [], 0, (1, wd, 0.3), tmax, **k)


def run_stuck(new_plan=True, tmax=60, **k):
    """the shelves are not in the map. If the robot has moved less than 12 cm in the last 5 s, the global planner is asked again, with the new map.
    st: t = first moment with less than 12 cm in 3 s (for the text in the picture), n = moment of the new plan"""
    W2, a, b, st = np.vstack([W_ROOM, W_SHELVES]), (0.8, 2.7), (11.5, 2.7), {}

    def hook(t, s, L):
        if 'n' in st:
            return None
        if t > 4 and math.dist(s[:2], L[max(0, len(L) - 30)][1][:2]) < 0.12:
            st.setdefault('t', t)
        if new_plan and t > 6 and math.dist(s[:2], L[len(L) - 50][1][:2]) < 0.12:
            st['n'] = t
            return plan(W2, DIM, tuple(s[:2]), b)

    return (*sim(W2, DIM, plan(W_ROOM, DIM, a, b), (*a, 0, 0, 0), [], 0, tmax=tmax, hook=hook, **k), st)


def run_person(pred, delay=1.0, speed=0.7, **k):
    return sim(W_HALL, D_HALL, dense([(3.0, 5.1), (3.0, 0.6)]), (3.0, 5.1, -math.pi / 2, 0, 0), [person(delay, speed)], pred, (1, 2.0, 0.3), 25, **k)


def stopper(at, speed=0.7, delay=1.0):
    """a person who stops at x = at"""
    return lambda t: (min(0.75 + speed * max(0, t - delay), at), 2.6, speed if t > delay and 0.75 + speed * (t - delay) < at else 0, 0, 0.26)


# ───────────── what the program of C5.G9 does not test: "drive 0.1 s, then brake"
def curve(s, v, w, T, dt=0.01):
    """the places of the robot, one after each dt"""
    s, o = np.array(s, float), []
    for _ in range(int(round(T / dt))):
        s = step(s, v, w, dt)
        o.append(s)
    return np.array(o)


def drive_then_brake(s, v, w):
    """drives the movement for 0.1 s, then orders (0, 0) until it stands"""
    a = curve(s, v, w, 0.1)
    return np.vstack([a, curve(a[-1], 0, 0, max(v, s[3]) / SLOW_DOWN + 0.6)])


def beside(P, x, y, r):
    """smallest gap between the edge of the robot on the way P and a round post"""
    return float(np.hypot(P[:, 0] - x, P[:, 1] - y).min()) - r - R


def brake_numbers():
    # 1. a robot of 1.2 m/s in a curve passes a thin post, but it touches the post if it brakes
    s = (0, 0, 0, 1.2, 1.5)
    post = (0.93, 0.21, 0.05)
    out = dict(post=post, gap_cm=round(100 * beside(curve(s, 1.2, 1.5, 2.0), *post), 1), gap_when_braking_cm=round(100 * beside(drive_then_brake(s, 1.2, 1.5), *post), 1))
    # 2. how far does the braking robot leave the tested curve? all commands, starting speeds in 13 x 13 steps. 3. steps of 0.1 s against 0.01 s
    for name, f in (('0.6', 1), ('1.2', 2)):
        far, end, half = 0, 0, 0
        for u in np.linspace(0, 0.6 * f, 13):
            for o in np.linspace(-1.5, 1.5, 13):
                for v in VS * f:
                    for w in WS:
                        q = (0, 0, 0, u, o)
                        A, B = curve(q, v, w, 2.0), drive_then_brake(q, v, w)
                        far = max(far, float(np.sqrt(((B[::4, None, :2] - A[None, :, :2]) ** 2).sum(2)).min(1).max()))
                        C = curve(q, v, w, 2.0, 0.1)
                        d = np.hypot(*(C[:, :2] - A[9::10, :2]).T)
                        end, half = max(end, d[-1]), max(half, d[:5].max())
        out[name + ' m/s'] = dict(braking_leaves_curve_by_cm=round(100 * far, 1), steps_differ_after_2_s_cm=round(100 * end, 1), steps_differ_up_to_half_a_second_cm=round(100 * half, 1))
    return out


if __name__ == '__main__':
    pc = lambda g: [round(float(x), 1) for x in np.percentile(g, (0, 10, 50, 90, 100))]
    L, near, t = run_cat()
    i = next(i for i, l in enumerate(L) if l[0] >= 14.6)
    out = dict(cat=dict(gap_cm=round(100 * near, 1), time=round(t, 1), hits_at_most=max(int((l[3][:, 3] < -1e8).sum()) for l in L)))
    w = {}
    for wd in (0, 0.2, 0.8, 1.6, 2.4, 2.8, 3, 4, 6):
        L, near, t = run_weights(wd, keep=False)
        d = min(math.dist(l[1][:2], (7.3, 2.0)) for l in L) - 0.75 - R
        w[wd] = dict(gap_table_cm=round(100 * d, 1), gap_cm=round(100 * near, 1), time=round(t, 1), arrives=t < 599)
    out['weights'] = w
    L, near, t, st = run_stuck()
    L2, _, t2, _ = run_stuck(False, 600, keep=False)
    # the pocket from second 14 to 120: how often is the forward speed zero, and for how long?
    zero = ''.join('0' if abs(l[1][3]) < 1e-6 else '1' for l in L2 if 14 < l[0] < 120)
    out['stuck'] = dict(gap_cm=round(100 * near, 1), time=round(t, 1), noticed=round(st['t'], 1), new_plan=round(st['n'], 1), after_10_min_without_new_plan=[round(float(x), 2) for x in L2[-1][1][:2]],
                        forward_speed_zero=dict(percent=round(100 * zero.count('0') / len(zero)), longest_s=max(len(q) for q in zero.split('1')) / 10))
    pr = {}
    for p in (0, 1):
        L, near, t = run_person(p)
        g = [100 * run_person(p, d, v, keep=False)[1] for d in np.arange(0, 3.01, 0.1) for v in (0.5, 0.7, 0.9, 1.1)]
        h = [100 * sim(W_HALL, D_HALL, dense([(3.0, 5.1), (3.0, 0.6)]), (3.0, 5.1, -math.pi / 2, 0, 0), [stopper(at, 0.7, d)], p, (1, 2.0, 0.3), 25, keep=False)[1] for at in np.arange(2.0, 4.01, 0.25) for d in np.arange(0, 2.51, 0.5)]
        pr['prediction' if p else 'no prediction'] = dict(gap_cm=round(100 * near, 1), time=round(t, 1), walks_on=dict(runs=len(g), touches=int((np.array(g) <= 0).sum()), gap=pc(g)), stops=dict(runs=len(h), touches=int((np.array(h) <= 0).sum()), gap=pc(h)))
    out['person'] = pr
    # distance to see: way during the reaction time + way of braking
    out['brake'] = brake_numbers()
    out['stopping'] = {f'{v} m/s, {a} m/s2': round(0.2 * v + v * v / (2 * a), 2) for v in (0.5, 1.0, 2.0) for a in (0.5, 1.0)}
    F = ROOT + '/C5/C5_part1_numbers_all.json'
    j = json.load(open(F)) if os.path.exists(F) else {}
    j['local_planner'] = out
    json.dump(j, open(F, 'w'), indent=1)
    print(json.dumps(out, indent=1))
