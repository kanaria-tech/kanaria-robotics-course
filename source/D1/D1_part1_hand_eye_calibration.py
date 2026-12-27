import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part1_numbers.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def dump():
    j = json.load(open(JP)) if os.path.exists(JP) else {}
    j.update(J)
    json.dump(j, open(JP, 'w'), default=float)


UR = MEN + 'universal_robots_ur5e/ur5e.xml'
BR = np.column_stack([[0, -1, 0], [0, 0, 1], [-1, 0, 0.0]])


def urspec():
    sp = mujoco.MjSpec.from_file(UR)
    [sp.delete(k) for k in list(sp.keys)]
    return sp


m0 = mujoco.MjModel.from_xml_path(UR)
d0 = mujoco.MjData(m0)
Jp = np.zeros((3, m0.nv))
Jr = Jp.copy()


def fk(q):
    d0.qpos[:] = q
    mujoco.mj_forward(m0, d0)
    return d0.site_xpos[0].copy(), d0.site_xmat[0].reshape(3, 3).copy()


def ik(q, p, R, n=120):
    q = np.array(q, float)
    for _ in range(n):
        x, Rm = fk(q)
        e = np.r_[p - x, Rot.from_matrix(R @ Rm.T).as_rotvec()]
        if np.linalg.norm(e) < 1e-7:
            break
        mujoco.mj_jacSite(m0, d0, Jp, Jr, 0)
        A = np.vstack([Jp, Jr])
        q = q + np.clip(A.T @ np.linalg.solve(A @ A.T + 1e-5 * np.eye(6), e), -0.3, 0.3)
    return q, np.linalg.norm(e)


T4 = lambda R, t: np.block([[R, np.array(t, float).reshape(3, 1)], [np.zeros((1, 3)), np.ones((1, 1))]])
inv = np.linalg.inv
# true mounting: camera frame (x right, y down, z forward) in the flange frame
XR = rx(math.radians(-14)) @ rz(math.radians(3))
XT = np.array([0.004, 0.078, 0.022])
X = T4(XR, XT)
NX, NY, SQ = 9, 6, 0.022
BC = np.array([-0.46, -0.05, 0.0])  # board centre on the table
corners = np.array([[(i + 0.5 - NX / 2) * SQ, (j + 0.5 - NY / 2) * SQ, 0] for j in range(NY) for i in range(NX)], float)


def board(sp, pos):
    b = sp.worldbody.add_body(name='bd', pos=pos)
    g(b, BX, [(NX + 3) * SQ / 2, (NY + 3) * SQ / 2, 0.003], (0, 0, 0.003), (0.97, 0.97, 0.97, 1))
    for i in range(NX + 1):
        for j in range(NY + 1):
            if (i + j) % 2 == 0:
                g(b, BX, [SQ / 2, SQ / 2, 0.0004], ((i - NX / 2) * SQ, (j - NY / 2) * SQ, 0.0062), (0.04, 0.05, 0.07, 1))


def lookpose(r, mode='rich'):
    """camera pose in the base frame, looking at the board"""
    if mode == 'rich':
        a = r.uniform(0, 2 * pi)
        t = r.uniform(0.15, 0.62)
        di = r.uniform(0.30, 0.42)
        roll = r.uniform(-0.9, 0.9)
    elif mode == 'shift':
        a, t, di, roll = 0, 0, 0.36, 0
    else:
        a, t, di, roll = 0, 0, 0.36, r.uniform(-1.2, 1.2)
    tg = BC + np.r_[r.uniform(-0.03, 0.03, 2), 0]
    e = tg + di * np.array([s_(t) * c_(a), s_(t) * s_(a), c_(t)])
    if mode != 'rich':
        off = np.r_[r.uniform(-0.05, 0.05, 2), r.uniform(-0.05, 0.05)]
        e = e + off
    z = (tg - e) / di if mode == 'rich' else np.array([0, 0, -1.0])
    z /= np.linalg.norm(z)
    x = np.cross([0, -1.0, 0], z)
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    R = np.stack([x, y, z], 1) @ rz(roll)
    return T4(R, e)


F = 700.0
K = np.array([[F, 0, 480], [0, F, 320], [0, 0, 1.0]])


def observe(C, r, px=0.3):
    """board pose in the camera frame from noisy corners (OpenCV solvePnP)"""
    B = T4(np.eye(3), BC + [0, 0, 0.0066])
    M = inv(C) @ B
    p = (M[:3, :3] @ corners.T + M[:3, 3:]).T
    uv = (p[:, :2] / p[:, 2:]) * F + [480, 320] + r.normal(size=(len(p), 2)) * px
    ok, rv, tv = cv2.solvePnP(corners.astype(np.float64), uv.astype(np.float64), K, None)
    return T4(cv2.Rodrigues(rv)[0], tv.ravel())


def handeye(Gs, Os):
    """Park and Martin 1994: turn vectors first, then the shift"""
    a, b, L, h = [], [], [], []
    P = [(i, j) for i in range(len(Gs)) for j in range(i)]
    for i, j in P:
        a.append(Rot.from_matrix((inv(Gs[j]) @ Gs[i])[:3, :3]).as_rotvec())
        b.append(Rot.from_matrix((Os[j] @ inv(Os[i]))[:3, :3]).as_rotvec())
    U, _, Vt = np.linalg.svd(np.array(a).T @ np.array(b))
    R = U @ np.diag([1, 1, np.linalg.det(U @ Vt)]) @ Vt
    for i, j in P:
        A = inv(Gs[j]) @ Gs[i]
        B = Os[j] @ inv(Os[i])
        L.append(A[:3, :3] - np.eye(3))
        h.append(R @ B[:3, 3] - A[:3, 3])
    return R, np.linalg.lstsq(np.vstack(L), np.hstack(h), rcond=1e-12)[0]


def calib(Cs, r, rn=0.0002, an=0.0003, meth='own'):
    Gs, Os = [], []
    for C in Cs:
        G = C @ inv(X)
        G = G @ T4(Rot.from_rotvec(r.normal(size=3) * an).as_matrix(), r.normal(size=3) * rn)
        O = observe(C, r)
        Gs.append(G)
        Os.append(O)
    R, t = handeye(Gs, Os)
    calib.last = (Gs, Os, R, t)
    E = R @ X[:3, :3].T
    return np.degrees(np.linalg.norm(Rot.from_matrix(E).as_rotvec())), 1000 * np.linalg.norm(t.ravel() - X[:3, 3])


if do('num'):
    out = {}
    for n in (3, 4, 5, 6, 8, 10, 12, 15, 20):
        e = []
        for s in range(150):
            r = np.random.default_rng(1000 * n + s)
            try:
                e.append(calib([lookpose(r) for _ in range(n)], r))
            except Exception as x:
                pass
        e = np.array(e)
        out[n] = [float(np.median(e[:, 0])), float(np.median(e[:, 1])), float(np.percentile(e[:, 1], 90)), len(e)]
        print(n, np.round(out[n], 3))
    J['he'] = out
    res = {}
    for mode in ('shift', 'spin', 'rich'):
        e = []
        for s in range(40):
            r = np.random.default_rng(s)
            try:
                q = calib([lookpose(r, mode) for _ in range(12)], r)
                e.append(q if np.isfinite(q).all() else (999, 9999))
            except Exception as x:
                e.append((999, 9999))
        res[mode] = np.median(np.array(e), 0).tolist()
        print(mode, np.round(res[mode], 2), np.array(e)[:5].round(1).tolist())
    J['hemode'] = res
    dump()


def camspec(axs=False):
    sp = urspec()
    g(sp.worldbody, BX, [0.55, 0.62, 0.01], (-0.30, -0.02, -0.011), (0.36, 0.42, 0.47, 1))
    w3 = [b for b in sp.bodies if b.name == 'wrist_3_link'][0]
    return sp, w3


mujoco.mj_forward(m0, d0)
w = mujoco.mj_name2id(m0, mujoco.mjtObj.mjOBJ_BODY, 'wrist_3_link')
SL = T4(d0.xmat[w].reshape(3, 3), d0.xpos[w])
SG = inv(SL) @ T4(d0.site_xmat[0].reshape(3, 3), d0.site_xpos[0])  # site in the wrist body


def camera_on(sp, w3, ax=None):
    M = SG @ X
    f = w3.add_frame(pos=M[:3, 3], quat=quat(M[:3, :3]))
    L = [
        g(w3, BX, [0.045, 0.0125, 0.0125], (0, 0, -0.018), (0.13, 0.19, 0.24, 1)),
        g(w3, CY, [0.008, 0.004, 0], (0.024, 0, -0.004), (0.043, 0.541, 0.561, 1)),
        g(w3, CY, [0.008, 0.004, 0], (-0.024, 0, -0.004), (0.36, 0.32, 0.72, 1)),
    ]
    [e.set_frame(f) for e in L]
    c = w3.add_camera(name='eye', fovy=2 * math.degrees(math.atan(320 / F)), quat=[0, 1, 0, 0])
    c.set_frame(f)
    f2 = w3.add_frame(pos=SG[:3, 3], quat=quat(SG[:3, :3]))
    b = g(w3, BX, [0.012, 0.035, 0.004], (0.0, 0.040, 0.004), (0.55, 0.60, 0.66, 1))
    b.set_frame(f2)


Q0 = np.radians([0, -105, 115, -100, -90, 0])


def camim(R):
    r = R.r
    r.update_scene(R.d, 'eye', R.opt)
    return r.render().copy()


# FIGURE D1_part1_slide20_topic4_he.gif
#        D1, part 1, slide 20 "Look at one thing from many sides" | topic D1.4 Hand-eye calibration
#        only this one: python3 D1/D1_part1_hand_eye_calibration.py gif
if do('gif'):
    sp, w3 = camspec()
    camera_on(sp, w3)
    board(sp, BC)
    W, H = 1240, 600
    R = Robot(spec=sp, w=640, h=520, ss=2, fovy=28, amb=0.42)
    R.view([-0.30, -0.03, 0.26], 1.75, 142, -18)
    r = np.random.default_rng(12)
    fr = []
    q = Q0.copy()
    Cs = []
    pose = []
    tries = 0
    while len(pose) < 12:
        C = lookpose(r)
        G = C @ inv(X)
        qq, e = ik(Q0, G[:3, 3], G[:3, :3])
        tries += 1
        if e < 1e-5 and np.abs(qq - Q0).max() < 2.6:
            pose.append(qq)
            Cs.append(C)
    est = []
    for n_ in range(3, 13):
        e = [calib(Cs[:n_], np.random.default_rng(77 + s)) for s in range(25)]
        est.append(np.median(np.array(e), 0))
    print('gif est', np.round(est, 2).tolist(), 'tries', tries)

    def frame(qq, n_, text):
        R.d.qpos[:6] = qq
        a = np.full((H, W, 3), 255, np.uint8)
        f = over(R.frame(), PB)
        a[50:570, 0:640] = f
        im = camim(R)
        h_ = im.shape[0]
        w_ = int(h_ * 1.5)
        x0 = (im.shape[1] - w_) // 2
        im = cv2.resize(im[:, max(0, x0) : x0 + w_], (560, 373), interpolation=cv2.INTER_AREA).copy()
        gr = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
        a[50:423, 680:1240] = im
        c = from_arr(a)
        c.text(0, 36, 'The arm moves, the board stays', 32, INK, True)
        c.text(680, 36, 'What the camera on the hand sees', 32, INK, True)
        c.text(680, 480, f'pictures: {n_}', 34, INK, True)
        if n_ >= 3:
            e = est[n_ - 3]
            c.text(680, 526, f'mounting known to {e[1]:.1f} mm', 34, GRN if e[1] < 1.5 else ACT, True)
            c.text(680, 568, f'and {e[0]:.2f}°', 34, GRN if e[1] < 1.5 else ACT, True)
        else:
            c.text(680, 526, 'not enough yet: at least 3', 32, GRY)
        return c.arr()

    last = pose[-1]
    for i, qq in enumerate(pose):
        for k in range(5):
            fr.append(frame(last + (qq - last) * ease((k + 1) / 5), i, ''))
        fr += [frame(qq, i + 1, '')] * 4
        last = qq
    write_gif([fr[-1]] * 22 + fr, GIF + 'D1_part1_slide20_topic4_he.gif', 11, 200)
    R.r.close()

# FIGURE D1_part1_slide16_topic4_opener.gif
#        D1, part 1, slide 16 "Where is my own eye?" | topic D1.4 Hand-eye calibration
#        only this one: python3 D1/D1_part1_hand_eye_calibration.py o4
if do('o4'):
    sp, w3 = camspec()
    camera_on(sp, w3)
    board(sp, BC)
    R = Robot(spec=sp, w=760, h=760, ss=2, fovy=28, amb=0.45)
    R.view([-0.28, -0.03, 0.27], 1.85, 140, -18)
    P = Cam([-0.28, -0.03, 0.27], 1.85, 140, -18, 28, 760, 760)
    fr = []
    N = 60
    q = Q0.copy()
    qs = []
    for k in range(N):
        a = 2 * pi * k / N
        t = 0.42
        e = BC + 0.36 * np.array([s_(t) * c_(a), s_(t) * s_(a), c_(t)])
        z = (BC - e) / 0.36
        x = np.cross([0, -1.0, 0], z)
        x /= np.linalg.norm(x)
        C = T4(np.stack([x, np.cross(z, x), z], 1), e)
        G = C @ inv(X)
        q, er = ik(q, G[:3, 3], G[:3, :3])
        qs.append((q.copy(), C, er))
    print('o4 max err', max(x[2] for x in qs))
    for q, C, _ in qs:
        R.d.qpos[:6] = q
        im = over(R.frame(), DKB)
        c = from_arr(im)
        o = P(C[:3, 3])
        cs = [P(BC + np.array([sx * (NX + 3) * SQ / 2, sy * (NY + 3) * SQ / 2, 0.006])) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        [c.line([o, x], (0.27, 0.78, 0.80), 3, 0.65) for x in cs]
        c.line(cs + cs[:1], (0.27, 0.78, 0.80), 4, 0.9)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D1_part1_slide16_topic4_opener.gif', 15, 160)
    R.r.close()


def lab(c, p, t, col, dx=0, dy=0, al='l'):
    c.text(p[0] + dx, p[1] + dy, t, 34, col, True, al)


# FIGURE D1_part1_slide18_topic4_chain.jpg
#        D1, part 1, slide 18 "One unknown in the chain" | topic D1.4 Hand-eye calibration | book: Figure 26.8 (page 399)
#        only this one: python3 D1/D1_part1_hand_eye_calibration.py chain
if do('chain'):
    sp, w3 = camspec()
    camera_on(sp, w3)
    mug = np.array([-0.50, -0.10, 0.0])
    cupm(sp, 'cupr')
    g(sp.worldbody, meshname='cupr', pos=mug, rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(2.2)))
    e = np.array([-0.42, -0.02, 0.38])
    z = mug + [0, 0, 0.04] - e
    z /= np.linalg.norm(z)
    x = np.cross([0, -1.0, 0], z)
    x /= np.linalg.norm(x)
    C = T4(np.stack([x, np.cross(z, x), z], 1), e)
    G = C @ inv(X)
    q, er = ik(Q0, G[:3, 3], G[:3, :3])
    print('chain ik', er)
    axes(sp, sp.worldbody, 0.17, pos=(0, 0, 0.002))
    axes(sp, sp.worldbody, 0.11, pos=G[:3, 3], quat=quat(G[:3, :3]))
    axes(sp, sp.worldbody, 0.11, pos=C[:3, 3], quat=quat(C[:3, :3]))
    axes(sp, sp.worldbody, 0.10, pos=mug, quat=quat(rz(2.2)))
    W, H = 1240, 800
    v = ([-0.27, -0.04, 0.24], 1.72, 138, -16)
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=26, amb=0.42)
    R.d.qpos[:6] = q
    R.view(*v)
    P = Cam(*v, 26, W, H)
    c = from_arr(over(R.frame(), PB))
    a, b, d, m_ = P((0, 0, 0)), P(G[:3, 3]), P(C[:3, 3]), P(mug)
    c.line([a, b], GRN, 5, 0.95, [8, 14])
    c.line([b, d], ACT, 6)
    c.line([d, m_], SENSE, 5, 0.95, [8, 14])
    lab(c, a, 'base', INK, 24, 60)
    lab(c, b, 'hand', INK, -70, -46, 'r')
    lab(c, d, 'camera', INK, -96, -4, 'r')
    lab(c, m_, 'cup', INK, -50, 66, 'r')
    m1 = ((a[0] * 0.45 + b[0] * 0.55), (a[1] * 0.45 + b[1] * 0.55))
    c.line([m1, (990, m1[1] - 20)], GRN, 3, 0.8)
    lab(c, (1000, m1[1]), 'the arm', GRN, 0, -10)
    lab(c, (1000, m1[1]), 'knows this', GRN, 0, 28)
    lab(c, ((d[0] + m_[0]) / 2, (d[1] + m_[1]) / 2), 'the picture', SENSE, -40, -10, 'r')
    lab(c, ((d[0] + m_[0]) / 2, (d[1] + m_[1]) / 2), 'tells this', SENSE, -40, 28, 'r')
    c.line([(b[0] + 10, b[1] - 6), (990, 150)], ACT, 3, 0.8)
    lab(c, (1000, 150), 'X: still', ACT, 0, 0)
    lab(c, (1000, 150), 'unknown', ACT, 0, 38)
    print(a, b, d, m_)
    x = c.arr()
    cv2.imwrite(AS + 'D1_part1_slide18_topic4_chain.jpg', x[..., ::-1], [1, 93])
    R.r.close()

# FIGURE D1_part1_slide17_topic4_two.jpg
#        D1, part 1, slide 17 "On the hand or beside the robot?" | topic D1.4 Hand-eye calibration
#        only this one: python3 D1/D1_part1_hand_eye_calibration.py two
if do('two'):
    ims = []
    for k in (0, 1):
        sp, w3 = camspec()
        cupm(sp, 'cupr')
        mug = np.array([-0.50, -0.12, 0.0])
        g(sp.worldbody, meshname='cupr', pos=mug, rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(2.2)))
        if k == 0:
            camera_on(sp, w3)
            e = np.array([-0.44, -0.05, 0.36])
        else:
            e = np.array([-0.85, 0.35, 0.62])
            z = mug + [0, 0, 0.05] - e
            z /= np.linalg.norm(z)
            x = np.cross(z, [0, 0, 1.0])
            x /= np.linalg.norm(x)
            Rm = np.stack([x, np.cross(z, x), z], 1)
            f = sp.worldbody.add_frame(pos=e, quat=quat(Rm))
            L = [
                g(sp.worldbody, BX, [0.06, 0.02, 0.02], (0, 0, -0.02), (0.13, 0.19, 0.24, 1)),
                g(sp.worldbody, CY, [0.012, 0.004, 0], (0.034, 0, 0.0), (0.043, 0.541, 0.561, 1)),
                g(sp.worldbody, CY, [0.012, 0.004, 0], (-0.034, 0, 0.0), (0.36, 0.32, 0.72, 1)),
            ]
            [q_.set_frame(f) for q_ in L]
            g(sp.worldbody, CY, [0.012, 0.31, 0], (e[0], e[1] + 0.035, 0.30), (0.45, 0.52, 0.58, 1))
        v = ([-0.36, -0.0, 0.26], 2.05, 140, -16)
        R = Robot(spec=sp, w=700, h=620, ss=2, fovy=26, amb=0.42)
        R.view(*v)
        P = Cam(*v, 26, 700, 620)
        if k == 0:
            z = mug + [0, 0, 0.04] - e
            z /= np.linalg.norm(z)
            x = np.cross([0, -1.0, 0], z)
            x /= np.linalg.norm(x)
            C = T4(np.stack([x, np.cross(z, x), z], 1), e)
            G = C @ inv(X)
            q, _ = ik(Q0, G[:3, 3], G[:3, :3])
        else:
            q = np.radians([-10, -95, 95, -90, -90, 0])
        R.d.qpos[:6] = q
        c = from_arr(over(R.frame(), PB))
        o = P(e)
        t = P(mug + [0, 0, 0.05])
        c.line([o, t], SENSE, 5, 0.9, [8, 14])
        ims.append(c.arr())
        R.r.close()
    cv2.imwrite(AS + 'D1_part1_slide17_topic4_two.jpg', np.hstack([ims[0], np.full((620, 24, 3), 255, np.uint8), ims[1]])[..., ::-1], [1, 93])
