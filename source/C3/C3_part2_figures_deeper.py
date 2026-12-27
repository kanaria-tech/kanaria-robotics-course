"""Pictures of the Go deeper part of deck C3_2.  .venv/bin/python C3/C3_part2_figures_deeper.py [motion beam unscented mahalanobis names]"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import json

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part2_numbers.json'
N_ = json.load(open(PF))
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
g_ = lambda x, m, s: np.exp(-0.5 * ((np.asarray(x) - m) / s) ** 2) / s / math.sqrt(2 * pi)
SOFT = (0.72, 0.77, 0.81)

# FIGURE C3_part2_G11_motion.png | C3.G11 motion model: turn, drive, turn
if do('motion'):
    W, H = 1240, 560
    c = Cv(W, H, WHITE)
    for j, (nm, sub, a_turn, a_way) in enumerate((('good at lengths, bad at turns', '8° per turn, 2% of the way', 8, 0.02), ('good at turns, bad at lengths', '1.5° per turn, 12% of the way', 1.5, 0.12))):
        x0 = j * 625
        panel(c, x0, 612, H, nm, sub, INK)
        r = np.random.default_rng(2)
        X = np.zeros((400, 3))
        s = 100
        T = lambda x, y: (x0 + 70 + s * x, 460 - s * y)
        path, p = [(0, 0)], np.zeros(3)
        c.c.save()
        c.c.rectangle(x0 + 4, 100, 604, H - 106)
        c.c.clip()
        for t1, d, t2 in ((0.0, 1.6, 0.35), (0.25, 1.6, 0.30), (0.25, 1.6, 0.2)):
            X[:, 2] += t1 + r.normal(size=400) * math.radians(a_turn) * 0.7
            q = d * (1 + r.normal(size=400) * a_way)
            X[:, 0] += q * np.cos(X[:, 2])
            X[:, 1] += q * np.sin(X[:, 2])
            X[:, 2] += t2 + r.normal(size=400) * math.radians(a_turn) * 0.7
            p[2] += t1
            p[:2] += d * np.array([math.cos(p[2]), math.sin(p[2])])
            p[2] += t2
            path.append(tuple(p[:2]))
            [c.circ(*T(a, b), 3, fill=THINK, a=0.4) for a, b in X[:, :2]]
        c.line([T(*q) for q in path], INK, 4, 1, [12, 9])
        c.bot(*T(0, 0), 0, 22)
        c.c.restore()
    wr('C3_part2_G11_motion.png', c)

# FIGURE C3_part2_G11_beam.png | C3.G11 sensor model of one laser beam
if do('beam'):
    W, H = 1240, 560
    c = Cv(W, H, PBf)
    X = lambda v: 70 + v * 215
    Y = lambda p: 450 - p * 120
    z = np.linspace(0.001, 5, 1000)
    zs, w = 3.0, (0.70, 0.15, 0.05, 0.10)
    lam = 1.0
    short = np.where(z < zs, lam * np.exp(-lam * z) / (1 - math.exp(-lam * zs)), 0)
    p = w[0] * g_(z, zs, 0.10) + w[1] * short + w[3] / 5
    print('beam: area', np.trapezoid(p, z) + w[2])
    poly(c, [(X(0), Y(0))] + [(X(a), Y(b)) for a, b in zip(z, p)] + [(X(5), Y(0))], THINK, 0.15)
    c.line([(X(a), Y(b)) for a, b in zip(z, p)], THINK, 6)
    c.line([(X(5), Y(0)), (X(5), Y(0.95))], THINK, 14)
    c.line([(X(0), 450), (X(5) + 20, 450)], GRY, 4)
    [c.text(X(v), 500, f'{v} m', 30, GRY, al='c') for v in range(6)]
    c.text(X(3) - 44, 130, '1  the wall, with noise', 32, SENSE, True, 'r')
    c.text(X(0.25), 340, '2  somebody stands in front', 32, ACT, True)
    c.text(X(3.35), 385, '4  anything', 32, GRY, True)
    c.text(X(5) + 18, 300, '3  no echo', 32, (0.72, 0.46, 0.05), True, 'r')
    c.text(W - 24, 544, 'measured distance. The map says: wall at 3 m', 30, GRY, al='r')
    wr('C3_part2_G11_beam.png', c)

# FIGURE C3_part2_G14_unscented.png | C3.G14 five points through the curve
if do('unscented'):
    W, H = 1240, 700
    c = Cv(W, H, WHITE)
    q = N_['banana']['30']
    r = np.random.default_rng(1)
    th, d = r.normal(size=900) * math.radians(30), 4 + r.normal(size=900) * 0.10
    for j, (nm, k, col) in enumerate((('tangent (extended filter)', 'ekf', ACT), ('five points (unscented filter)', 'ukf', GREEN))):
        x0 = j * 625
        panel(c, x0, 612, H, nm, f'{100*q[k]["inside"]:.0f}% of the points inside the 95% ellipse', col)
        s = 55  # the whole ellipse of the extended filter (10.3 m high) fits
        ox, oy = x0 + 150, 400
        T = lambda x, y: (ox + s * x, oy - s * y)
        c.c.save()
        c.c.rectangle(x0 + 4, 100, 604, H - 106)
        c.c.clip()
        [c.circ(*T(a, b), 3.2, fill=SENSE, a=0.45) for a, b in zip(d * np.cos(th), d * np.sin(th))]
        m, sd = q[k]['mean'], q[k]['sd']
        c.line([T(m[0] + 2.448 * sd[0] * math.cos(a), m[1] + 2.448 * sd[1] * math.sin(a)) for a in np.linspace(0, 2 * pi, 100)], col, 6, close=True)
        if j:
            [c.circ(*T(*p), 13, fill=INK, stroke=WHITE, w=3) for p in q['ukf']['points']]
        c.circ(*T(m[0], m[1]), 13, fill=THINK, stroke=WHITE, w=3)
        c.c.restore()
        c.bot(ox, oy, 0, 24)
    wr('C3_part2_G14_unscented.png', c)

# FIGURE C3_part2_G18_mahalanobis.png | C3.G18 distance in sigmas
if do('mahalanobis'):
    W, H = 1240, 470
    c = Cv(W, H, PBf)
    s = 260
    ox, oy = 480, 220
    T = lambda x, y: (ox + s * x, oy - s * y)
    sx, sy = 0.60, 0.15
    k = math.sqrt(9.21)
    pts = [T(k * sx * math.cos(a), k * sy * math.sin(a)) for a in np.linspace(0, 2 * pi, 100)]
    poly(c, pts, THINK, 0.15)
    c.line(pts, THINK, 6, close=True)
    c.arrow(*T(-1.45, 0), *T(-0.12, 0), INK, 5, 20)
    c.circ(*T(0, 0), 15, fill=INK)
    c.text(T(0, 0)[0] - 14, oy + 48, 'expected', 31, INK, True, 'c')
    for (x, y), nm, col, al, dx, dy in (((1.2, 0.0), 'A', GREEN, 'l', 34, 10), ((0, 0.52), 'B', ACT, 'l', 34, 10)):
        d2 = (x / sx) ** 2 + (y / sy) ** 2
        c.circ(*T(x, y), 17, fill=col)
        print('mahalanobis', nm, math.hypot(x, y), d2)
        if nm == 'A':
            c.text(T(x, y)[0] + 4, oy - 32, 'A', 34, col, True, 'c')
            c.text(1215, oy + 130, f'A: {100*x:.0f} cm away, d² = {d2:.1f}: inside', 32, col, True, 'r')
        else:
            c.text(T(x, y)[0] + 34, T(x, y)[1] + 12, f'B: {100*y:.0f} cm away, d² = {d2:.1f}: outside', 32, col, True)
    c.text(24, H - 24, 'gate: d² < 9.21 (99% of the cases)', 32, THINK, True)
    wr('C3_part2_G18_mahalanobis.png', c)

# FIGURE C3_part2_G19_names.png | C3.G19 the usual drawing of a factor graph
if do('names'):
    W, H = 1240, 420
    c = Cv(W, H, PBf)
    X = lambda i: 190 + i * 215
    y = 270

    def factor(x, y, col):
        c.rrect(x - 15, y - 15, 30, 30, 4, fill=col)

    for i in range(4):
        c.line([(X(i), y), (X(i + 1), y)], INK, 4)
        factor((X(i) + X(i + 1)) / 2, y, SENSE)
    c.line([(60, y), (X(0), y)], INK, 4)
    factor(60, y, INK)
    c.line([(X(0), y), (X(0), 110), (X(4), 110), (X(4), y)], INK, 4)
    factor((X(0) + X(4)) / 2, 110, ACT)
    c.line([(X(2), y), (X(2), 360)], INK, 4)
    factor(X(2), 368, (0.72, 0.46, 0.05))
    for i in range(5):
        c.circ(X(i), y, 40, fill=WHITE, stroke=INK, w=5)
        c.text(X(i), y + 11, f'x{i}', 34, INK, True, 'c')
    c.text((X(0) + X(4)) / 2, 74, 'loop: “x4 is the place x0”', 32, ACT, True, 'c')
    c.text((X(0) + X(1)) / 2, y + 60, 'wheels', 31, SENSE, True, 'c')
    c.text(X(2) + 34, 380, 'satellites', 31, (0.72, 0.46, 0.05), True)
    c.text(24, y - 40, 'start', 31, INK, True)
    wr('C3_part2_G19_names.png', c)
