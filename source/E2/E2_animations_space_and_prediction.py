"""E2.1 and E2.2: computed 2D animations.  python3 E2/E2_animations_space_and_prediction.py [names]"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E2_drawing_helpers import *
import E2_exercise_without_webots as fast, tools as T, json

D = do_(sys.argv[1:])
N = {}
P5 = [THINK, GRN, AMB, PINK, (0.20, 0.45, 0.75)]
H5 = [HAIR, (0.1, 0.08, 0.08), (0.45, 0.28, 0.14), (0.12, 0.10, 0.10), (0.55, 0.55, 0.57)]


def corridor(c, y0, sc, x0, W, log, i, trail=True, ring=0.6, heatf=None, dots=True):
    """window of the library corridor; x0: left edge in metres"""
    h = 3.4 * sc
    X = lambda x: (x - x0) * sc
    Y = lambda y: y0 + h / 2 - y * sc
    c.rrect(0, y0, W, h, 1, fill=FLOOR)
    t, x, y, th, v, lane, ps = log[i][:7]
    if trail:
        pts = [(X(q[1]), Y(q[2])) for q in log[: i + 1 : 4]]
        pts = [p for p in pts if -40 < p[0] < W + 40]
        len(pts) > 1 and c.line(pts, ACT, 5, 0.55)
    for k, (px, py, pth, pv) in enumerate(ps):
        if trail and k in (0, 4):
            pts = [(X(q[6][k][0]), Y(q[6][k][1])) for q in log[: i + 1 : 4]]
            pts = [p for p in pts if -40 < p[0] < W + 40]
            len(pts) > 1 and c.line(pts, P5[k], 3, 0.45)
    for k, (px, py, pth, pv) in enumerate(ps):
        if not -60 < X(px) < W + 60:
            continue
        near = math.hypot(px - x, py - y) - 0.53 < ring
        c.circ(X(px), Y(py), (0.25 + ring) * sc, fill=AMB if near else GRY, a=0.45 if near else 0.10)
        person(c, X(px), Y(py), pth, sc, P5[k], H5[k], step=px * 5 if pv else None, arms=0.36 if k in (1, 2, 3) else 0)
    if dots:
        qx, qy = x, y
        for _ in range(7):
            for _ in range(4):
                qx += 0.1
                qy += T.clip(1.5 * (lane - qy), -0.75, 0.75) * 0.1
            c.circ(X(qx + 0.25), Y(qy), 5, fill=ACT, a=0.7)
    cart(c, X(x), Y(y), th, sc)
    for s in (0, 1):
        yy = y0 - 30 if s == 0 else y0 + h
        c.rrect(0, yy, W, 30, 1, fill=WOOD)
        rng = np.random.default_rng(3 + s)
        u = -1.0
        while u < 30:
            w = rng.uniform(0.06, 0.16)
            col = [SENSE, THINK, ACT, AMB, GRN, INK, (0.9, 0.9, 0.92), PINK][rng.integers(8)]
            (c.rrect(X(u), yy + 5, w * sc - 2, 20, 2, fill=col) if -30 < X(u) < W + 10 and rng.random() < 0.9 else None)
            u += w


def logs():
    L = {}
    for n, k in dict(
        p0=dict(polite=0),
        p1=dict(polite=1),
        p3=dict(polite=3),
        p10=dict(polite=10),
        ask=dict(polite=10, ask=True),
        left=dict(polite=1, ann=4, side='left'),
        right=dict(polite=1, ann=4),
        late=dict(polite=1, ann=2),
    ).items():
        l = []
        r = fast.run(**{'ann': 8, **k}, log=l)
        L[n] = (l, r)
    return L


LG = logs() if (not sys.argv[1:] or set(sys.argv[1:]) & {'two', 'rows', 'danceex'}) else {}

# FIGURE E2_slide03_opening_two.gif
#        E2, slide 3 "A person is not a box" | Opening
if D('two'):
    fr = []
    W, H = 1240, 752
    sc = 76
    A = [LG['p0'], LG['p1']]
    n = max(len(a[0]) for a in A)
    for f in range(0, n + 40, 10):
        c = Cv(W, H, WHITE)
        for j, (l, r) in enumerate(A):
            y0 = 74 + j * 378
            i = min(f, len(l) - 1)
            corridor(c, y0 + 22, sc, l[i][1] - 4.2, W, l, i)
            # gap now and points so far
            g = l[i][7]
            c.rrect(0, y0 - 74, W, 66, 1, fill=WHITE)
            c.text(8, y0 - 28, ('People are boxes', 'People are people')[j], 36, (ACT, SENSE)[j], True)
            c.text(W - 8, y0 - 28, f'time {l[i][0]:.0f} s     smallest gap {min(g,9)*100:.0f} cm' if g < 3 else f'time {l[i][0]:.0f} s', 32, INK, False, 'r')
        fr.append(c.arr())
    k = int(19.0 / 0.032 / 10)
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide03_opening_two.gif', 12, 96, 'none', hold_last=20)

# FIGURE E2_slide15_topic2_rows.png
#        E2, slide 15 "Four prices, four corridors" | topic E2.2 Moving and working among people | book: Figure 36.3 (page 549)
if D('rows'):
    W, sc = 1240, 42
    H = 4 * 216
    c = Cv(W, H, WHITE)
    tx = [('p0', 'POLITE = 0'), ('p1', 'POLITE = 1'), ('p10', 'POLITE = 10'), ('ask', 'POLITE = 10, and it asks')]
    for j, (k, t) in enumerate(tx):
        l, r = LG[k]
        y0 = j * 216 + 58
        i = len(l) - 1 if k != 'p10' else len(l) - 1
        ii = min(range(len(l)), key=lambda q: abs(l[q][1] - 17.6)) if k != 'p10' else len(l) - 1
        corridor(c, y0, sc, -0.8, W, l, ii, dots=False)
        pts = [((q[1] + 0.8) * sc, y0 + 1.7 * sc - q[2] * sc) for q in l[::4]]
        c.line(pts, ACT, 5, 0.8)
        c.rrect(0, y0 - 58, W, 46, 1, fill=WHITE)
        c.text(6, y0 - 22, t, 31, INK, True)
        c.text(
            W - 6,
            y0 - 22,
            f"comfort {r['c']:.1f}     " + (f"{r['t']:.1f} s" if r['x'] > 27 else 'never arrives'),
            31,
            ACT if r['x'] < 27 or r['c'] < 5 else GRN,
            True,
            'r',
        )
        if k == 'p10':
            cart(c, (l[-1][1] + 0.8) * sc, y0 + 1.7 * sc - l[-1][2] * sc, l[-1][3], sc)
    png(c, 'rows')

# FIGURE E2_slide07_topic1_zone.gif
#        E2, slide 7 "The space is an egg, and it grows" | topic E2.1 Distance, readable motion, trust
if D('zone'):
    W, H = 900, 780
    sc = 150
    fr = []
    n = 110
    off = 0
    X0, Y0 = 250, H / 2 + 20
    for f in range(n):
        u = f / n
        v = 1.4 * ease(min(1, u / 0.42)) if u < 0.62 else 1.4 * ease(max(0, 1 - (u - 0.72) / 0.24)) if u > 0.72 else 1.4
        off += v * 0.10
        c = Cv(W, H, FLOOR)
        for i in range(-1, 9):
            x = i * sc - (off * sc) % sc
            c.line([(x, 0), (x, H)], (0.83, 0.79, 0.71), 2)
        for i in range(7):
            c.line([(0, i * sc - 20), (W, i * sc - 20)], (0.83, 0.79, 0.71), 2)
        front, side, back = 0.9 + 1.0 * v, 0.65, 0.5
        yy, xx = np.mgrid[0:H:6, 0:W:6]
        dx = (xx - X0) / sc
        dy = (yy - Y0) / sc
        sx = np.where(dx > 0, front, back)
        q = np.exp(-1.6 * ((dx / sx) ** 2 + (dy / side) ** 2))
        heat(c, q, 0, 0, W, H, ACT, 1, 0.8)
        a = np.linspace(0, 2 * pi, 90)
        c.line([(X0 + (front if math.cos(t) > 0 else back) * math.cos(t) * sc, Y0 + side * math.sin(t) * sc) for t in a], ACT, 4, 1, [14, 10], True)
        person(c, X0, Y0, 0, sc * 1.0, THINK, step=off * 5 if v > 0.05 else 0)
        yb = Y0 + side * sc + 62
        c.arrow(X0, yb, X0 + front * sc, yb, INK, 3, 14)
        c.text(X0 + 16, yb + 42, f'in front {front:.1f} m', 32, INK, True)
        c.arrow(X0, yb, X0 - back * sc, yb, INK, 3, 14)
        c.text(X0 - 16, yb + 42, f'behind {back:.1f} m', 32, GRY, True, 'r')
        c.rrect(0, 0, W, 74, 1, fill=WHITE)
        c.text(20, 50, f'walking at {v:.1f} m/s' if v > 0.05 else 'standing', 38, THINK, True)
        fr.append(c.arr())
    k = int(n * 0.62)
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide07_topic1_zone.gif', 15, 160, 'none', hold_last=16)
# ---------------- legible motion
G = np.array([[-0.95, 4.2], [0.95, 4.2]])


def Pgoal(path, g=1, s=0.22):
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    e = np.array([-(L + np.linalg.norm(path - q, axis=1) - np.linalg.norm(q)) / s for q in G])
    e -= e.max(0)
    p = np.exp(e)
    return (p / p.sum(0))[g], L


def pth(a, n=121):
    """the way with bend a, as n points at equal distances along the way (the cart drives at constant speed)"""
    t = np.linspace(0, 1, 4001)
    d = G[1] / np.linalg.norm(G[1])
    nrm = np.array([d[1], -d[0]])
    p = G[1] * t[:, None] + nrm * (a * np.sin(pi * t) ** 1.0 * (1 - t) ** 0.7)[:, None]
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    return np.stack([np.interp(np.linspace(0, L[-1], n), L, p[:, k]) for k in (0, 1)], 1)


best = max(
    np.linspace(0, 1.6, 65), key=lambda a: (lambda p, L: np.mean(p * np.linspace(1.6, 0.4, len(p))) - 0.9 * (L[-1] / np.linalg.norm(G[1]) - 1))(*Pgoal(pth(a)))
)
PA = [pth(0), pth(best)]
R = [Pgoal(p) for p in PA]
tt = [float(np.argmax(r[0] > 0.9)) / 120 for r in R]
N['legible'] = dict(a=best, longer=float(R[1][1][-1] / R[0][1][-1] - 1), t90=tt, at30=[float(r[0][36]) for r in R])

# FIGURE E2_slide08_topic1_legible.gif
#        E2, slide 8 "Can you see where it is going?" | topic E2.1 Distance, readable motion, trust | book: Figure 36.2 (page 547)
if D('legible'):
    W, H = 1240, 860
    fr = []
    n = 90
    for f in range(n):
        u = min(1, f / (n - 1))
        i = int(u * 120)
        c = Cv(W, H, WHITE)
        for j in (0, 1):
            x0 = j * 630
            c.rrect(x0, 0, 610, H, 18, fill=LT)
            c.text(x0 + 26, 50, ('The shortest way', 'The readable way')[j], 37, (GRY, SENSE)[j], True)
            O = (x0 + 305, H - 200)
            s = 118
            for k, (gx, gy) in enumerate(G):
                px, py = O[0] + gx * s, O[1] - gy * s
                c.rrect(px - 88, py - 56, 176, 50, 8, fill=WOOD)
                [c.rrect(px - 78 + q * 23, py - 50, 16, 38, 3, fill=[SENSE, THINK, ACT, AMB, GRN, INK, PINK][(q + k * 3) % 7]) for q in range(7)]
                c.text(px, py - 66, 'shelf ' + 'AB'[k], 32, INK, True, 'c')
            pts = [(O[0] + p[0] * s, O[1] - p[1] * s) for p in PA[j]]
            c.line(pts, GRY, 3, 0.35, [10, 10])
            (c.line(pts[: i + 1], ACT, 7) if i else None)
            k2 = min(i + 2, 120)
            a = math.atan2(pts[k2 - 1][1] - pts[k2][1], pts[k2][0] - pts[k2 - 1][0]) if k2 else pi / 2
            cart(c, *pts[i], a, s * 0.9)
            p = R[j][0][i]
            c.text(x0 + 26, H - 104, 'The person thinks: “to shelf B”', 32, THINK, True)
            bar(c, x0 + 26, H - 78, 440, 34, p, GRN if p > 0.9 else THINK)
            c.text(x0 + 584, H - 48, f'{100*p:.0f}%', 38, GRN if p > 0.9 else THINK, True, 'r')
        c.text(W / 2 + 0, H - 12, '', 28)
        fr.append(c.arr())
    k = 27  # the first picture shows 30% of the way: there the two bars differ most
    fr = fr + [fr[-1]] * 16
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide08_topic1_legible.gif', 15, 128, 'none', hold_last=2)


# ---------------- predict: where it is or where it will be
def cross(pred, n=260, dt=0.05):
    r = np.array([0.0, 1.6])
    p = np.array([4.0, -0.75])
    vp_ = np.array([0, 0.75])
    lg = []
    last = 0
    for k in range(n):
        if k % 4 == 0:
            b = (1e9, 0, 0)
            for a in np.radians(np.arange(-70, 71, 5)):
                for v in (1.0, 0.7, 0.35, 0.0):
                    q = r.copy()
                    pp = p.copy()
                    cost = 0
                    for m in range(14):
                        q = q + v * 0.25 * np.array([c_(a), s_(a)])
                        pp = pp + (vp_ * 0.25 if pred else 0)
                        d = np.linalg.norm(q - pp)
                        cost += 8 * max(0, 1.25 - d) ** 2
                    cost += 2.2 * (3.5 - (q[0] - r[0])) + 0.9 * abs(q[1] - 1.6) + 0.35 * abs(a - last)
                    if cost < b[0]:
                        b = (cost, a, v)
            _, a, v = b
            last = a
        if np.linalg.norm(r - p) < 0.53 + 0.30 and p[1] - r[1] < 0.45:
            v = 0
        lg.append((r.copy(), p.copy(), a, v))  # line k is the moment k * dt; line 0 is the start
        r = r + v * dt * np.array([c_(a), s_(a)])
        p = p + vp_ * dt
        if r[0] > 8.6:
            break
    lg.append((r.copy(), p.copy(), a, v))
    assert r[0] > 8.6  # both carts really arrive
    return lg


CR = [cross(False), cross(True)]
N['cross'] = [
    dict(
        t=(len(l) - 1) * 0.05,
        way=float(sum(np.linalg.norm(l[i + 1][0] - l[i][0]) for i in range(len(l) - 1))),
        gap=float(min(np.linalg.norm(q[0] - q[1]) for q in l) - 0.53),
    )
    for l in CR
]

# FIGURE E2_slide16_topic2_predict.gif
#        E2, slide 16 "Drive to where nobody will be" | topic E2.2 Moving and working among people
if D('predict'):
    W, H = 1240, 860
    fr = []
    n = max(map(len, CR))
    for f in range(0, n + 2, 2):
        c = Cv(W, H, WHITE)
        for j, l in enumerate(CR):
            y0 = j * 436
            i = min(f, len(l) - 1)
            s = 1240 / 9.2
            c.rrect(0, y0, W, 424, 18, fill=FLOOR)
            X = lambda p: (30 + p[0] * s, y0 + 418 - p[1] * s * 0.88)
            k = c.c
            k.save()
            k.rectangle(0, y0, W, 424)
            k.clip()
            r, p, a, v = l[i]
            if j:
                for m in range(1, 9):
                    q = p + np.array([0, 0.75]) * m * 0.3
                    c.circ(*X(q), 0.45 * s, fill=THINK, a=0.16 * (1 - m / 10))
            c.line([X(q[0]) for q in l[: i + 1]] + [X(r)], ACT, 6)
            c.line([X(q[1]) for q in l[: i + 1]] + [X(p)], THINK, 4, 0.5)
            person(c, *X(p), pi / 2, s, THINK, step=p[1] * 5)
            cart(c, *X(r), a, s)
            k.restore()
            c.rrect(12, y0 + 10, 640, 50, 10, fill=WHITE, a=0.9)
            c.text(26, y0 + 46, ('It avoids the place where the person is now', 'It avoids the place where the person will be')[j], 33, (ACT, SENSE)[j], True)
            c.text(W - 22, y0 + 46, f'{min(f,len(l)-1)*.05:.1f} s', 36, INK, True, 'r')
        fr.append(c.arr())
    k = int(4.1 / 0.05 / 2)
    fr = fr + [fr[-1]] * 8
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide16_topic2_predict.gif', 14, 128, 'none', hold_last=20)


# ---------------- velocity obstacle
def vo_free(r, p, pv, V, R_=0.85, T_=4.0):
    d = p - r
    w = V - pv
    t = np.clip((w @ d) / np.maximum((w * w).sum(-1), 1e-9), 0, T_)
    return np.linalg.norm(d - w * t[..., None], axis=-1) > R_


def vo_run():
    r = np.array([0.0, 0.0])
    p = np.array([6.4, 0.35])
    pv = np.array([-1.1, 0.0])
    L = []
    gx, gy = np.meshgrid(np.linspace(-0.1, 1.25, 55), np.linspace(-0.75, 0.75, 61))
    V = np.stack([gx, gy], -1)
    ok_ = np.hypot(gx, gy) <= 1.2
    for k in range(150):
        want = np.array([1.0, T.clip(-1.0 * r[1], -0.4, 0.4)])
        fr_ = vo_free(r, p, pv, V) & ok_
        c_o = ((V - want) ** 2).sum(-1)  # the free speed that is closest to the wish, and nothing else
        c_o[~fr_] = 9
        ij = np.unravel_index(c_o.argmin(), c_o.shape)
        v = V[ij]  # the model: the cart can change its speed at once
        L.append((r.copy(), p.copy(), v.copy(), fr_.copy(), want))
        r = r + v * 0.04
        p = p + pv * 0.04
    return L, V, ok_


# FIGURE E2_slide17_topic2_vo.gif
#        E2, slide 17 "Which speeds lead to a collision?" | topic E2.2 Moving and working among people
if D('vo'):
    L, V, ok_ = vo_run()
    N['vo_gap'] = float(min(np.linalg.norm(a - b) for a, b, *_ in L) - 0.53)
    W, H = 1240, 860
    fr = []
    for i in range(0, 150, 2):
        r, p, v, F, want = L[i]
        c = Cv(W, H, WHITE)
        c.rrect(0, 0, W, 300, 18, fill=FLOOR)
        s = 170
        k = c.c
        k.save()
        k.rectangle(0, 0, W, 300)
        k.clip()
        X = lambda q: (120 + (q[0] - 0) * s, 150 - q[1] * s)
        c.line([X(q[0]) for q in L[: i + 1]] + [X(r)], ACT, 6)
        person(c, *X(p), pi, s, THINK, step=p[0] * 5)
        cart(c, *X(r), math.atan2(v[1], v[0]), s)
        a = X(r)
        c.arrow(a[0], a[1], a[0] + v[0] * s * 0.9, a[1] - v[1] * s * 0.9, ACT, 7, 20)
        b = X(p)
        c.arrow(b[0], b[1], b[0] - 1.1 * s * 0.9, b[1], THINK, 7, 20)
        k.restore()
        c.rrect(0, 316, W, 544, 18, fill=LT)
        ox, oy, q = 330, 316 + 290, 350
        X2 = lambda u: (ox + u[0] * q, oy - u[1] * q)
        im = np.where(~ok_, 0, np.where(F, 1, 2))
        for a_ in range(0, 61):
            row = im[a_]
            st = 0
            for b_ in range(1, 56):
                if b_ == 55 or row[b_] != row[st]:
                    if row[st]:
                        x1 = X2(V[a_, st])
                        w_ = (b_ - st) * q * 1.35 / 54
                        c.c.rectangle(x1[0] - q * 1.35 / 108, x1[1] - q * 1.5 / 120, w_ + 1, q * 1.5 / 60 + 1)
                        c.col((0.80, 0.91, 0.84) if row[st] == 1 else (0.97, 0.78, 0.72))
                        c.c.fill()
                    st = b_
        c.arrow(ox, oy, ox + q * 1.32, oy, INK, 3, 14)
        c.arrow(ox, oy + q * 0.72, ox, oy - q * 0.75, INK, 3, 14)
        c.text(ox + q * 1.33, oy + 36, 'forward', 30, INK, False, 'r')
        c.text(ox - 14, oy - q * 0.64, 'left', 30, INK, False, 'r')
        w = X2(want)  # the wish turns back to the middle line when the cart is beside it
        c.circ(*w, 13, fill=WHITE, stroke=INK, w=4)
        c.text(w[0] + 22, w[1] - 14, 'wish', 30, INK, True)
        u = X2(v)
        c.arrow(ox, oy, u[0], u[1], ACT, 7, 20)
        c.circ(*u, 13, fill=ACT)
        c.text(866, 384, 'All speeds of the cart', 36, INK, True)
        c.rrect(866, 420, 34, 34, 6, fill=(0.97, 0.78, 0.72))
        c.text(914, 448, 'comes too close', 31)
        c.rrect(866, 476, 34, 34, 6, fill=(0.80, 0.91, 0.84))
        c.text(914, 504, 'free for 4 seconds', 31)
        c.circ(883, 548, 13, fill=ACT)
        c.text(914, 558, 'chosen: free, and', 31)
        c.text(914, 594, 'closest to the wish', 31)
        fr.append(c.arr())
    k = 26
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide17_topic2_vo.gif', 14, 128, 'none', hold_last=8)


# ---------------- the corridor dance
def dance(tell, T_=9.0, dt=0.05):
    xr, xp, yr, yp = 0.0, 7.6, 0.0, 0.0
    sr = sp = 0.0
    L = []
    nr = np_ = 0
    swaps = 0
    tgt_r = tgt_p = 0.0
    hist = []
    for k in range(int(T_ / dt)):
        t = k * dt
        d = xp - xr
        hist.append((yr, yp))
        old = hist[max(0, k - 6)]
        if tell and d < 6.5:
            tgt_r = -0.55
        if d < 3.6 and d > 0 and k % 16 == 0:  # both look at the same moment, 0.3 s old picture
            if not tell and abs(old[0] - old[1]) < 0.75:
                tgt_r = 0.5 if old[1] <= 1e-6 and tgt_r <= 0 else -0.5
            if abs(old[0] - old[1]) < 0.75:
                tgt_p = 0.5 if (tell or tgt_p <= 0) else -0.5
                swaps += 1
        blocked = 0 < d < 1.15 and abs(yr - yp) < 0.62
        vr = 0 if blocked else 1.0
        vp_ = 0 if blocked else 1.0
        yr += T.clip(3 * (tgt_r - yr), -0.7, 0.7) * dt
        yp += T.clip(3 * (tgt_p - yp), -0.7, 0.7) * dt
        xr += vr * dt
        xp -= vp_ * dt
        L.append((t, xr, yr, xp, yp, blocked, tgt_r))
        if blocked and t > 7 and not tell:
            tgt_r = -0.55
            tgt_p = 0.55
    return L


# FIGURE E2_slide18_topic2_dance.gif
#        E2, slide 18 "After you. No, after you!" | topic E2.2 Moving and working among people
if D('dance'):
    # both agents use the same rule, so without a signal they stay symmetric
    def sym():
        xr, xp, y, tg = 0.0, 7.6, 0.0, 0.0
        L = []
        dt = 0.05
        flips = 0
        yr = yp = 0
        tr = tp = 0
        done = False
        for k in range(220):
            d = xp - xr
            if 0 < d < 3.6 and k % 15 == 0 and abs(yr - yp) < 0.8 and not done:
                flips += 1
                if flips <= 4:
                    tr = tp = 0.55 if flips % 2 else -0.55
                else:
                    tr, tp, done = -0.55, 0.55, True  # one of the two finally waits: the symmetry breaks
            bl = 0 < d < 1.15 and abs(yr - yp) < 0.62
            f = 0 if bl else 1.0
            yr += T.clip(3 * (tr - yr), -0.8, 0.8) * dt
            yp += T.clip(3 * (tp - yp), -0.8, 0.8) * dt
            xr += f * dt
            xp -= f * dt
            L.append((k * dt, xr, yr, xp, yp, bl, tr))
        return L, flips

    def clear():
        xr, xp, yr, yp = 0.0, 7.6, 0.0, 0.0
        L = []
        dt = 0.05
        for k in range(220):
            d = xp - xr
            tr = -0.55 if d < 6.6 else 0.0
            tp = 0.30 if d < 4.6 else 0.0
            yr += T.clip(3 * (tr - yr), -0.8, 0.8) * dt
            yp += T.clip(3 * (tp - yp), -0.8, 0.8) * dt
            xr += dt
            xp -= dt
            L.append((k * dt, xr, yr, xp, yp, False, tr))
        return L

    A, fl = sym()
    B = clear()
    ta = next(q[0] for q in A if q[1] > q[3])
    tb = next(q[0] for q in B if q[1] > q[3])
    N['dance'] = dict(flips=fl, passed=[ta, tb])
    W, H = 1240, 860
    fr = []
    s = 1240 / 8.0
    for i in range(0, 200, 2):
        c = Cv(W, H, WHITE)
        for j, L in enumerate((A, B)):
            t, xr, yr, xp, yp, bl, tr = L[i]
            y0 = j * 436
            c.rrect(0, y0, W, 424, 18, fill=FLOOR)
            X = lambda x, y: (30 + x * s, y0 + 248 - y * s)
            k = c.c
            k.save()
            k.rectangle(0, y0, W, 424)
            k.clip()
            c.line([(0, y0 + 248 - 1.05 * s), (W, y0 + 248 - 1.05 * s)], WOOD, 16)
            c.line([(0, y0 + 248 + 1.05 * s), (W, y0 + 248 + 1.05 * s)], WOOD, 16)
            c.line([X(q[1], q[2]) for q in L[: i + 1]] + [X(xr, yr)], ACT, 5)
            c.line([X(q[3], q[4]) for q in L[: i + 1]] + [X(xp, yp)], THINK, 5, 0.6)
            if j and xr < xp and xp - xr < 6.6:  # projected arrow
                q = [X(xr + 0.45 + 0.3 * m, -0.55 + (yr + 0.55) * math.exp(-m * 0.6)) for m in range(6)]
                c.line(q, SENSE, 14, 0.55)
                c.arrow(*q[-2], q[-1][0] + 16, q[-1][1], SENSE, 14, 34)
            person(c, *X(xp, yp), pi, s, THINK, step=xp * 5)
            cart(c, *X(xr, yr), 0, s)
            k.restore()
            c.rrect(12, y0 + 10, 560, 50, 10, fill=WHITE, a=0.92)
            c.text(26, y0 + 46, ('Both step to the same side', 'The cart shows its side early')[j], 33, (ACT, SENSE)[j], True)
            c.text(W - 22, y0 + 46, f'{t:.1f} s', 36, INK, True, 'r')
        fr.append(c.arr())
    k = next(i for i in range(100) if A[2 * i][1] > A[2 * i][3])
    fr = fr[: min(len(fr), k + 14)]
    write_gif(fr, GIF + 'E2_slide18_topic2_dance.gif', 14, 128, 'none', hold_last=14)
json.dump(
    {**(json.load(open((ROOT + '/E2/E2_numbers_a.json'))) if os.path.exists((ROOT + '/E2/E2_numbers_a.json')) else {}), **N},
    open((ROOT + '/E2/E2_numbers_a.json'), 'w'),
    indent=1,
)
print(json.dumps(N))
