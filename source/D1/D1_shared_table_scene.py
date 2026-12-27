import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

CA = GT.mjGEOM_CAPSULE
OBJ = {}  # name -> body id


def cupm(sp, name, s=1.0):
    m = cup_mesh()
    m = m.copy()
    m.apply_scale(s)
    mesh(sp, name, m)


def breakfast(sp, glass=False, extra=True):
    """table top at z=0, 0.9 x 0.7 m, objects as named bodies. x right, y away from the camera"""
    b = sp.worldbody
    g(b, BX, [0.48, 0.36, 0.02], (0, 0.02, -0.02), (0.66, 0.49, 0.33, 1))
    g(b, BX, [3, 3, 0.02], (0, 0, -0.80), (0.55, 0.58, 0.62, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            g(b, BX, [0.025, 0.025, 0.36], (sx * 0.44, 0.02 + sy * 0.32, -0.40), (0.52, 0.38, 0.26, 1))

    def body(n, p, a=0):
        x = sp.worldbody.add_body(name=n, pos=p, quat=quat(rz(a)))
        return x

    cupm(sp, 'cupr', 1.0)
    m = body('mug', (0.06, -0.10, 0), -0.9)
    g(m, meshname='cupr', rgba=(0.86, 0.20, 0.16, 1))
    m = body('mug2', (-0.12, 0.17, 0), 2.3)
    g(m, meshname='cupr', rgba=(0.93, 0.94, 0.95, 1))
    m = body('cereal', (-0.27, 0.08, 0), 0.35)
    g(m, BX, [0.08, 0.028, 0.125], (0, 0, 0.125), (0.10, 0.50, 0.62, 1))
    g(m, BX, [0.0802, 0.0282, 0.035], (0, 0, 0.16), (0.95, 0.70, 0.25, 1))
    m = body('can', (0.22, 0.12, 0))
    g(m, CY, [0.033, 0.06, 0], (0, 0, 0.06), (0.25, 0.55, 0.32, 1))
    g(m, CY, [0.0333, 0.022, 0], (0, 0, 0.06), (0.93, 0.93, 0.90, 1))
    m = body('orange', (-0.15, -0.14, 0))
    g(m, SP, [0.036, 0, 0], (0, 0, 0.036), (0.96, 0.56, 0.12, 1))
    m = body('banana', (0.27, -0.09, 0), 0.5)
    P_ = [(0.085 * c_(a), 0.085 * s_(a) - 0.07, 0.018) for a in np.linspace(0.45, pi - 0.45, 7)]
    for p, q in zip(P_[:-1], P_[1:]):
        p, q = np.array(p), np.array(q)
        d = q - p
        L = np.linalg.norm(d)
        z = d / L
        x = np.cross([0, 0, 1.0], z)
        x /= np.linalg.norm(x)
        M = np.stack([x, np.cross(z, x), z], 1)
        g(m, CA, [0.0165, L / 2, 0], tuple((p + q) / 2), (0.95, 0.82, 0.22, 1), quat(M))
    if extra:
        m = body('sugar', (0.02, 0.12, 0), -0.25)
        g(m, BX, [0.035, 0.025, 0.03], (0, 0, 0.03), (0.40, 0.36, 0.75, 1))
    return sp


NAMES = ['mug', 'mug2', 'cereal', 'can', 'orange', 'banana', 'sugar']
PALC = {
    'mug': (228, 87, 46),
    'mug2': (91, 81, 184),
    'cereal': (11, 138, 143),
    'can': (46, 158, 91),
    'orange': (242, 169, 59),
    'banana': (194, 64, 122),
    'sugar': (46, 112, 219),
}


class Scene:
    def __init__(s, w=640, h=480, fovy=44, ss=1, spec=None, amb=0.30, **k):
        s.sp = spec or breakfast(mujoco.MjSpec(), **k)
        s.sp.visual.map.znear = 0.02
        s.sp.visual.map.zfar = 30
        s.R = Robot(spec=s.sp, w=w, h=h, ss=ss, fovy=fovy, amb=amb)
        s.m, s.d = s.R.m, s.R.d
        s.w, s.h, s.fovy, s.ss = w, h, fovy, ss

    def look(s, eye, tgt):
        v = np.array(tgt, float) - eye
        D = np.linalg.norm(v)
        a, e = math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D))
        s.R.view(tgt, D, a, e)
        s.P = Cam(tgt, D, a, e, s.fovy, s.w, s.h)
        s.eye = np.array(eye, float)
        return s

    def rgb(s, bg=(200, 215, 225)):
        return over(s.R.frame(), bg)

    def raw(s):
        """depth (h,w) in metres along the axis, body id per pixel, rgb; all at ss=1 resolution"""
        r = s.R.r
        mujoco.mj_forward(s.m, s.d)
        r.enable_depth_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        z = r.render().copy()
        r.disable_depth_rendering()
        r.enable_segmentation_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        q = r.render()
        r.disable_segmentation_rendering()
        gid = np.where(q[..., 1] == int(mujoco.mjtObj.mjOBJ_GEOM), q[..., 0], -1)
        bid = np.where(gid >= 0, s.m.geom_bodyid[np.maximum(gid, 0)], -1)
        r.update_scene(s.d, s.R.cam, s.R.opt)
        im = r.render().copy()
        k = s.ss
        return z[::k, ::k], bid[::k, ::k], im[::k, ::k]

    def cloud(s, noise=0.0015, seed=0, step=1, shadow=True):
        z, bid, im = s.raw()
        r = np.random.default_rng(seed)
        h, w = z.shape
        f = h / 2 / math.tan(math.radians(s.fovy / 2))
        v, u = np.mgrid[0:h:step, 0:w:step]
        Z = z[::step, ::step]
        Z = Z + r.normal(size=Z.shape) * noise * Z**2
        X = (u + 0.5 - w / 2) / f * Z
        Y = (v + 0.5 - h / 2) / f * Z
        P = s.P.c + X[..., None] * s.P.r - Y[..., None] * s.P.u + Z[..., None] * s.P.f
        ok = z[::step, ::step] < 2.0
        return P[ok], bid[::step, ::step][ok], im[::step, ::step][ok], np.stack([u[ok], v[ok]], 1)

    def bid(s, n):
        return mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_BODY, n)


def splat(img, P, pts, col, r=2.0, shade=None):
    """fast painter: far points first; col (n,3) uint8. returns uint8 image"""
    d = (pts - P.c) @ P.f
    ok = d > 0.05
    pts, col, d = pts[ok], col[ok], d[ok]
    o = np.argsort(-d)
    pts, col, d = pts[o], col[o], d[o]
    q = pts - P.c
    x = P.w / 2 + P.k * (q @ P.r) / d
    y = P.h / 2 - P.k * (q @ P.u) / d
    H, W = img.shape[:2]
    im = img.copy()
    R = int(math.ceil(r))
    if shade is not None:
        col = np.clip(col * shade[ok][o][:, None], 0, 255).astype(np.uint8)
    # paint layer by layer so that near points stay on top
    n = len(d)
    K = 24
    for b in range(K):
        a0, a1 = n * b // K, n * (b + 1) // K
        for dy in range(-R, R + 1):
            for dx in range(-R, R + 1):
                if dx * dx + dy * dy <= r * r + 0.3:
                    xi = (x[a0:a1] + dx).astype(int)
                    yi = (y[a0:a1] + dy).astype(int)
                    k = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
                    im[yi[k], xi[k]] = col[a0:a1][k]
    return im


def cam(eye, tgt, fovy, w, h):
    v = np.array(tgt, float) - eye
    D = np.linalg.norm(v)
    return Cam(tgt, D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)), fovy, w, h)


EYE = np.array([0, -0.78, 0.62])
TGT = np.array([0, 0.02, 0.03])


def ransac(P, tol=0.005, tries=60, seed=0, rec=None):
    r = np.random.default_rng(seed)
    best = (0, None)
    Q = P[r.integers(0, len(P), 3000)]
    for k in range(tries):
        a, b, c = P[r.integers(0, len(P), 3)]
        n = np.cross(b - a, c - a)
        L = np.linalg.norm(n)
        if L < 1e-6:
            continue
        n /= L
        n = n if n[2] > 0 else -n
        e = np.abs((Q - a) @ n)
        s = (e < tol).mean()
        if rec is not None:
            rec.append((a, b, c, n, s))
        if s > best[0]:
            best = (s, (n, n @ a))
    n, d = best[1]
    k = np.abs(P @ n - d) < tol
    c = P[k].mean(0)
    U = np.linalg.svd(P[k][:: max(1, k.sum() // 4000)] - c, full_matrices=False)[2][2]
    U = U if U[2] > 0 else -U
    return U, U @ c, best[0]


def clusters(P, gap=0.010, small=60):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree

    q = cKDTree(P).query_pairs(gap, output_type='ndarray')
    n, l = connected_components(coo_matrix((np.ones(len(q)), (q[:, 0], q[:, 1])), shape=(len(P),) * 2), directed=False)
    c = np.bincount(l)
    keep = np.argsort(-c)
    keep = [k for k in keep if c[k] >= small]
    out = np.full(len(P), -1)
    for i, k in enumerate(keep):
        out[l == k] = i
    return out, len(keep)


if __name__ == '__main__':
    S = Scene(640, 480, 44, ss=2)
    S.look(EYE, TGT)
    im = S.rgb()
    cv2.imwrite('/tmp/robotics/D1/s.jpg', im[..., ::-1])
    P, B, C, uv = S.cloud()
    print(len(P))
    n, d, s = ransac(P)
    h = P @ n - d
    print('plane', n, d, s)
    T = h > 0.006
    print('above', T.sum())
    l, k = clusters(P[T])
    print('groups', k, [(int((l == i).sum()), mujoco.mj_id2name(S.m, mujoco.mjtObj.mjOBJ_BODY, int(np.bincount(B[T][l == i]).argmax()))) for i in range(k)])
    V = cam((0.75, -0.45, 0.55), TGT, 40, 640, 480)
    bgd = np.zeros((480, 640, 3), np.uint8) + np.array(DKB, np.uint8)
    a = splat(bgd, V, P, C, 1.6)
    cv2.imwrite('/tmp/robotics/D1/s2.jpg', np.hstack([im, a])[..., ::-1])
