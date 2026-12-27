import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

A_ = sys.argv
sys.argv = ['x', 'none']
from A5_part1_title_picture_materials_and_stress import *
import mujoco

do = do_(A_[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
YL = (0.95, 0.66, 0.23)
GR = (0.55, 0.63, 0.70)
UR = 'universal_robots_ur5e/ur5e.xml'


def mk(w, h, fovy=26, amb=0.5, **k):
    return Robot(UR, w=w, h=h, ss=1, fovy=fovy, amb=amb, **k)


if do('info'):
    R = mk(64, 64)
    m = R.m
    print([(i, mujoco.mj_id2name(m, 1, i), m.body_pos[i].round(3).tolist(), round(float(m.body_mass[i]), 2)) for i in range(m.nbody)])
    print([mujoco.mj_id2name(m, 3, i) for i in range(m.njnt)], m.jnt_axis.tolist())
    print([(i, int(m.geom_group[i]), int(m.geom_bodyid[i]), int(m.geom_type[i])) for i in range(m.ngeom)])
    print(m.key_qpos)


def mid(d):
    x = d.xpos[1:]
    return (x.min(0) + x.max(0)) / 2


POSE = [-pi / 2 - 0.55, -1.15, 1.45, -1.85, -pi / 2, 0.3]

# FIGURE A5_part2_slide23_topic6_opener.gif
#        A5, part 2, slide 23 "How do you describe a robot?" | topic A5.6 The robot description file
#        only this one: python3 A5/A5_part2_title_picture_and_animations_3d.py o3
if do('o3'):
    S = 900
    N = 90
    fr = []
    R = mk(S, S, 24, 0.55)
    m, d = R.m, R.d
    P0 = m.body_pos.copy()
    C0 = np.array([-0.02, -0.30, 0.44])
    C1 = np.array([0.17, -0.31, 0.68])
    bg = np.array(DKB, np.uint8)
    for k in range(N):
        u = k / N
        e = 0 if u < 0.18 else ease((u - 0.18) / 0.26) if u < 0.60 else 1 - ease((u - 0.66) / 0.26)
        d.qpos[:] = [-pi / 2, -1.75, 1.5, -1.35, -pi / 2, 0.3]
        m.body_pos[:] = P0
        mujoco.mj_forward(m, d)
        X0 = d.xpos.copy()
        X = X0.copy()
        # world offsets growing along the chain, turned into parent frames
        off = (
            np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0.10], [0, -0.10, 0.16], [0, -0.05, 0.30], [0.10, -0.02, 0.38], [0.22, -0.02, 0.36], [0.34, -0.04, 0.30]])[
                : m.nbody
            ]
            * e
        )
        for i in range(1, m.nbody):
            p = m.body_parentid[i]
            Rp = d.xmat[p].reshape(3, 3)
            m.body_pos[i] = P0[i] + Rp.T @ (off[i] - off[p])
        mujoco.mj_forward(m, d)
        R.view(C0 + (C1 - C0) * e, 2.7, 112 + 14 * s_(2 * pi * u), -14)
        f = R.frame()
        fr.append(over(f, bg))
    write_gif(fr, GIF + 'A5_part2_slide23_topic6_opener.gif', 16, 128, dither='none')
    cv2.imwrite('/tmp/robotics/A5/o3.jpg', np.hstack([fr[i] for i in (0, 30, 45)])[..., ::-1])

# FIGURE A5_part2_slide25_topic6_three.png
#        A5, part 2, slide 25 "Every part has three bodies" | topic A5.6 The robot description file | book: Figure 9.11 (page 137)
#        only this one: python3 A5/A5_part2_title_picture_and_animations_3d.py three
if do('three'):
    W, H = 640, 900
    ims = []
    for j in range(3):
        R = mk(W * 2, H * 2, 26, 0.62 if j == 0 else 0.75)
        m, d = R.m, R.d
        d.qpos[:] = POSE
        mujoco.mj_forward(m, d)
        print(mid(d))
        R.view(mid(d) + [0, 0, -0.02], 2.35, 128, -13)
        o = R.opt
        if j == 0:
            pass
        if j == 1:
            o.geomgroup[:] = 0
            o.geomgroup[3] = 1
            for g in range(m.ngeom):
                if m.geom_group[g] == 3:
                    m.geom_rgba[g] = [0.357, 0.318, 0.722, 1]
                    m.geom_matid[g] = -1
        if j == 2:
            for g in range(m.ngeom):
                m.geom_rgba[g] = [0.55, 0.62, 0.68, 0.22]
                m.geom_matid[g] = -1
            o.flags[mujoco.mjtVisFlag.mjVIS_INERTIA] = 1
            m.vis.rgba.inertia[:] = [0.894, 0.341, 0.180, 0.95]
        if j < 2:
            f = R.frame()
            f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)
        else:
            mujoco.mj_forward(m, d)
            sc = R.r
            R.r.update_scene(d, R.cam, o)
            a = R.r.render().copy()
            R.r.enable_segmentation_rendering()
            R.r.update_scene(d, R.cam, o)
            sg = R.r.render()[..., 1]
            R.r.disable_segmentation_rendering()
            al = (sg >= 0).astype(np.uint8) * 255
            f = np.dstack([a, al])
            f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)
        ims.append(f)
        R.r.close()
    a = np.hstack([over(f, np.array(LTB if 'LTB' in globals() else (241, 244, 246), np.uint8)) for f in ims])
    a = a[110:790]
    wr('A5_part2_slide25_topic6_three.png', a)
    cv2.imwrite('/tmp/robotics/A5/three.jpg', a[..., ::-1])

# FIGURE A5_part2_slide24_topic6_links.png
#        A5, part 2, slide 24 "A robot is a tree" | topic A5.6 The robot description file | book: Figure 9.9 (page 136)
#        only this one: python3 A5/A5_part2_title_picture_and_animations_3d.py links
if do('links'):
    R = mk(1100, 1400, 26, 0.62)
    m, d = R.m, R.d
    d.qpos[:] = POSE
    col = [
        (0.45, 0.52, 0.58),
        (0.05, 0.56, 0.58),
        (0.36, 0.32, 0.72),
        (0.90, 0.34, 0.18),
        (0.05, 0.56, 0.58),
        (0.36, 0.32, 0.72),
        (0.90, 0.34, 0.18),
        (0.95, 0.66, 0.23),
    ]
    for g in range(m.ngeom):
        m.geom_matid[g] = -1
        m.geom_rgba[g] = [*col[min(7, max(0, m.geom_bodyid[g] - 1))], 1]
    mujoco.mj_forward(m, d)
    v = (mid(d), 2.55, 128, -13)
    R.view(*v)
    f = R.frame()
    P = Cam(*v, 26, 1100, 1400)
    print('joints px', [(mujoco.mj_id2name(m, 3, i), [round(float(q) / s, 3) for q, s in zip(P(d.xanchor[i]), (1100, 1400))]) for i in range(m.njnt)])
    ys, xs = np.where(f[..., 3] > 4)
    b = (max(0, xs.min() - 8), max(0, ys.min() - 8), xs.max() + 8, ys.max() + 8)
    g = f[b[1] : b[3], b[0] : b[2]]
    print('crop', b, g.shape)
    save(g, AS + 'A5_part2_slide24_topic6_links.png')
    cv2.imwrite('/tmp/robotics/A5/links.jpg', over(g, np.array([241, 244, 246], np.uint8))[..., ::-1])

# FIGURE A5_part2_slide29_topic6_err.gif
#        A5, part 2, slide 29 "Three classics that everybody meets" | topic A5.6 The robot description file | book: Figure 9.12 (page 138)
#        only this one: python3 A5/A5_part2_title_picture_and_animations_3d.py err
if do('err'):
    W, H = 1240, 600
    w = 400
    N = 64
    fr = []
    Rs = []
    for i in range(3):
        R = mk(w * 2, H * 2 - 200, 27, 0.62)
        m = R.m
        e = mujoco.mj_name2id(m, 3, 'elbow_joint')
        b = m.jnt_bodyid[e]
        if i == 1:
            m.jnt_axis[e] = [1, 0, 0]
        if i == 2:
            for g in range(m.ngeom):
                if m.geom_bodyid[g] == b and m.geom_contype[g] == 0:  # only what is drawn
                    m.geom_pos[g] += np.array([0.16, -0.10, 0.06])
        Rs.append((R, e))
        CC = None
    R = Rs[0][0]
    R.d.qpos[:] = POSE
    mujoco.mj_forward(R.m, R.d)
    CC = mid(R.d) + [0, 0, 0.13]
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        for i, t in enumerate(('Right', 'Wrong axis', 'Wrong origin')):
            panel(c, i * 420, w, H, t)
        a = c.arr().copy()
        for i, (R, e) in enumerate(Rs):
            q = np.array(POSE)
            q[2] = 1.35 + 0.55 * s_(2 * pi * u)  # the same movement in all three, only one line of the model differs
            R.d.qpos[:] = q
            R.view(CC, 3.05, 128, -13)
            f = cv2.resize(R.frame(), (w, H - 100), interpolation=cv2.INTER_AREA)
            x = i * 420
            al = f[..., 3:] / 255.0
            s = a[64 : 64 + H - 100, x : x + w]
            s[4:-40, 4:-4] = (s * (1 - al) + f[..., :3] * al).astype(np.uint8)[4:-40, 4:-4]
        c = from_arr(a)
        [
            c.text(i * 420 + 24, H - 28, t, 32, col, True)
            for i, (t, col) in enumerate((('moves like the real one', GRN), ('turns to the wrong side', ACT), ('floats beside its joint', ACT)))
        ]
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_slide29_topic6_err.gif', 16, 96, dither='none')
    cv2.imwrite('/tmp/robotics/A5/err.jpg', np.vstack([fr[0], fr[16]])[..., ::-1])

# FIGURE A5_part2_title_picture.jpg
#        A5, part 2, slide 1 "Ready for the real world?" | Title picture
#        only this one: python3 A5/A5_part2_title_picture_and_animations_3d.py hero
if do('hero'):
    W, H = 2000, 1125
    w, h = 1250, 1125
    fv = 27
    G1 = [f for f in ('unitree_g1/g1.xml', 'unitree_g1/g1_with_hands.xml') if os.path.exists(MEN + f)][0]

    def pose(m, d):
        J = lambda n: m.jnt_qposadr[mujoco.mj_name2id(m, 3, n)]
        for n, v in (
            ('right_shoulder_pitch_joint', -0.75),
            ('right_shoulder_roll_joint', -0.12),
            ('right_elbow_joint', 0.35),
            ('left_shoulder_pitch_joint', 0.15),
            ('left_shoulder_roll_joint', 0.12),
            ('left_elbow_joint', 0.95),
            ('waist_yaw_joint', -0.1),
        ):
            if mujoco.mj_name2id(m, 3, n) >= 0:
                d.qpos[J(n)] = v
        mujoco.mj_forward(m, d)

    R = Robot(G1, w=64, h=64, ss=1, key=0)
    m, d = R.m, R.d
    print([mujoco.mj_id2name(m, 3, i) for i in range(m.njnt)])
    pose(m, d)
    hb = [
        i
        for i in range(m.nbody)
        if 'right' in (mujoco.mj_id2name(m, 1, i) or '') and ('wrist_yaw' in mujoco.mj_id2name(m, 1, i) or 'rubber' in mujoco.mj_id2name(m, 1, i))
    ][-1]
    hp = d.xpos[hb].copy() + d.xmat[hb].reshape(3, 3) @ np.array([0.09, 0, 0])
    zf = min(d.geom_xpos[g][2] for g in range(m.ngeom) if m.geom_bodyid[g] > 0)
    print('hand', hp, 'low', zf)
    R.r.close()
    sp = mujoco.MjSpec.from_file(MEN + G1)
    b = sp.worldbody
    hub = np.array([hp[0] - 0.10, hp[1] * 0.45, hp[2] + 0.72])
    ax = hub - hp
    ax /= np.linalg.norm(ax)
    low = hp - ax * 0.10
    ge = b.add_geom()
    ge.type = mujoco.mjtGeom.mjGEOM_CAPSULE
    ge.fromto = [*low, *(hub + ax * 0.03)]
    ge.size = [0.011, 0, 0]
    ge.rgba = [0.78, 0.82, 0.86, 1]
    ge = b.add_geom()
    ge.type = mujoco.mjtGeom.mjGEOM_CAPSULE
    ge.fromto = [*(low - ax * 0.02), *(low + ax * 0.09)]
    ge.size = [0.018, 0, 0]
    ge.rgba = [0.10, 0.13, 0.16, 1]
    u1 = np.cross(ax, [0, 1, 0])
    u1 /= np.linalg.norm(u1)
    u2 = np.cross(ax, u1)
    Rr = 0.62
    for seg in range(8):
        vs = []
        for side in (0, 0.012):
            for r_ in np.linspace(0, 1, 7):
                for a_ in np.linspace(seg * pi / 4, (seg + 1) * pi / 4, 6):
                    k_ = abs(((a_ / (pi / 4)) % 1) - 0.5) * 2
                    rr = Rr * r_ * (0.93 + 0.07 * k_)
                    vs.append(hub + (u1 * c_(a_) + u2 * s_(a_)) * rr - ax * (0.26 * r_**2 + side))
        V = np.array(vs)
        n = 42
        F = []
        for o_, fl in ((0, 0), (n, 1)):
            for i in range(6):
                for j in range(5):
                    a0 = o_ + i * 6 + j
                    q = [(a0, a0 + 6, a0 + 7), (a0, a0 + 7, a0 + 1)]
                    F += [t[::-1] if fl else t for t in q]
        me = sp.add_mesh()
        me.name = f'um{seg}'
        me.uservert = V.ravel().tolist()
        me.userface = np.array(F).ravel().tolist()
        me.inertia = mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL
        ge = b.add_geom()
        ge.type = mujoco.mjtGeom.mjGEOM_MESH
        ge.meshname = f'um{seg}'
        ge.rgba = [0.93, 0.38, 0.20, 1] if seg % 2 else [0.95, 0.95, 0.93, 1]
        ge.contype = 0
        ge.conaffinity = 0
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=fv, amb=0.42, key=0)
    m, d = R.m, R.d
    pose(m, d)
    v = ([0.0, -0.02, 0.93], 4.55, 152, -5)
    R.view(*v)
    f = R.frame().astype(np.float32)
    P = Cam(*v, fv, w, h)
    zb = min(float(P(d.geom_xpos[g])[1]) for g in range(m.ngeom))
    ys, xs = np.where(f[..., 3] > 30)
    foot = ys.max()
    print('foot', foot, xs.min(), xs.max(), ys.min())
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([13, 20, 28.0])
    c1 = np.array([40, 56, 70.0])
    dd = np.clip(1 - np.hypot((xx - 1450) / 1050, (yy - 420) / 760), 0, 1)[..., None]
    im = c0 + (c1 - c0) * dd
    ox = 820
    lamp = np.exp(-(((xx - 1850) / 260) ** 2 + ((yy - 150) / 230) ** 2))[..., None]
    im += lamp * np.array([150, 105, 45.0]) * 0.75
    hor = int(foot - 70)
    g_ = np.clip((yy - hor) / (H - hor), 0, 1)[..., None]
    im = np.where(yy[..., None] > hor, im * (1 - 0.35) + np.array([22, 31, 40.0]) * 0.35 + g_ * np.array([10, 14, 18.0]), im)
    rf = np.exp(-(((xx - 1850) / 90) ** 2))[..., None] * np.clip((yy - hor) / 60, 0, 1)[..., None] * np.clip(1 - (yy - hor) / 420, 0, 1)[..., None]
    im += rf * np.array([120, 82, 36.0]) * 0.55
    # reflection
    fl = f[::-1].copy()
    sh = int(2 * foot - (h - 1) - 8)
    rr = np.zeros_like(f)
    for y in range(h):
        y0 = 2 * foot - y - 6
        if foot - 4 <= y and 0 <= y0 < h:
            rr[y] = f[y0]
    rr = cv2.GaussianBlur(rr, (0, 0), 7, sigmaY=2.5)
    al = rr[..., 3:] / 255 * np.clip(1 - (yy[:h, :w, None] - foot) / 260, 0, 1) * 0.42
    X = slice(ox, min(W, ox + w))
    n_ = X.stop - X.start
    im[:h, X] = im[:h, X] * (1 - al[:, :n_]) + rr[:, :n_, :3] * al[:, :n_]
    rng = np.random.default_rng(12)
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    RC = (0.62, 0.76, 0.86)
    ux0, ux1 = None, None
    ring = [P(hub + (u1 * c_(a) + u2 * s_(a)) * Rr - ax * 0.26) for a in np.linspace(0, 2 * pi, 60)]
    rx = [q[0] + ox for q in ring]
    ry_ = [q[1] for q in ring]
    ux0, ux1 = min(rx), max(rx)
    uy = np.mean(ry_)

    def rain(c, n, a, ln, w_):
        for _ in range(n):
            x = rng.uniform(560, W + 60)
            y = rng.uniform(-60, H - 20)
            fade = min(1, max(0, (x - 560) / 420))
            if ux0 + 6 < x - ln * 0.14 * 0.5 < ux1 - 6 and y > uy - 150:
                continue
            c.line([(x, y), (x - ln * 0.14, y + ln)], RC, w_, a * fade * rng.uniform(0.5, 1))

    rain(c, 380, 0.32, 58, 2.2)
    im = c.arr().astype(np.float32)
    al = f[..., 3:] / 255
    im[:h, X] = im[:h, X] * (1 - al[:, :n_]) + f[:, :n_, :3] * al[:, :n_]
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    rain(c, 110, 0.55, 95, 3.2)
    for _ in range(38):
        x = rng.uniform(700, W)
        y = rng.uniform(hor + 16, H - 10)
        if ux0 < x < ux1 and y < H - 60:
            continue
        q = rng.uniform(8, 34)
        k = c.c
        k.save()
        k.translate(x, y)
        k.scale(1, 0.28)
        c.circ(0, 0, q, stroke=RC, w=3, a=0.55 * min(1, (x - 600) / 300))
        k.restore()
    for i in range(26):
        a = rng.uniform(0, 2 * pi)
        q = ring[int(a / (2 * pi) * 59)]
        c.line([(q[0] + ox, q[1]), (q[0] + ox - 3, q[1] + rng.uniform(16, 60))], RC, 3, 0.6)
    # battery sign
    bx, by = ux0 - 20, uy + 250
    bx = max(bx, ox + 60)
    c.rrect(bx - 150, by, 150, 70, 14, stroke=(0.93, 0.95, 0.96), lw=6)
    c.rrect(bx + 4, by + 22, 12, 26, 4, fill=(0.93, 0.95, 0.96))
    c.rrect(bx - 138, by + 12, 26, 46, 6, fill=(0.96, 0.45, 0.28))
    [c.rrect(bx - 138 + i * 33, by + 12, 26, 46, 6, fill=(0.30, 0.38, 0.45), a=0.8) for i in (1, 2, 3)]
    a = c.arr()
    wr('A5_part2_title_picture.jpg', a)
    cv2.imwrite('/tmp/robotics/A5/h.jpg', cv2.resize(a[..., ::-1], (1300, 731)))
