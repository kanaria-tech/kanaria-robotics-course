"""3D animations and pictures for deck 2.  PREV=1: only 4 frames per item as /tmp/robotics/B2/pv_<name>.jpg"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *
import pickle, json

do = do_(sys.argv[1:])
PV = os.environ.get('PREV')
LGT = (0.86, 0.88, 0.90, 1)
STEEL = (0.70, 0.74, 0.78, 1)
O_ = OC[:3]
T_ = TC[:3]
V_ = VC[:3]
A_ = AC[:3]


def emit(name, n, frame, fps, col=128, hold=12):
    if PV:
        ims = [frame(int(k * (n - 1))) for k in (0, 0.33, 0.66, 1)]
        cv2.imwrite(
            f'/tmp/robotics/B2/pv_{name}.jpg',
            cv2.resize(np.vstack([np.hstack(ims[:2]), np.hstack(ims[2:])]), None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA)[..., ::-1],
        )
        return
    write_gif([frame(k) for k in range(n)], GIF + full_name(f'b2_{name}.gif'), fps, col, hold_last=hold)


def light(sp):
    for b in sp.bodies:
        for e in b.geoms:
            if e.group < 3:
                pass


# ---------------- hand
def hand(side='right', rot=None, pos=(0, 0, 0), cam_light=False, dark=False):
    sp = mujoco.MjSpec.from_file(MEN + f'shadow_hand/{side}_hand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    r = [b for b in sp.bodies if 'forearm' in b.name][0]
    r.quat = quat(rot if rot is not None else np.eye(3))
    r.pos = pos
    cols = {'th': OC, 'ff': (0.90, 0.92, 0.94, 1), 'mf': (0.90, 0.92, 0.94, 1), 'rf': (0.90, 0.92, 0.94, 1), 'lf': (0.90, 0.92, 0.94, 1)}
    for b in sp.bodies:
        k = b.name[3:5]
        c = cols.get(k, (0.42, 0.49, 0.56, 1) if dark else (0.30, 0.36, 0.42, 1))
        for e in b.geoms:
            if e.classname.name.endswith('visual') or e.contype == 0:
                e.material = ''
                e.rgba = c
    return sp


def HQ(m, **k):
    q = np.zeros(m.nq)
    nm = [m.joint(i).name[-4:] for i in range(24)]
    for a, v in k.items():
        for i, n in enumerate(nm):
            if n == a or (a[:2] == 'F_' and n[:2] in ('FF', 'MF', 'RF', 'LF') and n[3:] == a[2:]):
                q[m.jnt_qposadr[i]] = v
    return q


FL = dict(THJ4=0.25, THJ1=0.1, FFJ4=-0.12, LFJ4=-0.12)
FI = dict(F_3=1.45, F_2=1.5, F_1=1.0, THJ4=1.1, THJ5=0.4, THJ2=0.4, THJ1=0.9)
PI = dict(FFJ3=0.95, FFJ2=0.8, FFJ1=0.4, MFJ3=0.2, RFJ3=0.15, THJ4=1.18, THJ5=0.30, THJ2=0.30, THJ1=0.55, MFJ2=0.2, RFJ2=0.2, LFJ2=0.2)
PW = dict(F_3=0.75, F_2=1.05, F_1=0.65, THJ4=1.15, THJ5=0.25, THJ2=0.1, THJ1=0.55)
HK = dict(F_3=0.1, F_2=1.5, F_1=1.1, THJ4=0.1)
TR = dict(FFJ3=0.8, FFJ2=0.75, FFJ1=0.4, MFJ3=0.85, MFJ2=0.75, MFJ1=0.4, RFJ3=0.15, LFJ3=0.1, RFJ2=0.2, LFJ2=0.2, THJ4=1.2, THJ5=0.45, THJ2=0.30, THJ1=0.45)

# FIGURE B2_part2_slide34_topic8_syn.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py syn
if do('syn'):
    W, H = 1240, 620
    R = Robot(spec=hand(), w=860, h=H, ss=2, fovy=28, amb=0.5)
    R.view([0.02, 0, 0.345], 0.62, 205, -8)
    m = R.m
    qa, qb, qc = HQ(m, **FL), HQ(m, **FI), HQ(m, **PI)
    N = 120

    def fr(k):
        u = k / N * 4
        a, b = (0, ease(1 - u)) if u < 1 else (ease(u - 1), 0) if u < 2 else (ease(3 - u), 0) if u < 3 else (0, ease(u - 3))
        a = 0.8 * a
        R.d.qpos[:] = qa + a * (qb - qa) + b * (qc - qa)
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :860] = over(R.frame(), PB)
        c = from_arr(im)
        c.rrect(872, 1, 366, H - 2, 18, fill=LT)
        c.text(900, 60, 'knob 1: close', 34, T_, True)
        c.rrect(900, 84, 300, 24, 8, fill=(0.86, 0.89, 0.91))
        c.circ(900 + 300 * a / 0.8, 96, 18, fill=T_)
        c.text(900, 190, 'knob 2: pinch', 34, O_, True)
        c.rrect(900, 214, 300, 24, 8, fill=(0.86, 0.89, 0.91))
        c.circ(900 + 300 * b, 226, 18, fill=O_)
        c.text(900, 320, '24 joints', 30, INK, True)
        lo, hi = m.jnt_range[:24].T
        q = R.d.qpos[:24]
        for i in range(24):
            v = np.clip((q[i] - lo[i]) / (hi[i] - lo[i]), 0, 1)
            x = 900 + i * 12.7
            c.rrect(x, 350, 8, 220, 3, fill=(0.86, 0.89, 0.91))
            c.rrect(x, 350 + 220 * (1 - v), 8, max(2, 220 * v), 3, fill=O_ if i >= 19 else INK)
        return c.arr()

    emit('syn', N, fr, 14)

# FIGURE B2_part2_slide32_topic8_g1.png
#        Slide number: see the table in B2/README.md
# FIGURE B2_part2_slide32_topic8_g2.png
#        Slide number: see the table in B2/README.md
# FIGURE B2_part2_slide32_topic8_g3.png
#        Slide number: see the table in B2/README.md
# FIGURE B2_part2_slide32_topic8_g4.png
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py grasps
if do('grasps'):
    out = []
    for nm, q, ob in (('power', PW, ('cyl', 0.021)), ('pinch', PI, ('sph', 0.012)), ('tripod', TR, ('box', 0.013)), ('hook', HK, ('bar', 0.011))):
        sp = hand()
        w = sp.worldbody
        b = w.add_body(name='ob', pos=(-0.05, -0.02, 0.33))
        if ob[0] == 'cyl':
            g(b, CY, [ob[1], 0.075, 0], (0, 0, 0), AC, quat(rx(pi / 2)))
        elif ob[0] == 'bar':
            g(b, CY, [ob[1], 0.085, 0], (0, 0, 0), AC, quat(rx(pi / 2)))
        elif ob[0] == 'sph':
            g(b, SP, [ob[1], 0, 0], (0, 0, 0), AC)
        else:
            g(b, BX, [ob[1]] * 3, (0, 0, 0), AC)
        R = Robot(spec=sp, w=340, h=420, ss=2 if PV else 3, fovy=28, amb=0.5)
        R.view([0.02, 0, 0.335], 0.60, 205, -8)
        R.d.qpos[:] = HQ(R.m, **q)
        mujoco.mj_forward(R.m, R.d)
        P = lambda n: R.d.geom_xpos[[i for i in range(R.m.ngeom) if R.m.body(R.m.geom_bodyid[i]).name == 'rh_' + n and R.m.geom_contype[i] == 0][-1]].copy()
        th, ff, mf, rf, lf = [P(x) for x in ('thdistal', 'ffdistal', 'mfdistal', 'rfdistal', 'lfdistal')]
        pal = R.d.body('rh_palm').xpos
        pr = [R.d.body(f'rh_{x}proximal').xpos for x in ('ff', 'mf', 'rf', 'lf')]
        p = {
            'pinch': (th + ff) / 2,
            'tripod': (th + (ff + mf) / 2) / 2,
            'power': np.mean(pr, 0) + np.array([0.033, 0, 0.016]),
            'hook': np.mean([R.d.body(f'rh_{x}middle').xpos for x in ('ff', 'mf', 'rf', 'lf')], 0) + np.array([0.024, 0, -0.008]),
        }[nm]
        print(nm, 'gap', np.linalg.norm(th - ff).round(3))
        setb(R, 'ob', p + np.array([0, 0, 0.0]))
        out.append(over(R.frame(), PB))
    if PV:
        cv2.imwrite('/tmp/robotics/B2/pv_grasps.jpg', np.hstack(out)[..., ::-1])
    else:
        [save(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), AS + full_name(f'b2_g{i+1}.png')) for i, o in enumerate(out)]
# ---------------- impedance

# FIGURE B2_part2_slide06_topic3_spring.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py spring
if do('spring'):
    P = pickle.load(open((ROOT + '/B2/intermediate/p2_mj.pkl'), 'rb'))
    W, H = 1240, 620
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    R = Robot(spec=sp, w=614, h=H, ss=2, fovy=26, amb=0.5)
    v = ([0.22, 0, 0.50], 1.95, 150, -14)
    R.view(*v)
    cam = Cam(*v, 26, 614, H)
    L = [P['imp400'], P['imp2000']]
    n = len(L[0][0])
    ks = list(range(40, n, 3))
    N = len(ks)

    def fr(j):
        k = ks[(j + 27) % N]
        o = np.full((H, W, 3), 255, np.uint8)
        for i, (lg, x0) in enumerate(L):
            t, q, x, f = lg[k]
            R.d.qpos[:7] = q
            c = from_arr(np.ascontiguousarray(over(R.frame(), PB)))
            a = cam(x0)
            b = cam(x)
            d = 100 * (x[1] - x0[1])
            col = (V_, T_)[i]
            c.text(24, 46, ('Soft: 400 N/m', 'Stiff: 2,000 N/m')[i], 35, col, True)
            c.text(24, 84, 'the same push of 20 N', 29, GRY)
            c.circ(*a, 17, stroke=col, w=5)
            c.line([(a[0] - 26, a[1]), (a[0] + 26, a[1])], col, 3)
            c.line([(a[0], a[1] - 26), (a[0], a[1] + 26)], col, 3)
            if abs(f[1]) > 1:
                s = np.sign(f[1])
                e = cam(x - np.array([0, s * (0.05 + 0.012 * abs(f[1])), 0]))
                e2 = cam(x - np.array([0, s * 0.045, 0]))
                c.arrow(*e, *e2, GRY, 12, 34)  # grey: a force ON the hand, F_ext
            c.text(590, H - 70, 'moves away by', 28, GRY, False, 'r')
            c.text(590, H - 20, f'{abs(d):.1f} cm', 50, col, True, 'r')
            o[:, i * 626 : i * 626 + 614] = c.arr()
        return o

    emit('spring', N, fr, 12, hold=10)

# FIGURE B2_part2_slide19_topic5_guide.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py guide
if do('guide'):
    P = pickle.load(open((ROOT + '/B2/intermediate/p2_mj.pkl'), 'rb'))
    W, H = 1240, 620
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    g(sp.worldbody, CY, [0.62, 0.01, 0], (0.15, 0, -0.012), FLOOR)
    R = Robot(spec=sp, w=614, h=H, ss=2, fovy=26, amb=0.5)
    v = ([0.18, 0, 0.47], 2.45, 150, -14)
    R.view(*v)
    cam = Cam(*v, 26, 614, H)
    (A, x0), (B, _) = P['guide'], P['fall']
    kf = [i for i, l in enumerate(B) if l[2][2] < 0.10][0]
    ks = list(range(0, len(A), 4))
    N = len(ks)
    print('fall time', B[kf][0])

    def fr(j):
        k = ks[j]
        o = np.full((H, W, 3), 255, np.uint8)
        for i, lg in enumerate((B, A)):
            kk = min(kf, max(0, k - 20)) if i == 0 else k
            t, q, x, f = lg[kk]
            R.d.qpos[:7] = q
            c = from_arr(np.ascontiguousarray(over(R.frame(), PB)))
            col = (O_, T_)[i]
            c.text(24, 46, ('Motors without current', 'Motors carry the weight')[i], 35, col, True)
            c.text(24, 84, ('the arm falls', 'a person leads the arm')[i], 29, GRY)
            if i == 1:
                L = [cam(a[2]) for a in lg[: k + 1 : 4]]
                c.line(L, V_, 4, 0.6) if len(L) > 1 else None
                F = np.linalg.norm(f)
                if F > 1:
                    h = cam(x)
                    c.circ(*h, 30, fill=V_, a=0.35)
                    c.circ(*h, 30, stroke=V_, w=4)
                c.rrect(330, H - 112, 276, 104, 14, fill=WHITE, a=0.92)
                c.text(590, H - 72, 'pull of the hand', 28, GRY, False, 'r')
                c.text(590, H - 26, f'{F:.0f} N' if F > 1 else 'let go: it stays', 40, V_ if F > 1 else T_, True, 'r')
            o[:, i * 626 : i * 626 + 614] = c.arr()
        return o

    emit('guide', N, fr, 12)

# FIGURE B2_part2_slide15_topic5_lead.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py lead
if do('lead'):
    W, H = 1240, 620
    sp = mujoco.MjSpec()
    for i, (nm, y) in enumerate((('l_', -0.20), ('f_', 0.20))):
        a = mujoco.MjSpec.from_file(MEN + 'robotstudio_so101/so101.xml')
        f = sp.worldbody.add_frame(pos=(0, y, 0))
        sp.attach(a, prefix=nm, frame=f)
    g(sp.worldbody, BX, [0.30, 0.42, 0.008], (0.12, 0, -0.012), FLOOR)
    for b in sp.bodies:
        for e in b.geoms:
            if b.name[:2] in ('l_', 'f_') and e.group < 3 and 'sts3215' not in (e.meshname or ''):
                e.material = ''
                e.rgba = TC if b.name[0] == 'l' else OC
    R = Robot(spec=sp, w=860, h=H, ss=2, fovy=28, amb=0.5)
    v = ([0.10, 0, 0.13], 1.15, 150, -20)
    R.view(*v)
    cam = Cam(*v, 28, 860, H)
    N = 110
    jn = ['shoulder_pan', 'shoulder_lift', 'elbow_flex', 'wrist_flex', 'wrist_roll', 'gripper']
    lab = ['base', 'shoulder', 'elbow', 'wrist', 'turn', 'gripper']
    qi = lambda p: [R.jq(p + n) for n in jn]
    rg = R.m.jnt_range[:6]

    def jt(t):
        u = 2 * pi * t
        return np.array(
            [0.55 * s_(u), -0.35 + 0.45 * s_(u + 0.9), 0.35 + 0.45 * s_(2 * u + 0.3), 0.55 + 0.35 * s_(u + 2.0), 0.8 * s_(2 * u), 0.55 + 0.6 * s_(3 * u)]
        )

    def fr(k):
        t = k / N
        a = jt(t)
        b = jt(t - 0.022)
        R.d.qpos[qi('l_')] = a
        R.d.qpos[qi('f_')] = b
        f = over(R.frame(), PB)
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :860] = f
        c = from_arr(im)
        s = [i for i in range(R.m.nsite) if 'l_gripperframe' in R.m.site(i).name][0]
        h = cam(R.d.site_xpos[s])
        p = cam((-0.10, -0.20, 0.0))
        q = cam((-0.10, 0.20, 0.0))
        c.text(24, 46, 'Leader and follower', 35, INK, True)
        c.text(24, 84, 'the left arm is moved by hand, the right one copies it', 29, GRY)
        c.rrect(872, 1, 366, H - 2, 18, fill=LT)
        c.text(900, 56, 'joint angles', 34, INK, True)
        c.text(900, 96, 'leader', 28, T_, True)
        c.text(1000, 96, 'follower', 28, O_, True)
        for i in range(6):
            y = 140 + i * 78
            lo, hi = rg[i]
            c.text(900, y + 8, lab[i], 27, GRY)
            c.rrect(900, y + 20, 310, 12, 4, fill=(0.86, 0.89, 0.91))
            c.rrect(900, y + 38, 310, 12, 4, fill=(0.86, 0.89, 0.91))
            c.circ(900 + 310 * (a[i] - lo) / (hi - lo), y + 26, 10, fill=T_)
            c.circ(900 + 310 * (b[i] - lo) / (hi - lo), y + 44, 10, fill=O_)
        return c.arr()

    emit('lead', N, fr, 16, hold=1)


# ---------------- two arms
class AL:
    def __init__(s, sp):
        s.m = sp.compile()
        s.d = mujoco.MjData(s.m)
        m = s.m
        s.J = np.zeros((3, m.nv))
        s.K = s.J.copy()
        s.q = {}
        s.v = {}
        s.s = {}
        for sd in ('left', 'right'):
            js = [
                mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f'{sd}/{n}')
                for n in ('waist', 'shoulder', 'elbow', 'forearm_roll', 'wrist_angle', 'wrist_rotate')
            ]
            s.q[sd] = [m.jnt_qposadr[j] for j in js]
            s.v[sd] = [m.jnt_dofadr[j] for j in js]
            s.s[sd] = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, sd + '/gripper')

    def ik(s, sd, p, Rm, n=300):
        for _ in range(n):
            mujoco.mj_kinematics(s.m, s.d)
            mujoco.mj_comPos(s.m, s.d)
            x = s.d.site_xpos[s.s[sd]]
            R0 = s.d.site_xmat[s.s[sd]].reshape(3, 3)
            e = np.r_[p - x, 0.3 * Rot.from_matrix(Rm @ R0.T).as_rotvec()]
            if np.linalg.norm(e) < 1e-5:
                return 0.0
            mujoco.mj_jacSite(s.m, s.d, s.J, s.K, s.s[sd])
            J = np.vstack([s.J, 0.3 * s.K])[:, s.v[sd]]
            dq = J.T @ np.linalg.solve(J @ J.T + 1e-5 * np.eye(6), e)
            s.d.qpos[s.q[sd]] += dq * min(1, 0.3 / max(1e-9, np.abs(dq).max()))
        return np.linalg.norm(e)


def aloha():
    sp = mujoco.MjSpec.from_file(MEN + 'aloha/aloha.xml')
    [sp.delete(k) for k in list(sp.keys)]
    return sp


def boxpath(t):
    u = 2 * pi * t
    return np.array([0.05 * s_(u), 0.02 + 0.09 * s_(2 * u + 0.4), 0.30 + 0.07 * s_(u + 1.2)]), 0.30 * s_(u)


HB = 0.10


def grips(p, a):
    X = np.array([c_(a), 0, -s_(a)])
    o = []
    for sg in (-1, 1):
        z = np.array([1.0, 0, 0])  # placeholder
    return X


# FIGURE B2_part2_slide31_topic8_two.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py two
if do('two'):
    W, H = 1240, 620
    sp = aloha()
    b = sp.worldbody.add_body(name='box', pos=(0.3, 0.3, 0.3))
    g(b, BX, [HB, 0.05, 0.035], (0, 0, 0), AC)
    g(b, BX, [0.002, 0.051, 0.036], (0, 0, 0), (0.80, 0.52, 0.14, 1))
    g(sp.worldbody, BX, [0.62, 0.36, 0.01], (0, -0.01, -0.012), FLOOR)
    A = AL(sp)
    m = A.m
    A.d.qpos[:] = mujoco.MjModel.from_xml_path(MEN + 'aloha/aloha.xml').key_qpos[0]
    mujoco.mj_forward(m, A.d)
    S0 = {k: A.d.site_xmat[i].reshape(3, 3).copy() for k, i in A.s.items()}
    print({k: (A.d.site_xpos[i].round(2).tolist(), S0[k].round(1).tolist()) for k, i in A.s.items()})
    N = 110
    Q = []
    er = []
    for k in range(N):
        p, a = boxpath(k / N)
        Rb = ry(a)
        for sd, sg in (('left', -1), ('right', 1)):
            T = p + Rb @ np.array([sg * (HB - 0.012), 0, 0])
            er.append(A.ik(sd, T, Rb @ (np.eye(3) if sg < 0 else rz(pi)), 600 if k == 0 else 60))
        Q.append((A.d.qpos.copy(), p, a))
    print('ik error max', max(er))
    R = Robot(spec=sp, w=860, h=H, ss=2, fovy=28, amb=0.5)
    v = ([0, 0, 0.24], 1.75, 90 + 0, -18)
    R.view(*v)
    fin = [R.jq(f'{s}/{f}') for s in ('left', 'right') for f in ('left_finger', 'right_finger')]

    def fr(k):
        k = (k + 19) % N
        q, p, a = Q[k]
        R.d.qpos[:] = q
        R.d.qpos[fin] = 0.030
        setb(R, 'box', p, ry(a))
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :860] = over(R.frame(), PB)
        c = from_arr(im)
        u = 2 * pi * k / N
        e = 1.0 * abs(s_(1.5 * u)) + 0.15 * abs(s_(5 * u))
        e = min(1, e)
        c.text(24, 46, 'Two arms, one box', 35, INK, True)
        c.text(24, 84, 'every arm follows its own plan, up to 1 mm wrong', 29, GRY)
        c.rrect(872, 1, 366, H - 2, 18, fill=LT)
        c.text(900, 56, 'plans differ by', 28, GRY)
        c.text(900, 112, f'{e:.1f} mm', 50, INK, True)
        y = 190
        for nm, K, col in (('both stiff', 200.0, O_), ('one soft', 1.0, T_)):
            F = K * e / 2 if nm == 'both stiff' else K * e
            c.text(900, y, nm + ': squeeze', 28, GRY)
            c.rrect(900, y + 18, 310, 26, 6, fill=(0.86, 0.89, 0.91))
            c.rrect(900, y + 18, max(3, 310 * F / 110), 26, 6, fill=col)
            c.text(900, y + 104, f'{F:.0f} N' if nm == 'both stiff' else f'{F:.1f} N', 56, col, True)
            y += 190
        c.text(900, H - 34, '200 N/mm and 1 N/mm', 27, GRY)
        return c.arr()

    emit('two', N, fr, 14, hold=1)

# FIGURE B2_part2_slide10_topic3_task.png
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_animations_3d.py task
if do('task'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    g(w, BX, [0.30, 0.19, 0.006], (0, 0, -0.006), (0.42, 0.55, 0.60, 1))
    [g(w, BX, [0.012, 0.19, 0.03], (x, 0, -0.042), DARK) for x in (-0.27, 0.27)]
    g(w, CY, [0.024, 0.10, 0], (-0.02, 0, 0.155), VC)
    g(w, CY, [0.034, 0.012, 0], (-0.02, 0, 0.06), DARK)
    g(w, SP, [0.034, 0, 0], (-0.02, 0, 0.034), AC)
    axes(sp, w, L=0.17, pos=(-0.02, 0, 0.004))
    g(w, BX, [0.10, 0.03, 0.0008], (-0.15, 0, 0.0012), (0.88, 0.95, 0.95, 1))
    R = Robot(spec=sp, w=900, h=700, ss=2 if PV else 3, fovy=28, amb=0.5)
    v = ([0, 0, 0.045], 1.32, 125, -27)
    R.view(*v)
    im = R.frame()
    cam = Cam(*v, 28, 900, 700)
    print([tuple(round(float(x)) for x in cam(p)) for p in ((0.15, 0, 0.004), (-0.02, 0.17, 0.004), (-0.02, 0, 0.174))])
    ys, xs = np.where(im[..., 3] > 4)
    print(xs.min(), ys.min(), xs.max(), ys.max())
    save(trim(im), AS + 'B2_part2_slide10_topic3_task.png')
    cv2.imwrite('/tmp/robotics/B2/t.jpg', over(im, PB)[..., ::-1])


# FIGURE B2_part2_G12_press.png | Go deeper B2.G12: 15 N down and the torques of the joints
# FIGURE B2_part2_G14_ellipse.png | Go deeper B2.G14: acceleration of the hand for 10 N in every direction
#        only these: python3 B2/B2_part2_animations_3d.py press ellipse
def side(q, look, dist, w=620, h=620):
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=20, amb=0.5)
    v = (look, dist, 90, 0)
    R.view(*v)
    R.d.qpos[:7] = q
    mujoco.mj_forward(R.m, R.d)
    return R, Cam(*v, 20, w, h), from_arr(np.ascontiguousarray(over(R.frame(), PB)))


QH = np.array([0, -0.35, 0, -2.1, 0, 1.75, 0.785])
QS = np.array([0, 0.75, 0, -0.75, 0, 1.50, 0.785])
if do('press') or do('ellipse'):
    N = json.load(open(ROOT + '/B2/B2_part2_robot_numbers.json'))
if do('press'):
    R, cam, c = side(QH, [0.19, 0, 0.42], 3.15)
    hp = R.d.site('attachment_site').xpos.copy()
    a, b = cam(hp), cam(hp - np.array([0, 0, 0.30]))
    c.arrow(*a, *b, O_, 12, 34)
    c.text(b[0] - 22, b[1] - 6, 'F = 15 N', 34, O_, True, 'r')
    y = cam([0, 0, 0.18])[1]
    tau = N['press']['tau']
    for i, nm, dx, dy, al in ((2, 'joint 2', -52, 4, 'r'), (4, 'joint 4', -46, -34, 'r'), (6, 'joint 6', -10, -104, 'l')):
        p = cam(R.d.joint(f'joint{i}').xanchor)
        c.circ(*p, 13, fill=V_, stroke=(1, 1, 1), w=3)
        c.text(p[0] + dx, p[1] + dy, nm, 28, INK, True, al)
        c.text(p[0] + dx, p[1] + dy + 34, mi(f'{tau[i - 1]:+.2f}') + ' Nm', 32, V_, True, al)
        print(nm, tau[i - 1])
    cv2.imwrite(AS + 'B2_part2_G12_press.png', c.arr()[..., ::-1])
if do('ellipse'):
    out = np.full((620, 1252, 3), 255, np.uint8)
    for i, (k, q, t) in enumerate((('work', QH, 'Hand near the base'), ('far', QS, 'Hand far away'))):
        L = N['lambda_' + k]
        R, cam, c = side(q, [0.40, 0, 0.42], 3.6)
        hp = R.d.site('attachment_site').xpos.copy()
        S = 0.075  # metres of the picture for 1 m/s2
        E = [cam(hp + S * np.array([x, 0, z])) for x, z in zip(*L['ellipse'])]
        c.line(E, T_, 5, 0.95, None, True)
        poly(c, E, T_, 0.18)
        h = cam(hp)
        f = cam(hp + np.array([0.20, 0, 0]))
        c.arrow(*h, *f, O_, 9, 26)
        a = np.array(L['a10x'])
        g_ = cam(hp + S * np.array([a[0], 0, a[2]]))
        c.line([h, g_], T_, 7)
        c.circ(*g_, 10, fill=T_)
        c.text(f[0] - 4, f[1] + 40, '10 N', 30, O_, True, 'r' if i else 'l')
        c.text(24, 46, t, 35, INK, True)
        c.text(24, 84, f"push forwards: {L['eff'][0]:.1f} kg, sideways: {L['eff'][1]:.1f} kg", 28, GRY)
        out[:, i * 632 : i * 632 + 620] = c.arr()
        print(k, L['eff'], 'angle', L['angle'])
    cv2.imwrite(AS + 'B2_part2_G14_ellipse.png', out[..., ::-1])

# numbers for B2.G23: principal components of five hand postures of this lecture (set by hand, an example for the method)
if do('pca'):
    m = hand().compile()
    names = ('open', 'power', 'pinch', 'tripod', 'hook')
    Q = np.degrees(np.array([HQ(m)] + [HQ(m, **q) for q in (PW, PI, TR, HK)])[:, :24])
    D = Q - Q.mean(0)
    U, S, Vt = np.linalg.svd(D, full_matrices=False)
    ex = S**2 / (S**2).sum()
    rec = Q.mean(0) + (U[:, :2] * S[:2]) @ Vt[:2]
    o = dict(names=names, explained=[round(100 * float(x), 1) for x in ex[:4]], rms2=round(float(np.sqrt(((rec - Q) ** 2).mean())), 1), rms0=round(float(np.sqrt((D**2).mean())), 1), joints=int(Q.shape[1]))
    print(o)
    json.dump(o, open(ROOT + '/B2/B2_part2_hand_numbers.json', 'w'))
