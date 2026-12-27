"""C4, part 1: figures of the "Go deeper" slides C4.G1 to C4.G9 (C4.G10 has no figure).

    python3 C4/C4_part1_go_deeper.py             all of them
    python3 C4/C4_part1_go_deeper.py tree basin  only these

The numbers that the slides print from here are collected by C4_part1_numbers.py, which imports the functions."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
from C4_part1_drawing import *
import C4_part1_particle_filter as PF

do = do_(sys.argv[1:]) if __name__ == '__main__' else (lambda n: False)
VIOL = (0.36, 0.31, 0.72)


# ---------- C4.G2: a quadtree of the finished map ----------
def quadtree(L, n=256):
    """leaves (row, column, size, state) of the map, state 1 wall, 0 free, -1 unknown. A square with one state is not divided"""
    s = np.where(L > 1, 1, np.where(L < -1, 0, -1))
    q = np.full((n, n), -1)
    ny, nx = s.shape
    q[:ny, :nx] = s[: min(ny, n), : min(nx, n)]
    out = []

    def go(r, c, m):
        b = q[r : r + m, c : c + m]
        if m == 1 or (b == b[0, 0]).all():
            out.append((r, c, m, int(b[0, 0])))
            return
        h = m // 2
        [go(r + i, c + j, h) for i in (0, h) for j in (0, h)]

    go(0, 0, n)
    return out, q


def museum_cells(box=(-0.2, -0.2, 12.6, 12.6)):
    G = Grid(0.05, (box[0], box[1], box[0] + 25.6, box[1] + 25.6))
    a = np.radians(np.arange(0, 360, 0.5))
    [G.add(p, cast(p, a), a) for p in path()[::12]]
    return G


# FIGURE C4_part1_G2_tree.png
#        C4.G2, "A tree of squares" | the finished map (5 cm), stored as a quadtree
if do('tree'):
    G = museum_cells()
    out, q = quadtree(G.L, 512)
    k = np.array([o[2] for o in out])
    print('tree: squares in the block', 512 * 512, 'leaves', len(out), 'of size 1:', (k == 1).sum(), 'largest side %.1f m' % (k.max() * 0.05), 'walls', sum(o[3] == 1 for o in out))
    n0, k0 = 330, 1240 / 336
    im = np.zeros((int(208 * k0), 1240, 3), np.uint8)
    im[:] = (255, 255, 255)
    for r, c, m, st in out:
        if c >= 336 or r >= 208:
            continue
        p0, p1 = (round(c * k0), im.shape[0] - round((r + m) * k0)), (round((c + m) * k0), im.shape[0] - round(r * k0))
        cv2.rectangle(im, p0, p1, {1: (23, 33, 43), 0: (255, 255, 255), -1: (214, 220, 226)}[st], -1)
        if m > 1:
            cv2.rectangle(im, p0, p1, (110, 175, 178), 1)
    save('C4_part1_G2_tree.png', im)


# ---------- C4.G3: scan matching ----------
# FIGURE C4_part1_G3_line.png
#        C4.G3, "Why the distance to the line is better" | the same two scans of one wall, two kinds of error
if do('line'):
    c = canvas(1240, 500, [(0, 612, 'Point to point', 'neighbours pull the scan back along the wall'), (628, 612, 'Point to line', 'sliding along the wall costs nothing')])
    for i in (0, 1):
        x0 = 40 + 628 * i
        A = [(x0 + 20 + 108 * j, 250) for j in range(5)]
        B = [(x + 52, 380) for x, _ in A]
        c.line([(x0, 250), (x0 + 530, 250)], SENSE, 3, 0.6)
        for j, b in enumerate(B):
            t = min(A, key=lambda a: abs(a[0] - b[0])) if i == 0 else (b[0], 250)
            c.arrow(b[0], b[1] - 14, t[0] + (b[0] - t[0]) * 0.12, t[1] + 18, GRY, 4, 14)
        [c.circ(*a, 11, fill=SENSE) for a in A]
        [c.circ(*b, 11, fill=ACT) for b in B]
        c.text(x0, 206, 'scan before', 32, SENSE, True)
        c.text(x0, 446, 'new scan', 32, ACT, True)
    save('C4_part1_G3_line.png', c)


def basin(first, n=60, seed=3):
    """share of pairs of scans that are matched right (error below 10 cm and 2 degrees), first(r) gives the error of the first guess"""
    q = tour()
    r = np.random.default_rng(seed)
    ok = 0
    for _ in range(n):
        i = int(r.integers(0, len(q['T']) - 20))
        a, b = q['T'][i], q['T'][i + 10]  # half a metre apart
        f = lambda p: cast(p, ANG, None, 6.0) + r.normal(size=len(ANG)) * 0.02
        e, t = first(r), rel(a, b)
        z = icp(pts(f(b), ANG), pts(f(a), ANG), (t[0] + e[0], t[1] + e[1], t[2] + e[2]), dmax=1.0, it=50)
        d = z - t
        ok += np.hypot(d[0], d[1]) < 0.10 and abs(wrap(d[2])) < math.radians(2)
    return round(100 * ok / n)


def score_map():
    """how well a scan fits on the map for many places around the first guess (heading: best of 31)"""
    w = PF.World()
    t = w.route[150]
    z = w.scan(t, np.random.default_rng(1))
    xs = np.arange(-1.5, 1.501, 0.05)
    hs = np.radians(np.arange(-30, 31, 2.0))
    P = np.array([[t[0] + x, t[1] + y, t[2] + h] for y in xs for x in xs for h in hs])
    q, _ = PF.fit(w, P, z)
    s = (q / (z == z).sum()).reshape(len(xs), len(xs), len(hs))  # mean of (distance / 20 cm)^2
    return t, z, xs, np.sqrt(s.min(2)) * PF.SIGMA, P.shape[0]


# FIGURE C4_part1_G3_search.png
#        C4.G3, "Search instead of slide" | mean distance between scan and map for 61 x 61 places around the first guess
if do('search'):
    t, z, xs, s, n = score_map()
    j, i = np.unravel_index(s.argmin(), s.shape)
    print(f'search: {n} poses, best at ({xs[i]*100:.0f}, {xs[j]*100:.0f}) cm from the truth, {s.min()*100:.1f} cm; worst {s.max()*100:.0f} cm')
    c = canvas(1240, 600, [(0, 620, 'How far is the scan from the walls?', 'for 61 × 61 places around the first guess'), (636, 604, 'What this means', '')])
    a = c.arr()
    v = np.clip(s / s.max(), 0, 1)
    im = cv2.resize(np.stack([np.interp(v, [0, 0.25, 0.6, 1], [p[k] for p in ((10, 90, 95), (14, 138, 143), (190, 222, 224), (255, 255, 255))]) for k in range(3)], -1)[::-1].astype(np.uint8), (460, 460), interpolation=cv2.INTER_NEAREST)
    a[112:572, 80:540] = im
    c = from_arr(a)
    u = lambda x, y: (80 + (x + 1.525) / 3.05 * 460, 112 + (1.525 - y) / 3.05 * 460)
    c.circ(*u(xs[i], xs[j]), 16, stroke=ACT, w=6)
    c.line([(80, 588), (80 + 460 / 3.05, 588)], INK, 5)
    c.text(560, 580, '1 m', 32, INK, True)
    c.line([(80 + 460 / 3.05, 588), (540, 588)], LINE, 2)
    y = 112
    for h, u_ in (('dark', f'fits: {s.min()*100:.0f} cm on average'), ('white', f'does not fit: {s.max()*100:.0f} cm'), ('orange ring', 'the best place')):
        c.text(664, y, h, 36, ACT if 'ring' in h else SENSE if h == 'dark' else GRY, True)
        c.text(664, y + 44, u_, 34, INK)
        y += 122
    c.text(664, y + 6, f'{n:,} poses were tried', 34, INK, True)
    c.text(664, y + 50, 'no first guess is needed inside', 34, INK)
    c.text(664, y + 90, 'the searched square', 34, INK)
    save('C4_part1_G3_search.png', c)


# ---------- C4.G4 and C4.G5: the pose graph ----------
def system(X, E):
    """the matrix H of the normal equations"""
    n = len(X)
    Hm = np.zeros((3 * n, 3 * n))
    for i, j, z, w in E:
        J = jac(X, i, j)
        Hm += J.T @ np.diag(w) @ J
    return Hm


def jac(X, i, j):
    c, s = c_(X[i, 2]), s_(X[i, 2])
    d = X[j, :2] - X[i, :2]
    J = np.zeros((3, 3 * len(X)))
    J[:, 3 * i : 3 * i + 3] = [[-c, -s, -s * d[0] + c * d[1]], [s, -c, -c * d[0] - s * d[1]], [0, 0, -1]]
    J[:, 3 * j : 3 * j + 3] = [[c, s, 0], [-s, c, 0], [0, 0, 1.0]]
    return J


def chi_test(X, E, e):
    """square of the stretch of a new spring, measured against the uncertainty of the graph before it is added"""
    Hm = system(X, E)
    Hm[:3, :3] += np.eye(3) * 1e9
    i, j, z, w = e
    J = jac(X, i, j)
    S = J @ np.linalg.inv(Hm) @ J.T + np.diag(1 / w)
    d = rel(X[i], X[j])
    q = np.r_[d[:2] - z[:2], wrap(d[2] - z[2])]
    return float(q @ np.linalg.solve(S, q)), np.sqrt(np.diag(S))


def robust(X0, E, kind, it=60):
    """reweighted least squares; only the loops can be doubted. Returns the path and the weights of the loops"""
    X = X0.copy()
    for _ in range(it):
        E2, a = [], []
        for e in E:
            g = 1.0
            if e[1] - e[0] > 1:
                x2 = err(X, e)
                if kind == 'huber':
                    g = min(1, 1 / math.sqrt(max(x2, 1e-12)))
                elif kind == 'cauchy':
                    g = 1 / (1 + x2)
                elif kind == 'dcs':
                    g = min(1, 2 / (1 + x2)) ** 2
                a.append(g)
            E2.append((e[0], e[1], e[2], e[3] * g))
        X = optimise(X, E2, it=1)
    return X, a


# FIGURE C4_part1_G4_matrix.png
#        C4.G4, "Most of the matrix is empty" | the matrix of the example: 40 poses, 120 rows
if do('matrix'):
    q = tour()
    Hm = system(q['X'], q['E'])
    nz = np.abs(Hm) > 1e-9
    b = nz.reshape(40, 3, 40, 3).any((1, 3))
    print('matrix:', Hm.shape, 'not zero', nz.sum(), 'of', nz.size, '(%.1f%%)' % (100 * nz.mean()), 'blocks', b.sum(), 'of', b.size)
    c = Cv(1240, 700)
    k = 16
    x0, y0 = 40, 30
    c.rrect(x0, y0, 40 * k, 40 * k, 2, fill=WHITE)
    for i in range(40):
        for j in range(40):
            if b[i, j]:
                far = abs(i - j) > 1
                c.rrect(x0 + j * k + 1, y0 + i * k + 1, k - 2, k - 2, 2, fill=ACT if far else SENSE if i != j else INK)
    c.line([(x0, y0), (x0 + 40 * k, y0), (x0 + 40 * k, y0 + 40 * k), (x0, y0 + 40 * k)], GRY, 2, close=True)
    for y, col, h, u in ((130, INK, 'Diagonal', '40 places'), (270, SENSE, 'Next to it', '39 springs between neighbours'), (410, ACT, 'The two corners', 'one loop: first and last place')):
        c.rrect(730, y - 28, 34, 34, 4, fill=col)
        c.text(784, y, h, 38, INK, True)
        c.text(784, y + 46, u, 33, GRY)
    c.text(730, 570, f'{b.sum()} of 1,600 blocks are filled', 36, INK, True)
    c.text(730, 616, 'one block = 3 × 3 numbers', 33, GRY)
    save('C4_part1_G4_matrix.png', c)

# FIGURE C4_part1_G5_robust.png
#        C4.G5, "Springs that can tear" | the same graph with one right and one wrong loop, three ways to add it
if do('robust'):
    q = tour()
    F, E, X, K = q['F'], q['E'], q['X'], q['K']
    R = []
    for kind in ('none', 'huber', 'cauchy'):
        Y, a = robust(F, E + [WRONG], kind)
        R.append((Y, a, ate(Y, K, False)[0]))
        print('robust', kind, 'typical error %.2f m' % R[-1][2], 'weights right, wrong', [f'{x:.5f}' for x in a])
    c = canvas(1240, 440, [(i * 416, 408, h, u) for i, (h, u) in enumerate((('Normal springs', 'every spring counts'), ('Huber', 'pulls less when far away'), ('Cauchy', 'almost tears')))])
    a = c.arr()
    B = (-1.4, -1.4, 17.4, 11.4)
    V = [View(8 + 416 * i, 106, 392, B) for i in range(3)]
    [v.paste(a, dense(r[0], len(q['Sd'])), unk=BG) for v, r in zip(V, R)]
    c = from_arr(a)
    for i, (v, r) in enumerate(zip(V, R)):
        c.line([v(p) for p in r[0]], SENSE, 4)
        c.line([v(r[0][7]), v(r[0][27])], ACT, 4, 1, [3, 9])
        c.text(24 + 416 * i, 420, f'typical error {r[2]:.2f} m', 33, RD if r[2] > 1 else ACT if r[2] > 0.3 else GRN, True)
    save('C4_part1_G5_robust.png', c)

# ---------- C4.G6: the filter on a map ----------
# FIGURE C4_part1_G6_field.png
#        C4.G6, "A weight from a table" | distance of every square to the next wall, and one scan of a wrong and a right guess
if do('field'):
    w = PF.World()
    t = w.route[210]
    z = w.scan(t, np.random.default_rng(2))
    V = View(12, 12, 1216, (-0.3, -0.3, 16.3, 10.3))
    c = Cv(1240, 800)
    a = c.arr()
    d = np.clip(w.D / PF.FAR, 0, 1)
    im = np.stack([np.interp(d, [0, 0.12, 0.5, 1], [p[k] for p in ((23, 33, 43), (14, 138, 143), (178, 216, 218), (255, 255, 255))]) for k in range(3)], -1)[::-1].astype(np.uint8)
    b = w.box
    k = 0.05
    i0, i1 = round((-0.3 - b[0]) / k), round((16.3 - b[0]) / k)
    j0, j1 = round((b[3] - 10.3) / k), round((b[3] + 0.3) / k)
    im = cv2.resize(im[j0:j1, i0:i1], (1216, V.h), interpolation=cv2.INTER_NEAREST)
    a[12 : 12 + V.h, 12:1228] = im
    c = from_arr(a)
    q, dd = PF.fit(w, t[None], z)
    for p in pts(z, PF.BEAMS, t):
        c.line([V(t), V(p)], ACT, 1.5, 0.35)
        c.circ(*V(p), 6.5, fill=ACT)
    bot(c, V, t, 0.26)
    print('field: picture', V.h, 'mean distance %.1f cm' % (dd.mean() * 100))
    save('C4_part1_G6_field.png', c.arr()[: V.h + 24])

# ---------- C4.G7: frames with a turn ----------
# FIGURE C4_part1_G7_turned.png
#        C4.G7, "The correction also turns" | drawn with the numbers of the slide
MB = np.array([6.0, 2.5, math.radians(10)])  # place of the robot on the map, from the laser
OB = np.array([6.0, 2.0, 0.0])  # place of the robot from the wheels
if do('turned'):
    inv = lambda p: rel(p, (0, 0, 0))
    MO = comp(MB, inv(OB))
    print('turned: map to odom', np.round(MO[:2], 2), 'm', round(math.degrees(MO[2]), 1), 'deg; wrong by subtraction', MB[:2] - OB[:2], 'control', np.round(comp(MO, OB), 3))
    c = Cv(1240, 620)
    c.rrect(1, 1, 1238, 618, 18, fill=LT)
    k, ox, oy = 128, 210, 500
    P = lambda x, y: (ox + x * k, oy - y * k)
    [c.line([P(i, 0), P(i, 3.9)], LINE, 2) for i in range(9)]
    [c.line([P(0, j), P(8, j)], LINE, 2) for j in range(4)]

    def frame(p, name, dx, dy):
        a = P(*p[:2])
        for t, col in ((0, RED), (pi / 2, GREEN)):
            c.arrow(*a, a[0] + 100 * c_(p[2] + t), a[1] - 100 * s_(p[2] + t), col, 6, 18)
        c.circ(*a, 9, fill=INK)
        c.text(a[0] + dx, a[1] + dy, name, 40, INK, True)

    c.arrow(*P(*MO[:2]), *P(MB[0] - 0.27, MB[1] - 0.12), ACT, 6, 24)
    c.arrow(*P(0, 0), *P(MO[0] - 0.09, MO[1] - 0.01), SENSE, 9, 24)
    frame((0, 0, 0), 'map', -100, 10)
    frame(MO, 'odom', -110, 40)
    c.bot(*P(*MB[:2]), math.degrees(-MB[2]) * pi / 180, 34)
    c.text(*P(MB[0] + 0.4, MB[1] + 0.0), 'robot', 40, INK, True)
    c.text(*P(2.35, 0.28), f'correction: ({MO[0]:.2f}, {MO[1]:.2f}), turned by 10°'.replace('-', '−'), 36, SENSE, True)
    c.text(*P(0.55, 2.28), 'from the wheels: (6.0, 2.0), 0°', 36, ACT, True)
    save('C4_part1_G7_turned.png', c)

# ---------- C4.G8 ----------
# FIGURE C4_part1_G8_circles.png
#        C4.G8, "Two circles for a long robot" | outline 0.90 x 0.60 m
if do('circles'):
    c = canvas(1240, 520, [(0, 612, 'Inscribed circle, radius 0.30 m', 'a wall inside: always a hit (253)'), (628, 612, 'Circumscribed circle, 0.54 m', 'a wall between: it depends on the angle')])
    k = 300
    for i, r in enumerate((0.30, 0.5408)):
        ox, oy = 250 + 628 * i, 306
        k = 330
        c.rrect(ox - 0.45 * k, oy - 0.30 * k, 0.90 * k, 0.60 * k, 12, fill=(0.62, 0.68, 0.73))
        c.circ(ox, oy, r * k, stroke=RD if i == 0 else ACT, w=6)
        c.arrow(ox, oy, ox + r * k * c_(-0.9), oy + r * k * s_(-0.9), INK, 4, 16)
        c.circ(ox, oy, 8, fill=INK)
        wx = ox + (0.24 if i == 0 else 0.42) * k
        c.circ(wx if i == 0 else ox + 0.02 * k, oy + (0.10 * k if i == 0 else 0.42 * k), 12, fill=INK)
        c.text(ox + (0.62 if i == 0 else 0.62) * k, oy + 0.42 * k + 10, 'wall', 32, INK, True)
        c.line([(ox + 0.60 * k, oy + 0.42 * k), (wx + 14 if i == 0 else ox + 0.02 * k + 16, oy + (0.10 * k + 8 if i == 0 else 0.42 * k))], GRY, 3)
    save('C4_part1_G8_circles.png', c)
