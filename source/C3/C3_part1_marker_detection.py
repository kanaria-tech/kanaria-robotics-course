import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C3_part1_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/C3/C3_part1_marker_detection.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
AR = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
DET = cv2.aruco.ArucoDetector(AR, cv2.aruco.DetectorParameters())
DET.setDetectorParameters
pm = cv2.aruco.DetectorParameters()
pm.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
DET = cv2.aruco.ArucoDetector(AR, pm)


def tagbody(b, i=7, S=0.16, panel=(0.96, 0.96, 0.96, 1), mar=0.25):
    """tag in the plane z=0 of the body, looking along +z, x to the right, y up"""
    m = cv2.aruco.generateImageMarker(AR, i, 60, borderBits=1)
    s = S / 6
    g(b, BX, [S * (0.5 + mar), S * (0.5 + mar), 0.004], (0, 0, -0.0045), panel)
    for r in range(6):
        for c in range(6):
            if m[r * 10 + 5, c * 10 + 5] < 128:
                g(b, BX, [s / 2 + 0.0002, s / 2 + 0.0002, 0.0006], ((c - 2.5) * s, (2.5 - r) * s, 0), (0.02, 0.02, 0.03, 1))


def pnp(corners, K, S=0.16):
    o = np.float32([[-S / 2, S / 2, 0], [S / 2, S / 2, 0], [S / 2, -S / 2, 0], [-S / 2, -S / 2, 0]])
    n, rv, tv, er = cv2.solvePnPGeneric(o, corners.reshape(4, 1, 2), K, None, flags=cv2.SOLVEPNP_IPPE_SQUARE)
    return rv[0], tv[0].ravel(), n, [e.item() for e in er]


def cam2w(P):
    return np.column_stack([P.r, -P.u, P.f])  # OpenCV camera axes in the world


FACE = np.column_stack([[0, -1, 0], [0, 0, 1], [-1, 0, 0.0]])  # tag that looks towards -x

# FIGURE C3_part1_slide13_topic6_opener.gif
#        C3, part 1: "What can a printed square tell a robot?" | C3.6 Fiducial markers
#        only this one: python3 C3/C3_part1_marker_detection.py o2
if do('o2'):
    S = 760
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='t')
    tagbody(b)
    R = Robot(spec=sp, w=S, h=S, ss=2, fovy=28, amb=0.62)
    v = ([0, 0, 0], 0.75, 0, 0)
    R.view(*v)
    P = Cam(*v, 28, S, S)
    K = np.array([[P.k, 0, S / 2 - 0.5], [0, P.k, S / 2 - 0.5], [0, 0, 1.0]])
    fr = []
    N = 64
    for k in range(N):
        u = 2 * pi * k / N
        Rm = rz(0.62 * s_(u)) @ ry(0.45 * c_(u)) @ rx(0.35 * s_(2 * u)) @ FACE
        setb(R, 't', (0, 0, 0), Rm)
        im = over(R.frame(), DKB)
        q, ids, _ = DET.detectMarkers(im[..., ::-1].copy())
        c = from_arr(im)
        if ids is not None:
            rv, tv, _, _ = pnp(q[0][0], K)
            X = lambda p: tuple((K @ (cv2.Rodrigues(rv)[0] @ np.array(p) + tv))[:2] / (K @ (cv2.Rodrigues(rv)[0] @ np.array(p) + tv))[2])
            o = X((0, 0, 0))
            [
                c.arrow(*o, *X(p), col, 11, 34)
                for p, col in (((0.11, 0, 0), (0.85, 0.23, 0.17)), ((0, 0.11, 0), (0.18, 0.62, 0.36)), ((0, 0, 0.13), (0.25, 0.52, 0.95)))
            ]
            [c.circ(*p, 11, stroke=AMB, w=5) for p in q[0][0]]
        else:
            print('miss', k)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part1_slide13_topic6_opener.gif', 15, 128)

# FIGURE C3_part1_slide15_topic6_pipe.png
#        C3, part 1: "Five steps from a picture to a number" | C3.6 Fiducial markers | book: topic6_steps.png
#        only this one: python3 C3/C3_part1_marker_detection.py pipe
if do('pipe'):
    f = '/tmp/robotics/C3/pipe.npy'
    if not os.path.exists(f):

        def ex(sp):
            b = sp.worldbody.add_body(name='t')
            tagbody(b)

        q = R3(960, 600, 50, 2, extra=ex)
        setb(q.R, 't', (1.62, 0.02, 0.93), rz(0.42) @ FACE)
        q.look(np.array([0.3, 0.25, 1.0]), np.array([1.62, 0.05, 0.90]))
        np.save(f, q.rgb())
    im = np.load(f)
    r = np.random.default_rng(0)
    im = np.clip(im + r.normal(size=im.shape) * 3, 0, 255).astype(np.uint8)
    q, ids, _ = DET.detectMarkers(im[..., ::-1].copy())
    C_ = q[0][0]
    print(ids.ravel(), C_)
    x0, y0 = C_.min(0) - 70
    x1, y1 = C_.max(0) + 70
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    h = max(x1 - x0, y1 - y0) / 2
    b = [int(v) for v in (cx - h, cy - h, cx + h, cy + h)]
    crop = lambda a: a[b[1] : b[3], b[0] : b[2]]
    Z = 340
    k = Z / (b[3] - b[1])
    up = lambda a: cv2.resize(a, (Z, Z), interpolation=cv2.INTER_CUBIC)
    g_ = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    bw = cv2.adaptiveThreshold(g_, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 45, 9)
    W = 5 * Z + 4 * 20
    c = Cv(W, Z)
    a = c.arr()
    a[:, :Z] = up(crop(np.dstack([g_] * 3)))
    a[:, Z + 20 : 2 * Z + 20] = up(crop(np.dstack([bw] * 3)))
    a[:, 2 * (Z + 20) : 2 * (Z + 20) + Z] = (up(crop(np.dstack([bw] * 3))) * 0.25 + 185).astype(np.uint8)
    a[:, 3 * (Z + 20) : 3 * (Z + 20) + Z] = up(crop(im))
    H, _ = cv2.findHomography(C_, np.float32([[0, 0], [240, 0], [240, 240], [0, 240]]))
    wp = cv2.warpPerspective(im, H, (240, 240))
    a[50:290, 4 * (Z + 20) + 50 : 4 * (Z + 20) + 290] = wp
    c = from_arr(a)
    T = lambda p, i: ((p[0] - b[0]) * k + i * (Z + 20), (p[1] - b[1]) * k)
    ct, _ = cv2.findContours(255 - crop(bw), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    for t in ct:
        if len(t) < 4 or cv2.contourArea(t) < 30:
            continue
        ap = cv2.approxPolyDP(t, 0.03 * cv2.arcLength(t, True), True)
        sq = len(ap) == 4 and cv2.contourArea(ap) > 1500 and cv2.isContourConvex(ap)
        c.line([(p[0][0] * k + 2 * (Z + 20), p[0][1] * k) for p in t], ACT if sq else GRY, 7 if sq else 2.5, 1 if sq else 0.7, close=True)
    [c.circ(*T(p, 3), 13, stroke=ACT, w=7) for p in C_]
    c.line([T(p, 3) for p in C_], ACT, 4, close=True)
    M = cv2.aruco.generateImageMarker(AR, 7, 60, borderBits=1)
    for r_ in range(6):
        for c__ in range(6):
            v = M[r_ * 10 + 5, c__ * 10 + 5] > 127
            c.text(4 * (Z + 20) + 50 + c__ * 40 + 20, 50 + r_ * 40 + 31, '1' if v else '0', 30, INK if v else WHITE, True, 'c')
    [c.line([(4 * (Z + 20) + 50 + j * 40, 50), (4 * (Z + 20) + 50 + j * 40, 290)], ACT, 1.5) for j in range(7)]
    [c.line([(4 * (Z + 20) + 50, 50 + j * 40), (4 * (Z + 20) + 290, 50 + j * 40)], ACT, 1.5) for j in range(7)]
    wr('C3_part1_slide15_topic6_pipe.png', c.arr())

# FIGURE C3_part1_slide16_topic6_pnp.gif
#        C3, part 1: "Four corners, six numbers" | C3.6 Fiducial markers | book: topic6_pnp.png
#        only this one: python3 C3/C3_part1_marker_detection.py pnp
if do('pnp'):
    f = '/tmp/robotics/C3/pnp.npz'
    N = 70
    if not os.path.exists(f):

        def ex(sp):
            b = sp.worldbody.add_body(name='t')
            tagbody(b)
            g(b, BX, [0.13, 0.13, 0.13], (0, 0, -0.142), (0.95, 0.66, 0.23, 1))

        q = R3(800, 560, 46, 1, extra=ex)
        im = []
        tr = []
        for k in range(N):
            u = 2 * pi * k / N
            p = np.array([1.45 + 0.35 * s_(u), 0.10 + 0.28 * c_(u), 0.72 + 0.10 * s_(2 * u)])
            Rm = rz(0.55 * c_(u + 0.6)) @ FACE
            setb(q.R, 't', p, Rm)
            q.pose(0, 0, 0.03, 0.78)
            im.append(cv2.GaussianBlur(q.rgb(), (0, 0), 0.6))
            C = cam2w(q.P)
            tr.append(np.r_[C.T @ (p - q.P.c), (C.T @ Rm).ravel()])
        np.savez(f, im=np.array(im), tr=np.array(tr), F=q.f)
    Q = np.load(f)
    F = float(Q['F'])
    K = np.array([[F, 0, 399.5], [0, F, 279.5], [0, 0, 1.0]])
    fr = []
    er = []
    r = np.random.default_rng(0)
    for k in range(N):
        im = np.clip(Q['im'][k] + r.normal(size=(560, 800, 3)) * 3, 0, 255).astype(np.uint8)
        q, ids, _ = DET.detectMarkers(im[..., ::-1].copy())
        c = Cv(1240, 560)
        a = c.arr()
        a[:, :800] = Q['im'][k]
        c = from_arr(a)
        c.rrect(821, 1, 418, 558, 18, fill=LT)
        tr = Q['tr'][k]
        if ids is not None:
            rv, tv, _, _ = pnp(q[0][0], K)
            Rm = cv2.Rodrigues(rv)[0]
            X = lambda p: tuple((K @ (Rm @ np.array(p) + tv))[:2] / (K @ (Rm @ np.array(p) + tv))[2])
            o = X((0, 0, 0))
            [c.arrow(*o, *X(p), col, 7, 22) for p, col in (((0.12, 0, 0), RED), ((0, 0.12, 0), GREEN), ((0, 0, 0.16), BLUE))]
            n = Rm[:, 2]
            an = math.degrees(math.atan2(n[0], -n[2]))
            nt = tr[3:].reshape(3, 3)[:, 2]
            at = math.degrees(math.atan2(nt[0], -nt[2]))
            er.append((np.linalg.norm(tv - tr[:3]) * 1000, abs(an - at)))
            for i, (t, v, col) in enumerate(
                (
                    ('marker', f'number {ids.ravel()[0]}', INK),
                    ('forwards', f'{tv[2]:.3f} m', BLUE),
                    ('to the right', mi(f'{tv[0]:.3f} m'), RED),
                    ('up', mi(f'{-tv[1]:.3f} m'), GREEN),
                    ('turned by', mi(f'{an:.0f}°'), INK),
                )
            ):
                c.text(850, 62 + i * 92, t, 29, GRY)
                c.text(1210, 66 + i * 92, v, 42, col, True, 'r')
            c.text(850, 532, f'wrong by {er[-1][0]:.0f} mm and {er[-1][1]:.1f}°', 31, ACT, True)
        else:
            print('miss', k)
        fr.append(c.arr())
    er = np.array(er)
    J['pnp'] = dict(mm=float(er[:, 0].mean()), mmx=float(er[:, 0].max()), deg=float(er[:, 1].mean()), degx=float(er[:, 1].max()))
    print(J['pnp'])
    write_gif(fr, GIF + 'C3_part1_slide16_topic6_pnp.gif', 14, 128, dither='none')
if do('acc'):
    # repeatability against distance: ideal pinhole pictures of the marker, 640x480, 60 degrees, noise, blur; drawn by a warp with 4x supersampling
    m = np.full((1000, 1000), 245, np.uint8)
    m[200:800, 200:800] = cv2.resize(cv2.aruco.generateImageMarker(AR, 7, 60, borderBits=1), (600, 600), interpolation=cv2.INTER_NEAREST)
    W, H = 640, 480
    F = W / 2 / math.tan(math.radians(30))
    K = np.array([[F, 0, W / 2 - 0.5], [0, F, H / 2 - 0.5], [0, 0, 1.0]])
    S = 0.16
    r = np.random.default_rng(1)
    out = []

    def shot(z, a, x, y):
        R_ = np.array([[c_(a), 0, s_(a)], [0, -1, 0], [s_(a), 0, -c_(a)]])
        t = np.array([x, y, z])
        o = S / 6 * 5
        q = np.array([[-o, o, 0], [o, o, 0], [o, -o, 0], [-o, -o, 0]])
        p = (K @ (R_ @ q.T + t[:, None])).T
        p = p[:, :2] / p[:, 2:]
        A = np.diag([4, 4, 1.0]) @ np.array([[1, 0, 0.375], [0, 1, 0.375], [0, 0, 1.0]])
        Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [999, 0], [999, 999], [0, 999]]), np.float32(p * 4 + 1.5))
        im = cv2.warpPerspective(m, Hm, (W * 4, H * 4), flags=cv2.INTER_AREA, borderValue=150)
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
        im = cv2.GaussianBlur(im, (0, 0), 0.6) + r.normal(size=im.shape) * 4
        return np.clip(im, 0, 255).astype(np.uint8), t, R_[:, 2]

    for z in (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5):
        ok = 0
        ez = []
        el = []
        ea = []
        n = 60
        for _ in range(n):
            a = r.uniform(-0.5, 0.5)
            im, t, nn = shot(z, a, r.uniform(-0.15, 0.15) * z, r.uniform(-0.1, 0.1) * z)
            q, ids, _ = DET.detectMarkers(im)
            if ids is None or 7 not in ids:
                continue
            ok += 1
            rv, tv, _, _ = pnp(q[0][0], K)
            ez.append((tv[2] - z) * 100)
            el.append(abs(tv[0] - t[0]) * 100)
            nv = cv2.Rodrigues(rv)[0][:, 2]
            ea.append(math.degrees(math.acos(min(1, abs(nv @ nn) if 0 else max(-1, min(1, nv @ nn))))))
        out.append(
            (
                z,
                F * S / z,
                ok / n * 100,
                # all errors: the median (half of the pictures are better) and the value that 9 of 10 pictures reach
                float(np.median(np.abs(ez))) if ez else None,
                float(np.median(el)) if el else None,
                float(np.median(ea)) if ea else None,
                float(np.percentile(ea, 90)) if ea else None,
                float(np.percentile(np.abs(ez), 90)) if ez else None,
                float(np.percentile(el, 90)) if el else None,
                int(sum(e > 1 for e in el)),  # pictures with more than 1 cm to the side
            )
        )
        print([round(v, 2) if v is not None else None for v in out[-1]])
    J['acc'] = out
    J['accF'] = F
json.dump(J, open(JP, 'w'), default=float)
