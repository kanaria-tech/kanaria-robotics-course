import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from scene3d import *

which = sys.argv[1:] if __name__ == '__main__' else ['-']
do = lambda n: not which or n in which
f2 = lambda v: f'{v:.2f}'.replace('-0.00', '0.00').replace('-', '−')
UR = MEN + 'universal_robots_ur5e/ur5e.xml'


def urspec():
    sp = mujoco.MjSpec.from_file(UR)
    for k in list(sp.keys):
        sp.delete(k)
    return sp


def table(sp, h=0.02, sz=(0.62, 0.5), c=(0.30, 0.0), z=0):
    g(sp.worldbody, GT.mjGEOM_BOX, [sz[0], sz[1], h / 2], (c[0], c[1], z - h / 2), (0.36, 0.42, 0.47, 1))


def stand(sp, b):  # small camera
    g(b, GT.mjGEOM_BOX, [0.024, 0.05, 0.026], (-0.012, 0, 0), (0.13, 0.19, 0.24, 1))
    g(b, GT.mjGEOM_CYLINDER, [0.018, 0.010, 0], (0.020, 0, 0), (0.043, 0.541, 0.561, 1), (0.7071, 0, 0.7071, 0))


# ---- two observers : the same cup, seen from the robot and from a moving camera

# FIGURE A2_part1_topic1_two_observers.gif
#        A2, part 1, slide 6 "Same cup, two observers, different numbers" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_animations_3d.py frames3d
if do('frames3d'):
    W, H, H3 = 1240, 800, 640
    sp = urspec()
    table(sp, c=(0.45, 0.04), sz=(0.66, 0.36))
    mesh(sp, 'cup', cup_mesh())
    cup = np.array([0.62, 0.05, 0.0])
    g(sp.worldbody, meshname='cup', pos=cup, rgba=(0.95, 0.66, 0.23, 1), quat=(0.92, 0, 0, 0.39))
    b = sp.worldbody.add_body(name='cam')
    OPT = np.column_stack([[0, -1, 0], [0, 0, -1], [1, 0, 0]]).astype(float)  # camera frame: x right, y down, z forward
    stand(sp, b)
    axes(sp, b, 0.17, quat=quat(OPT))
    axes(sp, sp.worldbody, 0.27, pos=(0, 0, 0.004))
    r = Robot(spec=sp, w=W, h=H3, ss=2, fovy=26, amb=0.45)
    r.d.qpos[:6] = [-1.15, -2.35, 2.35, -1.6, -1.57, 0]
    v = ([0.46, 0.0, 0.17], 2.35, 118, -24)
    r.view(*v)
    P = Cam(*v, 26, W, H3)
    fr = []
    N = 150
    tgt = cup + [0, 0, 0.06]
    for k in range(N):
        u = 2 * math.pi * k / N
        pos = np.array([1.10 + 0.05 * math.cos(u), 0.04 + 0.22 * math.sin(u), 0.42 + 0.07 * math.sin(2 * u)])
        x = np.array([0.62 + 0.10 * math.sin(2 * u + 0.6), 0.05 + 0.17 * math.cos(u), 0.10]) - pos  # the camera looks around
        x /= np.linalg.norm(x)
        y = np.cross([0, 0, 1], x)
        y /= np.linalg.norm(y)
        R = np.column_stack([x, y, np.cross(x, y)])
        setb(r, 'cam', pos, R)
        im = np.full((H, W, 3), 255, np.uint8)
        im[:H3] = over(r.frame(), W255)
        c = from_arr(im)
        pc = (R @ OPT).T @ (tgt - pos)
        a, b_, t = P((0, 0, 0.0)), P(pos), P(tgt)
        c.line([a, t], INK, 4, 0.75, [6, 12])
        c.line([b_, t], SENSE, 4, 0.9, [6, 12])
        c.text(a[0] + 10, a[1] + 60, 'robot base', 33, WHITE, True, 'c')
        c.text(b_[0], b_[1] - 74, 'camera', 33, SENSE, True, 'c')
        c.text(t[0] + 4, t[1] + 84, 'cup', 33, WHITE, True, 'c')
        for x0, t1, col, val in ((4, 'Cup, seen from the robot base', INK, tgt), (628, 'Cup, seen from the camera', SENSE, pc)):
            c.rrect(x0, 646, 608, 150, 16, fill=LT)
            c.text(x0 + 26, 692, t1, 34, col, True)
            for i, (nm, cc) in enumerate(zip('xyz', (RED, GREEN, BLUE))):
                c.text(x0 + 26 + i * 192, 758, f'{nm} = {f2(val[i])}', 44, cc, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic1_two_observers.gif', 20, 160)
# ---- order of rotations

# FIGURE A2_part1_topic7_order.gif
#        A2, part 1, slide 42 "The order of turns matters" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_animations_3d.py order
if do('order'):
    W, H = 1240, 640
    fr = []
    v = ([0, 0, 0], 1.95, 150, -24)
    rs = []
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='p')
    plane(sp, b, 1.35)
    axes(sp, sp.worldbody, 0.40, r=0.008)
    r = Robot(spec=sp, w=610, h=500, ss=2, fovy=26, amb=0.5)
    r.view(*v)
    seq = [(0, 0)] * 10 + [(ease(i / 28), 0) for i in range(28)] + [(1, 0)] * 14 + [(1, ease(i / 28)) for i in range(28)] + [(1, 1)] * 34
    for u, w in seq:
        q = math.pi / 2
        A = rz(q * w) @ rx(q * u)
        B = rx(q * w) @ rz(q * u)
        im = np.full((H, W, 3), 255, np.uint8)
        for ox, R in ((0, A), (630, B)):
            setb(r, 'p', (0, 0, 0), R)
            f = r.frame()
            c0 = from_arr(np.full((640, 610, 3), 255, np.uint8))
            c0.rrect(1, 1, 608, 638, 18, fill=LT)
            bg = c0.arr()
            fg = over(f, PB)
            m = f[..., 3] > 0
            sub = bg[95:595]
            sub[m] = fg[m]
            im[:, ox : ox + 610] = bg
        c = from_arr(im)
        for ox, (t1, c1), (t2, c2) in (
            (0, ('1. quarter turn about x', RED), ('2. quarter turn about z', BLUE)),
            (630, ('1. quarter turn about z', BLUE), ('2. quarter turn about x', RED)),
        ):
            c.text(ox + 26, 50, t1, 34, c1 if (w == 0) else GRY, w == 0)
            c.text(ox + 26, 90, t2, 34, c2 if u == 1 else LINE, u == 1 and w > 0)
            if w == 1:
                c.text(ox + 305, 612, 'the nose points ' + ('left' if ox == 0 else 'up'), 36, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic7_order.gif', 20, 144, hold_last=10)
# ---- roll pitch yaw

# FIGURE A2_part1_slide20_topic7_rpy.gif
#        A2, part 1, slide 43 "Roll, pitch and yaw are easy to read" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_animations_3d.py rpy
if do('rpy'):
    W, H = 1240, 470
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='p')
    plane(sp, b, 1.3)
    ax = axes
    r = Robot(spec=sp, w=400, h=360, ss=2, fovy=26, amb=0.5)
    v = ([0, 0, 0], 1.55, 150, -22)
    r.view(*v)
    P = Cam(*v, 26, 400, 360)
    fr = []
    N = 72
    for k in range(N):
        a = 0.62 * math.sin(2 * math.pi * k / N)
        im = np.full((H, W, 3), 255, np.uint8)
        c = from_arr(im)
        for i in range(3):
            c.rrect(i * 420 + 1, 1, 398, H - 2, 18, fill=LT)
        im = c.arr()
        labs = []
        for i, (R, d, col) in enumerate(((rx(a), (1, 0, 0), RED), (ry(a), (0, 1, 0), GREEN), (rz(a), (0, 0, 1), BLUE))):
            setb(r, 'p', (0, 0, 0), R)
            f = r.frame()
            sub = im[88:448, i * 420 : i * 420 + 400]
            m = f[..., 3] > 0
            sub[m] = over(f, PB)[m]
            labs.append((i, d, col))
        c = from_arr(im)
        for (i, d, col), nm, t in zip(labs, ('Roll', 'Pitch', 'Yaw'), ('about x, the nose', 'about y, the wing', 'about z, straight up')):
            d = np.array(d, float)
            o = lambda p: (P(p)[0] + i * 420, P(p)[1] + 88)
            L = 0.36 if i < 2 else 0.235
            c.line([o(-d * L), o(-d * (0.25 if i == 0 else 0.33 if i == 1 else 0.1))], col, 5)
            c.arrow(*o(d * (0.28 if i == 0 else 0.33 if i == 1 else 0.06)), *o(d * (L + 0.06)), col, 6, 20)
            c.text(i * 420 + 24, 48, f'{nm} {math.degrees(a):.0f}°'.replace('-', '−'), 36, col, True)
            c.text(i * 420 + 24, 82, t, 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_slide20_topic7_rpy.gif', 20, 144)
# ---- gimbal lock

# FIGURE A2_part1_slide22_topic7_gimbal.gif
#        A2, part 1, slide 45 "Watch the rings: two of them line up" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_animations_3d.py gimbal
if do('gimbal'):
    W, H = 1100, 760

    def ring(R0, rr, name, sp):
        t = TC.torus(major_radius=R0, minor_radius=rr, major_sections=90, minor_sections=18)
        return mesh(sp, name, t)

    sp = mujoco.MjSpec()
    wb = sp.worldbody
    o = wb.add_body(name='outer')
    m = o.add_body(name='mid')
    i_ = m.add_body(name='inner')
    ring(0.50, 0.016, 'ro', sp)
    ring(0.40, 0.016, 'rm', sp)
    ring(0.30, 0.016, 'ri', sp)
    X90 = (0.70710678, 0.70710678, 0, 0)
    Y90 = (0.70710678, 0, 0.70710678, 0)
    g(o, meshname='ro', rgba=(0.18, 0.44, 0.86, 1), quat=X90)
    g(m, meshname='rm', rgba=(0.18, 0.62, 0.36, 1))
    g(i_, meshname='ri', rgba=(0.85, 0.23, 0.17, 1), quat=X90)
    for z in (0.54, -0.54):
        g(wb, GT.mjGEOM_CYLINDER, [0.012, 0.045, 0], (0, 0, z), (0.18, 0.44, 0.86, 1))
    for y in (0.45, -0.45):
        g(o, GT.mjGEOM_CYLINDER, [0.012, 0.05, 0], (0, y, 0), (0.18, 0.62, 0.36, 1), X90)
    for x in (0.35, -0.35):
        g(m, GT.mjGEOM_CYLINDER, [0.012, 0.05, 0], (x, 0, 0), (0.85, 0.23, 0.17, 1), Y90)
    plane(sp, i_, 1.05)
    r = Robot(spec=sp, w=W, h=640, ss=2, fovy=26, amb=0.5)
    v = ([0, 0, 0], 2.75, 150, -16)
    r.view(*v)
    fr = []

    def put(y, p, ro, msg, col, foot):
        setb(r, 'outer', R=rz(y))
        setb(r, 'mid', R=ry(p))
        setb(r, 'inner', R=rx(ro))
        im = np.full((H, W, 3), 255, np.uint8)
        im[118:758] = over(r.frame(), W255)[:640]
        c = from_arr(im)
        c.text(20, 46, msg, 38, col, True)
        c.text(20, 90, foot, 31, GRY)
        fr.append(c.arr())

    w = lambda k, n: 0.55 * math.sin(2 * math.pi * k / n)
    n = 30
    q = math.pi / 2
    for k in range(n):
        put(w(k, n), 0, 0, 'Turn the blue ring: the nose swings sideways', BLUE, 'Pitch is 0°. Three rings, three different motions.')
    for k in range(n):
        put(0, 0, w(k, n), 'Turn the red ring: the wings tilt', RED, 'Pitch is 0°. Three rings, three different motions.')
    for k in range(22):
        put(0, -q * ease(k / 21), 0, 'Turn the green ring until the nose points up', GREEN, 'Pitch goes to −90° (minus: the nose goes up).')
    for k in range(n):
        put(w(k, n), -q, 0, 'Turn the blue ring', BLUE, 'Pitch is −90°. The blue and the red axis now lie on one line.')
    for k in range(n):
        put(0, -q, w(k, n), 'Turn the red ring: exactly the same motion!', RED, 'Pitch is −90°. One direction of rotation has been lost.')
    for k in range(18):
        put(0, -q * (1 - ease(k / 17)), 0, 'Turn the green ring back', GREEN, '')
    write_gif(fr, GIF + 'A2_part1_slide22_topic7_gimbal.gif', 20, 160)

    # FIGURE A2_part1_topic7_gimbal_locked.gif
    #        A2, part 1, slide 46 "Gimbal lock: three angles, but only two motions" | topic A2.7 Euler angles and quaternions
    # only the locked posture, so that a printed slide shows it as well
    fr = []
    for k in range(40):
        put(w(k, 40), -q, 0, 'Turn the blue ring', BLUE, 'Pitch is −90°: the blue and the red axis lie on one line.')
    for k in range(40):
        put(0, -q, w(k, 40), 'Turn the red ring: exactly the same motion', RED, 'Pitch is −90°: the blue and the red axis lie on one line.')
    write_gif(fr, GIF + 'A2_part1_topic7_gimbal_locked.gif', 20, 160)
# ---- slerp vs euler

# FIGURE A2_part1_topic7_halfway.gif
#        A2, part 1, slide 49 "Halfway between two orientations"; A2, part 1, slide 100 "Slerp, and the sign that must be checked" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_animations_3d.py slerp
if do('slerp'):
    W, H = 1240, 640
    from scipy.spatial.transform import Slerp

    E0, E1 = np.radians([0, 0, 0.0]), np.radians([150.0, 80.0, 100.0])
    eu = lambda e: Rot.from_euler('ZYX', [e[2], e[1], e[0]])
    R0, R1 = eu(E0), eu(E1)
    S = Slerp([0, 1], Rot.concatenate([R0, R1]))
    ang = math.degrees((R0.inv() * R1).magnitude())
    n = 80
    pe = [eu(E0 + (E1 - E0) * t).as_matrix() for t in np.linspace(0, 1, n)]
    ps = [S([t]).as_matrix()[0] for t in np.linspace(0, 1, n)]
    L = 0.42
    ln = lambda Q: sum(math.degrees((Rot.from_matrix(a).inv() * Rot.from_matrix(b)).magnitude()) for a, b in zip(Q, Q[1:]))
    print('slerp angle', ang, 'path euler', ln(pe), 'slerp', ln(ps))
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='p')
    plane(sp, b, 1.3)
    g(sp.worldbody, GT.mjGEOM_SPHERE, [0.012, 0, 0], (0, 0, 0))
    r = Robot(spec=sp, w=610, h=530, ss=2, fovy=26, amb=0.5)
    v = ([0, 0, 0], 2.15, 140, -20)
    r.view(*v)
    P = Cam(*v, 26, 610, 530)
    fr = []
    seq = list(range(n)) + [n - 1] * 30
    for k in seq:
        im = np.full((H, W, 3), 255, np.uint8)
        c = from_arr(im)
        c.rrect(1, 1, 608, 638, 18, fill=LT)
        c.rrect(631, 1, 608, 638, 18, fill=LT)
        im = c.arr()
        for ox, Q in ((0, pe), (630, ps)):
            setb(r, 'p', (0, 0, 0), Q[k])
            f = r.frame()
            sub = im[100:630, ox : ox + 610]
            m = f[..., 3] > 0
            sub[m] = over(f, PB)[m]
        c = from_arr(im)
        for ox, Q, t1, t2, col in (
            (0, pe, 'Mixing the three angles', 'the nose takes a detour', ACT),
            (630, ps, 'Slerp between two quaternions', 'one steady turn about one axis', SENSE),
        ):
            pts = [(P(Q[j][:, 0] * L)[0] + ox, P(Q[j][:, 0] * L)[1] + 100) for j in range(k + 1)]
            if len(pts) > 1:
                c.line(pts, col, 6)
            c.circ(*pts[-1], 9, fill=col)
            c.text(ox + 26, 48, t1, 35, INK, True)
            c.text(ox + 26, 86, t2, 29, GRY)
            c.text(ox + 26, 616, f'turned so far: {ln(Q[:k+1]):.0f}°', 30, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part1_topic7_halfway.gif', 20, 144, hold_last=10)
# ---- null space of a 7 joint arm

# FIGURE A2_part1_slide37_topic3_null.gif
#        A2, part 1, slide 37 "Seven joints: the hand stays, the elbow moves"; A2, part 1, slide 96 "Null space: motions that the hand does not notice" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_animations_3d.py null
if do('null'):
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    for k in list(sp.keys):
        sp.delete(k)
    table(sp, sz=(0.5, 0.55), c=(0.28, 0))
    mesh(sp, 'cup', cup_mesh())
    r = Robot(spec=sp, w=900, h=760, ss=2, fovy=28, amb=0.42)
    m, d = r.m, r.d
    q = np.array([0.0, 0.35, 0, -2.1, 0, 2.45, 0.785, 0.04, 0.04])
    d.qpos[:9] = q
    mujoco.mj_forward(m, d)
    hb = m.body('hand').id
    p0 = d.xpos[hb].copy()
    R0 = d.xmat[hb].reshape(3, 3).copy()
    print('hand', p0)
    v = ([0.27, 0, 0.36], 2.25, 150, -14)
    r.view(*v)
    fr = []
    er = 0
    N = 150
    Jp = np.zeros((3, m.nv))
    Jr = Jp.copy()
    sol = []
    for tgt in 1.15 * np.sin(2 * np.pi * np.arange(N) / N):
        for _ in range(12):
            mujoco.mj_forward(m, d)
            mujoco.mj_jacBody(m, d, Jp, Jr, hb)
            Jj = np.vstack([Jp, Jr])[:, :7]
            e = np.r_[p0 - d.xpos[hb], Rot.from_matrix(R0 @ d.xmat[hb].reshape(3, 3).T).as_rotvec()]
            pi_ = np.linalg.pinv(Jj, rcond=1e-3)
            dq = pi_ @ e
            z = np.zeros(7)
            z[0] = tgt - d.qpos[0]
            Nn = np.eye(7) - pi_ @ Jj
            zz = Nn @ z
            zz *= min(1, 0.05 / max(1e-9, abs(zz[0]))) if abs(Nn[0, 0]) > 1e-3 else 0
            d.qpos[:7] += dq + zz
        mujoco.mj_forward(m, d)
        er = max(er, np.linalg.norm(d.xpos[hb] - p0))
        sol.append(d.qpos[:7].copy())
        fr.append(over(r.frame(), W255))
    sol = np.degrees(np.array(sol))
    print('null: hand drift mm', er * 1000, 'joint ranges', (sol.max(0) - sol.min(0)).round(0))
    write_gif(fr, GIF + 'A2_part1_slide37_topic3_null.gif', 20, 144)
