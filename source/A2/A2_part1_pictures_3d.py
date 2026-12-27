import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from scene3d import *
from A2_part1_animations_3d import urspec, table, stand, UR


def trim(im, p=6):
    ys, xs = np.where(im[..., 3] > 4)
    return im[max(0, ys.min() - p) : ys.max() + p, max(0, xs.min() - p) : xs.max() + p]


which = sys.argv[1:]
do = lambda n: not which or n in which
m = mujoco.MjModel.from_xml_path(UR)
d = mujoco.MjData(m)
sid = 0


def pose(q):
    d.qpos[:] = q
    mujoco.mj_forward(m, d)
    return d.site_xpos[sid].copy(), d.site_xmat[sid].reshape(3, 3).copy()


# ---- official DH against the CAD model
A = [0, -0.425, -0.3922, 0, 0, 0]
D = [0.1625, 0, 0, 0.1333, 0.0997, 0.0996]
AL = [math.pi / 2, 0, 0, math.pi / 2, -math.pi / 2, 0]


def dh(q):
    T = np.eye(4)
    for t, a, dd, al in zip(q, A, D, AL):
        c, s, ca, sa = math.cos(t), math.sin(t), math.cos(al), math.sin(al)
        T = T @ np.array([[c, -s * ca, s * sa, a * c], [s, c * ca, -c * sa, a * s], [0, sa, ca, dd], [0, 0, 0, 1]])
    return T


rng = np.random.default_rng(0)
Pm, Pd = [], []
for _ in range(200):
    q = rng.uniform(-math.pi, math.pi, 6)
    Pm.append(pose(q)[0])
    Pd.append(dh(q)[:3, 3])
Pm, Pd = np.array(Pm), np.array(Pd)
for nm, Z in (('none', np.eye(3)), ('180 about z', rz(math.pi))):
    e = np.linalg.norm(Pm - Pd @ Z.T, axis=1)
    print('DH vs CAD', nm, 'max mm', e.max() * 1000)
q = np.radians([30, -60, 80, -110, -90, 0])
print('example DH pose', np.round(dh(q)[:3, 3], 4))
# reach of wrist etc
print('reach a2+a3', 0.425 + 0.3922)


# ---- eight solutions
def ik_all(p, R, n=400):
    sols = []
    Jp = np.zeros((3, m.nv))
    Jr = Jp.copy()
    r = np.random.default_rng(3)
    for _ in range(n):
        q = r.uniform(-math.pi, math.pi, 6)
        for it in range(120):
            x, Rm = pose(q)
            e = np.r_[p - x, Rot.from_matrix(R @ Rm.T).as_rotvec()]
            if np.linalg.norm(e) < 1e-7:
                break
            mujoco.mj_jacSite(m, d, Jp, Jr, sid)
            Jj = np.vstack([Jp, Jr])
            dq = Jj.T @ np.linalg.solve(Jj @ Jj.T + 1e-5 * np.eye(6), e)
            dq *= min(1, 0.5 / np.abs(dq).max())
            q = q + dq
        else:
            continue
        q = (q + math.pi) % (2 * math.pi) - math.pi
        if not any(np.abs((q - s + math.pi) % (2 * math.pi) - math.pi).max() < 1e-3 for s in sols):
            sols.append(q)
    return sols


# FIGURE A2_part1_slide35_topic3_ur8.png
#        A2, part 1, slide 35 "A UR5e can reach one pose in eight ways" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py ur8
if do('ur8'):
    p, R = np.array([0.38, 0.24, 0.30]), rx(math.pi) @ rz(0.4)
    S = ik_all(p, R)
    print('solutions', len(S))
    S.sort(key=lambda s: (round(s[0], 2), round(s[2], 2), round(s[4], 2)))
    for s in S:
        print(np.degrees(s).round(0).astype(int).tolist(), 'lowest z %.2f' % min(d.xpos[b][2] for b in range(2, m.nbody)) if pose(s) else '')
    W, H = 1500, 860
    cv = from_arr(np.full((H, W, 3), 255, np.uint8))
    im = None
    cw, ch = 364, 420
    for i in range(8):
        cv.rrect((i % 4) * 378 + 1, (i // 4) * 434 + 1, cw, ch, 16, fill=LT)
    im = cv.arr()
    sp = urspec()
    table(sp, sz=(0.42, 0.42), c=(0.14, 0.08))
    r = Robot(spec=sp, w=cw, h=ch, ss=3, fovy=30, amb=0.45)
    r.view([0.12, 0.06, 0.34], 2.35, 150, -16)
    for i, s in enumerate(S[:8]):
        r.d.qpos[:6] = s
        f = r.frame()
        y, x = (i // 4) * 434 + 1, (i % 4) * 378 + 1
        sub = im[y : y + ch, x : x + cw]
        mk = f[..., 3] > 0
        sub[mk] = over(f, PB)[mk]
    c = from_arr(im)
    for i in range(8):
        c.text((i % 4) * 378 + 18, (i // 4) * 434 + 40, str(i + 1), 32, THINK, True)
    cv2.imwrite(AS + 'A2_part1_slide35_topic3_ur8.png', c.arr()[..., ::-1])
# ---- frames on every joint

# FIGURE A2_part1_slide02_opening_chain.png
#        A2, part 1, slide 2 "Five questions for part 1"; A2, part 1, slide 27 "Six joints: a chain of six poses" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py chain
if do('chain'):
    sp = urspec()
    q = np.radians([205, -70, 75, -95, -90, 0])
    r0 = urspec()
    names = ['base', 'shoulder_link', 'upper_arm_link', 'forearm_link', 'wrist_1_link', 'wrist_2_link', 'wrist_3_link']
    for n in names[1:]:
        b = sp.body(n)
        for gg in b.geoms:
            gg.rgba = [gg.rgba[0], gg.rgba[1], gg.rgba[2], 1]
    sp2 = mujoco.MjSpec()
    pose(q)
    r = Robot(spec=urspec(), w=1000, h=1000, ss=2, fovy=28, amb=0.55)
    r.d.qpos[:6] = q
    v = ([0.26, 0.06, 0.33], 2.75, 125, -14)
    r.view(*v)
    arm = r.frame()
    r.r.close()
    sa = mujoco.MjSpec()
    bs = [(d.body(n).xpos.copy(), d.body(n).xmat.reshape(3, 3).copy()) for n in names]
    bs[0] = (np.zeros(3), np.eye(3))
    for p, Rm in bs:
        axes(sa, sa.worldbody, 0.155, r=0.0062, pos=p, quat=quat(Rm))
    p, Rm = d.site_xpos[sid], d.site_xmat[sid].reshape(3, 3)
    axes(sa, sa.worldbody, 0.155, r=0.0062, pos=p, quat=quat(Rm))
    r = Robot(spec=sa, w=1000, h=1000, ss=2, fovy=28, amb=0.6)
    r.view(*v)
    ax = r.frame()
    a = arm.astype(np.float32)
    a[..., 3] *= 0.42
    B = ax.astype(np.float32)
    al = B[..., 3:] / 255
    o = np.zeros_like(a)
    o[..., 3] = B[..., 3] + a[..., 3] * (1 - al[..., 0])
    o[..., :3] = np.where(o[..., 3:] > 0, (B[..., :3] * al * 255 + a[..., :3] * a[..., 3:] * (1 - al)) / np.maximum(o[..., 3:], 1e-3), 0)
    save(trim(np.clip(o, 0, 255).astype(np.uint8)), AS + 'A2_part1_slide02_opening_chain.png')
# ---- singular postures

# FIGURE A2_part1_slide45_topic8_sing_elbow.png
#        A2, part 1, slide 39 "Three postures in which a six-joint arm gets stuck" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py sing
# FIGURE A2_part1_slide45_topic8_sing_wrist.png
#        A2, part 1, slide 39 "Three postures in which a six-joint arm gets stuck" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py sing
# FIGURE A2_part1_slide45_topic8_sing_shoulder.png
#        A2, part 1, slide 39 "Three postures in which a six-joint arm gets stuck" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py sing
# FIGURE A2_part1_slide45_topic8_sing_good.png
#        A2, part 1, slide 39 "Three postures in which a six-joint arm gets stuck" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_pictures_3d.py sing
if do('sing'):
    Jp = np.zeros((3, m.nv))
    Jr = Jp.copy()
    ims = []
    P = {'elbow': [20, -62, 0, -118, -90, 0], 'wrist': [20, -95, 95, -90, 0, 0], 'shoulder': None, 'good': [20, -95, 95, -90, -90, 0]}

    # shoulder: solve det J = 0 for joint 2. The crossing point of the axes 5 and 6 is then 0.134 m from the axis of joint 1
    # (0.1333 m with the numbers of the maker), the smallest distance that the shape of the arm allows.
    from scipy.optimize import brentq

    def det(q2):
        d.qpos[:6] = np.radians([20, q2, 110, -90, -90, 0])
        mujoco.mj_forward(m, d)
        mujoco.mj_jacSite(m, d, Jp, Jr, sid)
        return np.linalg.det(np.vstack([Jp, Jr])[:, :6])

    q2 = brentq(det, -160, -140, xtol=1e-12)
    print('shoulder singular q2', q2)
    P['shoulder'] = [20, q2, 110, -90, -90, 0]
    for k, q in P.items():
        pose(np.radians(q))
        mujoco.mj_jacSite(m, d, Jp, Jr, sid)
        sv = np.linalg.svd(np.vstack([Jp, Jr]), compute_uv=False)
        print(k, 'sv', sv.round(3))
        r = Robot(spec=urspec(), w=700, h=800, ss=2, fovy=28, amb=0.5)
        r.d.qpos[:6] = np.radians(q)
        r.view([-0.10, 0.0, 0.45], 4.0, 125, -12)
        save(trim(r.frame()), AS + full_name(f'a2_sing_{k}.png'))
        r.r.close()
# ---- same numbers, two conventions

# FIGURE A2_part1_slide21_topic7_conv_zyx.png
#        A2, part 1, slide 44 "Same three numbers, 75 degrees apart" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_pictures_3d.py conv
# FIGURE A2_part1_slide21_topic7_conv_xyz.png
#        A2, part 1, slide 44 "Same three numbers, 75 degrees apart" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_pictures_3d.py conv
if do('conv'):
    a, b, c_ = np.radians([40, 50, 70])
    R1 = Rot.from_euler('ZYX', [c_, b, a]).as_matrix()
    R2 = Rot.from_euler('XYZ', [a, b, c_]).as_matrix()
    print('angle between conventions', math.degrees((Rot.from_matrix(R1).inv() * Rot.from_matrix(R2)).magnitude()))
    for n, Rm in (('zyx', R1), ('xyz', R2)):
        sp = mujoco.MjSpec()
        bb = sp.worldbody.add_body(name='p')
        plane(sp, bb, 1.35)
        axes(sp, sp.worldbody, 0.42, r=0.008)
        r = Robot(spec=sp, w=800, h=700, ss=2, fovy=26, amb=0.5)
        setb(r, 'p', (0, 0, 0), Rm)
        r.view([0, 0, 0], 1.95, 150, -24)
        save(trim(r.frame()), AS + full_name(f'a2_conv_{n}.png'))
        r.r.close()
# ---- conventions: body frame, camera frame

# FIGURE A2_part1_slide07_topic1_body.png
#        A2, part 1, slide 7 "A frame is a starting point with three arrows"; A2, part 1, slide 9 "Robot body and camera: same arrows, different habits" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_pictures_3d.py body
# FIGURE A2_part1_slide07_topic1_cam.png
#        A2, part 1, slide 9 "Robot body and camera: same arrows, different habits" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_pictures_3d.py body
if do('body'):
    sys.path.insert(0, (ROOT + '/A1'))
    import A1_turtlebot_model as tb3

    sp = tb3.spec()
    axes(sp, sp.worldbody, 0.20, r=0.0042, pos=(-0.0, 0, 0.10))
    r = Robot(spec=sp, w=900, h=800, ss=2, fovy=24, amb=0.5)
    r.view([0.02, 0, 0.12], 0.95, 215, -20)
    save(trim(r.frame()), AS + 'A2_part1_slide07_topic1_body.png')
    r.r.close()
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, GT.mjGEOM_BOX, [0.030, 0.055, 0.040], (0, 0, 0), (0.13, 0.19, 0.24, 1))
    g(b, GT.mjGEOM_CYLINDER, [0.027, 0.018, 0], (0.045, 0, 0), (0.043, 0.541, 0.561, 1), (0.7071, 0, 0.7071, 0))
    g(b, GT.mjGEOM_CYLINDER, [0.018, 0.0185, 0], (0.0455, 0, 0), (0.09, 0.13, 0.17, 1), (0.7071, 0, 0.7071, 0))
    R = np.column_stack([[0, -1, 0], [0, 0, -1], [1, 0, 0]])
    axes(sp, b, 0.20, r=0.0042, pos=(0.045, 0, 0), quat=quat(R.astype(float)))
    r = Robot(spec=sp, w=900, h=800, ss=2, fovy=24, amb=0.5)
    r.view([0.05, -0.02, -0.02], 0.95, 215, -20)
    save(trim(r.frame()), AS + 'A2_part1_slide07_topic1_cam.png')
    r.r.close()
# ---- quaternion figure

# FIGURE A2_part1_slide23_topic7_axis.png
#        A2, part 1, slide 47 "One axis and one angle are enough"; A2, part 1, slide 83 "The exponential map: from axis and angle to a matrix" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_pictures_3d.py axis
if do('axis'):
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='p')
    plane(sp, b, 1.35)
    n = np.array([0.45, -0.25, 0.86])
    n /= np.linalg.norm(n)
    w, h = 1000, 820
    v = ([0, 0, 0.04], 2.1, 150, -20)
    r = Robot(spec=sp, w=w, h=h, ss=2, fovy=26, amb=0.5)
    r.view(*v)
    P = Cam(*v, 26, w, h)
    acc = np.full((h, w, 3), PB, np.float32)
    for i, t in enumerate(np.linspace(0, 110, 5)):
        setb(r, 'p', (0, 0, 0), Rot.from_rotvec(n * math.radians(t)).as_matrix())
        f = r.frame().astype(np.float32)
        al = f[..., 3:] / 255 * (1 if i == 4 else 0.16 + 0.05 * i)
        acc = acc * (1 - al) + f[..., :3] * al
    c = from_arr(acc.astype(np.uint8))
    c.line([P(-n * 0.42), P(-n * 0.10)], THINK, 8, 0.6)
    c.arrow(*P(n * 0.08), *P(n * 0.52), THINK, 10, 34)
    u = np.cross(n, [0, 0, 1.0])
    u /= np.linalg.norm(u)
    vv = np.cross(n, u)
    arcp = [P(n * 0.36 + 0.10 * (u * math.cos(t) + vv * math.sin(t))) for t in np.linspace(0, 1.7 * math.pi, 50)]
    c.line(arcp, ACT, 7)
    c.arrow(*arcp[-4], *arcp[-1], ACT, 7, 26)
    c.text(P(n * 0.52)[0] + 22, P(n * 0.52)[1] + 24, 'axis n', 42, THINK, True)
    q = P(n * 0.36 + 0.10 * u)
    c.text(q[0] - 150, q[1] - 34, 'angle θ', 42, ACT, True)
    a = c.arr()
    ys, xs = np.where((np.abs(a.astype(int) - PB) > 6).any(-1))
    cv2.imwrite(AS + 'A2_part1_slide23_topic7_axis.png', a[max(0, ys.min() - 6) : ys.max() + 6, max(0, xs.min() - 6) : xs.max() + 6][..., ::-1])
# ---- the right-hand rule, shown by a robot hand

# FIGURE A2_part1_topic1_right_hand.png
#        A2, part 1, slide 8 "Your right hand shows where the third arrow goes" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_pictures_3d.py hand
if do('hand'):
    from scipy.optimize import minimize

    sp = mujoco.MjSpec.from_file(MEN + 'shadow_hand/right_hand.xml')
    for k in list(sp.keys):
        sp.delete(k)
    # index finger up, thumb to the right, middle finger towards the viewer
    Rh = np.column_stack([[0, 0, 1.0], [-1, 0, 0], [0, -1, 0]])
    root = sp.body('rh_forearm')
    root.quat = quat(Rh @ Rot.from_quat([1, 0, 1, 0]).as_matrix())
    paint = {'rh_ff': (0.18, 0.62, 0.36, 1), 'rh_mf': (0.18, 0.44, 0.86, 1), 'rh_th': (0.85, 0.23, 0.17, 1)}
    for b in sp.bodies:
        for gg in b.geoms:
            gg.material = ''
            gg.rgba = next((c for k, c in paint.items() if b.name.startswith(k)), (0.62, 0.67, 0.72, 1))
            if b.name == 'rh_forearm':
                gg.rgba = (0, 0, 0, 0)
                gg.group = 5
    W, H = 1000, 1000
    r = Robot(spec=sp, w=W, h=H, ss=2, fovy=24, amb=0.55)
    ang = dict(MFJ3=90, RFJ3=88, RFJ2=85, RFJ1=60, LFJ3=88, LFJ2=85, LFJ1=60)
    for n_, a in ang.items():
        r.d.qpos[r.jq('rh_' + n_)] = math.radians(a)
    th = ['THJ5', 'THJ4', 'THJ3', 'THJ2', 'THJ1']
    lim = [tuple(r.m.jnt_range[r.m.joint('rh_' + t).id]) for t in th]

    def off(q):
        for t, a in zip(th, q):
            r.d.qpos[r.jq('rh_' + t)] = a
        mujoco.mj_forward(r.m, r.d)
        return sum((1 - r.d.body(b).xmat.reshape(3, 3)[:, 2] @ np.array([1.0, 0, 0])) * w for b, w in (('rh_thdistal', 1), ('rh_thmiddle', 1), ('rh_thproximal', 0.2))) + 0.002 * np.dot(q, q)

    q = min((minimize(off, x0, bounds=lim, method='Powell') for x0 in (np.zeros(5), np.array([0.5, 0.2, 0, 0.5, 0.3]), np.array([-0.5, 0.2, 0, -0.5, 0.3]))), key=lambda s: s.fun)
    off(q.x)
    print('thumb', np.degrees(q.x).round(0), 'thumb direction', r.d.body('rh_thdistal').xmat.reshape(3, 3)[:, 2].round(2))
    v = ([0.030, 0.0, 0.352], 0.74, 122, -22)
    r.view(*v)
    P = Cam(*v, 24, W, H)
    c = from_arr(over(r.frame(), PB))
    tip = lambda b, L: r.d.body(b).xpos + r.d.body(b).xmat.reshape(3, 3)[:, 2] * L
    for b, d3, col, t, al, dx, dy in (
        ('rh_thdistal', (1, 0, 0), RED, 'x: thumb', 'c', 10, 60),
        ('rh_ffdistal', (0, 0, 1), GREEN, 'y: index finger', 'l', 24, 16),
        ('rh_mfdistal', (0, -1, 0), BLUE, 'z: middle finger', 'c', 62, 66),
    ):
        a = tip(b, 0.034)
        e = a + 0.045 * np.array(d3)
        c.arrow(*P(a), *P(e), col, 13, 40)
        c.text(P(e)[0] + dx, P(e)[1] + dy, t, 44, col, True, al)
    a = c.arr()
    ys, xs = np.where((np.abs(a.astype(int) - PB) > 6).any(-1))
    cv2.imwrite(AS + 'A2_part1_topic1_right_hand.png', a[max(0, ys.min() - 8) : ys.max() + 8, max(0, xs.min() - 8) : xs.max() + 8][..., ::-1])
    r.r.close()
# ---- one quaternion, read in the two orders

# FIGURE A2_part1_topic7_order_wxyz.png
#        A2, part 1, slide 48 "A quaternion packs axis and angle into four numbers" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_pictures_3d.py qorder
# FIGURE A2_part1_topic7_order_xyzw.png
#        A2, part 1, slide 48 "A quaternion packs axis and angle into four numbers" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_pictures_3d.py qorder
if do('qorder'):
    q4 = [0.7071, 0, 0, 0.7071]
    for n, Rm in (('wxyz', Rot.from_quat(q4, scalar_first=True)), ('xyzw', Rot.from_quat(q4))):
        print(n, 'rotation vector in degrees', np.degrees(Rm.as_rotvec()).round(1))
        sp = mujoco.MjSpec()
        bb = sp.worldbody.add_body(name='p')
        plane(sp, bb, 1.35)
        axes(sp, sp.worldbody, 0.42, r=0.008)
        r = Robot(spec=sp, w=800, h=700, ss=2, fovy=26, amb=0.5)
        setb(r, 'p', (0, 0, 0), Rm.as_matrix())
        r.view([0, 0, 0], 1.95, 150, -24)
        save(trim(r.frame()), AS + f'A2_part1_topic7_order_{n}.png')
        r.r.close()


def ghost_arm(q, v, W, H, al=0.42):
    """the UR5e half transparent, as a canvas for lines and arrows"""
    r = Robot(spec=urspec(), w=W, h=H, ss=2, fovy=28, amb=0.55)
    r.d.qpos[:6] = q
    r.view(*v)
    a = r.frame().astype(np.float32)
    r.r.close()
    k = a[..., 3:] / 255 * al
    return from_arr((a[..., :3] * k + np.array(PB, np.float32) * (1 - k)).astype(np.uint8)), Cam(*v, 28, W, H)


def crop(c, fn, pad=10):
    a = c.arr()
    ys, xs = np.where((np.abs(a.astype(int) - PB) > 6).any(-1))
    cv2.imwrite(fn, a[max(0, ys.min() - pad) : ys.max() + pad, max(0, xs.min() - pad) : xs.max() + pad][..., ::-1])


# ---- the six joint axes of the UR5e

# FIGURE A2_part1_G4_joint_axes.png
#        A2, part 1, slide 90 "Screw axes: no frames on the links needed" | topic Go deeper A2.G4
#        only this one: python3 A2/A2_part1_pictures_3d.py screw
if do('screw'):
    q = np.zeros(6)  # the zero posture: the screw axes on the slide belong to it
    c, P = ghost_arm(q, ([-0.42, -0.10, 0.12], 2.25, -52, -15), 1500, 900)
    pose(q)
    cols = [BLUE, ACT, ACT, ACT, THINK, SENSE]
    for i in range(6):
        o, ax = d.xanchor[i].copy(), d.xaxis[i].copy()
        a, e = o - 0.13 * ax, o + 0.20 * ax
        c.arrow(*P(a), *P(e), cols[i], 11, 34)
        n = P(o + 0.255 * ax)
        c.circ(*n, 27, fill=cols[i])
        c.text(n[0], n[1] + 14, str(i + 1), 42, WHITE, True, 'c')
    crop(c, AS + 'A2_part1_G4_joint_axes.png')
# ---- one column of the Jacobian: axis x lever

# FIGURE A2_part1_G9_axis_and_lever.png
#        A2, part 1, slide 104 "Any arm: axis times lever" | topic Go deeper A2.G9
#        only this one: python3 A2/A2_part1_pictures_3d.py lever
if do('lever'):
    q = np.radians([180, -40, 60, -110, -90, 0])
    c, P = ghost_arm(q, ([0.36, 0.0, 0.30], 2.35, 118, -14), 1300, 1100)
    x, _ = pose(q)
    Jp = np.zeros((3, m.nv))
    mujoco.mj_jacSite(m, d, Jp, None, sid)
    o, ax = d.xanchor[1].copy(), d.xaxis[1].copy()
    vel = np.cross(ax, x - o)
    print('column 2 from the model', Jp[:, 1].round(4), 'axis x lever', vel.round(4))
    c.arrow(*P(o - 0.16 * ax), *P(o + 0.24 * ax), THINK, 12, 38)
    c.line([P(o), P(x)], INK, 6, 0.9, [8, 14])
    c.arrow(*P(x), *P(x + 0.34 * vel), ACT, 14, 42)
    c.circ(*P(o), 14, fill=THINK)
    c.circ(*P(x), 14, fill=AMB)
    k = P(o + 0.24 * ax)
    c.text(k[0] - 10, k[1] - 34, 'axis a', 48, THINK, True, 'c')
    k = P((o + x) / 2)
    c.text(k[0], k[1] - 34, 'lever r', 48, INK, True, 'c')
    k = P(x + 0.34 * vel)
    c.text(k[0] + 30, k[1] + 20, 'a × r', 52, ACT, True)
    crop(c, AS + 'A2_part1_G9_axis_and_lever.png')
