"""New pictures of B1, part 1, topic B1.1 and Go deeper B1.G1, B1.G2, B1.G3, B1.G6.

    .venv/bin/python B1/B1_part1_pictures_wheels.py [curve car wheel45 limit coordinates four_moves skid]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SOFT = (0.62, 0.83, 0.70)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name)


def cross(c, p, r=14, col=THINK, w=7):
    c.line([(p[0] - r, p[1] - r), (p[0] + r, p[1] + r)], col, w)
    c.line([(p[0] - r, p[1] + r), (p[0] + r, p[1] - r)], col, w)


def head2(c, p, q, col, w=4, hd=20):
    """a dimension line with two arrow heads"""
    c.arrow(*p, *q, col, w, hd)
    c.arrow(*q, *p, col, w, hd)


# FIGURE B1_part1_topic1_curve.png | slide "Two wheel speeds make one curve" | B1.1
if do('curve'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 1330.0
    o = (185, 500)  # the turning point
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    a1 = 50
    for r, col, w in ((0.32, ACT, 7), (0.16, SENSE, 7), (0.24, GRY, 4)):
        pts = [X((r * c_(math.radians(t)), r * s_(math.radians(t)))) for t in range(0, a1 + 1, 2)]
        c.line(pts, col, w, 1, [4, 12] if col == GRY else None)
    c.line([X((0, 0)), X((0.36, 0))], THINK, 3, 1, [10, 10])
    c.line([X((0, 0)), X((0.34 * c_(math.radians(a1)), 0.34 * s_(math.radians(a1))))], THINK, 3, 1, [10, 10])
    k = sc * 0.16 / 88
    diffbot(c, X((0.24, 0)), pi / 2, 0, 0, k)
    with At(c, X((0.24 * c_(math.radians(a1)), 0.24 * s_(math.radians(a1)))), pi / 2 + math.radians(a1), k):
        c.rrect(-44, -34, 82, 68, 20, stroke=SENSE, lw=3)
        for y in (44, -44):
            c.rrect(-23, -y - 9, 46, 18, 5, stroke=INK, lw=3)
    cross(c, X((0, 0)))
    c.text(40, 555, 'turning point', 32, THINK, True)
    c.text(X((0.16, 0))[0] + 20, 655, 'left 0.10 m/s', 32, SENSE, True, 'r')
    c.text(X((0.32, 0))[0] - 50, 655, 'right 0.20 m/s', 32, ACT, True)
    arc(c, X((0, 0)), 118, 0, math.radians(a1), THINK, 5)
    # panel with the calculation
    x0 = 770
    c.rrect(x0, 24, 446, 500, 16, fill=WHITE)
    for i, (a, b, d, col) in enumerate(
        (
            ('Speed: the mean', '(0.10 + 0.20) / 2', '0.15 m/s', INK),
            ('Turning: difference / distance', '(0.20 − 0.10) / 0.16', '0.63 rad/s = 36°/s', THINK),
            ('Radius: speed / turning', '0.15 / 0.625', '0.24 m', INK),
        )
    ):
        y = 72 + i * 158
        c.text(x0 + 24, y, a, 31, GRY)
        c.text(x0 + 24, y + 42, b, 33, INK)
        c.text(x0 + 24, y + 88, '= ' + d, 38, col, True)
    c.text(x0 + 24, 575, 'Wheels 16 cm apart.', 31, GRY)
    c.text(x0 + 24, 612, 'The outline: the robot', 31, GRY)
    c.text(x0 + 24, 649, 'after 1.4 seconds.', 31, GRY)
    save(c, 'B1_part1_topic1_curve.png')

# FIGURE B1_part1_topic1_car_radius.png | slide "How tight can a car turn?" | B1.1
if do('car'):
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 122.0
    L, d = 2.7, math.radians(35)
    R = L / math.tan(d)
    o = (300 + R * sc, 480)  # middle of the rear axle; the car looks up, the turning point is on the left
    P = lambda x, y: (o[0] - y * sc, o[1] - x * sc)
    ic = P(0, R)
    arc(c, ic, R * sc, 0, math.radians(48), ACT, 6)
    c.line([P(0, 0), ic], THINK, 5)
    c.line([P(L, 0), ic], THINK, 5)
    c.line([P(0, 0), P(L, 0)], INK, 6)
    for x, a in ((0, 0), (L, d)):
        q = P(x, 0)
        tread(c, q[0], -q[1], pi / 2 + a, 92, 34, 5)
    q = P(L, 0)
    c.line([q, (q[0], q[1] - 118)], GRY, 4, 1, [10, 10])
    c.arrow(q[0], q[1], q[0] - 120 * s_(d), q[1] - 120 * c_(d), ACT, 6, 24)
    arc(c, q, 92, pi / 2, pi / 2 + d, ACT, 5)
    c.text(q[0] - 82, q[1] - 74, '35°', 36, ACT, True, 'r')
    arc(c, ic, 130, 0, d, ACT, 5)
    c.text(ic[0] + 150, ic[1] - 36, '35°', 36, ACT, True)
    cross(c, ic)
    c.text(ic[0] - 20, ic[1] + 58, 'turning point', 32, THINK, True)
    c.text((ic[0] + o[0]) / 2 + 40, ic[1] + 46, 'radius 3.9 m', 36, THINK, True, 'c')
    c.text(o[0] + 40, (P(0, 0)[1] + P(L, 0)[1]) / 2 + 10, 'wheelbase 2.7 m', 36, INK, True)
    c.text(o[0] + 60, P(0, 0)[1] + 12, 'rear wheel', 32, GRY)
    c.text(o[0] + 60, P(L, 0)[1] + 12, 'front wheel, steered', 32, GRY)
    c.text(28, 630, 'The car with one wheel in the middle of each axle. The radius is measured at the rear axle.', 30, GRY)
    save(c, 'B1_part1_topic1_car_radius.png')

# FIGURE B1_part1_topic1_mecanum_wheel.png | slide "A mecanum wheel pushes at an angle" | B1.1
if do('wheel45'):
    W, H = 1240, 640
    c = Cv(W, H)
    for i, (t, s) in enumerate((('The rollers roll freely', 'this way the floor does not hold the wheel'), ('Along the rollers it grips', 'this way the wheel pushes the robot'))):
        x0 = i * 630
        panel(c, x0, 610, H, t, s, SENSE if i == 0 else ACT)
        o = (x0 + 305, 372)
        # a wheel seen from above; it rolls upwards. One roller (the one that touches the floor) is drawn large
        c.rrect(o[0] - 86, o[1] - 210, 172, 420, 34, fill=(0.80, 0.84, 0.88))
        k = c.c
        k.save()
        k.rectangle(o[0] - 86, o[1] - 210, 172, 420)
        k.clip()
        for j in (-2, -1, 1, 2):
            with At(c, (o[0], o[1] + j * 104), pi / 4):
                c.rrect(-92, -25, 184, 50, 24, fill=(0.62, 0.68, 0.73))
        k.restore()
        with At(c, o, pi / 4):
            c.rrect(-104, -30, 208, 60, 28, fill=INK)
        u = (c_(pi / 4), -s_(pi / 4))
        n = (c_(-pi / 4), -s_(-pi / 4))
        if i == 0:
            for sg in (1, -1):
                c.arrow(o[0] + sg * 44 * n[0], o[1] + sg * 44 * n[1], o[0] + sg * 170 * n[0], o[1] + sg * 170 * n[1], SENSE, 11, 34)
            c.text(o[0] + 135, o[1] + 190, 'free', 38, SENSE, True)
        else:
            c.arrow(o[0], o[1], o[0] + 215 * u[0], o[1] + 215 * u[1], ACT, 13, 38)
            c.text(o[0] + 168, o[1] - 130, 'push', 38, ACT, True)
            c.arrow(o[0] - 150, o[1] + 120, o[0] - 150, o[1] - 120, INK, 8, 30)
            c.text(o[0] - 172, o[1] + 172, 'the motor', 31, INK, True, 'c')
            c.text(o[0] - 172, o[1] + 208, 'turns it', 31, INK, True, 'c')
    c.text(24, 612, 'black: the roller on the floor', 30, INK)
    save(c, 'B1_part1_topic1_mecanum_wheel.png')

# FIGURE B1_part1_topic1_speed_limit.gif | slide "Too fast for one wheel? Slow both down" | B1.1
if do('limit'):
    W, H = 1240, 600
    b = 0.16
    R = [('What was ordered', 0.08, 0.32, INK, 'left 0.08, right 0.32'), ('Right wheel cut off', 0.08, 0.22, ACT, 'left 0.08, right 0.22'), ('Both slowed down', 0.055, 0.22, GRN, 'left 0.055, right 0.22')]
    sc = 830.0
    T, n = 4.2, 90
    fr = []
    for f in range(n + 1):
        c = Cv(W, H)
        for i, (t, vl, vr, col, t2) in enumerate(R):
            x0 = i * 420
            panel(c, x0, 400, H, t, t2 + ' m/s', col)
            v, w = (vl + vr) / 2, (vr - vl) / b
            r = v / w
            clipbox(c, x0 + 3, 100, 394, 410)
            o = (x0 + 190, 340)  # the ordered circle has its centre here
            c.circ(*o, 0.2 / 1.5 * sc, stroke=SOFT, w=16)
            st = (o[0], o[1] + 0.2 / 1.5 * sc)
            pos = lambda t_: (st[0] + r * sc * s_(w * t_), st[1] - r * sc * (1 - c_(w * t_)))
            te = min(T, 2 * pi / w) * f / n
            if f > 1:
                c.line([pos(te * j / 60) for j in range(61)], col, 7)
            diffbot(c, pos(te), w * te, 0, 0, sc * b / 88 * 0.55, body=col if col != INK else SENSE)
            c.c.restore()
            c.text(x0 + 24, 560, f'radius {100 * r:.0f} cm', 38, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_topic1_speed_limit.gif', 18, 48, dither='none', hold_last=30)

# FIGURE B1_part1_G1_wheel_coordinates.png | B1.G1
if do('coordinates'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    o = (230, 520)
    q, be = (o[0] + 480, o[1] - 230), math.radians(-32)  # mounting point, rolling direction against the x axis
    c.rrect(o[0] - 170, o[1] - 190, 470, 300, 60, fill=(0.87, 0.92, 0.93))
    c.arrow(*o, o[0] + 250, o[1], RED, 6, 26)
    c.arrow(*o, o[0], o[1] - 250, GREEN, 6, 26)
    c.text(o[0] + 262, o[1] + 12, 'x', 38, RED, True)
    c.text(o[0] - 12, o[1] - 262, 'y', 38, GREEN, True)
    c.line([(o[0] + 300, o[1]), (q[0], o[1]), q], GRY, 4, 1, [10, 10])
    c.line([(o[0] + 14, q[1]), q], GRY, 4, 1, [10, 10])
    for x, y, sub in ((q[0] - 150, o[1] + 46, 'x'), (o[0] + 130, q[1] - 16, 'y')):
        c.text(x, y, 'p', 42, INK, True)
        c.text(x + 24, y + 12, sub, 30, INK, True)
    c.line([q, (q[0] + 330, q[1])], GRY, 4, 1, [10, 10])
    tread(c, q[0], -q[1], be, 170, 58, 8)
    n = be + pi / 2
    c.line([(q[0] - 60 * c_(n), q[1] + 60 * s_(n)), (q[0] + 190 * c_(n), q[1] - 190 * s_(n))], THINK, 5)
    r = (q[0] + 260 * c_(be), q[1] - 260 * s_(be))
    c.arrow(*q, *r, ACT, 8, 30)
    c.text(r[0] - 40, r[1] + 48, 'rolls this way', 34, ACT, True, 'c')
    c.text(q[0] + 200 * c_(n) + 10, q[1] - 200 * s_(n) + 6, 'axle: no speed', 34, THINK, True)
    c.line([(q[0] + 200 * c_(be * k / 20), q[1] - 200 * s_(be * k / 20)) for k in range(21)], INK, 4)
    c.text(q[0] + 222 * c_(be / 2), q[1] - 222 * s_(be / 2) + 12, 'β', 42, INK, True)
    c.circ(*o, 11, fill=INK)
    c.circ(*q, 9, fill=AMB)
    c.text(28, 672, 'β is the angle from the x axis to the rolling direction. Here it is negative: to the right.', 31, GRY)
    save(c, 'B1_part1_G1_wheel_coordinates.png')

# FIGURE B1_part1_G2_four_moves.png | B1.G2
if do('four_moves'):
    W, H = 1240, 360
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    a, t = 0.5, math.radians(20)
    sc = 340.0
    lab = ['1  forwards 50 cm', '2  turn left 20°', '3  back 50 cm', '4  turn right 20°']
    pose = [(0, 0, 0), (a, 0, 0), (a, 0, t), (a - a * c_(t), -a * s_(t), t), (a - a * c_(t), -a * s_(t), 0)]
    for i in range(4):
        x0 = 16 + i * 306
        c.rrect(x0, 70, 292, 274, 12, fill=WHITE)
        c.text(x0 + 14, 50, lab[i], 32, INK, True)
        X = lambda p: (x0 + 62 + p[0] * sc, 165 - p[1] * sc)
        p, q = pose[i], pose[i + 1]
        c.line([X((0, 0)), X((0, -0.42))], LINE, 3)
        c.line([X((0, 0)), X((0.62, 0))], LINE, 3)
        if i in (0, 2):
            c.arrow(*X(p), *X(q), ACT, 6, 22)
        diffbot(c, X(p), p[2], 0, 0, 0.55, body=(0.70, 0.80, 0.82))
        diffbot(c, X(q), q[2], 0, 0, 0.55)
    X = lambda p: (16 + 3 * 306 + 62 + p[0] * sc, 165 - p[1] * sc)
    head2(c, (X((0, 0))[0] + 120, X((0, 0))[1]), (X((0, 0))[0] + 120, X(pose[4])[1]), ACT)
    c.text(X((0, 0))[0] + 136, 204, '17 cm', 34, ACT, True)
    save(c, 'B1_part1_G2_four_moves.png')

# FIGURE B1_part1_G6_skid_steer.png | B1.G6
if do('skid'):
    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    o = (620, 330)
    sc = 1.0
    for y in (-1, 1):
        c.rrect(o[0] + y * 150 - 40, o[1] - 170, 80, 340, 22, fill=INK)
        [c.line([(o[0] + y * 150 - 40, o[1] - 150 + j * 30), (o[0] + y * 150 + 40, o[1] - 150 + j * 30)], (0.45, 0.52, 0.58), 5) for j in range(11)]
    c.rrect(o[0] - 104, o[1] - 130, 208, 260, 26, fill=SENSE)
    c.circ(o[0], o[1] - 96, 11, fill=AMB)
    for y, col in ((-1, THINK), (1, THINK)):
        cross(c, (o[0] + y * 225, o[1]), 13, col, 7)
    c.line([(o[0] - 330, o[1]), (o[0] + 330, o[1])], THINK, 3, 1, [10, 10])
    head2(c, (o[0] - 150, 552), (o[0] + 150, 552), INK)
    c.text(o[0], 536, 'b', 38, INK, True, 'c')
    head2(c, (o[0] - 225, 86), (o[0] + 225, 86), THINK)
    c.text(o[0], 66, '1.5 b: the width for the calculation', 36, THINK, True, 'c')
    for y in (-1, 1):
        for j, h in enumerate((-140, -70, 70, 140)):
            s = -1 if h < 0 else 1  # the robot turns to the left: its front end moves to the left over the floor
            c.arrow(o[0] + y * 150, o[1] + h, o[0] + y * 150 + s * abs(h) * 0.62, o[1] + h, ACT, 7, 22)
    c.text(28, 190, 'orange: the ends', 32, ACT, True)
    c.text(28, 226, 'of the tracks', 32, ACT, True)
    c.text(28, 262, 'scrape sideways', 32, ACT, True)
    c.text(900, 190, 'violet cross:', 32, THINK, True)
    c.text(900, 226, 'here the track', 32, THINK, True)
    c.text(900, 262, 'would not slip', 32, THINK, True)
    save(c, 'B1_part1_G6_skid_steer.png')
