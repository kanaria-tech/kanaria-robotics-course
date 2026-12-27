import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
W, H = 1240, 760
J = json.load(open((ROOT + '/E5/E5_chart_data.json'))) if os.path.exists((ROOT + '/E5/E5_chart_data.json')) else {}


def base(w=W, h=H):
    c = Cv(w, h)
    c.rrect(0, 0, w, h, 18, fill=LT)
    return c


wg = lambda fr, n, fps=14, hold=14, col=96: write_gif(fr, GIF + full_name(n + '.gif'), fps, col, 'none', hold)
# ───────── threshold sweeps over the scores of one real bed

# FIGURE E5_topic1_cut.gif
#        E5, "Move the threshold and count the mistakes" | topic E5.1
#        only this one: python3 E5/E5_animations_cutting_payback_surgery.py cut
if do('cut'):
    import E5_exercise_without_webots as F

    t, b = F.run(LEAD=0.15)
    R = []
    for q in b.truth:
        n = min(b.plants, key=lambda p: math.hypot(p.x - q['x'], p.y - q['y']))
        if math.hypot(n.x - q['x'], n.y - q['y']) < 0.05:
            R.append((q['n'][0] == 'W', n.p))
    rng = np.random.default_rng(4)
    jj = rng.uniform(-1, 1, len(R))
    nw = sum(1 for r in R if r[0])
    nl = len(R) - nw
    print('plants', nl, nw)
    cost = lambda t: (sum(1 for w, p in R if w and p <= t), sum(1 for w, p in R if not w and p > t))
    T = np.linspace(0, 1, 101)
    CC = [10 * cost(t)[0] + 60 * cost(t)[1] for t in T]
    print('best', T[int(np.argmin(CC))], min(CC), 'at .5', CC[50], 'at .87', CC[87], cost(0.5), cost(0.87), cost(0.1), CC[10])
    json.dump(dict(cut=[*cost(0.5), CC[50], *cost(0.87), CC[87], *cost(0.1), CC[10], nl, nw]), open((ROOT + '/E5/E5_cutting_animation.json'), 'w'))
    X = lambda p: 90 + p * 1060
    fr = []
    N = 80
    Y0, Y1 = 640, 470
    cy = lambda v: Y0 - min(v, 1500) / 1500 * (Y0 - Y1)
    for k in range(N):
        u = k / (N - 1)
        th = 0.06 + 0.91 * ease(u / 0.8) if u < 0.8 else 0.97 - 0.10 * ease((u - 0.8) / 0.2)  # over the whole scale, then back to 0.87
        m, f = cost(th)
        c = base()
        c.text(40, 52, 'Every dot is one plant of the bed', 34, INK, True)
        c.text(40, 90, 'left: the network says lettuce, right: it says weed', 28, GRY)
        c.rrect(X(th), 112, X(1) - X(th) + 24, 300, 10, fill=ACT, a=0.10)
        c.text(X(1) + 14, 142, 'spray', 28, ACT, True, 'r') if th < 0.86 else None
        for (w, p), j in zip(R, jj):
            x = X(p)
            y = (205 if not w else 340) + j * 44
            bad = (w and p <= th) or (not w and p > th)
            c.circ(x, y, 10, fill=(ACT if w else SENSE), a=0.95 if not bad else 0.95)
            if bad:
                c.circ(x, y, 17, stroke=INK, w=4)
        c.text(40, 284, 'lettuce', 26, SENSE, True)
        c.text(40, 424, 'weed', 26, ACT, True)
        c.line([(X(th), 112), (X(th), Y0)], THINK, 5)
        c.rrect(X(th) - 62, 414, 124, 42, 12, fill=THINK)
        c.text(X(th), 445, '%.2f' % th, 28, WHITE, True, 'c')
        c.line([(X(0), Y0), (X(1), Y0)], INK, 3)
        i = int(round(th * 100))
        far = i if u < 0.8 else 97
        c.line([(X(T[q]), cy(CC[q])) for q in range(6, far + 1)], INK, 6) if far > 6 else None
        c.circ(X(th), cy(10 * m + 60 * f), 10, fill=INK)
        c.text(X(1), Y0 + 36, 'cost of the mistakes', 28, GRY, al='r') if 1 else None
        c.text(40, Y0 + 84, f'{f} lettuce{"" if f == 1 else "s"} hit × 60', 32, SENSE, True)
        c.text(450, Y0 + 84, f'{m} weed{"" if m == 1 else "s"} missed × 10', 32, ACT, True)
        c.text(1200, Y0 + 84, f'{10*m+60*f:,} cents', 38, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_topic1_cut.gif', 12, 96, 'none', 24)
# ───────── when does a robot pay

# FIGURE E5_topic2_pay.gif
#        E5, "When does a robot pay?" | topic E5.2
#        only this one: python3 E5/E5_animations_cutting_payback_surgery.py pay
if do('pay'):
    fr = []
    N = 60
    x0, y0, x1, y1 = 130, 610, 1190, 120
    lx = lambda n: x0 + (math.log10(n) - 2) / 4 * (x1 - x0)
    ly = lambda v: y0 - (math.log10(min(max(v, 0.03), 300)) - math.log10(0.1)) / (math.log10(100) - math.log10(0.1)) * (y0 - y1)
    ns = np.logspace(2, 6, 90)
    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N)
        S = 20000 * (5000 / 20000) ** u
        c = base()
        a = S / 1.6
        b = (300000 - S) / 0.35
        c.c.save()
        c.c.rectangle(x0, y1 - 10, x1 - x0, y0 - y1 + 10)
        c.c.clip()
        c.rrect(lx(a), y1, lx(min(b, 1e6)) - lx(a), y0 - y1, 6, fill=SENSE, a=0.13)
        for f, cl in ((lambda n: 2.0, GRY), (lambda n: 300000 / n + 0.05, THINK), (lambda n: S / n + 0.4, SENSE)):
            c.line([(lx(n), ly(f(n))) for n in ns], cl, 7)
        c.c.restore()
        c.line([(x0, y0), (x1, y0)], INK, 3)
        c.line([(x0, y0), (x0, y1 - 10)], INK, 3)
        for n, t in ((1e2, '100'), (1e3, '1,000'), (1e4, '10,000'), (1e5, '100,000'), (1e6, '1 million')):
            c.line([(lx(n), y0), (lx(n), y0 + 10)], INK, 3)
            c.text(lx(n) if n < 1e6 else x1 + 20, y0 + 44, t, 28, GRY, al='c' if n < 1e6 else 'r')
        for v, t in ((0.1, '0.10 €'), (1, '1 €'), (10, '10 €'), (100, '100 €')):
            c.line([(x0 - 8, ly(v)), (x1, ly(v))], LINE, 1.5)
            c.text(x0 - 14, ly(v) + 9, t, 26, GRY, al='r')
        c.text(40, 54, 'Cost of one piece', 34, INK, True)
        c.text(1200, 54, 'robot, once per product: %s €' % format(int(round(S, -2)), ','), 32, SENSE, True, 'r')
        c.text(lx(120), ly(2.0) - 16, 'by hand', 30, GRY, True)
        c.text(lx(2.2e4), ly(24), 'special machine', 30, THINK, True)
        c.text(lx(9e4), ly(0.4) - 60 if 0 else ly(0.62) - 22, 'robot', 30, SENSE, True)
        for z in (a, b):
            if z < 1e6:
                c.circ(lx(z), ly(2.0) if z == a else ly(S / z + 0.4), 12, fill=ACT)
        c.text(lx(a), y0 - 20, 'from %s pieces' % format(int(round(a, -2)), ','), 28, ACT, True, 'c' if lx(a) > 330 else 'l')
        c.text(660, y0 + 100, 'pieces of the same product', 28, GRY, al='c')
        fr.append(c.arr())
    i0 = 0  # the first picture shows the prices of the slide: 20,000 euros
    write_gif(fr[i0:] + fr[:i0], GIF + 'E5_topic2_pay.gif', 9, 96, 'none', 0, 18)
# ───────── tremor and scaling

# FIGURE E5_slide21_topic3_tremor.gif
#        E5, slide 21 "The robot does not operate, it translates" | topic E5.3 Medicine and surgery | book: Figure 39.6 (page 599)
#        only this one: python3 E5/E5_animations_cutting_payback_surgery.py tremor
if do('tremor'):
    dt = 0.01
    n = 600
    t = np.arange(-300, n) * dt
    rng = np.random.default_rng(2)
    w = 2 * pi / 6
    pl = np.column_stack([10 * np.cos(w * t), 6 * np.sin(2 * w * t)])
    tr = np.zeros_like(pl)
    for f, a in ((8.3, 0.30), (9.4, 0.34), (10.7, 0.22)):
        tr += a * np.column_stack([np.sin(2 * pi * f * t + rng.uniform(0, 6)), np.sin(2 * pi * f * t + rng.uniform(0, 6))])
    hand = pl + tr
    al = dt * 2 * pi * 2.0
    y1 = hand[0].copy()
    y2 = hand[0].copy()
    out = []
    for h in hand:
        y1 += al * (h - y1)
        y2 += al * (y1 - y2)
        out.append(y2.copy())
    out = np.array(out) / 5
    hand = hand[300:]
    pl = pl[300:]
    out = out[300:]
    best = min(range(0, 40), key=lambda d: np.mean(np.sum((out[40:] - pl[40 - d : len(pl) - d] / 5) ** 2, 1)))
    eh = np.sqrt(np.mean(np.sum((hand - pl) ** 2, 1)))
    es = eh / 5
    eo = np.sqrt(np.mean(np.sum((out[40:] - pl[40 - best : len(pl) - best] / 5) ** 2, 1)))
    print('hand rms', eh, 'scaled', es, 'filtered', eo, 'delay', best * dt)
    fr = []
    s = 22
    C1, C2 = (315, 400), (925, 400)
    for k in range(75):
        m = (k + 1) * 8 - 1
        c = base()
        panel(c, 16, 592, H - 32, 'The hand', 'moves 20 mm', INK, 16)
        panel(c, 632, 592, H - 32, 'The instrument', 'moves 4 mm, shown 5 times larger', SENSE, 16)
        for C_, q, cl, g in ((C1, hand, INK, 1), (C2, out * 5, SENSE, 1)):
            P = lambda p: (C_[0] + p[0] * s, C_[1] - p[1] * s)
            c.line([P(p) for p in pl[::6]], LINE, 12, close=True)
            c.line([P(p) for p in q[max(0, 0) : m + 1 : 2]], cl, 3.5)
            c.circ(*P(q[m]), 13, fill=ACT)
        c.text(40, 690, 'error %.2f mm' % eh, 38, INK, True)
        c.text(656, 690, 'error %.2f mm' % eo, 38, SENSE, True)
        c.text(1200, 690, '%.2f s later' % (best * dt), 30, GRY, al='r')
        fr.append(c.arr())
    wg(fr, 'e5_tremor', 14, 16)
# ───────── keyhole

# FIGURE E5_slide22_topic3_pivot.gif
#        E5, slide 22 "Working through a hole of eight millimetres" | topic E5.3 Medicine and surgery | book: Figure 39.6 (page 599)
#        only this one: python3 E5/E5_animations_cutting_payback_surgery.py pivot
if do('pivot'):
    fr = []
    N = 72
    hole = (620, 360)
    L1, L2 = 300, 230
    for k in range(N):
        a = 2 * pi * k / N
        h = (620 + 185 * s_(a), 150 + 42 * s_(2 * a))
        d = np.array(hole) - h
        dl = np.hypot(*d)
        u = d / dl
        ins = 560 - dl
        tip = np.array(hole) + u * ins
        c = base()
        c.rrect(60, 372, 1120, 24, 6, fill=(0.93, 0.75, 0.66))
        c.rrect(60, 396, 1120, 300, 14, fill=(0.98, 0.90, 0.86))
        c.rrect(596, 366, 48, 36, 8, fill=LT)
        pt = []
        for q in range(0, k + 1):
            aa = 2 * pi * q / N
            hh = (620 + 185 * s_(aa), 150 + 42 * s_(2 * aa))
            dd = np.array(hole) - hh
            ll = np.hypot(*dd)
            pt.append((hh, np.array(hole) + dd / ll * (560 - ll)))
        if k > 1:
            c.line([p[0] for p in pt], THINK, 4, 0.6)
            c.line([p[1] for p in pt], ACT, 4, 0.7)
        c.line([h, tuple(tip)], INK, 15)
        c.line([h, tuple(tip)], (0.55, 0.62, 0.68), 6)
        c.rrect(h[0] - 44, h[1] - 30, 88, 56, 14, fill=THINK)
        e = np.array([-u[1], u[0]])
        [c.line([tuple(tip), tuple(tip + u * 26 + e * z)], ACT, 8) for z in (-12, 12)]
        c.circ(*hole, 15, stroke=GRN, w=6)
        c.text(660, 350, 'this point does not move', 29, GRN, True)
        c.text(60, 64, 'outside', 34, THINK, True)
        c.text(60, 660, 'inside', 34, ACT, True)
        vx = c_(a)
        c.arrow(h[0] + (70 if vx > 0 else -70), h[1], h[0] + (150 if vx > 0 else -150), h[1], THINK, 7, 24) if abs(vx) > 0.35 else None
        c.arrow(tip[0] - (50 if vx > 0 else -50), tip[1] + 16, tip[0] - (125 if vx > 0 else -125), tip[1] + 16, ACT, 7, 24) if abs(vx) > 0.35 else None
        c.text(1180, 64, 'hand to the right, tip to the left', 30, INK, True, 'r')
        fr.append(c.arr())
    wg(fr, 'e5_pivot', 15, 0)
