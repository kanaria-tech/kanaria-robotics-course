import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from C3_part1_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/C3/C3_part1_camera_numbers.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
from matplotlib import colormaps

TUR = (colormaps['turbo'](np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)
CA = '/tmp/robotics/C3/'


def chart(g, sz, o=(0, 0)):
    pass


def tur(z, lo, hi):
    t = np.clip((z - lo) / (hi - lo), 0, 1)
    return TUR[(238 - t * 220).astype(int)]


# ---- picture + depth -> coloured points
def cloud():
    f = CA + 'cloud.npz'
    if not os.path.exists(f):
        q = R3(480, 360, 56, 2)
        q.pose(0, 0, 0.03, 0.72, -0.12)
        im = q.rgb()
        z = q.depth()
        z = cv2.resize(z, (480, 360), interpolation=cv2.INTER_NEAREST)
        yy, xx = np.mgrid[0:360, 0:480]
        F = q.f
        X = (xx - 239.5) / F * z
        Y = (yy - 179.5) / F * z
        P = q.P
        pts = P.c + z[..., None] * P.f + X[..., None] * P.r - Y[..., None] * P.u
        np.savez(f, pts=pts, im=im, z=z, c=P.c, f=P.f, r=P.r, u=P.u, F=F)
    return np.load(f)


def splat(P, pts, col, S, bg, rad=2, W=None):
    W = W or S
    a = np.empty((S, W, 3), np.uint8)
    a[:] = bg
    v = pts - P.c
    d = v @ P.f
    k = d > 0.2
    v, d, col = v[k], d[k], col[k]
    x = (P.w / 2 + P.k * (v @ P.r) / d).astype(int)
    y = (P.h / 2 - P.k * (v @ P.u) / d).astype(int)
    o = np.argsort(-d)
    x, y, col = x[o], y[o], col[o]
    for i in range(-(rad // 2), rad - rad // 2):
        for j in range(-(rad // 2), rad - rad // 2):
            X, Y = x + i, y + j
            m = (X >= 0) & (X < W) & (Y >= 0) & (Y < S)
            a[Y[m], X[m]] = col[m]
    return a


def frustum(c, P, Q, L=0.55, col=AMB, w=5):
    h = 180 / Q['F'] * L
    b = 240 / Q['F'] * L
    cs = [Q['c'] + Q['f'] * L + sx * Q['r'] * b + sy * Q['u'] * h for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    o = P(Q['c'])
    q = [P(p) for p in cs]
    [c.line([o, p], col, w) for p in q]
    c.line(q + [q[0]], col, w)


# FIGURE C3_part1_slide05_topic1_opener.gif
#        C3, part 1: "How far away is that?" | C3.1 Camera model, stereo and depth
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py o1
if do('o1'):
    Q = cloud()
    pts = Q['pts'].reshape(-1, 3)
    col = Q['im'].reshape(-1, 3)
    k = Q['z'].ravel() < 5.6
    pts, col = pts[k], col[k]
    S = 760
    fr = []
    N = 60
    for k in range(N):
        u = 2 * pi * k / N
        P = Cam([2.3, 0, 0.75], 8.6, 35 * s_(u) - 8, -24 - 7 * c_(u), 32, S, S)
        a = splat(P, pts, col, S, DKB, 3)
        e_ = np.clip(np.minimum(np.arange(S), np.arange(S)[::-1]) / 80.0, 0, 1)[:, None]
        VG = np.minimum(e_, e_.T)[..., None]
        a = (a * VG + np.array(DKB) * (1 - VG)).astype(np.uint8)
        c = from_arr(a)
        frustum(c, P, Q)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part1_slide05_topic1_opener.gif', 15, 128, dither='none')
    cv2.imwrite(CA + 'v1.jpg', fr[8][..., ::-1])

# FIGURE C3_part1_slide03_opening_rgb.jpg
#        C3, part 1: "Every pixel becomes a point"; "How far is it, with one eye closed?" | C3.1 Camera model, stereo and depth | book: topic1_room.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py rgbd
# FIGURE C3_part1_slide11_topic1_dep.jpg
#        C3, part 1: "Every pixel becomes a point" | C3.1 Camera model, stereo and depth | book: topic1_depth.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py rgbd
# FIGURE C3_part1_slide11_topic1_cloud.jpg
#        C3, part 1: "Every pixel becomes a point"; "What a robot does with a point cloud" | C3.1 Camera model, stereo and depth | book: topic1_cloud.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py rgbd
if do('rgbd'):
    Q = cloud()
    wr('C3_part1_slide03_opening_rgb.jpg', Q['im'])
    wr('C3_part1_slide11_topic1_dep.jpg', tur(Q['z'], 0.6, 5))
    pts = Q['pts'].reshape(-1, 3)
    col = Q['im'].reshape(-1, 3)
    P = Cam([2.3, 0, 0.6], 6.6, 52, -32, 32, 960, 720)
    a = splat(P, pts, col, 720, PB, 3, 960)
    c = from_arr(a)
    frustum(c, P, Q, 0.6, ACT)
    wr('C3_part1_slide11_topic1_cloud.jpg', c.arr())
# ---- stereo for real

# FIGURE C3_part1_slide10_topic1_st_d.jpg
#        C3, part 1: "Where stereo finds no answer" | C3.1 Camera model, stereo and depth | book: topic1_stereo.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py stereo
if do('stereo'):
    f = CA + 'st.npz'
    if not os.path.exists(f):
        q = R3(960, 600, 50, 2)
        B = 0.12
        q.pose(0, B / 2, 0.02, 0.62, -0.03)
        l = q.rgb()
        zl = cv2.resize(q.depth(), (960, 600), interpolation=cv2.INTER_NEAREST)
        q.look(q.P.c + q.P.r * B, q.P.c + q.P.r * B + q.P.f)
        r = q.rgb()
        np.savez(f, l=l, r=r, z=zl, F=q.f)
    Q = np.load(f)
    F = float(Q['F'])
    r = np.random.default_rng(0)
    L = np.clip(Q['l'] + r.normal(size=Q['l'].shape) * 2, 0, 255).astype(np.uint8)
    R_ = np.clip(Q['r'] + r.normal(size=Q['r'].shape) * 2, 0, 255).astype(np.uint8)
    m = cv2.StereoSGBM_create(0, 96, 5, 8 * 25, 32 * 25, 1, 63, 12, 100, 2)
    D = m.compute(L[..., ::-1], R_[..., ::-1]).astype(np.float32) / 16
    true = F * 0.12 / Q['z']
    ok = D > 1
    err = np.abs(D - true)
    zE = F * 0.12 / np.maximum(D, 1)
    J['stereo'] = dict(F=F, valid=float(ok.mean()), good=float(((err < 1) & ok).mean()), good_of_valid=float((err < 1)[ok].mean()))
    print(J['stereo'])
    wall = (Q['z'] > 4.6) & (np.mgrid[0:600, 0:960][0] < 330)
    print('back wall found', ok[wall].mean(), 'good', ((err < 1) & ok)[wall].mean())
    J['stereo']['wall'] = float(((err < 1) & ok)[wall].mean())
    near = Q['z'] < 3.2
    J['stereo']['near'] = float(((err < 1) & ok)[near].mean())
    print('near', J['stereo']['near'])
    dc = tur(np.where(ok, zE, 9), 0.8, 5.2)
    dc[~ok] = (23, 33, 43)
    wr('C3_part1_slide10_topic1_st_d.jpg', dc)


# ---- flow while driving forwards : LK on rendered frames
def drive(n=100, w=640, h=400, fv=62):
    """closed drive through the room; returns pictures, depths, poses"""
    f = CA + 'drive.npz'
    if not os.path.exists(f):
        q = R3(w, h, fv, 1)
        im = []
        z = []
        po = []
        for k in range(n):
            u = k / (n - 1)
            x = 0.55 + 0.95 * c_(2 * pi * u + pi) + 0.4
            y = 0.55 * s_(2 * pi * u) * 1.0 - 0.15
            a = 0.28 * s_(2 * pi * u + 0.6) + 0.10
            q.pose(x, y, a, 0.6)
            im.append(q.fast())
            z.append(q.depth().astype(np.float32))
            po.append((x, y, a))
        np.savez(f, im=np.array(im), z=np.array(z), po=np.array(po), F=q.f)
    Q = dict(np.load(f))
    Q['im'][(Q['im'] == 0).all(-1)] = (200, 215, 225)
    return Q


# FIGURE C3_part1_slide26_topic7_flow.gif
#        C3, part 1: "Optical flow: where do the pixels go?"; "Near points run fast, far points slowly" | C3.7 Features, optical flow, visual odometry | book: topic7_flow.png
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py flow
if do('flow'):
    f = CA + 'fwd.npz'
    if not os.path.exists(f):
        q = R3(800, 500, 62, 1)
        im = []
        [im.append(q.pose(-0.6 + 1.9 * k / 47, -0.15, 0.05, 0.6).fast()) for k in range(48)]
        np.savez(f, im=np.array(im))
    I = np.load(f)['im'].copy()
    I[(I == 0).all(-1)] = (200, 215, 225)
    G = [cv2.cvtColor(i, cv2.COLOR_RGB2GRAY) for i in I]
    fr = []
    for k in range(47):
        p = cv2.goodFeaturesToTrack(G[k], 170, 0.01, 18)
        q, st, _ = cv2.calcOpticalFlowPyrLK(G[k], G[k + 1], p, None, winSize=(25, 25), maxLevel=3)
        b, s2, _ = cv2.calcOpticalFlowPyrLK(G[k + 1], G[k], q, None, winSize=(25, 25), maxLevel=3)
        good = (st.ravel() == 1) & (np.abs(b - p).max((1, 2)) < 0.7)
        c = from_arr((I[k] * 0.62 + 30).astype(np.uint8))
        for a, e in zip(p[good, 0], q[good, 0]):
            v = e - a
            L = np.hypot(*v)
            if L < 0.15 or L > 40:
                continue
            t = a + v * 4
            col = tuple(TUR[int(min(1, L / 9) * 225) + 18] / 255.0)
            c.line([tuple(a), tuple(t)], col, 3.5)
            c.circ(*a, 4, fill=col)
        fr.append(c.arr())
    write_gif(fr[20:] + fr[:20], GIF + 'C3_part1_slide26_topic7_flow.gif', 10, 128, dither='none')
# ---- visual odometry for real: features + depth + PnP with RANSAC, frame to frame

# FIGURE C3_part1_slide29_topic7_vo.gif
#        C3, part 1: "Visual odometry: count steps with a camera"; "Small errors add up" | C3.7 Features, optical flow, visual odometry | book: topic7_odometry.png
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py vo
if do('vo'):
    Q = drive()
    I = Q['im']
    Z = Q['z']
    po = Q['po']
    F = float(Q['F'])
    K = np.array([[F, 0, 319.5], [0, F, 199.5], [0, 0, 1.0]])
    G = [cv2.cvtColor(i, cv2.COLOR_RGB2GRAY) for i in I]
    r = np.random.default_rng(1)

    def pose(p):
        x, y, a = p
        f = np.array([c_(a), s_(a), 0])
        rt = np.array([s_(a), -c_(a), 0])
        R = np.column_stack([rt, [0, 0, -1.0], f])
        return R, np.array([x, y, 0.6])

    R0, t0 = pose(po[0])
    T = np.eye(4)
    T[:3, :3] = R0
    T[:3, 3] = t0
    est = [t0.copy()]
    kp = []
    inl = []
    for k in range(len(I) - 1):
        p = cv2.goodFeaturesToTrack(G[k], 300, 0.008, 12)
        q, st, _ = cv2.calcOpticalFlowPyrLK(G[k], G[k + 1], p, None, winSize=(21, 21), maxLevel=3)
        p, q = p[st.ravel() == 1, 0], q[st.ravel() == 1, 0]
        z = Z[k][np.clip(p[:, 1].round().astype(int), 0, 399), np.clip(p[:, 0].round().astype(int), 0, 639)]
        z = z * (1 + r.normal(size=len(z)) * 0.01)
        X = np.column_stack([(p[:, 0] - 319.5) / F * z, (p[:, 1] - 199.5) / F * z, z])
        ok, rv, tv, ii = cv2.solvePnPRansac(X, q, K, None, reprojectionError=1.2, iterationsCount=200)
        D = np.eye(4)
        D[:3, :3] = cv2.Rodrigues(rv)[0]
        D[:3, 3] = tv.ravel()
        T = T @ np.linalg.inv(D)
        est.append(T[:3, 3].copy())
        kp.append((p, ii.ravel()))
        inl.append(len(ii) / len(p))
    est = np.array(est)
    L = np.hypot(*np.diff(po[:, :2], axis=0).T).sum()
    e = np.hypot(*(est[:, :2] - po[:, :2]).T)
    J['vo'] = dict(L=float(L), end=float(e[-1]), mx=float(e.max()), inl=float(np.mean(inl)), n=len(I))
    print(J['vo'])
    fr = []
    X = lambda p: (752 + p[0] * 222, 238 - p[1] * 222)
    for k in range(len(I) - 1):
        c = Cv(1240, 560)
        panel(c, 0, 660, 560, 'What the camera sees')
        panel(c, 680, 560, 560, 'From above')
        a = c.arr()
        a[80:480, 10:650] = I[k]
        c = from_arr(a)
        p, ii = kp[k]
        [c.circ(10 + x, 80 + y, 3.4, fill=AMB) for x, y in p[ii][:150]]
        c.text(24, 528, f'{len(ii)} points followed', 30, GRY)
        c.line([X(p) for p in po[:, :2]], LINE, 3)
        c.line([X(p) for p in po[: k + 2, :2]], SENSE, 8, 0.55)
        c.line([X(p) for p in est[: k + 2, :2]], ACT, 4)
        x, y = X(est[k + 1])
        c.bot(x, y, -po[k + 1, 2], 20)
        c.text(704, 480, 'truth', 30, SENSE, True)
        c.text(790, 480, 'calculated from pictures', 30, ACT, True)
        c.text(704, 528, f'driven {np.hypot(*np.diff(po[:k+2,:2],axis=0).T).sum():.1f} m, error {e[k+1]*100:.0f} cm', 32, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part1_slide29_topic7_vo.gif', 12, 160, dither='none', hold_last=20)
# ---- matching two pictures

# FIGURE C3_part1_slide23_topic7_m_all.jpg
#        C3, part 1: "Finding the same points in another picture" | C3.7 Features, optical flow, visual odometry | book: topic7_all_pairs.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py match
# FIGURE C3_part1_slide25_topic7_m_in.jpg
#        C3, part 1: "After the vote: 76 pairs that agree" | C3.7 Features, optical flow, visual odometry | book: topic7_good_pairs.jpg
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py match
if do('match'):
    f = CA + 'mt.npz'
    if not os.path.exists(f):
        q = R3(800, 560, 58, 2)
        a = q.pose(-0.2, -0.5, 0.16, 0.7).rgb()
        b = q.pose(0.25, 0.55, -0.10, 0.62).rgb()
        np.savez(f, a=a, b=b)
    Q = np.load(f)
    A_, B_ = Q['a'], Q['b']
    ga, gb = [cv2.cvtColor(i, cv2.COLOR_RGB2GRAY) for i in (A_, B_)]
    o = cv2.SIFT_create(700)
    ka, da = o.detectAndCompute(ga, None)
    kb, db = o.detectAndCompute(gb, None)
    m = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True).match(da, db)
    pa = np.float32([ka[i.queryIdx].pt for i in m])
    pb = np.float32([kb[i.trainIdx].pt for i in m])
    Fm, ms = cv2.findFundamentalMat(pa, pb, cv2.FM_RANSAC, 1.5, 0.999)
    ms = ms.ravel() == 1
    J['match'] = dict(ka=len(ka), kb=len(kb), m=len(m), inl=int(ms.sum()))
    print(J['match'])
    r = np.random.default_rng(3)
    im = np.full((560, 1620, 3), 255, np.uint8)
    im[:, :800] = A_
    im[:, 820:] = B_
    for name, sel in (('all', np.arange(len(m))), ('in', np.where(ms)[0])):
        c = from_arr((im * 0.75 + 58).astype(np.uint8))
        s = r.permutation(sel)[:90]
        for i in s:
            c.line([tuple(pa[i]), (820 + pb[i][0], pb[i][1])], GRN if ms[i] else ACT, 2.2, 0.85)
            [c.circ(x, y, 4, fill=GRN if ms[i] else ACT) for x, y in (pa[i], (820 + pb[i][0], pb[i][1]))]
        wr(full_name(f'c3_m_{name}.jpg'), c.arr())
# ---- flat, edge, corner

# FIGURE C3_part1_slide22_topic7_patch.png
#        C3, part 1: "Which points are worth following?" | C3.7 Features, optical flow, visual odometry | book: topic7_corner.png
#        only this one: python3 C3/C3_part1_camera_depth_stereo_and_flow.py patch
if do('patch'):
    im = cv2.imread(room_png())
    g_ = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) + np.random.default_rng(0).normal(size=im.shape[:2]) * 1.5
    S = 14
    W = 11
    pts = [('flat', (225, 88)), ('edge', (284, 168)), ('corner', (285, 111))]
    c = Cv(1240, 560)
    for i, (n, (x, y)) in enumerate(pts):
        X0 = i * 420
        panel(
            c,
            X0,
            400,
            560,
            {'flat': 'Flat wall', 'edge': 'Edge', 'corner': 'Corner'}[n],
            {'flat': 'could be anywhere', 'edge': 'slides along the edge', 'corner': 'found again'}[n],
        )
        P = g_[y - W : y + W + 1, x - W : x + W + 1]
        E = np.array([[((g_[y + v - W : y + v + W + 1, x + u - W : x + u + W + 1] - P) ** 2).mean() for u in range(-S, S + 1)] for v in range(-S, S + 1)])
        E = np.sqrt(E)
        a = c.arr()
        pc = cv2.resize(im[y - W - 14 : y + W + 15, x - W - 14 : x + W + 15][..., ::-1], (190, 190), interpolation=cv2.INTER_NEAREST)
        a[110:300, X0 + 105 : X0 + 295] = pc
        e = np.clip(E / (30 if n != 'flat' else 30), 0, 1)
        hm = (np.array(INK) * 255 * (1 - e[..., None]) + np.array([0.95, 0.96, 0.97]) * 255 * e[..., None]).astype(np.uint8)
        hm = cv2.resize(hm, (190, 190), interpolation=cv2.INTER_NEAREST)
        a[345:535, X0 + 105 : X0 + 295] = hm
        c = from_arr(a)
        k = 190 / 51
        c.rrect(X0 + 105 + 14 * k, 110 + 14 * k, 23 * k, 23 * k, 3, stroke=ACT, lw=5)
        c.text(X0 + 24, 332, 'similar places (dark)', 27, GRY)
    wr('C3_part1_slide22_topic7_patch.png', c.arr())
json.dump(J, open(JP, 'w'), default=float)
