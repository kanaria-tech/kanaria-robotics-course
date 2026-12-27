import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from cv import *
from gif import write_gif
import numpy as np, math

G = ROOT + '/animations/'
which = sys.argv[1:]
do = lambda n: not which or n in which
rng = np.random.default_rng(4)
pi = math.pi
# ---------- 1. the loop

# FIGURE A1_slide19_topic2_loop.gif
#        A1, slide 19 "Sense, think, act, then do it again" | topic A1.2 Sense, think, act | book: Figure 1.3 (page 6)
#        only this one: python3 A1/A1_animations_2d.py loop
if do('loop'):
    W, H = 1000, 860
    cx, cy, R = 500, 430, 285
    N = 96
    fr = []
    nodes = [
        ('WORLD', -pi / 2, INK, 'things move, light changes'),
        ('SENSE', 0, SENSE, 'measure'),
        ('THINK', pi / 2, THINK, 'estimate, decide'),
        ('ACT', pi, ACT, 'push on the world'),
    ]
    for k in range(N):
        c = Cv(W, H)
        ph = (k / N * 4) % 4
        c.circ(cx, cy, R, stroke=LINE, w=16)
        a0 = -pi / 2 + ph * pi / 2
        for j in range(26):
            a = a0 - j * 0.022
            c.circ(cx + R * math.cos(a), cy + R * math.sin(a), 12 * (1 - j / 30), fill=AMB, a=(1 - j / 26) ** 1.5)
        for i in range(4):
            a = -pi / 2 + (i + 0.5) * pi / 2
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            t = a + pi / 2
            c.c.save()
            c.c.translate(x, y)
            c.c.rotate(t)
            c.line([(-9, -13), (9, 0), (-9, 13)], GRY, 5)
            c.c.restore()
        for i, (n, a, col, sub) in enumerate(nodes):
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            d = abs((ph - i + 2) % 4 - 2)
            g = max(0, 1 - d * 2.2)
            r = 92 + 10 * g
            if g > 0:
                c.circ(x, y, r + 16 * g, fill=col, a=0.22 * g)
            c.circ(x, y, r, fill=col, stroke=WHITE, w=7)
            c.text(x, y + 4, n, 36, WHITE, True, 'c')
            lab = {'WORLD': 'reacts', 'SENSE': 'measure', 'THINK': 'decide', 'ACT': 'push'}[n]
            c.text(x, y + 36, lab, 29, WHITE, False, 'c')
        c.text(cx, cy - 22, 'one turn', 40, INK, True, 'c')
        c.text(cx, cy + 18, '10 to 1000 times', 31, GRY, False, 'c')
        c.text(cx, cy + 54, 'per second', 31, GRY, False, 'c')
        fr.append(c.arr())
    write_gif(fr, G + 'A1_slide19_topic2_loop.gif', 20, 128, dither='none')
# ---------- 2. Braitenberg vehicles

# FIGURE A1_slide09_topic1_brait.gif
#        A1, slide 9 "Two sensors and two motors already look alive" | topic A1.1 History, definitions, types, autonomy | book: Figure 1.1 (page 4)
#        only this one: python3 A1/A1_animations_2d.py brait
if do('brait'):
    W, H = 1240, 600
    pw = 600
    N = 110  # stop while both vehicles are still in the picture (the last frame is also the still picture)
    L = (300, 300)

    def simv(cross, start):
        x, y, th = start
        tr = []
        for k in range(N * 3):
            r = 22
            sL = (x + r * 1.1 * math.cos(th - 0.62), y + r * 1.1 * math.sin(th - 0.62))
            sR = (x + r * 1.1 * math.cos(th + 0.62), y + r * 1.1 * math.sin(th + 0.62))
            f = lambda p: 1 / (1 + ((p[0] - L[0]) ** 2 + (p[1] - L[1]) ** 2) / 9000)
            l, q = f(sL), f(sR)
            ml, mr = (q, l) if cross else (l, q)
            vl, vr = 0.55 + 2.6 * ml, 0.55 + 2.6 * mr
            v = (vl + vr) / 2
            w = (vl - vr) / 26  # screen y down: left wheel faster -> turn right (+)
            if not (18 < x < pw - 18 and 18 < y < H - 18):
                th = math.atan2(L[1] - y, L[0] - x) if False else th
            x += v * math.cos(th)
            y += v * math.sin(th)
            th += w
            tr.append((x, y, th, l, q))
        return tr[::3]

    A = simv(False, (70, 360, -0.10))  # the same start for both: only the wires differ
    B = simv(True, (70, 360, -0.10))
    fr = []
    for k in range(N):
        c = Cv(W, H)
        for ox, tr, cross, t1, t2 in (
            (0, A, False, 'Straight wires', 'turns away from the light: "fear"'),
            (640, B, True, 'Crossed wires', 'turns towards the light: "aggression"'),
        ):
            c.c.save()
            c.c.translate(ox, 0)
            c.rrect(1, 1, pw - 2, H - 2, 18, fill=LT)
            c.c.rectangle(0, 0, pw, H)
            c.c.clip()
            for g in range(14):
                c.circ(*L, 22 + g * 15, fill=AMB, a=0.05)
            c.circ(*L, 20, fill=AMB)
            c.line([(p[0], p[1]) for p in tr[: k + 1]] if k else [(tr[0][0], tr[0][1])] * 2, ACT, 4, 0.55)
            x, y, th, l, q = tr[k]
            k2 = c.c
            k2.save()
            k2.translate(x, y)
            k2.rotate(th)
            r = 30
            for sd in (-1, 1):
                c.rrect(-r * 0.8, sd * r * 0.92 - 6, r * 0.8, 12, 4, fill=ACT)
            c.circ(0, 0, r * 0.84, fill=INK)
            for sd in (-1, 1):
                c.line([(r * 0.62, sd * r * 0.55), (-r * 0.35, (-sd if cross else sd) * r * 0.72)], AMB, 3)
            for sd, val in ((-1, l), (1, q)):
                c.circ(r * 0.74, sd * r * 0.55, 7, fill=SENSE, stroke=WHITE, w=2)
            k2.restore()
            c.text(24, 44, t1, 36, INK, True)
            c.text(24, 80, t2, 30, GRY)
            c.c.restore()
        fr.append(c.arr())
    write_gif(fr, G + 'A1_slide09_topic1_brait.gif', 20, 96, dither='none', hold_last=14)
# ---------- 3. LiDAR

# FIGURE A1_topic2_scanner.gif
#        A1, "The scanner sees distances, not a room" | topic A1.2 Sense, think, act | book: Figure laser scanner
#        December 2026: fewer frames and colours, below 4 MB (before: A1_slide23_topic2_lidar.gif, 4.7 MB)
#        only this one: python3 A1/A1_animations_2d.py lidar
if do('lidar'):
    W, H = 1240, 620
    S = 100
    walls = [
        ((0, 0), (6, 0)),
        ((6, 0), (6, 6)),
        ((6, 6), (0, 6)),
        ((0, 6), (0, 0)),
        ((2.2, 0), (2.2, 1.7)),
        ((3.6, 6), (3.6, 4.1)),
        ((4.4, 1.5), (5.2, 1.5)),
        ((5.2, 1.5), (5.2, 2.3)),
        ((5.2, 2.3), (4.4, 2.3)),
        ((4.4, 2.3), (4.4, 1.5)),
        ((0.9, 3.6), (1.7, 3.6)),
        ((1.7, 3.6), (1.7, 4.4)),
        ((1.7, 4.4), (0.9, 4.4)),
        ((0.9, 4.4), (0.9, 3.6)),
    ]
    P = np.array([[*a, *b] for a, b in walls])

    def cast(x, y, a):
        dx, dy = np.cos(a), np.sin(a)
        x1, y1, x2, y2 = P.T
        ex, ey = x2 - x1, y2 - y1
        det = dx * ey - dy * ex
        det = np.where(abs(det) < 1e-9, 1e-9, det)
        t = ((x1 - x) * ey - (y1 - y) * ex) / det
        u = ((x1 - x) * dy - (y1 - y) * dx) / det
        t = np.where((t > 1e-6) & (u >= 0) & (u <= 1), t, 99)
        return t.min()

    way = np.array([[1.1, 1.0], [1.3, 2.7], [2.9, 2.9], [3.4, 1.0], [3.6, 2.9], [4.6, 3.4], [5.1, 5.1]])
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(way, axis=0).T))]
    N = 112
    pos = lambda q: (np.interp(q, seg, way[:, 0]), np.interp(q, seg, way[:, 1]))
    mp = []
    fr = []
    a = 0
    px, py = pos(0)
    th = pi / 2
    sc = 95
    oy = 25
    for k in range(N):
        x, y = pos(seg[-1] * min(1, k / (N - 20)))
        nx, ny = pos(min(seg[-1], seg[-1] * min(1, k / (N - 20)) + 0.12))
        if math.hypot(nx - x, ny - y) > 1e-3:
            t = math.atan2(ny - y, nx - x)
            th += 0.25 * ((t - th + pi) % (2 * pi) - pi)
        c = Cv(W, H)
        c.rrect(1, 1, 608, H - 2, 18, fill=LT)
        c.rrect(632, 1, 607, H - 2, 18, fill=(0.11, 0.15, 0.20))
        hits = []
        for j in range(48):
            aa = a + j * 2 * pi / 48 * 0.42
            d = cast(x, y, aa)
            if d < 3.5:
                r = d + rng.normal(0, 0.018)
                hits.append((x + r * math.cos(aa), y + r * math.sin(aa), d, aa))
            else:
                hits.append((x + 3.5 * math.cos(aa), y + 3.5 * math.sin(aa), 99, aa))
        a += 2 * pi * 0.42
        T = lambda X, Y, o=18: (o + X * sc, oy + Y * sc)
        for hx, hy, d, aa in hits:
            c.line([T(x, y), T(hx, hy)], SENSE, 2, 0.55 if d < 90 else 0.15)
        for p, q in walls:
            c.line([T(*p), T(*q)], INK, 7)
        for hx, hy, d, aa in hits:
            if d < 90:
                c.circ(*T(hx, hy), 5, fill=ACT)
                mp.append((hx, hy))
        c.bot(*T(x, y), th, 22)
        for i, (hx, hy) in enumerate(mp):
            c.circ(*T(hx, hy, 650), 2.6, fill=(0.35, 0.88, 0.88), a=0.8)
        c.bot(*T(x, y, 650), th, 16, body=WHITE)
        c.text(30, H - 10, 'The room', 24, GRY, True) if False else None
        fr.append(c.arr())
    write_gif(fr, G + 'A1_topic2_scanner.gif', 13, 48, dither='none', hold_last=10)
# ---------- 4. open vs closed loop

# FIGURE A1_slide27_topic2_openclosed.gif
#        A1, slide 27 "Looking while moving beats careful planning" | topic A1.2 Sense, think, act | book: Figure 1.6 (page 10)
#        only this one: python3 A1/A1_animations_2d.py openclosed
if do('openclosed'):
    W, H = 1240, 620
    N = 150
    T = 20.0
    sc = 265
    v = 0.2
    Lw = 0.16
    mis = 0.03
    dt = T / N / 10

    def sim(fb):
        x = y = th = 0
        out = []
        for k in range(N * 10):
            w = (-6 * y - 3.2 * th) * 0.35 if fb else 0
            w = max(-1.2, min(1.2, w))
            vr = (v + w * Lw / 2) * (1 + mis)
            vl = v - w * Lw / 2
            vv = (vr + vl) / 2
            ww = (vr - vl) / Lw
            x += vv * math.cos(th) * dt
            y += vv * math.sin(th) * dt
            th += ww * dt
            out.append((x, y, th))
        return out[9::10]

    O, CL = sim(False), sim(True)
    print('open end', [round(q, 3) for q in O[-1]], 'closed end', [round(q, 3) for q in CL[-1]], 'max closed dev', max(abs(p[1]) for p in CL))
    fr = []
    for k in range(N):
        c = Cv(W, H)
        for oy, h, base, tr, t, sub, col in (
            (0, 412, 350, O, 'Open loop', 'commands only, never looks', ACT),
            (428, H - 428, 540, CL, 'Closed loop', 'measures its error and corrects', SENSE),
        ):
            c.rrect(1, oy + 1, W - 2, h - 2, 18, fill=LT)
            X = lambda p: (110 + p[0] * sc, base - p[1] * sc * 0.62)
            c.line([(110, base), (110 + 4 * sc, base)], GRY, 3, dash=[4, 12])
            c.rrect(110 + 4 * sc - 6, base - 30, 12, 60, 5, fill=GRN)
            pts = [X(p) for p in tr[: k + 1]]
            c.line(pts if len(pts) > 1 else pts * 2, col, 6, 0.6)
            p = tr[k]
            px, py = X(p)
            c.bot(px, py, -math.atan2(math.sin(p[2]) * 0.62, math.cos(p[2])), 26)
            c.text(28, oy + 44, t, 36, INK, True)
            c.text(28, oy + 78, sub, 29, GRY)
        e = O[k][1]
        c.text(W - 34, 48, f'off the line: {abs(e):.2f} m', 34, ACT, True, 'r')
        c.text(W - 34, 476, f'off the line: {abs(CL[k][1]):.2f} m', 34, SENSE, True, 'r')
        fr.append(c.arr())
    write_gif(fr, G + 'A1_slide27_topic2_openclosed.gif', 20, 96, dither='none', hold_last=24)
# ---------- 5. odometry cloud

# FIGURE A1_slide32_topic3_cloud.gif
#        A1, slide 32 "Noise: small errors grow while you are not looking" | topic A1.3 Why robots are hard | book: Figure 1.7 (page 11)
#        only this one: python3 A1/A1_animations_2d.py cloud
if do('cloud'):
    W, H = 1240, 560
    M = 260
    N = 130
    sc = 112
    D = 10.0
    X0 = 70
    Y0 = 280
    step = D / N
    r = np.random.default_rng(2)
    x = np.zeros(M)
    y = np.zeros(M)
    bias = r.normal(0, math.radians(0.55), M)
    th = np.zeros(M)
    fr = []
    for k in range(N):
        th += bias * step + r.normal(0, math.radians(2.1), M) * math.sqrt(step)
        ds = step * (1 + r.normal(0, 0.05, M))
        x += ds * np.cos(th)
        y += ds * np.sin(th)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.line([(X0, Y0), (X0 + D * sc, Y0)], GRY, 3, dash=[4, 12])
        for m in range(0, 11, 2):
            c.line([(X0 + m * sc, H - 46), (X0 + m * sc, H - 36)], GRY, 2)
            c.text(X0 + m * sc, H - 14, f'{m} m', 28, GRY, False, 'c')
        for i in range(M):
            c.circ(X0 + x[i] * sc, Y0 - y[i] * sc, 3.4, fill=ACT, a=0.5)
        tx = (k + 1) * step
        c.bot(X0 + tx * sc, Y0, 0, 20)
        sd = y.std()
        c.text(30, 50, f'driven {tx:.1f} m', 36, INK, True)
        c.text(30, 90, f'sideways spread (1 sigma): {100*sd:.0f} cm', 31, ACT, True)
        fr.append(c.arr())
    print('cloud final std', y.std())
    write_gif(fr, G + 'A1_slide32_topic3_cloud.gif', 20, 64, dither='none', hold_last=26)
# ---------- 6. delay

# FIGURE A1_slide33_topic3_delay.gif
#        A1, slide 33 "Delay: a late correction is a wrong correction" | topic A1.3 Why robots are hard | book: Figure 1.8 (page 11)
#        only this one: python3 A1/A1_animations_2d.py delay
if do('delay'):
    W, H = 1240, 640
    K = 2.0
    dt = 0.01
    T = 9.0
    N = 150
    res = []
    for tau in (0, 0.3, 0.9):
        d = int(tau / dt)
        x = [0.0] * (d + 1)
        for k in range(int(T / dt)):
            x.append(x[-1] + dt * K * (1 - x[-1 - d]))
        res.append(np.array(x[d:]))
        print('tau', tau, 'K tau', K * tau, 'peak %.2f' % res[-1].max(), 'end %.2f' % res[-1][-1])
    cols = [GRN, AMB, ACT]
    names = ['no delay', '0.3 s delay', '0.9 s delay']
    notes = ['settles smoothly', 'overshoots, then settles', 'oscillates, and it grows']
    fr = []
    for k in range(N):
        c = Cv(W, H)
        i = int(T / dt * k / N)
        for j in range(3):
            oy = j * 214
            c.rrect(1, oy + 1, W - 2, 208, 18, fill=LT)
            c.text(26, oy + 44, names[j], 35, INK, True)
            c.text(26, oy + 80, notes[j], 29, GRY)
            X = lambda z: 90 + z * 195
            c.line([(40, oy + 170), (560, oy + 170)], LINE, 6)
            c.line([(X(1), oy + 112), (X(1), oy + 184)], GRN, 5)
            z = res[j][i]
            zz = max(-0.3, min(2.35, z))
            prev = res[j][max(0, i - 3)]
            c.bot(X(zz), oy + 148, 0 if z >= prev - 1e-6 else pi, 24)
            gx = lambda t: 610 + t / T * 590
            gy = lambda z: oy + 150 - z * 72
            c.c.save()
            c.c.rectangle(600, oy + 6, 632, 196)
            c.c.clip()
            c.line([(610, gy(0)), (1200, gy(0))], LINE, 2)
            c.line([(610, gy(1)), (1200, gy(1))], GRN, 3, dash=[4, 10])
            pts = [(gx(q * dt), gy(res[j][q])) for q in range(0, i + 1, 4)]
            c.line(pts if len(pts) > 1 else pts * 2, cols[j], 6)
            c.c.restore()
        fr.append(c.arr())
    write_gif(fr, G + 'A1_slide33_topic3_delay.gif', 20, 96, dither='none', hold_last=20)
