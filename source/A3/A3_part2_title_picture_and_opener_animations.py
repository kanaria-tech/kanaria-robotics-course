import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *
from A3_part2_camera_calibration_pictures import board, NX, NY, SQ

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
GR = (0.55, 0.63, 0.70)


def glow(c, p, r, col):
    c.circ(*p, r * 2.1, fill=col, a=0.16)
    c.circ(*p, r * 1.5, fill=col, a=0.22)
    c.circ(*p, r, fill=col)


# FIGURE A3_part2_slide04_topic3_opener.gif
#        A3, part 2, "What happens between two measurements?" | topic A3.3 Signals
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py o3
if do('o3'):
    N = 90
    fr = []
    S = 900
    for k in range(N):
        c = Cv(S, S, DK)
        ph = k / N
        X = lambda t: 40 + 820 * t
        f, fs = 9, 10
        y0, A = 450, 200
        t = np.linspace(0, 1, 700)
        c.line([(X(q), y0 - A * s_(2 * pi * f * (q + ph / f * 1.0 * 1))) for q in t], T_, 4, 0.55)
        ts = [(j / fs - ph / f * 0) for j in range(11)]
        pts = [(X(q), y0 - A * s_(2 * pi * f * (q + ph / f))) for q in ts]
        q = np.linspace(0, 1, 200)
        c.line([(X(u), y0 - A * s_(2 * pi * (-u) + 2 * pi * ph)) for u in q], O_, 8, 0.95)
        for p in pts:
            c.line([(p[0], y0), p], GR, 3, 0.6)
            glow(c, p, 13, O_)
        c.line([(30, y0), (870, y0)], GR, 2, 0.5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part2_slide04_topic3_opener.gif', 18, 64, dither='none')

# FIGURE A3_part2_slide11_topic4_opener.gif
#        A3, part 2, "How does the number reach the computer?" | topic A3.4 Buses and drivers
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py o4
if do('o4'):
    S = 900
    N = 96
    fr = []
    C0 = (450, 450)
    dv = [(450 + 330 * c_(a), 450 - 330 * s_(a)) for a in np.radians([90, 30, -30, -90, -150, 150])]
    cols = [T_, O_, (0.95, 0.66, 0.23), T_, (0.60, 0.55, 0.92), (0.40, 0.76, 0.50)]
    rate = [1, 4, 2, 8, 1, 3]
    sz = [18, 8, 12, 6, 24, 10]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        for p, cl in zip(dv, cols):
            c.line([C0, p], GR, 5, 0.45)
        for i, (p, cl) in enumerate(zip(dv, cols)):
            for j in range(rate[i]):
                z = (u * 1.0 + j / rate[i]) % 1
                z = z
                q = (p[0] + (C0[0] - p[0]) * z, p[1] + (C0[1] - p[1]) * z)
                glow(c, q, sz[i], cl)
            c.rrect(p[0] - 58, p[1] - 58, 116, 116, 20, fill=(0.19, 0.26, 0.32), stroke=cl, lw=5)
            if i == 0:
                [c.line([(p[0] - 30 + 15 * m, p[1] + 22), (p[0] - 30 + 15 * m, p[1] + 22 - h)], cl, 8) for m, h in enumerate((14, 30, 44, 26, 10))]
            if i == 1:
                c.circ(*p, 30, stroke=cl, w=7)
                c.line([p, (p[0] + 22, p[1] - 20)], cl, 7)
            if i == 2:
                c.rrect(p[0] - 36, p[1] - 24, 72, 48, 8, stroke=cl, lw=7)
                c.circ(*p, 13, fill=cl)
            if i == 3:
                [c.line([(p[0] - 30, p[1] + m), (p[0] + 30, p[1] + m)], cl, 7) for m in (-20, 0, 20)]
            if i == 4:
                c.circ(*p, 9, fill=cl)
                [arc(c, p, r_, -0.7, 0.7, cl, 7) for r_ in (22, 36)]
                [arc(c, p, r_, pi - 0.7, pi + 0.7, cl, 7) for r_ in (22, 36)]
            if i == 5:
                c.circ(*p, 32, stroke=cl, w=7)
                [c.line([p, (p[0] + 30 * c_(a), p[1] + 30 * s_(a))], cl, 7) for a in (0, 2.1, 4.2)]
        c.rrect(C0[0] - 85, C0[1] - 85, 170, 170, 26, fill=(0.94, 0.96, 0.97))
        c.rrect(C0[0] - 45, C0[1] - 45, 90, 90, 12, fill=DK)
        [c.line([(C0[0] - 60 + 0 * m, C0[1] - 30 + 20 * m), (C0[0] - 45, C0[1] - 30 + 20 * m)], DK, 6) for m in range(4)]
        [c.line([(C0[0] + 45, C0[1] - 30 + 20 * m), (C0[0] + 60, C0[1] - 30 + 20 * m)], DK, 6) for m in range(4)]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part2_slide11_topic4_opener.gif', 18, 96, dither='none')

# FIGURE A3_part2_slide18_topic5_opener.gif
#        A3, part 2, "Is it the right number?" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py o5
if do('o5'):
    sp = mujoco.MjSpec()
    board(sp)
    S = 840
    R = Robot(spec=sp, w=S, h=S, ss=2, fovy=28, amb=0.62)
    v = ([0, 0, 0], 0.92, 0, 0)
    R.view(*v)
    P = Cam(*v, 28, S, S)
    N = 90
    fr = []
    B = np.column_stack([[0, -1, 0], [0, 0, 1], [-1, 0, 0.0]])
    CC = [(0.93, 0.25, 0.2), (0.96, 0.55, 0.15), (0.9, 0.8, 0.2), (0.25, 0.75, 0.35), (0.2, 0.7, 0.85), (0.45, 0.40, 0.95)]
    for k in range(N):
        u = 2 * pi * k / N
        Rm = rz(0.55 * s_(u)) @ ry(0.42 * c_(u)) @ rx(0.25 * s_(2 * u) + 0.12) @ B
        setb(R, 'bd', (0, 0, 0), Rm)
        c = from_arr(over(R.frame(), DKB))
        pts = [P(Rm @ np.array([(i + 1 - (NX + 1) / 2 + 0.5 - 0.5) * SQ + 0 * SQ, (j + 1 - (NY + 1) / 2) * SQ, 0.0006])) for j in range(NY) for i in range(NX)]
        pts = [P(Rm @ np.array([(i + 0.5 - NX / 2) * SQ, (j + 0.5 - NY / 2) * SQ, 0.0006])) for j in range(NY) for i in range(NX)]
        m = int(min(1, k / (N * 0.55)) * len(pts)) if 0 else len(pts)
        c.line(pts[:m], (0.95, 0.55, 0.2), 3, 0.75)
        [c.circ(*p, 10, stroke=CC[i // NX], w=5) for i, p in enumerate(pts[:m])]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part2_slide18_topic5_opener.gif', 18, 48)
    R.r.close()

# FIGURE A3_part2_slide26_topic6_opener.gif
#        A3, part 2, "When was it true?" | topic A3.6 Time synchronisation
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py o6
if do('o6'):
    S = 900
    N = 132
    fr = []

    def clock(c, o, R, h, col, arcto=None):
        c.circ(*o, R, fill=(0.94, 0.96, 0.97))
        c.circ(*o, R, stroke=col, w=10)
        [
            c.line([(o[0] + R * 0.86 * s_(a), o[1] - R * 0.86 * c_(a)), (o[0] + R * 0.76 * s_(a), o[1] - R * 0.76 * c_(a))], GRY, 6)
            for a in np.arange(12) * pi / 6
        ]
        if arcto is not None and abs(arcto - h) > 0.02:
            k = c.c
            k.move_to(*o)
            k.arc(o[0], o[1], R * 0.70, h - pi / 2, arcto - pi / 2)
            k.close_path()
            c.col(O_, 0.45)
            k.fill()
        c.line([o, (o[0] + R * 0.70 * s_(h), o[1] - R * 0.70 * c_(h))], INK, 11)
        c.circ(*o, 16, fill=INK)

    for k in range(N):
        c = Cv(S, S, DK)
        t = k / 108
        w = 2 * pi * 3
        h1 = w * min(1.2222, t)
        h2 = h1 * 0.94 if k < 108 else h1 - (w * 1.0 * 0.06) * max(0, 1 - (k - 108) / 8) - 0
        clock(c, (235, 450), 188, h1, T_)
        clock(c, (665, 450), 188, h2, O_ if abs(h1 - h2) > 0.35 else (0.40, 0.76, 0.50), h1)
        if 104 <= k < 116:
            z = (k - 104) / 11
            c.line([(465, 250), (465 + (-10 + 0), 250)], T_, 1)
            glow(c, (330 + 240 * z, 215), 14, T_)
        fr.append(c.arr())
    j = 100
    write_gif(fr[j:] + fr[:j], GIF + 'A3_part2_slide26_topic6_opener.gif', 16, 64, dither='none')

# FIGURE A3_part2_slide33_topic9_opener.gif
#        A3, part 2, "What does the data sheet say, and what is missing?" | topic A3.9 Reading a data sheet
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py o9
if do('o9'):
    S = 900
    N = 100
    fr = []
    rows = [
        ('Range', '40 m', 'at 10% reflectivity'),
        ('Accuracy', '±2 cm', 'typical, at 25 °C'),
        ('Rate', '90 Hz', 'at low resolution'),
        ('Lifetime', '1000 h', 'then replace'),
        ('Power', '6.5 W', '15 W when starting'),
        ('Delay', 'not stated', 'ask!'),
    ]

    def page(c, z=1, o=(0, 0)):
        f = lambda x, y: ((x - o[0]) * z + o[0], (y - o[1]) * z + o[1])
        p = f(150, 70)
        c.rrect(p[0], p[1], 600 * z, 760 * z, 16 * z, fill=WHITE)
        a = f(190, 140)
        c.text(a[0], a[1], 'WONDER SENSOR X1', int(40 * z), INK, True)
        a = f(190, 180)
        c.text(a[0], a[1], 'the best sensor in the world', int(24 * z), GRY)
        for i, (l, v, w) in enumerate(rows):
            y = 250 + i * 96
            a = f(190, y)
            c.text(a[0], a[1], l, int(28 * z), INK, True)
            a = f(400, y)
            c.text(a[0], a[1], v, int(28 * z), INK, True)
            a = f(400, y + 30)
            c.text(a[0], a[1], w, int(15 * z), (0.89, 0.34, 0.18) if z > 1 else (0.70, 0.74, 0.78), z > 1)
            a = f(190, y + 48)
            b = f(710, y + 48)
            c.line([a, b], LINE, 2)

    for k in range(N):
        u = 2 * pi * k / N
        c = Cv(S, S, DK)
        page(c)
        o = (470 + 40 * s_(2 * u), 450 + 215 * s_(u))
        R = 150
        k_ = c.c
        k_.save()
        k_.arc(o[0], o[1], R, 0, 2 * pi)
        k_.clip()
        c.rrect(o[0] - R, o[1] - R, 2 * R, 2 * R, 1, fill=WHITE)
        page(c, 1.75, o)
        k_.restore()
        c.line([(o[0] + R * 0.72, o[1] + R * 0.72), (o[0] + R * 1.45, o[1] + R * 1.45)], AMB, 30)
        c.circ(*o, R, stroke=AMB, w=16)
        fr.append(c.arr())
    j = N // 4
    write_gif(fr[j:] + fr[:j], GIF + 'A3_part2_slide33_topic9_opener.gif', 16, 64, dither='none')

# FIGURE A3_part2_title_picture.jpg
#        A3, part 2, slide 1 "Can you trust a number?" | Title picture
#        only this one: python3 A3/A3_part2_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([38, 54, 67.0])
    dd = np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 560) / 720), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
    c = from_arr(bg)
    r = np.random.default_rng(8)
    y0 = 560
    X0, X1 = 960, 2000
    f = lambda x: (170 * s_((x - 900) / 150) + 70 * s_((x - 900) / 62 + 1))
    nz = cv2.GaussianBlur(r.normal(size=(1, 1400)), (0, 0), 1.6)[0] * 46
    pts = [(x, y0 - f(x) - nz[int(x - X0)] * max(0, 1 - (x - X0) / 760)) for x in np.arange(X0, X1, 1.0)]
    for w, a in ((26, 0.05), (14, 0.10), (6, 0.95)):
        for i in range(0, len(pts) - 1, 6):
            x = pts[i][0]
            al = a * min(1, (x - X0) / 160) * (1 - 0.82 * min(1, max(0, (x - 1500) / 200)))
            c.line(pts[i : i + 7], T_, w, al)
    step = 52
    q = 46
    xs = np.arange(1240, 2000, step)
    st = []
    for x in xs:
        v = round(f(x + step / 2) / q) * q
        st += [(x, y0 - v), (x + step, y0 - v)]
    for w, a in ((22, 0.07), (8, 1)):
        for i in range(0, len(st) - 1):
            x = st[i][0]
            c.line(st[i : i + 2], O_, w, a * min(1, (x - 1220) / 200))
    for x in xs:
        v = round(f(x + step / 2) / q) * q
        glow(c, (x + step / 2, y0 - v), 11, (0.95, 0.66, 0.23))
        c.line([(x + step / 2, y0 - v + 16), (x + step / 2, 870)], GR, 2, 0.35)
        c.text(x + step / 2, 912, f'{int(v/q)+8:04b}'[-4:], 19, (0.95, 0.66, 0.23), True, 'c')
    a = c.arr()
    cv2.imwrite(AS + 'A3_part2_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/A3/h1.jpg', cv2.resize(a[..., ::-1], (1000, 562)))
