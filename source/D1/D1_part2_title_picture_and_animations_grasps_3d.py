import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part2_numbers.json'
J = {}


def dump():
    j = json.load(open(JP)) if os.path.exists(JP) else {}
    j.update(J)
    json.dump(j, open(JP, 'w'), default=float)


CP = GT.mjGEOM_CAPSULE
TEAL = (0.04, 0.54, 0.56, 1)
ORA = (0.89, 0.34, 0.18, 1)
DARK = (0.13, 0.19, 0.24, 1)
STEELC = (0.50, 0.56, 0.62, 1)


def qz(z, x=None):
    z = np.array(z, float)
    z /= np.linalg.norm(z)
    x = np.cross([0, 0, 1.0] if abs(z[2]) < 0.9 else [0, 1.0, 0], z) if x is None else x - (x @ z) * z
    x /= np.linalg.norm(x)
    return np.stack([x, np.cross(z, x), z], 1)


def grip(sp, name='grip', pos=(0, 0, 0.3), R=np.eye(3), w=0.06, col=DARK, parent=None, scale=1.0):
    """parallel gripper: origin between the pads, x = closing direction, z = approach (towards the thing)"""
    b = (parent or sp.worldbody).add_body(name=name, pos=pos, quat=quat(R))
    k = scale
    g(b, BX, [0.062 * k, 0.020 * k, 0.013 * k], (0, 0, -0.095 * k), STEELC)
    g(b, CY, [0.024 * k, 0.020 * k, 0], (0, 0, -0.125 * k), col)
    g(b, CY, [0.030 * k, 0.006 * k, 0], (0, 0, -0.148 * k), ORA)
    for s, n in ((-1, 'L'), (1, 'R')):
        f = b.add_body(name=name + n, pos=(s * w / 2, 0, 0))
        g(f, BX, [0.005 * k, 0.010 * k, 0.043 * k], (s * 0.0095 * k, 0, -0.040 * k), col)
        g(f, BX, [0.0045 * k, 0.0105 * k, 0.016 * k], (s * 0.0045 * k, 0, -0.002 * k), TEAL)
    return b


def width(R, w, name='grip'):
    setb(R, name + 'L', pos=(-w / 2, 0, 0))
    setb(R, name + 'R', pos=(w / 2, 0, 0))


def seg(b, p, q, r, col):
    p, q = np.array(p, float), np.array(q, float)
    L = np.linalg.norm(q - p)
    g(b, CP, [r, L / 2, 0], tuple((p + q) / 2), col, quat(qz(q - p)))


def glyph(sp, pos, R, w, col, r=0.0016, L=0.045):
    T = lambda p: np.array(pos) + R @ np.array(p, float)
    b = sp.worldbody
    h = w / 2 + 0.004
    seg(b, T((-h, 0, 0.010)), T((-h, 0, -L)), r, col)
    seg(b, T((h, 0, 0.010)), T((h, 0, -L)), r, col)
    seg(b, T((-h, 0, -L)), T((h, 0, -L)), r, col)
    seg(b, T((0, 0, -L)), T((0, 0, -L - 0.030)), r, col)


def rgbs(s):  # score 0..1 -> orange .. green
    a, b = np.array([0.89, 0.34, 0.18]), np.array([0.18, 0.68, 0.40])
    m = np.array([0.95, 0.70, 0.25])
    c = a + (m - a) * 2 * s if s < 0.5 else m + (b - m) * (2 * s - 1)
    return (*c, 1.0)


def ray(m, d, p, v, ex=-1):
    gi = np.array([-1], np.int32)
    r = (
        mujoco.mj_ray(m, d, np.array(p, float), np.array(v, float), None, 1, ex, gi, None)
        if mujoco.mj_ray.__doc__ and 'normal' in (mujoco.mj_ray.__doc__ or '')
        else mujoco.mj_ray(m, d, np.array(p, float), np.array(v, float), None, 1, ex, gi)
    )
    return r, int(gi[0])


def cup_grasps(n=4000, seed=0, mu=0.5, M=None, maxw=0.082):
    """real grasps on the cup mesh: two surface points whose normals face each other"""
    M = M or cup_mesh()
    r = np.random.default_rng(seed)
    P, fi = trimesh.sample.sample_surface(M, n, seed=seed)
    N = M.face_normals[fi]
    T = M.triangles
    A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]
    out = []
    for p, nn in zip(P, N):
        d = -nn + r.normal(size=3) * 0.12
        d /= np.linalg.norm(d)
        o = p + d * 1e-4
        h = np.cross(d, E2)
        a = (E1 * h).sum(1)
        ok = np.abs(a) > 1e-12
        f = np.where(ok, 1 / np.where(ok, a, 1), 0)
        s = o - A
        u = f * (s * h).sum(1)
        q = np.cross(s, E1)
        v = f * (q @ d)
        t = f * (E2 * q).sum(1)
        hit = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-3)
        if not hit.any():
            continue
        # outer opposite side: the last surface along the ray within the opening
        tt = np.where(hit, t, -1)
        for k in np.argsort(np.where(hit, t, 1e9))[: hit.sum()]:
            w = t[k]
            if w > maxw or w < 0.004:
                continue
            n2 = M.face_normals[k]
            c1 = math.degrees(math.acos(np.clip(-nn @ d, -1, 1)))
            c2 = math.degrees(math.acos(np.clip(n2 @ d, -1, 1)))
            if c2 < 60:
                out.append((p + d * w / 2, d, w, max(c1, c2)))
    return out


# FIGURE D1_part2_title_picture.jpg
#        D1, part 2, slide 1 "Where do I hold it?" | Title picture
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py hero
if do('hero'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, BX, [0.9, 0.7, 0.02], (0, 0, -0.02), (0.20, 0.17, 0.15, 1))
    cupm(sp, 'cupr')
    Rm = rz(-0.5)
    mp = np.array([0.02, 0, 0.0])
    g(b, meshname='cupr', pos=tuple(mp), rgba=(0.86, 0.20, 0.16, 1), quat=quat(Rm))
    g(b, CY, [0.033, 0.06, 0], (0.17, 0.13, 0.06), (0.20, 0.45, 0.27, 1))
    g(b, CY, [0.0333, 0.022, 0], (0.17, 0.13, 0.06), (0.85, 0.85, 0.82, 1))
    g(b, SP, [0.036, 0, 0], (-0.075, -0.115, 0.036), (0.96, 0.56, 0.12, 1))
    G = cup_grasps(5000, 1)
    r = np.random.default_rng(2)
    r.shuffle(G)
    n = 0
    pts = []
    for c, d, w, a in G:
        C = mp + Rm @ c
        X_ = Rm @ d
        for _ in range(3):
            v = r.normal(size=3)
            v[2] = -abs(v[2]) - 0.4
            z = v - (v @ X_) * X_
            z /= np.linalg.norm(z)
            if z[2] > -0.35:
                continue
            R = np.stack([X_, np.cross(z, X_), z], 1)
            tip = C + z * 0.012
            if tip[2] < 0.012 or any(np.linalg.norm(C - q) < 0.017 for q in pts):
                continue
            cm = mp + Rm @ np.array([0, 0, 0.045])
            arm = np.linalg.norm(np.cross(cm - C, X_))
            s = np.clip(1.15 - a / 40 - arm / 0.075, 0, 1)
            # fingers must not cut the wall: free path from behind
            glyph(sp, C, R, w, rgbs(s), 0.0013, 0.036)
            pts.append(C)
            n += 1
            break
        if n >= 30:
            break
    print('glyphs', n)
    grip(sp, 'grip', tuple(mp + np.array([0.0, 0.0, 0.178])), rx(pi) @ rz(0.5 + pi / 2), 0.086, scale=1.15)
    W, H = 2000, 1125
    R = Robot(spec=sp, w=W, h=H, ss=1, fovy=26, amb=0.30)
    R.view([-0.085, 0.028, 0.105], 0.80, 118, -20)
    im = R.frame()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([40, 56, 70.0])
    dw = np.clip(1 - np.hypot((xx - 1400) / 1000, (yy - 560) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dw
    f = im[..., :3] * (im[..., 3:] / 255.0)
    a = im[..., 3:] / 255.0
    o = f + bg * (1 - a)
    v = np.clip((xx - 450) / 750, 0, 1)[..., None]
    v = v * v * (3 - 2 * v)
    o = o * v + (o * 0.22 + c0 * 0.6) * (1 - v)
    cv2.imwrite(AS + 'D1_part2_title_picture.jpg', np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/D1/h.jpg', cv2.resize(np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], (1000, 562)))
    R.r.close()

# FIGURE D1_part2_slide03_opening_three.jpg
#        D1, part 2, slide 3 "The same cup, three jobs" | Opening | book: Figure 27.1 (page 409)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py three
if do('three'):
    ims = []
    cx = np.array([0, 0, 0.0])
    for k in range(3):
        sp = mujoco.MjSpec()
        b = sp.worldbody
        g(b, BX, [0.35, 0.35, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
        cupm(sp, 'cupr')
        g(b, meshname='cupr', pos=(0, 0, 0), rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(-0.9)))
        h = rz(-0.9) @ np.array([1.0, 0, 0])
        per = np.cross([0, 0, 1.0], h)
        if k == 0:
            z = -h
            X_ = np.array([0, 0, 1.0])
            X_ = per
            C = h * 0.075 + [0, 0, 0.047]
            w = 0.012
            R_ = np.stack([X_, np.cross(z, X_), z], 1)
        elif k == 1:
            z = np.array([0, 0, -1.0])
            X_ = per
            C = h * 0 + np.array([0, 0, 0.078])
            w = 0.080
            R_ = np.stack([X_, np.cross(z, X_), z], 1)
        else:
            z = h * 1.0
            X_ = per
            C = -h * 0.0 + np.array([0, 0, 0.055])
            w = 0.074
            R_ = np.stack([X_, np.cross(z, X_), z], 1)
        grip(sp, 'grip', tuple(C), R_, w)
        R = Robot(spec=sp, w=400, h=440, ss=2, fovy=26, amb=0.42)
        R.view(list(h * (0.05 if k == 0 else 0) + np.array([0, 0, [0.045, 0.092, 0.062][k]])), 0.68, 125, -22)
        ims.append(over(R.frame(), PB))
        R.r.close()
    cv2.imwrite(
        AS + 'D1_part2_slide03_opening_three.jpg',
        np.hstack([ims[0], np.full((440, 20, 3), 255, np.uint8), ims[1], np.full((440, 20, 3), 255, np.uint8), ims[2]])[..., ::-1],
        [1, 93],
    )

# FIGURE D1_part2_slide04_opening_seven.jpg
#        D1, part 2, slide 4 "A grasp is seven numbers" | Opening
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py seven
if do('seven'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, BX, [0.35, 0.35, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
    cupm(sp, 'cupr')
    g(b, meshname='cupr', pos=(0, 0, 0), rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(0.9)))
    a = math.radians(38)
    z = np.array([-s_(a) * 0.8, s_(a) * 0.6, -c_(a)])
    z /= np.linalg.norm(z)
    X_ = np.array([0.6, 0.8, 0.0])
    X_ -= X_ @ z * z
    X_ /= np.linalg.norm(X_)
    C = np.array([0, 0, 0.062])
    R_ = np.stack([X_, np.cross(z, X_), z], 1)
    C = np.array([0, 0, 0.058])
    grip(sp, 'grip', tuple(C - z * 0.062), R_, 0.084)
    W, H = 900, 760
    v = ([0, 0, 0.10], 0.80, 150, -14)
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=26, amb=0.42)
    R.view(*v)
    P = Cam(*v, 26, W, H)
    c = from_arr(over(R.frame(), PB))
    O = C - z * 0.062
    BL, RE = (0.18, 0.44, 0.86), (0.85, 0.23, 0.17)
    q0, q1 = P(C - z * 0.105), P(C + z * 0.035)
    c.arrow(*q0, *q1, BL, 8, 24)
    for sg in (-1, 1):
        u = P(O + R_[:, 0] * sg * 0.105)
        v_ = P(O + R_[:, 0] * sg * 0.052)
        c.arrow(*u, *v_, RE, 8, 22)
    c.text(q1[0] - 4, q1[1] + 44, 'approach', 32, WHITE, True, 'c')
    u = P(O + R_[:, 0] * 0.105)
    c.text(u[0] + 14, u[1] + 10, 'closing', 32, RE, True)
    x = c.arr()
    cv2.imwrite(AS + 'D1_part2_slide04_opening_seven.jpg', x[..., ::-1], [1, 93])
    R.r.close()

# FIGURE D1_part2_slide05_topic2_opener.gif
#        D1, part 2, slide 5 "Two fingers and friction" | topic D1.2 What makes a grasp good
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py o2
if do('o2'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, CY, [0.20, 0.008, 0], (0, 0, -0.008), (0.28, 0.36, 0.43, 1))
    cupm(sp, 'cupr')
    g(b, meshname='cupr', pos=(0, 0, 0), rgba=(0.86, 0.20, 0.16, 0.42))
    z = np.array([0, 0, -1.0])
    R_ = rx(pi) @ rz(pi / 2)
    grip(sp, 'grip', (0, 0, 0.066), R_, 0.09)
    con = TC.cone(radius=0.028, height=0.055, sections=48)
    con.apply_translation([0, 0, -0.055])
    con.apply_transform(trimesh.transformations.rotation_matrix(pi, [1, 0, 0]))
    # cone: tip at the contact, opening outwards along -approach of the force
    con = TC.cone(radius=0.018, height=0.036, sections=48)
    con.apply_transform(trimesh.transformations.rotation_matrix(pi, [1, 0, 0]))
    con.apply_translation([0, 0, 0.036])
    mesh(sp, 'fcone', con)
    for s in (-1, 1):
        f = b.add_body(name=f'c{s}', pos=(0, s * 0.037, 0.066), quat=quat(qz([0, -s * 1.0, 0])))
        g(f, meshname='fcone', rgba=(0.95, 0.70, 0.25, 0.95))
    R = Robot(spec=sp, w=760, h=760, ss=2, fovy=26, amb=0.45)
    fr = []
    N = 66
    for k in range(N):
        t = k / N
        w = 0.092 - 0.0145 * ease(t / 0.22) + 0.0145 * ease((t - 0.80) / 0.18)
        cl = ease((t - 0.2) / 0.05) * (1 - ease((t - 0.76) / 0.05))
        width(R, w)
        for s in (-1, 1):
            i = [j for j in range(R.m.ngeom) if R.m.geom_bodyid[j] == mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_BODY, f'c{s}')][0]
            setb(R, f'c{s}', pos=(0, s * 0.037, 0.066 if cl > 0.5 else -3))
        R.view([0, 0, 0.075], 0.92, 115 + 360 * t, -20)
        fr.append(over(R.frame(), DKB))
    j = int(0.66 * N)
    write_gif(fr[j:] + fr[:j], GIF + 'D1_part2_slide05_topic2_opener.gif', 14, 150)
    R.r.close()


# ---------------------------------------------------------------- second half
def solid(sp, name, mass, pos, rot=(1, 0, 0, 0)):
    b = sp.worldbody.add_body(name=name, pos=pos, quat=rot)
    b.add_freejoint()
    return b


def geo(b, ty, size, pos, col, mass, mu=0.6, q=(1, 0, 0, 0)):
    x = b.add_geom(type=ty, size=size, pos=pos, rgba=col, quat=q)
    x.mass = mass
    x.friction = [mu, 0.01, 0.0002]
    x.group = 0
    x.condim = 4
    x.solref = [0.004, 1]
    return x


# FIGURE D1_part2_slide14_topic3_follow.gif
#        D1, part 2, slide 14 "Teach the grasp once" | topic D1.3 Pose estimation and learned grasping
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py follow
if do('follow'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, BX, [0.36, 0.28, 0.01], (0, 0, -0.01), (0.62, 0.68, 0.73, 1))
    cupm(sp, 'cupr')
    c0 = b.add_body(name='cup', pos=(0, 0, 0.0001))
    g(c0, meshname='cupr', rgba=(0.86, 0.20, 0.16, 1))
    axes(sp, c0, 0.075)
    a = math.radians(28)
    z = np.array([-c_(a), 0, -s_(a)])
    z = np.array([s_(a), 0, -c_(a)])
    X_ = np.array([0, 1.0, 0])
    RH = np.stack([X_, np.cross(z, X_), z], 1)
    CH = np.array([-0.004, 0, 0.070])
    grip(sp, 'grip', (0, 0, 0.3), RH, 0.082)
    W, H = 860, 620
    v = ([0, 0, 0.09], 0.98, 118, -24)
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=28, amb=0.42)
    R.view(*v)
    fr = []
    N = 72
    for k in range(N):
        t = 2 * pi * k / N
        p = np.array([0.11 * s_(t), 0.08 * s_(2 * t), 0.0])
        Rc = rz(pi * ease(k / N * 1.0) * 2 + 0.8)
        setb(R, 'cup', p + [0, 0, 0.0001], Rc)
        lift = 0
        setb(R, 'grip', p + Rc @ CH, Rc @ RH)
        fr.append(over(R.frame(), PB))
    write_gif(fr[18:] + fr[:18], GIF + 'D1_part2_slide14_topic3_follow.gif', 14, 128)
    R.r.close()

# FIGURE D1_part2_slide12_topic3_opener.gif
#        D1, part 2, slide 12 "Know it, or just grab it?" | topic D1.3 Pose estimation and learned grasping
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py o3
if do('o3'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, CY, [0.20, 0.008, 0], (0, 0, -0.008), (0.28, 0.36, 0.43, 1))
    cupm(sp, 'cupr')
    g(b, meshname='cupr', rgba=(0.86, 0.20, 0.16, 1))
    ax = b.add_body(name='ax', pos=(0, 0, 0.001))
    axes(sp, ax, 0.10)
    G = cup_grasps(4000, 3)
    r = np.random.default_rng(5)
    r.shuffle(G)
    pts = []
    gl = b.add_body(name='gl', pos=(0, 0, 0.0001))

    class PX:
        worldbody = gl

    for c, d, w, a in G:
        for _ in range(3):
            v = r.normal(size=3)
            v[2] = -abs(v[2]) - 0.5
            z = v - (v @ d) * d
            z /= np.linalg.norm(z)
            C = c
            if z[2] > -0.4 or C[2] < 0.02 or any(np.linalg.norm(C - q) < 0.018 for q in pts):
                continue
            arm = np.linalg.norm(np.cross(np.array([0, 0, 0.045]) - C, d))
            glyph(PX, C, np.stack([d, np.cross(z, d), z], 1), w, rgbs(float(np.clip(1.15 - a / 40 - arm / 0.075, 0, 1))), 0.0013, 0.036)
            pts.append(C)
            break
        if len(pts) >= 26:
            break
    R = Robot(spec=sp, w=760, h=760, ss=2, fovy=26, amb=0.45)
    fr = []
    N = 70
    for k in range(N):
        on = k < N // 2
        setb(R, 'ax', pos=(0, 0, 0.001 if on else -5))
        setb(R, 'gl', pos=(0, 0, -5 if on else 0.0001))
        R.view([0, 0, 0.055], 0.80, 130 + 360 * k / N, -22)
        fr.append(over(R.frame(), DKB))
    j = int(N * 0.72)
    write_gif(fr[j:] + fr[:j], GIF + 'D1_part2_slide12_topic3_opener.gif', 12, 160)
    R.r.close()

# FIGURE D1_part2_slide15_topic3_rc.gif
#        D1, part 2, slide 15 "Guess, draw, compare" | topic D1.3 Pose estimation and learned grasping | book: Figure 27.7 (page 415)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py rc
if do('rc'):
    # render and compare: 504 start poses, keep twelve, make them better
    S = 150
    sp = mujoco.MjSpec()
    b = sp.worldbody
    cupm(sp, 'cupr')
    c0 = b.add_body(name='cup', pos=(0, 0, 0.0001))
    g(c0, meshname='cupr', rgba=(0.86, 0.20, 0.16, 1))
    sp.visual.map.znear = 0.02
    R = Robot(spec=sp, w=S, h=S, ss=1, fovy=20, amb=0.42)
    R.view([0, 0, 0], 0.55, 90, 0)
    r = np.random.default_rng(4)
    ctr = np.array([0.008, 0, 0.045])

    def ren(Rm, t, rgb=False):
        setb(R, 'cup', np.array(t) - Rm @ ctr, Rm)
        mujoco.mj_kinematics(R.m, R.d)
        mujoco.mj_camlight(R.m, R.d)
        q = R.r
        if rgb:
            return over(R.frame(), PB)
        q.enable_depth_rendering()
        q.update_scene(R.d, R.cam, R.opt)
        z = q.render().copy()
        q.disable_depth_rendering()
        return z

    Rt = Rot.from_euler('xyz', [-52, 18, 40], degrees=True).as_matrix()
    tt = np.array([0.006, 0, -0.004])
    Z0 = ren(Rt, tt)
    Z0 = np.where(Z0 < 1, Z0 + r.normal(size=Z0.shape) * 0.0008, 5)
    im0 = ren(Rt, tt, True)
    M0 = Z0 < 1

    def err(Rm, t):
        z = ren(Rm, t)
        m = z < 1
        u = m | M0
        both = m & M0
        e = np.full(z.shape, 0.03)
        e[both] = np.minimum(np.abs(z - Z0)[both], 0.03)
        return 1000 * float(e[u].mean())

    ph = (1 + 5**0.5) / 2
    V = []
    n42 = 42
    for i in range(n42):
        zz = 1 - 2 * (i + 0.5) / n42
        f = 2 * pi * i / ph
        rr = (1 - zz * zz) ** 0.5
        V.append([rr * c_(f), rr * s_(f), zz])
    st = [(qz(v) @ rz(2 * pi * k / 12)) for v in V for k in range(12)]
    e0 = [err(Rm.T, np.zeros(3)) for Rm in st]
    o = np.argsort(e0)
    print('504 starts: best', np.round(np.array(e0)[o[:5]], 1), 'worst', round(max(e0), 1))
    keep = []
    for i in o:
        if all(np.degrees(np.linalg.norm(Rot.from_matrix(st[i] @ st[j].T).as_rotvec())) > 25 for j in keep):
            keep.append(i)
        if len(keep) == 12:
            break
    H = [[st[i].T, np.zeros(3), e0[i], 0.35] for i in keep]
    hist = [[h[2] for h in H]]
    ims = [[ren(h[0], h[1], True) for h in H]]
    for it in range(26):
        for h in H:
            for _ in range(10):
                dR = Rot.from_rotvec(r.normal(size=3) * h[3]).as_matrix()
                t = h[1] + r.normal(size=3) * [0.004 * h[3] / 0.35 + 0.0004] * 3
                e = err(dR @ h[0], t)
                if e < h[2]:
                    h[0], h[1], h[2] = dR @ h[0], t, e
                    h[3] = min(0.5, h[3] * 1.25)
                else:
                    h[3] = max(0.012, h[3] * 0.93)
        hist.append([h[2] for h in H])
        ims.append([ren(h[0], h[1], True) for h in H])
    E = np.array(hist)
    ang = [float(np.degrees(np.linalg.norm(Rot.from_matrix(h[0] @ Rt.T).as_rotvec()))) for h in H]
    print('end err', np.round(E[-1], 2), 'angle', np.round(ang, 1))
    shift = [float(1000 * np.linalg.norm(h[1] - tt)) for h in H]
    print('best guess:', E[-1].min(), 'mm mean difference,', ang[int(np.argmin(E[-1]))], 'degrees,', shift[int(np.argmin(E[-1]))], 'mm beside the true place')
    J['rc'] = dict(start=float(min(e0)), end=E[-1].tolist(), ang=ang, shift=shift)
    dump()
    W, Hh = 1240, 640
    fr = []
    w = 190
    for it in [0] * 6 + list(range(len(ims))):
        c = Cv(W, Hh)
        x = c.arr()
        x[90 : 90 + 330, 0:330] = cv2.resize(im0, (330, 330), interpolation=cv2.INTER_CUBIC)
        best = int(np.argmin(E[it]))
        for k in range(12):
            px, py = 370 + (k % 4) * (w + 30), 62 + (k // 3 if 0 else k // 4) * (w + 2)
            x[py : py + w - 26, px : px + w] = cv2.resize(ims[it][k], (w, w), interpolation=cv2.INTER_CUBIC)[13 : w - 13]
        c = from_arr(x)
        c.text(0, 40, 'The picture', 34, INK, True)
        c.text(370, 40, 'Twelve guesses, rendered from the model', 34, INK, True)
        for k in range(12):
            px, py = 370 + (k % 4) * (w + 30), 62 + (k // 4) * (w + 2)
            c.rrect(px, py, w, w - 26, 6, stroke=GRN if k == best else (0.80, 0.84, 0.88), lw=6 if k == best else 2)
            e = E[it][k]
            c.rrect(px + w + 5, py + (w - 26) * (1 - min(1, e / 22)), 14, (w - 26) * min(1, e / 22), 4, fill=GRN if e < 2 else ACT)
        c.text(0, 480, f'round {it}', 36, INK, True)
        c.text(0, 526, f'best: {E[it].min():.1f} mm', 36, GRN if E[it].min() < 2 else ACT, True)
        c.text(0, 566, 'mean difference', 28, GRY)
        fr.append(c.arr())
    write_gif([fr[-1]] * 14 + fr, GIF + 'D1_part2_slide15_topic3_rc.gif', 6, 160)
    R.r.close()

# FIGURE D1_part2_slide18_topic3_shake.gif
#        D1, part 2, slide 18 "A teacher that shakes everything" | topic D1.3 Pose estimation and learned grasping | book: Figure 27.8 (page 416)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py shake
if do('shake'):
    W, H = 300, 232
    cells = []
    r = np.random.default_rng(11)
    res = []
    # the first twelve of the 400 random grasps of D1_part2_numbers.py shake: same model, same numbers
    import D1_part2_shake as S

    NC = 12

    def one(par):
        def look(sp, bo, h):
            g(bo, CY, [0.0295, 0.024, 0], (0, 0, 0), (0.95, 0.95, 0.92, 1))
            g(h, CY, [0.020, 0.03, 0], (0, 0, -0.125), DARK)

        R = Robot(spec=S.spec(par, look), w=W, h=H, ss=2, fovy=26, amb=0.45)
        R.view([0.01, 0, 0.03], 0.76, 75, -10)
        fr = []
        r = S.run(R.m, R.d, lambda i: fr.append(over(R.frame(False), PB)) if i % 50 == 0 else None)
        R.r.close()
        return fr, r

    for par in S.random_grasps():
        f, r = one(par)
        if r is None:  # the open hand already touches the bottle
            continue
        res.append((r['held'],))
        cells.append(f)
        print(len(res), [round(v, 3) for v in par], 'held' if r['held'] else 'lost')
        if len(res) == NC:
            break
    J['shake'] = [bool(x[0]) for x in res]
    dump()
    fr = []
    n = len(cells[0])
    for i in range(n):
        a = np.full((3 * (H + 8) - 8, 4 * (W + 10) - 10, 3), 255, np.uint8)
        for k in range(NC):
            y, x = (k // 4) * (H + 8), (k % 4) * (W + 10)
            a[y : y + H, x : x + W] = cells[k][i]
        c = from_arr(a)
        if i > n * 0.86:
            for k in range(NC):
                y, x = (k // 4) * (H + 8), (k % 4) * (W + 10)
                col = GRN if res[k][0] else ACT
                c.rrect(x + 3, y + 3, W - 6, H - 6, 6, stroke=col, lw=6)
                c.text(x + 16, y + 38, 'held' if res[k][0] else 'lost', 30, col, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 16 + fr, GIF + 'D1_part2_slide18_topic3_shake.gif', 14, 140)

if do('clut'):

    def bin_(sp):
        b = sp.worldbody
        c = (0.50, 0.57, 0.64, 1)
        for sz, ps in (
            ([0.17, 0.13, 0.006], (0, 0, -0.006)),
            ([0.17, 0.005, 0.05], (0, 0.135, 0.05)),
            ([0.17, 0.005, 0.05], (0, -0.135, 0.05)),
            ([0.005, 0.14, 0.05], (0.175, 0, 0.05)),
            ([0.005, 0.14, 0.05], (-0.175, 0, 0.05)),
        ):
            x = geo(b, BX, sz, ps, c, 0, 0.5)

    COLS = [
        (0.86, 0.20, 0.16, 1),
        (0.10, 0.50, 0.62, 1),
        (0.95, 0.70, 0.25, 1),
        (0.36, 0.32, 0.72, 1),
        (0.18, 0.55, 0.36, 1),
        (0.90, 0.90, 0.88, 1),
        (0.89, 0.45, 0.20, 1),
        (0.55, 0.60, 0.66, 1),
    ]

    def things(sp, n, r):
        for i in range(n):
            k = i % 4
            c = COLS[r.integers(len(COLS))]
            q = Rot.random(random_state=int(r.integers(1 << 30))).as_quat()
            b = solid(sp, f'o{i}', 0.1, (r.uniform(-0.09, 0.09), r.uniform(-0.06, 0.06), 0.10 + 0.055 * i), (q[3], q[0], q[1], q[2]))
            if k == 0:
                geo(b, BX, [0.030, 0.020, 0.016], (0, 0, 0), c, 0.1)
            elif k == 1:
                geo(b, CY, [0.018, 0.030, 0], (0, 0, 0), c, 0.1)
            elif k == 2:
                geo(b, CP, [0.013, 0.030, 0], (0, 0, 0), c, 0.1)
            else:
                geo(b, SP, [0.021, 0, 0], (0, 0, 0), c, 0.1)

    def settle(n, seed, T=1.6):
        r = np.random.default_rng(seed)
        sp = mujoco.MjSpec()
        sp.option.timestep = 0.002
        bin_(sp)
        things(sp, n, r)
        return sp

    # share of things that two fingers can reach from above
    def reach(m, d, n):
        # height map 2 mm
        res = 0.002
        X_ = np.arange(-0.165, 0.166, res)
        Y_ = np.arange(-0.125, 0.126, res)
        hm = np.zeros((len(Y_), len(X_)))
        own = np.full(hm.shape, -1)
        gi = np.array([-1], np.int32)
        first = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'o0')
        for iy, y in enumerate(Y_[::2]):
            for ix, x in enumerate(X_[::2]):
                t = mujoco.mj_ray(m, d, np.array([x, y, 0.6]), np.array([0, 0, -1.0]), None, 1, -1, gi)
                h = 0.6 - t if t > 0 else 0
                b = m.geom_bodyid[gi[0]] - first if t > 0 else -1
                hm[iy * 2 : iy * 2 + 2, ix * 2 : ix * 2 + 2] = h
                own[iy * 2 : iy * 2 + 2, ix * 2 : ix * 2 + 2] = b
        ok = 0
        ix0 = lambda v, A: int(round((v - A[0]) / res))
        for i in range(n):
            pt = np.argwhere(own == i)
            if len(pt) < 60:
                continue
            top = np.percentile(hm[own == i], 90)
            cy, cx = pt.mean(0)
            good = False
            for a in np.linspace(0, pi, 12, endpoint=False):
                u = np.array([c_(a), s_(a)])
                q = (pt[:, ::-1] - [cx, cy]) @ u
                w = (q.max() - q.min()) * res
                if w > 0.075:
                    continue
                mid = (q.max() + q.min()) / 2
                free = True
                for sg in (-1, 1):
                    c0 = np.array([cx, cy]) + u * (mid + sg * ((w / 2 + 0.009) / res))
                    for e in (-0.005, 0, 0.005):
                        for f in (-0.009, 0, 0.009):
                            p_ = c0 + (u * e + np.array([-u[1], u[0]]) * f) / res
                            x, y = int(round(p_[0])), int(round(p_[1]))
                            if not (0 <= x < hm.shape[1] and 0 <= y < hm.shape[0]) or hm[y, x] > top - 0.022:
                                free = False
                if free:
                    good = True
                    break
            ok += good
        return ok

    out = {}
    for n in (1, 3, 6, 9, 12, 16, 20, 25):
        z = []
        for sd in range(6):
            sp = settle(n, 100 * n + sd)
            m = sp.compile()
            d = mujoco.MjData(m)
            for _ in range(int((0.8 + 0.06 * n) / 0.002)):
                mujoco.mj_step(m, d)
            z.append(reach(m, d, n) / n)
        out[n] = float(np.mean(z))
        print(n, round(out[n], 2), np.round(z, 2), flush=True)
    J['reach'] = out
    dump()

# FIGURE D1_part2_slide22_topic7_opener.gif
#        D1, part 2, slide 22 "Heaps, glass and cloth" | topic D1.7 Hard cases
# FIGURE D1_part2_slide24_topic7_pick.gif
#        D1, part 2, slide 24 "Take the free one first" | topic D1.7 Hard cases | book: Figure 27.10 (page 417)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py pick
if do('pick'):
    COLS = [
        (0.86, 0.20, 0.16, 1),
        (0.10, 0.50, 0.62, 1),
        (0.95, 0.70, 0.25, 1),
        (0.36, 0.32, 0.72, 1),
        (0.18, 0.55, 0.36, 1),
        (0.90, 0.90, 0.88, 1),
        (0.89, 0.45, 0.20, 1),
        (0.55, 0.60, 0.66, 1),
    ]
    dark = 'dark' in sys.argv
    n = 24 if dark else 14
    r = np.random.default_rng(7)
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.002
    b = sp.worldbody
    cb = (0.50, 0.57, 0.64, 1) if not dark else (0.36, 0.44, 0.52, 1)
    for sz, ps in (
        ([0.17, 0.13, 0.006], (0, 0, -0.006)),
        ([0.17, 0.005, 0.05], (0, 0.135, 0.05)),
        ([0.17, 0.005, 0.05], (0, -0.135, 0.05)),
        ([0.005, 0.14, 0.05], (0.175, 0, 0.05)),
        ([0.005, 0.14, 0.05], (-0.175, 0, 0.05)),
    ):
        geo(b, BX, sz, ps, cb, 0, 0.5)
    for i in range(n):
        k = i % 4
        c = COLS[r.integers(len(COLS))]
        q = Rot.random(random_state=int(r.integers(1 << 30))).as_quat()
        o = solid(sp, f'o{i}', 0.1, (r.uniform(-0.09, 0.09), r.uniform(-0.06, 0.06), 0.10 + 0.06 * i), (q[3], q[0], q[1], q[2]))
        if k == 0:
            geo(o, BX, [0.030, 0.020, 0.016], (0, 0, 0), c, 0.1)
        elif k == 1:
            geo(o, CY, [0.018, 0.030, 0], (0, 0, 0), c, 0.1)
        elif k == 2:
            geo(o, CP, [0.013, 0.030, 0], (0, 0, 0), c, 0.1)
        else:
            geo(o, SP, [0.021, 0, 0], (0, 0, 0), c, 0.1)
    if not dark:
        grip(sp, 'grip', (0, 0, 0.35), rx(pi), 0.06, scale=0.8)
    W, H = (760, 760) if dark else (860, 620)
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=28, amb=0.45)
    m, d = R.m, R.d
    fr = []
    if dark:
        for k in range(74):
            for _ in range(16):
                mujoco.mj_step(m, d)
            R.view([0, 0, 0.06], 0.98, 120 + 70 * s_(2 * pi * k / 74 * 0.5), -32)
            fr.append(over(R.frame(False), DKB))
        write_gif([fr[-1]] * 14 + fr, GIF + 'D1_part2_slide22_topic7_opener.gif', 14, 160)
    else:
        R.view([0.02, 0, 0.075], 0.96, 118, -30)
        for _ in range(1100):
            mujoco.mj_step(m, d)
        first = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'o0')
        left = list(range(n))
        home = np.array([0.0, 0.0, 0.34])
        tip = home.copy()
        held = None
        cnt = 0

        def frm(k=3):
            for _ in range(12):
                if held is not None:
                    a = m.body_dofadr[first + held]
                    q = m.jnt_qposadr[m.body_jntadr[first + held]]
                    d.qpos[q : q + 3] = tip + off
                    d.qvel[a : a + 6] = 0
                mujoco.mj_step(m, d)
            if held is not None:
                q = m.jnt_qposadr[m.body_jntadr[first + held]]
                d.qpos[q : q + 3] = tip + off
            setb(R, 'grip', tip, RG)
            width(R, wd)
            mujoco.mj_kinematics(m, d)
            mujoco.mj_camlight(m, d)
            c = from_arr(over(R.frame(False), PB))
            c.text(20, 50, f'{cnt} of {n} are out', 36, INK, True)
            fr.append(c.arr())

        RG = rx(pi)
        wd = 0.07
        off = np.zeros(3)
        for it in range(7):
            z = [(d.xpos[first + i][2], i) for i in left]
            z.sort(reverse=True)
            i = z[0][1]
            p = d.xpos[first + i].copy()
            gi = [j for j in range(m.ngeom) if m.geom_bodyid[j] == first + i][0]
            Rg = d.geom_xmat[gi].reshape(3, 3)
            ax = Rg[:, 2] if m.geom_type[gi] != 6 else Rg[:, 0]
            ax = ax.copy()
            ax[2] = 0
            ax = ax / np.linalg.norm(ax) if np.linalg.norm(ax) > 0.3 else np.array([1.0, 0, 0])
            X_ = np.array([-ax[1], ax[0], 0])
            RG = np.stack([X_, np.cross([0, 0, -1.0], X_), [0, 0, -1.0]], 1)
            sz = m.geom_size[gi]
            w = 2 * (sz[1] if m.geom_type[gi] == 6 else sz[0]) + 0.002
            a0 = tip.copy()
            wd = 0.07
            hi = p + [0, 0, 0.13]
            for k in range(4):
                tip = a0 + (hi - a0) * ease((k + 1) / 4)
                frm()
            for k in range(3):
                tip = hi + (p - hi) * ease((k + 1) / 3)
                frm()
            wd = w
            frm()
            off = d.xpos[first + i] - tip
            held = i
            for k in range(3):
                tip = p + (hi - p) * ease((k + 1) / 3)
                frm()
            out = np.array([0.34, 0.02, 0.26])
            for k in range(4):
                tip = hi + (out - hi) * ease((k + 1) / 4)
                frm()
            q = m.jnt_qposadr[m.body_jntadr[first + i]]
            held = None
            d.qpos[q : q + 3] = [2 + it, 3, -3]
            left.remove(i)
            cnt += 1
            m.opt.gravity[2] = -9.81
        write_gif([fr[43]] * 8 + fr, GIF + 'D1_part2_slide24_topic7_pick.gif', 10, 160)
    R.r.close()

# FIGURE D1_part2_slide25_topic7_glass.jpg
#        D1, part 2, slide 25 "The glass is not there" | topic D1.7 Hard cases | book: Figure 27.11 (page 418)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py glass
if do('glass'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    g(b, BX, [0.40, 0.30, 0.01], (0, 0, -0.01), (0.66, 0.49, 0.33, 1))
    g(b, BX, [2, 0.01, 1.2], (0, 0.62, 0.2), (0.80, 0.84, 0.88, 1))
    cupm(sp, 'cupr')
    g(b, meshname='cupr', pos=(-0.13, 0.0, 0), rgba=(0.86, 0.20, 0.16, 1), quat=quat(rz(-0.7)))
    g(b, CY, [0.033, 0.06, 0], (0.15, 0.03, 0.06), (0.20, 0.45, 0.27, 1))
    gl = TC.revolve(np.array([[0, 0], [0.030, 0], [0.036, 0.11], [0.0335, 0.11], [0.028, 0.008], [0, 0.008]]), sections=72)
    mesh(sp, 'glas', gl)
    q = b.add_body(name='glass', pos=(0.02, -0.02, 0.0001))
    x = g(q, meshname='glas', rgba=(0.80, 0.93, 1.0, 0.26))
    W, H = 700, 520
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=30, amb=0.42)
    R.view([0.01, 0.02, 0.06], 0.86, 90, -24)
    rgb = over(R.frame(), PB)
    rr = R.r
    rr.enable_segmentation_rendering()
    rr.update_scene(R.d, R.cam, R.opt)
    sg = rr.render()
    rr.disable_segmentation_rendering()
    gid = [j for j in range(R.m.ngeom) if R.m.geom_bodyid[j] == mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_BODY, 'glass')][0]
    msk = ((sg[..., 0] == gid) & (sg[..., 1] == 5))[::2, ::2]
    print('glass pixels', msk.sum())
    setb(R, 'glass', (0.02, -0.02, -3))
    mujoco.mj_forward(R.m, R.d)
    rr.enable_depth_rendering()
    rr.update_scene(R.d, R.cam, R.opt)
    z = rr.render().copy()[::2, ::2]
    rr.disable_depth_rendering()
    r = np.random.default_rng(3)
    z = z + r.normal(size=z.shape) * 0.0012
    t = np.clip((z - 0.62) / (1.45 - 0.62), 0, 1)
    cm = (
        cv2.applyColorMap((255 * (1 - t)).astype(np.uint8), cv2.COLORMAP_VIRIDIS)[..., ::-1].copy()
        if hasattr(cv2, 'COLORMAP_VIRIDIS')
        else np.dstack([(255 * (1 - t)).astype(np.uint8)] * 3)
    )
    e = cv2.dilate(msk.astype(np.uint8), np.ones((3, 3))) - cv2.erode(msk.astype(np.uint8), np.ones((9, 9)))
    n_ = cv2.GaussianBlur(r.normal(size=z.shape), (0, 0), 5)
    n_ = (n_ - n_.min()) / (n_.max() - n_.min())
    hole = ((e > 0) & (n_ > 0.38)) | (msk & (n_ > 0.66))
    cm[hole] = (18, 24, 32)
    cv2.imwrite(AS + 'D1_part2_slide25_topic7_glass.jpg', np.hstack([rgb, np.full((H, 24, 3), 255, np.uint8), cm])[..., ::-1], [1, 93])
    R.r.close()

# FIGURE D1_part2_slide27_topic7_cloth.gif
#        D1, part 2, slide 27 "A towel has no pose" | topic D1.7 Hard cases | book: Figure 27.12 (page 419)
#        only this one: python3 D1/D1_part2_title_picture_and_animations_grasps_3d.py cloth
if do('cloth'):
    # 26 x 26 points, springs, no collision of the cloth with itself
    n = 26
    L = 0.42 / (n - 1)
    r = np.random.default_rng(3)
    X0 = np.array([[(i - (n - 1) / 2) * L, (j - (n - 1) / 2) * L, 0.004] for j in range(n) for i in range(n)])
    idx = lambda i, j: j * n + i
    S = []
    for j in range(n):
        for i in range(n):
            for di, dj, k in ((1, 0, 1.0), (0, 1, 1.0), (1, 1, 0.35), (1, -1, 0.35), (2, 0, 0.06), (0, 2, 0.06)):
                a, b_ = i + di, j + dj
                if 0 <= a < n and 0 <= b_ < n:
                    S.append((idx(i, j), idx(a, b_), k))
    S = np.array(S)
    A, B = S[:, 0].astype(int), S[:, 1].astype(int)
    K = S[:, 2]
    L0 = np.linalg.norm(X0[A] - X0[B], axis=1)
    W, H = 1240, 560
    v = ([0, 0, 0.13], 1.55, 118, -24)
    P = Cam(*v, 26, 820, H)
    F = [(idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1), (i // 3 + j // 3) % 2) for j in range(n - 1) for i in range(n - 1)]

    def draw(X, tip, wd, txt, sub, sil):
        c = Cv(W, H)
        c.rrect(1, 1, 818, H - 2, 18, fill=LT)
        tb = [P((sx * 0.42, sy * 0.34, 0)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        poly(c, tb, (0.70, 0.76, 0.81))
        sh = [P((x_, y_, 0)) for x_, y_, _ in X[::1]]
        Q = [P(x_) for x_ in X]
        dep = (X - P.c) @ P.f
        order = sorted(F, key=lambda f: -dep[list(f[:4])].mean())
        lt = np.array([-0.35, -0.5, 0.79])
        for f in order:
            p = X[list(f[:4])]
            nn = np.cross(p[2] - p[0], p[3] - p[1])
            nn /= np.linalg.norm(nn) + 1e-9
            e = 0.62 + 0.38 * abs(nn @ lt)
            base = np.array([0.04, 0.54, 0.56]) if f[4] else np.array([0.80, 0.93, 0.93])
            poly(c, [Q[k] for k in f[:4]], tuple(np.clip(base * e, 0, 1)))
        if tip is not None:
            t = P(tip)
            u = P(tip + np.array([0, 0, 0.16]))
            c.line([u, (t[0], t[1] - 18)], INK, 12)
            c.line([(t[0] - 13, t[1] - 30), (t[0] - wd, t[1] + 4)], INK, 8)
            c.line([(t[0] + 13, t[1] - 30), (t[0] + wd, t[1] + 4)], INK, 8)
        c.text(22, 46, txt, 34, INK, True)
        c.text(850, 46, 'The same towel,', 32, INK, True)
        c.text(850, 86, 'lifted at four places', 32, INK, True)
        for k, im in enumerate(sil):
            x = c.arr()
            y0, x0 = 120 + (k // 2) * 215, 850 + (k % 2) * 198
            x[y0 : y0 + 200, x0 : x0 + 186] = im
            c = from_arr(x)
            c.rrect(x0, y0, 186, 200, 8, stroke=(0.80, 0.84, 0.88), lw=2)
        return c

    picks = [(0.5, 0.5), (0.0, 0.0), (0.5, 0.04), (0.25, 0.75)]
    fr = []
    sil = []
    X = X0.copy()
    V = np.zeros_like(X)
    dt = 0.0010

    def step(X, V, g_i, tip, ns, seedless=False):
        for _ in range(ns):
            d = X[B] - X[A]
            l = np.linalg.norm(d, axis=1)
            f = (K * 900 * (l - L0) / l)[:, None] * d
            dv = ((V[B] - V[A]) * d).sum(1) / l
            f += (K * 0.55 * dv / l)[:, None] * d
            a = np.zeros_like(X)
            np.add.at(a, A, f)
            np.add.at(a, B, -f)
            a = a / 0.02
            a[:, 2] -= 9.81
            a -= V * 1.6
            V += a * dt
            X = X + V * dt
            lo = X[:, 2] < 0.004
            X[lo, 2] = 0.004
            V[lo, 2] = 0
            V[lo, :2] *= 0.90
            if g_i is not None:
                X[g_i] = tip
                V[g_i] = 0
        return X, V

    for k, (u, w_) in enumerate(picks):
        gi = idx(int(round(u * (n - 1))), int(round(w_ * (n - 1))))
        p = X[gi].copy()
        top = np.array([p[0] * 0.3, p[1] * 0.3, 0.36])
        for q in range(4):
            fr.append(draw(X, p + np.array([0, 0, 0.20 * (1 - (q + 1) / 4)]), 14, f'Try {k+1}', '', sil).arr())
        for q in range(18):
            t0 = p + (top - p) * ease((q + 1) / 14)
            X, V = step(X, V, gi, t0, 40)
            fr.append(draw(X, t0, 6, f'Try {k+1}', '', sil).arr())
        a = fr[-1]
        t = P(top)
        x0 = int(min(max(t[0] - 155, 2), 500))
        crop = a[150 : 150 + 333 + 30, x0 : x0 + 338]
        sil.append(cv2.resize(crop, (186, 200), interpolation=cv2.INTER_AREA).copy())
        fr.append(draw(X, top, 6, f'Try {k+1}', '', sil).arr())
        for q in range(9):
            X, V = step(X, V, None, None, 40)
            fr.append(draw(X, None, 0, 'Let it fall', '', sil).arr())
    print('range', X.min(0), X.max(0))
    hold = [i for i in range(len(fr))]
    j = len(fr) - 10
    write_gif([fr[j]] * 16 + fr, GIF + 'D1_part2_slide27_topic7_cloth.gif', 12, 128, dither='none')
