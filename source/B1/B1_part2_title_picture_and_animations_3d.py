import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from canvas2d import *
from mjr import *

do = do_(sys.argv[1:])
AS_ = ROOT + '/pictures/'


def spec(f):
    return mujoco.MjSpec.from_file(MEN + f)


def tiago():
    sp = spec('pal_tiago/tiago.xml')
    return sp


def pose_tiago(R):
    for n, v in dict(
        torso_lift_joint=0.12,
        arm_1_joint=1.35,
        arm_2_joint=-0.25,
        arm_3_joint=-1.6,
        arm_4_joint=1.75,
        arm_5_joint=0.2,
        arm_6_joint=-0.2,
        arm_7_joint=0,
        gripper_right_finger_joint=0.03,
        gripper_left_finger_joint=0.03,
        head_2_joint=-0.35,
    ).items():
        R.d.qpos[R.jq(n)] = v


def pose_stretch(R):
    R.d.qpos[:] = R.m.key_qpos[0]
    for n, v in dict(
        joint_lift=0.72,
        joint_arm_l3=0.09,
        joint_arm_l2=0.09,
        joint_arm_l1=0.09,
        joint_arm_l0=0.09,
        joint_wrist_yaw=0.5,
        joint_head_pan=-1.2,
        joint_head_tilt=-0.4,
    ).items():
        R.d.qpos[R.jq(n)] = v


# FIGURE B1_part2_slide34_topic6_stretch.png
#        B1, part 2, slide 34 "Four bodies that can go and grasp" | topic B1.6 Mobile manipulators | book: Figure 11.11 (page 169)
# FIGURE B1_part2_slide34_topic6_tiago.png
#        B1, part 2, slide 34 "Four bodies that can go and grasp" | topic B1.6 Mobile manipulators | book: Figure 11.11 (page 169)
# FIGURE B1_part2_slide34_topic6_spot.png
#        B1, part 2, slide 34 "Four bodies that can go and grasp" | topic B1.6 Mobile manipulators | book: Figure 11.11 (page 169)
# FIGURE B1_part2_slide13_topic3_g1.png
#        B1, part 2, slide 13 "Humanoids: the shape of our world" | topic B1.3 Legs and humanoids ; B1, part 2, slide 34 "Four bodies that can go and grasp" | topic B1.6 Mobile manipulators | book: Figure 11.11 (page 169)
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py stills
if do('stills'):
    out = []
    for f, ps, look, dist, az, el in (
        ('hello_robot_stretch_3/stretch.xml', pose_stretch, (0, -0.15, 0.68), 3.9, -60, -10),
        ('pal_tiago/tiago.xml', pose_tiago, (0.15, 0, 0.62), 3.9, -140, -10),
        ('boston_dynamics_spot/spot_arm.xml', None, (0.1, 0, 0.42), 4.0, 140, -12),
        ('unitree_g1/g1.xml', None, (0, 0, 0.68), 3.9, 150, -8),
    ):
        R = Robot(f, 700, 900, 2, key=0 if 'tiago' not in f else None, amb=0.52)
        ps and ps(R)
        R.view(look, dist, az, el)
        im = R.frame()
        R.r.close()
        n = f.split('/')[0].split('_')[-1] if 'stretch' not in f else 'stretch'
        n = {'tiago': 'tiago', 'spot': 'spot', 'g1': 'g1', 'stretch': 'stretch'}[n]
        save(trim(im), AS_ + full_name(f'b1_{n}.png'))
        out.append(over(im, (241, 244, 246)))
        out.append(over(im, DKB))
    cv2.imwrite('/tmp/robotics/B1/a.jpg', np.hstack([cv2.resize(o, None, fx=0.42, fy=0.42, interpolation=cv2.INTER_AREA) for o in out])[..., ::-1])


def quat(M):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.asarray(M, float).flatten())
    return q


def ikchain(m, d, kind, idx, dofs, tp, TR=None, it=14, lam=1e-4, qlim=True):
    """moves the joints with dof numbers dofs until site/body idx reaches position tp (and rotation TR)"""
    Jp, Jr = np.zeros((3, m.nv)), np.zeros((3, m.nv))
    jn = [int(m.dof_jntid[i]) for i in dofs]
    qa = [int(m.jnt_qposadr[j]) for j in jn]
    for _ in range(it):
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)
        (mujoco.mj_jacSite if kind == 'site' else mujoco.mj_jacBody)(m, d, Jp, Jr, idx)
        x = (d.site_xpos if kind == 'site' else d.xpos)[idx]
        Rm = (d.site_xmat if kind == 'site' else d.xmat)[idx].reshape(3, 3)
        e = tp - x
        J = Jp[:, dofs]
        if TR is not None:
            E = TR @ Rm.T
            w = 0.5 * np.array([E[2, 1] - E[1, 2], E[0, 2] - E[2, 0], E[1, 0] - E[0, 1]])
            e = np.r_[e, w]
            J = np.vstack([J, Jr[:, dofs]])
        dq = J.T @ np.linalg.solve(J @ J.T + lam * np.eye(len(e)), e)
        dq *= min(1, 0.15 / max(1e-9, abs(dq).max()))
        for q, v, j in zip(qa, dq, jn):
            d.qpos[q] += v
            if qlim and m.jnt_limited[j]:
                d.qpos[q] = np.clip(d.qpos[q], *m.jnt_range[j])
    return float(np.linalg.norm(e[:3]))


def dofs(m, names):
    return [int(m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)]) for n in names]


def blend(a, rgba):
    k = rgba[..., 3:4].astype(np.float32) / 255
    return (rgba[..., :3] * k + a * (1 - k)).astype(np.uint8)


# FIGURE B1_part2_slide04_topic3_opener.gif
#        B1, part 2, slide 4 "How do legs walk?" | topic B1.3 Legs and humanoids
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py o3
if do('o3'):
    S = 760
    R = Robot('unitree_g1/g1.xml', S, S, 2, key=0, fovy=28, amb=0.62)
    m, d = R.m, R.d
    v = ([0.05, 0, 0.66], 3.15, 128, -9)
    R.view(*v)
    P = Cam(*v, 28, S, S)
    q0 = d.qpos.copy()
    mujoco.mj_forward(m, d)
    ft = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, n) for n in ('left_foot', 'right_foot')]
    f0 = [d.site_xpos[i].copy() for i in ft]
    R0 = [d.site_xmat[i].reshape(3, 3).copy() for i in ft]
    print(f0, q0[:3])
    N = 64
    L = 0.40
    fr = []
    LD = [dofs(m, [f'{s}_{j}_joint' for j in ('hip_pitch', 'hip_roll', 'hip_yaw', 'knee', 'ankle_pitch', 'ankle_roll')]) for s in ('left', 'right')]
    er = 0
    NOM = dict(hip_pitch=-0.45, knee=0.85, ankle_pitch=-0.4)
    [d.qpos.__setitem__(R.jq(f'{s}_{j}_joint'), q) for s in ('left', 'right') for j, q in NOM.items()]
    for k in range(N + 4):
        u = (k % N) / N
        d.qpos[0] = 0
        d.qpos[1] = 0.022 * s_(2 * pi * u)
        d.qpos[2] = q0[2] - 0.055 + 0.012 * c_(4 * pi * u)
        d.qpos[3:7] = quat(rz(0.10 * c_(2 * pi * u)) @ ry(0.05))
        for i in (0, 1):
            w = (u + 0.5 * i) % 1
            dbl = 0.0
            if w < 0.5:
                x = L / 2 - L * w / 0.5
                z = 0
                pt = 0
            else:
                q = (w - 0.5) / 0.5
                x = -L / 2 + L * (q - s_(2 * pi * q) / (2 * pi))
                z = 0.085 * s_(pi * q) ** 1.0
                pt = 0.45 * s_(pi * min(1, q * 1.6)) * (q < 0.625) - 0.18 * s_(pi * max(0, (q - 0.55) / 0.45))
            tp = f0[i].copy()
            tp[0] = f0[i][0] + x
            tp[2] += z
            er = max(er if k >= 4 else 0, ikchain(m, d, 'site', ft[i], LD[i], tp, ry(pt) @ R0[i], it=30 if k else 120, lam=1e-3))
        sw = 0.42 * c_(2 * pi * u)
        d.qpos[R.jq('left_shoulder_pitch_joint')] = 0.15 + sw
        d.qpos[R.jq('right_shoulder_pitch_joint')] = 0.15 - sw
        d.qpos[R.jq('left_elbow_joint')] = 0.75 - 0.25 * sw
        d.qpos[R.jq('right_elbow_joint')] = 0.75 + 0.25 * sw
        d.qpos[R.jq('waist_yaw_joint')] = -0.20 * c_(2 * pi * u)
        if k < 4:
            continue
        c = Cv(S, S, DK)
        sp = 2 * L
        g_ = lambda x, y: P((x, y, 0))
        for i in range(-5, 8):
            x = i * 0.4 - ((u * sp) % 0.4)
            a = max(0, 1 - abs(x) / 1.5) * 0.8
            if a > 0:
                c.line([g_(x, -0.62), g_(x, 0.62)], (0.36, 0.45, 0.52), 3, a)
        for y in (-0.62, 0.62):
            [c.line([g_(x, y), g_(x + 0.1, y)], (0.36, 0.45, 0.52), 3, max(0, 1 - abs(x) / 1.5)) for x in np.arange(-1.5, 1.5, 0.1)]
        for i, cl in ((0, (0.27, 0.78, 0.80)), (1, (0.62, 0.57, 0.95))):
            for j in range(-3, 2):
                w = u + 0.5 * i
                x = (L / 2 + j * sp) - (w % 1) * sp + f0[i][0]
                a = max(0, 1 - abs(x) / 1.4) * 0.9
                if a > 0 and x < L / 2 + f0[i][0] + 0.01:
                    poly(
                        c,
                        [g_(x - 0.07, f0[i][1] - 0.035), g_(x + 0.12, f0[i][1] - 0.035), g_(x + 0.12, f0[i][1] + 0.035), g_(x - 0.07, f0[i][1] + 0.035)],
                        cl,
                        a,
                    )
        fr.append(blend(c.arr().astype(np.float32), R.frame()))
    print('ik err', er)
    write_gif(fr, GIF + 'B1_part2_slide04_topic3_opener.gif', 22, 128)
    R.r.close()

# FIGURE B1_part2_slide14_topic4_opener.gif
#        B1, part 2, slide 14 "How does it stay up?" | topic B1.4 Drones
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py o4
if do('o4'):
    S = 800
    R = Robot('skydio_x2/x2.xml', S, S, 2, key=0, fovy=28, amb=0.70)
    m, d = R.m, R.d
    v = ([0, 0, -0.06], 2.5, 140, -24)
    R.view(*v)
    P = Cam(*v, 28, S, S)
    N = 84
    fr = []
    w = 2 * pi / 3.6
    A1, A2 = 0.22, 0.15
    po = lambda u: np.array([A1 * s_(2 * pi * u), A2 * s_(4 * pi * u), 0.07 * s_(2 * pi * u + 1)])
    ac = lambda u: np.array([-A1 * w * w * s_(2 * pi * u), -4 * A2 * w * w * s_(4 * pi * u), 0])
    st = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, f'thrust{i}') for i in (1, 2, 3, 4)]
    x_ = m.tex_data[:].astype(np.float32).reshape(-1, 3)
    lum = x_.max(1, keepdims=True)
    x_ = np.where(lum < 90, np.array([74, 90, 104], np.float32) + x_ * 1.0, x_ * 0.60 + np.array([8, 20, 28], np.float32))
    m.tex_data[:] = np.clip(x_, 0, 255).astype(np.uint8).reshape(-1)
    R.r.close()
    R.r = mujoco.Renderer(m, S * 2, S * 2)
    for k in range(N):
        u = k / N
        z = ac(u) + np.array([0, 0, 9.81])
        z /= np.linalg.norm(z)
        x = np.cross([0, 1, 0], z)
        x /= np.linalg.norm(x)
        y = np.cross(z, x)
        Rm = np.c_[x, y, z]
        d.qpos[:3] = po(u)
        d.qpos[3:7] = quat(Rm)
        im = R.frame()
        c = Cv(S, S, DK)
        for i in range(11):
            t = -0.7 + i * 0.14
            a = 0.55
            c.line([P((t, -0.7, -0.42)), P((t, 0.7, -0.42))], (0.24, 0.32, 0.39), 2, a)
            c.line([P((-0.7, t, -0.42)), P((0.7, t, -0.42))], (0.24, 0.32, 0.39), 2, a)
        sh = P((*po(u)[:2], -0.42))
        kk = c.c
        kk.save()
        kk.translate(*sh)
        kk.scale(1, 0.42)
        c.circ(0, 0, 74, fill=(0.05, 0.08, 0.10), a=0.55)
        kk.restore()
        tr = [P(po(u - j / 46 * 0.62)) for j in range(0, 46)]
        [c.line([tr[j], tr[j + 1]], (0.27, 0.78, 0.80), 7 * (1 - j / 46) + 1, 0.9 * (1 - j / 46)) for j in range(45)]
        a = blend(c.arr().astype(np.float32), im)
        c = from_arr(a)
        for i, s in enumerate(st):
            o = d.site_xpos[s]
            ring = [P(o + Rm @ np.array([0.125 * c_(q), 0.125 * s_(q), 0.012])) for q in np.linspace(0, 2 * pi, 40)]
            poly(c, ring, (0.62, 0.57, 0.95) if i in (0, 3) else (0.96, 0.45, 0.28), 0.16)
            c.line(ring, (0.85, 0.88, 0.92), 2, 0.55)
            for b_ in (0, pi):
                t = k * (1.9 if i % 2 else -1.7) + b_ + i
                c.line([P(o + Rm @ np.array([0, 0, 0.012])), P(o + Rm @ np.array([0.12 * c_(t), 0.12 * s_(t), 0.012]))], (0.92, 0.94, 0.96), 4, 0.7)
        fr.append(c.arr())
    fr = fr[14:] + fr[:14]
    write_gif(fr, GIF + 'B1_part2_slide14_topic4_opener.gif', 22, 128)
    R.r.close()

# FIGURE B1_part2_slide33_topic6_opener.gif
#        B1, part 2, slide 33 "An arm that can move" | topic B1.6 Mobile manipulators
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py o6
if do('o6'):
    S = 800
    R = Robot('boston_dynamics_spot/spot_arm.xml', S, S, 2, key=0, fovy=28, amb=0.62)
    m, d = R.m, R.d
    v = ([0.18, 0, 0.46], 2.95, 132, -13)
    R.view(*v)
    P = Cam(*v, 28, S, S)
    J = lambda n, x: d.qpos.__setitem__(R.jq(n), x)
    [J(n, x) for n, x in dict(arm_sh0=0, arm_sh1=-1.9, arm_el0=1.9, arm_el1=0, arm_wr0=0.0, arm_wr1=0, arm_f1x=-0.6).items()]
    mujoco.mj_forward(m, d)
    q0 = d.qpos.copy()
    names = [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, i) for i in range(m.nbody)]
    print(names)
    hb = [i for i, n in enumerate(names) if n and 'wr1' in n][0]
    # feet = lowest geom of every lower leg
    legs = ['fl', 'fr', 'hl', 'hr']
    lb = [[i for i, n in enumerate(names) if n and n.startswith(l) and ('lleg' in n or 'kn' in n)][-1] for l in legs]
    fg = []
    for b in lb:
        gs = [g_ for g_ in range(m.ngeom) if m.geom_bodyid[g_] == b]
        fg.append(min(gs, key=lambda g_: d.geom_xpos[g_][2]))
    loc = [d.xmat[b].reshape(3, 3).T @ (d.geom_xpos[g_] - d.xpos[b]) for b, g_ in zip(lb, fg)]
    f0 = [d.geom_xpos[g_].copy() for g_ in fg]
    hp = d.xpos[hb].copy()
    hR = d.xmat[hb].reshape(3, 3).copy()
    LD = [dofs(m, [f'{l}_{j}' for j in ('hx', 'hy', 'kn')]) for l in legs]
    AD = dofs(m, ['arm_sh0', 'arm_sh1', 'arm_el0', 'arm_el1', 'arm_wr0', 'arm_wr1'])
    Jp = np.zeros((3, m.nv))
    fr = []
    N = 72
    er = [0, 0]
    print('hand', hp, 'feet', f0)
    tip = hR @ np.array([0.19, 0, 0]) + hp
    for k in range(N):
        u = 2 * pi * k / N
        d.qpos[0] = q0[0] + 0.10 * s_(u)
        d.qpos[1] = q0[1] + 0.07 * s_(2 * u)
        d.qpos[2] = q0[2] - 0.035 + 0.055 * c_(u)
        d.qpos[3:7] = quat(rz(0.16 * s_(u + 0.6)) @ ry(0.14 * s_(u + 1.6)) @ rx(0.12 * c_(2 * u)))
        for i in range(4):
            for _ in range(12):
                mujoco.mj_kinematics(m, d)
                mujoco.mj_comPos(m, d)
                p = d.xpos[lb[i]] + d.xmat[lb[i]].reshape(3, 3) @ loc[i]
                mujoco.mj_jac(m, d, Jp, None, p, lb[i])
                e = f0[i] - p
                Ja = Jp[:, LD[i]]
                dq = np.linalg.lstsq(Ja, e, rcond=1e-3)[0]
                for j, x in zip(LD[i], dq):
                    d.qpos[m.jnt_qposadr[m.dof_jntid[j]]] += x
            er[0] = max(er[0], np.linalg.norm(e))
        er[1] = max(er[1], ikchain(m, d, 'body', hb, AD, hp, hR, it=25))
        c = Cv(S, S, DK)
        for i in range(13):
            t = -1.2 + i * 0.2
            c.line([P((t, -0.8, 0)), P((t, 0.8, 0))], (0.24, 0.32, 0.39), 2, 0.6)
        for i in range(9):
            t = -0.8 + i * 0.2
            c.line([P((-1.2, t, 0)), P((1.2, t, 0))], (0.24, 0.32, 0.39), 2, 0.6)
        a = blend(c.arr().astype(np.float32), R.frame())
        c = from_arr(a)
        q = P(tip)
        for j in range(2):
            z = (k / N * 4 + j / 2) % 1
            c.circ(*q, 14 + 58 * z, stroke=(0.27, 0.78, 0.80), w=4, a=0.85 * (1 - z))
        c.circ(*q, 11, fill=AMB, stroke=WHITE, w=3)
        fr.append(c.arr())
    print('errors foot/hand m', er)
    write_gif(fr, GIF + 'B1_part2_slide33_topic6_opener.gif', 18, 128)
    R.r.close()

# FIGURE B1_part2_title_picture.jpg
#        B1, part 2, slide 1 "Legs, wings and fins" | Title picture
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([40, 56, 69.0])
    dd = np.clip(1 - np.hypot((xx - 1430) / 1050, (yy - 600) / 760), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
    fv = 30
    v = ([-0.05, 0.0, 0.50], 3.0, 146, -19)
    ox = 430
    P0 = Cam(*v, fv, W, H)
    X = lambda p: (P0(p)[0] + ox, P0(p)[1])
    c = from_arr(bg)
    for i in range(-14, 15):
        for A_, B_ in (((i * 0.25, -3.5, 0), (i * 0.25, 3.5, 0)), ((-3.5, i * 0.25, 0), (3.5, i * 0.25, 0))):
            pts = [
                X(tuple(np.array(A_) + (np.array(B_) - A_) * t)) for t in np.linspace(0, 1, 50) if (np.array(A_) + (np.array(B_) - A_) * t - P0.c) @ P0.f > 0.35
            ]
            for q in range(len(pts) - 1):
                z = max(0, 1 - math.hypot((pts[q][0] - 1430) / 900, (pts[q][1] - 860) / 420))
                c.line(pts[q : q + 2], (0.5, 0.62, 0.72), 1.6, 0.42 * z) if z > 0 else None

    # water: rings on the floor at the right, a glider under it (drawn), trail of the dog, path of the drone
    def glow(pts, col, w=9, al=0.95, dash=None):
        for k_, a_ in ((4.2, 0.05), (2.5, 0.09)):
            c.line(pts, col, w * k_, a_)
        c.line(pts, col, w, al, dash)

    # foot prints behind the dog
    for j in range(1, 8):
        for s in (-1, 1):
            x = -0.22 - j * 0.16 - (s > 0) * 0.08
            q = X((x, s * 0.13, 0))
            kk = c.c
            kk.save()
            kk.translate(*q)
            kk.scale(1, 0.42)
            a = max(0, 0.85 - j * 0.10)
            c.circ(0, 0, 20, fill=(0.27, 0.78, 0.80), a=a)
            c.circ(0, 0, 38, fill=(0.27, 0.78, 0.80), a=a * 0.15)
            kk.restore()
    dp = lambda t: np.array([-1.15 + 0.95 * t, 0.30 + 0.55 * t, 0.62 + 0.34 * math.sin(1.5 * t)])
    TR = [X(dp(t)) for t in np.linspace(-0.85, 0.55, 120)]
    n = len(TR)
    for k in range(n - 1):
        a = (k / n) ** 1.3
        [c.line(TR[k : k + 2], (0.96, 0.45, 0.28), w_, al_ * a) for w_, al_ in ((34, 0.06), (20, 0.10), (8, 0.95))]
    im = c.arr().astype(np.float32)
    R = Robot('unitree_go2/go2.xml', W, H, 1, key=0, fovy=fv, amb=0.42)
    R.view(*v)
    m, d = R.m, R.d
    NM = ['FL', 'FR', 'RL', 'RR']
    for l, (a_, b_) in dict(FL=(0.55, -1.55), FR=(1.15, -2.05), RL=(1.25, -2.0), RR=(0.70, -1.55)).items():
        d.qpos[R.jq(l + '_thigh_joint')] = a_
        d.qpos[R.jq(l + '_calf_joint')] = b_
    d.qpos[2] += 0.012
    f = R.frame().astype(np.float32)
    R.r.close()
    f = np.roll(f, ox, 1)
    f[:, :ox] = 0
    a = f[..., 3:] / 255
    im = im * (1 - a) + f[..., :3] * a
    R = Robot('skydio_x2/x2.xml', W, H, 1, key=0, fovy=fv, amb=0.72)
    R.view(*v)
    m, d = R.m, R.d
    x_ = m.tex_data[:].astype(np.float32).reshape(-1, 3)
    lum = x_.max(1, keepdims=True)
    x_ = np.where(lum < 90, np.array([74, 90, 104], np.float32) + x_, x_ * 0.60 + np.array([8, 20, 28], np.float32))
    m.tex_data[:] = np.clip(x_, 0, 255).astype(np.uint8).reshape(-1)
    R.r.close()
    R.r = mujoco.Renderer(m, H, W)
    po = dp(0.62)
    d.qpos[:3] = po
    d.qpos[3:7] = quat(rz(0.52) @ ry(0.30))
    f = R.frame().astype(np.float32)
    f = np.roll(f, ox, 1)
    f[:, :ox] = 0
    a = f[..., 3:] / 255
    im = im * (1 - a) + f[..., :3] * a
    ramp = np.clip((xx - 820) / 320, 0, 1)[..., None]
    out = (bg * (1 - ramp) + np.clip(im, 0, 255) * ramp).astype(np.uint8)
    cv2.imwrite(AS_ + 'B1_part2_title_picture.jpg', out[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/B1/h2.jpg', cv2.resize(out[..., ::-1], (1000, 562)))

# FIGURE B1_part2_slide11_topic3_many.png
#        B1, part 2, slide 11 "Learning to walk in twenty minutes" | topic B1.3 Legs and humanoids
#        only this one: python3 B1/B1_part2_title_picture_and_animations_3d.py many
if do('many'):
    W, H = 1406, 640
    r = np.random.default_rng(7)
    R = Robot('unitree_go2/go2.xml', 420, 380, 2, key=0, fovy=20, amb=0.44)
    m, d = R.m, R.d
    q0 = d.qpos.copy()
    SP = []

    def pose(ph, roll=0, z=0):
        d.qpos[:] = q0
        for l, o in dict(FL=0, RR=0, FR=0.5, RL=0.5).items():
            w = 2 * pi * (ph + o)
            d.qpos[R.jq(l + '_thigh_joint')] = 0.85 + 0.38 * s_(w)
            d.qpos[R.jq(l + '_calf_joint')] = -1.75 - 0.38 * max(0, c_(w))
        d.qpos[3:7] = quat(rz(0.0) @ rx(roll))
        d.qpos[2] += z

    R.view([0, 0, 0.20], 2.6, 146, -24)
    for ph in np.linspace(0, 1, 8, endpoint=False):
        pose(ph)
        SP.append(R.frame())
    pose(0.2, 1.75, -0.12)
    FA = R.frame()
    R.r.close()
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    clipbox = lambda c, x, y, w, h: (c.c.save(), c.c.rectangle(x, y, w, h), c.c.clip())
    im = c.arr().astype(np.float32)
    rows = 8
    nn = 0
    nf = 0
    for j in range(rows):
        v = j / (rows - 1)
        k = 0.24 + 0.34 * v
        dx = 300 * k * 1.02
        y = 60 + v * v * 250 + v * 225
        cnt = int(W / dx) + 3
        for i in range(cnt):
            x = (i - 1) * dx + (j % 2) * dx / 2 + r.uniform(-0.05, 0.05) * dx
            fall = r.random() < 0.10
            s = FA if fall else SP[r.integers(8)]
            sm = cv2.resize(s, None, fx=k, fy=k, interpolation=cv2.INTER_AREA).astype(np.float32)
            h_, w_ = sm.shape[:2]
            X0, Y0 = int(x - w_ / 2), int(y - h_ / 2)
            a = sm[..., 3:] / 255
            rgb = sm[..., :3].copy()
            if fall:
                rgb = rgb * 0.45 + np.array((228, 87, 46), np.float32) * 0.55
                nf += 1
            nn += 1
            rgb = rgb * (1 - (1 - v) * 0.35) + np.array((241, 244, 246), np.float32) * (1 - v) * 0.35
            # shadow
            sh = np.zeros((H, W), np.float32)
            x0, x1, y0, y1 = max(3, X0), min(W - 3, X0 + w_), max(3, Y0), min(H - 3, Y0 + h_)
            if x1 <= x0 or y1 <= y0:
                continue
            cv2.ellipse(sh, (int(x), int(y + 0.25 * h_)), (int(w_ * 0.30), int(h_ * 0.07)), 0, 0, 360, 1.0, -1)
            sh = cv2.GaussianBlur(sh, (0, 0), 4 * k + 1)[..., None] * 0.22
            sh[:4] = 0
            im = im * (1 - sh) + np.array((70, 85, 98), np.float32) * sh
            A_ = a[y0 - Y0 : y1 - Y0, x0 - X0 : x1 - X0]
            im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - A_) + rgb[y0 - Y0 : y1 - Y0, x0 - X0 : x1 - X0] * A_
    base = c.arr()
    mask = base.astype(int).sum(-1) == 255 * 3
    im[mask] = 255
    print(nn, nf)
    cv2.imwrite(AS_ + 'B1_part2_slide11_topic3_many.png', im.astype(np.uint8)[..., ::-1])
