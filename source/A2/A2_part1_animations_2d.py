import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from scene3d import *

which = sys.argv[1:]
do = lambda n: not which or n in which
pi = math.pi
s_ = math.sin
c_ = math.cos
L1, L2 = 0.40, 0.30


def fk(a, b):
    e = (L1 * c_(a), L1 * s_(a))
    return e, (e[0] + L2 * c_(a + b), e[1] + L2 * s_(a + b))


def ik(x, y, el=1):
    c = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    c = max(-1, min(1, c))
    b = el * math.acos(c)
    return math.atan2(y, x) - math.atan2(L2 * s_(b), L1 + L2 * c_(b)), b


def arm(c, X, a, b, w=26, al=1.0, c1=INK, c2=SENSE, joint=True):
    e, h = fk(a, b)
    c.line([X((0, 0)), X(e)], c1, w, al)
    c.line([X(e), X(h)], c2, w * 0.8, al)
    if joint:
        c.circ(*X((0, 0)), w * 0.62, fill=ACT, a=al)
        c.circ(*X(e), w * 0.55, fill=ACT, a=al)
        c.circ(*X((0, 0)), w * 0.22, fill=WHITE, a=al)
        c.circ(*X(e), w * 0.2, fill=WHITE, a=al)
    c.circ(*X(h), w * 0.42, fill=AMB, a=al)
    return e, h


def arc(c, o, r, a0, a1, col, w=4):
    k = c.c
    k.set_dash([])
    k.new_sub_path()
    (k.arc_negative if a1 > a0 else k.arc)(o[0], o[1], r, -a0, -a1)
    c.col(col)
    k.set_line_width(w)
    k.stroke()


f2 = lambda v: f'{v:.2f}'.replace('-0.00', '0.00').replace('-', '−')


def grid(c, X, x0, x1, y0, y1, w=1.5):
    for q in range(math.ceil(x0), math.floor(x1) + 1):
        c.line([X((q, y0)), X((q, y1))], LINE, w)
    for q in range(math.ceil(y0), math.floor(y1) + 1):
        c.line([X((x0, q)), X((x1, q))], LINE, w)


# ---- vector : an arrow is a walk

# FIGURE A2_part1_topic1_vector.gif
#        A2, part 1, slide 10 "An arrow is a walk" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_animations_2d.py vector
if do('vector'):
    W, H = 1240, 620
    fr = []
    X = lambda p: (78 + p[0] * 118, 556 - p[1] * 118)
    A_, B_ = (3, 1), (1, 3)
    PA, PB_ = (3, 1), (4, 4)

    def scene(leg, u, stage):
        """leg 0..3: right, up, right, up; u: progress of this leg; stage: how many arrows are finished"""
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        grid(c, X, 0, 5, 0, 4.5)
        for i in range(6):
            c.text(X((i, 0))[0], 596, str(i), 30, GRY, False, 'c')
        for i in range(1, 5):
            c.text(56, X((0, i))[1] + 10, str(i), 30, GRY, False, 'r')
        way = [(0, 0), (3, 0), (3, 1), (4, 1), (4, 4)]
        for i in range(4):
            if i > leg:
                break
            a, b = way[i], way[i + 1]
            e = b if i < leg else (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            c.line([X(a), X(e)], GREEN if i % 2 else RED, 7, 0.9, [4, 14])
        a, b = way[leg], way[leg + 1]
        at = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        if stage >= 2:
            c.bot(*X(at), -math.pi / 2, 25)
        if stage >= 1:
            c.arrow(*X((0, 0)), *X(PA), THINK, 10, 32)
            c.text(X((1.55, 0.52))[0], X((1.55, 0.52))[1] - 18, 'a', 42, THINK, True, 'r')
        if stage >= 2:
            c.arrow(*X(PA), *X(PB_), ACT, 10, 32)
            c.text(X((3.5, 2.5))[0] + 22, X((3.5, 2.5))[1] + 18, 'b', 42, ACT, True)
        if stage >= 3:
            c.arrow(*X((0, 0)), *X(PB_), INK, 10, 32)
            c.text(X((2, 2))[0] - 16, X((2, 2))[1] - 14, 'a + b', 42, INK, True, 'r')
        if stage < 2:
            c.bot(*X(at), -math.atan2(b[1] - a[1], b[0] - a[0]), 25)
        x0 = 745
        g_ = lambda on, col: col if on else LINE
        c.text(x0, 62, 'Walk a', 36, g_(True, THINK), True)
        c.text(x0, 106, '3 right, 1 up', 32, g_(True, GRY))
        c.text(x0 + 300, 92, '(3, 1)', 46, g_(stage >= 1, THINK), True)
        c.text(x0, 212, 'then walk b', 36, g_(leg >= 2, ACT), True)
        c.text(x0, 256, '1 right, 3 up', 32, g_(leg >= 2, GRY))
        c.text(x0 + 300, 242, '(1, 3)', 46, g_(stage >= 2, ACT), True)
        c.line([(x0, 312), (x0 + 450, 312)], g_(stage >= 3, GRY), 3)
        c.text(x0, 376, 'Both together', 36, g_(stage >= 3, INK), True)
        c.text(x0, 424, 'right: 3 + 1 = 4', 34, g_(stage >= 3, RED), True)
        c.text(x0, 470, 'up: 1 + 3 = 4', 34, g_(stage >= 3, GREEN), True)
        c.text(x0 + 300, 446, '(4, 4)', 46, g_(stage >= 3, INK), True)
        c.text(x0, 560, 'One square is one metre.', 30, GRY)
        return c.arr()

    for leg, st in ((0, 0), (1, 0), (2, 1), (3, 1)):
        n = 14 if leg in (2,) else 22
        fr += [scene(leg, ease(i / (n - 1)), st) for i in range(n)]
        if leg == 1:
            fr += [scene(1, 1, 1)] * 16
        if leg == 3:
            fr += [scene(3, 1, 2)] * 16
    fr += [scene(3, 1, 3)] * 20
    write_gif(fr, GIF + 'A2_part1_topic1_vector.gif', 20, 96, dither='none', hold_last=40)
# ---- sine and cosine : the two shadows of one arrow

# FIGURE A2_part1_topic1_sincos.gif
#        A2, part 1, slide 11 "Cosine and sine are the two shadows of an arrow" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_animations_2d.py sincos
if do('sincos'):
    W, H = 1240, 620
    fr = []
    X = lambda p: (140 + p[0] * 430, 520 - p[1] * 430)
    ths = [30] * 30 + [30 + 60 * ease(i / 40) for i in range(41)] + [90] * 18 + [90 - 90 * ease(i / 56) for i in range(57)] + [0] * 18 + [30 * ease(i / 24) for i in range(25)]
    for d in ths:
        th = math.radians(d)
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        c.line([X((math.cos(v * pi / 80), math.sin(v * pi / 80))) for v in range(41)], GRY, 3, 0.6, [4, 12])
        c.line([X((0, 0)), X((1.2, 0))], GRY, 4)
        c.line([X((0, 0)), X((0, 1.12))], GRY, 4)
        p = (c_(th), s_(th))
        for q in np.linspace(0.08, 1, 7):
            a = (p[0] * q, p[1] * q)
            c.line([X(a), X((a[0], 0))], RED, 2, 0.35, [3, 9])
            c.line([X(a), X((0, a[1]))], GREEN, 2, 0.35, [3, 9])
        c.line([X((0, 0)), X((p[0], 0))], RED, 18)
        c.line([X((0, 0)), X((0, p[1]))], GREEN, 18)
        c.arrow(*X((0, 0)), *X(p), INK, 11, 34)
        if d > 4:
            arc(c, X((0, 0)), 120, 0, th, THINK, 6)
            c.text(X((0.36 * c_(th / 2), 0))[0] + 4, X((0, 0.36 * s_(th / 2)))[1] + 12, 'θ', 40, THINK, True)
        c.text(X((p[0] / 2, 0))[0], 578, 'shadow on the floor', 31, RED, True, 'c' if d < 60 else 'l')
        c.c.save()
        c.c.translate(X((0, 0))[0] - 40, X((0, 0.42))[1])
        c.c.rotate(-pi / 2)
        c.text(0, 0, 'shadow on the wall', 31, GREEN, True, 'c')
        c.c.restore()
        x0 = 745
        c.text(x0, 62, f'angle θ = {d:.0f}°', 44, THINK, True)
        c.text(x0, 118, 'The arrow has length 1.', 32, GRY)
        c.text(x0, 218, 'Cosine', 36, RED, True)
        c.text(x0, 258, 'how far it reaches to the right', 31, GRY)
        c.text(x0, 316, f'cos θ = {f2(p[0])}', 50, RED, True)
        c.text(x0, 412, 'Sine', 36, GREEN, True)
        c.text(x0, 452, 'how far it reaches up', 31, GRY)
        c.text(x0, 510, f'sin θ = {f2(p[1])}', 50, GREEN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic1_sincos.gif', 20, 96, dither='none')


def toycar(c, X, k, th):
    """toy car seen from above; frame origin on the rear axle, sticker at (2, 1)"""
    T = lambda u, v: X((u * c_(th) - v * s_(th), u * s_(th) + v * c_(th)))
    box = lambda u0, u1, v0, v1: [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    for u in (0.0, 1.62):
        for v in (-1.0, 1.0):
            c.line(box(u - 0.24, u + 0.24, v - 0.11, v + 0.11), INK, 8, close=True, fill=INK)
    c.line(box(-0.42, 2.16, -0.94, 0.94), (0.70, 0.75, 0.80), 26, close=True, fill=(0.87, 0.90, 0.92))
    c.line(box(1.12, 1.46, -0.70, 0.70), (0.56, 0.63, 0.69), 10, close=True, fill=(0.56, 0.63, 0.69))
    for v in (-0.62, 0.62):
        c.circ(*T(2.18, v), 0.09 * k, fill=(1, 0.86, 0.45))


# ---- turning_car : a sticker glued to the turning car

# FIGURE A2_part1_topic1_turning_car.gif
#        A2, part 1, slide 12 "Turn the car, and the numbers change"; A2, part 1, slide 13 "A rotation matrix is two arrows side by side" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_animations_2d.py car
# FIGURE A2_part1_topic1_columns.png
#        A2, part 1, slide 14 "A matrix times a vector is the same walk" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_animations_2d.py car
if do('car'):
    W, H = 1240, 640
    fr = []
    P = (2.0, 1.0)
    K = 158
    X = lambda p: (250 + p[0] * K, 452 - p[1] * K)
    ths = [30] * 30 + [30 + 60 * ease(i / 36) for i in range(37)] + [90] * 20 + [90 - 90 * ease(i / 44) for i in range(45)] + [0] * 16 + [30 * ease(i / 26) for i in range(27)]

    def floor(c, d, walk):
        th = math.radians(d)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        grid(c, X, -1.5, 2.75, -1.12, 2.78)
        toycar(c, X, K, th)
        c.arrow(*X((-0.1, 0)), *X((2.66, 0)), GRY, 5, 20)
        c.arrow(*X((0, -0.1)), *X((0, 2.72)), GRY, 5, 20)
        ex, ey = np.array((c_(th), s_(th))), np.array((-s_(th), c_(th)))
        pa = P[0] * ex + P[1] * ey
        if walk:
            c.arrow(*X((0, 0)), *X(ex), RED, 11, 30)
            c.arrow(*X(ex), *X(2 * ex), RED, 11, 30)
            c.arrow(*X(2 * ex), *X(pa), GREEN, 11, 30)
        else:
            c.line([X((0, 0)), X(2 * ex)], RED, 5, 0.8, [6, 12])
            c.line([X(2 * ex), X(pa)], GREEN, 5, 0.9, [6, 12])
            c.arrow(*X((0, 0)), *X(ex), RED, 11, 30)
            c.arrow(*X((0, 0)), *X(ey), GREEN, 11, 30)
        c.circ(*X(pa), 17, fill=AMB, stroke=INK, w=3)
        return ex, ey, pa, th

    for d in ths:
        c = Cv(W, H)
        ex, ey, pa, th = floor(c, d, False)
        if th > 0.05:
            arc(c, X((0, 0)), 78, 0, th, THINK, 6)
        x0 = 745
        c.text(x0, 60, f'angle θ = {d:.0f}°', 44, THINK, True)
        c.text(x0, 136, 'Sticker, seen from the car B', 32, GRY)
        c.text(x0, 188, 'x = 2.00', 44, RED, True)
        c.text(x0 + 220, 188, 'y = 1.00', 44, GREEN, True)
        c.text(x0, 268, 'Sticker, seen from the floor A', 32, GRY)
        c.text(x0, 320, 'x = ' + f2(pa[0]), 44, INK, True)
        c.text(x0 + 220, 320, 'y = ' + f2(pa[1]), 44, INK, True)
        c.text(x0, 408, 'The two arrows, seen from the floor', 32, GRY)
        c.text(x0 + 170, 446, 'red', 30, RED, True, 'r')
        c.text(x0 + 350, 446, 'green', 30, GREEN, True, 'r')
        for q, v, col in ((170, ex, RED), (350, ey, GREEN)):
            c.text(x0 + q, 504, f2(v[0]), 48, col, True, 'r')
            c.text(x0 + q, 568, f2(v[1]), 48, col, True, 'r')
        for xb, dx in ((x0 + 22, 16), (x0 + 374, -16)):
            c.line([(xb + dx, 458), (xb, 458), (xb, 588), (xb + dx, 588)], INK, 4)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic1_turning_car.gif', 20, 96, dither='none')
    # the walk along the columns, with numbers
    k_, K, W = K, 236, 1040
    H = 1000
    X = lambda p: (150 + p[0] * K, 860 - p[1] * K)
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
    grid(c, X, -0.45, 3.55, -0.45, 3.45, 2)
    th = math.radians(30)
    ex, ey = np.array((c_(th), s_(th))), np.array((-s_(th), c_(th)))
    pa = 2 * ex + ey
    c.arrow(*X((-0.2, 0)), *X((3.5, 0)), GRY, 6, 24)
    c.arrow(*X((0, -0.2)), *X((0, 3.4)), GRY, 6, 24)
    for i in (1, 2, 3):
        c.text(X((i, 0))[0], X((0, 0))[1] + 50, str(i), 42, GRY, False, 'c')
        c.text(X((0, 0))[0] - 24, X((0, i))[1] + 14, str(i), 42, GRY, False, 'r')
    for a, b in ((0, 1), (1, 2)):
        c.arrow(*X(a * ex), *X(b * ex), RED, 15, 44)
    c.arrow(*X(2 * ex), *X(pa), GREEN, 15, 44)
    c.line([X(pa), X((pa[0], 0))], INK, 3, 0.7, [5, 12])
    c.line([X(pa), X((0, pa[1]))], INK, 3, 0.7, [5, 12])
    c.circ(*X(pa), 22, fill=AMB, stroke=INK, w=4)
    c.text(X(1.5 * ex)[0] + 40, X(1.5 * ex)[1] + 56, '2 × red', 50, RED, True)
    c.text(X(2 * ex + 0.5 * ey)[0] + 28, X(2 * ex + 0.5 * ey)[1] + 8, '1 × green', 50, GREEN, True)
    c.text(X(pa)[0] + 8, X(pa)[1] - 42, 'sticker (1.23, 1.87)', 50, INK, True, 'c')
    cv2.imwrite(AS + 'A2_part1_topic1_columns.png', c.arr()[..., ::-1])
# ---- fk

# FIGURE A2_part1_topic2_two_links.gif
#        A2, part 1, slide 23 "Put the links tip to tail" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py fk
if do('fk'):
    W, H = 1240, 640
    N = 180
    fr = []
    tr = []
    for k in range(N):
        u = 2 * pi * k / N
        a = math.radians(48 + 34 * s_(u))
        b = math.radians(52 + 44 * s_(2 * u + 0.7))
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (170 + p[0] * 790, 590 - p[1] * 790)
        c.line([X((-0.1, 0)), X((0.76, 0))], LINE, 3)
        c.line([X((0, -0.03)), X((0, 0.72))], LINE, 3)
        e, h = fk(a, b)
        tr.append(X(h))
        if len(tr) > 1:
            c.line(tr, AMB, 5, 0.55)
        c.line([X(e), X((e[0] + 0.17 * c_(a), e[1] + 0.17 * s_(a)))], GRY, 3, 1, [4, 10])
        arc(c, X((0, 0)), 105, 0, a, THINK, 6)
        arc(c, X(e), 82, a, a + b, ACT, 6)
        c.line([X(h), X((h[0], 0))], GRY, 3, 1, [4, 10])
        c.line([X(h), X((0, h[1]))], GRY, 3, 1, [4, 10])
        arm(c, X, a, b, 34)
        x0 = 835
        c.text(x0, 56, 'Angles in', 30, GRY)
        c.text(x0, 108, f'q₁ = {math.degrees(a):.0f}°', 46, THINK, True)
        c.text(x0 + 200, 108, f'q₂ = {math.degrees(b):.0f}°', 46, ACT, True)
        c.text(x0, 186, 'First link, 0.40 m, ends at', 30, GRY)
        c.text(x0, 232, f'({e[0]:.3f}, {e[1]:.3f})', 42, INK, True)
        c.text(x0, 306, 'Second link, 0.30 m, adds', 30, GRY)
        c.text(x0, 352, f'({h[0]-e[0]:.3f}, {h[1]-e[1]:.3f})'.replace('-', '−'), 42, SENSE, True)
        c.line([(x0, 392), (x0 + 360, 392)], GRY, 3)
        c.text(x0, 440, 'Position out', 30, GRY)
        c.text(x0, 500, f'x = {h[0]:.3f} m'.replace('-', '−'), 50, INK, True)
        c.text(x0, 562, f'y = {h[1]:.3f} m', 50, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic2_two_links.gif', 20, 96, dither='none')
# ---- worked example: 30 and 45 degrees, with all numbers

# FIGURE A2_part1_topic2_worked_example.png
#        A2, part 1, slide 24 "The same walk in numbers" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py worked
if do('worked'):
    W, H = 1400, 880
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
    X = lambda p: (210 + p[0] * 1330, 760 - p[1] * 1330)
    a, b = math.radians(30), math.radians(45)
    e, h = fk(a, b)
    c.line([X((-0.03, 0)), X((0.80, 0))], GRY, 4)
    c.line([X((0, -0.03)), X((0, 0.53))], GRY, 4)
    c.line([X(e), X((e[0] + 0.15 * c_(a), e[1] + 0.15 * s_(a)))], GRY, 4, 1, [4, 12])
    for p, q in ((e, (e[0], 0)), (h, (h[0], 0)), (e, (0, e[1])), (h, (0, h[1]))):
        c.line([X(p), X(q)], GRY, 3, 0.8, [4, 12])
    # pieces along the floor and along the wall
    y = X((0, 0))[1]
    c.line([X((0, 0)), X((e[0], 0))], INK, 14)
    c.line([X((e[0], 0)), X((h[0], 0))], SENSE, 14)
    c.line([X((0, 0)), X((0, e[1]))], INK, 14)
    c.line([X((0, e[1])), X((0, h[1]))], SENSE, 14)
    c.text(X((e[0] / 2, 0))[0], y + 56, '0.346', 44, INK, True, 'c')
    c.text(X(((e[0] + h[0]) / 2, 0))[0] + 16, y + 56, '0.078', 44, SENSE, True, 'c')
    c.text(X((h[0], 0))[0] + 120, y + 56, '= 0.424', 44, GRY, True)
    c.text(X((0, 0))[0] - 24, X((0, e[1] / 2))[1] + 14, '0.200', 44, INK, True, 'r')
    c.text(X((0, 0))[0] - 24, X((0, (e[1] + h[1]) / 2))[1] + 14, '0.290', 44, SENSE, True, 'r')
    arc(c, X((0, 0)), 165, 0, a, THINK, 8)
    arc(c, X(e), 120, a, a + b, ACT, 8)
    arm(c, X, a, b, 46)
    c.text(X((0.155, 0.032))[0], X((0.155, 0.032))[1], '30°', 48, THINK, True)
    c.text(X(e)[0] + 128, X(e)[1] - 92, '45°', 48, ACT, True)
    c.text(X((0.17, 0.13))[0], X((0.17, 0.13))[1] - 26, '0.40 m', 44, INK, True, 'r')
    c.text(X(((e[0] + h[0]) / 2, 0))[0] - 40, X((0, (e[1] + h[1]) / 2))[1] - 20, '0.30 m', 44, SENSE, True, 'r')
    c.text(X(h)[0] + 44, X(h)[1] + 14, 'hand (0.424, 0.490)', 48, INK, True)
    print('worked', np.round(e, 3), np.round(h, 3), np.round(np.array(h) - e, 3))
    cv2.imwrite(AS + 'A2_part1_topic2_worked_example.png', c.arr()[..., ::-1])
# ---- the same arm as four small moves of one frame

# FIGURE A2_part1_topic2_turn_and_walk.gif
#        A2, part 1, slide 26 "Turn, walk, turn, walk: the arm as a chain of frames" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py turnwalk
if do('turnwalk'):
    W, H = 1240, 640
    a, b = math.radians(30), math.radians(45)
    e, h = fk(a, b)
    ST = [('Start', 'at the shoulder', GRY), ('Turn 30°', 'joint 1', THINK), ('Walk 0.40 m', 'link 1', INK), ('Turn 45°', 'joint 2', ACT), ('Walk 0.30 m', 'link 2', SENSE)]
    at = lambda i, u: [((0, 0), 0), ((0, 0), a * u), ((e[0] * u, e[1] * u), a), (e, a + b * u), ((e[0] + (h[0] - e[0]) * u, e[1] + (h[1] - e[1]) * u), a + b)][i]

    def frame(i, u):
        """i: which move is running, u: 0 to 1"""
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (150 + p[0] * 850, 565 - p[1] * 850)

        def axes(o, w, al=1.0, L=0.11):
            c.line([X(o), X((o[0] + L * c_(w), o[1] + L * s_(w)))], RED, 9, al)
            c.line([X(o), X((o[0] - L * s_(w), o[1] + L * c_(w)))], GREEN, 9, al)
            c.circ(*X(o), 10, fill=INK, a=al)

        c.line([X((0, 0)), X((0.62, 0))], GRY, 3, 1, [4, 12])
        if i > 1 or (i == 1 and u > 0):
            arc(c, X((0, 0)), 190, 0, a if i > 1 else a * u, THINK, 6)
        if i >= 2:
            c.line([X((0, 0)), X(at(2, u if i == 2 else 1)[0])], INK, 24, 0.30)
        if i >= 3:
            c.line([X(e), X((e[0] + 0.2 * c_(a), e[1] + 0.2 * s_(a)))], GRY, 3, 1, [4, 12])
            arc(c, X(e), 150, a, a + (b if i > 3 else b * u), ACT, 6)
        if i == 4:
            c.line([X(e), X(at(4, u)[0])], SENSE, 20, 0.35)
        for k in range(i):
            axes(*at(k, 1), 0.30)
        o, w = at(i, u)
        axes(o, w)
        if i > 1:
            c.text(X((0, 0))[0] + 204, X((0, 0))[1] - 34, '30°', 40, THINK, True)
        if i > 3:
            c.text(X(e)[0] + 158, X(e)[1] - 104, '45°', 40, ACT, True)
        for k, (t1, t2, col) in enumerate(ST):
            y = 26 + k * 100
            on = k == i
            c.rrect(830, y, 385, 88, 12, fill=col if on else LT)
            c.text(855, y + 40, t1, 34, WHITE if on else (col if k <= i else GRY), True)
            c.text(855, y + 72, t2, 26, WHITE if on else GRY)
        if i == 4 and u >= 1:
            c.text(830, 570, 'The frame is at the hand:', 28, GRY)
            c.text(830, 612, '(0.424, 0.490), turned by 75°', 27, INK, True)
        return c.arr()

    fr = [frame(4, 1.0)] * 44 + [frame(0, 1.0)] * 16
    for i in (1, 2, 3, 4):
        fr += [frame(i, ease(k / 19)) for k in range(20)] + [frame(i, 1.0)] * 14
    write_gif(fr, GIF + 'A2_part1_topic2_turn_and_walk.gif', 20, 96, dither='none')
# ---- workspace

# FIGURE A2_part1_topic2_workspace.gif
#        A2, part 1, slide 25 "Where can the hand go at all?" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py work
if do('work'):
    W, H = 1240, 620
    N = 130
    r = np.random.default_rng(1)
    fr = []
    A = []
    B = []
    lim = ((-20, 130), (0, 150))
    for k in range(N):
        for _ in range(28):
            A.append(fk(r.uniform(-pi, pi), r.uniform(-pi, pi))[1])
            q = (math.radians(r.uniform(*lim[0])), math.radians(r.uniform(*lim[1])))
            B.append(fk(*q)[1])
        c = Cv(W, H)
        for ox, pts, t, t2, col in (
            (0, A, 'Joints turn freely', 'a ring: 0.10 m to 0.70 m from the shoulder', SENSE),
            (630, B, 'With joint limits', 'q₁: −20° to 130°, q₂: 0° to 150°', ACT),
        ):
            c.rrect(ox + 1, 1, 608, H - 2, 18, fill=LT)
            X = lambda p: (ox + (305 if ox == 0 else 300) + p[0] * 338, (355 if ox == 0 else 355) - p[1] * 338)
            for p in pts:
                c.circ(*X(p), 3.2, fill=col, a=0.55)
            t0 = k / N * 2 * pi * 2
            qa, qb = (t0 * 0.9, 2.4 * s_(t0 * 1.3)) if ox == 0 else (math.radians(55 + 75 * s_(t0)), math.radians(75 + 75 * s_(1.7 * t0)))
            arm(c, X, qa, qb, 17)
            c.rrect(ox + 10, 8, 590, 92, 14, fill=LT)
            c.text(ox + 24, 46, t, 36, INK, True)
            c.text(ox + 24, 82, t2, 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic2_workspace.gif', 20, 64, dither='none', hold_last=24)
# ---- elbow up / down

# FIGURE A2_part1_topic3_two_answers.gif
#        A2, part 1, slide 31 "Backwards there are two answers, or one, or none" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py elbow
if do('elbow'):
    W, H = 1240, 620
    fr = []
    path = []  # (distance from the shoulder, direction in degrees)
    for k in range(70):  # inside the ring
        u = 2 * pi * k / 70
        path.append((0.50 + 0.07 * s_(u), 32 + 13 * s_(2 * u)))
    path += [(0.50 + 0.20 * ease(k / 34), 32) for k in range(1, 35)]
    path += [(0.70, 32)] * 26  # exactly at the edge
    path += [(0.70 + 0.07 * ease(k / 12), 32) for k in range(1, 13)]
    path += [(0.77, 32)] * 24  # out of reach
    path += [(0.77 - 0.27 * ease(k / 30), 32) for k in range(1, 30)]
    for d, w in path:
        w = math.radians(w)
        p = (d * c_(w), d * s_(w))
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (110 + p[0] * 860, 540 - p[1] * 860)
        c.line([X((0.7 * c_(v), 0.7 * s_(v))) for v in np.linspace(-0.05, 1.03, 60)], ACT, 4, 1, [14, 12])
        n = 1 if abs(d - 0.70) < 1e-9 else 0 if d > 0.70 else 2  # one answer only exactly at the edge
        a, b = ik(*p, 1)
        a2, b2 = ik(*p, -1)
        if n == 0:
            arm(c, X, a, b, 32, 0.35)
        else:
            if n == 2:
                arm(c, X, a2, b2, 32, 0.38, THINK, THINK)
            arm(c, X, a, b, 32, 1)
        c.circ(*X(p), 27, stroke=ACT if n == 0 else GRN, w=6)
        c.text(X((0.7, 0))[0] + 12, X((0, 0.012))[1], 'edge', 28, ACT, True)
        x0 = 835
        c.text(x0, 60, ['No answer', 'One answer', 'Two answers'][n], 46, [ACT, INK, INK][n], True)
        c.text(x0, 116, 'distance of the target', 30, GRY)
        c.text(x0, 164, f'{1000 * d:.1f} mm', 44, INK, True)
        if n == 2:
            for y, q, col, s in ((250, (a, b), INK, 'elbow below'), (420, (a2, b2), THINK, 'elbow above')):
                c.text(x0, y, s, 32, col, True)
                c.text(x0, y + 50, f'q₁ = {round(math.degrees(q[0])) + 0:d}°'.replace('-', '−'), 42, col)
                c.text(x0, y + 100, f'q₂ = {round(math.degrees(q[1])) + 0:d}°'.replace('-', '−'), 42, col)
        elif n == 1:
            c.text(x0, 250, 'arm straight', 32, INK, True)
            c.text(x0, 300, f'q₁ = {round(math.degrees(w)):d}°', 42, INK)
            c.text(x0, 350, 'q₂ = 0°', 42, INK)
        else:
            c.text(x0, 250, 'too far away:', 32, ACT, True)
            c.text(x0, 292, 'the arm is only 700 mm long', 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic3_two_answers.gif', 20, 96, dither='none')
# ---- flip : the program changes from one solution to the other

# FIGURE A2_part1_topic3_flip.gif
#        A2, part 1, slide 32 "Changing the answer in the middle is dangerous" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py flip
if do('flip'):
    W, H = 1240, 640
    p = (0.43, 0.30)
    qa, qb = np.array(ik(*p, 1)), np.array(ik(*p, -1))
    print('flip', np.degrees(qa).round(1), np.degrees(qb).round(1))
    far = max(math.dist(fk(*(qa + (qb - qa) * u))[1], p) for u in np.linspace(0, 1, 400))
    print('flip: largest distance of the hand from the target', round(far, 3))
    fr = []
    seq = [0.5] * 14 + [ease(0.5 + i / 28) for i in range(1, 15)] + [1] * 22 + [1 - ease(i / 28) for i in range(29)] + [0] * 22 + [ease(i / 28) for i in range(15)]
    for u in seq:
        q = qa + (qb - qa) * u
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda r: (120 + r[0] * 850, 545 - r[1] * 850)
        arm(c, X, *qa, 30, 0.16, INK, SENSE)
        arm(c, X, *qb, 30, 0.16, INK, SENSE)
        c.line([X(fk(*(qa + (qb - qa) * v))[1]) for v in np.linspace(0, 1, 60)], ACT, 6, 0.9, [4, 14])
        e, h = arm(c, X, *q, 32)
        c.circ(*X(p), 26, stroke=GREEN, w=6)
        x0 = 835
        c.text(x0, 60, 'Target for the hand', 32, GRY)
        c.text(x0, 108, 'never changes', 42, GREEN, True)
        c.text(x0, 196, 'Joint angles', 32, GRY)
        c.text(x0, 248, f'q₁ = {math.degrees(q[0]):.0f}°'.replace('-', '−'), 46, THINK, True)
        c.text(x0 + 205, 248, f'q₂ = {math.degrees(q[1]):.0f}°'.replace('-', '−'), 46, ACT, True)
        c.text(x0, 336, 'Hand away from the target', 32, GRY)
        dd = math.dist(h, p) * 100
        c.text(x0, 392, f'{dd:.0f} cm', 50, ACT if dd > 0.5 else INK, True)
        c.rrect(x0, 420, 360, 34, 8, fill=LINE)
        c.rrect(x0, 420, max(16, 360 * dd / (far * 100)), 34, 8, fill=ACT)
        c.text(x0, 540, 'solution 1' if u == 0 else 'solution 2' if u == 1 else 'on the way', 38, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic3_flip.gif', 20, 96, dither='none')
J = lambda a, b: np.array([[-L1 * s_(a) - L2 * s_(a + b), -L2 * s_(a + b)], [L1 * c_(a) + L2 * c_(a + b), L2 * c_(a + b)]])
# ---- numeric IK

# FIGURE A2_part1_topic3_steps.gif
#        A2, part 1, slide 36 "No formula? Walk towards the target" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py numik
if do('numik'):
    W, H = 1240, 620
    T = np.array([0.24, 0.50])
    q = np.radians([-22.0, 38.0])
    STEP = 0.15  # the hand is asked to move 15 cm at most in one step
    hist = [q.copy()]
    for i in range(9):
        h = np.array(fk(*q)[1])
        d = T - h
        n = np.linalg.norm(d)
        q = q + np.linalg.inv(J(*q)) @ (d * min(1, STEP / n))
        hist.append(q.copy())
        if np.linalg.norm(T - np.array(fk(*q)[1])) < 0.001:
            break
    er = [1000 * np.linalg.norm(T - np.array(fk(*q)[1])) for q in hist]
    print('numik errors mm', [round(e, 1) for e in er])
    fr = []
    for i in range(len(hist)):
        for f in range(16 if i < len(hist) - 1 else 40):
            t = ease(f / 9) if i > 0 else 1
            q0 = hist[i - 1] if i else hist[0]
            q = q0 + (hist[i] - q0) * t
            c = Cv(W, H)
            c.rrect(1, 1, 790, H - 2, 18, fill=LT)
            X = lambda p: (170 + p[0] * 720, 404 - p[1] * 720)
            for m in range(i):
                arm(c, X, *hist[m], 20, 0.13, GRY, GRY, False)
            c.circ(*X(T), 26, stroke=GREEN, w=6)
            c.circ(*X(T), 7, fill=GREEN)
            e, h = arm(c, X, *q, 32)
            if np.linalg.norm(T - np.array(h)) > 0.03:
                c.arrow(*X(h), *X(np.array(h) + 0.8 * (T - np.array(h))), ACT, 6, 20)
            x0 = 835
            c.text(x0, 60, f'Step {i}', 44, INK, True)
            c.text(x0, 120, 'distance to the target', 32, GRY)
            c.text(x0, 172, f'{er[i]:.0f} mm' if er[i] >= 1 else 'less than 1 mm', 50, ACT, True)
            for m in range(i + 1):
                hh = er[m] / er[0] * 300
                c.rrect(x0 + m * 38, 560 - hh, 28, max(hh, 3), 3, fill=ACT if m == i else (0.95, 0.68, 0.60))
            c.line([(x0 - 4, 562), (x0 + 380, 562)], GRY, 3)
            c.text(x0, 600, 'distance after each step', 30, GRY)
            fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic3_steps.gif', 20, 96, dither='none', hold_last=20)
# ---- singularity: constant hand speed on a straight line passing near the shoulder ring edge

# FIGURE A2_part1_topic3_near_shoulder.gif
#        A2, part 1, slide 38 "Near some postures, a slow hand needs fast joints" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_animations_2d.py singular
if do('singular'):
    W, H = 1240, 640
    v = 0.25
    y = 0.1035
    xs = np.linspace(0.52, -0.52, 170)
    dt = (xs[0] - xs[1]) / v
    Q = [ik(x, y, 1) for x in xs]
    Qa = np.unwrap([q[0] for q in Q])
    D = np.degrees(np.abs(np.gradient(Qa, dt)))
    Dj = []
    for x, (a, b) in zip(xs, Q):
        Dj.append(np.degrees(np.linalg.solve(J(a, b), [-v, 0])))
    Dj = np.abs(np.array(Dj))
    print('singular: closest', round(y, 3), 'inner radius .10; max q1', Dj[:, 0].max(), 'q2', Dj[:, 1].max(), 'at start', Dj[0])
    fr = []
    for k in range(len(xs)):
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        X = lambda p: (350 + p[0] * 560, 470 - p[1] * 560)
        c.circ(*X((0, 0)), 0.10 * 560, fill=(0.98, 0.86, 0.82))
        c.line([X((xs[0], y)), X((xs[-1], y))], AMB, 5, 1, [6, 12])
        arm(c, X, *Q[k], 28)
        c.text(28, 48, 'The hand moves at 0.25 m/s, always', 33, INK, True)
        c.text(28, 86, 'Red disc: the hand cannot get in there', 31, GRY)
        gx = lambda i: 760 + i / len(xs) * 450
        gy = lambda q: 560 - min(q, 360) / 360 * 430
        c.line([(760, 560), (1215, 560)], GRY, 3)
        c.line([(760, gy(180)), (1215, gy(180))], ACT, 3, 1, [5, 10])
        c.text(1215, gy(180) - 10, 'UR5e limit: 180°/s', 30, ACT, True, 'r')
        c.text(760, 48, 'Speed of the joints', 33, INK, True)
        for j, col, nm in ((0, THINK, 'shoulder'), (1, SENSE, 'elbow')):
            if k > 1:
                c.line([(gx(i), gy(Dj[i, j])) for i in range(k + 1)], col, 6)
            c.text(760 + j * 230, 92, f'{nm} {Dj[k,j]:.0f}°/s', 32, col, True)
        c.text(1215, 602, 'time', 31, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic3_near_shoulder.gif', 20, 96, dither='none', hold_last=16)
# ---- jacobian columns

# FIGURE A2_part1_slide41_topic8_jac.gif
#        A2, part 1, slide 52 "Each joint pushes the hand in its own direction" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py jac
if do('jac'):
    W, H = 1240, 640
    fr = []
    bend = [80 * (1 - ease(k / 80)) for k in range(80)] + [0.0] * 34 + [80 * ease(k / 80) for k in range(1, 80)]
    for k, bd in enumerate(bend):
        a = math.radians(20 + 16 * s_(2 * pi * k / len(bend)))
        b = math.radians(bd)  # 0 degrees: the arm is exactly straight
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (150 + p[0] * 700, 585 - p[1] * 700)
        e, h = arm(c, X, a, b, 32)
        M = J(a, b)
        sc = 0.38
        p0 = X(h)
        t1 = (h[0] + sc * M[0, 0], h[1] + sc * M[1, 0])
        t2 = (h[0] + sc * M[0, 1], h[1] + sc * M[1, 1])
        t3 = (h[0] + sc * (M[0, 0] + M[0, 1]), h[1] + sc * (M[1, 0] + M[1, 1]))
        c.line([p0, X(t1), X(t3), X(t2)], AMB, 1, 0.35, close=True, fill=AMB)
        c.arrow(*p0, *X(t1), THINK, 8, 26)
        c.arrow(*p0, *X(t2), ACT, 8, 26)
        x0 = 835
        c.text(x0, 56, 'Turn only the shoulder:', 30, GRY)
        c.text(x0, 92, 'the hand follows this arrow', 30, THINK, True)
        c.text(x0, 150, 'Turn only the elbow:', 30, GRY)
        c.text(x0, 186, 'the hand follows this one', 30, ACT, True)
        c.text(x0, 262, 'Jacobian J (metres per radian)', 30, GRY)
        f = lambda v: f'{v:.2f}'.replace('-0.00', '0.00').replace('-', '−')
        c.text(x0 + 150, 322, f(M[0, 0]), 44, THINK, True, 'r')
        c.text(x0 + 310, 322, f(M[0, 1]), 44, ACT, True, 'r')
        c.text(x0 + 150, 382, f(M[1, 0]), 44, THINK, True, 'r')
        c.text(x0 + 310, 382, f(M[1, 1]), 44, ACT, True, 'r')
        for sx, d in ((x0 + 14, 14), (x0 + 340, -14)):
            c.line([(sx + d, 276), (sx, 276), (sx, 398), (sx + d, 398)], INK, 4)
        det = abs(np.linalg.det(M))
        c.text(x0, 466, 'Yellow area: freedom to move', 30, GRY)
        c.rrect(x0, 488, 360, 34, 8, fill=LINE)
        if det > 1e-9:
            c.rrect(x0, 488, max(16, 360 * det / 0.12), 34, 8, fill=AMB if det > 0.03 else ACT)
        msg = ('straight: not one step further out', ACT) if det < 1e-9 else ('nearly straight: fast joints needed', ACT) if det < 0.03 else ('every direction is possible', GRY)
        c.text(x0, 566, msg[0], 25, msg[1], det < 0.03)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_slide41_topic8_jac.gif', 20, 96, dither='none')


# ---- two arrows : the columns of the Jacobian for one posture

# FIGURE A2_part1_topic8_two_arrows.png
#        A2, part 1, slide 53 "The Jacobian: two arrows side by side" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py arrows
if do('arrows'):
    W, H = 1400, 880
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
    a, b = math.radians(30), math.radians(45)
    X = lambda p: (560 + p[0] * 880, 800 - p[1] * 880)
    M = J(a, b)
    h = np.array(fk(a, b)[1])
    sc = 0.68
    for i, col in ((0, THINK), (1, ACT)):
        e = h + sc * M[:, i]
        c.line([X(h), X((e[0], h[1])), X(e)], col, 4, 0.6, [4, 12])
        c.arrow(*X(h), *X(e), col, 14, 42)
    arm(c, X, a, b, 46)
    e = X(h + sc * M[:, 0])
    c.text(e[0] - 24, e[1] + 4, 'only the shoulder turns', 42, THINK, True, 'r')
    c.text(e[0] - 24, e[1] + 56, '0.49 left, 0.42 up', 42, THINK, False, 'r')
    e = X(h + sc * M[:, 1])
    c.text(e[0] - 24, X(h)[1] + 62, 'only the elbow turns', 42, ACT, True, 'r')
    c.text(e[0] - 24, X(h)[1] + 114, '0.29 left, 0.08 up', 42, ACT, False, 'r')
    c.text(X(h)[0] + 44, X(h)[1] + 14, 'hand', 44, INK, True)
    c.text(X((0, 0))[0] - 50, X((0, 0))[1] + 14, 'shoulder', 40, GRY, True, 'r')
    k = X(fk(a, b)[0])
    c.text(k[0] + 46, k[1] + 24, 'elbow', 40, GRY, True)
    cv2.imwrite(AS + 'A2_part1_topic8_two_arrows.png', c.arr()[..., ::-1])
# ---- sixd : two free arrows become a rotation (Gram-Schmidt)

# FIGURE A2_part1_G8_six_numbers.png
#        A2, part 1, slide 102 "Six numbers, repaired into a rotation" | topic Go deeper A2.G8
#        only this one: python3 A2/A2_part1_animations_2d.py sixd
if do('sixd'):
    W, H = 1400, 660
    c = Cv(W, H)
    R_, G_, B_ = (0.85, 0.23, 0.17), (0.18, 0.62, 0.36), (0.18, 0.44, 0.86)
    pw = 453
    a, b = np.array([1.35, 0.45]), np.array([0.95, 1.25])
    r1 = a / np.linalg.norm(a)
    along = (r1 @ b) * r1
    rest = b - along
    r2 = rest / np.linalg.norm(rest)
    U = 200
    for k, (head, sub) in enumerate((('1  The network says', 'two arrows, any length'), ('2  Repair', 'length 1, right angle'), ('3  Third arrow', 'cross product, towards you'))):
        x0 = k * (pw + 20)
        c.rrect(x0 + 1, 1, pw - 2, H - 2, 24, fill=LT)
        c.text(x0 + 28, 52, head, 40, INK, True)
        c.text(x0 + 28, 100, sub, 32, GRY)
        o = np.array([x0 + (90, 130, 150)[k], (520, 520, 460)[k]])
        P = lambda p: (o[0] + p[0] * U, o[1] - p[1] * U)
        if k == 0:
            c.arrow(*P((0, 0)), *P(a), R_, 13, 38)
            c.arrow(*P((0, 0)), *P(b), G_, 13, 38)
            c.text(P(a)[0] - 10, P(a)[1] + 62, 'a', 44, R_, True)
            c.text(P(b)[0] + 20, P(b)[1] + 20, 'b', 44, G_, True)
        if k == 1:
            c.line([P(b), P(rest)], GRY, 5, 0.8, [4, 14])
            c.line([P((0, 0)), P(b)], G_, 9, 0.3)
            c.arrow(*P((0, 0)), *P(r1), R_, 13, 38)
            c.arrow(*P((0, 0)), *P(r2), G_, 13, 38)
            c.text(P(r1)[0] - 6, P(r1)[1] + 58, 'r₁', 44, R_, True)
            c.text(P(r2)[0] - 26, P(r2)[1] - 18, 'r₂', 44, G_, True, 'r')
            c.text(P(b)[0] - 30, P(b)[1] - 22, 'part along a, removed', 30, GRY, False, 'c')
        if k == 2:
            c.arrow(*P((0, 0)), *P(r1), R_, 13, 38)
            c.arrow(*P((0, 0)), *P(r2), G_, 13, 38)
            c.arrow(*P((0, 0)), *P((-0.28, -0.62)), B_, 13, 38)
            c.text(P(r1)[0] - 6, P(r1)[1] + 58, 'r₁', 44, R_, True)
            c.text(P(r2)[0] - 26, P(r2)[1] - 18, 'r₂', 44, G_, True, 'r')
            c.text(P((-0.28, -0.62))[0] + 34, P((-0.28, -0.62))[1] + 4, 'r₃', 44, B_, True)
    cv2.imwrite(AS + 'A2_part1_G8_six_numbers.png', c.arr()[..., ::-1])
# ---- mix : how much of each arrow gives a hand speed straight down

# FIGURE A2_part1_topic8_mix.png
#        A2, part 1, slide 54 "Used backwards, it steers the hand" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py mix
if do('mix'):
    W, H = 1400, 880
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
    a, b = math.radians(30), math.radians(45)
    X = lambda p: (120 + p[0] * 900, 800 - p[1] * 900)
    e, h = arm(c, X, a, b, 40)
    M = J(a, b)
    qd = np.linalg.solve(M, [0, -0.1])
    sc = 0.42
    p0 = np.array(h)
    for v, col in ((M[:, 0], THINK), (M[:, 1], ACT)):
        c.arrow(*X(p0), *X(p0 + sc * v), col, 12, 38)
    c.text(X(p0 + sc * M[:, 0])[0] - 40, X(p0 + sc * M[:, 0])[1] - 26, 'only the shoulder turns', 40, THINK, True)
    c.text(X(p0 + sc * M[:, 1])[0] - 16, X(p0 + sc * M[:, 1])[1] + 14, 'only the elbow turns', 40, ACT, True, 'r')
    # the sum, ten times larger, on the right
    o = np.array([850.0, 400.0])
    k = 1750
    u1, u2 = qd[0] * M[:, 0], qd[1] * M[:, 1]
    q1 = o + k * np.array([u1[0], -u1[1]])
    q2 = q1 + k * np.array([u2[0], -u2[1]])
    print('mix', qd.round(3), u1.round(3), u2.round(3), (u1 + u2).round(3))
    c.text(760, 330, 'The mixture, drawn larger', 42, INK, True)
    c.arrow(*o, *q1, THINK, 14, 42)
    c.arrow(*q1, *q2, ACT, 14, 42)
    c.arrow(*o, *q2, INK, 14, 42)
    c.circ(*o, 14, fill=AMB)
    m = (o + q1) / 2
    c.text(m[0] + 40, m[1] - 8, '−0.34 × violet', 44, THINK, True)
    m = (q1 + q2) / 2
    c.text(m[0] - 60, m[1] + 88, '+0.58 × orange', 44, ACT, True)
    c.text(o[0] - 24, (o[1] + q2[1]) / 2 - 8, '0.10 m/s', 44, INK, True, 'r')
    c.text(o[0] - 24, (o[1] + q2[1]) / 2 + 40, 'down', 44, INK, True, 'r')
    cv2.imwrite(AS + 'A2_part1_topic8_mix.png', c.arr()[..., ::-1])
# ---- ellipses: velocity + force (static, three postures)
def ell(c, X, h, S, sc, col, al=0.30):
    U, sv, _ = np.linalg.svd(S)
    pts = [
        X((h[0] + sc * (U[0, 0] * sv[0] * c_(t) + U[0, 1] * sv[1] * s_(t)), h[1] + sc * (U[1, 0] * sv[0] * c_(t) + U[1, 1] * sv[1] * s_(t))))
        for t in np.linspace(0, 2 * pi, 90)
    ]
    c.line(pts, col, 1, al, close=True, fill=col)
    c.line(pts, col, 5, 1, close=True)
    return sv


# FIGURE A2_part1_slide44_topic8_ellipse.gif
#        A2, part 1, slide 55 "Easy directions and hard directions"; A2, part 1, slide 107 "Singular values measure the ellipse" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py ellipse
if do('ellipse'):
    W, H = 1240, 640
    N = 190
    fr = []
    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N)
        d = 0.26 + 0.43 * u
        a, b = ik(d * c_(0.35), d * s_(0.35), 1)
        M = J(a, b)
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (130 + p[0] * 700, 460 - p[1] * 700)
        e, h = fk(a, b)
        sv = ell(c, X, h, M, 0.42, AMB, 0.45)
        arm(c, X, a, b, 30)
        w = sv[0] * sv[1]
        x0 = 835
        c.text(x0, 56, 'Both joints share 1 rad/s.', 30, GRY)
        c.text(x0, 92, 'The hand can reach any speed', 30, GRY)
        c.text(x0, 128, 'inside the yellow shape.', 30, GRY)
        c.text(x0, 210, 'best direction', 30, GRY)
        c.text(x0, 258, f'{sv[0]:.2f} m/s', 46, INK, True)
        c.text(x0, 322, 'worst direction', 30, GRY)
        c.text(x0, 370, f'{sv[1]:.2f} m/s', 46, ACT if sv[1] < 0.1 else INK, True)
        c.text(x0, 440, 'manipulability (their product)', 30, GRY)
        c.rrect(x0, 462, 360, 34, 8, fill=LINE)
        r = sv[1] / sv[0]  # 1 = round, 0 = flat
        thin = r < 0.2
        c.rrect(x0, 462, max(16, 360 * w / 0.12), 34, 8, fill=ACT if thin else AMB)
        c.text(x0, 556, 'thin: hard to move outwards' if thin else 'long: one direction is easier' if r < 0.8 else 'almost as fast in every direction', 28, ACT if thin else GRY, thin)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_slide44_topic8_ellipse.gif', 20, 96, dither='none')

# FIGURE A2_part1_topic8_speed_and_force.png
#        A2, part 1, slide 58 "Where the hand is fast, it is weak"; A2, part 1, slide 108 "Why forces use the transpose" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py duality
if do('duality'):
    W, H = 1500, 560
    c = Cv(W, H)
    for i, (t, q, l1, l2) in enumerate(
        (
            ('Elbow bent by 90°', (math.radians(-8), math.radians(90)), 'quick in most directions,', 'moderate push'),
            ('Arm nearly straight', (math.radians(2), math.radians(28)), 'slow along the arm,', 'but it can push hard that way'),
        )
    ):
        ox = i * 760
        c.rrect(ox + 1, 1, 738, H - 2, 18, fill=LT)
        X = lambda p: (ox + 110 + p[0] * 560, 430 - p[1] * 560)
        M = J(*q)
        e, h = fk(*q)
        F = np.linalg.inv(M.T)
        ell(c, X, h, F, 0.026, THINK, 0.28)
        ell(c, X, h, M, 0.40, AMB, 0.45)
        arm(c, X, *q, 28)
        c.text(ox + 26, 50, t, 38, INK, True)
        c.text(ox + 26, H - 54, l1, 31, GRY)
        c.text(ox + 26, H - 20, l2, 31, GRY)
        sv = np.linalg.svd(M)[1]
        print(t, 'vel', sv.round(3), 'force per 10 Nm', (10 / sv).round(0))
    for ox in (0, 760):
        c.circ(ox + 470, 40, 14, fill=AMB)
        c.text(ox + 492, 51, 'speed', 33, INK)
        c.circ(ox + 602, 40, 14, fill=THINK, a=0.7)
        c.text(ox + 624, 51, 'force', 33, INK)
    cv2.imwrite(AS + 'A2_part1_topic8_speed_and_force.png', c.arr()[..., ::-1])
# ---- torque by transpose

# FIGURE A2_part1_slide47_topic8_torque.gif
#        A2, part 1, slide 56 "The same bag feels heavier on a stretched arm"; A2, part 1, slide 57 "A robot can feel a push with its motors" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_animations_2d.py torque
if do('torque'):
    W, H = 1240, 620
    N = 170
    m = 2.0
    fr = []
    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N)
        d = 0.16 + 0.53 * u
        a, b = ik(d, 0.0, -1)
        a, b = (a, b)
        M = J(a, b)
        tau = M.T @ np.array([0, m * 9.81])
        e, h = fk(a, b)
        c = Cv(W, H)
        c.rrect(1, 1, 790, H - 2, 18, fill=LT)
        X = lambda p: (110 + p[0] * 850, 390 - p[1] * 850)
        c.line([X((0, 0)), X((0, -0.2))], INK, 34)
        arm(c, X, a, b, 32)
        hx, hy = X(h)
        c.line([(hx, hy), (hx, hy + 50)], INK, 4)
        c.rrect(hx - 38, hy + 48, 76, 70, 10, fill=AMB)
        c.text(hx, hy + 94, '2 kg', 30, INK, True, 'c')
        c.arrow(hx, hy + 122, hx, hy + 190, ACT, 8, 24)
        y0 = X((0, -0.235))[1]
        c.arrow(X((0, 0))[0], 560, hx, 560, GRY, 4, 16)
        c.text((X((0, 0))[0] + hx) / 2 if hx > 330 else hx + 70, 548 if hx > 330 else 570, f'{h[0]:.2f} m', 30, GRY, True, 'c')
        x0 = 835
        c.text(x0, 56, 'Torque to hold the weight', 32, INK, True)
        z0, nm_ = x0 + 72, 288 / 14  # where the bars begin (0 Nm), pixels for 1 Nm
        for j, (nm, col) in enumerate((('shoulder', THINK), ('elbow', SENSE))):
            y = 130 + j * 140
            c.text(x0, y, f'{nm}', 31, GRY)
            c.text(x0 + 360, y, f'{tau[j]:.1f} Nm'.replace('-0.0', '0.0').replace('-', '−'), 42, col, True, 'r')
            c.rrect(x0, y + 18, 360, 38, 8, fill=LINE)
            c.rrect(min(z0, z0 + nm_ * tau[j]), y + 18, max(4, nm_ * abs(tau[j])), 38, 4, fill=col)
            c.line([(z0, y + 10), (z0, y + 64)], INK, 4)
        c.text(x0, 388, 'plus: the motor pushes', 29, GRY)
        c.text(x0, 422, 'anticlockwise, minus: clockwise', 29, GRY)
        c.text(x0, 494, 'Same weight, same hand height.', 29, GRY)
        c.text(x0, 528, 'Only the distance from the', 29, GRY)
        c.text(x0, 562, 'shoulder has changed.', 29, GRY)
        fr.append(c.arr())
    a, b = ik(0.16, 0, -1)
    print('torque near', (J(a, b).T @ [0, m * 9.81]).round(2))
    a, b = ik(0.69, 0, -1)
    print('far', (J(a, b).T @ [0, m * 9.81]).round(2))
    write_gif(fr, GIF + 'A2_part1_slide47_topic8_torque.gif', 20, 96, dither='none')
