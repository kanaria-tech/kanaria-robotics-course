"""New pictures of B1, part 1, topic B1.7, of the exercise and of Go deeper B1.G10.

    .venv/bin/python B1/B1_part1_pictures_path_following.py [past arc bends race average tracks weights]
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part1_pure_pursuit_simulation import P as PTH

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SOFT = (0.62, 0.83, 0.70)
PALE = (0.70, 0.80, 0.82)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name)


def both(c, p, q, col, w=4, hd=20):
    c.arrow(*p, *q, col, w, hd)
    c.arrow(*q, *p, col, w, hd)


# FIGURE B1_part1_topic7_old_position.gif | slide "The robot sees the past" | B1.7
if do('past'):
    W, H = 1240, 560
    n, fr = 80, []
    sc = 720.0  # px per metre
    b = 0.16
    for f in range(n):
        c = Cv(W, H)
        for i, (v, t) in enumerate(((0.4, 'Slow: 0.4 m/s'), (1.0, 'Fast: 1.0 m/s'))):
            y0 = i * 285
            c.rrect(1, y0 + 1, W - 2, 273, 18, fill=LT)
            clipbox(c, 3, y0 + 3, W - 6, 269)
            c.line([(0, y0 + 160), (W, y0 + 160)], SOFT, 10)
            far = 0.15 * v * sc
            x = 560 + (f / n) * 0.6 * v * sc * 1.0
            diffbot(c, (x - far, y0 + 160), 0, 0, 0, 0.75, body=(0.80, 0.86, 0.88))
            diffbot(c, (x, y0 + 160), 0, f * 5 * v, f * 5 * v, 0.75)
            c.line([(x - far, y0 + 208), (x - far, y0 + 250)], ACT, 4)
            c.line([(x, y0 + 208), (x, y0 + 250)], ACT, 4)
            c.line([(x - far, y0 + 230), (x, y0 + 230)], ACT, 8)
            c.text(x + 20, y0 + 242, f'{15 * v:.0f} cm', 38, ACT, True)
            c.c.restore()
            c.text(24, y0 + 48, t, 36, INK, True)
            c.text(24, y0 + 90, 'pale: where the program thinks it is', 30, GRY)
            c.text(W - 24, y0 + 48, 'position 0.15 s old', 32, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_topic7_old_position.gif', 18, 48, dither='none')

# FIGURE B1_part1_topic7_arc.png | slide "One formula gives the curve" and B1.G7 | B1.7
if do('arc'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 1650.0
    o = (150, 520)
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    L, y = 0.5, 0.10
    x = math.sqrt(L * L - y * y)
    R = L * L / (2 * y)
    path = [(-0.07, 0.142), (0.1, 0.135), (0.22, 0.122), (0.36, 0.105), (x, y), (0.62, 0.125)]
    from scipy.interpolate import splprep, splev

    q = np.array(splev(np.linspace(0, 1, 60), splprep(np.array(path).T, s=0, k=3)[0])).T
    c.line([X(p) for p in q], SOFT, 13)
    c.text(*X((0.0, 0.155)), 'the path', 33, GRN, True)
    c.line([X((0, 0)), X((0.60, 0))], GRY, 3, 1, [10, 10])
    c.text(X((0.60, 0))[0] - 6, X((0, 0))[1] + 42, 'straight on', 31, GRY, False, 'r')
    c.line([X((0, 0)), X((x, y))], SENSE, 5)
    c.text(X((0.2, 0))[0] - 60, X((0, 0.062))[1] - 6, 'L = 50 cm', 38, SENSE, True)
    t1 = math.asin(x / R)
    c.line([X((R * s_(t), R - R * c_(t))) for t in np.linspace(0, t1 * 1.13, 50)], ACT, 7, 1, [16, 11])
    c.line([X((x, 0)), X((x, y))], INK, 6)
    c.text(X((x, 0))[0] + 18, X((0, 0.045))[1], 'y = 10 cm', 38, INK, True)
    k = sc * 0.16 / 88 * 0.62
    diffbot(c, X((0, 0)), 0, 0, 0, k)
    c.circ(*X((x, y)), 17, fill=AMB, stroke=INK, w=4)
    c.text(X((x, y))[0] - 10, X((x, y))[1] - 40, 'goal point', 34, INK, True, 'c')
    c.text(24, 52, 'orange: the curve that the robot orders', 34, ACT, True)
    c.text(24, 96, '2 × 0.10 / 0.50² = 0.8 per metre', 36, INK, True)
    c.text(24, 140, 'radius 1 / 0.8 = 1.25 m', 34, GRY)
    save(c, 'B1_part1_topic7_arc.png')

# FIGURE B1_part1_topic7_bends.png | slide "Every bend has a highest speed" | B1.7
if do('bends'):
    W, H = 1240, 580
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 430.0
    y0 = 450
    for x0, R in ((70, 0.1), (330, 0.3), (740, 1.0)):
        v = math.sqrt(0.5 * R)
        r = R * sc
        a = pi / 2 if R < 1 else math.radians(66)
        c.line([(x0 - 30, y0), (x0, y0)] + [(x0 + r * s_(t), y0 - r + r * c_(t)) for t in np.linspace(0, a, 30)] + ([(x0 + r, y0 - r - 40)] if R < 1 else []), SOFT, 34)
        t = a * 0.5
        p = (x0 + r * s_(t), y0 - r + r * c_(t))
        c.arrow(p[0], p[1], p[0] + 290 * v * c_(t), p[1] - 290 * v * s_(t), ACT, 9, 26)
        c.circ(*p, 13, fill=INK)
        c.text(x0 - 30, 516, f'radius {R:g} m'.replace('radius 1 m', 'radius 1.0 m'), 33, GRY)
        c.text(x0 - 30, 558, f'{v:.2f} m/s', 40, ACT, True)
    c.text(24, 50, 'Highest speed with 0.5 m/s² to the side', 36, INK, True)
    c.text(24, 92, 'orange arrow: this speed', 31, GRY)
    save(c, 'B1_part1_topic7_bends.png')

# FIGURE B1_part1_topic7_race.png | slide "Eighteen months in the desert" | B1.7
if do('race'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    x0, sc = 40, 1140 / 229.0
    for y, t, full, got, t2 in ((90, 'March 2004: 15 vehicles start, none arrives', 229, 11.9, 'the best one: 12 km of 229 km'), (330, 'October 2005: five vehicles arrive', 212, 212, 'Stanley: 212 km in 6 h 53 min')):
        c.text(x0, y - 30, t, 36, INK, True)
        c.rrect(x0, y, full * sc, 74, 14, fill=(0.85, 0.88, 0.90))
        c.rrect(x0, y, got * sc, 74, 14, fill=ACT if got < 50 else GRN)
        c.text(x0, y + 122, t2, 36, ACT if got < 50 else GRN, True)
    c.text(x0, 535, 'length of the route in the Mojave desert', 30, GRY)
    save(c, 'B1_part1_topic7_race.png')

# FIGURE B1_part1_topic7_average.png | slide "The good futures count more" | B1.7
if do('average'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, 760, H - 2, 18, fill=LT)
    S = np.array([1.0, 2.0, 5.0])
    u = np.array([0.12, 0.45, -0.35])
    w = np.exp(-S) / np.exp(-S).sum()
    sc = 250.0
    o = (90, 350)
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    v = 0.8
    clipbox(c, 3, 3, 756, 634)
    c.line([X((s, 0.28 * s_(s * 0.9))) for s in np.linspace(-0.4, 2.8, 40)], SOFT, 14)
    c.circ(*X((1.55, -0.62)), 74, fill=GRY)
    c.text(X((1.55, -0.62))[0] - 88, X((1.55, -0.62))[1] + 40, 'obstacle', 32, GRY, True, 'r')
    cols = [GRN, SENSE, ACT]

    def future(q, T=2.8):
        t = np.linspace(0, T, 60)
        return [X((v / q * s_(q * z), v / q * (1 - c_(q * z)))) for z in t]

    for q, col in zip(u, cols):
        c.line(future(q), col, 7)
    m = float(w @ u)
    c.line(future(m), INK, 9, 1, [18, 13])
    diffbot(c, o, 0, 0, 0, 0.9)
    c.c.restore()
    for q, col, n in zip(u, cols, 'ABC'):
        p = future(q)[-1]
        c.text(p[0] + 14, p[1] + 12, n, 40, col, True)
    c.text(24, 48, 'Three futures and their average', 35, INK, True)
    panel(c, 780, 460, H, 'Penalty and weight')
    for i, (n, t) in enumerate((('A', 'close to the path'), ('B', 'far from the path'), ('C', 'hits the obstacle'))):
        y = 118 + i * 128
        c.text(804, y, f'{n}  {t}', 32, cols[i], True)
        c.text(804, y + 46, f'penalty {S[i]:.0f}', 32, GRY)
        c.rrect(970, y + 18, max(6, 150 * w[i] / w[0]), 36, 6, fill=cols[i])
        c.text(1218, y + 48, f'{100 * w[i]:.0f}%', 36, INK, True, 'r')
    c.line([(804, 505), (1216, 505)], LINE, 3)
    c.text(804, 552, 'dashed: the average,', 33, INK, True)
    c.text(804, 594, 'this is what the robot does', 33, INK, True)
    save(c, 'B1_part1_topic7_average.png')
    print(w, m)

# FIGURE B1_part1_exercise_tracks.png | slide "What we measured" | tracks from Webots, B1_part1_webots_experiments.py
if do('tracks'):
    J = json.load(open(ROOT + '/B1/B1_part1_webots_results.json'))
    W, H = 1240, 760
    c = Cv(W, H)
    T = [('1', 'As delivered', '24 s, up to 5 cm off', GRN), ('2', 'Look very closely', 'lost after 18 s', ACT), ('3', 'Look far ahead', '22 s, up to 22 cm off', THINK), ('4', 'Drive fast', 'lost after 6 s', ACT), ('5', 'Fast, longer lookahead', '10 s, up to 6 cm off', GRN), ('6', 'Fast, brakes before bends', '19 s, up to 5 cm off', GRN)]
    for i, (k, t, s, col) in enumerate(T):
        x0, y0 = (i % 3) * 420, (i // 3) * 385
        c.rrect(x0 + 1, y0 + 1, 398, 373, 18, fill=LT)
        c.text(x0 + 18, y0 + 40, k + '  ' + t, 31, INK, True)
        c.text(x0 + 18, y0 + 76, s, 30, col, True)
        sc = 100.0
        X = lambda p: (x0 + 48 + p[0] * sc, y0 + 350 - p[1] * sc)
        for bx, by, bw, bh in ((1.5, 0.6, 1.9, 0.45), (2.5, 1.9, 1.4, 0.5), (0.6, 1.35, 1.1, 0.4)):
            q = X((bx - bw / 2, by + bh / 2))
            c.rrect(q[0], q[1], bw * sc, bh * sc, 4, fill=(0.84, 0.87, 0.89))
        c.line([X(p) for p in PTH[::5]], SOFT, 12)
        q = np.array(J[k]['track'])
        c.line([X(p) for p in q[:, 1:3]], INK if col == GRN else col, 4)
        c.circ(*X(q[-1, 1:3]), 9, fill=col)
    save(c, 'B1_part1_exercise_tracks.png')

# FIGURE B1_part1_G10_weights.png | B1.G10: the same 1,000 futures, three temperatures
if do('weights'):
    W, H = 1240, 520
    r = np.random.default_rng(4)
    K, T, dt, v = 1000, 56, 0.05, 0.8
    u = np.repeat(r.normal(size=(K, 7)), 8, 1) * 0.9
    a = np.cumsum(u, 1) * dt
    x, y = np.cumsum(v * np.cos(a), 1) * dt, np.cumsum(v * np.sin(a), 1) * dt
    line = 0.35 * np.sin(x * 0.9)
    C = 8 * ((y - line) ** 2).sum(1) * dt + 60 * (np.hypot(x - 1.6, y + 0.15) < 0.32).sum(1) * dt
    c = Cv(W, H)
    for i, lam in enumerate((0.03, 0.3, 10.0)):
        w = np.exp(-(C - C.min()) / lam)
        w /= w.sum()
        n = 1 / (w**2).sum()
        x0 = i * 420
        panel(c, x0, 400, H, f'λ = {lam:g}', f'about {n:.0f} futures count' if n >= 1.5 else 'one future decides')
        clipbox(c, x0 + 3, 96, 394, 420)
        X = lambda p: (x0 + 40 + p[0] * 150, 315 - p[1] * 150)
        for j in r.permutation(K)[:130]:
            c.line([X(p) for p in zip(x[j, ::4], y[j, ::4])], (0.72, 0.76, 0.80), 1.5, 0.6)
        for j in np.argsort(w)[-60:]:
            c.line([X(p) for p in zip(x[j, ::4], y[j, ::4])], ACT, 2.5, min(1, 0.15 + 6 * w[j]) if w[j] > 1e-3 else 0.05)
        c.line([X((s, 0.35 * s_(s * 0.9))) for s in np.linspace(0, 2.4, 30)], SOFT, 9)
        c.circ(*X((1.6, -0.15)), 0.32 * 150, fill=GRY)
        m = w @ u
        am = np.cumsum(m) * dt
        c.line([X((0, 0))] + [X(p) for p in zip(np.cumsum(v * np.cos(am)) * dt, np.cumsum(v * np.sin(am)) * dt)], INK, 7)
        diffbot(c, X((0, 0)), 0, 0, 0, 0.42)
        c.c.restore()
        print(lam, round(n, 1))
    save(c, 'B1_part1_G10_weights.png')
