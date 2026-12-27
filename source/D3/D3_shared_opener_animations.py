import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.66, 0.61, 0.96)
A_ = (0.95, 0.66, 0.23)
G_ = (0.40, 0.76, 0.50)
GR = (0.55, 0.63, 0.70)
PN = (0.19, 0.26, 0.32)
S = 800


def glow(c, p, r, col, a=1):
    c.circ(*p, r * 2.1, fill=col, a=0.16 * a)
    c.circ(*p, r * 1.5, fill=col, a=0.22 * a)
    c.circ(*p, r, fill=col, a=a)


def bez(p, q, r, t):
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(p, q, r))


def wr(n, fr, fps=18, col=64):
    write_gif(fr, GIF + n, fps, col, dither='none')


# FIGURE D3_part1_slide05_topic1_opener.gif
#        D3, part 1, slide 5 "From chatbot to robot" | topic D3.1 From chatbot to VLA
#        only this one: python3 D3/D3_shared_opener_animations.py o1
if do('o1'):
    K = cv2.imread(AS + 'D3_part1_slide09_topic1_kitchen.png')[..., ::-1]
    K = cv2.resize(K, (320, 320), interpolation=cv2.INTER_AREA)
    pc = [K[j * 40 : j * 40 + 40, i * 40 : i * 40 + 40] for j, i in ((3, 0), (3, 1), (4, 4), (5, 3), (3, 6), (4, 6), (4, 1), (3, 3))]
    pc = [cv2.resize(p, (54, 54), interpolation=cv2.INTER_CUBIC) for p in pc]
    words = ['put', 'lemon', 'into', 'blue', 'bowl']
    N = 72
    fr = []
    C0 = (430, 400)
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        path_w = ((60, 120), (330, 60), C0)
        path_p = ((60, 680), (330, 740), C0)
        for P, cl in ((path_w, V_), (path_p, T_)):
            c.line([bez(*P, t) for t in np.linspace(0, 1, 40)], cl, 3, 0.25)
        c.line([C0, (770, 400)], O_, 3, 0.25)
        for i in range(5):
            t = (u - i / 5) % 1
            p = bez(*path_w, t)
            al = min(1, t * 8, (1 - t) * 5)
            w = c.text(0, -99, words[i], 34, WHITE, True) + 24
            c.rrect(p[0] - w / 2, p[1] - 26, w, 52, 10, fill=(0.30, 0.27, 0.60), stroke=V_, lw=3, a=al)
            c.text(p[0], p[1] + 12, words[i], 34, WHITE, True, 'c', a=al)
        a = c.arr()
        for i in range(8):
            t = (u + i / 8 + 0.06) % 1
            p = bez(*path_p, t)
            al = min(1, t * 8, (1 - t) * 5)
            x, y = int(p[0] - 27), int(p[1] - 27)
            if x >= 0 and y + 54 <= S:
                a[y : y + 54, x : x + 54] = (a[y : y + 54, x : x + 54] * (1 - al) + pc[i] * al).astype(np.uint8)
        c = from_arr(a)
        b = 1 + 0.05 * s_(2 * pi * u * 4)
        for r, al in ((112, 0.10), (96, 0.16)):
            c.rrect(C0[0] - r * b, C0[1] - r * b, 2 * r * b, 2 * r * b, 34, fill=O_, a=al)
        c.rrect(C0[0] - 78, C0[1] - 78, 156, 156, 28, fill=(0.94, 0.96, 0.97))
        for m in range(3):
            [c.circ(C0[0] - 42 + 42 * m, C0[1] - 42 + 42 * q, 9, fill=(V_, T_, O_)[m]) for q in range(3)]
        for m in range(2):
            [c.line([(C0[0] - 42 + 42 * m, C0[1] - 42 + 42 * q), (C0[0] + 42 * m, C0[1] - 42 + 42 * z)], GR, 2, 0.6) for q in range(3) for z in range(3)]
        for i in range(5):
            t = (u * 1.0 * 2 + i / 5) % 1
            x = 520 + t * 260
            glow(c, (x, 400 - 46 * s_(pi * t)), 13, O_, min(1, (1 - t) * 5, t * 8))
        fr.append(c.arr())
    wr('D3_part1_slide05_topic1_opener.gif', fr, 18, 160)

# FIGURE D3_part1_slide13_topic2_opener.gif
#        D3, part 1, slide 13 "How do you write a movement?" | topic D3.2 Writing movements
#        only this one: python3 D3/D3_shared_opener_animations.py o2
if do('o2'):
    N = 80
    fr = []
    f = lambda x, u: (150 * s_(x * 2 * pi * 1.25 + 2 * pi * u) + 55 * s_(x * 2 * pi * 2.5 - 2 * pi * u))
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        n = [4, 6, 8, 12, 16, 24, 32, 24, 16, 12, 8, 6][int(u * 12) % 12]
        q = 460 / n
        for i in range(n + 1):
            c.line([(40, 170 + i * q), (760, 170 + i * q)], GR, 2, 0.22)
        xs = np.linspace(0, 1, 240)
        c.line([(40 + 720 * x, 400 - f(x, u)) for x in xs], T_, 6, 0.8)
        pts = []
        for i in range(24):
            v = (math.floor((f((i + 0.5) / 24, u) + 230) / q) + 0.5) * q - 230
            pts += [(40 + 30 * i, 400 - v), (40 + 30 * i + 30, 400 - v)]
        for w, al in ((16, 0.14), (6, 1)):
            c.line(pts, O_, w, al)
        c.text(400, 730, f'{n} bins', 46, WHITE, True, 'c')
        fr.append(c.arr())
    wr('D3_part1_slide13_topic2_opener.gif', fr, 14, 48)

# FIGURE D3_part1_slide24_topic3_opener.gif
#        D3, part 1, slide 24 "Where do the examples come from?" | topic D3.3 Training
#        only this one: python3 D3/D3_shared_opener_animations.py o3
if do('o3'):
    N = 72
    fr = []
    r = np.random.default_rng(5)
    L = [
        (T_, 150, 330, 5, 'web pictures and text', 150),
        (V_, 46, 215, 7, 'videos of people', 300),
        (G_, 24, 130, 8, 'simulation', 440),
        (O_, 8, 60, 11, 'real robots', 570),
    ]
    P = []
    for col, n, w, rad, tx, y in L:
        for i in range(n):
            P.append((col, (r.uniform(-1, 1) * w, y + r.uniform(-45, 45)), rad, r.uniform()))
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        for col, n, w, rad, tx, y in L:
            c.rrect(400 - w - 25, y - 62, 2 * w + 50, 124, 30, fill=col, a=0.10)
        for col, p, rad, ph in P:
            t = (u + ph) % 1
            z = ease((t - 0.72) / 0.28)
            x = 400 + p[0] * (1 - z)
            y = p[1] + (710 - p[1]) * z
            al = min(1, t * 6) * (1 - 0.0 * z)
            (glow(c, (x, y), rad, col, al) if rad > 9 else c.circ(x, y, rad, fill=col, a=al * (0.9 if z == 0 else 0.55)))
        glow(c, (400, 712), 30 + 3 * s_(2 * pi * u * 3), A_)
        [
            (lambda w_: (c.rrect(400 - w_ / 2 - 14, y - 24, w_ + 28, 48, 14, fill=DK, a=0.86), c.text(400, y + 12, tx, 34, col_, True, 'c')))(
                c.text(0, -99, tx, 34, WHITE, True)
            )
            for (col_, _, _, _, tx, y) in L
        ]
        fr.append(c.arr())
    wr('D3_part1_slide24_topic3_opener.gif', fr, 18, 64)

# FIGURE D3_part1_slide32_topic4_opener.gif
#        D3, part 1, slide 32 "Which models exist today?" | topic D3.4 Model landscape
#        only this one: python3 D3/D3_shared_opener_animations.py o4
if do('o4'):
    N = 96
    fr = []
    pl = [
        ('RT-2  55B', 345, 55, T_, 1, 0.1),
        ('OpenVLA  7B', 262, 7, V_, 2, 0.55),
        ('π0  3.3B', 185, 3.3, O_, 4, 0.2),
        ('SmolVLA 0.45B', 112, 0.45, A_, 6, 0.8),
    ]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        glow(c, (400, 400), 26, (0.94, 0.96, 0.97))
        for nm, R, b, col, tn, ph in pl:
            c.circ(400, 400, R, stroke=GR, w=2, a=0.35)
            a = 2 * pi * (u * tn + ph)
            rad = 7.6 * math.sqrt(b) + 7
            p = (400 + R * c_(a), 400 + R * s_(a))
            for j in range(14):
                q = a - 0.035 * j * tn**0.5
                c.circ(400 + R * c_(q), 400 + R * s_(q), rad * (1 - j / 16), fill=col, a=0.10)
            c.circ(*p, rad, fill=col)
            if rad > 50:
                c.text(p[0], p[1] - 2, 'RT-2', 30, DK, True, 'c')
                c.text(p[0], p[1] + 28, '55B', 28, DK, True, 'c')
        c.text(24, 44, 'OpenVLA 7B', 30, V_, True)
        c.text(24, 766, 'π0 3.3B', 30, O_, True)
        c.text(776, 766, 'SmolVLA 0.45B', 30, A_, True, 'r')
        fr.append(c.arr())
    wr('D3_part1_slide32_topic4_opener.gif', fr, 16, 64)


def lemon(c, p, R, al=1, col=(0.98, 0.80, 0.12)):
    k = c.c
    k.save()
    k.translate(*p)
    k.scale(1.45, 1)
    k.arc(0, 0, R, 0, 2 * pi)
    k.restore()
    c.col(col, al)
    k.fill()
    c.circ(p[0] + R * 1.45, p[1], R * 0.26, fill=col, a=al)
    c.circ(p[0] - R * 1.45, p[1], R * 0.26, fill=col, a=al)


def hand(c, p, op, col=(0.94, 0.96, 0.97), al=1):
    x, y = p
    c.line([(x, y - 190), (x, y - 60)], col, 26, al)
    c.rrect(x - 52, y - 74, 104, 34, 10, fill=col, a=al)
    [c.line([(x + q * (30 + 18 * op), y - 46), (x + q * (30 + 18 * op), y + 16)], col, 16, al) for q in (-1, 1)]


# FIGURE D3_part2_slide05_topic5_opener.gif
#        D3, part 2, opener of D3.5 "Why does it work in the film and fail in my kitchen?"
#        only this one: python3 D3/D3_shared_opener_animations.py o5
if do('o5'):
    N = 90
    fr = []
    old, new = (280, 560), (540, 560)
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        c.line([(60, 600), (740, 600)], GR, 5, 0.6)
        m = ease((u - 0.05) / 0.18)
        q = (old[0] + (new[0] - old[0]) * m, 560)
        lemon(c, q, 36)
        c.c.set_dash([14, 12])
        c.circ(*old, 62, stroke=T_, w=5, a=0.9)
        c.c.set_dash([])
        d = ease((u - 0.28) / 0.22) - ease((u - 0.72) / 0.22)
        x = 280 + (1 - min(1, ease((u - 0.20) / 0.12) + 0)) * 0
        y = 290 + 262 * d
        op = 1 - ease((u - 0.50) / 0.08) + ease((u - 0.72) / 0.1)
        hand(c, (x, y), max(0, min(1, op)))
        if 0.56 < u < 0.95:
            al = min(1, (u - 0.56) * 12, (0.95 - u) * 12)
            c.text(400, 720, 'The hand closes at the usual place', 38, O_, True, 'c', a=al)
        fr.append(c.arr())
    j = 60
    wr('D3_part2_slide05_topic5_opener.gif', fr[j:] + fr[:j], 16, 64)

# FIGURE D3_part2_slide13_topic6_opener.gif
#        D3, part 2, opener of D3.6 "How do you teach a model your own task?"
#        only this one: python3 D3/D3_shared_opener_animations.py o6
if do('o6'):
    N = 84
    fr = []
    r = np.random.default_rng(1)
    n = 26
    t = np.linspace(0, 1, 40)
    A = (110, 640)
    B = (650, 250)
    off = [(r.normal() * 190, r.normal() * 170, r.normal() * 110) for _ in range(n)]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        z = 1 - ease(u / 0.7) if u < 0.9 else ease((u - 0.9) / 0.1)
        z = 0.05 + 0.95 * z
        c.circ(*B, 54, stroke=T_, w=6)
        c.circ(*A, 16, fill=WHITE)
        for i, (a, b, e) in enumerate(off):
            pts = [
                (A[0] + (B[0] - A[0]) * q + a * z * s_(pi * q) + e * z * q, A[1] + (B[1] - A[1]) * q - 120 * s_(pi * q) + b * z * s_(pi * q) + e * z * q * 0.8)
                for q in t
            ]
            ok = math.hypot(pts[-1][0] - B[0], pts[-1][1] - B[1]) < 54
            c.line(pts, G_ if ok else O_, 3, 0.6)
            c.circ(*pts[-1], 8, fill=G_ if ok else O_)
        c.text(400, 750, 'practice', 40, GR, True, 'c')
        fr.append(c.arr())
    j = 58
    wr('D3_part2_slide13_topic6_opener.gif', fr[j:] + fr[:j], 16, 64)

# FIGURE D3_part2_slide25_topic7_opener.gif
#        D3, part 2, opener of D3.7 "How can a slow network steer a fast hand?"
#        only this one: python3 D3/D3_shared_opener_animations.py o7
if do('o7'):
    N = 96
    fr = []

    def gear(c, o, R, n, a, col):
        pts = []
        for i in range(n):
            for d, rr in ((-0.25, 0.90), (-0.16, 1.06), (0.16, 1.06), (0.25, 0.90)):
                q = a + 2 * pi * (i + d) / n
                pts.append((o[0] + R * rr * c_(q), o[1] + R * rr * s_(q)))
        poly(c, pts, col)
        c.circ(*o, R * 0.62, fill=DK)
        [c.line([o, (o[0] + R * 0.72 * c_(a + 2 * pi * i / 3), o[1] + R * 0.72 * s_(a + 2 * pi * i / 3))], col, R * 0.14) for i in range(3)]
        c.circ(*o, R * 0.17, fill=col)

    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        R1, n1, n2 = 205, 32, 8
        R2 = R1 / 4
        a1 = 2 * pi * u / (32 / 8) * 1
        a1 = 2 * pi * u * 0.25
        o1 = (320, 330)
        th = math.radians(38)
        d = R1 + R2 - 2
        o2 = (o1[0] + d * c_(th), o1[1] + d * s_(th))
        gear(c, o1, R1, n1, a1, V_)
        gear(c, o2, R2, n2, -a1 * 4 + th + (pi / n2) + th * 4 * 1.0, O_)
        c.text(o1[0], o1[1] - 250, 'slow: what?', 40, V_, True, 'c')
        c.text(o2[0] + 30, o2[1] + 110, 'fast: how?', 40, O_, True, 'c')
        for i in range(60):
            x = 40 + 12 * i
            q = (i / 60 * 3 + u) % 1
        c.line([(40 + 720 * x, 700 - 34 * s_(2 * pi * (x * 1.5 - u * 1))) for x in np.linspace(0, 1, 160)], V_, 5, 0.8)
        c.line([(40 + 720 * x, 700 - 34 * s_(2 * pi * (x * 1.5 - u * 1)) - 14 * s_(2 * pi * (x * 14 - u * 4))) for x in np.linspace(0, 1, 400)], O_, 4, 0.9)
        fr.append(c.arr())
    wr('D3_part2_slide25_topic7_opener.gif', fr, 18, 64)

# FIGURE D3_part2_slide32_topic8_opener.gif
#        D3, part 2, opener of D3.8 "Can a robot calculate what will happen?"
#        only this one: python3 D3/D3_shared_opener_animations.py o8
if do('o8'):
    N = 80
    fr = []
    r = np.random.default_rng(8)
    F = []
    o = (150, 560)
    g_ = (640, 250)
    for i in range(34):
        a = math.radians(r.uniform(-5, 95))
        v = r.uniform(330, 640)
        p = [o]
        vx, vy = v * c_(a), -v * s_(a)
        for _ in range(60):
            x, y = p[-1]
            x += vx * 0.03
            y += vy * 0.03
            vy += 430 * 0.03
            if y > 620:
                y = 620
                vy = -vy * 0.55
                vx *= 0.8
            if x > 750:
                x = 750
                vx = -vx * 0.6
            p.append((x, y))
        F.append(p)
    g_ = min((q for p in F for q in p if 540 < q[0] < 660), key=lambda q: q[1])
    g_ = (g_[0] + 8, g_[1] + 12)
    ds = [min(math.hypot(q[0] - g_[0], q[1] - g_[1]) for q in p) for p in F]
    b = int(np.argmin(ds))
    kb = int(np.argmin([math.hypot(q[0] - g_[0], q[1] - g_[1]) for q in F[b]]))
    print(ds[b], kb)
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        m = int(60 * min(1, u / 0.5))
        c.line([(40, 648), (760, 648)], GR, 4, 0.5)
        c.circ(*g_, 46, stroke=A_, w=7)
        al = 1 - ease((u - 0.5) / 0.1) * 0.75
        for i, p in enumerate(F):
            c.line(p[: m + 2], V_, 3, 0.45 * al)
        if u > 0.55:
            j = max(1, int(kb * ease((u - 0.58) / 0.3)))
            [c.line(F[b][: kb + 1], O_, w, a) for w, a in ((18, 0.12), (7, 0.9))]
            glow(c, F[b][j], 20, O_)
        else:
            glow(c, o, 20, O_)
        c.text(400, 730, 'imagined: 34 futures' if u < 0.55 else 'then done: one', 40, V_ if u < 0.55 else O_, True, 'c')
        fr.append(c.arr())
    j = 72
    wr('D3_part2_slide32_topic8_opener.gif', fr[j:] + fr[:j], 16, 64)

# FIGURE D3_part2_slide39_topic9_opener.gif
#        D3, part 2, opener of D3.9 "How do you find out whether it works?"
#        only this one: python3 D3/D3_shared_opener_animations.py o9
if do('o9'):
    N = 90
    fr = []
    a0 = [97, 95, 96]
    a1 = [0, 38, 0]
    nm = ['model A', 'model B', 'model C']
    cols = [T_, V_, O_]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        z = ease((u - 0.38) / 0.18) - ease((u - 0.90) / 0.10)
        base = 640
        c.line([(70, base), (730, base)], GR, 5, 0.7)
        for i in range(3):
            v = a0[i] + (a1[i] - a0[i]) * z
            x = 110 + i * 215
            h = 4.6 * v
            c.rrect(x, base - h - 6, 150, h + 6, 10, fill=cols[i])
            c.text(x + 75, base - h - 24, f'{v:.0f}', 50, WHITE, True, 'c')
        c.text(400, 722, 'the same task as always' if u < 0.40 or u > 0.93 else 'the plate moved a little', 42, WHITE, True, 'c')
        c.text(400, 766, 'success in %, numbers as an example', 28, GR, False, 'c')
        fr.append(c.arr())
    j = 70
    wr('D3_part2_slide39_topic9_opener.gif', fr[j:] + fr[:j], 14, 64)
