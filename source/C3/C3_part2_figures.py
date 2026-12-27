"""New pictures of deck C3_2 (main part).  .venv/bin/python C3/C3_part2_figures.py [name ...]
names: doors steps tail corridor corridor_steps four_looks banana direction gate many_runs predicted future square stiff
Numbers come from C3_part2_numbers.json: run C3_part2_numbers.py first."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import json

do = do_(sys.argv[1:])
N_ = json.load(open(ROOT + '/C3/C3_part2_numbers.json'))
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
g_ = lambda x, m, s: np.exp(-0.5 * ((np.asarray(x) - m) / s) ** 2) / s / math.sqrt(2 * pi)
SOFT = (0.72, 0.77, 0.81)
WOOD = (0.60, 0.38, 0.20)


def hill(c, xs, ys, X, Y, col, w=6, fill=0.2, al=1):
    p = [(X(a), Y(b)) for a, b in zip(xs, ys)]
    if fill:
        poly(c, [(p[0][0], Y(0))] + p + [(p[-1][0], Y(0))], col, fill)
    c.line(p, col, w, al)


# FIGURE C3_part2_opening_doors.png | Opening "The same answer, a different risk"
if do('doors'):
    W, H = 1240, 560
    c = Cv(W, H, WHITE)
    s = 3.1  # pixels per centimetre
    for j, (sg, nm, col) in enumerate(((5, 'Robot A: ± 5 cm', GREEN), (20, 'Robot B: ± 20 cm', ACT))):
        x0 = j * 625
        panel(c, x0, 612, H, nm, '', col)
        r = np.random.default_rng(3)
        m, y = x0 + 306, 300
        for a, b in ((-190, -45), (45, 190)):  # the wall, seen from above
            c.c.save()
            c.c.rectangle(x0 + 3, 0, 606, H)
            c.c.clip()
            c.rrect(m + a * s, y - 22, (b - a) * s, 44, 4, fill=(0.45, 0.52, 0.58))
            c.c.restore()
        hit = 0
        P = r.normal(size=40) * sg
        for q in sorted(P, key=lambda v: abs(v)):
            bad = abs(q) > 20
            hit += bad
            c.circ(m + q * s, y, 25 * s, stroke=ACT if bad else GREEN, w=2.5, a=0.75 if bad else 0.45)
        c.line([(m, y - 125), (m, y + 125)], INK, 3, 1, [10, 8])
        c.text(m, 470, f'{hit} of 40 possible places touch the frame', 31, INK, bool(hit), 'c')
        c.text(m, 520, 'door 90 cm, robot 50 cm, seen from above', 29, GRY, al='c')
        print('doors', nm, hit)
    wr('C3_part2_opening_doors.png', c)

# FIGURE C3_part2_opening_steps.png | Opening "Move and look, again and again"
if do('steps'):
    W, H = 1240, 470
    c = Cv(W, H, WHITE)
    xs = np.linspace(0, 10, 300)
    for j, (nm, sub, col, m0, s0, m1, s1, l0, l1) in enumerate(
        (('Move', 'the hill moves along and gets wider', THINK, 2.6, 0.5, 6.2, 1.1, 'before', 'after'), ('Look', 'the hill gets narrower', ACT, 5.6, 1.1, 6.2, 0.5, 'before', 'after'))
    ):
        x0 = j * 625
        panel(c, x0, 612, H, nm, sub, col)
        X = lambda v: x0 + 30 + 55 * v
        Y = lambda v: 410 - 340 * v
        hill(c, xs, g_(xs, m0, s0), X, Y, SOFT if j == 0 else THINK, 4, 0.35 if j == 0 else 0.12)
        hill(c, xs, g_(xs, m1, s1), X, Y, col, 7, 0.25)
        c.line([(x0 + 20, 410), (x0 + 592, 410)], GRY, 4)
        c.text(X(m0) - (0 if j == 0 else 105), 448, l0, 30, GRY if j == 0 else THINK, al='c')
        c.text(X(m1) + (0 if j == 0 else 20), 448, l1, 30, col, True, 'c')
        if j == 0:
            c.arrow(X(3.6), 215, X(5.2), 215, col, 6, 20)
        else:
            c.line([(X(6.35), 410), (X(6.35), 130)], SENSE, 5, 1, [14, 10])
            c.text(X(6.55), 158, 'a sensor says', 30, SENSE, True)
            c.text(X(6.55), 192, '“about here”', 30, SENSE, True)
    wr('C3_part2_opening_steps.png', c)

# FIGURE C3_part2_topic2_tail.png | C3.2 "The bell does not know everything"
if do('tail'):
    b = N_['bell']
    W, H = 1240, 600
    c = Cv(W, H, PBf)
    X = lambda v: 60 + (v - 186) * 24.2
    B, top = 510, 14
    Y = lambda n: B - n / top * 400
    c.c.save()
    c.c.rectangle(0, 70, W, 600)
    c.c.clip()
    for x, h in zip(b['x'], b['h']):
        if h:
            c.rrect(X(x) - 10, Y(h), 20, B - Y(h), 3, fill=ACT if x > 212 else SENSE)
    xs = np.linspace(187, 233, 500)
    c.line([(X(x), Y(2000 * g_(x, 200, 3))) for x in xs], THINK, 5)
    c.c.restore()
    c.rrect(0, 0, W, 72, 0, fill=PBf)
    c.line([(X(186.4), B), (X(233.6), B)], GRY, 4)
    for v in range(190, 234, 10):
        c.line([(X(v), B), (X(v), B + 12)], GRY, 4)
        c.text(X(v), B + 48, f'{v} cm', 30, GRY, al='c')
    c.text(X(200), 50, 'up to 265 per bar, cut off here', 30, GRY, al='c')
    c.text(X(222.6), 230, '18 far too long', 40, ACT, True, 'c')
    c.text(X(222.6), 274, 'the bell expects 0.06', 32, THINK, al='c')
    c.arrow(X(222.6), 292, X(219.5), 400, ACT, 5, 18)
    wr('C3_part2_topic2_tail.png', c)


def corridor_frame(b, pos, title, tag=None, col=INK, W=1240, H=640, small=False):
    """b: belief per 0.1 m on N places; the robot in its corridor above, the bars below"""
    n = len(b)
    c = Cv(W, H, PBf)
    X = lambda x: 60 + x * 112
    c.rrect(X(0), 70, X(10) - X(0), 180, 4, fill=(0.90, 0.88, 0.84))
    for d in (2.0, 3.5, 8.0):
        c.rrect(X(d) - 36, 100, 72, 150, 3, fill=WOOD)
        c.circ(X(d) + 22, 178, 5, fill=AMB)
    c.line([(X(0), 250), (X(10), 250)], GRY, 6)
    x = X(pos)
    c.rrect(x - 34, 196, 68, 36, 10, fill=INK)
    c.rrect(x - 14, 176, 28, 22, 6, fill=SENSE)
    [c.circ(x + q, 238, 11, fill=ACT) for q in (-20, 20)]
    if tag:
        c.arrow(x, 176, x, 130, col, 7, 20)
    c.text(X(0), 48, title, 36, col, True)
    B = 580
    for i in range(n):
        h = min(235, b[i] * 235 / 1.18)
        c.rrect(X((i + 0.5) * 10 / n) - 560 / n, B - h, 1120 / n * 0.8, max(h, 1), 0.5, fill=THINK)
    c.line([(X(0), B), (X(10), B)], GRY, 4)
    xs = (np.arange(n) + 0.5) * 10 / n
    here = b[np.abs(xs - pos) < 0.35].sum() * 10 / n / (b.sum() * 10 / n)
    c.text(X(0), 312, 'belief: how likely is each place?', 30, GRY)
    c.text(X(10), 312, f'at the real place: {100*here:.0f}%', 32, THINK, True, 'r')
    [c.text(X(m), 618, f'{m} m', 29, GRY, al='c') for m in (0, 2, 4, 6, 8, 10)]
    return c.arr()


# FIGURE C3_part2_topic2_corridor.gif | C3.2 "Three doors, one robot"
if do('corridor'):
    from C3_part2_numbers import corridor_look, corridor_move, N, L

    den = lambda b: b * N / L
    b, pos, fr = np.ones(N) / N, 2.0, []

    def hold(k, t, tag=None, col=INK):
        fr.extend([corridor_frame(den(b), pos, t, tag, col)] * k)

    def look(door, t):
        global b
        b2 = corridor_look(b, door)
        for u in np.linspace(0.2, 1, 5):
            fr.append(corridor_frame(den(b * (1 - u) + b2 * u), pos, t, 1, ACT))
        b = b2
        hold(9, t, 1, ACT)

    def move(d, t):
        global b, pos
        b0, p0 = b, pos
        for u in np.linspace(0, 1, 13)[1:]:
            fr.append(corridor_frame(den(corridor_move(b0, d * u, 0.2 * math.sqrt(u))), p0 + d * u, t, None, THINK))
        b, pos = corridor_move(b0, d, 0.2), p0 + d
        hold(5, t, None, THINK)

    hold(8, '1. No idea: every place is possible')
    look(True, '2. The sensor says: door')
    move(1.5, '3. Drive 1.5 m')
    k = len(fr) + 5 + 5
    look(True, '4. The sensor says: door')
    move(1.5, '5. Drive 1.5 m')
    look(False, '6. The sensor says: no door')
    fr = fr[k:] + fr[:k]
    write_gif(fr, GIF + 'C3_part2_topic2_corridor.gif', 10, 64, dither='none')

# FIGURE C3_part2_topic2_corridor_steps.png | C3.2 "Why the second door decides"
if do('corridor_steps'):
    R = N_['corridor']
    pick = [(1, 'sees a door'), (2, 'has driven 1.5 m'), (3, 'sees a door again'), (4, 'has driven 1.5 m'), (5, 'sees a wall')]
    W, H = 1240, 960
    c = Cv(W, H, PBf)
    X = lambda x: 330 + x * 75
    for d in (2.0, 3.5, 8.0):
        c.rrect(X(d) - 24, 14, 48, 62, 3, fill=WOOD)
        c.circ(X(d) + 14, 46, 3.5, fill=AMB)
        c.line([(X(d), 80), (X(d), H - 50)], SOFT, 2.5, 1, [8, 8])
    c.text(24, 58, 'the map', 32, GRY)
    for j, (i, t) in enumerate(pick):
        B = 220 + j * 166
        b = np.array(R[i]['b'])
        n = len(b)
        col = THINK if i in (2, 4) else ACT
        for k in range(n):
            h = min(125, b[k] * 125 / 1.18)
            c.rrect(X((k + 0.5) * 10 / n) - 375 / n, B - h, 750 / n * 0.85, max(h, 0.8), 0.4, fill=THINK)
        c.line([(X(0), B), (X(10), B)], GRY, 3)
        c.text(24, B - 62, t, 31, col, True)
        c.text(24, B - 24, f'right place: {100*R[i]["here"]:.0f}%', 31, INK, True)
        c.bot(X(R[i]['pos']), B + 18, 0, 15)
    [c.text(X(m), H - 12, f'{m} m', 29, GRY, al='c') for m in (0, 2, 4, 6, 8, 10)]
    wr('C3_part2_topic2_corridor_steps.png', c)

# FIGURE C3_part2_topic3_four_looks.png | C3.3 "Why the laser counts four times"
if do('four_looks'):
    W, H = 1240, 560
    c = Cv(W, H, PBf)

    def ruler(x, y, s, col, nm):
        """a dot with its sigma to both sides, 26 pixels per 2 cm"""
        k = 8.0
        c.line([(x - s * k, y), (x + s * k, y)], col, 7)
        [c.line([(x + q * s * k, y - 15), (x + q * s * k, y + 15)], col, 7) for q in (-1, 1)]
        c.circ(x, y, 12, fill=col)
        c.text(x, y - 30, nm, 30, col, True, 'c')

    for i in range(4):
        ruler(130, 70 + i * 75, 10, THINK, '')
    c.text(130, 370, '4 × ultrasonic', 31, THINK, True, 'c')
    c.text(130, 406, '± 10 cm each', 30, THINK, al='c')
    c.arrow(255, 182, 400, 182, GRY, 7, 24)
    c.text(328, 158, 'average', 30, GRY, al='c')
    ruler(500, 182, 5, THINK, '± 5 cm')
    c.text(655, 194, 'as good as', 32, GRY, al='c')
    ruler(810, 182, 5, SENSE, '± 5 cm')
    c.text(810, 252, '1 × laser', 31, SENSE, True, 'c')
    c.text(1070, 150, 'so the laser', 32, INK, al='c')
    c.text(1070, 190, 'counts', 32, INK, al='c')
    c.text(1070, 244, '4 times', 50, SENSE, True, 'c')
    y = 450
    for i in range(5):
        c.rrect(300 + i * 180, y, 172, 66, 8, fill=THINK if i == 0 else SENSE)
        c.text(386 + i * 180, y + 43, '2.00 m' if i == 0 else '2.12 m', 32, WHITE, True, 'c')
    c.text(24, y + 26, 'five equal', 31, INK, True)
    c.text(24, y + 60, 'opinions', 31, INK, True)
    wr('C3_part2_topic3_four_looks.png', c)

# FIGURE C3_part2_topic3_banana.png | C3.3 "The world turns: the extended filter"
if do('banana'):
    W, H = 1240, 640
    c = Cv(W, H, WHITE)
    r = np.random.default_rng(1)
    for i, (sg, col) in enumerate(((5, GREEN), (30, ACT))):
        x0 = i * 625
        q = N_['banana'][str(sg)]
        panel(c, x0, 612, H, f'direction ± {sg}°', f'{100*q["ekf"]["inside"]:.0f}% of the points are inside the ellipse', INK)
        th, d = r.normal(size=900) * math.radians(sg), 4 + r.normal(size=900) * 0.10
        s = 50 if i else 110
        ox, oy = (x0 + 200, 368) if i else (x0 + 40, 368)
        T = lambda x, y: (ox + s * x, oy - s * y)
        c.c.save()
        c.c.rectangle(x0 + 4, 96, 604, H - 102)
        c.c.clip()
        [c.circ(*T(a, b), 3.4, fill=SENSE, a=0.5) for a, b in zip(d * np.cos(th), d * np.sin(th))]
        ex, ey = 0.10 * 2.448, 4 * math.radians(sg) * 2.448
        c.line([T(4 + ex * math.cos(a), ey * math.sin(a)) for a in np.linspace(0, 2 * pi, 80)], ACT, 6, close=True)
        c.line([T(0.3, 0), T(3.9, 0)], GRY, 3, 0.8, [10, 10])
        c.c.restore()
        c.bot(ox, oy, 0, 24)
        m = q['mean'][0]
        c.circ(*T(m, 0), 13, fill=THINK, stroke=WHITE, w=3)
        if i:
            c.text(T(m, 0)[0] - 24, oy - 58, 'middle of', 30, THINK, True, 'r')
            c.text(T(m, 0)[0] - 24, oy - 26, 'the points', 30, THINK, True, 'r')
    wr('C3_part2_topic3_banana.png', c)

# FIGURE C3_part2_topic3_direction.png | C3.3 "One look at the place also corrects the direction"
if do('direction'):
    W, H = 1240, 560
    r = np.random.default_rng(4)
    n = 500
    th = r.normal(size=n) * math.radians(4)
    y = r.normal(size=n) * 0.03 + 4 * np.sin(th)
    x = 4 * np.cos(th) + r.normal(size=n) * 0.05
    z = 0.30
    fit = np.exp(-0.5 * ((y - z) / 0.10) ** 2)
    keep = fit > r.random(n) * 1.0
    c = Cv(W, H, PBf)
    s = 215
    ox, oy = 90, 300
    T = lambda a, b: (ox + s * a, oy - s * b)
    ty = oy - s * z
    c.rrect(60, ty - 0.10 * s, 940, 0.20 * s, 4, fill=SENSE, a=0.16)
    for want in (False, True):
        for i in range(n):
            if keep[i] == want:
                q = T(x[i], y[i])
                a = th[i] * 2.2
                c.arrow(q[0], q[1], q[0] + 38 * c_(a), q[1] - 38 * s_(a), ACT if want else SOFT, 4 if want else 2, 11 if want else 8)
    c.bot(ox, oy, 0, 28)
    c.text(150, ty + 10, 'the beacon says: here, ± 10 cm', 31, SENSE, True)
    c.text(1215, 60, f'all robots: ± {N_["together"]["before"]:.1f}°', 34, GRY, True, 'r')
    c.text(1215, 104, f'those that fit: ± {N_["together"]["after"]:.1f}°', 34, ACT, True, 'r')
    c.text(1215, H - 26, 'the arrows show the direction, drawn 2.2 times too steep', 29, GRY, al='r')
    print('direction: spread of the ones that fit', np.degrees(th[keep].std()), keep.sum())
    wr('C3_part2_topic3_direction.png', c)

# FIGURE C3_part2_topic3_gate.png | C3.3 "The gate: first ask, then correct"
if do('gate'):
    W, H = 1240, 430
    c = Cv(W, H, PBf)
    X = lambda v: 330 + v * 74  # sigma
    Y = lambda p: 300 - p * 520
    xs = np.linspace(-4.2, 4.2, 300)
    c.rrect(X(-3), 90, X(3) - X(-3), 210, 6, fill=GREEN, a=0.12)
    hill(c, xs, g_(xs, 0, 1), X, Y, THINK, 6, 0.18)
    c.line([(20, 300), (1220, 300)], GRY, 4)
    [c.line([(X(q), 90), (X(q), 312)], GREEN, 5) for q in (-3, 3)]
    c.text(X(0), 60, 'inside the gate: correct', 32, GREEN, True, 'c')
    [c.circ(X(q), 300, 13, fill=SENSE) for q in (-1.4, -0.3, 0.5, 1.7)]
    c.circ(X(9.6), 300, 13, fill=ACT)
    c.text(X(9.6), 262, 'far outside: ignore', 32, ACT, True, 'c')
    c.text(X(0), 352, 'expected', 31, THINK, True, 'c')
    c.text(X(-3), 352, '−3 sigma', 30, GREEN, True, 'c')
    c.text(X(3), 352, '+3 sigma', 30, GREEN, True, 'c')
    c.text(W - 24, 412, 'dots: measured distances', 30, SENSE, al='r')
    wr('C3_part2_topic3_gate.png', c)

# FIGURE C3_part2_topic3_many_runs.png | C3.3 "One run proves little: 200 runs"
if do('many_runs'):
    R = N_['many_laps']
    web = {'2': (5, 99), '3a': (10, 3), '3b': (14, 100), '4': (42, 2), '5': (32, 89), '6': (19, 31), '7': (5, 98)}
    rows_ = [('2', '2  beacons'), ('3a', '3  too much trust'), ('3b', '3  too little trust'), ('4', '4  “perfect wheels”'), ('5', '5  one beacon'), ('6', '6  reflections'), ('7', '7  with gate')]
    W, H = 1960, 860
    c = Cv(W, H, PBf)
    X = lambda v: 420 + v * 19.0
    c.text(24, 52, 'experiment', 32, GRY)
    c.text(X(0), 52, 'average error of one minute: every dot is one run', 32, GRY)
    c.text(1470, 52, 'truth inside the 95% ellipse', 32, GRY)
    [c.line([(X(v), 76), (X(v), H - 60)], (0.84, 0.87, 0.89), 2.5) for v in range(0, 51, 10)]
    [c.text(X(v), H - 20, f'{v} cm', 32, GRY, al='c') for v in range(0, 51, 10)]
    X2 = lambda v: 1480 + v * 3.6
    r = np.random.default_rng(0)
    for i, (k, nm) in enumerate(rows_):
        y = 126 + i * 100
        a, ins = R[k]['all'], 100 * R[k]['inside']
        good = ins > 85
        c.text(24, y + 11, nm, 34, INK, True)
        for v in a:
            c.circ(X(v), y + r.uniform(-24, 24), 5.5, fill=GREEN if good else ACT, a=0.45)
        w = web[k][0]
        c.line([(X(w), y - 34), (X(w), y + 34)], INK, 6)
        c.rrect(X2(0), y - 20, 360, 40, 6, fill=(0.86, 0.89, 0.91))
        c.rrect(X2(0), y - 20, max(8, ins * 3.6), 40, 4, fill=GREEN if good else ACT)
        c.text(X2(100) + 16, y + 12, f'{ins:.0f}%', 34, GREEN if good else ACT, True)
    c.line([(1480, H - 48), (1480, H - 6)], INK, 6)
    c.text(1500, H - 18, 'the run in Webots', 32, INK)
    wr('C3_part2_topic3_many_runs.png', c)

# FIGURE C3_part2_topic8_predicted.png | C3.8 "The prediction makes the puzzle easy"
if do('predicted'):
    W, H = 1240, 380
    c = Cv(W, H, PBf)
    T = lambda x: 150 + 330 * x
    for j, (nm, tk, col) in enumerate((('compared with the old places', [0, 1.0], ACT), ('compared with the predicted places', [1.0, 2.0], GREEN))):
        y = 126 + j * 170
        c.text(30, y - 60, nm, 32, col, True)
        for x in (0.9, 2.1):
            c.circ(T(x), y, 34, stroke=SENSE, w=6)
        for q, x in enumerate(tk):
            if j:
                c.circ(T(x - 1), y, 22, stroke=SOFT, w=5)
                c.arrow(T(x - 1) + 24, y - 38, T(x) - 6, y - 38, SOFT, 5, 16)
            c.circ(T(x), y, 24, fill=INK)
            c.text(T(x), y + 11, 'AB'[q], 30, WHITE, True, 'c')
    c.text(W - 24, 60, 'teal: new detections', 31, SENSE, True, 'r')
    c.text(W - 24, 232, '10 cm each', 31, GREEN, True, 'r')
    wr('C3_part2_topic8_predicted.png', c)

# FIGURE C3_part2_topic8_future.png | C3.8 "Too much caution stops the robot"
if do('future'):
    p = N_['prediction']
    W, H = 1240, 560
    s = 100
    c = Cv(W, H, PBf)
    y0, y1 = 90, 90 + 3.0 * s  # corridor of 3 m
    c.rrect(0, y0, W, y1 - y0, 0, fill=WHITE)
    oy = (y0 + y1) / 2 - 20
    ox = 900  # the person walks to the left with 1 m/s
    c.c.save()
    c.c.rectangle(0, y0, W, y1 - y0)
    c.c.clip()
    cols = {1: 0.40, 2: 0.24, 3: 0.12}
    for h in (3, 2, 1):
        rad = p['moving90'][p['h'].index(h)]
        c.circ(ox - h * s, oy, rad * s, fill=THINK, a=cols[h])
        c.circ(ox - h * s, oy, rad * s, stroke=THINK, w=4)
    c.c.restore()
    [c.rrect(0, y - 9, W, 18, 0, fill=INK) for y in (y0, y1)]
    c.circ(ox, oy, 24, fill=ACT)
    c.text(ox + 36, oy + 11, 'person', 31, ACT, True)
    for h in (1, 2, 3):
        c.circ(ox - h * s, oy, 9, fill=ACT)
        c.rrect(ox - h * s - 27, oy + 18, 54, 36, 8, fill=WHITE, a=0.85)
        c.text(ox - h * s, oy + 44, f'{h} s', 31, INK, True, 'c')
    c.bot(110, oy + 20, 0, 34)
    c.text(110, oy + 88, 'robot', 31, INK, True, 'c')
    c.text(24, 52, 'corridor, 3 m wide, seen from above', 31, GRY)
    c.text(24, H - 100, 'circle: 9 of 10 cases of our simulation lie inside', 31, THINK, True)
    c.text(24, H - 52, 'radius: ' + ', '.join(f'{p["moving90"][p["h"].index(h)]:.1f} m after {h} s' for h in (1, 2, 3)), 31, INK)
    wr('C3_part2_topic8_future.png', c)

# FIGURE C3_part2_topic9_square.png | C3.9 "A closed loop repairs the shape, not the size"
if do('square'):
    q = N_['square']
    W, H = 1240, 640
    c = Cv(W, H, WHITE)
    for j, (nm, P, col) in enumerate((('what the wheels say', q['before'], ACT), ('after the graph', q['after'], GREEN))):
        x0 = j * 625
        panel(c, x0, 612, H, nm, '', INK)
        s = 200
        T = lambda p: (x0 + 110 + s * p[0], 530 - s * p[1])
        c.line([T(p) for p in P], col, 7)
        for i, p in enumerate(P):
            if j and i == 4:
                continue
            c.circ(*T(p), 22, fill=INK if i < 4 else ACT)
            c.text(T(p)[0], T(p)[1] + 10, str(i), 29, WHITE, True, 'c')
        c.text(x0 + 110 + s * 1.02, 594, '2.05 m', 32, INK, True, 'c')
        if j == 0:
            c.text(x0 + 306, 310, 'the end, 4, is', 32, ACT, True, 'c')
            c.text(x0 + 306, 350, '17 cm beside 0', 32, ACT, True, 'c')
        else:
            c.text(x0 + 306, 310, '4 lies on 0', 32, GREEN, True, 'c')
            c.text(x0 + 306, 350, 'four right angles', 32, GREEN, True, 'c')
    print('square: gap', math.hypot(*q['before'][4][:2]))
    wr('C3_part2_topic9_square.png', c)

# FIGURE C3_part2_topic9_stiff.png | C3.9 "Exact measurements are stiff springs"
if do('stiff'):
    X_ = N_['springs']['x']
    W, H = 1240, 560
    c = Cv(W, H, PBf)
    X = lambda v: 70 + v * 385

    def spr(x0, x1, y, col, w, k=12, h=14):
        pts = [(x0, y), (x0 + 22, y)] + [(x0 + 22 + (x1 - x0 - 44) * (i + 0.5) / k, y + (h if i % 2 else -h)) for i in range(k)] + [(x1 - 22, y), (x1, y)]
        c.line(pts, col, w)

    for i, (k, nm, w) in enumerate((('0.5', 'camera half as exact', 2.5), ('1', 'equally exact', 5), ('10', 'camera ten times as exact', 11))):
        y = 120 + i * 168
        x1, x2 = X_[k]
        c.text(24, y - 64, nm, 32, ACT, True)
        spr(X(0) + 28, X(x1) - 28, y, SENSE, 5)
        spr(X(x1) + 28, X(x2) - 28, y, SENSE, 5)
        c.line([(X(0), y + 26), (X(0), y + 58)], ACT, 4)
        c.line([(X(x2), y + 26), (X(x2), y + 58)], ACT, 4)
        spr(X(0), X(x2), y + 58, ACT, w, 26, 10)
        for q, v in enumerate((0, x1, x2)):
            c.circ(X(v), y, 27, fill=INK)
            c.text(X(v), y + 10, f'x{q}', 29, WHITE, True, 'c')
        c.text(1220, y + 11, f'x2 = {x2:.2f} m', 32, INK, True, 'r')
    c.line([(X(2), 76), (X(2), H - 14)], SENSE, 3, 1, [10, 10])
    c.line([(X(2.3), 76), (X(2.3), H - 14)], ACT, 3, 1, [10, 10])
    c.text(X(2) + 14, 46, 'wheels: 2.0 m', 30, SENSE, True, 'r')
    c.text(X(2.3) - 14, 46, 'camera: 2.3 m', 30, ACT, True, 'l')
    wr('C3_part2_topic9_stiff.png', c)
