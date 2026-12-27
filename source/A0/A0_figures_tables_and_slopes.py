"""Pictures and animations of A0.3 (a table of numbers that changes arrows) and of A0.4 (slopes, small steps).
One of them: .venv/bin/python A0/A0_figures_tables_and_slopes.py <name>      All: without a name"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_draw import *

AV = lambda m, v: (m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1])
HOUSE = [(0, 0), (2, 0), (2, 1), (1, 2), (0, 1)]
num = lambda v: (f'{v:.1f}' if abs(v - round(v)) > 0.04 else f'{v:.0f}').replace('-0', '0' if abs(v) < 0.05 else '-0').replace('-', '−')


def world(c, s, m, n=6, col=LINE, w=3):
    """the squares of the paper after the machine has worked on them"""
    k = c.c
    k.save()
    k.rectangle(*s.box)
    k.clip()
    for q in range(-n * 2, n * 2 + 1):
        c.line([s(AV(m, (q, -20))), s(AV(m, (q, 20)))], col, w)
        c.line([s(AV(m, (-20, q))), s(AV(m, (20, q)))], col, w)
    k.restore()


# FIGURE A0_topic3_machine.gif
#        A0, slide "A matrix is a table that moves every arrow in the same way" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py machine
if do('machine'):
    T = [[0.8, -0.6], [0.6, 0.8]]

    def scene(u):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, 740, H), (300, 570), 165, step=1, numbers=0, axes=False)
        a = u * math.degrees(math.atan2(0.6, 0.8))
        m = [[math.cos(rad(a)), -math.sin(rad(a))], [math.sin(rad(a)), math.cos(rad(a))]]
        world(c, s, m, col=(0.72, 0.69, 0.88), w=3)
        s.arrow((0, 0), (2, 1), GRY, 7, 28) if u > 0.02 else None
        x, y, v = AV(m, (1, 0)), AV(m, (0, 1)), AV(m, (2, 1))
        s.arrow((0, 0), v, THINK, 13, 42)
        s.arrow((0, 0), x, RED, 13, 40)
        s.arrow((0, 0), y, GREEN, 13, 40)
        c.circ(*s((0, 0)), 13, fill=INK)
        if u > 0.02:
            c.text(s((2, 1))[0] + 16, s((2, 1))[1] + 58, '(2, 1)', 42, GRY, True, 'c')
        c.text(s(v)[0] + 16, s(v)[1] - 20, '(1, 2)' if u > 0.98 else '(2, 1)' if u < 0.02 else '', 46, THINK, True)
        x0 = 790
        c.text(x0, 80, 'The machine', 40, INK, True)
        table2(c, x0, 116, [[0.8, '−0.6'], [0.6, 0.8]], 48, dx=176)
        for i, (n_, col) in enumerate((('red', RED), ('green', GREEN))):
            c.text(x0 + 100 + 176 * i, 310, 'here goes', 34, col, True, 'c')
            c.text(x0 + 100 + 176 * i, 350, n_, 34, col, True, 'c')
        c.text(x0, 480, 'in:', 40, GRY, True)
        c.text(x0 + 130, 484, '(2, 1)', 54, GRY, True)
        c.text(x0, 570, 'out:', 40, THINK if u > 0.98 else LINE, True)
        c.text(x0 + 130, 574, '(1, 2)', 54, THINK if u > 0.98 else LINE, True)
        c.text(x0, 690, 'grey: before', 34, GRY)
        return c.arr()

    fr = [scene(0)] * 24 + [scene(u) for u in move(0, 1, 50)]
    gif(fr, 'A0_topic3_machine.gif', hold=70)

# FIGURE A0_topic3_many_jobs.gif
#        A0, slide "Other numbers, another job" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py jobs
if do('jobs'):
    I_ = ((1, 0), (0, 1))
    jobs = [('stretch', ((2, 0), (0, 1))), ('mirror', ((-1, 0), (0, 1))), ('turn', ((0, -1), (1, 0))), ('lean', ((1, 0.5), (0, 1)))]

    def panel(c, x, y, w, h, name, m, u):
        o = (x + w * (0.6 if name == 'turn' else 0.62 if name == 'mirror' else 0.16), y + h - 60)
        s = Sheet(c, (x, y, w, h), o, 82, step=1, numbers=0, axes=False)
        if name == 'turn':
            a = u * 90
            k = ((math.cos(rad(a)), -math.sin(rad(a))), (math.sin(rad(a)), math.cos(rad(a))))
        else:
            k = [[I_[i][j] + (m[i][j] - I_[i][j]) * u for j in range(2)] for i in range(2)]
        c.line([s(p) for p in HOUSE], GRY, 4, 1, [3, 11], True)
        P = [s(AV(k, p)) for p in HOUSE]
        c.line(P, THINK, 5, 0.22, None, True, THINK)
        c.line(P, THINK, 6, 1, None, True)
        s.arrow((0, 0), AV(k, (1, 0)), RED, 10, 30)
        s.arrow((0, 0), AV(k, (0, 1)), GREEN, 10, 30)
        c.circ(*o, 9, fill=INK)
        c.text(x + 22, y + 48, name, 42, INK, True)
        table2(c, x + w - 196, y + 20, [[num(v) for v in q] for q in m], 40, dx=78, dy=52)

    def scene(u):
        c = Cv(W, H)
        for i, (n, m) in enumerate(jobs):
            panel(c, (i % 2) * 630, (i // 2) * 400, 610, 380, n, m, u)
        return c.arr()

    fr = [scene(0)] * 14 + [scene(u) for u in move(0, 1, 36)]
    gif(fr, 'A0_topic3_many_jobs.gif', hold=70)

# FIGURE A0_topic3_table_of_a_turn.png
#        A0, slide "The table of a turn holds cosine and sine" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py turntable
if do('turntable'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    o, k, a = (600, 610), 520, 37
    P = lambda x, y: (o[0] + k * x, o[1] - k * y)
    x, y = math.cos(rad(a)), math.sin(rad(a))
    c.line([P(-0.95, 0), P(1.12, 0)], GRY, 3)
    c.line([P(0, 0), P(0, 1.08)], GRY, 3)
    pale = lambda q: tuple(0.35 * u + 0.65 * v for u, v in zip(q, LT))
    c.arrow(*o, *P(1, 0), pale(RED), 9, 30)
    c.arrow(*o, *P(0, 1), pale(GREEN), 9, 30)
    for p, q, r in (((0, 0), (x, 0), (x, y)), ((0, 0), (-y, 0), (-y, x))):
        c.line([P(*p), P(*q)], INK, 7, 1, [4, 15])
        c.line([P(*q), P(*r)], INK, 7, 1, [4, 15])
    arc(c, o, 120, 0, a, THINK, 8)
    arc(c, o, 120, 90, 90 + a, THINK, 8)
    c.text(o[0] + 134, o[1] - 36, 'θ', 50, THINK, True)
    c.text(o[0] - 50, o[1] - 142, 'θ', 50, THINK, True, 'c')
    c.arrow(*o, *P(x, y), RED, 15, 46)
    c.arrow(*o, *P(-y, x), GREEN, 15, 46)
    c.circ(*o, 12, fill=INK)
    c.text(P(x / 2, 0)[0], o[1] + 54, 'cos θ', 46, INK, True, 'c')
    c.text(P(x, 0)[0] + 22, P(0, y / 2)[1] + 14, 'sin θ', 46, INK, True)
    c.text(P(-y / 2, 0)[0], o[1] + 54, '−sin θ', 46, INK, True, 'c')
    c.text(P(-y, 0)[0] - 22, P(0, x / 2)[1] + 14, 'cos θ', 46, INK, True, 'r')
    c.text(P(x, y)[0] + 20, P(x, y)[1] - 34, 'red goes here', 42, RED, True, 'c')
    c.text(P(-y, x)[0] - 20, P(-y, x)[1] - 34, 'green goes here', 42, GREEN, True, 'c')
    c.text(W / 2, 740, 'pale: before the turn', 36, GRY, False, 'c')
    save(c, 'A0_topic3_table_of_a_turn.png')

# FIGURE A0_topic3_two_papers.gif
#        A0, slide "One point, two sheets of paper" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py papers
if do('papers'):

    def scene(a, end):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, 780, H), (305, 700), 17.8, x=(0, 25), y=(0, 28), numbers=0, axes=False, angle=a)
        s.arm(37, 53, 34, 0.25)
        s.axes(a, (30.6, 24.5))
        p = (16, 27)
        q = seen(p, a)
        t = rad(a)
        foot = (q[0] * math.cos(t), q[0] * math.sin(t))
        s.dash((0, 0), foot, RED, 9, (4, 17))
        s.dash(foot, p, GREEN, 9, (4, 17))
        s.dot(p, 19)
        c.circ(*s((0, 0)), 13, fill=INK)
        x0 = 825
        c.text(x0, 80, 'The point stays.', 40, INK, True)
        c.text(x0, 180, 'axes turned by', 38, GRY)
        c.text(x0 + 385, 184, f0(a) + '°', 54, INK, True, 'r')
        c.text(x0, 300, 'x', 54, RED, True)
        c.text(x0 + 385, 300, f0(q[0]), 78, RED, True, 'r')
        c.text(x0, 400, 'y', 54, GREEN, True)
        c.text(x0 + 385, 400, f0(q[1]), 78, GREEN, True, 'r')
        c.text(x0, 540, 'straight paper', 38, INK if not end else GRY, True)
        c.text(x0 + 385, 540, '(16, 27)', 46, INK if not end else GRY, True, 'r')
        c.text(x0, 610, 'turned paper', 38, INK if end else LINE, True)
        c.text(x0 + 385, 610, '(29, 12)', 46, INK if end else LINE, True, 'r')
        return c.arr()

    fr = [scene(0, 0)] * 34 + [scene(a, 0) for a in move(0, 36.87, 54)] + [scene(36.87, 1)]
    gif(fr, 'A0_topic3_two_papers.gif', hold=70)

# FIGURE A0_topic3_order.gif
#        A0, slide "Two machines: which one works first?" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py order
if do('order'):
    ST = lambda u: ((1 + u, 0), (0, 1))

    def TU(u):
        a = rad(90 * u)
        return ((math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a)))

    mul = lambda a, b: tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))

    def scene(u1, u2):
        c = Cv(W, H)
        for i in range(2):
            x = i * 630
            m = mul(ST(u2), TU(u1)) if i == 0 else mul(TU(u2), ST(u1))
            s = Sheet(c, (x, 0, 610, H), (x + (400 if i == 0 else 330), 700), 90, step=1, numbers=0, axes=False)
            c.line([s(p) for p in HOUSE], GRY, 4, 1, [3, 11], True)
            P = [s(AV(m, p)) for p in HOUSE]
            c.line(P, (THINK, ACT)[i], 5, 0.22, None, True, (THINK, ACT)[i])
            c.line(P, (THINK, ACT)[i], 7, 1, None, True)
            s.arrow((0, 0), AV(m, (1, 0)), RED, 10, 30)
            s.arrow((0, 0), AV(m, (0, 1)), GREEN, 10, 30)
            c.circ(*s((0, 0)), 10, fill=INK)
            n = ('turn', 'then stretch') if i == 0 else ('stretch', 'then turn')
            c.text(x + 30, 66, '1  ' + n[0], 46, INK if u1 > 0 else LINE, True)
            c.text(x + 30, 126, '2  ' + n[1], 46, INK if u2 > 0 else LINE, True)
        return c.arr()

    fr = [scene(0, 0)] * 14 + [scene(u, 0) for u in move(0.01, 1, 34)] + [scene(1, 0)] * 12 + [scene(1, u) for u in move(0.01, 1, 34)]
    gif(fr, 'A0_topic3_order.gif', hold=70)

# FIGURE A0_topic3_no_way_back.gif
#        A0, slide "The way back, and when there is none" | topic A0.3
#        only this one: python3 A0/A0_figures_tables_and_slopes.py noback
if do('noback'):
    PT = [((1, 2), THINK), ((1, 1), ACT), ((2, 1.5), SENSE), ((2, 0.6), AMB)]

    def scene(u, st):
        c = Cv(W, H)
        for i in range(2):
            x = i * 630
            s = Sheet(c, (x, 0, 610, H), (x + 250 - 0 * i, 560), 150, step=1, numbers=0, axes=False)
            a = 37 * u
            m = ((math.cos(rad(a)), -math.sin(rad(a))), (math.sin(rad(a)), math.cos(rad(a)))) if i == 0 else ((1, 0), (0, 1 - u))
            world(c, s, m, col=(0.72, 0.69, 0.88), w=3) if (i == 0 or u < 0.97) else c.line([(x, 560), (x + 610, 560)], (0.72, 0.69, 0.88), 6)
            for p, col in PT:
                s.dot(AV(m, p), 22, col)
            c.circ(*s((0, 0)), 11, fill=INK)
            c.text(x + 305, 64, ('turn', 'flatten')[i], 50, INK, True, 'c')
            t = (('turn back by −37°', 'and all four are back'), ('which dot was where?', 'nobody knows'))[i]
            c.rrect(x + 60, 612, 490, 130, 14, fill=WHITE)
            c.text(x + 305, 660, t[0], 42, (GRN, RED)[i] if st else LINE, True, 'c')
            c.text(x + 305, 716, t[1] if st else '', 38, INK, False, 'c')
        return c.arr()

    fr = [scene(0, 0)] * 22 + [scene(u, 0) for u in move(0, 1, 40)] + [scene(1, 0)] * 10 + [scene(1, 1)]
    gif(fr, 'A0_topic3_no_way_back.gif', hold=60)


# the drive of the small robot: 1 s faster and faster, 3 s steady, 1 s slower
def speed(t):
    return 0.2 * t if t < 1 else 0.2 if t < 4 else max(0.2 * (5 - t), 0)


def place(t):
    return 0.1 * t * t if t < 1 else 0.1 + 0.2 * (t - 1) if t < 4 else 0.7 + 0.2 * (t - 4) - 0.1 * (t - 4) ** 2 if t < 5 else 0.8


def accel(t):
    return 0.2 if t < 1 else 0 if t < 4 else -0.2


# FIGURE A0_topic4_slope.gif
#        A0, slide "Velocity is the slope of the place" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py slope
if do('slope'):

    def scene(t):
        c = Cv(W, H)
        X, Y = chart(c, (110, 250, 700, 420), (0, 5, 1), (0, 0.8, 0.2), 'time (s)', 'place (m)')
        c.line([(110, 130), (810, 130)], GRY, 5)
        for q in range(5):
            x = 150 + q * 155
            c.line([(x, 130), (x, 148)], GRY, 4)
            c.text(x, 186, f1(q * 0.2), 30, GRY, False, 'c')
        c.bot(150 + place(t) / 0.2 * 155, 90, 0, 36)
        c.line([(X(q / 25), Y(place(q / 25))) for q in range(126)], THINK, 4, 0.25)
        n = max(2, int(t * 25))
        c.line([(X(t * i / n), Y(place(t * i / n))) for i in range(n + 1)], THINK, 10)
        v = speed(t)
        a = 0.75
        c.line([(X(t - a), Y(place(t) - v * a)), (X(t + a), Y(place(t) + v * a))], ACT, 7)
        c.circ(X(t), Y(place(t)), 15, fill=THINK)
        x0 = 860
        c.text(x0, 300, 'slope of the curve', 38, ACT, True)
        c.text(x0, 352, '= velocity', 38, ACT, True)
        c.text(x0, 460, f2(v), 92, ACT, True)
        c.text(x0 + 180, 460, 'm/s', 44, ACT, True)
        t_ = 'faster and faster' if t < 0.98 else 'steady' if t < 4.02 else 'slower and slower' if t < 4.95 else 'stands still'
        c.text(x0, 570, t_, 38, INK, True)
        return c.arr()

    fr = [scene(t / 20) for t in range(0, 101)] + [scene(5)] * 10 + [scene(2.5)]
    gif(fr, 'A0_topic4_slope.gif', hold=40)

# FIGURE A0_topic4_straight_line.png
#        A0, slide "A straight line needs only two numbers" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py straight
if do('straight'):
    c = Cv(W, H)
    X, Y = chart(c, (110, 90, 660, 560), (0, 5, 1), (0, 1.6, 0.4), 'time (s)', 'place (m)')
    pl = lambda t: 0.5 + 0.2 * t
    c.line([(X(0), Y(0)), (X(0), Y(0.5))], SENSE, 14)
    c.line([(X(0), Y(0.5)), (X(5), Y(1.5))], THINK, 10)
    for t in (1, 2):
        c.line([(X(t), Y(pl(t))), (X(t + 1), Y(pl(t)))], GRY, 6, 1, [4, 14])
        c.line([(X(t + 1), Y(pl(t))), (X(t + 1), Y(pl(t + 1)))], ACT, 10)
        c.text(X(t + 1) + 14, Y(pl(t + 0.5)) + 14, '0.2', 36, ACT, True)
    c.text(X(1.5), Y(pl(1)) + 42, '1 s', 34, GRY, True, 'c')
    c.line([(X(4), Y(0)), (X(4), Y(1.3))], INK, 4, 1, [4, 14])
    c.circ(X(4), Y(1.3), 16, fill=INK)
    c.text(X(4) - 24, Y(1.3) - 24, '1.3', 42, INK, True, 'r')
    c.text(X(0) + 22, Y(0.22), 'start value 0.5', 38, SENSE, True)
    x0 = 820
    c.text(x0, 150, 'place after 4 s', 38, INK, True)
    c.text(x0, 235, '0.5', 52, SENSE, True)
    c.text(x0 + 400, 235, 'start value', 32, SENSE, False, 'r')
    c.text(x0, 310, '+ 0.2 × 4', 52, ACT, True)
    c.text(x0 + 400, 310, 'slope × time', 32, ACT, False, 'r')
    c.line([(x0, 350), (x0 + 400, 350)], GRY, 4)
    c.text(x0, 420, '= 1.3 m', 52, INK, True)
    c.text(x0, 560, 'Every second adds', 36, GRY)
    c.text(x0, 604, 'the same 0.2 m.', 36, GRY)
    save(c, 'A0_topic4_straight_line.png')

# FIGURE A0_topic4_smaller_step.gif
#        A0, slide "Make the step smaller, and the answer settles" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py smaller
if do('smaller'):
    pl = lambda t: 0.1 * t * t

    def scene(h, rows):
        c = Cv(W, H)
        X, Y = chart(c, (110, 90, 660, 560), (0, 4, 1), (0, 1.6, 0.4), 'time (s)', 'place (m)')
        c.line([(X(q / 20), Y(pl(q / 20))) for q in range(81)], THINK, 9)
        m = (pl(2 + h) - pl(2)) / h
        c.line([(X(0.6), Y(pl(2) - 1.4 * m)), (X(3.9), Y(pl(2) + 1.9 * m))], ACT, 6)
        if h > 0.12:
            c.line([(X(2), Y(pl(2))), (X(2 + h), Y(pl(2)))], RED, 7, 1, [4, 14])
            c.line([(X(2 + h), Y(pl(2))), (X(2 + h), Y(pl(2 + h)))], GREEN, 7, 1, [4, 14])
        c.circ(X(2 + h), Y(pl(2 + h)), 13, fill=ACT)
        c.circ(X(2), Y(pl(2)), 15, fill=THINK)
        x0 = 820
        c.text(x0, 120, 'step', 38, GRY, True)
        c.text(x0 + 400, 120, 'slope', 38, GRY, True, 'r')
        for i, (a, b) in enumerate((('1 s', '0.5'), ('0.1 s', '0.41'), ('0.01 s', '0.401'))):
            col = INK if i < rows else LINE
            c.text(x0, 200 + 76 * i, a, 46, col, True)
            c.text(x0 + 400, 200 + 76 * i, b, 50, ACT if i < rows else LINE, True, 'r')
        c.line([(x0, 400), (x0 + 400, 400)], GRY if rows > 2 else LINE, 4)
        c.text(x0, 470, 'settles at', 40, INK if rows > 2 else LINE, True)
        c.text(x0 + 400, 474, '0.4 m/s', 52, ACT if rows > 2 else LINE, True, 'r')
        c.text(x0, 590, 'speed at 2 seconds', 36, GRY)
        return c.arr()

    fr = [scene(1, 1)] * 26 + [scene(1 * 0.1 ** (i / 34), 1) for i in range(35)] + [scene(0.1, 2)] * 22 + [scene(0.1 * 0.1 ** (i / 16), 2) for i in range(17)] + [scene(0.01, 3)]
    gif(fr, 'A0_topic4_smaller_step.gif', hold=60)

# FIGURE A0_topic4_three_curves.png
#        A0, slide "The slope of the velocity has a name, too" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py curves
if do('curves'):
    c = Cv(W, H)
    for i, (fn, col, t, y, s_, f_) in enumerate(((place, THINK, 'place, in metres', (0, 0.8, 0.4), 'x', f1), (speed, ACT, 'velocity, in metres per second', (0, 0.2, 0.1), 'ẋ', f1), (accel, SENSE, 'acceleration, in metres per second, each second', (-0.2, 0.2, 0.2), 'ẍ', f1))):
        y0 = 56 + i * 240
        X, Y = chart(c, (130, y0, 1060, 150), (0, 5, 1), y, None, None, 34, (f0 if i == 2 else (lambda v: '')), f_)
        q = [v / 100 for v in range(0, 501)]
        c.line([(X(v), Y(fn(v))) for v in q], col, 9)
        c.text(130, y0 - 20, t, 38, col, True)
    c.text(1190, 768, 'time (s)', 34, GRY, False, 'r')
    save(c, 'A0_topic4_three_curves.png')

# FIGURE A0_topic4_adding_up.gif
#        A0, slide "Backwards: add up many small steps" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py adding
if do('adding'):
    vs = (0.1, 0.2, 0.2, 0.1)

    def scene(n, u):
        c = Cv(W, H)
        X, Y = chart(c, (120, 90, 700, 330), (0, 2, 0.5), (0, 0.3, 0.1), 'time (s)', 'speed (m/s)', xf=f1)
        y0 = 660
        k = 700 / 0.3
        c.line([(120, y0), (820, y0)], GRY, 4)
        for q in range(4):
            c.line([(120 + k * q / 10, y0), (120 + k * q / 10, y0 + 16)], GRY, 4)
            c.text(120 + k * q / 10, y0 + 56, f1(q / 10), 34, GRY, False, 'c')
        c.text(120, 545, 'way (m)', 38, INK, True)
        x = 120
        cols = (THINK, SENSE, ACT, AMB)
        tcol = (THINK, SENSE, ACT, DAMB)
        for i, v in enumerate(vs):
            c.rrect(X(i * 0.5) + 3, Y(v), 169, Y(0) - Y(v), 6, fill=cols[i], a=1 if i <= n else 0.2)
            if i < n or (i == n and u > 0):
                w = k * v * 0.5 * (1 if i < n else u)
                c.rrect(x, y0 - 62, w, 54, 6, fill=cols[i]) if w > 14 else None
                x += w
        x1 = 870
        for i, v in enumerate(vs):
            on = i < n or (i == n and u > 0.98)
            words(c, x1, 130 + 74 * i, [(f'{v} × 0.5 = ', GRY if on else LINE, False), (f2(v * 0.5), tcol[i] if on else LINE, True)], 44)
        on = n == 3 and u > 0.98
        c.line([(x1, 386), (x1 + 330, 386)], GRY if on else LINE, 4)
        c.text(x1, 454, 'together 0.3 m', 46, INK if on else LINE, True)
        return c.arr()

    fr = []
    for n in range(4):
        fr += [scene(n, u) for u in move(0, 1, 24)] + [scene(n, 1)] * 10
    gif(fr, 'A0_topic4_adding_up.gif', hold=60)

# FIGURE A0_topic4_downhill.gif
#        A0, slide "The slope also says which way is down" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py downhill
if do('downhill'):
    hill = lambda x: 0.25 * (x - 4) ** 2 + 0.6
    sl = lambda x: 0.5 * (x - 4)

    def scene(x, xs, v):
        c = Cv(W, H)
        c.rrect(0, 0, W, H, 16, fill=LT)
        X = lambda q: 70 + q * 140
        Y = lambda q: 660 - q * 118
        pts = [(X(q / 20), Y(hill(q / 20))) for q in range(0, 161)]
        c.line(pts + [(X(8), 700), (X(0), 700)], LINE, 1, 1, None, True, LINE)
        c.line(pts, INK, 9)
        for q in xs:
            c.circ(X(q), Y(hill(q)), 11, fill=AMB, a=0.7)
        m = sl(x)
        a = 0.95 / math.hypot(1, m * 118 / 140)
        c.line([(X(x - a), Y(hill(x) - m * a)), (X(x + a), Y(hill(x) + m * a))], ACT, 8)
        c.circ(X(x), Y(hill(x)), 22, fill=AMB, stroke=INK, w=3)
        s = -1 if m > 0 else 1
        if abs(m) > 0.09:
            L_ = 60 + 70 * abs(m)
            c.arrow(X(x), Y(hill(x)) - 62, X(x) + s * L_, Y(hill(x)) - 62, GRN, 12, 36)
        c.text(W / 2, 74, f'slope {f1(m)}', 56, ACT, True, 'c')
        c.text(W / 2, 134, 'rises to the right: go left' if m > 0.09 else 'falls to the right: go right' if m < -0.09 else 'almost level: arrived', 42, GRN, True, 'c')
        c.text(W / 2, 748, 'steep: a large step.   almost level: a small step', 36, GRY, False, 'c')
        return c.arr()

    fr = []
    for x0 in (7.4, 0.9):
        x, xs = x0, []
        fr += [scene(x, xs, 0)] * 16
        for n in range(5):
            xn = x - 0.9 * sl(x)
            xs.append(x)
            fr += [scene(q, xs, 0) for q in move(x, xn, 12)] + [scene(xn, xs, 0)] * 6
            x = xn
    c0 = [scene(6.4, [], 0)]
    gif(c0 + fr, 'A0_topic4_downhill.gif', hold=0)

# FIGURE A0_topic4_same_factor.png
#        A0, slide "The same factor again and again" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py factor
if do('factor'):
    c = Cv(W, H)
    X, Y = chart(c, (130, 80, 1080, 580), (0, 24, 4), (0, 1, 0.25), 'rounds', 'what is left', yf=f2, off=34)
    for n in range(25):
        v = 0.9**n
        c.rrect(X(n) - 15, Y(v), 30, Y(0) - Y(v), 5, fill=THINK)
    c.line([(X(n / 4), Y(math.exp(-n / 4 / 9.49))) for n in range(0, 97)], ACT, 6)
    c.text(X(2.6), Y(0.86), '1,  0.9,  0.81,  0.73, …', 44, THINK, True)
    c.text(X(8), Y(0.53), 'half is left after about 7 rounds', 40, INK, True)
    c.line([(X(7.1), Y(0.50)), (X(7.9), Y(0.535))], INK, 4)
    c.text(X(24.3), Y(0.28), 'one tenth after 22', 40, INK, True, 'r')
    c.line([(X(22), Y(0.25)), (X(22), Y(0.125))], INK, 4)
    save(c, 'A0_topic4_same_factor.png')

# FIGURE A0_topic4_scale_in_tens.png
#        A0, slide "A scale where every step is ten times more" | topic A0.4
#        only this one: python3 A0/A0_figures_tables_and_slopes.py tens
if do('tens'):
    c = Cv(W, H)
    things = [(1, '1 mm', THINK), (10, '1 cm', SENSE), (100, '10 cm', ACT), (1000, '1 m', INK)]
    c.rrect(0, 0, W, 360, 16, fill=LT)
    c.rrect(0, 390, W, 390, 16, fill=LT)
    c.text(40, 60, 'the usual scale: every step adds 200 mm', 40, INK, True)
    c.text(40, 450, 'scale in tens: every step multiplies by 10', 40, INK, True)
    x0, x1 = 80, 1140
    y = 220
    c.line([(x0, y), (x1, y)], INK, 6)
    for q in range(0, 1001, 200):
        x = x0 + (x1 - x0) * q / 1000
        c.line([(x, y), (x, y + 22)], INK, 4)
        c.text(x, y + 66, f'{q:,}', 38, GRY, False, 'c')
    for v, t, col in things:
        c.circ(x0 + (x1 - x0) * v / 1000, y, 16, fill=col)
    c.text(x0 - 10, y - 40, '1 mm and 1 cm are one spot', 36, RED, True)
    c.text(x0 + (x1 - x0) / 10 + 10, y + 118, '', 36, ACT, True, 'c')
    c.text(x1, y - 40, '1 m', 42, INK, True, 'c')
    y = 610
    c.line([(x0, y), (x1, y)], INK, 6)
    for i, (v, t, col) in enumerate(things):
        x = x0 + (x1 - x0) * i / 3
        c.line([(x, y), (x, y + 22)], INK, 4)
        c.circ(x, y, 18, fill=col)
        c.text(x, y - 42, t, 44, col, True, 'c')
        c.text(x, y + 66, f'{v:,}', 38, GRY, False, 'c')
        if i:
            c.text(x - (x1 - x0) / 6, y + 40, '× 10', 40, GRN, True, 'c')
    c.text(W / 2, y + 140, 'Our eye now sees all four. A step of the same length always means the same factor.', 34, GRY, False, 'c')
    save(c, 'A0_topic4_scale_in_tens.png')
