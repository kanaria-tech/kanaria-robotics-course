import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/A3/A3_part2_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def wr(n, a):
    cv2.imwrite(AS + n, a[..., ::-1], [1, 93] if n.endswith('jpg') else [])


W, H = 960, 640
FV = 52
F = H / 2 / math.tan(math.radians(FV / 2))
K0 = np.array([[F, 0, W / 2 - 0.5], [0, F, H / 2 - 0.5], [0, 0, 1.0]])
KD = np.array([[F, 0, W / 2 - 0.5 + 14], [0, F, H / 2 - 0.5 - 9], [0, 0, 1.0]])
DS = np.array([-0.32, 0.11, 0, 0, 0])


def distort(im, big):
    """im rendered by an ideal pinhole with a larger picture; returns what a real lens would show"""
    h, w = im.shape[:2]
    Kb = np.array([[F, 0, w / 2 - 0.5], [0, F, h / 2 - 0.5], [0, 0, 1.0]])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    p = cv2.undistortPoints(np.stack([xx.ravel(), yy.ravel()], 1)[:, None], KD, DS, R=None, P=Kb)[:, 0]
    return cv2.remap(im, p[:, 0].reshape(H, W).astype(np.float32), p[:, 1].reshape(H, W).astype(np.float32), cv2.INTER_LINEAR)


def bigfov():
    h = int(H * 1.7) // 2 * 2
    w = int(W * 1.7) // 2 * 2
    return w, h, math.degrees(2 * math.atan(h / 2 / F))


NX, NY, SQ = 9, 6, 0.030


def board(sp):
    b = sp.worldbody.add_body(name='bd')
    g(b, BX, [(NX + 3) * SQ / 2, (NY + 3) * SQ / 2, 0.003], (0, 0, -0.0035), (0.97, 0.97, 0.97, 1))
    for i in range(NX + 1):
        for j in range(NY + 1):
            if (i + j) % 2 == 0:
                g(b, BX, [SQ / 2, SQ / 2, 0.0004], ((i - NX / 2) * SQ, (j - NY / 2) * SQ, 0), (0.04, 0.05, 0.07, 1))


# FIGURE A3_part2_slide23_topic5_cb.jpg
#        A3, part 2, "Sixteen pictures of a checkerboard" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_camera_calibration_pictures.py calib
if do('calib'):
    w, h, fv = bigfov()
    sp = mujoco.MjSpec()
    g(sp.worldbody, BX, [0.1, 4, 3], (3.2, 0, 0), (0.80, 0.83, 0.85, 1))
    board(sp)
    sp.visual.map.znear = 0.01
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=fv, amb=0.62)
    R.view([1, 0, 0], 1.0, 0, 0)
    r = np.random.default_rng(3)
    obj = np.zeros((NX * NY, 3), np.float32)
    obj[:, :2] = np.mgrid[0:NX, 0:NY].T.reshape(-1, 2) * SQ
    op = []
    ip = []
    ims = []
    B = rz(-pi / 2) @ rx(pi / 2)  # board z towards the camera
    B = np.column_stack([[0, -1, 0], [0, 0, 1], [-1, 0, 0.0]])
    poses = []
    for k in range(16):
        d = r.uniform(0.34, 0.50)
        a = r.uniform(-0.55, 0.55, 3) * np.array([1, 1, 0.5])
        x = r.uniform(-0.24, 0.24) * d
        y = r.uniform(-0.17, 0.17) * d
        if k in (3, 7, 11, 14):
            x, y = [(0.40, 0.22), (-0.40, 0.22), (0.40, -0.22), (-0.40, -0.22)][(3, 7, 11, 14).index(k)]
            x *= d
            y *= d
        poses.append((np.array([d, x, y]), rz(a[2] * 0) @ ry(a[0]) @ rz(a[1]) @ rx(a[2]) @ B))
    for p, Rm in poses:
        setb(R, 'bd', p, Rm)
        im = distort(over(R.frame(), (204, 212, 217)), None).astype(np.float32)
        im = cv2.GaussianBlur(im, (0, 0), 0.7) + r.normal(size=im.shape) * 2.5
        im = np.clip(im, 0, 255).astype(np.uint8)
        gr = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
        ok, c = cv2.findChessboardCornersSB(gr, (NX, NY))
        if ok:
            op.append(obj)
            ip.append(c.astype(np.float32))
            v = im.copy()
            cv2.drawChessboardCorners(v, (NX, NY), c, True)
            ims.append((im, v))
    print('boards found', len(ip), 'of', len(poses))
    e, K, D, rv, tv = cv2.calibrateCamera(op, ip, (W, H), None, None, flags=cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K3)
    e0, K_, _, _, _ = cv2.calibrateCamera(
        op, ip, (W, H), None, None, flags=cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K1 | cv2.CALIB_FIX_K2 | cv2.CALIB_FIX_K3
    )
    e3, K3, D3, _, _ = cv2.calibrateCamera(op[:3], ip[:3], (W, H), None, None, flags=cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K3)
    J['cal'] = dict(
        n=len(ip),
        err=e,
        f=[KD[0, 0], K[0, 0]],
        cx=[KD[0, 2], K[0, 2]],
        cy=[KD[1, 2], K[1, 2]],
        k1=[DS[0], D.ravel()[0]],
        k2=[DS[1], D.ravel()[1]],
        err_nodist=e0,
        f_nodist=K_[0, 0],
        f3=K3[0, 0],
        k13=D3.ravel()[0],
    )
    print(json.dumps(J['cal'], default=float))
    np.savez('/tmp/robotics/A3/cal.npz', K=K, D=D)
    np.savez('/tmp/robotics/A3/corners.npz', op=np.array(op), ip=np.array(ip))
    tl = [cv2.resize(v, (384, 256), interpolation=cv2.INTER_AREA) for _, v in ims[:12]]
    gp = 8
    sh = np.full((3 * 256 + 2 * gp, 4 * 384 + 3 * gp, 3), 255, np.uint8)
    for i, t in enumerate(tl):
        y = (i // 4) * (256 + gp)
        x = (i % 4) * (384 + gp)
        sh[y : y + 256, x : x + 384] = t
    wr('A3_part2_slide23_topic5_cb.jpg', sh)

# FIGURE A3_part2_slide22_topic5_dist_raw.jpg
#        A3, part 2, "Real lenses bend straight lines" | topic A3.5 Calibration
# FIGURE A3_part2_slide22_topic5_dist_ok.jpg
#        A3, part 2, "Real lenses bend straight lines" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_camera_calibration_pictures.py dist
if do('dist'):
    q = np.load('/tmp/robotics/A3/cal.npz')
    w, h, fv = bigfov()
    R = Room(w, h, fv, glass=False)
    R.look(np.array([-0.55, 0.15, 0.95]), np.array([1.6, 0.12, 0.80]))
    im = distort(R.rgb(), None)
    wr('A3_part2_slide22_topic5_dist_raw.jpg', im)
    un = cv2.undistort(im, q['K'], q['D'], None, q['K'])
    wr('A3_part2_slide22_topic5_dist_ok.jpg', un)

# FIGURE A3_part2_slide24_topic5_ext_ok.jpg
#        A3, part 2, "Two degrees between laser and camera" | topic A3.5 Calibration
# FIGURE A3_part2_slide24_topic5_ext_bad.jpg
#        A3, part 2, "Two degrees between laser and camera" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_camera_calibration_pictures.py ext
if do('ext'):
    R = Room(960, 560, 48, glass=False)
    R.look(np.array([0.15, 0.0, 0.62]), np.array([1.8, 0.22, 0.50]))
    im = (R.rgb().astype(np.float32) * 0.62 + 18).astype(np.uint8)
    o = np.array([0.10, 0, 0.74])
    from matplotlib import colormaps

    T = colormaps['turbo'](np.linspace(0, 1, 256))[:, :3]
    dirs = np.array([(c_(a) * c_(e), s_(a) * c_(e), s_(e)) for e in np.radians(np.linspace(-34, 12, 54)) for a in np.radians(np.arange(-46, 46, 0.8))])
    q, gi = rays(R.m, R.d, o, dirs)
    ok = q == q
    P3 = dirs[ok] * q[ok][:, None]
    qq = q[ok]
    zb = cv2.resize(R.depth(), (960, 560), interpolation=cv2.INTER_NEAREST)
    for n, yaw in (('A3_part2_slide24_topic5_ext_ok.jpg', 0), ('A3_part2_slide24_topic5_ext_bad.jpg', 2.0)):
        c = from_arr(im.copy())
        M = rz(math.radians(yaw))
        keep = (P3[:, 2] + o[2] > 0.03) & (qq < 4.6)
        for p, d in zip(P3[keep], qq[keep]):
            w = o + M @ p
            if (w - R.P.c) @ R.P.f < 0.2:
                continue
            x, y = R.P(w)
            if 0 < x < 960 and 0 < y < 560:
                w0 = o + p
                x0, y0 = R.P(w0)
                xi, yi = int(min(959, max(0, x0))), int(min(559, max(0, y0)))
                if (w0 - R.P.c) @ R.P.f > zb[yi, xi] + 0.06:
                    continue
                c.circ(x, y, 3.6, fill=tuple(T[int(235 - 210 * np.clip((d - 1.0) / 3.4, 0, 1))]))
        wr(n, c.arr())
    f = 560 / 2 / math.tan(math.radians(24))
    print('2 deg shift px', f * math.tan(math.radians(2)), 'at 3 m cm', 300 * math.tan(math.radians(2)))

# FIGURE A3_part2_G16_what_is_left.png
#        A3.G16 "Look at the errors, not only at their size"
#        corners of the sixteen pictures of "calib", fitted with and without the bending of the lens. Arrows ten times longer than the errors
#        only this one: python3 A3/A3_part2_camera_calibration_pictures.py calib resid
if do('resid'):
    from cv import Cv, LT, INK, ACT, GRN, GRY, SENSE

    q = np.load('/tmp/robotics/A3/corners.npz')
    op, ip = list(q['op']), list(q['ip'])
    Z = cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K3
    c = Cv(1240, 520)
    for j, (t, fl, col) in enumerate((('Model without bending', Z | cv2.CALIB_FIX_K1 | cv2.CALIB_FIX_K2, ACT), ('Model with k₁ and k₂', Z, GRN))):
        e, K, D, rv, tv = cv2.calibrateCamera(op, ip, (W, H), None, None, flags=fl)
        x0 = j * 630
        c.rrect(x0 + 1, 1, 608, 518, 18, fill=LT)
        c.text(x0 + 24, 46, t, 33, INK, True)
        k = 572 / W
        c.rrect(x0 + 19, 66, W * k, H * k, 4, fill=(1, 1, 1))
        for o, i, r_, t_ in zip(op, ip, rv, tv):
            p = cv2.projectPoints(o, r_, t_, K, D)[0][:, 0]
            for a, b in zip(i.reshape(-1, 2), p):
                d = (a - b) * 10
                c.line([(x0 + 19 + a[0] * k, 66 + a[1] * k), (x0 + 19 + (a[0] + d[0]) * k, 66 + (a[1] + d[1]) * k)], col, 2.5)
                c.circ(x0 + 19 + a[0] * k, 66 + a[1] * k, 2.6, fill=INK)
        c.text(x0 + 24, 494, f'{e:.2f} pixels, f = {K[0,0]:.0f}', 33, col, True)
        print(t, 'rms', round(e, 3), 'f', round(K[0, 0], 1), 'k', D.ravel()[:2].round(3))
        J['resid' + str(j)] = dict(err=e, fx=K[0, 0], fy=K[1, 1], cx=K[0, 2], cy=K[1, 2], k1=D.ravel()[0], k2=D.ravel()[1])
        print({k: round(float(v), 4) for k, v in J['resid' + str(j)].items()})
    c.text(1216, 494, 'truth: 656', 30, GRY, False, 'r')
    # test with pictures that were not used
    e, K, D, _, _ = cv2.calibrateCamera(op[:12], ip[:12], (W, H), None, None, flags=Z)
    s2 = []
    for o, i in zip(op[12:], ip[12:]):
        _, r_, t_ = cv2.solvePnP(o, i, K, D)
        s2.append(((cv2.projectPoints(o, r_, t_, K, D)[0] - i.reshape(-1, 1, 2)) ** 2).sum(-1).mean())
    print('twelve pictures: rms', round(e, 3), ' test on four others', round(math.sqrt(np.mean(s2)), 3), 'f', round(K[0, 0], 1))
    J['test'] = [e, math.sqrt(np.mean(s2)), K[0, 0]]
    ok, cov = True, cv2.calibrateCameraExtended(op, ip, (W, H), None, None, flags=Z)
    print('standard deviation of f, cx, cy, k1, k2:', cov[5].ravel()[[0, 2, 3, 4, 5]].round(4))
    J['std'] = cov[5].ravel()[:6].tolist()
    wr('A3_part2_G16_what_is_left.png', c.arr())
json.dump(J, open(JP, 'w'), default=float)
