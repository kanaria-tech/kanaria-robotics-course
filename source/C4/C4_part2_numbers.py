"""All numbers of lecture C4, part 2: calculated here, with many random cases instead of one. Run it after a change and compare with the slides.

    python3 C4/C4_part2_numbers.py            prints the short calculations and the stored results of the long ones
    python3 C4/C4_part2_numbers.py --measure  repeats all long measurements first (about 20 minutes) -> C4_part2_measured.json
    python3 C4/C4_part2_numbers.py ba scale   repeats only these: scale kf ba words corridor deskew tsdf explore drives
                                              solver preint planes blind band (the last five belong to Go deeper)

The pictures of the camera tour must exist: python3 C4/C4_part2_visual_features.py tour
The exercise in the corridor has its own script: C4_part2_exercise_without_webots.py many 100"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, time
import numpy as np
from C4_shared_slam_2d import *

FILE = 'C4/C4_part2_measured.json'
P = lambda *a: print('  ', *a, flush=True)
g0 = 9.81
LONG = 'scale kf ba words corridor deskew tsdf explore drives solver preint planes blind band'.split()


def med(v, d=1, lo=5, hi=95):
    v = np.asarray(v, float)
    return [round(float(x), d) for x in (np.median(v), *np.percentile(v, [lo, hi]))]


# ---------- the size of the world from one camera and an accelerometer ----------
def speed_profile(kind, t):
    """speed of a robot along a line, m/s"""
    if kind == 'constant speed':
        return np.full_like(t, 0.5)
    if kind == 'constant push':
        return 0.1 * t
    # stop and go: 0.5 m/s2 up, 2 s of driving, 0.5 m/s2 down, 1 s of waiting
    u = t % 5.0
    return np.where(u < 1, 0.5 * u, np.where(u < 3, 0.5, np.where(u < 4, 0.5 * (4 - u), 0.0)))


def size_estimates(kind, runs=1000, T=10.0, sa=0.02, sb=0.05, sc=0.005, seed=0, bias=True):
    """The camera gives the way in its own unit (true size of the unit: 1 m), with 5 mm of noise at 10 pictures per second.
    The accelerometer gives 200 values per second with noise sa and an unknown constant error (standard deviation sb).
    Least squares: camera = rho * (twice added acceleration) + a * t + b * t^2 / 2 + c. Answer: size of the unit = 1 / rho."""
    r = np.random.default_rng(seed)
    dt = 1 / 200
    t = np.arange(0, T, dt)
    v = speed_profile(kind, t)
    a = np.gradient(v, dt)
    x = np.cumsum(v) * dt
    k = np.arange(0, len(t), 20)
    tk = t[k]
    out = []
    for _ in range(runs):
        m = a + r.normal() * sb + r.normal(size=len(t)) * sa
        A = np.cumsum(np.cumsum(m) * dt) * dt
        c = x[k] + r.normal(size=len(k)) * sc
        M = np.column_stack([A[k], tk] + ([tk**2 / 2] if bias else []) + [np.ones(len(k))])
        out.append(1 / np.linalg.lstsq(M, c, rcond=None)[0][0])
    return np.array(out)


def scale():
    J = {}
    for kind in ('constant speed', 'constant push', 'stop and go'):
        e = size_estimates(kind)
        J[kind] = dict(within10=round(100 * float(np.mean(np.abs(e - 1) < 0.1)), 1), size=med(e, 3), all=[round(float(x), 3) for x in e[:200]])
    e = size_estimates('constant push', bias=False, sb=0.0)
    J['constant push, error of the sensor known'] = dict(within10=round(100 * float(np.mean(np.abs(e - 1) < 0.1)), 1), size=med(e, 3))
    e = np.abs(size_estimates('constant push', bias=False, sb=0.05) - 1)
    J['constant push, error of the sensor ignored'] = dict(within10=round(100 * float(np.mean(e < 0.1)), 1))
    return J


# ---------- keyframes ----------
def tour_grey(seed=0):
    import cv2

    Z = np.load('/tmp/robotics/C4/tour.npz')
    r = np.random.default_rng(seed)
    return [cv2.cvtColor(np.clip(a + r.normal(size=a.shape) * 3, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY) for a in Z['I']], Z['K'], Z['I']


def keyframes(g, share=0.6, first=0):
    """a new keyframe as soon as fewer than this share of the points of the last keyframe can still be followed"""
    import cv2

    orb = cv2.ORB_create(500)

    def new(i):
        o = []
        [o.append(k.pt) for k in sorted(orb.detect(g[i]), key=lambda k: -k.response) if all((k.pt[0] - u[0]) ** 2 + (k.pt[1] - u[1]) ** 2 > 100 for u in o)]
        return np.float32(o[:150]).reshape(-1, 1, 2)

    p = new(first)
    n0, kf = len(p), [first]
    n = len(g)
    for q_ in range(first + 1, first + n):
        i, h = q_ % n, (q_ - 1) % n
        q, st, _ = cv2.calcOpticalFlowPyrLK(g[h], g[i], p, None, winSize=(17, 17), maxLevel=3)
        b, s2, _ = cv2.calcOpticalFlowPyrLK(g[i], g[h], q, None, winSize=(17, 17), maxLevel=3)
        ok = (st.ravel() > 0) & (s2.ravel() > 0) & (np.linalg.norm((b - p).reshape(-1, 2), axis=1) < 1)
        v = q.reshape(-1, 2)
        ok &= (v[:, 0] > 2) & (v[:, 0] < 638) & (v[:, 1] > 2) & (v[:, 1] < 398)
        p = q[ok]
        if len(p) < share * n0:
            kf.append(i)
            p = new(i)
            n0 = max(1, len(p))
    return kf


def kf():
    J = {}
    r = np.random.default_rng(1)
    G = [tour_grey(s)[0] for s in range(4)]
    for share in (0.4, 0.6, 0.8):
        J[str(share)] = med([len(keyframes(G[k % 4], share, int(r.integers(300)))) for k in range(20)], 0, 0, 100)
    J['n'] = len(G[0])
    return J


# ---------- bundle adjustment ----------
LM = np.array([(1.2, 3.6), (2.2, 4.3), (3.1, 3.7), (4.2, 4.4), (5.2, 3.8), (6.3, 4.3), (7.2, 3.7), (2.7, 5.0), (5.7, 5.0), (0.6, 4.6), (7.7, 4.7), (4.0, 5.2)])
CAMS = np.array([(1.0 + 1.15 * k, 1.35 + 0.25 * math.sin(k * 1.1), pi / 2 + 0.18 * math.sin(k * 1.7)) for k in range(6)])


def project(c, l):
    d = l - c[..., :2]
    ca, sa = np.cos(c[..., 2]), np.sin(c[..., 2])
    z = d[..., 0] * ca + d[..., 1] * sa
    x = d[..., 0] * sa - d[..., 1] * ca
    return x / z, z


def bundle(seed, noise=1 / 600, cam=(0.22, 0.22, 0.09), pt=0.42, rounds=25):
    """six cameras in the plane see twelve points, only directions are measured (focal length 600 pixels, noise 1 pixel).
    The first two cameras are known: they fix the place, the direction and the size. Every run has new points, each seen by two cameras at least"""
    r = np.random.default_rng(seed)
    I, K = np.meshgrid(range(6), range(12), indexing='ij')
    while True:
        LM = np.column_stack([r.uniform(0.5, 7.8, 12), r.uniform(3.4, 5.3, 12)])
        u, z = project(CAMS[I.ravel()], LM[K.ravel()])
        k = (np.abs(u) < 0.95) & (z > 0.2)
        if np.bincount(K.ravel()[k], minlength=12).min() >= 2:
            break
    i, j = I.ravel()[k], K.ravel()[k]
    m = u[k] + r.normal(size=k.sum()) * noise
    C = CAMS + r.normal(size=CAMS.shape) * cam
    C[:2] = CAMS[:2]
    L = LM + r.normal(size=LM.shape) * pt
    rms = lambda C, L: 600 * float(np.sqrt(np.mean((project(C[i], L[j])[0] - m) ** 2)))
    ep = lambda L: 100 * float(np.sqrt(((L - LM) ** 2).sum(1).mean()))
    ec = lambda C: 100 * float(np.sqrt(((C[2:, :2] - CAMS[2:, :2]) ** 2).sum(1).mean()))
    out = [rms(C, L), ep(L), ec(C)]
    lam, n, h = 0.3, len(m), 1e-6
    for _ in range(rounds):
        b = project(C[i], L[j])[0]
        J = np.zeros((n, 42))
        for q in range(3):
            d = np.zeros(3)
            d[q] = h
            J[np.arange(n), 3 * i + q] = (project(C[i] + d, L[j])[0] - b) / h
        for q in range(2):
            d = np.zeros(2)
            d[q] = h
            J[np.arange(n), 18 + 2 * j + q] = (project(C[i], L[j] + d)[0] - b) / h
        J[:, :6] = 0
        A = J.T @ J
        dx = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-6), -J.T @ (b - m))
        C2, L2 = C + dx[:18].reshape(6, 3), L + dx[18:].reshape(-1, 2)
        if rms(C2, L2) < rms(C, L):
            C, L, lam = C2, L2, lam * 0.35
        else:
            lam *= 4
    return out + [rms(C, L), ep(L), ec(C), n, 600 * float(np.abs(project(C[i], L[j])[0] - m).max())]


def ba():
    E = np.array([bundle(s) for s in range(1000)])
    return dict(
        measurements=med(E[:, 6], 0),
        unknowns=36,
        pixels=[med(E[:, 0], 0), med(E[:, 3], 1)],
        points_cm=[med(E[:, 1], 0), med(E[:, 4], 1)],
        cameras_cm=[med(E[:, 2], 0), med(E[:, 5], 1)],
        failed=int((E[:, 3] > 5).sum()),
        runs=len(E),
        largest_rms=round(float(E[:, 3].max()), 2),  # the root mean square of a run stays below 1 pixel ...
        largest_single_gap=round(float(E[:, 7].max()), 1),  # ... but a single ray may be farther away
        runs_with_a_gap_above_1_pixel=int((E[:, 7] > 1).sum()),
    )


# ---------- recognising a place by the words of a picture ----------
def words():
    import cv2
    from C4_shared_museum_scene import Mus

    g, K, I = tour_grey(0)
    ii = np.arange(0, len(I), 4)
    n = len(ii)
    orb = cv2.ORB_create(500)
    noisy = lambda a, s: cv2.cvtColor(np.clip(a + np.random.default_rng(s).normal(size=a.shape) * 3, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    des = lambda a, s: np.unpackbits(orb.detectAndCompute(noisy(a, s), None)[1], axis=1).astype(np.float32)
    M = Mus(640, 400, 56, 1)
    r = np.random.default_rng(0)

    true = []  # where the pictures of the second round were taken

    def second(side=0.0, turn=0.0):
        out = []
        at = []
        for i in ii:
            x, y, a = K[i]
            p = (x - side * math.sin(a) + r.normal() * 0.06, y + side * math.cos(a) + r.normal() * 0.06, a + math.radians(turn) + r.normal() * 0.03)
            out.append(M.cam(p, 0.95, 0.03).rgb())
            at.append(p[:2])
        true.append(np.array(at))
        return out

    first = [des(I[i], 7 + i) for i in ii]
    rounds = {'same way': second(), '30 cm to the side': second(0.3), '60 cm to the side': second(0.6), 'looking 20 degrees to the side': second(0, 20), 'driving the other way': second(0, 180)}
    lamp = [np.clip(np.asarray(a, float) * 0.25, 0, 255) for a in rounds['same way']]
    rounds['a quarter of the light'] = lamp
    AT = dict(zip(rounds, true + [true[0]]))
    D2 = {k: [des(a, 900 + s) for s, a in enumerate(v)] for k, v in rounds.items()}
    M.R.r.close()
    X = np.vstack(first)
    res = {k: [] for k in rounds}
    sim = {k: [] for k in rounds}
    found = {k: [] for k in rounds}  # best similarity, and the distance of this place from the true one
    away, wrong = [], {k: [] for k in rounds}  # similarity of all other places; best partner if all places nearer than 2 m are taken out
    for seed in range(10):  # ten different vocabularies
        q = np.random.default_rng(seed)
        cv2.setRNGSeed(seed + 1)
        _, _, C = cv2.kmeans(X[q.permutation(len(X))[:6000]], 220, None, (3, 18, 0.1), 1, cv2.KMEANS_PP_CENTERS)
        c2 = (C**2).sum(1)
        hist = lambda b: np.bincount((c2 - 2 * b @ C.T).argmin(1), minlength=220).astype(float)
        H1 = np.array([hist(b) for b in first])
        idf = np.log(n / np.maximum(1, (H1 > 0).sum(0)))

        def unit(H):
            V = H / H.sum(1, keepdims=True) * idf
            return V / np.linalg.norm(V, axis=1, keepdims=True)

        V1 = unit(H1)
        for k in rounds:
            S = unit(np.array([hist(b) for b in D2[k]])) @ V1.T
            best = S.argmax(1)
            d = np.hypot(*(K[ii[best]][:, :2] - AT[k]).T)
            res[k].append(100 * float((d < 1.0).mean()))
            sim[k].append(float(np.median(np.diag(S))))
            found[k].append(np.column_stack([S.max(1), d]))
            far = np.hypot(AT[k][:, None, 0] - K[ii][None, :, 0], AT[k][:, None, 1] - K[ii][None, :, 1]) > 2.0
            wrong[k].append(np.where(far, S, 0).max(1))
            if k == 'same way':
                away.append(float(np.median(S[far])))
    limit = float(np.percentile(wrong['same way'], 95))  # 5 of 100 of the best wrong partners are above it, all dictionaries together
    share = lambda v: round(100 * float(np.mean(v)), 1)
    return dict(
        pictures=n,
        right={k: [round(np.median(v), 0), round(min(v), 0), round(max(v), 0)] for k, v in res.items()},
        similarity={k: round(float(np.median(v)), 2) for k, v in sim.items()},
        # best partner above the limit: less than 1 m away (right), 1 to 2 m, more than 2 m away (wrong); the rest is refused
        accepted_with_limit={k: [share((np.vstack(v)[:, 0] > limit) & c(np.vstack(v)[:, 1])) for c in (lambda d: d < 1.0, lambda d: (d >= 1.0) & (d <= 2.0), lambda d: d > 2.0)] for k, v in found.items()},
        # the same test when the right place is not in the memory (all places nearer than 2 m taken out)
        accepted_without_the_right_place={k: share(np.array(v) > limit) for k, v in wrong.items()},
        other_places=round(float(np.median(away)), 2),
        best_wrong_95=round(limit, 2),
    )


# ---------- the corridor: how blind is the laser? ----------
A240 = np.radians(np.arange(-180, 180, 1.5))
PLACES = {
    'hall': (rect(0, 0, 8, 6) + rbox(1.0, 4.2, 0.8, 1.6, 0) + poly(6.6, 1.2, 0.5), (3.5, 2.7, 0.2)),
    'corridor': (rect(0, 0, 24, 2.4), (9.0, 1.2, 0.0)),
    'corridor with pillars': (rect(0, 0, 24, 2.4) + rbox(8.0, 0.1, 0.25, 0.18, 0) + rbox(10.4, 2.3, 0.25, 0.18, 0) + rbox(6.7, 2.3, 0.25, 0.18, 0), (9.0, 1.2, 0.0)),
}


def normals(d):
    from scipy.spatial import cKDTree

    q = d[cKDTree(d).query(d, k=5)[1]]
    q = q - q.mean(1, keepdims=True)
    return np.linalg.eigh(np.einsum('nij,nik->njk', q, q))[1][:, :, 0]


def blindness(D, sigma=0.02):
    """information matrix of point-to-line matching: which uncertainty (1 sigma) is left along x, y and the angle"""
    N = normals(D)
    J = np.column_stack([N, N[:, 0] * -D[:, 1] + N[:, 1] * D[:, 0]])
    A = J.T @ J
    w, V = np.linalg.eigh(A[:2, :2])
    return w, V


def icp_points(B, A, g, n=40, dmax=0.6):
    """ICP from point to point, as in the exercise"""
    from scipy.spatial import cKDTree

    T = np.array(g, float)
    A = A[np.isfinite(A).all(1)]
    B = B[np.isfinite(B).all(1)]
    K = cKDTree(A)
    for _ in range(n):
        c, s = math.cos(T[2]), math.sin(T[2])
        Q = B @ np.array([[c, s], [-s, c]]) + T[:2]
        d, i = K.query(Q)
        k = d < dmax
        if k.sum() < 10:
            break
        P, R = Q[k], A[i[k]]
        p, q = P.mean(0), R.mean(0)
        H = (P - p).T @ (R - q)
        a = math.atan2(H[0, 1] - H[1, 0], H[0, 0] + H[1, 1])
        c, s = math.cos(a), math.sin(a)
        T = np.array([c * (T[0] - p[0]) - s * (T[1] - p[1]) + q[0], s * (T[0] - p[0]) + c * (T[1] - p[1]) + q[1], T[2] + a])
    return T


def corridor():
    r = np.random.default_rng(0)
    out = {}
    for name, (seg, p) in PLACES.items():
        E, W_, F = [], [], []
        for _ in range(300):
            a = (p[0] + r.uniform(-1, 1), p[1] + r.uniform(-0.15, 0.15), p[2] + r.normal() * 0.05)
            b = comp(a, (0.3, 0, r.normal() * 0.03))
            A = pts(cast(a, A240, seg, 5.0) + r.normal(size=240) * 0.02, A240)
            B = pts(cast(b, A240, seg, 5.0) + r.normal(size=240) * 0.02, A240)
            z = rel(a, b)
            q = r.uniform(-0.3, 0.3)
            e = rel(z, icp(B, A, comp(z, (q * math.cos(-b[2]), q * math.sin(-b[2]), 0)), 40, dmax=0.6))
            e = np.array([math.cos(b[2]) * e[0] - math.sin(b[2]) * e[1], math.sin(b[2]) * e[0] + math.cos(b[2]) * e[1]])
            E.append(np.abs(e) * 100)
            f = rel(z, icp_points(B, A, comp(z, (q * math.cos(-b[2]), q * math.sin(-b[2]), 0))))
            F.append(100 * abs(math.cos(b[2]) * f[0] - math.sin(b[2]) * f[1]))
            w, _ = blindness(A)
            W_.append(w)
        E, W_ = np.array(E), np.array(W_)
        out[name] = dict(along_cm=med(E[:, 0]), along_cm_point_to_point=med(F), largest_point_to_point=round(max(F), 1), across_cm=med(E[:, 1]), weak=med(W_[:, 0]), strong=med(W_[:, 1]), beams=240)
    return out


# ---------- a scan is not a photo ----------
def wall_distance(Q, seg):
    A, D = arr(seg)
    q = Q[:, None] - A[None]
    t = np.clip((q * D).sum(2) / (D**2).sum(1), 0, 1)
    return np.linalg.norm(q - t[..., None] * D, axis=2).min(1)


def deskew():
    seg = rect(0, 0, 7, 5) + rbox(5.4, 1.4, 1, 1, 0.3) + rect(0, 3.6, 1.2, 5)
    r = np.random.default_rng(0)
    out = {}
    a = np.radians(np.arange(-180, 180, 2.0))
    for deg in (0, 30, 90, 180):
        for v in (0.0, 1.0):
            E, F, Mx = [], [], []
            for _ in range(200):
                p0 = np.array([r.uniform(1.6, 4.4), r.uniform(1.0, 3.2), r.uniform(-pi, pi)])
                w = math.radians(deg) * r.choice([-1, 1])
                raw, fix = [], []
                for i, b in enumerate(a):
                    t = 0.1 * i / len(a)
                    p = np.array([p0[0] + v * t * math.cos(p0[2] + w * t / 2), p0[1] + v * t * math.sin(p0[2] + w * t / 2), p0[2] + w * t])
                    d = cast(p, np.array([b]), seg, 12.0)[0] + r.normal() * 0.01
                    q = (d * math.cos(b), d * math.sin(b), 0)
                    raw.append(comp(p0, q)[:2])
                    fix.append(comp(p, q)[:2])
                e = wall_distance(np.array(raw), seg) * 100
                E.append(e.mean())
                Mx.append(e.max())
                F.append((wall_distance(np.array(fix), seg) * 100).mean())
            out[f'{deg} deg/s, {v:.0f} m/s'] = dict(bent=med(E), largest=med(Mx, 0), corrected=med(F))
    return out


# ---------- cubes that store the distance to the wall ----------
def tsdf_run(seed, n=36, cell=0.05, mu=0.20, noise=0.022, marks=(1, 5, 36)):
    """average distance (without sign) of the found surface points from the true wall, in cm"""
    seg = rect(0, 0, 6, 4) + rbox(3.9, 1.5, 1.1, 1.1, 0.5) + poly(1.3, 2.9, 0.45, 18)
    box = (-0.3, -0.3, 6.3, 4.3)
    nx, ny = int(6.6 / cell), int(4.6 / cell)
    X, Y = np.meshgrid(box[0] + (np.arange(nx) + 0.5) * cell, box[1] + (np.arange(ny) + 0.5) * cell)
    D, W_ = np.zeros((ny, nx)), np.zeros((ny, nx))
    r = np.random.default_rng(seed)
    ang = np.radians(np.linspace(-38, 38, 110))
    a0 = r.uniform(0, 2 * pi)
    raw, out = [], []
    for k in range(n):
        a = a0 + 2 * pi * k / n
        p = (2.5 + 0.55 * math.cos(a), 1.85 + 0.45 * math.sin(a), a + 0.5)
        z = cast(p, ang, seg, 8.0)
        zz = z * (1 + r.normal(size=len(z)) * noise)
        raw.append(wall_distance(pts(zz, ang, p), seg).mean() * 100)
        dx, dy = X - p[0], Y - p[1]
        th = (np.arctan2(dy, dx) - p[2] + pi) % (2 * pi) - pi
        i = np.round((th - ang[0]) / (ang[1] - ang[0])).astype(int)
        ok = (i >= 0) & (i < len(ang))
        sd = zz[np.clip(i, 0, len(ang) - 1)] - np.hypot(dx, dy)
        ok &= (sd > -mu) & (sd == sd)
        f = np.clip(sd / mu, -1, 1)
        D = np.where(ok, (D * W_ + f) / (W_ + 1), D)
        W_ = np.where(ok, W_ + 1, W_)
        if k + 1 in marks:
            S = []
            for d, w, ax in ((D, W_, 1), (D.T, W_.T, 0)):
                u, v = d[:, :-1], d[:, 1:]
                m = (u * v < 0) & (np.abs(u) < 0.9) & (np.abs(v) < 0.9) & (w[:, :-1] > 0) & (w[:, 1:] > 0)
                j, i_ = np.where(m)
                t = u[m] / (u[m] - v[m]) * cell
                S += list(np.column_stack([X[j, i_] + t, Y[j, i_]] if ax else [X.T[j, i_], Y.T[j, i_] + t]))
            out.append(wall_distance(np.array(S), seg).mean() * 100)
    return out + [np.mean(raw)]


def tsdf():
    E = np.array([tsdf_run(s) for s in range(100)])
    return dict(after_1=med(E[:, 0]), after_5=med(E[:, 1]), after_36=med(E[:, 2]), single_points=med(E[:, 3]))


# ---------- whole drives ----------
def fit(A, B, scale=False):
    a, b = A - A.mean(0), B - B.mean(0)
    U, S, Vt = np.linalg.svd(a.T @ b)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, d]) @ U.T
    s = (S * [1, d]).sum() / (a**2).sum() if scale else 1.0
    return s * a @ R.T + B.mean(0), s


rms = lambda A, B: float(np.sqrt(((A - B) ** 2).sum(1).mean()))


def rpe(A, B, n=1):
    """error of the movement over n steps: metres, and degrees"""
    e = np.array([rel(rel(B[i], B[i + n]), rel(A[i], A[i + n])) for i in range(len(A) - n)])
    return float(np.sqrt((e[:, :2] ** 2).sum(1).mean())), math.degrees(float(np.sqrt((e[:, 2] ** 2).mean())))


def drives(n=200):
    from C4_shared_drawing_helpers import cheap

    R = {'laser': [], 'wheels': []}
    T = path()
    K = T[::16]
    ang = np.radians(np.arange(-180, 180, 4.0))
    for s in range(n):
        r = np.random.default_rng(500 + s)
        S = [cast(p, ang, None, 3.5) for p in K]
        S = [q + r.normal(size=len(q)) * 0.05 for q in S]
        O = odometry(T, bias=math.radians(1), seed=500 + s)[::16]  # the robot of part 1: every metre it turns 1 degree too far
        F, _ = frontend(K, S, [rel(a, b) for a, b in zip(O[:-1], O[1:])], ang)
        for k, X in (('laser', F), ('wheels', O)):
            A, B = X[:, :2], K[:, :2]
            f = fit(A, B, True)
            R[k].append([float(np.hypot(*(A[-1] - B[-1]))), rms(A, B), rms(fit(A, B)[0], B), rms(f[0], B), f[1], rpe(X, K)[0] * 100, rpe(X, K)[1]])
    names = 'end start_frame best_fit best_fit_and_size size step_cm step_deg'.split()
    J = {k: {m: med(np.array(v)[:, i], 3 if m == 'size' else 2) for i, m in enumerate(names)} for k, v in R.items()}
    _, K, S, O, F, _, _, _ = cheap()  # the one drive that part 1 shows
    A, B = F[:, :2], K[:, :2]
    f = fit(A, B, True)
    J['drive of part 1'] = dict(end=round(float(np.hypot(*(A[-1] - B[-1]))), 2), start_frame=round(rms(A, B), 2), best_fit=round(rms(fit(A, B)[0], B), 2), best_fit_and_size=round(rms(f[0], B), 2), size=round(f[1], 3), step_cm=[round(100 * rpe(X, K)[0], 1) for X in (F, O)], wheels=[round(rms(O[:, :2], B), 2), round(rms(fit(O[:, :2], B)[0], B), 2)])
    J['drive of part 1']['worse than'] = {m: round(100 * float(np.mean(np.array(R['laser'])[:, i] < J['drive of part 1'][m]))) for i, m in enumerate(names[:4])}
    J['all'] = [[round(x, 3) for x in v[:4]] for v in R['laser']]
    return J


def two_faces(runs=500):
    """one wrong turn of 12 degrees against a small tremble everywhere"""
    K = path()[::16]
    r = np.random.default_rng(0)
    A_, B_ = [], []
    for _ in range(runs):
        k = int(r.integers(5, 34))
        A = [K[0].copy()]
        for i, (a, b) in enumerate(zip(K[:-1], K[1:])):
            d = rel(a, b)
            d[2] += math.radians(12) * (i == k)
            A.append(comp(A[-1], d))
        A = np.array(A)
        B = K.copy()
        B[1:, :2] += r.normal(size=(len(K) - 1, 2)) * 0.085
        A_.append([100 * rms(fit(A[:, :2], K[:, :2])[0], K[:, :2]), 100 * rpe(A, K)[0], rpe(A, K)[1]])
        B_.append([100 * rms(fit(B[:, :2], K[:, :2])[0], K[:, :2]), 100 * rpe(B, K)[0], rpe(B, K)[1]])
    f = lambda v: dict(whole_cm=med(np.array(v)[:, 0], 0), step_cm=med(np.array(v)[:, 1], 0), step_deg=med(np.array(v)[:, 2], 1))
    return dict(kick=f(A_), shake=f(B_))


# ---------- Go deeper ----------
def solver(cams=20, points=1500, seen=8):
    """C4.G11: the same system solved whole and with the points taken out first (Schur complement)"""
    r = np.random.default_rng(0)
    nc, n = 6 * cams, 6 * cams + 3 * points
    J, b = [], []
    H = np.zeros((n, n))
    g = np.zeros(n)
    for p in range(points):
        for c in r.choice(cams, seen, False):
            A, B, e = r.normal(size=(2, 6)), r.normal(size=(2, 3)), r.normal(size=2)
            a, q = slice(6 * c, 6 * c + 6), slice(nc + 3 * p, nc + 3 * p + 3)
            H[a, a] += A.T @ A
            H[q, q] += B.T @ B
            H[a, q] += A.T @ B
            H[q, a] = H[a, q].T
            g[a] += A.T @ e
            g[q] += B.T @ e
    H += np.eye(n) * 1e-3
    t = []
    for _ in range(3):
        t0 = time.perf_counter()
        x = np.linalg.solve(H, g)
        t1 = time.perf_counter()
        V = np.array([H[nc + 3 * p : nc + 3 * p + 3, nc + 3 * p : nc + 3 * p + 3] for p in range(points)])
        Vi = np.linalg.inv(V)
        W_ = H[:nc, nc:].reshape(nc, points, 3)
        Y = np.einsum('cpi,pij->cpj', W_, Vi).reshape(nc, -1)
        S = H[:nc, :nc] - Y @ H[nc:, :nc]
        xc = np.linalg.solve(S, g[:nc] - Y @ g[nc:])
        xp = np.einsum('pij,pj->pi', Vi, (g[nc:] - H[nc:, :nc] @ xc).reshape(points, 3)).ravel()
        t.append((t1 - t0, time.perf_counter() - t1))
    d = np.abs(np.r_[xc, xp] - x).max()
    T = np.median(t, 0)
    return dict(unknowns=n, small_system=nc, filled=round(100 * float((H != 0).mean()), 1), whole_ms=round(T[0] * 1000), schur_ms=round(T[1] * 1000, 1), difference=float(d))


def expm(w):
    a = np.linalg.norm(w)
    K = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
    return np.eye(3) + K if a < 1e-12 else np.eye(3) + math.sin(a) / a * K + (1 - math.cos(a)) / a**2 * K @ K


def preint(runs=300):
    """C4.G13: 0.5 s of readings summed up once; afterwards the estimated constant errors change a little.
    Do the readings have to be summed up again, or is a correction with a tangent enough?"""
    dt, n = 1 / 200, 100

    def summed(W_, A_, bg, ba):
        R, v, p = np.eye(3), np.zeros(3), np.zeros(3)
        for w, a in zip(W_, A_):
            p = p + v * dt + R @ (a - ba) * dt * dt / 2
            v = v + R @ (a - ba) * dt
            R = R @ expm((w - bg) * dt)
        return R, v, p

    r = np.random.default_rng(0)
    E = []
    for _ in range(runs):
        t = np.arange(n) * dt
        W_ = sum(np.outer(np.sin(2 * pi * f * t + r.uniform(0, 6)), r.normal(size=3) * 0.8) for f in (0.5, 1.5))
        A_ = sum(np.outer(np.sin(2 * pi * f * t + r.uniform(0, 6)), r.normal(size=3) * 1.5) for f in (0.5, 2)) + [0, 0, g0]
        bg, ba = r.normal(size=3) * 0.005, r.normal(size=3) * 0.05
        zero = np.zeros(3)
        R0, v0, p0 = summed(W_, A_, zero, zero)
        h = 1e-5
        Jg = np.column_stack([(summed(W_, A_, h * e, zero)[2] - p0) / h for e in np.eye(3)])
        Ja = np.column_stack([(summed(W_, A_, zero, h * e)[2] - p0) / h for e in np.eye(3)])
        true = summed(W_, A_, bg, ba)[2]
        E.append([1000 * np.linalg.norm(p0 - true), 1000 * np.linalg.norm(p0 + Jg @ bg + Ja @ ba - true)])
    E = np.array(E)
    return dict(readings=n, not_corrected_mm=med(E[:, 0], 2), corrected_mm=med(E[:, 1], 4))


def room3d(r, p, R, n=1500, noise=0.02):
    """points on the walls of a room of 8 x 6 x 3 m with two boxes, seen from p with turn R"""
    u = r.normal(size=(n, 3))
    u[:, 2] *= 0.5
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    boxes = [((0, 0, 0), (8, 6, 3), 1), ((1, 4, 0), (2.2, 5.2, 1.6), 0), ((5.5, 0.6, 0), (6.6, 1.5, 2.1), 0)]
    t = np.full(n, np.inf)
    for lo, hi, inside in boxes:
        a, b = (np.array(lo) - p) / u, (np.array(hi) - p) / u
        t0, t1 = np.minimum(a, b).max(1), np.maximum(a, b).min(1)
        hit = t1 if inside else np.where((t0 < t1) & (t0 > 0), t0, np.inf)
        t = np.minimum(t, hit)
    return (u * (t + r.normal(size=n) * noise)[:, None]) @ R


def icp3d(src, dst, R, p, plane, rounds=40, dmax=0.8):
    from scipy.spatial import cKDTree

    K = cKDTree(dst)
    q = dst[K.query(dst, k=8)[1]]
    q = q - q.mean(1, keepdims=True)
    N = np.linalg.eigh(np.einsum('nij,nik->njk', q, q))[1][:, :, 0]
    H = []
    for _ in range(rounds):
        m = src @ R.T + p
        d, j = K.query(m)
        k = d < dmax
        a, b = m[k], dst[j[k]]
        if plane:
            n = N[j[k]]
            J = np.column_stack([np.cross(a - p, n), n])
            x = np.linalg.lstsq(J, -((a - b) * n).sum(1), rcond=None)[0]
            R, p = expm(x[:3]) @ R, p + x[3:]
        else:
            A, B = a - a.mean(0), b - b.mean(0)
            U, _, Vt = np.linalg.svd(A.T @ B)
            Q = Vt.T @ np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
            p = Q @ (p - a.mean(0)) + b.mean(0)
            R = Q @ R
        H.append((R, p))
    return H


def planes(runs=100):
    """C4.G16: point to point against point to plane, 20 cm and 5 degrees of first error"""
    r = np.random.default_rng(0)
    out = {}
    E = {0: [], 1: []}
    for _ in range(runs):
        p0 = np.array([r.uniform(3, 5), r.uniform(2, 4), 1.2])
        d = r.normal(size=3) * [0.3, 0.3, 0.02]
        R1 = expm(np.array([0, 0, r.normal() * 0.2]))
        A, B = room3d(r, p0, np.eye(3)), room3d(r, p0 + d, R1)
        u, w = r.normal(size=3), r.normal(size=3)
        R, p = expm(w / np.linalg.norm(w) * math.radians(5)) @ R1, d + u / np.linalg.norm(u) * 0.2
        for pl in (0, 1):
            E[pl].append([100 * np.linalg.norm(x[1] - d) for x in icp3d(B, A, R, p, pl)])
    for pl, name in ((0, 'point to point'), (1, 'point to plane')):
        e = np.array(E[pl])
        end = np.median(e[:, -1])
        out[name] = dict(rounds_cm=[round(float(np.median(e[:, k])), 1) for k in (0, 1, 2, 4, 9, 19, 39)], end=med(e[:, -1]), curve=[20.0] + [round(float(x), 2) for x in np.median(e, 0)])
    return out


def blind(runs=300):
    """C4.G17: corridor, a step of 30 cm. The first guess of ICP comes from wheels (standard deviations 1.2 cm along, 2 cm across, 0.02 rad).
    laser: ICP may correct this guess in all directions. strong_only: only in directions that at least a tenth of the returned beams can see.
    no_wheels: the same scans, but the first guess is 'I did not move'"""
    r = np.random.default_rng(0)
    seg, p = PLACES['corridor']
    E = []
    for _ in range(runs):
        a = np.array([p[0] + r.uniform(-1, 1), p[1] + r.uniform(-0.15, 0.15), r.normal() * 0.05])
        b = comp(a, (0.3, 0, r.normal() * 0.03))
        A = pts(cast(a, A240, seg, 5.0) + r.normal(size=240) * 0.02, A240)
        B = pts(cast(b, A240, seg, 5.0) + r.normal(size=240) * 0.02, A240)
        z = rel(a, b)
        g = z + np.array([r.normal() * 0.012, r.normal() * 0.02, r.normal() * 0.02])
        e_ = lambda x: abs(math.cos(a[2]) * (x[0] - z[0]) - math.sin(a[2]) * (x[1] - z[1])) * 100
        n_ = lambda x: abs(math.sin(a[2]) * (x[0] - z[0]) + math.cos(a[2]) * (x[1] - z[1])) * 100
        full = icp(B, A, g, 40, dmax=0.6)
        w, V = blindness(A)
        strong = V[:, w > 0.1 * len(A)]
        t = g[:2] + strong @ strong.T @ (full[:2] - g[:2])
        still = icp(B, A, np.zeros(3), 40, dmax=0.6)
        E.append([e_(g), n_(g), e_(full), n_(full), e_(t), n_(t), e_(still), n_(still)])
    E = np.array(E)
    return dict(wheels=[med(E[:, 0]), med(E[:, 1])], laser=[med(E[:, 2]), med(E[:, 3])], strong_only=[med(E[:, 4]), med(E[:, 5])], no_wheels=[med(E[:, 6]), med(E[:, 7])])


def band():
    """C4.G19: how wide should the band around the wall be?"""
    J = {}
    for mu in (0.05, 0.10, 0.20, 0.40):
        E = [tsdf_run(s, mu=mu, marks=(36,))[0] for s in range(100)]
        J[f'{mu:.2f}'] = med(E, 2)
    return J


def explore():
    from C4_part2_search_with_words import many

    return many(400)


def short():
    print('Two views (focal length 600 pixels, point 5 m away, error of 1 pixel)')
    for b in (0.05, 0.1, 0.5, 1.0):
        P(f'step to the side {b:.2f} m: shift {600 * b / 5:.0f} pixels, distance wrong by {25 / (600 * b):.3f} m')
    print('Size of the world: from rest with 0.5 m/s2 for 2 s')
    P('way', 0.5 * 0.5 * 2**2, 'm; the camera says 4 units, so one unit is', 0.5 * 0.5 * 4 / 4, 'm')
    print('3D laser')
    n = 128 * 1024 * 10
    P('points per second', n, '| 1 turn', 128 * 1024, '| 12 bytes for a point:', n * 12 / 1e6, 'MB/s')
    print('First guess "I move as before": error 1/2 a t^2 for t = 0.1 s twice (speed measured over the last turn: a t^2)')
    for a, v, w in ((0.5, 0.5, 'museum robot'), (3.0, 30.0, 'car')):
        P(w, 'drives', v * 0.1, 'm in one turn; guess wrong by at most', round(a * 0.01 * 100, 1), 'cm')
    print('Bending of a scan: beam of 4 m, robot turns 180 deg/s, one laser turn 0.1 s')
    P('turn in one scan', 18, 'deg; a point at 4 m lies', round(4 * math.radians(18), 2), 'm beside its place at the end of the turn')
    print('Distance cubes')
    P('three pictures say 4 cm, a fourth says 8 cm:', (3 * 4 + 8) / 4, 'cm')
    P('museum 16 x 10 x 2.6 m with cubes of 5 cm:', round(16 * 10 * 2.6 / 0.05**3), 'cubes')
    CL = '/tmp/robotics/C4/cloud.npz'  # written by C4_shared_museum_point_cloud.py: 29 scans of a 3D laser with 40 lines
    if os.path.exists(CL):
        from scipy.ndimage import distance_transform_edt

        Q = np.load(CL)['P'][:, :3] + [0.03, -0.03, 0.03]
        G = np.zeros((320, 200, 52), bool)
        G[tuple(np.clip(np.floor(Q / 0.05).astype(int), 0, np.array(G.shape) - 1).T)] = True
        near = distance_transform_edt(~G) * 0.05 < 0.2001
        P('touched by the laser:', f'{G.sum():,}', '| up to 20 cm from a touched cube:', f'{near.sum():,}', f'{100 * near.mean():.0f} %', round(near.sum() * 8 / 1e6, 1), 'MB with 8 bytes each')
    print('Splats: 59 numbers of 4 bytes =', 59 * 4, 'bytes; 1 million splats =', 59 * 4 / 1.0, 'MB')
    T = 1.0
    for a, c in ((0.6, 'orange'), (0.5, 'teal'), (1.0, 'wall')):
        P(c, 'gives', round(T * a, 2), 'of the colour')
        T *= 1 - a
    print('Meaning as arrows')
    a, b, c = np.array([3, 4.0]), np.array([4, 3.0]), np.array([4, -3.0])
    cs = lambda u, v: float(u @ v / np.linalg.norm(u) / np.linalg.norm(v))
    P('(3,4) and (4,3):', cs(a, b), round(math.degrees(math.acos(cs(a, b))), 1), 'deg; (3,4) and (4,-3):', cs(a, c))
    P('memory: one arrow of 512 numbers with 2 bytes =', 512 * 2, 'bytes; 1 million cubes =', 512 * 2 / 1000, 'GB')
    print('Drift in per cent')
    P('0.5% of 100 m =', 0.5, 'm; 0.61% of 1 km =', 6.1, 'm')
    print('Scores of a search (success times shortest way / own way)')
    P('found, shortest 10 m, driven 25 m:', 10 / 25, '| found directly:', 1.0, '| not found: 0 | mean', round((0.4 + 1 + 0) / 3, 2))
    print('Two kinds of error, many cases')
    P(json.dumps(two_faces()))


def clean(o):
    """JSON does not know NaN: write null"""
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    return None if isinstance(o, float) and math.isnan(o) else o


def small():
    """small calculations of the slides Go deeper"""
    print('C4.G12: a word in 40 of 80 pictures', round(math.log(80 / 40), 2), '| in 2 of 80', round(math.log(80 / 2), 2))
    for thing, v in (('bench', [0.31, 0.24, 0.22]), ('pyramid', [0.24, 0.25, 0.21]), ('wall', [0.21, 0.22, 0.29])):
        for tau in (0.1, 0.01):
            q = np.exp((np.array(v) - max(v)) / tau)
            print('C4.G21: temperature', tau, thing, 'share of the question', round(float(q[0] / q.sum()), 3))
    print('C4.G17: 2 cm of noise and the count of beams:', {k: round(2 / math.sqrt(k), 2) for k in (91.3, 3.2, 11.6)}, 'cm')
    for d in (5, 10, 15):
        print(f'C4.G19: a door is closed. A cube {d} cm behind it, stored +20 cm, new -{d} cm. Pictures until its sign changes: counter limited to 64:', math.ceil(math.log((20 + d) / d) / math.log(65 / 64)), '| counter 1,000 without limit:', math.ceil(1000 * 20 / d), '| the door is opened again:', math.ceil(math.log((20 + d) / 20) / math.log(65 / 64)), 'and', math.ceil(1000 * d / 20))
    for k, n in ((5, 10), (50, 100), (840, 1000)):
        p, z = k / n, 1.96
        d = 1 + z * z / n
        h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d
        print('C4.G22:', k, 'of', n, 'successes: the true rate lies between', round(100 * ((p + z * z / 2 / n) / d - h)), 'and', round(100 * ((p + z * z / 2 / n) / d + h)), 'per cent (95 of 100, Wilson)')
    print('C4.G22: 162 shorter against 187 longer: z =', round((162 - 174.5) / math.sqrt(349 / 4), 2), ', by chance in 20 of 100 cases')


if __name__ == '__main__':
    J = json.load(open(FILE)) if os.path.exists(FILE) else {}
    todo = LONG if '--measure' in sys.argv else [a for a in sys.argv[1:] if a in LONG]
    for k in todo:
        t = time.time()
        new = globals()[k]()
        J = json.load(open(FILE)) if os.path.exists(FILE) else {}  # another run may have written in the meantime
        J[k] = new
        json.dump(clean(J), open(FILE, 'w'), indent=1)
        print(k, f'{time.time() - t:.0f} s', flush=True)
        P(json.dumps({a: ({x: y for x, y in b.items() if x != 'all'} if isinstance(b, dict) else b) for a, b in J[k].items()}))
    if not todo:
        short()
        small()
        for k in LONG:
            if k in J:
                print(k)
                for a, b in J[k].items():
                    P(a, {x: y for x, y in b.items() if x != 'all'} if isinstance(b, dict) else b)
