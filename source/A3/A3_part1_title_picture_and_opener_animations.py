import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

do = do_(sys.argv[1:])
from matplotlib import colormaps

TUR = (colormaps['turbo'](np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)


def go2spec():
    return mujoco.MjSpec.from_file(MEN + 'unitree_go2/go2.xml')


def cloud(R, o, nl=48, na=900, el=(-32, 30), noise=0.008, seed=0):
    r = np.random.default_rng(seed)
    D = []
    m, d = R.m, R.d
    dirs = np.array([(c_(a) * c_(e), s_(a) * c_(e), s_(e)) for e in np.radians(np.linspace(*el, nl)) for a in np.linspace(-pi, pi, na, endpoint=False)])
    q, gi = rays(m, d, o, dirs)
    ok = q == q
    ok &= np.array([m.geom_bodyid[i] == 0 if i >= 0 else False for i in gi])
    return np.asarray(o) + dirs[ok] * (q[ok] + r.normal(size=ok.sum()) * noise)[:, None], q[ok]


def splat(img, P, pts, val, rad=1.7, lo=0.6, hi=5.2, zb=None, a=1.0):
    c = from_arr(img)
    f = P.f
    dep = (pts - P.c) @ f
    idx = np.argsort(-dep)
    for i in idx:
        if dep[i] < 0.15:
            continue
        x, y = P(pts[i])
        if not (-5 < x < img.shape[1] + 5 and -5 < y < img.shape[0] + 5):
            continue
        if zb is not None and 0 <= int(y) < zb.shape[0] and 0 <= int(x) < zb.shape[1] and dep[i] > zb[int(y), int(x)] + 0.02:
            continue
        k = int(np.clip((val[i] - lo) / (hi - lo), 0, 1) * 225 + 18)
        col = TUR[255 - k] / 255.0
        c.circ(x, y, rad * min(1.6, max(0.7, 3.2 / dep[i])), fill=tuple(col), a=a)
    return c.arr()


# FIGURE A3_part1_title_picture.jpg
#        A3, part 1, slide 1 "What can a robot sense?" | Title picture
#        only this one: python3 A3/A3_part1_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([34, 48, 60.0])
    dd = np.clip(1 - np.hypot((xx - 1300) / 1150, (yy - 640) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dd
    sp = go2spec()
    room(sp, False)
    R = Robot(spec=sp, w=100, h=100, ss=1, key=0)
    o = np.array([0.06, 0, 0.62])
    pts, val = cloud(R, o, 64, 1300, (-34, 24))
    k = (pts[:, 2] < 2.3) & (pts[:, 1] > -1.9) & (pts[:, 0] > -0.95)
    pts, val = pts[k], val[k]
    R.r.close()
    print(len(pts), 'points')
    v = ([1.10, 0.30, 0.36], 4.75, 54, -22)
    fv = 34
    ox = -0
    P = Cam(*v, fv, W, H)
    sh = 450
    R = Robot(spec=go2spec(), w=W, h=H, ss=1, key=0, fovy=fv, amb=0.6)
    R.view(*v)
    f = R.frame().astype(np.float32)
    R.r.enable_depth_rendering()
    R.r.update_scene(R.d, R.cam, R.opt)
    zb = R.r.render().copy()
    seg = f[..., 3:] / 255
    im = bg * (1 - seg) + f[..., :3] * seg
    zb[seg[..., 0] < 0.5] = 1e9
    im = splat(np.clip(im, 0, 255).astype(np.uint8), P, pts, val, 2.35, lo=0.9, hi=4.9, zb=zb)
    M = np.float32([[1, 0, sh], [0, 1, 40]])
    base = np.clip(bg, 0, 255).astype(np.uint8)
    mv = cv2.warpAffine(im, np.float32([[1, 0, sh], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_CONSTANT, borderValue=(20, 30, 39))
    ramp = np.clip((xx - 830) / 330, 0, 1)[..., None]
    out = (base * (1 - ramp) + mv * ramp).astype(np.uint8)
    cv2.imwrite(AS + 'A3_part1_title_picture.jpg', out[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/A3/h1.jpg', cv2.resize(out[..., ::-1], (1000, 562)))

# FIGURE A3_part1_slide17_topic2_opener.gif
#        A3, part 1, "What is out there, and how far away?" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_title_picture_and_opener_animations.py t2
if do('t2'):
    sp = mujoco.MjSpec()
    room(sp, False)
    R = Robot(spec=sp, w=100, h=100, ss=1)
    pts, val = cloud(R, np.array([0.0, 0, 0.55]), 46, 560, (-34, 24))
    k = (pts[:, 2] < 1.9) & (pts[:, 1] > -2.5) & (pts[:, 0] > -1.0)
    pts, val = pts[k], val[k]
    R.r.close()
    fr = []
    N = 48
    S = 640
    e_ = np.minimum(np.arange(S), np.arange(S)[::-1])
    e_ = np.clip(e_ / 90.0, 0, 1)[:, None]
    VG = np.minimum(e_, e_.T)[..., None]
    print(len(pts))
    sys.path.insert(0, (ROOT + '/A1'))
    import A1_turtlebot_model as tb3

    for k in range(N):
        az = 60 + 22 * s_(2 * pi * k / N)
        v = ([2.35, 0.15, 0.45], 9.2, az, -36 + 4 * c_(2 * pi * k / N))
        P = Cam(*v, 28, S, S)
        a = np.zeros((S, S, 3), np.uint8)
        a[:] = DKB
        im = splat(a, P, pts, val, 4.4)
        im = (im * VG + np.array(DKB, np.float32) * (1 - VG)).astype(np.uint8)
        c = from_arr(im)
        q = P((0, 0, 0.1))
        c.circ(*q, 15, fill=WHITE)
        c.circ(*q, 7, fill=INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide17_topic2_opener.gif', 12, 64, dither='none')

# FIGURE A3_part1_slide05_topic1_opener.gif
#        A3, part 1, "Eyes closed, where is your hand?" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_title_picture_and_opener_animations.py t1
if do('t1'):
    sp = go2spec()
    bb = [b for b in sp.bodies if b.name == 'base'][0]
    axes(sp, bb, 0.34, r=0.0085, pos=(0, 0, 0.02), alpha=1.0)
    R = Robot(spec=sp, w=800, h=800, ss=2, key=0, fovy=28, amb=0.5)
    R.view([0, 0, 0.30], 2.15, 128, -14)
    q0 = R.d.qpos.copy()
    m, d = R.m, R.d
    fr = []
    N = 90
    feet = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, n) for n in ('FL', 'FR', 'RL', 'RR')]
    mujoco.mj_forward(m, d)
    f0 = [d.geom_xpos[i].copy() for i in feet]
    J = np.zeros((3, m.nv))
    for k in range(N):
        u = 2 * pi * k / N
        d.qpos[:] = q0
        d.qpos[2] = q0[2] + 0.02 * s_(2 * u)
        d.qpos[3:7] = quat(rz(0.16 * s_(u)) @ ry(0.20 * s_(u + 1)) @ rx(0.24 * c_(u)))
        for _ in range(12):
            mujoco.mj_forward(m, d)
            for i, (gi, t) in enumerate(zip(feet, f0)):
                mujoco.mj_jacGeom(m, d, J, None, gi)
                ja = [
                    m.jnt_dofadr[j]
                    for j in range(1, 13)
                    if m.jnt_bodyid[j] in (lambda b: [b, m.body_parentid[b], m.body_parentid[m.body_parentid[b]]])(m.geom_bodyid[gi])
                ]
                Ja = J[:, ja]
                dq = np.linalg.lstsq(Ja, t - d.geom_xpos[gi], rcond=None)[0]
                d.qpos[[x + 1 for x in ja]] += dq
        fr.append(over(R.frame(), DKB))
    write_gif(fr, GIF + 'A3_part1_slide05_topic1_opener.gif', 18, 128)
    R.r.close()

# FIGURE A3_part1_slide34_topic7_opener.gif
#        A3, part 1, "What does the hand know that the eye does not?" | topic A3.7 Touch and beyond
#        only this one: python3 A3/A3_part1_title_picture_and_opener_animations.py t7
if do('t7'):
    sp = mujoco.MjSpec.from_file(MEN + 'shadow_hand/right_hand.xml')
    g(sp.worldbody, SP, [0.0235, 0, 0], (0.33, -0.02, 0.08), (0.95, 0.66, 0.23, 1)).name = 'ball'
    R = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    m, d = R.m, R.d
    print([mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, i) for i in range(m.njnt)])
    print(d.xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'rh_palm')], d.xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'rh_mfdistal')])
    np.save('/tmp/robotics/A3/sh.npy', [0])
    J = lambda n: m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, 'rh_' + n)]
    pal = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'rh_palm')
    bg_ = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, 'ball')
    fr = []
    N = 80
    tips = {
        f: [i for i in range(m.ngeom) if m.geom_bodyid[i] == mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f'rh_{f}distal') and m.geom_group[i] <= 2]
        for f in ('th', 'ff', 'mf', 'rf', 'lf')
    }

    def pose(k):
        for i, f in enumerate(('FF', 'MF', 'RF', 'LF')):
            d.qpos[J(f + 'J3')] = 0.25 + 0.80 * k
            d.qpos[J(f + 'J2')] = 0.15 + 0.85 * k
            d.qpos[J(f + 'J1')] = 0.1 + 0.55 * k
        d.qpos[J('THJ5')] = 0.15 * k
        d.qpos[J('THJ4')] = 1.0 + 0.15 * k
        d.qpos[J('THJ2')] = 0.05 + 0.25 * k
        d.qpos[J('THJ1')] = 0.1 + 0.55 * k
        mujoco.mj_forward(m, d)

    for i in range(m.nmat):
        if m.mat_rgba[i, :3].max() < 0.4:
            m.mat_rgba[i, :3] = (0.42, 0.48, 0.55)
    pose(1)
    ps = {f: d.geom_xpos[tips[f][0]].copy() for f in tips}
    mid = np.mean([ps['ff'], ps['mf'], ps['th']], 0)
    m.geom_pos[bg_] = mid + np.array([-0.004, 0.004, -0.003])
    m.geom_group[bg_] = 1
    m.geom_matid[bg_] = -1
    m.geom_rgba[bg_] = (0.95, 0.66, 0.23, 1)
    for f in tips:
        for i in tips[f]:
            m.geom_matid[i] = -1
    look = mid + np.array([-0.03, 0, -0.02])
    R.view(look, 0.56, 142, -22)
    N = 84
    for k in range(N):
        u = k / N
        z = ease(u / 0.28) * (1 - ease((u - 0.72) / 0.26))
        pose(0.35 + 0.65 * z)
        for f in tips:
            t = max(0, (z - 0.93) / 0.07) if f != 'lf' else 0
            for i in tips[f]:
                m.geom_rgba[i] = (0.42 + 0.47 * t, 0.48 - 0.14 * t, 0.55 - 0.37 * t, 1)
        fr.append(over(R.frame(), DKB))
    fr = fr[36:] + fr[:36]
    write_gif(fr, GIF + 'A3_part1_slide34_topic7_opener.gif', 18, 128)
    cv2.imwrite('/tmp/robotics/A3/h2.jpg', np.hstack([fr[0], fr[45]])[..., ::-1])
