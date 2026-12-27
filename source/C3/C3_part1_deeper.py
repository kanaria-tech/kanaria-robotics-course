"""Figures and measurements of the slides "Go deeper" of lecture C3, part 1 (C3.G1 to C3.G10).
python3 C3/C3_part1_deeper.py name ...   (calib corner track ratio epi tri2 stereo flip tries aug pr)
All results are written to C3_part1_deeper.json; the slides and the chapter take their numbers from there."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C3_part1_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/C3/C3_part1_deeper.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
YE = (0.75, 0.47, 0.05)
grey = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
CA = '/tmp/robotics/C3/'


def save(n, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + n, a[..., ::-1], [1, 94] if n.endswith('jpg') else [])
    print(n, a.shape[1], 'x', a.shape[0])


def paste(c, im, x, y):
    a = c.arr()
    h, w = im.shape[:2]
    a[y : y + h, x : x + w] = im
    return from_arr(a)


def axes2(c, x0, y0, x1, y1, xs, ys, X_, Y_, xt, yt, fx=str, fy=str, sz=30):
    [c.line([(x0, Y_(v)), (x1, Y_(v))], LINE, 2) for v in ys]
    [c.text(x0 - 12, Y_(v) + 10, fy(v), sz, GRY, al='r') for v in ys]
    [c.text(X_(v), y0 + 38, fx(v), sz, GRY, al='c') for v in xs]
    c.line([(x0, y0), (x1, y0)], INK, 3)
    c.text(x1, y0 + 78, xt, sz, INK, al='r')
    c.text(x0, y1 - 22, yt, sz, INK, True)


# FIGURE C3_part1_G1_distortion.jpg
#        C3, part 1: "From the world to the pixel, with lens errors" | Go deeper | book: G1_distortion.jpg
#        only this one: python3 C3/C3_part1_deeper.py calib
if do('calib'):
    K = np.array([[554.3, 0, 322.0], [0, 552.0, 237.0], [0, 0, 1]])
    dist = np.array([-0.30, 0.09, 0.0008, -0.0005, 0.0])
    im = near_npz()['im']
    # the picture that a lens with this distortion makes of the same scene
    u, v = np.meshgrid(np.arange(640, dtype=np.float32), np.arange(480, dtype=np.float32))
    n = cv2.undistortPoints(np.stack([u, v], -1).reshape(-1, 1, 2), K, dist).reshape(480, 640, 2)
    wide = cv2.copyMakeBorder(im, 200, 200, 200, 200, cv2.BORDER_REPLICATE)
    q = R3(1040, 880, 2 * math.degrees(math.atan(440 / F_)), 1)
    wide = near(q).rgb()
    mx, my = (n[..., 0] * F_ + 520).astype(np.float32), (n[..., 1] * F_ + 440).astype(np.float32)
    b = cv2.remap(wide, mx, my, cv2.INTER_LINEAR)
    r0 = np.hypot(320 / 554.3, 240 / 552.0)
    J['dist'] = dict(k1=dist[0], k2=dist[1], corner=float((r0 * (1 + dist[0] * r0**2 + dist[1] * r0**4) - r0) * 554.3), half=float((r0 / 2 * (1 + dist[0] * r0**2 / 4 + dist[1] * r0**4 / 16) - r0 / 2) * 554.3))
    c = Cv(1240, 520)
    A = c.arr()
    A[50:500, 0:600] = cv2.resize(b, (600, 450), interpolation=cv2.INTER_AREA)
    A[50:500, 640:1240] = cv2.resize(cv2.undistort(b, K, dist), (600, 450), interpolation=cv2.INTER_AREA)
    c = from_arr(A)
    c.text(300, 36, 'from the lens: straight edges are bent', 32, INK, True, 'c')
    c.text(940, 36, 'after the correction', 32, INK, True, 'c')
    save('C3_part1_G1_distortion.jpg', c)
    # calibration with a board of 9 x 6 inner corners, 25 mm squares, corners found with an error of 0.2 pixels
    r = np.random.default_rng(2)
    O = np.float32([[x * 0.025, y * 0.025, 0] for y in range(6) for x in range(9)])
    ctr = O.mean(0)
    turned = []  # the real angle between the board and the chip in every picture

    def view(tilt):
        # tilt limits each of the two turns (around x and around y). Together the board can be tilted by more: up to about 1.4 times the limit
        for _ in range(1000):
            a = r.uniform(-tilt, tilt, 3) * [1, 1, 0.6]
            Rm = cv2.Rodrigues(np.radians(a))[0]
            z = r.uniform(0.28, 0.55)
            t = np.array([r.uniform(-0.45, 0.45) * z, r.uniform(-0.32, 0.32) * z, z]) - Rm @ ctr
            p = cv2.projectPoints(O, cv2.Rodrigues(Rm)[0], t, K, dist)[0].reshape(-1, 2)
            if p[:, 0].min() > 6 and p[:, 0].max() < 633 and p[:, 1].min() > 6 and p[:, 1].max() < 473:
                turned.append(math.degrees(math.acos(Rm[2, 2])))
                return (p + r.normal(size=p.shape) * 0.2).astype(np.float32)
        raise SystemExit('no view')

    out = []
    for name, tilt, ns in (('up to 40° around each axis', 40, (3, 5, 10, 20, 40)), ('up to 2° around each axis', 2, (20,))):
        for nv in ns:
            f, cx, rm, k1 = [], [], [], []
            for _ in range(40):
                P = [view(tilt) for _ in range(nv)]
                e, K2, d2, _, _ = cv2.calibrateCamera([O] * nv, [p.reshape(-1, 1, 2) for p in P], (640, 480), None, None)
                f.append(K2[0, 0]), cx.append(K2[0, 2]), rm.append(e), k1.append(d2.ravel()[0])
            f, cx = np.array(f), np.array(cx)
            out.append((name, nv, float(np.sqrt(np.mean((f - 554.3) ** 2))), float(np.sqrt(np.mean((cx - 322) ** 2))), float(np.mean(rm)), float(np.std(k1))))
            print([round(v, 2) if isinstance(v, float) else v for v in out[-1]])
        J.setdefault('tilt', {})[name] = dict(limit=tilt, median=float(np.median(turned)), largest=max(turned), pictures=len(turned))
        print(J['tilt'][name])
        turned.clear()
    J['calib'] = out

# FIGURE C3_part1_G2_corner.png
#        C3, part 1: "How corners are measured" | Go deeper | book: G2_corner.png
#        only this one: python3 C3/C3_part1_deeper.py corner
if do('corner'):
    im = cv2.imread(room_png())
    g_ = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) + np.random.default_rng(0).normal(size=im.shape[:2]).astype(np.float32) * 1.5
    g_ /= 255
    Ix, Iy = cv2.Sobel(g_, cv2.CV_32F, 1, 0, scale=1 / 8), cv2.Sobel(g_, cv2.CV_32F, 0, 1, scale=1 / 8)
    W = lambda a: cv2.boxFilter(a, -1, (23, 23))  # the mean over the window: M in the lecture is a mean, too
    a, b, d = W(Ix * Ix), W(Ix * Iy), W(Iy * Iy)
    t, q = a + d, np.sqrt((a - d) ** 2 + 4 * b * b)
    l1, l2 = (t + q) / 2, (t - q) / 2
    k = 0.05
    R_ = l1 * l2 - k * (l1 + l2) ** 2
    J['corner'] = {}
    pts = [('flat', (225, 88)), ('edge', (284, 168)), ('corner', (285, 111))]
    for n, (x, y) in pts:
        J['corner'][n] = [float(l1[y, x] * 1e4), float(l2[y, x] * 1e4), float(R_[y, x] * 1e8)]
    print({k_: np.round(v, 3) for k_, v in J['corner'].items()})
    c = Cv(1240, 620)
    M = 240.0
    x0, y0, x1, y1 = 100, 520, 640, 60
    X_, Y_ = lambda v: x0 + v / M * (x1 - x0), lambda v: y0 - v / M * (y0 - y1)
    N = 400
    A = c.arr()
    uu, vv = np.meshgrid(np.linspace(0, M, N), np.linspace(0, M, N))
    hr = uu * vv - k * (uu + vv) ** 2
    T1 = 1280.0
    T2 = 40.0
    im2 = np.full((N, N, 3), 255, float)
    H_ = hr > T1
    S_ = np.minimum(uu, vv) > T2
    im2[H_] = [214, 232, 233]
    im2 = cv2.resize(im2[::-1].astype(np.uint8), (x1 - x0, y0 - y1), interpolation=cv2.INTER_NEAREST)
    A[y1:y0, x0:x1] = im2
    c = from_arr(A)
    cs, _ = cv2.findContours(H_.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    P = [(X_(p[0][0] / N * M), Y_(p[0][1] / N * M)) for p in cs[0] if p[0][0] < N - 2 and p[0][1] < N - 2]
    i = int(np.argmax([math.dist(P[j], P[(j + 1) % len(P)]) for j in range(len(P))]))  # the gap at the border of the drawing
    c.line(P[i + 1 :] + P[: i + 1], SENSE, 5)
    c.line([(X_(T2), Y_(M)), (X_(T2), Y_(T2)), (X_(M), Y_(T2))], ACT, 5, 1, [14, 10])
    c.line([(x0, y0), (x1, y0)], INK, 3)
    c.line([(x0, y0), (x0, y1)], INK, 3)
    [c.text(X_(v), y0 + 36, str(v), 28, GRY, al='c') for v in (0, 50, 100, 150, 200)]
    [c.text(x0 - 12, Y_(v) + 10, str(v), 28, GRY, al='r') for v in (50, 100, 150, 200)]
    c.text(x1, y0 + 78, 'eigenvalue λ₁', 30, INK, al='r')
    c.text(x0 - 20, y1 - 22, 'eigenvalue λ₂', 30, INK)
    c.text(X_(150), Y_(200), "both accept: corner", 30, INK, True, 'c')
    for n, dx, dy, al in (('flat', 16, -14, 'l'), ('edge', -14, -16, 'r'), ('corner', 16, -4, 'l')):
        v = J['corner'][n]
        c.circ(X_(v[0]), Y_(v[1]), 12, fill=INK)
        c.text(X_(v[0]) + dx, Y_(v[1]) + dy, n, 32, INK, True, al)
    c.line([(690, 112), (750, 112)], SENSE, 6)
    c.text(765, 122, 'Harris: R = threshold', 32, SENSE, True)
    c.text(765, 162, 'R = λ₁λ₂ − 0.05 (λ₁ + λ₂)²', 30, INK)
    c.line([(690, 252), (750, 252)], ACT, 6, 1, [14, 10])
    c.text(765, 262, 'Shi and Tomasi:', 32, ACT, True)
    c.text(765, 302, 'smaller value = threshold', 30, INK)
    c.text(690, 400, 'λ₁, λ₂ in units of 0.0001,', 28, GRY)
    c.text(690, 434, 'measured in the picture of the room', 28, GRY)
    c.text(690, 468, 'at the three places of the main slide', 28, GRY)
    save('C3_part1_G2_corner.png', c)

# FIGURE C3_part1_G2_track.png
#        C3, part 1: "Following a point: Lucas and Kanade" | Go deeper | book: G2_track.png
#        only this one: python3 C3/C3_part1_deeper.py track
if do('track'):
    im = cv2.imread(room_png(), 0)
    p = cv2.goodFeaturesToTrack(im[60:540, 60:900], 250, 0.01, 12) + 60
    r = np.random.default_rng(0)
    out = {}
    ds = [1, 2, 4, 6, 8, 12, 16, 24, 32, 48, 64]
    for lv in (0, 3):
        out[lv] = []
        for d in ds:
            ok = []
            for a in np.linspace(0, 2 * pi, 8, endpoint=False) + 0.2:
                T_ = np.float32([[1, 0, d * c_(a)], [0, 1, d * s_(a)]])
                i2 = cv2.warpAffine(im, T_, (960, 600), borderMode=cv2.BORDER_REPLICATE)
                i2 = np.clip(i2 + r.normal(size=im.shape) * 2, 0, 255).astype(np.uint8)
                n, st, _ = cv2.calcOpticalFlowPyrLK(im, i2, p.astype(np.float32), None, winSize=(21, 21), maxLevel=lv)
                e = np.hypot(*(n - p)[:, 0].T - np.array([d * c_(a), d * s_(a)])[:, None]) if False else np.linalg.norm((n - p)[:, 0] - [d * c_(a), d * s_(a)], axis=1)
                ok.append(((e < 1) & (st.ravel() == 1)).mean())
            out[lv].append(float(np.mean(ok) * 100))
        print(lv, [round(v) for v in out[lv]])
    J['track'] = dict(d=ds, l0=out[0], l3=out[3], n=len(p))
    c = Cv(1240, 560)
    x0, y0, x1, y1 = 110, 460, 1210, 80
    X_, Y_ = lambda v: x0 + v / 64 * (x1 - x0), lambda v: y0 - v / 100 * (y0 - y1)
    axes2(c, x0, y0, x1, y1, (0, 10, 20, 30, 40, 50, 60), (0, 50, 100), X_, Y_, 'movement between two pictures (pixels)', 'points followed correctly', fy=lambda v: f'{v}%')
    for lv, col in ((0, ACT), (3, SENSE)):
        c.line([(X_(d), Y_(v)) for d, v in zip(ds, out[lv])], col, 6)
        [c.circ(X_(d), Y_(v), 8, fill=col) for d, v in zip(ds, out[lv])]
    c.text(X_(19), Y_(40), 'one picture size', 34, ACT, True)
    c.text(X_(30), Y_(68), 'four picture sizes', 34, SENSE, True)
    save('C3_part1_G2_track.png', c)


def two_views():
    """the two pictures of the slide about matching, with the true depth and the true poses"""
    f = CA + 'mt_truth.npz'
    if not os.path.exists(f):
        q = R3(800, 560, 58, 2)
        o = R3(800, 560, 58, 1)
        S = {}
        for n, P in (('a', (-0.2, -0.5, 0.16, 0.7)), ('b', (0.25, 0.55, -0.10, 0.62))):
            S[n] = q.pose(*P).rgb()
            S['z' + n] = o.pose(*P).depth()
            S['R' + n] = np.column_stack([o.P.r, -o.P.u, o.P.f])
            S['c' + n] = o.P.c
        np.savez(f, F=o.f, **S)
    return dict(np.load(f))


def truth_match(Q, pa):
    """where a point of picture a really is in picture b, and whether it is visible there"""
    F = float(Q['F'])
    c = np.array([399.5, 279.5])
    i = np.clip(pa.round().astype(int), 0, [799, 559])
    z = Q['za'][i[:, 1], i[:, 0]]
    X = np.column_stack([(pa - c) / F * z[:, None], z]) @ Q['Ra'].T + Q['ca']
    v = (X - Q['cb']) @ Q['Rb']
    p = v[:, :2] / v[:, 2:] * F + c
    return p, v[:, 2]


# numbers of Go deeper C3.G3 "Descriptors and matching"
if do('ratio'):
    Q = two_views()
    ga, gb = grey(Q['a']), grey(Q['b'])
    J['ratio'] = {}
    import time

    for n, det, norm in (('SIFT', cv2.SIFT_create(700), cv2.NORM_L2), ('ORB', cv2.ORB_create(700), cv2.NORM_HAMMING)):
        cv2.setNumThreads(1)  # one core
        tt_ = []
        for _ in range(21):
            t0 = time.perf_counter()
            ka, da = det.detectAndCompute(ga, None)
            tt_.append((time.perf_counter() - t0) * 1000)
        ms = float(np.median(tt_))
        cv2.setNumThreads(-1)
        kb, db = det.detectAndCompute(gb, None)
        pa, pb = np.array([k.pt for k in ka]), np.array([k.pt for k in kb])
        tp, zz = truth_match(Q, pa)
        ok = lambda m: np.linalg.norm(pb[m.trainIdx] - tp[m.queryIdx]) < 4
        cc = cv2.BFMatcher(norm, crossCheck=True).match(da, db)
        kn = cv2.BFMatcher(norm).knnMatch(da, db, k=2)
        al = [(a.distance / max(b.distance, 1e-9), ok(a)) for a, b in kn]
        row = {}
        for t in (1.01, 0.9, 0.8, 0.7, 0.6):
            s = [o for q, o in al if q < t]
            row[str(t)] = (len(s), int(sum(s)))
        J['ratio'][n] = dict(ka=len(ka), kb=len(kb), ms=ms, cross=(len(cc), int(sum(ok(m) for m in cc))), rows=row, size=int(da.shape[1] * da.itemsize))
        print(n, J['ratio'][n])

# FIGURE C3_part1_G4_epipolar.jpg
#        C3, part 1: "A point becomes a line in the other picture" | Go deeper | book: G4_epipolar.jpg
#        only this one: python3 C3/C3_part1_deeper.py epi
# FIGURE C3_part1_G4_homography.jpg
#        C3, part 1: "Homography: a plane in two pictures" | Go deeper | book: G4_homography.jpg
#        only this one: python3 C3/C3_part1_deeper.py epi
if do('epi'):
    Q = two_views()
    ga, gb = grey(Q['a']), grey(Q['b'])
    o = cv2.SIFT_create(700)
    ka, da = o.detectAndCompute(ga, None)
    kb, db = o.detectAndCompute(gb, None)
    m = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True).match(da, db)
    pa, pb = np.float64([ka[i.queryIdx].pt for i in m]), np.float64([kb[i.trainIdx].pt for i in m])
    F = float(Q['F'])
    K = np.array([[F, 0, 399.5], [0, F, 279.5], [0, 0, 1]])
    cv2.setRNGSeed(1)
    E, ms = cv2.findEssentialMat(pa, pb, K, cv2.RANSAC, 0.999, 1.0)
    n, Rm, t, m2 = cv2.recoverPose(E, pa, pb, K, mask=ms.copy())
    Rt = Q['Rb'].T @ Q['Ra']
    tt = Q['Rb'].T @ (Q['ca'] - Q['cb'])
    er = math.degrees(np.linalg.norm(cv2.Rodrigues(Rm @ Rt.T)[0]))
    angle = lambda a, b: math.degrees(math.acos(np.clip(a.ravel() @ b.ravel() / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
    et = angle(t, tt)  # t: the place of camera 1, seen from camera 2
    mv = angle(Rm.T @ t, Rt.T @ tt)  # the movement of camera 2, seen from camera 1: -R^T t
    right = np.linalg.norm(truth_match(Q, pa)[0] - pb, axis=1) < 4
    J['epi'] = dict(pairs=len(m), inl=int(ms.sum()), right=int((right & (ms.ravel() > 0)).sum()), front=int(n), rot_err=er, dir_err=et, move_err=mv, base=float(np.linalg.norm(tt)), rot=math.degrees(np.linalg.norm(cv2.Rodrigues(Rt)[0])))
    print(J['epi'])
    # the vote of the main slides: the fundamental matrix, limit 1.5 pixels. The movement that follows from it when the focal length is known
    Fv, mv_ = cv2.findFundamentalMat(np.float32(pa), np.float32(pb), cv2.FM_RANSAC, 1.5, 0.999)
    k_, Rf, tf, _ = cv2.recoverPose(K.T @ Fv @ K, pa, pb, K, mask=(mv_ > 0).astype(np.uint8))
    J['fund'] = dict(inl=int((mv_ > 0).sum()), right=int((right & (mv_.ravel() > 0)).sum()), both=int(((mv_.ravel() > 0) & (ms.ravel() > 0)).sum()), front=int(k_),
                     rot_err=math.degrees(np.linalg.norm(cv2.Rodrigues(Rf @ Rt.T)[0])), dir_err=angle(tf, tt), move_err=angle(Rf.T @ tf, Rt.T @ tt))
    print(J['fund'])
    cr = lambda a: np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    Fm = np.linalg.inv(K).T @ cr(tt) @ Rt @ np.linalg.inv(K)  # the lines of the picture: from the TRUE places of the cameras
    Fe = np.linalg.inv(K).T @ E @ np.linalg.inv(K)  # from the estimate, only for comparison
    im = np.full((560, 1620, 3), 255, np.uint8)
    im[:, :800], im[:, 820:] = Q['a'], Q['b']
    c = from_arr((im * 0.8 + 45).astype(np.uint8))
    tp, _ = truth_match(Q, np.array([[405.0, 128.0], [343.0, 395.0], [480.0, 470.0], [262.0, 214.0]]))
    cols = (ACT, THINK, SENSE, YE)
    for p, q, col in zip([[405.0, 128.0], [343.0, 395.0], [480.0, 470.0], [262.0, 214.0]], tp, cols):
        l = Fm @ np.array([p[0], p[1], 1])
        ys = [-(l[2] + l[0] * x) / l[1] for x in (0, 800)]
        c.c.save()
        c.c.rectangle(820, 0, 800, 560)
        c.c.clip()
        c.line([(820, ys[0]), (1620, ys[1])], col, 5)
        c.c.restore()
        c.circ(*p, 13, stroke=col, w=6)
        c.circ(820 + q[0], q[1], 13, stroke=col, w=6)
        le = Fe @ np.array([p[0], p[1], 1])
        J['epi'].setdefault('off', []).append([float(abs(v @ [q[0], q[1], 1]) / np.hypot(v[0], v[1])) for v in (l, le)])
        print('distance of the true partner from the true and from the estimated line', J['epi']['off'][-1])
    save('C3_part1_G4_epipolar.jpg', cv2.resize(c.arr(), (1458, 504), interpolation=cv2.INTER_AREA))
    # a flat thing: the painting, seen at an angle, and turned to the front by a homography
    q = R3(960, 640, 40, 2)
    q.look(np.array([3.35, -0.9, 1.25]), np.array([4.95, 0.85, 1.52]))
    im = q.rgb()
    r = np.random.default_rng(0)
    X = [(4.975, 0.95 + a * 0.65, 1.55 + b * 0.425) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]  # corners of the painting, 1.30 x 0.85 m
    p = np.float32([q.P(x) for x in X])
    w, h = 720, int(720 * 0.85 / 1.30)
    Hm = cv2.getPerspectiveTransform(p, np.float32([[0, 0], [w, 0], [w, h], [0, h]]))
    J['paint'] = dict(corners=p.round(1).tolist(), H=Hm.tolist())
    c = Cv(1240, 480)
    k = 480 / im.shape[0] * 1.0
    a = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[:, :620]
    c = paste(c, a, 0, 0)
    pp = [tuple(v * k) for v in p]
    c.line(pp, ACT, 5, close=True)
    [c.circ(*v, 11, fill=ACT) for v in pp]
    w2, h2 = 560, int(560 * 0.85 / 1.30)
    c = paste(c, cv2.resize(cv2.warpPerspective(im, Hm, (w, h), flags=cv2.INTER_AREA), (w2, h2), interpolation=cv2.INTER_AREA), 680, 50)
    c.text(960, 462, 'the same pixels, turned to the front', 32, INK, True, 'c')
    save('C3_part1_G4_homography.jpg', c)

# FIGURE C3_part1_G5_error.png
#        C3, part 1: "The stereo error grows with the square" | Go deeper | book: G5_error.png
#        only this one: python3 C3/C3_part1_deeper.py stereo
if do('stereo'):
    r = np.random.default_rng(0)
    J['tri'] = {}
    c = Cv(1240, 620, PBf)
    sx = 262
    for j, (z, B) in enumerate(((2.0, 0.12), (4.0, 0.12), (4.0, 0.50))):
        s = r.normal(size=(20000, 2)) * 0.25
        u1, u2 = F_ * (B / 2) / z + s[:, 0], F_ * (-B / 2) / z + s[:, 1]
        Z = F_ * B / (u1 - u2)
        X = u1 / F_ * Z - B / 2
        J['tri'][f'{z}_{B}'] = dict(sz=float(Z.std()), sx=float(X.std()), formula=float(z * z / (F_ * B) * 0.25 * math.sqrt(2)))
        y0 = 110 + j * 205
        c.circ(70, y0 - B / 2 * sx * 1.0, 9, fill=INK)
        c.circ(70, y0 + B / 2 * sx * 1.0, 9, fill=INK)
        T_ = lambda a, b: (70 + a * sx, y0 - b * sx * 1.0)
        for sg in (-1, 1):
            c.line([(70, y0 + sg * B / 2 * sx), T_(z * 1.12, -sg * B / 2 * 0.12)], SENSE, 2.5, 0.7)
        for a, b in zip(Z[:900], X[:900]):
            c.circ(*T_(a, b), 2.6, fill=ACT, a=0.45)
        c.text(70, y0 - 62 if B < 0.3 else y0 - 84, f'cameras {B*100:.0f} cm apart, point {z:.0f} m away', 31, INK, True)
        c.text(1220, y0 + 78, f'spread of the distance: ± {Z.std()*100:.0f} cm', 31, ACT, True, 'r')
    print(J['tri'])
    J['dz'] = {str(z): z * z / (F_ * 0.12) * 0.25 for z in (0.74, 1, 2, 3, 4)}
    print(J['dz'])
    save('C3_part1_G5_error.png', c)
    # three ways to match, on the pair of the main slides
    f = CA + 'st.npz'
    Q = np.load(f)
    F = float(Q['F'])
    r = np.random.default_rng(0)
    L = np.clip(Q['l'] + r.normal(size=Q['l'].shape) * 2, 0, 255).astype(np.uint8)
    R_ = np.clip(Q['r'] + r.normal(size=Q['r'].shape) * 2, 0, 255).astype(np.uint8)
    true = F * 0.12 / Q['z']
    J['match3'] = {}
    # the same program three times: windows of 5 x 5 pixels, colour, search up to 96 pixels.
    # The comparison left-right is switched off with a very large limit. OpenCV turns a limit of -1 or 0 into 1, so -1 does not switch it off
    OFF = 1000
    sg = lambda p1, p2, lr, un, sp: cv2.StereoSGBM_create(0, 96, 5, p1, p2, lr, 63, un, sp, 2 if sp else 0)
    for n, D in (
        ('windows only', sg(1, 2, OFF, 0, 0).compute(L[..., ::-1], R_[..., ::-1]).astype(np.float32) / 16),  # penalties almost zero
        ('with smoothness', sg(200, 800, OFF, 0, 0).compute(L[..., ::-1], R_[..., ::-1]).astype(np.float32) / 16),
        ('with smoothness and checks', sg(200, 800, 1, 12, 100).compute(L[..., ::-1], R_[..., ::-1]).astype(np.float32) / 16),
    ):
        ok = D > 1  # as on the main slide: a shift of 1 pixel or less (more than 77 m) counts as no answer
        e = np.abs(D - true) < 1
        ok[:, :96] = False
        J['match3'][n] = (float(ok[:, 96:].mean()), float(e[ok].mean()), float((e & ok)[:, 96:].mean()))
        print(n, np.round(J['match3'][n], 3))

# FIGURE C3_part1_G6_two_valleys.png
#        C3, part 1: "Two valleys: the second answer" | Go deeper | book: G6_two_valleys.png
#        only this one: python3 C3/C3_part1_deeper.py flip
if do('flip'):
    from scipy.optimize import least_squares

    h = 0.08
    O = np.float64([[-h, h, 0], [h, h, 0], [h, -h, 0], [-h, -h, 0]])
    K = np.array([[F_, 0, 0], [0, F_, 0], [0, 0, 1]])

    def pr(yaw, pit, rol, t):
        Rm = rz(rol) @ rx(pi + pit) @ ry(yaw)
        p = (K @ (Rm @ O.T + np.asarray(t)[:, None])).T
        return p[:, :2] / p[:, 2:]

    ys = np.arange(-60, 61, 1.0)
    J['valley'] = {}
    c = Cv(1240, 580)
    x0, y0, x1, y1 = 110, 480, 1210, 90
    X_ = lambda v: x0 + (v + 60) / 120 * (x1 - x0)
    MX = 6.0
    Y_ = lambda v: y0 - min(v, MX * 1.02) / MX * (y0 - y1)
    axes2(c, x0, y0, x1, y1, (-50, -25, 0, 25, 50), (0, 2, 4, 6), X_, Y_, 'angle of the marker that we assume', 'corners off by (pixels)', fx=lambda v: mi(f'{v}°'))
    c.line([(X_(25), y0), (X_(25), y1)], GRY, 3, 1, [8, 8])
    for z, col in ((0.5, SENSE), (1.0, THINK), (4.0, ACT)):
        ob = pr(math.radians(25), 0, 0, (0, 0, z))
        e = []
        for y in ys:
            q = [least_squares(lambda v: (pr(math.radians(y), v[0], v[1], v[2:]) - ob).ravel(), [p0, 0, 0, 0, z]).fun for p0 in (0.0, 0.2, -0.2)]
            e.append(min(float(np.linalg.norm(v.reshape(4, 2), axis=1).mean()) for v in q))  # the mean distance of the four corners, no root mean square
        e = np.array(e)
        i = np.where(ys < 0)[0][e[ys < 0].argmin()]
        J['valley'][str(z)] = dict(second=float(ys[i]), err=float(e[i]), top=float(e[(ys > -20) & (ys < 20)].max()))
        print(z, J['valley'][str(z)])
        c.c.save()
        c.c.rectangle(x0, y1, x1 - x0, y0 - y1 + 8)
        c.c.clip()
        c.line([(X_(y), Y_(v) if v < MX else y0 - v / MX * (y0 - y1)) for y, v in zip(ys, e)], col, 6)
        c.c.restore()
    c.text(X_(25), y1 - 14, 'truth: 25°', 32, GRY, True, 'c')
    c.text(X_(-1), Y_(4.55), 'marker 0.5 m away', 33, SENSE, True, 'c')
    c.text(X_(-1), Y_(2.6), '1 m', 33, THINK, True, 'c')
    c.text(X_(-1), Y_(1.15), '4 m: two valleys', 33, ACT, True, 'c')
    save('C3_part1_G6_two_valleys.png', c)

# FIGURE C3_part1_G4_triangle.png
#        C3, part 1: "Two rays give a point: triangulation" | Go deeper | book: G4_triangle.png
#        only this one: python3 C3/C3_part1_deeper.py tri2
if do('tri2'):
    Q = two_views()
    F = float(Q['F'])
    K = np.array([[F, 0, 399.5], [0, F, 279.5], [0, 0, 1]])
    c0 = np.array([399.5, 279.5])
    o = cv2.SIFT_create(700)
    (ka, da), (kb, db) = [o.detectAndCompute(grey(Q[i]), None) for i in 'ab']
    m = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True).match(da, db)
    pa, pb = np.float64([ka[i.queryIdx].pt for i in m]), np.float64([kb[i.trainIdx].pt for i in m])
    Rt, tt = Q['Rb'].T @ Q['Ra'], Q['Rb'].T @ (Q['ca'] - Q['cb'])
    cv2.setRNGSeed(1)
    E, ms = cv2.findEssentialMat(pa, pb, K, cv2.RANSAC, 0.999, 1.0)
    n, Rm, t, ms = cv2.recoverPose(E, pa, pb, K, mask=ms)
    s = ms.ravel() > 0
    i = np.clip(pa[s].round().astype(int), 0, [799, 559])
    zt = Q['za'][i[:, 1], i[:, 0]]
    J['tri2'] = {}
    each = {}
    for name, R_, tr in (('true pose', Rt, tt), ('estimated pose, true length', Rm, t.ravel() * np.linalg.norm(tt))):
        X = cv2.triangulatePoints(K @ np.eye(3, 4), K @ np.column_stack([R_, tr]), pa[s].T, pb[s].T)
        X = (X[:3] / X[3]).T
        X2 = X @ R_.T + tr
        e = np.maximum(np.linalg.norm(X[:, :2] / X[:, 2:] * F + c0 - pa[s], axis=1), np.linalg.norm(X2[:, :2] / X2[:, 2:] * F + c0 - pb[s], axis=1))
        ok = (X[:, 2] > 0) & (X2[:, 2] > 0) & (e < 1)
        u, v = X, X + R_.T @ tr
        par = np.degrees(np.arccos((u * v).sum(1) / np.linalg.norm(u, axis=1) / np.linalg.norm(v, axis=1)))
        each[name] = (ok, X[:, 2], par, e)
    both = np.all([v[0] for v in each.values()], axis=0)  # the same points for both poses, otherwise the comparison is not fair
    for name, (ok, Z_, par, e) in each.items():
        J['tri2'][name] = dict(n=int(s.sum()), ok=int(ok.sum()), used=int(both.sum()), err=float(np.median(np.abs(Z_ - zt)[both])), rel=float(np.median(np.abs(Z_ / zt - 1)[both])), par=float(np.median(par[both])), worst_pixels=float(e.max()))
    # the worked example: one point, columns and rows rounded to 0.1 pixels, as on the slide
    p = np.array([343.0, 395.0])
    z = Q['za'][395, 343]
    q = Rt @ np.array([*((p - c0) / F * z), z]) + tt
    q = np.round(q[:2] / q[2] * F + c0, 1)
    x, y = (p - c0) / F
    x2 = (q[0] - c0[0]) / F
    a1, a3 = Rt[0] @ [x, y, 1], Rt[2] @ [x, y, 1]
    Z = (tt[0] - x2 * tt[2]) / (x2 * a3 - a1)
    X = np.array([x, y, 1]) * Z
    X2 = Rt @ X + tt
    row = X2[1] / X2[2] * F + c0[1]
    cb = -Rt.T @ tt
    par = math.degrees(math.acos(X @ (X - cb) / np.linalg.norm(X) / np.linalg.norm(X - cb)))
    y2 = (q[1] - c0[1]) / F
    J['tri2']['from the row'] = float((tt[1] - y2 * tt[2]) / (y2 * a3 - Rt[1] @ [x, y, 1]))  # the same point from the other coordinate
    J['tri2']['example'] = dict(q=q.tolist(), x=x, y=y, x2=x2, a1=a1, a3=a3, tx=tt[0], tz=tt[2], F=F, Z=Z, true=float(z), Z2=X2[2], row=row, parallax=par, R=Rt.round(3).tolist(), t=tt.round(3).tolist(), cb=cb.round(3).tolist())
    print(json.dumps(J['tri2'], indent=1))
    c = Cv(1240, 560)
    k = 350
    T_ = lambda a, b: (80 + b * k, 455 + a * k)  # seen from above: forward to the right, right downwards
    P, O2 = T_(X[0], X[2]), T_(cb[0], cb[2])
    O1 = T_(0, 0)
    c.line([O1, O2], INK, 5, 1, [14, 10])
    for A, ax, col in ((O1, np.array([0, 1.0]), SENSE), (O2, np.array([Rt[2, 0], Rt[2, 2]]), THINK)):
        c.line([A, (P[0] + (P[0] - A[0]) * 0.05, P[1] + (P[1] - A[1]) * 0.05)], col, 6)
        e = np.array([ax[1], ax[0]])  # the viewing direction in the drawing
        g_ = np.array([-e[1], e[0]])
        A = np.array(A)
        c.poly([tuple(A), tuple(A + e * 62 + g_ * 36), tuple(A + e * 62 - g_ * 36)], fill=col, a=0.3) if hasattr(c, 'poly') else c.line([tuple(A), tuple(A + e * 62 + g_ * 36), tuple(A + e * 62 - g_ * 36), tuple(A)], col, 5)
        c.circ(*A, 13, fill=col)
    c.circ(*P, 17, fill=ACT)
    c.text(O1[0] - 50, O1[1] + 64, 'camera 1', 36, SENSE, True)
    c.text(O2[0] - 60, O2[1] - 44, 'camera 2', 36, THINK, True)
    c.text(P[0] + 60, P[1] - 44, 'the point', 36, ACT, True, 'r')
    c.text((O1[0] + O2[0]) / 2 + 26, (O1[1] + O2[1]) / 2 + 34, f'{np.linalg.norm(tt):.2f} m', 34, INK, True)
    c.text(P[0] + 60, P[1] + 110, f'angle between the rays: {par:.0f}°', 34, INK, True, 'r')
    save('C3_part1_G4_triangle.png', c)

# numbers of Go deeper C3.G6: how many tries does RANSAC need
if do('tries'):
    J['tries'] = {f'{int(w*100)}': [math.ceil(math.log(1 - 0.99) / math.log(1 - w**n)) for n in (2, 3, 4, 5, 8)] for w in (0.7, 0.5, 0.38, 0.3)}
    print(J['tries'])

# FIGURE C3_part1_G9_curves.png
#        C3, part 1: "Precision and recall for all thresholds: AP" | Go deeper | book: G9_curves.png
#        only this one: python3 C3/C3_part1_deeper.py pr
if do('pr'):
    _a = sys.argv
    sys.argv = [_a[0], 'none']
    from C3_part1_object_detection import views, truth, match, KEEP, Yolox

    sys.argv = _a
    V = views()
    T = [truth(L) for L in V['se']]
    nT = sum(len(t) for t in T)
    IO = np.arange(0.5, 0.96, 0.05)
    J['ap'] = {}
    cur = {}
    for n in ('nano', 'tiny', 's'):
        y = Yolox(n)
        D = [[d for d in y(im, 0.01) if d[0] in KEEP] for im in V['im']]

        def ap(io, cls):
            nt = sum(1 for t in T for q in t if q[0] == cls)
            al = []
            for d, t in zip(D, T):
                al += match([a for a in d if a[0] == cls], [q for q in t if q[0] == cls], io)
            al.sort(key=lambda a: -a[0])
            tp = np.cumsum([a[1] for a in al])
            p, r = tp / np.arange(1, len(al) + 1), tp / nt
            p = np.maximum.accumulate(p[::-1])[::-1]
            return float(np.mean([p[r >= q].max() if (r >= q).any() else 0 for q in np.linspace(0, 1, 101)]))  # 101 points, as in COCO

        A = {cl: [ap(i, cl) for i in IO] for cl in sorted(KEEP)}
        J['ap'][n] = dict(ap50=float(np.mean([a[0] for a in A.values()])), ap=float(np.mean(list(A.values()))), cls={k: a[0] for k, a in A.items()})
        print(n, J['ap'][n])
        al = []
        for d, t in zip(D, T):
            al += match(d, t, 0.5)
        al.sort(key=lambda a: -a[0])
        tp = np.cumsum([a[1] for a in al])
        cur[n] = (tp / nT, tp / np.arange(1, len(al) + 1))
        if n == 's':
            per = [(sum(m[1] for m in match([a for a in d if a[1] > 0.3], t, 0.5)), len(t)) for d, t in zip(D, T)]
            r = np.random.default_rng(0)
            b = [np.array(per)[r.integers(0, len(per), len(per))].sum(0) for _ in range(5000)]
            b = np.array([x / m for x, m in b])
            J['boot'] = dict(recall=float(sum(p[0] for p in per) / nT), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)))
            print(J['boot'])
    c = Cv(1240, 600)
    x0, y0, x1, y1 = 110, 500, 1180, 80
    X_, Y_ = lambda v: x0 + v * (x1 - x0), lambda v: y0 - v * (y0 - y1)
    pc = lambda v: f'{v*100:.0f}%'
    axes2(c, x0, y0, x1, y1, (0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 0.5, 1.0), X_, Y_, 'recall: share of the real objects that were found', 'precision: share of the boxes that are right', fx=pc, fy=pc)
    for (n, (r_, p_)), col in zip(cur.items(), (ACT, THINK, SENSE)):
        c.line([(X_(a), Y_(b)) for a, b in zip(r_, p_)], col, 6)
    J['pr_last'] = {n: [float(v[0].max()), float(v[1][-1])] for n, v in cur.items()}
    for i, (n, col) in enumerate((('s', SENSE), ('tiny', THINK), ('nano', ACT))):
        c.line([(140, 330 + i * 46), (195, 330 + i * 46)], col, 7)
        c.text(210, 340 + i * 46, f'{n}: mean AP50 = {J["ap"][n]["ap50"]*100:.0f}', 33, col, True)
    save('C3_part1_G9_curves.png', c)

# FIGURE C3_part1_G8_augment.jpg
#        C3, part 1: "Invented pictures: augmentation" | Go deeper | book: G8_augment.jpg
#        only this one: python3 C3/C3_part1_deeper.py aug
if do('aug'):
    im = near_npz()['im']
    box = (318, 102, 421, 202)
    r = np.random.default_rng(4)

    def tag(a, b):
        c = from_arr(a)
        c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=ACT, lw=8)
        return c.arr()

    o = [tag(im.copy(), box)]
    f = im[:, ::-1].copy()
    o.append(tag(f, (640 - box[2], box[1], 640 - box[0], box[3])))
    d = np.clip((im.astype(float) / 255) ** 1.7 * [210, 235, 300] * 0.75 + r.normal(size=im.shape) * 9, 0, 255).astype(np.uint8)
    o.append(tag(d, box))
    x, y, w = 210, 30, 320
    z = cv2.resize(im[y : y + 240, x : x + w], (640, 480), interpolation=cv2.INTER_CUBIC)
    o.append(tag(z.copy(), [(box[0] - x) * 2, (box[1] - y) * 2, (box[2] - x) * 2, (box[3] - y) * 2]))
    c = Cv(1240, 1000)
    for i, (a, t) in enumerate(zip(o, ('the photo with its label', 'mirrored', 'darker, bluer, noisy', 'cut out and enlarged'))):
        x, y = (i % 2) * 630, (i // 2) * 505
        c = paste(c, cv2.resize(a, (610, 457), interpolation=cv2.INTER_AREA), x, y)
        c.text(x + 305, y + 490, t, 33, INK, True, 'c')
    save('C3_part1_G8_augment.jpg', c)

json.dump(J, open(JP, 'w'), indent=1, default=float)
