"""New pictures and animations of D4, part 1 (rework of December 2026).

    .venv/bin/python D4/D4_part1_new_pictures.py              all
    .venv/bin/python D4/D4_part1_new_pictures.py restart luck  only these
If the drawing library cairo is not found on a Mac:  export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import json

do = do_(sys.argv[1:])
AMBT = (0.72, 0.46, 0.05)  # dark amber for text


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


def card(c, x, y, w, h, col=LT):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=col)


def png(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name, c.w, 'x', c.h)


def wob(c, x, y, th, s=1.0):
    """balancing robot from the side, wheel centre at x, y; th > 0 leans to the right"""
    k = c.c
    k.save()
    k.translate(x, y)
    c.circ(0, 0, 36 * s, fill=INK)
    [c.line([(0, 0), (29 * s * c_(x * 0.03 + a), 29 * s * s_(x * 0.03 + a))], AMB, 5 * s) for a in (0, 2.094, 4.189)]
    c.circ(0, 0, 8 * s, fill=WHITE)
    k.rotate(th)
    c.rrect(-34 * s, -52 * s, 68 * s, 46 * s, 8, fill=SENSE)
    c.line([(-8 * s, -50 * s), (-8 * s, -240 * s)], GRY, 9 * s)
    c.line([(8 * s, -50 * s), (8 * s, -240 * s)], GRY, 9 * s)
    c.rrect(-20 * s, -160 * s, 40 * s, 62 * s, 5, fill=THINK)
    c.rrect(-9 * s, -140 * s, 18 * s, 20 * s, 3, fill=AMB)
    c.rrect(-62 * s, -252 * s, 124 * s, 12 * s, 4, fill=INK)
    c.rrect(-17 * s, -290 * s, 34 * s, 38 * s, 5, fill=WHITE, stroke=GRY, lw=3)
    k.restore()


# FIGURE D4_part1_opening_restart.gif
#        D4, part 1, slide "One computer for everything? Then it must never restart" | Opening
#        Plane model of the exercise robot (D4_part1_balancing_robot.py). At 2.5 s the only computer (left) stops: the wheels keep their last speed.
#        only this one: python3 D4/D4_part1_new_pictures.py restart
if do('restart'):
    import D4_part1_balancing_robot as bal

    J = json.load(open(ROOT + '/D4/D4_part1_balancing_robot.json'))
    N = bal.Net([np.array(w) for w in J['W']], [np.array(b) for b in J['b']])
    STOP, T = 2.5, 7.0
    bal.ref = lambda t: 0.55 * min(t, STOP) - 0.7  # the goal moves; after the restart the last goal stays

    class Dies:
        n = 0

        def __call__(s, st):
            s.n += 1
            return N(st) if (s.n - 1) * 0.01 < STOP else 0.0

    def run(net):
        L = []
        r = bal.sim(net, T=T, comp=0.002, push=[], log=L)
        return r, np.array(L)

    # the robot starts at x = 0 in the model; the goal starts at -0.7, so we begin to draw when it has caught up
    a, A = run(Dies())
    b, B = run(N)
    print('one computer:', a, ' several computers:', b)
    W, H = 1240, 800
    fr = []
    T0 = 1.0
    for t in np.arange(T0, T, 1 / 14):
        c = Cv(W, H)
        for j, (L, r_, nm) in enumerate(((A, a, 'One computer for everything'), (B, b, 'Several computers'))):
            x0 = j * 630
            card(c, x0, 0, 610, H)
            c.text(x0 + 24, 52, nm, 40, INK, True)
            q = L[min(int(t / 0.02), len(L) - 1)]
            th, x = q[1], x0 + 250 + q[2] * 190
            if r_['fell'] and t >= r_['fell']:
                u = min(1, (t - r_['fell']) / 0.22)
                sg = np.sign(q[1])
                th = sg * (abs(q[1]) + (1.53 - abs(q[1])) * u * u)
                x = x + (x0 + (262 if sg > 0 else 380) - x) * ease(u)
            c.line([(x0 + 24, 480), (x0 + 586, 480)], INK, 4)
            c.line([(x0 + 520, 480), (x0 + 520, 240)], GRY, 5)
            c.line([(x0 + 520, 242), (x0 + 578, 264), (x0 + 520, 288)], ACT, 2, close=True, fill=ACT)
            wob(c, x, 446, th, 1.05)
            down = t >= STOP
            if j == 0:
                rows = [('Language, map, camera, balance, wheels', down)]
            else:
                rows = [('Language, map, camera', down), ('Balance, wheels', False)]
            for i, (tx, off) in enumerate(rows):
                y = 520 + i * 134
                c.rrect(x0 + 24, y, 562, 116, 12, fill=mix(WHITE, GRY, 0.22) if off else WHITE, stroke=GRY if off else (THINK if i == 0 else ACT), lw=4)
                c.text(x0 + 46, y + 46, tx, 31, GRY if off else INK, True)
                c.text(x0 + 46, y + 90, 'restarts, about half a minute' if off else 'works', 31, ACT if off else GRN, True)
            if j == 0 and r_['fell'] and t > r_['fell'] + 0.1:
                c.text(x0 + 586, 104, 'falls', 42, ACT, True, 'r')
            if j == 1 and t > 4.2:
                c.text(x0 + 586, 104, 'stands and waits', 42, GRN, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_opening_restart.gif', 14, 80, dither='none', hold_last=34)

# FIGURE D4_part1_opening_wires.png
#        D4, part 1, slide "Three more reasons: wires, time, and faults" | Opening
#        only this one: python3 D4/D4_part1_new_pictures.py wires
if do('wires'):
    W, H = 1240, 760
    c = Cv(W, H)
    # joints of the humanoid of the title picture: 6 per leg, 7 per arm, 3 in the waist = 29
    P = lambda s: (
        [[(0, 330), (s * 46, 352), (s * 58, 372), (s * 60, 398), (s * 66, 500), (s * 70, 592), (s * 74, 618)]]
        + [[(0, 210), (s * 86, 196), (s * 104, 216), (s * 110, 244), (s * 132, 316), (s * 152, 386), (s * 158, 410), (s * 162, 434)]]
    )
    limbs = P(-1) + P(1) + [[(0, 250), (0, 292), (0, 314), (0, 336)]]
    n = sum(len(q) - 1 for q in limbs)
    print('joints', n, 'wires', 7 * n)
    for j, (nm, sub, col) in enumerate((('All wires to the middle', f'{n} × 7 = {7*n} wires', ACT), ('A small computer in each joint', '4 wires: 2 for power, 2 for data', SENSE))):
        x0 = j * 630
        card(c, x0, 0, 610, H)
        c.text(x0 + 24, 50, nm, 38, INK, True)
        c.text(x0 + 24, H - 28, sub, 38, col, True)
        ox, oy = x0 + 305, 20
        body = (0.80, 0.85, 0.89)
        c.circ(ox, oy + 112, 40, fill=body)
        c.line([(ox, oy + 215), (ox, oy + 320)], body, 118)
        for q in limbs[:4]:
            c.line([(ox + a, oy + b) for a, b in q[1:]], body, 44)
        hub = (ox, oy + 232)
        for q in limbs:
            J_ = [(ox + a, oy + b) for a, b in q[1:]]
            if j == 0:
                for i, p in enumerate(J_):
                    way = [p] + J_[:i][::-1] + [hub]
                    for k in range(3):
                        o = (k - 1) * 2.6 + (i - len(J_) / 2) * 5.2
                        c.line([(u + o * (1 if p[0] >= ox else -1), v + o * 0.35) for u, v in way], ACT, 1.6, 0.75)
            else:
                c.line([hub] + J_, SENSE, 6)
            for p in J_:
                (c.circ(*p, 8, fill=INK) if j == 0 else (c.rrect(p[0] - 11, p[1] - 11, 22, 22, 4, fill=ACT, stroke=WHITE, lw=2)))
        c.rrect(hub[0] - 40, hub[1] - 34, 80, 68, 8, fill=THINK, stroke=WHITE, lw=4)
    png(c, 'D4_part1_opening_wires.png')

# FIGURE D4_part1_topic1_four_words.png
#        D4, part 1, slide "Four words: network, weight, training, inference" | topic D4.1. The colours are the true weights of the exercise.
#        only this one: python3 D4/D4_part1_new_pictures.py words
if do('words'):
    J = json.load(open(ROOT + '/D4/D4_part1_balancing_robot.json'))
    W, H = 1240, 700
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    X = [330, 560, 790, 960]
    Y = [np.linspace(150, 520, 4), np.linspace(64, 606, 16), np.linspace(64, 606, 16), np.array([335.0])]
    k = 0
    for l, w in enumerate(J['W']):
        w = np.array(w)
        o = np.argsort(abs(w).ravel())
        for e in o:
            i, m = np.unravel_index(e, w.shape)
            v = w[i, m] / 1.6
            c.line([(X[l], Y[l][i]), (X[l + 1], Y[l + 1][m])], ACT if v > 0 else THINK, 1 + 3.5 * min(1, abs(v)), 0.12 + 0.75 * min(1, abs(v)))
            k += 1
    print('lines', k)
    for x, y in zip(X, Y):
        [c.circ(x, q, 13, fill=WHITE, stroke=INK, w=3) for q in y]
    for t, y in zip(('lean', 'speed of leaning', 'place', 'speed'), Y[0]):
        c.text(300, y + 10, t, 31, SENSE, True, 'r')
    c.text(990, 325, 'command for', 31, ACT, True)
    c.text(990, 361, 'the wheels', 31, ACT, True)
    c.text(24, 672, '4 numbers go in', 31, GRY)
    c.text(675, 672, 'each of the 336 lines is one weight', 31, GRY, al='c')
    c.text(1216, 672, '1 comes out', 31, GRY, al='r')
    png(c, 'D4_part1_topic1_four_words.png')

# FIGURE D4_part1_topic2_two_filters.png
#        D4, part 1, slide "Why it went blind: one ruler for large and small" | topic D4.2. True weights of one layer of YOLOX-nano.
#        only this one: python3 D4/D4_part1_new_pictures.py filters
if do('filters'):
    import onnx

    g_ = onnx.load(ROOT + '/D4/models/yolox_nano.onnx')
    L = [onnx.numpy_helper.to_array(i) for i in g_.graph.initializer if list(i.dims) == [16, 1, 3, 3]]
    w = min(L, key=lambda q: abs(abs(q).max() - 11.37))
    m = abs(w).reshape(16, -1).max(1)
    big, small = w[m.argmax()].ravel(), w[m.argmin()].ravel()
    st = m.max() / 127
    print('step', st, 'half', st / 2, 'filters that disappear', (m < st / 2).sum(), 'of 16')
    W, H = 1240, 700
    c = Cv(W, H)
    card(c, 0, 0, W, 215)
    c.text(24, 48, 'Largest filter: weights up to 11.4', 36, SENSE, True)
    c.text(1216, 48, 'the ruler: 255 marks', 31, GRY, al='r')
    X = lambda v: 620 + v / 11.6 * 580
    [c.line([(X(q * st), 150), (X(q * st), 166)], GRY, 1.4) for q in range(-127, 128)]
    c.line([(X(-11.4), 150), (X(11.4), 150)], INK, 3)
    [c.circ(X(v), 120, 11, fill=SENSE, stroke=WHITE, w=2) for v in big]
    for v in (-10, -5, 0, 5, 10):
        c.text(X(v), 200, mi(v), 29, GRY, al='c')
    card(c, 0, 235, W, 230)
    c.text(24, 283, 'Weakest filter, 60 times enlarged: weights up to 0.03', 36, ACT, True)
    X = lambda v: 620 + v / 0.195 * 580
    c.rrect(X(-st / 2), 318, X(st / 2) - X(-st / 2), 84, 8, fill=mix(LT, ACT, 0.22))
    c.line([(X(-0.19), 402), (X(0.19), 402)], INK, 3)
    for q in (-2, -1, 0, 1, 2):
        c.line([(X(q * st), 388), (X(q * st), 418)], INK, 5)
        c.text(X(q * st), 450, mi(f'{q*st:.2f}') if q else '0', 30, INK if q else ACT, True, 'c')
    [c.circ(X(v), 362, 10, fill=ACT, stroke=WHITE, w=2) for v in small]
    c.text(X(st / 2) + 16, 370, 'all nine are nearest to 0', 31, ACT, True)
    card(c, 0, 485, W, 215)
    c.text(24, 533, 'The same filter with its own ruler', 36, GRN, True)
    X = lambda v: 620 + v / 0.0325 * 580
    s2 = m.min() / 127
    [c.line([(X(q * s2), 635), (X(q * s2), 651)], GRY, 1.4) for q in range(-127, 128)]
    c.line([(X(-m.min()), 635), (X(m.min()), 635)], INK, 3)
    [c.circ(X(v), 605, 11, fill=GRN, stroke=WHITE, w=2) for v in small]
    for v in (-0.03, 0, 0.03):
        c.text(X(v), 684, mi(v), 29, GRY, al='c')
    png(c, 'D4_part1_topic2_two_filters.png')

# FIGURE D4_part1_topic4_train.png
#        D4, part 1, slide "In time means: before the deadline" | topic D4.4. Invented example with two travellers.
#        only this one: python3 D4/D4_part1_new_pictures.py train
if do('train'):
    A_ = [5, 4, 5, 3, 4, 5, 4, 4, 5, 3]
    B_ = [30, 28, 31, -4, 29, 30, 27, 32, -7, 30]
    print('minutes before 8:00 on average', np.mean(A_), np.mean(B_), 'missed', sum(v < 0 for v in A_), sum(v < 0 for v in B_))
    W, H = 1240, 700
    c = Cv(W, H)
    for j, (nm, d, col, t1) in enumerate((('Ayşe', A_, SENSE, 'on average 7:56'), ('Can', B_, ACT, 'on average 7:37'))):
        x0 = j * 630
        card(c, x0, 0, 610, H)
        c.text(x0 + 24, 54, nm, 44, col, True)
        c.text(x0 + 586, 54, t1, 34, INK, True, 'r')
        Y = lambda m: 200 + m * 10.5
        c.rrect(x0 + 90, Y(-10.5), 496, 110, 6, fill=mix(LT, ACT, 0.16))
        c.line([(x0 + 90, Y(0)), (x0 + 586, Y(0))], INK, 4)
        c.text(x0 + 100, Y(-10.5) + 32, 'the train has left', 30, ACT, True)
        for v, l in ((0, '8:00'), (15, '7:45'), (30, '7:30')):
            c.text(x0 + 82, Y(v) + 10, l, 29, INK if v == 0 else GRY, v == 0, 'r')
            c.line([(x0 + 90, Y(v)), (x0 + 586, Y(v))], GRY, 1.5, 0.5) if v else None
        for i, v in enumerate(d):
            x = x0 + 118 + i * 49.5
            late = v < 0
            c.circ(x, Y(v), 15, fill=ACT if late else SENSE, stroke=WHITE, w=3)
            (c.line([(x - 6, Y(v) - 6), (x + 6, Y(v) + 6)], WHITE, 4), c.line([(x - 6, Y(v) + 6), (x + 6, Y(v) - 6)], WHITE, 4)) if late else None
            c.text(x, 598, str(i + 1), 29, GRY, al='c')
        c.text(x0 + 24, 598, 'day', 29, GRY)
        k = sum(v < 0 for v in d)
        c.text(x0 + 24, 662, f'{k} trains missed' if k else 'no train missed', 40, ACT if k else GRN, True)
    png(c, 'D4_part1_topic4_train.png')

# FIGURE D4_part1_topic4_sleep.png
#        D4, part 1, slide "Say when, not how long" | topic D4.4
#        only this one: python3 D4/D4_part1_new_pictures.py sleep
if do('sleep'):
    W, H = 1240, 620
    c = Cv(W, H)
    X = lambda t: 60 + t * 112
    for j, (nm, per, col, tx) in enumerate((('Work 0.5 ms, then sleep(2 ms)', 2.5, ACT, '4 rounds in 10 ms'), ('Work 0.5 ms, then sleep until the next appointment', 2.0, GRN, '5 rounds in 10 ms'))):
        y0 = j * 315
        card(c, 0, y0, W, 300)
        c.text(24, y0 + 50, nm, 36, INK, True)
        c.text(1216, y0 + 50, tx, 36, col, True, 'r')
        for q in range(0, 11, 2):
            c.line([(X(q), y0 + 84), (X(q), y0 + 232)], GRY, 3, 0.8, [3, 9])
            c.text(X(q), y0 + 270, f'{q} ms' if q in (0, 10) else str(q), 30, GRY, al='c')
        t = 0
        i = 1
        while t < 10 - 1e-9:
            c.rrect(X(t), y0 + 120, X(t + 0.5) - X(t), 76, 6, fill=col)
            c.rrect(X(t + 0.5) + 3, y0 + 146, X(t + per) - X(t + 0.5) - 6, 24, 6, fill=mix(LT, GRY, 0.35))
            c.text((X(t) + X(t + 0.5)) / 2, y0 + 168, str(i), 30, WHITE, True, 'c')
            t += per
            i += 1
        if j == 0:
            c.text(X(5) + 78, y0 + 114, 'too late: 0.5, 1, 1.5 ms ...', 30, ACT)
    png(c, 'D4_part1_topic4_sleep.png')

# FIGURE D4_part1_exercise_luck.png
#        D4, part 1, slide "Was it luck? Twenty runs with other pauses" | Exercise. Every point is one run in Webots (D4_part1_webots_variants.py luck).
#        only this one: python3 D4/D4_part1_new_pictures.py luck
if do('luck'):
    V = json.load(open(ROOT + '/D4/D4_part1_webots_variants.json'))
    PUSH = [3 + 5 * i + 0.37 * ((i * 7) % 5) for i in range(8)]
    W, H = 1240, 700
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    X = lambda t: 285 + t / 42 * 690
    for t in PUSH:
        c.line([(X(t), 70), (X(t), 610)], AMB, 5, 0.75)
    c.text(X(21), 46, 'vertical lines: the eight pushes', 30, AMBT, True, 'c')
    c.text(1216, 46, 'fell', 32, ACT, True, 'r')
    for r, (s, a, b) in enumerate((('80 every 1.0', '80 ms', 'about every 1 s'), ('120 every 2.0', '120 ms', 'about every 2 s'), ('150 every 2.0', '150 ms', 'about every 2 s'), ('120 every 1.0', '120 ms', 'about every 1 s'))):
        y = 84 + r * 132
        q = [V[k] for k in V if k.startswith(f'luck {s} ')]
        c.text(24, y + 50, a, 40, INK, True)
        c.text(24, y + 86, b, 30, GRY)
        c.line([(X(0), y + 108), (X(42), y + 108)], GRY, 2, 0.6)
        put = []  # a point that would cover another one goes one row up
        for z in sorted(z['fell'] for z in q if z['fell']):
            n_ = next(n for n in range(20) if all(abs(X(z) - x_) >= 23 for x_, m in put if m == n))
            put.append((X(z), n_))
            c.circ(X(z), y + 92 - n_ * 23, 11, fill=ACT, stroke=WHITE, w=2)
        k = sum(1 for z in q if z['fell'])
        c.text(1216, y + 78, f'{k} of {len(q)}', 44, ACT, True, 'r')
    for t in (0, 10, 20, 30, 40):
        c.text(X(t), 652, f'{t} s', 30, GRY, al='c')
    c.text(X(21), 688, 'time of the fall', 30, GRY, al='c')
    png(c, 'D4_part1_exercise_luck.png')

# FIGURE D4_part1_G1_roofline.png
#        D4, part 1, Go deeper D4.G1. Orin Nano: 33 TOPS (8 bits, dense) and 102 GB/s are statements of the maker, December 2026.
#        only this one: python3 D4/D4_part1_new_pictures.py roofline
if do('roofline'):
    W, H = 1240, 720
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    PK, BW = 33e12, 102e9
    X = lambda v: 150 + (np.log10(v) - 0) / 4 * 1010
    Y = lambda v: 610 - (np.log10(v) - 10.7) / 3.3 * 520
    for e in range(0, 5):
        c.line([(X(10**e), 80), (X(10**e), 610)], LINE, 2)
        c.text(X(10**e), 650, f'{10**e:,}', 30, GRY, al='c')
    for v, l in ((1e11, '0.1'), (1e12, '1'), (1e13, '10')):
        c.line([(150, Y(v)), (1190, Y(v))], LINE, 2)
        c.text(138, Y(v) + 10, l, 30, GRY, al='r')
    c.text(24, 44, 'Speed at most (trillion operations per second)', 31, INK, True)
    c.text(1190, 694, 'operations for each byte that moves from or to the memory', 31, INK, True, 'r')
    kn = PK / BW
    print('knee at', kn, 'operations per byte')
    c.line([(X(1), Y(BW)), (X(kn), Y(PK))], SENSE, 9)
    c.line([(X(kn), Y(PK)), (X(1e4), Y(PK))], THINK, 9)
    c.text(X(1500), Y(PK) - 22, '33: all units busy', 32, THINK, True, 'c')
    k = c.c
    k.save()
    k.translate(X(22), Y(22 * BW) - 24)
    k.rotate(math.atan2(Y(PK) - Y(BW), X(kn) - X(1)))
    c.text(0, 0, 'memory: 102 GB per second', 32, SENSE, True, 'c')
    k.restore()
    for ops, nm, col, dx, dy in ((2, 'language model, 8 bits', ACT, 26, 44), (4, 'language model, 4 bits', ACT, 26, 44), (606, 'YOLOX-nano, 8 bits', ACT, 60, 60)):
        v = min(PK, ops * BW)
        print(nm, v / 1e12, 'TOPS', v / PK)
        c.circ(X(ops), Y(v), 14, fill=col, stroke=WHITE, w=3)
        c.text(X(ops) + dx, Y(v) + dy, nm + (f': {v/1e12:.1f}' if ops < 10 else ''), 31, INK, True, 'c' if ops > 10 else 'l')
    png(c, 'D4_part1_G1_roofline.png')

# FIGURE D4_part1_G4_staircase.png
#        D4, part 1, Go deeper D4.G4 | slope of the rounding, and the slope that is used instead
#        only this one: python3 D4/D4_part1_new_pictures.py stairs
if do('stairs'):
    W, H = 1240, 620
    c = Cv(W, H)
    for j, (nm, sub) in enumerate((('Forwards: round', 'the marks −3 to 3'), ('Backwards: pretend', 'slope 1 on the ruler, 0 outside'))):
        x0 = j * 630
        card(c, x0, 0, 610, H)
        c.text(x0 + 24, 50, nm, 38, INK, True)
        c.text(x0 + 24, 88, sub, 31, GRY)
        X = lambda v: x0 + 305 + v * 58
        Y = lambda v: 345 - v * 58
        c.line([(X(-4.6), Y(0)), (X(4.6), Y(0))], GRY, 3)
        c.line([(X(0), Y(-3.9)), (X(0), Y(3.7))], GRY, 3)
        for q in range(-3, 4):
            if q:
                c.text(X(q), Y(0) + 36, mi(q), 29, GRY, al='c')
        if j == 0:
            for q in range(-3, 4):
                a = -4.6 if q == -3 else q - 0.5
                b = 4.6 if q == 3 else q + 0.5
                c.line([(X(a), Y(q)), (X(b), Y(q))], THINK, 8)
            c.text(X(1.2), Y(-2.9), 'slope 0 almost', 32, ACT, True)
            c.text(X(1.2), Y(-3.5), 'everywhere', 32, ACT, True)
        else:
            c.line([(X(-4.6), Y(-3)), (X(-3), Y(-3)), (X(3), Y(3)), (X(4.6), Y(3))], SENSE, 8)
            c.text(X(0.5), Y(-1.7), 'the correction', 32, SENSE, True)
            c.text(X(0.5), Y(-2.3), 'passes unchanged', 32, SENSE, True)
    png(c, 'D4_part1_G4_staircase.png')

# FIGURE D4_part1_G6_two_of_four.png
#        D4, part 1, Go deeper D4.G6 | which weights stay: single ones, two of four, whole rows
#        only this one: python3 D4/D4_part1_new_pictures.py two
if do('two'):
    W, H = 1240, 560
    c = Cv(W, H)
    r = np.random.default_rng(3)
    w = r.normal(size=(8, 8))
    K = []
    t = np.sort(abs(w).ravel())[32]
    K.append(abs(w) >= t)
    k2 = np.zeros((8, 8), bool)
    for i in range(8):
        for g0 in (0, 4):
            k2[i, g0 + np.argsort(-abs(w[i, g0 : g0 + 4]))[:2]] = True
    K.append(k2)
    k3 = np.zeros((8, 8), bool)
    k3[np.argsort(-(w**2).sum(1))[:4]] = True
    K.append(k3)
    print('kept share of the squared weights', [(w[q] ** 2).sum() / (w**2).sum() for q in K], [int(q.sum()) for q in K])
    for j, (nm, sub, q) in enumerate((('Single weights', 'free choice', K[0]), ('Two of four', 'two in every group', K[1]), ('Whole rows', 'the matrix is smaller', K[2]))):
        x0 = j * 418
        card(c, x0, 0, 404, H)
        c.text(x0 + 24, 48, nm, 38, INK, True)
        c.text(x0 + 24, 86, sub, 31, GRY)
        for i in range(8):
            for m in range(8):
                x = x0 + 34 + m * 41 + (8 if m > 3 and j == 1 else 0)
                y = 112 + i * 41
                (c.rrect(x, y, 36, 36, 6, fill=mix(LT, ACT if w[i, m] > 0 else THINK, min(1, 0.25 + abs(w[i, m]) / 2))) if q[i, m] else c.rrect(x, y, 36, 36, 6, fill=WHITE))
        c.text(x0 + 24, 492, f'keeps {100*(w[q]**2).sum()/(w**2).sum():.0f}%', 38, INK, True)
        c.text(x0 + 24, 530, 'of the squared weights', 31, GRY)
    png(c, 'D4_part1_G6_two_of_four.png')


def simulate(tasks, T, edf=False, dt=0.05):
    """tasks: (name, period, work). fixed priorities in this order, or the earliest deadline first"""
    q, run, done = [], [], []
    for i in range(int(round(T / dt))):
        t = i * dt
        for k, (nm, P, C) in enumerate(tasks):
            if abs((t + 1e-9) % P) < dt / 2:
                q.append([k, t, C, t + P])
        q.sort(key=lambda z: (z[3], z[0]) if edf else (z[0], z[1]))
        run.append(q[0][0] if q else -1)
        if q:
            q[0][2] -= dt
            if q[0][2] <= 1e-9:
                done.append((q[0][0], q[0][1], t + dt, q[0][3]))
                q.pop(0)
    return run, done


def lanes(c, x0, y0, X, tasks, run, done, T, cols, dt=0.05, hh=62):
    for k, (nm, P, C) in enumerate(tasks):
        y = y0 + k * (hh + 22)
        c.text(x0, y + 34, nm, 33, cols[k], True)
        c.text(x0, y + 64, f'{C:g} ms every {P} ms', 29, GRY)
        c.line([(X(0), y + hh), (X(T), y + hh)], LINE, 3)
        for s in np.arange(0, T + 0.01, P):
            c.line([(X(s), y - 2), (X(s), y + hh)], GRY, 2.5, 0.8)
        i = 0
        while i < len(run):
            if run[i] == k:
                e = i
                while e < len(run) and run[e] == k:
                    e += 1
                bar(c, X(i * dt), y + 14, X(e * dt) - X(i * dt) - 1, hh - 16, cols[k])
                i = e
            else:
                i += 1
        for q, s, e, d in done:
            if q == k and e > d + 1e-6:
                x = X(e)
                c.line([(x - 11, y - 2), (x + 11, y + 20)], ACT, 6)
                c.line([(x - 11, y + 20), (x + 11, y - 2)], ACT, 6)


# FIGURE D4_part1_topic4_camera_worst.png
#        D4, part 1, slide "How late is the camera at worst?" and Go deeper D4.G8
#        only this one: python3 D4/D4_part1_new_pictures.py worst
if do('worst'):
    TK = [('Wheels', 5, 1.0), ('Balance', 10, 2.0), ('Camera', 40, 14.0)]
    run, done = simulate(TK, 40)
    print([(TK[k][0], round(e - s, 2)) for k, s, e, d in done if s == 0])
    W, H = 1240, 480
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    X = lambda t: 290 + t / 40 * 920
    c.text(24, 50, 'All three become ready at the same moment', 36, INK, True)
    lanes(c, 24, 88, X, TK, run, done, 40, [ACT, AMBT, SENSE])
    y = 340
    c.line([(X(25), 88), (X(25), y + 30)], INK, 4, 1, [4, 10])
    c.text(X(25) + 14, y + 24, 'camera ready: 25 ms', 34, SENSE, True)
    c.line([(X(40), 88), (X(40), y + 30)], INK, 4)
    for t in (0, 5, 10, 15, 20, 25, 30, 35, 40):
        c.text(X(t), 424, str(t), 30, GRY, al='c')
    c.text(X(20), 462, 'milliseconds', 30, GRY, al='c')
    png(c, 'D4_part1_topic4_camera_worst.png')

# FIGURE D4_part1_G8_two_rules.png
#        D4, part 1, Go deeper D4.G8 | the same two jobs with fixed priorities and with the earliest deadline first
#        only this one: python3 D4/D4_part1_new_pictures.py rules
if do('rules'):
    TK = [('Job A', 5, 2.0), ('Job B', 7, 4.0)]
    W, H = 1240, 700
    c = Cv(W, H)
    X = lambda t: 290 + t / 35 * 920
    for j, (nm, e_) in enumerate((('Fixed priorities: the more frequent job first', False), ('Earliest deadline first', True))):
        y0 = j * 352
        run, done = simulate(TK, 35, e_)
        late = sum(e > d + 1e-6 for k, s, e, d in done)
        print(nm, 'late', late, [(TK[k][0], s, round(e, 2), d) for k, s, e, d in done if e > d + 1e-6])
        card(c, 0, y0, W, 340)
        c.text(24, y0 + 50, nm, 36, INK, True)
        c.text(1216, y0 + 50, f'{late} deadline{"" if late == 1 else "s"} missed', 34, ACT if late else GRN, True, 'r')
        lanes(c, 24, y0 + 90, X, TK, run, done, 35, [THINK, SENSE], hh=74)
        for t in range(0, 36, 5):
            c.text(X(t) + (14 if t == 35 else 0), y0 + 320, '0 ms' if t == 0 else str(t), 29, GRY, al='c' if t < 35 else 'r')
    png(c, 'D4_part1_G8_two_rules.png')
