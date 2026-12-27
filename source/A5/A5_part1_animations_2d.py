import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
YL = (0.95, 0.66, 0.23)
GR = (0.55, 0.63, 0.70)
G9 = 9.81


def glow(c, p, r, col):
    c.circ(*p, r * 2.1, fill=col, a=0.16)
    c.circ(*p, r * 1.5, fill=col, a=0.22)
    c.circ(*p, r, fill=col)


def spring(c, a, b, n, w, col, lw=4):
    a = np.array(a, float)
    b = np.array(b, float)
    v = b - a
    L = np.hypot(*v)
    u = v / L
    p = np.array([-u[1], u[0]])
    c.line([tuple(a)] + [tuple(a + v * (0.12 + 0.76 * i / (2 * n)) + p * (w if i % 2 else -w)) for i in range(2 * n + 1)] + [tuple(b)], col, lw)


def com(c, p, r=15):
    k = c.c
    c.circ(*p, r, fill=WHITE)
    for i in range(2):
        k.move_to(*p)
        k.arc(p[0], p[1], r, i * pi, i * pi + pi / 2)
        k.close_path()
        c.col(INK)
        k.fill()
    c.circ(*p, r, stroke=INK, w=3)


class Rob:
    """side view of the tall-load robot, px per metre s, pivot front wheel contact"""

    def __init__(R, s, h):
        R.s, R.h = s, h

    def draw(R, c, x, y, tilt=0, body=SENSE, mast=GRY, load=ACT, dark=False, cm=True):
        k = c.c
        s = R.s
        k.save()
        k.translate(x + 0.15 * s, y)
        k.rotate(tilt)
        k.translate(-0.15 * s, 0)
        wc = (0.13, 0.19, 0.24) if not dark else (0.80, 0.84, 0.88)
        c.rrect(-0.012 * s, -(R.h + 0.12) * s, 0.024 * s, (R.h) * s, 3, fill=mast)
        c.rrect(-0.10 * s, -(R.h + 0.09) * s, 0.20 * s, 0.18 * s, 6, fill=load)
        c.rrect(-0.20 * s, -0.155 * s, 0.40 * s, 0.10 * s, 8, fill=body)
        for w in (-0.15, 0.15):
            c.circ(w * s, -0.06 * s, 0.06 * s, fill=wc)
            c.circ(w * s, -0.06 * s, 0.022 * s, fill=YL)
        H = (1 + 0.12 + 5 * R.h) / 17
        if cm:
            com(c, (0, -H * s), 0.034 * s)
        p = k.user_to_device(0, -H * s)
        k.restore()
        return p, H


# FIGURE A5_part1_slide04_topic1_opener.gif
#        A5, part 1, slide 5 "Where does all the weight go?" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_2d.py o1
if do('o1'):
    N = 100
    S = 900
    fr = []
    R = Rob(560, 0.8)
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        H = R.draw(Cv(8, 8), 0, 0)[1]
        lim = math.atan(0.15 / H)
        a = lim * 1.0 * (0.5 - 0.5 * c_(2 * pi * u)) * 0.93 * (1 if 1 else 0)
        x, y = 450, 740
        c.line([(120, y), (780, y)], GR, 5, 0.7)
        p, _ = R.draw(c, x, y, a, body=T_, mast=(0.62, 0.67, 0.72), load=O_, dark=True)
        f = x + 0.15 * 560
        ok = p[0] < f
        k_ = (f - p[0]) / (0.15 * 560)
        col = T_ if k_ > 0.35 else YL if k_ > 0.12 else O_
        c.line([p, (p[0], y + 26)], col, 5, 1, [12, 10])
        c.line([(x - 0.15 * 560 * c_(a), y + 34), (f, y + 34)], col, 10)
        glow(c, (p[0], y + 34), 12, col)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part1_slide04_topic1_opener.gif', 18, 64, dither='none')

# FIGURE A5_part1_slide14_topic2_opener.gif
#        A5, part 1, slide 33 "What is a robot made of?" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_2d.py o2
if do('o2'):
    S = 900
    N = 96
    fr = []
    L = 44

    def gear(n=9, r0=0.62, r1=0.82):
        a = np.linspace(0, 2 * pi, 360, endpoint=False)
        r = np.where(np.abs(((a * n / (2 * pi)) % 1) - 0.5) < 0.27, r1, r0)
        r = np.convolve(np.r_[r[-6:], r, r[:6]], np.ones(9) / 9, 'same')[6:-6]
        return a, r

    a, r = gear()
    th = 0
    P = lambda x, y, z, rot: (450 + 330 * (x * c_(rot) - y * s_(rot)), 590 + 330 * 0.46 * (x * s_(rot) + y * c_(rot)) - z * 6.4)
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        rot = 0.35 * s_(2 * pi * u)
        n = int(L * min(1, u / 0.80)) + 1
        ex = u < 0.80
        c.line([P(-1.15, -1.15, -2, 0), P(1.15, -1.15, -2, 0), P(1.15, 1.15, -2, 0), P(-1.15, 1.15, -2, 0)], GR, 3, 0.7, close=True, fill=(0.17, 0.24, 0.30))
        for l in range(n):
            tw = 0.5 * l / L
            pts = [P(r[i] * c_(a[i] + tw), r[i] * s_(a[i] + tw), l, 0) for i in range(0, 360, 3)]
            f = 0.50 + 0.50 * l / L
            col = (T_[0] * f, T_[1] * f, T_[2] * f)
            kc = c.c
            kc.move_to(*pts[0])
            [kc.line_to(*p) for p in pts[1:]]
            kc.close_path()
            h = [P(0.26 * c_(q), 0.26 * s_(q), l, 0) for q in np.linspace(0, -2 * pi, 40)]
            kc.move_to(*h[0])
            [kc.line_to(*p) for p in h[1:]]
            kc.close_path()
            c.col(col)
            kc.fill_preserve()
            c.col((0.10, 0.30, 0.34), 0.8)
            kc.set_line_width(1.4)
            kc.stroke()
        if ex:
            q = (u * 46) % 1 * 2 * pi
            i = int(q / (2 * pi) * 359)
            tw = 0.5 * n / L
            p = P(r[i] * 0.9 * c_(a[i] + tw), r[i] * 0.9 * s_(a[i] + tw), n, 0)
            kc = c.c
            kc.move_to(*p)
            kc.line_to(p[0] - 26, p[1] - 46)
            kc.line_to(p[0] + 26, p[1] - 46)
            kc.close_path()
            c.col(YL)
            kc.fill()
            c.rrect(p[0] - 34, p[1] - 130, 68, 86, 8, fill=(0.80, 0.84, 0.88))
            glow(c, p, 6, O_)
        fr.append(c.arr())
    fr = fr[80:] + fr[:80]
    write_gif(fr, GIF + 'A5_part1_slide14_topic2_opener.gif', 16, 96, dither='none')

# FIGURE A5_part1_slide22_topic7_opener.gif
#        A5, part 1, slide 54 "What breaks after a thousand hours?" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_2d.py o3
if do('o3'):
    S = 900
    N = 108
    fr = []
    bl = [1.8751, 4.6941, 7.8548]
    x = np.linspace(0, 1, 80)

    def md(b):
        sg = (np.cosh(b) + np.cos(b)) / (np.sinh(b) + np.sin(b))
        y = np.cosh(b * x) - np.cos(b * x) - sg * (np.sinh(b * x) - np.sin(b * x))
        return y / np.abs(y).max()

    M = [md(b) for b in bl]
    cols = [T_, YL, O_]
    for k in range(N):
        c = Cv(S, S, DK)
        for i in range(3):
            y0 = 190 + i * 260
            c.rrect(70, y0 - 70, 34, 140, 6, fill=GR)
            w = [1, 3, 6][i]
            am = [92, 72, 54][i]
            for g_ in range(7):
                y = M[i] * am * c_(2 * pi * g_ / 12)
                c.line(list(zip(104 + x * 700, y0 - y)), cols[i], 2, 0.16)
            y = M[i] * am * s_(2 * pi * w * k / N * 1.0 * 2 / 2)
            c.line(list(zip(104 + x * 700, y0 - y)), cols[i], 10)
            glow(c, (804, y0 - y[-1]), 11, cols[i])
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part1_slide22_topic7_opener.gif', 18, 96, dither='none')

# FIGURE A5_part1_slide31_topic5_opener.gif
#        A5, part 1, slide 20 "How does it hold on to the ground?" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_2d.py o4
if do('o4'):
    S = 900
    N = 120
    fr = []
    per = 1800.0
    gnd = lambda X: 34 * s_(2 * pi * X / per * 3) + 26 * s_(2 * pi * X / per * 5 + 1) + (0)
    rk = 46

    def wheel_y(X):
        xs = np.linspace(-rk, rk, 41)
        return max(gnd(X + d) + math.sqrt(max(0, rk * rk - d * d)) for d in xs)

    for k in range(N):
        c = Cv(S, S, DK)
        X0 = per * k / N
        base = 690
        sc = lambda X, Y: (X - X0 + 450, base - Y)
        xs = np.arange(-20, 930, 8)
        pts = [(q, base - gnd(q - 450 + X0)) for q in xs]
        poly(c, pts + [(930, 900), (-20, 900)], (0.20, 0.27, 0.33))
        c.line(pts, GR, 5)
        ax = [-230, -10, 210]
        w = [(X0 + a, wheel_y(X0 + a)) for a in ax]
        mid = ((w[1][0] + w[2][0]) / 2, (w[1][1] + w[2][1]) / 2 + 86)
        hb = ((w[0][0] * 0.38 + mid[0] * 0.62), (w[0][1] * 0.38 + mid[1] * 0.62) + 90)
        P = [sc(*q) for q in w]
        m = sc(*mid)
        h = sc(*hb)
        kn = sc(w[0][0] + 20, hb[1] - 14)
        c.line([h, kn, P[0]], (0.80, 0.84, 0.88), 14)
        c.line([h, m], (0.80, 0.84, 0.88), 14)
        c.line([P[1], m, P[2]], YL, 14)
        c.circ(*m, 12, fill=DK, stroke=YL, w=5)
        c.circ(*h, 14, fill=DK, stroke=(0.80, 0.84, 0.88), w=5)
        an = math.atan2(P[2][1] - P[0][1], P[2][0] - P[0][0]) / 2
        kc = c.c
        kc.save()
        kc.translate(h[0], h[1] - 54)
        kc.rotate(an)
        c.rrect(-170, -46, 340, 84, 16, fill=T_)
        c.rrect(-196, -66, 392, 18, 6, fill=(0.36, 0.32, 0.72))
        c.rrect(110, -170, 12, 110, 4, fill=(0.80, 0.84, 0.88))
        c.rrect(86, -206, 62, 40, 8, fill=(0.94, 0.96, 0.97))
        c.circ(134, -186, 9, fill=INK)
        kc.restore()
        for p, q in zip(P, w):
            th = q[0] / rk
            c.circ(*p, rk, fill=(0.94, 0.96, 0.97))
            c.circ(*p, rk * 0.72, fill=DK)
            [c.line([p, (p[0] + rk * 0.72 * c_(th + a), p[1] + rk * 0.72 * s_(th + a))], (0.94, 0.96, 0.97), 5) for a in np.arange(5) * 2 * pi / 5]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part1_slide31_topic5_opener.gif', 18, 64, dither='none')

# FIGURE A5_part1_slide05_topic1_bend.gif
#        A5, part 1, slide 38 "Twice as long bends eight times as much" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_2d.py bend
if do('bend'):
    W, H = 1240, 620
    N = 90
    fr = []
    I = (30**4 - 26**4) / 12
    dl = lambda F, L: F * L**3 / (3 * 69000 * I)
    print('I', I, 'defl 0.5m', dl(20, 500), '1m', dl(20, 1000), 'sigma', 20 * 500 * 15 / I, 20 * 1000 * 15 / I)
    for k in range(N):
        u = min(1, k / 50)
        e = 1 - math.exp(-5 * u) * c_(18 * u) if u > 0 else 0
        e = e if k < 74 else e * (1 - ease((k - 74) / 14))
        c = Cv(W, H)
        for i, (L, t) in enumerate(((500, 'Arm of 50 cm'), (1000, 'Arm of 100 cm'))):
            y0 = i * 314
            c.rrect(1, y0 + 1, 1238, 304, 18, fill=LT)
            c.text(24, y0 + 44, t, 35, INK, True)
            c.text(24, y0 + 80, 'same tube, same 2 kg', 29, GRY)
            X0 = 270
            Y0 = y0 + 150
            s = 0.80
            d = dl(20, L) * e
            xs = np.linspace(0, 1, 60)
            y = d * (3 * xs**2 - xs**3) / 2 * 24
            c.rrect(X0 - 40, Y0 - 64, 40, 128, 6, fill=INK)
            c.line([(X0, Y0), (X0 + L * s, Y0)], LINE, 4, 1, [8, 10])
            c.line(list(zip(X0 + xs * L * s, Y0 + y)), SENSE if i == 0 else ACT, 24)
            ex, ey = X0 + L * s, Y0 + y[-1]
            c.line([(ex - 14, ey + 10), (ex - 14, ey + 26)], INK, 4)
            c.rrect(ex - 42, ey + 26, 56, 44, 6, fill=AMB)
            c.text(ex - 14, ey + 58, '2 kg', 22, INK, True, 'c')
            c.text(1216, y0 + 44, f'{d:.1f} mm', 44, SENSE if i == 0 else ACT, True, 'r')
        c.text(24, 284, 'bending drawn 30 times larger', 27, GRY)
        fr.append(c.arr())
    fr = fr[50:] + fr[:50]
    write_gif(fr, GIF + 'A5_part1_slide05_topic1_bend.gif', 18, 64, dither='none', hold_first=20)

# FIGURE A5_part1_slide09_topic1_com.gif
#        A5, part 1, not used in the deck any more (first version: A5, part 1, slide 9 "The centre of mass is an average")
#        only this one: python3 A5/A5_part1_animations_2d.py com
if do('com'):
    W, H = 1240, 620
    fr = []
    N = 130
    st = [(0.0, 10 + 2, (10 * 0.1 + 2 * 0.06) / 12)]
    parts = [(5, 0.30), (5, 0.50), (5, 0.70)]

    def cmz(ld):
        m = 12 + sum(a * b for a, b in ld)
        return (12 * (1.12 / 12) + sum(a * b * z for (a, z), b in [((q[0] * 0 + a0, z0), b0) for (a0, b0), (m0, z0), q in ld])) / m if 0 else None

    s = 560
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        c.rrect(721, 1, 518, H - 2, 18, fill=LT)
        x, y = 350, 560
        c.line([(40, y), (660, y)], GRY, 5)
        w = [ease((u - 0.10) / 0.10), ease((u - 0.32) / 0.10), ease((u - 0.54) / 0.10)]
        ms = 12 + sum(5 * q for q in w)
        z = (1.12 + sum(5 * q * (0.30 + 0.2 * i) for i, q in enumerate(w))) / ms
        c.rrect(x - 0.2 * s, y - 0.155 * s, 0.4 * s, 0.10 * s, 8, fill=SENSE)
        [(c.circ(x + q * s, y - 0.06 * s, 0.06 * s, fill=INK), c.circ(x + q * s, y - 0.06 * s, 0.022 * s, fill=AMB)) for q in (-0.15, 0.15)]
        for i, q in enumerate(w):
            if q > 0:
                zz = (0.30 + 0.2 * i) * s + (1 - q) * 190
                c.rrect(x - 0.09 * s, y - zz - 0.075 * s, 0.18 * s, 0.15 * s + 6, 8, fill=[ACT, THINK, AMB][i], a=min(1, q * 2))
                c.text(x, y - zz + 10, '5 kg', 30, WHITE if i < 2 else INK, True, 'c')
        com(c, (x + 0, y - z * s), 21)
        c.line([(x + 26, y - z * s), (645, y - z * s)], ACT, 3, 1, [6, 8])
        c.text(655, y - z * s - 12, f'{z*100:.0f} cm', 36, ACT, True, 'r')
        n = sum(q > 0.5 for q in w)
        c.text(745, 56, 'Centre of mass', 38, INK, True)
        c.text(745, 94, 'average height, weighted with the mass', 27, GRY)
        L = ['12 × 9'] + [f'5 × {v}' for v in (30, 50, 70)][:n]
        c.text(745, 180, ' + '.join(L), 36, INK, True)
        c.line([(745, 200), (745 + min(470, 60 + 100 * len(L)), 200)], INK, 4)
        c.text(745, 242, f'{12+5*n} kg', 36, INK, True)
        zz = (1.12 + sum(5 * (0.3 + 0.2 * i) for i in range(n))) / (12 + 5 * n)
        c.text(745, 318, f'= {zz*100:.0f} cm', 54, ACT, True)
        c.text(745, 420, 'braking limit', 30, GRY)
        lim = G9 * 0.15 / zz
        c.text(745, 486, f'{lim:.1f} m/s²' if n else 'more than it can brake', 54 if n else 38, GRN if lim > 8 else INK if lim > 5 else ACT, True)
        c.text(745, 570, 'wheels hold with about 7 m/s²' if 0 else 'above this the back wheels lift', 27, GRY)
        fr.append(c.arr())
    j = int(N * 0.80)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide09_topic1_com.gif', 16, 96, dither='none', hold_first=24)

# FIGURE A5_part1_slide10_topic1_poly.gif
#        A5, part 1, slide 12 "Stay above your feet" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_2d.py poly
if do('poly'):
    W, H = 1240, 620
    N = 120
    fr = []
    F0 = [(-1, 1), (1, 1), (1, -1), (-1, -1)]
    order = [0, 2, 1, 3]
    P = lambda p: (330 + p[0] * 150, 320 - p[1] * 150 * 0.62 * 1.35)
    order = [3, 1, 2, 0]
    # crawl: back right, front right, back left, front left  (x right = forward -> use columns)
    ft = [(1.2, 0.8), (1.2, -0.8), (-1.2, 0.8), (-1.2, -0.8)]
    nm = ['front left', 'front right', 'back left', 'back right']
    seq = [3, 1, 2, 0]
    for k in range(N):
        u = k / N
        ph = u * 4
        i = int(ph)
        v = ph - i
        lift = seq[i]
        prev = seq[i - 1]
        tri = lambda j: np.mean([ft[q] for q in range(4) if q != j], 0)
        a = ease(v / 0.30)
        cmx = tri(prev) * 0.62 * (1 - a) + tri(lift) * 0.62 * a
        up = s_(pi * np.clip((v - 0.34) / 0.58, 0, 1))
        on = [not (q == lift and 0.34 < v < 0.92) for q in range(4)]
        c = Cv(W, H)
        panel(c, 0, 740, H, 'Seen from above', 'a four-legged robot lifts one foot at a time')
        panel(c, 760, 480, H, 'The rule')
        O = lambda p: (370 + p[0] * 175, 365 - p[1] * 175)
        pts = [O(ft[q]) for q in (0, 1, 3, 2) if on[q]]
        poly(c, pts, GRN, 0.20)
        c.line(pts, GRN, 6, 1, close=True)
        cx, cy = O(cmx)
        c.rrect(cx - 205, cy - 62, 410, 124, 40, fill=INK, a=0.16)
        c.rrect(cx + 170, cy - 34, 58, 68, 16, fill=INK, a=0.22)
        for q in range(4):
            p = O(ft[q])
            r = 26 + 12 * (0 if on[q] else up)
            c.circ(*p, r, fill=INK if on[q] else WHITE, stroke=INK if on[q] else ACT, w=5)
        com(c, (cx, cy), 20)
        c.text(784, 150, 'Connect all feet that touch', 32, INK)
        c.text(784, 190, 'the ground: green area.', 32, INK)
        c.text(784, 262, 'Stand still only if the', 32, INK)
        c.text(784, 302, 'centre of mass is above it.', 32, INK)
        c.text(784, 420, 'now in the air:', 30, GRY)
        c.text(784, 468, nm[lift] if not on[lift] else 'nothing', 42, ACT if not on[lift] else GRN, True)
        c.text(784, 552, 'First lean, then lift.', 38, INK, True)
        fr.append(c.arr())
    j = 16
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide10_topic1_poly.gif', 14, 64, dither='none')

# FIGURE A5_part1_slide11_topic1_tip.gif
#        A5, part 1, slide 16 "How hard may it brake?" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_2d.py tip
if do('tip'):
    W, H = 1240, 640
    N = 120
    fr = []
    s = 430
    for k in range(N):
        u = k / N
        A = 7.0 * (ease(u / 0.62) if u < 0.70 else 1 - ease((u - 0.72) / 0.2))
        c = Cv(W, H)
        for i, (h, t) in enumerate(((0.3, 'Load low: 30 cm'), (0.8, 'Load high: 80 cm'))):
            x0 = i * 630
            panel(c, x0, 610, H, t)
            R = Rob(s, h)
            y = 545
            x = x0 + 250
            c.line([(x0 + 30, y), (x0 + 580, y)], GRY, 5)
            Hc = (1.12 + 5 * h) / 17
            lim = G9 * 0.15 / Hc
            lifted = A > lim
            tl = min(0.10, (A - lim) * 0.045) if lifted else 0
            p, _ = R.draw(c, x, y, tl)
            f = x + 0.15 * s
            b = x - 0.15 * s
            sc = 17
            q = (p[0] + A * sc * Hc * s / (G9 * sc) * 1.0, y)
            c.arrow(p[0], p[1], p[0] + A * 11, p[1], ACT, 6, 18) if A > 0.8 else None
            c.line([p, (p[0] + A / G9 * (y - p[1]), y)], ACT if lifted else GRN, 6, 1, [12, 10])
            c.line([(b, y + 26), (f, y + 26)], GRN, 9)
            c.circ(p[0] + A / G9 * (y - p[1]), y, 12, fill=ACT if lifted else GRN)
            c.text(x0 + 586, 46, f'limit {lim:.1f} m/s²', 34, INK, True, 'r')
            c.text(x0 + 586, 150, 'back wheels' if lifted else 'all wheels', 34, ACT if lifted else GRN, True, 'r')
            c.text(x0 + 586, 188, 'lift!' if lifted else 'on the ground', 34, ACT if lifted else GRN, True, 'r')
        c.text(24, 618, f'braking {A:.1f} m/s²', 38, INK, True)
        fr.append(c.arr())
    j = int(N * 0.62)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide11_topic1_tip.gif', 16, 96, dither='none', hold_first=16)

# FIGURE A5_part1_slide18_topic2_layers.gif
#        A5, part 1, slide 48 "A printed part is weak between its layers" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_2d.py layers
if do('layers'):
    W, H = 1240, 620
    N = 100
    fr = []
    for k in range(N):
        u = k / N
        F = ease(u / 0.55)
        c = Cv(W, H)
        for i, (t, t2) in enumerate((('Printed lying down', 'the lines run along the arm'), ('Printed standing up', 'the layers lie across the arm'))):
            x0 = i * 630
            panel(c, x0, 610, H, t, t2)
            br = i == 1 and u > 0.50
            fall = ease((u - 0.50) / 0.18) if br else 0
            X, Y = x0 + 110, 250
            c.rrect(X - 50, Y - 90, 50, 260, 6, fill=INK)
            w, h = 360, 70

            def part(xa, xb, dy=0, rot=0):
                kc = c.c
                kc.save()
                kc.translate(X + xa, Y + h / 2 + dy)
                kc.rotate(rot)
                kc.rectangle(0, -h / 2, xb - xa, h)
                kc.clip()
                c.rrect(0, -h / 2, xb - xa, h, 2, fill=SENSE)
                if i == 0:
                    [c.line([(0, -h / 2 + q * 7), (w, -h / 2 + q * 7)], WHITE, 1.6, 0.55) for q in range(1, 10)]
                else:
                    [c.line([(q * 7, -h / 2), (q * 7, h / 2)], WHITE, 1.6, 0.55) for q in range(0, 52)]
                kc.restore()

            sag = F * 10 * (0 if br else 1)
            if not br:
                part(0, w, 0, F * 0.020)
                ex, ey = X + w - 30, Y + h / 2 + F * w * 0.02
            else:
                part(0, 28)
                part(35, w, fall * 95, 0.02 + fall * 0.32)
                ex, ey = X + w - 30 - fall * 30, Y + h / 2 + fall * 200
            if not br:
                c.arrow(ex, ey + 44, ex, ey + 44 + F * 110 + 14, ACT, 9, 26)
            c.text(x0 + 24, 590, 'holds' if i == 0 else 'breaks between two layers' if br else 'holds …', 38, GRN if i == 0 else ACT if br else GRY, True)
            c.text(x0 + 586, 150, f'{F*100:.0f}%' if not br else '', 40, INK, True, 'r') if 0 else None
        fr.append(c.arr())
    j = int(N * 0.74)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide18_topic2_layers.gif', 16, 64, dither='none', hold_first=18)

# FIGURE A5_part1_topic7_resonance.gif
#        A5, part 1, slide 55 "Every part has its own rhythm" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_2d.py reso
if do('reso'):
    W, H = 1240, 620
    N = 150
    fr = []
    f0 = [1.3, 2.0, 3.1]
    z = 0.05
    dt = 1 / 600
    fd = 2.0
    X = []
    st = np.zeros((3, 2))
    T = 0
    tr = []
    for q in range(int(43 * 600)):  # 40 s, so that also the long mast has settled
        T = q * dt
        xb = s_(2 * pi * fd * T)
        for i in range(3):
            w = 2 * pi * f0[i]
            a = -2 * z * w * (st[i, 1] - 2 * pi * fd * c_(2 * pi * fd * T)) - w * w * (st[i, 0] - xb)
            st[i, 1] += a * dt
            st[i, 0] += st[i, 1] * dt
        tr.append((xb, *st[:, 0]))
    tr = np.array(tr)
    s0 = int(40 * 600)
    amp = np.abs(tr[int(38 * 600) :]).max(0)
    print('amplification', amp / amp[0], 'theory', [math.sqrt((1 + (2 * z * fd / f) ** 2) / ((1 - (fd / f) ** 2) ** 2 + (2 * z * fd / f) ** 2)) for f in f0])
    N = 80
    for k in range(N):
        q = tr[s0 + int(k / N * 2.0 * 600)]
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        sc = 9.5
        bx = q[0] * sc
        c.rrect(150 + bx, 500, 940, 34, 8, fill=INK)
        c.text(24, 50, 'The floor shakes 2 times per second', 35, INK, True)
        for i, (x, L, t) in enumerate(((300, 330, 'long: 1.3'), (620, 250, 'middle: 2.0'), (940, 170, 'short: 3.1'))):
            dx = (q[i + 1] - q[0]) * sc
            ys = np.linspace(0, 1, 30)
            c.line([(x + bx + dx * (1.5 * y * y - 0.5 * y**3), 500 - L * y) for y in ys], GRY, 12)
            p = (x + bx + dx, 500 - L)
            c.rrect(p[0] - 34, p[1] - 44, 68, 52, 10, fill=[SENSE, ACT, THINK][i])
            c.circ(p[0], p[1] - 18, 13, fill=WHITE)
            c.text(x, 580, t + ' per s', 30, INK, True, 'c')
            c.text(x + (-130, 150, 130)[i], 180 if i == 1 else 260, f'× {amp[i+1]/amp[0]:.1f}', 50 if i == 1 else 38, ACT if i == 1 else GRY, True, 'c')
        c.text(1216, 50, 'which mast swings most?', 30, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part1_topic7_resonance.gif', 20, 64, dither='none')

# FIGURE A5_part1_slide28_topic7_cable.gif
#        A5, part 1, slide 64 "A cable over a joint needs a loose loop" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_2d.py cable
if do('cable'):
    W, H = 1240, 620
    N = 120
    fr = []
    for k in range(N):
        u = k / N
        th = 1.15 * s_(2 * pi * 2 * u)
        c = Cv(W, H)
        broken = u > 0.55
        for i, (t, t2) in enumerate((('Cable straight over the joint', 'short and tight'), ('Cable in a loose loop', 'fixed on both sides'))):
            x0 = i * 630
            panel(c, x0, 610, H, t, t2)
            o = (x0 + 270, 330)
            a = -pi / 2 + 0
            L = 210
            c.line([(o[0], o[1]), (o[0], o[1] + 176)], GRY, 62)
            e = (o[0] + L * s_(th), o[1] - L * c_(th))
            c.line([o, e], GRY, 54)
            c.circ(*o, 44, fill=INK)
            c.circ(*o, 14, fill=AMB)
            d = np.array((s_(th), -c_(th)))
            n = np.array((c_(th), s_(th)))
            if i == 0:
                p0 = np.array((o[0] - 22, o[1] + 172.0))
                p1 = np.array((o[0] - 22, o[1] + 34.0))
                q1 = np.array(o) + d * 50 - n * 20
                q2 = np.array(o) + d * 195 - n * 18
                if not broken:
                    c.line([tuple(p0), tuple(p1), tuple(q1), tuple(q2)], ACT, 11)
                else:
                    g = (p1 + q1) / 2
                    c.line([tuple(p0), tuple(p1 + (0, 6)), tuple(g + (-12, 10))], ACT, 11)
                    c.line([tuple(q2), tuple(q1), tuple(g + (6, -16))], ACT, 11)
                    [c.line([tuple(g + (8 * c_(q) - 4, 8 * s_(q) - 4)), tuple(g + (24 * c_(q) - 4, 24 * s_(q) - 4))], AMB, 4) for q in np.arange(8) * pi / 4]
            else:
                p0 = np.array((o[0] - 22, o[1] + 172.0))
                p1 = np.array((o[0] - 26, o[1] + 110.0))
                q1 = np.array(o) + d * 120 - n * 22
                q2 = np.array(o) + d * 195 - n * 18
                kc = c.c
                kc.move_to(*p0)
                kc.line_to(*p1)
                kc.curve_to(p1[0] - 10 - 90, p1[1] - 60, *(q1 - n * 100 - d * 40), *q1)
                kc.line_to(*q2)
                c.col(SENSE)
                kc.set_line_width(11)
                kc.stroke()
                [c.rrect(q[0] - 15, q[1] - 9, 30, 18, 5, fill=INK) for q in (p1 + (2, 14),)]
                c.circ(*(q1 + d * 10), 11, fill=INK)
            c.text(
                x0 + 24,
                590,
                ('broken' if broken else 'bends at one point') if i == 0 else 'bends a little everywhere',
                38,
                (ACT if broken else INK) if i == 0 else GRN,
                True,
            )
        fr.append(c.arr())
    j = int(N * 0.70)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide28_topic7_cable.gif', 16, 64, dither='none', hold_first=10)

# FIGURE A5_part1_slide32_topic5_ramp.gif
#        A5, part 1, slide 21 "Friction is the only grip a wheel has" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_2d.py ramp
if do('ramp'):
    W, H = 1240, 620
    N = 130
    fr = []
    mus = [(0.9, 'Rubber on concrete', 'about 0.9', SENSE), (0.3, 'Hard plastic on tiles', 'about 0.3', ACT)]
    for k in range(N):
        u = k / N
        al = math.radians(30 * ease(u / 0.75) if u < 0.86 else 30 * (1 - ease((u - 0.87) / 0.12)))
        c = Cv(W, H)
        for i, (mu, t, t2, col) in enumerate(mus):
            x0 = i * 630
            panel(c, x0, 610, H, t, 'friction ' + t2)
            O = np.array((x0 + 70, 540.0))
            d = np.array((c_(al), -s_(al)))
            n = np.array((-s_(al), -c_(al)))
            poly(
                c,
                (
                    [tuple(O), tuple(O + d * 510), (O + d * 510)[0:1].tolist() + [540.0]]
                    if 0
                    else [tuple(O), tuple(O + d * 510), (float((O + d * 510)[0]), 540.0)]
                ),
                LINE,
            )
            c.line([tuple(O), tuple(O + d * 510)], INK, 7)
            crit = math.atan(mu)
            sl = 0
            if al > crit:
                sl = 1
            if k == 0:
                if i == 0:
                    S0 = [0.0, 0.0]
                    V0 = [0.0, 0.0]
            if u < 0.86:
                if al > crit:
                    V0[i] = min(26, V0[i] + 0.9 * (s_(al) - mu * 0.8 * c_(al)) * 20)
                S0[i] = min(235, S0[i] + V0[i])
            else:
                S0[i] *= 0.75
                V0[i] = 0
            p = O + d * (360 - S0[i]) + n * 0
            kc = c.c
            kc.save()
            kc.translate(*p)
            kc.rotate(-al)
            c.rrect(-90, -98, 180, 60, 12, fill=col)
            [(c.circ(q, -30, 30, fill=INK), c.circ(q, -30, 10, fill=AMB)) for q in (-56, 56)]
            kc.restore()
            c.text(x0 + 24, 590, ('slides' if S0[i] > 2 else 'holds'), 40, ACT if S0[i] > 2 else GRN, True)
            c.text(x0 + 586, 590, f'limit {math.degrees(crit):.0f}°', 36, INK, True, 'r')
            c.text(x0 + 586, 50, f'{math.degrees(al):.0f}°', 44, INK, True, 'r')
        fr.append(c.arr())
    j = int(N * 0.76)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide32_topic5_ramp.gif', 16, 64, dither='none', hold_first=16)

# FIGURE A5_part1_slide33_topic5_step.gif
#        A5, part 1, slide 24 "A step is hard for a small wheel" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_2d.py step
if do('step'):
    W, H = 1240, 560
    N = 100
    fr = []
    h = 44
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        for i, (r, t) in enumerate(((58, 'Step: 3/4 of the wheel radius'), (130, 'Step: 1/3 of the wheel radius'))):
            x0 = i * 630
            panel(c, x0, 610, H, t)
            g0 = 470
            e = x0 + 340
            c.rrect(x0 + 30, g0, 550, 30, 2, fill=GRY)
            c.rrect(e, g0 - h, 240 + 0, h + 4, 2, fill=GRY)
            can = i == 1
            xs = e - math.sqrt(r * r - (r - h) ** 2)
            a0 = math.atan2(r - h, math.sqrt(r * r - (r - h) ** 2))
            start = x0 + 110 if i == 0 else x0 + 150
            v = ease(u / 0.35)
            if v < 1:
                X, Y = start + (xs - start) * v, g0 - r
            elif can:
                w = ease((u - 0.35) / 0.35)
                a = a0 + (pi / 2 - a0) * w
                X, Y = e - r * c_(a), g0 - h - r * s_(a)
                X += 60 * ease((u - 0.70) / 0.2)
            else:
                X, Y = xs + 3 * s_(u * 70), g0 - r
            roll = (X - start) / r
            c.circ(X, Y, r, fill=INK)
            c.circ(X, Y, r * 0.74, fill=WHITE)
            [c.line([(X, Y), (X + r * 0.80 * c_(roll + q), Y + r * 0.80 * s_(roll + q))], INK, 8) for q in np.arange(5) * 2 * pi / 5]
            c.circ(X, Y, r * 0.16, fill=ACT)
            c.arrow(X, Y, X + 92, Y, ACT, 8, 24)
            q = 0.75 if i == 0 else h / r  # the step of 44 is 0.76 of the small radius, the label says 3/4
            F = math.sqrt(1 - (1 - q) ** 2) / (1 - q)
            c.text(x0 + 24, 96, f'needs a push of {F:.1f} times its load', 30, GRY)
            c.text(x0 + 24, 540, ('rolls over it' if can else 'stands in front of it') if u > 0.36 else ' ', 38, GRN if can else ACT, True)
        fr.append(c.arr())
    j = int(N * 0.92)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide33_topic5_step.gif', 16, 64, dither='none', hold_first=16)

# FIGURE A5_part1_slide34_topic5_susp.gif
#        A5, part 1, slide 26 "Only a wheel on the ground can push" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_2d.py susp
if do('susp'):
    W, H = 1240, 640
    N = 120
    fr = []
    per = 1240.0
    gnd = lambda X: 17 * s_(2 * pi * X / per * 2) + 12 * s_(2 * pi * X / per * 5 + 0.6)
    ax = [-150, 40, 230]
    r = 44
    loads = []

    def wy(X):
        xs = np.linspace(-r, r, 31)
        return max(gnd(X + d) + math.sqrt(max(0, r * r - d * d)) for d in xs)

    for k in range(N):
        c = Cv(W, H)
        X0 = per * k / N
        for i, t in enumerate(('Three wheels in a row, stiff frame', 'The same wheels on springs')):
            y0 = i * 325
            c.rrect(1, y0 + 1, 1238, 310, 18, fill=LT)
            c.text(24, y0 + 44, t, 34, INK, True)
            cx = 390
            base = y0 + 262
            xs = np.arange(10, 850, 8)
            pts = [(q, base - gnd(q - cx + X0)) for q in xs]
            poly(c, pts + [(846, y0 + 308), (10, y0 + 308)], LINE)
            c.line(pts, GRY, 5)
            hs = np.array([wy(X0 + a) for a in ax])
            if i == 0:
                best = None
                for A_, B_ in ((0, 1), (0, 2), (1, 2)):
                    m = (hs[B_] - hs[A_]) / (ax[B_] - ax[A_])
                    q = hs[A_] - m * ax[A_]
                    g_ = q + m * np.array(ax) - hs
                    if g_.min() > -1e-6 and ax[A_] <= 0 <= ax[B_]:
                        if best is None or q < best[1]:
                            best = (m, q, A_, B_)
                m, q, A_, B_ = best
                yw = q + m * np.array(ax)
                ld = np.zeros(3)
                wB = (0 - ax[A_]) / (ax[B_] - ax[A_])
                ld[A_] += 1 - wB
                ld[B_] += wB
                bodyh, bm = q, m
            else:
                # three equal springs in balance: load_j = K * (h_j - b - m * a_j), the sum of the loads is 1
                # and their moment about the centre of mass (a = 0) is 0. Height b and slope m come from ONE system of two equations.
                K = 0.010
                a_ = np.array(ax, float)
                b, bm = np.linalg.solve([[3, a_.sum()], [a_.sum(), (a_**2).sum()]], [hs.sum() - 1 / K, (hs * a_).sum()])
                ld = K * (hs - b - bm * a_)
                assert ld.min() > 0, 'a spring cannot pull: this wheel would leave the ground'
                loads.append(ld)
                yw = hs
                bodyh = b + 1 / (3 * K)
            kc = c.c
            pb = lambda a, u_: (cx + a, base - (bodyh + bm * a) - u_)
            c.line([pb(-200, 96), pb(280, 96)], SENSE, 46)
            com(c, pb(0, 96), 17)
            for j, a in enumerate(ax):
                p = (cx + a, base - yw[j])
                if i == 0:
                    c.line([p, pb(a, 80)], INK, 10)
                else:
                    spring(c, p, pb(a, 76), 4, 14, ACT, 6)
                c.circ(*p, r, fill=INK)
                c.circ(*p, 14, fill=AMB)
                bx = 930 + j * 100
                c.rrect(bx, y0 + 70, 56, 190, 8, fill=WHITE)
                hh = 190 * min(1, ld[j])
                c.rrect(bx, y0 + 260 - hh, 56, hh, 8, fill=GRN if ld[j] > 0.06 else ACT) if hh > 9 else c.rrect(bx, y0 + 252, 56, 8, 3, fill=ACT)
                if ld[j] < 0.02:
                    c.text(bx + 28, y0 + 240, '0', 30, ACT, True, 'c')
            c.text(1216, y0 + 44, 'load on each wheel', 29, GRY, False, 'r')
        fr.append(c.arr())
    loads = np.array(loads)
    print('springs: smallest and largest load on each wheel', loads.min(0).round(2), loads.max(0).round(2), '| largest moment', abs(loads @ np.array(ax)).max())
    write_gif(fr, GIF + 'A5_part1_slide34_topic5_susp.gif', 18, 64, dither='none')
