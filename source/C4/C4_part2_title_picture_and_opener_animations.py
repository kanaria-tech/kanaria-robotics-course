import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2
from C4_part1_pictures_map_types import Pj, fpoly, COL
from C4_part1_title_picture_and_opener_animations import dark, glow, fan, TEAL, VIO, ORA, AM

do = do_(sys.argv[1:])
S = 760

# FIGURE C4_part2_topic5_opener.gif
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py o5
if do('o5'):
    Z = np.load('/tmp/robotics/C4/cloud.npz')
    P, L = Z['P'], Z['L']
    r = np.random.default_rng(0)
    T = path()
    k = np.where((L >= 2) & (P[:, 2] < 2.7))[0]
    k = k[r.permutation(len(k))[:1500]]
    w = np.where((L == 1) & (P[:, 2] > 1.0) & (P[:, 2] < 1.9) & (P[:, 1] > 0.2))[0]
    pc = (
        [(x, 10, 1.45) for x in (2.8, 6.6, 9.5, 12.6)]
        + [(x, 3.6, 1.45) for x in (6.2, 8.1, 9.8)]
        + [(0, y, 1.45) for y in (3.6, 8.9)]
        + [(16, y, 1.45) for y in (3.9, 6.9)]
    )
    w = w[(np.min([np.linalg.norm(P[w] - q, axis=1) for q in pc], 0) < 0.55)]
    w = w[r.permutation(len(w))[:900]]
    Q = np.vstack([P[k], P[w]])
    C_ = np.vstack([COL[L[k]] * 1.25, np.tile([150, 220, 225], (len(w), 1))])
    C_ = np.clip(C_, 0, 255)
    N = 60
    fr = []
    edges = [
        ((0, 0), (16, 0)),
        ((16, 0), (16, 10)),
        ((16, 10), (0, 10)),
        ((0, 10), (0, 0)),
        ((5, 3.6), (11, 3.6)),
        ((11, 3.6), (11, 6.4)),
        ((11, 6.4), (5, 6.4)),
        ((5, 6.4), (5, 3.6)),
    ]
    for i in range(N):
        u = 2 * pi * i / N
        az = -pi / 2 + 0.35 * s_(u)
        e = (8 + 17 * c_(az), 5 + 17 * s_(az), 13.5)
        pj = Pj(e, (8, 4.8, 0.4), 46, S, S)
        c = dark()
        for a, b in edges:
            x, y, _ = pj(np.array([(*a, 0.0), (*b, 0.0)]))
            c.line(list(zip(x, y)), (0.30, 0.42, 0.50), 2)
        p = T[int(i / N * (len(T) - 1))]
        o = np.array([p[0], p[1], 1.0])
        d = Q - o
        D = np.linalg.norm(d, axis=1)
        an = (np.arctan2(d[:, 1], d[:, 0]) - p[2] + pi) % (2 * pi) - pi
        vis = (np.abs(an) < 0.62) & (D < 6.5)
        x, y, z = pj(Q)
        for j in np.where(vis)[0][::9]:
            a, b, _ = pj(np.vstack([o, Q[j]]))
            c.line(list(zip(a, b)), AM, 1.2, 0.33)
        for j in range(len(Q)):
            c.circ(x[j], y[j], 3.1 if vis[j] else 1.9, fill=(1, 0.86, 0.5) if vis[j] else tuple(C_[j] / 255), a=1 if vis[j] else 0.75)
        f = [
            o + np.array([c_(p[2]) * 0.9 - s_(p[2]) * sx * 0.62, s_(p[2]) * 0.9 + c_(p[2]) * sx * 0.62, sz * 0.42])
            for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ]
        a, b, _ = pj(np.vstack([o] + f))
        q = list(zip(a, b))
        [c.line([q[0], q[m]], WHITE, 3) for m in (1, 2, 3, 4)]
        c.line([q[1], q[2], q[3], q[4]], WHITE, 3, close=True)
        tr = T[: int(i / N * (len(T) - 1)) + 1 : 3]
        a, b, _ = pj(np.column_stack([tr[:, 0], tr[:, 1], np.full(len(tr), 1.0)]))
        c.line(list(zip(a, b)), ORA, 4, 0.9) if len(tr) > 1 else None
        fr.append(c.arr())
    fr = fr[24:] + fr[:24]
    write_gif(fr, GIF + 'C4_part2_topic5_opener.gif', 12, 96, dither='none')

# FIGURE C4_part2_topic6_opener.gif
#        C4, part 2 | topic C4.6 LiDAR and LiDAR-inertial odometry
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py o6
if do('o6'):
    Z = np.load('/tmp/robotics/C4/cloud.npz')
    P, L, O, K = Z['P'], Z['L'], Z['O'], Z['K']
    s0 = 8
    k = (O == s0) | (O == s0 + 1)
    p = K[s0]
    k = O == s0
    Q = P[k]
    o = np.array([p[0], p[1], 0.55])
    an = np.arctan2(Q[:, 1] - o[1], Q[:, 0] - o[0])
    D = np.linalg.norm(Q - o, axis=1)
    from matplotlib import colormaps

    cm = colormaps['turbo'](1 - np.clip(D / 7.5, 0, 1) * 0.85)[:, :3] * 255
    k2 = ~((Q[:, 1] < 0.2) & (Q[:, 2] > 0.6))
    Q, an, cm = Q[k2], an[k2], cm[k2]
    N = 60
    fr = []
    c0 = (Q[:, 0].mean(), Q[:, 1].mean())
    for i in range(N):
        a0 = -pi + 2 * pi * i / N
        age = ((a0 - an) % (2 * pi)) / (2 * pi)
        az = -pi / 2 + 0.12 * s_(2 * pi * i / N)
        e = (p[0] - 0.6 + 9.5 * c_(az), p[1] + 0.6 + 9.5 * s_(az), 8.4)
        pj = Pj(e, (p[0] - 0.6, p[1] + 0.6, 0.3), 48, S, S)
        a = np.empty((S, S, 3), np.uint8)
        a[:] = DKB
        w = np.clip(1 - age * 0.86, 0, 1)[:, None] ** 1.3
        col = (np.array(DKB) * (1 - w) + cm * w).astype(np.uint8)
        a = pj.dots(a, Q, col, 0.018)
        c = from_arr(a)
        x, y, _ = pj(np.array([o, o + [7 * c_(a0), 7 * s_(a0), -0.0], o + [7 * c_(a0 - 0.10), 7 * s_(a0 - 0.10), 0]]))
        fpoly(c, list(zip(x, y)), (1, 0.55, 0.35), 0.28)
        glow(c, x[0], y[0], 11, (1, 1, 1))
        c.circ(x[0], y[0], 8, fill=ORA)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic6_opener.gif', 14, 128, dither='none')

# FIGURE C4_part2_topic7_blobs.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
# FIGURE C4_part2_topic7_cubes.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
# FIGURE C4_part2_topic7_free_space.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
# FIGURE C4_part2_topic7_opener.gif
#        C4, part 2 | topic C4.7 Dense and neural maps
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py o7
if do('o7'):
    from C4_part2_dense_maps_tsdf_and_splatting import gsread

    R = gsread()
    p = R[-1][3].copy()
    k = p[:, 0] < 168
    p = p[k]
    N = 44
    fr = []
    m = S / 158.0

    def ren(q):
        C2 = np.zeros((S, S, 3), np.float32)
        T_ = np.ones((S, S), np.float32)
        for g in q:
            x0, y0 = (g[0] - 2) * m, (g[1] + 4) * m
            sx, sy = math.exp(g[2]) * m, math.exp(g[3]) * m
            s = 2.6 * max(sx, sy)
            a0, a1, b0, b1 = max(0, int(x0 - s)), min(S, int(x0 + s) + 1), max(0, int(y0 - s)), min(S, int(y0 + s) + 1)
            if a1 <= a0 or b1 <= b0:
                continue
            X, Y = np.meshgrid(np.arange(a0, a1) - x0, np.arange(b0, b1) - y0)
            c, z = math.cos(g[4]), math.sin(g[4])
            e = (c * X + z * Y) / sx
            f = (-z * X + c * Y) / sy
            w = np.exp(-0.5 * (e * e + f * f)) / (1 + math.exp(-g[8]))
            t = T_[b0:b1, a0:a1]
            C2[b0:b1, a0:a1] += (t * w)[..., None] * np.clip(g[5:8], 0, 1)
            T_[b0:b1, a0:a1] = t * (1 - w)
        im = C2 * 255 * 0.9 + T_[..., None] * np.array(DKB)
        u = np.minimum(np.arange(S), np.arange(S)[::-1])
        u = np.clip(u / 70.0, 0, 1)
        v = np.minimum.outer(u, u)[..., None]
        return np.clip(im * v + np.array(DKB) * (1 - v), 0, 255).astype(np.uint8)

    H = []
    for i in range(N // 2 + 1):
        f = 0.5 - 0.5 * c_(pi * i / (N // 2))
        q = p.copy()
        q[:, 2:4] += math.log(0.16 + 0.84 * f)
        H.append(ren(q))
    fr = H[::-1] + H[1:-1]
    fr = [cv2.resize(f_, (600, 600), interpolation=cv2.INTER_AREA) for f_ in fr]
    write_gif(fr, GIF + 'C4_part2_topic7_opener.gif', 12, 96, dither='none')

# FIGURE C4_part2_topic8_opener.gif
#        C4, part 2 | topic C4.8 Navigating by language and meaning
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py o8
if do('o8'):
    import C4_part1_animations_localisation as PB

    G = PB.true_grid(0.05)
    V = View(16, 230, S - 32, (-0.3, -0.3, 16.3, 10.3))
    base = dark().arr()
    V.paste(base, G, unk=DKB, free=(52, 70, 86), occ=(110, 150, 165))
    occ = G.L > 0
    v, _ = PB.costs(occ, 0.05, 0.25, 0.9, 3.0)
    ij = lambda p: (int((p[0] - G.b[0]) / 0.05), int((p[1] - G.b[1]) / 0.05))
    pt = PB.plan(v, ij((13.2, 4.0)), ij((2.5, 6.6)))
    W_ = [(G.b[0] + (a + 0.5) * 0.05, G.b[1] + (b + 0.5) * 0.05) for a, b in pt]
    W_ = [tuple(np.mean(W_[max(0, i - 8) : i + 9], 0)) for i in range(len(W_))]
    print(len(W_))
    txt = 'bring me to the dinosaur'
    fr = []
    N1, N2, N3 = 16, 34, 12

    def f(n, g_, t):
        c = from_arr(base.copy())
        c.rrect(40, 70, S - 80, 92, 30, fill=(0.16, 0.22, 0.28), stroke=VIO, lw=4)
        c.text(76, 130, txt[:n] + ('|' if n < len(txt) else ''), 44, WHITE, True)
        if g_ > 0:
            x, y = V((1.05, 6.6))
            [c.circ(x, y, (30 + 26 * q + 8 * s_(t * 0.6)) * g_, stroke=AM, w=4, a=0.9 - 0.25 * q) for q in range(3)]
            c.text(x + 62, y - 74, 'dinosaur', 34, AM, True)
        k = int(t / N2 * (len(W_) - 1)) if t >= 0 else 0
        k = min(k, len(W_) - 1)
        if g_ >= 1:
            c.line([V(q) for q in W_], TEAL, 5, 0.8, dash=[4, 12])
        if k > 0:
            c.line([V(q) for q in W_[: k + 1]], ORA, 7)
        q = W_[k]
        q2 = W_[min(k + 4, len(W_) - 1)]
        bot(c, V, (q[0], q[1], math.atan2(q2[1] - q[1], q2[0] - q[0]) if k < len(W_) - 4 else pi), 0.34, 1, (1, 1, 1))
        return c.arr()

    fr = (
        [f(int((i + 1) / N1 * len(txt)), 0, -1) for i in range(N1)]
        + [f(99, (i + 1) / 6, -1) for i in range(6)]
        + [f(99, 1, i) for i in range(N2 + 1)]
        + [f(99, 1, N2 + i) for i in range(N3)]
    )
    fr = fr[44:] + fr[:44]
    write_gif(fr, GIF + 'C4_part2_topic8_opener.gif', 12, 96, dither='none')

# FIGURE C4_part2_topic9_opener.gif
#        C4, part 2 | topic C4.9 Measuring SLAM quality
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py o9
if do('o9'):
    import C4_part1_animations_localisation as PB

    T = path()
    O = odometry(T, scale=1.01, bias=math.radians(0.55))
    n = len(T)
    V = View(-10, 120, 780, (-1.0, -2.6, 17.2, 11.6))
    idx = np.linspace(0, n - 1, 110).astype(int)
    N = 64
    fr = []
    for i in range(N):
        c = dark()
        [c.line([V((x, -3)), V((x, 12))], (0.30, 0.42, 0.50), 1.5, 0.35) for x in range(-1, 19, 1)]
        [c.line([V((-1, y)), V((18, y))], (0.30, 0.42, 0.50), 1.5, 0.35) for y in range(-3, 13, 1)]
        m = min(1, (i + 1) / 46)
        k = max(2, int(m * len(idx)))
        A = [V(T[j]) for j in idx[:k]]
        B = [V(O[j]) for j in idx[:k]]
        al = 1 if i < 56 else 1 - (i - 55) / 9
        c.line(A, TEAL, 6, al)
        c.line(B, ORA, 6, al)
        [c.line([a, b], AM, 3, 0.8 * al) for a, b in list(zip(A, B))[::4]]
        glow(c, *A[-1], 11, TEAL, al)
        glow(c, *B[-1], 11, ORA, al)
        e = np.hypot(*(T[idx[k - 1]] - O[idx[k - 1]])[:2])
        x, y = B[-1]
        c.text(S / 2, 96, f'{e:.2f} m', 62, AM, True, 'c', al)
        fr.append(c.arr())
    fr = fr[50:] + fr[:50]
    write_gif(fr, GIF + 'C4_part2_topic9_opener.gif', 14, 64, dither='none')

# FIGURE C4_part2_title_picture.jpg
#        C4, part 2 | Title picture
#        only this one: python3 C4/C4_part2_title_picture_and_opener_animations.py hero
if do('hero'):
    from C4_shared_museum_scene import *

    W_, H_ = 2000, 1125
    r = np.random.default_rng(1)
    M = Mus(W_, H_, 50, 1)
    eye = np.array([5.9, 2.6, 1.5])
    M.look(eye, np.array([4.6, 5.1, 1.45]))
    M = M
    M.look(np.array([5.2, 3.1, 1.35]), np.array([1.55, 6.75, 1.50]))
    a = M.rgb((205, 218, 226)).astype(np.float32)
    d = M.depth()
    print(a.shape, d.shape)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    bg = (
        np.array([15, 23, 31.0])
        + (np.array([34, 50, 64.0]) - np.array([15, 23, 31.0])) * np.clip(1 - np.hypot((xx - 1330) / 1150, (yy - 640) / 760), 0, 1)[..., None]
    )
    sh = 430
    a = np.roll(a, sh, 1)
    g_ = a.mean(-1, keepdims=True)
    a = a * 0.80 + (a - g_) * 0.45
    a = np.clip(a * (0.62 + 0.34 * np.clip(1 - np.hypot((xx - 1400) / 900, (yy - 560) / 800), 0, 1)[..., None] * 1.2), 0, 255)
    im = bg.copy()
    lay = bg.copy()
    al = np.zeros((H_, W_), np.float32)
    # sparse dots grow denser to the right
    n = 95000
    X = (r.uniform(size=n) ** 0.62 * (W_ - 900) + 900).astype(int)
    Y = r.integers(0, H_, n)
    den = np.clip((X - 920) / 470.0, 0, 1) ** 1.5
    k = r.uniform(size=n) < den * 1.0 + 0.02
    X, Y = X[k], Y[k]
    R_ = np.clip(5.2 - (X - 920) / 270.0, 1.6, 5)
    c = from_arr(bg.astype(np.uint8))
    for x, y, q in zip(X, Y, R_):
        co = a[y, x] / 255
        c.circ(x, y, q, fill=tuple(np.clip(co * 1.05, 0, 1)), a=0.95)
    dots = c.arr().astype(np.float32)
    full = a * 1.0
    w = np.clip((xx - 1300) / 300, 0, 1)[..., None]
    w = w * w * (3 - 2 * w)
    im = dots * (1 - w) + full * w * 0.93 + bg * w * 0.07
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    cv2.imwrite('/tmp/robotics/C4/hb_raw.png', c.arr()[..., ::-1])

    def tag(x, y, t, col):
        wd = c.text(-999, -999, t, 40, INK, True)
        c.rrect(x, y, wd + 44, 62, 14, fill=col, a=0.95)
        c.text(x + 22, y + 44, t, 40, WHITE, True)

    import json

    J = json.load(open('/tmp/robotics/C4/hb_tags.json')) if os.path.exists('/tmp/robotics/C4/hb_tags.json') else []
    for x, y, t, co in J:
        tag(x, y, t, dict(g=GRN, t=THINK, a=ACT, s=SENSE)[co])
    out = c.arr()
    cv2.imwrite(AS + 'C4_part2_title_picture.jpg', out[..., ::-1], [1, 92])
    cv2.imwrite('/tmp/robotics/C4/h2.jpg', cv2.resize(out[..., ::-1], (1000, 562)))
