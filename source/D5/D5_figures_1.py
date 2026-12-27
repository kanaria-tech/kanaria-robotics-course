"""Still drawings of D5, part 1: opening, D5.1 and D5.2.

    .venv/bin/python D5/D5_figures_1.py              all
    .venv/bin/python D5/D5_figures_1.py job four     only these

The numbers come from D5_numbers.json and D5_exercise_many_years.json, or are calculated here."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_draw import *  # noqa: E402,F403
from D5_numbers import FEW, FIRST, QUIET  # noqa: E402
from D5_world import cups  # noqa: E402

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
LAMP = (0.95, 0.80, 0.35)

# FIGURE D5_opening_job.png      slide "The job: the hand of D0 goes to work"
if do('job'):
    W, H = 1240, 640
    c = card(W, H)
    mm = 2.1
    c.text(40, 52, 'the canteen where our robot works', 32, INK, True)
    scene(c, 40, 262, mm, 190, 'red', 191, h=1.55, seed=3)
    for i, (t, b) in enumerate((('100', ' cups in a week'), ('40', ' weeks'), ('99', ' of 100 grasped on the first day'))):
        w = c.text(760, 120 + i * 74, t, 46, ACT if i < 2 else GRN, True)
        c.text(760 + w, 120 + i * 74, b, 31, INK)
    c.line([(30, 348), (W - 30, 348)], LINE, 2)
    c.text(40, 398, 'nine other canteens with the same robot', 32, INK, True)
    for i in range(10):
        house(c, 90 + i * 118, 565, 92, on=i == 0)
        small_cup(c, 90 + i * 118, 535, 34, RED_)
    c.text(90, 606, 'ours', 30, INK, True, 'c')
    c.text(208 - 40, 606, 'there every week is like the first day', 30, GRY)
    save(c, 'opening_job')

# FIGURE D5_topic1_opener.png
if do('opener1'):
    W, H = 940, 975
    c = card(W, H)
    c.text(50, 66, 'first day', 40, INK, True)
    scene(c, 70, 350, 2.5, 170, 'red', 171, h=1.9, seed=3)
    c.text(50, 520, 'week 13', 40, INK, True)
    a = float(FIRST.place(np.array([K.picture_of(200, CUPS['blue'])]))[0, 0])
    print('hand for a blue cup at 200:', a)
    scene(c, 70, 810, 2.5, 200, 'blue', max(20, min(300, a)), h=1.9, seed=5)
    c.text(W / 2, 940, 'the same robot, the same 401 numbers', 36, THINK, True, 'c')
    save(c, 'topic1_opener')

# FIGURE D5_topic1_four.png      slide "Predict first: four changes at the counter"
if do('four'):
    W, H = 2140, 470
    c = card(W, H)
    mm, w = 1.42, 520
    for i, (t, sub) in enumerate((('A  less light', '20% less than on the first day'), ('B  camera pushed', 'by 15 mm, nobody saw it'), ('C  blue cups', 'instead of red ones'), ('D  only on the left', 'the tray is new'))):
        x = 34 + i * 532
        c.rrect(x - 14, 20, 512, 430, 14, fill=WHITE)
        c.text(x + 10, 72, t, 38, INK, True)
        c.text(x + 10, 112, sub, 30, GRY)
        x += 14
        y = 330
        if i == 0:
            scene(c, x, y, mm, 170, 'red', light=.8, seed=3)
        elif i == 1:
            scene(c, x, y, mm, 170, 'red', moved=15, seed=3)
            c.rrect(x + 205, 146, 60, 36, 6, fill=GRY)
            c.circ(x + 235, 182, 11, fill=INK)
            c.arrow(x + 280, 164, x + 345, 164, ACT, 6, 20)
        elif i == 2:
            scene(c, x, y, mm, 170, 'blue', seed=3)
        else:
            scene(c, x, y, mm, 100, 'red', seed=3)
            c.arrow(x + 330, 270, x + 250, 270, ACT, 6, 20)
        c.text(x, 425, 'what the camera sees', 27, SENSE)
    save(c, 'topic1_four')

# FIGURE D5_topic1_result.png    slide "Two of the four break the robot"
if do('result'):
    W, H = 1240, 560
    c = card(W, H)
    R = NUM['changes']
    c.text(40, 54, 'grasped, of 100 cups', 32, INK, True)
    bars(c, 20, 84, W - 40, 450, [('first day', R['first day']['share'], GRY), ('A  less light', R['light 0.8']['share'], SENSE), ('B  camera pushed', R['moved 15']['share'], ACT), ('C  blue cups', R['blue']['share'], ACT),
                                  ('D  only on the left', R['left']['share'], SENSE)], size=32, label=300)
    save(c, 'topic1_result')

# FIGURE D5_topic1_errors.png    slide "The same loss, two different causes"
if do('errors'):
    W, H = 1240, 660
    c = card(W, H)
    for i, (t, how, note) in enumerate((('camera pushed by 15 mm', dict(moved=15.), 'nearly all too far to the left, by the same distance'), ('blue cups', dict(blue=1.), 'anywhere, and 16 of them outside this picture'))):
        y0 = 40 + i * 300
        A = Axes(c, 60, y0 + 74, 1120, 120, -160, 160, 0, 1, 28)
        e = FIRST.error(cups(100, 31 + i, **how))[0]
        c.text(40, y0 + 26, t, 34, INK, True)
        c.text(1200, y0 + 26, note, 32, ACT, True, 'r')
        X0, X1 = A(-10, 0)[0], A(10, 0)[0]
        c.rrect(X0, y0 + 66, X1 - X0, 132, 4, fill=GRN, a=.25)
        r = np.random.default_rng(4)
        for v in e:
            if abs(v) <= 158:
                c.circ(*A(v, .08 + .84 * r.random()), 7.5, fill=GRN if abs(v) <= 10 else ACT, stroke=WHITE, w=1.5)
        A.frame([-150, -100, -50, 0, 50, 100, 150], [], 'the hand stands so many mm to the right of the cup' if i else '')
        print(t, 'mean', e.mean(), 'sd', e.std(), 'inside', (abs(e) <= 10).sum(), 'outside picture', (abs(e) > 158).sum())
    save(c, 'topic1_errors')

# FIGURE D5_topic1_time.png      slide "Sudden, slow, or coming back"
if do('time'):
    W, H = 1240, 690
    c = card(W, H)
    x = np.linspace(0, 40, 400)
    f = [np.where(x < 13, 97, 45), 97 - 55 / (1 + np.exp(-(x - 24) / 4.5)), np.where(((x > 9) & (x < 16)) | ((x > 26) & (x < 33)), 52, 97)]
    for i, (t, sub) in enumerate((('Sudden', 'somebody buys blue cups, or knocks against the camera'), ('Slow', 'a lamp gets weaker, a rubber finger wears down'), ('Coming back', 'low sun in winter, the big party every summer'))):
        y0 = 28 + i * 214
        c.text(40, y0 + 34, t, 36, INK, True)
        c.text(270, y0 + 34, sub, 31, GRY)
        A = Axes(c, 60, y0 + 56, 1130, 112, 0, 40, 30, 105, 26)
        A.band(x, np.full(400, 30), f[i], SENSE, .14)
        A.line(x, f[i], SENSE, 5)
        c.line([A(0, 30), A(40, 30)], GRY, 2.5)
        c.arrow(*A(38, 30), *A(40, 30), GRY, 3, 14)
    c.text(1190, 672, 'time', 28, GRY, al='r')
    save(c, 'topic1_time')

# FIGURE D5_topic1_fading.png    slide "Nobody notices the first weeks"
if do('fading'):
    W, H = 1240, 620
    c = card(W, H)
    m = NUM['baseline']['2.5 per week']['curve']
    A = Axes(c, 100, 90, 1090, 400, 1, 40, 0, 100)
    A.frame([1, 10, 20, 30, 40], [0, 25, 50, 75, 100], 'week', 'missed, of 100 cups')
    for i, v in enumerate(m):
        X, Y = A(i + 1, v)
        c.rrect(X - 10, Y, 20, 490 - Y, 3, fill=ACT if i >= 12 else GRY)
    c.line([(A(12.5, 0)[0], 90), (A(12.5, 0)[0], 490)], INK, 3, 1, [10, 8])
    c.text(A(13, 0)[0], 118, 'from here on the light gets weaker,', 31, INK)
    c.text(A(13, 0)[0], 154, 'by 2.5% every week', 31, INK)
    print('weeks 13..20', m[12:20])
    save(c, 'topic1_fading')

# FIGURE D5_topic1_wheel.png     slide "The body changes, too"
if do('wheel'):
    W, H = 1240, 560
    c = card(W, H)
    for i, (t, d, col) in enumerate((('new wheels: 100 mm', 100, GRN), ('worn wheels: 98 mm', 98, ACT))):
        y = 160 + i * 215
        c.text(40, y - 92, t, 34, INK, True)
        c.line([(60, y + 32), (1180, y + 32)], GRY, 3)
        L = 1040 * d / 100
        c.line([(80, y + 32), (80 + L, y + 32)], col, 9)
        c.circ(80 + L, y - 4, 34, fill=INK)
        c.circ(80 + L, y - 4, 12, fill=WHITE)
        c.text(80, y + 72, 'start', 28, GRY)
        c.text(80 + L - 48, y + 4, f'{50 * d / 100:.0f} m', 42, col, True, 'r')
    c.line([(1120, 120), (1120, 420)], INK, 2.5, 1, [9, 8])
    c.text(620, 520, 'The robot counts the same turns and believes in both cases: 50 m.', 32, INK, al='c')
    save(c, 'topic1_wheel')

# FIGURE D5_topic2_opener.png
if do('opener2'):
    W, H = 940, 975
    c = card(W, H)
    y = [r['missed'] for r in RUN['light_never']['year_of_seed_1']][:26]
    A = Axes(c, 60, 140, 830, 620, .4, 26.6, 0, 45, 32)
    c.line([(60, 760), (890, 760)], GRY, 3)
    for i, v in enumerate(y):
        X, Y = A(i + 1, min(v, 45))
        c.rrect(X - 12, Y, 24, 760 - Y, 3, fill=ACT if i >= 12 else GRY)
    c.text(60, 70, 'missed cups, week after week', 38, INK, True)
    c.text(60, 822, 'week 1', 32, GRY)
    c.text(890, 822, 'week 26', 32, GRY, al='r')
    c.text(W / 2, 920, 'When would you have called somebody?', 40, THINK, True, 'c')
    print(y)
    save(c, 'topic2_opener')

# FIGURE D5_topic2_table.png     slide "No signal sees everything"
if do('table'):
    W, H = 2140, 720
    c = card(W, H)
    S = NUM['signals']
    cols = [('missed', 'missed cups', 'the hand feels them'), ('picture', 'the pictures', 'their average colour'), ('hand', 'a person measures', 'ten cups each week')]
    rows = [('blue', 'only blue cups'), ('few blue', '5 of 100 cups are blue'), ('moved 15', 'camera pushed by 15 mm'), ('light 0.8', 'light 20% weaker'), ('light 1.3', 'light 30% stronger'), ('left', 'cups only on the left')]
    for j, (_, t, sub) in enumerate(cols):
        x = 990 + j * 420
        c.text(x, 56, t, 36, INK, True, 'c')
        c.text(x, 94, sub, 29, GRY, al='c')
    good = {'blue': 6, 'few blue': 94, 'moved 15': 9, 'light 0.8': 91, 'light 1.3': 95, 'left': 99}
    for i, (k, t) in enumerate(rows):
        y = 116 + i * 98
        c.rrect(24, y, W - 48, 88, 10, fill=WHITE)
        c.text(50, y + 56, t, 35, INK, True)
        c.text(740, y + 56, f'grasps {good[k]}', 31, GRY, al='r')
        for j, (q, _, _) in enumerate(cols):
            v, x = S[k][q], 990 + j * 420
            r = 11 + 24 * (v / 100) ** .5
            c.circ(x - 62, y + 44, r, fill=SENSE if v >= 50 else mix(WHITE, SENSE, .55) if v >= 10 else WHITE, stroke=SENSE, w=3)
            c.text(x - 12, y + 57, f'{int(v + .5)}%', 38, INK if v >= 10 else ACT, True)
    print({k: S[k] for k, _ in rows})
    save(c, 'topic2_table')

# FIGURE D5_topic2_limits.png    slide "Low limit: false alarms. High limit: missed changes"
if do('limits'):
    W, H = 1240, 650
    c = card(W, H)
    for i, (p, t, col) in enumerate(((QUIET, 'nothing has changed', GRY), (FEW, '5 of 100 cups are blue now', ACT))):
        y0 = 86 + i * 268
        A = Axes(c, 60, y0, 1130, 170, -.6, 30.6, 0, .24, 27)
        for k in range(31):
            X, Y = A(k, p[k])
            c.rrect(X - 14, Y, 28, y0 + 170 - Y, 3, fill=col)
        A.frame(range(0, 31, 5), [], 'missed cups in one week' if i else '')
        c.text(1190, y0 + 22, t, 34, INK, True, 'r')
        for lim, u in ((5, 'low limit'), (15, 'high limit')):
            X = A(lim + .5, 0)[0]
            c.line([(X, y0 - 22), (X, y0 + 170)], THINK, 4, 1, [12, 8])
            if i == 0:
                c.text(X, 50, u, 31, THINK, True, 'c')
            q = 100 * p[lim + 1:].sum()
            c.text(X + 12, y0 + (100 if lim == 15 else 52 if i == 0 else 4), f'rings in {q:.0f}' + '%' + ' of the weeks', 29, INK)
            print(t, lim, q)
    save(c, 'topic2_limits')

# FIGURE D5_topic2_tradeoff.png  slide "You choose which mistake you prefer"
if do('tradeoff'):
    W, H = 1240, 660
    c = card(W, H)
    L = NUM['alarms']['limits']
    A = Axes(c, 110, 80, 1080, 450, 0, 8, 0, 16)
    A.frame(range(0, 9, 2), [0, 4, 8, 12, 16], 'false alarms in a quiet year', 'weeks until it notices five blue cups in 100')
    ks = [k for k in range(5, 17)]
    P = [(L[str(k)]['false_per_year'], L[str(k)]['weeks_few']) for k in ks]
    A.line(*zip(*P), THINK, 5)
    for k, (f, w) in zip(ks, P):
        c.circ(*A(f, w), 10, fill=THINK, stroke=WHITE, w=2)
        if k in (5, 8, 10, 12, 15):
            X, Y = A(f, w)
            c.text(X + 16, Y - 12, f'limit {k}', 30, THINK, True)
    b = NUM['alarms']['best_sum_with_at_most_half_a_false_alarm_per_year']['6']
    X, Y = A(b['false_per_year'], b['weeks_few'])
    c.circ(X, Y, 15, fill=GRN, stroke=WHITE, w=3)
    c.text(X + 26, Y + 30, 'a better idea comes next', 31, GRN, True)
    print(P, b)
    save(c, 'topic2_tradeoff')

# FIGURE D5_topic2_reference.png slide "Compare with the first day, not with last month"
if do('reference'):
    W, H = 1240, 650
    c = card(W, H)
    B = NUM['baseline']['1 per week']
    A = Axes(c, 100, 90, 1090, 400, 1, 40, 0, 30)
    A.frame([1, 10, 20, 30, 40], [0, 10, 20, 30], 'week', 'missed, of 100 cups')
    m = B['curve']
    for i, v in enumerate(m):
        X, Y = A(i + 1, v)
        c.rrect(X - 10, Y, 20, 490 - Y, 3, fill=ACT if i >= 12 else GRY)
    X = A(B['first']['week'][0], 0)[0]
    c.line([(X, 150), (X, 490)], GRN, 5)
    c.text(X - 14, 178, 'compared with the first weeks:', 31, GRN, True, 'r')
    c.text(X - 14, 214, f"rings in {B['first']['rings_in']} of 30 canteens, about week {B['first']['week'][0]:.0f}", 31, INK, al='r')
    c.text(X - 14, 276, 'compared with the last four weeks:', 31, THINK, True, 'r')
    c.text(X - 14, 312, f"rings in {B['last']['rings_in']} of 30 canteens before week 40", 31, INK, al='r')
    save(c, 'topic2_reference')
