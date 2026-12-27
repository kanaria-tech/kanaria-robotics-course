"""Pictures and animations of the opening, of A0.1 (places, arrows, units) and of A0.2 (angles).
One of them: .venv/bin/python A0/A0_figures_arrows_and_angles.py <name>      All: without a name"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_draw import *

# FIGURE A0_opening_arm.gif
#        A0, slide "One arm goes with us through the whole lecture" | opening
#        only this one: python3 A0/A0_figures_arrows_and_angles.py opening
if do('opening'):

    def scene(q1, q2, ask, trail):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, W, H), (430, 710), 18.5, x=(0, 38), y=(0, 30), numbers=0, axlen=(39, 34))
        if len(trail) > 1:
            c.line([s(p) for p in trail], AMB, 5, 0.8)
        e, p = s.arm(q1, q2, 34)
        c.text(s((e[0] / 2, e[1] / 2))[0] + 26, s((e[0] / 2, e[1] / 2))[1] + 46, '20 cm', 40, INK, True)
        m = ((e[0] + p[0]) / 2, (e[1] + p[1]) / 2)
        c.rrect(s(m)[0] + 24, s(m)[1] - 24, 112, 50, 10, fill=LT)
        c.text(s(m)[0] + 30, s(m)[1] + 14, '15 cm', 40, SENSE, True)
        o = s((0, 0))
        c.text(o[0] - 26, o[1] + 56, 'shoulder', 38, ACT, True, 'c')
        c.text(s(e)[0] + 34, s(e)[1] + 40, 'elbow', 38, ACT, True)
        if ask:
            q = s(p)
            c.rrect(q[0] + 24, q[1] - 74, 282, 60, 10, fill=LT)
            c.text(q[0] + 32, q[1] - 30, 'pencil at (?, ?)', 42, INK, True)
        return c.arr()

    fr, trail = [], []
    path = [(0, 90, 37, 53, 55), (37, 53, 60, 20, 40), (60, 20, 100, 40, 40), (100, 40, 37, 53, 45)]
    for a, b, a2, b2, n in path:
        for u in move(0, 1, n):
            q = (a + (a2 - a) * u, b + (b2 - b) * u)
            trail.append(pencil(*q))
            fr.append(scene(*q, False, trail))
    fr.append(scene(37, 53, True, trail))
    gif(fr, 'A0_opening_arm.gif', hold=50)

# FIGURE A0_topic1_units.png
#        A0, slide "From one unit to another: small units give large numbers" | topic A0.1
#        only this one: python3 A0/A0_figures_arrows_and_angles.py units
if do('units'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    y0 = 330
    xs = (150, 463, 776, 1090)
    c.line([(xs[0], y0), (xs[-1], y0)], INK, 6)
    for x, a, b, d, col in zip(xs, ('µm', 'mm', 'm', 'km'), ('micrometre', 'millimetre', 'metre', 'kilometre'), ('a fine grain of dust', 'a line of a pencil', 'one long step', 'a walk of 12 minutes'), (THINK, SENSE, INK, ACT)):
        c.circ(x, y0, 22, fill=col)
        c.text(x, y0 + 82, a, 56, col, True, 'c')
        c.text(x, y0 + 126, b, 34, INK, False, 'c')
        c.text(x, y0 + 176, d, 32, GRY, False, 'c')
    for i in range(3):
        a, b = xs[i], xs[i + 1]
        m = (a + b) / 2
        c.c.set_dash([])
        c.c.new_sub_path()
        c.c.move_to(b - 22, y0 - 40)
        c.c.curve_to(b - 60, y0 - 150, a + 60, y0 - 150, a + 22, y0 - 40)
        c.col(GRY)
        c.c.set_line_width(5)
        c.c.stroke()
        c.arrow(a + 34, y0 - 74, a + 18, y0 - 30, GRY, 5, 22)
        c.text(m, y0 - 150, '1 = 1,000', 42, INK, True, 'c')
    c.text(W / 2, 90, 'One of the big ones is a thousand of the next smaller ones', 38, INK, True, 'c')
    c.rrect(60, 590, W - 120, 140, 14, fill=WHITE)
    words(c, W / 2, 645, [('25 cm', INK, True), ('  =  25 hundredths of a metre  =  ', GRY, False), ('0.25 m', INK, True), ('  =  ', GRY, False), ('250 mm', SENSE, True)], 40, 'c')
    c.text(W / 2, 700, 'centi = one hundredth. It stands between milli and the metre.', 34, GRY, False, 'c')
    save(c, 'A0_topic1_units.png')

# FIGURE A0_topic1_walk.gif
#        A0, slide "An arrow is a walk: so far to the right, so far up" | topic A0.1
#        only this one: python3 A0/A0_figures_arrows_and_angles.py walk
if do('walk'):

    def scene(leg, u, done):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, 830, H), (100, 690), 112, step=1, x=(0, 6), y=(0, 5), numbers=1, axes=False)
        way = [(0, 0), (4, 0), (4, 3)]
        for i in range(leg + 1):
            a, b = way[i], way[i + 1]
            e = b if i < leg else (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            c.line([s(a), s(e)], (RED, GREEN)[i], 9, 1, [4, 17])
        a, b = way[leg], way[leg + 1]
        at = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        if done:
            s.arrow((0, 0), (3.72, 2.79), THINK, 13, 44)
        s.dot((0, 0), 13, INK)
        c.text(s((0, 0))[0] + 16, s((0, 0))[1] - 22, 'here', 38, INK, True) if not done else None
        c.bot(*s(at), -math.atan2(b[1] - a[1], b[0] - a[0]), 34)
        x0 = 880
        c.text(x0, 90, 'to the right', 38, RED, True)
        c.text(x0 + 300, 98, f0(4 * (u if leg == 0 else 1)), 64, RED, True, 'r')
        c.text(x0, 180, 'up', 38, GREEN if leg else LINE, True)
        c.text(x0 + 300, 188, f0(3 * (u if leg == 1 else 0)), 64, GREEN if leg else LINE, True, 'r')
        col = THINK if done else LINE
        c.text(x0, 330, 'the arrow', 38, col, True)
        c.text(x0, 410, '(4, 3)', 76, col, True)
        c.text(x0, 640, 'One square', 34, GRY)
        c.text(x0, 684, 'is one metre.', 34, GRY)
        return c.arr()

    fr = [scene(0, u, 0) for u in move(0, 1, 40)] + [scene(0, 1, 0)] * 6
    fr += [scene(1, u, 0) for u in move(0, 1, 34)] + [scene(1, 1, 0)] * 6 + [scene(1, 1, 1)]
    gif(fr, 'A0_topic1_walk.gif', hold=60)

# FIGURE A0_topic1_length.gif
#        A0, slide "How long is an arrow? Three squares tell it" | topic A0.1
#        only this one: python3 A0/A0_figures_arrows_and_angles.py length
if do('length'):
    k = 62
    o = (330, 520)

    def boxes(c, n, org, ux, uy, col, m):
        """m small squares of a big square of n by n; ux and uy: its two directions in pixels"""
        for i in range(min(n * n, int(m))):
            a, b = i % n, i // n
            P = lambda p, q: (org[0] + ux[0] * p + uy[0] * q, org[1] + ux[1] * p + uy[1] * q)
            c.line([P(a, b), P(a + 1, b), P(a + 1, b + 1), P(a, b + 1)], WHITE, 3, 1, None, True, col)

    def scene(a, b, h):
        c = Cv(W, H)
        c.rrect(0, 0, 850, H, 16, fill=LT)
        A_, B_, C_ = o, (o[0] + 4 * k, o[1]), (o[0] + 4 * k, o[1] - 3 * k)
        boxes(c, 4, A_, (k, 0), (0, k), RED, a)
        boxes(c, 3, B_, (0, -k), (k, 0), GREEN, b)
        u = (0.8 * k, -0.6 * k)
        n = (-0.6 * k, -0.8 * k)
        boxes(c, 5, A_, u, n, THINK, h)
        c.line([A_, B_], RED, 11)
        c.line([B_, C_], GREEN, 11)
        c.arrow(*A_, *C_, INK, 11, 34)
        def q(x, y, t, col=INK):
            c.circ(x, y - 19, 46, fill=WHITE)
            c.text(x, y, t, 56, col, True, 'c')

        if a >= 16:
            q(o[0] + 2 * k, o[1] + 2 * k + 20, '16', RED)
        if b >= 9:
            q(o[0] + 5.5 * k, o[1] - 1.5 * k + 20, '9', GREEN)
        if h >= 25:
            q(o[0] + 2.5 * (u[0] + n[0]), o[1] + 2.5 * (u[1] + n[1]) + 20, '25', THINK)
        x0 = 895
        g_ = lambda on, col: col if on else LINE
        c.text(x0, 110, '4 × 4 = 16', 48, g_(a > 0, RED), True)
        c.text(x0, 190, '3 × 3 = 9', 48, g_(b > 0, GREEN), True)
        c.line([(x0, 226), (x0 + 270, 226)], g_(h > 0, GRY), 4)
        c.text(x0, 290, 'together 25', 48, g_(h > 0, THINK), True)
        c.text(x0, 440, '25 = 5 × 5', 48, g_(h >= 25, INK), True)
        c.text(x0, 530, 'The arrow is', 40, g_(h >= 25, INK), True)
        c.text(x0, 582, '5 long.', 40, g_(h >= 25, INK), True)
        return c.arr()

    fr = [scene(i * 16 / 24, 0, 0) for i in range(1, 25)] + [scene(16, 0, 0)] * 10
    fr += [scene(16, i * 9 / 18, 0) for i in range(1, 19)] + [scene(16, 9, 0)] * 14
    fr += [scene(16, 9, i * 25 / 36) for i in range(1, 37)]
    gif(fr, 'A0_topic1_length.gif', hold=60)

# FIGURE A0_topic1_two_walks.png
#        A0, slide "Two walks, one after the other, make one walk" | topic A0.1
#        only this one: python3 A0/A0_figures_arrows_and_angles.py twowalks
if do('twowalks'):
    c = Cv(W, H)
    s = Sheet(c, (0, 0, 760, H), (110, 700), 22.5, x=(0, 25), y=(0, 28), axlen=(26, 29))
    s.arm(37, 53, 40, 0.18)
    s.arrow((0, 0), (16, 12), INK, 12, 38)
    s.arrow((16, 12), (16, 27), SENSE, 12, 38)
    s.arrow((0, 0), (15.6, 26.4), AMB, 8, 32)
    s.dot((0, 0), 12, INK)
    c.text(s((8, 6))[0] + 24, s((8, 6))[1] + 40, '(16, 12)', 42, INK, True)
    c.text(s((16, 20))[0] + 24, s((16, 20))[1], '(0, 15)', 42, SENSE, True)
    x0 = 810
    c.text(x0, 90, 'First walk', 38, INK, True)
    c.text(x0 + 400, 90, '(16, 12)', 44, INK, True, 'r')
    c.text(x0, 165, 'then', 38, SENSE, True)
    c.text(x0 + 400, 165, '(0, 15)', 44, SENSE, True, 'r')
    c.line([(x0, 205), (x0 + 400, 205)], GRY, 4)
    c.text(x0, 270, 'x:  16 + 0 = 16', 42, RED, True)
    c.text(x0, 330, 'y:  12 + 15 = 27', 42, GREEN, True)
    c.text(x0, 440, 'Both together', 38, INK, True)
    c.text(x0 + 400, 440, '(16, 27)', 44, INK, True, 'r')
    for i, t in enumerate(('The amber arrow goes', 'straight from the start', 'to the end.')):
        c.text(x0, 560 + i * 44, t, 36, GRY)
    save(c, 'A0_topic1_two_walks.png')

# FIGURE A0_topic1_from_here_to_there.gif
#        A0, slide "Where I want to be, minus where I am" | topic A0.1
#        only this one: python3 A0/A0_figures_arrows_and_angles.py there
if do('there'):

    def scene(u, st):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, 760, H), (120, 700), 24, x=(0, 25), y=(0, 25), axlen=(25, 27))
        s.arm(0, 90, 40, 0.18)
        s.ring((10, 20), 26)
        s.dot((20, 15), 17)
        c.text(s((10, 20))[0] - 6, s((10, 20))[1] - 42, 'there (10, 20)', 40, GREEN, True, 'c')
        c.text(s((20, 15))[0] - 4, s((20, 15))[1] + 56, 'here (20, 15)', 40, INK, True, 'c')
        if u > 0:
            s.arrow((20, 15), (20 - 10 * u, 15 + 5 * u), ACT, 12, 38)
        x0 = 810
        words(c, x0, 90, [('there', GREEN, True), (' minus ', GRY, False), ('here', INK, True)], 44)
        g_ = lambda on, col: col if on else LINE
        c.text(x0, 190, 'x:  10 − 20 = −10', 42, g_(st > 0, RED), True)
        c.text(x0, 250, 'y:  20 − 15 = 5', 42, g_(st > 1, GREEN), True)
        c.text(x0, 370, 'The error', 40, g_(st > 2, ACT), True)
        c.text(x0 + 400, 372, '(−10, 5)', 48, g_(st > 2, ACT), True, 'r')
        for i, t in enumerate(('10 to the left', 'and 5 up,', '11.2 cm long')):
            c.text(x0, 470 + i * 50, t, 38, g_(st > 2, INK))
        return c.arr()

    fr = [scene(0, 0)] * 16 + [scene(0, 1)] * 18 + [scene(0, 2)] * 18 + [scene(u, 3) for u in move(0.02, 1, 30)]
    gif(fr, 'A0_topic1_from_here_to_there.gif', hold=60)

# FIGURE A0_topic2_angles.gif
#        A0, slide "An angle says how far something has turned" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py angles
if do('angles'):

    def scene(a):
        c = Cv(W, H)
        c.rrect(0, 0, W, H, 16, fill=LT)
        o, R = (620, 400), 270
        for q in range(0, 360, 10):
            r0 = R + (0 if q % 30 else -14)
            p = lambda r: (o[0] + r * math.cos(rad(q)), o[1] - r * math.sin(rad(q)))
            c.line([p(r0), p(R + 16)], GRY if q % 90 else INK, 3 if q % 90 else 6)
        for q, t, al in ((0, '0°', 'l'), (90, '90°', 'c'), (180, '180°', 'r')):
            c.text(o[0] + (R + 34) * math.cos(rad(q)), o[1] - (R + (30 if q == 90 else 34)) * math.sin(rad(q)) + (0 if q == 90 else 14), t, 44, INK, True, al)
        c.text(o[0], o[1] + R + 66, '−90°   (or 270°)', 44, INK, True, 'c')
        c.line([o, (o[0] + R - 20, o[1])], RED, 6)
        e = (o[0] + (R - 24) * math.cos(rad(a)), o[1] - (R - 24) * math.sin(rad(a)))
        col = THINK if a >= 0 else ACT
        turn(c, o, 120, 0, a, col, 8, 28)
        c.arrow(*o, *e, INK, 13, 40)
        c.circ(*o, 17, fill=ACT)
        c.circ(*o, 6, fill=WHITE)
        c.text(960, 90, ('+' if a > 0.5 else '') + f0(a) + '°', 80, col, True)
        c.text(960, 150, 'to the left' if a > 0.5 else 'to the right' if a < -0.5 else '', 40, col, True)
        return c.arr()

    fr = [scene(a) for a in move(37, 90, 24)] + [scene(90)] * 12 + [scene(a) for a in move(90, 180, 28)] + [scene(180)] * 12
    fr += [scene(a) for a in move(180, -90, 52)] + [scene(-90)] * 14 + [scene(a) for a in move(-90, 37, 32)]
    gif(fr, 'A0_topic2_angles.gif', hold=30)

# FIGURE A0_topic2_shadows.png
#        A0, slide "Cosine and sine: how much goes right, how much goes up" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py shadows
if do('shadows'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    o, k = (230, 640), 640
    P = lambda x, y: (o[0] + k * x, o[1] - k * y)
    for i in range(11):
        c.line([P(i / 10, 0), P(i / 10, 0.8)], LINE, 1.5)
    for i in range(9):
        c.line([P(0, i / 10), P(1, i / 10)], LINE, 1.5)
    c.line([P(0, 0), P(1.12, 0)], GRY, 4)
    c.line([P(0, 0), P(0, 0.9)], GRY, 4)
    a = 37
    x, y = math.cos(rad(a)), math.sin(rad(a))
    c.line([P(0, 0), P(x, 0)], RED, 22)
    c.line([P(x, 0), P(x, y)], GREEN, 22)
    arc(c, o, 130, 0, a, THINK, 9)
    c.text(o[0] + 148, o[1] - 42, '37°', 50, THINK, True)
    c.arrow(*o, *P(x, y), INK, 15, 46)
    m = P(x / 2, y / 2)
    c.text(m[0] - 20, m[1] - 26, 'length 1', 46, INK, True, 'r')
    c.text(P(x / 2, 0)[0], o[1] + 66, 'cosine: 0.8 to the right', 48, RED, True, 'c')
    c.text(P(x, 0)[0] + 34, P(0, y / 2)[1] - 4, 'sine:', 48, GREEN, True)
    c.text(P(x, 0)[0] + 34, P(0, y / 2)[1] + 50, '0.6 up', 48, GREEN, True)
    save(c, 'A0_topic2_shadows.png')

# FIGURE A0_topic2_once_around.gif
#        A0, slide "Once around: the two numbers go up and down" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py around
if do('around'):

    def scene(a, col_a=None):
        c = Cv(W, H)
        c.rrect(0, 0, 480, H, 16, fill=LT)
        o, R = (240, 330), 180
        c.circ(*o, R, stroke=LINE, w=5)
        c.line([(o[0] - R - 30, o[1]), (o[0] + R + 30, o[1])], GRY, 2)
        c.line([(o[0], o[1] - R - 30), (o[0], o[1] + R + 30)], GRY, 2)
        x, y = math.cos(rad(a)), math.sin(rad(a))
        c.line([o, (o[0] + R * x, o[1])], RED, 13)
        c.line([(o[0] + R * x, o[1]), (o[0] + R * x, o[1] - R * y)], GREEN, 13)
        c.arrow(*o, o[0] + R * x, o[1] - R * y, INK, 9, 28)
        c.text(240, 600, f0(a) + '°', 56, THINK, True, 'c')
        words(c, 240, 665, [('cos ', RED, True), (f1(x), RED, True), ('     sin ', GREEN, True), (f1(y), GREEN, True)], 44, 'c')
        c.text(240, 725, 'plus: right and up', 34, GRY, False, 'c')
        x0, x1, y0, k = 590, 1170, 330, 220
        X_ = lambda q: x0 + (x1 - x0) * q / 360
        c.line([(x0, y0), (x1, y0)], GRY, 3)
        for v, t in ((1, '1'), (0, '0'), (-1, '−1')):
            c.line([(x0, y0 - k * v), (x1, y0 - k * v)], LINE, 2)
            c.text(x0 - 16, y0 - k * v + 12, t, 38, GRY, False, 'r')
        for q in (0, 90, 180, 270, 360):
            c.line([(X_(q), y0 - k), (X_(q), y0 + k)], LINE, 2)
            c.text(X_(q), y0 + k + 52, f'{q}°', 36, GRY, False, 'c')
        for fn, col in ((math.cos, RED), (math.sin, GREEN)):
            c.line([(X_(q), y0 - k * fn(rad(q))) for q in range(0, 361, 4)], col, 4, 0.25)
            if a > 1:
                n = max(2, int(a / 3))
                c.line([(X_(a * i / n), y0 - k * fn(rad(a * i / n))) for i in range(n + 1)], col, 9)
            c.circ(X_(a), y0 - k * fn(rad(a)), 13, fill=col)
        c.text(X_(60), y0 + k + 120, 'cosine', 42, RED, True, 'c')
        c.text(X_(180), y0 + k + 120, 'sine', 42, GREEN, True, 'c')
        c.text(X_(310), y0 + k + 120, 'angle', 38, GRY, False, 'c')
        return c.arr()

    fr = []
    for a, b in ((0, 90), (90, 180), (180, 270), (270, 360)):
        fr += [scene(q) for q in move(a, b, 34)] + [scene(b)] * 10
    gif(fr, 'A0_topic2_once_around.gif', hold=30)

# FIGURE A0_topic2_two_links.gif
#        A0, slide "Two links are two walks" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py links
if do('links'):

    def scene(q1, q2, st):
        c = Cv(W, H)
        s = Sheet(c, (0, 0, 740, H), (110, 700), 22.5, x=(0, 25), y=(0, 28), axlen=(26, 29))
        e, p = s.arm(q1, q2, 32)
        s.angles(q1, q2, 100, show=(q1 > 4, q2 > 4))
        x0 = 785
        if st >= 1:
            s.dash((0, 0), (e[0], 0), RED, 8, (4, 16))
            s.dash((e[0], 0), e, GREEN, 8, (4, 16))
        g_ = lambda on, col: col if on else LINE
        c.text(x0, 80, 'First link: 20 cm at 37°', 38, g_(st >= 1, INK), True)
        c.text(x0, 136, 'x:  20 × 0.8 = 16', 40, g_(st >= 1, RED), True)
        c.text(x0, 188, 'y:  20 × 0.6 = 12', 40, g_(st >= 1, GREEN), True)
        c.text(x0, 300, 'Second link: 15 cm', 38, g_(st >= 2, SENSE), True)
        words(c, x0, 350, [('at ', g_(st >= 2, SENSE), True), ('37°', g_(st >= 2, THINK), True), (' + ', g_(st >= 2, GRY), True), ('53°', g_(st >= 2, ACT), True), (' = 90°', g_(st >= 2, SENSE), True)], 40)
        c.text(x0, 406, 'x:  15 × 0 = 0', 40, g_(st >= 2, RED), True)
        c.text(x0, 458, 'y:  15 × 1 = 15', 40, g_(st >= 2, GREEN), True)
        c.line([(x0, 500), (x0 + 420, 500)], g_(st >= 3, GRY), 4)
        c.text(x0, 570, 'Pencil at', 40, g_(st >= 3, INK), True)
        c.text(x0 + 420, 574, '(16, 27)', 54, g_(st >= 3, INK), True, 'r')
        return c.arr()

    fr = [scene(q, 0, 0) for q in move(0, 37, 34)] + [scene(37, 0, 1)] * 34
    fr += [scene(37, q, 1) for q in move(0, 53, 34)] + [scene(37, 53, 2)] * 40 + [scene(37, 53, 3)]
    gif(fr, 'A0_topic2_two_links.gif', hold=70)

# FIGURE A0_topic2_usual_mistake.png
#        A0, slide "The usual mistake: the second link does not start from zero" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py mistake
if do('mistake'):
    c = Cv(W, H)
    for i, (t, col) in enumerate((('right: 37° + 53°', GRN), ('wrong: only 53°', RED))):
        x = i * 630
        s = Sheet(c, (x, 0, 610, H), (x + 80, 700), 18.5, x=(0, 25), y=(0, 30), numbers=10, axlen=(25.5, 32))
        if i:
            s.arm(37, 16, 30)
            e = elbow(37)
            c.line([s(e), s((e[0] + 9, e[1]))], RED, 4, 1, [5, 11])
            arc(c, s(e), 92, 0, 53, ACT, 7)
            c.text(s(e)[0] + 104, s(e)[1] - 40, '53°', 42, ACT, True)
            c.text(s((25, 24))[0] - 20, s((25, 24))[1] - 34, '(25, 24)', 46, RED, True, 'c')
        else:
            s.arm(37, 53, 30)
            s.angles(37, 53, 92, fs=42)
            c.text(s((16, 27))[0] + 30, s((16, 27))[1] + 6, '(16, 27)', 46, GRN, True)
        c.text(x + 305, 56, t, 44, col, True, 'c')
    save(c, 'A0_topic2_usual_mistake.png')

# FIGURE A0_topic2_back_to_the_angle.png
#        A0, slide "From the arrow back to the angle" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py back
if do('back'):
    c = Cv(W, H)
    s = Sheet(c, (0, 0, W, H), (620, 540), 24, x=(0, 20), y=(0, 18), numbers=0, axlen=(23, 20))
    for x, col, a in ((16, INK, 36.9), (-16, SENSE, 143.1)):
        s.dash((x, 0), (x, 12), GREEN, 8, (4, 16))
        s.dash((0, 0), (x, 0), RED, 8, (4, 16))
        s.arrow((0, 0), (x, 12), col, 12, 40)
        c.text(s((x, 12))[0], s((x, 12))[1] - 24, f'({f0(x)}, 12)', 46, col, True, 'c')
    arc(c, s.o, 150, 0, 36.9, THINK, 8)
    c.text(s.o[0] + 68, s.o[1] - 12, '37°', 42, THINK, True)
    arc(c, s.o, 200, 0, 143.1, ACT, 8)
    c.text(s.o[0] - 70, s.o[1] - 214, '143°', 44, ACT, True, 'c')
    c.text(W / 2, 640, 'up divided by right:   12 / 16 = 0.75       12 / (−16) = −0.75', 42, INK, True, 'c')
    c.text(W / 2, 705, 'Both signs are needed. Up alone, or the quotient alone, is not enough.', 36, GRY, False, 'c')
    save(c, 'A0_topic2_back_to_the_angle.png')

# FIGURE A0_topic2_radian.gif
#        A0, slide "A radian is the angle of one radius along the rim" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py radian
if do('radian'):

    def scene(t):
        """t: angle that the wheel has turned, in radians"""
        c = Cv(W, H)
        c.rrect(0, 0, W, H, 16, fill=LT)
        R, y0, x0 = 165, 520, 190
        o = (x0 + R * t, y0 - R)
        c.line([(20, y0), (W - 20, y0)], GRY, 5)
        cols = (THINK, SENSE, ACT, AMB, THINK, SENSE, ACT)
        for i in range(5):
            a, b = x0 + R * i, x0 + R * min(i + 1, t)
            if b > a:
                c.line([(a, y0 + 14), (b, y0 + 14)], cols[i], 14)
            c.line([(x0 + R * i, y0 + 4), (x0 + R * i, y0 + 36)], INK, 4)
            c.text(x0 + R * i, y0 + 78, str(i), 42, INK, True, 'c')
        c.circ(*o, R, fill=WHITE, stroke=LINE, w=4)
        k = c.c
        for i in range(6):  # the rim: pieces as long as the radius; the piece that has touched the floor is on the floor now
            a0, a1 = math.pi / 2 - i + t, math.pi / 2 - i - 1 + t
            if i == 5:
                a1 = math.pi / 2 - 6 + t
            k.new_sub_path()
            k.arc_negative(o[0], o[1], R - 9, a0, a1)
            c.col(cols[i], 0.25 if t >= i + 1 else 1)
            k.set_line_width(18)
            k.stroke()
        a = math.pi / 2 + t
        c.line([o, (o[0] + (R - 18) * math.cos(a), o[1] + (R - 18) * math.sin(a))], INK, 7)
        a1 = a - 1
        c.line([o, (o[0] + (R - 18) * math.cos(a1), o[1] + (R - 18) * math.sin(a1))], INK, 7)
        c.text(o[0] + 72 * math.cos(a - 0.5), o[1] + 72 * math.sin(a - 0.5) + 12, '1', 40, THINK, True, 'c')
        c.circ(*o, 11, fill=INK)
        words(c, W / 2, 80, [('turned by  ', GRY, False), (f1(t) + ' rad', THINK, True), ('   =   ', GRY, False), (f0(math.degrees(t)) + '°', INK, True)], 50, 'c')
        words(c, W / 2, 668, [('way on the floor  =  ', GRY, False), ('radius', INK, True), ('  ×  ', GRY, False), ('angle in radians', THINK, True)], 44, 'c')
        c.text(W / 2, 730, 'numbers on the floor: how many radii', 34, GRY, False, 'c')
        return c.arr()

    fr = [scene(t) for t in move(0, 1, 34)] + [scene(1)] * 26 + [scene(t) for t in move(1, 4, 64)]
    gif(fr, 'A0_topic2_radian.gif', hold=40)

# FIGURE A0_topic2_one_degree.png
#        A0, slide "One degree wrong: how far off?" | topic A0.2
#        only this one: python3 A0/A0_figures_arrows_and_angles.py degree
if do('degree'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    o, k = (90, 330), 1010
    a = 9  # drawn nine times as large, so that the eye can see it
    c.line([o, (o[0] + k + 60, o[1])], INK, 5, 1, [4, 14])
    e = (o[0] + (k + 60) * math.cos(rad(a)), o[1] - (k + 60) * math.sin(rad(a)))
    c.line([o, e], ACT, 6)
    for d, t, u in ((0.314, '31.4 cm', '5.5 mm'), (0.6, '60 cm', '10.5 mm'), (1, '1 m', '17.5 mm')):
        x = o[0] + k * d
        y = o[1] - k * d * math.tan(rad(a))
        c.line([(x, o[1]), (x, y)], THINK, 11)
        c.text(x, o[1] + 52, t, 44, INK, True, 'c')
        c.text(x - 6, y - 26, u, 44, THINK, True, 'c')
    c.circ(*o, 20, fill=ACT)
    c.circ(*o, 7, fill=WHITE)
    c.text(o[0] + 20, 90, '1° (drawn nine times as large)', 40, ACT, True)
    c.text(W / 2, 480, 'distance from the joint', 38, GRY, False, 'c')
    c.rrect(60, 540, W - 120, 180, 14, fill=WHITE)
    words(c, W / 2, 606, [('beside', THINK, True), ('  =  ', GRY, False), ('distance', INK, True), ('  ×  ', GRY, False), ('angle in radians', ACT, True)], 46, 'c')
    c.text(W / 2, 676, '1,000 mm × 0.0175 = 17.5 mm', 46, INK, True, 'c')
    save(c, 'A0_topic2_one_degree.png')
