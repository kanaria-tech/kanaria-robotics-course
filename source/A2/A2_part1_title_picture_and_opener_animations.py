import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from scene3d import *
from A2_part1_animations_3d import urspec, table, UR

which = sys.argv[1:]
do = lambda n: not which or n in which


def trim(im, p=6):
    ys, xs = np.where(im[..., 3] > 4)
    return im[max(0, ys.min() - p) : ys.max() + p, max(0, xs.min() - p) : xs.max() + p]


m0 = mujoco.MjModel.from_xml_path(UR)
d0 = mujoco.MjData(m0)
Jp = np.zeros((3, m0.nv))
Jr = Jp.copy()


def hand(q):
    d0.qpos[:] = q
    mujoco.mj_forward(m0, d0)
    return d0.site_xpos[0].copy(), d0.site_xmat[0].reshape(3, 3).copy()


def jac():
    mujoco.mj_jacSite(m0, d0, Jp, Jr, 0)
    return np.vstack([Jp, Jr]).copy()


def ik(q, p, R, n=60):
    q = np.array(q, float)
    for _ in range(n):
        x, Rm = hand(q)
        e = np.r_[p - x, Rot.from_matrix(R @ Rm.T).as_rotvec()]
        if np.linalg.norm(e) < 1e-8:
            break
        J = jac()
        q = q + J.T @ np.linalg.solve(J @ J.T + 1e-6 * np.eye(6), e)
    return q


DOWN = rx(math.pi)
# ---------- hero

# FIGURE A2_part1_title_picture.jpg
#        A2, part 1: not used on a slide
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.zeros((H, W, 3), np.float32)
    c0 = np.array([19, 29, 39.0])
    c1 = np.array([44, 60, 74.0])
    dd = np.clip(1 - np.hypot((xx - 1350) / 1150, (yy - 640) / 760), 0, 1)[..., None]
    bg[:] = c0 + (c1 - c0) * dd
    w, h = 1300, 1125
    v = ([0.33, 0.06, 0.36], 2.55, 118, -14)
    P = Cam(*v, 28, w, h)
    r = Robot(spec=urspec(), w=w, h=h, ss=2, fovy=28, amb=0.5)
    r.view(*v)
    ox = 700
    A = np.array([-0.30, -0.42, 0.66])
    B = np.array([0.52, 0.10, 0.27])
    q = ik(np.radians([-120, -95, 80, -75, -90, 0]), A, DOWN @ rz(0.2))
    path = []
    qs = []
    q0 = np.radians([-150.0, -95, 60, -55, -90, 0])
    q1 = ik(np.radians([195, -85, 100, -105, -90, 0]), B, DOWN)
    q1 = (q1 - q0 + math.pi) % (2 * math.pi) - math.pi + q0
    n = 6
    r2 = []
    for i in range(61):
        t = ease(i / 60)
        qq = q0 + (q1 - q0) * t
        path.append(hand(qq)[0])
        qs.append(qq)
    print('hero', path[0], path[-1], np.degrees(q1 - q0).round())
    sel = [0, 13, 24, 34, 44, 60]
    for j, i in enumerate(sel):
        r.d.qpos[:6] = qs[i]
        f = r.frame().astype(np.float32)
        al = f[..., 3:] / 255 * (1 if i == 60 else 0.13 + 0.05 * j)
        sub = bg[:, ox : ox + w]
        sub[:] = sub * (1 - al) + f[..., :3] * al
    sa = mujoco.MjSpec()
    mesh(sa, 'cup', cup_mesh())
    for i in sel:
        p, R = hand(qs[i])
        axes(sa, sa.worldbody, 0.13, r=0.0055, pos=p, quat=quat(R), alpha=1.0)
    axes(sa, sa.worldbody, 0.2, r=0.007)
    g(sa.worldbody, meshname='cup', pos=(B[0], B[1], 0.0), rgba=(0.95, 0.66, 0.23, 1), quat=(0.9, 0, 0, -0.43))
    r = Robot(spec=sa, w=w, h=h, ss=2, fovy=28, amb=0.6)
    r.view(*v)
    f = r.frame().astype(np.float32)
    al = f[..., 3:] / 255
    sub = bg[:, ox : ox + w]
    sub[:] = sub * (1 - al) + f[..., :3] * al
    c = from_arr(np.clip(bg, 0, 255).astype(np.uint8))
    pts = [(P(p)[0] + ox, P(p)[1]) for p in path]
    c.line(pts, (0xF2 / 255, 0xA9 / 255, 0x3B / 255) if isinstance(AMB, tuple) and max(AMB) <= 1 else AMB, 5, 0.9, [4, 14])
    a = c.arr()
    cv2.imwrite(AS + 'A2_part1_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/A2/h1.jpg', cv2.resize(a[..., ::-1], (1000, 562)))


# ---------- openers on dark
def dk(r):
    return over(r.frame(), DKB)


# FIGURE A2_part1_slide05_topic1_opener.gif
#        A2, part 1, slide 5 "Three numbers are not yet a place" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py t1
if do('t1'):
    sp = mujoco.MjSpec()
    mesh(sp, 'cup', cup_mesh())
    axes(sp, sp.worldbody, 0.30, r=0.0085)
    b = sp.worldbody.add_body(name='c')
    g(b, meshname='cup', rgba=(0.95, 0.66, 0.23, 1), pos=(0, 0, -0.045))
    axes(sp, b, 0.13, r=0.0042)
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.55)
    r.view([0.05, 0.05, 0.12], 1.45, 215, -24)
    fr = []
    N = 90
    for k in range(N):
        u = 2 * math.pi * k / N
        setb(
            r,
            'c',
            np.array([0.02 + 0.27 * math.cos(u), 0.02 + 0.27 * math.sin(u), 0.20 + 0.05 * math.sin(2 * u)]),
            rz(u) @ rx(0.45 * math.sin(u)) @ ry(0.4 * math.cos(u)),
        )
        fr.append(dk(r))
    write_gif(fr, GIF + 'A2_part1_slide05_topic1_opener.gif', 20, 128)

# FIGURE A2_part1_slide19_topic7_opener.gif
#        A2, part 1, slide 41 "Which way does it point?" | topic A2.7 Euler angles and quaternions
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py t2
if do('t2'):
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body(name='p')
    plane(sp, b, 1.35, col=(0.55, 0.62, 0.68, 1))
    axes(sp, b, 0.36, r=0.006)
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    r.view([0, 0, 0], 1.75, 150, -20)
    fr = []
    N = 96
    for k in range(N):
        u = 2 * math.pi * k / N
        setb(r, 'p', (0, 0, 0), rz(u) @ ry(0.7 * math.sin(u)) @ rx(1.0 * math.sin(2 * u)))
        fr.append(dk(r))
    write_gif(fr, GIF + 'A2_part1_slide19_topic7_opener.gif', 20, 128)


def urmovie(name, qs, v, trail=None, ell=False):
    sp = urspec()
    if ell:
        bb = sp.worldbody.add_body(name='e')
        ge = g(bb, GT.mjGEOM_ELLIPSOID, [0.1, 0.1, 0.1], (0, 0, 0), (0.949, 0.663, 0.231, 0.55))
        ge.name = 'eg'
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    r.view(*v)
    P = Cam(*v, 28, 900, 900)
    fr = []
    pts = [P(hand(q)[0]) for q in qs]
    for k, q in enumerate(qs):
        r.d.qpos[:6] = q
        if ell:
            x, _ = hand(q)
            U, S, _ = np.linalg.svd(jac()[:3])
            U = U if np.linalg.det(U) > 0 else U * np.array([1, 1, -1])
            setb(r, 'e', x, U)
            r.m.geom_size[mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_GEOM, 'eg')] = np.maximum(S * 0.17, 0.004)
        im = dk(r)
        if trail:
            c = from_arr(im)
            seg = [pts[(k - j) % len(pts)] for j in range(trail)][::-1]
            c.line(seg, AMB, 6, 0.95)
            im = c.arr()
        fr.append(im)
    write_gif(fr, GIF + name, 20, 128)


# FIGURE A2_part1_slide26_topic2_opener.gif
#        A2, part 1, slide 22 "The angles are known. Where is the hand?" | topic A2.2 Forward kinematics
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py t3
if do('t3'):
    N = 100
    qs = [
        np.radians(
            [
                205 + 34 * math.sin(2 * math.pi * k / N),
                -78 + 20 * math.sin(2 * math.pi * k / N + 1),
                82 + 26 * math.sin(2 * math.pi * 2 * k / N),
                -95 + 30 * math.sin(2 * math.pi * k / N + 2),
                -90,
                60 * math.sin(2 * math.pi * k / N),
            ]
        )
        for k in range(N)
    ]
    urmovie('A2_part1_slide26_topic2_opener.gif', qs, ([0.22, 0.05, 0.42], 2.35, 125, -10), 46)

# FIGURE A2_part1_slide32_topic3_opener.gif
#        A2, part 1, slide 30 "The hand should be there. Which angles does it need?" | topic A2.3 Inverse kinematics
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py t4
if do('t4'):
    N = 90
    q = np.radians([195, -85, 100, -105, -90, 0])
    qs = []
    for k in range(N):
        u = 2 * math.pi * k / N
        q = ik(q, np.array([0.50, 0.10 + 0.20 * math.sin(u), 0.42 + 0.20 * math.sin(2 * u) * 0.6]), DOWN @ rz(0))
        qs.append(q)
    print('t4 close', np.degrees(np.abs(ik(q, np.array([0.50, 0.10, 0.42]), DOWN) - qs[0]).max()))
    urmovie('A2_part1_slide32_topic3_opener.gif', qs, ([0.22, 0.05, 0.40], 2.35, 125, -10), 90)

# FIGURE A2_part1_slide40_topic8_opener.gif
#        A2, part 1, slide 51 "How fast and how strong, in which direction?" | topic A2.8 The Jacobian
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py t5
if do('t5'):
    N = 90
    q = np.radians([195, -85, 100, -105, -90, 0])
    qs = []
    for k in range(N):
        u = 2 * math.pi * k / N
        q = ik(q, np.array([0.50 + 0.19 * math.cos(u), 0.08, 0.36 + 0.17 * math.sin(u)]), DOWN)
        qs.append(q)
    urmovie('A2_part1_slide40_topic8_opener.gif', qs, ([0.26, 0.05, 0.40], 2.35, 125, -10), None, True)
# ---------- camera looking straight down : worked example "turn first, then shift"

# FIGURE A2_part1_topic1_camera_walk.png
#        A2, part 1, slide 15 "A camera above the table: first turn, then shift" | topic A2.1 Frames and transforms
#        only this one: python3 A2/A2_part1_title_picture_and_opener_animations.py top
if do('top'):
    Rc = np.column_stack([[0, -1, 0], [-1, 0, 0], [0, 0, -1.0]])
    t = np.array([0.50, 0.10, 0.80])
    pc = np.array([0.05, -0.12, 0.74])
    pb = Rc @ pc + t
    print('worked: det', np.linalg.det(Rc), 'p_base', pb, 'inverse t', -Rc.T @ t)
    sp = urspec()
    table(sp, sz=(0.52, 0.36), c=(0.36, 0.05))
    mesh(sp, 'cup', cup_mesh())
    g(sp.worldbody, meshname='cup', pos=(pb[0], pb[1], 0), rgba=(0.95, 0.66, 0.23, 1), quat=(0.92, 0, 0, -0.39))
    axes(sp, sp.worldbody, 0.24, pos=(0, 0, 0.004))
    b = sp.worldbody.add_body(name='cam', pos=t)
    g(b, GT.mjGEOM_BOX, [0.05, 0.026, 0.024], (0, 0, 0.014), (0.13, 0.19, 0.24, 1))
    g(b, GT.mjGEOM_CYLINDER, [0.018, 0.012, 0], (0, 0, -0.020), (0.043, 0.541, 0.561, 1))
    axes(sp, sp.worldbody, 0.17, pos=t, quat=quat(Rc))
    W, H = 1500, 1240
    r = Robot(spec=sp, w=W, h=H, ss=2, fovy=28, amb=0.45)
    r.d.qpos[:6] = [-1.15, -2.35, 2.35, -1.6, -1.57, 0]
    v = ([0.36, 0.04, 0.42], 2.6, 114, -18)
    r.view(*v)
    P = Cam(*v, 28, W, H)
    c = from_arr(over(r.frame(), PB))
    O, K, U = P((0, 0, 0)), P(t), P(pb)
    c.line([O, K], INK, 5, 0.85, [8, 14])
    way = [t, t + Rc[:, 0] * pc[0], t + Rc[:, 0] * pc[0] + Rc[:, 1] * pc[1], pb]
    for a, b_ in zip(way, way[1:]):
        c.line([P(a), P(b_)], SENSE, 7, 0.95, [2, 14])
    c.circ(*U, 13, fill=SENSE)
    c.text(K[0] + 150, K[1] - 6, 'camera', 48, SENSE, True)
    c.text(K[0] + 150, K[1] + 48, '(0.50, 0.10, 0.80)', 46, INK, True)
    c.text(U[0] - 6, U[1] + 126, 'cup', 48, WHITE, True, 'c')
    c.text(U[0] - 6, U[1] + 178, '(0.62, 0.05, 0.06)', 46, WHITE, True, 'c')
    c.text(O[0] + 30, O[1] + 92, 'robot base', 48, WHITE, True, 'c')
    a = c.arr()
    ys, xs = np.where((np.abs(a.astype(int) - PB) > 6).any(-1))
    cv2.imwrite(AS + 'A2_part1_topic1_camera_walk.png', a[max(0, ys.min() - 6) : ys.max() + 6, max(0, xs.min() - 6) : xs.max() + 6][..., ::-1])
