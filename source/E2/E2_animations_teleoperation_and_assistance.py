"""E2.4, E2.5, E2.6: computed 2D animations and numbers for charts"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E2_drawing_helpers import *
import json

D = do_(sys.argv[1:])
N = {}
NF = ROOT + '/E2/E2_numbers_c.json'
cl = lambda v, a, b: max(a, min(b, v))
P5 = [THINK, GRN, AMB, PINK, (0.20, 0.45, 0.75)]
H5 = [HAIR, (0.1, 0.08, 0.08), (0.45, 0.28, 0.14), (0.12, 0.10, 0.10), (0.55, 0.55, 0.57)]


def chair(c, x, y, th, s, a=1):
    """wheelchair with a person, from above"""
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(-th)
    for sd in (1, -1):
        c.rrect(-0.30 * s, sd * 0.29 * s - 0.035 * s, 0.56 * s, 0.07 * s, 0.03 * s, fill=INK, a=a)
        c.rrect(0.24 * s, sd * 0.20 * s - 0.02 * s, 0.14 * s, 0.04 * s, 0.01 * s, fill=GRY, a=a)
    c.rrect(-0.24 * s, -0.24 * s, 0.44 * s, 0.48 * s, 0.06 * s, fill=(0.55, 0.62, 0.68), a=a)
    k.restore()
    person(c, x, y, th, s * 0.92, GRN, (0.1, 0.08, 0.08), a=a)


# ---------------- blending: a trembling stick and a door
def drive(al, seed, dt=0.05):
    r = np.random.default_rng(seed)
    x, y, th = 0.0, r.uniform(-0.7, 0.7), 0.0
    bias = 0
    L = [(x, y, th, 0.0, 0.0)]
    hit = False
    dev = []
    for k in range(400):
        bias += -bias * 0.8 * dt + r.normal() * 0.85 * math.sqrt(dt)
        tr = 0.35 * math.sin(2 * pi * 1.3 * k * dt + seed)
        gx = 3.0 if x < 2.75 else 5.6
        want = math.atan2(-y, max(gx - x, 0.25))
        up = cl(1.4 * (want - th) + 1.05 * bias + tr, -2, 2)
        ur = cl(3.0 * (want - th), -2, 2)
        u = (1 - al) * up + al * ur
        dev.append(abs(u - up))  # rad/s: how far the steering differs from the wish of the person
        th += u * dt
        x += 0.6 * dt * math.cos(th)
        y += 0.6 * dt * math.sin(th)
        L.append((x, y, th, up, u))
        if abs(x - 3.0) < 0.28 and abs(y) > 0.45 - 0.30:
            hit = True
            break
        if x > 5.2 or abs(y) > 1.9:
            break
    return L, hit, float(np.mean(dev))


# FIGURE E2_slide33_topic4_blend.gif
#        E2, slide 33 "Mix two wishes" | topic E2.4 Steering together
if D('blend'):
    ALS = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
    hits = []
    dv = []
    for a in ALS:
        q = [drive(a, s) for s in range(400)]
        hits.append(100 * sum(h for _, h, _ in q) / 400)
        dv.append(float(np.mean([d for _, _, d in q])))
    N['blend'] = dict(alpha=ALS, hits=hits, dev=dv)
    W, H = 1240, 860
    s = 200
    fr = []
    runs = [[drive(a, q) for q in range(20, 30)] for a in (0, 0.6)]
    order = []
    n = 12
    tot = int(max(len(l[0]) for r in runs for l in r))
    for f in range(0, 110):
        c = Cv(W, H, WHITE)
        q = min(9, f // 11)
        u = (f % 11) / 10
        for j, rs in enumerate(runs):
            y0 = j * 436
            c.rrect(0, y0, W, 424, 18, fill=FLOOR)
            X = lambda x, y: (110 + x * s, y0 + 242 - y * s)
            k = c.c
            k.save()
            k.rectangle(0, y0, W, 424)
            k.clip()
            hx = X(3, 0)[0]
            c.rrect(hx - 12, y0 - 10, 24, 242 - 0.45 * s + 10, 2, fill=WOOD)
            c.rrect(hx - 12, y0 + 242 + 0.45 * s, 24, 300, 2, fill=WOOD)
            nh = 0
            for m in range(q + 1):
                L, h, _ = rs[m]
                i = int((u if m == q else 1) * (len(L) - 1))
                done = m < q or u >= 1
                c.line([X(p[0], p[1]) for p in L[: i + 1]] + [X(*L[i][:2])], ACT if h and done else SENSE if done else INK, 4, 1 if m == q else 0.55)
                if h and done:
                    nh += 1
                    e = X(*L[-1][:2])
                    [c.line([(e[0] - 11, e[1] - 11 * g_), (e[0] + 11, e[1] + 11 * g_)], ACT, 5) for g_ in (1, -1)]
                if m == q:
                    chair(c, *X(*L[i][:2]), L[i][2], s)
            k.restore()
            c.rrect(12, y0 + 10, 480, 50, 10, fill=WHITE, a=0.93)
            c.text(26, y0 + 46, ('The signal of the stick alone', '60% robot, 40% stick')[j], 33, (ACT, SENSE)[j], True)
            c.rrect(W - 330, y0 + 10, 318, 50, 10, fill=WHITE, a=0.93)
            c.text(W - 24, y0 + 46, f'{nh} of {q+(u>=1)} hit the door', 33, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide33_topic4_blend.gif', 14, 128, 'none', hold_last=22)
# ---------------- the robot guesses the goal of the person

# FIGURE E2_slide34_topic4_goal.gif
#        E2, slide 34 "What does the person want?" | topic E2.4 Steering together
if D('goal'):
    W, H = 1240, 860
    GO = [('cup', -1.05, 2.1, SENSE), ('book', 0.15, 2.35, ACT), ('phone', 1.15, 1.95, THINK)]
    p = np.array([0.0, 0.0])
    lp = np.log(np.ones(3) / 3)
    r = np.random.default_rng(3)
    L = []
    dt = 0.05
    b = 0
    k_ = 1.0
    for k in range(150):
        b += -b * 1.2 * dt + r.normal() * 0.55 * math.sqrt(dt)
        g_ = np.array(GO[2][1:3], float)
        d = g_ - p
        ang = math.atan2(d[1], d[0]) + b + (0.38 * max(0, 1 - k / 60))
        u = np.array([c_(ang), s_(ang)])
        for i, (n, gx, gy, _) in enumerate(GO):
            e = np.array([gx, gy]) - p
            lp[i] += k_ * 0.22 * (float(u @ e / np.linalg.norm(e)) - 1) * 2.2
        P = np.exp(lp - lp.max())
        P /= P.sum()
        al = cl((P.max() - 0.5) / 0.45, 0, 1) * 0.7
        m = int(P.argmax())
        e = np.array(GO[m][1:3]) - p
        ur = e / np.linalg.norm(e)
        v = (1 - al) * u + al * ur
        L.append((p.copy(), u.copy(), v.copy(), P.copy(), al))
        if np.linalg.norm(g_ - p) > 0.13:
            p = p + v * 0.42 * dt
        else:
            break
    N['goal'] = dict(
        t50=next(i for i, l in enumerate(L) if l[3][2] > 0.5) * dt, t90=next((i for i, l in enumerate(L) if l[3][2] > 0.9), -1) * dt, T=len(L) * dt
    )
    fr = []
    s = 225
    for i in range(0, len(L), 2):
        q, u, v, P, al = L[i]
        c = Cv(W, H, WHITE)
        c.rrect(0, 0, 760, H, 18, fill=(0.86, 0.80, 0.70))
        X = lambda a: (380 + a[0] * s, H - 120 - a[1] * s * 1.0)
        for n, gx, gy, col in GO:
            g_ = X((gx, gy))
            if n == 'cup':
                c.circ(*g_, 44, fill=WHITE, stroke=col, w=8)
                c.circ(*g_, 28, fill=(0.45, 0.28, 0.16))
                c.line([(g_[0] + 46, g_[1]), (g_[0] + 66, g_[1])], col, 12)
            if n == 'book':
                book(c, g_[0] - 42, g_[1] - 56, 84, 112, col)
            if n == 'phone':
                c.rrect(g_[0] - 32, g_[1] - 60, 64, 120, 12, fill=INK)
                c.rrect(g_[0] - 25, g_[1] - 48, 50, 96, 4, fill=(0.55, 0.75, 0.95))
        c.line([X(l[0]) for l in L[: i + 1]] + [X(q)], INK, 5, 0.5)
        a = X(q)
        c.circ(*a, 30, fill=INK)
        [c.line([(a[0] + o, a[1] - 20), (a[0] + o, a[1] - 54)], INK, 10) for o in (-20, 20)]
        c.arrow(a[0], a[1], a[0] + u[0] * 150, a[1] - u[1] * 150, SENSE, 8, 24)
        c.arrow(a[0], a[1], a[0] + v[0] * 110, a[1] - v[1] * 110, ACT, 8, 24)
        c.text(24, H - 26, 'stick of the person', 30, SENSE, True)
        c.text(330, H - 26, 'motion of the gripper', 30, ACT, True)
        c.rrect(780, 0, 460, H, 18, fill=LT)
        c.text(806, 54, 'Which goal?', 36, THINK, True)
        for m, (n, gx, gy, col) in enumerate(GO):
            y = 130 + m * 140
            c.text(806, y, n, 34, INK, True)
            c.text(1214, y, f'{100*P[m]:.0f}%', 36, GRN if P[m] > 0.9 else INK, True, 'r')
            bar(c, 806, y + 18, 408, 34, P[m], GRN if P[m] > 0.9 else THINK)
        c.line([(806, 560), (1214, 560)], (0.80, 0.84, 0.87), 3)
        c.text(806, 620, 'help of the robot', 34, INK, True)
        c.text(1214, 620, f'{100*al:.0f}%', 36, ACT, True, 'r')
        bar(c, 806, 640, 408, 34, al, ACT)
        c.text(806, 740, 'The surer the robot is,', 31, GRY)
        c.text(806, 778, 'the more it helps', 31, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide34_topic4_goal.gif', 13, 128, 'none', hold_last=22)


# ---------------- steering with delay
def road(x):
    return 0.55 * np.sin(x * 0.95) + 0.30 * np.sin(x * 1.9 + 1)


def tele(dl, v=1.2, dt=0.02, K=2.6):
    x = y = 0.0
    y = float(road(0))
    th = math.atan(0.52 + 0.3)
    H_ = []
    L = []
    off = 0
    while x < 12.6 and len(L) < 1600:
        H_.append((x, y, th))
        q = H_[max(0, len(H_) - 1 - int(dl / dt))]
        look = 0.85
        tx = q[0] + look
        ty = float(road(tx))
        want = math.atan2(ty - q[1], look)
        w = cl(K * (want - q[2]), -3, 3)
        th += w * dt
        x += v * dt * math.cos(th)
        y += v * dt * math.sin(th)
        o = abs(y - road(x)) > 0.38
        off += o
        L.append((x, y, th, o, q[0], q[1], q[2]))
    return L, off / len(L)


# FIGURE E2_slide35_topic4_delay.gif
#        E2, slide 35 "Steering through a slow line" | topic E2.4 Steering together
if D('delay'):
    DL = [0, 0.3, 0.6]
    R = [tele(d) for d in DL]
    N['delay'] = dict(off=[r[1] for r in R], dl=DL)
    W, H = 1240, 860
    s = 98
    fr = []
    n = max(len(r[0]) for r in R)
    for f in range(0, n + 8, 8):
        c = Cv(W, H, WHITE)
        for j, (L, o) in enumerate(R):
            y0 = j * 290
            c.rrect(0, y0, W, 278, 18, fill=(0.80, 0.88, 0.80))
            X = lambda x, y: (10 + x * s, y0 + 158 - y * s * 0.98)
            k = c.c
            k.save()
            k.rectangle(0, y0, W, 278)
            k.clip()
            xs = np.linspace(-0.3, 13, 140)
            c.line([X(x, road(x)) for x in xs], (0.55, 0.60, 0.64), 0.76 * s)
            c.line([X(x, road(x)) for x in xs], WHITE, 2, 0.8, [16, 14])
            i = min(f, len(L) - 1)
            seg = []
            for q in range(0, i + 1, 3):
                seg.append(X(*L[q][:2]))
            (c.line(seg, ACT if j == 2 else SENSE if j == 0 else AMB, 5) if len(seg) > 1 else None)
            if j:
                cart(c, *X(L[i][4], L[i][5]), L[i][6], s * 1.0, a=0.28)
            cart(c, *X(*L[i][:2]), L[i][2], s * 1.0)
            k.restore()
            c.rrect(12, y0 + 10, 300, 46, 10, fill=WHITE, a=0.93)
            c.text(26, y0 + 44, ('no delay', 'delay 0.3 s', 'delay 0.6 s')[j], 32, (SENSE, AM, ACT)[j], True)
            of = 100 * sum(l[3] for l in L[: i + 1]) / (i + 1)
            c.rrect(W - 300, y0 + 10, 288, 46, 10, fill=WHITE, a=0.93)
            c.text(W - 24, y0 + 44, f'off the road {of:.0f}%', 30, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide35_topic4_delay.gif', 17, 128, 'none', hold_last=24)


# ---------------- one person, many robots
def fan(n, seed, T_=3600, alone=80, help_=20):
    r = np.random.default_rng(seed)
    nx = [r.exponential(alone) for _ in range(n)]
    st = [None] * n
    free = 0
    wait = 0
    run = [0] * n
    ev = []
    q = []
    import heapq

    h = [(nx[i], i) for i in range(n)]
    heapq.heapify(h)
    busy = 0
    while h:
        t, i = heapq.heappop(h)
        if t > T_:
            continue
        s0 = max(t, free)
        d = r.exponential(help_)
        free = s0 + d
        busy += min(free, T_) - min(s0, T_)
        wait += min(s0, T_) - t
        ev.append((i, t, s0, free))
        heapq.heappush(h, (free + r.exponential(alone), i))
    tot = n * T_
    helped = sum(min(e[3], T_) - min(e[2], T_) for e in ev)
    return wait / tot, busy / T_, (tot - wait - helped) / T_, ev


# FIGURE E2_slide36_topic4_fan.png
#        E2, slide 36 "One person, how many robots?" | topic E2.4 Steering together
if D('fan'):
    ns = list(range(1, 13))
    M = [[float(np.mean([fan(n, s, T_=36000)[k] for s in range(12)])) for n in ns] for k in (0, 1, 2)]
    N['fan'] = dict(n=ns, wait=[100 * v for v in M[0]], busy=[100 * v for v in M[1]], working=M[2])
    W, H = 1240, 640
    c = Cv(W, H, WHITE)
    ev = fan(6, 14)[3]
    xx = lambda t: 170 + min(t, 600) * 1.76
    for i in range(6):
        y = 20 + i * 84
        c.text(10, y + 42, f'robot {i+1}', 32, INK, True)
        c.rrect(170, y + 6, 1056, 52, 4, fill=GRN, a=0.75)
        for e in ev:
            if e[0] == i and e[1] < 600:
                c.rrect(xx(e[1]), y + 6, max(1, xx(e[2]) - xx(e[1])), 52, 1, fill=(0.80, 0.84, 0.87))
                c.rrect(xx(e[2]), y + 6, max(2, xx(e[3]) - xx(e[2])), 52, 1, fill=ACT) if e[2] < 600 else None
    for m in range(0, 11, 2):
        c.text(xx(m * 60), 560, f'{m} min', 28, GRY, False, 'c' if 0 < m < 10 else ('l' if m == 0 else 'r'))
    for x, t, col in ((170, 'works alone', GRN), (480, 'the person helps', ACT), (860, 'waits for the person', (0.70, 0.75, 0.79))):
        c.rrect(x, 592, 34, 34, 5, fill=col)
        c.text(x + 46, 620, t, 31)
    png(c, 'fan')


# ---------------- a virtual wall that is felt
def vwall(T_, k=800.0, b=1.0, m=0.12, dt=1e-4, t1=0.9):
    x, v = -0.012, 0.0
    L = []
    F = 0
    nxt = 0
    for i in range(int(t1 / dt)):
        t = i * dt
        if t >= nxt:
            F = -k * x if x > 0 else 0.0
            nxt += T_
        fh = 2.0 - 90 * x
        a = (fh + F - b * v) / m
        v += a * dt
        x += v * dt
        L.append((t, x, F))
    return L


# FIGURE E2_slide37_topic4_wall.gif
#        E2, slide 37 "A wall that does not exist" | topic E2.4 Steering together
if D('wall'):
    R = [vwall(0.001), vwall(0.010)]
    N['wall'] = dict(limit=[2 * 1.0 / 0.001, 2 * 1.0 / 0.010], k=800, pp=[float(1000 * np.ptp([l[1] for l in r[-3000:]])) for r in R], static=2 / 800 * 1000)
    W, H = 1240, 860
    fr = []
    n = 90
    print(N['wall'])
    for f in range(n + 1):
        c = Cv(W, H, WHITE)
        i = min(8999, int(f / n * 8999))
        for j, L in enumerate(R):
            y0 = j * 436
            c.rrect(0, y0, W, 424, 18, fill=LT)
            c.text(24, y0 + 50, ('1,000 times per second', '100 times per second')[j], 35, (SENSE, ACT)[j], True)
            x0 = 430
            xx = lambda t: x0 + 20 + (W - x0 - 50) * t / 0.9
            yy = lambda x: y0 + 206 - cl(x * 1000, -80, 60) * 2.35
            wy = yy(0)
            c.rrect(0, y0 + 70, 400, wy - y0 - 70, 1, fill=THINK, a=0.22)
            c.line([(0, wy), (400, wy)], THINK, 6)
            c.text(24, y0 + 112, 'virtual wall', 30, THINK, True)
            p = yy(L[i][1])
            c.line([(200, p + 22), (200, max(p + 24, y0 + 396))], SKIN, 54)
            c.circ(200, p + 24, 28, fill=SKIN)
            c.rrect(150, p - 14, 100, 28, 8, fill=INK)
            c.line([(x0 + 20, wy), (W - 30, wy)], THINK, 4)
            c.c.save()
            c.c.rectangle(x0, y0 + 66, W - x0, 340)
            c.c.clip()
            c.line([(xx(l[0]), yy(l[1])) for l in L[: i + 1 : 12]] + [(xx(L[i][0]), yy(L[i][1]))], (SENSE, ACT)[j], 5)
            c.c.restore()
            c.text(W - 30, y0 + 50, '0.9 seconds', 28, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide37_topic4_wall.gif', 14, 96, 'none', hold_last=22)


# ---------------- training: help that goes away
def rehab(fade, n=40):
    ab, h = 0.15, 0.85
    A = []
    Hh = []
    for i in range(n):
        A.append(ab)
        Hh.append(h)
        need = 1 - ab
        own = cl(1 - 0.85 * h / max(need, 0.05) * 0.9, 0.08, 1) if h > need else 1 - 0.45 * h
        ab += 0.075 * own * (1 - ab) * 1.15
        err = max(0, 1 - ab - h)
        h = cl(0.90 * h + 0.55 * err, 0, 1) if fade else 0.85
    return A, Hh


# FIGURE E2_slide41_topic5_rehab.gif
#        E2, slide 41 "Help that goes away" | topic E2.5 Robots that touch us
if D('rehab'):
    F = [rehab(False), rehab(True)]
    N['rehab'] = dict(full=F[0][0], fade=F[1][0], help=F[1][1])
    W, H = 1240, 860
    fr = []
    rng = np.random.default_rng(2)
    ph = [rng.uniform(0, 6, 3) for _ in range(40)]
    for f in range(0, 40):
        c = Cv(W, H, WHITE)
        for j, (A, Hh) in enumerate(F):
            y0 = j * 436
            c.rrect(0, y0, W, 424, 18, fill=LT)
            c.text(24, y0 + 50, ('The robot always helps with the same force', 'The robot helps only as much as needed')[j], 35, (ACT, SENSE)[j], True)
            X = lambda u, w: (120 + u * 600, y0 + 250 - w * 100)
            c.line([X(u, 0.9 * math.sin(pi * u)) for u in np.linspace(0, 1, 40)], GRY, 3, 0.7, [12, 10])
            for q in range(max(0, f - 5), f + 1):
                e = (1 - A[q]) * (1 - Hh[q]) * 1.0 if j else (1 - A[q]) * 0.15
                w = [
                    (
                        0.9 * math.sin(pi * u) * (1 - 0.75 * e)
                        + e * (0.42 * math.sin(5 * u + ph[q][0]) + 0.25 * math.sin(11 * u + ph[q][1])) * math.sin(pi * u) ** 0.5
                        if 0 < u < 1
                        else 0
                    )
                    for u in np.linspace(0, 1, 60)
                ]
                c.line([X(u, v) for u, v in zip(np.linspace(0, 1, 60), w)], THINK, 5 if q == f else 3, 1 if q == f else 0.12 + 0.05 * (q - f + 5))
            m = X(0.5, w[30])
            hh = Hh[f]
            c.arrow(m[0], m[1] + 150, m[0], m[1] + 24, ACT, 3 + 16 * hh, 14 + 24 * hh) if hh > 0.04 else None
            c.circ(*m, 24, fill=SKIN, stroke=INK, w=4)
            [c.circ(*X(u, 0), 16, fill=SENSE) for u in (0, 1)]
            c.text(820, y0 + 124, 'help of the robot', 31, INK)
            c.text(1214, y0 + 124, f'{100*hh:.0f}%', 34, ACT, True, 'r')
            bar(c, 820, y0 + 140, 394, 34, hh, ACT)
            c.text(820, y0 + 244, 'own strength and skill', 31, INK)
            c.text(1214, y0 + 244, f'{100*A[f]:.0f}%', 34, GRN, True, 'r')
            bar(c, 820, y0 + 260, 394, 34, A[f], GRN)
            c.text(820, y0 + 372, f'training day {f+1}', 34, GRY, True)
        fr.append(c.arr())
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide41_topic5_rehab.gif', 12, 96, 'none', hold_last=24)
# ---------------- exoskeleton: the walking person is the experiment

# FIGURE E2_slide42_topic5_exo.gif
#        E2, slide 42 "The walking person is the experiment" | topic E2.5 Robots that touch us
if D('exo'):
    cost = lambda a, b: 78 + 38 * ((a - 0.72) ** 2 * 2.6 + (b - 0.62) ** 2 * 1.7 + 1.4 * (a - 0.72) * (b - 0.62))
    r = np.random.default_rng(6)
    m = np.array([0.30, 0.25])
    C_ = np.diag([0.13, 0.13]) ** 2
    G_ = []
    best = []
    for g_ in range(9):
        X_ = np.clip(r.multivariate_normal(m, C_, 8), 0, 1)
        y = np.array([cost(*q) for q in X_]) + r.normal(0, 1.2, 8)
        o = y.argsort()[:4]
        w = np.array([0.45, 0.28, 0.17, 0.10])
        m2 = (w[:, None] * X_[o]).sum(0)
        d = X_[o] - m
        C_ = 0.35 * C_ + 0.65 * (w[:, None, None] * np.einsum('ni,nj->nij', d, d)).sum(0) + np.eye(2) * 0.0006
        G_.append((m.copy(), X_, y, C_.copy()))
        m = m2
        best.append(float(cost(*m)))
    N['exo'] = dict(best=best, tries=72, start=float(cost(0.30, 0.25)))
    W, H = 1240, 860
    fr = []
    gx, gy = np.meshgrid(np.linspace(0, 1, 70), np.linspace(1, 0, 70))
    Z = cost(gx, gy)
    x0, y0, wd = 110, 60, 690
    for g_ in range(9):
        for q in range(9):
            c = Cv(W, H, WHITE)
            im = np.clip((Z - 76) / 26, 0, 1)
            heat(c, 1 - im, x0, y0, wd, wd, GRN, 1, 0.55)
            c.line([(x0, y0), (x0, y0 + wd), (x0 + wd, y0 + wd)], INK, 4)
            c.text(x0 + wd, y0 + wd + 50, 'when it pushes (early to late)', 32, INK, False, 'r')
            k = c.c
            k.save()
            k.translate(60, y0 + wd / 2)
            k.rotate(-pi / 2)
            c.text(0, 0, 'how strongly it pushes', 32, INK, False, 'c')
            k.restore()
            PX = lambda p: (x0 + p[0] * wd, y0 + wd - p[1] * wd)
            for h in range(g_):
                [c.circ(*PX(p), 8, fill=GRY, a=0.35) for p in G_[h][1]]
            mm = G_[g_][0]
            e, Vv = np.linalg.eigh(G_[max(0, g_ - 1)][3] if g_ else np.diag([0.13, 0.13]) ** 2)
            a = np.linspace(0, 2 * pi, 50)
            c.line([PX(mm + 2 * (Vv @ (np.sqrt(np.maximum(e, 1e-6)) * np.array([c_(t), s_(t)])))) for t in a], THINK, 4, 1, None, True)
            [c.circ(*PX(p), 13, fill=ACT, stroke=WHITE, w=2) for p in G_[g_][1][: q + 1]]
            c.rrect(840, 60, 400, 690, 18, fill=LT)
            c.text(866, 116, f'round {g_+1} of 9', 37, THINK, True)
            c.text(866, 172, f'try {g_*8+min(q+1,8)} of 72', 34)
            c.text(866, 262, 'energy for walking', 32, GRY)
            v = best[g_ - 1] if g_ else cost(0.30, 0.25)
            c.text(866, 330, f'{v:.0f}%', 60, GRN if v < 82 else INK, True)
            c.text(866, 372, 'of walking in', 30, GRY)
            c.text(866, 408, 'normal shoes', 30, GRY)
            X2 = lambda i, v: (880 + i * 38, 720 - (v - 74) * 6.2)
            pts = [X2(0, cost(0.30, 0.25))] + [X2(i + 1, best[i]) for i in range(g_)]
            [c.circ(*p, 8, fill=GRN) for p in pts]
            (c.line(pts, GRN, 5) if len(pts) > 1 else None)
            c.line([(872, 720), (1220, 720)], GRY, 2)
            fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide42_topic5_exo.gif', 11, 160, 'none', hold_last=22)
# ---------------- surgery: smaller and smoother

# FIGURE E2_slide43_topic5_scale.gif
#        E2, slide 43 "Smaller and calmer than a hand" | topic E2.5 Robots that touch us
if D('scale'):
    dt = 0.005
    t = np.arange(0, 6, dt)
    r = np.random.default_rng(1)
    base = np.stack([26 * np.sin(2 * pi * t / 6), 13 * np.sin(4 * pi * t / 6)], 1)
    tr = (
        np.stack([1.1 * np.sin(2 * pi * 9.5 * t + 0.4 * np.sin(3 * t)), 1.0 * np.sin(2 * pi * 9.5 * t + 1.2 + 0.5 * np.sin(2.1 * t))], 1)
        * (1 + 0.35 * np.sin(1.7 * t))[:, None]
    )
    hand = base + tr
    f_ = np.zeros_like(hand)
    y1 = hand[0].copy()
    y2 = hand[0].copy()
    al = dt / (dt + 1 / (2 * pi * 2.5))
    for i in range(len(t)):
        y1 += al * (hand[i] - y1)
        y2 += al * (y1 - y2)
        f_[i] = y2
    tip = f_ / 5
    lag = int(2 / (2 * pi * 2.5) / dt)
    e1 = np.sqrt(((hand - base) ** 2).sum(1).mean())
    e2 = np.sqrt(((tip[lag:] - base[:-lag] / 5) ** 2).sum(1).mean())
    N['scale'] = dict(hand_rms=float(e1), tip_rms=float(e2), lag=lag * dt)
    W, H = 1240, 860
    fr = []
    for i in range(0, 1200, 12):
        c = Cv(W, H, WHITE)
        for j, (P, sc, o, ti, col, sub) in enumerate(
            (
                (hand, 9.6, (305, 330), 'Hand of the surgeon', SENSE, '10 times enlarged'),
                (tip, 48, (935, 330), 'Tip of the instrument', ACT, '50 times enlarged'),
            )
        ):
            x0 = j * 630
            c.rrect(x0, 0, 610, 640, 18, fill=LT)
            c.text(x0 + 26, 54, ti, 37, col, True)
            c.text(x0 + 26, 94, sub, 29, GRY)
            T2 = lambda p: (o[0] + p[0] * sc, o[1] + 40 - p[1] * sc)
            c.line([T2(p) for p in P[: i + 1]] + [T2(P[i])], col, 4)
            q = T2(P[i])
            if j:
                c.line([q, (q[0] + 74, q[1] + 142)], INK, 14)
                c.line([q, (q[0] + 16, q[1] + 34)], (0.75, 0.78, 0.82), 8)
            c.circ(*q, 11, fill=col)
            mm = (10 if j == 0 else 2) * sc
            c.line([(x0 + 40, 600), (x0 + 40 + mm, 600)], INK, 5)
            c.text(x0 + 52 + mm, 610, f'{10 if j==0 else 2} mm', 30)
        c.rrect(0, 658, W, 202, 18, fill=LT)
        xx = lambda t_: 30 + (W - 60) * t_ / 6
        c.line([(xx(t[q]), 760 - hand[q, 0] * 3.1) for q in range(0, i + 1, 2)] + [(xx(t[i]), 760 - hand[i, 0] * 3.1)], SENSE, 4)
        c.line([(xx(t[q]), 760 - tip[q, 0] * 3.1) for q in range(0, i + 1, 2)] + [(xx(t[i]), 760 - tip[i, 0] * 3.1)], ACT, 5)
        c.text(W - 30, 690, 'sideways motion, same scale', 28, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide43_topic5_scale.gif', 15, 96, 'none', hold_last=20)
# ---------------- everything goes through one small hole

# FIGURE E2_slide44_topic5_pivot.gif
#        E2, slide 44 "Everything through one hole" | topic E2.5 Robots that touch us
if D('pivot'):
    W, H = 1240, 860
    fr = []
    O = (620, 430)
    Lo, Li = 330, 250
    for f in range(90):
        t = 2 * pi * f / 90
        a = 0.55 * math.sin(t)
        dp = 70 * math.sin(2 * t)
        c = Cv(W, H, WHITE)
        c.rrect(0, 430, W, 430, 1, fill=(0.98, 0.90, 0.86))
        c.rrect(0, 414, 590, 34, 2, fill=(0.91, 0.70, 0.58))
        c.rrect(650, 414, 590, 34, 2, fill=(0.91, 0.70, 0.58))
        c.c.save()
        c.c.translate(620, 800)
        c.c.scale(1, 0.30)
        c.circ(0, 0, 330, fill=(0.90, 0.55, 0.50))
        c.c.restore()
        u = np.array([math.sin(a), -math.cos(a)])
        h = (O[0] + u[0] * (Lo - dp), O[1] + u[1] * (Lo - dp))
        p = (O[0] - u[0] * (Li + dp), O[1] - u[1] * (Li + dp))
        for q in range(26):
            tt = t - q * 0.05
            aa = 0.55 * math.sin(tt)
            dd = 70 * math.sin(2 * tt)
            uu = (math.sin(aa), -math.cos(aa))
            c.circ(O[0] + uu[0] * (Lo - dd), O[1] + uu[1] * (Lo - dd), 6, fill=SENSE, a=0.6 * (1 - q / 26))
            c.circ(O[0] - uu[0] * (Li + dd), O[1] - uu[1] * (Li + dd), 6, fill=ACT, a=0.6 * (1 - q / 26))
        c.line([h, p], (0.45, 0.50, 0.55), 18)
        c.line([h, p], (0.78, 0.81, 0.84), 10)
        c.circ(*h, 34, fill=SENSE)
        g_ = 0.35 + 0.2 * math.sin(3 * t)
        [c.line([p, (p[0] - 46 * math.sin(a + s_g), p[1] + 46 * math.cos(a + s_g))], INK, 8) for s_g in (g_, -g_)]
        c.circ(*O, 40, stroke=THINK, w=6)
        vh = math.cos(t)
        c.arrow(h[0] + (50 if vh > 0 else -50), h[1], h[0] + (50 if vh > 0 else -50) + 110 * vh, h[1], SENSE, 9, 24) if abs(vh) > 0.25 else None
        c.arrow(p[0] - (60 if vh > 0 else -60), p[1], p[0] - (60 if vh > 0 else -60) - 90 * vh, p[1], ACT, 9, 24) if abs(vh) > 0.25 else None
        c.text(30, 60, 'outside: the robot moves', 36, SENSE, True)
        c.text(30, 500, 'inside: the tip moves the other way', 36, ACT, True)
        c.text(700, 392, 'the hole in the skin must not move', 32, THINK, True)
        fr.append(c.arr())
    k = 12
    fr = fr[k:] + fr[:k]
    write_gif(fr, GIF + 'E2_slide44_topic5_pivot.gif', 15, 128, 'none', hold_last=0)
# ---------------- study: the coin test

# FIGURE E2_slide52_topic6_perm.gif
#        E2, slide 52 "Was it luck? Ask a coin" | topic E2.6 Your own small user study | book: Figure 36.12 (page 558)
if D('perm'):
    A = np.array([5, 6, 4, 6, 5, 7, 5, 4, 6, 5, 6, 3])
    B = np.array([4, 4, 4, 5, 3, 6, 5, 3, 4, 5, 4, 4])
    d = A - B
    n = len(d)
    real = d.mean()
    allv = np.array([[1 if (q >> i) & 1 else -1 for i in range(n)] for q in range(2**n)]) @ d / n
    p = float((np.abs(allv) >= real - 1e-9).mean())
    r = np.random.default_rng(8)
    S_ = r.choice([1, -1], (4000, n))
    sm = S_ @ d / n
    N['perm'] = dict(A=A.tolist(), B=B.tolist(), diff=float(real), p=p, mA=float(A.mean()), mB=float(B.mean()), share=float((np.abs(sm) >= real - 1e-9).mean()))
    W, H = 1240, 860
    fr = []
    vals = np.arange(-int(np.abs(d).sum()), int(np.abs(d).sum()) + 1, 2) / n
    if (np.abs(d).sum() % 2) != 0:
        pass
    cnts = [1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 22, 30, 40, 55, 75, 100, 140, 200, 280, 400, 560, 800, 1100, 1500, 2000, 2600, 3300, 4000]
    u, _ = np.unique(allv.round(6), return_counts=True)
    mx = max((np.isclose(sm, v)).sum() for v in u)
    for f, m in enumerate(cnts + [4000] * 4):
        c = Cv(W, H, WHITE)
        s_n = S_[m - 1]
        c.rrect(0, 0, W, 290, 18, fill=LT)
        c.text(24, 48, '12 people: difference (early arrow minus late arrow), with a random sign', 31, INK, True)
        for i in range(n):
            v = d[i] * s_n[i]
            x = 70 + i * 98
            c.circ(x + 22, 112, 16, fill=P5[i % 5])
            c.rrect(x + 4, 130, 36, 30, 10, fill=P5[i % 5])
            c.text(x + 22, 212, ('+' if v > 0 else '−' if v < 0 else '') + str(abs(v)), 38, GRN if v > 0 else ACT if v < 0 else GRY, True, 'c')
        c.text(24, 266, f'round {m:,}', 32, THINK, True)
        c.text(W - 24, 266, f'mean of this round {s_n@d/n:+.2f}'.replace('-', '−'), 32, INK, True, 'r')
        x0, x1, yb = 60, W - 60, 800
        xx = lambda v: x0 + (x1 - x0) * (v + 1.3) / 2.6
        h_ = [(np.isclose(sm[:m], v)).sum() for v in u]
        k_ = max(max(h_), 6)
        for v, hh in zip(u, h_):
            if hh:
                c.rrect(xx(v) - 24, yb - 420 * hh / k_, 48, 420 * hh / k_, 2, fill=ACT if abs(v) >= real - 1e-6 else (0.70, 0.75, 0.79))
        c.line([(x0, yb), (x1, yb)], INK, 3)
        [c.text(xx(v), 840, f'{v:+.1f}'.replace('-', '−') if v else '0', 29, GRY, False, 'c') for v in (-1, -0.5, 0, 0.5, 1)]
        c.line([(xx(real), 330), (xx(real), yb)], THINK, 5, 1, [14, 10])
        c.text(xx(real) - 14, 350, f'measured {real:+.2f}', 33, THINK, True, 'r')
        [fr.append(c.arr()) for _ in range(4 if f < 8 else 3)]
    write_gif(fr, GIF + 'E2_slide52_topic6_perm.gif', 10, 96, 'none', hold_last=12)
# ---------------- how many people? (numbers for a chart)
if D('power'):
    from scipy import stats

    r = np.random.default_rng(4)
    ns = [4, 8, 12, 16, 20, 24, 32, 40, 48, 64]
    out = {}
    for nm, ef in (('small', 0.2), ('medium', 0.5), ('large', 0.8)):
        out[nm] = [float(100 * np.mean(stats.ttest_1samp(r.normal(ef, 1, (20000, n)), 0, axis=1).pvalue < 0.05)) for n in ns]
    N['power'] = dict(
        n=ns,
        **out,
        none=float(100 * np.mean(stats.ttest_1samp(r.normal(0, 1, (20000, 16)), 0, axis=1).pvalue < 0.05)),
        between=[float(100 * np.mean(stats.ttest_ind(r.normal(0.5, 1, (20000, n)), r.normal(0, 1, (20000, n)), axis=1).pvalue < 0.05)) for n in ns],
    )
json.dump({**(json.load(open(NF)) if os.path.exists(NF) else {}), **N}, open(NF, 'w'), indent=1)
print(json.dumps(N)[:3500])
