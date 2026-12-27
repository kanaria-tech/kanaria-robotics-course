import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_part1_drawing import *


def fpoly(c, pts, fill, a=1):
    k = c.c
    k.move_to(*pts[0])
    [k.line_to(*p) for p in pts[1:]]
    k.close_path()
    c.col(fill, a)
    k.fill()


do = do_(sys.argv[1:])
Z_ = np.load('/tmp/robotics/C4/cloud.npz')
P, L, O_ = Z_['P'], Z_['L'], Z_['O']
COL = np.array(
    [
        (196, 190, 180),
        (150, 163, 174),
        (46, 158, 91),
        (40, 110, 190),
        (228, 87, 46),
        (214, 60, 34),
        (214, 164, 84),
        (91, 81, 184),
        (176, 108, 52),
        (242, 169, 59),
        (214, 30, 24),
    ],
    float,
)


def cam(eye, tgt, fov, w, h):
    v = np.array(eye, float) - np.array(tgt, float)
    D = np.linalg.norm(v)
    C_ = Cam(tgt, D, math.degrees(math.atan2(v[1], v[0])), 0, fov, w, h)


def look(eye, tgt, fov, w, h):
    v = np.array(tgt, float) - np.array(eye, float)
    D = np.linalg.norm(v)
    return Cam(np.array(tgt, float), D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)), fov, w, h)


def proj(C_, Q):
    """many points at once -> x,y,depth"""
    d = (Q - C_.c) @ C_.f
    p0 = np.array([C_(q) for q in Q[:1]])
    return d


class Pj:
    """pin-hole camera with numpy projection and a z-buffer for square dots"""

    def __init__(s, eye, tgt, fov, w, h):
        s.e = np.array(eye, float)
        f = np.array(tgt, float) - s.e
        s.f = f / np.linalg.norm(f)
        r = np.cross(s.f, [0, 0, 1])
        s.r = r / np.linalg.norm(r)
        s.u = np.cross(s.r, s.f)
        s.k = h / 2 / math.tan(math.radians(fov) / 2)
        s.w, s.h = w, h

    def __call__(s, Q):
        d = np.atleast_2d(Q) - s.e
        z = d @ s.f
        zz = np.maximum(z, 1e-3)
        return s.w / 2 + s.k * (d @ s.r) / zz, s.h / 2 - s.k * (d @ s.u) / zz, z

    def dots(s, img, Q, col, rad, zb=None, shade=True):
        """rad in metres; col [n,3]"""
        x, y, z = s(Q)
        o = np.argsort(-z)
        n = 0
        H_, W_ = img.shape[:2]
        k = (z[o] > 0.2) & (x[o] > -9) & (y[o] > -9) & (x[o] < W_ + 9) & (y[o] < H_ + 9)
        o = o[k]
        R = np.clip(np.round(s.k * rad / z[o]), 0, 9).astype(int)
        xi, yi = x[o].astype(int), y[o].astype(int)
        for q in np.unique(R):
            pass
        for i, (a, b, r, c) in enumerate(zip(xi, yi, R, col[o])):
            img[max(0, b - r) : max(0, b + r + 1), max(0, a - r) : max(0, a + r + 1)] = c
        return img


def cubes(c, pj, ijk, size, col, alpha=1.0):
    """painter's algorithm for axis-aligned cubes: top and the two faces that look at the camera"""
    ce = (ijk + 0.5) * size
    o = np.argsort(-np.linalg.norm(ce - pj.e, axis=1))
    S_ = set(map(tuple, ijk.tolist()))
    h = size / 2 * 0.96
    cz = [np.array([[-h, -h, h], [h, -h, h], [h, h, h], [-h, h, h]])]
    for i in o:
        q = ce[i]
        t = ijk[i]
        d = pj.e - q
        F = []
        if d[2] > 0 and (t[0], t[1], t[2] + 1) not in S_:
            F.append((cz[0], 1.12))
        sx = 1 if d[0] > 0 else -1
        sy = 1 if d[1] > 0 else -1
        if (t[0] + sx, t[1], t[2]) not in S_:
            F.append((np.array([[sx * h, -h, -h], [sx * h, h, -h], [sx * h, h, h], [sx * h, -h, h]]), 0.86))
        if (t[0], t[1] + sy, t[2]) not in S_:
            F.append((np.array([[-h, sy * h, -h], [h, sy * h, -h], [h, sy * h, h], [-h, sy * h, h]]), 0.70))
        for f, b in F:
            x, y, z = pj(q + f)
            fpoly(c, list(zip(x, y)), tuple(np.clip(col[i] * b / 255, 0, 1)), alpha)


def vox(Q, Lq, s, minc=2):
    k = np.floor((Q + [0.03, -0.03, 0.03]) / s + 1e-6).astype(int)
    u, inv, cnt = np.unique(k, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    cc = np.zeros((len(u), 3))
    np.add.at(cc, inv, COL[Lq])
    cc /= cnt[:, None]
    m = cnt >= minc
    return u[m], cc[m]


if do('count'):
    for s in (0.4, 0.2, 0.1, 0.05, 0.02):
        u, _ = vox(P, L, s, 1)
        n = math.ceil(16 / s) * math.ceil(10 / s) * math.ceil(2.6 / s)
        print(
            'voxel %.2f m: full block %.3f M cells, occupied %d (%.1f %%), 2D grid %d'
            % (s, n / 1e6, len(u), 100 * len(u) / n, math.ceil(16 / s) * math.ceil(10 / s))
        )

# FIGURE C4_part1_topic1_voxels.gif
#        C4.1, "The third dimension: points or cubes"
#        only this one: python3 C4/C4_part1_pictures_map_types.py vox
if do('vox'):
    W, H = 1240, 700
    pj = Pj((8.6, 0.6, 6.2), (1.75, 6.7, 1.25), 34, W, H)
    k = (P[:, 0] < 4.85) & (P[:, 1] > 3.2) & (P[:, 2] < 2.45) & (P[:, 1] < 10.02) & (P[:, 0] > -0.05)
    Q, Lq = P[k], L[k]
    print(len(Q))
    ims = []
    r = np.random.default_rng(0)
    r_ = r.permutation(len(Q))[:70000]
    a = np.full((H, W, 3), 255, np.uint8)
    a = pj.dots(a, Q[r_], COL[Lq[r_]], 0.007)
    ims.append((a, 'Point cloud', f'{len(Q):,} points'))
    kb = lambda s: math.ceil(16 / s) * math.ceil(10 / s) * math.ceil(2.6 / s)
    for s in (0.4, 0.2, 0.1, 0.05):
        u, cc = vox(Q, Lq, s, 3)
        c = Cv(W, H)
        cubes(c, pj, u, s, cc)
        n = kb(s)
        ims.append((c.arr(), f'Voxels of {s*100:.0f} cm', f'whole museum, with the empty ones: {n:,} cubes'))
        print(s, len(u))
    fr = []

    def lab(a, t, u):
        c = from_arr(a)
        c.rrect(16, 14, 780, 96, 16, fill=WHITE, a=0.88)
        c.text(34, 54, t, 38, INK, True)
        c.text(34, 94, u, 32, GRY)
        return c.arr()

    F = [lab(*i) for i in ims]
    for i in (3, 4, 0, 1, 2):
        A_, B_ = F[i], F[(i + 1) % 5]
        fr += [A_] * 13 + [(A_ * (1 - w) + B_ * w).astype(np.uint8) for w in (0.25, 0.5, 0.75)]
    write_gif(fr, GIF + 'C4_part1_topic1_voxels.gif', 9, 200, dither='none')

# FIGURE C4_part1_topic1_cells.png
#        C4.1, "How large should a square be?"
#        only this one: python3 C4/C4_part1_pictures_map_types.py cells
if do('cells'):
    W, H = 1240, 470
    c = canvas(
        W,
        H,
        [
            (0, 406, 'Squares of 40 cm', 'the pyramid has no shape'),
            (414, 406, 'Squares of 10 cm', 'for large halls'),
            (828, 406, 'Squares of 5 cm', 'a common choice indoors'),
        ],
    )
    a = c.arr()
    box = (10.4, -0.2, 16.2, 7.0)
    box = (10.6, 0.0, 16.2, 4.2)
    q = np.radians(np.arange(0, 360, 0.4))
    T = path()
    for i, cell in enumerate((0.4, 0.1, 0.05)):
        G = Grid(cell, (-1.6, -1.6, 17.6, 11.6))
        [G.add(p, cast(p, q), q) for p in T[::15]]
        v = View(12 + 414 * i, 104, 382, (10.4, 0.0, 16.4, 5.2))
        i0 = int(round((10.4 + 1.6) / cell))
        i1 = int(round((16.4 + 1.6) / cell))
        im = G.rgb()[::-1]
        j0 = int(round(1.6 / cell))
        j1 = int(round(6.8 / cell))
        im = im[j0:j1, i0:i1][::-1]
        h = int(382 * 5.2 / 6)
        a[104 : 104 + h, 12 + 414 * i : 12 + 414 * i + 382] = cv2.resize(im, (382, h), interpolation=cv2.INTER_NEAREST)
    save('C4_part1_topic1_cells.png', a)

STN = {
    'Entrance': (2.6, 2.2),
    'Vase hall': (8, 1.8),
    'Pyramid': (12.9, 2.3),
    'Bench': (12.9, 5.2),
    'Rocket': (12.7, 8.1),
    'Statue': (8, 8.1),
    'Dinosaur': (2.8, 7.2),
}
EDG = [
    ('Entrance', 'Vase hall'),
    ('Vase hall', 'Pyramid'),
    ('Pyramid', 'Bench'),
    ('Bench', 'Rocket'),
    ('Rocket', 'Statue'),
    ('Statue', 'Dinosaur'),
    ('Dinosaur', 'Entrance'),
]

# FIGURE C4_part1_topic1_metro.png
#        C4.1, "A map like a metro plan" | also in the book
#        only this one: python3 C4/C4_part1_pictures_map_types.py topo
if do('topo'):
    W, H = 1500, 760
    c = Cv(W, H)
    Q = {
        'Entrance': (180, 600),
        'Vase hall': (600, 600),
        'Pyramid': (1040, 600),
        'Bench': (1240, 400),
        'Rocket': (1040, 190),
        'Statue': (600, 190),
        'Dinosaur': (180, 190),
    }
    X_ = {'Bistro': (180, 400)}
    col = {0: SENSE, 1: SENSE, 2: SENSE, 3: SENSE, 4: THINK, 5: THINK, 6: THINK}
    for i, (a, b) in enumerate(EDG):
        c.line([Q[a], Q[b]], col[i], 18)
        L_ = math.dist(STN[a], STN[b])
        m = ((Q[a][0] + Q[b][0]) / 2, (Q[a][1] + Q[b][1]) / 2)
        t = f'{L_/.5:.0f} s'
        dx, dy = (0, -24) if Q[a][1] == Q[b][1] else (30, 10) if Q[a][0] == Q[b][0] else (28, (36 if i == 2 else -18))
        c.text(m[0] + dx, m[1] + dy, t, 40, GRY, True, 'c' if dy == -24 else 'l')
    for n, q in Q.items():
        c.circ(*q, 24, fill=WHITE, stroke=INK, w=8)
        up = q[1] < 300
        al = 'c'
        x = q[0]
        y = q[1] + (-46 if up else 70)
        if n == 'Bench':
            al = 'l'
            x += 42
            y = q[1] + 12
        c.text(x, y, n, 44, INK, True, al)
    bx, by = Q['Dinosaur']
    c.line([Q['Entrance'], Q['Vase hall'], Q['Pyramid'], Q['Bench']], ACT, 7, 1, dash=[2, 16])
    print('metro: seconds', {f'{a} - {b}': round(math.dist(STN[a], STN[b]) / 0.5, 1) for a, b in EDG})
    save('C4_part1_topic1_metro.png', c.arr()[100:720])

# FIGURE C4_part1_topic1_five.png
#        C4.1, "Five maps of the same museum" | also in the book
#        only this one: python3 C4/C4_part1_pictures_map_types.py five
if do('five'):
    # one strip: grid, cloud, voxels, topology, meaning
    W, H = 2480, 452
    w = 480
    c = Cv(W, H)
    T5 = [
        ('Grid', 'which floor is free?'),
        ('Point cloud', 'what did the beams hit?'),
        ('Voxels', 'which space is full?'),
        ('Topological', 'which place is next?'),
        ('Semantic', 'what is it?'),
    ]
    for i, (t, u) in enumerate(T5):
        panel(c, i * 500, w, H, t, u, sz=40)
    a = c.arr()
    G = true_grid(0.05)
    G.L = G.L
    V = View(12, 124, 456)
    V.paste(a, G)
    r = np.random.default_rng(1)
    k = np.where((P[:, 2] < 2.3) & ~((P[:, 1] < 0.1) & (P[:, 2] > 0.05)))[0]
    k = r.permutation(k)
    _, ii = np.unique(np.floor(P[k] / 0.07).astype(int), axis=0, return_index=True)
    k = k[ii]
    bg = (241, 244, 246)
    hh = 318

    def ob(draw):
        im = np.full((hh * 2, 456 * 2, 3), bg, np.uint8)
        pj = Pj((8, -11.5, 15.5), (8, 4.6, 0.2), 29.5, 912, hh * 2)
        return cv2.resize(draw(im, pj), (456, hh), interpolation=cv2.INTER_AREA)

    a[122 : 122 + hh, 512:968] = ob(
        lambda im, pj: pj.dots(
            im, P[k], COL[L[k]] * np.where(L[k] == 0, 0.96, 0.55 + 0.45 * np.clip(P[k, 2] / 2.2, 0, 1) * (L[k] == 1) + 0.45 * (L[k] > 1))[:, None], 0.009
        )
    )

    def vx(im, pj):
        kk = ~((P[:, 1] < 0.1) & (P[:, 2] > 0.05))
        u, cc = vox(P[kk], L[kk], 0.2, 3)
        q = from_arr(im)
        cubes(q, pj, u, 0.2, cc)
        return q.arr()

    a[122 : 122 + hh, 1012:1468] = ob(vx)
    from C4_shared_museum_scene import Mus

    M = Mus(912, 636, 29.5, 1, front=False)
    M.look(np.array([8, -11.5, 15.5]), np.array([8, 4.6, 0.2]))
    sem = M.rgb((241, 244, 246))
    a[122 : 122 + hh, 2012:2468] = cv2.resize(sem, (456, hh), interpolation=cv2.INTER_AREA)
    c = from_arr(a)
    v = View(1518, 126, 444)
    for e in EDG:
        c.line([v(STN[e[0]]), v(STN[e[1]])], SENSE, 8)
    for n, q in STN.items():
        c.circ(*v(q), 14, fill=WHITE, stroke=INK, w=6)
        x, y = v(q)
        up = q[1] > 5.5
        c.text(x + (30 if n == 'Bench' else 0) * -1, y + (-28 if up else 48) if n != 'Bench' else y + 10, n, 29, INK, True, 'c' if n != 'Bench' else 'r')
    pj = Pj((8, -11.5, 15.5), (8, 4.6, 0.2), 29.5, 456, hh)
    for n, (q, z, dx, dy) in dict(
        dinosaur=((1.05, 6.6), 2.4, 34, -20),
        globe=((1.2, 1.2), 0.3, 30, 52),
        rocket=((14.6, 8.6), 2.4, -20, -14),
        vase=((8, 0.55), 0.4, 0, 34),
        pyramid=((14.55, 2.2), 0.3, -34, 60),
        statue=((8, 9.35), 2.1, 0, -14),
    ).items():
        x, y, _ = pj(np.array([*q, z]))
        t = n
        wd = c.text(-999, -999, t, 28, INK, True)
        X0 = 2012 + x[0] + dx - wd / 2
        Y0 = 122 + y[0] + dy
        c.rrect(X0 - 9, Y0 - 25, wd + 18, 35, 9, fill=INK, a=0.88)
        c.text(X0, Y0, t, 28, WHITE, True)
    save('C4_part1_topic1_five.png', c)

# FIGURE C4_part1_topic1_words.png
#        C4.1, "A map that knows words" | boxes, percentages and counts are an example, no detector was run
#        only this one: python3 C4/C4_part1_pictures_map_types.py sem
if do('sem'):
    from C4_shared_museum_scene import Mus

    W, H = 1500, 860
    M = Mus(860, H, 46, 2)
    a = M.cam((3.9, 2.9, 2.05), 1.45, -0.05).rgb()
    K = Pj((3.9, 2.9, 1.45), (3.9 + c_(2.05), 2.9 + s_(2.05), 1.45 + math.tan(-0.05)), 46, 860, H)
    c = Cv(W, H)
    q = c.arr()
    q[:, :860] = a
    c = from_arr(q)

    def boxl(p0, p1, t, col):
        Q = np.array([(x, y, z) for x in (p0[0], p1[0]) for y in (p0[1], p1[1]) for z in (p0[2], p1[2])])
        x, y, _ = K(Q)
        x0, x1, y0, y1 = max(6, x.min()), min(854, x.max()), max(6, y.min()), min(H - 6, y.max())
        c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, 6, close=True)
        wd = c.text(-999, -999, t, 32, INK, True)
        x0 = min(x0, 850 - wd - 24)
        c.rrect(x0, max(0, y0 - 2), wd + 24, 44, 8, fill=col)
        c.text(x0 + 12, max(0, y0 - 2) + 32, t, 32, WHITE, True)

    boxl((0.65, 4.8, 0), (1.45, 8.0, 2.75), 'dinosaur  97%', GRN)
    boxl((2.3, 9.93, 1.03), (3.3, 9.99, 1.87), 'painting  88%', THINK)
    N = {
        'Museum': (1180, 80, INK),
        'Hall 1': (1030, 250, SENSE),
        'Hall 2': (1340, 250, SENSE),
        'dinosaur': (950, 430, GRN),
        'painting': (1140, 430, THINK),
        'rocket': (1340, 430, ACT),
    }
    for a_, b_ in (('Museum', 'Hall 1'), ('Museum', 'Hall 2'), ('Hall 1', 'dinosaur'), ('Hall 1', 'painting'), ('Hall 2', 'rocket')):
        c.line([N[a_][:2], N[b_][:2]], LINE, 5)
    c.line([(1140, 262), (1230, 262)], LINE, 5, dash=[3, 12])
    for n, (x, y, co) in N.items():
        wd = c.text(-999, -999, n, 36, INK, True)
        c.rrect(x - wd / 2 - 20, y - 34, wd + 40, 62, 14, fill=co)
        c.text(x, y + 9, n, 36, WHITE, True, 'c')
    F_ = [('position', '(1.0, 6.4) m'), ('size', '0.8 × 3.2 × 2.8 m'), ('seen', '214 times'), ('score', '97%')]
    c.rrect(890, 520, 580, 300, 18, fill=LT)
    c.text(916, 570, 'The entry “dinosaur”', 36, INK, True)
    for i, (u, v_) in enumerate(F_):
        c.text(916, 628 + 50 * i, u, 35, GRY)
        c.text(1070, 628 + 50 * i, v_, 35, INK, True)
    save('C4_part1_topic1_words.png', c)
