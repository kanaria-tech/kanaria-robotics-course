"""Pictures and animations for C5.1 and for C5.G1 to C5.G5. One picture: python C5/C5_part1_pictures_grid_search.py water
All searches run here; the numbers in the pictures are the numbers of the calculation (checked against C5_part1_numbers_all.py)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_shared_planning_library import base, paint, lerp, DLite, D8, string
from C5_part1_planners import *
import cv2

do = do_(sys.argv[1:])
F = lib()
CS = 1240 / 48
HH = int(30 * CS)
WALL = (0.20, 0.26, 0.31)
PALE = (0.965, 0.78, 0.71)
png = lambda name, c: cv2.imwrite(AS + f'C5_part1_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=56, **k: write_gif(fr, GIF + f'C5_part1_{name}.gif', fps, col, dither='none', **k)
smooth = lambda t: t * t * (3 - 2 * t)
length = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))


def way(c, p, cs, col=AMB, w=8, off=(0, 0), crop=(0, 0), a=1):
    if len(p) > 1:
        c.line([(off[0] + (x + 0.5 - crop[0]) * cs, off[1] + (y + 0.5 - crop[1]) * cs) for x, y in p], col, w, a)


def pin(c, x, y, r, col, t, sz=30):
    c.circ(x, y, r, fill=col, stroke=WHITE, w=3)
    c.text(x, y + sz * 0.33, t, sz, WHITE, True, 'c')


def ab(c, cs=CS, off=(0, 0), crop=(0, 0), r=21, s=A, g=B):
    pin(c, off[0] + (s[0] + 0.5 - crop[0]) * cs, off[1] + (s[1] + 0.5 - crop[1]) * cs, r, SENSE, 'A')
    pin(c, off[0] + (g[0] + 0.5 - crop[0]) * cs, off[1] + (g[1] + 0.5 - crop[1]) * cs, r, GRN, 'B')


def strip(img, top=96):
    a = np.full((img.shape[0] + top, img.shape[1], 3), 255, np.uint8)
    a[top:] = img
    return from_arr(a)


# ───────── pictures that stay as they were in the first edition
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
#        "The shortest way on a map" | topic C5.1 Search on a map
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
#        "Make the robot small and the walls fat" | topic C5.1 Search on a map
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
    # check: the way of the centre keeps the radius of the robot from the real walls
    gap = min(d[int(y0 + (y1_ - y0) * t), int(x0 + (x1_ - x0) * t)] for (x0, y0), (x1_, y1_) in zip([(x * q + 5, y * q + 5) for x, y in p1], [(x * q + 5, y * q + 5) for x, y in p1][1:]) for t in np.linspace(0, 1, 400))
    print('fat: gap', round(gap / sc, 3), 'm, radius', R / sc)
    assert gap >= R
    for k in range(60):
        u = (lambda t: t * t * t * (10 - 15 * t + 6 * t * t))(min(1, k / 34))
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
#        "From a floor to a graph" | topic C5.1 Search on a map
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

# FIGURE C5_part1_slide12_topic1_hand.gif
#        "Dijkstra by hand" | topic C5.1 Search on a map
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
            c.text(x, y + 74 if n == 'Café' else y - 52, n, 31, INK, True, 'c')  # the line to the shelves crosses the place above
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


# FIGURE C5_part1_slide15_topic1_adm.png
#        "The guess must never be too high" | topic C5.1 Search on a map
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


# ───────── C5.1: the sofa
def sofa_draw(c, x, y, th, cs, off, a=0.9):
    X = lambda p: (off[0] + p[0] / 0.05 * cs, off[1] + p[1] / 0.05 * cs)
    poly(c, [X(p) for p in sofa_corners(x, y, th)], SENSE, a)
    co, s = math.cos(th), math.sin(th)
    L_, B_ = SOFA
    q = [(x + u * co - v * s, y + u * s + v * co) for u, v in ((L_ / 2 - 0.1, -B_ / 2 + 0.28), (-L_ / 2 + 0.1, -B_ / 2 + 0.28), (-L_ / 2 + 0.1, -B_ / 2 + 0.06), (L_ / 2 - 0.1, -B_ / 2 + 0.06))]
    poly(c, [X(p) for p in q], (0.02, 0.40, 0.42), a)


def flat(c, cs, off, red=None):
    w, h = 124 * cs, 88 * cs
    c.c.rectangle(*off, w, h)
    c.col((0.988, 0.992, 0.996))
    c.c.fill()
    if red is not None:
        for y in range(88):
            for x in range(124):
                if red[y, x]:
                    c.c.rectangle(off[0] + x * cs, off[1] + y * cs, cs + 0.4, cs + 0.4)
        c.col((0.969, 0.804, 0.745))
        c.c.fill()
    for k, x, y, a, b in FLAT:
        c.c.rectangle(off[0] + x / 0.05 * cs, off[1] + y / 0.05 * cs, a / 0.05 * cs, b / 0.05 * cs)
    c.col(WALL)
    c.c.fill()


# FIGURE C5_part1_topic1_sofa.gif       "A sofa needs three numbers"
# FIGURE C5_part1_topic1_angles.png     "Every angle has its own map"
if do('sofa') or do('angles'):
    M = sofa_maps(0.03)
    p, n = sofa_plan(M)
    cs = 600 / 124
    H = int(88 * cs) + 104
if do('sofa'):
    un = [p[0][2]]
    for a, b in zip(p, p[1:]):
        un.append(un[-1] + (b[2] - a[2] + 18) % 36 - 18)
    maps = [strip(np.full((H - 100, 1240, 3), 255, np.uint8), 100).arr() for _ in range(1)]
    left = Cv(1240, H)
    flat(left, cs, (0, 100))
    bg = {}
    for k in {q[2] for q in p}:
        c = from_arr(left.arr())
        flat(c, cs, (640, 100), M[k])
        bg[k] = c.arr()
    fr = []
    for i in [int(v) for v in np.linspace(0, len(p) - 1, 80)]:
        c = from_arr(bg[p[i][2]])
        x, y, th = (p[i][0] + 0.5) * 0.05, (p[i][1] + 0.5) * 0.05, un[i] * pi / 36
        sofa_draw(c, x, y, th, cs, (0, 100))
        c.circ(x / 0.05 * cs, 100 + y / 0.05 * cs, 8, fill=WHITE)
        if i:
            c.line([(640 + (v[0] + 0.5) * cs, 100 + (v[1] + 0.5) * cs) for v in p[: i + 1]], AMB, 5)
        c.circ(640 + x / 0.05 * cs, 100 + y / 0.05 * cs, 11, fill=AMB, stroke=INK, w=3)
        c.text(0, 38, 'The sofa in the flat', 36, INK, True)
        c.text(0, 80, '1.80 × 0.80 m, the door is 1.00 m wide', 31, GRY)
        c.text(640, 38, f'The same sofa as one point, angle {p[i][2] * 5}°', 36, INK, True)
        c.text(640, 80, 'pale red: here it would hit something', 31, GRY)
        fr.append(c.arr())
    k = next(i for i, v in enumerate(np.linspace(0, len(p) - 1, 80)) if 64 <= p[int(v)][0] <= 68)
    gif('topic1_sofa', fr[k:] + fr[:k], 12, 40, hold_first=10)
    print('sofa: states', n, 'of', M.size, 'angles in the door', sorted({q[2] * 5 for q in p if 62 <= q[0] <= 72}))
if do('angles'):
    c = Cv(1240, 400)
    w = 396 / 124
    for i, k in enumerate((0, 9, 18)):
        flat(c, w, (i * 422, 60), M[k])
        c.text(i * 422, 38, f'Sofa at {k * 5}°', 36, INK, True)
        sofa_draw(c, 1.45, 3.05, k * pi / 36, w, (i * 422, 60), 0.35)
        c.circ(i * 422 + 1.45 / 0.05 * w, 60 + 3.05 / 0.05 * w, 7, fill=INK)
        free = '{:,} free places'.format(int((~M[k]).sum()))
        c.text(i * 422, 384, 'door open' if k == 0 else 'door closed', 34, GRN if k == 0 else ACT, True)
        print(k * 5, free)
    png('topic1_angles', c)

# FIGURE C5_part1_topic1_graph.png      "Floor, cells, graph"
if do('graph'):
    c = Cv(1240, 470)
    n, w = 8, 380
    k = w / n
    bl = {(3, 0), (3, 1), (3, 2), (3, 6), (3, 7), (1, 4), (6, 4), (6, 5), (5, 4), (5, 5)}
    for i, t in enumerate(('The floor', 'Cells: free or blocked', 'Graph: points and lines')):
        X, Y = i * 430, 60
        E = lambda v: (X + (v[0] + 0.5) * k, Y + (v[1] + 0.5) * k)
        c.text(X, 38, t, 36, INK, True)
        c.rrect(X, Y, w, w, 3, fill=(0.985, 0.99, 0.995))
        if i < 2:
            if i == 1:
                for x, y in bl:
                    c.c.rectangle(X + x * k, Y + y * k, k, k)
                    c.col(PALE)
                    c.c.fill()
                [c.line([(X + q * k, Y), (X + q * k, Y + w)], LINE, 2) or c.line([(X, Y + q * k), (X + w, Y + q * k)], LINE, 2) for q in range(n + 1)]
            a = 1 if i == 0 else 0.55
            c.rrect(X + 3.3 * k, Y, 0.4 * k, 2.9 * k, 1, fill=WALL, a=a)
            c.rrect(X + 3.3 * k, Y + 6.1 * k, 0.4 * k, 1.9 * k, 1, fill=WALL, a=a)
            c.rrect(X + 5.1 * k, Y + 4.1 * k, 1.8 * k, 1.8 * k, 12, fill=(0.69, 0.54, 0.41), a=a)
            c.circ(X + 1.5 * k, Y + 4.5 * k, 0.4 * k, fill=(0.3, 0.6, 0.4), a=a)
        else:
            fr_ = {(x, y) for x in range(n) for y in range(n)} - bl
            for x, y in fr_:
                for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
                    q = (x + dx, y + dy)
                    if q in fr_ and (not (dx and dy) or ((x + dx, y) in fr_ and (x, y + dy) in fr_)):
                        c.line([E((x, y)), E(q)], (0.66, 0.62, 0.88), 3)
            [c.circ(*E(v), 8, fill=THINK) for v in fr_]
            c.circ(*E((0, 7)), 15, fill=SENSE, stroke=WHITE, w=3)
            c.circ(*E((7, 0)), 15, fill=GRN, stroke=WHITE, w=3)
    png('topic1_graph', c)

# FIGURE C5_part1_topic1_neighbours.png "Four neighbours or eight?"
if do('nb'):
    c = Cv(1240, 520)
    cs = 48
    for i, (t, nb, col) in enumerate((('4 neighbours', 4, ACT), ('8 neighbours', 8, THINK), ('Any direction', 0, GRN))):
        x0 = i * 428
        f, s, g = np.ones((8, 8), bool), (0, 7), (7, 1)
        E = lambda v: (x0 + (v[0] + 0.5) * cs, 100 + (v[1] + 0.5) * cs)
        for k in range(9):
            c.line([(x0 + k * cs, 100), (x0 + k * cs, 100 + 8 * cs)], LINE, 2)
            c.line([(x0, 100 + k * cs), (x0 + 8 * cs, 100 + k * cs)], LINE, 2)
        p = astar(f, s, g, 'none', nb=nb)[0] if nb else [s, g]
        c.line([E(s), E(g)], GRY, 3, 0.8, [4, 9])
        c.line([E(v) for v in p], col, 8)
        c.circ(*E(s), 14, fill=SENSE)
        c.circ(*E(g), 14, fill=GRN)
        c.text(x0, 40, t, 36, INK, True)
        c.text(x0, 80, f'{plen(p):.1f} cells' + (f', {100 * (plen(p) / plen([s, g]) - 1):.0f}% too long' if nb else ', the shortest'), 31, col, True)
        if nb:
            q = (x0 + 2.5 * cs, 100 + 2.5 * cs)
            [c.arrow(q[0] + dx * 10, q[1] + dy * 10, q[0] + dx * cs * 0.95, q[1] + dy * cs * 0.95, GRY, 3, 12) for dx, dy, _ in D8[:nb]]
            c.circ(*q, 8, fill=GRY)
    print('worst case', 1 / math.cos(pi / 4), 1 / math.cos(pi / 8))
    png('topic1_neighbours', c)

# FIGURE C5_part1_topic1_cost_safe.png  "Shortest or safest?"
# FIGURE C5_part1_topic1_cost_quiet.png "The quiet reading room"
if do('cost'):
    d = cv2.distanceTransform(F.astype(np.uint8), cv2.DIST_L2, 5)
    near = np.clip(3.2 - d, 0, None)
    quiet = np.ones_like(d)
    quiet[1:14, 21:47] = 6
    P = {n: astar(F, A, B, 'none', cost=co)[0] for n, co in (('short', None), ('safe', 1 + 3 * near), ('quiet', quiet))}
    for n, p in P.items():
        print(n, round(plen(p) / 2, 2), round(path_clear(LIB, LDIM, metres(p)), 3))
    a = base(CS)
    H_, W_ = a.shape[:2]
    heat = np.kron(np.clip((3 * near) / 6.6, 0, 1), np.ones((26, 26)))
    heat = cv2.resize((np.clip(3 * near / 6.6, 0, 1)).astype(np.float32), (W_, H_), interpolation=cv2.INTER_NEAREST)
    fre = cv2.resize(F.astype(np.uint8), (W_, H_), interpolation=cv2.INTER_NEAREST) > 0
    q = a.astype(float)
    q[fre] = q[fre] * (1 - 0.55 * heat[fre][:, None]) + np.array([242, 150, 120]) * 0.55 * heat[fre][:, None]
    c = from_arr(q.astype(np.uint8))
    way(c, P['short'], CS, ACT, 10)
    way(c, P['safe'], CS, SENSE, 10)
    ab(c)
    png('topic1_cost_safe', c)
    a = base(CS)
    q = a[int(CS) : int(14 * CS), int(21 * CS) : int(47 * CS)]
    q[(q == 252)[..., 0] | (q == 228)[..., 0]] = (232, 228, 249)
    c = from_arr(a)
    way(c, P['short'], CS, ACT, 10)
    way(c, P['quiet'], CS, THINK, 10)
    c.text(34 * CS, 2.5 * CS, 'reading room: quiet, please', 36, THINK, True, 'c')
    ab(c)
    png('topic1_cost_quiet', c)

V0, V1 = (224, 221, 246), (104, 94, 196)
# FIGURE C5_part1_topic1_water.gif      "Dijkstra: pour water on the map"
# FIGURE C5_part1_topic1_wave.png       "What the wave knows at the end"
if do('water') or do('wave'):
    p, o, G = astar(F, A, B, 'none')
    b = base(CS)
    mx = G[B]
if do('water'):
    fr, cur, k, n = [], b.copy(), 0, 62
    for i in range(n + 22):
        j = min(len(o), int(len(o) * (i + 1) / n))
        [paint(cur, [o[q]], CS, lerp(V0, V1, G[o[q]] / mx)) for q in range(k, j)]
        k = j
        c = strip(cur)
        if i >= n:
            way(c, p[: max(2, int(len(p) * min(1, (i - n + 1) / 14)))], CS, AMB, 11, (0, 96))
        else:
            [c.circ((x + 0.5) * CS, 96 + (y + 0.5) * CS, 5, fill=AMB) for x, y in o[max(0, j - 26) : j]]
        c.text(4, 40, f'Price so far: {G[o[j - 1]] / 2:.1f} m', 38, INK, True)
        c.text(1236, 40, f'{j} of {int(F.sum()):,} free cells', 36, THINK, True, 'r')
        c.text(4, 82, 'the wave runs in all directions, the dots are its front' if i < n else f'from B back to A: {plen(p) / 2:.1f} m', 31, GRY)
        ab(c, off=(0, 96))
        fr.append(c.arr())
    gif('topic1_water', fr, 14, hold_last=26)
if do('wave'):
    c = from_arr(b)
    a = b.copy()
    bands = [(236, 233, 250), (216, 211, 243), (194, 187, 235), (170, 161, 225), (144, 134, 213), (118, 108, 200)]
    # Dijkstra to every cell: the price of all cells
    _, oa, Ga = astar(F, A, (-1, -1), 'none')
    for q in oa:
        if Ga[q] <= mx:
            paint(a, [q], CS, bands[min(5, int(Ga[q] / 2 / 5))])
    c = from_arr(a)
    labels = []
    for m_, cell in ((5, None), (10, None), (15, None), (20, None), (25, None)):
        best = min((q for q in oa if abs(Ga[q] / 2 - m_) < 0.26), key=lambda q: math.dist(q, p[min(range(len(p)), key=lambda i: abs(Ga[p[i]] / 2 - m_))]))
        x, y = (best[0] + 0.5) * CS, (best[1] + 0.5) * CS
        labels.append((x + 58, y - 36, f'{m_} m'))
    way(c, p, CS, AMB, 9)
    for x, y, t in labels:
        c.rrect(x - 42, y - 22, 84, 40, 8, fill=WHITE)
        c.text(x, y + 9, t, 32, INK, True, 'c')
    ab(c)
    print('cells cheaper than B', sum(Ga[q] < mx - 1e-9 for q in oa), 'of', len(oa), 'expanded', len(o))
    png('topic1_wave', c)


# ───────── the small floor for calculating by hand
W7 = {(1, 1), (2, 1), (3, 1), (3, 2), (1, 3), (2, 3), (3, 3)}
S7, G7 = (1, 2), (6, 4)
hh = lambda v: abs(v[0] - G7[0]) + abs(v[1] - G7[1])


def hand(use=True, far=1):
    G, P, done, log = {S7: 0}, {}, [], []
    while True:
        q = sorted((G[v] + (hh(v) if use else 0), hh(v) if use else far * hh(v), v) for v in G if v not in done)
        u = q[0][2]
        before = dict(G)
        done.append(u)
        if u != G7:
            for d in ((1, 0), (0, 1), (0, -1), (-1, 0)):
                n = (u[0] + d[0], u[1] + d[1])
                if 0 <= n[0] < 7 and 0 <= n[1] < 5 and n not in W7 and G[u] + 1 < G.get(n, 99):
                    G[n], P[n] = G[u] + 1, u
        log.append((u, list(done), before, dict(G), dict(P)))
        if u == G7:
            p = [u]
            while p[-1] != S7:
                p.append(P[p[-1]])
            return log, p[::-1]


def floor7(c, k, off, G=None, done=(), hot=None, path=None, full=True, names=True, parents=None):
    X = lambda v: (off[0] + v[0] * k, off[1] + v[1] * k)
    line = {(x, y) for x, y in path or ()}
    for y in range(5):
        for x in range(7):
            v, (px, py) = (x, y), X((x, y))
            col = WALL if v in W7 else (0.988, 0.992, 0.996)
            if G and v in G:
                col = (0.80, 0.77, 0.95) if v in done else (1.0, 0.90, 0.72)
            c.c.rectangle(px + 1.5, py + 1.5, k - 3, k - 3)
            c.col(col)
            c.c.fill()
            if v not in W7:
                c.rrect(px + 1.5, py + 1.5, k - 3, k - 3, 2, stroke=LINE, lw=2)
            if v in line and not full:  # the way under the numbers
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in line and abs(path.index(q) - path.index(v)) == 1:
                        c.line([(px + k / 2, py + k / 2), (px + k / 2 + (q[0] - x) * k / 2, py + k / 2 + (q[1] - y) * k / 2)], AMB, k * 0.62, 1)
            if v == hot:
                c.rrect(px + 5, py + 5, k - 10, k - 10, 6, stroke=ACT, lw=8)
            if G and v in G:
                if full:
                    c.text(px + k / 2, py + k * 0.50, str(G[v] + hh(v)), k * 0.42, INK, True, 'c')
                    c.text(px + 12, py + k - 13, str(G[v]), k * 0.26, SENSE, True)
                    c.text(px + k - 12, py + k - 13, str(hh(v)), k * 0.26, THINK, True, 'r')
                else:
                    c.text(px + k / 2, py + k * 0.64, str(G[v]), k * 0.42, INK, True, 'c')
            if parents and v in parents:
                q = parents[v]
                m = (px + k / 2, py + k / 2)
                d = (q[0] - x, q[1] - y)
                c.arrow(m[0] + d[0] * k * 0.30, m[1] + d[1] * k * 0.34, m[0] + d[0] * k * 0.52, m[1] + d[1] * k * 0.54, GRY, 4, 15)
    if path and full:
        c.line([(X(v)[0] + k / 2, X(v)[1] + k / 2) for v in path], AMB, 14, 0.75)
    if names:
        for v, t, col in ((S7, 'A', SENSE), (G7, 'B', GRN)):
            c.circ(X(v)[0] + k * 0.17, X(v)[1] + k * 0.18, k * 0.15, fill=col)
            c.text(X(v)[0] + k * 0.17, X(v)[1] + k * 0.18 + k * 0.075, t, k * 0.22, WHITE, True, 'c')


# FIGURE C5_part1_topic1_byhand_start.png   "A small floor to calculate by hand"
# FIGURE C5_part1_topic1_byhand_two.png     "Which cell comes next?"
# FIGURE C5_part1_topic1_byhand.gif         "The whole search"
# FIGURE C5_part1_topic1_byhand_compare.png "The same floor, with and without a guess"
# FIGURE C5_part1_topic1_lists.png          "What the program remembers"
if do('byhand'):
    k = 118
    log, p = hand()
    c = Cv(7 * k + 4, 5 * k + 4)
    floor7(c, k, (2, 2), {S7: 0}, (), None)
    png('topic1_byhand_start', c)
    c = Cv(7 * k + 4, 5 * k + 4)
    floor7(c, k, (2, 2), log[0][3], log[0][1])
    png('topic1_byhand_two', c)
    fr = []

    def pic(G, done, hot, t1, t2, col=INK, path=None, table=None):
        c = Cv(1240, 5 * k + 104)
        floor7(c, k, (2, 100), G, done, hot, path)
        c.text(4, 40, t1, 38, col, True)
        c.text(4, 82, t2, 32, GRY)
        c.rrect(860, 100, 376, 5 * k, 18, fill=LT)
        c.text(884, 146, 'Waiting cells', 34, INK, True)
        w = sorted((G[v] + hh(v), hh(v), v) for v in G if v not in done)
        for i, (f, h, v) in enumerate(w[:4]):
            c.rrect(880, 170 + i * 66, 336, 56, 10, fill=(1.0, 0.90, 0.72))
            c.text(896, 208 + i * 66, f'{f - h} + {h}', 34, INK)
            c.text(1200, 208 + i * 66, f'= {f}', 36, INK, True, 'r')
        c.text(884, 480, 'Finished', 34, INK, True)
        c.text(884, 524, f'{len(done)} of {35 - len(W7)} cells', 34, THINK, True)
        c.text(884, 590, 'steps so far', 31, SENSE, True)
        c.text(884, 628, 'steps to B, a guess', 31, THINK, True)
        c.text(884, 666, 'large number: the sum', 31, INK, True)
        return c.arr()

    fr += [pic({S7: 0}, [], None, 'Start: only A is waiting', '0 steps so far, 7 steps to B if no wall is there: 0 + 7 = 7')] * 2
    for i, (u, done, before, after, par) in enumerate(log):
        fr += [pic(before, done[:-1], u, f'Step {i + 1}: which waiting cell has the smallest sum?', 'the red frame shows the answer' if i else 'only one cell is waiting')] * 2
        if u != G7:
            n = sum(v not in before for v in after)
            fr += [pic(after, done, u, f'Step {i + 1}: this cell is finished', f'{n} new neighbour{"s" * (n != 1)} with a sum' if n else 'no new neighbour: a dead end')] * 2
    u, done, before, after, par = log[-1]
    e = pic(after, done, None, f'B is finished: {len(p) - 1} steps', f'{len(done)} of {35 - len(W7)} free cells looked at', GRN, p)
    k0 = 6  # print shows a step in the middle of the search
    fr += [e] * 5
    gif('topic1_byhand', fr[k0:] + fr[:k0], 0.9, 64)
    print('cells', len(done), 'steps', len(p) - 1)
    # with and without a guess
    kk = 84
    c = Cv(1240, 5 * kk + 104)
    la, pa = hand(False, 1)
    lb, _ = hand(False, -1)
    for X, (t, l, pp) in zip((0, 1240 - 7 * kk), (('Without a guess (Dijkstra)', la, pa), ('With a guess (A*)', log, p))):
        u, done, before, after, par = l[-1]
        floor7(c, kk, (X, 100), {v: g for v, g in after.items()}, done, None, pp, full=False)
        c.text(X, 38, t, 36, INK, True)
        c.text(X, 82, f'{len(done)} cells' + (f' (up to {len(lb)}, depends on the order)' if l is la else ''), 32, THINK, True)
    print('Dijkstra', len(la), len(lb))
    png('topic1_byhand_compare', c)
    # what the program remembers: Dijkstra after 9 finished cells
    u, done, before, after, par = la[8]
    c = Cv(7 * k + 4, 5 * k + 4)
    floor7(c, k, (2, 2), after, done, None, None, full=False, parents=par)
    print('lists: finished', len(done), 'waiting', len(after) - len(done))
    png('topic1_lists', c)


# ───────── comparing two searches in the library
def two(runs, cs, crop, name, s, g, n=56, fps=14, gap=40, hl=20):
    x0, y0, x1, y1 = crop
    pw, ph = int((x1 - x0) * cs), int((y1 - y0) * cs)
    b = base(cs, crop)
    cur, k, fr = [b.copy(), b.copy()], [0, 0], []
    st = max(len(r[2]) for r in runs) / n
    for i in range(n + 16):
        a = np.full((ph + 100, 2 * pw + gap, 3), 255, np.uint8)
        for q, (t, p, o, col) in enumerate(runs):
            j = min(len(o), int((i + 1) * st))
            [paint(cur[q], [o[u]], cs, col, crop) for u in range(k[q], j)]
            k[q] = j
            a[100:, q * (pw + gap) : q * (pw + gap) + pw] = cur[q]
        c = from_arr(a)
        for q, (t, p, o, col) in enumerate(runs):
            X = q * (pw + gap)
            end = k[q] >= len(o)
            way(c, p, cs, AMB, 7, (X, 100), crop) if end else None
            c.text(X, 38, t, 36, INK, True)
            c.text(X, 82, f'{k[q]:,} cells' + (f', way {plen(p) / 2:.1f} m' if end else ''), 33, GRN if end else THINK, True)
            ab(c, cs, (X, 100), crop, 17, s, g)
        fr.append(c.arr())
    gif(name, fr, fps, hold_last=hl)


# FIGURE C5_part1_topic1_astar.gif      "984 cells or 156"
if do('astar'):
    a, b_ = astar(F, A, B, 'none'), astar(F, A, B, 'octile')
    print(len(a[1]), len(b_[1]))
    two([('Dijkstra, without a guess', a[0], a[1], (178, 170, 228)), ('A*, with a guess', b_[0], b_[1], (140, 205, 205))], 12.5, (0, 0, 48, 30), 'topic1_astar', A, B)

# FIGURE C5_part1_topic1_trap.gif       "A* can walk into a trap, too"
if do('trap'):
    s = (23, 22)
    a, b_ = astar(F, s, B, 'octile'), astar(F, s, B, 'octile', greedy=True)
    print(len(a[1]), len(b_[1]), plen(a[0]) / 2, plen(b_[0]) / 2)
    two([('A*', a[0], a[1], (140, 205, 205)), ('Only the guess (greedy)', b_[0], b_[1], (246, 190, 170))], 22.2, (21, 14, 48, 30), 'topic1_trap', s, B, 40, 10)

# FIGURE C5_part1_topic1_guesses.png    "Three ways to guess"
if do('guesses'):
    c = Cv(1240, 400)
    cs, a, g = 50, (1, 1), (7, 4)
    dx, dy = g[0] - a[0], g[1] - a[1]
    for i, (t, pts, v, col) in enumerate((('4 neighbours', [a, (7, 1), g], dx + dy, ACT), ('8 neighbours', [a, (4, 4), g], guess('octile', a, g), THINK), ('any direction', [a, g], math.hypot(dx, dy), GRN))):
        X = i * 423
        E = lambda p: (X + (p[0] - 0.5) * cs, 100 + (p[1] - 0.5) * cs)
        for q in range(9):
            if q < 8:
                pass
            c.line([(X + q * cs * 0.98, 100), (X + q * cs * 0.98, 100 + 5 * cs)], LINE, 2) if q < 8 else None
        for q in range(6):
            c.line([(X, 100 + q * cs), (X + 7 * cs * 0.98, 100 + q * cs)], LINE, 2)
        E = lambda p: (X + (p[0] - 0.5) * cs * 0.98, 100 + (p[1] - 0.5) * cs)
        c.line([E(p) for p in pts], col, 9)
        c.circ(*E(a), 15, fill=SENSE)
        c.circ(*E(g), 15, fill=GRN)
        c.text(X, 38, 'Moves: ' + t, 36, INK, True)
        c.text(X, 82, f'guess {v:.2f}' if v % 1 else f'guess {v}', 34, col, True)
        print(t, v)
    png('topic1_guesses', c.arr()[:362])

# FIGURE C5_part1_topic1_string.gif     "Pull the string tight"
# FIGURE C5_part1_topic1_string_robot.png "The robot is wider than the string"
if do('string'):
    p = astar(F, A, B)[0]
    m = metres(p)
    q0, q1 = pull(LIB, LDIM, m, 1e-9), pull(LIB, LDIM, m, ROBOT)
    print('grid', length(m), 'point', length(q0), len(q0), path_clear(LIB, LDIM, q0), 'robot', length(q1), len(q1), path_clear(LIB, LDIM, q1))
    ks = CS / 0.5
    b = base(CS)
    idx = [m.index(v) for v in q0]
    target = []
    for v in range(len(m)):
        i = min(max(j for j in range(len(idx)) if idx[j] <= v), len(idx) - 2)
        a, e = m[idx[i]], m[idx[i + 1]]
        u = length(m[idx[i] : v + 1]) / length(m[idx[i] : idx[i + 1] + 1])
        target.append((a[0] + (e[0] - a[0]) * u, a[1] + (e[1] - a[1]) * u))
    fr = []
    for i in range(54):
        u = 0 if i < 12 else smooth(min(1, (i - 12) / 26))
        c = strip(b)
        X = lambda v: (v[0] * ks, 96 + v[1] * ks)
        c.line([X(v) for v in m], (0.72, 0.68, 0.90), 7)
        P = [(x + (a - x) * u, y + (e - y) * u) for (x, y), (a, e) in zip(m, target)]
        c.line([X(v) for v in P], AMB, 10)
        if u >= 1:
            [c.circ(*X(v), 11, fill=ACT) for v in q0[1:-1]]
        ab(c, off=(0, 96))
        c.text(4, 40, f'Pulled tight: {length(q0):.1f} m, {len(q0)} points instead of {len(m)}' if u >= 1 else f'{length(P):.1f} m' if u else f'Way on the grid: {length(m):.1f} m, {len(m)} points', 38, GRN if u >= 1 else INK, True)
        c.text(4, 82, 'violet: steps of the grid,  amber: the string', 31, GRY)
        fr.append(c.arr())
    gif('topic1_string', fr, 13, hold_last=24)
    # zoom at the corner where the string comes closest
    worst = min(((seg_clear(LIB, LDIM, *a, *e), a, e) for a, e in zip(q0, q0[1:])))
    ts = np.linspace(0, 1, 2001)
    cen = min(((worst[1][0] + (worst[2][0] - worst[1][0]) * t, worst[1][1] + (worst[2][1] - worst[1][1]) * t) for t in ts), key=lambda v: seg_clear(LIB, LDIM, *v, *v))
    print('closest at', cen, worst[0])
    near1 = min(((q1[i][0] + (q1[i + 1][0] - q1[i][0]) * t, q1[i][1] + (q1[i + 1][1] - q1[i][1]) * t) for i in range(len(q1) - 1) for t in np.linspace(0, 1, 400)), key=lambda v: math.dist(v, cen))
    c = Cv(1240, 560)
    z, w, h = 190, 600, 460
    for i, (q, pos, t, t2, col) in enumerate(((q0, cen, 'Pulled for a point', f'gap {100 * worst[0]:.0f} cm: the robot hits the wall', ACT), (q1, near1, 'Pulled for a robot 40 cm wide', f'way {length(q1):.1f} m, at least {100 * path_clear(LIB, LDIM, q1):.0f} cm from the centre', GRN))):
        X0 = i * 640
        Z = lambda v: (X0 + w / 2 + (v[0] - cen[0]) * z, 100 + h / 2 + (v[1] - cen[1]) * z)
        c.c.save()
        c.c.rectangle(X0, 100, w, h)
        c.c.clip()
        c.c.rectangle(X0, 100, w, h)
        c.col((0.985, 0.99, 0.995))
        c.c.fill()
        for (kd, *_), (_, x, y, a, e) in zip(RECT, LIB):
            c.c.rectangle(*Z((x, y)), a * z, e * z)
            c.col((0.69, 0.54, 0.41) if kd == 's' else WALL)
            c.c.fill()
        c.line([Z(v) for v in q], AMB, 9)
        c.circ(*Z(pos), ROBOT * z, fill=SENSE, a=0.55)
        c.circ(*Z(pos), ROBOT * z, stroke=SENSE, w=4)
        c.circ(*Z(pos), 6, fill=INK)
        c.c.restore()
        c.text(X0, 38, t, 36, INK, True)
        c.text(X0, 82, t2, 32, col, True)
    png('topic1_string_robot', c)

# FIGURE C5_part1_topic1_repair.gif     "Repair the plan or start again?"
if do('repair'):
    fr = []
    b = base(CS)
    d = DLite(F, A, B)
    d.compute()
    p = d.path()
    k = next(i for i, v in enumerate(p) if v[0] >= 26)
    r = p[k]

    def dr(t1, t2, pos, pth, old=None, cells=None, col=None, red=None, tc=INK):
        q = b.copy()
        paint(q, cells, CS, col) if cells else None
        paint(q, red, CS, (228, 87, 46), gap=0) if red else None
        c = strip(q)
        way(c, old, CS, (0.72, 0.76, 0.80), 7, (0, 96)) if old else None
        way(c, pth, CS, AMB, 10, (0, 96)) if pth else None
        pin(c, (B[0] + 0.5) * CS, 96 + (B[1] + 0.5) * CS, 21, GRN, 'B')
        c.bot((pos[0] + 0.5) * CS, 96 + (pos[1] + 0.5) * CS, 0.9, 16)
        c.text(4, 40, t1, 38, tc, True)
        c.text(4, 82, t2, 32, GRY)
        return c.arr()

    fr += [dr('The robot is on its way', 'plan in amber', p[i], p[i:]) for i in range(0, k + 1, 2)]
    for n, what, red in (('trolley', 'A trolley stands in the way', [(p[k + 3][0], p[k + 3][1] + a) for a in (-1, 0, 1)]), ('door', 'The door is locked', [(32, 14), (33, 14), (34, 14)])):
        d = DLite(F, A, B)
        d.compute()
        red = [v for v in red if F[v[1], v[0]]]
        d.move(r)
        d.change(red, False)
        d.compute()
        f2 = F.copy()
        for x, y in red:
            f2[y, x] = False
        p2, o2 = d.path(), astar(f2, r, B)[1]
        print(n, 'repair', len(d.order), 'new', len(o2), 'length', plen(p2) / 2, 'before', plen(p[k:]) / 2)
        fr += [dr(what, 'red cells: now blocked', r, p[k:], red=red, tc=ACT)] * 10
        N = 6 if n == 'trolley' else 18
        for i in range(N + 14):
            fr.append(dr(f'Repair: {len(d.order)} cells, new search: {len(o2)}', f'new way to B: {plen(p2) / 2:.1f} m, before {plen(p[k:]) / 2:.1f} m', r, p2 if i >= N else None, p[k:], d.order[: max(1, int(len(d.order) * min(1, (i + 1) / N)))], (255, 214, 150), red))
    gif('topic1_repair', fr[-3:] + fr[:-3], 10, hold_first=6)

# ───────── Go deeper
# FIGURE C5_part1_G1_ties.png           "Equal sums: which cell first?"
if do('ties'):
    import itertools

    def search(f, s, g, tie):
        Q, G, done, cnt = [(guess('octile', s, g), 0, 0, s)], {s: 0.0}, [], itertools.count(1)
        seen = set()
        while Q:
            _, _, _, u = heapq.heappop(Q)
            if u in seen:
                continue
            seen.add(u)
            done.append(u)
            if u == g:
                return done
            for dx, dy, l in D8:
                n = (u[0] + dx, u[1] + dy)
                if 0 <= n[0] < f.shape[1] and 0 <= n[1] < f.shape[0] and f[n[1], n[0]]:
                    v = G[u] + l
                    if v < G.get(n, 1e9) - 1e-9:
                        G[n] = v
                        h = guess('octile', n, g)
                        heapq.heappush(Q, (round(v + h, 6), {'old': 0, 'near': round(h, 6), 'far': -round(h, 6)}[tie], next(cnt), n))

    f = np.ones((24, 48), bool)
    s, g = (4, 4), (43, 16)
    cs = 600 / 48
    c = Cv(1240, 410)
    for i, (t, tie) in enumerate((('First the cell far from B', 'far'), ('First the cell near B', 'near'))):
        X = i * 640
        o = search(f, s, g, tie)
        c.rrect(X, 100, 600, 24 * cs, 2, fill=(0.985, 0.99, 0.995), stroke=WALL, lw=4)
        for x, y in o:
            c.c.rectangle(X + x * cs + 0.7, 100 + y * cs + 0.7, cs - 1.4, cs - 1.4)
        c.col((0.60, 0.80, 0.81) if i else (0.70, 0.66, 0.90))
        c.c.fill()
        ab(c, cs, (X, 100), r=17, s=s, g=g)
        c.text(X, 38, t, 36, INK, True)
        c.text(X, 82, f'{len(o)} cells', 33, THINK, True)
        print(tie, len(o))
    print('order of discovery', len(search(f, s, g, 'old')))
    png('G1_ties', c)

# FIGURE C5_part1_G2_reopen.png         "A guess that is never too high, but jumps"
if do('reopen'):
    c = Cv(1240, 470)
    N_ = dict(S=(90, 250), A=(420, 110), C=(620, 330), G=(1130, 330))
    h = dict(S=6, A=5, C=1, G=0)
    E_ = [('S', 'A', 1), ('A', 'C', 1), ('S', 'C', 3), ('C', 'G', 4)]
    for a, b, w in E_:
        p, q = N_[a], N_[b]
        c.line([p, q], AMB if (a, b) != ('S', 'C') else (0.72, 0.77, 0.81), 12 if (a, b) != ('S', 'C') else 6)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.circ(*m, 25, fill=WHITE, stroke=LINE, w=2)
        c.text(m[0], m[1] + 12, str(w), 36, INK, True, 'c')
    for n, (x, y) in N_.items():
        c.circ(x, y, 44, fill=GRN if n == 'G' else SENSE)
        c.text(x, y + 14, n, 42, WHITE, True, 'c')
    c.text(90, 330, 'guess 6', 34, THINK, True, 'c')
    c.text(480, 70, 'guess 5, true 5', 34, THINK, True)
    c.text(620, 415, 'guess 1, true 4', 34, THINK, True, 'c')
    c.text(1130, 415, 'guess 0', 34, THINK, True, 'c')
    adj = {}
    for a, b, w in E_:
        adj.setdefault(a, []).append((b, w))
    for again in (False, True):
        Q, D, done, order = [(6, 'S')], dict(S=0), set(), []
        while Q:
            _, u = heapq.heappop(Q)
            if u in done:
                continue
            done.add(u)
            order.append((u, D[u]))
            if u == 'G':
                break
            for v, w in adj.get(u, []):
                if D[u] + w < D.get(v, 99) and (again or v not in done):
                    D[v] = D[u] + w
                    done.discard(v)
                    heapq.heappush(Q, (D[v] + h[v], v))
        print('reopen', again, order, D['G'])
    png('G2_reopen', c)


# FIGURE C5_part1_G4_any_angle.png      "Four ways through the same map"
if do('any'):
    best = None
    for k, (f, bx, s, g) in enumerate(maps(200)):  # a map where the four ways differ clearly
        p = astar(f, s, g)[0]
        L, t = best_any_angle(f, s, g)
        th = theta_star(f, s, g)[0]
        q = [p[0]]
        i = 0
        while i < len(p) - 1:
            j = len(p) - 1
            while j > i + 1 and not sight(f, *p[i], *p[j]):
                j -= 1
            q.append(p[j])
            i = j
        e = (plen(q) - plen(th)) / L
        if best is None or e > best[0]:
            best = (e, k, f, s, g, p, q, th, t, L)
    _, k, f, s, g, p, q, th, t, L = best
    cs = 620 / 60
    c = Cv(1240, 620)
    c.rrect(0, 0, 620, 620, 1, fill=(0.985, 0.99, 0.995))
    for y in range(60):
        for x in range(60):
            if not f[y, x]:
                c.c.rectangle(x * cs, y * cs, cs + 0.4, cs + 0.4)
    c.col(WALL)
    c.c.fill()
    for i, (n, v, col, w) in enumerate((('Grid, 8 neighbours', p, (0.62, 0.57, 0.85), 8), ('Grid, then pulled', q, ACT, 7), ('Theta*', th, SENSE, 7), ('Shortest possible', t, AMB, 4))):
        way(c, v, cs, col, w)
        c.line([(670, 60 + i * 130), (740, 60 + i * 130)], col, w + 3)
        c.text(765, 72 + i * 130, n, 36, INK, True)
        c.text(765, 114 + i * 130, f'{plen(v):.1f} cells' + (f', {100 * (plen(v) / L - 1):.1f}% longer' if v is not t else ''), 33, GRY)
        print(n, round(plen(v), 2), round(100 * (plen(v) / L - 1), 2))
    c.circ((s[0] + 0.5) * cs, (s[1] + 0.5) * cs, 13, fill=SENSE, stroke=WHITE, w=3)
    c.circ((g[0] + 0.5) * cs, (g[1] + 0.5) * cs, 13, fill=GRN, stroke=WHITE, w=3)
    png('G4_any_angle', c)

# FIGURE C5_part1_G5_lattice.png        "Six movements for a car" and "The way of a car"
def lattice():
    """states: cell x, cell y, one of 8 directions. Movements of a car with a turning radius of 3.41 cells: straight on, or 45 degrees left or right"""
    R = 1 / (1 - math.cos(pi / 4))  # 3.41 cells = 1.71 m: the arc then ends exactly on a cell centre
    st = 3 - R * math.sin(pi / 4)  # straight part, 0.59 cells
    out = {}
    for k in range(8):
        diag = k % 2
        o = [(0, [(0, 0), (math.sqrt(2) if diag else 1, 0)])]
        for s in (1, -1):
            pts = [(0.0, 0.0)]
            arc_ = [(R * math.sin(a), s * R * (1 - math.cos(a))) for a in np.linspace(0, pi / 4, 9)]
            if diag:  # first the arc, then straight on
                pts = arc_ + [(arc_[-1][0] + st * math.cos(pi / 4), arc_[-1][1] + s * st * math.sin(pi / 4))]
            else:
                pts += [(x + st, y) for x, y in arc_]
            o.append((s, pts))
        res = []
        for s, pts in o:
            q = [(x * math.cos(k * pi / 4) - y * math.sin(k * pi / 4), x * math.sin(k * pi / 4) + y * math.cos(k * pi / 4)) for x, y in pts]
            e = (round(q[-1][0]), round(q[-1][1]))
            assert math.dist(e, q[-1]) < 1e-9, (k, s, q[-1])
            res.append((s, e, q, length(q)))
        out[k] = res
    return out, R


if do('lattice'):
    mv, R = lattice()
    W_, dim_ = LIB * np.array([1, 2, 2, 2, 2.0]), LDIM * 2
    rob = ROBOT * 2

    def plan_car(s, g, hs=None):
        """A* over (x, y, direction); the guess is the straight line"""
        Q, G, P, done = [(0, 0, s)], {s: 0.0}, {}, set()
        k = 0
        while Q:
            _, _, u = heapq.heappop(Q)
            if u in done:
                continue
            done.add(u)
            if u[:2] == g:
                pts, q = [], u
                while q != s:
                    q, seg = P[q]
                    pts = [(q[0] + x, q[1] + y) for x, y in seg][: None if not pts else -1] + pts
                return pts, len(done), G[u]
            for t, e, seg, l in mv[u[2]]:
                n = (u[0] + e[0], u[1] + e[1], (u[2] + t) % 8)
                v = G[u] + l
                if n in done or v >= G.get(n, 1e9) - 1e-9:
                    continue
                q = [(u[0] + x + 0.5, u[1] + y + 0.5) for x, y in seg]
                if min(seg_clear(W_, dim_, *a, *b) for a, b in zip(q, q[1:])) < rob:
                    continue
                G[n], P[n] = v, (u, seg)
                k += 1
                heapq.heappush(Q, (v + math.dist(n[:2], g), k, n))
        return None, len(done), 0

    pc, nc, lc = plan_car((*A, 0), B)
    p = astar(F, A, B)[0]
    turns = [math.degrees(abs((math.atan2(c_[1] - b[1], c_[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0]) + pi) % (2 * pi) - pi)) for a, b, c_ in zip(p, p[1:], p[2:])]
    print('radius', R / 2, 'm; car: way', lc / 2, 'm, states', nc, 'of', int(F.sum()) * 8, '; grid way', plen(p) / 2, 'corners', sum(t > 1 for t in turns), 'gap', path_clear(W_, dim_, [(x + 0.5, y + 0.5) for x, y in pc]) / 2)
    import json

    c = Cv(1240, 700)
    # left: the movements
    k = 78
    o = (60, 380)
    for q in range(-4, 5):
        c.line([(o[0] - 40, o[1] + q * k * 0.9), (o[0] + 330, o[1] + q * k * 0.9)], LINE, 2)
    for q in range(0, 5):
        c.line([(o[0] + (q - 0.5) * k * 0.9, o[1] - 4 * k * 0.9), (o[0] + (q - 0.5) * k * 0.9, o[1] + 4 * k * 0.9)], LINE, 2)
    for hd, col, oy in ((0, SENSE, -1.5), (1, THINK, 2.5)):
        for t, e, seg, l in mv[hd]:
            q = [(o[0] + x * k * 0.9, o[1] + (oy - 0.0) * k * 0.9 - y * k * 0.9 + (0 if hd == 0 else 0)) for x, y in seg]
            c.line(q, col, 8)
            c.arrow(*q[-2], *q[-1], col, 8, 26)
        c.circ(o[0], o[1] + oy * k * 0.9, 13, fill=INK)
    c.text(0, 38, 'Its movements', 34, INK, True)
    # right: the way
    cs = 810 / 48
    b = base(cs)
    X0 = 430
    a = c.arr()
    a[100 : 100 + b.shape[0], X0 : X0 + b.shape[1]] = b
    c = from_arr(a)
    way(c, p, cs, (0.72, 0.68, 0.90), 7, (X0, 100))
    way(c, pc, cs, AMB, 9, (X0, 100))
    ab(c, cs, (X0, 100), r=17)
    c.text(X0, 38, f'Way of the car: {lc / 2:.1f} m', 34, INK, True)
    c.text(X0, 82, 'violet: way on the grid, with sharp corners', 31, GRY)
    png('G5_lattice', c.arr()[:640])
