"""Pictures and animations for C5.3, for C5.G9 and for the exercise. One picture: python C5/C5_part1_pictures_local_planner.py cat
The planner and all scenes are in C5_part1_local_planner.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import cv2
import C5_part1_local_planner as LP
from C5_part1_local_planner import *

do = do_(sys.argv[1:])
K = 100
WALL = (0.20, 0.26, 0.31)
FLOOR = (0.988, 0.992, 0.996)
png = lambda name, c: cv2.imwrite(AS + f'C5_part1_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=64, **k: write_gif(fr, GIF + f'C5_part1_{name}.gif', fps, col, dither='none', **k)
nW = len(WS)


def ground(W, dim, top=96, dark=False):
    w, h = int(dim[0] * K), int(dim[1] * K)
    c = Cv(w, h + top, DK if dark else WHITE)
    if not dark:
        c.c.rectangle(0, top, w, h)
        c.col(FLOOR)
        c.c.fill()
    ob = (0.26, 0.35, 0.43) if dark else WALL
    for k, x, y, a, b in W:
        if k == 0:
            c.c.rectangle(x * K, top + y * K, a * K, b * K)
            c.col(ob)
            c.c.fill()
        else:
            c.circ(x * K, top + y * K, a * K, fill=ob)
    if not dark:
        c.c.rectangle(2, top + 2, w - 4, h - 4)
        c.col(ob)
        c.c.set_line_width(5)
        c.c.stroke()
    return c.arr()


def scene(c, L, i, top=96, x0=0, al=0.55, clip=0):
    t, s, T, Q, b, M, P = L[i]
    X = lambda p: (x0 + p[0] * K, top + p[1] * K)
    c.c.save()
    c.c.rectangle(x0, top, clip or c.w, c.h - top)
    c.c.clip()
    c.line([X(p) for p in P[::3]], AMB, 5, 0.9, [2, 12])
    if i:
        c.line([X(l[1]) for l in L[: i + 1]], SENSE, 6, 0.9)
    for k in range(nW, len(Q)):
        bad = Q[k, 3] < -1e8
        c.line([X(p) for p in T[k]], ACT if bad else THINK, 2.5, 0.35 if bad else al)
    if b >= 0:
        c.line([X(p) for p in T[b]], GRN, 9)
    for m in M:
        c.circ(*X(m), m[4] * K, fill=ACT)
    c.bot(*X(s), s[2], LP.R * K * 1.12)
    c.c.restore()


def ears(c, q, k=1):
    [poly(c, [(q[0] + a * 9 * k - 6 * k, q[1] - 12 * k), (q[0] + a * 9 * k + 6 * k, q[1] - 12 * k), (q[0] + a * 11 * k, q[1] - 25 * k)], ACT) for a in (-1, 1)]


# FIGURE C5_part1_slide31_topic3_opener.gif  opener of topic C5.3
if do('o3'):
    dim = np.array([9.0, 9.0])
    W = np.array([(1, 2.7, 6.3, 0.7, 0), (1, 5.0, 4.2, 0.8, 0), (1, 2.2, 2.9, 0.55, 0), (1, 7.2, 6.7, 0.75, 0), (1, 6.9, 1.9, 0.6, 0), (1, 4.7, 7.6, 0.45, 0), (1, 4.2, 1.4, 0.4, 0)], float)
    a, b = (0.8, 8.2), (8.1, 0.9)
    mv = [lambda t: (1.2 + 0.33 * t, 4.9 - 0.02 * t, 0.33, -0.02, 0.24), lambda t: (8.6 - 0.30 * t, 5.25, -0.30, 0, 0.24), lambda t: (5.4 + 0.05 * t, 0.2 + 0.22 * t, 0.05, 0.22, 0.24)]
    L, near, t = sim(W, dim, plan(W, dim, a, b, 0.45), (0.8, 8.2, -1.0, 0, 0), mv, 1)
    print('o3 gap', near, 'time', t)
    BG, fr = ground(W, dim, 0, True), []
    for i in range(0, len(L), 3):
        c = from_arr(BG)
        t, s, T, Q, b_, M, Pp = L[i]
        X = lambda p: (p[0] * K, p[1] * K)
        c.line([X(p) for p in Pp[::3]], AMB, 6, 0.95, [2, 14])
        c.line([X(l[1]) for l in L[: i + 1]], (0.3, 0.75, 0.76), 6) if i else 0
        for k in range(nW, len(Q)):
            c.line([X(p) for p in T[k]], ACT if Q[k, 3] < -1e8 else (0.60, 0.55, 0.95), 3, 0.5)
        if b_ >= 0:
            c.line([X(p) for p in T[b_]], (0.35, 0.9, 0.6), 10)
        [c.circ(*X(m), m[4] * K, fill=ACT) for m in M]
        c.bot(*X(s), s[2], 30, body=(0.93, 0.95, 0.97))
        fr.append(c.arr())
    h = int(len(fr) * 0.45)
    gif('slide31_topic3_opener', fr[h:] + fr[:h], 13, 80)

# FIGURE C5_part1_topic3_cat.gif        "The cat sits down in the way"
if do('cat'):
    L, near, t = run_cat()
    print('cat: gap', near, 'time', t)
    BG, fr, ix = ground(W_CAT, DIM), [], range(0, len(L), 2)
    for i in ix:
        c = from_arr(BG)
        scene(c, L, i)
        t, s, T, Q, b, M, _ = L[i]
        ears(c, (M[0][0] * K, 96 + M[0][1] * K))
        c.text(4, 40, f'102 movements tried, {int((Q[:, 3] < -1e8).sum())} not allowed', 38, INK, True)
        c.text(4, 82, 'red: closer than 3 cm or a hit,  violet: allowed,  green: the best one', 31, GRY)
        c.text(1236, 40, f'{t:.1f} s, {s[3]:.2f} m/s', 36, SENSE, True, 'r')
        fr.append(c.arr())
    k = next(j for j, i in enumerate(ix) if L[i][0] > 13.6)
    gif('topic3_cat', fr[k:] + fr[:k], 10)

# FIGURE C5_part1_topic3_movements.png  "102 movements"
if do('movements'):
    s = np.array([0, 0, 0, 0.36, 0.0])
    P = dense([(0, 0), (3, 0)])
    T, Q = dwa(np.zeros((0, 5)), np.array([1e9, 1e9]), P + 1e6, np.array([1e6, 1e6, 0, 0.36, 0]), np.zeros((0, 5)), 0.0, np.array([1, 0.8, 0.3]), VS, WS)
    T = T - 1e6
    c = Cv(1240, 640)
    c.text(4, 40, '6 speeds × 17 turning speeds = 102 movements', 38, INK, True)
    c.text(4, 82, 'now: 0.36 m/s, straight on.  Each line: where the robot would be after 2 s', 32, GRY)
    c.rrect(0, 100, 1240, 540, 14, fill=(0.975, 0.98, 0.985))
    c.c.rectangle(0, 100, 1240, 540)
    c.c.clip()
    k = 560
    E = lambda p: (330 + p[0] * k, 370 + p[1] * k)
    for j in range(nW, len(Q)):
        c.line([E(p) for p in T[j]], THINK, 3, 0.45)
    c.line([E(p) for p in T[5 * nW + nW // 2]], GRN, 9)
    c.line([E(p) for p in T[3 * nW + nW - 6]], ACT, 9)
    for j, t, col in ((5 * nW + nW // 2, '0.6 m/s, straight', GRN), (3 * nW + nW - 6, '0.36 m/s, turning right', ACT)):
        e = E(T[j][-1])
        if col == ACT:
            c.rrect(e[0] + 10, e[1] - 2, 336, 44, 8, fill=(0.975, 0.98, 0.985))
        c.text(e[0] + 16, e[1] + (11 if col == GRN else 30), t, 34, col, True)
    c.bot(*E((0, 0)), 0, LP.R * k * 0.42)
    print('reach', T[-nW + nW // 2][-1], 'v=0:', nW, 'turn', WS[nW - 6])
    png('topic3_movements', c)

# FIGURE C5_part1_topic3_fan.png        "Three of the 102"
if do('fan'):
    L, near, t = run_cat()
    i = next(i for i, l in enumerate(L) if l[0] >= 12.95)
    t, s, T, Q, b, M, Pp = L[i]
    m, z = M[0], 330
    ox, oy = s[0] - 0.75, s[1] - 1.38
    c = Cv(1240, 640, FLOOR)
    Z = lambda p: ((p[0] - ox) * z, (p[1] - oy) * z)
    for kk, x, y, a, b2 in W_CAT:
        if kk == 0:
            c.c.rectangle(*Z((x, y)), a * z, b2 * z)
            c.col(WALL)
            c.c.fill()
        else:
            c.circ(*Z((x, y)), a * z, fill=WALL)
    yb = Z((0, 0))[1]
    if yb > 0:
        c.c.rectangle(0, 0, 1240, yb)
        c.col(WALL)
        c.c.fill()
    c.line([Z(p) for p in Pp[::3]], AMB, 8, 1, [2, 18])
    for j in range(nW, len(Q)):
        bad = Q[j, 3] < -1e8
        c.line([Z(p) for p in T[j]], ACT if bad else THINK, 3, 0.35 if bad else 0.45)
    c.circ(*Z(m), m[4] * z, fill=ACT)
    ears(c, Z(m), 3.1)
    c.text(Z(m)[0], Z(m)[1] + 12, 'cat', 38, WHITE, True, 'c')
    hit = max((j for j in range(nW, len(Q)) if Q[j, 3] < -1e8), key=lambda j: Q[j, 0])
    slow = 2 * nW + b % nW
    for n, j, col in (('A', b, GRN), ('B', slow, THINK), ('C', hit, ACT)):
        c.line([Z(p) for p in T[j]], col, 12)
        e = Z(T[j][-1])
        c.circ(*e, 28, fill=col, stroke=WHITE, w=3)
        c.text(e[0], e[1] + 13, n, 38, WHITE, True, 'c')
        print(n, 'v', VS[j // nW], 'w', round(WS[j % nW], 2), 'progress', round(Q[j, 0], 2), 'distance', round(Q[j, 1], 2), 'speed', Q[j, 2], 'sum', round(Q[j, 3], 2))
    c.bot(*Z(s), s[2], LP.R * z)
    print('t', t, 'state', s.round(2), 'hits', int((Q[:, 3] < -1e8).sum()))
    png('topic3_fan', c)

# FIGURE C5_part1_topic3_weights.png    "The weights are the character"
if do('weights'):
    P = plan(W_WEIGHTS, DIM, A1, B1, 0.24, cf=0.0)
    c = from_arr(ground(W_WEIGHTS, DIM, 0))
    c.line([(p[0] * K, p[1] * K) for p in P[::3]], AMB, 5, 0.9, [2, 12])
    for wd, col in ((0, ACT), (0.8, SENSE), (4, THINK)):
        L, near, t = run_weights(wd, keep=False)
        c.line([(l[1][0] * K, l[1][1] * K) for l in L], col, 9)
        e = L[-1][1]
        if t > 599:
            c.bot(e[0] * K, e[1] * K, e[2], 24)
        print(wd, 'gap to the table', round(100 * (min(math.dist(l[1][:2], (7.3, 2.0)) for l in L) - 0.75 - LP.R)), 'smallest gap', round(100 * near, 1), 'time', round(t, 1), 'end', e[:2].round(2))
    for p, col, t in ((A1, SENSE, 'A'), (B1, GRN, 'B')):
        c.circ(p[0] * K, p[1] * K, 22, fill=col, stroke=WHITE, w=3)
        c.text(p[0] * K, p[1] * K + 11, t, 32, WHITE, True, 'c')
    c.text(730, 212, 'table', 36, WHITE, True, 'c')
    png('topic3_weights', c)

# FIGURE C5_part1_topic3_stuck.gif      "It stands in front of the shelves"
# FIGURE C5_part1_topic3_newplan.gif    "A new plan leads around"
if do('stuck'):
    L, near, t, st = run_stuck()
    print('stuck', st, 'gap', near, 'time', t)
    W2 = np.vstack([W_ROOM, W_SHELVES])
    BG = ground(W2, DIM)
    c = from_arr(BG)  # the new shelves in another colour
    for _, x, y, a, b in W_SHELVES:
        c.c.rectangle(x * K, 96 + y * K, a * K, b * K)
    c.col((0.69, 0.54, 0.41))
    c.c.fill()
    BG = c.arr()
    f1, f2 = [], []
    for i in range(0, len(L), 3):
        c = from_arr(BG)
        scene(c, L, i)
        tt, s = L[i][:2]
        if tt < st['n']:
            stand = tt >= st['t']
            c.text(4, 40, 'It does not get out: every other movement has fewer points' if stand else 'The global plan is old', 38, ACT if stand else INK, True)
            c.text(4, 82, 'brown: new shelves, not on the map of the global planner', 31, GRY)
        else:
            c.text(4, 40, 'A new global plan leads around the shelves', 38, GRN, True)
            c.text(4, 82, 'now the shelves are on the map', 31, GRY)
        c.text(1236, 40, f'{tt:.0f} s', 36, GRY, True, 'r')
        (f1 if tt < st['n'] else f2).append(c.arr())
    gif('topic3_stuck', f1, 11, hold_last=16)
    k = len(f2) // 3
    gif('topic3_newplan', f2[k:] + f2[:k], 11)

# FIGURE C5_part1_topic3_person.gif     "A person is not a post"
if do('person'):
    RS_ = [run_person(p) for p in (0, 1)]
    print([(r[1], r[2]) for r in RS_])
    BG, fr = ground(W_HALL, D_HALL), []
    per = person()
    for i in range(0, max(len(r[0]) for r in RS_), 2):
        a = np.full((BG.shape[0], 1240, 3), 255, np.uint8)
        a[:, 0:600] = BG
        a[:, 640:1240] = BG
        c = from_arr(a)
        for z, (L, near, t) in enumerate(RS_):
            j = min(i, len(L) - 1)
            scene(c, L, j, x0=z * 640, clip=600)
            c.text(z * 640, 38, ('Sees the person as a post', 'Expects the person to walk on')[z], 36, INK, True)
            c.text(z * 640, 82, f'passes at a distance of {100 * near:.0f} cm' if near > 0 else 'touches the person', 32, (ACT, GRN)[z], True)
        fr.append(c.arr())
    k = next(j for j in range(len(fr)) if RS_[0][0][2 * j][0] >= 4.4)  # print shows the moment when they meet
    gif('topic3_person', fr[k:] + [fr[-1]] * 12 + fr[:k], 11, hold_first=4)

# ───────── Go deeper
# FIGURE C5_part1_G9_window.png         "Which speeds may the robot choose?"
if do('window'):
    # a faster robot than in C5.3: up to 2 m/s, brakes with 0.5 m/s², an obstacle with a radius of 0.4 m stands 2 m ahead, a little to the left
    vm, wm, now, brake, up, turn = 2.0, 1.5, (1.0, 0.0), 0.5, 0.5, 1.5
    ob = (2.0, -0.25, 0.4)
    c = Cv(1240, 620)
    x0, y0, w, h = 110, 40, 700, 470
    X = lambda ww, v: (x0 + (ww + wm) / (2 * wm) * w, y0 + h - v / vm * h)
    n1, n2, dt = 100, 80, 0.5
    for iw in range(n1):
        for iv in range(n2):
            ww, v = -wm + (iw + 0.5) * 2 * wm / n1, (iv + 0.5) * vm / n2
            x = y = a = d = 0.0
            while d < 5.0 and abs(a) < pi:  # along the circle until the robot hits the obstacle
                a += ww * 0.01 / v
                x += 0.01 * math.cos(a)
                y += 0.01 * math.sin(a)
                if math.hypot(x - ob[0], y - ob[1]) < ob[2] + LP.R:
                    break
                d += 0.01
            else:
                d = 99.0
            ok = v * v / (2 * brake) <= d
            c.c.rectangle(x0 + iw * w / n1, y0 + h - (iv + 1) * h / n2, w / n1 + 0.5, h / n2 + 0.5)
            c.col((0.86, 0.94, 0.94) if ok else (0.969, 0.804, 0.745))
            c.c.fill()
    c.rrect(x0, y0, w, h, 1, stroke=INK, lw=3)
    lo, hi = now[0] - brake * dt, now[0] + up * dt
    wl, wh = now[1] - turn * dt, now[1] + turn * dt
    p, q = X(wl, hi), X(wh, lo)
    c.rrect(p[0], p[1], q[0] - p[0], q[1] - p[1], 1, stroke=THINK, lw=8)
    c.circ(*X(now[1], now[0]), 14, fill=INK)
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        c.text(x0 - 14, X(0, v)[1] + 10, f'{v:.1f}', 32, GRY, False, 'r')
    for ww in (-1.5, 0, 1.5):
        c.text(X(ww, 0)[0], y0 + h + 40, mi(ww), 32, GRY, False, 'c')
    c.text(x0 + w / 2, y0 + h + 90, 'turning speed ω (rad/s)', 34, INK, True, 'c')
    c.c.save()
    c.c.translate(34, y0 + h / 2)
    c.c.rotate(-pi / 2)
    c.text(0, 0, 'speed v (m/s)', 34, INK, True, 'c')
    c.c.restore()
    for i, (col, t1, t2, box_) in enumerate((((0.86, 0.94, 0.94), 'can stop in time', 'admissible speeds', 1), ((0.969, 0.804, 0.745), 'too fast to stop', 'before the obstacle', 1), (THINK, 'can be reached', 'in the next 0.5 s', 0), (INK, 'speed now', '1 m/s, straight on', 2))):
        y = 70 + i * 120
        if box_ == 1:
            c.rrect(870, y, 60, 60, 6, fill=col, stroke=GRY, lw=2)
        elif box_ == 0:
            c.rrect(874, y + 4, 52, 52, 2, stroke=col, lw=8)
        else:
            c.circ(900, y + 30, 14, fill=col)
        c.text(960, y + 26, t1, 34, INK, True)
        c.text(960, y + 64, t2, 32, GRY)
    print('window v', lo, hi, 'w', wl, wh)
    png('G9_window', c)

# FIGURE C5_part1_G9_time.png           "Time as one more direction"
if do('time'):
    c = Cv(1240, 640)
    x0, y0, w, h = 110, 30, 740, 510
    tm, sm = 9.0, 4.5
    X = lambda t, q: (x0 + t / tm * w, y0 + h - q / sm * h)
    per, r = person(1.0, 0.7), LP.R + 0.26
    for it in range(180):  # blocked: the disc of the person covers the way at the place q and the time t
        t = (it + 0.5) * tm / 180
        x, y = per(t)[:2]
        if abs(x - 3.0) < r:
            dy = math.sqrt(r * r - (x - 3.0) ** 2)
            a, b = X(t - tm / 360, 5.1 - (y - dy)), X(t + tm / 360, 5.1 - (y + dy))
            c.c.rectangle(a[0], a[1], b[0] - a[0] + 0.6, b[1] - a[1])
            c.col((0.95, 0.62, 0.50))
            c.c.fill()
    c.rrect(x0, y0, w, h, 1, stroke=INK, lw=3)
    for q in (0, 1, 2, 3, 4):
        c.text(x0 - 14, X(0, q)[1] + 10, str(q), 32, GRY, False, 'r')
    for t in range(0, 10, 3):
        c.text(X(t, 0)[0], y0 + h + 40, str(t), 32, GRY, False, 'c')
    lines_ = (('0.6 m/s all the time', [(0, 0), (7.5, 4.5)], ACT), ('first slow, then 0.6 m/s', [(0, 0), (4.5, 1.35), (9, 4.05)], GRN))
    for n, p, col in lines_:
        c.line([X(*q) for q in p], col, 9)
        hit = 0
        for (t0, q0), (t1, q1) in zip(p, p[1:]):
            for u in np.linspace(0, 1, 400):
                t, q = t0 + (t1 - t0) * u, q0 + (q1 - q0) * u
                hit += math.hypot(per(t)[0] - 3.0, per(t)[1] - (5.1 - q)) < r
        print(n, 'touches' if hit else 'free')
    c.text(x0 + w / 2, y0 + h + 88, 'time (s)', 34, INK, True, 'c')
    c.c.save()
    c.c.translate(34, y0 + h / 2)
    c.c.rotate(-pi / 2)
    c.text(0, 0, 'place on the way (m)', 34, INK, True, 'c')
    c.c.restore()
    for i, (col, t1, t2) in enumerate((((0.95, 0.62, 0.50), 'the person', 'is on the way'), (ACT, '0.6 m/s', 'touches the person'), (GRN, 'first 0.3 m/s,', 'then 0.6 m/s: free'))):
        y = 90 + i * 140
        c.rrect(890, y, 56, 56, 6, fill=col) if i == 0 else c.line([(890, y + 28), (946, y + 28)], col, 10)
        c.text(970, y + 22, t1, 34, INK, True)
        c.text(970, y + 60, t2, 32, GRY)
    png('G9_time', c)

# FIGURE C5_part1_exercise_corner.png   "Why are 15 cm not enough?"
if do('corner'):
    D_ = ROOT + '/webots_exercises/C5_1_through_the_labyrinth/controllers/way/'
    sys.path.insert(0, D_)
    import tools as X_
    import re

    src = open(D_ + 'way.py').read()
    src = src[src.index('def neighbours') : src.index('robot = Supervisor()')]
    ns = dict(HEURISTIC='none', WEIGHT=1.0, DIAGONAL=True, DIRECTIONS=X_.DIRECTIONS, guess=X_.guess, heappop=__import__('heapq').heappop, heappush=__import__('heapq').heappush)
    exec(src, ns)  # the search of the exercise itself
    dt = int(re.search(r'basicTimeStep (\d+)', open(ROOT + '/webots_exercises/C5_1_through_the_labyrinth/worlds/labyrinth.wbt').read())[1])

    class Fake:  # stands for the simulator: only the time step and three empty functions
        getBasicTimeStep = lambda s: dt
        step = lambda s, d: 0
        getFromDef = lambda s, n: s
        getField = lambda s, n: s
        setSFVec3f = setSFRotation = lambda s, v: None

    class Trace(list):
        trace = lambda s, x, y: s.append((x, y))

    class NoPanel:
        show = lambda s, **k: None

    c = Cv(1240, 560)
    z, w, h = 330, 600, 460
    for i, (m, col) in enumerate(((0.15, ACT), (0.20, GRN))):
        cost = X_.grid(m, 0.0, [])
        d, tr = X_.Driver(Fake(), NoPanel(), False), Trace()
        path = ns['search'](cost, d.cell(), d.goal, [])
        d.follow(path, tr, [])
        print('margin', m, d.state, round(d.time, 1), 's', 'driven', round(d.driven, 2), 'gap', round(100 * d.gap, 1), 'cm; planned gap', round(100 * min(X_.clearance(*X_.centre(p)) for p in path), 1))
        pos = hit = min(tr, key=lambda p: X_.clearance(*p))  # the place that is closest to a wall, in the middle of the picture
        X0 = i * 640
        E = lambda p: (X0 + w / 2 + (p[0] - hit[0]) * z, 100 + h / 2 - (p[1] - hit[1]) * z)
        c.c.save()
        c.c.rectangle(X0, 100, w, h)
        c.c.clip()
        c.c.rectangle(X0, 100, w, h)
        c.col(FLOOR)
        c.c.fill()
        for a in range(X_.NX):
            for b in range(X_.NY):
                if (a, b) not in cost:
                    p = E((a * 0.1, b * 0.1 + 0.1))
                    c.c.rectangle(p[0] + 1, p[1] + 1, 0.1 * z - 2, 0.1 * z - 2)
        c.col((0.969, 0.804, 0.745))
        c.c.fill()
        for a0, b0, a1, b1 in X_.WALLS:
            p = E((a0, b1))
            c.c.rectangle(p[0], p[1], (a1 - a0) * z, (b1 - b0) * z)
        c.col(WALL)
        c.c.fill()
        c.line([E(X_.centre(p)) for p in path], AMB, 8, 1, [2, 16])
        c.line([E(p) for p in tr], SENSE, 8)
        c.circ(*E(pos), 0.13 * z, fill=SENSE, a=0.45)
        c.circ(*E(pos), 0.13 * z, stroke=SENSE, w=4)
        c.c.restore()
        c.text(X0, 38, f'Margin {int(round(100 * m))} cm', 36, INK, True)
        c.text(X0, 82, 'it cuts the corner and hits it' if i == 0 else f'it cuts a corner, too: {100 * d.gap:.0f} cm remain', 34, col, True)
    png('exercise_corner', c)
