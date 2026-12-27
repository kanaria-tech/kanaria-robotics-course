"""Pictures and animations for C5.8 (can a network learn to plan?) and for C5.G18, C5.G19.
One picture: python C5/C5_part2_pictures_learning.py walker
The networks come from C5_part2_learned_planning.py (train them first)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_part2_learned_planning import *
import cv2

do = do_(sys.argv[1:])
png = lambda name, c: cv2.imwrite(AS + f'C5_part2_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=64, **k: write_gif(fr, GIF + f'C5_part2_{name}.gif', fps, col, dither='none', **k)
DARK = (0.20, 0.26, 0.31)


def grid_pic(f, cs, x0, y0, c):
    h, w = f.shape
    c.c.rectangle(x0, y0, w * cs, h * cs)
    c.col((0.985, 0.99, 0.995))
    c.c.fill()
    for y, x in np.argwhere(~f):
        c.c.rectangle(x0 + x * cs - 0.3, y0 + y * cs - 0.3, cs + 0.6, cs + 0.6)
        c.col(DARK)
        c.c.fill()


def best_way(f, s, g, D):
    p = [s]
    while p[-1] != g:
        x, y = p[-1]
        p.append(min(((D[y + DY[k], x + DX[k]] + math.hypot(DX[k], DY[k]), (x + int(DX[k]), y + int(DY[k]))) for k in range(8) if ok(f, x, y, k)))[1])
    return p


# FIGURE C5_part2_topic8_training.png
#        "What is a network, and what is training?" | topic C5.8
if do('training'):
    # a place where only one step is right: every other step makes the whole way at least half a square longer. The answer of the
    # network in the picture is the free step beside it, and with this one the whole way is much longer. The goal is far away
    r = np.random.default_rng(12)
    while True:
        f, s, g, D = task(r, boxes)
        w = best_way(f, s, g, D)
        good = []
        for i in range(3, len(w) - 1):
            x, y = w[i]
            way = [math.hypot(DX[k], DY[k]) + D[y + DY[k], x + DX[k]] if ok(f, x, y, k) else 1e9 for k in range(8)]
            k0 = int(np.argmin(way))
            wrong = (k0 + 1) % 8
            boxes_near = (~f)[max(0, y - HP) : y + HP + 1, max(0, x - HP) : x + HP + 1].mean()
            if sorted(way)[1] > way[k0] + 0.5 and way[k0] + 0.8 < way[wrong] < 1e8 and boxes_near > 0.15 and way[k0] > 10 and HP < x < f.shape[1] - HP - 1 and HP < y < f.shape[0] - HP - 1:
                good.append((x, y, k0, wrong, [round(float(v - way[k0]), 2) for v in way]))
        if good:
            break
    x, y, k0, wrong, extra = good[len(good) // 2]
    print('training picture: place', (x, y), 'goal', g, 'right step', k0, 'wrong step', wrong, 'extra way of the 8 steps', extra)
    c = Cv(1240, 620)
    cs = 300 / 13
    F_ = np.pad(~f, HP, constant_values=True)[y : y + 13, x : x + 13]
    c.text(0, 36, 'Question', 36, INK, True)
    c.text(0, 74, '13 × 13 squares, goal', 28, GRY)
    grid_pic(~F_, cs, 0, 100, c)
    q = (6.5 * cs, 100 + 6.5 * cs)
    a = math.atan2(g[1] - y, g[0] - x)
    c.circ(*q, 14, fill=SENSE)
    c.arrow(q[0] + 18 * c_(a), q[1] + 18 * s_(a), q[0] + 105 * c_(a), q[1] + 105 * s_(a), GRN, 7, 22)
    # the network
    L = [[(430, 140 + i * 44) for i in range(6)], [(560, 118 + i * 44) for i in range(7)], [(690, 140 + i * 44) for i in range(6)]]
    rr = np.random.default_rng(3)
    for A_, B_ in zip(L, L[1:]):
        for p in A_:
            for z in B_:
                c.line([p, z], THINK if rr.random() < 0.6 else ACT, 1 + 3 * rr.random() ** 2, 0.5)
    for l in L:
        [c.circ(*p, 13, fill=INK) for p in l]
    c.text(560, 36, 'Network', 36, INK, True, 'c')
    c.text(560, 74, '43,912 adjustable numbers', 28, GRY, False, 'c')
    c.arrow(318, 250, 398, 250, GRY, 7, 22)
    c.arrow(722, 250, 802, 250, GRY, 7, 22)
    # the answer
    c.text(850, 36, 'Answer', 36, INK, True)
    c.text(850, 74, 'one of eight steps', 28, GRY)
    o = (985, 250)
    for k in range(8):
        n = math.hypot(DX[k], DY[k])
        e = (o[0] + DX[k] / n * 118, o[1] + DY[k] / n * 118)
        c.arrow(o[0] + DX[k] / n * 26, o[1] + DY[k] / n * 26, *e, ACT if k == wrong else (0.74, 0.79, 0.83), 11 if k == wrong else 6, 26)
    c.circ(*o, 14, fill=SENSE)
    # the teacher
    c.rrect(0, 450, 1240, 165, 18, fill=LT)
    c.text(26, 498, 'Teacher', 34, GRN, True)
    c.text(26, 540, 'knows the shortest way', 28, GRY)
    c.text(26, 578, '(Dijkstra)', 28, GRY)
    n = math.hypot(DX[k0], DY[k0])
    c.arrow(425 - DX[k0] / n * 48, 532 - DY[k0] / n * 48, 425 + DX[k0] / n * 48, 532 + DY[k0] / n * 48, GRN, 12, 30)
    c.arrow(520, 532, 600, 532, GRY, 7, 22)
    c.text(630, 512, 'Compare. Then change the 43,912 numbers', 30, INK, True)
    c.text(630, 556, 'a little, so that the error gets smaller.', 30, INK, True)
    png('topic8_training', c)

# FIGURE C5_part2_topic8_guess.png
#        "A learned guess" | topic C5.8
if do('guess'):
    from C5_shared_planning_library import astar

    net = load('guesser', 0)
    r = np.random.default_rng([99, 5])
    best = None
    T = [task(r, lambda r: boxes(r, N, 17)) for _ in range(1000)]
    # the picture shows a typical map: its four counts are close to the four means of 1,000 maps
    want = np.array([508, 109, 76, 58])
    for f, s, g, D in T:
        oc = octile(f, g).astype(float)
        H4 = (0 * oc, oc, learned_guess(net, f, g).astype(float), 1.2 * oc)
        n = np.array([search(f, *s, *g, h)[0] for h in H4])
        e = np.abs(np.log(n / want)).sum()
        if best is None or e < best[0]:
            best = (e, f, s, g, D, H4, n)
    _, f, s, g, D, H4, n = best
    print('typical map', n)
    c = Cv(1240, 1360)
    cs = 595 / N
    for i, (t, h, col) in enumerate(zip(('No guess (Dijkstra)', 'Octile (part 1)', 'Network', 'Octile × 1.2'), H4, (GRY, THINK, ACT, GRN))):
        ox, oy = (i % 2) * 645, (i // 2) * 690
        grid_pic(f, cs, ox, oy + 60, c)
        p, o, G = astar(f, s, g, hf=lambda q: h[q[1], q[0]])
        for q in o:
            if f[q[1], q[0]]:
                c.c.rectangle(ox + q[0] * cs + 1, oy + 60 + q[1] * cs + 1, cs - 2, cs - 2)
                c.col((0.80, 0.77, 0.95))
                c.c.fill()
        c.line([(ox + (a + 0.5) * cs, oy + 60 + (b + 0.5) * cs) for a, b in p], AMB, 9)
        for q, cc in ((s, SENSE), (g, GRN)):
            c.circ(ox + (q[0] + 0.5) * cs, oy + 60 + (q[1] + 0.5) * cs, 13, fill=cc, stroke=WHITE, w=3)
        c.text(ox, oy + 42, t, 36, INK, True)
        c.text(ox + 595, oy + 42, f'{len(o)}', 40, THINK, True, 'r')
    png('topic8_guess', c)

# FIGURE C5_part2_topic8_walker.gif
#        "What the network never saw" | topic C5.8
if do('walker'):
    net = load('walker', 0)
    r = np.random.default_rng(4)
    A_ = next((f, s, g, D, p) for f, s, g, D in (task(r, boxes, 24) for _ in range(99)) for st, p in [walk(net, f, s, g)] if st == 'arrived' and D[s[1], s[0]] > 34)
    B_ = next((f, s, g, D, p) for f, s, g, D in (task(r, library, 24) for _ in range(999)) for st, p in [walk(net, f, s, g)] if st == 'circles' and len(p) > 16)
    fr = []
    T = max(len(A_[4]), len(B_[4]))
    S = [(480 / N, 0, 100), (700 / 48, 540, 100)]
    for i in list(range(1, T + 1)) + [T] * 14:
        c = Cv(1240, 640)
        for z, (f, s, g, D, p) in enumerate((A_, B_)):
            cs, ox, oy = S[z]
            grid_pic(f, cs, ox, oy, c)
            X = lambda v: (ox + (v[0] + 0.5) * cs, oy + (v[1] + 0.5) * cs)
            j = min(i, len(p))
            end = i >= len(p)
            c.line([X(v) for v in best_way(f, s, g, D)], GRY, 4, 0.7, [4, 11])
            q = X(p[j - 1])
            c.c.save()
            c.c.rectangle(ox, oy, f.shape[1] * cs, f.shape[0] * cs)
            c.c.clip()
            c.c.rectangle(q[0] - (HP + 0.5) * cs, q[1] - (HP + 0.5) * cs, (2 * HP + 1) * cs, (2 * HP + 1) * cs)
            c.col(THINK, 0.13)
            c.c.fill()
            c.c.restore()
            c.line([X(v) for v in p[:j]], AMB if not (end and z) else ACT, 8) if j > 1 else None
            c.circ(*X(g), 11, fill=GRN)
            c.circ(*q, 12, fill=SENSE if not (end and z) else ACT)
            c.text(ox, 38, ('A new map of the same kind', 'The library')[z], 35, INK, True)
            c.text(ox, 80, ('arrived', 'walks to and fro')[z] if end else 'violet: all that it sees', 30, (GRN, ACT)[z] if end else GRY, True)
        c.text(0, 625, 'dashed: the shortest way', 28, GRY)
        fr.append(c.arr())
    gif('topic8_walker', fr[-14:] + [fr[0]] * 4 + fr[:-14], 9, 64)
    print('walker', len(A_[4]), len(B_[4]))

if do('arrows') or do('wet'):
    W, H = 20, 10
    f = np.ones((H, W), bool)
    for x, y, w, h in ((4, 0, 1, 6), (8, 4, 1, 6), (12, 2, 4, 2), (12, 6, 1, 4), (16, 6, 4, 1)):
        f[y : y + h, x : x + w] = False
    g = (18, 8)
    cs = 62
    free = np.argwhere(f)

    def sweep(V):
        U = V.copy()
        A = -np.ones((H, W), int)
        for y, x in free:
            if (x, y) == g:
                continue
            b = (1e9, -1)
            for k in range(8):
                a_, b_ = x + DX[k], y + DY[k]
                if 0 <= a_ < W and 0 <= b_ < H and f[b_, a_] and (not (DX[k] and DY[k]) or (f[y, a_] and f[b_, x])):
                    b = min(b, (V[b_, a_] + math.hypot(DX[k], DY[k]), k))
            U[y, x] = b[0]
            A[y, x] = b[1] if b[0] < 1e8 else -1
        return U, A


# FIGURE C5_part2_topic8_arrows.gif
#        "An arrow for every place" | topic C5.8
if do('arrows'):
    V = np.full((H, W), 1e9)
    V[g[1], g[0]] = 0
    fr = []
    k = 0
    VV = [(V, -np.ones((H, W), int))]
    while True:
        U, A = sweep(V)
        k += 1
        VV.append((U, A))
        if np.allclose(U, V):
            break
        V = U
    print('sweeps', k - 1, V[f].max())
    mx = V[f].max()
    for i, (V_, A) in enumerate(VV[:-1]):
        c = Cv(1240, H * cs + 96)
        c.c.rectangle(0, 96, W * cs, H * cs)
        c.col((0.985, 0.99, 0.995))
        c.c.fill()
        for y in range(H):
            for x in range(W):
                X0, Y0 = x * cs, 96 + y * cs
                if not f[y, x]:
                    c.c.rectangle(X0, Y0, cs, cs)
                    c.col((0.20, 0.26, 0.31))
                    c.c.fill()
                    continue
                if V_[y, x] < 1e8:
                    u = V_[y, x] / mx
                    c.c.rectangle(X0 + 1, Y0 + 1, cs - 2, cs - 2)
                    c.col(tuple(a + (b - a) * u for a, b in zip((0.80, 0.93, 0.84), (0.80, 0.77, 0.94))))
                    c.c.fill()
                    if A[y, x] >= 0:
                        q = A[y, x]
                        n_ = math.hypot(DX[q], DY[q])
                        m = (X0 + cs / 2, Y0 + cs / 2)
                        c.arrow(m[0] - DX[q] / n_ * 17, m[1] - DY[q] / n_ * 17, m[0] + DX[q] / n_ * 21, m[1] + DY[q] / n_ * 21, INK, 4.5, 15)
        c.circ((g[0] + 0.5) * cs, 96 + (g[1] + 0.5) * cs, 22, fill=GRN)
        n = int((V_[f] < 1e8).sum())
        c.text(
            4,
            40,
            f'Round {i}: {n} of {len(free)} places have an arrow' if i < k - 1 else f'After {i} rounds nothing changes any more',
            38,
            INK if i < k - 1 else GRN,
            True,
        )
        c.text(4, 82, 'every place looks at its neighbours and points to the best one', 30, GRY)
        fr += [c.arr()] * (2 if i < 6 else 1)
    write_gif(fr, GIF + 'C5_part2_topic8_arrows.gif', 5, 48, dither='none', hold_last=9)

# FIGURE C5_part2_topic8_wet.png
#        "A wet floor changes the plan" | topic C5.8
if do('wet'):
    W, H = 11, 6
    cs = 54
    ST = {(x, 4) for x in range(2, 9)}
    s0, g0 = (1, 4), (9, 4)
    c = Cv(1240, 470)
    out = []
    for z, sl in enumerate((0.0, 0.2)):
        V = np.zeros((H, W))
        A = np.zeros((H, W), int)
        D4 = ((1, 0), (0, 1), (-1, 0), (0, -1))

        def go(x, y, k):
            a, b = x + D4[k][0], y + D4[k][1]
            return (a, b) if 0 <= a < W and 0 <= b < H else (x, y)

        for _ in range(3000):
            U = V.copy()
            for y in range(H):
                for x in range(W):
                    if (x, y) == g0 or (x, y) in ST:
                        continue
                    v = []
                    for k in range(4):
                        e = 0
                        for q, p in ((k, 1 - sl), ((k + 1) % 4, sl / 2), ((k + 3) % 4, sl / 2)):
                            n = go(x, y, q)
                            e += p * (1 + (100 if n in ST else V[n[1], n[0]]))
                        v.append(e)
                    U[y, x] = min(v)
                    A[y, x] = int(np.argmin(v))
            if abs(U - V).max() < 1e-9:
                break
            V = U
        ox = z * 640
        c.text(ox, 38, ('Dry floor', 'Wet floor: slips 2 of 10 times')[z], 36, INK, True)
        for y in range(H):
            for x in range(W):
                X0, Y0 = ox + x * cs, 100 + y * cs
                c.c.rectangle(X0 + 1, Y0 + 1, cs - 2, cs - 2)
                c.col((0.95, 0.62, 0.52) if (x, y) in ST else (0.93, 0.95, 0.97))
                c.c.fill()
                if (x, y) not in ST and (x, y) != g0:
                    d = D4[A[y, x]]
                    m = (X0 + cs / 2, Y0 + cs / 2)
                    c.arrow(m[0] - d[0] * 14, m[1] - d[1] * 14, m[0] + d[0] * 17, m[1] + d[1] * 17, (0.62, 0.68, 0.73), 3.5, 12)
        p = [s0]
        while p[-1] != g0 and len(p) < 60:
            p.append(go(*p[-1], A[p[-1][1], p[-1][0]]))
        c.line([(ox + (x + 0.5) * cs, 100 + (y + 0.5) * cs) for x, y in p], AMB, 9)
        c.circ(ox + (s0[0] + 0.5) * cs, 100 + (s0[1] + 0.5) * cs, 17, fill=SENSE)
        c.circ(ox + (g0[0] + 0.5) * cs, 100 + (g0[1] + 0.5) * cs, 17, fill=GRN)
        c.text(ox + 5.5 * cs, 100 + 4.68 * cs, 'stairs down', 30, (0.55, 0.16, 0.08), True, 'c')
        out.append((len(p) - 1, V[s0[1], s0[0]]))
        c.text(ox, 80, f'{len(p)-1} steps' + (', beside the stairs' if z == 0 else ', far from the stairs'), 30, (GRN, THINK)[z], True)
    print(out)
    cv2.imwrite(AS + 'C5_part2_topic8_wet.png', c.arr()[..., ::-1])

# FIGURE C5_part2_topic8_opener.gif
#        "Can a network learn to plan?" | topic C5.8
if do('opener'):
    n = 90
    f = np.ones((n, n), bool)
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    ob = [(26, 64, 9), (48, 40, 11), (70, 58, 9), (64, 16, 8), (22, 28, 7), (44, 78, 6)]
    yy, xx = np.mgrid[0:n, 0:n]
    for x, y, r_ in ob:
        f &= np.hypot(xx - x, yy - y) > r_ + 1.5
    g = (81, 9)
    D = field(f, *g)
    M = np.where(D < 1e8, D, np.nan)
    D2 = np.where(np.isnan(M), np.nanmax(M) + 6, M)
    D2 = cv2.GaussianBlur(D2.astype(np.float32), (0, 0), 1.3)
    gy, gx = np.gradient(D2)
    r = np.random.default_rng(2)
    S = []
    while len(S) < 230:
        p = r.random(2) * (n - 4) + 2
        if not f[int(p[1]), int(p[0])] or D[int(p[1]), int(p[0])] > 1e8:
            continue
        L = [p]
        for _ in range(700):
            q = L[-1]
            i, j = int(q[0]), int(q[1])
            v = np.array([-gx[j, i], -gy[j, i]])
            m = np.hypot(*v)
            if m < 1e-6 or np.hypot(q[0] - g[0], q[1] - g[1]) < 1.6:
                break
            L.append(np.clip(q + v / m * 0.35, 1, n - 2))
        if len(L) > 30:
            S.append((np.array(L) * 10, r.random()))
    c = Cv(900, 900, DK)
    [c.circ(x * 10 + 5, y * 10 + 5, r_ * 10, fill=(0.27, 0.36, 0.44)) for x, y, r_ in ob]
    [c.line([tuple(v) for v in L[::6]], (0.23, 0.31, 0.39), 2) for L, _ in S]
    B = c.arr()
    fr = []
    F = 60
    for i in range(F):
        c = from_arr(B)
        for L, o in S:
            for rep in range(1 if len(L) < 150 else 2):
                u = (i / F + o + rep * 0.5) % 1
                j = int(u * (len(L) + 26))
                a, b = max(0, j - 26), min(len(L) - 1, j)
                if b - a > 1:
                    w = a / len(L)
                    c.line([tuple(v) for v in L[a : b + 1 : 3]], tuple(p + (q - p) * w for p, q in zip((0.52, 0.47, 0.93), (0.95, 0.66, 0.23))), 4.5, 0.9)
        c.circ(g[0] * 10 + 5, g[1] * 10 + 5, 20, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part2_topic8_opener.gif', 15, 96, dither='none')
