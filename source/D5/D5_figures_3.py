"""Still drawings of D5, part 3: Go deeper.

    .venv/bin/python D5/D5_figures_3.py              all
    .venv/bin/python D5/D5_figures_3.py worlds       only these"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_draw import *  # noqa: E402,F403
from D5_numbers import FEW, FIRST, QUIET, SCHOOL, own  # noqa: E402

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_

# FIGURE D5_G1_worlds.png
if do('worlds'):
    W, H = 1240, 620
    c = card(W, H)
    r = np.random.default_rng(3)
    for i, (t, sub) in enumerate((('other pictures, same rule', 'cups only on the left'), ('same pictures, another rule', 'camera pushed by 15 mm'))):
        x0 = 20 + i * 610
        c.rrect(x0, 20, 595, 580, 12, fill=WHITE)
        c.text(x0 + 24, 66, t, 34, INK, True)
        c.text(x0 + 24, 104, sub, 30, GRY)
        A = Axes(c, x0 + 96, 160, 470, 340, 40, 280, 40, 280, 26)
        A.frame([60, 160, 260], [60, 160, 260], 'x: place in the picture (mm)', 'y: true place (mm)')
        z = np.array([45, 275])
        A.line(z, z, GRY, 3)
        a = r.uniform(60, 260, 26)
        A.dots(a, a + r.normal(0, 2, 26), 7, GRY)
        b = r.uniform(60, 160, 22) if i == 0 else r.uniform(60, 258, 22)
        A.dots(b, b + (0 if i == 0 else 15) + r.normal(0, 2, 22), 9, ACT)
        if i:
            A.line(z[:1].tolist() + [262], (z[:1] + 15).tolist() + [277], ACT, 4, 1, [12, 8])
        c.circ(x0 + 330, 446, 8, fill=GRY)
        c.text(x0 + 348, 455, 'first day', 28, GRY)
        c.circ(x0 + 330, 480, 9, fill=ACT)
        c.text(x0 + 348, 489, 'now', 28, ACT, True)
    save(c, 'G1_worlds')

# FIGURE D5_G2_chain.png
if do('chain'):
    W, H = 1240, 470
    c = card(W, H)
    c.text(40, 54, 'the state is the sum S: capped at 6, minus 4, never below 0, alarm above 4', 31, INK, True)
    n = 5
    P = np.zeros((n, n + 1))
    for s in range(n):
        for x, p in enumerate(QUIET):
            q = max(0, s + min(x, 6) - 4)
            P[s, min(q, n)] += p
    xs = [110 + i * 200 for i in range(6)]
    y = 270
    for s in range(n):
        for q in range(n + 1):
            if s == q or P[s, q] < .02:
                continue
            up = q > s
            h = 60 + 34 * abs(q - s)
            pts = [(xs[s] + (xs[q] - xs[s]) * u, y + (-1 if up else 1) * (44 + h * 4 * u * (1 - u) * .5)) for u in np.linspace(.08, .92, 20)]
            c.line(pts, ACT if up else GRY, 1.5 + 9 * P[s, q], .8)
            c.arrow(*pts[-2], *pts[-1], ACT if up else GRY, 2, 15)
    for i in range(6):
        c.circ(xs[i], y, 44, fill=ACT if i == 5 else WHITE, stroke=ACT if i == 5 else INK, w=4)
        c.text(xs[i], y + 13, str(i) if i < 5 else '!', 40, WHITE if i == 5 else INK, True, 'c')
    c.text(xs[5], y + 82, 'alarm', 30, ACT, True, 'c')
    b = NUM['alarms']['best_sum_with_at_most_half_a_false_alarm_per_year']['6']
    c.text(40, 446, f"quiet: {40 / b['false_per_year']:.0f} weeks to the alarm, with 5 blue cups in 100: {b['weeks_few']} weeks (averages, exact)", 31, INK)
    print(P.round(3), b)
    save(c, 'G2_chain')

# FIGURE D5_G2_curves.png
if do('curves'):
    W, H = 1240, 620
    c = card(W, H)
    A = Axes(c, 100, 90, 1090, 410, .05, 8, 0, 20, logx=True)
    A.frame([.05, .1, .2, .5, 1, 2, 5], [0, 5, 10, 15, 20], 'false alarms in a quiet year (each step to the right: more of them)', 'weeks until the alarm', xf=lambda v: f'{v:g}')
    C_ = NUM['alarms']['curve']
    for k, t, col, at in (('limit', 'one limit', GRY, 6), ('sum, cap 100', 'sum', SENSE, None), ('sum, cap 8', 'sum, each week counts at most 8', GRN, None)):
        P = [p for p in C_[k] if .05 <= p[0] <= 8 and p[1] <= 20]
        A.line(*zip(*P), col, 5)
        A.dots(*zip(*P), 6, col)
    for t, col, x, y in (('one limit', GRY, .62, 13), ('sum of the weeks', SENSE, .062, 11.6), ('sum, a week counts at most 8', GRN, .062, 2.6)):
        c.text(*A(x, y), t, 31, col, True)
    save(c, 'G2_curves')

# FIGURE D5_G3_scores.png
if do('scores'):
    from D5_numbers import Nets, S, learn
    W, H = 1240, 640
    c = card(W, H)
    pool = own(400, 4, blue=.05)
    team = [learn(Nets([random.Random(7000 + 100 * j + s) for s in S]), SCHOOL, None, 24000, np.random.default_rng(70 + j)) for j in range(4)]
    u = np.array([FIRST.place(pool['X'])] + [t.place(pool['X']) for t in team]).std(0)[0]
    far = np.sqrt(((pool['X'][0][:, None] - SCHOOL['X'][0][None]) ** 2).sum(2)).min(1)
    A = Axes(c, 110, 90, 1080, 430, 0, max(far) * 1.04, .5, 200)
    lg = lambda v: np.log(v / .5) / np.log(200 / .5) * 199.5 + .5
    A.frame([0, .5, 1, 1.5, 2], [.5, 2, 10, 50, 200], 'distance to the most similar picture of the first day', 'the five networks disagree by (mm)', xf=lambda v: f'{v:g}', yf=lambda v: '')
    for v in (1, 3, 10, 30, 100):
        Y = A(0, lg(v))[1]
        c.line([(110, Y), (1190, Y)], LINE, 1.5)
        c.text(100, Y + 9, f'{v}', 27, GRY, al='r')
    for i in np.argsort(pool['blue'][0]):
        X, Y = A(far[i], lg(max(.6, u[i])))
        small_cup(c, X, Y, 24 if pool['blue'][0][i] else 16, BLUE_ if pool['blue'][0][i] else RED_)
    print('blue', pool['blue'][0].sum(), 'max red u', u[~pool['blue'][0]].max(), 'min blue u', u[pool['blue'][0]].min(), 'far', far[~pool['blue'][0]].max(), far[pool['blue'][0]].min())
    save(c, 'G3_scores')

# FIGURE D5_G4_map.png
if do('map'):
    W, H = 1240, 760
    c = card(W, H)
    R = NUM['remedies']
    A = Axes(c, 110, 80, 1080, 560, 0, 100, 0, 100)
    A.frame([0, 25, 50, 75, 100], [0, 25, 50, 75, 100], 'red cups grasped, of 100 (the old)', 'blue cups grasped, of 100 (the new)')
    go = [(R['go on'][k]['red'][0], R['go on'][k]['blue'][0], k) for k in ('0', '5', '10', '20', '40', '400')]
    A.line([p[0] for p in go], [p[1] for p in go], THINK, 4)
    for x, y, k in go:
        c.circ(*A(x, y), 11, fill=THINK, stroke=WHITE)
        c.text(*[q + d for q, d in zip(A(x, y), (0, 42))], k, 28, THINK, True, 'c')
    c.text(A(70, 0)[0], A(0, 54)[1], 'old pictures mixed in: 0 to 400', 30, THINK, True, 'c')
    hold = [(v['red'][0], v['blue'][0]) for k, v in R['hold the numbers'].items() if 'rate 0.005' in k or k.startswith(('0.1', '3,', '10,'))]
    hold.sort()
    A.line(*zip(*hold), SENSE, 4)
    A.dots(*zip(*hold), 9, SENSE)
    c.text(A(12, 0)[0], A(0, 48)[1], 'the numbers are held (EWC)', 30, SENSE, True)
    av = [(5, 5)] + [(R['average of old and new'][k]['red'][0], R['average of old and new'][k]['blue'][0]) for k in ('0.25', '0.5', '0.75')]
    A.dots([p[0] for p in av[1:]], [p[1] for p in av[1:]], 9, GRY)
    c.text(A(40, 0)[0], A(0, 6)[1], 'average of the old and the new network', 30, GRY, True)
    x, y = R['start again']['24000']['red'][0], R['start again']['24000']['blue'][0]
    c.circ(*A(x, y), 15, fill=GRN, stroke=WHITE, w=3)
    c.text(A(x, y)[0] - 26, A(x, y)[1] - 4, 'start again with everything', 30, GRN, True, 'r')
    c.circ(*A(99, 5), 12, fill=INK, stroke=WHITE)
    c.text(A(99, 5)[0] - 18, A(99, 5)[1] - 22, 'first day', 29, INK, True, 'r')
    print(hold, av, x, y)
    save(c, 'G4_map')

# FIGURE D5_G6_path.png
if do('path'):
    W, H = 1240, 660
    c = card(W, H)
    hi, lo = np.log(.9 / .05), np.log(.1 / .95)
    A = Axes(c, 100, 80, 1090, 420, 0, 800, -3.2, 4.4)
    A.frame([0, 200, 400, 600, 800], [], 'cups that both versions have answered')
    c.rrect(100, 80, 1090, A(0, hi)[1] - 80, 4, fill=GRN, a=.18)
    c.rrect(100, A(0, lo)[1], 1090, 500 - A(0, lo)[1], 4, fill=ACT, a=.18)
    c.text(1176, A(0, hi)[1] - 40, 'enough: it gains more than it loses', 30, GRN, True, 'r')
    c.text(1176, A(0, lo)[1] + 38, 'enough: no sign that it is better', 30, ACT, True, 'r')
    c.line([A(0, hi), A(800, hi)], GRN, 3)
    c.line([A(0, lo), A(800, lo)], ACT, 3)
    for (r, b, col, seeds) in ((.05, .02, THINK, (1, 5, 9)), (.03, .03, GRY, (2, 6, 8))):
        for s in seeds:
            d, S_, xs, ys = random.Random(s), 0., [0], [0.]
            for k in range(1, 801):
                u = d.random()
                if u < r + b:
                    S_ += np.log((5 / 7) / .5) if u < r else np.log((2 / 7) / .5)
                    xs += [k, k]
                    ys += [ys[-1], S_]
                if S_ >= hi or S_ <= lo:
                    break
            A.line(xs, ys, col, 4)
            c.circ(*A(xs[-1], ys[-1]), 8, fill=col)
    c.text(100, 626, 'violet: truly better (5 gained, 2 lost of 100 cups)', 29, THINK, True)
    c.text(1190, 626, 'grey: no difference (3 and 3)', 29, GRY, True, 'r')
    save(c, 'G6_path')

# FIGURE D5_G7_scheme.png
if do('scheme'):
    W, H = 1240, 560
    c = card(W, H)
    cols = [RED_] * 4 + [BLUE_] * 3 + [(.92, .92, .9)] * 2 + [(.15, .6, .3)]
    c.rrect(440, 34, 360, 100, 14, fill=THINK)
    c.text(620, 78, 'average', 40, WHITE, True, 'c')
    c.text(620, 114, 'of ten times 401 numbers', 28, WHITE, al='c')
    for i in range(10):
        x = 78 + i * 120
        c.line([(x - 8, 330), (600 + (i - 4.5) * 22, 138)], ACT, 3)
        c.line([(x + 8, 330), (640 + (i - 4.5) * 22, 138)], mix(WHITE, THINK, .6), 3)
        house(c, x, 440, 104, on=False)
        small_cup(c, x, 408, 44, cols[i])
    c.text(40, 200, 'up: 401 changed numbers', 30, ACT, True)
    c.text(1200, 200, 'down: the new average', 30, THINK, True, 'r')
    c.text(620, 500, 'each canteen learns 40 steps with its own 40 cups, then the numbers travel', 31, INK, al='c')
    c.text(620, 540, 'the pictures stay in the house', 31, GRN, True, 'c')
    save(c, 'G7_scheme')

# FIGURE D5_G7_curve.png
if do('fed'):
    W, H = 1240, 600
    c = card(W, H)
    F = NUM['federated']
    A = Axes(c, 100, 80, 1090, 400, 0, 200, 0, 100)
    A.frame([0, 50, 100, 150, 200], [0, 25, 50, 75, 100], 'rounds of 40 steps', 'grasped, of 100 cups, average over the ten canteens')
    y = [F['first day']['ten'][0]] + F['200 rounds of 40 steps']['curve']
    A.line(range(201), y, THINK, 6)
    p = F['all pictures in one place, 80000 steps']['ten'][0]
    A.line([0, 200], [p, p], GRN, 4, 1, [14, 9])
    c.text(A(70, 0)[0], A(0, p + 4)[1], f'all pictures in one place, as many steps: {p:.0f}', 30, GRN, True)
    o = F['averaged once at the end']['ten'][0]
    A.line([0, 200], [o, o], ACT, 4, 1, [14, 9])
    c.text(A(70, 0)[0], A(0, o - 9)[1], f'each learns alone, averaged once at the end: {o:.0f}', 30, ACT, True)
    c.text(A(66, 0)[0], A(0, 52)[1], 'averaged after every 40 steps', 30, THINK, True)
    print({k: v.get('ten', v) for k, v in F.items()})
    save(c, 'G7_curve')

# FIGURE D5_G8_ways.png
if do('ways'):
    W, H = 1240, 560
    c = card(W, H)
    L = NUM['loop']
    c.circ(110, 210, 34, fill=INK)
    c.text(110, 290, 'robot', 30, INK, True, 'c')
    c.circ(1120, 210, 34, stroke=INK, w=5)
    c.text(1120, 290, 'kitchen', 30, INK, True, 'c')
    c.line([(150, 196), (1080, 196)], ACT, 9)
    c.text(620, 176, 'short: 60 s, but blocked once in 50 trips (300 s more)', 31, ACT, True, 'c')
    c.line([(150, 224), (240, 330), (990, 330), (1080, 224)], SENSE, 9)
    c.text(620, 316, 'long: 75 s', 31, SENSE, True, 'c')
    c.rrect(30, 372, W - 60, 164, 12, fill=WHITE)
    c.text(56, 420, f"always the way with the best average so far: {L['ways, always the best known']['robots_that_gave_up_the_short_way']:.0f} of 100 robots give up the short way", 31, INK)
    c.text(56, 464, f"one trip in ten by chance: {L['ways, one trip in ten at random']['robots_that_gave_up_the_short_way']:.0f} of 100 robots give up the short way", 31, INK)
    c.text(56, 512, f"The short way is better on average: {L['ways, short always']:.0f} s. After a bad day nobody looks again.", 31, INK, True)
    save(c, 'G8_ways')

# FIGURE D5_G10_offset.png
if do('offset'):
    W, H = 1240, 600
    c = card(W, H)
    R = NUM['old_is_wrong']['one number']
    ks = ['1', '2', '3', '5', '10', '20', '40']
    A = Axes(c, 100, 80, 1090, 390, 0, 7, 0, 100)
    A.frame([], [0, 25, 50, 75, 100], '', 'grasped, of 100 cups, after the camera was pushed')
    for i, k in enumerate(ks):
        m, lo, hi = R[k]['here']
        X = A(i + .5, 0)[0]
        c.line([A(i + .5, lo), A(i + .5, hi)], SENSE, 12, .45)
        c.circ(*A(i + .5, m), 13, fill=SENSE, stroke=WHITE, w=3)
        c.circ(*A(i + .5, lo), 9, fill=ACT, stroke=WHITE)
        c.text(X + 20, A(0, lo)[1] + (10 if lo > 8 else -6), f'{lo:.0f}', 28, ACT, True)
        c.text(X, 512, k, 33, INK, True, 'c')
    c.text(645, 562, 'cups that a person has measured (teal: middle of 30 robots, orange: the worst robot)', 30, INK, al='c')
    save(c, 'G10_offset')

# FIGURE D5_G2_weights.png
if do('weights'):
    W, H = 1240, 560
    c = card(W, H)
    w = NUM['best_sum']['weights']
    A = Axes(c, 90, 80, 1110, 370, -.7, 24.7, -5.2, 5.2)
    A.frame([], [-4, -2, 0, 2, 4], '', 'proof that a week adds: ln(chance with 5 blue cups / chance without)')
    for m in range(25):
        X, Y = A(m, w[m])
        Z = A(m, 0)[1]
        c.rrect(X - 15, min(Y, Z), 30, max(3, abs(Y - Z)), 3, fill=ACT if w[m] > 0 else GRY)
    for m in range(0, 25, 2):
        c.text(A(m, 0)[0], 484, f'{m}', 28, GRY, al='c')
    c.text(645, 526, 'missed cups in the week', 31, INK, al='c')
    c.text(A(13.7, 0)[0], A(0, 2.9)[1], '13: probably a wet week', 29, INK, True, 'c')
    c.text(A(6.6, 0)[0], A(0, 2.9)[1], '7: strong proof', 29, ACT, True, 'c')
    save(c, 'G2_weights')
