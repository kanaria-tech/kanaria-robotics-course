import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
import sys

import cv2
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
load = lambda n: json.load(open(ROOT + '/C1/' + n)) if os.path.exists(ROOT + '/C1/' + n) else {}
M, WIFI, RUNS = load('C1_part2_measurements.json'), load('C1_part2_measurements_wifi.json'), load('C1_part2_bad_radio_many_runs.json')
W = 1240
AMD = (0.62, 0.40, 0.03)  # dark amber for text
BROWN = (0.62, 0.42, 0.25)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name, c.w, 'x', c.h)


def page(H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def cart(c, x, y, s=1.0, col=ACT):
    c.rrect(x - 46 * s, y - 30 * s, 92 * s, 30 * s, 7 * s, fill=col)
    c.circ(x - 26 * s, y, 12 * s, fill=INK)
    c.circ(x + 26 * s, y, 12 * s, fill=INK)
    c.rrect(x + 6 * s, y - 46 * s, 26 * s, 16 * s, 4 * s, fill=SENSE)


def laptop(c, x, y, s=1.0, col=THINK):
    c.rrect(x - 46 * s, y - 62 * s, 92 * s, 58 * s, 6 * s, fill=INK)
    c.rrect(x - 40 * s, y - 56 * s, 80 * s, 46 * s, 4 * s, fill=col)
    c.rrect(x - 58 * s, y - 4 * s, 116 * s, 10 * s, 4 * s, fill=INK)


def waves(c, x, y, col=GRY, s=1.0, up=True, n=3, lw=5):
    for i in range(n):
        r = (20 + 18 * i) * s
        arc(c, (x, y), r, (0.25 if up else -0.75) * pi, (0.75 if up else -0.25) * pi, col, lw)


def check(c, x, y, ok, s=1.0):
    col = GRN if ok else ACT
    if ok:
        c.line([(x - 12 * s, y), (x - 3 * s, y + 10 * s), (x + 14 * s, y - 12 * s)], col, 7 * s)
    else:
        c.line([(x - 11 * s, y - 11 * s), (x + 11 * s, y + 11 * s)], col, 7 * s)
        c.line([(x - 11 * s, y + 11 * s), (x + 11 * s, y - 11 * s)], col, 7 * s)


# FIGURE C1_part2_opening_desk_building.png
#        C1, part 2, "On the desk it works. In the building it stops." | Opening
if do('desk'):
    H = 620
    c = Cv(W, H)
    panel(c, 0, 470, H, 'On the desk', 'one computer, one cable', GRN)
    c.rrect(50, 430, 370, 18, 5, fill=BROWN)
    [c.rrect(x, 448, 16, 118, 3, fill=BROWN) for x in (80, 374)]
    laptop(c, 140, 424, 1.25)
    cart(c, 325, 414, 1.35)
    c.line([(212, 418), (236, 400), (262, 398)], INK, 5)
    for i, t in enumerate(('radio: not needed', 'clocks: only one')):
        check(c, 44, 156 + i * 46, True)
        c.text(70, 166 + i * 46, t, 31, INK)
    c.text(235, 540, 'works', 40, GRN, True, 'c')
    x0 = 490
    panel(c, x0, 750, H, 'In the building', 'three computers, radio, two walls', ACT)
    wall = (0.72, 0.76, 0.79)
    c.rrect(x0 + 24, 560, 700, 14, 3, fill=wall)
    c.rrect(x0 + 24, 118, 700, 12, 3, fill=wall)
    for x in (x0 + 238, x0 + 480):
        c.rrect(x, 130, 14, 430, 2, fill=wall)
    laptop(c, x0 + 128, 500, 1.35)
    c.rrect(x0 + 74, 508, 110, 52, 4, fill=BROWN)
    c.text(x0 + 128, 392, 'laptop', 30, THINK, True, 'c')
    c.rrect(x0 + 312, 130, 100, 20, 6, fill=INK)
    waves(c, x0 + 362, 152, SENSE, 1.0, up=False)
    c.text(x0 + 362, 246, 'Wi-Fi', 30, SENSE, True, 'c')
    c.rrect(x0 + 306, 470, 110, 90, 8, fill=GRY)
    [c.rrect(x0 + 318, 482 + 24 * i, 86, 14, 3, fill=(0.35, 0.44, 0.51)) for i in range(3)]
    c.text(x0 + 362, 452, 'server', 30, GRY, True, 'c')
    cart(c, x0 + 612, 548, 1.45)
    c.line([(x0 + 430, 172), (x0 + 560, 330)], SENSE, 5, 0.9, [12, 14])
    c.line([(x0 + 574, 348), (x0 + 604, 420)], ACT, 5, 0.9, [5, 20])
    c.line([(x0 + 296, 186), (x0 + 176, 400)], SENSE, 5, 0.9, [12, 14])
    c.text(x0 + 612, 446, '?', 74, ACT, True, 'c')
    c.text(x0 + 612, 250, 'late', 34, ACT, True, 'c')
    c.text(x0 + 640, 300, 'or lost', 34, ACT, True, 'c')
    save(c, 'C1_part2_opening_desk_building.png')

# FIGURE C1_part2_opening_wifi.png
#        C1, part 2, "The same small packet, by radio" | Opening, measured
if do('wifi'):
    H = 640
    c = page(H)
    X = lambda t: 118 + t * 7.2
    Y = lambda a: 556 - a * 1.02
    c.text(28, 46, 'There and back, in milliseconds', 34, INK, True)
    for a in range(0, 401, 100):
        c.line([(X(0), Y(a)), (X(150), Y(a))], LINE, 2)
        c.text(104, Y(a) + 10, str(a), 30, GRY, False, 'r')
    for t in range(0, 151, 30):
        c.text(X(t), 600, f'{t} s', 30, GRY, False, 'c')
    for i, a in WIFI['round_trip_ms']:
        c.circ(X(i / 10), Y(a), 5.5, fill=ACT, a=0.75)
    for i, a in WIFI['same_computer']['round_trip_ms']:
        c.circ(X(i / 10), Y(a), 3.2, fill=GRN)
    c.circ(40, 90, 9, fill=ACT)
    c.text(62, 100, 'laptop to the Wi-Fi router', 32, ACT, True)
    c.circ(520, 90, 9, fill=GRN)
    c.text(542, 100, 'inside the laptop: the line at the bottom', 32, GRN, True)
    save(c, 'C1_part2_opening_wifi.png')

# FIGURE C1_part2_topic4_silence.png
#        C1, part 2, "When the commands stop, the wheels stop" | topic C1.4, measured
if do('silence'):
    H = 560
    c = page(H)
    R = M['control']['ms from the last command to standing wheels']
    a, b = min(R), max(R)
    X = lambda ms: 500 + ms * 0.98
    c.text(28, 48, 'Left wheel, 2.5 rad/s ordered. Then the sender dies.', 34, INK, True)
    c.text(28, 142, 'commands', 32, THINK, True)
    c.text(28, 176, '20 per second', 29, GRY)
    for k in range(6):
        c.circ(X(-262 + 50 * k), 144, 11, fill=THINK)
    c.text(X(24), 154, 'silence', 32, ACT, True)
    c.text(28, 280, 'wheel', 32, ACT, True)
    c.text(28, 314, 'speed', 29, GRY)
    c.line([(X(-290), 372), (X(720), 372)], LINE, 4)
    c.rrect(X(-290), 232, X(b) - X(-290), 140, 6, fill=ACT, a=0.25)
    c.line([(X(-290), 232), (X((a + b) / 2), 232), (X((a + b) / 2), 372), (X(720), 372)], ACT, 7)
    c.line([(X(0), 100), (X(0), 470)], INK, 4, 1, [10, 10])
    c.line([(X(b), 210), (X(b), 470)], INK, 4, 1, [10, 10])
    c.arrow(X(230), 432, X(6), 432, INK, 5, 20)
    c.arrow(X(300), 432, X(b - 6), 432, INK, 5, 20)
    c.text(X(b / 2), 470, f'{a} to {b} ms, 20 times', 32, INK, True, 'c')
    c.text(28, 530, f'Driven in this time: {0.2 * b / 10:.0f} cm at 0.2 m/s, {1.0 * b / 10:.0f} cm at 1 m/s', 34, INK, True)
    save(c, 'C1_part2_topic4_silence.png')

# FIGURE C1_part2_topic4_late.png
#        C1, part 2, "The latest round decides, not the usual one" | topic C1.4, measured
if do('late'):
    H = 600
    c = page(H)
    L = M['loop']['normal']
    c.text(28, 46, 'How late does a round start? (milliseconds)', 34, INK, True)
    Y = lambda ms: 500 - ms * SC
    N = sorted((int(k), v / 1000) for k, v in L['worst_of_the_first_n_rounds_us'].items())
    top = N[-1][1]
    SC = 370 / max(10.5, top)
    step = 2 if top < 14 else 5 if top < 30 else 10
    for a in range(0, int(max(10.5, top)) + 1, step):
        c.line([(110, Y(a)), (1200, Y(a))], LINE, 2)
        c.text(96, Y(a) + 10, str(a), 30, GRY, False, 'r')
    c.line([(110, Y(10)), (1200, Y(10))], INK, 4, 1, [12, 12])
    c.text(118, Y(10) - 14, 'the next round is due', 30, INK, True)
    names = ['1 second', '10 seconds', '100 seconds', '1,000 seconds']
    xs = [316 + 232 * i for i in range(4)]
    c.rrect(150, Y(L['median_us'] / 1000), 90, 500 - Y(L['median_us'] / 1000), 6, fill=SENSE)
    c.text(195, Y(L['median_us'] / 1000) - 14, f"{L['median_us'] / 1000:.1f}", 34, SENSE, True, 'c')
    c.text(195, 540, 'usual', 31, SENSE, True, 'c')
    c.text(195, 574, 'median', 28, GRY, False, 'c')
    for (n, v), x, t in zip(N, xs, names):
        c.rrect(x + 35, Y(v), 110, 500 - Y(v), 6, fill=ACT)
        c.text(x + 90, Y(v) + 44, f'{v:.1f}', 36, WHITE, True, 'c')
        c.text(x + 90, 540, t, 31, INK, True, 'c')
        c.text(x + 90, 574, f'worst of {n:,}', 28, GRY, False, 'c')
    save(c, 'C1_part2_topic4_late.png')

# FIGURE C1_part2_topic5_datagrams.png
#        C1, part 2, "More programs, more talk" | topic C1.5, measured
if do('datagrams'):
    H = 600
    c = page(H)
    q = M['discovery']
    c.text(28, 46, 'Small packets on the network in the first 12 seconds', 34, INK, True)
    top = q['16']['minus_quiet']
    for i, n in enumerate(('2', '4', '8', '16')):
        x = 60 + i * 295
        v = q[n]['minus_quiet']
        h = 360 * v / top
        c.rrect(x + 40, 480 - h, 160, h, 8, fill=ACT)
        c.text(x + 120, 480 - h - 16, f'{round(v, -1 if v < 1000 else -2):,}', 40, ACT, True, 'c')
        c.text(x + 120, 524, f'{n} programs', 34, INK, True, 'c')
        c.text(x + 120, 566, f"{q[n]['pairs']} pair{'s' if q[n]['pairs'] > 1 else ''}", 31, GRY, False, 'c')
    c.line([(40, 480), (1200, 480)], INK, 4)
    save(c, 'C1_part2_topic5_datagrams.png')

# FIGURE C1_part2_topic5_whole_pictures.png
#        C1, part 2, "Calculated and measured" | topic C1.5
if do('whole'):
    H = 640
    c = page(H)
    c.text(28, 46, 'Messages that arrive whole, best effort', 34, INK, True)
    lx = lambda p: 130 + (math.log10(p) + 2) * 300  # 0.01% .. 20%
    Y = lambda s: 540 - s * 430
    for s in (0, 0.25, 0.5, 0.75, 1):
        c.line([(lx(0.01), Y(s)), (lx(25), Y(s))], LINE, 2)
        c.text(116, Y(s) + 10, f'{100 * s:.0f}%', 30, GRY, False, 'r')
    for p, t in ((0.01, '0.01%'), (0.1, '0.1%'), (1, '1%'), (10, '10%')):
        c.text(lx(p), 584, t, 30, GRY, False, 'c')
    c.text(lx(25), 622, 'share of the pieces that get lost', 30, GRY, False, 'r')
    S = (('scan', 2, SENSE, 'scan: 2 pieces', 740, 110), ('jpeg', 45, AMB, 'small picture: 45 pieces', 690, 222), ('raw', 686, ACT, 'raw picture: 686 pieces', 218, 440))
    for name, n, col, t, tx, ty in S:
        c.line([(lx(10 ** (e / 50)), Y((1 - 10 ** (e / 50) / 100) ** n)) for e in range(-100, 70)], col, 7)
        for k, r in M['loss'].items():
            a, b, p = k.split(', ')
            if a == name and b == 'best effort' and p != '0%':
                c.circ(lx(float(p[:-1])), Y(r['arrived'] / r['sent']), 13, fill=col, stroke=INK, w=4)
    c.text(lx(1.6), Y(1.03), S[0][3], 32, SENSE, True)
    c.text(lx(2.6), Y(0.44), S[1][3], 32, AMD, True)
    c.text(lx(0.0115), Y(0.36), 'raw picture:', 32, ACT, True)
    c.text(lx(0.0115), Y(0.27), '686 pieces', 32, ACT, True)
    c.circ(lx(0.0115) + 14, Y(0.1) - 10, 13, fill=WHITE, stroke=INK, w=4)
    c.text(lx(0.0115) + 40, Y(0.1), 'measured', 30, INK, True)
    save(c, 'C1_part2_topic5_whole_pictures.png')

# FIGURE C1_part2_topic5_age.png
#        C1, part 2, "On one computer, messages are fast" | topic C1.5 and C1.G12, measured
if do('age5'):
    H = 660
    c = page(H)
    c.text(28, 46, 'Age at arrival on one computer, in milliseconds', 34, INK, True)
    lx = lambda v: 330 + (math.log10(v) + 0.7) * 290
    for v in (0.2, 0.5, 1, 2, 5, 10, 20, 50, 100):
        c.line([(lx(v), 74), (lx(v), 600)], LINE, 2)
        c.text(lx(v), 638, f'{v:g}', 29, GRY, False, 'c')
    names = {'1000': '1 kB', '100000': '100 kB', '921600': '0.92 MB', '2764800': '2.76 MB'}
    cols = (('rmw_fastrtps_cpp', SENSE, 'Fast DDS'), ('rmw_cyclonedds_cpp', THINK, 'Cyclone DDS'), ('rmw_zenoh_cpp', AMB, 'Zenoh'))
    for i, (s, t) in enumerate(names.items()):
        y = 96 + i * 128
        if i % 2 == 0:
            c.rrect(12, y - 14, W - 24, 124, 8, fill=WHITE, a=0.6)
        c.text(28, y + 58, t, 34, INK, True)
        for j, (r, col, n) in enumerate(cols):
            q, yy = M['age'][r][s], y + 14 + j * 36
            c.text(306, yy + 10, n, 27, col if col != AMB else AMD, True, 'r')
            if not q['arrived']:
                c.text(lx(0.24), yy + 11, 'nothing arrived: 0 of 400', 29, ACT, True)
                continue
            c.line([(lx(q['median_ms']), yy), (lx(q['worst_ms']), yy)], col, 6)
            c.circ(lx(q['median_ms']), yy, 11, fill=col)
            c.line([(lx(q['worst_ms']), yy - 12), (lx(q['worst_ms']), yy + 12)], col, 7)
    save(c, 'C1_part2_topic5_age.png')

# FIGURE C1_part2_topic5_repeat.png
#        C1, part 2, "Best effort leaves holes, reliable makes late messages" | topic C1.5, measured
if do('repeat'):
    H = 640
    c = Cv(W, H)
    p = '20%'
    for r, (k, col, t) in enumerate((('best effort', SENSE, 'best effort'), ('reliable', THINK, 'reliable'))):
        q = M['loss'][f'scan, {k}, {p}']
        y = r * 326
        c.rrect(1, y + 1, W - 2, 312, 18, fill=LT)
        c.text(28, y + 44, t, 34, col, True)
        c.text(1212, y + 44, f"{q['arrived']} of {q['sent']} arrive, the oldest is {q['worst_ms']:.0f} ms old", 32, INK, True, 'r')
        X = lambda i: 110 + i * 3.62
        Y = lambda a: y + 268 - a * 0.265
        for a in (0, 250, 500, 750):
            c.line([(X(0), Y(a)), (X(300), Y(a))], LINE, 2)
            c.text(98, Y(a) + 10, str(a), 28, GRY, False, 'r')
        have = dict(q['ages'])
        for i in range(300):
            if i in have:
                c.line([(X(i), Y(0)), (X(i), Y(max(have[i], 6)))], col, 2.6)
            else:
                c.line([(X(i), Y(0) + 6), (X(i), Y(0) + 24)], ACT, 2.6)
        if r == 0:
            c.text(120, y + 120, 'orange marks: lost scans', 30, ACT, True)
        else:
            c.text(120, y + 112, 'age in milliseconds, scan by scan', 30, GRY, True)
    save(c, 'C1_part2_topic5_repeat.png')

# FIGURE C1_part2_topic5_clocks.png
#        C1, part 2, "Two computers, two clocks" | topic C1.5
if do('clocks'):
    H = 580
    c = page(H)
    cart(c, 130, 150, 1.7)
    laptop(c, 1110, 160, 1.5)
    c.text(230, 96, 'robot', 32, ACT, True)
    c.text(1010, 96, 'laser computer', 32, THINK, True, 'r')
    for x, t, col in ((230, '10:00:00.00', ACT), (770, '10:00:00.20', THINK)):
        c.rrect(x, 112, 240, 62, 10, fill=INK)
        c.text(x + 120, 155, t, 36, WHITE, True, 'c')
    c.text(620, 156, '0.2 s apart', 33, AMD, True, 'c')
    X = lambda s: 200 + s * 760
    c.line([(X(0) - 40, 330), (X(1.32), 330)], LINE, 6)
    for i in range(11):
        c.circ(X(i * 0.1), 330, 12, fill=ACT)
    c.text(X(0) - 40, 286, 'places of the robot, one entry every 0.1 s', 31, ACT, True)
    c.text(X(1.0), 384, 'newest', 30, ACT, True, 'c')
    c.line([(X(1.19), 262), (X(1.19), 352)], THINK, 7)
    c.text(X(1.19) + 14, 286, 'scan', 32, THINK, True)
    c.arrow(X(1.17), 330, X(1.03), 330, INK, 4, 16)
    c.rrect(28, 420, W - 56, 132, 12, fill=INK)
    c.c.select_font_face('Courier New', 0, 1)
    c.text(52, 466, 'Lookup would require extrapolation into the future.', 31, (1.0, 0.61, 0.49), True)
    c.text(52, 508, 'Requested time 101.19, latest data at 101.00', 31, WHITE, True)
    c.text(52, 540, 'answer of tf2, shortened', 27, (0.66, 0.71, 0.75))
    save(c, 'C1_part2_topic5_clocks.png')

# FIGURE C1_part2_topic6_memory.png
#        C1, part 2, "How much memory does a chip have?" | topic C1.6
if do('memory'):
    H = 560
    c = page(H)
    c.text(28, 46, 'Working memory (RAM). Each step to the right is ten times more.', 33, INK, True)
    lx = lambda kb: 420 + (math.log10(kb) - 1.6) * 128
    R = [('Raspberry Pi Pico', 264, '264 kB', ACT), ('ESP32', 520, '520 kB', ACT), ('Arduino Portenta H7', 8000, '8 MB', ACT), ('a Python node of ROS 2', 1024 * sorted(M['cost']['Python node']['memory_mb'])[5], f"{sorted(M['cost']['Python node']['memory_mb'])[5]:.0f} MB, measured", SENSE), ('robot computer', 16e6, '16 GB, for example', THINK)]
    for kb in (100, 1e3, 1e4, 1e5, 1e6, 1e7):
        c.line([(lx(kb), 80), (lx(kb), 530)], LINE, 2)
    for i, (n, kb, t, col) in enumerate(R):
        y = 92 + i * 88
        c.text(396, y + 44, n, 32, INK, True, 'r')
        c.rrect(420, y, lx(kb) - 420, 64, 8, fill=col)
        c.text(lx(kb) + 14, y + 44, t, 32, col, True) if kb < 1e7 else c.text(lx(kb) - 16, y + 44, t, 32, WHITE, True, 'r')
    save(c, 'C1_part2_topic6_memory.png')

# FIGURE C1_part2_topic7_replay.png
#        C1, part 2, "An old recording as a test" | topic C1.7
if do('replay7'):
    H = 520
    c = page(H)
    B = [('recording', 'of a real drive', GRY, 28), ('new program', 'the one you changed', THINK, 440), ('question', 'answered by a program', INK, 852)]
    for t, u, col, x in B:
        nd(c, x, 60, 360, 112, t, col, u, 36)
    c.arrow(394, 116, 434, 116, INK, 6, 20)
    c.arrow(806, 116, 846, 116, INK, 6, 20)
    c.text(28, 236, 'A distance of the drive, seen again', 32, GRY, True)
    X = lambda d: 70 + d * 330
    c.line([(X(0), 330), (X(3.25), 330)], LINE, 8)
    c.rrect(X(3.25), 262, 40, 82, 4, fill=BROWN)
    c.line([(X(2.65), 268), (X(2.65), 392)], ACT, 5, 1, [10, 10])
    c.text(X(2.65), 430, '0.6 m before the box', 32, ACT, True, 'c')
    cart(c, X(2.25), 318, 1.4)
    c.text(28, 490, 'Does the new program order “stop” from this line on?', 34, INK, True)
    c.text(X(0.95), 300, 'the recorded robot drives on', 30, GRY, False, 'c')
    save(c, 'C1_part2_topic7_replay.png')

# FIGURE C1_part2_topic8_cost.png
#        C1, part 2, "What does ROS 2 cost?" | topic C1.8, measured
if do('cost'):
    H = 520
    c = Cv(W, H)
    q = M['cost']
    med = lambda v: sorted(v)[len(v) // 2]
    R = [('Python without ROS', GRY), ('C++ node', SENSE), ('Python node', THINK)]
    P2 = (('Memory of one small program', 'megabytes', 'memory_mb', 'MB', '{:.0f}', R), ('Start until the first message', 'seconds', 'first_message_after_s', 's', '{:.2f}', [R[0], R[2]]))
    for p, (t, u, key, unit, f, rows) in enumerate(P2):
        x = p * 630
        panel(c, x, 610, H, t, u)
        top = max(med(q[n][key]) for n, _ in rows)
        for i, (n, col) in enumerate(rows):
            v = med(q[n][key])
            y = 124 + i * 128
            c.text(x + 28, y + 26, n, 31, col, True)
            c.rrect(x + 28, y + 42, max(6, 400 * v / top), 52, 7, fill=col)
            c.text(x + 28 + max(6, 400 * v / top) + 14, y + 82, f.format(v) + ' ' + unit, 36, INK, True)
    save(c, 'C1_part2_topic8_cost.png')

# FIGURE C1_part2_topic8_proof.png
#        C1, part 2, "Silence means: the computer is gone" | topic C1.8
if do('proof'):
    H = 560
    c = page(H)
    X = lambda t: 330 + t * 235
    c.text(28, 48, 'A computer steers a drone', 34, INK, True)
    c.text(28, 142, 'computer', 32, THINK, True)
    c.text(28, 176, 'sign of life', 29, GRY)
    for k in range(8):
        c.circ(X(-0.05 + 0.2 * k), 142, 12, fill=THINK)
    c.line([(X(1.55), 98), (X(1.55), 470)], ACT, 4, 1, [10, 10])
    c.text(X(1.6), 152, 'the computer dies', 32, ACT, True)
    c.text(28, 290, 'autopilot', 32, SENSE, True)
    c.text(28, 324, 'its state', 29, GRY)
    c.rrect(X(-0.1), 250, X(2.55) - X(-0.1), 84, 8, fill=THINK)
    c.text((X(-0.1) + X(2.55)) / 2, 303, 'follows the computer', 32, WHITE, True, 'c')
    c.rrect(X(2.55) + 6, 250, X(3.8) - X(2.55) - 6, 84, 8, fill=GRN)
    c.text((X(2.55) + X(3.8)) / 2, 288, 'your setting:', 30, WHITE, True, 'c')
    c.text((X(2.55) + X(3.8)) / 2, 320, 'hold, land, return', 28, WHITE, True, 'c')
    c.arrow(X(2.0), 388, X(1.58), 388, INK, 5, 18)
    c.arrow(X(2.1), 388, X(2.52), 388, INK, 5, 18)
    c.text(X(2.05), 430, 'time limit', 32, INK, True, 'c')
    c.text(28, 526, 'The autopilot acts on its own, as you have set it before the flight.', 34, INK, True)
    save(c, 'C1_part2_topic8_proof.png')

# FIGURE C1_part2_simulation_many_runs.png
#        C1, part 2, "The same experiments, 200 times" | Simulation, own Python copy of the exercise
if do('runs'):
    H = 640
    c = page(H)
    c.text(28, 46, 'Runs that reach the green line, out of 200', 34, INK, True)
    X = lambda p: 130 + p * 1480
    Y = lambda n: 540 - n * 2.1
    for n in (0, 50, 100, 150, 200):
        c.line([(X(0), Y(n)), (X(0.7), Y(n))], LINE, 2)
        c.text(116, Y(n) + 10, str(n), 30, GRY, False, 'r')
    for p in range(0, 8):
        c.text(X(p / 10), 584, f'{10 * p}%', 30, GRY, False, 'c')
    c.text(X(0.7), 622, 'packets that get lost', 30, GRY, False, 'r')
    for name, col in (('reliable, depth 100', ACT), ('reliable, depth 1', AMB), ('best effort', GRN)):
        q = [(float(k.rsplit(', ', 1)[1]), v['arrived']) for k, v in RUNS.items() if k.rsplit(', ', 1)[0] == name]
        c.line([(X(a), Y(b)) for a, b in q], col, 7)
        [c.circ(X(a), Y(b), 11, fill=col) for a, b in q]
    c.text(X(0.47), Y(158), 'best effort', 34, GRN, True)
    c.text(X(0.4), Y(92), 'reliable, queue 1', 34, AMD, True)
    c.text(X(0.215), Y(108), 'reliable,', 34, ACT, True, 'r')
    c.text(X(0.215), Y(90), 'queue 100', 34, ACT, True, 'r')
    save(c, 'C1_part2_simulation_many_runs.png')

N2 = load('C1_part2_numbers.json')

# FIGURE C1_part2_G9_priority.png
#        C1, part 2, Go deeper C1.G9, measured
if do('priority'):
    H = 640
    c = page(H)
    c.text(28, 46, 'How late 100,000 rounds started', 34, INK, True)
    lx = lambda us: 100 + (math.log10(us) - 0.75) * 330
    ed = [5.6, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
    keys = ['0', '20', '50', '100', '200', '500', '1000', '2000', '5000']
    for r, (k, col, t) in enumerate((('normal', ACT, 'normal thread'), ('priority', GRN, 'thread that asked for priority'))):
        L = M['loop'][k]
        y0 = 290 + r * 268
        c.line([(lx(5.6), y0), (lx(11000), y0)], INK, 3)
        for a, b, kk in zip(ed, ed[1:], keys):
            n = L['histogram_us'][kk]
            if n:
                h = 32 * math.log10(n) + 6
                c.rrect(lx(a) + 2, y0 - h, lx(b) - lx(a) - 4, h, 5, fill=col)
                c.text((lx(a) + lx(b)) / 2, y0 - h - 8, f'{n:,}', 27, INK, True, 'c')
        f = lambda us: f'{us:.0f} µs' if us < 1000 else f'{us / 1000:.1f} ms'
        c.text(28, y0 - 206, t, 32, col, True)
        c.text(1212, y0 - 206, f"usual {f(L['median_us'])}, worst {f(L['worst_us'])}", 32, INK, True, 'r')
    for us, t in ((20, '20 µs'), (100, '0.1 ms'), (1000, '1 ms'), (10000, '10 ms')):
        c.text(min(lx(us), 1180), 606, t, 30, GRY, False, 'c')
        c.line([(lx(us), 566), (lx(us), 578)], GRY, 3)
    save(c, 'C1_part2_G9_priority.png')

# FIGURE C1_part2_G10_life.png
#        C1, part 2, Go deeper C1.G10
if do('life'):
    H = 520
    c = page(H)
    B = [('Unconfigured', 'port closed', 40, GRY), ('Inactive', 'port open, wheels free', 460, AMB), ('Active', 'read(), write()', 860, GRN)]
    for n, t, x, col in B:
        w = 340 if x == 860 else 320
        c.rrect(x, 130, w, 120, 16, fill=col)
        c.text(x + w / 2, 184, n, 38, INK if col == AMB else WHITE, True, 'c')
        c.text(x + w / 2, 224, t, 29, INK if col == AMB else WHITE, False, 'c')
    for x, w, a, b in ((364, 92, 'on_configure', ''), (784, 72, 'on_activate', 'on_deactivate')):
        c.arrow(x, 166, x + w, 166, INK, 5, 20)
        c.text(x + w / 2, 112, a, 30, INK, True, 'c')
        if b:
            c.arrow(x + w, 216, x, 216, INK, 5, 20)
            c.text(x + w / 2, 288, b, 30, INK, True, 'c')
    c.line([(1030, 256), (1030, 380), (200, 380)], ACT, 5)
    c.arrow(200, 380, 200, 258, ACT, 5, 22)
    c.text(620, 420, 'read() reports an error: no answer from the board', 32, ACT, True, 'c')
    c.text(28, 52, 'The life of a driver in ros2_control', 34, INK, True)
    c.text(28, 490, 'After an error the controllers are switched off too. The motor board must stop by itself.', 31, INK, True)
    save(c, 'C1_part2_G10_life.png')

# FIGURE C1_part2_G11_repair.png
#        C1, part 2, Go deeper C1.G11
if do('repair11'):
    H = 640
    c = page(H)
    nd(c, 40, 30, 250, 70, 'writer', SENSE, sz=34)
    nd(c, 950, 30, 250, 70, 'reader', THINK, sz=34)
    c.line([(165, 100), (165, 620)], SENSE, 5)
    c.line([(1075, 100), (1075, 620)], THINK, 5)
    R = [(130, 1, 'data 41', INK, True), (190, 1, 'data 42', INK, False), (250, 1, 'data 43', INK, True), (330, 1, 'heartbeat: “I have 1 to 43”', SENSE, True), (410, -1, 'missing: 42', THINK, True), (490, 1, 'data 42, again', ACT, True)]
    for y, d, t, col, ok in R:
        x0, x1 = (178, 1062) if d > 0 else (1062, 178)
        if ok:
            c.arrow(x0, y, x1, y + 26, col, 6, 22)
        else:
            c.line([(x0, y), (640, y + 13)], col, 6)
            check(c, 664, y + 14, False, 1.4)
        c.text(620 if ok else 440, y - 4 if ok else y - 6, t, 32, col, True, 'c')
    c.text(1056, 566, 'gives 42 and 43 to the program', 32, THINK, True, 'r')
    c.text(1056, 604, '43 had to wait for 42', 30, GRY, False, 'r')
    save(c, 'C1_part2_G11_repair.png')

# FIGURE C1_part2_G12_routers.png
#        C1, part 2, Go deeper C1.G12
if do('routers'):
    H = 560
    c = Cv(W, H)
    for x, t, names in ((0, 'robot', ('laser_driver', 'navigator', 'camera')), (720, 'laptop', ('screen', 'recorder'))):
        panel(c, x, 520, H, t, 'one computer', INK)
        for i, n in enumerate(names):
            nd(c, x + (24 if x == 0 else 286), 120 + i * 104, 210, 74, n, SENSE if x == 0 else THINK, sz=30)
            a = (x + (238 if x == 0 else 282), 157 + i * 104)
            c.line([a, (x + (330 if x == 0 else 190), 262)], GRY, 4, 1, [8, 8])
        nd(c, x + (300 if x == 0 else 24), 222, 190, 84, 'router', INK, 'port 7447', 32)
    c.line([(28 + 212, 160), (28 + 212, 360)], SENSE, 0.01)
    c.arrow(500, 250, 736, 250, ACT, 8, 26)
    c.arrow(736, 284, 500, 284, ACT, 8, 26)
    c.text(618, 200, 'Wi-Fi', 34, ACT, True, 'c')
    c.text(618, 340, 'one connection', 32, ACT, True, 'c')
    c.text(28, 470, 'Dashed: introduction by the router.', 30, GRY, True)
    c.text(28, 508, 'Then the programs talk directly.', 30, GRY, True)
    c.text(748, 470, 'Only what the laptop reads', 30, GRY, True)
    c.text(748, 508, 'crosses the radio.', 30, GRY, True)
    save(c, 'C1_part2_G12_routers.png')

# FIGURE C1_part2_G13_buffer.png
#        C1, part 2, Go deeper C1.G13
if do('buffer'):
    H = 560
    c = page(H)
    c.text(28, 48, 'Memory of Linux for unfinished packets: 4 MB', 34, INK, True)
    r0 = np.random.default_rng(3)
    for k in range(32):                                # 4 MB hold 32 packets of 64 kB (C1_part2_numbers.py)
        x, y = 42 + (k % 16) * 72.5, 88 + (k // 16) * 88
        c.rrect(x, y, 64, 76, 5, fill=THINK)
        c.rrect(x + 4 + int(r0.integers(0, 49)), y, 6, 76, 0, fill=WHITE)
    c.rrect(30, 74, 1180, 192, 8, stroke=INK, lw=5)
    c.text(40, 320, 'One box: a packet of 64 kB. The white line is the piece that got lost.', 32, INK, True)
    c.text(40, 372, 'It waits for this piece, up to 30 seconds. 32 of them fill the memory.', 32, INK, True)
    c.arrow(1140, 440, 1160, 290, ACT, 7, 24)
    c.text(1110, 446, 'new packets', 32, ACT, True, 'r')
    c.text(1110, 484, 'find no place', 32, ACT, True, 'r')
    c.text(40, 446, 'Ten raw pictures per second, 1 of 1,000', 30, GRY)
    c.text(40, 484, 'pieces lost: full after about 5 seconds.', 30, GRY)
    c.text(40, 534, 'Calculated with the standard values of Linux 6.12.', 30, GRY)
    save(c, 'C1_part2_G13_buffer.png')

# FIGURE C1_part2_G13_bursts.png
#        C1, part 2, Go deeper C1.G13, own simulation
if do('bursts'):
    H = 600
    c = page(H)
    c.text(28, 48, 'Every line: 1,000 pieces, 10 of them lost. One box: a picture of 45 pieces', 34, INK, True)
    r0 = np.random.default_rng(5)
    single = set(r0.choice(1000, 10, replace=False).tolist())
    burst = set(range(412, 422))
    for r, (t, S_, k) in enumerate((('one by one', single, '1'), ('all in one burst', burst, None))):
        y = 90 + r * 180
        c.text(28, y + 24, t, 32, ACT if r == 0 else THINK, True)
        c.rrect(28, y + 42, 1184, 60, 6, fill=WHITE, stroke=LINE, lw=3)
        for i in range(1, 22):
            c.line([(28 + i * 45 * 1.184, y + 42), (28 + i * 45 * 1.184, y + 102)], LINE, 2)
        for q in S_:
            c.rrect(28 + q * 1.184 - 2, y + 42, 6, 60, 1, fill=ACT if r == 0 else THINK)
        hit = len({q // 45 for q in S_})
        c.text(28, y + 142, f'{22 - hit} of 22 small pictures are whole', 32, INK, True)
    c.text(28, 480, 'Whole pictures at 1% loss, 45 pieces each:', 32, INK, True)
    b = N2['bursts_jpeg']
    c.text(28, 526, f"single losses {b['1']:.0f}%, bursts of about 10 pieces {b['10']:.0f}%, of about 100 pieces {b['100']:.0f}%", 32, INK, True)
    c.text(28, 572, 'Calculated with a model of two states. On average the same share is lost.', 29, GRY)
    save(c, 'C1_part2_G13_bursts.png')

# FIGURE C1_part2_G14_four_times.png
#        C1, part 2, Go deeper C1.G14
if do('times'):
    H = 600
    c = page(H)
    yr, yl = 170, 430
    c.line([(150, yr), (1210, yr)], THINK, 6)
    c.line([(150, yl), (1210, yl)], ACT, 6)
    c.text(28, yr + 10, 'server', 32, THINK, True)
    c.text(28, yl + 10, 'robot', 32, ACT, True)
    P_ = [(330, yl, 't1', '100.000', ACT), (620, yr, 't2', '100.212', THINK), (700, yr, 't3', '100.213', THINK), (990, yl, 't4', '100.021', ACT)]
    c.arrow(330, yl, 612, yr + 14, INK, 6, 22)
    c.arrow(700, yr, 982, yl - 14, INK, 6, 22)
    for x, y, t, v, col in P_:
        c.circ(x, y, 13, fill=col)
        up = y == yr
        al = 'r' if t == 't2' else 'l' if t == 't3' else 'c'
        c.text(x, y - 62 if up else y + 48, t, 32, col, True, al)
        c.text(x, y - 26 if up else y + 86, v, 34, INK, True, al)
    c.text(420, 300, '“What time is it?”', 31, GRY, True, 'r')
    c.text(884, 286, '“It came at 100.212,', 31, GRY, True)
    c.text(884, 324, 'I answer at 100.213.”', 31, GRY, True)
    c.text(28, 48, 'Four times, two clocks', 34, INK, True)
    c.text(28, 576, 'There 0.212 s, back −0.192 s. Nothing travels back in time: the clocks differ.', 32, INK, True)
    save(c, 'C1_part2_G14_four_times.png')

# FIGURE C1_part2_G15_parts.png
#        C1, part 2, Go deeper C1.G15
if do('chip'):
    H = 600
    c = Cv(W, H)
    panel(c, 0, 560, H, 'On the chip', 'one program, made of these layers', ACT)
    for i, (t, u, col) in enumerate((('your functions', 'on_command, on_timer', ACT), ('rclc', 'node, timer, executor in C', SENSE), ('XRCE client', 'short messages, fixed memory', THINK), ('serial line, USB or Wi-Fi', 'with or without a small system', GRY))):
        nd(c, 28, 110 + i * 116, 504, 100, t, col, u, 34)
    panel(c, 680, 560, H, 'On the robot computer', 'Linux and ROS 2', SENSE)
    nd(c, 708, 110, 504, 100, 'other nodes', THINK, 'see an ordinary node', 34)
    nd(c, 708, 342, 504, 216, 'agent', INK, 'opens topics in the name of the chip', 38)
    c.arrow(930, 338, 930, 216, SENSE, 7, 24)
    c.arrow(990, 216, 990, 338, SENSE, 7, 24)
    c.text(1010, 290, 'DDS', 34, SENSE, True)
    c.arrow(536, 490, 702, 490, ACT, 8, 26)
    c.arrow(702, 524, 536, 524, ACT, 8, 26)
    c.text(620, 440, 'short', 30, ACT, True, 'c')
    c.text(620, 470, 'protocol', 30, ACT, True, 'c')
    save(c, 'C1_part2_G15_parts.png')

# FIGURE C1_part2_G16_frame.png
#        C1, part 2, Go deeper C1.G16
if do('frame'):
    H = 520
    c = page(H)
    c.text(28, 48, 'v = 0.3 m/s and w = −0.5 rad/s, packed into eight bytes', 34, INK, True)
    G = [('start', ['AA'], GRY, 'fixed'), ('number', ['07'], THINK, 'counter'), ('v in mm/s', ['2C', '01'], SENSE, '300'), ('w in mrad/s', ['0C', 'FE'], SENSE, '−500'), ('checksum', ['BE', 'F5'], ACT, 'CRC-16')]
    x = 34
    for t, B, col, u in G:
        x0 = x
        for b in B:
            c.rrect(x, 130, 128, 110, 10, fill=col)
            c.text(x + 64, 202, b, 50, WHITE, True, 'c')
            x += 134
        m = (x0 + x - 6) / 2
        c.text(m, 110, t, 31, col, True, 'c')
        c.text(m, 286, u, 30, INK, True, 'c')
        x += 24
    c.text(28, 370, 'Low byte first: 2C 01 means 0x012C = 300.', 32, INK)
    c.text(28, 420, 'The checksum is calculated from the five bytes in the middle.', 32, INK)
    c.text(28, 470, 'At 115,200 bits per second one frame takes 0.7 ms.', 32, INK)
    save(c, 'C1_part2_G16_frame.png')

# FIGURE C1_part2_G18_packet.png
#        C1, part 2, Go deeper C1.G18
if do('packet'):
    H = 560
    c = page(H)
    by = 'fd 09 00 00 00 01 01 00 00 00 00 00 04 03 02 0c 81 04 03 d3 32'.split()
    c.text(28, 48, 'A heartbeat in MAVLink 2: 21 bytes', 34, INK, True)
    seg = [(0, 1, GRY), (1, 1, GRY), (2, 2, GRY), (4, 1, GRY), (5, 2, SENSE), (7, 3, THINK), (10, 9, ACT), (19, 2, INK)]
    X = lambda i: 30 + i * 56.4
    for a, n, col in seg:
        for i in range(a, a + n):
            c.rrect(X(i), 84, 52, 76, 6, fill=col)
            c.text(X(i) + 26, 133, by[i].upper(), 30, WHITE, True, 'c')
    L = [('head: start, length 9, flags, running number', GRY, 'FD 09 00 00 00'), ('who: system 1, component 1', SENSE, '01 01'), ('what: message number 0, heartbeat', THINK, '00 00 00'), ('content: mode, “I am a drone with four rotors, armed, active”', ACT, '9 bytes'), ('checksum over everything except the start byte', INK, 'D3 32')]
    for i, (t, col, b) in enumerate(L):
        y = 214 + i * 66
        c.rrect(30, y, 20, 40, 5, fill=col)
        c.text(66, y + 30, t, 31, INK, True)
        c.text(1212, y + 30, b, 30, col, True, 'r')
    save(c, 'C1_part2_G18_packet.png')

# FIGURE C1_part2_G18_frames.png
#        C1, part 2, Go deeper C1.G18
if do('frames'):
    H = 560
    c = Cv(W, H)
    for x, t, u, ax, col in ((0, 'ROS 2', 'world: east, north, up', (('x east', 1, 0), ('y north', 0.62, -0.62), ('z up', 0, -1)), SENSE), (630, 'PX4', 'world: north, east, down', (('y east', 1, 0), ('x north', 0.62, -0.62), ('z down', 0, 1)), ACT)):
        panel(c, x, 610, H, t, u, col, sz=40)
        o = (x + 190, 310)
        for (n, dx, dy) in ax:
            e = (o[0] + 190 * dx, o[1] + 170 * dy)
            q = {'x': ACT, 'y': GRN, 'z': THINK}[n[0]]
            c.arrow(o[0], o[1], e[0], e[1], q, 9, 28)
            c.text(e[0] + 16, e[1] + (10 if dy <= 0 else 0), n, 34, q, True)
        c.circ(*o, 12, fill=INK)
        c.text(x + 24, 530, 'climbing 2 m: z = +2' if x == 0 else 'climbing 2 m: z = −2', 36, INK, True)
    save(c, 'C1_part2_G18_frames.png')
