import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
from C4_part1_pictures_map_types import Pj, COL, fpoly, P as PC, L as LC
import C4_part1_drawing as PB
import C4_part1_particle_filter as PF

do = do_(sys.argv[1:])
S = 760
TEAL = (0.20, 0.80, 0.80)
VIO = (0.62, 0.56, 0.98)
ORA = (1.0, 0.48, 0.27)
AM = (0.98, 0.76, 0.36)


def dark(w=S, h=S):
    return Cv(w, h, DK)


def glow(c, x, y, r, col, a=1):
    [c.circ(x, y, r * k, fill=col, a=a * q) for k, q in ((2.6, 0.12), (1.7, 0.2), (1, 0.95))]


def fan(c, V, p, r, ang, col=ORA, a=0.10, step=3):
    q = [V(p)] + [V((p[0] + min(z, 9) * c_(p[2] + t), p[1] + min(z, 9) * s_(p[2] + t))) for z, t in zip(r[::step], ang[::step]) if z == z]
    fpoly(c, q, col, a)


# FIGURE C4_part1_slide05_topic1_opener.gif
#        opener of C4.1 "One building, five maps"
#        only this one: python3 C4/C4_part1_title_picture_and_opener_animations.py o1
if do('o1'):
    r = np.random.default_rng(0)
    k = np.where((PC[:, 2] < 2.45) & ~((LC == 0) & (r.uniform(size=len(LC)) < 0.75)))[0]
    k = k[~((PC[k, 1] < 0.12) & (PC[k, 2] > 0.25) & (LC[k] == 1))]
    k = r.permutation(k)
    _, ii = np.unique(np.floor(PC[k] / np.where(LC[k] > 1, 0.045, 0.075)[:, None]).astype(int), axis=0, return_index=True)
    k = k[ii]
    print(len(k))
    Q, Lq = PC[k].copy(), LC[k]
    sh = np.where(Lq == 1, 0.45 + 0.6 * np.clip(Q[:, 2] / 2.4, 0, 1), 1)[:, None]
    col = np.array(
        [
            (70, 92, 108),
            (74, 190, 190),
            (70, 205, 125),
            (90, 160, 245),
            (255, 122, 69),
            (255, 95, 70),
            (250, 190, 95),
            (158, 142, 250),
            (230, 150, 80),
            (242, 169, 59),
            (255, 60, 50),
        ],
        float,
    )[Lq]
    col = np.clip(col * sh, 0, 255).astype(np.uint8)
    fr = []
    N = 64
    for i in range(N):
        u = 2 * pi * i / N
        h = 0.5 + 0.5 * c_(u)
        h = ease(np.clip(h * 1.5 - 0.25, 0, 1))
        az = -pi / 2 + 0.55 * s_(u)
        el = 1.42 - 0.86 * h
        D = 19.5
        e = (8 + D * c_(el) * c_(az), 5 + D * c_(el) * s_(az), D * s_(el))
        pj = Pj(e, (8, 4.9, 0.4 * h), 50, S, S)
        a = np.empty((S, S, 3), np.uint8)
        a[:] = DKB
        q = Q.copy()
        q[:, 2] *= h * 1.0 + 0.0
        f = 1.0 if h > 0.02 else 1
        fr.append(pj.dots(a, q, col, 0.028))
    write_gif(fr, GIF + 'C4_part1_slide05_topic1_opener.gif', 14, 96, dither='none')

# FIGURE C4_part1_slide15_topic2_opener.gif
#        C4, part 1, slide 15 "Lost, and drawing a map" | topic C4.2 The SLAM problem
#        only this one: python3 C4/C4_part1_title_picture_and_opener_animations.py o2
if do('o2'):
    n = len(PB.K)
    T, K, S_, O, F, Z = PB.T, PB.K, PB.S, PB.O, PB.F, PB.Z
    ang = PB.ang
    w_ = np.array([1 / 0.05**2, 1 / 0.05**2, 1 / 0.03**2])
    E = [(i, i + 1, Z[i], w_) for i in range(n - 1)]
    b = pts(S_[-1], ang)
    a0 = pts(S_[0], ang)
    zl = icp(b, a0, rel(K[0], K[-1]))
    E.append((0, n - 1, zl, w_ * 4))
    X1 = optimise(F, E)
    V = View(20, 150, S - 40, (-1.2, -2.4, 17.2, 11.8))
    fr = []

    def draw(X, m, al=1.0, edge=0.0):
        c = dark()
        for i in range(0, m, 2):
            q = pts(S_[i], ang, X[i])
            [c.circ(*V(z), 2.2, fill=TEAL, a=0.30 * al) for z in q]
        c.line([V(z) for z in X[: max(2, m)]], AM, 5, al)
        [c.circ(*V(z), 4.5, fill=AM, a=al) for z in X[:m:3]]
        glow(c, *V(X[m - 1]), 11, ORA, al)
        if edge > 0:
            c.line([V(X[0]), V(X[-1])], VIO, 6, edge, dash=[3, 12])
            glow(c, *V(X[0]), 9, VIO, edge)
        return c.arr()

    f1 = [draw(F, m) for m in np.linspace(3, n, 30).astype(int)]
    f2 = [draw(F, n, 1, min(1, (i + 1) / 3)) for i in range(5)]
    f3 = [draw(F + (X1 - F) * ease(i / 9), n, 1, 1) for i in range(1, 10)]
    f4 = [draw(X1, n, 1, max(0, 1 - i / 4)) for i in range(12)]
    f5 = [draw(X1, n, 1 - i / 5) for i in range(1, 5)]
    write_gif(f1 + f2 + f3 + f4 + f5, GIF + 'C4_part1_slide15_topic2_opener.gif', 12, 96, dither='none', hold_first=0)
    fr = f4[-1:] + f5 + f1 + f2 + f3 + f4
    write_gif(fr, GIF + 'C4_part1_slide15_topic2_opener.gif', 12, 96, dither='none')

# FIGURE C4_part1_topic3_opener.gif
#        opener of C4.3 "From the first scan to 'go to the dinosaur'" | the violet points are the guesses of a real particle filter
#        only this one: python3 C4/C4_part1_title_picture_and_opener_animations.py o3
if do('o3'):
    w = PF.World()
    V = View(16, 150, S - 32, (-0.3, -0.3, 16.3, 10.3))
    base = dark().arr()
    V.paste(base, PB.true_grid(0.05), unk=DKB, free=(52, 70, 86), occ=(120, 214, 214))
    A = np.radians(np.arange(-180, 180, 2.0))
    T = path()
    fr = []
    r = np.random.default_rng(5)
    i0 = 0
    P0 = np.stack([T[i0][0] + r.normal(size=300) * 0.6, T[i0][1] + r.normal(size=300) * 0.6, T[i0][2] + r.normal(size=300) * 0.4], 1)

    def cb(k, P, v, p, z):
        c = from_arr(base)
        c.line([V(q) for q in T], AM, 3, 0.45, dash=[3, 10])
        z = cast(p, A, None, 3.5)
        fan(c, V, p, z, A, ORA, 0.20, 1)
        [c.circ(*V(q), 3, fill=ORA) for q in pts(z, A, p)]
        [c.circ(*V(q), 3, fill=VIO, a=0.8) for q in P]
        bot(c, V, p, 0.30, 1, (1, 1, 1))
        fr.append(c.arr())

    P, e, sp, t = PF.run(w, 300, 5, i0=i0, step=8, M=78, P=P0, cb=cb)
    print('opener C4.3:', PF.verdict(e, sp), len(fr), 'pictures')
    write_gif(fr, GIF + 'C4_part1_topic3_opener.gif', 10, 96, dither='none')

# FIGURE C4_part1_slide36_topic4_opener.gif
#        C4, part 1, slide 36 "A landscape of danger" | topic C4.4 Costmaps and obstacle avoidance
#        only this one: python3 C4/C4_part1_title_picture_and_opener_animations.py o4
if do('o4'):
    G = PB.true_grid(0.05)
    cell = 0.2
    B = (4.2, -0.3, 11.8, 4.1)
    nx, ny = int((B[2] - B[0]) / cell), int((B[3] - B[1]) / cell)
    xs = B[0] + np.arange(nx + 1) * cell
    ys = B[1] + np.arange(ny + 1) * cell
    XX, YY = np.meshgrid(xs, ys)
    fine = PB.costs(G.L > 0, 0.05, 0.12, 1.0, 3.2)[0]
    ob = [(6.7, 1.45), (9.5, 2.4)]
    gi = np.clip(((XX - G.b[0]) / 0.05).astype(int), 0, G.nx - 1)
    gj = np.clip(((YY - G.b[1]) / 0.05).astype(int), 0, G.ny - 1)
    Hm = cv2.GaussianBlur(fine, (0, 0), 2.2)[gj, gi]
    for o in ob:
        Hm = np.maximum(Hm, np.exp(-((np.hypot(XX - o[0], YY - o[1]) / 0.52) ** 2)) * 0.95)
    way = np.array([(4.3, 1.85), (5.3, 1.9), (6.4, 2.45), (7.4, 2.35), (8.6, 1.75), (9.7, 1.5), (10.8, 1.85), (11.7, 1.85)])
    from scipy.interpolate import CubicSpline

    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
    cs = CubicSpline(s, way)
    hz = lambda q: float(cv2.remap(Hm.astype(np.float32), np.float32([[(q[0] - xs[0]) / cell]]), np.float32([[(q[1] - ys[0]) / cell]]), cv2.INTER_LINEAR)[0, 0])
    LUT = np.array([(38, 54, 68), (16, 120, 124), (60, 190, 180), (242, 169, 59), (228, 87, 46), (255, 120, 90)], float) / 255
    fr = []
    N = 64
    hs = 1.25
    for i in range(N):
        u = 2 * pi * i / N
        az = -pi / 2 + 0.22 * s_(u)
        e = (8 + 8.2 * c_(az), 1.9 + 8.2 * s_(az), 6.6)
        pj = Pj(e, (8, 1.75, 0.2), 44, S, S)
        c = dark()
        X3 = np.stack([XX, YY, Hm * hs], -1)
        x, y, z = pj(X3.reshape(-1, 3))
        x = x.reshape(XX.shape)
        y = y.reshape(XX.shape)
        z = z.reshape(XX.shape)
        cells = [(z[j, k], j, k) for j in range(ny) for k in range(nx)]
        cells.sort(reverse=True)
        p = cs(s[-1] * i / N)
        pz = pj(np.array([p[0], p[1], hz(p) * hs]))[2][0]
        done = False

        def ball():
            q = pj(np.array([p[0], p[1], hz(p) * hs + 0.16]))
            glow(c, q[0][0], q[1][0], 17, (1, 1, 1))
            c.circ(q[0][0], q[1][0], 12, fill=ORA)

        for d, j, k in cells:
            if not done and d < pz - 0.15:
                ball()
                done = True
            h = (Hm[j, k] + Hm[j + 1, k] + Hm[j, k + 1] + Hm[j + 1, k + 1]) / 4
            t = np.clip(h, 0, 1) * 4.99
            q = int(t)
            col = LUT[q] * (1 - t + q) + LUT[q + 1] * (t - q)
            sh = 1 + 0.5 * (Hm[j, k] - Hm[j, k + 1]) * 1.0
            fpoly(
                c,
                [(x[j, k], y[j, k]), (x[j, k + 1], y[j, k + 1]), (x[j + 1, k + 1], y[j + 1, k + 1]), (x[j + 1, k], y[j + 1, k])],
                tuple(np.clip(col * np.clip(sh, 0.75, 1.2), 0, 1)),
            )
            c.line([(x[j, k], y[j, k]), (x[j, k + 1], y[j, k + 1])], DK, 1, 0.35)
            c.line([(x[j, k], y[j, k]), (x[j + 1, k], y[j + 1, k])], DK, 1, 0.35)
        if not done:
            ball()
        fr.append(c.arr())
    fr = fr[int(0.7 * N) :] + fr[: int(0.7 * N)]
    write_gif(fr, GIF + 'C4_part1_slide36_topic4_opener.gif', 12, 96, dither='none')

# FIGURE C4_part1_title_picture.jpg
#        C4, part 1, slide 1 "A map from nothing" | Title picture
#        only this one: python3 C4/C4_part1_title_picture_and_opener_animations.py hero
if do('hero'):
    W_, H_ = 2000, 1125
    r = np.random.default_rng(0)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    c0 = np.array([13, 20, 28.0])
    c1 = np.array([32, 48, 62.0])
    dd = np.clip(1 - np.hypot((xx - 1330) / 1150, (yy - 640) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dd
    pj = Pj((18.6, -4.6, 8.2), (9.2, 5.0, 0.3), 44, W_, H_)
    pj.r0 = 0
    pj2 = lambda Q: (pj(Q)[0] + 330, pj(Q)[1] + 20, pj(Q)[2])
    keep = PC[:, 2] < 2.45
    Q, Lq = PC[keep], LC[keep]
    hide = ((Q[:, 1] < 0.12) & (Q[:, 2] > 0.35) & (Lq == 1)) | ((Q[:, 0] > 15.85) & (Q[:, 2] > 0.35) & (Lq == 1))
    Q, Lq = Q[~hide], Lq[~hide]
    k = r.permutation(len(Q))[:330000]
    Q, Lq = Q[k], Lq[k]
    col = np.array(
        [
            (52, 74, 92),
            (38, 150, 154),
            (70, 215, 130),
            (90, 165, 250),
            (255, 122, 69),
            (255, 95, 70),
            (250, 195, 100),
            (165, 148, 255),
            (236, 160, 90),
            (242, 169, 59),
            (255, 70, 55),
        ],
        float,
    )[Lq]
    hh = np.clip(Q[:, 2] / 2.4, 0, 1)[:, None]
    w = (Lq == 1)[:, None]
    col = np.where(w, col * (0.62 + 0.55 * hh) + np.array([30, 10, 60]) * hh, col)
    un = np.clip((Q[:, 0] - 1.2) / 4.2, 0, 1) * 1.0
    kp = r.uniform(size=len(Q)) < un**1.2
    Q, col = Q[kp], col[kp]
    x, y, z = pj2(Q)
    o = np.argsort(-z)
    lay = np.zeros((H_, W_, 3), np.float32)
    al = np.zeros((H_, W_), np.float32)
    R = np.clip(pj.k * 0.0075 / z, 0.6, 3)
    for i in o:
        a, b = int(x[i]), int(y[i])
        q = 1 if R[i] > 1.1 else 0
        if 2 <= a < W_ - 3 and 2 <= b < H_ - 3:
            lay[b - q : b + q + 1, a - q : a + q + 1] = col[i]
            al[b - q : b + q + 1, a - q : a + q + 1] = 1
    im = bg * (1 - al[..., None]) + lay * al[..., None]
    gl = cv2.GaussianBlur(lay * al[..., None], (0, 0), 9) * 0.55
    im = np.clip(im + gl, 0, 255).astype(np.uint8)
    c = from_arr(im)
    p = (8.6, 1.95, 0.12)
    A = np.radians(np.arange(-180, 180, 1.0))
    z = cast(p, A)
    f = lambda q, h=0.32: tuple(v[0] for v in pj2(np.array([q[0], q[1], h]))[:2])
    E_ = pts(z, A, p)
    fpoly(c, [f(q) for q in E_], ORA, 0.13)
    [c.line([f(p), f(q)], ORA, 1.6, 0.45) for q in E_[::6]]
    [c.circ(*f(q), 3.4, fill=(1, 0.72, 0.45)) for q in E_]
    from C4_shared_museum_scene import *

    im = c.arr()
    # small robot: body, dome
    for hz, rad, co in (
        (0.05, 0.30, (0.10, 0.13, 0.17)),
        (0.14, 0.30, (0.85, 0.88, 0.90)),
        (0.24, 0.27, (0.94, 0.95, 0.96)),
        (0.30, 0.13, (0.10, 0.13, 0.17)),
        (0.36, 0.13, (1.0, 0.48, 0.27)),
    ):
        q = [tuple(v[0] for v in pj2(np.array([p[0] + rad * c_(t), p[1] + rad * s_(t), hz]))[:2]) for t in np.linspace(0, 2 * pi, 40)]
        fpoly(c, q, co)
    T = path()
    tr = [f(q, 0.03) for q in T[430:]] if 0 else [f(q, 0.03) for q in T[: int(0.19 * len(T))]]
    c.line(tr, AM, 5, 0.9)
    out = c.arr().astype(np.float32)
    ramp = np.clip((xx - 760) / 360, 0, 1)[..., None]
    out = bg * (1 - ramp) + out * ramp
    cv2.imwrite(AS + 'C4_part1_title_picture.jpg', np.clip(out, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])
    cv2.imwrite('/tmp/robotics/C4/h1.jpg', cv2.resize(np.clip(out, 0, 255).astype(np.uint8)[..., ::-1], (1000, 562)))
