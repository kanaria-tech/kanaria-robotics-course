import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2, json
from scipy.spatial import cKDTree
from C4_part1_pictures_map_types import fpoly

do = do_(sys.argv[1:])


def p2p(src, dst, g, it=14, dmax=2.0):
    """classical point-to-point ICP, returns all steps"""
    p = np.array(g, float)
    K = cKDTree(dst)
    H = []
    for i in range(it):
        c, s = math.cos(p[2]), math.sin(p[2])
        R_ = np.array([[c, -s], [s, c]])
        m = src @ R_.T + p[:2]
        d, j = K.query(m)
        k = d < max(dmax * 0.72**i, 0.14)
        H.append((p.copy(), m, j, k, float(d[k].mean())))
        a, b = m[k], dst[j[k]]
        A, B = a - a.mean(0), b - b.mean(0)
        U, _, Vt = np.linalg.svd(A.T @ B)
        Q = Vt.T @ np.diag([1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
        t = b.mean(0) - Q @ a.mean(0)
        p = np.r_[Q @ p[:2] + t, p[2] + math.atan2(Q[1, 0], Q[0, 0])]
    return H


# FIGURE C4_part2_topic6_icp.gif
#        C4, part 2 | topic C4.6 LiDAR and LiDAR-inertial odometry
#        only this one: python3 C4/C4_part2_lidar_scan_matching.py icp
if do('icp'):
    ang = np.radians(np.arange(-180, 180, 2.5))
    T = path()
    r = np.random.default_rng(1)
    a, b = T[150], T[162]
    z = rel(a, b)
    A = pts(cast(a, ang, None, 6.0) + r.normal(size=len(ang)) * 0.015, ang)
    B = pts(cast(b, ang, None, 6.0) + r.normal(size=len(ang)) * 0.015, ang)
    g = comp((0.0, -0.55, math.radians(16)), z)
    H_ = p2p(B, A, g, 18, 1.5)
    print([round(h[4] * 100, 1) for h in H_], 'truth', z, 'end', H_[-1][0])
    W, H = 1240, 640
    cx = A.mean(0)
    lo, hi = np.percentile(A, [2, 98], axis=0)
    k = min(800 / (hi[0] - lo[0] + 1.2), 520 / (hi[1] - lo[1] + 1.2))
    m0 = (lo + hi) / 2
    f_ = lambda p: (430 + (p[0] - m0[0]) * k, 360 - (p[1] - m0[1]) * k)
    fr = []

    def draw(M, pairs, i, e, al=1.0, lab=''):
        c = canvas(W, H, [(0, 868, 'Teal: the scan before. Orange: the new scan', ''), (884, 356, f'Round {i}', '')])
        if pairs is not None:
            [c.line([f_(p), f_(q)], GRY, 2, 0.75 * al) for p, q in pairs]
        I_ = lambda p: 12 < f_(p)[0] < 856 and 62 < f_(p)[1] < 628
        [c.circ(*f_(p), 6, fill=SENSE) for p in A if I_(p)]
        [c.circ(*f_(p), 5, fill=ACT) for p in M if I_(p)]
        for t, (n, u) in enumerate((('1  pair', 'each point with its'), ('2  move', 'so that the pairs'), ('3  repeat', 'until nothing'))):
            on = lab == n[3:]
            c.text(908, 284 + 116 * t, n, 36, ACT if on else INK, True)
            c.text(952, 318 + 116 * t, u, 28, GRY)
            c.text(952, 348 + 116 * t, ('nearest neighbour', 'come closer', 'changes any more')[t], 28, GRY)
        c.text(908, 120, 'middle gap', 28, GRY)
        c.text(908, 184, f'{e*100:.0f} cm' if e >= 0.1 else f'{e*100:.1f} cm', 56, ACT if e > 0.08 else GRN, True)
        return c.arr()

    for i in range(10):
        p, M, j, kk, e = H_[i]
        M2 = H_[i + 1][1]
        pr = [(M[q], A[j[q]]) for q in range(len(M)) if kk[q]]
        fr += [draw(M, pr, i + 1, e, 1, 'pair')] * (5 if i < 3 else 2)
        n = 5 if i < 3 else 3
        for u in range(1, n + 1):
            w = ease(u / n)
            fr.append(draw(M * (1 - w) + M2 * w, None, i + 1, e * (1 - w) + H_[i + 1][4] * w, 1, 'move'))
    fr.append(draw(H_[-1][1], None, 18, H_[-1][4], 1, 'repeat'))
    write_gif(fr, GIF + 'C4_part2_topic6_icp.gif', 10, 64, dither='none', hold_last=20)
if do('basin'):
    ang = np.radians(np.arange(-180, 180, 4.0))
    T = path()
    r = np.random.default_rng(2)
    idx = r.choice(np.arange(20, len(T) - 20), 24, False)
    S = []
    for i in idx:
        a, b = T[i], T[i + 10]
        S.append(
            (rel(a, b), pts(cast(a, ang, None, 6.0) + r.normal(size=len(ang)) * 0.02, ang), pts(cast(b, ang, None, 6.0) + r.normal(size=len(ang)) * 0.02, ang))
        )

    def ok(d, th):
        n = 0
        t = 0

    J = {'d': [], 'a': []}
    D = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.25, 1.5, 2.0]
    An = [0, 10, 20, 30, 40, 50, 60, 75, 90]
    for D_, nm in ((D, 'd'), (An, 'a')):
        for v in D_:
            n = t = 0
            for z, A, B in S:
                for q in range(4):
                    f = q * pi / 2 + 0.4
                    g = (z[0] + v * c_(f), z[1] + v * s_(f), z[2]) if nm == 'd' else (z[0], z[1], z[2] + math.radians(v) * (1 if q % 2 else -1))
                    if nm == 'a' and q > 1:
                        continue
                    e = icp(B, A, g, 30, dmax=2.5)
                    e = rel(z, e)
                    n += np.hypot(e[0], e[1]) < 0.12 and abs(e[2]) < 0.06
                    t += 1
            J[nm].append(round(100 * n / t))
    J['D'], J['A'] = D, An
    print(J)
    json.dump(J, open('C4/C4_part2_scan_matching_basin.json', 'w'))

# FIGURE C4_part2_topic6_corridor.gif
#        C4, part 2 | topic C4.6 LiDAR and LiDAR-inertial odometry
#        only this one: python3 C4/C4_part2_lidar_scan_matching.py corr
if do('corr'):
    seg = rect(0, 0, 24, 2.4)
    ang = np.radians(np.arange(-180, 180, 3.0))
    r = np.random.default_rng(4)
    a = (9.0, 1.2, 0.0)
    b = (9.8, 1.2, 0.0)
    ra = cast(a, ang, seg, 5.0)
    rb = cast(b, ang, seg, 5.0)
    A = pts(ra + r.normal(size=len(ang)) * 0.02, ang)
    B = pts(rb + r.normal(size=len(ang)) * 0.02, ang)

    def cost(dx, dy):  # average distance of the new points to the nearer one of the two walls (y = -1.2 m and +1.2 m as seen from the robot)
        m = B + [dx, dy]
        return np.abs(np.abs(m[:, 1]) - 1.2).mean() * 100

    xs = np.linspace(-1.2, 1.2, 61)
    al = [cost(0.8 + x, 0) for x in xs]
    ac = [cost(0.8, x) for x in xs]
    print('along', min(al), max(al), 'across', min(ac), max(ac))
    W, H = 1240, 600
    fr = []
    N = 60
    for k in range(N):
        s = 0.9 * s_(2 * pi * k / N)
        c = canvas(W, H, [(0, 1240, 'A smooth corridor, two scans: how far are the points from the walls?', '')])
        f_ = lambda p: (430 + p[0] * 66, 190 - p[1] * 66)
        for y in (-1.2, 1.2):
            c.line([(20, f_((0, y))[1]), (1220, f_((0, y))[1])], LINE, 14)
        [c.circ(*f_(p), 6, fill=SENSE) for p in A]
        [c.circ(*f_(p + [0.8 + s, 0]), 4.5, fill=ACT) for p in B]
        x, y = f_((0, 0))
        c.circ(x, y, 14, fill=SENSE)
        x, y = f_((0.8 + s, 0))
        c.circ(x, y, 14, fill=ACT)
        c.arrow(x + 26, y, x + 82, y, ACT, 4, 16)
        c.arrow(x - 26, y, x - 82, y, ACT, 4, 16)
        x0, y0, w, h = 110, 560, 440, 190
        for ox, q, t, col, v in ((0, al, 'slide along the corridor', ACT, s), (600, ac, 'slide across', GRN, 0)):
            X0 = x0 + ox
            c.line([(X0, y0 - h), (X0, y0), (X0 + w, y0)], LINE, 3)
            g = lambda i: (X0 + w * (xs[i] + 1.2) / 2.4, y0 - h * min(1, q[i] / 100) * 1.0 - 4)
            c.line([g(i) for i in range(61)], col, 6)
            i = int(round((v + 1.2) / 2.4 * 60))
            c.circ(*g(i), 11, fill=INK)
            c.text(X0 + w / 2, y0 - h - 14, t, 32, INK, True, 'c')
        c.text(40, 560 - 95, 'gap', 28, GRY)
        c.text(330, y0 - 40, 'the same everywhere', 29, ACT, True, 'c')
        c.text(930, y0 - 120, 'clear valley', 29, GRN, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic6_corridor.gif', 12, 64, dither='none')

# FIGURE C4_part2_topic6_bent.gif
#        C4, part 2 | topic C4.6 LiDAR and LiDAR-inertial odometry
#        only this one: python3 C4/C4_part2_lidar_scan_matching.py deskew
if do('deskew'):
    # one laser turn takes 0.1 s while the robot turns with 180 deg/s and drives 1 m/s
    na = 180
    seg = rect(0, 0, 7, 5) + rbox(5.4, 1.4, 1, 1, 0.3) + rect(0, 3.6, 1.2, 5)
    p0 = np.array([2.6, 2.2, 0.35])
    w = math.radians(180)
    v = 1.0
    P = []
    raw = []
    fix = []
    r = np.random.default_rng(5)
    for i in range(na):
        t = 0.1 * i / na
        p = np.array([p0[0] + v * t * c_(p0[2] + w * t / 2), p0[1] + v * t * s_(p0[2] + w * t / 2), p0[2] + w * t])
        an = np.array([2 * pi * i / na - pi])
        d = cast(p, an, seg, 9.0)[0] + r.normal() * 0.008
        q = (d * c_(an[0]), d * s_(an[0]))
        raw.append(comp(p0, (q[0], q[1], 0))[:2])
        fix.append(comp(p, (q[0], q[1], 0))[:2])
        P.append(p)
    raw, fix = np.array(raw), np.array(fix)
    from C4_part1_animations_localisation import SEG as _

    D = lambda Q: np.array(
        [
            min(
                (
                    abs((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])) / np.linalg.norm(np.array(b) - a)
                    if 0 <= np.dot(q - np.array(a), np.array(b) - a) <= np.dot(np.array(b) - a, np.array(b) - a)
                    else 9
                )
                for a, b in seg
            )
            for q in Q
        ]
    )
    print('raw mean cm', D(raw).mean() * 100, 'max', D(raw).max() * 100, 'fixed', D(fix).mean() * 100)
    W, H = 1240, 560
    fr = []
    V = [View(30, 96, 560, (-0.3, -0.3, 7.3, 5.3)), View(650, 96, 560, (-0.3, -0.3, 7.3, 5.3))]
    for k in range(0, na + 1, 3):
        c = canvas(
            W,
            H,
            [
                (0, 612, 'Drawn as if the robot stood still', 'the walls are bent, start and end do not meet'),
                (628, 612, 'Every beam at its own moment', 'the walls are straight'),
            ],
        )
        for vi, (vv, Q) in enumerate(zip(V, (raw, fix))):
            for a, b in seg:
                c.line([vv(a), vv(b)], LINE, 5)
            for q in Q[:k]:
                c.circ(*vv(q), 5, fill=ACT if vi == 0 else SENSE)
            pp = P[min(k, na - 1)]
            bot(c, vv, pp, 0.24)
            if k < na:
                c.line([vv(pp), vv(Q[k])], ACT if vi == 0 else SENSE, 2, 0.5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic6_bent.gif', 12, 64, dither='none', hold_last=20)

# FIGURE C4_part2_topic6_scans.gif
#        C4, part 2 | topic C4.6 LiDAR and LiDAR-inertial odometry
#        only this one: python3 C4/C4_part2_lidar_scan_matching.py acc
if do('acc'):
    from C4_part1_pictures_map_types import Pj, P as PC, L as LC, O_ as OC
    from matplotlib import colormaps

    Z = np.load('/tmp/robotics/C4/cloud.npz')
    K = Z['K']
    S_ = 760
    r = np.random.default_rng(0)
    k = (PC[:, 2] < 2.45) & (PC[:, 1] > 0.12)
    P_, O, L = PC[k], OC[k], LC[k]
    vk = np.floor(P_ / 0.07).astype(int)
    _, ii = np.unique(vk, axis=0, return_index=True)
    P_, O, L = P_[ii], O[ii], L[ii]
    print(len(P_))
    cm = (colormaps['viridis'](np.clip(P_[:, 2] / 2.3, 0, 1))[:, :3] * 255).astype(np.uint8)
    W, H = 980, 600
    fr = []
    N = 38
    for i in range(N):
        n = len(K) * min(1, (i + 1) / 30)
        az = -pi / 2 + 0.42 * s_(2 * pi * i / N)
        e = (8 + 15.5 * c_(az), 4.6 + 15.5 * s_(az), 13.5)
        pj = Pj(e, (8, 4.7, 0.2), 34, W, H)
        a = np.empty((H, W, 3), np.uint8)
        a[:] = (23, 33, 43)
        m = O < n
        now = O == int(min(n, len(K) - 1))
        a = pj.dots(a, P_[m], cm[m], 0.019)
        a = pj.dots(a, P_[now & m] + [0, 0, 0.01], np.tile(np.uint8([[255, 140, 90]]), ((now & m).sum(), 1)), 0.021) if n < len(K) else a
        q = K[int(min(n, len(K) - 1))]
        c = from_arr(a)
        x, y, _ = pj(np.array([q[0], q[1], 0.2]))
        c.circ(x[0], y[0], 12, fill=WHITE)
        c.circ(x[0], y[0], 7, fill=ACT)
        c.text(24, 46, f'{int(min(n,len(K)))} scans', 34, WHITE, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic6_scans.gif', 8, 48, dither='none', hold_last=6)
