import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

_a = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part2_animations_3d import *

do = do_(_a)
DISC = (0.33, 0.40, 0.47, 1)


def pd():
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    return sp


def pik(m, d, sid, p, Rm, n=200):
    Jp = np.zeros((3, m.nv))
    Jr = Jp.copy()
    q0 = np.array([0, -0.2, 0, -2.1, 0, 2.0, 0.785])
    for _ in range(n):
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)
        x = d.site_xpos[sid]
        R0 = d.site_xmat[sid].reshape(3, 3)
        e = np.r_[p - x, 0.3 * Rot.from_matrix(Rm @ R0.T).as_rotvec()]
        if np.linalg.norm(e) < 1e-5:
            return
        mujoco.mj_jacSite(m, d, Jp, Jr, sid)
        J = np.vstack([Jp, 0.3 * Jr])[:, :7]
        Ji = J.T @ np.linalg.inv(J @ J.T + 1e-5 * np.eye(6))
        dq = Ji @ e + (np.eye(7) - Ji @ J) @ (q0 - d.qpos[:7]) * 0.1
        d.qpos[:7] += dq * min(1, 0.3 / max(1e-9, np.abs(dq).max()))


# FIGURE B2_part2_slide04_topic3_opener.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_title_picture_and_opener_animations.py o5
if do('o5'):
    sp = pd()
    C = np.array([0.50, 0, -0.27])
    RD = 0.40
    g(sp.worldbody, CY, [0.34, 0.006, 0], (0.42, 0, -0.008), DISC)
    e = g(sp.worldbody, SP, [RD, 0, 0], tuple(C), (0.55, 0.66, 0.72, 1))
    g(sp.worldbody, CY, [0.60, 0.30, 0], (0.42, 0, -0.316), tuple(v / 255 for v in DKB) + (1,)) if 0 else None
    l7 = [b for b in sp.bodies if b.name == 'link7'][0]
    att = [x for x in sp.sites if x.name == 'attachment_site'][0]
    ab = att.parent
    tb = ab.add_body(name='tool', pos=att.pos, quat=att.quat)
    g(tb, CY, [0.022, 0.05, 0], (0, 0, 0.05), VC)
    g(tb, SP, [0.034, 0, 0], (0, 0, 0.115), AC)
    TL = 0.149
    # keep only the cap of the ball above the disc: replace by a mesh
    cap = trimesh.creation.icosphere(subdivisions=5, radius=RD)
    cap = cap.slice_plane([0, 0, -C[2]], [0, 0, 1], cap=True)
    sp.delete(e)
    mesh(sp, 'capm', cap)
    g(sp.worldbody, pos=tuple(C), rgba=(0.55, 0.66, 0.72, 1), meshname='capm')
    m = sp.compile()
    cid = m.geom('').id if 0 else None
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.45)
    m = R.m
    sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
    gi = [i for i in range(m.ngeom) if m.geom_dataid[i] >= 0 and mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_MESH, m.geom_dataid[i]) == 'capm'][0]
    mid = m.geom_dataid[gi]
    m.geom_pos[gi] = C + m.mesh_pos[mid]
    m.geom_quat[gi] = m.mesh_quat[mid]
    v = ([0.24, 0, 0.24], 2.32, 150, -16)
    R.view(*v)
    cam = Cam(*v, 28, 800, 800)
    R.d.qpos[:7] = [0, -0.2, 0, -2.1, 0, 2.0, 0.785]
    N = 72
    tr = []
    Q = []
    for k in range(N):
        u = 2 * pi * k / N
        n = np.array([0.42 * s_(u), 0.50 * s_(2 * u), 0])
        n[2] = math.sqrt(1 - n @ n)
        z = -n
        x = np.array([1.0, 0, 0])
        x -= z * (x @ z)
        x /= np.linalg.norm(x)
        Rm = np.column_stack([x, np.cross(z, x), z])
        pik(m, R.d, sid, C + n * (RD + TL), Rm, 600 if k == 0 else 60)
        Q.append((R.d.qpos.copy(), C + n * RD, n))
        tr.append(C + n * (RD + 0.002))

    def fr(k):
        q, p, n = Q[k]
        R.d.qpos[:] = q
        c = from_arr(np.ascontiguousarray(over(R.frame(), DKB)))
        L = [cam(x) for x in tr]
        [c.circ(*L[i], 3, fill=A_) for i in range(0, N) if np.linalg.norm(tr[i] - p) > 0.05]
        t = np.cross(n, [0, 0, 1.0])
        a = p + n * 0
        b = cam(p + np.array([0, -0.10, 0.0]) + n * 0.24)
        a = cam(p + np.array([0, -0.10, 0]) + n * 0.02)
        c.arrow(*b, *a, O_, 12, 34)
        return c.arr()

    emit('o5', N, fr, 14, hold=1)

# FIGURE B2_part2_slide14_topic5_opener.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_title_picture_and_opener_animations.py o6
if do('o6'):
    sp = mujoco.MjSpec()
    for i, (nm, y) in enumerate((('l_', -0.17), ('f_', 0.17))):
        a = mujoco.MjSpec.from_file(MEN + 'robotstudio_so101/so101.xml')
        f = sp.worldbody.add_frame(pos=(0, y, 0))
        sp.attach(a, prefix=nm, frame=f)
    g(sp.worldbody, CY, [0.36, 0.008, 0], (0.10, 0, -0.012), DISC)
    for b in sp.bodies:
        for e in b.geoms:
            if b.name[:2] in ('l_', 'f_') and e.group < 3 and 'sts3215' not in (e.meshname or ''):
                e.material = ''
                e.rgba = TC if b.name[0] == 'l' else OC
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.5)
    R.view([0.08, 0, 0.11], 1.55, 150, -22)
    N = 72
    jn = ['shoulder_pan', 'shoulder_lift', 'elbow_flex', 'wrist_flex', 'wrist_roll', 'gripper']
    qi = lambda p: [R.jq(p + n) for n in jn]

    def jt(t):
        u = 2 * pi * t
        return np.array([0.45 * s_(u), -0.35 + 0.40 * s_(u + 0.9), 0.35 + 0.40 * s_(u + 2.3), 0.55 + 0.35 * s_(u + 2.0), 0.5 * s_(u), 0.55 + 0.6 * s_(2 * u)])

    def fr(k):
        R.d.qpos[qi('l_')] = jt(k / N)
        R.d.qpos[qi('f_')] = jt(k / N - 0.03)
        return over(R.frame(), DKB)

    emit('o6', N, fr, 14, hold=1)

# FIGURE B2_part2_slide21_topic7_opener.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_title_picture_and_opener_animations.py o7
if do('o7'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    g(w, BX, [0.20, 0.20, 0.008], (0, 0, -0.008), DISC)
    PT = [(-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)]
    cl = [OC, AC, TC, VC]
    [g(w, CY, [0.024, 0.004, 0], (x, y, 0.002), cl[i]) for i, (x, y) in enumerate(PT)]
    b = w.add_body(name='cam', pos=(0.1, 0.1, 0.5))
    g(b, BX, [0.042, 0.030, 0.036], (0, 0, -0.03), LGT)
    g(b, CY, [0.024, 0.018, 0], (0, 0, 0.020), DARK)
    g(b, CY, [0.016, 0.002, 0], (0, 0, 0.038), TC)
    g(b, BX, [0.05, 0.036, 0.006], (0, 0, -0.068), OC)
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.5)
    v = ([0, 0, 0.40], 2.35, 150, -20)
    R.view(*v)
    cam = Cam(*v, 28, 800, 800)
    S, TT, RR, sg = pickle.load(open((ROOT + '/B2/intermediate/p2.pkl'), 'rb'))['ibvs']
    ks = [int(x) for x in np.r_[np.linspace(0, 60, 22), np.linspace(62, 150, 14)]]
    ks = ks + [ks[-1]] * 4 + ks[::-1]
    N = len(ks)

    def fr(j):
        k = ks[j]
        setb(R, 'cam', TT[k], RR[k])
        c = from_arr(np.ascontiguousarray(over(R.frame(), DKB)))
        o = cam(TT[k] + RR[k] @ np.array([0, 0, 0.045]))
        [c.line([o, cam((x, y, 0.006))], cl[i][:3], 4, 0.8, [4, 10]) for i, (x, y) in enumerate(PT)]
        return c.arr()

    emit('o7', N, fr, 14, hold=1)

# FIGURE B2_part2_slide29_topic8_opener.gif
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_title_picture_and_opener_animations.py o8
if do('o8'):
    sp = hand(dark=True)
    b = sp.worldbody.add_body(name='ob', pos=(-0.05, -0.02, 0.33))
    g(b, SP, [0.012, 0, 0], (0, 0, 0), AC)
    R = Robot(spec=sp, w=800, h=800, ss=2, fovy=28, amb=0.5)
    R.view([0.02, 0, 0.305], 0.78, 205, -8)
    m = R.m
    qa, qc = HQ(m, **FL), HQ(m, **PI)
    N = 80

    def fr(k):
        u = k / N * 4
        b_ = ease(u) if u < 1 else 1 if u < 1.6 else ease(2.6 - u) if u < 2.6 else 0
        q = qa + b_ * (qc - qa)
        if u >= 2.6:
            for i in range(24):
                n = m.joint(i).name[-4:]
                if n[:2] in ('FF', 'MF', 'RF', 'LF') and n[3] in '321':
                    f = ('FF', 'MF', 'RF', 'LF').index(n[:2])
                    q[m.jnt_qposadr[i]] += {'3': 0.7, '2': 0.7, '1': 0.4}[n[3]] * max(0, s_(pi * np.clip((u - 2.6 - 0.14 * f) / 0.8, 0, 1)))
        R.d.qpos[:] = q
        mujoco.mj_forward(m, R.d)
        P = lambda n: R.d.geom_xpos[[i for i in range(m.ngeom) if m.body(m.geom_bodyid[i]).name == 'rh_' + n and m.geom_contype[i] == 0][-1]].copy()
        if 1 <= u <= 1.6:
            setb(R, 'ob', (P('thdistal') + P('ffdistal')) / 2)
        else:
            setb(R, 'ob', (0, 0, -5.0))
        return over(R.frame(), DKB)

    emit('o8', N, fr, 14, hold=1)

# FIGURE B2_part2_title_picture.jpg
#        Slide number: see the table in B2/README.md
#        only this one: python3 B2/B2_part2_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([17, 26, 35.0])
    c1 = np.array([52, 70, 85.0])
    dd = np.clip(1 - np.hypot((xx - 1430) / 1150, (yy - 560) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dd
    w, h = 1240, 1125
    ox = 760
    sp = mujoco.MjSpec()
    r = hand('right', np.eye(3), dark=True)
    l = hand('left', np.eye(3), dark=True)
    for hh, pre, y, a, z in ((r, 'r_', -0.150, 0.27, -0.30), (l, 'l_', 0.150, -0.27, -0.30)):
        f = sp.worldbody.add_frame(pos=(0, y, z), quat=quat(rx(-a)))
        sp.attach(hh, prefix=pre, frame=f)
    b = sp.worldbody.add_body(name='ob', pos=(0.055, 0, 0.036))
    g(b, SP, [0.026, 0, 0], (0, 0, 0), AC)
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=26, amb=0.45)
    R.view([0, 0, -0.005], 1.05, 180, -6)
    m = R.m
    names = [m.joint(i).name for i in range(m.njnt)]
    pose = dict(F_3=0.45, F_2=0.55, F_1=0.35, THJ4=1.0, THJ5=0.1, THJ2=0.1, THJ1=0.35)
    for i, n in enumerate(names):
        k = n[-4:]
        for a, v_ in pose.items():
            if k == a or (a[:2] == 'F_' and k[:2] in ('FF', 'MF', 'RF', 'LF') and k[3:] == a[2:]):
                R.d.qpos[m.jnt_qposadr[i]] = v_
    f = R.frame().astype(np.float32)
    a = f[..., 3:] / 255
    bg[:, ox : ox + w] = bg[:, ox : ox + w] * (1 - a) + f[..., :3] * a
    o = np.clip(bg, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'B2_part2_title_picture.jpg', o[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/B2/h.jpg', cv2.resize(o[..., ::-1], (1000, 562)))
