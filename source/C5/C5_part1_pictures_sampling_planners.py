"""Pictures and animations for C5.2 and for C5.G6 to C5.G8. One picture: python C5/C5_part1_pictures_sampling_planners.py rrt
The planners are in C5_part1_planners.py, all tests of lines are exact. The numbers for charts come from C5_part1_numbers_all.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_part1_planners import *
import cv2

do = do_(sys.argv[1:])
K = 100
WALL = (0.20, 0.26, 0.31)
FLOOR = (0.988, 0.992, 0.996)
png = lambda name, c: cv2.imwrite(AS + f'C5_part1_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=56, **k: write_gif(fr, GIF + f'C5_part1_{name}.gif', fps, col, dither='none', **k)
length = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))
X = lambda p, top=96: (p[0] * K, top + p[1] * K)


def ground(W=WLD, dim=DIM, top=96, k=K):
    c = Cv(int(dim[0] * k), int(dim[1] * k) + top)
    c.c.rectangle(0, top, dim[0] * k, dim[1] * k)
    c.col(FLOOR)
    c.c.fill()
    for kd, x, y, a, b in W:
        if kd == 0:
            c.c.rectangle(x * k, top + y * k, a * k, b * k)
            c.col(WALL)
            c.c.fill()
        else:
            c.circ(x * k, top + y * k, a * k, fill=WALL)
    c.c.rectangle(2, top + 2, dim[0] * k - 4, dim[1] * k - 4)
    c.col(WALL)
    c.c.set_line_width(5)
    c.c.stroke()
    return c.arr()


def ends(c, s=S0, g=G0, top=96):
    for p, col, t in ((s, SENSE, 'A'), (g, GRN, 'B')):
        c.circ(*X(p, top), 20, fill=col, stroke=WHITE, w=3)
        c.text(X(p, top)[0], X(p, top)[1] + 10, t, 30, WHITE, True, 'c')


def example():
    """the tree that all slides show: the first seed with 210 to 290 attempts"""
    for sd_ in range(1, 100):
        r = tree(WLD, DIM, S0, G0, 3000, STEP, 0.05, sd_, RAD)
        if 210 < r[6] < 290:
            return sd_, r


# FIGURE C5_part1_topic2_step.png       "One step of the tree"
if do('step'):
    c = Cv(1240, 430)
    pts = [(0.5, 2.6), (1.15, 2.2), (1.7, 2.65), (1.75, 1.75), (2.3, 1.35), (1.1, 1.45)]
    par = [None, 0, 1, 1, 3, 1]
    t = (3.35, 0.75)
    i = min(range(len(pts)), key=lambda j: math.dist(pts[j], t))
    k, w, h = 105, 390, 320
    d = math.dist(pts[i], t)
    st = 0.62
    new = (pts[i][0] + (t[0] - pts[i][0]) * st / d, pts[i][1] + (t[1] - pts[i][1]) * st / d)
    for z, tt in enumerate(('1  A random target', '2  The nearest point', '3  One step, then test')):
        X0 = z * 425
        E = lambda p: (X0 + p[0] * k, 70 + p[1] * k)
        c.text(X0, 40, tt, 36, INK, True)
        c.rrect(X0, 62, w, h, 8, fill=(0.975, 0.98, 0.985))
        c.circ(*E((0.55, 0.75)), 40, fill=WALL)
        c.circ(*E((3.0, 2.35)), 48, fill=WALL)
        [c.line([E(pts[a]), E(pts[b])], THINK, 6) for b, a in enumerate(par) if a is not None]
        [c.circ(*E(p), 8, fill=THINK) for p in pts]
        if z:
            c.line([E(pts[i]), E(t)], GRY, 3, 0.9, [4, 9])
            c.circ(*E(pts[i]), 16, stroke=ACT, w=6)
        c.circ(*E(t), 13, fill=AMB)
        if z == 2:
            c.line([E(pts[i]), E(new)], GRN, 9)
            c.circ(*E(new), 12, fill=GRN)
            c.text(E(new)[0] - 18, E(new)[1] - 22, '45 cm', 32, GRN, True, 'r')
    c.text(0, 420, 'amber: random target,  violet: tree,  green: the new branch', 32, GRY)
    png('topic2_step', c)

# FIGURE C5_part1_topic2_rrt.gif        "A tree for one question"
if do('rrt'):
    sd_, (V, P, C_, T, _, _, first, gi, _) = example()
    print('seed', sd_, 'attempts', first, 'points', len(V), 'length', round(C_[gi], 2))
    pt, BG, n, fr = back(P, gi), ground(), len(T), []
    for k in list(range(0, 14)) + list(range(14, n + 1, 5)) + [n] * 12:
        c, m = from_arr(BG), 0
        for q in range(k):
            if T[q, 4] >= 0:
                m = int(T[q, 4])
                c.line([X(V[P[m]]), X(V[m])], THINK, 4, 0.85)
        if 0 < k < 14:
            x, y, nx, ny, i = T[k - 1]
            c.line([X(V[P[int(i)]] if i >= 0 else V[int(-1 - i)]), X((x, y))], GRY, 2, 0.8, [4, 8])
            c.circ(*X((x, y)), 9, fill=ACT if i < 0 else AMB)
        elif 0 < k < n:
            c.circ(*X(T[k - 1][:2]), 9, fill=AMB)
        if k == n:
            c.line([X(V[i]) for i in pt], AMB, 11)
        ends(c)
        c.text(4, 40, f'{k} attempts, {m + 1} points in the tree' if k < n else f'After {n} attempts: a way of {C_[gi]:.1f} m', 38, INK if k < n else GRN, True)
        c.text(4, 82, 'amber dot: the random target of this attempt' if k < n else f'the shortest possible way has {shortest(WLD, DIM, tuple(S0), tuple(G0), RAD)[1]:.1f} m' if k == n and not fr[-1:] == [] else '', 31, GRY)
        fr.append(c.arr())
    fr = [f for f in fr[:14] for _ in range(4)] + fr[14:]
    gif('topic2_rrt', fr, 12, 48, hold_last=16)

# FIGURE C5_part1_topic2_empty.gif      "Why does the tree run into empty space?"
if do('empty'):
    N, st, w = 900, 0.1, 6.0
    r = np.random.default_rng(2)
    A_, PA, B_, PB_ = [(3.0, 3.0)], [-1], [(3.0, 3.0)], [-1]
    for t in range(N):
        i, a = r.integers(len(A_)), r.uniform(0, 2 * pi)
        A_.append((A_[i][0] + st * math.cos(a), A_[i][1] + st * math.sin(a)))
        PA.append(i)
        x = r.random(2) * w
        b = np.array(B_)
        d = np.hypot(*(b - x).T)
        i = int(d.argmin())
        B_.append(tuple(b[i] + (x - b[i]) * min(1, st / max(d[i], 1e-9))))
        PB_.append(i)
    cov = lambda V, n: 100 * len({(int(x / w * 15), int(y / w * 15)) for x, y in V[:n] if 0 <= x < w and 0 <= y < w}) / 225
    k_, fr = 560 / w, []
    print('area', cov(A_, N + 1), cov(B_, N + 1))
    for n in range(20, N + 1, 20):
        c = Cv(1240, 664)
        for z, (V, P, t, col) in enumerate(((A_, PA, 'Grow at any point', ACT), (B_, PB_, 'Grow towards a random target', THINK))):
            Z = z * 680
            c.c.save()
            c.c.rectangle(Z, 100, 560, 560)
            c.c.clip()
            c.c.rectangle(Z, 100, 560, 560)
            c.col((0.975, 0.98, 0.985))
            c.c.fill()
            [c.line([(Z + V[P[i]][0] * k_, 100 + V[P[i]][1] * k_), (Z + V[i][0] * k_, 100 + V[i][1] * k_)], col, 3, 0.8) for i in range(1, n + 1)]
            c.circ(Z + 280, 380, 9, fill=INK)
            c.c.restore()
            c.text(Z, 38, t, 36, INK, True)
            c.text(Z, 82, f'{n} steps, {cov(V, n + 1):.0f}% of the boxes reached', 32, col, True)
        fr.append(c.arr())
    gif('topic2_empty', fr, 12, 40, hold_last=18)

# FIGURE C5_part1_topic2_many.png       "The same question, 100 answers"
if do('many'):
    c = from_arr(ground(top=0))
    L = []
    for s in range(1, 101):
        V, P, C_, T, _, _, first, gi, _ = tree(WLD, DIM, S0, G0, 20000, STEP, 0.05, s, RAD)
        c.line([X(V[i], 0) for i in back(P, gi)], THINK, 4, 0.22)
        L.append((C_[gi], first))
    q, d = shortest(WLD, DIM, tuple(S0), tuple(G0), RAD)
    c.line([X(v, 0) for v in q], AMB, 9)
    ends(c, top=0)
    print('100 runs: length', min(L)[0], np.median([a for a, _ in L]), max(L)[0], 'shortest', d)
    png('topic2_many', c)

# FIGURE C5_part1_topic2_star_step.png  "RRT*: two questions to the neighbours"
if do('star_step'):
    c = Cv(1240, 520)
    # to scale: the numbers at the lines are their lengths, the circle has a radius of 5.6
    N_ = dict(root=(0, 5), a=(3.2, 7.4), b=(6.1, 8.17), c=(3.5, 1.43), d=(11.82, 4.85), new=(7.94, 5.8))
    k, ring = 35, 5.6
    pr = dict(root=0, a=4, b=7, c=5, d=14)
    size = lambda p, q: math.dist(N_[p], N_[q])
    for p, q, l in (('root', 'a', 4), ('a', 'b', 3), ('root', 'c', 5), ('c', 'd', 9), ('new', 'a', 5), ('new', 'b', 3), ('new', 'd', 4)):
        assert abs(size(p, q) - l) < 0.02, (p, q, size(p, q))
    assert min('abcd', key=lambda n: size(n, 'new')) == 'b' and [n for n in 'abcd' if size(n, 'new') < ring] == ['a', 'b', 'd'] and size('root', 'new') > ring
    for z, (tt, sub) in enumerate((('1  Who gives me the cheapest way?', '7 + 3 = 10   or   4 + 5 = 9'), ('2  Are you cheaper through me?', 'before 14, now 9 + 4 = 13'))):
        X0 = z * 640
        E = lambda p: (X0 + p[0] * k + 62, 57 + p[1] * k)

        def edge(p, q, l, side=1, **kw):
            (xa, ya), (xb, yb) = E(N_[p]), E(N_[q])
            c.line([(xa, ya), (xb, yb)], kw.get('col', THINK), kw.get('w', 7), 1, *([[4, 10]] if kw.get('dots') else []))
            f = side * 24 / math.dist((xa, ya), (xb, yb))
            c.text((xa + xb) / 2 + (yb - ya) * f, (ya + yb) / 2 - (xb - xa) * f + 10, str(l), 28, GRY, True, 'c')

        c.text(X0, 40, tt, 36, INK, True)
        c.rrect(X0, 60, 600, 400, 8, fill=(0.975, 0.98, 0.985))
        c.circ(*E(N_['new']), ring * k, stroke=AMB, w=4)
        edge('root', 'a', 4, -1)
        edge('a', 'b', 3, -1)
        edge('root', 'c', 5)
        if z == 0:
            edge('c', 'd', 9)
            edge('b', 'new', 3, -1, col=GRY, w=4, dots=True)
            edge('a', 'new', 5, col=GRN, w=9)
        else:
            edge('a', 'new', 5)
            edge('c', 'd', 9, col=GRY, w=4, dots=True)
            edge('new', 'd', 4, -1, col=GRN, w=9)
        v = dict(pr, new=9, d=14 if z == 0 else 13)
        for n in ('root', 'a', 'b', 'c', 'd', 'new'):
            c.circ(*E(N_[n]), 27, fill=AMB if n == 'new' else THINK)
            c.text(E(N_[n])[0], E(N_[n])[1] + 11, str(v[n]) if not (n == 'new' and z == 0) else '?', 33, INK if n == 'new' else WHITE, True, 'c')
        c.text(X0, 502, sub, 36, GRN, True)
    png('topic2_star_step', c)

# FIGURE C5_part1_topic2_star.gif       "RRT*: the way becomes shorter"
if do('star'):
    N, g = 4000, gamma_star(WLD, DIM, RAD)
    V, P, C_, T, SP, L, first, gi, _ = tree(WLD, DIM, S0, G0, N, STEP, 0.05, 7, RAD, g, 0.5, False, 20)
    print('first', first, 'end', L[-1])
    BG, fr = ground(), []
    for k in list(range(1, 17, 2)) + list(range(17, 40)) + list(range(40, 200, 8)) + [199]:
        c, pr = from_arr(BG), SP[k]
        nn = int((pr > -2).sum())
        [c.line([X(V[pr[i]]), X(V[i])], (0.55, 0.50, 0.82), 2, 0.75) for i in range(1, nn)]
        ok = np.isfinite(L[k])
        if ok:
            c.line([X(V[i]) for i in back(pr, gi)], AMB, 11)
        ends(c)
        c.text(4, 40, f'{(k + 1) * 20:,} attempts', 38, INK, True)
        c.text(1236, 40, f'way: {L[k]:.2f} m' if ok else 'no way yet', 38, GRN if ok else GRY, True, 'r')
        c.text(4, 82, 'every new point also asks its neighbours', 31, GRY)
        fr.append(c.arr())
    gif('topic2_star', fr, 9, 48, hold_last=16)

# FIGURE C5_part1_topic2_cut.png        "Cut the corners"
if do('cut'):
    sd_, (V, P, C_, T, _, _, first, gi, _) = example()
    w = V[back(P, gi)]
    c = from_arr(ground(top=0))
    q, _ = cut(WLD, DIM, w, 100, sd_, RAD)
    c.line([X(v, 0) for v in w], THINK, 7, 0.8)
    c.line([X(v, 0) for v in q], AMB, 11)
    ends(c, top=0)
    print('tree', length(w), 'after 100 cuts', length(q), 'gap', path_clear(WLD, DIM, w), path_clear(WLD, DIM, q))
    png('topic2_cut', c)

# FIGURE C5_part1_topic2_prm.gif        "Road map: think first, answer many questions"
if do('prm'):
    r = np.random.default_rng(11)
    pts, allp = [], []
    while len(pts) < 150:
        p = r.random(2) * DIM
        ok = seg_clear(WLD, DIM, *p, *p) >= RAD
        allp.append((p, ok))
        pts.append(p) if ok else 0
    V = np.array(pts)
    free = lambda a, b: seg_clear(WLD, DIM, *a, *b) >= RAD
    ED = []
    for i in range(150):
        d = np.hypot(*(V - V[i]).T)
        for j in np.argsort(d)[1:8]:
            e = (min(i, int(j)), max(i, int(j)))
            if d[j] < 2.0 and e not in ED and free(V[i], V[j]):
                ED.append(e)

    def query(a, b):
        Vv = np.vstack([V, a, b])
        E2 = list(ED)
        for q in (150, 151):
            d = np.hypot(*(V - Vv[q]).T)
            E2 += [(int(j), q) for j in np.argsort(d)[:8] if free(Vv[q], Vv[j])]
        ad = {}
        [ad.setdefault(i, []).append(j) or ad.setdefault(j, []).append(i) for i, j in E2]
        Q, D, P, dn = [(0, 150)], {150: 0}, {}, set()
        while Q:
            _, u = heapq.heappop(Q)
            if u in dn:
                continue
            dn.add(u)
            for v in ad.get(u, []):
                c = D[u] + math.dist(Vv[u], Vv[v])
                if c < D.get(v, 1e9):
                    D[v], P[v] = c, u
                    heapq.heappush(Q, (c, v))
        p = [151]
        while p[-1] != 150:
            p.append(P[p[-1]])
        return [Vv[i] for i in p[::-1]], D[151]

    qs = [(S0, G0), (np.array([5.6, 5.6]), np.array([11.8, 5.4])), (np.array([2.3, 0.6]), np.array([9.3, 5.5]))]
    res = [query(*q) for q in qs]
    print('points tried', len(allp), 'lines', len(ED), 'ways', [round(r_[1], 2) for r_ in res], 'gaps', [round(path_clear(WLD, DIM, r_[0]), 3) for r_ in res])
    BG, fr = ground(), []

    def dr(np_, ne, t1, t2, q=None, u=1):
        c = from_arr(BG)
        [c.line([X(V[i]), X(V[j])], (0.66, 0.62, 0.88), 3) for i, j in ED[:ne]]
        [c.circ(*X(p), 7, fill=THINK if o else ACT, a=1 if o else 0.55) for p, o in allp[:np_] if o or ne == 0]
        if q is not None:
            p = res[q][0]
            c.line([X(v) for v in p[: max(2, int(len(p) * u + 0.5))]], AMB, 11)
            ends(c, *qs[q])
        c.text(4, 40, t1, 38, INK, True)
        c.text(4, 82, t2, 31, GRY)
        return c.arr()

    na = len(allp)
    fr += [dr(int(na * (i + 1) / 18), 0, f'{int(na * (i + 1) / 18)} random points', 'red: inside an obstacle, thrown away') for i in range(18)]
    fr += [dr(na, int(len(ED) * (i + 1) / 18), f'{int(len(ED) * (i + 1) / 18)} lines', 'each point asks its nearest neighbours: is the straight line free?') for i in range(18)]
    for q in range(3):
        fr += [dr(na, len(ED), f'Question {q + 1}: a way of {res[q][1]:.1f} m', 'the same road map, only a short search', q, (i + 1) / 6) for i in range(6)]
        fr += [dr(na, len(ED), f'Question {q + 1}: a way of {res[q][1]:.1f} m', 'the same road map, only a short search', q)] * 10
    gif('topic2_prm', fr[-10:] + fr[:-10], 11, 48)

# FIGURE C5_part1_topic2_tests.png      "Two free points, and a wall in between"
if do('tests'):
    c = Cv(1240, 470)
    for i, (t, st, rob) in enumerate((('A test every 40 cm', 0.40, 0), ('A test every 10 cm', 0.10, 0), ('40 cm, margin 20 cm', 0.40, 0.20))):
        Z, sc = i * 425, 138
        c.rrect(Z, 100, 390, 330, 10, fill=(0.975, 0.98, 0.985))
        wx = Z + 186
        c.c.rectangle(wx, 112, 0.13 * sc, 306)
        c.col(WALL)
        c.c.fill()
        a, b = (Z + 30, 372), (Z + 360, 232)
        L_ = math.dist(a, b) / sc
        n = math.ceil(L_ / st - 1e-9)  # the distance between two tests is st at most
        hit = 0
        c.line([a, b], GRY, 3, 0.9)
        for k in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            h = wx - rob * sc <= x <= wx + (0.13 + rob) * sc
            hit += h
            if rob:
                c.circ(x, y, rob * sc, fill=ACT if h else SENSE, a=0.30)
            c.circ(x, y, 9 if st < 0.3 else 11, fill=ACT if h else SENSE)
        c.text(Z, 38, t, 36, INK, True)
        c.text(Z, 82, f'{n + 1} tests: ' + ('wall found' if hit else '“free”'), 34, GRN if hit else ACT, True)
        print(t, 'line', round(L_, 2), 'tests', n + 1, 'hits', hit)
    c.text(0, 464, 'The line is 2.6 m long, the wall is 13 cm thick.', 32, GRY)
    png('topic2_tests', c)

# FIGURE C5_part1_topic2_doors.png      "Narrow doors"
if do('doors'):
    c = Cv(1240, 400)
    for i, w in enumerate((1.0, 0.5, 0.2)):
        W, dim, s0, g0 = door(w)
        X0, k = i * 425, 39
        E = lambda p: (X0 + p[0] * k, 60 + p[1] * k)
        c.c.rectangle(X0, 60, 390, 234)
        c.col(FLOOR)
        c.c.fill()
        r = tree(W, dim, s0, g0, 1000, STEP, 0.05, 6, RAD, 0, 0.5, True)
        for _, x, y, a, b in W:
            c.c.rectangle(*E((x, y)), a * k, b * k)
        c.col(WALL)
        c.c.fill()
        V, P = r[0], r[1]
        [c.line([E(V[P[j]]), E(V[j])], THINK, 2, 0.8) for j in range(1, len(V))]
        c.rrect(X0, 60, 390, 234, 1, stroke=WALL, lw=4)
        if r[7] >= 0:
            c.line([E(V[j]) for j in back(P, r[7])], AMB, 7)
        c.circ(*E(s0), 12, fill=SENSE)
        c.circ(*E(g0), 12, fill=GRN)
        c.text(X0, 40, f'Door {int(100 * w)} cm', 36, INK, True)
        c.text(X0, 336, f'way after {r[6]} attempts' if r[6] > 0 else 'no way after 1,000 attempts', 33, GRN if r[6] > 0 else ACT, True)
        print(w, r[6])
    png('topic2_doors', c.arr()[:352])

# FIGURE C5_part1_G7_two_ways.png       "Cutting corners does not change the side"
if do('two'):
    c = Cv(1240, 400)
    gs, k = gamma_star(TWO, DIM, RAD), 48.4
    for i, (t, col) in enumerate((('Tree, then 300 cuts: 100 runs', THINK), ('RRT*, 4,000 attempts: 100 runs', GRN))):
        X0 = i * 640
        E = lambda p: (X0 + p[0] * k, 60 + p[1] * k)
        c.c.rectangle(X0, 60, 600, 6 * k)
        c.col(FLOOR)
        c.c.fill()
        for _, x, y, a, b in TWO:
            c.c.rectangle(*E((x, y)), a * k, b * k)
        c.col(WALL)
        c.c.fill()
        low = 0
        for s in range(1, 101):
            if i == 0:
                V, P, _, _, _, _, _, gi, _ = tree(TWO, DIM, TWO_S, TWO_G, 20000, STEP, 0.05, s, RAD)
                p = [tuple(v) for v in cut(TWO, DIM, V[back(P, gi)], 300, s, RAD)[0]]
            else:
                V, P, _, _, _, _, _, gi, _ = tree(TWO, DIM, TWO_S, TWO_G, 4000, STEP, 0.05, s, RAD, gs, 0.5, False, 4000)
                p = [tuple(V[j]) for j in back(P, gi)]
            low += max(v[1] for v in p) > 5
            c.line([E(v) for v in p], col, 3, 0.25)
        c.rrect(X0, 60, 600, 6 * k, 1, stroke=WALL, lw=4)
        for p, cc in ((TWO_S, SENSE), (TWO_G, GRN)):
            c.circ(*E(p), 14, fill=cc, stroke=WHITE, w=3)
        c.text(X0, 40, t, 34, INK, True)
        c.text(X0, 60 + 6 * k + 40, f'{low} of 100 take the long way', 34, ACT if low else GRN, True)
        print(t, low)
    png('G7_two_ways', c)

# FIGURE C5_part1_G8_samplers.png       "Where do the points go?"
if do('samplers'):
    W, dim, s0, g0 = door(0.2)
    c = Cv(1240, 380)
    for i, (t, kind) in enumerate((('Equal chance', 0), ('Gaussian', 1), ('Bridge test', 2))):
        rg = np.random.default_rng(4)
        pts, tries = [], 0
        cl = lambda p: seg_clear(W, dim, *p, *p) >= RAD and 0 < p[0] < dim[0] and 0 < p[1] < dim[1]
        while len(pts) < 200:
            tries += 1
            p = rg.random(2) * dim
            if kind == 0:
                pts += [p] if cl(p) else []
                continue
            q = p + rg.normal(size=2) * 0.3
            if kind == 1 and cl(p) != cl(q):
                pts.append(p if cl(p) else q)
            if kind == 2 and not cl(p) and not cl(q) and cl((p + q) / 2):
                pts.append((p + q) / 2)
        X0, k = i * 425, 39
        E = lambda p: (X0 + p[0] * k, 60 + p[1] * k)
        c.c.rectangle(X0, 60, 390, 234)
        c.col(FLOOR)
        c.c.fill()
        for _, x, y, a, b in W:
            c.c.rectangle(*E((x, y)), a * k, b * k)
        c.col(WALL)
        c.c.fill()
        c.rrect(X0, 60, 390, 234, 1, stroke=WALL, lw=4)
        [c.circ(*E(p), 5, fill=THINK) for p in pts]
        ind = sum(5.0 <= p[0] <= 5.4 and abs(p[1] - 3) < 0.1 for p in pts)
        c.text(X0, 40, t, 36, INK, True)
        c.text(X0, 336, f'{ind} of 200 in the door', 34, GRN if ind > 5 else ACT, True)
        print(t, 'tries', tries, 'in the door', ind)
    png('G8_samplers', c.arr()[:352])

# FIGURE C5_part1_slide21_topic2_opener.gif  opener of topic C5.2
if do('o2'):
    W = np.array([(1, 3.1, 3.0, 0.75, 0), (1, 6.2, 2.2, 0.8, 0), (1, 4.6, 5.2, 0.7, 0), (1, 7.6, 5.0, 0.75, 0), (1, 2.2, 6.2, 0.7, 0), (1, 5.6, 7.6, 0.65, 0), (1, 8.3, 7.7, 0.5, 0), (1, 1.4, 8.4, 0.4, 0), (1, 8.6, 2.6, 0.35, 0), (1, 4.2, 1.1, 0.4, 0)], float)
    dim, s, g = np.array([9.0, 9.0]), np.array([0.8, 0.8]), np.array([8.2, 8.4])
    for sd_ in range(1, 200):
        V, P, C_, T, _, _, first, gi, _ = tree(W, dim, s, g, 6000, 0.28, 0.0, sd_, RAD)
        if 1000 < first < 1500:
            break
    pt, dep = back(P, gi), np.zeros(len(V))
    for i in range(1, len(V)):
        dep[i] = dep[P[i]] + 1
    c = Cv(900, 900, DK)
    [c.circ(x * 100, y * 100, a * 100 - 6, fill=(0.21, 0.29, 0.36)) for _, x, y, a, b in W]
    cur, fr, k, n, mx = c.arr(), [], 1, 64, dep.max()
    for i in range(n + 22):
        j = 1 + int((len(V) - 1) * min(1, (i + 1) / n) ** 1.4)
        c = from_arr(cur)
        for q in range(k, j):
            u = min(1, dep[q] / mx * 1.1)
            c.line([tuple(V[P[q]] * 100), tuple(V[q] * 100)], tuple(a + (b - a) * u for a, b in zip((0.95, 0.66, 0.23), (0.52, 0.47, 0.93))), 4.5 - 2 * u)
        k = max(k, j)
        cur = c.arr()
        c = from_arr(cur)
        if i >= n:
            c.line([tuple(V[q] * 100) for q in pt[: max(2, int(len(pt) * min(1, (i - n + 1) / 12)))]], WHITE, 9)
        c.circ(*(s * 100), 14, fill=ACT)
        c.circ(*(g * 100), 14, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    gif('slide21_topic2_opener', fr, 14, 96, hold_last=16)
