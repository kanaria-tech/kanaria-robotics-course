"""New pictures of B1, part 2: topics B1.6, B1.8 and Go deeper B1.G20, B1.G21.

    .venv/bin/python B1/B1_part2_pictures_arms_small.py [cubes ellipse segment pieces]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part2_pictures_legs import save

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])


def cube(c, x, y, s, col=SENSE):
    """x, y: lower front left corner"""
    d = s * 0.38
    dark = tuple(0.72 * np.array(col))
    lite = tuple(0.55 * np.array(col) + 0.45)
    c.line([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], WHITE, 2, close=True, fill=col)
    c.line([(x, y - s), (x + d, y - s - d), (x + s + d, y - s - d), (x + s, y - s)], WHITE, 2, close=True, fill=lite)
    c.line([(x + s, y), (x + s + d, y - d), (x + s + d, y - s - d), (x + s, y - s)], WHITE, 2, close=True, fill=dark)


# FIGURE B1_part2_topic8_cubes.png | slide "Ten times smaller: which law wins?" | B1.8
if do('cubes'):
    W, H = 1240, 640
    c = Cv(W, H)
    L = [('10 cm', '1 kg', '0.6 cm²', 170, INK), ('1 cm', '1 g', '6 cm²', 40, INK), ('1 mm', '1 mg', '60 cm²', 7, ACT)]
    for i, (a, m, q, s, col) in enumerate(L):
        x0 = i * 420
        panel(c, x0, 400, H, a, 'a cube of water', INK)
        cube(c, x0 + 200 - s * 0.69, 340, s)
        c.text(x0 + 24, 424, 'weight', 30, GRY)
        c.text(x0 + 376, 424, m, 38, INK, True, 'r')
        c.text(x0 + 24, 500, 'surface for each gram', 30, GRY)
        c.text(x0 + 24, 572, q, 60, col, True)
    save(c, 'B1_part2_topic8_cubes.png')

# FIGURE B1_part2_G20_ellipse.png | slide "The error of the hand is an ellipse" | B1.G20
if do('ellipse'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    clipbox(c, 3, 3, W - 6, H - 6)
    sc = 860.0
    r = np.random.default_rng(5)
    n = 500
    e = np.column_stack([r.normal(0, 0.02, n), r.normal(0, 0.02, n), r.normal(0, math.radians(2), n)])
    for i, th in enumerate((0.0,)):
        o = (210, 330)
        X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
        c.line([X((0, 0)), X((0.8, 0))], (0.72, 0.76, 0.80), 22)
        diffbot(c, X((0, 0)), 0, 0, 0, 1.6)
        for d in e:
            c.circ(*X((d[0], d[1])), 4, fill=INK, a=0.35)
            c.circ(*X((d[0] + 0.8 * c_(d[2]), d[1] + 0.8 * s_(d[2]))), 5, fill=ACT, a=0.5)
        for q, P, col in (((0, 0), (0.02, 0.02), INK), ((0.8, 0), (0.02, 0.0343), ACT)):
            for k_ in (1, 2):
                c.line([X((q[0] + k_ * P[0] * c_(a), q[1] + k_ * P[1] * s_(a))) for a in np.linspace(0, 2 * pi, 60)], col, 5 if k_ == 2 else 3)
        h = np.array([[d[0] + 0.8 * c_(d[2]) - 0.8, d[1] + 0.8 * s_(d[2])] for d in e])
        print('sample sigma', h.std(0))
    c.c.restore()
    c.text(24, 50, 'Where the base stops, and where the hand arrives', 35, INK, True)
    c.text(24, 604, 'base: ±2 cm, ±2°', 31, INK, True)
    c.text(W - 24, 604, 'hand: ±2 cm along the arm, ±3.4 cm across', 31, ACT, True, 'r')
    save(c, 'B1_part2_G20_ellipse.png')

# FIGURE B1_part2_G21_segment.png | slide "Why friction decides whether a snake moves" | B1.G21
if do('segment'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    pts = [(120 + 9 * t, 300 - 105 * s_(t / 60 * 2 * pi)) for t in np.linspace(0, 112, 120)]
    c.line(pts, (0.62, 0.83, 0.70), 40)
    j = 62
    p = pts[j]
    a = math.atan2(-(pts[j + 1][1] - pts[j - 1][1]), pts[j + 1][0] - pts[j - 1][0])
    t, n = np.array((c_(a), -s_(a))), np.array((-s_(a), -c_(a)))
    c.line([tuple(np.array(p) - 48 * t), tuple(np.array(p) + 48 * t)], GRN, 42)
    p = np.array(p)
    c.arrow(*p, *(p + 170 * t), SENSE, 9, 26)
    c.arrow(*p, *(p + 170 * n), THINK, 9, 26)
    v = 55 * t - 105 * n
    c.arrow(*p, *(p + v), INK, 9, 26)
    f = -0.35 * 55 * t + 1.6 * 105 * n
    c.arrow(*p, *(p + f * 1.35), ACT, 11, 30)
    c.text(*(p + 178 * t + (8, 10)), 't, along the body', 32, SENSE, True)
    c.text(*(p + 178 * n + (4, -16)), 'n, across', 32, THINK, True)
    c.text(*(p + v + (16, 26)), 'speed over the ground', 32, INK, True)
    c.text(*(p + f * 1.35 + (-22, 6)), 'friction', 34, ACT, True, 'r')
    c.text(24, 50, 'One segment of a snake robot, seen from above', 35, INK, True)
    save(c, 'B1_part2_G21_segment.png')

# FIGURE B1_part2_G21_pieces.png | slide "One arc is a formula, three arcs are an arm" | B1.G21
if do('pieces'):
    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 620.0

    def arcs(o, ks, L, cols):
        T, q = np.array(o, float), pi / 2
        for k, col in zip(ks, cols):
            pt = []
            for s in np.linspace(0, L, 40):
                x, y = ((s_(q) - s_(q - k * s)) / k, -(c_(q) - c_(q - k * s)) / k) if abs(k) > 1e-6 else (s * c_(q), s * s_(q))
                pt.append((T[0] + x * sc, T[1] - y * sc))
            c.line(pt, col, 40)
            T, q = np.array(pt[-1]), q - k * L
            c.circ(*T, 13, fill=WHITE, stroke=INK, w=4)
        return T, q

    c.rrect(150, 520, 140, 26, 6, fill=INK)
    T, q = arcs((220, 520), [5.0], 0.4, [SENSE])
    print('one piece', (T - (220, 520)) / sc, math.degrees(pi / 2 - q))
    c.text(40, 50, 'one piece', 35, SENSE, True)
    c.text(40, 90, 'length 0.40 m, curvature 5 per metre', 30, GRY)
    c.rrect(720, 520, 140, 26, 6, fill=INK)
    T, q = arcs((790, 520), [3.0, -4.0, 6.0], 0.25, [SENSE, THINK, ACT])
    c.text(660, 50, 'three pieces in a row', 35, INK, True)
    c.text(660, 90, 'curvatures 3, −4 and 6 per metre', 30, GRY)
    save(c, 'B1_part2_G21_pieces.png')
