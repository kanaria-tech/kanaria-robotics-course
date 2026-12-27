"""Pictures and animations for C5.4 (cars) and for C5.G10 to C5.G12. One picture: python C5/C5_part2_pictures_cars.py carpark
Everything is calculated here with the same program as in C5_part2_numbers_all.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_part2_car_models_and_hybrid_a_star import *
from C5_part2_smooth_paths import *
import cv2

do = do_(sys.argv[1:])
png = lambda name, c: cv2.imwrite(AS + f'C5_part2_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=64, **k: write_gif(fr, GIF + f'C5_part2_{name}.gif', fps, col, dither='none', **k)
CC = (0.80, 0.83, 0.86)
DARK = (0.20, 0.26, 0.31)
VIO, ORA = THINK, ACT


def car(c, p, k, o=(0, 0), col=SENSE, a=1, flip=None, wheels=0.0, glass=(0.09, 0.13, 0.17)):
    """top view of a car; p = rear axle x, y, angle in metres; k pixels per metre; flip: height of the picture in metres"""
    X = lambda q: (o[0] + q[0] * k, (o[1] + (flip - q[1]) * k) if flip is not None else o[1] + q[1] * k)
    x, y, t = p[:3]
    cs, sn = c_(t), s_(t)
    W = lambda u, v: X((x + cs * u - sn * v, y + sn * u + cs * v))
    for u in (0, L_):
        for v in (-WID / 2 + 0.12, WID / 2 - 0.12):
            b = wheels if u else 0
            cb, sb = c_(b), s_(b)
            poly(c, [W(u + cb * p_ - sb * q, v + sb * p_ + cb * q) for p_, q in ((-0.36, -0.13), (0.36, -0.13), (0.36, 0.13), (-0.36, 0.13))], INK if glass[0] < 0.5 else (0.1, 0.1, 0.1), a)
    B = []
    r = 0.35
    for cx, cy, a0 in ((LEN - REAR - r, WID / 2 - r, 0), (-REAR + r, WID / 2 - r, 1), (-REAR + r, -WID / 2 + r, 2), (LEN - REAR - r, -WID / 2 + r, 3)):
        for i in range(6):
            an = (a0 + i / 5) * pi / 2
            B.append(W(cx + r * c_(an), cy + r * s_(an)))
    poly(c, B, col, a)
    g = lambda q: [W(u, v) for u, v in q]
    poly(c, g([(1.75, -0.68), (2.25, -0.78), (2.25, 0.78), (1.75, 0.68)]), glass, a * 0.85)
    poly(c, g([(-0.15, -0.66), (0.2, -0.62), (0.2, 0.62), (-0.15, 0.66)]), glass, a * 0.85)
    for v in (-0.62, 0.62):
        c.circ(*W(LEN - REAR - 0.12, v), max(2, 0.13 * k), fill=(1, 0.93, 0.7), a=a)


def lotpic(k, cars, dark=False, top=0, w=26.0, h=15.0):
    c = Cv(int(w * k), int(h * k) + top, DK if dark else WHITE)
    if not dark:
        c.c.rectangle(0, top, w * k, h * k)
        c.col((0.955, 0.965, 0.975))
        c.c.fill()
    for i in range(10):
        x = (2.0 + (i - 0.5) * SLOT) * k
        for y0, y1 in ((0, 5.3), (h - 5.3, h)):
            c.line([(x, top + (h - y0) * k), (x, top + (h - y1) * k)], (0.36, 0.46, 0.54) if dark else WHITE, 5)
    for p in cars:
        car(c, p, k, (0, top), (0.25, 0.34, 0.42) if dark else CC, 1, h, glass=(0.17, 0.24, 0.30) if dark else (0.62, 0.67, 0.71))
    return c.arr()


def piece(e, X, n=5):
    """the piece of driving that ended at the looked-at place e"""
    x, y, t, d, st = e[:5]
    q = [X((x, y))]
    kp = math.tan(st * SMAX) / L_
    for _ in range(n):
        l = -d * 0.7 / n
        t2 = t + kp * l
        x += l * c_((t + t2) / 2)
        y += l * s_((t + t2) / 2)
        t = t2
        q.append(X((x, y)))
    return q


def draw_way(c, P, X, w, f=AMB, b=ACT):
    seg, last = [X(P[0])], P[1][3]
    for q in P[1:]:
        if q[3] != last:
            c.line(seg, f if last > 0 else b, w)
            seg, last = [seg[-1]], q[3]
        seg.append(X(q))
    c.line(seg, f if last > 0 else b, w)


if any(do(n) for n in ('opener', 'carpark')):
    WLD_, PARKED, GOAL_ = lot()
    START_ = (3.2, 7.6, 0.0)

# FIGURE C5_part2_topic4_opener.gif
#        "How does a car get into a parking space?" | topic C5.4
if do('opener'):
    P, E, co = solve(WLD_, START_, GOAL_, 6)
    k, x0 = 60, 6.6
    B = lotpic(k, PARKED, True)[:, int(x0 * k) : int(x0 * k) + 900]
    X = lambda q: ((q[0] - x0) * k, (15 - q[1]) * k)
    fr, cur, n, m = [], np.ascontiguousarray(B[:900]), 46, 0
    for i in range(n):
        j = int(len(E) * ((i + 1) / n) ** 1.5)
        c = from_arr(cur)
        for e in E[m:j]:
            if e[3]:
                c.line(piece(e, X, 3), (0.55, 0.50, 0.95) if e[3] > 0 else (0.95, 0.45, 0.28), 2.4, 0.5)
        m = j
        cur = c.arr()
        c = from_arr(cur)
        c.line([X(v) for v in box(*GOAL_, 0.05)], (0.3, 0.85, 0.55), 6, 1, [10, 10], True)
        fr.append(c.arr())
    c = from_arr((cur * 0.45 + np.array(DKB) * 0.55).astype(np.uint8))
    draw_way(c, P, X, 7)
    B2 = c.arr()
    for i in list(range(0, len(P), 7)) + [len(P) - 1] * 10:
        q = P[i]
        c = from_arr(B2)
        if q[0] > x0 - 3:
            car(c, (q[0] - x0, q[1], q[2]), k, (0, 0), (0.10, 0.68, 0.70), 1, 15.0, wheels=q[4] * SMAX)
        fr.append(c.arr())
    gif('topic4_opener', fr, 14, 96, hold_last=6)

# FIGURE C5_part2_topic4_corners.png
#        "Who can drive the way of part 1?" | topic C5.4
if do('corners'):
    import C5_part1_planners as P1
    from C5_shared_planning_library import astar, lib, base

    cs = 1240 / 48
    q = np.array(P1.pull(P1.LIB, P1.LDIM, P1.metres(astar(lib(), P1.A, P1.B)[0]), P1.ROBOT))
    c = from_arr(base(cs, grid=False))
    X = lambda p: (p[0] * 2 * cs, p[1] * 2 * cs)
    c.line([X(p) for p in q], AMB, 9)
    d = np.diff(q, axis=0)
    a = np.degrees(np.arctan2(d[:, 1], d[:, 0]))
    t = (np.diff(a) + 180) % 360 - 180
    off = [(6, 66), (62, -16), (-64, 42), (64, -14), (-70, 40), (62, -18)]
    for p, v, o in zip(q[1:-1], t, off):
        x, y = X(p)
        c.circ(x, y, 13, fill=ACT, stroke=WHITE, w=3)
        c.rrect(x + o[0] - 38, y + o[1] - 29, 76, 42, 10, fill=WHITE)
        c.text(x + o[0], y + o[1] + 4, f'{abs(v):.0f}°', 34, ACT, True, 'c')
    for p, n, col in ((q[0], 'A', SENSE), (q[-1], 'B', GRN)):
        x, y = X(p)
        c.circ(x, y, 22, fill=col, stroke=WHITE, w=3)
        c.text(x, y + 11, n, 32, WHITE, True, 'c')
    png('topic4_corners', c)
    print('corners', t.round(0))

# FIGURE C5_part2_topic4_circle.gif
#        "A car cannot go sideways" | topic C5.4
if do('circle'):
    k = 54
    O = (350, 350)
    R = RMIN
    fr = []
    for i in range(48):
        c = Cv(1240, 700)
        ph = i / 48 * 2 * pi
        c.circ(*O, R * k, stroke=LINE, w=4)
        q = (R * c_(ph - pi / 2), R * s_(ph - pi / 2), ph)
        X = lambda p: (O[0] + p[0] * k, O[1] - p[1] * k)
        car(c, q, k, O, SENSE, flip=0, wheels=SMAX)
        c.line([O, X(q)], ACT, 5)
        c.line([O, X((q[0] + L_ * c_(ph), q[1] + L_ * s_(ph)))], GRY, 3, 0.8, [4, 9])
        c.circ(*O, 10, fill=ACT)
        c.text(730, 120, 'R = 3.9 m', 46, ACT, True)
        c.text(730, 166, 'smallest circle of the rear axle', 30, GRY)
        c.text(730, 280, 'Three numbers: x, y, direction', 31, INK, True)
        c.text(730, 324, 'Two controls: pedal, steering wheel', 31, INK, True)
        # the four movements
        ox, oy = 905, 520
        car(c, (ox / 26, 0, pi / 2), 26, (0, oy + 34), (0.62, 0.68, 0.73), flip=0)
        c.arrow(ox, oy - 70, ox, oy - 140, GRN, 8, 24)
        c.arrow(ox, oy + 68, ox, oy + 130, GRN, 8, 24)
        for s in (-1, 1):
            c.arrow(ox + s * 45, oy, ox + s * 130, oy, ACT, 8, 24)
            m = ox + s * 88
            c.line([(m - 26, oy - 26), (m + 26, oy + 26)], ACT, 8)
            c.line([(m - 26, oy + 26), (m + 26, oy - 26)], ACT, 8)
        fr.append(c.arr())
    gif('topic4_circle', fr, 14, 64)

# FIGURE C5_part2_topic4_two_metres.gif
#        "Two metres to the left" | topic C5.4
if do('two'):
    g = (0, 2.0, 0)
    d, r = dubins((0, 0, 0), g), rs((0, 0, 0), g)
    Pd, Pr = follow(d[1], d[2]), follow(r[1], r[2])
    k, W, H = 42, 1240, 740
    fr, n = [], 96
    for i in range(n + 10):
        c = Cv(W, H)
        for z, (P, L, t, col, ox) in enumerate(((Pd, d[0], 'Only forwards', THINK, 300), (Pr, r[0], 'Forwards and backwards', SENSE, 860))):
            dist = min(1, i / (n - 1)) * d[0]
            j = min(len(P) - 1, int(dist / L * (len(P) - 1)))
            fl = 8.2
            X = lambda p: (ox + p[0] * k, 230 + (fl - p[1]) * k)
            [car(c, q, k, (ox, 230), (0.86, 0.89, 0.91), 1, fl, glass=(0.75, 0.79, 0.82)) for q in ((0, 0, 0), (0, 2.0, 0))]
            if j > 1:
                draw_way(c, P[: j + 1], X, 7)
            car(c, P[j], k, (ox, 230), col, 1, fl)
            c.text((40, 700)[z], 44, t, 38, INK, True)
            c.text((40, 700)[z], 88, f'{min(dist, L):.1f} m driven' + ('' if j < len(P) - 1 else ', arrived'), 32, GRN if j == len(P) - 1 else GRY, True)
        c.text(40, 722, 'amber: forwards, red: backwards. Pale: start, and the goal two metres to the left', 28, GRY)
        fr.append(c.arr())
    gif('topic4_two_metres', fr, 15, 64, hold_last=12)

# FIGURE C5_part2_topic4_predict.png
#        "Predict: two metres to the left" | topic C5.4
if do('predict'):
    k = 75
    c = Cv(1240, 450)
    fl = 5.35
    c.c.rectangle(0, 0, 1240, 450)
    c.col((0.955, 0.965, 0.975))
    c.c.fill()
    car(c, (5.6, 1.6, 0), k, (0, 0), SENSE, 1, fl)
    c.line([(x * k, (fl - y) * k) for x, y in [(v[0], v[1]) for v in box(5.6, 3.6, 0, 0.0)]], GRN, 6, 1, [12, 12], True)
    x = 10.0
    c.arrow(x * k, (fl - 1.6) * k, x * k, (fl - 3.6) * k + 6, ACT, 7, 24)
    c.text(x * k + 26, (fl - 2.5) * k, '2 m', 42, ACT, True)
    c.text(5.0 * k, (fl - 4.75) * k, 'goal: 2 m to the left, same direction', 32, GRN, True)
    c.text(3.6 * k, (fl - 1.5) * k, 'start', 32, SENSE, True)
    png('topic4_predict', c)

# FIGURE C5_part2_topic4_pieces.png
#        "Search with pieces of driving" | topic C5.4
if do('pieces'):
    c = Cv(1240, 600)
    mv = [(s, d) for s in (-1, 0, 1) for d in (1, -1)]

    def go(q, s, d, L=2.4, n=8):
        w = 'S' if s == 0 else 'L' if s > 0 else 'R'
        return [v[:3] for v in follow(w, [d * L / RMIN], q, RMIN, L / n)]

    for i, (dep, k) in enumerate(((1, 58), (2, 36), (3, 26))):
        ox, oy = i * 425 + 165, 330
        fro, lay = [(0, 0, 0)], []
        for d_ in range(dep):
            nx = []
            for q in fro:
                for s, d in mv:
                    o = go(q, s, d)
                    lay.append((d_, d, o))
                    nx.append(o[-1])
            fro = nx
        X = lambda q: (ox + q[0] * k, oy - q[1] * k)
        for d_, d, o in lay[::-1]:
            c.line([X(q) for q in o], THINK if d > 0 else ACT, (6, 3.5, 2)[d_], (1, 0.7, 0.4)[d_])
        c.arrow(ox, oy, ox + 58, oy, INK, 6, 22)
        c.circ(ox, oy, 13, fill=INK)
        c.text(i * 425, 44, ('One piece', 'Two pieces', 'Three pieces')[i], 36, INK, True)
        c.text(i * 425, 86, f'{6**dep} ways to go on', 30, THINK, True)
    c.text(0, 570, 'violet: forwards, red: backwards. Black: place and direction of the car', 30, GRY)
    png('topic4_pieces', c)

# FIGURE C5_part2_topic4_boxes.png
#        "One box, one car" | topic C5.4
if do('boxes'):
    c = Cv(1240, 640)
    k = 150  # pixels per metre
    for z in (0, 1):
        ox, oy, w = z * 650, 100, 590
        c.c.save()
        c.c.rectangle(ox, oy, w, 480)
        c.c.clip()
        c.c.rectangle(ox, oy, w, 480)
        c.col((0.975, 0.98, 0.985))
        c.c.fill()
        Q = 0.4 * k * 1.35
        for i in range(12):
            c.line([(ox + i * Q, oy), (ox + i * Q, oy + 480)], (0.86, 0.89, 0.91), 2)
            c.line([(ox, oy + i * Q), (ox + w, oy + i * Q)], (0.86, 0.89, 0.91), 2)
        k2 = k * 1.35
        X = lambda q: (ox + q[0] * k2, oy + 480 - q[1] * k2)
        q = (0.26, 0.42, 0.10)
        steps = [(1, 0.7), (1, 0.7), (-0.5, 0.7), (0, 0.62)]
        c.c.set_line_cap(1)
        for s, l in steps:
            kp = math.tan(s * SMAX) / L_ * 2.0
            P = [q]
            for _ in range(12):
                x, y, t = P[-1]
                P.append((x + l / 12 * c_(t + kp * l / 24), y + l / 12 * s_(t + kp * l / 24), t + kp * l / 12))
            c.line([X(p) for p in P], AMB, 8)
            e = P[-1]
            if z == 0:  # jump to the middle of the box and to the nearest direction
                b = (math.floor(e[0] / 0.4) * 0.4 + 0.2, math.floor(e[1] / 0.4) * 0.4 + 0.2, round(e[2] / (pi / 12)) * pi / 12)
                c.line([X(e), X(b)], ACT, 5, 1, [5, 9])
                e = b
            q = e
            x, y = X(q)
            c.arrow(x, y, x + 58 * c_(q[2]), y - 58 * s_(q[2]), INK, 6, 20)
            c.circ(x, y, 11, fill=INK)
        x, y = X((0.26, 0.42))
        c.circ(x, y, 13, fill=SENSE)
        c.c.restore()
        c.text(ox, 38, ('Every car in the middle of its box', 'Every car where it really is')[z], 36, INK, True)
        c.text(ox, 82, ('red: jumps that no car can drive', 'the way has no jumps')[z], 30, (ACT, GRN)[z], True)
    c.text(0, 625, 'amber: pieces of driving, black: place and direction that the search keeps', 28, GRY)
    png('topic4_boxes', c)

# FIGURE C5_part2_topic4_carpark.gif
#        "Hybrid A* finds a parking manoeuvre" | topic C5.4
if do('carpark'):
    P, E, co = solve(WLD_, START_, GOAL_, 6)
    L, bk, sw = measure(P)
    print('car park', L, bk, sw, len(E))
    k = 1240 / 26
    top = 96
    B = lotpic(k, PARKED, False, top)
    X = lambda q: (q[0] * k, top + (15 - q[1]) * k)
    goal = lambda c: c.line([X(v) for v in box(*GOAL_, 0.05)], GRN, 5, 1, [10, 10], True)
    fr, cur, n, m = [], B.copy(), 46, 0
    for i in range(n):
        j = int(len(E) * ((i + 1) / n) ** 1.6)
        c = from_arr(cur)
        [c.line(piece(e, X), THINK if e[3] > 0 else ACT, 2.2, 0.55) for e in E[m:j] if e[3]]
        m = j
        cur = c.arr()
        c = from_arr(cur)
        goal(c)
        car(c, START_, k, (0, top), SENSE, 1, 15.0)
        c.text(4, 40, f'{j:,} boxes looked at', 38, INK, True)
        c.text(4, 82, 'violet: pieces driven forwards, red: backwards', 30, GRY)
        fr.append(c.arr())
    txt = f'A way of {L:.0f} m, {sw} change of direction'
    for i in range(12):
        c = from_arr(cur)
        draw_way(c, P[: max(3, int(len(P) * (i + 1) / 12))], X, 9)
        goal(c)
        car(c, START_, k, (0, top), SENSE, 1, 15.0)
        c.text(4, 40, txt, 38, GRN, True)
        c.text(4, 82, 'every piece can be driven', 30, GRY)
        fr.append(c.arr())
    c = from_arr(B)
    draw_way(c, P, X, 7)
    goal(c)
    B2 = c.arr()
    for i in list(range(0, len(P), 7)) + [len(P) - 1] * 2:
        c = from_arr(B2)
        q = P[i]
        car(c, q, k, (0, top), SENSE, 1, 15.0, wheels=q[4] * SMAX)
        end = i == len(P) - 1
        c.text(4, 40, f'Parked: {L:.0f} m, {sw} change of direction' if end else 'forwards' if q[3] > 0 else 'backwards', 38, GRN if end else (0.72, 0.47, 0.06) if q[3] > 0 else ACT, True)
        c.text(4, 82, f'{len(E):,} boxes looked at' if end else '', 30, GRY)
        fr.append(c.arr())
    gif('topic4_carpark', fr, 13, 80, hold_last=16)

# FIGURE C5_part2_topic4_guesses.png
#        "How far is it still? Two guesses" | topic C5.4
if do('guesses'):
    c = Cv(1240, 620)
    # left: water from the goal over the flat map
    W, H, q = 24.0, 20.0, 0.4
    B = np.array([(9.0, 13.4, 0, 5.0, 0.4), (14.0, 9.6, 0, 0.4, 4.2), (9.0, 5.8, 0, 5.0, 0.4)])
    g = (20.5, 9.6)
    s = (9.0, 9.6)
    D = flat(W, H, B, (*g, 0), q)
    D = np.where(D > 1e8, np.nan, D)
    k = 590 / W
    ox, oy = 0, 110
    mx = np.nanmax(D)
    for i in range(D.shape[0]):
        for j in range(D.shape[1]):
            if not np.isnan(D[i, j]):
                u = (int(D[i, j] / 2.5) * 2.5) / mx
                c.c.rectangle(ox + i * q * k, oy + (H - (j + 1) * q) * k, q * k + 0.7, q * k + 0.7)
                c.col(tuple(a + (b - a) * u for a, b in zip((0.80, 0.93, 0.84), (0.72, 0.70, 0.92))))
                c.c.fill()
    X = lambda p: (ox + p[0] * k, oy + (H - p[1]) * k)
    for x, y, t, a, b in B:
        c.c.rectangle(ox + (x - a) * k, oy + (H - y - b) * k, 2 * a * k, 2 * b * k)
        c.col(DARK)
        c.c.fill()
    # steepest way down
    p = s
    Z = [p]
    F = np.where(np.isnan(D), 1e9, D)
    i, j = int(s[0] / q), int(s[1] / q)
    while F[i, j] > 0.3 and len(Z) < 400:
        i, j = min(((a, b) for a in (i - 1, i, i + 1) for b in (j - 1, j, j + 1) if 0 <= a < F.shape[0] and 0 <= b < F.shape[1]), key=lambda v: F[v] + 1e-6 * abs(v[1] - j))
        Z.append(((i + 0.5) * q, (j + 0.5) * q))
        if len(Z) > 3 and Z[-1] == Z[-3]:
            break
    c.line([X(p) for p in Z], THINK, 7, 1, [2, 13])
    car(c, (s[0] - 1.2, s[1], 0), k, (ox, oy), SENSE, 1, H)
    c.circ(*X(g), 15, fill=GRN, stroke=WHITE, w=3)
    c.text(0, 38, 'Guess 1: any robot, with walls', 34, INK, True)
    c.text(0, 80, 'knows the dead end, ignores the steering wheel', 29, GRY)
    # right: curves of the car on an empty square
    ox = 650
    c.c.save()
    c.c.rectangle(ox, oy, 590, 491)
    c.col((0.965, 0.972, 0.98))
    c.c.fill_preserve()
    c.c.clip()
    H2, k2 = 15.0, 491 / 15.0
    X = lambda p: (ox + p[0] * k2, oy + (H2 - p[1]) * k2)
    s2, g2 = (4.0, 11.0, 0.0), (11.5, 4.0, pi / 2)
    r = rs(s2, g2)
    P = follow(r[1], r[2], s2)
    draw_way(c, P, X, 8)
    car(c, s2, k2, (ox, oy), SENSE, 1, H2)
    c.line([X(v) for v in box(*g2, 0.0)], GRN, 6, 1, [10, 10], True)
    c.c.restore()
    c.text(ox, 38, 'Guess 2: a car, without walls', 34, INK, True)
    c.text(ox, 80, 'knows the steering wheel, ignores the walls', 29, GRY)
    print('guess 2: ', r[0], 'straight', math.dist(s2[:2], g2[:2]), 'guess 1', D[int(s[0] / q), int(s[1] / q)], 'straight', math.dist(s, g))
    png('topic4_guesses', c)

# FIGURE C5_part2_topic4_prices.png
#        "The price is the driving style" | topic C5.4
STREET = (35.0, 15.0, np.array([(10.3, 1.9, 0, 10.3, 1.9), (10.3, 13.1, 0, 10.3, 1.9)]))
ST_S, ST_G = (6.0, 5.9, 0.0), (8.5, 9.1, pi)


def street(c, ox, oy, k, P=None):
    w, h = 35.0 * k, 15.0 * k
    c.c.save()
    c.c.rectangle(ox, oy, w, h)
    c.c.clip()
    c.c.rectangle(ox, oy, w, h)
    c.col((0.955, 0.965, 0.975))
    c.c.fill()
    for x, y, t, a, b in STREET[2]:
        c.c.rectangle(ox + (x - a) * k, oy + (15 - y - b) * k, 2 * a * k, 2 * b * k)
        c.col((0.78, 0.81, 0.84))
        c.c.fill()
    X = lambda q: (ox + q[0] * k, oy + (15 - q[1]) * k)
    car(c, ST_S, k, (ox, oy), SENSE, 1, 15.0)
    c.line([X(v) for v in box(*ST_G)], GRN, max(3, k / 5), 1, [8, 8], True)
    if P:
        draw_way(c, P, X, max(5, k / 3.4))
    c.c.restore()


if do('prices'):
    k = 17.1
    w, h = int(35 * k), int(15 * k)
    c = Cv(1240, 2 * (h + 100))
    for i, (t, ps) in enumerate((('A change of direction is free', 0.0), ('A change costs like 10 metres', 10.0), ('A change costs like 25 metres', 25.0))):
        P, E, _ = solve(STREET, ST_S, ST_G, 6, pr=1.0, psw=ps)
        L, b, sw = measure(P)
        print(ps, L, b, sw)
        ox, oy = (i % 2) * (1240 - w), (i // 2) * (h + 100)
        street(c, ox, oy + 90, k, P)
        c.text(ox, oy + 36, t, 34, INK, True)
        c.text(ox, oy + 74, f'{L:.0f} m, {sw} changes of direction' if sw else f'{L:.0f} m, no change of direction', 30, GRN if sw == 0 else GRY, True)
    ox, oy = 1240 - w, h + 100
    c.rrect(ox, oy + 90, w, h, 16, fill=LT)
    for j, (t, co, b) in enumerate((('The same street, car and search.', INK, True), ('Only the price is different.', INK, True), ('amber: forwards, red: backwards', GRY, False), ('green: goal', GRY, False))):
        c.text(ox + 30, oy + 145 + j * 46, t, 30, co, b)
    png('topic4_prices', c)

# FIGURE C5_part2_topic4_street.png
#        "Predict: turn round in a narrow street" | topic C5.4
if do('street'):
    k = 1240 / 35
    c = Cv(1240, int(15 * k))
    street(c, 0, 0, k)
    c.text(10.3 * k, 1.95 * k, 'house', 34, WHITE, True, 'c')
    c.text(10.3 * k, 13.35 * k, 'house', 34, WHITE, True, 'c')
    c.text(28 * k, 7.6 * k, 'open square', 34, GRY, True, 'c')
    c.arrow(1.6 * k, 4.2 * k, 1.6 * k, 3.95 * k, ACT, 5, 16)
    c.arrow(1.6 * k, 10.8 * k, 1.6 * k, 11.05 * k, ACT, 5, 16)
    c.line([(1.6 * k, 3.95 * k), (1.6 * k, 11.05 * k)], ACT, 5)
    c.text(1.6 * k + 16, 7.7 * k, '7.4 m', 34, ACT, True)
    png('topic4_street', c)

# FIGURE C5_part2_topic4_between.gif
#        "Test the whole movement" | topic C5.4
POST = (4.10, 0.95)
if do('between') or do('swept') or do('steps'):
    at = lambda l: follow('L', [l / RMIN], (0, 0, 0), RMIN, 0.05)[-1][:3] if l > 0 else (0.0, 0.0, 0.0)
if do('between'):
    k = 118
    fl = 5.05
    fr = []
    LP = 2.8
    ls = [0.0] * 8 + [LP] * 10 + [LP * i / 26 for i in range(27)] + [LP] * 12
    from shapely.geometry import Polygon, Point

    for i, l in enumerate(ls):
        c = Cv(1240, 690)
        c.c.rectangle(0, 96, 1240, 594)
        c.col((0.955, 0.965, 0.975))
        c.c.fill()
        ox, oy = 150, 96
        X = lambda p: (ox + p[0] * k, oy + (fl - p[1] - 1.15) * k)
        c.c.save()
        c.c.translate(ox, oy - 1.15 * k)
        ph = 0 if i < 8 else 1 if i < 18 else 2 if i < 45 else 3
        for z in (0.0, LP):
            car(c, at(z), k, (0, 0), (0.80, 0.90, 0.90) if ph != 3 or z else (0.80, 0.90, 0.90), 1, fl, glass=(0.70, 0.78, 0.80))
        hit_ = Polygon(box(*at(l))).distance(Point(POST)) < 0.05
        if ph in (0, 1, 2):
            car(c, at(l), k, (0, 0), ACT if hit_ else SENSE, 1 if ph < 2 else 0.85, fl, wheels=SMAX)
        c.c.restore()
        x, y = X(POST)
        c.circ(x, y, 0.05 * k + 7, fill=INK, stroke=WHITE, w=3)
        c.line([(x + 12, y + 12), (x + 176, y + 112)], INK, 3)
        c.text(x + 184, y + 126, 'post', 32, INK, True)
        t = ('Test 1: free, 45 cm to the post', 'Test 2: free, 6 cm to the post', 'The movement between the tests', 'Two tests, both free, and still a crash')[ph]
        c.text(4, 40, t, 38, (GRN, GRN, ACT if hit_ else INK, ACT)[ph], True)
        c.text(4, 82, 'one piece of driving: 2.8 m, wheels turned to the left', 30, GRY)
        if ph == 3:
            car_at = [Polygon(box(*at(v))) for v in (0.7, 1.3, 1.9)]
            for g_ in car_at:
                c.line([X(p) for p in list(g_.exterior.coords)[:-1]], ACT, 4, 0.8, None, True)
        fr.append(c.arr())
    gif('topic4_between', fr, 9, 64, hold_last=4)

# FIGURE C5_part2_G12_swept.png
#        "The swept area" | C5.G12
if do('swept'):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    LP, fl = 2.8, 5.4
    A = [Polygon(box(*at(l))) for l in np.linspace(0, LP, 113)]
    two, U = unary_union([A[0], A[-1]]), unary_union(A)
    hull = two.convex_hull
    c = Cv(1240, 560)
    k = 52
    for z, (g_, t, col) in enumerate(((None, f'Two ends: {two.area:.1f} m²', GRY), (U, f'Swept area: {U.area:.1f} m²', GRN), (hull, f'Rubber band: {hull.area:.1f} m²', ACT))):
        ox = z * 425
        X = lambda p: (ox + 58 + p[0] * k, 130 + (fl - p[1]) * k)
        c.c.rectangle(ox, 100, 390, 400)
        c.col((0.955, 0.965, 0.975))
        c.c.fill()
        c.c.save()
        c.c.rectangle(ox, 100, 390, 400)
        c.c.clip()
        if g_ is not None:
            poly(c, [X(p) for p in g_.exterior.coords], (0.72, 0.88, 0.78) if z == 1 else (0.98, 0.82, 0.76))
        for a in (A[0], A[-1]):
            poly(c, [X(p) for p in a.exterior.coords], (0.55, 0.76, 0.78), 0.9 if z == 0 else 0.55)
            c.line([X(p) for p in a.exterior.coords], SENSE, 3)
        if z == 2:
            c.line([X(p) for p in U.exterior.coords], GRN, 4, 1, [8, 8])
        x, y = X(POST)
        c.circ(x, y, 9, fill=INK, stroke=WHITE, w=2)
        c.c.restore()
        c.text(ox, 60, t, 34, col if z else INK, True)
    c.text(0, 545, 'black: the post. Dashed: the true swept area, on one side larger than the rubber band', 28, GRY)
    png('G12_swept', c)
    print('hull misses', U.difference(hull).area, 'hull too much', hull.difference(U).area)

# FIGURE C5_part2_G12_steps.png
#        "Conservative advancement" | C5.G12
if do('steps'):
    import json

    from shapely.geometry import Polygon, Point
    from shapely.ops import nearest_points

    S = json.load(open(ROOT + '/C5/C5_part2_numbers_all.json'))['post']['steps']
    k = 560
    c = Cv(1240, 620)
    c.c.rectangle(0, 0, 1240, 620)
    c.col((0.955, 0.965, 0.975))
    c.c.fill()
    X = lambda p: ((p[0] - 2.35) * k, (1.42 - p[1]) * k)
    for i, (l, d) in enumerate(S[:4]):
        g_ = Polygon(box(*at(l)))
        q = [X(p) for p in g_.exterior.coords]
        poly(c, q, SENSE, 0.13)
        c.line(q, SENSE, 5)
    for i, (l, d) in enumerate(S[:4]):
        a, b = nearest_points(Polygon(box(*at(l))), Point(POST))
        n = (b.x - 0.05 * (b.x - a.x) / math.dist((a.x, a.y), (b.x, b.y)), b.y - 0.05 * (b.y - a.y) / math.dist((a.x, a.y), (b.x, b.y)))
        c.line([X((a.x, a.y)), X(n)], ACT, 5)
        c.circ(*X((a.x, a.y)), 9, fill=ACT)
    for i, (dx, dy) in enumerate(((-90, 12), (-66, 100), (-64, -66))):
        a, b = nearest_points(Polygon(box(*at(S[i][0]))), Point(POST))
        x, y = X((a.x, a.y))
        c.c.rectangle(x + dx - 58, y + dy - 33, 116, 44)
        c.col((1, 1, 1))
        c.c.fill()
        c.text(x + dx, y + dy, f'{100 * S[i][1]:.0f} cm', 34, ACT, True, 'c')
    x, y = X(POST)
    c.circ(x, y, 0.05 * k, fill=INK)
    c.text(x + 46, y + 12, 'post', 36, INK, True)
    c.text(30, 590, 'front left corner of the car, test after test', 32, (0.04, 0.45, 0.40), True)
    png('G12_steps', c)

# FIGURE C5_part2_G10_words.png
#        "Six words, forty-eight words" | C5.G10
if do('words'):
    c = Cv(1240, 640)
    k = 25
    ex = [((0, 0, 0), (9, 4, 0), 'd'), ((0, 0, 0), (2.5, 1.5, pi), 'd'), ((0, 0, 0), (0, 2, 0), 'r'), ((0, 0, 0), (3.5, 5.0, -pi / 2), 'r')]
    place = [(0, 0, 90, 220), (640, 0, 200, 150), (0, 330, 230, 200), (640, 330, 200, 240)]
    for (s, g, kind), (x0, y0, dx, dy) in zip(ex, place):
        r = dubins(s, g) if kind == 'd' else rs(s, g)
        P = follow(r[1], r[2], s)
        c.rrect(x0, y0, 600, 310, 14, fill=LT)
        X = lambda q: (x0 + dx + q[0] * k, y0 + dy - q[1] * k)
        c.c.save()
        c.c.rectangle(x0, y0, 600, 310)
        c.c.clip()
        c.c.translate(x0 + dx, y0 + dy)
        car(c, s, k, (0, 0), (0.70, 0.84, 0.85), 1, 0, glass=(0.6, 0.7, 0.72))
        car(c, g, k, (0, 0), (0.72, 0.88, 0.78), 1, 0, glass=(0.6, 0.72, 0.65))
        c.c.restore()
        draw_way(c, P, X, 7)
        w = ''.join(z + ('−' if v < 0 else '') + ' ' for z, v in zip(r[1], r[2]) if abs(v) > 1e-6).strip()
        c.text(x0 + 24, y0 + 44, w, 36, THINK if kind == 'd' else SENSE, True)
        c.text(x0 + 576, y0 + 44, f'{r[0]:.1f} m', 34, INK, True, 'r')
        print(kind, w, r[0], [round(v, 2) for v in r[2]])
    png('G10_words', c)
