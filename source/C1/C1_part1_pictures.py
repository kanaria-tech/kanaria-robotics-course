import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
import sys

import cv2
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
M = json.load(open(ROOT + '/C1/C1_part1_measurements.json'))
W = 1240


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name, c.w, 'x', c.h)


def person(c, x, y, s=1.0, col=THINK):
    c.circ(x, y - 62 * s, 21 * s, fill=col)
    c.rrect(x - 30 * s, y - 36 * s, 60 * s, 52 * s, 20 * s, fill=col)


def paper(c, x, y, w, h, t, sz=30, col=INK, bg=WHITE, edge=LINE):
    c.rrect(x, y, w, h, 6, fill=bg, stroke=edge, lw=3)
    c.text(x + w / 2, y + h / 2 + sz * 0.34, t, sz, col, True, 'c')


# FIGURE C1_part1_opening_jobs.png
#        C1, part 1, "A mail robot has five jobs at the same time" | Opening
if do('jobs'):
    H = 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    # the robot in the middle
    x, y = 620, 330
    c.rrect(x - 120, y - 62, 240, 108, 20, fill=(0.80, 0.84, 0.88), stroke=INK, lw=4)
    c.circ(x - 70, y + 58, 34, fill=INK)
    c.circ(x + 70, y + 58, 34, fill=INK)
    c.circ(x - 70, y + 58, 13, fill=GRY)
    c.circ(x + 70, y + 58, 13, fill=GRY)
    c.rrect(x - 34, y - 92, 68, 32, 8, fill=SENSE)
    c.rrect(x + 96, y - 38, 34, 26, 5, fill=INK)
    c.rrect(x - 88, y - 30, 88, 56, 5, fill=WHITE, stroke=INK, lw=3)
    c.line([(x - 88, y - 30), (x - 44, y + 2), (x, y - 30)], INK, 3)
    c.text(x, y + 132, 'one computer', 31, GRY, True, 'c')
    c.text(x, y + 168, 'for all five', 31, GRY, True, 'c')
    J = [
        (30, 40, 'Look with the laser', '10 times per second', SENSE, (x - 40, y - 92)),
        (760, 40, 'Decide where to drive', 'for every new scan', THINK, (x + 40, y - 66)),
        (30, 250, 'Draw a map', 'for every new scan', THINK, (x - 122, y - 10)),
        (30, 460, 'Turn the wheels', '50 times per second', ACT, (x - 106, y + 66)),
        (760, 460, 'Read the door signs', 'once per second, slow', SENSE, (x + 118, y - 14)),
    ]
    for bx, by, t, s, col, p in J:
        e = (bx + 450, by + 55) if bx < 400 else (bx, by + 55)
        c.line([e, p], col, 4, 0.75, [10, 12])
        c.rrect(bx, by, 450, 112, 14, fill=col)
        c.text(bx + 225, by + 50, t, 36, WHITE, True, 'c')
        c.text(bx + 225, by + 90, s, 30, WHITE, False, 'c')
    save(c, 'C1_part1_opening_jobs.png')

# FIGURE C1_part1_topic1_misspelled.png
#        C1, part 1, "Join later, or miss everything" | topic C1.1
if do('misspelled'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    for x, name, n in ((330, '/scan', 3), (330, '/scann', 0)):
        y = 60 if n else 330
        c.rrect(x + 60, y, 400, 190, 12, fill=(0.86, 0.75, 0.58), stroke=(0.55, 0.40, 0.24), lw=8)
        c.text(x + 260, y - 14, name, 38, THINK if n else ACT, True, 'c')
        for i in range(n):
            paper(c, x + 86 + i * 120, y + 36, 108, 74, ('2.42 m', '2.41 m', '2.40 m')[i], 30)
            c.circ(x + 140 + i * 120, y + 38, 8, fill=ACT)
        if not n:
            c.text(x + 260, y + 106, 'stays empty', 34, (0.42, 0.29, 0.16), True, 'c')
    nd(c, 30, 105, 250, 96, 'laser_driver', SENSE, 'writes on /scan', 32)
    c.arrow(284, 153, 384, 153, SENSE, 6, 22)
    nd(c, 930, 40, 280, 96, 'navigator', THINK, 'reads /scan', 32)
    nd(c, 930, 164, 280, 96, 'recorder', THINK, 'came later, reads /scan', 32)
    c.arrow(796, 130, 924, 90, THINK, 6, 22)
    c.arrow(796, 180, 924, 212, THINK, 6, 22)
    nd(c, 930, 376, 280, 96, 'mapper', ACT, 'reads /scann', 32)
    c.arrow(796, 424, 924, 424, ACT, 6, 22)
    c.text(30, 424, 'One letter too many:', 32, ACT, True)
    c.text(30, 464, 'a second board, and', 32, ACT, True)
    c.text(30, 504, 'no error message.', 32, ACT, True)
    save(c, 'C1_part1_topic1_misspelled.png')

# FIGURE C1_part1_topic1_worker.png
#        C1, part 1, "One worker does all the jobs of a node" | topic C1.1
if do('worker'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'Jobs arrive', 32, GRY, True)
    c.text(640, 48, 'One worker: one job after the other', 32, GRY, True)
    jobs = [('check the distance', SENSE, 74, 250), ('look for door signs', THINK, 178, 400), ('check the distance', SENSE, 282, 250)]
    for i, (t, col, y, w) in enumerate(jobs):
        c.rrect(28, y, 330, 78, 12, fill=col)
        c.text(193, y + 50, t, 32, WHITE, True, 'c')
        c.arrow(364, y + 39, 470, 215, GRY, 4, 18)
    person(c, 540, 245, 1.7, INK)
    c.text(540, 318, 'executor', 34, INK, True, 'c')
    x = 650
    y = 180
    for t, col, w in (('check', SENSE, 80), ('door signs, 0.35 s', THINK, 330), ('check', SENSE, 80)):
        c.rrect(x, y, w, 82, 10, fill=col)
        c.text(x + w / 2, y + 51, t, 30 if w > 100 else 27, WHITE, True, 'c')
        x += w + 8
    c.arrow(650, 300, 1200, 300, GRY, 4, 18)
    c.text(1200, 340, 'time', 30, GRY, False, 'r')
    c.line([(738, 395), (738, 280)], ACT, 4, 1, [8, 10])
    c.line([(1068, 395), (1068, 280)], ACT, 4, 1, [8, 10])
    c.arrow(890, 395, 742, 395, ACT, 5, 18)
    c.arrow(916, 395, 1064, 395, ACT, 5, 18)
    c.text(903, 440, 'no check of the distance', 32, ACT, True, 'c')
    c.text(28, 520, 'The two jobs have nothing in common, except the worker.', 34, INK, True)
    save(c, 'C1_part1_topic1_worker.png')

# FIGURE C1_part1_topic1_open_network.png
#        C1, part 1, "Everybody on the network can join" | topic C1.1
if do('network'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.rrect(28, 28, 1184, 390, 40, fill=WHITE, stroke=LINE, lw=5)
    c.text(620, 78, 'one Wi-Fi network', 32, GRY, True, 'c')
    nd(c, 80, 120, 290, 100, 'navigator', THINK, 'speed 0.5 m/s', 34)
    nd(c, 870, 120, 290, 100, 'base_driver', ACT, 'turns the wheels', 34)
    c.arrow(376, 170, 864, 170, THINK, 6, 24)
    c.rrect(520, 142, 200, 56, 26, fill=WHITE, stroke=THINK, lw=4)
    c.text(620, 181, '/cmd_vel', 33, THINK, True, 'c')
    nd(c, 80, 284, 290, 100, 'a stranger', INK, 'speed 2.0 m/s', 34)
    c.line([(376, 334), (620, 334), (620, 204)], INK, 6, 1, [12, 14])
    c.text(650, 330, 'same network, same name:', 32, ACT, True)
    c.text(650, 368, 'the wheels obey', 32, ACT, True)
    c.text(28, 474, 'As installed, ROS 2 asks for no password and encrypts nothing.', 34, INK, True)
    c.text(28, 520, 'Protection exists. Somebody has to switch it on.', 34, GRN, True)
    save(c, 'C1_part1_topic1_open_network.png')

# FIGURE C1_part1_topic2_late_angle.png
#        C1, part 1, "How wrong is a wall after 0.1 seconds?" | topic C1.2
if do('late'):
    H = 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    o = (170, 480)
    R = 860.0
    a0, a1 = math.radians(14), math.radians(14 + 9)
    p0 = (o[0] + R * c_(a0), o[1] - R * s_(a0))
    p1 = (o[0] + R * c_(a1), o[1] - R * s_(a1))
    poly(c, [o] + [(o[0] + R * c_(a0 + (a1 - a0) * i / 20), o[1] - R * s_(a0 + (a1 - a0) * i / 20)) for i in range(21)], ACT, 0.13)
    c.line([o, p0], GRN, 6)
    c.line([o, p1], ACT, 6, 1, [14, 14])
    arc(c, o, R, a0, a1, ACT, 7)
    arc(c, o, 330, a0, a1, INK, 4)
    c.text(o[0] + 345, o[1] - 118, '9°', 38, INK, True)
    c.circ(*p0, 15, fill=GRN)
    c.circ(*p1, 15, fill=ACT)
    c.bot(*o, -a0, 52)
    c.text(p0[0] - 60, p0[1] + 82, 'where the wall is', 33, GRN, True, 'c')
    c.text(p1[0] - 90, p1[1] - 34, 'where the program draws it', 33, ACT, True, 'c')
    c.text(p0[0] + 34, (p0[1] + p1[1]) / 2 + 14, '47 cm', 44, ACT, True)
    c.text(o[0] + 420, o[1] - 56, '3 m', 36, GRN, True)
    c.text(28, 48, 'The robot turns 90° in one second. The scan is 0.1 s old.', 34, INK, True)
    c.arrow(o[0] + 76, o[1] - 58, o[0] + 40, o[1] - 88, INK, 5, 20)
    c.text(o[0], o[1] + 92, 'robot', 32, INK, True, 'c')
    save(c, 'C1_part1_topic2_late_angle.png')

# FIGURE C1_part1_topic2_moment.png
#        C1, part 1, "tf2 answers for a moment, or it refuses" | topic C1.2
if do('moment'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    X = lambda t: 1010 + t * 74  # t in seconds from now
    y = 270
    c.rrect(X(-10), y - 44, X(0) - X(-10), 88, 8, fill=(0.80, 0.91, 0.91))
    c.text((X(-10) + X(0)) / 2, y + 12, 'the memory of tf2: the last 10 seconds', 34, SENSE, True, 'c')
    c.line([(180, y + 62), (1210, y + 62)], INK, 4)
    c.line([(30, y + 62), (150, y + 62)], INK, 4)
    for dx in (150, 180):
        c.line([(dx - 7, y + 78), (dx + 7, y + 46)], INK, 4)
    for t in range(-10, 3, 2):
        if 30 < X(t) < 1210:
            c.line([(X(t), y + 54), (X(t), y + 70)], INK, 4)
    c.text(X(0), y + 104, 'now', 32, INK, True, 'c')
    c.text(X(-10), y + 104, '10 s ago', 32, INK, True, 'c')
    Q = [
        (-12.2, 'Where was the laser', '30 s ago?', 'Forgotten.', ACT, 'l'),
        (-5, 'Where was it', '5 s ago?', 'Answer.', GRN, 'c'),
        (1.2, 'Where will it be', 'in 0.1 s?', 'Not known yet.', ACT, 'r'),
    ]
    for t, a, b, r, col, al in Q:
        x = X(t)
        tx = {'l': 40, 'c': x, 'r': 1200}[al]
        c.text(tx, 62, a, 33, INK, True, al)
        c.text(tx, 102, b, 33, INK, True, al)
        c.text(tx, 150, r, 36, col, True, al)
        ax_ = {'l': 90, 'c': x, 'r': 1100}[al]
        c.arrow(ax_, 166, ax_, y - 52 if al == 'c' else y + 56, col, 6, 22)
    c.text(28, 440, 'Between two entries tf2 calculates a value in between.', 34, INK, True)
    c.text(28, 486, 'Outside its memory it gives an error, and no wrong number.', 34, INK, True)
    c.text(28, 532, 'Not known yet: wait a moment, for example at most 0.1 s, and ask again.', 32, GRY, True)
    save(c, 'C1_part1_topic2_moment.png')

# FIGURE C1_part1_topic2_spin_test.png
#        C1, part 1, "The two-minute test for a robot that you do not know" | topic C1.2, computed
if do('spin'):
    H = 500
    c = Cv(W, H)
    SEG = [((-2.2, -1.5), (2.4, -1.5)), ((2.4, -1.5), (2.4, 1.5)), ((2.4, 1.5), (-2.2, 1.5)), ((-2.2, 1.5), (-2.2, -1.5)), ((1.2, 0.5), (1.7, 0.5)), ((1.2, 0.5), (1.2, 1.0)), ((1.2, 1.0), (1.7, 1.0)), ((1.7, 1.0), (1.7, 0.5))]

    def ray(x, y, a):
        cc, q, best = c_(a), s_(a), 9
        for (x1, y1), (x2, y2) in SEG:
            dx, dy = x2 - x1, y2 - y1
            de = cc * dy - q * dx
            if abs(de) > 1e-9:
                t = ((x1 - x) * dy - (y1 - y) * dx) / de
                u = ((x1 - x) * q - (y1 - y) * cc) / de
                if t > 0 and 0 <= u <= 1:
                    best = min(best, t)
        return best

    # The robot stands for 1 s, turns once with 45 degrees per second, and stands again. A scan every 0.1 s, drawn in the frame odom.
    # 1: all right.  2: the newest heading is used, 0.1 s late.  3: the wheels report 4 % too much turning.
    r = np.random.default_rng(2)
    acc, w = math.radians(90), math.radians(45)

    def heading(t):
        T = 2 * pi / w + w / acc  # speeding up, turning, braking
        t = min(max(t - 1.0, 0), T)
        up = w / acc
        if t < up:
            return acc * t * t / 2
        if t < T - up:
            return w * up / 2 + w * (t - up)
        return 2 * pi - acc * (T - t) ** 2 / 2

    sc = 76
    for k, (t1, t2, col) in enumerate((('Thin lines', 'all is well', GRN), ('The room twice', 'black: while it stands', ACT), ('Every wall a fan', 'wheels report 4 % too much', ACT))):
        x0 = k * 418
        panel(c, x0, 404, H, t1, t2, col)
        P = lambda p: (x0 + 194 + p[0] * sc, 316 - p[1] * sc)
        for i in range(0, 106, 2):
            th = heading(i / 10)
            seen = (th, heading(i / 10 + 0.1), th * 1.04)[k]
            for j in range(0, 360, 4):
                a = math.radians(j + 2 * (i % 4))
                q = ray(0, 0, th + a) + r.normal() * 0.01
                still = k == 1 and abs(seen - th) < 0.01
                c.circ(*P((q * c_(seen + a), q * s_(seen + a))), 3.0 if still else 2.2, fill=INK if still else col)
        c.bot(*P((0, 0)), -0.5, 24)
        arc(c, P((0, 0)), 50, 0.4, 5.2, INK, 5)
        e = P((50 / sc * c_(5.2), 50 / sc * s_(5.2)))
        c.arrow(e[0] - 14, e[1] - 6, e[0] + 8, e[1] + 6, INK, 5, 20)
    save(c, 'C1_part1_topic2_spin_test.png')

# FIGURE C1_part1_topic3_queue.png
#        C1, part 1, "A long queue makes the robot late" | topic C1.3, ages measured with ROS 2 Lyrical
if do('queue'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'A scan every 0.10 s. The reader needs 0.15 s for each one.', 34, INK, True)
    for r, (d, col) in enumerate(((10, ACT), (1, GRN))):
        y = 92 + r * 235
        q = M['queue'][str(d)]
        c.rrect(28, y, 1184, 215, 14, fill=WHITE)
        c.text(52, y + 46, f'Queue of {d}' if d > 1 else 'Queue of 1: only the newest', 34, col, True)
        n = d
        for i in range(n):
            bx = 610 - i * 58
            c.rrect(bx, y + 76, 48, 64, 7, fill=AMB if i else col)
        if d == 1:
            c.text(585, y + 118, 'the others are thrown away', 31, GRY, False, 'r')
        nd(c, 700, y + 66, 180, 84, 'reader', THINK, None, 34)
        c.arrow(662, y + 108, 696, y + 108, GRY, 5, 18)
        c.text(1050, y + 96, f"{q['steady_mean_ms'] / 1000:.2f} s", 66, col, True, 'c')
        c.text(1050, y + 142, 'old, on average', 31, GRY, False, 'c')
        c.text(1050, y + 184, f"{q['steady_mean_ms'] / 10:.0f} cm at 1 m/s", 33, col, True, 'c')
        if d > 1:
            c.text(28 + 24, y + 184, 'newest', 30, GRY)
            c.text(658, y + 184, 'oldest, read first', 30, col, True, 'r')
        else:
            c.text(658, y + 184, 'newest, read first', 30, col, True, 'r')
    save(c, 'C1_part1_topic3_queue.png')

# FIGURE C1_part1_G2_bytes.png
#        C1, part 1, Go deeper C1.G2
if do('bytes'):
    H = 520
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'One LaserScan on the wire: 1,504 bytes', 34, INK, True)
    parts = [('4', 'kind of coding', GRY, 60), ('8', 'time stamp', SENSE, 100), ('15 + 1', 'name of the frame, filling', SENSE, 150), ('7 × 4', 'angles, times, limits', THINK, 170), ('4', 'how many?', GRY, 60), ('360 × 4', 'the distances: 1,440 bytes', ACT, 540), ('4', 'no intensities', GRY, 60)]
    x = 28
    for i, (n, t, col, w) in enumerate(parts):
        c.rrect(x, 90, w, 100, 8, fill=col)
        c.text(x + w / 2, 152, n, 30, WHITE, True, 'c')
        x += w + 7
    L = [('time stamp and name of the frame', SENSE, '24 bytes'), ('first and last angle, step, times, limits', THINK, '28 bytes'), ('360 distances, 4 bytes each', ACT, '1,440 bytes'), ('coding, lengths of the two lists', GRY, '12 bytes')]
    for i, (t, col, n) in enumerate(L):
        y = 250 + i * 50
        c.rrect(34, y - 26, 32, 32, 6, fill=col)
        c.text(84, y, t, 33, INK)
        c.text(860, y, n, 33, col, True, 'r')
    c.text(28, 490, 'Calculated and measured with serialize_message: the same number.', 32, GRY, True)
    save(c, 'C1_part1_G2_bytes.png')

# FIGURE C1_part1_G3_parts.png
#        C1, part 1, Go deeper C1.G3
if do('parts'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.rrect(28, 90, 230, 440, 16, fill=THINK)
    c.text(143, 300, 'client', 38, WHITE, True, 'c')
    c.text(143, 340, 'post office', 31, WHITE, False, 'c')
    c.rrect(982, 90, 230, 440, 16, fill=SENSE)
    c.text(1097, 300, 'server', 38, WHITE, True, 'c')
    c.text(1097, 340, 'navigator', 31, WHITE, False, 'c')
    R = [('send_goal', 'service', 'answer: accepted or not', ACT, 2), ('feedback', 'topic', '“9 m left”, again and again', (0.72, 0.47, 0.05), -1), ('status', 'topic', 'state of every goal', (0.72, 0.47, 0.05), -1), ('cancel_goal', 'service', 'answer: “I will try”', ACT, 2), ('get_result', 'service', 'answer at the end of the job', GRN, 2)]
    for i, (n, k, t, col, d) in enumerate(R):
        y = 130 + i * 88
        if d == 2:
            c.arrow(264, y, 976, y, col, 5, 20)
            c.arrow(976, y + 14, 264, y + 14, col, 3, 16)
        else:
            c.arrow(976, y + 6, 264, y + 6, col, 5, 20)
        w_ = c.text(290, y - 12, n, 32, col, True)
        c.text(290 + w_ + 14, y - 12, k, 29, GRY)
        c.text(960, y - 12, t, 30, INK, False, 'r')
    c.text(28, 56, 'An action /deliver: three services and two topics', 34, INK, True)
    save(c, 'C1_part1_G3_parts.png')

# FIGURE C1_part1_G3_states.png
#        C1, part 1, Go deeper C1.G3
if do('states'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    B = {'ACCEPTED': (60, 90, SENSE), 'EXECUTING': (480, 90, SENSE), 'CANCELING': (480, 330, AMB), 'SUCCEEDED': (900, 90, GRN), 'ABORTED': (900, 210, ACT), 'CANCELED': (900, 330, GRY)}
    for n, (x, y, col) in B.items():
        c.rrect(x, y, 280, 84, 14, fill=col)
        c.text(x + 140, y + 54, n, 33, INK if col == AMB else WHITE, True, 'c')
    c.arrow(344, 132, 474, 132, INK, 5, 20)
    c.arrow(764, 132, 894, 132, INK, 5, 20)
    c.arrow(764, 150, 894, 238, INK, 5, 20)
    c.arrow(620, 178, 620, 324, INK, 5, 20)
    c.arrow(764, 372, 894, 372, INK, 5, 20)
    c.arrow(764, 352, 894, 270, INK, 5, 20)
    c.arrow(764, 338, 908, 180, INK, 5, 20)
    c.arrow(240, 178, 474, 350, INK, 5, 20)
    c.text(410, 122, 'start', 30, GRY, False, 'c')
    c.text(606, 238, 'cancel asked', 30, GRY, False, 'r')
    c.text(606, 272, 'and accepted', 30, GRY, False, 'r')
    c.text(200, 62, 'three states: work is going on', 32, SENSE, True)
    c.text(1180, 62, 'three ways to end', 32, INK, True, 'r')
    c.text(28, 480, 'While CANCELING, the robot can still move: it brakes, or lowers the arm.', 32, INK, True)
    c.text(28, 524, 'All three ends are possible. It may have arrived before it stands.', 32, GRY, True)
    save(c, 'C1_part1_G3_states.png')

# FIGURE C1_part1_G1_stages.png
#        C1, part 1, Go deeper C1.G1
if do('stages'):
    H = 520
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    B = [('Unconfigured', 'exists, holds nothing', 40, GRY), ('Inactive', 'device open, silent', 460, AMB), ('Active', 'works and publishes', 880, GRN)]
    for n, t, x, col in B:
        c.rrect(x, 150, 320, 120, 16, fill=col)
        c.text(x + 160, 204, n, 38, INK if col == AMB else WHITE, True, 'c')
        c.text(x + 160, 244, t, 30, INK if col == AMB else WHITE, False, 'c')
    for x, a, b in ((364, 'configure', 'cleanup'), (784, 'activate', 'deactivate')):
        c.arrow(x, 186, x + 92, 186, INK, 5, 20)
        c.arrow(x + 92, 236, x, 236, INK, 5, 20)
        c.text(x + 46, 132, a, 30, INK, True, 'c')
        c.text(x + 46, 306, b, 30, INK, True, 'c')
    c.rrect(460, 380, 320, 92, 16, fill=INK)
    c.text(620, 438, 'Finalized', 38, WHITE, True, 'c')
    for x in (200, 620, 1040):
        c.arrow(x, 330 if x == 620 else 276, 620 + (x - 620) * 0.33, 374, GRY, 4, 18)
    c.text(820, 438, 'shutdown, from every state', 30, GRY, True)
    c.text(28, 56, 'A manager sends the orders. The node reports its state.', 34, INK, True)
    save(c, 'C1_part1_G1_stages.png')

# FIGURE C1_part1_G4_round.png
#        C1, part 1, Go deeper C1.G4
if do('round'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'One round of the standard executor in Python', 34, INK, True)
    S = [('1  Sleep', 'until something is ready', GRY), ('2  Look once', 'which entries are ready?', SENSE), ('3  Work the list off', 'one callback after the other', THINK)]
    for i, (a, b, col) in enumerate(S):
        x = 28 + i * 400
        c.rrect(x, 80, 384, 112, 14, fill=col)
        c.text(x + 192, 128, a, 36, WHITE, True, 'c')
        c.text(x + 192, 168, b, 30, WHITE, False, 'c')
    c.line([(1020, 192), (1020, 236), (220, 236), (220, 212)], INK, 5)
    c.arrow(220, 222, 220, 196, INK, 5, 20)
    c.text(620, 272, 'and again', 31, GRY, True, 'c')
    c.text(28, 340, 'First of all nodes:', 32, INK, True)
    c.text(332, 340, 'then node after node, always in this order:', 32, INK, True)
    order = ['actions', 'timers', 'topics', 'guards', 'clients', 'services']
    x = 28
    for i, t in enumerate(order):
        w = 236 if i == 0 else 166
        c.rrect(x, 364, w, 66, 10, fill=WHITE, stroke=THINK, lw=4)
        c.text(x + w / 2, 407, t, 31, THINK, True, 'c')
        if i < 5:
            g = 68 if i == 0 else 16
            c.arrow(x + w + 4, 397, x + w + g - 3, 397, INK, 4 if i == 0 else 3, 14 if i == 0 else 10)
            x += w + g
    c.text(28, 486, 'A topic that is empty at step 2 is not on the list. What it gets during step 3', 32, ACT, True)
    c.text(28, 526, 'waits for the next round, even if it is more important than the whole list.', 32, ACT, True)
    save(c, 'C1_part1_G4_round.png')

# FIGURE C1_part1_G4_gaps.png
#        C1, part 1, Go deeper C1.G4, measured with ROS 2 Lyrical
if do('gaps'):
    H = 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    X = lambda ms: 40 + (ms - 700) * 0.70
    names = {'one worker': 'one worker', 'two workers, one group': 'two workers, both jobs in one group', 'two workers': 'two workers, two groups', 'two workers, work in pure Python': 'two workers, two groups, slow job in pure Python'}
    for r, (k, t) in enumerate(names.items()):
        g = M['gaps'][k]
        y = 20 + r * 148
        bad = g['longest_gap_ms'] > 200
        c.text(40, y + 34, t, 32, INK, True)
        c.text(1200, y + 34, f"longest gap in 20 s: {g['longest_gap_ms']:.0f} ms", 34, ACT if bad else GRN, True, 'r')
        c.line([(X(700), y + 90), (X(2340), y + 90)], LINE, 4)
        for q in g['camera_ms']:
            if q < 2300:
                c.rrect(X(q), y + 62, 0.70 * 350, 56, 8, fill=THINK, a=0.55)
        for q in g['times_ms']:
            if 690 <= q < 2340:
                c.rrect(X(q) - 5, y + 56, 10, 68, 4, fill=ACT if bad else SENSE)
    c.text(40, 625, 'line: safety check, every 100 ms', 29, SENSE, True)
    c.text(530, 625, 'block: slow job, 350 ms', 29, THINK, True)
    c.text(1200, 625, 'shown: 1.6 s of the 20 s', 29, GRY, True, 'r')
    save(c, 'C1_part1_G4_gaps.png')

# FIGURE C1_part1_G6_chord.png
#        C1, part 1, Go deeper C1.G6, computed
if do('chord'):
    H = 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, '1 m/s and 1.5 rad/s, one entry every 0.5 s', 34, INK, True)
    v, w = 1.0, 1.5
    ex = lambda t: (v / w * s_(w * t), v / w * (1 - c_(w * t)))
    P = lambda p: (120 + p[0] * 760, 500 - p[1] * 340)
    P = lambda p: (110 + p[0] * 700, 510 - p[1] * 330 * 1.0)
    sc = 560
    P = lambda p: (90 + p[0] * sc, 500 - p[1] * sc)
    c.line([P(ex(t / 100)) for t in range(0, 91)], GRN, 7)
    K = [0, 0.5]
    a, b = P(ex(0)), P(ex(0.5))
    c.line([a, b], ACT, 6, 1, [14, 12])
    c.line([b, P(ex(0.9))], ACT, 0.01)
    for t in (0, 0.5):
        q = P(ex(t))
        c.circ(*q, 14, fill=THINK)
        c.arrow(q[0], q[1], q[0] + 74 * c_(w * t), q[1] - 74 * s_(w * t), INK, 5, 18)
    m = P(tuple((ex(0)[i] + ex(0.5)[i]) / 2 for i in (0, 1)))
    e = P(ex(0.25))
    c.line([m, e], INK, 6)
    c.text(m[0] - 20, m[1] - 24, '46 mm', 36, INK, True, 'r')
    c.text(640, 150, 'true way: a curve', 33, GRN, True)
    c.text(640, 195, 'tf2: a straight line between', 33, ACT, True)
    c.text(640, 233, 'two entries, and an even turn', 33, ACT, True)
    c.text(640, 300, 'Largest error', 33, INK, True)
    for i, (hz, m_) in enumerate(sorted(M['tf'].items(), key=lambda q: int(q[0]))):
        y = 346 + i * 44
        c.text(640, y, f'{hz} entries per second', 32, GRY)
        c.text(1190, y, f"{m_['worst_mm']:.3g} mm" if m_['worst_mm'] < 10 else f"{m_['worst_mm']:.0f} mm", 34, ACT if int(hz) == 2 else INK, True, 'r')
    c.text(640, 500, 'asked from the real tf2, 4,000 moments', 30, GRY)
    save(c, 'C1_part1_G6_chord.png')

# FIGURE C1_part1_G6_waiting.png
#        C1, part 1, Go deeper C1.G6, measured
if do('waiting'):
    H = 560
    c = Cv(W, H)
    t = M['tfwait']
    for r, (k, col, a, b) in enumerate((('one worker', ACT, 'One worker', 'it waits, and so it cannot receive the frame'), ('a worker of its own', GRN, 'The listener has a worker of its own', 'the frame comes in while the callback waits'))):
        y = r * 285
        c.rrect(1, y + 1, W - 2, 272, 18, fill=LT)
        c.text(28, y + 46, a, 34, col, True)
        c.text(28, y + 84, b, 31, GRY)
        X = lambda ms: 60 + ms * 6.2
        yl = y + 156
        c.line([(X(0), yl), (X(6), yl)], LINE, 5)
        c.circ(X(0), yl, 13, fill=SENSE)
        c.text(X(0) - 32, yl + 62, 'scan', 31, SENSE, True)
        end = 100 if r == 0 else 50
        c.rrect(X(3), yl - 24, X(end) - X(3), 48, 8, fill=THINK)
        c.text((X(3) + X(end)) / 2, yl + 11, 'on_scan waits', 30, WHITE, True, 'c')
        c.arrow(X(40), yl + 74, X(40), yl + 28, AMB, 6, 20)
        c.text(X(40) + 14, yl + 72, 'frame arrives, 40 ms late', 31, (0.62, 0.40, 0.03), True)
        c.text(X(end) + 14, yl + 11, 'gives up' if r == 0 else 'answer', 33, col, True)
        q = t[k]
        c.text(1010, y + 146, f"{q['answered']} of {q['asked']}", 54, col, True, 'c')
        c.text(1010, y + 188, 'scans used', 31, GRY, False, 'c')
    save(c, 'C1_part1_G6_waiting.png')

# FIGURE C1_part1_G7_mcap.png
#        C1, part 1, Go deeper C1.G7
if do('mcap'):
    H = 520
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'Inside an MCAP file, from the first byte to the last', 34, INK, True)
    x = 28
    for t, u, col, w in (('head', '', GRY, 100), ('chunk', '/scan /tf /odom', SENSE, 250), ('chunk', '/scan /tf /odom', SENSE, 250), ('chunk', '/scan /tf /odom', SENSE, 250), ('index', 'where is what?', THINK, 216), ('end', '', GRY, 80)):
        c.rrect(x, 84, w, 110, 10, fill=col)
        c.text(x + w / 2, 134 if u else 150, t, 34, WHITE, True, 'c')
        c.text(x + w / 2, 172, u, 29, WHITE, False, 'c') if u else None
        x += w + 7
    c.line([(135, 200), (60, 262)], SENSE, 3)
    c.line([(385, 200), (800, 262)], SENSE, 3)
    c.rrect(60, 262, 740, 220, 12, fill=WHITE, stroke=SENSE, lw=4)
    for i, (a, b) in enumerate((('schema', 'the text of the message type'), ('channel', 'a topic, its type, its quality of service'), ('message', 'time of arrival, time of sending, the bytes'), ('compressed', 'each chunk on its own, if you want'))):
        c.text(84, 308 + i * 48, a, 32, SENSE, True)
        c.text(270, 308 + i * 48, b, 31, INK)
    c.text(830, 300, 'A reader jumps to', 32, THINK, True)
    c.text(830, 340, 'minute 40 without', 32, THINK, True)
    c.text(830, 380, 'reading the rest.', 32, THINK, True)
    c.text(830, 440, 'It needs no ROS:', 32, GRY, True)
    c.text(830, 480, 'the types are inside.', 32, GRY, True)
    save(c, 'C1_part1_G7_mcap.png')

# FIGURE C1_part1_G8_age.png
#        C1, part 1, Go deeper C1.G8, measured with ROS 2 Lyrical
if do('age'):
    H = 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(28, 48, 'Age of the scan when it is read, in milliseconds', 34, INK, True)
    X = lambda t: 110 + t * 92
    Y = lambda a: 560 - a * 0.42
    for a in range(0, 1001, 250):
        c.line([(X(0), Y(a)), (X(11.4), Y(a))], LINE, 2)
        c.text(98, Y(a) + 10, str(a), 30, GRY, False, 'r')
    for t in range(0, 12, 2):
        c.text(X(t), 606, f'{t} s', 30, GRY, False, 'c')
    for d, col in (('10', ACT), ('5', AMB), ('1', GRN)):
        q = [p for p in M['queue'][d]['age_ms'] if p[0] < 11.4]
        c.line([(X(t), Y(a)) for t, a in q], col, 5)
        c.text(X(11.3), Y(1000 if d == '10' else 505 if d == '5' else 105) - 14, f'depth {d}', 34, col if d != '5' else (0.62, 0.40, 0.03), True, 'r')
    save(c, 'C1_part1_G8_age.png')
