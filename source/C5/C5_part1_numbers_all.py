"""Every number of C5, part 1, computed again. One part: python C5/C5_part1_numbers_all.py hand library ...
Results are printed and kept in C5_part1_numbers_all.json. The Webots numbers come from C5_part1_webots_experiments.py, the simulation
of the local planner from C5_part1_local_planner.py. Times are measured on one core of an Apple M5 Pro."""

import sys, json, os, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C5_part1_planners import *

OUT = ROOT + '/C5/C5_part1_numbers_all.json'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]


def put(name, value):
    j = json.load(open(OUT)) if os.path.exists(OUT) else {}
    j[name] = value
    json.dump(j, open(OUT, 'w'), indent=1, default=lambda v: v.item() if hasattr(v, 'item') else v.tolist())
    print('\n#', name, '\n', json.dumps(value, default=lambda v: v.item() if hasattr(v, 'item') else v.tolist())[:1800], flush=True)


rng_pct = lambda v, q=(10, 50, 90): [round(float(x), 3) for x in np.percentile(v, q)]
length = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))
F = lib()

# ───────── A* by hand: 7 x 5 cells, four neighbours, every step costs 1, guess = steps to the right + steps down
WALL7 = {(1, 1), (2, 1), (3, 1), (3, 2), (1, 3), (2, 3), (3, 3)}
S7, G7 = (1, 2), (6, 4)


def by_hand(guess_on=True, prefer=0):
    h = lambda c: abs(c[0] - G7[0]) + abs(c[1] - G7[1]) if guess_on else 0
    G, P, done, log = {S7: 0}, {}, [], []
    while True:
        # smallest sum first; equal sums: smaller guess first. prefer: only for Dijkstra, order of cells with the same price
        q = sorted((G[c] + h(c), h(c), prefer * (abs(c[0] - G7[0]) + abs(c[1] - G7[1])), c) for c in G if c not in done)
        f, hh, _, c = q[0]
        clear = len(q) == 1 or q[0][:2] != q[1][:2]
        done.append(c)
        new = []
        if c != G7:
            for d in ((1, 0), (0, 1), (0, -1), (-1, 0)):
                n = (c[0] + d[0], c[1] + d[1])
                if 0 <= n[0] < 7 and 0 <= n[1] < 5 and n not in WALL7 and G[c] + 1 < G.get(n, 99):
                    G[n], P[n] = G[c] + 1, c
                    new.append(n)
        log.append(dict(cell=c, g=G[c], h=hh, f=f, clear=clear, queue=[(x[3], x[0], x[1]) for x in q], new=new))
        if c == G7:
            p = [c]
            while p[-1] != S7:
                p.append(P[p[-1]])
            return log, p[::-1], G


if do('hand'):
    log, p, G = by_hand()
    for l in log:
        print(l['cell'], 'g h f', l['g'], l['h'], l['f'], 'unique:', l['clear'], 'queue', [(a, b) for a, b, _ in l['queue']])
    D = [len(by_hand(False, k)[0]) for k in (1, -1)]
    put('hand', dict(cells=len(log), length=len(p) - 1, free=35 - len(WALL7), dijkstra_best_and_worst_order=D, always_unique=all(l['clear'] for l in log), sums=[l['f'] for l in log]))

if do('graph'):  # Dijkstra by hand on six rooms
    E = [('Desk', 'Shelves', 5), ('Desk', 'Café', 2), ('Café', 'Shelves', 1), ('Shelves', 'Stairs', 4), ('Shelves', 'Office', 4), ('Café', 'Office', 7), ('Stairs', 'Reading', 4), ('Office', 'Reading', 2)]
    ad = {}
    for a, b, w in E:
        ad.setdefault(a, []).append((b, w))
        ad.setdefault(b, []).append((a, w))
    G, P, done = {'Desk': 0}, {}, []
    while len(done) < 6:
        u = min((k for k in G if k not in done), key=G.get)
        done.append(u)
        for v, w in ad[u]:
            if v not in done and G[u] + w < G.get(v, 99):
                G[v], P[v] = G[u] + w, u
    put('graph', dict(order=done, price=G, parent=P))

# ───────── the library, always from A to B
if do('library'):
    R = {}
    for n, h, g in (('dijkstra', 'none', 0), ('line', 'euclid', 0), ('octile', 'octile', 0), ('manhattan', 'manhattan', 0), ('greedy', 'octile', 1)):
        p, o, _ = astar(F, A, B, h, greedy=bool(g))
        R[n] = dict(cells=len(o), length=round(plen(p) / 2, 3), clear=round(path_clear(LIB, LDIM, metres(p)), 3))
    R['free'] = int(F.sum())
    R['factor'] = R['dijkstra']['cells'] / R['octile']['cells']
    # the pocket: from the left of the display wall to B
    for n, g in (('trap_astar', 0), ('trap_greedy', 1), ('trap_dijkstra', 2)):
        p, o, _ = astar(F, (23, 22), B, 'none' if g == 2 else 'octile', greedy=g == 1)
        R[n] = dict(cells=len(o), length=round(plen(p) / 2, 3))
    # three price lists
    import cv2

    d = cv2.distanceTransform(F.astype(np.uint8), cv2.DIST_L2, 5)
    near = np.clip(3.2 - d, 0, None)
    quiet = np.ones_like(d)
    quiet[1:14, 21:47] = 6
    for n, c in (('short', None), ('safe', 1 + 3 * near), ('quiet', quiet)):
        p, o, _ = astar(F, A, B, 'none', cost=c)
        R['cost_' + n] = dict(length=round(plen(p) / 2, 2), clear=round(path_clear(LIB, LDIM, metres(p)), 2), in_room=sum(x > 20 and y < 14 for x, y in p))
    R['price_at_wall'] = float((1 + 3 * near)[F].max())
    R['price_ends_at_m'] = 3.2 * 0.5
    # the string: once for a point, once for the robot with a radius of 20 cm, and the true shortest path
    p = metres(astar(F, A, B)[0])
    for n, r in (('point', 1e-9), ('robot', ROBOT)):
        q = pull(LIB, LDIM, p, r)
        R['string_' + n] = dict(length=round(length(q), 2), points=len(q), clear=round(path_clear(LIB, LDIM, q), 3))
    q, L = shortest(LIB, LDIM, p[0], p[-1], ROBOT)
    R['shortest_robot'] = dict(length=round(L, 2), clear=round(path_clear(LIB, LDIM, q), 3))
    R['grid_points'] = len(p)
    put('library', R)

# ───────── mistake 1 of C5.G1: a cell is "done" when it goes into the queue. Mazes with equal steps and four neighbours
if do('early'):
    import heapq, random

    def early(free, s, g, h, mistake):
        Q, G, done = [(h(s), s)], {s: 0}, {s} if mistake else set()
        while Q:
            _, c = heapq.heappop(Q)
            if not mistake:
                if c in done:
                    continue
                done.add(c)
            if c == g:
                return G[c]
            for n in ((c[0] - 1, c[1]), (c[0], c[1] - 1), (c[0], c[1] + 1), (c[0] + 1, c[1])):
                if n in free and n not in done and G[c] + 1 < G.get(n, 1e9):
                    G[n] = G[c] + 1
                    if mistake:
                        done.add(n)
                    heapq.heappush(Q, (G[n] + h(n), n))

    random.seed(0)
    N, bad = 0, dict(astar=0, dijkstra=0)
    for t in range(20000):
        n = random.choice((5, 6, 7, 8, 12))
        free = {(x, y) for x in range(n) for y in range(n) if random.random() > 0.3}
        s, g = (0, 0), (n - 1, n - 1)
        if t % 2:
            s, g = random.choice(sorted(free)), random.choice(sorted(free))
        if s not in free or g not in free:
            continue
        h = lambda c: abs(c[0] - g[0]) + abs(c[1] - g[1])
        a = early(free, s, g, h, False)
        if a is None:
            continue
        N += 1
        bad['astar'] += early(free, s, g, h, True) > a
        bad['dijkstra'] += early(free, s, g, lambda c: 0, True) > a
    put('early', dict(mazes=N, too_long=bad))

# ───────── C5.G5: is the shortest way on the grid, times 0.92, a safe guess for the curve "3 ahead, 1 to the side"?
if do('grid_guess'):
    c = 1 / math.cos(math.pi / 8)                    # worst factor of a grid without obstacles
    f = np.ones((7, 8), bool)
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    s, g = (2, 2), (5, 3)
    free_grid = plen(astar(f, s, g)[0])
    f[3, 3] = f[2, 5] = False                        # one blocked cell on each side of the curve
    grid = plen(astar(f, s, g)[0])
    q8 = math.pi / 4                                 # the piece of the lattice: straight on, then a curve to the direction of 45 degrees
    rad = 1 / (1 - math.cos(q8))
    straight = 3 - rad * math.sin(q8)
    P_ = [(0, 0)] + [(straight + rad * math.sin(a), rad * (1 - math.cos(a))) for a in np.linspace(0, q8, 2001)]
    gap = lambda bx, by: min(math.hypot(max(bx - 0.5 - a, 0, a - bx - 0.5), max(by - 0.5 - b, 0, b - by - 0.5)) for a, b in P_)
    put('grid_guess', dict(curve=round(length(P_), 3), gap_to_cells=[round(gap(1, 1), 3), round(gap(3, 0), 3)], free_grid=round(free_grid, 3), grid=round(grid, 3), times_0_92=round(0.92 * grid, 2), times_exact_factor=round(grid / c, 2)))

# ───────── 200 random maps with 60 x 60 cells
if do('bench'):
    R, AA = {}, {}
    for f, bx, s, g in maps(200):
        p, o, _ = astar(f, s, g, 'none')
        L = plen(p)
        for n, h, w, gr in (('none', 'none', 1, 0), ('line', 'euclid', 1, 0), ('octile', 'octile', 1, 0), ('manhattan', 'manhattan', 1, 0), ('x1.5', 'octile', 1.5, 0), ('x2', 'octile', 2, 0), ('x5', 'octile', 5, 0), ('greedy', 'octile', 1, 1)):
            q, oo, _ = astar(f, s, g, h, w, greedy=bool(gr))
            R.setdefault(n, []).append((100 * len(oo) / len(o), 100 * (plen(q) / L - 1)))
        t = best_any_angle(f, s, g)[0]
        q = [p[0]]  # string pulling with exact lines of sight
        i = 0
        p = astar(f, s, g)[0]
        while i < len(p) - 1:
            j = len(p) - 1
            while j > i + 1 and not sight(f, *p[i], *p[j]):
                j -= 1
            q.append(p[j])
            i = j
        th, n = theta_star(f, s, g)
        for n, l in (('grid', L), ('string', plen(q)), ('theta', plen(th))):
            AA.setdefault(n, []).append(100 * (l / t - 1))
        AA.setdefault('corners_grid', []).append(sum((b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1]) for a, b, c in zip(p, p[1:], p[2:])))
        AA.setdefault('corners_string', []).append(len(q) - 2)
        AA.setdefault('corners_theta', []).append(len(th) - 2)
    put('bench', {k: dict(work=round(np.mean([a for a, _ in v]), 1), work_10_90=rng_pct([a for a, _ in v]), extra=round(np.mean([b for _, b in v]), 2), worst=round(max(b for _, b in v), 1), longer=round(100 * np.mean([b > 1e-7 for _, b in v]), 1)) for k, v in R.items()})
    put('any_angle', {k: dict(mean=round(np.mean(v), 2), median=round(np.median(v), 2), worst=round(max(v), 2), smallest=round(min(v), 4), exact=round(100 * np.mean(np.array(v) < 1e-6), 1)) for k, v in AA.items()})

if do('time'):  # one core: a compiled and a plain Python Dijkstra over a floor of 60 x 40 m with cells of 5 cm

    @njit
    def wave(f, sx, sy):
        H, W = f.shape
        G = np.full((H, W), 1e18)
        G[sy, sx] = 0
        Q = [(0.0, sy * W + sx)]
        done = np.zeros((H, W), np.bool_)
        n = 0
        while Q:
            g, c = heapq.heappop(Q)
            y, x = c // W, c % W
            if done[y, x]:
                continue
            done[y, x] = True
            n += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx or dy:
                        X, Y = x + dx, y + dy
                        if 0 <= X < W and 0 <= Y < H and f[Y, X]:
                            v = g + math.sqrt(dx * dx + dy * dy)
                            if v < G[Y, X]:
                                G[Y, X] = v
                                heapq.heappush(Q, (v, Y * W + X))
        return n

    f = np.ones((800, 1200), bool)
    wave(f[:20, :20], 1, 1)
    t = [0] * 5
    for i in range(5):
        a = time.perf_counter()
        n = wave(f, 5, 5)
        t[i] = time.perf_counter() - a
    a = time.perf_counter()
    _, o, _ = astar(f, (5, 5), (1199, 799), 'none')
    put('time', dict(cells=n, compiled_s=round(sorted(t)[2], 3), python_s=round(time.perf_counter() - a, 1), python_cells=len(o)))

if do('repair'):  # D* Lite against a new A*. Random maps; the robot has driven a part of its way, then something changes
    from C5_shared_planning_library import DLite

    R = {}
    r = np.random.default_rng(5)
    for f, bx, s, g in maps(200, 7):
        d0 = DLite(f, s, g)
        d0.compute()
        p = d0.path()
        k = len(p) // 3
        for n, ahead in (('trolley', 3), ('near_goal', None)):
            d = DLite(f, s, g)
            d.compute()
            q = p[k + ahead] if ahead else p[-6]
            ch = [(q[0] + a, q[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if f[q[1] + b, q[0] + a] and (q[0] + a, q[1] + b) not in (p[k], g)]
            d.move(p[k])
            d.change(ch, False)
            d.compute()
            f2 = f.copy()
            for x, y in ch:
                f2[y, x] = False
            pa, oa, _ = astar(f2, p[k], g)
            if pa is None:
                continue
            assert abs(plen(d.path()) - plen(pa)) < 1e-6
            R.setdefault(n, []).append((len(d.order), len(oa)))
    out = {}
    for n, v in R.items():
        v = np.array(v)
        out[n] = dict(cases=len(v), repair=rng_pct(v[:, 0]), new=rng_pct(v[:, 1]), repair_is_less=round(100 * np.mean(v[:, 0] < v[:, 1])))
    # the library
    for n in ('trolley', 'door'):
        d = DLite(F, A, B)
        d.compute()
        first = len(d.order)
        p = d.path()
        door_ = [(x, 14) for x in (32, 33, 34)]
        k = next(i for i, v in enumerate(p) if v[0] >= 26)
        if n == 'door':
            ch = door_
        else:
            q = p[k + 3]
            ch = [(q[0], q[1] + b) for b in (-1, 0, 1) if F[q[1] + b, q[0]]]
        d.move(p[k])
        d.change(ch, False)
        d.compute()
        f2 = F.copy()
        for x, y in ch:
            f2[y, x] = False
        pa, oa, _ = astar(f2, p[k], B)
        out['library_' + n] = dict(first=first, at=p[k], repair=len(d.order), new=len(oa), old=round(plen(p[k:]) / 2, 2), length=round(plen(d.path()) / 2, 2), same=abs(plen(d.path()) - plen(pa)) < 1e-6)
    put('repair', out)

if do('sofa'):
    R = {}
    for margin in (0.0001, 0.03):
        M = sofa_maps(margin)
        p, n = sofa_plan(M)
        # the way between two states, tested in steps of 1/20
        low = 9
        for a, b in zip(p, p[1:]):
            d = (b[2] - a[2] + 18) % 36 - 18
            for i in range(21):
                t = i / 20
                low = min(low, sofa_gap((a[0] + 0.5 + (b[0] - a[0]) * t) * 0.05, (a[1] + 0.5 + (b[1] - a[1]) * t) * 0.05, (a[2] + d * t) * math.pi / 36))
        # the door (wall from x = 3.30 to 3.45): for which angles is there a free channel from left to right?
        import cv2

        open_ = []
        for k in range(36):
            free = (~M[k][:, 40:92]).astype(np.uint8)
            nlab, lab = cv2.connectedComponents(free, connectivity=8)
            if set(lab[:, 0][lab[:, 0] > 0]) & set(lab[:, -1][lab[:, -1] > 0]):
                open_.append(k * 5)
        R[f'margin {margin}'] = dict(looked=n, states=M.size, share=round(100 * n / M.size, 1), free=int((~M).sum()), steps=len(p), smallest_gap_cm=round(100 * low, 1), door_open_at=open_, angle_in_the_door=sorted({q[2] * 5 for q in p if 62 <= q[0] <= 72}))
    put('sofa', R)

# ───────── random planners: always many runs
if do('rrt'):
    N = 1000
    at, ln, pts, li, c100, c300, gap, tm = [], [], [], [], [], [], [], [0, 0, 0]
    for s in range(1, N + 1):
        a = time.perf_counter()
        V, P, C, T, _, _, first, gi, te = tree(WLD, DIM, S0, G0, 20000, STEP, 0.05, s, RAD)
        b = time.perf_counter()
        w = V[back(P, gi)]
        q1, _ = cut(WLD, DIM, w, 100, s, RAD)
        c_ = time.perf_counter()
        q3, _ = cut(WLD, DIM, w, 300, s, RAD)
        if s > 1:
            tm[0] += b - a
            tm[1] += c_ - b
        at.append(first); ln.append(C[gi]); pts.append(len(V)); li.append(te)
        c100.append(length(q1)); c300.append(length(q3))
        gap.append(min(path_clear(WLD, DIM, w), path_clear(WLD, DIM, q3)))
    at = np.array(at)
    bestd = shortest(WLD, DIM, tuple(S0), tuple(G0), RAD)[1]
    r = np.random.default_rng(0)

    def restart(limit, n=20000):  # total number of attempts if a tree is thrown away after limit attempts
        out = np.zeros(n)
        for i in range(n):
            while True:
                q = at[r.integers(N)]
                if q <= limit:
                    out[i] += q
                    break
                out[i] += limit
        return out

    put('rrt', dict(runs=N, attempts=rng_pct(at, (0, 5, 10, 50, 90, 95, 100)), points_in_tree=rng_pct(pts), lines=rng_pct(li), length=rng_pct(ln, (0, 10, 50, 90, 100)), share_over_20_percent=round(100 * np.mean(np.array(ln) > 1.2 * bestd)), after_100_cuts=rng_pct(c100, (0, 10, 50, 90, 100)), after_300_cuts=rng_pct(c300, (0, 10, 50, 90, 100)), smallest_gap_cm=round(100 * min(gap), 3), shortest=round(bestd, 3), ms_tree=round(1000 * tm[0] / (N - 1), 3), ms_100_cuts=round(1000 * tm[1] / (N - 1), 3),
                    histogram=[int(((at > a) & (at <= a + 100)).sum()) for a in range(0, 1100, 100)], restart_300=rng_pct(restart(300), (50, 95, 100)), restart_400=rng_pct(restart(400), (50, 95, 100)), best_of_4=rng_pct(at[r.integers(N, size=(20000, 4))].min(1), (50, 95, 100)),
                    seed_example=int(next(s for s in range(1, 200) if 210 < at[s - 1] < 290))))
    R = {}
    for bias in (0.0, 0.05, 0.2, 0.5, 0.8, 0.95):
        q = np.array([tree(WLD, DIM, S0, G0, 5000, STEP, bias, s, RAD)[6] for s in range(1, 301)])
        R[str(bias)] = dict(median=float(np.median(np.where(q < 0, 99999, q))), found=round(100 * np.mean(q > 0), 1))
    put('goal_bias', R)

if do('star'):
    gs = gamma_star(WLD, DIM, RAD)
    N, M = 4000, 200
    X, te, first = [], [], []
    tree(WLD, DIM, S0, G0, 100, STEP, 0.05, 1, RAD, gs, 0.5, False, 50)
    a = time.perf_counter()
    for s in range(1, M + 1):
        q = tree(WLD, DIM, S0, G0, N, STEP, 0.05, s, RAD, gs, 0.5, False, 50)
        X.append(q[5]); te.append(q[8]); first.append(q[6])
    ms = 1000 * (time.perf_counter() - a) / M
    X = np.array(X)
    q0 = [tree(WLD, DIM, S0, G0, N, STEP, 0.05, s, RAD, 0, 0.5, False, 50)[8] for s in range(1, 51)]
    ok = [i for i in range(X.shape[1]) if np.isfinite(X[:, i]).mean() > 0.95]
    f = lambda i, p: round(float(np.percentile(np.where(np.isfinite(X[:, i]), X[:, i], 99), p)), 2)
    put('star', dict(runs=M, x=[50 * (i + 1) for i in ok], low=[f(i, 10) for i in ok], mid=[f(i, 50) for i in ok], high=[f(i, 90) for i in ok], lines=rng_pct(te), lines_plain_tree=rng_pct(q0), ms=round(ms, 1), within_1_percent=round(100 * np.mean(X[:, -1] < 1.01 * shortest(WLD, DIM, tuple(S0), tuple(G0), RAD)[1])), worst=round(float(X[:, -1].max()), 2)))

if do('radius'):  # how large must the neighbourhood be? factor of the constant in the theorem, up to 20,000 attempts
    gs = gamma_star(WLD, DIM, RAD)
    best = shortest(WLD, DIM, tuple(S0), tuple(G0), RAD)[1]
    N, M = 20000, 60
    R = dict(gamma=round(gs, 2), gamma_rrt_star=round(gs / 2 * math.sqrt(2), 2), area=round(free_area(WLD, DIM, RAD), 1), shortest=round(best, 3), step=STEP)
    for name, fac, power in (('0.1', 0.1, 0.5), ('0.2', 0.2, 0.5), ('0.4', 0.4, 0.5), ('0.71', 1 / math.sqrt(2), 0.5), ('1', 1, 0.5), ('fixed step', 1, 0.0)):
        a = time.perf_counter()
        X = np.array([(lambda q: np.r_[q[5], q[8]])(tree(WLD, DIM, S0, G0, N, STEP, 0.05, s, RAD, fac * gs, power, False, 1000)) for s in range(1, M + 1)])
        ms = 1000 * (time.perf_counter() - a) / M
        E = 100 * (X[:, :-1] / best - 1)
        R[name] = dict(mid=[round(float(np.median(E[:, i])), 2) for i in range(E.shape[1])], p10=[round(float(np.percentile(E[:, i], 10)), 2) for i in (3, 9, 19)], p90=[round(float(np.percentile(E[:, i], 90)), 2) for i in (3, 9, 19)], lines=int(np.median(X[:, -1])), ms=round(ms))
        print(name, R[name], flush=True)
    R['radius_at'] = {str(n): round(gs * math.sqrt(math.log(n) / n), 3) for n in (100, 1000, 4000, 10000, 20000)}
    put('radius', R)

if do('narrow'):
    R = {}
    for w in (1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.25, 0.2):
        W, dim, s0, g0 = door(w)
        q = np.array([tree(W, dim, s0, g0, 1000, STEP, 0.05, s, RAD)[6] for s in range(1, 1001)])
        q2 = np.array([two_trees(W, dim, s0, g0, 1000, STEP, s, RAD)[0] for s in range(1, 1001)])
        R[str(w)] = dict(one_tree=round(100 * np.mean(q > 0), 1), two_trees=round(100 * np.mean(q2 > 0), 1))
    put('narrow', R)
    W, dim, s0, g0 = door(0.2)
    R = {}
    for name, kind in (('uniform', 0), ('gaussian', 1), ('bridge', 2)):
        q = np.array([road_map(W, dim, s0, g0, 60000, s, RAD, kind) for s in range(1, 501)], float)
        assert (q[:, 0] > 0).all()
        R[name] = dict(attempts=rng_pct(q[:, 0]), points_tested=rng_pct(q[:, 1]), lines=rng_pct(q[:, 2]), kept=rng_pct(q[:, 3]))
    # the trees return -1 when the limit is reached. The limit must be so high that every run finds a way, or the percentiles are wrong
    q = np.array([(lambda t: (t[6], t[8]))(tree(W, dim, s0, g0, 60000, STEP, 0.05, s, RAD)) for s in range(1, 501)], float)
    assert (q[:, 0] > 0).all()
    R['one tree'] = dict(attempts=rng_pct(q[:, 0], (10, 50, 90, 100)), lines=rng_pct(q[:, 1]))
    q = np.array([two_trees(W, dim, s0, g0, 60000, STEP, s, RAD) for s in range(1, 501)], float)
    assert (q[:, 0] > 0).all()
    R['two trees'] = dict(attempts=rng_pct(q[:, 0], (10, 50, 90, 100)), lines=rng_pct(q[:, 1]))
    put('samplers_20cm', R)

if do('steps'):  # tests at points: how many collisions are missed? Random lines of 2.6 m in the room of the trees (walls 35 cm thick, round columns), both ends free
    r = np.random.default_rng(3)
    L = []
    while len(L) < 20000:
        a = r.random(2) * DIM
        t = r.random() * 2 * math.pi
        b = a + 2.6 * np.array([math.cos(t), math.sin(t)])
        if 0 < b[0] < DIM[0] and 0 < b[1] < DIM[1] and seg_clear(WLD, DIM, *a, *a) > 0 and seg_clear(WLD, DIM, *b, *b) > 0:
            L.append((*a, *b, seg_clear(WLD, DIM, *a, *b)))
    R = {}
    hits = [l for l in L if l[4] <= 0]
    R['lines'], R['hits'] = len(L), len(hits)
    for st in (0.8, 0.4, 0.2, 0.1, 0.05):
        n = math.ceil(2.6 / st)
        missed = missed2 = 0
        for ax, ay, bx, by, _ in hits:
            c = min(seg_clear(WLD, DIM, *(p := (ax + (bx - ax) * i / n, ay + (by - ay) * i / n)), *p) for i in range(n + 1))
            missed += c > 0
            missed2 += c > st / 2
        R[str(st)] = dict(missed=missed, percent=round(100 * missed / len(hits), 2), missed_with_half_step_margin=missed2)
    put('steps', R)

if do('pull'):  # tree that runs into empty space: 900 attempts with steps of at most 10 cm, 30 seeds. Share of 15 x 15 boxes with a point in them; smallest, median, largest
    R = {'first a point of the tree': [], 'first a point in the room': []}
    for s in range(30):
        r = np.random.default_rng(s)
        for name, V in ((k, [(3.0, 3.0)]) for k in R):
            for t in range(900):
                if name.endswith('tree'):
                    i, a = r.integers(len(V)), r.uniform(0, 2 * math.pi)
                    V.append((V[i][0] + 0.1 * math.cos(a), V[i][1] + 0.1 * math.sin(a)))
                else:
                    x = r.random(2) * 6
                    b = np.array(V)
                    d = np.hypot(*(b - x).T)
                    i = int(d.argmin())
                    V.append(tuple(b[i] + (x - b[i]) * min(1, 0.1 / max(d[i], 1e-9))))
            R[name].append(100 * len({(int(x / 0.4), int(y / 0.4)) for x, y in V if 0 <= x < 6 and 0 <= y < 6}) / 225)
    put('pull', {k: rng_pct(v, (0, 50, 100)) for k, v in R.items()})

if do('dims'):  # the same wall in 2 ... 10 dimensions: a wide opening (half of the wall) and a small one (0.4 of the width in every other direction)

    @njit
    def connect_d(d, half, N, seed, step=0.2):
        np.random.seed(seed)
        V = np.zeros((2, 20 * N, d))
        V[0, 0, :] = 0.5
        V[1, 0, :] = 0.5
        V[0, 0, 0], V[1, 0, 0] = 0.1, 0.9
        if half:
            V[0, 0, 1], V[1, 0, 1] = 0.25, 0.25
        else:
            V[0, 0, 1], V[1, 0, 1] = 0.1, 0.1
        n = np.array([1, 1])

        def free(p, q):  # wall 0.45 < x0 < 0.55. Convex opening, so entry and exit points of the wall decide
            lo, hi = 0.45, 0.55
            a, b = p[0], q[0]
            if max(a, b) <= lo or min(a, b) >= hi:
                return True
            dx = b - a
            t0, t1 = 0.0, 1.0
            if dx != 0:
                u, v = (lo - a) / dx, (hi - a) / dx
                t0, t1 = max(0.0, min(u, v)), min(1.0, max(u, v))
            for t in (t0, t1):
                for k in range(1, d):
                    x = p[k] + (q[k] - p[k]) * t
                    if half:
                        if k == 1 and x < 0.5:
                            return False
                    elif abs(x - 0.5) > 0.2:
                        return False
            return True

        a = 0
        for t in range(N):
            z = np.random.random(d)
            i = np.argmin(np.array([np.sum((V[a, k] - z) ** 2) for k in range(n[a])]))
            L = np.sqrt(np.sum((V[a, i] - z) ** 2))
            new = V[a, i] + (z - V[a, i]) * min(1.0, step / L)
            if free(V[a, i], new):
                V[a, n[a]] = new
                n[a] += 1
                b = 1 - a
                j = np.argmin(np.array([np.sum((V[b, k] - new) ** 2) for k in range(n[b])]))
                u = V[b, j].copy()
                while True:
                    L = np.sqrt(np.sum((u - new) ** 2))
                    w = u + (new - u) * min(1.0, step / max(L, 1e-12))
                    if not free(u, w):
                        break
                    if L <= step:
                        return t + 1
                    V[b, n[b]] = w
                    n[b] += 1
                    u = w
            a = 1 - a
        return N

    R = {}
    for d in (2, 3, 4, 5, 6, 7, 8, 10):
        q = [connect_d(d, True, 3000, s) for s in range(1, 201)]
        q2 = [connect_d(d, False, 3000, s) for s in range(1, 201)]
        R[d] = dict(half_open=rng_pct(q), window=rng_pct(q2), window_share=0.4 ** (d - 1))
        print(d, R[d], flush=True)
    put('dims', R)

if do('two_ways'):
    gs = gamma_star(TWO, DIM, RAD)
    best = shortest(TWO, DIM, tuple(TWO_S), tuple(TWO_G), RAD)[1]
    other = shortest(np.vstack([TWO, [0, 5, 0, 1, 1.3]]), DIM, tuple(TWO_S), tuple(TWO_G), RAD)[1]
    a, b, c, side = [], [], [], []
    low = lambda p: max(v[1] for v in p) > 5  # the way passes below the block
    for s in range(1, 501):
        V, P, C, T, _, _, first, gi, _ = tree(TWO, DIM, TWO_S, TWO_G, 20000, STEP, 0.05, s, RAD)
        a.append(C[gi])
        q = cut(TWO, DIM, V[back(P, gi)], 300, s, RAD)[0]
        side.append((low(V[back(P, gi)]), low(q)))
        b.append(length(q))
        c.append(tree(TWO, DIM, TWO_S, TWO_G, 4000, STEP, 0.05, s, RAD, gs, 0.5, False, 4000)[5][-1])
    lim = (best + other) / 2
    put('two_ways', dict(runs=500, short_way=round(best, 2), long_way=round(other, 2), tree=rng_pct(a), cut_300=rng_pct(b), long_after_cut=round(100 * np.mean(np.array(b) > lim), 1), long_before_cut=round(100 * np.mean([x for x, _ in side]), 1), changed_side=sum(x != y for x, y in side), star_4000=rng_pct(c), long_star=round(100 * np.mean(np.array(c) > lim), 1)))

if do('cdf'):
    at = np.array([tree(WLD, DIM, S0, G0, 20000, STEP, 0.05, s, RAD)[6] for s in range(1, 1001)])
    put('cdf', dict(attempts=[0] + list(range(100, 1101, 100)), without_way=[100.0] + [round(100 * float(np.mean(at > n)), 1) for n in range(100, 1101, 100)]))
