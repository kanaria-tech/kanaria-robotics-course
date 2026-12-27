import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/C5')]
from canvas2d import *
from C5_shared_planning_library import *
import json, cv2

do = do_(sys.argv[1:])
F = lib()
V0, V1 = (224, 221, 246), (104, 94, 196)
O0, O1 = (255, 224, 178), (242, 169, 59)
JF = ROOT + '/C5/C5_part1_numbers.json'


def jput(**k):
    j = json.load(open(JF)) if os.path.exists(JF) else {}
    j.update(k)
    open(JF, 'w').write(json.dumps(j, indent=0, default=float))


def way(c, p, cs, col=AMB, w=8, off=(0, 0), crop=(0, 0), a=1):
    c.line([(off[0] + (x + 0.5 - crop[0]) * cs, off[1] + (y + 0.5 - crop[1]) * cs) for x, y in p], col, w, a) if len(p) > 1 else None


def pin(c, x, y, r, col, t, sz=28):
    c.circ(x, y, r, fill=col, stroke=WHITE, w=3)
    c.text(x, y + sz * 0.33, t, sz, WHITE, True, 'c')


def maze(n, m, seed):
    r = np.random.default_rng(seed)
    f = np.zeros((2 * m + 1, 2 * n + 1), bool)
    st = [(0, 0)]
    seen = {(0, 0)}
    f[1, 1] = True
    while st:
        x, y = st[-1]
        nb = [(x + a, y + b, a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < n and 0 <= y + b < m and (x + a, y + b) not in seen]
        if not nb:
            st.pop()
            continue
        u, v, a, b = nb[r.integers(len(nb))]
        seen.add((u, v))
        f[2 * y + 1 + b, 2 * x + 1 + a] = True
        f[2 * v + 1, 2 * u + 1] = True
        st.append((u, v))
    for _ in range(n * m // 9):
        x, y = r.integers(1, 2 * n), r.integers(1, 2 * m)
        if not f[y, x] and (f[y, x - 1] & f[y, x + 1] or f[y - 1, x] & f[y + 1, x]) and (x + y) % 2:
            f[y, x] = True
    return f


# FIGURE C5_part1_slide05_topic1_opener.gif
#        C5, part 1, slide 5 "The shortest way on a map" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py o1
if do('o1'):
    f = maze(14, 14, 5)
    N = f.shape[0]
    cs = 900 / N
    s = (1, N - 2)
    g = (N - 2, 1)
    p, o, G = astar(f, s, g, 'none', nb=4)
    print(len(o), len(p))
    b = np.zeros((900, 900, 3), np.uint8)
    b[:] = DKB
    paint(b, [(x, y) for y in range(N) for x in range(N) if not f[y, x]], cs, (66, 86, 104), (0, 0, N, N), 0)
    top = max(G[c] for c in o)
    col = [lerp((242, 169, 59), (98, 86, 200), min(1, (G[c] / top) ** 0.8)) for c in o]
    fr = []
    cur = b.copy()
    k = 0
    n = 66
    E = lambda v: ((v[0] + 0.5) * cs, (v[1] + 0.5) * cs)
    for i in range(n + 34):
        j = min(len(o), int(len(o) * (i + 1) / n))
        [paint(cur, [o[q]], cs, col[q], (0, 0, N, N), 2) for q in range(k, j)]
        k = j
        c = from_arr(cur)
        if i >= n:
            c.line([E(v) for v in p[: max(2, int(len(p) * min(1, (i - n + 1) / 18)))]], WHITE, 9)
        c.circ(*E(s), 13, fill=ACT)
        c.circ(*E(g), 13, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide05_topic1_opener.gif', 15, 48, dither='none', hold_last=16)

# FIGURE C5_part1_slide06_topic1_fat.gif
#        C5, part 1, slide 6 "Make the robot small and the walls fat" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py fat
if do('fat'):
    W, H, sc = 1240, 600, 155
    m = np.zeros((H, W), np.uint8)
    for x, y, w, h in (
        (0, 0, W, 20),
        (0, H - 20, W, 20),
        (0, 0, 20, H),
        (W - 20, 0, 20, H),
        (400, 0, 24, 150),
        (400, 150 + int(0.95 * sc), 24, H),
        (800, 0, 24, 330),
        (800, 330 + int(0.52 * sc), 24, H),
    ):
        m[y : y + h, x : x + w] = 1
    cv2.rectangle(m, (560, 330), (680, 450), 1, -1)
    cv2.circle(m, (1010, 170), 46, 1, -1)
    cv2.circle(m, (180, 150), 40, 1, -1)
    d = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    R = 0.33 * sc
    fr = []
    # way of the centre on a coarse grid
    q = 10
    fc = np.array([[d[min(H - 1, y * q + 5), min(W - 1, x * q + 5)] > R + 1 for x in range(W // q)] for y in range(H // q)])
    p1, _, _ = astar(fc, (11, 48), (72, 9))
    p1 = string(fc, p1)
    for k in range(60):
        u = quintic(min(1, k / 34)) if 'quintic' in globals() else (lambda t: t * t * t * (10 - 15 * t + 6 * t * t))(min(1, k / 34))
        a = np.zeros((H, W, 3), np.uint8)
        a[:] = (252, 253, 254)
        a[d <= max(R * u, 0.01)] = (247, 205, 190)
        a[m > 0] = (52, 66, 80)
        T_ = np.full((H + 96, W, 3), 255, np.uint8)
        T_[96:] = a
        c = from_arr(T_)
        c.c.save()
        c.c.translate(0, 96)
        if k > 36:
            P = [(x * q + 5, y * q + 5) for x, y in p1]
            c.line(P, AMB, 7)
        x, y = 11 * q + 5, 48 * q + 5
        c.circ(x, y, max(9, R * (1 - u)), fill=SENSE)
        c.circ(x, y, 9, fill=INK)
        c.c.restore()
        c.text(4, 40, 'Robot: 66 cm wide' if u < 0.03 else 'Robot: a point', 36, SENSE, True)
        c.text(4, 80, 'walls as they are' if u < 0.03 else 'walls 33 cm fatter on every side' if u > 0.97 else 'the robot shrinks, the walls grow', 30, GRY)
        if u > 0.97:
            c.text(846, 96 + 330 + int(0.26 * sc) + 10, '52 cm door: closed', 32, ACT, True)
            c.text(500, 96 + 262, '95 cm door: open', 32, GRN, True)
            c.circ(725, 96 + 95, 14, fill=GRN)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide06_topic1_fat.gif', 14, 48, dither='none', hold_last=22, hold_first=10)

# FIGURE C5_part1_slide07_topic1_sofa.gif
#        C5, part 1, slide 7 "A sofa needs three numbers" | topic C5.1 Search on a map | book: Figure 22.2 (page 333)
#        only this one: python3 C5/C5_part1_animations_grid_search.py sofa
if do('sofa'):
    # room, door, corridor: 6.2 x 4.4 m, 5 cm, 5 degrees
    RS = 0.05
    GW, GH = 124, 88
    occ = np.zeros((GH, GW), np.uint8)
    L, B = 1.80, 0.80

    def wl(x, y, w, h):
        occ[int(round(y / RS)) : int(round((y + h) / RS)), int(round(x / RS)) : int(round((x + w) / RS))] = 1

    wl(0, 0, 6.2, 0.1)
    wl(0, 4.3, 6.2, 0.1)
    wl(0, 0, 0.1, 4.4)
    wl(6.1, 0, 0.1, 4.4)
    wl(3.3, 0, 0.15, 1.85)
    wl(3.3, 2.85, 0.15, 1.55)
    wl(4.9, 3.0, 1.3, 1.4)
    nA = 36
    SL = []
    for k in range(nA):
        th = k * pi / nA
        ker = np.zeros((51, 51), np.uint8)
        pts = [
            (25 + (x * c_(th) - y * s_(th)) / RS, 25 + (x * s_(th) + y * c_(th)) / RS)
            for x, y in ((L / 2, B / 2), (-L / 2, B / 2), (-L / 2, -B / 2), (L / 2, -B / 2))
        ]
        cv2.fillConvexPoly(ker, np.round(np.array(pts)).astype(np.int32), 1)
        SL.append(cv2.dilate(occ, ker) > 0)
    s = (28, 60, 18)
    g = (100, 13, 0)
    print('start free', not SL[s[2]][s[1], s[0]], 'goal', not SL[g[2]][g[1], g[0]])
    Q = [(0, s)]
    D = {s: 0}
    P = {}
    dn = set()
    while Q:
        _, c = heapq.heappop(Q)
        if c in dn:
            continue
        dn.add(c)
        if c == g:
            break
        for dx, dy, dk, l in [(a, b, 0, l) for a, b, l in D8] + [(0, 0, 1, 1.6), (0, 0, -1, 1.6)]:
            n = (c[0] + dx, c[1] + dy, (c[2] + dk) % nA)
            if SL[n[2]][n[1], n[0]]:
                continue
            v = D[c] + l
            if v < D.get(n, 1e9):
                D[n] = v
                P[n] = c
                heapq.heappush(Q, (v + math.hypot(n[0] - g[0], n[1] - g[1]), n))
    p = [g]
    while p[-1] != s:
        p.append(P[p[-1]])
    p = p[::-1]
    print('sofa path', len(p), 'looked', len(dn), 'of', GW * GH * nA)
    PW = 600
    cs = PW / GW
    H = int(GH * cs) + 110
    fr = []
    idx = [int(i) for i in np.linspace(0, len(p) - 1, 78)]
    un = [p[0][2]]
    for a, b in zip(p, p[1:]):
        d = b[2] - a[2]
        d = d - nA if d > 1 else d + nA if d < -1 else d
        un.append(un[-1] + d)
    for j, i in enumerate(idx):
        c = Cv(1240, H)
        a = c.arr()
        X = lambda v: (v[0] + 0.5) * cs
        A1 = np.zeros((GH, GW, 3), np.uint8)
        A1[:] = (252, 253, 254)
        A1[occ > 0] = (52, 66, 80)
        A2 = np.zeros((GH, GW, 3), np.uint8)
        A2[:] = (252, 253, 254)
        A2[SL[p[i][2]]] = (247, 205, 190)
        A2[occ > 0] = (52, 66, 80)
        up = lambda q: cv2.resize(q, (PW, int(GH * cs)), interpolation=cv2.INTER_NEAREST)
        a[100 : 100 + int(GH * cs), 0:PW] = up(A1)
        a[100 : 100 + int(GH * cs), 640:1240] = up(A2)
        c = from_arr(a)
        x, y = (p[i][0] + 0.5) * cs, (p[i][1] + 0.5) * cs + 100
        th = un[i] * pi / nA
        q = [
            (x + (u * c_(th) - v * s_(th)) / RS * cs, y + (u * s_(th) + v * c_(th)) / RS * cs)
            for u, v in ((L / 2, B / 2), (-L / 2, B / 2), (-L / 2, -B / 2), (L / 2, -B / 2))
        ]
        poly(c, q, SENSE, 0.9)
        q2 = [
            (x + (u * c_(th) - v * s_(th)) / RS * cs, y + (u * s_(th) + v * c_(th)) / RS * cs)
            for u, v in ((L / 2 - 0.1, -B / 2 + 0.28), (-L / 2 + 0.1, -B / 2 + 0.28), (-L / 2 + 0.1, -B / 2 + 0.06), (L / 2 - 0.1, -B / 2 + 0.06))
        ]
        poly(c, q2, (0.02, 0.40, 0.42))
        c.circ(x, y, 8, fill=WHITE)
        c.line([(640 + (v[0] + 0.5) * cs, 100 + (v[1] + 0.5) * cs) for v in p[: i + 1]], AMB, 5) if i else None
        c.circ(640 + x, y, 11, fill=AMB, stroke=INK, w=3)
        dg = round(un[i] * 5) % 180
        c.text(0, 38, 'The sofa in the flat', 36, INK, True)
        c.text(0, 78, '1.80 m x 0.80 m, the door is 1.00 m wide', 29, GRY)
        c.text(640, 38, f'The same sofa as one point, angle {dg}°', 36, INK, True)
        c.text(640, 78, 'pale red: at this angle it hits something', 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide07_topic1_sofa.gif', 12, 40, dither='none', hold_last=6, hold_first=8)
    cv2.imwrite('/tmp/robotics/C5/sofa_mid.png', fr[40][..., ::-1])
    jput(sofa=[len(dn), GW * GH * nA])


# ---------- grids
def room4(c, x, y, w, scene):
    k = w / 4.0
    [c.rrect(x + a * k, y + b * k, cc * k, d * k, 0.1, fill=(0.20, 0.26, 0.31)) for a, b, cc, d in scene]


SC = [
    (0, 0, 4, 0.1),
    (0, 3.9, 4, 0.1),
    (0, 0, 0.1, 4),
    (3.9, 0, 0.1, 4),
    (2.05, 0, 0.12, 1.2),
    (2.05, 1.95, 0.12, 2.05),
    (0.75, 0.75, 0.55, 0.55),
    (2.9, 2.75, 0.6, 0.6),
]

# FIGURE C5_part1_slide08_topic1_cells.png
#        C5, part 1, slide 8 "From a floor to a graph" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py cells
if do('cells'):
    c = Cv(1240, 560)
    w = 386
    r = []
    for i, cs in enumerate((0.5, 0.2, 0.05)):
        x = i * 427
        n = int(round(4 / cs))
        f = np.ones((n, n), bool)
        k = w / 4
        for a in range(n):
            for b in range(n):
                X, Y = a * cs, b * cs
                if any(X < p + q - 1e-6 and X + cs > p + 1e-6 and Y < u + v - 1e-6 and Y + cs > u + 1e-6 for p, u, q, v in SC):
                    f[b, a] = False
        c.rrect(x, 100, w, w, 2, fill=(0.99, 0.99, 1))
        for a in range(n):
            for b in range(n):
                if not f[b, a]:
                    c.c.rectangle(x + a * cs * k, 100 + b * cs * k, cs * k, cs * k)
                    c.col((0.965, 0.78, 0.71))
                    c.c.fill()
        for a in range(n + 1):
            c.line([(x + a * cs * k, 100), (x + a * cs * k, 100 + w)], LINE, 1 if n < 70 else 0.5)
            c.line([(x, 100 + a * cs * k), (x + w, 100 + a * cs * k)], LINE, 1 if n < 70 else 0.5)
        room4(c, x, 100, w, SC)
        s = (int(0.9 / cs), int(3.1 / cs))
        g = (int(3.1 / cs), int(0.9 / cs))
        p, o, _ = astar(f, s, g) if f[s[1], s[0]] and f[g[1], g[0]] else (None, [], 0)
        c.text(x, 38, f'Cells of {int(cs*100)} cm', 36, INK, True)
        c.text(x, 78, f'{n*n:,} cells: ' + ('a way' if p else 'the door is closed'), 30, GRN if p else ACT, True)
        E = lambda v: (x + (v[0] + 0.5) * cs * k, 100 + (v[1] + 0.5) * cs * k)
        if p:
            c.line([E(v) for v in p], AMB, 6)
        c.circ(*E(s), 11, fill=SENSE)
        c.circ(*E(g), 11, fill=GRN)
        r.append((n * n, bool(p)))
    c.text(0, 544, 'pale red: cells that touch a wall or a piece of furniture', 30, GRY)
    cv2.imwrite(AS + 'C5_part1_slide08_topic1_cells.png', c.arr()[..., ::-1])
    print(r)

# FIGURE C5_part1_slide09_topic1_nb.png
#        C5, part 1, slide 9 "Four neighbours or eight?" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py nb
if do('nb'):
    c = Cv(1240, 560)
    cs = 46
    for i, (t, nb, col) in enumerate((('4 neighbours', 4, ACT), ('8 neighbours', 8, THINK), ('Any direction', 0, GRN))):
        x0 = i * 430
        f = np.ones((8, 8), bool)
        s, g = (0, 7), (7, 1)
        [
            c.line([(x0 + k * cs, 100), (x0 + k * cs, 100 + 8 * cs)], LINE, 2) or c.line([(x0, 100 + k * cs), (x0 + 8 * cs, 100 + k * cs)], LINE, 2)
            for k in range(9)
        ]
        p = astar(f, s, g, 'none', nb=nb)[0] if nb else [s, g]
        E = lambda v: (x0 + (v[0] + 0.5) * cs, 100 + (v[1] + 0.5) * cs)
        c.line([E(s), E(g)], GRY, 3, 0.8, [4, 9])
        c.line([E(v) for v in p], col, 8)
        c.circ(*E(s), 14, fill=SENSE)
        c.circ(*E(g), 14, fill=GRN)
        L = plen(p)
        c.text(x0, 40, t, 36, INK, True)
        c.text(x0, 80, f'{L:.1f} cells long' + (f', {100*(L/plen([s,g])-1):.0f} % too long' if nb else ''), 30, col, True)
        print(t, L)
        if nb:
            q = (x0 + 2.5 * cs, 100 + 2.5 * cs)
            [c.arrow(q[0] + dx * 10, q[1] + dy * 10, q[0] + dx * cs * 0.95, q[1] + dy * cs * 0.95, GRY, 3, 12) for dx, dy, _ in D8[:nb]]
            c.circ(*q, 8, fill=GRY)
    c.text(0, 520, 'The worst case: 41 % too long with 4 neighbours, 8 % with 8 neighbours', 32, GRY)
    cv2.imwrite(AS + 'C5_part1_slide09_topic1_nb.png', c.arr()[..., ::-1])
    print(1 / c_(pi / 4), 1 / c_(pi / 8))
CS = 1240 / 48
HH = int(30 * CS)

# FIGURE C5_part1_slide10_topic1_cost.png
#        C5, part 1, slide 10 "What does a step cost?" | topic C5.1 Search on a map | book: Figure 22.3 (page 334)
#        only this one: python3 C5/C5_part1_animations_grid_search.py cost
if do('cost'):
    s, g = (2, 2), (44, 22)
    d = cv2.distanceTransform(F.astype(np.uint8), cv2.DIST_L2, 5)
    near = np.clip(3.2 - d, 0, None)
    C1 = 1 + 3 * near
    C2 = np.ones_like(d)
    C2[1:14, 21:47] = 6
    C2 += 0.6 * near
    res = {}
    a = base(CS)
    q = a[int(CS) : int(14 * CS), int(21 * CS) : int(47 * CS)]
    q[(q == 252)[..., 0] | (q == 228)[..., 0]] = (236, 233, 250)
    c = from_arr(a)
    for n, co, col, of in (('shortest', None, ACT, 0), ('safe', C1, SENSE, 0), ('quiet', C2, THINK, 0)):
        p, o, G = astar(F, s, g, 'none', cost=co)
        dm = [d[y, x] * 0.5 - 0.25 for x, y in p]
        rr = sum(1 for x, y in p if x > 20 and y < 14)
        res[n] = (round(plen(p) * 0.5, 1), round(min(dm), 2), round(sum(dm) / len(dm), 2), rr)
        way(c, p, CS, col, 9)
    pin(c, (s[0] + 0.5) * CS, (s[1] + 0.5) * CS, 20, INK, 'A')
    pin(c, (g[0] + 0.5) * CS, (g[1] + 0.5) * CS, 20, GRN, 'B')
    c.text(34 * CS, 2.45 * CS, 'reading room: quiet, please', 32, THINK, True, 'c')
    print(res)
    jput(cost=res)
    cv2.imwrite(AS + 'C5_part1_slide10_topic1_cost.png', c.arr()[..., ::-1])

# FIGURE C5_part1_slide11_topic1_dij.gif
#        C5, part 1, slide 11 "Dijkstra: pour water on the map" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py dij
if do('dij'):
    s, g = (2, 27), (44, 7)
    p, o, G = astar(F, s, g, 'none')
    b = base(CS)
    fr = []
    cur = b.copy()
    k = 0
    n = 62
    mx = G[g]
    ring = []
    for i in range(n + 22):
        j = min(len(o), int(len(o) * (i + 1) / n))
        [paint(cur, [o[q]], CS, lerp(V0, V1, G[o[q]] / mx)) for q in range(k, j)]
        k = j
        a = np.full((HH + 96, 1240, 3), 255, np.uint8)
        a[96:] = cur
        c = from_arr(a)
        r = G[o[j - 1]] * 0.5
        if i >= n:
            way(c, p[: max(2, int(len(p) * min(1, (i - n + 1) / 14)))], CS, AMB, 10, (0, 96))
        else:
            paint_ = [o[q] for q in range(max(0, j - 26), j)]
            [c.circ((x + 0.5) * CS, 96 + (y + 0.5) * CS, 5, fill=AMB) for x, y in paint_]
        c.text(4, 40, f'Price so far: {r:.1f} m', 38, INK, True)
        c.text(1236, 40, f'{j} of {int(F.sum())} free cells', 34, THINK, True, 'r')
        c.text(4, 82, 'the wave reaches every cell on the shortest way' if i < n else f'from the goal back to the start: {plen(p)*.5:.1f} m', 30, GRY)
        pin(c, (s[0] + 0.5) * CS, 96 + (s[1] + 0.5) * CS, 19, SENSE, 'A')
        pin(c, (g[0] + 0.5) * CS, 96 + (g[1] + 0.5) * CS, 19, GRN, 'B')
        fr.append(c.arr())
    print(len(o), plen(p) * 0.5)
    jput(dij=[len(o), plen(p) * 0.5, int(F.sum())])
    write_gif(fr, GIF + 'C5_part1_slide11_topic1_dij.gif', 14, 56, dither='none', hold_last=24)

# FIGURE C5_part1_slide12_topic1_hand.gif
#        C5, part 1, slide 12 "Dijkstra by hand" | topic C5.1 Search on a map | book: Figure 22.5 (page 335)
#        only this one: python3 C5/C5_part1_animations_grid_search.py hand
if do('hand'):
    PT = dict(Desk=(90, 330), Café=(290, 520), Shelves=(330, 215), Stairs=(560, 165), Office=(600, 400), Reading=(860, 250))
    E_ = [
        ('Desk', 'Shelves', 5),
        ('Desk', 'Café', 2),
        ('Café', 'Shelves', 1),
        ('Shelves', 'Stairs', 4),
        ('Shelves', 'Office', 4),
        ('Café', 'Office', 7),
        ('Stairs', 'Reading', 4),
        ('Office', 'Reading', 2),
    ]
    ad = {}
    [ad.setdefault(a, []).append((b, w)) or ad.setdefault(b, []).append((a, w)) for a, b, w in E_]
    price = {'Desk': 0}
    par = {}
    done = []
    steps = []
    while len(done) < 6:
        u = min((k for k in price if k not in done), key=price.get)
        ch = []
        done.append(u)
        for v, w in ad[u]:
            if v not in done:
                old = price.get(v)
                n = price[u] + w
                ok = old is None or n < old
                ch.append((v, old, n, ok))
                price[v] = n if ok else old
                par[v] = u if ok else par[v]
        steps.append((u, list(done), dict(price), dict(par), ch))
        print(u, price[u], ch)
        if u == 'Reading':
            break
    pw = ['Reading']
    while pw[-1] != 'Desk':
        pw.append(par[pw[-1]])
    print(pw)
    jput(hand=dict(path=pw[::-1], price=price))
    fr = []

    def draw(st, fin=False, sub=2):
        c = Cv(1240, 620)
        u, dn, pr, pa, ch = st if st else (None, [], {'Desk': 0}, {}, [])
        for a, b, w in E_:
            p_, q_ = PT[a], PT[b]
            hot = u and sub > 0 and ((a == u and b not in dn[:-1]) or (b == u and a not in dn[:-1]))
            on = fin and any({a, b} == {x, y} for x, y in zip(pw, pw[1:]))
            c.line([p_, q_], AMB if on else THINK if hot else (0.72, 0.77, 0.81), 14 if on else 8 if hot else 5)
            m = ((p_[0] + q_[0]) / 2, (p_[1] + q_[1]) / 2)
            c.circ(*m, 21, fill=WHITE, stroke=LINE, w=2)
            c.text(m[0], m[1] + 10, str(w), 30, INK, True, 'c')
        for n, (x, y) in PT.items():
            col = ACT if n == u and not fin else SENSE if n in dn else (0.60, 0.66, 0.71)
            c.circ(x, y, 40, fill=col)
            v = pr.get(n)
            v = v if (sub > 1 or not u or n in dn) else st0.get(n)
            c.text(x, y + 13, '∞' if v is None else str(v), 38, WHITE, True, 'c')
            c.text(x, y - 52, n, 31, INK, True, 'c')
        c.rrect(960, 20, 280, 580, 18, fill=LT)
        c.text(985, 66, 'Queue', 34, INK, True)
        qn = sorted([(v, k) for k, v in pr.items() if k not in dn]) if sub > 1 or not u else sorted([(v, k) for k, v in st0.items() if k not in dn])
        for i, (v, k) in enumerate(qn):
            c.rrect(980, 90 + i * 62, 240, 52, 10, fill=WHITE)
            c.text(996, 126 + i * 62, k, 31)
            c.text(1204, 126 + i * 62, str(v), 32, THINK, True, 'r')
        c.text(985, 480, 'Finished', 34, INK, True)
        c.text(985, 520, f'{len(dn)} of 6 rooms', 30, SENSE, True)
        t = (
            'Desk → ' + ' → '.join(pw[::-1][1:]) + f': {price["Reading"]}'
            if fin
            else (f'{u}: price {price[u]} is final' if u and sub == 1 else 'new prices for the neighbours' if u else 'start: the desk costs 0')
        )
        c.text(20, 40, t, 36, GRN if fin else INK, True)
        return c.arr()

    st0 = {'Desk': 0}
    fr += [draw(None)] * 2
    for st in steps:
        fr += [draw(st, sub=1)] * 2 + ([draw(st, sub=2)] * 2 if st[4] else [])
        st0 = st[2]
    fr += [draw(steps[-1], True)] * 5
    write_gif(fr, GIF + 'C5_part1_slide12_topic1_hand.gif', 1.1, 64, dither='none', hold_last=1)


# ---------- comparing searches
def two(runs, cs, crop, fn, s, g, n=56, fps=14, gap=40, sub=('', ''), hl=20):
    x0, y0, x1, y1 = crop
    pw = int((x1 - x0) * cs)
    ph = int((y1 - y0) * cs)
    W = 2 * pw + gap
    b = base(cs, crop)
    cur = [b.copy(), b.copy()]
    k = [0, 0]
    fr = []
    most = max(len(r[2]) for r in runs)
    st = most / n
    for i in range(n + 16):
        c = np.full((ph + 100, W, 3), 255, np.uint8)
        for q, (t, p, o, col) in enumerate(runs):
            j = min(len(o), int((i + 1) * st))
            [paint(cur[q], [o[u]], cs, col, crop) for u in range(k[q], j)]
            k[q] = j
            c[100:, q * (pw + gap) : q * (pw + gap) + pw] = cur[q]
        c = from_arr(c)
        for q, (t, p, o, col) in enumerate(runs):
            X = q * (pw + gap)
            end = k[q] >= len(o)
            way(c, p, cs, AMB, 7, (X, 100), crop) if end else None
            c.text(X, 38, t, 36, INK, True)
            c.text(X, 80, f'{k[q]:,} cells' + (f', way {plen(p)*.5:.1f} m' if end else ''), 31, GRN if end else THINK, True)
            for v, co in ((s, SENSE), (g, GRN)):
                c.circ(X + (v[0] + 0.5 - x0) * cs, 100 + (v[1] + 0.5 - y0) * cs, 11, fill=co, stroke=WHITE, w=3)
        fr.append(c.arr())
    write_gif(fr, GIF + fn, fps, 56, dither='none', hold_last=hl)


# FIGURE C5_part1_slide14_topic1_astar.gif
#        C5, part 1, slide 14 "A* adds a guess" | topic C5.1 Search on a map | book: Figure 22.6 (page 336)
#        only this one: python3 C5/C5_part1_animations_grid_search.py astar
if do('astar'):
    s, g = (2, 27), (44, 12)
    a = astar(F, s, g, 'none')
    b = astar(F, s, g, 'octile')
    print(len(a[1]), len(b[1]), plen(a[0]) * 0.5, plen(b[0]) * 0.5)
    jput(astar=[len(a[1]), len(b[1]), plen(a[0]) * 0.5])
    two(
        [('Dijkstra', a[0], a[1], (178, 170, 228)), ('A*, with a guess', b[0], b[1], (140, 205, 205))],
        12.5,
        (0, 0, 48, 30),
        'C5_part1_slide14_topic1_astar.gif',
        s,
        g,
    )

# FIGURE C5_part1_slide17_topic1_trap.gif
#        C5, part 1, slide 17 "A* can walk into a trap, too" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py trap
if do('trap'):
    s, g = (23, 22), (44, 22)
    a = astar(F, s, g, 'octile')
    b = astar(F, s, g, 'octile', greedy=True)
    print(len(a[1]), len(b[1]), plen(a[0]) * 0.5, plen(b[0]) * 0.5)
    jput(trap=[len(a[1]), len(b[1]), plen(a[0]) * 0.5, plen(b[0]) * 0.5])
    two(
        [('A*', a[0], a[1], (140, 205, 205)), ('Only the guess (greedy)', b[0], b[1], (246, 190, 170))],
        22.2,
        (21, 14, 48, 30),
        'C5_part1_slide17_topic1_trap.gif',
        s,
        g,
        40,
        10,
    )

# FIGURE C5_part1_slide15_topic1_adm.png
#        C5, part 1, slide 15 "The guess must never be too high" | topic C5.1 Search on a map | book: Figure 22.7 (page 337)
#        only this one: python3 C5/C5_part1_animations_grid_search.py adm
if do('adm'):
    c = Cv(1240, 560)
    for i, (gA, t, bad) in enumerate(((5, 'A guess that is never too high', 0), (9, 'A guess that is too high', 1))):
        X = i * 640
        N_ = dict(S=(60, 300), A=(290, 170), B=(290, 430), G=(540, 300))
        c.text(X, 38, t, 36, ACT if bad else GRN, True)
        E_ = [('S', 'A', 4), ('A', 'G', 6), ('S', 'B', 5), ('B', 'G', 7)]
        on = (('S', 'B'), ('B', 'G')) if bad else (('S', 'A'), ('A', 'G'))
        for a, b, w in E_:
            p, q = N_[a], N_[b]
            h = (a, b) in on
            c.line([(X + p[0], p[1]), (X + q[0], q[1])], AMB if h else (0.72, 0.77, 0.81), 13 if h else 5)
            m = (X + (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            c.circ(*m, 22, fill=WHITE, stroke=LINE, w=2)
            c.text(m[0], m[1] + 11, str(w), 32, INK, True, 'c')
        for n, (x, y) in N_.items():
            c.circ(X + x, y, 36, fill=SENSE if n != 'G' else GRN)
            c.text(X + x, y + 12, n, 36, WHITE, True, 'c')
        c.text(X + 290, 112, f'guess {gA}: 4 + {gA} = {4+gA}', 31, ACT if bad else INK, True, 'c')
        c.text(X + 290, 508, 'guess 6: 5 + 6 = 11', 31, INK, True, 'c')
        c.text(X, 550, 'found: 12, but 10 was possible' if bad else 'found: 10, the best way', 32, ACT if bad else GRN, True)
    cv2.imwrite(AS + 'C5_part1_slide15_topic1_adm.png', c.arr()[..., ::-1])
    # check with real code
    for gA in (5, 9):
        ad = dict(S=[('A', 4), ('B', 5)], A=[('G', 6)], B=[('G', 7)], G=[])
        h = dict(S=0, A=gA, B=6, G=0)
        Q = [(0, 'S')]
        D = dict(S=0)
        dn = set()
        while Q:
            _, u = heapq.heappop(Q)
            if u in dn:
                continue
            dn.add(u)
            if u == 'G':
                print('guess', gA, '->', D['G'])
                break
            for v, w in ad[u]:
                if D[u] + w < D.get(v, 99):
                    D[v] = D[u] + w
                    heapq.heappush(Q, (D[v] + h[v], v))
if do('bench'):
    r = np.random.default_rng(1)
    R = {}
    M = 0
    while M < 200:
        n = 60
        f = np.ones((n, n), bool)
        f[0] = f[-1] = False
        f[:, 0] = f[:, -1] = False
        for _ in range(34):
            w, h = r.integers(2, 12, 2)
            x, y = r.integers(1, n - 3, 2)
            f[y : y + h, x : x + w] = False
        s, g = (3, int(r.integers(3, n - 3))), (n - 4, int(r.integers(3, n - 3)))
        if not f[s[1], s[0]] or not f[g[1], g[0]]:
            continue
        p, o, _ = astar(f, s, g, 'none')
        if p is None:
            continue
        M += 1
        L = plen(p)
        base_ = len(o)
        for nm, h, w in (
            ('none', 'none', 1),
            ('euclid', 'euclid', 1),
            ('octile', 'octile', 1),
            ('manhattan', 'manhattan', 1),
            ('w1.5', 'octile', 1.5),
            ('w2', 'octile', 2),
            ('w5', 'octile', 5),
        ):
            q, oo, _ = astar(f, s, g, h, w)
            R.setdefault(nm, []).append((len(oo) / base_, plen(q) / L - 1))
    out = {
        k: (
            round(100 * np.mean([a for a, _ in v]), 1),
            round(100 * np.mean([b for _, b in v]), 2),
            round(100 * max(b for _, b in v), 1),
            round(100 * np.mean([b > 1e-9 for _, b in v])),
        )
        for k, v in R.items()
    }
    print(out)
    jput(bench=out)

# FIGURE C5_part1_slide18_topic1_string.gif
#        C5, part 1, slide 18 "Pull the string tight" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py string
if do('string'):
    s, g = (2, 2), (44, 12)
    p, o, _ = astar(F, s, g)
    q = string(F, p)
    # shorten further: corners slide to the obstacle (string really tight, on a fine grid)
    fine = np.kron(F, np.ones((4, 4), bool))
    print(plen(p) * 0.5, plen(q) * 0.5, len(p), len(q))
    jput(string=[plen(p) * 0.5, plen(q) * 0.5, len(p), len(q)])
    fr = []
    b = base(CS)
    dens = lambda P, n: [
        (
            np.interp(t, np.r_[0, np.cumsum([math.dist(a, c) for a, c in zip(P, P[1:])])], [v[0] for v in P]),
            np.interp(t, np.r_[0, np.cumsum([math.dist(a, c) for a, c in zip(P, P[1:])])], [v[1] for v in P]),
        )
        for t in np.linspace(0, plen(P), n)
    ]
    A_ = dens(p, 200)
    B_ = []
    # same number of points on the pulled string, segment by segment
    k = [p.index(v) for v in q]
    for v in range(len(p)):
        i = max(j for j in range(len(k)) if k[j] <= v)
        i = min(i, len(k) - 2)
        a, b_ = p[k[i]], p[k[i + 1]]
        m = plen(p[k[i] : k[i + 1] + 1])
        u = plen(p[k[i] : v + 1]) / m
        B_.append((a[0] + (b_[0] - a[0]) * u, a[1] + (b_[1] - a[1]) * u))
    for i in range(54):
        u = 0 if i < 12 else min(1, (i - 12) / 26)
        u = u * u * (3 - 2 * u)
        a = np.full((HH + 96, 1240, 3), 255, np.uint8)
        a[96:] = b
        c = from_arr(a)
        way(c, p, CS, (0.72, 0.68, 0.90), 7, (0, 96))
        P = [(x + (X - x) * u, y + (Y - y) * u) for (x, y), (X, Y) in zip(p, B_)]
        way(c, P, CS, AMB, 10, (0, 96))
        if u >= 1:
            [c.circ((x + 0.5) * CS, 96 + (y + 0.5) * CS, 11, fill=ACT) for x, y in q[1:-1]]
        for v, co in ((s, SENSE), (g, GRN)):
            c.circ((v[0] + 0.5) * CS, 96 + (v[1] + 0.5) * CS, 15, fill=co, stroke=WHITE, w=3)
        L = plen(P) * 0.5
        (
            c.text(4, 40, f'{L:.1f} m' if u else f'Way on the grid: {L:.1f} m', 38, INK, True)
            if u < 1
            else c.text(4, 40, f'Pulled tight: {L:.1f} m, {len(q)} points instead of {len(p)}', 38, GRN, True)
        )
        c.text(4, 82, 'violet: steps of the grid,  amber: the string', 30, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part1_slide18_topic1_string.gif', 13, 56, dither='none', hold_last=24)

# FIGURE C5_part1_slide19_topic1_dstar.gif
#        C5, part 1, slide 19 "Repair the plan or start again?" | topic C5.1 Search on a map
#        only this one: python3 C5/C5_part1_animations_grid_search.py dstar
if do('dstar'):
    s, g = (2, 27), (44, 22)
    d = DLite(F, s, g)
    d.compute()
    first = list(d.order)
    p = d.path()
    door = [(20, 22), (20, 23), (20, 24)]
    k = next(i for i, v in enumerate(p) if v[0] >= 16)
    r = p[k]
    d.move(r)
    d.change(door, False)
    d.compute()
    rep = list(d.order)
    p2 = d.path()
    F2 = F.copy()
    [F2.__setitem__((y, x), False) for x, y in door]
    pa, oa, _ = astar(F2, r, g)
    print('first', len(first), 'repair', len(rep), len(set(rep)), 'new A*', len(oa), 'len', plen(p2) * 0.5, plen(pa) * 0.5)
    jput(dstar=[len(first), len(rep), len(oa), plen(p) * 0.5, plen(p2) * 0.5])
    fr = []
    b = base(CS)

    def dr(t1, t2, pos, pth, old=None, cells=None, col=None, cl=False, tc=INK):
        a = np.full((HH + 96, 1240, 3), 255, np.uint8)
        q = b.copy()
        paint(q, cells, CS, col) if cells else None
        if cl:
            paint(q, door, CS, (228, 87, 46), gap=0)
        a[96:] = q
        c = from_arr(a)
        way(c, old, CS, (0.75, 0.79, 0.83), 7, (0, 96)) if old else None
        way(c, pth, CS, AMB, 10, (0, 96))
        c.circ((g[0] + 0.5) * CS, 96 + (g[1] + 0.5) * CS, 16, fill=GRN, stroke=WHITE, w=3)
        c.circ((pos[0] + 0.5) * CS, 96 + (pos[1] + 0.5) * CS, 20, fill=SENSE, stroke=WHITE, w=3)
        c.text(4, 40, t1, 38, tc, True)
        c.text(4, 82, t2, 30, GRY)
        return c.arr()

    fr += [
        dr(f'First search: {len(first)} cells', 'from the goal to the robot', s, p, None, first[: int(len(first) * (i + 1) / 14)], (224, 221, 246))
        for i in range(14)
    ]
    fr += [dr('The robot is on its way', 'plan in amber', p[i], p[i:]) for i in range(0, k + 1, 2)]
    fr += [dr('A door is closed!', 'somebody has locked it', r, p[k:], cl=True, tc=ACT)] * 12
    fr += [
        dr(
            f'Repair: {len(rep)} cells',
            f'a completely new search with A*: {len(oa)} cells',
            r,
            p2 if i > 13 else [r],
            p[k:],
            rep[: max(1, int(len(rep) * (i + 1) / 14))],
            (255, 214, 150),
            True,
        )
        for i in range(26)
    ]
    fr += [dr('Around the other way', f'{plen(p2)*.5:.1f} m to go', p2[i], p2[i:], cl=True, tc=GRN) for i in range(0, len(p2), 3)]
    i = 14 + len(range(0, k + 1, 2)) + 12 + 20
    e = fr[i]
    fr = [e] * 10 + fr
    write_gif(fr, GIF + 'C5_part1_slide19_topic1_dstar.gif', 12, 56, dither='none', hold_last=0, hold_first=0)
