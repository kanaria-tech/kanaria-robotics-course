import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from E5_animations_cutting_payback_surgery import *

# ───────── Mars: wait or decide yourself

# FIGURE E5_topic4_mars.gif
#        E5, "Wait, or decide on its own?" | topic E5.4
#        only this one: python3 E5/E5_animations_mars_underwater_relay.py mars
if do('mars'):
    rng = np.random.default_rng(8)
    N = 84
    TT = 6 * 3600
    Lm = 650.0
    x0, x1 = 70, 1180
    S = (x1 - x0) / Lm
    wait = 2400.0
    step = 5.0
    v = 0.04
    va = 0.030
    fr = []
    rocks = [(rng.uniform(40, 630), rng.uniform(-62, 62), rng.uniform(7, 17)) for _ in range(34)]
    # way of the second rover: bends around the rocks (grid search)
    import heapq

    MG = 9
    gx, gy = np.arange(0, 651, 5), np.arange(-65, 66, 5)
    bad = np.array([[any(math.hypot(x - r[0], y - r[1]) < r[2] + MG for r in rocks) for y in gy] for x in gx])
    D = {}
    pq = [(0, 0, 13, None)]
    prev = {}
    while pq:
        d, i, j, p = heapq.heappop(pq)
        if (i, j) in prev:
            continue
        prev[i, j] = p
        if i == len(gx) - 1:
            e = (i, j)
            break
        for di, dj in ((1, 0), (1, 1), (1, -1), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < len(gx) and 0 <= b < len(gy) and not bad[a, b] and (a, b) not in prev:
                heapq.heappush(pq, (d + math.hypot(di, dj), a, b, (i, j)))
    P = []
    while e:
        P.append((gx[e[0]], gy[e[1]]))
        e = prev[e]
    P = np.array(P[::-1], float)
    for _ in range(3):
        P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]

    def lane(c, y0, t1, t2, col):
        c.rrect(16, y0, W - 32, 318, 16, fill=(0.93, 0.80, 0.70))
        c.text(40, y0 + 44, t1, 33, INK, True)
        c.text(40, y0 + 82, t2, 28, (0.35, 0.30, 0.28))
        [c.circ(x0 + r[0] * S, y0 + 205 + r[1] * S, r[2] * S, fill=(0.72, 0.52, 0.42)) for r in rocks]

    def rover(c, x, y, col):
        c.rrect(x - 19, y - 13, 38, 26, 7, fill=col)
        [c.circ(x + dx, y + dy, 6.5, fill=INK) for dx in (-14, 0, 14) for dy in (-16, 16)]

    for k in range(N):
        t = TT * k / (N - 1)
        cyc = step / v + wait
        n = int(t // cyc)
        r = t - n * cyc
        xa = n * step + min(r * v, step)
        da = min(va * t, s[-1])
        pb = (np.interp(da, s, P[:, 0]), np.interp(da, s, P[:, 1]))
        c = base()
        lane(c, 16, 'Look, ask the Earth, wait, drive 5 metres', 'the signal needs 20 minutes for each direction', INK)
        ya = 16 + 205
        rover(c, x0 + xa * S, ya, INK)
        ph = (r - step / v) / wait
        c.text(1200, 60, '%d m' % round(xa), 44, INK, True, 'r')
        lane(c, 344, 'Decides on its own', 'camera, map, way around the rocks', SENSE)
        m = s <= da
        c.line([(x0 + p[0] * S, 344 + 205 + p[1] * S) for p in P[m]] + [(x0 + pb[0] * S, 344 + 205 + pb[1] * S)], SENSE, 5)
        rover(c, x0 + pb[0] * S, 344 + 205 + pb[1] * S, SENSE)
        c.text(1200, 344 + 44, '%d m' % round(da), 44, SENSE, True, 'r')
        # the signal between rover and Earth
        ex, ey = 900, 58
        c.circ(ex, ey - 6, 19, fill=(0.25, 0.50, 0.80))
        c.text(ex + 28, ey + 4, 'Earth', 27, INK)
        if 0 < ph < 1:
            f = ph * 2 if ph < 0.5 else 2 - ph * 2
            X = x0 + xa * S + (ex - x0 - xa * S) * f
            Y = ya - 22 + (ey - ya + 22) * f
            c.line([(x0 + xa * S, ya - 22), (ex, ey)], GRY, 2.5, 0.6, dash=[6, 10])
            c.circ(X, Y, 9, fill=ACT)
        c.line([(60, 712), (1180, 712)], LINE, 10)
        c.line([(60, 712), (60 + 1120 * k / (N - 1), 712)], THINK, 10)
        c.text(60, 696, '%d h %02d min' % (t // 3600, t % 3600 // 60), 28, THINK, True)
        fr.append(c.arr())
    print('mars', xa, da, 'steps', n)
    write_gif(fr, GIF + 'E5_topic4_mars.gif', 12, 96, 'none', 16)
# ───────── under water: position drifts

# FIGURE E5_topic4_auv.gif
#        E5, "Under water: no radio, no satellites" | topic E5.4
#        only this one: python3 E5/E5_animations_mars_underwater_relay.py auv
if do('auv'):
    rng = np.random.default_rng(5)
    v = 1.5
    dt = 2.0
    legs = []
    X0, X1 = 60, 560
    ys = np.arange(40, 361, 40)
    path = []
    for i, y in enumerate(ys):
        path += [(X0, y), (X1, y)] if i % 2 == 0 else [(X1, y), (X0, y)]
    path = np.array(path, float)

    def drive(surface):
        x = path[0].copy()
        est = x.copy()
        T = [x.copy()]
        E = [est.copy()]
        err = [0]
        i = 1
        yaw = math.radians(1.5)
        cur = np.array([0.035, 0.028])
        n = 0
        sv = []
        while i < len(path):
            d = path[i] - est
            L = np.hypot(*d)
            if L < v * dt:
                i += 1
                est_ = est
                if surface and i % 4 == 1:
                    est = x.copy()
                    sv.append((len(T), x.copy()))
                continue
            u = d / L * v * dt
            est = est + u
            ca, sa = c_(yaw), s_(yaw)
            x = x + np.array([ca * u[0] - sa * u[1], sa * u[0] + ca * u[1]]) + cur * dt
            T.append(x.copy())
            E.append(est.copy())
            err.append(np.hypot(*(x - est)))
        return np.array(T), np.array(E), np.array(err), sv

    A = drive(False)
    B_ = drive(True)
    print('auv', A[2][-1], B_[2].max(), len(A[0]) * dt / 60, 'min', np.hypot(*np.diff(A[1], axis=0).T).sum())
    fr = []
    N = 80
    n = max(len(A[0]), len(B_[0]))
    for k in range(N):
        c = Cv(W, H, (0.85, 0.93, 0.96))
        c.rrect(0, 0, W, H, 18, fill=(0.85, 0.93, 0.96))
        m = int(k / (N - 1) * (n - 1))
        for ox, (T, E, er, sv), t1, cl in ((16, A, 'Never comes up', ACT), (632, B_, 'Comes up four times', SENSE)):
            q = min(m, len(T) - 1)
            Pp = lambda p: (ox + p[0] * 0.83, 196 + p[1] * 1.06)
            c.rrect(ox, 16, 592, H - 32, 16, fill=(0.93, 0.97, 0.98))
            c.text(ox + 24, 62, t1, 34, cl, True)
            c.line([Pp(p) for p in E[: q + 1]], GRY, 3, 0.8, dash=[8, 9])
            c.line([Pp(p) for p in T[: q + 1]], cl, 5)
            for i, p in sv:
                if i <= q:
                    c.circ(*Pp(p), 13, fill=AMB)
                    c.text(Pp(p)[0] - 18, Pp(p)[1] + 9, 'GPS', 26, (0.55, 0.36, 0), True, 'r')
            c.circ(*Pp(T[q]), 12, fill=cl)
            c.circ(*Pp(E[q]), 12, stroke=GRY, w=4)
            c.text(ox + 24, 112, 'wrong by %d m' % round(er[q]), 40, INK, True)
            c.text(ox + 24, 152, 'worst so far: %d m' % round(er[: q + 1].max()), 28, GRY)
        c.text(40, 722, 'dashed: the place in its computer', 28, GRY)
        c.text(656, 722, 'solid: the real way', 28, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_topic4_auv.gif', 12, 96, 'none', 16)
# ───────── radio relay in a damaged building

# FIGURE E5_topic4_relay.gif
#        E5, "After a disaster: the radio is the first problem" | topic E5.4
#        only this one: python3 E5/E5_animations_mars_underwater_relay.py relay
if do('relay'):
    walls = [
        ((150, 120), (150, 330)),
        ((150, 430), (150, 660)),
        ((150, 120), (1190, 120)),
        ((150, 660), (1190, 660)),
        ((1190, 120), (1190, 660)),
        ((430, 120), (430, 470)),
        ((430, 570), (430, 660)),
        ((700, 220), (700, 660)),
        ((700, 120), (700, 130)),
        ((940, 120), (940, 430)),
        ((940, 540), (940, 660)),
    ]
    way = [(60, 380), (300, 380), (350, 520), (520, 520), (570, 300), (620, 175), (780, 175), (840, 330), (860, 485), (1010, 485), (1090, 300)]
    way = np.array(way, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(way, axis=0).T))]
    at = lambda d: np.array([np.interp(d, s, way[:, i]) for i in (0, 1)])

    def cross(a, b, p, q):
        o = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return o(a, b, p) * o(a, b, q) < 0 and o(p, q, a) * o(p, q, b) < 0

    def sig(a, b):
        n = sum(cross(a, b, p, q) for p, q in walls)
        return max(0, 1 - 0.26 * n - np.hypot(*(np.array(a) - b)) / 3200)

    base_ = np.array([60, 380.0])
    rub = np.random.default_rng(3)
    st = [(rub.uniform(170, 1170), rub.uniform(140, 640), rub.uniform(8, 22), rub.uniform(0, 3)) for _ in range(46)]
    st = [q for q in st if min(np.hypot(*(way_ - q[:2])) for way_ in [at(d) for d in np.linspace(0, s[-1], 80)]) > 34]
    lost = next(d for d in np.arange(0, s[-1], 4) if sig(at(d), base_) < 0.22)
    rel = at(s[4] + 20)
    print('lost at', lost, 'of', s[-1], 'relay signals', sig(rel, base_))
    fr = []

    def draw(d1, d2, phase, txt, col):
        c = base()
        c.text(40, 60, txt, 34, col, True)
        c.text(1200, 60, 'model: each wall takes 26% of the signal', 28, GRY, al='r')
        for x, y, r, a in st:
            poly(c, [(x + r * c_(a + i * 2.1 + 0.4 * i * i % 1), y + r * s_(a + i * 2.1)) for i in range(4)], (0.80, 0.83, 0.86))
        for p, q in walls:
            c.line([p, q], INK, 14)
        c.circ(1090, 300, 26, stroke=AMB, w=6)
        c.circ(1090, 300, 9, fill=AMB)
        c.rrect(18, 340, 64, 80, 10, fill=THINK)
        c.text(50, 452, 'team', 28, THINK, True, 'c')
        r1 = at(d1)
        r2 = at(d2) if d2 is not None else None
        ch = [base_ + [0, 0]] + ([r2] if r2 is not None else []) + [r1]
        q = 1
        for a, b in zip(ch, ch[1:]):
            g = sig(a, b)
            q = min(q, g)
            c.line([tuple(a), tuple(b)], GRN if g > 0.45 else AMB if g >= 0.22 else ACT, 6, 0.9, dash=[4, 14])
        c.line([tuple(p) for p in [at(z) for z in np.linspace(0, d1, 60)]], SENSE, 4, 0.5)
        if r2 is not None:
            c.bot(*r2, 0, 28, body=THINK)
        dd = at(min(d1 + 5, s[-1])) - at(max(0, d1 - 5))
        c.bot(*r1, math.atan2(dd[1], dd[0]), 28, body=SENSE, eye=AMB)
        for i in range(4):
            on = q >= [0.1, 0.3, 0.5, 0.7][i] and q >= 0.22
            c.rrect(1040 + i * 38, 728 - 14 - i * 13, 28, 18 + i * 13, 5, fill=(GRN if q > 0.45 else AMB) if on else (0.85, 0.87, 0.89))
        c.text(1020, 730, 'signal', 28, GRY, al='r')
        return c.arr()

    A_ = [draw(d, None, 0, 'One robot alone', INK) for d in np.linspace(0, lost, 30)]
    A_ += [draw(lost, None, 0, 'Connection lost: it drives back', ACT)] * 9
    d2e = s[4] + 20
    for u in np.linspace(0, 1, 44):
        d1 = u * s[-1]
        fr.append(draw(d1, min(d2e, max(0, d1 - 60)), 1, 'Two robots: one passes the signal on', SENSE))
    write_gif(A_ + fr, GIF + 'E5_topic4_relay.gif', 11, 96, 'none', 16)
