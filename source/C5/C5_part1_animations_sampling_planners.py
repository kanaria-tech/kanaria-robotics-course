import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/C5')]
from canvas2d import *
import json, cv2, heapq
from numba import njit

do = do_(sys.argv[1:])
JF = ROOT + '/C5/C5_part1_numbers.json'


def jput(**k):
    j = json.load(open(JF)) if os.path.exists(JF) else {}
    j.update(k)
    open(JF, 'w').write(json.dumps(j, indent=0, default=float))


# world: 12.4 x 6 m; row = (kind, x, y, a, b): 0 box, 1 disc
WLD = np.array(
    [
        (0, 3.0, 0, 0.35, 3.5),
        (0, 3.0, 4.5, 0.35, 1.5),
        (0, 6.3, 1.7, 0.35, 4.3),
        (1, 1.6, 1.5, 0.55, 0),
        (1, 4.75, 2.2, 0.6, 0),
        (1, 4.95, 4.8, 0.5, 0),
        (1, 8.3, 2.9, 0.75, 0),
        (1, 10.5, 2.0, 0.5, 0),
        (1, 10.2, 4.6, 0.6, 0),
        (1, 7.7, 5.2, 0.32, 0),
        (1, 8.6, 0.7, 0.3, 0),
    ],
    float,
)
DIM = np.array([12.4, 6.0])
S0 = np.array([0.7, 5.2])
G0 = np.array([11.6, 0.8])


@njit(cache=True)
def sd(W, dim, x, y):
    d = min(x, y, dim[0] - x, dim[1] - y)
    for k in range(W.shape[0]):
        if W[k, 0] == 0:
            q = math.hypot(max(W[k, 1] - x, 0, x - W[k, 1] - W[k, 3]), max(W[k, 2] - y, 0, y - W[k, 2] - W[k, 4]))
        else:
            q = math.hypot(x - W[k, 1], y - W[k, 2]) - W[k, 3]
        d = min(d, q)
    return d


@njit(cache=True)
def seg(W, dim, ax, ay, bx, by, m=0.06):
    n = int(math.hypot(bx - ax, by - ay) / 0.04) + 1
    for i in range(n + 1):
        if sd(W, dim, ax + (bx - ax) * i / n, ay + (by - ay) * i / n) < m:
            return False
    return True


@njit(cache=True)
def rrt(W, dim, s, g, N, step, bias, seed, rad, snap, stop):
    """rad=0: RRT, rad>0: RRT*.  returns nodes, parents, costs, history of tries, snapshots"""
    np.random.seed(seed)
    V = np.zeros((N + 2, 2))
    P = np.full(N + 2, -1)
    C = np.zeros(N + 2)
    V[0] = s
    n = 1
    T = np.zeros((N, 5))
    SP = np.full((N // snap + 1, N + 2), -2)
    best = np.full(N // snap + 1, 1e9)
    gi = -1
    first = -1
    for t in range(N):
        if np.random.random() < bias:
            x, y = g
        else:
            x, y = np.random.random() * dim[0], np.random.random() * dim[1]
        i = 0
        bd = 1e18
        for k in range(n):
            q = (V[k, 0] - x) ** 2 + (V[k, 1] - y) ** 2
            if q < bd:
                bd = q
                i = k
        d = math.sqrt(bd)
        f = min(1.0, step / max(d, 1e-9))
        nx, ny = V[i, 0] + (x - V[i, 0]) * f, V[i, 1] + (y - V[i, 1]) * f
        ok = d > 1e-6 and seg(W, dim, V[i, 0], V[i, 1], nx, ny)
        T[t, 0] = x
        T[t, 1] = y
        T[t, 2] = nx
        T[t, 3] = ny
        T[t, 4] = float(n if ok else -1 - i)
        if ok:
            b = i
            bc = C[i] + math.hypot(nx - V[i, 0], ny - V[i, 1])
            nb = [-1]
            if rad > 0:
                r = min(rad, 2.9 * math.sqrt(math.log(n + 1) / (n + 1)) * 3.2)
                for k in range(n):
                    if (V[k, 0] - nx) ** 2 + (V[k, 1] - ny) ** 2 < r * r and k != gi:
                        nb.append(k)
                for k in nb[1:]:
                    c = C[k] + math.hypot(V[k, 0] - nx, V[k, 1] - ny)
                    if c < bc - 1e-9 and seg(W, dim, V[k, 0], V[k, 1], nx, ny):
                        b = k
                        bc = c
            V[n] = (nx, ny)
            P[n] = b
            C[n] = bc
            m = n
            n += 1
            for k in nb[1:]:
                c = bc + math.hypot(V[k, 0] - nx, V[k, 1] - ny)
                if c < C[k] - 1e-9 and k != b and seg(W, dim, V[k, 0], V[k, 1], nx, ny):
                    dl = C[k] - c
                    P[k] = m
                    st = [k]
                    while len(st):
                        u = st.pop()
                        C[u] -= dl
                        for z in range(n):
                            if P[z] == u:
                                st.append(z)
            e = math.hypot(nx - g[0], ny - g[1])
            if e < step and seg(W, dim, nx, ny, g[0], g[1]):
                if gi < 0:
                    gi = n
                    V[n] = g
                    P[n] = m
                    C[n] = bc + e
                    n += 1
                    first = t + 1
                elif bc + e < C[gi]:
                    P[gi] = m
                    C[gi] = bc + e
        if t % snap == 0:
            SP[t // snap, :n] = P[:n]
            best[t // snap] = C[gi] if gi >= 0 else 1e9
        if gi >= 0 and stop:
            return V[:n], P[:n], C[:n], T[: t + 1], SP, best, first, gi
    return V[:n], P[:n], C[:n], T, SP, best, first, gi


def back(P, g):
    r = []
    while g >= 0:
        r.append(g)
        g = P[g]
    return r[::-1]


K = 100


def ground(H=600, dark=False, top=96):
    c = Cv(1240, H + top, DK if dark else WHITE)
    if not dark:
        c.c.rectangle(0, top, 1240, H)
        c.col((0.988, 0.992, 0.996))
        c.c.fill()
    for k, x, y, a, b in WLD:
        if k == 0:
            c.c.rectangle(x * K, top + y * K, a * K, b * K)
            c.col((0.20, 0.26, 0.31))
            c.c.fill()
        else:
            c.circ(x * K, top + y * K, a * K, fill=(0.20, 0.26, 0.31))
    c.c.rectangle(2, top + 2, 1236, H - 4)
    c.col((0.20, 0.26, 0.31))
    c.c.set_line_width(5)
    c.c.stroke()
    return c.arr()


X = lambda p, top=96: (p[0] * K, top + p[1] * K)


def ends(c, s=S0, g=G0):
    c.circ(*X(s), 15, fill=SENSE, stroke=WHITE, w=3)
    c.circ(*X(g), 15, fill=GRN, stroke=WHITE, w=3)


# FIGURE C5_part1_slide24_topic2_rrt.gif
#        C5, part 1, slide 24 "A tree for one question" | topic C5.2 Random trees | book: Figure 22.9 (page 339)
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py rrt
if do('rrt'):
    for sd_ in range(1, 30):
        V, P, C_, T, _, _, first, gi = rrt(WLD, DIM, S0, G0, 3000, 0.45, 0.05, sd_, 0.0, 50, True)
        if 210 < first < 290:
            break
    print('seed', sd_, 'tries', first, 'nodes', len(V), 'length', round(C_[gi], 2))
    pt = back(P, gi)
    BG = ground()
    fr = []
    n = len(T)
    for k in list(range(0, 14)) + list(range(14, n + 1, 5)) + [n] * 12:
        c = from_arr(BG)
        m = 0
        for q in range(k):
            x, y, nx, ny, i = T[q]
            if i >= 0:
                i = int(i)
                c.line([X(V[P[i]]), X(V[i])], THINK, 4, 0.85)
                m = i
        if k and k <= n and fr is not None and k < 14:
            x, y, nx, ny, i = T[k - 1]
            b = V[P[int(i)]] if i >= 0 else V[int(-1 - i)]
            c.line([X(b), X((x, y))], GRY, 2, 0.8, [4, 8])
            c.circ(*X((x, y)), 9, fill=ACT if i < 0 else AMB)
        elif k < n:
            x, y = T[k - 1][:2]
            c.circ(*X((x, y)), 8, fill=AMB)
        if k == n:
            c.line([X(V[i]) for i in pt], AMB, 11)
        ends(c)
        c.text(4, 40, f'{k} attempts, {m+1} points in the tree' if k < n else f'After {n} attempts: a way of {C_[gi]:.1f} m', 38, INK if k < n else GRN, True)
        c.text(4, 82, 'amber dot: the random target of this attempt' if k < n else 'not a beautiful way, but a way', 30, GRY)
        fr.append(c.arr())
    fr = [f for f in fr[:14] for _ in range(4)] + fr[14:]
    write_gif(fr, GIF + 'C5_part1_slide24_topic2_rrt.gif', 12, 48, dither='none', hold_last=16)
    jput(rrt=[n, len(V), C_[gi]])

# FIGURE C5_part1_slide26_topic2_star.gif
#        C5, part 1, slide 26 "RRT*: ask the neighbours" | topic C5.2 Random trees | book: Figure 22.11 (page 340)
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py star
if do('star'):
    N = 4000
    V, P, C_, T, SP, best, first, gi = rrt(WLD, DIM, S0, G0, N, 0.45, 0.05, 7, 0.62, 20, False)
    print('first', first, 'best', [round(b, 2) for b in best[17:60:3]], len(V))
    BG = ground()
    fr = []
    from scipy.optimize import minimize

    ks = list(range(1, 17, 2)) + list(range(17, 40)) + list(range(40, 200, 8)) + [199]
    for k in ks:
        c = from_arr(BG)
        pr = SP[k]
        nn = int((pr > -2).sum())
        [c.line([X(V[pr[i]]), X(V[i])], (0.55, 0.50, 0.82), 2, 0.75) for i in range(1, nn)]
        ok = best[k] < 1e8 and pr[gi] > -2
        if ok:
            c.line([X(V[i]) for i in back(pr, gi)], AMB, 11)
        ends(c)
        c.text(4, 40, f'{k*20+1:,} attempts', 38, INK, True)
        c.text(1236, 40, f'way: {best[k]:.2f} m' if ok else 'no way yet', 38, GRN if ok else GRY, True, 'r')
        c.text(4, 82, 'every new point also asks its neighbours: would you be cheaper through me?', 30, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide26_topic2_star.gif', 9, 48, dither='none', hold_last=16)
    r1 = [rrt(WLD, DIM, S0, G0, N, 0.45, 0.05, s, 0.0, 20, True)[2][-1] for s in range(1, 101)]
    allb = np.array([rrt(WLD, DIM, S0, G0, N, 0.45, 0.05, s, 0.62, 20, False)[5] for s in range(1, 21)])
    allb[allb > 1e8] = np.nan
    md = np.nanmedian(allb, 0)
    jput(
        star=dict(
            x=[i * 20 for i in range(0, len(md), 5)],
            med=[None if np.isnan(v) or np.isnan(allb[:, i * 5]).sum() > 10 else round(float(v), 2) for i, v in enumerate(md[::5])],
            rrt=float(np.median(r1)),
        )
    )
    print('RRT median length', np.median(r1), 'star', md[[25, 50, 100, 199]], np.nanmin(allb))
if do('wait'):
    r = np.array([rrt(WLD, DIM, S0, G0, 20000, 0.45, 0.05, s, 0.0, 50, True)[6] for s in range(1, 1001)])
    h = [int(((r > a) & (r <= a + 100)).sum()) for a in range(0, 1500, 100)] + [int((r > 1500).sum())]
    print('median', np.median(r), '95%', np.percentile(r, 95), 'max', r.max(), 'min', r.min(), h)
    jput(wait=dict(h=h, med=np.median(r), p95=np.percentile(r, 95), mx=int(r.max()), mn=int(r.min())))
if do('narrow'):
    out = {}
    for w in (1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.25, 0.2):
        W = np.array([(0, 5.0, 0, 0.4, 3 - w / 2), (0, 5.0, 3 + w / 2, 0.4, 3 - w / 2)])
        ok = [rrt(W, np.array([10.0, 6.0]), np.array([1.0, 1.0]), np.array([9.0, 5.0]), 1000, 0.45, 0.05, s, 0.0, 50, True)[6] > 0 for s in range(1, 401)]
        out[w] = 100 * np.mean(ok)
    print(out)
    jput(narrow={str(k): v for k, v in out.items()})

# FIGURE C5_part1_slide23_topic2_prm.gif
#        C5, part 1, slide 23 "Road map: think first, answer many questions" | topic C5.2 Random trees | book: Figure 22.9 (page 339)
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py prm
if do('prm'):
    r = np.random.default_rng(11)
    pts = []
    allp = []
    while len(pts) < 150:
        p = r.random(2) * DIM
        ok = sd(WLD, DIM, *p) > 0.08
        allp.append((p, ok))
        pts.append(p) if ok else 0
    V = np.array(pts + [S0, G0])
    ED = []
    for i in range(150):
        d = np.hypot(*(V[:150] - V[i]).T)
        for j in np.argsort(d)[1:8]:
            if d[j] < 2.0 and (min(i, j), max(i, j)) not in ED and seg(WLD, DIM, *V[i], *V[j]):
                ED.append((min(i, int(j)), max(i, int(j))))

    def query(a, b):
        Vv = np.vstack([V[:150], a, b])
        E2 = list(ED)
        for q in (150, 151):
            d = np.hypot(*(Vv[:150] - Vv[q]).T)
            E2 += [(int(j), q) for j in np.argsort(d)[:8] if seg(WLD, DIM, *Vv[q], *Vv[j])]
        ad = {}
        [ad.setdefault(i, []).append(j) or ad.setdefault(j, []).append(i) for i, j in E2]
        Q = [(0, 150)]
        D = {150: 0}
        P = {}
        dn = set()
        while Q:
            _, u = heapq.heappop(Q)
            if u in dn:
                continue
            dn.add(u)
            for v in ad.get(u, []):
                c = D[u] + math.dist(Vv[u], Vv[v])
                if c < D.get(v, 1e9):
                    D[v] = c
                    P[v] = u
                    heapq.heappush(Q, (c, v))
        p = [151]
        while p[-1] != 150:
            p.append(P[p[-1]])
        return [Vv[i] for i in p[::-1]], D[151], len(dn)

    qs = [(S0, G0), (np.array([5.6, 5.6]), np.array([11.8, 5.4])), (np.array([2.3, 0.6]), np.array([9.3, 5.5]))]
    res = [query(*q) for q in qs]
    print('edges', len(ED), 'thrown away', sum(1 for _, o in allp if not o), [round(r_[1], 2) for r_ in res], [r_[2] for r_ in res])
    jput(prm=[len(allp), len(ED), [r_[1] for r_ in res]])
    BG = ground()
    fr = []

    def dr(np_, ne, t1, t2, q=None, u=1):
        c = from_arr(BG)
        [c.line([X(V[i]), X(V[j])], (0.66, 0.62, 0.88), 3) for i, j in ED[:ne]]
        [c.circ(*X(p), 7, fill=THINK if o else ACT, a=1 if o else 0.55) for p, o in allp[:np_] if o or ne == 0]
        if q is not None:
            p = res[q][0]
            c.line([X(v) for v in p[: max(2, int(len(p) * u + 0.5))]], AMB, 11)
            ends(c, *qs[q])
        c.text(4, 40, t1, 38, INK, True)
        c.text(4, 82, t2, 30, GRY)
        return c.arr()

    na = len(allp)
    fr += [dr(int(na * (i + 1) / 18), 0, f'{int(na*(i+1)/18)} random points', 'red: inside an obstacle, thrown away') for i in range(18)] + [
        dr(na, int(len(ED) * (i + 1) / 18), f'{int(len(ED)*(i+1)/18)} connections', 'each point asks its nearest neighbours: is the straight line free?')
        for i in range(18)
    ]
    for q in range(3):
        fr += [dr(na, len(ED), f'Question {q+1}: a way of {res[q][1]:.1f} m', 'the same road map, only a short search', q, (i + 1) / 6) for i in range(6)] + [
            dr(na, len(ED), f'Question {q+1}: a way of {res[q][1]:.1f} m', 'the same road map, only a short search', q)
        ] * 10
    write_gif(fr[-10:] + fr[:-10], GIF + 'C5_part1_slide23_topic2_prm.gif', 11, 48, dither='none')

# FIGURE C5_part1_slide25_topic2_bias.gif
#        C5, part 1, slide 25 "Why does the tree run into empty space?" | topic C5.2 Random trees | book: Figure 22.10 (page 340)
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py bias
if do('bias'):
    N = 900
    r = np.random.default_rng(2)
    st = 0.1
    w = 6.0
    A_ = [(3.0, 3.0)]
    PA = [-1]
    B_ = [(3.0, 3.0)]
    PB_ = [-1]
    for t in range(N):
        i = r.integers(len(A_))
        a = r.uniform(0, 2 * pi)
        q = (A_[i][0] + st * c_(a), A_[i][1] + st * s_(a))
        A_.append(q)
        PA.append(i)
        x = r.random(2) * w
        b = np.array(B_)
        d = np.hypot(*(b - x).T)
        i = int(d.argmin())
        q = tuple(b[i] + (x - b[i]) * min(1, st / max(d[i], 1e-9)))
        B_.append(q)
        PB_.append(i)
    cov = lambda V, n: 100 * len({(int(x / w * 15), int(y / w * 15)) for x, y in V[:n] if 0 <= x < w and 0 <= y < w}) / 225
    fr = []
    k_ = 560 / w
    print(cov(A_, N + 1), cov(B_, N + 1))
    jput(bias=[cov(A_, N + 1), cov(B_, N + 1), N])
    for n in list(range(20, N + 1, 20)):
        c = Cv(1240, 680)
        for z, (V, P, t, col) in enumerate(((A_, PA, 'Grow somewhere', ACT), (B_, PB_, 'Pull towards a random point', THINK))):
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
            c.text(Z, 80, f'{n} steps, {cov(V,n+1):.0f} % of the area reached', 30, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide25_topic2_bias.gif', 12, 40, dither='none', hold_last=18)

# FIGURE C5_part1_slide29_topic2_steps.png
#        C5, part 1, slide 29 "Two free points, and a wall in between" | topic C5.2 Random trees
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py steps
if do('steps'):
    c = Cv(1240, 560)
    for i, (t, st, ok) in enumerate((('A test every 40 cm', 0.40, 0), ('A test every 10 cm', 0.10, 1))):
        Z = i * 650
        c.rrect(Z, 100, 590, 360, 14, fill=(0.975, 0.98, 0.985))
        c.c.rectangle(Z + 318, 130, 26, 300)
        c.col((0.20, 0.26, 0.31))
        c.c.fill()
        a, b = (Z + 60, 390), (Z + 530, 170)
        L = math.dist(a, b) / 200
        n = int(round(L / st))
        hit = 0
        c.line([a, b], GRY, 3, 0.9)
        for k in range(n + 1):
            x, y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            h = Z + 318 - 2 <= x <= Z + 346
            hit += h
            c.circ(x, y, 13 if h else 10, fill=ACT if h else SENSE)
        c.text(Z, 38, t, 36, INK, True)
        c.text(Z, 80, f'{n+1} tests, result: ' + ('it hits the wall' if hit else '"free"'), 31, GRN if hit else ACT, True)
        print(L, n, hit)
    c.text(0, 520, 'The wall is 13 cm thick, the step is 2.6 m long. A miss is an accident.', 32, GRY)
    cv2.imwrite(AS + 'C5_part1_slide29_topic2_steps.png', c.arr()[..., ::-1])

# FIGURE C5_part1_slide21_topic2_opener.gif
#        C5, part 1, slide 21 "Throw random points" | topic C5.2 Random trees
#        only this one: python3 C5/C5_part1_animations_sampling_planners.py o2
if do('o2'):
    W = np.array(
        [
            (1, 3.1, 3.0, 0.75, 0),
            (1, 6.2, 2.2, 0.8, 0),
            (1, 4.6, 5.2, 0.7, 0),
            (1, 7.6, 5.0, 0.75, 0),
            (1, 2.2, 6.2, 0.7, 0),
            (1, 5.6, 7.6, 0.65, 0),
            (1, 8.3, 7.7, 0.5, 0),
            (1, 1.4, 8.4, 0.4, 0),
            (1, 8.6, 2.6, 0.35, 0),
            (1, 4.2, 1.1, 0.4, 0),
        ],
        float,
    )
    dim = np.array([9.0, 9.0])
    s = np.array([0.8, 0.8])
    g = np.array([8.2, 8.6 - 0.2])
    for sd_ in range(1, 200):
        V, P, C_, T, _, _, first, gi = rrt(W, dim, s, g, 6000, 0.28, 0.0, sd_, 0.0, 50, True)
        if 1000 < first < 1500:
            break
    print(first, len(V))
    pt = back(P, gi)
    dep = np.zeros(len(V))
    for i in range(1, len(V)):
        dep[i] = dep[P[i]] + 1
    c = Cv(900, 900, DK)
    [c.circ(x * 100, y * 100, a * 100 - 6, fill=(0.21, 0.29, 0.36)) for _, x, y, a, b in W]
    cur = c.arr()
    fr = []
    k = 1
    n = 64
    mx = dep.max()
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
            m = max(2, int(len(pt) * min(1, (i - n + 1) / 12)))
            c.line([tuple(V[q] * 100) for q in pt[:m]], WHITE, 9)
        c.circ(*(s * 100), 14, fill=ACT)
        c.circ(*(g * 100), 14, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide21_topic2_opener.gif', 14, 96, dither='none', hold_last=16)
