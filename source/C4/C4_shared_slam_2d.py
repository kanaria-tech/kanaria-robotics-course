"""2D museum, laser robot, odometry, ICP, occupancy grid, pose graph (SE2). Everything in metres and radians."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math

pi = math.pi


def wrap(a):
    return (a + pi) % (2 * pi) - pi


def poly(cx, cy, r, n=12, a0=0):
    a = a0 + np.arange(n) * 2 * pi / n
    p = np.stack([cx + r * np.cos(a), cy + r * np.sin(a)], 1)
    return [(tuple(p[i]), tuple(p[(i + 1) % n])) for i in range(n)]


def rect(x0, y0, x1, y1):
    return [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]


def rbox(cx, cy, w, h, a):
    c, s = math.cos(a), math.sin(a)
    q = [(cx + c * x - s * y, cy + s * x + c * y) for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    return [(q[i], q[(i + 1) % 4]) for i in range(4)]


W, H = 16.0, 10.0
WALLS = rect(0, 0, W, H) + rect(5, 3.6, 11, 6.4)
STUBS = (
    rect(4.92, 0, 5.08, 0.9)
    + rect(4.92, 2.7, 5.08, 3.6)
    + rect(10.92, 0, 11.08, 0.9)
    + rect(10.92, 2.7, 11.08, 3.6)
    + rect(4.92, 6.4, 5.08, 7.3)
    + rect(4.92, 9.1, 5.08, 10)
    + rect(10.92, 6.4, 11.08, 7.3)
    + rect(10.92, 9.1, 11.08, 10)
)
EXH = dict(
    dinosaur=rbox(1.05, 6.6, 1.0, 3.0, 0),
    globe=poly(1.2, 1.2, 0.6),
    rocket=poly(14.6, 8.6, 0.55),
    vase=poly(8.0, 0.55, 0.3, 8),
    pyramid=rbox(14.55, 2.2, 1.6, 1.6, 0.6),
    statue=rbox(8.0, 9.35, 0.7, 0.7, 0.3),
    bench=rbox(14.9, 5.4, 0.5, 1.6, 0),
)
CENTER = dict(dinosaur=(1.05, 6.6), globe=(1.2, 1.2), rocket=(14.6, 8.6), vase=(8, 0.55), pyramid=(14.55, 2.2), statue=(8, 9.35), bench=(14.9, 5.4))
SEG = WALLS + STUBS + sum(EXH.values(), [])


def arr(seg):
    a = np.array(seg, float)
    return a[:, 0], a[:, 1] - a[:, 0]


PA, PD = arr(SEG)


def cast(p, ang, seg=None, rmax=12.0):
    A, D = (PA, PD) if seg is None else arr(seg)
    th = p[2] + ang
    u = np.stack([np.cos(th), np.sin(th)], 1)
    o = np.array(p[:2])
    q = A - o
    den = u[:, 0:1] * D[None, :, 1] - u[:, 1:2] * D[None, :, 0]
    den = np.where(np.abs(den) < 1e-12, 1e-12, den)
    t = (q[None, :, 0] * D[None, :, 1] - q[None, :, 1] * D[None, :, 0]) / den
    s = (q[None, :, 0] * u[:, 1:2] - q[None, :, 1] * u[:, 0:1]) / den
    t = np.where((s >= 0) & (s <= 1) & (t > 1e-6), t, np.inf)
    r = t.min(1)
    return np.where(r > rmax, np.nan, r)


LOOP = [(2.6, 1.9), (8, 1.8), (12.7, 1.9), (12.9, 5), (12.6, 8.2), (8, 8.1), (2.9, 8.2), (2.7, 5), (2.6, 1.9)]


def path(way=LOOP, v=0.5, dt=0.1, r=0.7, extra=0):
    """rounded path at constant speed -> poses [n,3]"""
    P = [np.array(way[0], float)]
    pts = [P[0]]
    for i in range(1, len(way) - 1):
        a, b, c = map(np.array, (way[i - 1], way[i], way[i + 1]))
        a, b, c = a.astype(float), b.astype(float), c.astype(float)
        u = (a - b) / np.linalg.norm(a - b)
        w = (c - b) / np.linalg.norm(c - b)
        p0, p1 = b + u * r, b + w * r
        for t in np.linspace(0, 1, 16):
            pts.append((1 - t) ** 2 * p0 + 2 * t * (1 - t) * b + t * t * p1)
    pts.append(np.array(way[-1], float))
    pts = np.array(pts)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    q = np.arange(0, s[-1], v * dt)
    X = np.interp(q, s, pts[:, 0])
    Y = np.interp(q, s, pts[:, 1])
    th = np.unwrap(np.arctan2(np.gradient(Y), np.gradient(X)))
    k = np.ones(9) / 9
    th = np.convolve(np.pad(th, 4, 'edge'), k, 'valid')
    return np.stack([X, Y, th], 1)


def comp(a, b):
    c, s = math.cos(a[2]), math.sin(a[2])
    return np.array([a[0] + c * b[0] - s * b[1], a[1] + s * b[0] + c * b[1], a[2] + b[2]])


def rel(a, b):
    c, s = math.cos(a[2]), math.sin(a[2])
    d = b[0] - a[0], b[1] - a[1]
    return np.array([c * d[0] + s * d[1], -s * d[0] + c * d[1], wrap(b[2] - a[2])])


def odometry(T, scale=1.015, bias=math.radians(0.45), ns=0.01, nt=0.004, seed=1):
    """bias: rad of false turning for every metre"""
    r = np.random.default_rng(seed)
    O = [T[0].copy()]
    for a, b in zip(T[:-1], T[1:]):
        d = rel(a, b)
        ds = np.hypot(d[0], d[1])
        O.append(comp(O[-1], np.array([d[0] * scale + r.normal() * ns * ds, d[1], d[2] + bias * ds + r.normal() * nt * math.sqrt(ds)])))
    return np.array(O)


def pts(r, ang, p=(0, 0, 0)):
    k = r == r
    a = ang[k] + p[2]
    return np.stack([p[0] + r[k] * np.cos(a), p[1] + r[k] * np.sin(a)], 1)


def icp(src, dst, g=(0, 0, 0), it=25, dmax=0.5, hist=None):
    """pose of src in the frame of dst (point to line with the normals of dst); g = first guess"""
    from scipy.spatial import cKDTree

    p = np.array(g, float)
    K = cKDTree(dst)
    _, nb = K.query(dst, k=5)
    q = dst[nb] - dst[nb].mean(1, keepdims=True)
    C = np.einsum('nij,nik->njk', q, q)
    w, V = np.linalg.eigh(C)
    N = V[:, :, 0]
    for i in range(it):
        c, s = math.cos(p[2]), math.sin(p[2])
        m = src @ np.array([[c, s], [-s, c]]) + p[:2]
        d, j = K.query(m)
        k = d < max(dmax * 0.93**i, 0.12)
        if hist is not None:
            hist.append((p.copy(), float(np.sqrt((d[k] ** 2).mean())) if k.any() else 9))
        if k.sum() < 12:
            break
        n = N[j[k]]
        e = ((m[k] - dst[j[k]]) * n).sum(1)
        lv = m[k] - p[:2]
        Jt = n[:, 0] * (-lv[:, 1]) + n[:, 1] * lv[:, 0]
        Jm = np.column_stack([n, Jt])
        W_ = 1 / (1 + (e / 0.05) ** 2)
        A = (Jm * W_[:, None]).T @ Jm + np.eye(3) * 1e-6
        dx = np.linalg.solve(A, -(Jm * W_[:, None]).T @ e)
        p = p + dx
        if np.abs(dx).max() < 1e-5 and hist is None:
            break
    return p


class Grid:
    def __init__(s, cell=0.05, box=(-1.5, -1.5, 17.5, 11.5), hit=0.85, miss=-0.4, lim=4.0):
        s.c = cell
        s.b = box
        s.nx = int(round((box[2] - box[0]) / cell))
        s.ny = int(round((box[3] - box[1]) / cell))
        s.L = np.zeros((s.ny, s.nx), np.float32)
        s.hit, s.miss, s.lim = hit, miss, lim

    def ij(s, p):
        return ((p[..., 0] - s.b[0]) / s.c).astype(int), ((p[..., 1] - s.b[1]) / s.c).astype(int)

    def add(s, p, r, ang, rmax=12.0):
        rr = np.where(r == r, r, rmax)
        st = np.arange(0, 1, s.c * 0.7 / rmax) * rmax
        th = ang + p[2]
        R = np.broadcast_to(st, (len(ang), len(st)))
        k = R < (rr[:, None] - s.c * 0.8)
        x = p[0] + R * np.cos(th)[:, None]
        y = p[1] + R * np.sin(th)[:, None]
        i, j = s.ij(np.stack([x[k], y[k]], -1))
        o = (i >= 0) & (j >= 0) & (i < s.nx) & (j < s.ny)
        m = np.zeros_like(s.L, bool)
        m[j[o], i[o]] = True
        q = pts(r, ang, p)
        i, j = s.ij(q)
        o = (i >= 0) & (j >= 0) & (i < s.nx) & (j < s.ny)
        h = np.zeros_like(m)
        h[j[o], i[o]] = True
        s.L[m & ~h] += s.miss
        s.L[h] += s.hit
        np.clip(s.L, -s.lim, s.lim, s.L)

    def rgb(s, up=1, unk=(214, 220, 226), free=(255, 255, 255), occ=(23, 33, 43)):
        a = np.empty(s.L.shape + (3,), np.float32)
        L = s.L
        f = np.clip(-L / 1.2, 0, 1)[..., None]
        o = np.clip(L / 1.2, 0, 1)[..., None]
        a[:] = unk
        a = a * (1 - f) + np.array(free) * f
        a = a * (1 - o) + np.array(occ) * o
        a = a[::-1].astype(np.uint8)
        return np.repeat(np.repeat(a, up, 0), up, 1) if up > 1 else a


def optimise(X, E, it=8, hist=None):
    """pose graph: X [n,3] first guess, E list of (i,j,z(3),info(3)). Pose 0 is fixed. Gauss-Newton with sparse solve"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl

    X = X.copy()
    n = len(X)
    for q in range(it):
        I, Jc, V = [], [], []
        b = np.zeros(3 * n)
        chi = 0
        for i, j, z, w in E:
            c, s = math.cos(X[i, 2]), math.sin(X[i, 2])
            d = X[j, :2] - X[i, :2]
            e = np.array([c * d[0] + s * d[1] - z[0], -s * d[0] + c * d[1] - z[1], wrap(X[j, 2] - X[i, 2] - z[2])])
            A = np.array([[-c, -s, -s * d[0] + c * d[1]], [s, -c, -c * d[0] - s * d[1]], [0, 0, -1]])
            B = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1.0]])
            Wm = np.diag(w)
            chi += e @ Wm @ e
            for a, Ja in ((i, A), (j, B)):
                b[3 * a : 3 * a + 3] -= Ja.T @ Wm @ e
                for k, Jk in ((i, A), (j, B)):
                    h = Ja.T @ Wm @ Jk
                    I += [3 * a + u for u in range(3) for _ in range(3)]
                    Jc += [3 * k + v for _ in range(3) for v in range(3)]
                    V += h.ravel().tolist()
        if hist is not None:
            hist.append((X.copy(), chi))
        Hs = sp.csc_matrix((V, (I, Jc)), (3 * n, 3 * n)) + sp.diags(np.r_[np.full(3, 1e9), np.full(3 * n - 3, 1e-9)])
        dx = sl.spsolve(Hs.tocsc(), b)
        X += dx.reshape(-1, 3)
        if np.abs(dx).max() < 1e-6:
            break
    if hist is not None:
        hist.append((X.copy(), 0))
    return X


ANG = np.radians(np.arange(-180, 180, 1.0))


def drive(step=5, noise=0.012, seed=3, way=LOOP, seg=None, ang=ANG):
    """returns keyframe poses (every step*0.05 m) and their scans"""
    T = path(way)
    r = np.random.default_rng(seed)
    K = T[::step]
    S = [cast(p, ang, seg) for p in K]
    S = [s + r.normal(size=len(s)) * noise for s in S]
    return T, K, S


def frontend(K, S, guess, ang=ANG, ref=1, dmax=0.4):
    """scan to scan matching: chain of relative poses. guess = relative poses of the odometry"""
    X = [K[0].copy()]
    Z = []
    for k in range(1, len(K)):
        a = pts(S[k - 1], ang)
        b = pts(S[k], ang)
        z = icp(b, a, guess[k - 1], dmax=dmax)
        Z.append(z)
        X.append(comp(X[-1], z))
    return np.array(X), Z


def ate(X, T, align=True):
    P, Q = X[:, :2], T[:, :2]
    if align:
        a, b = P - P.mean(0), Q - Q.mean(0)
        U, _, Vt = np.linalg.svd(a.T @ b)
        Rm = Vt.T @ np.diag([1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
        P = a @ Rm.T + Q.mean(0)
    d = np.linalg.norm(P - Q, axis=1)
    return float(np.sqrt((d**2).mean())), P
