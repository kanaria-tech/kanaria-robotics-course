import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E4_courier_robot_model import *
from canvas2d import *

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.72, 0.25)
GN = (0.40, 0.76, 0.50)
GR = (0.55, 0.63, 0.70)
CAB = [
    ('battery', 'board', Y_),
    ('battery', 'computer', Y_),
    ('board', 'motor0', O_),
    ('board', 'motor1', O_),
    ('board', 'motor2', O_),
    ('board', 'motor3', O_),
    ('lidar', 'computer', T_),
    ('camera', 'computer', T_),
    ('computer', 'board', V_),
]


def curve(p, q, sag, n=40):
    p, q = np.array(p), np.array(q)
    m = (p + q) / 2 + np.array([0, sag])
    return [tuple((1 - t) ** 2 * p + 2 * (1 - t) * t * m + t * t * q) for t in np.linspace(0, 1, n)]


def cables(c, P, k, M=None, ph=None, w=1.0, al=1.0):
    for i, (a, b, cl) in enumerate(CAB):
        A, B = P(anchor(a, k, M)), P(anchor(b, k, M))
        L = curve(A, B, 26 * w + (i % 3) * 10 * w)
        for ww, z in ((16, 0.10), (9, 0.20), (3.4, 0.9)):
            c.line(L, cl, ww * w, al * z)
        if ph is not None:
            for s in (0, 0.5):
                u = (ph * (1 + (i % 2)) + s + i * 0.13) % 1
                x, y = L[int(u * 39)]
                c.circ(x, y, 13 * w, fill=cl, a=0.35)
                c.circ(x, y, 6.5 * w, fill=(1, 1, 1))


def bgd(W, H, cx, cy, rx_, ry_):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([38, 54, 67.0])
    dd = np.clip(1 - np.hypot((xx - cx) / rx_, (yy - cy) / ry_), 0, 1)[..., None]
    return np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)


# FIGURE E4_title_picture.jpg
#        deck E4, "Does it all fit together?" | Title picture
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    c = from_arr(bgd(W, H, 1450, 600, 1100, 800))
    R = robot(W, H, ss=2, fovy=26)
    v = ([0.02, -0.70, 0.46], 4.3, 215, -15)
    P = Cam(*v, 26, W, H)
    R.view(*v)
    k = 0.92
    for x in np.arange(-2, 3.1, 0.25):
        c.line([P((x, -3.4, -0.12)), P((x, 1.6, -0.12))], GR, 1.6, 0.10)
    for y in np.arange(-3.4, 1.7, 0.25):
        c.line([P((-2, y, -0.12)), P((3, y, -0.12))], GR, 1.6, 0.10)
    place(R, k)
    im = over(R.frame(), c.arr())
    c = from_arr(im)
    cables(c, P, k, ph=0.3, w=1.5)
    cv2.imwrite(AS + 'E4_title_picture.jpg', c.arr()[..., ::-1], [1, 92])
    R.r.close()

# FIGURE E4_opening_courier.png
#        deck E4, "Our robot for today: the courier" | Opening
# FIGURE E4_opening_exploded.png
#        deck E4, "Every part works, and still the robot does not" | Opening, chapter E4 of the book
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py port
if do('port'):
    R = robot(900, 900, ss=2, fovy=28)
    R.view([0.02, 0, 0.36], 2.25, 215, -15)
    place(R, 0)
    save(trim(R.frame()), AS + 'E4_opening_courier.png')
    R.view([0.05, 0, 0.60], 4.1, 215, -16)
    place(R, 0.92)
    save(trim(R.frame()), AS + 'E4_opening_exploded.png')
    R.r.close()

# FIGURE E4_topic1_opener.gif
#        deck E4, "Does it fit on paper?" | topic E4.1 Requirements and budgets
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o1
if do('o1'):
    S = 760
    N = 66
    fr = []
    CL = [T_, V_, Y_, GN, O_]
    for k in range(N):
        c = Cv(S, S, DK)
        u = 2 * pi * k / N
        h = [0.62 + 0.16 * s_(u + i * 1.25) + 0.10 * s_(2 * u + i * 2.1) for i in range(5)]
        h[2] += 0.16 * max(0, s_(u + 0.6))
        h[4] += 0.22 * max(0, s_(u - 0.5))
        for i, (cl, x) in enumerate(zip(CL, h)):
            X = 110 + i * 118
            Y = 640
            L = x * 560
            bad = x > 0.80
            q = O_ if bad else (T_ if i == 4 else cl)
            c.rrect(X - 10, Y - L - 10, 88, L + 20, 14, fill=q, a=0.12)
            c.rrect(X, Y - L, 68, L, 10, fill=q, a=0.92)
            if bad:
                c.circ(X + 34, Y - L - 30, 9, fill=O_)
        c.line([(70, 640 - 0.80 * 560), (690, 640 - 0.80 * 560)], WHITE, 4, 0.85, dash=[16, 14])
        c.line([(70, 642), (690, 642)], GR, 3, 0.6)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic1_opener.gif', 15, 96)

# FIGURE E4_topic2_opener.gif
#        deck E4, "Why do parts not like each other?" | topic E4.2 Integration and debugging
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o2
if do('o2'):
    S = 760
    N = 60
    R = robot(S, S, ss=2, fovy=28)
    v = ([0.05, 0, 0.50], 4.2, 215, -15)
    P = Cam(*v, 28, S, S)
    R.view(*v)
    place(R, 0.92)
    im = over(R.frame(), DKB)
    R.r.close()
    fr = []
    for i in range(N):
        c = from_arr(im)
        cables(c, P, 0.92, ph=i / N, w=0.95)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic2_opener.gif', 15, 160)

# FIGURE E4_topic3_opener.gif
#        deck E4, "Buy it or build it?" | topic E4.3 Buy or build
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o3
if do('o3'):
    S = 720
    N = 60
    R = robot(S, S, ss=2, fovy=28)
    fr = []
    for i in range(N):
        u = i / N
        k = 1.0 * ease(min(1, max(0, (u - 0.06) / 0.30))) * (1 - ease(min(1, max(0, (u - 0.62) / 0.26))))
        R.view([0.05 * k, 0, 0.34 + 0.19 * k], 2.6 + 1.75 * k, 215 + 18 * s_(2 * pi * u), -15)
        place(R, k)
        fr.append(over(R.frame(), DKB))
    j = 30
    write_gif(fr[j:] + fr[:j], GIF + 'E4_topic3_opener.gif', 14, 160)
    R.r.close()

# FIGURE E4_topic4_opener.gif
#        deck E4, "What breaks first?" | topic E4.4 Reliability and maintenance
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o4
if do('o4'):
    S = 760
    N = 96
    fr = []
    rooms = [(50, 60, 175, 170), (300, 60, 140, 170), (515, 60, 195, 170), (50, 530, 175, 170), (300, 530, 140, 170), (515, 530, 195, 170)]
    RT = [lambda s: (60 + 640 * s, 300), lambda s: (700 - 640 * s, 460), lambda s: (262, 60 + 640 * s), lambda s: (477, 700 - 640 * s)]

    def pos(i, t):
        s = (t / N * [1, 1, 1, 1][i] + [0.1, 0.55, 0.3, 0.8][i]) % 1
        return RT[i](s), s

    ST, EN = 30, 66

    def tm(k):
        return k if k < ST else (ST if k < EN else ST + (k - EN) * (N - ST) / (N - EN))

    for k in range(N):
        c = Cv(S, S, DK)
        for x, y, w, h in rooms:
            c.rrect(x, y, w, h, 10, fill=(0.18, 0.25, 0.31), stroke=GR, lw=3, a=0.8)
        c.rrect(40, 265, 680, 235, 10, stroke=GR, lw=1, a=0.0)
        for i in range(4):
            t = tm(k) if i == 0 else k
            (x, y), s = pos(i, t)
            f = min(1, s / 0.05, (1 - s) / 0.05)
            bad = i == 0 and ST <= k < EN - 6
            cl = O_ if bad else T_
            for q in range(1, 9):
                (a, b), s2 = pos(i, t - q * 1.0 if not bad else t)
                if s2 < s and not bad:
                    c.circ(a, b, 9 - q * 0.8, fill=T_, a=f * (0.45 - q * 0.05))
            if bad:
                r = (k * 4) % 60
                c.circ(x, y, 20 + r, stroke=O_, w=4, a=max(0, 1 - r / 60) * 0.9)
            c.circ(x, y, 17, fill=cl, a=f)
            c.circ(x, y, 6, fill=WHITE, a=f)
            if i == 0:
                B0 = (x, y)
        if ST + 6 <= k < EN + 10:
            bx = pos(0, ST)[0]
            u = ease((k - ST - 6) / 14) if k < EN - 6 else 1 - ease((k - EN + 6) / 14)
            px, py = 580, 600
            x = px + (bx[0] + 34 - px) * u
            y = py + (bx[1] + 0 - py) * u
            c.circ(x, y, 20, fill=Y_, a=0.25)
            c.circ(x, y, 12, fill=Y_)
        fr.append(c.arr())
    j = 48
    write_gif(fr[j:] + fr[:j], GIF + 'E4_topic4_opener.gif', 14, 96)

# FIGURE E4_topic5_opener.gif
#        deck E4, "What could go wrong?" | topic E4.5 V-model and failure analysis
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o5
if do('o5'):
    S = 760
    N = 72
    fr = []
    VP = [(90, 120), (380, 650), (670, 120)]
    lv = [0.12, 0.40, 0.68]

    def at(s):
        s = max(0, min(1, s))
        return np.array(VP[0]) + (np.array(VP[1]) - np.array(VP[0])) * s * 2 if s < 0.5 else np.array(VP[1]) + (np.array(VP[2]) - np.array(VP[1])) * (s * 2 - 1)

    for k in range(N):
        s = k / N * 1.12
        c = Cv(S, S, DK)
        for w, a in ((30, 0.08), (17, 0.14), (6, 0.5)):
            c.line(VP, GR, w, a)
        p = [tuple(at(x)) for x in np.linspace(0, min(s, 1), 60)]
        for w, a in ((30, 0.12), (17, 0.22), (6, 1)):
            c.line(p, V_, w, a)
        q = [tuple(at(x)) for x in np.linspace(0.5, min(s, 1), 40)] if s > 0.5 else None
        if q:
            for w, a in ((30, 0.12), (17, 0.22), (7, 1)):
                c.line(q, GN, w, a)
        for i, l in enumerate(lv):
            A, B = at(l / 2), at(1 - l / 2)
            on = s > 1 - l / 2
            r = 26
            c.line([tuple(A + [r + 8, 0]), tuple(B - [r + 8, 0])], GN if on else GR, 5 if on else 3, 0.95 if on else 0.35, dash=None if on else [10, 12])
            c.circ(*A, r, fill=V_ if s > l / 2 else (0.24, 0.32, 0.38))
            c.circ(*B, r, fill=GN if on else (0.24, 0.32, 0.38))
        c.circ(*VP[1], 30, fill=O_ if s > 0.5 else (0.24, 0.32, 0.38))
        x, y = at(min(1, s))
        c.circ(x, y, 26, fill=WHITE, a=0.25) if s <= 1 else 0
        c.circ(x, y, 13, fill=WHITE) if s <= 1 else 0
        fr.append(c.arr())
    j = 62
    write_gif(fr[j:] + fr[:j], GIF + 'E4_topic5_opener.gif', 14, 96)

# FIGURE E4_topic6_opener.gif
#        deck E4, "It worked last Friday" | topic E4.6 Versions of everything
#        only this one: python3 E4/E4_title_picture_and_opener_animations.py o6
if do('o6'):
    S = 760
    N = 90
    fr = []
    ND = [(0, 0), (1, 0), (2, 1), (3, 0), (3, 1), (4, 1), (5, 0), (6, 2), (6, 0), (7, 2), (8, 0), (9, 0)]
    E_ = [(0, 1), (1, 2), (1, 3), (2, 4), (4, 5), (3, 6), (5, 6), (6, 7), (6, 8), (7, 9), (8, 10), (9, 10), (10, 11)]
    CL = [T_, V_, Y_]
    XY = lambda n: (100 + n[1] * 165 + (0), 690 - n[0] * 68)
    for k in range(N):
        c = Cv(S, S, DK)
        t = k / (N - 22) * len(ND)
        for a, b in E_:
            if b <= t:
                u = ease(min(1, (t - b) * 1.4)) if t - b < 1 else 1
                p, q = XY(ND[a]), XY(ND[b])
                m1, m2 = (p[0], (p[1] + q[1]) / 2), (q[0], (p[1] + q[1]) / 2)
                L = [
                    tuple((1 - s) ** 3 * np.array(p) + 3 * (1 - s) ** 2 * s * np.array(m1) + 3 * (1 - s) * s * s * np.array(m2) + s**3 * np.array(q))
                    for s in np.linspace(0, u, 30)
                ]
                cl = CL[max(ND[a][1], ND[b][1])]
                c.line(L, cl, 15, 0.18)
                c.line(L, cl, 6, 0.95)
        for i, n in enumerate(ND):
            if i <= t:
                r = min(1, (t - i) * 3)
                x, y = XY(n)
                cl = CL[n[1]]
                c.circ(x, y, 26 * r, fill=cl, a=0.22)
                c.circ(x, y, 17 * r, fill=cl)
                c.circ(x, y, 7 * r, fill=WHITE)
        tags = {3: 'v1', 8: 'v2', 11: 'v3'}
        for i, tg in tags.items():
            if t > i + 0.8:
                x, y = XY(ND[i])
                c.line([(x + 30, y), (545, y)], GR, 2.5, 0.5, dash=[6, 8]) if 0 else 0
                X = 590
                c.line([(x + 32, y), (X - 70, y)], GR, 2.5, 0.45, dash=[7, 9])
                c.rrect(X - 54, y - 18, 108, 38, 8, fill=T_)
                c.rrect(X - 30, y - 46, 60, 30, 5, fill=WHITE)
                [c.circ(X + d, y + 22, 12, fill=(0.08, 0.11, 0.14)) for d in (-32, 32)]
                c.text(X + 72, y + 12, tg, 34, WHITE, True)
        fr.append(c.arr())
    j = N - 16
    write_gif(fr[j:] + fr[:j], GIF + 'E4_topic6_opener.gif', 13, 96)
