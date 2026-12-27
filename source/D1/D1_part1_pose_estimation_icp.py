import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import json
from scipy.spatial import cKDTree

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part1_numbers.json'
J = {}


def dump():
    j = json.load(open(JP)) if os.path.exists(JP) else {}
    j.update(J)
    json.dump(j, open(JP, 'w'), default=float)


def mug3():
    b = TC.revolve(np.array([[0, 0], [0.030, 0], [0.040, 0.09], [0.036, 0.09], [0.027, 0.006], [0, 0.006]]), sections=96)
    n, k = 36, 16
    V = []
    F = []
    A = np.linspace(-math.radians(118), math.radians(118), n)
    for a in A:
        for j in range(k):
            q = 2 * pi * j / k
            r = 0.024 + 0.005 * c_(q)
            V.append([0.052 + r * c_(a), 0.005 * s_(q), 0.047 + r * s_(a)])
    for i in range(n - 1):
        for j in range(k):
            x, y = i * k + j, i * k + (j + 1) % k
            F += [[x, y, x + k], [y, y + k, x + k]]
    h = trimesh.Trimesh(np.array(V), np.array(F), process=False)
    h.fix_normals()
    return trimesh.util.concatenate([b, h])


def scan(yaw, seed=0):
    f = f'/tmp/robotics/D1/scan3_{yaw:.2f}.npy'
    if not os.path.exists(f):
        sp = mujoco.MjSpec()
        b = sp.worldbody
        g(b, BX, [0.48, 0.36, 0.02], (0, 0.02, -0.02), (0.6, 0.5, 0.4, 1))
        mesh(sp, 'mug3', mug3())
        m = b.add_body(name='mug', pos=(0, 0, 0), quat=quat(rz(yaw)))
        g(m, meshname='mug3', rgba=(0.86, 0.2, 0.16, 1))
        S = Scene(640, 480, 30, ss=1, spec=sp)
        S.look((0, -0.62, 0.50), (0, 0, 0.04))
        P, B, C, uv = S.cloud(noise=0.0015, seed=seed)
        np.save(f, P[B == S.bid('mug')])
        S.R.r.close()
    return np.load(f)


np.random.seed(0)
M_ = mug3()
MP, fi = trimesh.sample.sample_surface(M_, 9000, seed=1)
MN = M_.face_normals[fi]
MP = np.array(MP)
tree = cKDTree(MP)


def fit(A, B):
    """best turn and shift that bring A onto B"""
    a, b = A.mean(0), B.mean(0)
    U, _, Vt = np.linalg.svd((A - a).T @ (B - b))
    D = np.diag([1] * (A.shape[1] - 1) + [np.sign(np.linalg.det(Vt.T @ U.T))])
    R = Vt.T @ D @ U.T
    return R, b - R @ a


def icp(S, R, t, n=80, plane=False, eps=1e-6, rec=None):
    """moves the scan S into the model; returns pose scan->model"""
    for k in range(n):
        Q = S @ R.T + t
        d, i = tree.query(Q)
        if rec is not None:
            rec.append((R.copy(), t.copy(), float(np.sqrt((d**2).mean()))))
        if plane:
            N = MN[i]
            A = np.hstack([np.cross(Q, N), N])
            b = -((Q - MP[i]) * N).sum(1)
            x = np.linalg.lstsq(A, b, rcond=None)[0]
            dR = Rot.from_rotvec(x[:3]).as_matrix()
            dt = x[3:]
        else:
            dR, dt = fit(Q, MP[i])
        R, t = dR @ R, dR @ t + dt
        if np.linalg.norm(dt) + 0.05 * np.linalg.norm(dR - np.eye(3)) < eps:
            break
    Q = S @ R.T + t
    d, _ = tree.query(Q)
    return R, t, float(np.sqrt((d**2).mean())), k + 1


YV = -0.9
SV = scan(YV)
SV = SV[np.random.default_rng(0).permutation(len(SV))[:900]]  # handle visible
YH = pi / 2
SH = scan(YH)
SH = SH[np.random.default_rng(0).permutation(len(SH))[:900]]  # handle hidden behind the body


def yawerr(R, y):
    E = R @ rz(y)
    return math.degrees(np.linalg.norm(Rot.from_matrix(E).as_rotvec()))  # scan->model should be rz(-y)


if do('num'):
    print(
        'points',
        len(scan(YV)),
        len(scan(YH)),
        'handle points visible',
        int((np.hypot(*(scan(YV)[:, :2]).T) > 0.0445).sum()),
        int((np.hypot(*(scan(YH)[:, :2]).T) > 0.0445).sum()),
    )
    out = {}
    for a in range(0, 181, 15):
        for pl in (False, True):
            ok = 0
            its = []
            N = 40
            for s in range(N):
                r = np.random.default_rng(100 * a + s)
                sg = r.choice([-1, 1])
                R0 = rz(-YV + sg * math.radians(a))
                t0 = r.normal(size=3)
                t0 *= 0.015 / np.linalg.norm(t0)
                R, t, e, k = icp(SV, R0, t0, 150, pl)
                good = yawerr(R, YV) < 5 and np.linalg.norm(t) < 0.004
                ok += good
                its.append(k)
            out[f'{a}_{int(pl)}'] = [ok / N, float(np.median(its))]
        print(a, out[f'{a}_0'], out[f'{a}_1'])
    J['icp'] = out
    dump()
if do('curve'):
    # distance left after each step, both ways, from the same start
    r1, r2 = [], []
    R0 = rz(-YV + math.radians(35))
    t0 = np.array([0.012, -0.008, 0.006])
    a = icp(SV, R0, t0, 60, False, 0, r1)
    b = icp(SV, R0, t0, 60, True, 0, r2)
    c1 = [1000 * x[2] for x in r1]
    c2 = [1000 * x[2] for x in r2]
    print(np.round(c1[:40:2], 2), np.round(c2[:20], 2))
    print(yawerr(a[0], YV), yawerr(b[0], YV))
    J['icpc'] = [c1[:41], c2[:41]]
    c = [[], []]
    for d in range(-180, 181, 5):
        for k, (S, y) in enumerate(((SV, YV), (SH, YH))):
            R = rz(-y + math.radians(d))
            q, _ = tree.query(S @ R.T)
            c[k].append(1000 * float(np.sqrt((q**2).mean())))
    J['sym'] = c
    print(np.round(c[0][::6], 2), np.round(c[1][::6], 2))
    dump()

# FIGURE D1_part1_slide24_topic5_opener.gif
#        D1, part 1, slide 24 "Lay the model on it" | topic D1.5 Aligning clouds with ICP
#        only this one: python3 D1/D1_part1_pose_estimation_icp.py o5
if do('o5'):
    r = np.random.default_rng(5)
    R0 = Rot.from_rotvec(r.normal(size=3) * 0.28).as_matrix() @ rz(-YV + r.choice([-1, 1]) * math.radians(28))
    t0 = r.normal(size=3)
    t0 *= 0.05 / np.linalg.norm(t0)
    rec = []
    print('o5', icp(SV, R0, t0, 17, True, 0, rec)[2])
    S9 = scan(YV)
    S9 = S9[np.random.default_rng(1).permutation(len(S9))[:5200]]
    Re = rz(-YV)
    _, ii = tree.query(S9 @ Re.T)
    Lg = np.array([-0.3, -0.7, 0.65])
    sS = np.clip(0.62 + 0.42 * (MN[ii] @ Re) @ Lg, 0.4, 1.05)
    from scipy.spatial.transform import Slerp

    path = []
    for a, b in zip(rec[:-1], rec[1:]):
        sl = Slerp([0, 1], Rot.from_matrix([a[0], b[0]]))
        path += [(sl(x).as_matrix(), a[1] + (b[1] - a[1]) * x) for x in (0, 0.33, 0.67)]
    path = [path[0]] * 7 + path + [(rec[-1][0], rec[-1][1])] * 11
    N = len(path)
    fr = []
    for j, (R, t) in enumerate(path):
        X_ = (MP - t) @ R
        a = 0.45 * s_(2 * pi * j / N)
        V = cam((0.34 * s_(a), -0.34 * c_(a), 0.25), (0.0, -0.0, 0.042), 30, 760, 760)
        sh = np.clip(0.55 + 0.5 * (MN @ R) @ Lg, 0.35, 1.05)
        A = np.vstack([X_, S9])
        C = np.vstack([np.array([60, 200, 205]) * sh[:, None], np.array([248, 122, 84]) * sS[:, None]])
        fr.append(splat(np.zeros((760, 760, 3), np.uint8) + np.array(DKB, np.uint8), V, A, np.clip(C, 0, 255).astype(np.uint8), 2.0))
    write_gif([fr[-1]] * 3 + fr, GIF + 'D1_part1_slide24_topic5_opener.gif', 13, 80, dither='none')


# ---- a flat example: an open-end spanner seen by a camera from below
def spanner():
    P = []

    def arcp(cx, cy, r, a0, a1, n):
        return [(cx + r * c_(a), cy + r * s_(a)) for a in np.linspace(math.radians(a0), math.radians(a1), n)]

    # head: circle of radius 58 at (0,0) with a slot opening to the upper left; handle to the right; ring at the end
    P += arcp(0, 0, 58, -18, -165, 34)
    d = np.array([c_(math.radians(195)), s_(math.radians(195))])
    n_ = np.array([-d[1], d[0]])
    a = d * 56 + n_ * 22
    P += [tuple(a)]
    b = -d * 6 + n_ * 22
    P += [tuple(b)]
    P += [tuple(-d * 6 - n_ * 22)]
    P += [tuple(d * 56 - n_ * 22)]
    P += arcp(0, 0, 58, -228, -342, 26)
    P += arcp(300, 0, 38, 155, -155, 40)
    P = np.array(P + [P[0]], float)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    s = np.linspace(0, L[-1], 1200, endpoint=False)
    return np.stack([np.interp(s, L, P[:, i]) for i in (0, 1)], 1) - [140, 0]


def seen(M, lim):
    return M[M[:, 1] < lim]


def start(vis, deg, sh, r, n=80, sg=None):
    Q = vis[np.linspace(0, len(vis) - 1, n).astype(int)] + r.normal(size=(n, 2)) * 1.0
    a0 = math.radians(deg) * (sg or r.choice([-1, 1]))
    R0 = np.array([[c_(a0), -s_(a0)], [s_(a0), c_(a0)]])
    th = r.uniform(0, 2 * pi)
    m = Q.mean(0)
    return (Q - m) @ R0.T + m + sh * np.array([c_(th), s_(th)]), a0


def run2(Q, a0, M, T, n=150):
    for k in range(n):
        d, i = T.query(Q)
        dR, dt = fit(Q, M[i])
        Q = Q @ dR.T + dt
        a0 += math.atan2(dR[1, 0], dR[0, 0])
        if np.hypot(*dt) + 100 * abs(dR[1, 0]) < 1e-4:
            break
    d, _ = T.query(Q)
    return Q, abs((a0 + pi) % (2 * pi) - pi), d.mean(), k + 1


if do('num2'):
    M = spanner()
    T = cKDTree(M)
    out = {}
    for lim in (18, 6):
        for a in range(0, 181, 15):
            N = 200
            ok = 0
            bad = []
            for q_ in range(N):
                r = np.random.default_rng(1000 * a + q_)
                Q, e, d, k = run2(*start(seen(M, lim), a, 10, r), M, T)
                g_ = e < math.radians(3) and d < 1.6
                ok += g_
                if not g_:
                    bad.append(d)
            out[f'{lim}_{a}'] = [ok / N, float(np.median(bad)) if bad else 0]
            print(lim, a, out[f'{lim}_{a}'])
    J['icpstart'] = out
    dump()

# FIGURE D1_part1_slide27_topic5_icpbad.jpg
#        D1, part 1, slide 27 "It walks downhill, not further" | topic D1.5 Aligning clouds with ICP | book: Figure 26.11 (page 402)
#        only this one: python3 D1/D1_part1_pose_estimation_icp.py bad
if do('bad'):
    M = spanner()
    T = cKDTree(M)
    W, H = 1240, 470
    c = Cv(W, H)
    k_ = 1.08
    for j, (deg, tt) in enumerate(((60, 'Start 60° away'), (120, 'Start 120° away'))):
        x0 = j * 632
        c.rrect(x0 + 1, 1, 606, 468, 18, fill=LT)
        S0, a0 = start(seen(M, 18), deg, 10, np.random.default_rng(4), sg=1)
        Q, e, d, k = run2(S0, a0, M, T)
        print(deg, math.degrees(e), d, k)
        px = lambda p: (x0 + 304 + k_ * p[0], 278 - k_ * p[1])
        poly(c, [px(p) for p in M], SENSE, 0.16)
        c.line([px(p) for p in M] + [px(M[0])], SENSE, 5)
        [c.circ(*px(q), 4, fill=ACT, al=0.35) if 0 else c.circ(*px(q), 3.5, fill=GRY) for q in S0]
        [c.circ(*px(q), 7, fill=ACT, stroke=WHITE, w=2) for q in Q]
        c.text(x0 + 24, 46, tt, 34, INK, True)
        c.text(x0 + 582, 46, f'ends at {d:.1f} mm', 34, GRN if d < 2 else ACT, True, 'r')
    x = c.arr()
    cv2.imwrite(AS + 'D1_part1_slide27_topic5_icpbad.jpg', x[..., ::-1], [1, 93])

# FIGURE D1_part1_slide25_topic5_icp.gif
#        D1, part 1, slide 25 "Find a partner, move, repeat" | topic D1.5 Aligning clouds with ICP
#        only this one: python3 D1/D1_part1_pose_estimation_icp.py 2d
if do('2d'):
    W, H = 1240, 600
    M = spanner()
    T = cKDTree(M)
    r = np.random.default_rng(3)
    S, _ = start(seen(M, 18), 48, 0, r, 70, 1)
    S = S + [20, -22]
    R, t = np.eye(2), np.zeros(2)
    fr = []
    err = []
    X0, Y0 = 400, 325
    k_ = 1.55
    px = lambda p: (X0 + k_ * p[0], Y0 - k_ * p[1])

    def frame(Q, step, phase, idx=None):
        c = Cv(W, H)
        c.rrect(1, 1, 798, 598, 18, fill=LT)
        poly(c, [px(p) for p in M], SENSE, 0.16)
        c.line([px(p) for p in M] + [px(M[0])], SENSE, 5)
        if idx is not None:
            [c.line([px(q), px(M[i])], THINK, 3, 0.55) for q, i in zip(Q, idx)]
        [c.circ(*px(q), 7, fill=ACT, stroke=WHITE, w=2) for q in Q]
        c.text(24, 46, 'model', 34, SENSE, True)
        c.text(130, 46, 'and scanned points', 34, ACT, True)
        c.text(830, 50, f'Step {step}', 44, INK, True)
        c.text(830, 98, '1  find the nearest partner', 30, THINK if phase == 1 else GRY, phase == 1)
        c.text(830, 140, '2  move all points together', 30, ACT if phase == 2 else GRY, phase == 2)
        gx, gy, gw, gh = 850, 250, 350, 250
        c.line([(gx, gy), (gx, gy + gh), (gx + gw, gy + gh)], INK, 3)
        c.text(830, 225, 'mean distance', 28, GRY)
        if err:
            pts = [(gx + gw * i / 24, gy + gh - gh * min(1, e / 42)) for i, e in enumerate(err)]
            c.line(pts, ACT, 5) if len(pts) > 1 else None
            c.circ(*pts[-1], 9, fill=ACT, stroke=WHITE, w=3)
            c.text(gx + gw, gy + 34, f'{err[-1]:.1f} mm', 38, ACT, True, 'r')
        c.text(gx + gw, gy + gh + 38, 'steps', 28, GRY, False, 'r')
        return c.arr()

    Q = S.copy()
    steps = 24
    for k in range(steps + 1):
        d, i = T.query(Q)
        err.append(float(d.mean()))
        fr += [frame(Q, k, 1, i)] * (3 if k < 8 else 1)
        if k == steps:
            break
        dR, dt = fit(Q, M[i])
        Q2 = Q @ dR.T + dt
        n = 3 if k < 8 else 1
        for j in range(n):
            fr.append(frame(Q + (Q2 - Q) * ease((j + 1) / n), k, 2))
        Q = Q2
    print('2d err', np.round(err, 2))
    J['icp2'] = err
    dump()
    write_gif([fr[-1]] * 22 + fr, GIF + 'D1_part1_slide25_topic5_icp.gif', 9, 96, dither='none')

# FIGURE D1_part1_slide29_topic5_sym.jpg
#        D1, part 1, slide 29 "When every turn fits" | topic D1.5 Aligning clouds with ICP | book: Figure 26.12 (page 403)
#        only this one: python3 D1/D1_part1_pose_estimation_icp.py sym
if do('sym'):
    ims = []
    for S, y in ((scan(YV), YV), (scan(YH), YH)):
        V = cam((0, -0.40, 0.30), (0, 0, 0.045), 26, 600, 420)
        b = splat(
            np.zeros((420, 600, 3), np.uint8) + np.array(PB, np.uint8),
            V,
            S,
            np.clip(
                np.array([236, 84, 48]) * np.clip(0.55 + 0.5 * (MN[tree.query(S @ rz(-y).T)[1]] @ rz(-y)) @ np.array([-0.45, -0.6, 0.66]), 0.35, 1.1)[:, None],
                0,
                255,
            ).astype(np.uint8),
            2.2,
        )
        ims.append(b)
    cv2.imwrite(AS + 'D1_part1_slide29_topic5_sym.jpg', np.hstack([ims[0], np.full((420, 24, 3), 255, np.uint8), ims[1]])[..., ::-1], [1, 93])
