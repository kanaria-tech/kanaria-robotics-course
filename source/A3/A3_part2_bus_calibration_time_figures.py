"""A3, part 2: a waiting CAN message, a line through many points, a robot that turns, a lost picture. All drawn or simulated in this file."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from A3_part1_plot import Plot, save_png
from A3_part2_model import *

do = do_(sys.argv[1:])

# FIGURE A3_part2_topic4_can_waits.gif
#        A3, part 2, "The most urgent message still waits" | topic A3.4 Buses and drivers
#        1 Mbit/s, frames of 135 bits (upper limit for 8 data bytes)
#        only this one: python3 A3/A3_part2_bus_calibration_time_figures.py wait
if do('wait'):
    W, H = 1240, 640
    L = can_bits(8)
    X = lambda us: 250 + us * 2.28
    rows = [('brake!', ACT, 25, L, 2 * L), ('motor speed', SENSE, 60, 2 * L, 3 * L), ('battery', GRY, 0, 0, L)]
    Yr = {'brake!': 150, 'motor speed': 260, 'battery': 370}

    def frame(t, final):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(24, 48, 'One wire, three devices. Who may send?', 34, INK, True)
        for us in range(0, 401, 100):
            c.line([(X(us), 92), (X(us), 536)], LINE, 2)
            c.text(X(us), 572, f'{us}', 29, GRY, False, 'c')
        c.text(1216, 612, 'microseconds', 29, GRY, False, 'r')
        for n, col, ready, a, b in rows:
            y = Yr[n]
            c.text(24, y + 12, n, 34, INK if col == GRY else col, True)
            if t >= ready:
                e = min(t, a)
                if e > ready:
                    c.rrect(X(ready), y - 26, X(e) - X(ready), 52, 4, stroke=col, lw=4)
                    if e - ready > 60:
                        c.text((X(ready) + X(e)) / 2, y + 11, 'waits', 31, INK if col == GRY else col, True, 'c')
                c.circ(X(ready), y, 10, fill=col)
            if t > a:
                e = min(t, b)
                c.rrect(X(a), y - 30, X(e) - X(a) - 2, 60, 6, fill=col)
                c.rrect(X(a), 456, X(e) - X(a) - 2, 60, 6, fill=col)
                if e - a > 75:
                    c.text((X(a) + X(e)) / 2, y + 11, 'sends', 31, WHITE, True, 'c')
                    c.text((X(a) + X(e)) / 2, 497, n, 31, WHITE, True, 'c')
        c.text(24, 498, 'on the wire', 34, INK, True)
        c.line([(X(min(t, 405)), 92), (X(min(t, 405)), 536)], INK, 3, 0.6)
        if t >= 25 and t < L:
            c.text(24, 612, 'The brake is ready, but a frame that has started is never cut off.', 32, ACT, True)
        elif t >= L and (t < 2 * L or final):
            c.text(24, 612, f'Now the wire is free. The smaller number goes first.' if not final else f'The brake waited {L-25} µs. {L} µs is the longest possible wait.', 32, ACT, True)
        elif t >= 2 * L:
            c.text(24, 612, 'Then the next one.', 32, SENSE, True)
        return c.arr()

    end = frame(405, True)
    fr = [end] * 40 + [frame(t, False) for t in np.arange(0, 406, 4.5)] + [end] * 10
    write_gif(fr, GIF + 'A3_part2_topic4_can_waits.gif', 13, 64, dither='none')

# FIGURE A3_part2_topic5_many_points.png
#        A3, part 2, "More points show whether it is a line" | topic A3.5 Calibration
#        simulation: means of 1,000 values at eleven known distances; the sensor has an offset, a scale and a small bend
#        only this one: python3 A3/A3_part2_bus_calibration_time_figures.py line
if do('line'):
    r = np.random.default_rng(4)
    d = np.linspace(0.25, 2.75, 11)
    show = 1000 * d * 1.01 + 35 + 9 * (1 - ((d - 1.5) / 1.25) ** 2) + r.normal(size=11) * 15 / math.sqrt(1000)
    s1, b1 = np.polyfit(1000 * d, show, 1)
    rest = show - (s1 * 1000 * d + b1)
    print('line: scale', round(s1, 4), 'offset', round(b1, 1), 'rest mm', rest.round(1).tolist())
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, 610, H - 2, 18, fill=LT)
    c.rrect(630, 1, 609, H - 2, 18, fill=LT)
    c.text(24, 48, 'What the sensor shows', 34, INK, True)
    c.text(654, 48, 'What is left without the line', 34, INK, True)
    P = Plot(c, (96, 110, 480, 460), (0, 3), (0, 3000))
    P.axes((0, 1, 2, 3), (0, 1000, 2000, 3000), 'true distance (m)', 'mm', fy=lambda v: f'{v:,}')
    P.curve([0, 3], [b1, b1 + 3000 * s1], ACT, 5)
    [c.circ(P.X(a), P.Y(b), 10, fill=SENSE) for a, b in zip(d, show)]
    Q = Plot(c, (720, 110, 480, 460), (0, 3), (-10, 10))
    Q.axes((0, 1, 2, 3), (-10, -5, 0, 5, 10), 'true distance (m)', 'mm', fy=lambda v: f'{v:+d}' if v else '0')
    c.line([(Q.X(0), Q.Y(0)), (Q.X(3), Q.Y(0))], ACT, 5)
    for a, b in zip(d, rest):
        c.line([(Q.X(a), Q.Y(0)), (Q.X(a), Q.Y(b))], SENSE, 4)
        c.circ(Q.X(a), Q.Y(b), 10, fill=SENSE)
    c.text(24, 676, 'looks perfect', 32, GRN, True)
    c.text(654, 676, 'a hill: not only a line', 32, ACT, True)
    save_png(c, AS + 'A3_part2_topic5_many_points.png')

# FIGURE A3_part2_topic6_turning.png
#        A3, part 2, "Turning is worse than driving" | topic A3.6 Time synchronisation
#        the robot turns with 90 degrees per second, and the scan is 0.1 s old: everything is drawn 9 degrees too far
#        only this one: python3 A3/A3_part2_bus_calibration_time_figures.py turn
if do('turn'):
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    S = 186
    o = (110, 520)
    X = lambda p: (o[0] + S * p[0], o[1] - S * p[1])
    walls = [((0.2, -0.9), (5.4, -0.9)), ((5.4, -0.9), (5.4, 0.35)), ((3.0, 0.62), (3.0, 1.1)), ((1.0, 1.1), (1.4, 1.1))]
    a = math.radians(9)
    pts = []
    for p, q in walls:
        n = int(math.dist(p, q) / 0.09)
        pts += [(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n) for k in range(n + 1)]
    for p in pts:
        c.circ(*X(p), 6, fill=SENSE)
    for p in pts:
        q = rot(p, a)
        if X(q)[0] < 1225 and X(q)[1] < 735:
            c.circ(*X(q), 6, fill=ACT)
    for d in (1, 3, 5):
        arc(c, o, S * d, 0, a, INK, 6)
        m = X((d * c_(a / 2), d * s_(a / 2)))
        e = 100 * d * a
        up = 78 if d == 1 else 0
        c.rrect(m[0] - 138 + up, m[1] - 24 - up, 122, 46, 8, fill=WHITE)
        c.text(m[0] - 77 + up, m[1] + 12 - up, f'{e:.0f} cm', 36, INK, True, 'c')
        c.text(X((d, 0))[0] - (56 if d == 5 else 0), o[1] + (-14 if d == 5 else 40), f'{d} m', 30, GRY, False, 'c')
    c.line([o, X((5.9, 0))], GRY, 2.5, 1, [10, 9])
    c.line([o, X(rot((5.9, 0), a))], GRY, 2.5, 1, [10, 9])
    c.bot(*o, 0, 46)
    arc(c, o, 78, 0.5, 1.5, INK, 6)
    c.text(24, 48, 'Robot turns left, 90° per second. The scan is 0.1 seconds old.', 33, INK, True)
    c.circ(40, 100, 11, fill=SENSE)
    c.text(62, 111, 'where the walls are', 32, SENSE, True)
    c.circ(400, 100, 11, fill=ACT)
    c.text(422, 111, 'where the robot draws them', 32, ACT, True)
    save_png(c, AS + 'A3_part2_topic6_turning.png')

# FIGURE A3_part2_topic6_lost_picture.png
#        A3, part 2, "One lost picture on Mars" | topic A3.6 Time synchronisation
#        our own sketch of what NASA describes in words: after one lost picture all later pictures carried wrong time stamps
#        only this one: python3 A3/A3_part2_bus_calibration_time_figures.py mars
if do('mars'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 50, 'Each picture carries the time at which it was taken', 34, INK, True)
    r = np.random.default_rng(2)
    n = 7
    X = lambda i: 190 + i * 160
    stones = [(r.uniform(-300, 1100), r.uniform(-44, 44), r.uniform(5, 13)) for _ in range(120)]
    for i in range(n):
        x, lost = X(i), i == 3
        if lost:
            c.rrect(x - 62, 110, 124, 110, 8, stroke=ACT, lw=5)
            c.line([(x - 40, 132), (x + 40, 198)], ACT, 8)
            c.line([(x + 40, 132), (x - 40, 198)], ACT, 8)
            c.text(x, 268, 'lost', 34, ACT, True, 'c')
            continue
        c.rrect(x - 62, 110, 124, 110, 8, fill=(0.80, 0.55, 0.40))
        k = c.c
        k.save()
        k.rectangle(x - 62, 110, 124, 110)
        k.clip()
        for sx, sy, q in stones:
            c.circ(x + sx - 34 * i, 165 + sy, q, fill=(0.55, 0.33, 0.23))
        k.restore()
        ok = i < 3
        col = GRN if ok else ACT
        c.line([(x, 226), (x, 300)], col, 5)
        c.rrect(x - 66, 304, 132, 66, 8, fill=WHITE, stroke=col, lw=5)
        c.text(x, 348, 'right' if ok else 'wrong', 36, col, True, 'c')
    c.text(24, 172, 'picture', 31, INK, True)
    c.text(24, 346, 'stamp', 31, INK, True)
    c.arrow(130, 420, 1190, 420, GRY, 4, 18)
    c.text(1190, 462, '30 pictures per second', 31, GRY, False, 'r')
    c.text(24, 520, 'From here on the flight computer compares each picture with the wrong moment.', 32, ACT, True)
    save_png(c, AS + 'A3_part2_topic6_lost_picture.png')

# FIGURE A3_part2_topic6_between.png
#        A3, part 2, "Better: calculate the value between two" | topic A3.6 Time synchronisation
#        only this one: python3 A3/A3_part2_bus_calibration_time_figures.py between
if do('between'):
    W, H = 1240, 430
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    P = Plot(c, (190, 60, 960, 270), (0.295, 0.315), (2.398, 2.407))
    P.axes((0.30, 0.304, 0.31), (2.400, 2.402, 2.405), 'time (s)', 'driven (m)', fx=lambda v: f'{v:.3f}', fy=lambda v: f'{v:.3f}')
    c.line([P.P((0.295, 2.3975)), P.P((0.315, 2.4075))], GRY, 4, 1, [12, 9])
    for t_, x_ in ((0.30, 2.400), (0.31, 2.405)):
        c.circ(*P.P((t_, x_)), 15, fill=ACT)
    c.line([(P.X(0.304), P.Y(2.402)), (P.X(0.304), 330)], THINK, 5)
    c.line([(190, P.Y(2.402)), (P.X(0.304), P.Y(2.402))], THINK, 5)
    c.circ(*P.P((0.304, 2.402)), 15, fill=WHITE, stroke=THINK, w=6)
    c.text(P.X(0.304) + 24, P.Y(2.402) + 44, 'the picture', 32, THINK, True)
    c.text(P.X(0.31) + 24, P.Y(2.405) + 36, 'wheels', 32, ACT, True)
    save_png(c, AS + 'A3_part2_topic6_between.png')
