import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
from E5_animations_cutting_payback_surgery import *

S = 800
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.72, 0.25)
GN = (0.40, 0.76, 0.50)
PL = (0.62, 0.70, 0.76)
og = lambda fr, n, fps=14: write_gif(fr, GIF + full_name(n + '.gif'), fps, 96, 'none')


def glow(c, p, col, w, a=1):
    [c.line(p, col, w * k, a * z) for k, z in ((4, 0.10), (2.2, 0.22), (1, 1))]


# FIGURE E5_slide20_topic3_opener.gif
#        E5, slide 20 "In the hospital" | topic E5.3 Medicine and surgery
#        only this one: python3 E5/E5_opener_animations_more.py o3
if do('o3'):
    fr = []
    N = 72
    hole = np.array([400, 385.0])
    st = [(300 + i * 40, 635 + (14 if i % 2 else -14)) for i in range(6)]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        i = u * 5.999
        j = int(i)
        f = ease(i - j)
        a = np.array(st[min(j, 5)])
        b = np.array(st[(j + 1) % 6])
        tip = a + (b - a) * f - [0, 38 * s_(pi * f)]
        for y, al in ((385, 0.9), (393, 0.4)):
            c.line([(60, y), (372, y)], (0.93, 0.75, 0.66), 7, al)
            c.line([(428, y), (740, y)], (0.93, 0.75, 0.66), 7, al)
        c.line([(250, 635), (560, 635)], PL, 3, 0.35)
        for q in range(j + 1):
            if q < 5 and (q < j):
                glow(c, [st[q], st[q + 1]], T_, 5)
        glow(c, [st[min(j, 5)], tuple(tip)], T_, 5, 0.9)
        d = hole - tip
        d = d / np.hypot(*d)
        h = tip + d * 540
        glow(c, [tuple(tip + d * 24), tuple(h)], PL, 9)
        c.circ(*hole, 17, stroke=GN, w=5)
        e = np.array([-d[1], d[0]])
        [c.line([tuple(tip + d * 24), tuple(tip + e * z)], O_, 7) for z in (-11, 11)]
        c.rrect(h[0] - 46, h[1] - 28, 92, 56, 16, fill=V_)
        c.circ(*h, 9, fill=DK)
        fr.append(c.arr())
    og(fr, 'e5_o3', 13)

# FIGURE E5_slide27_topic4_opener.gif
#        E5, slide 27 "Where nobody can help" | topic E5.4 Space, water, disasters
#        only this one: python3 E5/E5_opener_animations_more.py o4
if do('o4'):
    fr = []
    N = 80
    rng = np.random.default_rng(1)
    stars = [(rng.uniform(0, S), rng.uniform(0, S), rng.uniform(1, 2.6), rng.uniform(0.2, 0.8)) for _ in range(90)]
    E_ = (170, 560)
    M_ = (600, 230)
    for k in range(N):
        c = Cv(S, S, DK)
        [c.circ(x, y, r, fill=WHITE, a=a) for x, y, r, a in stars]
        u = k / N
        c.circ(*E_, 92, fill=(0.20, 0.45, 0.72))
        c.c.save()
        c.c.arc(*E_, 92, 0, 2 * pi)
        c.c.clip()
        [
            c.circ(E_[0] + ((x + u * 184) % 260) - 130, E_[1] + y, r, fill=(0.35, 0.62, 0.42), a=0.9)
            for x, y, r in ((20, -30, 34), (60, 20, 26), (170, -10, 40), (210, 46, 28))
        ]
        c.c.restore()
        c.circ(*M_, 70, fill=(0.78, 0.40, 0.26))
        c.circ(M_[0] - 22, M_[1] - 14, 13, fill=(0.64, 0.30, 0.20))
        c.circ(M_[0] + 20, M_[1] + 20, 18, fill=(0.68, 0.33, 0.22))
        a = np.array(E_) + np.array([92 * 0.80, -92 * 0.60])
        b = np.array(M_) + np.array([-70 * 0.80, 70 * 0.60])
        c.line([tuple(a), tuple(b)], PL, 2.5, 0.5, dash=[5, 14])
        f = u * 2 if u < 0.5 else 2 - u * 2
        p = a + (b - a) * f
        q = a + (b - a) * max(0, min(1, f - (0.05 if u < 0.5 else -0.05)))
        glow(c, [tuple(q), tuple(p)], O_ if u < 0.5 else T_, 7)
        c.circ(*p, 11, fill=O_ if u < 0.5 else T_)
        c.text(400, 742, '%d minutes' % round(u * 40), 52, Y_, True, 'c')
        c.text(400, 694, 'question on its way' if u < 0.5 else 'answer on its way', 32, PL, al='c')
        fr.append(c.arr())
    j = N // 4
    og(fr[j:] + fr[:j], 'e5_o4', 12)

# FIGURE E5_slide38_topic6_opener.gif
#        E5, slide 38 "And you?" | topic E5.6 Companies and careers
#        only this one: python3 E5/E5_opener_animations_more.py o6
if do('o6'):
    fr = []
    N = 84
    root = (90, 410)
    L1 = [(300, 210), (300, 410), (300, 610)]
    L2 = [(520, 110), (520, 235), (520, 350), (520, 470), (520, 585), (520, 710)]
    L3 = [(720, 170), (720, 300), (720, 410), (720, 530), (720, 650)]
    E = (
        [(root, l) for l in L1]
        + [(L1[0], L2[0]), (L1[0], L2[1]), (L1[0], L2[2]), (L1[1], L2[1]), (L1[1], L2[2]), (L1[1], L2[3]), (L1[2], L2[3]), (L1[2], L2[4]), (L1[2], L2[5])]
        + [
            (L2[0], L3[0]),
            (L2[1], L3[0]),
            (L2[1], L3[1]),
            (L2[2], L3[1]),
            (L2[2], L3[2]),
            (L2[3], L3[2]),
            (L2[3], L3[3]),
            (L2[4], L3[3]),
            (L2[4], L3[4]),
            (L2[5], L3[4]),
        ]
    )
    R = [(root, L1[0], L2[1], L3[1]), (root, L1[2], L2[3], L3[3]), (root, L1[1], L2[2], L3[2]), (root, L1[2], L2[5], L3[4])]
    C_ = [T_, O_, V_, Y_]
    for k in range(N):
        c = Cv(S, S, DK)
        [c.line([a, b], PL, 3, 0.28) for a, b in E]
        [c.circ(*p, 13, fill=(0.35, 0.44, 0.51)) for p in L1 + L2 + L3]
        r = k * 4 // N
        u = (k % (N // 4)) / (N // 4) * 1.18
        p = R[r]
        col = C_[r]
        g = min(u, 1) * 3
        j = min(int(g), 2)
        f = ease(g - j) if u < 1 else 1
        pts = list(p[: j + 1]) + [(p[j][0] + (p[j + 1][0] - p[j][0]) * f, p[j][1] + (p[j + 1][1] - p[j][1]) * f)]
        glow(c, pts, col, 7)
        [c.circ(*q, 17, fill=col) for q in pts[:-1]]
        c.circ(*pts[-1], 20, fill=WHITE if u < 1 else col)
        c.circ(*root, 30, fill=WHITE)
        c.circ(*root, 17, fill=DK)
        if u >= 0.98:
            c.circ(*p[3], 34, stroke=col, w=5, a=0.8)
        fr.append(c.arr())
    j = N // 4 - 1
    og(fr[j:] + fr[:j], 'e5_o6', 12)

# FIGURE E5_slide34_topic5_opener.gif
#        E5, slide 34 "One part, many uses" | topic E5.5 Dual use
#        only this one: python3 E5/E5_opener_animations_more.py o5
if do('o5'):
    fr = []
    N = 72
    names = ['farm', 'car', 'hospital', 'rescue', 'space', 'army']
    cx, cy_ = 400, 400
    R = 268
    for k in range(N):
        c = Cv(S, S, DK)
        u = k * 6 / N
        j = int(u)
        f = u - j
        for i, n in enumerate(names):
            a = -pi / 2 + i * pi / 3
            x, y = cx + R * c_(a), cy_ + R * s_(a)
            on = max(0, 1 - abs(((u - i - 0.5 + 3) % 6) - 3) / 1.0)
            c.line([(cx + 92 * c_(a), cy_ + 92 * s_(a)), (cx + (R - 74) * c_(a), cy_ + (R - 74) * s_(a))], PL, 3, 0.35)
            if on > 0:
                glow(c, [(cx + 92 * c_(a), cy_ + 92 * s_(a)), (cx + (R - 74) * c_(a), cy_ + (R - 74) * s_(a))], Y_, 6, on)
            c.circ(x, y, 72, fill=(0.20, 0.28, 0.35))
            c.circ(x, y, 72, stroke=Y_ if on > 0.05 else PL, w=3 + 3 * on, a=0.45 + 0.55 * on)
            c.text(x, y + 10, n, 32, WHITE, on > 0.3, 'c')
        c.rrect(cx - 58, cy_ - 58, 116, 116, 20, fill=(0.16, 0.22, 0.28), stroke=PL, lw=4)
        c.circ(cx, cy_, 40, fill=(0.09, 0.13, 0.17))
        c.circ(cx, cy_, 40, stroke=T_, w=6)
        c.circ(cx, cy_, 19, fill=T_, a=0.85)
        c.circ(cx - 12, cy_ - 12, 7, fill=WHITE, a=0.9)
        fr.append(c.arr())
    og(fr, 'e5_o5', 12)
