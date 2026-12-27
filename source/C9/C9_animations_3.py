"""Pictures of the Go deeper part of C9.
    .venv/bin/python C9/C9_animations_3.py [names]      without names: all"""

import json
import math
import random
import sys

import numpy as np
from C9_draw import *

deg = math.degrees


def arc(c, x, y, r, a0, a1, col, w=4):
    """angles in degrees, counter-clockwise"""
    c.line([(x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 40)], col, w)


def turn(c, x, y, a):
    c.c.save()
    c.c.translate(x, y)
    c.c.rotate(-math.radians(a))


def tyre(c, x, y, a, L=130):
    turn(c, x, y, a)
    c.rrect(-L / 2, -L * 0.19, L, L * 0.38, L * 0.08, fill=INK)
    c.c.restore()


def ray(c, x, y, a, L, col, w=8, hd=26):
    c.arrow(x, y, x + L * math.cos(math.radians(a)), y - L * math.sin(math.radians(a)), col, w, hd)


def slip():
    """bicycle model with slip angles"""
    H = 720
    c = Cv(W, H)
    base, rx, fx = 470, 170, 800
    c.line([(rx, base), (fx, base)], GRY, 14)
    c.line([(fx, base), (fx + 270, base)], LINE, 3, 1, [10, 10])
    tyre(c, rx, base, 0)
    tyre(c, fx, base, 24)
    c.circ(520, base, 17, fill=WHITE, stroke=INK, w=7)
    ray(c, fx, base, 24, 280, INK, 4, 16)
    ray(c, fx, base, 10, 280, THINK)
    ray(c, rx, base, -9, 200, THINK)
    c.line([(rx, base), (rx + 220, base)], LINE, 3, 1, [10, 10])
    ray(c, fx, base, 114, 190, ACT, 10, 30)
    ray(c, rx, base, 90, 170, ACT, 10, 30)
    arc(c, fx, base, 235, 10, 24, SENSE, 8)
    arc(c, rx, base, 170, -9, 0, SENSE, 8)
    c.text(1070, 335, 'steering δ', 38, INK, True)
    c.text(960, 520, 'the wheel really', 36, THINK, True)
    c.text(960, 562, 'moves here', 36, THINK, True)
    c.text(590, 275, 'side force F', 38, ACT, True, 'c')
    c.text(1090, 410, 'slip α', 38, SENSE, True)
    c.text(385, 520, 'slip α', 38, SENSE, True)
    for a, b, word in ((rx, 520, 'b = 1.5 m'), (520, fx, 'a = 1.2 m')):
        c.line([(a, 620), (b, 620)], GRY, 4)
        for q in (a, b):
            c.line([(q, 605), (q, 635)], GRY, 4)
        c.text((a + b) / 2, 670, word, 38, GRY, False, 'c')
    c.text(24, 50, 'One wheel for each axle, and tyres that slip a little', 42, INK, True)
    save(c, 'C9_G1_slip.png')


def errors():
    H = 700
    c = Cv(W, H, GRASS)
    cx, cy, R = 520, 1650, 1200
    k = c.c
    for r, col, w in ((R, KERB, 290), (R, ROAD, 250)):
        k.arc(cx, cy, r, -math.pi, 0)
        c.col(col)
        k.set_line_width(w)
        k.stroke()
    c.line([(cx + R * math.cos(a), cy - R * math.sin(a)) for a in np.linspace(0.6, 2.6, 120)], MARK, 5, 1, [24, 22])
    a = math.radians(81)
    px, py = cx + R * math.cos(a), cy - R * math.sin(a)
    qx, qy = cx + (R + 74) * math.cos(a), cy - (R + 74) * math.sin(a)
    t = -9
    ray(c, px, py, t, 330, SENSE, 7, 24)
    View(c, qx, qy, 36).car(0, 0, math.radians(t + 13), taxi=True)
    ray(c, qx, qy, t + 13, 330, THINK, 7, 24)
    c.line([(px, py), (qx, qy)], ACT, 12)
    c.circ(px, py, 11, fill=ACT)
    c.rrect(20, 20, 800, 200, 18, fill=WHITE)
    for i, (word, col) in enumerate((('e: how far beside the middle of the lane', ACT), ('direction of the lane', SENSE), ('direction of the car; the angle between is θ', THINK))):
        c.circ(52, 56 + i * 58, 13, fill=col)
        c.text(80, 68 + i * 58, word, 37, INK)
    save(c, 'C9_G2_errors.png')


def frenet():
    H = 720
    c = Cv(W, H)
    c.text(24, 50, 'On the ground: x, y', 42, INK, True)
    c.text(660, 50, 'Along and across: s, d', 42, INK, True)
    clip(c, 0, 80, 600, 620, 18)
    c.rrect(0, 80, 600, 620, 0.1, fill=GRASS)
    f = lambda u: (40 + 520 * u, 600 - 330 * u ** 2 * (3 - 2 * u) - 60 * math.sin(3 * u))

    def off(u, d):
        x, y = f(u)
        x2, y2 = f(u + 1e-3)
        n = math.hypot(x2 - x, y2 - y)
        return x + (y2 - y) / n * d, y - (x2 - x) / n * d

    U = np.linspace(-0.1, 1.1, 120)
    c.line([off(u, 0) for u in U], KERB, 170)
    c.line([off(u, 0) for u in U], ROAD, 150)
    c.line([off(u, 0) for u in U], MARK, 4, 1, [18, 18])
    q = lambda t: 10 * t ** 3 - 15 * t ** 4 + 6 * t ** 5
    path = [(u, 45 - 90 * q(min(1, max(0, (u - 0.2) / 0.55)))) for u in np.linspace(0.04, 0.98, 90)]
    c.line([off(u, -d) for u, d in path], ACT, 9)
    unclip(c)
    c.rrect(650, 80, 590, 620, 18, fill=GRASS)
    c.rrect(650, 300, 590, 180, 0.1, fill=KERB)
    c.rrect(650, 315, 590, 150, 0.1, fill=ROAD)
    c.line([(650, 390), (1240, 390)], MARK, 4, 1, [18, 18])
    c.line([(650 + 590 * (u - 0.04) / 0.94, 390 + d) for u, d in path], ACT, 9)
    c.arrow(680, 560, 1200, 560, SENSE, 8, 26)
    c.text(940, 620, 's: metres along the lane', 40, SENSE, True, 'c')
    c.arrow(1195, 390, 1195, 200, THINK, 8, 26)
    c.text(1165, 180, 'd: metres to the left', 40, THINK, True, 'r')
    save(c, 'C9_G4_road_coordinates.png')


def modes():
    """two futures of a car at a fork; the average lies in the middle"""
    H = 680
    c = Cv(W, H, GRASS)
    v = View(c, 90, 420, 26)
    k = c.c
    main = [(-5, 0), (50, 0)]
    exit_ = [(8 + 30 * u, 9.0 * u ** 2 * (3 - 2 * u)) for u in np.linspace(0, 1, 40)] + [(50, 9.0)]
    v.line(main, ROAD, 118)
    v.line(exit_, ROAD, 112)
    v.line([(18, 0), (27, 0), (36, 0)], ROAD, 116)
    v.car(4, 0, 0, col=CARS[1])
    P1 = [(x, 0) for x in np.linspace(7, 38, 30)]
    P2 = [(8 + 30 * u, 9.0 * u ** 2 * (3 - 2 * u)) for u in np.linspace(0, 1, 40)]
    v.line(P1, SENSE, 13)
    v.line(P2, THINK, 9)
    mid = [(8 + 30 * u, 0.4 * 9.0 * u ** 2 * (3 - 2 * u)) for u in np.linspace(0, 1, 40)]  # 0.6 * 0 + 0.4 * 9 m
    v.line(mid, RED, 8, 1, [6, 18])
    for (x, y), word, col in (((39.3, -0.3), '60%', SENSE), ((39.3, 8.7), '40%', THINK)):
        px, py = v.p(x, y)
        c.text(px, py + 5, word, 46, WHITE, True)
    px, py = v.p(28.5, 5.0)
    c.text(24, 60, 'Two futures with a chance for each', 44, INK, True)
    c.text(24, 116, 'Dotted: the average. Nobody drives there.'.replace('Nobody drives', 'No car drives'), 40, RED, True)
    c.text(24, 640, 'A forecast needs several answers, not one answer in the middle.', 40, INK)
    save(c, 'C9_G6_two_futures.png')


def assume():
    """worst case of the distance rule"""
    H = 700
    c = Cv(W, H)
    c.text(24, 50, 'Both drive 50 km/h, 17.31 m apart. The worst case:', 42, INK, True)
    v = 50 / 3.6
    rows = [('The car ahead brakes with 8 m/s²', [(v * v / 16, INK, 'brakes 12.1 m')], 17.31), ('We: 0.5 s speeding up with 2 m/s², then braking with 5 m/s²', [(v * 0.5 + 0.25, ACT, '7.2 m'), ((v + 1) ** 2 / 10, INK, 'brakes 22.2 m')], 0)]
    for i, (word, parts, x0) in enumerate(rows):
        y = 90 + i * 260
        panel(c, 0, y, W, 240, '', '', INK)
        c.text(24, y + 48, word, 38, INK, True)
        X = lambda m: 130 + m * 34
        c.rrect(24, y + 100, W - 48, 70, 8, fill=ROAD)
        View(c, X(x0) + (0 if i == 0 else 0) - (0 if i else 0), y + 135, 20).car(-2.25 if i else 2.25, 0, col=CARS[1] if i == 0 else None, taxi=i == 1)
        a = x0
        for m, col, t in parts:
            c.rrect(X(a), y + 180, m * 34, 20, 4, fill=col)
            c.text((X(a) + X(a + m)) / 2, y + 228, t, 35, col, True, 'c')
            a += m
        View(c, X(a), y + 135, 20).car(-2.25 if i else 2.25, 0, col=CARS[1] if i == 0 else None, taxi=i == 1, a=0.45, brake=True)
    print('ahead', v * v / 16, 'we', v * 0.5 + 0.25, (v + 1) ** 2 / 10, 'needed', v * 0.5 + 0.25 + (v + 1) ** 2 / 10 - v * v / 16)
    c.text(24, 650, 'This is the limit: no room is left. Keep more distance than this.', 40, RED, True)
    save(c, 'C9_G7_worst_case.png')


def room():
    H = 720
    c = Cv(W, H)
    s = 230
    x0 = (W - 3.5 * s) / 2
    c.rrect(0, 90, W, 330, 14, fill=ROAD)
    for x in (x0, x0 + 3.5 * s):
        c.line([(x, 90), (x, 420)], MARK, 14, 1, [46, 30])
    clip(c, 0, 90, W, 330, 14)
    View(c, W / 2, 430, s).car(0, 0, math.pi / 2, taxi=True, length=4.5, width=2.1)
    unclip(c)
    c.text(W / 2, 56, 'A lane of 3.5 m, seen from above', 42, INK, True, 'c')
    a, b = x0, W / 2 - 1.05 * s
    for p, q in ((a, b), (W - b, W - a)):
        c.line([(p, 452), (q, 452)], ACT, 7)
        for u in (p, q):
            c.line([(u, 436), (u, 468)], ACT, 7)
        c.text((p + q) / 2, 512, '0.70 m', 42, ACT, True, 'c')
    c.line([(b, 452), (W - b, 452)], INK, 7)
    c.text(W / 2, 512, 'car with mirrors 2.1 m', 40, INK, True, 'c')
    parts = [('place 0.29 m (limit)', 0.29, SENSE), ('steering and others 0.41 m', 0.41, GRY)]
    x, k = 120, 1430
    c.text(24, 590, 'The 0.70 m on one side have to be shared:', 40, INK, True)
    for word, m, col in parts:
        c.rrect(x, 615, m * k - 6, 74, 10, fill=col)
        c.text(x + m * k / 2, 664, word, 37, WHITE, True, 'c')
        x += m * k
    save(c, 'C9_G8_room_in_the_lane.png')


def weights():
    """a rare case is played often, then it gets its small weight"""
    H = 700
    c = Cv(W, H)
    for i, (t, sub, n, w) in enumerate((('As on the road', '1 fast driver in 100', 2, ''), ('In the test', '1 fast driver in 20', 10, ''))):
        x = i * 640
        panel(c, x, 0, 600, 520, t, sub, SENSE if i == 0 else ACT, LT, 42)
        rng = random.Random(2)
        spots = list(range(200))
        rng.shuffle(spots)
        fast = set(spots[:n])
        for k in range(200):
            X, Y = x + 40 + (k % 20) * 27, 130 + (k // 20) * 38
            c.rrect(X, Y, 21, 30, 5, fill=ACT if k in fast else (0.70, 0.75, 0.79))
    c.text(24, 580, 'More fast drivers: the rare contact is found earlier.', 40, INK, True)
    c.text(24, 640, 'Each ride then counts with a weight: how likely it is on the', 38, INK)
    c.text(24, 684, 'road, divided by how likely it is in the test.', 38, INK)
    save(c, 'C9_G12_weights.png')


ALL = dict(slip=slip, errors=errors, frenet=frenet, modes=modes, assume=assume, room=room, weights=weights)
if __name__ == '__main__':
    for n in sys.argv[1:] or ALL:
        ALL[n]()
