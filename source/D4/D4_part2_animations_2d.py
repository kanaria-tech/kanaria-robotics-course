import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
R4 = ROOT + '/D4/'


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


# ---- radio in a building: simple textbook model of the signal, robot falls back to its own small network

# FIGURE D4_part2_slide17_topic5_pipe.gif
#        D4, part 2, slide "Many answers, or fresh answers?" | topic D4.5
#        only this one: python3 D4/D4_part2_animations_2d.py pipe
if do('pipe'):
    W, H = 1240, 700
    st = [('Camera', 10, SENSE), ('Network', 25, ACT), ('Steer', 10, THINK)]
    T = 200
    fr = []
    X = lambda t: 180 + t / T * 1030
    A = []
    t = 0
    while t < T:
        for i, (n, d, c_) in enumerate(st):
            A.append((i, t, t + d, len(A) // 3))
            t += d
    B = []
    free = [0, 0, 0]
    j = 0
    while True:
        t0 = free[0]
        s0 = max(t0, 0)
        e0 = s0 + 10
        s1 = max(e0, free[1])
        s0 = s1 - 10
        e0 = s1
        e1 = s1 + 25
        s2 = max(e1, free[2])
        e2 = s2 + 10
        free = [max(e0, free[1] - 10 + 25 - 0) if 0 else e0 + 15, e1, e2]
        B += [(0, s0, e0, j), (1, s1, e1, j), (2, s2, e2, j)]
        j += 1
        if s0 > T:
            break
    done = lambda L, t: sum(1 for i, a, b, _ in L if i == 2 and b <= t + 1e-6)
    print('serial', done(A, 1e9), 'per', T, ' pipelined last', B[-6:])
    for f in range(0, 101):
        t = f * 2.0
        c = Cv(W, H)
        for q, (L, nm, sub) in enumerate(((A, 'One after the other', 'a new picture every 45 ms'), (B, 'All at the same time', 'a new picture every 25 ms'))):
            y0 = q * 352
            c.rrect(1, y0 + 1, W - 2, 346, 18, fill=LT)
            c.text(24, y0 + 48, nm, 36, INK, True)
            c.text(24, y0 + 84, sub, 29, GRY)
            c.text(1210, y0 + 66, f'{done(L,t)} answers', 44, GRN if q else ACT, True, 'r')
            for i, (n, d, col) in enumerate(st):
                y = y0 + 110 + i * 72
                c.text(24, y + 38, n, 31, col, True)
                c.line([(180, y + 58), (1210, y + 58)], LINE, 2)
            for i, a, b, j in L:
                if a < t and a < T:
                    y = y0 + 110 + i * 72
                    e = min(b, t, T)
                    bar(c, X(a) + 1.5, y, X(e) - X(a) - 3, 54, st[i][2])
                    (c.text((X(a) + X(min(b, T))) / 2, y + 39, str(j + 1), 30, WHITE, True, 'c') if e >= (a + min(b, T)) / 2 + 4 and b <= T + 2 else None)
            c.line([(X(min(t, T)), y0 + 100), (X(min(t, T)), y0 + 330)], INK, 3, 0.5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide17_topic5_pipe.gif', 12, 64, dither='none', hold_last=30)
# ---- the queue of old pictures

# FIGURE D4_part2_slide18_topic5_queue.gif
#        D4, part 2, slide "A little too slow, every second" | topic D4.5
#        only this one: python3 D4/D4_part2_animations_2d.py queue
if do('queue'):
    W, H = 1240, 700
    fr = []
    fps = 30
    proc = 0.040
    T = 60
    F = []

    def person(c, x, y, col, a=1, s=1.0):
        c.circ(x, y - 78 * s, 17 * s, fill=col, a=a)
        c.rrect(x - 16 * s, y - 58 * s, 32 * s, 58 * s, 13 * s, fill=col, a=a)

    # only the newest: the network starts again as soon as it is free, with the newest picture that it has not used yet
    a_, used, free = [], -1, 0.0
    while free < T:
        k = int(free * fps + 1e-9)
        if k == used:
            k, free = k + 1, (k + 1) / fps
        used, free = k, free + proc
        a_.append(free - k / fps)                                      # age of the picture when its answer is ready
    lo, hi = min(a_), max(a_)
    print('newest only: age from', lo, 'to', hi)

    px = lambda t: 620 + 430 * s_(2 * pi * t / 14.0)
    for f in range(121):
        t = f * 0.5
        c = Cv(W, H)
        n_done = min(int(t / proc), int(t * fps))
        taken = n_done / fps
        w = max(0, int(t * fps) - n_done)
        ages = (t - taken, min(t, proc + 0.5 / fps))
        for q, (nm, age, col) in enumerate((('Keeps every picture', ages[0], ACT), ('Keeps only the newest', ages[1], GRN))):
            y0 = q * 352
            c.rrect(1, y0 + 1, W - 2, 346, 18, fill=LT)
            c.text(24, y0 + 48, nm, 36, col, True)
            c.text(24, y0 + 84, f'pictures waiting: {w}' if q == 0 else 'pictures waiting: at most 1', 30, GRY)
            c.text(1210, y0 + 50, f'{age:.1f} s old' if q == 0 else f'{lo:.2f} to {hi:.2f} s old', 46, col, True, 'r')
            c.text(1210, y0 + 88, 'the picture the robot reacts to', 29, GRY, al='r')
            g_ = y0 + 290
            c.line([(40, g_), (1200, g_)], GRY, 4)
            person(c, px(t), g_, INK, 1, 1.35)
            tb = max(0, t - age)
            c.rrect(px(tb) - 44, g_ - 150, 88, 156, 10, stroke=col, lw=7)
            c.text(px(t), g_ + 38, 'person', 28, INK, al='c')
            if abs(px(t) - px(tb)) > 120:
                c.text(px(tb), g_ + 38, 'robot sees', 28, col, True, 'c')
        c.text(620, 48, f'minute 0:{int(t):02d}' if t < 60 else 'minute 1:00', 34, INK, True, 'c')
        fr.append(c.arr())
    print('after 60 s waiting', w, 'age', ages[0])
    write_gif(fr, GIF + 'D4_part2_slide18_topic5_queue.gif', 12, 64, dither='none', hold_last=22)
# ---- two places for the software

