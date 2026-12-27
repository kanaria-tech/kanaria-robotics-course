import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/C5')]
from canvas2d import *
import json, cv2
from numba import njit
from C5_shared_planning_library import astar, string, plen

do = do_(sys.argv[1:])
JF = ROOT + '/C5/C5_part1_numbers.json'


def jput(**k):
    j = json.load(open(JF)) if os.path.exists(JF) else {}
    j.update(k)
    open(JF, 'w').write(json.dumps(j, indent=0, default=float))


R = 0.20
TH = 2.0
NT = 20
VS = np.array([0, 0.12, 0.24, 0.36, 0.48, 0.6])
WS = np.linspace(-1.5, 1.5, 17)


@njit(cache=True)
def sd(W, dim, x, y):
    d = min(x, y, dim[0] - x, dim[1] - y)
    for k in range(W.shape[0]):
        q = (
            math.hypot(max(W[k, 1] - x, 0, x - W[k, 1] - W[k, 3]), max(W[k, 2] - y, 0, y - W[k, 2] - W[k, 4]))
            if W[k, 0] == 0
            else math.hypot(x - W[k, 1], y - W[k, 2]) - W[k, 3]
        )
        d = min(d, q)
    return d


@njit(cache=True)
def step(s, v, w, dt):
    s = s.copy()
    s[3] += min(max(v - s[3], -1.0 * dt), 0.6 * dt)
    s[4] += min(max(w - s[4], -3.0 * dt), 3.0 * dt)
    s[2] += s[4] * dt
    s[0] += s[3] * math.cos(s[2]) * dt
    s[1] += s[3] * math.sin(s[2]) * dt
    return s


@njit(cache=True)
def dwa(W, dim, P, s, M, pred, wt, VS, WS):
    """P path points every 5 cm, M movers x,y,vx,vy,r; returns traces, parts of the score, total (-1 = hits)"""
    n = len(VS) * len(WS)
    T = np.zeros((n, NT + 1, 2))
    Q = np.zeros((n, 4))
    bi = 0
    bd = 1e9
    for i in range(len(P)):
        d = math.hypot(P[i, 0] - s[0], P[i, 1] - s[1])
        if d < bd:
            bd = d
            bi = i
    gi = min(len(P) - 1, bi + 26)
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
            pd = 1e9
            for i in range(max(0, bi - 5), min(len(P), bi + 45)):
                pd = min(pd, math.hypot(P[i, 0] - q[0], P[i, 1] - q[1]))
            Q[k, 0] = 1.8 - math.hypot(P[gi, 0] - q[0], P[gi, 1] - q[1]) - 0.5 * pd
            Q[k, 1] = min(cl, 0.5)
            Q[k, 2] = v
            Q[k, 3] = -1e9 if cl < 0.03 else wt[0] * Q[k, 0] + wt[1] * Q[k, 1] + wt[2] * Q[k, 2]
    return T, Q


def dense(P, d=0.05):
    o = []
    for a, b in zip(P, P[1:]):
        n = max(1, int(math.dist(a, b) / d))
        o += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    return np.array(o + [P[-1]], float)


def plan(W, dim, a, b, r=0.34, q=0.1, cf=2.0):
    nx, ny = int(dim[0] / q), int(dim[1] / q)
    f = np.array([[sd(W, dim, (x + 0.5) * q, (y + 0.5) * q) > r for x in range(nx)] for y in range(ny)])
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    c = lambda p: (int(p[0] / q), int(p[1] / q))
    p, _, _ = astar(f, c(a), c(b))
    if p is None:
        return None
    d = np.array([[max(0, 0.9 - sd(W, dim, (x + 0.5) * q, (y + 0.5) * q)) for x in range(nx)] for y in range(ny)])
    p, _, _ = astar(f, c(a), c(b), 'octile', cost=1 + cf * d)
    p = np.array([((x + 0.5) * q, (y + 0.5) * q) for x, y in p])
    k = np.ones(9) / 9
    if len(p) > 12:
        z = np.vstack([np.repeat(p[:1], 4, 0), p, np.repeat(p[-1:], 4, 0)])
        p = np.stack([np.convolve(z[:, i], k, 'valid') for i in (0, 1)], 1)
    return dense([tuple(a)] + [tuple(v) for v in p[1:-1]] + [tuple(b)])


def sim(W, dim, P, s, movers, pred, wt, tmax=40, dt=0.1, hook=None):
    """movers: list of functions t -> (x,y,vx,vy,r)"""
    s = np.array(s, float)
    L = []
    t = 0
    near = 9
    while t < tmax:
        M = np.array([m(t) for m in movers], float).reshape(-1, 5)
        T, Q = dwa(W, dim, P, s, M, float(pred), np.array(wt, float), VS, WS)
        b = int(Q[:, 3].argmax())
        ok = Q[b, 3] > -1e8
        v, w = (VS[b // len(WS)], WS[b % len(WS)]) if ok else (0, 0)
        c = sd(W, dim, s[0], s[1])
        for m in M:
            c = min(c, math.hypot(m[0] - s[0], m[1] - s[1]) - m[4])
        near = min(near, c - R)
        L.append((t, s.copy(), T, Q, b if ok else -1, M, P))
        if math.dist(s[:2], P[-1]) < 0.18:
            break
        s = step(s, v, w, dt)
        t += dt
        if hook:
            n = hook(t, s, L)
            if n is not None:
                P = n
    return L, near, t


K = 100


def ground(W, dim, top=96, dark=False):
    w, h = int(dim[0] * K), int(dim[1] * K)
    c = Cv(w, h + top, DK if dark else WHITE)
    if not dark:
        c.c.rectangle(0, top, w, h)
        c.col((0.988, 0.992, 0.996))
        c.c.fill()
    ob = (0.26, 0.35, 0.43) if dark else (0.20, 0.26, 0.31)
    for k, x, y, a, b in W:
        if k == 0:
            c.c.rectangle(x * K, top + y * K, a * K, b * K)
            c.col(ob)
            c.c.fill()
        else:
            c.circ(x * K, top + y * K, a * K, fill=ob)
    if not dark:
        c.c.rectangle(2, top + 2, w - 4, h - 4)
        c.col(ob)
        c.c.set_line_width(5)
        c.c.stroke()
    return c.arr()


def scene(c, L, i, top=96, trail=True, fan=True, mc=ACT, x0=0, al=0.55):
    t, s, T, Q, b, M, P = L[i]
    X = lambda p: (x0 + p[0] * K, top + p[1] * K)
    c.line([X(p) for p in P[::3]], AMB, 5, 0.9, [2, 12])
    if trail and i:
        c.line([X(l[1]) for l in L[: i + 1]], SENSE, 6, 0.9)
    if fan:
        for k in range(0, len(Q)):
            if k // len(WS) == 0:
                continue
            bad = Q[k, 3] < -1e8
            c.line([X(p) for p in T[k]], ACT if bad else THINK, 2.5, 0.35 if bad else al)
        if b >= 0:
            c.line([X(p) for p in T[b]], GRN, 9)
    for m in M:
        c.circ(*X(m), m[4] * K, fill=mc)
    c.bot(*X(s), s[2], R * K * 1.12)


# FIGURE C5_part1_slide31_topic3_opener.gif
#        C5, part 1, slide 31 "The map does not know the cat" | topic C5.3 Global and local
#        only this one: python3 C5/C5_part1_animations_local_planner.py o3
if do('o3'):
    dim = np.array([9.0, 9.0])
    W = np.array(
        [
            (1, 2.7, 6.3, 0.7, 0),
            (1, 5.0, 4.2, 0.8, 0),
            (1, 2.2, 2.9, 0.55, 0),
            (1, 7.2, 6.7, 0.75, 0),
            (1, 6.9, 1.9, 0.6, 0),
            (1, 4.7, 7.6, 0.45, 0),
            (1, 4.2, 1.4, 0.4, 0),
        ],
        float,
    )
    a, b = (0.8, 8.2), (8.1, 0.9)
    P = plan(W, dim, a, b, 0.45)
    mv = [
        lambda t: (1.2 + 0.33 * t, 4.9 - 0.02 * t, 0.33, -0.02, 0.24),
        lambda t: (8.6 - 0.30 * t, 5.25 + 0.0 * t, -0.30, 0, 0.24),
        lambda t: (5.4 + 0.05 * t, 0.2 + 0.22 * t, 0.05, 0.22, 0.24),
    ]
    L, near, t = sim(W, dim, P, (0.8, 8.2, -1.0, 0, 0), mv, 1, (1, 0.8, 0.3))
    print('o3', near, t)
    BG = ground(W, dim, 0, True)
    fr = []
    for i in range(0, len(L), 3):
        c = from_arr(BG)
        t, s, T, Q, b_, M, Pp = L[i]
        X = lambda p: (p[0] * K, p[1] * K)
        c.line([X(p) for p in Pp[::3]], AMB, 6, 0.95, [2, 14])
        c.line([X(l[1]) for l in L[: i + 1]], (0.3, 0.75, 0.76), 6) if i else 0
        for k in range(len(WS), len(Q)):
            bad = Q[k, 3] < -1e8
            c.line([X(p) for p in T[k]], ACT if bad else (0.60, 0.55, 0.95), 3, 0.5)
        if b_ >= 0:
            c.line([X(p) for p in T[b_]], (0.35, 0.9, 0.6), 10)
        [c.circ(*X(m), m[4] * K, fill=ACT) for m in M]
        c.bot(*X(s), s[2], 30, body=(0.93, 0.95, 0.97))
        fr.append(c.arr())
    h = int(len(fr) * 0.45)
    fr = fr[h:] + fr[:h]
    write_gif(fr, GIF + 'C5_part1_slide31_topic3_opener.gif', 13, 80, dither='none')
DIM = np.array([12.4, 5.4])
W1 = np.array(
    [(0, 3.2, 0, 0.3, 2.2), (0, 3.2, 3.9, 0.3, 1.5), (1, 6.0, 1.5, 0.6, 0), (0, 6.9, 3.3, 1.5, 0.7), (1, 9.6, 1.9, 0.5, 0), (0, 10.2, 3.9, 0.7, 0.7)], float
)
A1, B1 = (0.8, 4.5), (11.6, 1.0)


def cat(t):
    # the cat runs into the way, sits down, walks on
    u = max(0, min(1, (t - 8.6) / 3.2))
    v = max(0, min(1, (t - 17.5) / 2.0))
    y = 5.0 - 3.72 * u + 2.2 * v
    vy = -3.72 / 3.2 if 0 < u < 1 else 2.2 / 2.0 if 0 < v < 1 else 0.0
    return (8.55, y, 0.0, vy, 0.17)


if do('dwa') or do('fan') or do('weights'):
    P = plan(W1, DIM, A1, B1)
    S = (0.8, 4.5, -0.3, 0, 0)

# FIGURE C5_part1_slide33_topic3_dwa.gif
#        C5, part 1, slide 33 "The cat sits down in the way" | topic C5.3 Global and local
#        only this one: python3 C5/C5_part1_animations_local_planner.py dwa
if do('dwa'):
    L, near, t = sim(W1, DIM, P, S, [cat], 0, (1, 0.8, 0.3))
    print('dwa', near, t, len(L))
    jput(dwa=[near, t])
    BG = ground(W1, DIM)
    fr = []
    for i in list(range(0, len(L), 2)):
        c = from_arr(BG)
        scene(c, L, i)
        t, s, T, Q, b, M, _ = L[i]
        m = M[0]
        q = (m[0] * K, 96 + m[1] * K)
        [poly(c, [(q[0] + a * 9 - 6, q[1] - 12), (q[0] + a * 9 + 6, q[1] - 12), (q[0] + a * 11, q[1] - 25)], ACT) for a in (-1, 1)]
        bad = int((Q[:, 3] < -1e8).sum())
        c.text(4, 40, f'{len(Q)} arcs, {bad} of them hit something', 38, INK, True)
        c.text(4, 82, 'dots: global path,  red: hits,  violet: possible,  green: the best arc', 30, GRY)
        c.text(1236, 40, f'{t:.1f} s, {s[3]:.2f} m/s', 36, SENSE, True, 'r')
        fr.append(c.arr())
    k = next(i for i in range(0, len(L), 2) if L[i][0] > 13.0) // 2
    fr = fr[k:] + fr[:k]
    write_gif(fr, GIF + 'C5_part1_slide33_topic3_dwa.gif', 10, 64, dither='none')

# FIGURE C5_part1_slide34_topic3_fan.png
#        C5, part 1, slide 34 "102 arcs, one winner" | topic C5.3 Global and local | book: Figure 22.12 (page 342)
#        only this one: python3 C5/C5_part1_animations_local_planner.py fan
if do('fan'):
    L, near, t = sim(W1, DIM, P, S, [cat], 0, (1, 0.8, 0.3))
    i = next(i for i, l in enumerate(L) if l[0] >= 12.4)
    t, s, T, Q, b, M, Pp = L[i]
    k = 2.6
    ox, oy = s[0] - 0.75, s[1] - 1.35
    c = Cv(1240, 720, (0.988, 0.992, 0.996))
    Z = lambda p: ((p[0] - ox) * K * k * 1.5, (p[1] - oy) * K * k)
    Z = lambda p: ((p[0] - ox) * 330, (p[1] - oy) * 330)
    for kk, x, y, a, b2 in W1:
        if kk == 0:
            p, q = Z((x, y)), Z((x + a, y + b2))
            c.c.rectangle(p[0], p[1], q[0] - p[0], q[1] - p[1])
            c.col((0.20, 0.26, 0.31))
            c.c.fill()
        else:
            c.circ(*Z((x, y)), a * 330, fill=(0.20, 0.26, 0.31))
    c.line([Z(p) for p in Pp[::3]], AMB, 8, 1, [2, 18])
    for j in range(len(WS), len(Q)):
        bad = Q[j, 3] < -1e8
        c.line([Z(p) for p in T[j]], ACT if bad else THINK, 3, 0.35 if bad else 0.45)
    m = M[0]
    c.circ(*Z(m), m[4] * 330, fill=ACT)
    q = Z(m)
    [poly(c, [(q[0] + a * 28 - 19, q[1] - 40), (q[0] + a * 28 + 19, q[1] - 40), (q[0] + a * 36, q[1] - 82)], ACT) for a in (-1, 1)]
    c.text(q[0], q[1] + 10, 'cat', 34, WHITE, True, 'c')
    fre = [j for j in range(len(WS), len(Q)) if Q[j, 3] > -1e8]
    B_ = max(fre, key=lambda j: Q[j, 0])
    hit = max((j for j in range(len(WS), len(Q)) if Q[j, 3] < -1e8), key=lambda j: Q[j, 0])
    slow = 4 * len(WS) + 13
    out = []
    for n, j, col in (('A', b, GRN), ('B', slow, THINK), ('C', hit, ACT)):
        c.line([Z(p) for p in T[j]], col, 12)
        e = Z(T[j][-1])
        c.circ(*e, 26, fill=col, stroke=WHITE, w=3)
        c.text(e[0], e[1] + 12, n, 34, WHITE, True, 'c')
        out.append((n, float(Q[j, 0]), float(Q[j, 1]), float(Q[j, 2]), float(Q[j, 3])))
    c.bot(*Z(s), s[2], 66)
    print('t', t, 'state', s, out, B_ == b, 'hits', sum(Q[:, 3] < -1e8), len(Q))
    jput(fan=out)
    cv2.imwrite(AS + 'C5_part1_slide34_topic3_fan.png', c.arr()[..., ::-1])

# FIGURE C5_part1_slide35_topic3_weights.png
#        C5, part 1, slide 35 "The weights are the character" | topic C5.3 Global and local
#        only this one: python3 C5/C5_part1_animations_local_planner.py weights
if do('weights'):
    W4 = np.array([(0, 4.2, 0, 0.3, 2.35), (0, 4.2, 3.05, 0.3, 2.35), (1, 2.1, 3.25, 0.45, 0), (1, 7.3, 2.0, 0.75, 0), (0, 9.4, 2.9, 0.3, 2.5)], float)
    P = plan(W4, DIM, A1, B1, 0.24, cf=0.0)
    c = from_arr(ground(W4, DIM, 0))
    c.line([(p[0] * K, p[1] * K) for p in P[::3]], AMB, 5, 0.9, [2, 12])
    res = []
    for n, wt, col in (('no fear', (1, 0.0, 0.3), ACT), ('balanced', (1, 0.8, 0.3), SENSE), ('shy', (1, 4.0, 0.3), THINK)):
        L, near, t = sim(W4, DIM, P, S, [], 0, wt, 45)
        dd = min(min(math.hypot(l[1][0] - x, l[1][1] - y) - r_ for l in L) - R for x, y, r_ in ((7.3, 2.0, 0.75),))
        c.line([(l[1][0] * K, l[1][1] * K) for l in L], col, 8)
        res.append((n, round(100 * dd), round(near * 100), round(t, 1), bool(t < 44)))
        c.circ(L[-1][1][0] * K, L[-1][1][1] * K, 20, fill=col) if t > 44 else 0
    print(res)
    jput(weights=res)
    c.circ(A1[0] * K, A1[1] * K, 15, fill=INK)
    c.circ(B1[0] * K, B1[1] * K, 17, stroke=GRN, w=6)
    cv2.imwrite(AS + 'C5_part1_slide35_topic3_weights.png', c.arr()[..., ::-1])

# FIGURE C5_part1_slide37_topic3_stuck.gif
#        C5, part 1, slide 37 "Clever for two seconds, blind for ten" | topic C5.3 Global and local
#        only this one: python3 C5/C5_part1_animations_local_planner.py stuck
if do('stuck'):
    W0 = np.array([(0, 2.6, 0, 0.3, 1.9), (0, 2.6, 3.6, 0.3, 1.8), (0, 6.2, 1.5, 0.3, 2.4), (0, 9.3, 0, 0.3, 1.6), (0, 9.3, 3.6, 0.3, 1.8)], float)
    add = np.array([(0, 4.2, 1.35, 2.0, 0.28), (0, 4.2, 3.75, 2.0, 0.28)], float)
    W2 = np.vstack([W0, add])
    a, b = (0.8, 2.7), (11.5, 2.7)
    W3 = np.array([(0, 2.6, 0, 0.3, 1.9), (0, 2.6, 3.6, 0.3, 1.8), (0, 9.3, 0, 0.3, 1.6), (0, 9.3, 3.6, 0.3, 1.8)], float)
    P0 = plan(W3, DIM, a, b)
    st = {}

    def hook(t, s, L):
        if 'n' in st:
            return None
        if t > 4 and math.dist(s[:2], L[max(0, len(L) - 30)][1][:2]) < 0.12:
            st.setdefault('t', t)
        if 't' in st and t > st['t'] + 2.0:
            st['n'] = t
            return plan(W2, DIM, tuple(s[:2]), b)

    L, near, t = sim(W2, DIM, P0, (0.8, 2.7, 0, 0, 0), [], 0, (1, 0.8, 0.3), 60, hook=hook)
    print('stuck', st, near, t)
    jput(stuck=[st, near, t])
    BG = ground(W2, DIM)
    fr = []
    for i in range(0, len(L), 3):
        c = from_arr(BG)
        scene(c, L, i)
        tt, s = L[i][:2]
        m = (
            ('The global path is old', INK, 'nobody told the map about the new shelves')
            if tt < st['t']
            else (
                ('Stuck: every arc is worse than standing still', ACT, 'the local planner sees only two seconds ahead')
                if tt < st['n']
                else ('A new global path leads around', GRN, 'the global planner knows the way out, the local planner drives it')
            )
        )
        c.text(4, 40, m[0], 38, m[1], True)
        c.text(4, 82, m[2], 30, GRY)
        c.text(1236, 40, f'{tt:.0f} s', 36, GRY, True, 'r')
        fr.append(c.arr())
    k = next(i for i in range(0, len(L), 3) if L[i][0] > st['n'] + 3) // 3
    fr = fr[k:] + fr[:k]
    write_gif(fr, GIF + 'C5_part1_slide37_topic3_stuck.gif', 11, 64, dither='none')

# FIGURE C5_part1_slide36_topic3_predict.gif
#        C5, part 1, slide 36 "A person is not a post" | topic C5.3 Global and local
#        only this one: python3 C5/C5_part1_animations_local_planner.py predict
if do('predict'):
    dim = np.array([6.0, 5.6])
    W = np.array([(0, 0, 0, 0.2, 5.6), (0, 5.8, 0, 0.2, 5.6)], float)
    a, b = (3.0, 5.1), (3.0, 0.6)
    P = dense([a, b])
    per = lambda t: (0.75 + 0.7 * max(0, t - 1.0), 2.6, 0.7 if t > 1 else 0, 0, 0.26)
    RS_ = []
    for pr in (0, 1):
        L, near, t = sim(W, dim, P, (3.0, 5.1, -pi / 2, 0, 0), [per], pr, (1, 2.0, 0.3), 25)
        RS_.append((L, near, t))
        print('predict', pr, near, t)
    jput(predict=[(r[1], r[2]) for r in RS_])
    BG = ground(W, dim)
    fr = []
    for i in range(0, max(len(r[0]) for r in RS_), 2):
        big_ = np.full((BG.shape[0], 1240, 3), 255, np.uint8)
        big_[:, 0:600] = BG
        big_[:, 640:1240] = BG
        c = from_arr(big_)
        for z, (L, near, t) in enumerate(RS_):
            j = min(i, len(L) - 1)
            scene(c, L, j, x0=z * 640)
            s = L[j][1]
            mn = min(math.hypot(l[5][0][0] - l[1][0], l[5][0][1] - l[1][1]) - l[5][0][4] - R for l in L[: j + 1])
            c.text(z * 640, 38, ('Sees the person as a post', 'Expects the person to walk on')[z], 36, INK, True)
            c.text(z * 640, 80, f'smallest distance {mn*100:.0f} cm' if mn > 0 else 'it touches the person', 30, (ACT, GRN)[z], True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide36_topic3_predict.gif', 11, 64, dither='none', hold_last=14)
