"""New and redrawn drawings of lecture A1 (revision of December 2026).

    python3 A1/A1_new_figures_2d.py            all
    python3 A1/A1_new_figures_2d.py rule spot  only these

Every motion is computed from the wheel speeds or from the equation on the slide; nothing is drawn by hand."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math

import cv2
import numpy as np
from cv import *
from gif import write_gif

G, A = ROOT + '/animations/', ROOT + '/pictures/'
which = sys.argv[1:]
do = lambda n: not which or n in which
pi, rad = math.pi, math.radians
R, L = 0.033, 0.160  # TurtleBot3 Burger: wheel radius, distance between the wheels (m)


def png(c, name):
    a = c if isinstance(c, np.ndarray) else c.arr()
    cv2.imwrite(A + name, a[..., ::-1])
    print(name, a.shape[1], 'x', a.shape[0])


# FIGURE A1_topic2_loop.gif
#        A1, "Sense, think, act, and again" | topic A1.2 | book: Figure sense, think, act
if do('loop'):
    W, H = 1240, 700
    cx, cy, Q = 620, 350, 235
    N = 112
    nodes = [
        ('WORLD', -pi / 2, INK, ['The robot has moved.', 'The box is closer.']),
        ('SENSE', 0, SENSE, ['How far', 'is the box?']),
        ('THINK', pi / 2, THINK, ['Closer than', 'half a metre?']),
        ('ACT', pi, ACT, ['Turn', 'the wheels']),
    ]
    fr = []
    for k in range(N):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        ph = (k / N * 4) % 4
        c.circ(cx, cy, Q, stroke=LINE, w=16)
        a0 = -pi / 2 + ph * pi / 2
        for j in range(26):
            a = a0 - j * 0.022
            c.circ(cx + Q * math.cos(a), cy + Q * math.sin(a), 12 * (1 - j / 30), fill=AMB, a=(1 - j / 26) ** 1.5)
        for i in range(4):
            a = -pi / 2 + (i + 0.5) * pi / 2
            c.c.save()
            c.c.translate(cx + Q * math.cos(a), cy + Q * math.sin(a))
            c.c.rotate(a + pi / 2)
            c.line([(-9, -13), (9, 0), (-9, 13)], GRY, 5)
            c.c.restore()
        for i, (n, a, col, sub) in enumerate(nodes):
            x, y = cx + Q * math.cos(a), cy + Q * math.sin(a)
            g = max(0, 1 - abs((ph - i + 2) % 4 - 2) * 2.0)
            r = 80 + 8 * g
            if g > 0:
                c.circ(x, y, r + 14 * g, fill=col, a=0.22 * g)
            c.circ(x, y, r, fill=col, stroke=WHITE, w=7)
            c.text(x, y + 12, n, 35, WHITE, True, 'c')
            tx, al = (x + 118, 'l') if n != 'ACT' else (x - 118, 'r')
            up = {'WORLD': -26, 'THINK': 14}.get(n, -6)  # keeps the words off the ring
            for q, t in enumerate(sub):
                c.text(tx, y + up + q * 38, t, 32, INK, False, al)
        c.text(cx, cy - 8, 'one round', 40, INK, True, 'c')
        c.text(cx, cy + 34, 'about 16 a second', 31, GRY, False, 'c')
        fr.append(c.arr())
    write_gif(fr, G + 'A1_topic2_loop.gif', 20, 128, dither='none')

# FIGURE A1_topic2_rule.gif
#        A1, "One rule drives the robot" | topic A1.2 | book: Figure one rule
if do('rule'):
    W, H, S = 1240, 660, 330  # S: pixels per metre
    BX, BY = W / S, (H - 84) / S  # the room in metres; the strip on top shows the numbers
    boxes = [(1.95, 0.55), (0.62, 1.38), (3.15, 1.20)]
    segs = [((0, 0), (BX, 0)), ((BX, 0), (BX, BY)), ((BX, BY), (0, BY)), ((0, BY), (0, 0))]
    for x, y in boxes:
        p = [(x - 0.15, y - 0.15), (x + 0.15, y - 0.15), (x + 0.15, y + 0.15), (x - 0.15, y + 0.15)]
        segs += [(p[i], p[(i + 1) % 4]) for i in range(4)]
    P = np.array([[*a, *b] for a, b in segs])

    def cast(x, y, a):
        dx, dy = math.cos(a), math.sin(a)
        x1, y1, x2, y2 = P.T
        ex, ey = x2 - x1, y2 - y1
        det = dx * ey - dy * ex
        det = np.where(abs(det) < 1e-9, 1e-9, det)
        t = ((x1 - x) * ey - (y1 - y) * ex) / det
        u = ((x1 - x) * dy - (y1 - y) * dx) / det
        return np.where((t > 1e-6) & (u >= 0) & (u <= 1), t, 99).min()

    x, y, th = 0.45, 0.50, rad(6)
    fr, tr, near = [], [], 9
    N, sub = 210, 4  # one frame = 4 rounds of the loop = 0.256 s
    for k in range(N):
        for _ in range(sub):
            scan = [cast(x, y, th + rad(d)) for d in range(-20, 20)]
            ahead = min(scan)
            l, r = (1.5, -1.5) if ahead < 0.5 else (4.0, 4.0)  # the rule of the exercise
            v, w = R * (l + r) / 2, -R * (r - l) / L  # y of the screen points down
            th += w * 0.064
            x += v * math.cos(th) * 0.064
            y += v * math.sin(th) * 0.064
            near = min(near, min(max(abs(x - a) - 0.15, abs(y - b) - 0.15) for a, b in boxes), x, y, BX - x, BY - y)
        tr.append((x, y))
        turn = ahead < 0.5
        col = ACT if turn else SENSE
        c = Cv(W, H)
        T = lambda X, Y: (X * S, 84 + Y * S)
        c.rrect(1, 85, W - 2, H - 86, 10, fill=LT, stroke=INK, lw=6)
        for a, b in boxes:
            c.rrect(*T(a - 0.15, b - 0.15), 0.3 * S, 0.3 * S, 8, fill=(0.72, 0.56, 0.38))
        c.line([T(*p) for p in tr] if k else [T(*tr[0])] * 2, GRY, 4, 0.55)
        fan = [T(x, y)] + [T(x + d * math.cos(th + rad(q)), y + d * math.sin(th + rad(q))) for q, d in zip(range(-20, 20), scan)]
        c.line(fan, col, 2, 0.28, close=True, fill=col)
        c.bot(*T(x, y), th, 34)
        c.text(6, 56, f'Nearest thing ahead: {ahead:.2f} m', 40, INK, True)
        c.text(W - 6, 56, 'closer than 0.50 m: turn' if turn else 'free: drive', 40, col, True, 'r')
        fr.append(c.arr())
    print('rule: smallest distance of the robot centre to anything %.2f m, driven %.1f m' % (near, sum(math.dist(a, b) for a, b in zip(tr, tr[1:]))))
    write_gif(fr, G + 'A1_topic2_rule.gif', 20, 96, dither='none')
    cv2.imwrite('/tmp/robotics/A1/rule.png', np.vstack([fr[i] for i in (0, 60, 120)])[..., ::-1])

# FIGURE A1_topic2_wheels.gif
#        A1, "Two wheels are enough to go anywhere on a floor" | topic A1.2 | book: Figure two wheels
if do('wheels'):
    W, H, pw = 1240, 640, 400
    N = 96
    cases = [
        ('left 4, right 4', 'straight ahead', 4, 4, (200, 540, -pi / 2)),
        ('left 4, right 5', 'a curve to the left', 4, 5, (250, 540, -pi / 2)),
        ('left 1.5, right −1.5', 'turns on the spot', 1.5, -1.5, (200, 350, -pi / 2)),
    ]
    S, tf = 560, 3.6 / N  # pixels per metre; every panel shows the same 3.6 s
    fr = []
    st = [list(c[4]) for c in cases]
    trs = [[tuple(q[:2])] for q in st]
    for k in range(N):
        c = Cv(W, H)
        for i, (t1, t2, l, r, s0) in enumerate(cases):
            ox = i * 420
            v, w = R * (l + r) / 2, R * (r - l) / L
            q = st[i]
            if k:
                q[2] -= w * tf
                q[0] += v * math.cos(q[2]) * tf * S
                q[1] += v * math.sin(q[2]) * tf * S
                trs[i].append(tuple(q[:2]))
            c.c.save()
            c.c.translate(ox, 0)
            c.rrect(1, 1, pw - 2, H - 2, 18, fill=LT)
            c.text(24, 48, t1, 38, INK, True)
            c.text(24, 88, t2, 32, GRY)
            c.line(trs[i] if len(trs[i]) > 1 else trs[i] * 2, GRY, 5, 0.5)
            rr = 52
            c.bot(q[0], q[1], q[2], rr)
            for sd, sp in ((-1, l), (1, r)):  # arrows beside the wheels, length = speed of the wheel
                px = q[0] - sd * math.sin(q[2]) * rr * 1.32
                py = q[1] + sd * math.cos(q[2]) * rr * 1.32
                n = sp * 17 + math.copysign(14, sp)
                c.arrow(px, py, px + n * math.cos(q[2]), py + n * math.sin(q[2]), ACT, 7, 20)
            c.c.restore()
        fr.append(c.arr())
    write_gif(fr, G + 'A1_topic2_wheels.gif', 20, 96, dither='none', hold_last=16)

# FIGURE A1_topic2_blind_spot.gif
#        A1, "Feedback cannot repair everything" | topic A1.2 | book: Figure what a level scanner misses
if do('spot'):
    from mjr import Robot  # only for this figure
    import A1_turtlebot_model as tb3

    r = tb3.robot(620, 620, 2, 24)
    r.view([0, 0, 0.096], 0.62, 90, 0)
    im = r.frame()
    r.r.close()
    ys, xs = np.where(im[..., 3] > 40)
    im = im[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    S = 860  # pixels per metre
    k0 = 0.192 * S / im.shape[0]
    spr = cv2.resize(im, None, fx=k0, fy=k0, interpolation=cv2.INTER_AREA)
    hh, ww = spr.shape[:2]
    pad = 260
    big = np.zeros((2 * pad, 2 * pad, 4), np.float32)
    big[pad - hh : pad, pad - ww // 2 : pad - ww // 2 + ww] = spr  # the contact point with the floor is in the middle
    big[..., :3] *= big[..., 3:] / 255  # premultiplied, for a clean edge after the rotation

    def put(a, x, y, ang=0, clip=None):
        M = cv2.getRotationMatrix2D((pad, pad), -math.degrees(ang), 1)
        M[:, 2] += [x - int(x), y - int(y)]
        q = cv2.warpAffine(big, M, (2 * pad, 2 * pad), flags=cv2.INTER_LINEAR)
        x0, y0 = int(x) - pad, int(y) - pad
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(a.shape[1], x0 + 2 * pad), min(a.shape[0], y0 + 2 * pad)
        if clip:
            Y0, Y1 = max(Y0, clip[0]), min(Y1, clip[1])
        if X1 <= X0 or Y1 <= Y0:
            return a
        p = q[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0]
        a[Y0:Y1, X0:X1] = np.clip(a[Y0:Y1, X0:X1] * (1 - p[..., 3:] / 255) + p[..., :3], 0, 255).astype(np.uint8)
        return a

    W, H, ph = 1240, 690, 338
    N = 120
    fr = []
    WALL = (0.72, 0.56, 0.38)
    for k in range(N):
        t = k / N
        c = Cv(W, H)
        for i, oy in enumerate((0, H - ph)):
            c.c.save()
            c.c.translate(0, oy)
            c.rrect(1, 1, W - 2, ph - 2, 18, fill=LT)
            c.c.rectangle(0, 0, W, ph)
            c.c.clip()
            fl = 262 if i == 0 else 236
            edge = W if i == 0 else 800
            c.line([(0, fl), (edge, fl), (edge, ph + 9), (0, ph + 9)], LINE, 1, fill=LINE, close=True)
            c.line([(0, fl), (edge, fl)] + ([(edge, ph)] if i else []), INK, 5)
            c.c.restore()
        # upper picture: the box is in the beam, the robot stops 0.25 m in front of it
        xb = 930
        stop = xb - 0.25 * S
        x = min(stop, 120 + (stop - 120) * t / 0.62)
        c.rrect(xb, 262 - 0.25 * S, 0.3 * S, 0.25 * S, 8, fill=WALL)
        yb = 262 - 0.182 * S
        c.line([(x + 6, yb), (xb, yb)], SENSE, 6, 0.9)
        c.circ(xb, yb, 10, fill=SENSE)
        c.text(24, 46, 'A box', 38, INK, True)
        c.text(126, 46, 'the beam hits it: the robot stops', 33, GRY)
        c.text((x + xb) / 2 if t < 0.55 else (x + 60 + xb) / 2, yb - 16, f'{(xb - x) / S:.2f} m', 33, SENSE, True, 'c')
        # lower picture: the floor ends under the beam
        o2, f2, e2 = H - ph, H - ph + 236, 800
        xw = 120 + (e2 + 6 - 120) * min(1, t / 0.62)  # the wheel arrives at the edge
        fall = max(0, (t - 0.62) / 0.26)
        ang = min(1.25, 1.25 * fall**1.6)
        dy = 16 * min(1, fall * 2) + (0 if fall < 0.45 else 330 * (fall - 0.45) ** 2)
        yb2 = f2 - 0.182 * S
        if fall == 0:
            c.line([(xw + 6, yb2), (W, yb2)], SENSE, 6, 0.9)
        c.text(24, o2 + 46, 'A step down', 38, INK, True)
        c.text(234, o2 + 46, 'the beam meets nothing: “free”' if fall == 0 else 'too late', 33, GRY if fall == 0 else ACT)
        a = c.arr()
        a = put(a, x, 262)
        a = put(a, xw + 42 * min(1, fall), f2 + dy, ang, clip=(o2 + 2, H - 4))
        fr.append(a)
    k0 = int(0.745 * N)  # the still for print: the robot is falling
    write_gif(fr[k0:] + fr[:k0], G + 'A1_topic2_blind_spot.gif', 20, 128, dither='none', hold_first=16)

# FIGURE A1_topic3_spread.gif
#        A1, "Noise: small errors add up" | topic A1.3 | book: Figure 260 robots
#        the same model as in A1_numbers.py: every robot has a small constant drift, and every metre adds a random turn
if do('spread'):
    W, H, M, N, D = 1240, 560, 260, 130, 10.0
    sc, X0, Y0, step = 112, 70, 300, 10.0 / 130
    r = np.random.default_rng(2)
    x, y, th = np.zeros(M), np.zeros(M), np.zeros(M)
    bias = r.normal(0, rad(0.55), M)
    fr = []
    for k in range(N):
        th += bias * step + r.normal(0, rad(2.1), M) * math.sqrt(step)
        ds = step * (1 + r.normal(0, 0.05, M))
        x += ds * np.cos(th)
        y += ds * np.sin(th)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.line([(X0, Y0), (X0 + D * sc, Y0)], GRY, 3, dash=[4, 12])
        for m in range(0, 11, 2):
            c.line([(X0 + m * sc, H - 50), (X0 + m * sc, H - 40)], GRY, 2)
            c.text(X0 + m * sc, H - 14, f'{m} m', 30, GRY, False, 'c')
        for i in range(M):
            c.circ(X0 + x[i] * sc, Y0 - y[i] * sc, 4, fill=ACT, a=0.5)
        tx = (k + 1) * step
        c.bot(X0 + tx * sc, Y0, 0, 22)
        half = np.median(abs(y))
        c.text(30, 52, f'After {tx:.0f} m' if tx >= 1 else 'Start', 38, INK, True)
        c.text(30, 94, f'every second robot is more than {100 * half:.0f} cm off the line', 32, ACT, True)
        fr.append(c.arr())
    print('spread: median %.2f m, standard deviation %.2f m, widest pair %.1f m' % (half, y.std(), y.max() - y.min()))
    write_gif(fr, G + 'A1_topic3_spread.gif', 20, 64, dither='none', hold_last=30)

# FIGURE A1_topic3_one_degree.png
#        A1, "One degree is enough to miss the door" | topic A1.3 | book: Figure one degree
if do('degree'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    S, x0, y0 = 104, 60, 150  # 104 pixels per metre: drawn to scale
    g = x0 + 10 * S
    e = 10 * S * math.tan(rad(1))
    wall = lambda c, X, Y, k: [c.rrect(X, Y - k * 260, 0.09 * S * k, k * (260 - 0.15 * S), 1, fill=INK), c.rrect(X, Y + k * 0.15 * S, 0.09 * S * k, k * 260, 1, fill=INK)]
    c.c.save()
    c.c.rectangle(0, 100, W, 100)
    c.c.clip()
    wall(c, g, y0, 1)
    c.c.restore()
    c.line([(x0, y0), (g, y0)], GRY, 3, dash=[4, 12])
    c.line([(x0, y0), (g, y0 + e)], ACT, 4)
    c.bot(x0, y0, rad(1), 11)
    c.bot(g - 6, y0 + e, rad(1), 11)
    c.text(x0 - 10, 56, 'The robot points 1° too far to the right', 36, INK, True)
    c.text((x0 + g) / 2, y0 - 22, '10 m, drawn to scale', 30, GRY, False, 'c')
    # the end of the way, five times larger
    k, cx, cy, q = 5, 905, 385, 160
    c.line([(g - 12, y0 + e + 14), (cx + 60, cy - q + 14)], GRY, 2)
    c.circ(cx, cy, q, fill=WHITE)
    c.c.save()
    c.c.new_sub_path()
    c.c.arc(cx, cy, q, 0, 2 * pi)
    c.c.clip()
    yc = cy - 30
    wall(c, cx + 40, yc, k)
    c.line([(cx - 200, yc), (cx + 40, yc)], GRY, 4, dash=[6, 14])
    c.line([(cx - 200, yc + k * e - 200 * math.tan(rad(1))), (cx - 14, yc + k * e)], ACT, 6)
    c.bot(cx - 14, yc + k * e, rad(1), 11 * k)
    c.c.restore()
    c.circ(cx, cy, q, stroke=GRY, w=4)
    c.text(cx - q - 30, cy - 20, '17 cm', 60, ACT, True, 'r')
    c.text(cx - q - 30, cy + 24, 'beside the middle of the door', 32, INK, False, 'r')
    c.text(cx - q - 30, cy + 64, '(door for a small robot, 30 cm wide)', 30, GRY, False, 'r')
    png(c, 'A1_topic3_one_degree.png')

# FIGURE A1_topic3_delay.gif
#        A1, "Delay: old data make a robot swing" | topic A1.3 | book: Figure delay
#        dx/dt = K (target - x(t - delay)), K = 2 per second
if do('delay'):
    W, H, K, dt, T, N = 1240, 660, 2.0, 0.001, 6.0, 150
    LO, HI = -0.75, 3.1  # one scale for all robots and curves; the largest swing fits (from -0.57 to 2.90)
    rows = [(0, 'Fresh data', 'arrives and stops', GRN), (0.3, 'Data 0.3 s old', 'goes too far, comes back', (0.80, 0.52, 0.08)), (0.9, 'Data 0.9 s old', 'swings more and more', ACT)]
    res = []
    for tau, *_ in rows:
        d = int(round(tau / dt))
        x = [0.0] * (d + 1)
        for k in range(int(T / dt)):
            x.append(x[-1] + dt * K * (1 - x[-1 - d]))
        res.append(np.array(x[d:]))
        print('delay %.1f s: from %.2f to %.2f' % (tau, res[-1].min(), res[-1].max()))
    fr = []
    for k in range(N):
        c = Cv(W, H)
        i = int(T / dt * k / N)
        for j, (tau, t1, t2, col) in enumerate(rows):
            oy = j * 222
            c.rrect(1, oy + 1, W - 2, 214, 18, fill=LT)
            c.text(26, oy + 46, t1, 36, INK, True)
            c.text(26, oy + 84, t2, 31, col, True)
            X = lambda z: 62 + (z - LO) / (HI - LO) * 500
            c.line([(40, oy + 176), (580, oy + 176)], LINE, 6)
            c.line([(X(1), oy + 112), (X(1), oy + 192)], GRN, 6)
            z = res[j]
            c.bot(X(z[i]), oy + 154, 0 if z[i] >= z[max(0, i - 30)] - 1e-6 else pi, 25)
            gx, gy = lambda t: 640 + t / T * 570, lambda q: oy + 200 - (q - LO) / (HI - LO) * 186
            c.line([(640, gy(1)), (1210, gy(1))], GRN, 3, dash=[4, 10])
            pts = [(gx(q * dt), gy(z[q])) for q in range(0, i + 1, 40)]
            c.line(pts if len(pts) > 1 else pts * 2, col, 6)
        fr.append(c.arr())
    write_gif(fr, G + 'A1_topic3_delay.gif', 20, 96, dither='none', hold_last=20)

# FIGURE A1_topic3_driven_blind.png
#        A1, "How far does it drive before it reacts?" | topic A1.3 | book: Figure driven blind
if do('blind'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    t = 0.143
    S = 880 / (50 / 3.6 * t)  # pixels per metre
    for i, (n, v, vt) in enumerate((('Small robot', 0.22, '0.22 m/s'), ('Warehouse robot', 1.5, '1.5 m/s'), ('Drone', 5, '5 m/s'), ('Car', 50 / 3.6, '50 km/h'))):
        y = 58 + i * 145
        c.text(28, y, n, 36, INK, True)
        c.text(330, y, vt, 32, GRY)
        d = v * t
        c.rrect(28, y + 20, max(d * S, 14), 50, 7, fill=ACT)
        c.text(28 + max(d * S, 14) + 18, y + 58, f'{100 * d:.0f} cm' if d < 1 else f'{d:.1f} m', 40, ACT, True)
    png(c, 'A1_topic3_driven_blind.png')

# FIGURE A1_topic3_thousand_picks.png
#        A1, "Rare events: 99% is ten failures a day" | topic A1.3 | book: Figure 1,000 attempts
if do('thousand'):
    W, H = 1240, 540
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    bad = set(np.random.default_rng(7).choice(1000, 10, replace=False))
    for i in range(1000):
        x, y = 37 + (i % 50) * 23.8, 38 + (i // 50) * 24.4
        c.circ(x, y, 11 if i in bad else 7, fill=ACT if i in bad else (0.62, 0.68, 0.73))
    png(c, 'A1_topic3_thousand_picks.png')

# FIGURE A1_G8_friction.png
#        A1, Go deeper A1.G8 "Friction decides whether the box stays in the hand" | book: Figure friction
if do('friction'):
    W, H = 900, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    cx, y0, y1 = 450, 170, 470
    c.rrect(cx - 95, y0, 190, y1 - y0, 10, fill=(0.95, 0.72, 0.36))
    for s in (-1, 1):  # finger, squeezing force (orange), friction force on the box (green)
        c.rrect(cx + s * 125 - 30, y0 - 90, 60, 330, 12, fill=INK)
        c.arrow(cx + s * 330, 330, cx + s * 165, 330, ACT, 9, 30)
        c.text(cx + s * 262, 308, 'F', 44, ACT, True, 'c')
        c.arrow(cx + s * 74, 330, cx + s * 74, 190, GRN, 9, 30)
    c.text(cx + 172, 220, 'at most μF', 36, GRN, True)
    c.text(cx - 172, 220, 'at most μF', 36, GRN, True, 'r')
    c.arrow(cx, 400, cx, 580, INK, 9, 30)
    c.text(cx + 26, 566, 'weight m g', 40, INK, True)
    png(c, 'A1_G8_friction.png')

# FIGURE A1_G4_window.png
#        A1, Go deeper A1.G4 "Look as wide as the robot is" | book: Figure windowpic
if do('window'):
    W, H, S = 1240, 640, 1050  # S: pixels per metre
    side, near, turn = 0.08, 0.19, 0.20  # the corner of the box: 8 cm beside the middle, 19 cm ahead; the robot turns at 20 cm
    beam = side / math.sin(rad(19.5))  # the outermost of the 40 rays, 19.5 degrees to the side, is the first one that meets the box
    c = Cv(W, H)
    for ox, head, col, d in ((0, 'Slice of 40 degrees', ACT, beam), (630, '12 cm to each side', GRN, near)):
        c.rrect(ox + 1, 1, 608, H - 2, 18, fill=LT)
        x, y = ox + 305, 530
        top = y - 0.355 * S
        w = 0.355 * math.tan(rad(20)) * S
        shape = [(x, y), (x - w, top), (x + w, top)] if ox == 0 else [(x - 0.12 * S, y), (x - 0.12 * S, top), (x + 0.12 * S, top), (x + 0.12 * S, y)]
        c.line(shape, SENSE, 2, 0.30, close=True, fill=SENSE)
        for s in (-1, 1):  # the way of the robot, 18 cm wide
            c.line([(x + s * 0.09 * S, y), (x + s * 0.09 * S, top)], INK, 3, 0.6, dash=[4, 12])
        c.rrect(x + side * S, y - near * S - 0.12 * S, 0.17 * S, 0.12 * S, 4, fill=(0.72, 0.56, 0.38))
        c.bot(x, y, -pi / 2, 0.0826 * S)  # with its wheels 18 cm wide
        c.text(ox + 28, 56, head, 40, INK, True)
        c.text(ox + 28, 104, f'nearest thing: {d:.2f} m, ' + ('turn' if d < turn else 'drive on'), 36, col, True)
    png(c, 'A1_G4_window.png')
