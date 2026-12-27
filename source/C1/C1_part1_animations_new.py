import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
import sys

from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
M = json.load(open(ROOT + '/C1/C1_part1_measurements.json'))
W = 1240
BROWN, DBR = (0.86, 0.75, 0.58), (0.55, 0.40, 0.24)
AMD = (0.62, 0.40, 0.03)  # dark amber for text


def cart(c, x, y, s=1.0, col=ACT):
    c.rrect(x - 46 * s, y - 30 * s, 92 * s, 30 * s, 7 * s, fill=col)
    c.circ(x - 26 * s, y, 12 * s, fill=INK)
    c.circ(x + 26 * s, y, 12 * s, fill=INK)
    c.rrect(x + 6 * s, y - 46 * s, 26 * s, 16 * s, 4 * s, fill=SENSE)


def person(c, x, y, s=1.0, col=THINK):
    c.circ(x, y - 62 * s, 21 * s, fill=col)
    c.rrect(x - 30 * s, y - 36 * s, 60 * s, 52 * s, 20 * s, fill=col)


def bubble(c, x, y, w, t, col, tc=WHITE, sz=30):
    c.rrect(x - w / 2, y - 26, w, 52, 14, fill=col)
    c.text(x, y + 10, t, sz, tc, True, 'c')


def smooth(z):
    z = clamp(z)
    return z * z * (3 - 2 * z)


# FIGURE C1_part1_topic1_three_ways.gif
#        C1, part 1, "Three ways to talk that you use every day" | topic C1.1
#        only this one: python3 C1/C1_part1_animations_new.py ways
if do('ways'):
    H, N, fr = 640, 132, []
    for k in range(N):
        t = k / 12  # seconds, 11 s
        c = Cv(W, H)
        for i, (a, b, col) in enumerate((('A notice board', 'one writes, many read', SENSE), ('A question', 'one asks, one answers', THINK), ('An order', 'it takes time and reports', ACT))):
            panel(c, i * 420, 400, H, a, b, col, sz=38)
        # 1 notice board
        c.rrect(60, 150, 280, 170, 10, fill=BROWN, stroke=DBR, lw=7)
        n = int(t / 1.1)
        z = smooth((t / 1.1 - n) / 0.35)
        c.rrect(100, 185, 200, 96, 6, fill=WHITE, stroke=LINE, lw=3)
        c.circ(200, 190, 8, fill=ACT)
        c.text(200, 250, f'bus in {12 - n} min', 33, INK, True, 'c')
        person(c, 200, 480, 1.15, SENSE)
        c.text(200, 540, 'writes', 30, SENSE, True, 'c')
        c.arrow(200, 396, 200, 332, SENSE, 5 if z < 1 else 2, 18)
        for x in (70, 330):
            person(c, x, 440, 0.95, GRY)
            c.arrow(x, 356, x + (30 if x < 200 else -30), 328, GRY, 3, 13)
        c.text(200, 610, 'no answer needed', 31, GRY, True, 'c')
        # 2 question and answer
        person(c, 500, 480, 1.25, THINK)
        person(c, 740, 480, 1.25, SENSE)
        c.text(500, 540, 'asks', 30, THINK, True, 'c')
        c.text(740, 540, 'answers', 30, SENSE, True, 'c')
        u = (t % 5.5) / 5.5
        if u < 0.42:
            z = smooth(u / 0.3)
            bubble(c, 540 + 160 * z, 220, 200, 'Which floor?', THINK)
        elif u > 0.5:
            z = smooth((u - 0.5) / 0.3)
            bubble(c, 728 - 170 * z, 300, 150, 'Floor 2.', SENSE)
        c.text(620, 610, 'one question, one answer', 31, GRY, True, 'c')
        # 3 order
        person(c, 920, 480, 1.25, THINK)
        c.text(920, 540, 'orders', 30, THINK, True, 'c')
        cart(c, 1140, 476, 1.05)
        c.text(1140, 540, 'delivers', 30, ACT, True, 'c')
        if t < 1.6:
            bubble(c, 950 + 130 * smooth(t / 1.2), 190, 210, 'Letter to 12!', THINK)
        for j, m in enumerate((9, 6, 3)):
            q = (t - 2.0 - j * 1.9) / 1.5
            if 0 < q < 1.25:
                bubble(c, 1120 - 160 * smooth(q), 270, 150, f'{m} m left', AMB, INK)
        if t > 8.0:
            bubble(c, 1120 - 150 * smooth((t - 8.0) / 1.2), 270, 170, 'Delivered.', GRN)
        go = clamp((t - 1.4) / 6.6)
        c.line([(880, 344), (1190, 344)], LINE, 14)
        c.line([(880, 344), (880 + 310 * go, 344)], GRN if go >= 1 else AMB, 14) if go > 0 else None
        c.rrect(966, 372, 146, 46, 12, fill=WHITE, stroke=ACT if go < 1 else LINE, lw=4)
        c.text(1039, 405, 'cancel', 31, ACT if go < 1 else LINE, True, 'c')
        c.text(1040, 610, 'can be cancelled', 31, GRY, True, 'c')
        fr.append(c.arr())
    j = int(2.9 * 12)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part1_topic1_three_ways.gif', 12, 64, dither='none', hold_first=8)

# FIGURE C1_part1_topic1_cancel.gif
#        C1, part 1, "Cancel: the client asks, the robot brakes" | topic C1.1
if do('cancel'):
    H, N, fr = 600, 126, []
    X = lambda m: 90 + m * 88  # 12 m
    V, A_, tc = 1.6, 1.0, 4.4  # speed, braking, time of the cancel message (sketch: time runs faster)
    for k in range(N):
        t = k / 12
        t0 = 1.4
        tb = tc + 0.45
        if t < t0:
            x, v = 0.0, 0.0
        elif t < tb:
            x, v = V * (t - t0), V
        else:
            q = min(t - tb, V / A_)
            x, v = V * (tb - t0) + V * q - A_ * q * q / 2, V - A_ * q
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        nd(c, 40, 40, 270, 104, 'post office', THINK, 'action client', 34)
        nd(c, 930, 40, 270, 104, 'navigator', SENSE, 'action server', 34)
        c.line([(318, 70), (922, 70)], LINE, 5)
        c.line([(318, 118), (922, 118)], LINE, 5)
        if 0.2 < t < 1.3:
            bubble(c, 410 + 420 * smooth((t - 0.2) / 1.0), 70, 190, 'to room 12!', THINK)
        for j in range(2):
            z = (t - 1.9 - j * 1.2) / 1.0
            if 0 < z < 1:
                bubble(c, 830 - 420 * smooth(z), 118, 150, f'{11.0 - j * 2:.0f} m left', AMB, INK)
        if tc < t < tc + 0.7:
            bubble(c, 410 + 420 * smooth((t - tc) / 0.5), 70, 170, 'cancel!', ACT)
        if t > tb + 1.8:
            z = smooth((t - tb - 1.8) / 1.0)
            bubble(c, 770 - 290 * z, 118, 290, 'cancelled, I stand', GRY)
        c.line([(X(0) - 50, 430), (X(12) + 40, 430)], LINE, 8)
        c.rrect(X(12) - 40, 310, 72, 116, 6, fill=(0.62, 0.42, 0.25))
        c.text(X(12) - 4, 296, 'room 12', 30, GRY, True, 'c')
        cart(c, X(x), 416, 1.5)
        xb, xs = V * (tb - t0), V * (tb - t0) + V * V / 2 / A_
        if t > tb:
            c.line([(X(xb), 452), (X(x), 452)], ACT, 9)
            c.text((X(xb) + X(xs)) / 2, 494, 'braking distance', 32, ACT, True, 'c')
        s_t = 'waits for an order' if t < t0 else 'drives' if t < tb else 'brakes' if v > 0.01 else 'stands, ready for a new order'
        c.text(40, 562, 'robot: ' + s_t, 34, GRN if v < 0.01 and t > tb else INK, True)
        c.text(1200, 562, 'The navigator decides how it stops.', 32, GRY, True, 'r')
        fr.append(c.arr())
    j = int((tb + 1.9 + 0.5) * 12)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part1_topic1_cancel.gif', 12, 64, dither='none', hold_first=10)

# FIGURE C1_part1_topic1_watchdog.gif
#        C1, part 1, "A watchdog turns silence into a stop" | topic C1.1; times from the exercise (Webots)
if do('watchdog'):
    H, fps, fr = 640, 12, []
    X = lambda t: 80 + (t - 4.6) * 190  # the robot drives 1 m/s; x is the time until it would have been there
    for k in range(int(6.2 * fps)):
        t = 4.6 + k / fps
        c = Cv(W, H)
        for r, (a, tend, col) in enumerate((('Without a watchdog', 9.6, ACT), ('WATCHDOG = 0.3', 6.3, GRN))):
            y = r * 325
            c.rrect(1, y + 1, W - 2, 312, 18, fill=LT)
            c.text(28, y + 46, a, 36, col, True)
            x = min(t, tend)
            floor = y + 236
            c.line([(40, floor), (1200, floor)], LINE, 8)
            c.rrect(X(9.6) + 62, floor - 110, 90, 108, 6, fill=(0.62, 0.42, 0.25))
            c.text(X(9.6) + 107, floor - 124, 'box', 30, GRY, True, 'c')
            xd = X(6.0)
            c.line([(xd, floor - 150), (xd, floor + 8)], INK, 3, 1, [10, 10])
            c.text(xd + 12, floor - 126, 'laser driver dies', 30, INK, True)
            for q in np.arange(4.7, min(t, 6.0) + 0.001, 0.1):
                c.circ(X(q), floor + 32, 5, fill=SENSE)
            if t > 6.0:
                c.line([(xd, floor + 32), (X(min(t, tend)), floor + 32)], ACT if r == 0 else AMB, 8)
            crash = r == 0 and t >= tend
            cart(c, X(x), floor - 14, 1.35, ACT if not (r and t >= tend) else GRN)
            if crash:
                for q in range(8):
                    a_ = q * pi / 4 + 0.2
                    c.line([(X(tend) + 62 + 14 * c_(a_), floor - 60 + 14 * s_(a_)), (X(tend) + 62 + 44 * c_(a_), floor - 60 + 44 * s_(a_))], AMB, 7)
            msg_ = ('commands arrive' if t < 6.0 else 'no command: drives on, blind' if t < 9.6 else 'crash after 9.6 s') if r == 0 else ('commands arrive' if t < 6.0 else '0.3 s without a command ...' if t < 6.3 else 'stands since 6.3 s')
            c.text(28, y + 304, msg_, 33, SENSE if t < 6 else col if not (r and t < 6.3) else AMD, True)
            c.text(1200, y + 46, f'{t:.1f} s', 34, GRY, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_topic1_watchdog.gif', fps, 64, dither='none', hold_last=26)

# FIGURE C1_part1_topic1_worker_measured.gif
#        C1, part 1, "Measured: one worker and two workers" | topic C1.1, measured with ROS 2 Lyrical
if do('measured'):
    H, N, fr = 640, 130, []
    g1, g2 = M['gaps']['one worker'], M['gaps']['two workers']
    X = lambda ms: 180 + ms * 0.345
    for k in range(N):
        now = k / N * 3000
        c = Cv(W, H)
        for r, (g, t1, t2) in enumerate(((g1, 'One worker for both jobs', 'the safety check waits for the camera'), (g2, 'Two workers, each with its own job', 'the camera is still slow, the safety check keeps its beat'))):
            y0 = r * 325
            c.rrect(1, y0 + 1, W - 2, 312, 18, fill=LT)
            c.text(24, y0 + 46, t1, 36, INK, True)
            c.text(24, y0 + 84, t2, 31, GRY)
            ys, yv = y0 + 146, y0 + 218
            c.text(24, ys + 10, 'safety', 32, SENSE, True)
            c.text(24, yv + 10, 'camera', 32, THINK, True)
            for y in (ys, yv):
                c.line([(X(0) - 6, y), (X(3000), y)], LINE, 4)
            for v in g['camera_ms']:
                if v < now:
                    c.rrect(X(v), yv - 26, max(4, X(min(now, v + 350)) - X(v)), 52, 8, fill=THINK)
            T = g['times_ms']
            for t in T:
                if t < now:
                    c.rrect(X(t) - 5, ys - 26, 10, 52, 4, fill=SENSE)
            if r == 0:
                for a, b in zip(T, T[1:]):
                    if b - a > 200 and now > b:
                        c.rrect(X(a) + 8, ys - 22, X(b) - X(a) - 16, 44, 6, fill=ACT, a=0.18)
                        c.text((X(a) + X(b)) / 2, ys + 11, 'gap', 31, ACT, True, 'c')
            c.line([(X(now), y0 + 108), (X(now), y0 + 256)], ACT, 3, 0.7)
            L = g['longest_gap_ms']
            done = now > (1260 if r == 0 else 1100)
            c.text(24, y0 + 296, f'longest gap {L:.0f} ms: at 1 m/s the robot drives {int(round(L) / 10 + 0.5)} cm without a check' if done else '', 33, ACT if r == 0 else GRN, True)
            c.text(1216, y0 + 46, f'{now / 1000:.1f} s', 32, GRY, False, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 26 + fr, GIF + 'C1_part1_topic1_worker_measured.gif', 14, 48, dither='none')

# FIGURE C1_part1_topic2_three_answers.gif
#        C1, part 1, "One box, three answers" | topic C1.2; the laser sits 0.10 m in front of the middle, as in the URDF
if do('answers'):
    H, N, fr = 640, 132, []
    sc, O = 250.0, (70, 580)
    X = lambda x, y: (O[0] + x * sc, O[1] - y * sc)
    box, mount = (2.60, 1.70), 0.10

    def ax(c, o, th, L, w=6):
        c.arrow(o[0], o[1], o[0] + L * c_(th), o[1] - L * s_(th), (0.85, 0.23, 0.17), w, 17)
        c.arrow(o[0], o[1], o[0] - L * s_(th), o[1] - L * c_(th), (0.18, 0.62, 0.36), w, 17)

    for k in range(N):
        u = 0.5 - 0.5 * c_(2 * pi * k / N)
        x, y, th = 0.70 + 0.85 * u, 0.55 + 0.25 * s_(pi * u), math.radians(20 + 45 * s_(pi * u) - 8 * u)
        dx, dy = box[0] - x, box[1] - y
        bx, by = c_(th) * dx + s_(th) * dy, -s_(th) * dx + c_(th) * dy
        c = Cv(W, H)
        c.rrect(1, 1, 818, H - 2, 18, fill=LT)
        c.text(24, 46, 'The robot moves, the box does not', 34, INK, True)
        ax(c, X(0, 0), 0, 92)
        c.text(O[0] + 100, O[1] + 40, 'map', 32, INK, True)
        p, q, b = X(x, y), X(x + mount * c_(th), y + mount * s_(th)), X(*box)
        c.line([X(0, 0), p], THINK, 4, 0.8, [8, 12])
        c.line([q, b], ACT, 4)
        c.bot(*p, -th, 58)
        ax(c, p, th, 100, 5)
        c.circ(*q, 14, fill=SENSE, stroke=WHITE, w=3)
        c.rrect(b[0] - 34, b[1] - 34, 68, 68, 8, fill=AMB)
        c.text(b[0], b[1] - 48, 'box', 32, INK, True, 'c')
        c.rrect(840, 1, 398, H - 2, 18, fill=LT)
        f = lambda v: mi(f'{v:.2f}')
        for i, (t, vx, vy, col, s) in enumerate((('in laser_link', bx - mount, by, ACT, 'what the laser measures'), ('in base_link', bx, by, INK, 'plus 0.10 m of mounting'), ('in map', *box, THINK, 'turned, plus the robot’s place'))):
            y0 = 24 + i * 205
            c.text(866, y0 + 36, t, 36, col, True)
            c.text(866, y0 + 74, s, 30, GRY)
            c.text(866, y0 + 132, f'x {f(vx)}  y {f(vy)}', 44, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_topic2_three_answers.gif', 14, 64, dither='none', hold_first=22)

# FIGURE C1_part1_topic3_replay.gif
#        C1, part 1, "Replay: the recorded robot does not obey" | topic C1.3; times of the real recording (1.5 m after 15.3 s)
if do('replay'):
    H, fps, fr = 600, 12, []
    X = lambda t: 110 + (t - 9) * 88  # recorded robot: about 0.3 m/s; box 1.5 m ahead at 15.3 s; it stops at 17.7 s
    for k in range(int(10.6 * fps)):
        t = 9 + k / fps
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(28, 48, 'Recorded yesterday: the robot stops 0.8 m before the box', 34, INK, True)
        fl = 210
        xb = X(15.3) + 1.5 / 0.294 * 88
        for y in (fl, fl + 230):
            c.line([(40, y), (1200, y)], LINE, 8)
            c.rrect(min(xb, 1130) - 6, y - 92, 70, 90, 6, fill=(0.62, 0.42, 0.25))
        cart(c, X(min(t, 17.7)), fl - 14, 1.35, GRY)
        c.text(28, fl + 72, 'Replay today: a new program that wants to stop at 1.5 m', 34, INK, True)
        y = fl + 230
        cart(c, X(min(t, 17.7)), y - 14, 1.35, GRY)
        if t >= 15.3:
            x = X(15.3)
            c.line([(x, y - 118), (x, y + 6)], ACT, 5, 1, [12, 10])
            c.rrect(x - 236, y - 126, 222, 52, 14, fill=THINK)
            c.text(x - 125, y - 90, '15.3 s: “stop!”', 32, WHITE, True, 'c')
            c.line([(x, y + 34), (X(min(t, 17.7)), y + 34)], ACT, 10) if t > 15.4 else None
            c.line([(X(9), y + 34), (x, y + 34)], GRN, 10)
        else:
            c.line([(X(9), y + 34), (X(t), y + 34)], GRN, 10)
        c.text(X(9), y + 80, 'here the data fit', 32, GRN, True)
        if t > 15.6:
            c.text(1200, y + 80, 'here they show a drive that would not have happened', 32, ACT, True, 'r')
        c.text(28, 574, 'The recorded robot drives on, because yesterday it did.' if t > 15.6 else '', 33, INK, True)
        c.text(1200, 574, f'{t:.1f} s', 32, GRY, True, 'r')
        fr.append(c.arr())
    j = int((18.2 - 9) * fps)
    write_gif(fr[j:] + fr[:j], GIF + 'C1_part1_topic3_replay.gif', fps, 48, dither='none', hold_first=16)

# FIGURE C1_part1_topic2_late_pose.gif
#        C1, part 1, "Ask for the moment, not only for the place" | topic C1.2; computed: 90 degrees per second, scans used 0.1 s late
if do('late'):
    H, fps, fr = 640, 12, []
    SEG = [((-2, -1.5), (2.6, -1.5)), ((2.6, -1.5), (2.6, 1.6)), ((2.6, 1.6), (-2, 1.6)), ((-2, 1.6), (-2, -1.5)), ((1.4, 0.3), (1.9, 0.3)), ((1.4, 0.3), (1.4, 0.8)), ((1.4, 0.8), (1.9, 0.8)), ((1.9, 0.8), (1.9, 0.3))]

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

    w, late = math.radians(90), 0.1
    PH = [(0, 1.6, 0, 'stands'), (1.6, 3.9, 1, 'turns to the left'), (3.9, 5.1, 0, 'stands'), (5.1, 7.4, -1, 'turns to the right'), (7.4, 8.0, 0, 'stands')]

    def head(t):
        return sum(s * w * (min(max(t, a), b) - a) for a, b, s, _ in PH)

    r, PT = np.random.default_rng(1), [[], []]
    for k in range(int(8.0 * fps)):
        t = k / fps
        th, new = head(t - late), head(t)  # the scan was measured at t - late, and it is used at t
        for i in range(k % 4, 360, 4):
            a = math.radians(i)
            q = ray(0, 0, th + a) + r.normal() * 0.008
            for n, h in enumerate((th, new)):
                PT[n].append((q * c_(h + a), q * s_(h + a)))
        c = Cv(W, H)
        for n, (t1, t2, col) in enumerate((('The place at the time of the scan', 'thin walls', GRN), ('The newest place, 0.1 s later', 'in the turn: walls 9° beside their place', ACT))):
            x0 = n * 630
            panel(c, x0, 610, H, t1, t2, INK)
            P = lambda p: (x0 + 268 + p[0] * 118, 350 - p[1] * 118)
            for a, b in SEG:
                c.line([P(a), P(b)], LINE, 9)
            for p in PT[n]:
                c.circ(*P(p), 2.6, fill=col)
            c.bot(*P((0, 0)), -new, 30)
        s = next(x[3] for x in PH if t < x[1])
        c.text(305, 604, 'The robot ' + s, 33, INK, True, 'c')
        c.text(935, 604, 'The robot ' + s, 33, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_topic2_late_pose.gif', fps, 48, dither='none', hold_last=30)
