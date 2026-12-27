"""MuJoCo pictures of deck 1: half dog, terrain, Go2 cut-out, hero"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os

os.environ.setdefault('MUJOCO_GL', 'egl')
import mujoco, pickle, cv2, numpy as np, math
from mjr import Robot, save, over, MEN
from cv import *
from canvas2d import *
from gif import write_gif

do = do_(sys.argv[1:])
DK = np.array(DKB, float)
PI = math.pi
lerp_ = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))
if do('dogsim'):
    import D2_part1_half_dog_learns_to_walk as dog

    o = {}
    for sd in (1, 2):
        snap, h = pickle.load(open(f'D2/intermediate/dog{sd}.pkl', 'rb'))
        print(sd, [(q[0], round(q[1] / 60), round(q[3], 1), round(q[4], 2)) for q in h])
    snap, h = pickle.load(open('D2/intermediate/dog1.pkl', 'rb'))
    for it in sorted(snap):
        L = []
        r = dog.roll(snap[it], np.random.default_rng(901), T=200, log=L)
        o[it] = (np.array(L), r[2], r[1])
    pickle.dump((o, h), open('D2/intermediate/dogsim.pkl', 'wb'))
    print({k: (v[2], round(v[1], 2)) for k, v in o.items()})


def spec(dark=False):
    import D2_part1_half_dog_learns_to_walk as dog

    sp = mujoco.MjSpec.from_string(
        dog.XML % (''.join(dog.leg(*l) for l in dog.LEGS), ''.join(f'<motor joint="{n}{j}" gear="24"/>' for n, _, _ in dog.LEGS for j in 'hk'))
    )
    for g in sp.geoms:
        n = g.name
        g.rgba = (0.20, 0.26, 0.32, 1)
        if n == 'floor':
            g.group = 5
        if n == 'trunk':
            g.rgba = (0.89, 0.34, 0.18, 1)
        if n == 'head':
            g.rgba = (0.93, 0.94, 0.95, 1) if dark else (0.13, 0.19, 0.24, 1)
        if n[:2] in ('fl', 'bl'):
            g.rgba = (0.32, 0.40, 0.47, 1)
        if n[:2] in ('fr', 'br'):
            g.rgba = (0.80, 0.85, 0.88, 1) if dark else (0.13, 0.19, 0.24, 1)
        if n[2:] == 'f':
            g.rgba = (0.95, 0.66, 0.23, 1)
    return sp


def frame(R, q, x):
    R.d.qpos[:] = q
    R.view([x, 0, 0.02], 4.6, 90, -3)
    return R.frame()


# FIGURE D2_part1_topic2_dog.gif
#        D2, part 1 "We tried it: half a dog in two hours" | topic D2.2 Learning to walk
#        only this one: python3 D2/D2_part1_title_picture_and_animations_3d.py dog
if do('dog'):
    o, h = pickle.load(open('D2/intermediate/dogsim.pkl', 'rb'))
    its = [1, 45, 55, 100]
    w, hh = 970, 146
    sc = w / 5.7
    dist = 4.6
    fov = 2 * math.degrees(math.atan(hh / sc / 2 / dist))
    R = Robot(spec=spec(), w=w, h=hh, ss=2, fovy=fov, amb=0.5)
    fr = []
    gy = 116
    zc = (gy - hh / 2) / sc
    xc = 2.24
    pr = {q[0]: q[1] / 60 for q in h}
    for k in range(0, 200, 2):
        c = np.full((4 * 156 - 10, 1240, 3), 255, np.uint8)
        for j, it in enumerate(its):
            L = o[it][0]
            q = L[min(k, len(L) - 1)]
            c[j * 156 : j * 156 + hh] = (241, 244, 246)
            R.d.qpos[:] = q
            R.view([xc, 0, zc], dist, 90, 0)
            c[j * 156 : j * 156 + hh, 270:] = over(R.frame(), np.full((hh, w, 3), (241, 244, 246), np.uint8))
        d = from_arr(c)
        for j, it in enumerate(its):
            L = o[it][0]
            q = L[min(k, len(L) - 1)]
            y = j * 156
            d.line([(280, y + gy + 2), (1230, y + gy + 2)], GRY, 4)
            for m in range(0, 5):
                xx = 270 + w / 2 + (m - xc) * sc
                d.line([(xx, y + gy + 2), (xx, y + gy + 12)], GRY, 3)
                d.text(xx + 8, y + gy + 26, f'{m} m', 24, GRY)
            d.text(20, y + 42, f'{pr[it]:.0f} minutes', 32, INK, True)
            d.text(20, y + 72, 'of practice', 26, GRY)
            d.text(20, y + 122, f'{abs(q[0]):.1f} m', 40, GRN if q[0] > 1 else GRY, True)
        fr.append(d.arr())
    write_gif(fr, GIF + 'D2_part1_topic2_dog.gif', 20, 96, hold_last=12)

# FIGURE D2_part1_topic2_terrain.png
#        D2, part 1 "A school with levels" | topic D2.2 Learning to walk
#        only this one: python3 D2/D2_part1_title_picture_and_animations_3d.py terrain
if do('terrain'):
    W, Hh = 1240, 620
    out = np.full((Hh, W, 3), 255, np.uint8)
    T = [('First', 'flat ground'), ('Then', 'slopes'), ('Later', 'low stairs, 10 cm'), ('At the end', 'high stairs, 20 cm')]
    for i in range(4):
        sp = mujoco.MjSpec.from_file(MEN + 'unitree_go2/go2.xml')
        wb = sp.worldbody
        BX = mujoco.mjtGeom.mjGEOM_BOX
        C = (0.72, 0.77, 0.81, 1)
        C2 = (0.60, 0.66, 0.71, 1)

        def bx(sz, p, col, q=None):
            g = wb.add_geom(type=BX, size=sz, pos=p, rgba=col)
            if q is not None:
                g.quat = q

        pit = 0
        z = 0.30
        x = 0.0
        if i == 0:
            bx([1.6, 0.6, 0.05], (0.001, 0, -0.05), C)
        if i == 1:
            a = -math.radians(15)
            bx([1.7, 0.6, 0.05], (0.001, 0, 0), C, [math.cos(a / 2), 0, math.sin(a / 2), 0])
            pit = a
            z = 0.05 / math.cos(a) + 0.30 * math.cos(a)
            x = -0.30 * math.sin(-a)
        if i > 1:
            st = 0.10 if i == 2 else 0.20
            tr = 0.30
            for k in range(-5, 6):
                bx([tr / 2, 0.6, 0.6], (k * tr + 0.001, 0, -0.6 + st * k), C if k % 2 else C2)
            pit = -math.atan2(st, tr) * 0.92
            z = 0.32 + st * 0.35
            x = -0.02
        R = Robot(spec=sp, w=610, h=302, ss=2, fovy=30, amb=0.5)
        R.d.qpos[:] = 0
        R.d.qpos[:7] = [x, 0, z, math.cos(pit / 2), 0, math.sin(pit / 2), 0]
        R.d.qpos[7:] = np.array([0, 0.9, -1.8] * 4)
        if i > 1:
            up = -pit
            R.d.qpos[7:] = np.array([0, 0.9 + up * 0.55, -2.0] * 2 + [0, 0.9 + up * 0.75, -1.55] * 2)
        elif i == 1:
            R.d.qpos[7:] = np.array([0, 0.9 + 0.2, -1.95] * 2 + [0, 0.9 + 0.2, -1.6] * 2)
        R.view([0, 0, 0.12], 3.0, 118, -14)
        im = over(R.frame(), np.full((302, 610, 3), (241, 244, 246), np.uint8))
        X = (i % 2) * 630
        Y = (i // 2) * 318
        out[Y : Y + 302, X : X + 610] = im
        R.r.close()
    c = from_arr(out)
    for i in range(4):
        X = (i % 2) * 630
        Y = (i // 2) * 318
        c.text(X + 22, Y + 42, T[i][0], 34, INK, True)
        c.text(X + 22, Y + 76, T[i][1], 28, GRY)
    cv2.imwrite(AS + 'D2_part1_topic2_terrain.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic2_go2.png
#        D2, part 1 "What the dog feels, and what it decides" | topic D2.2 Learning to walk
#        only this one: python3 D2/D2_part1_title_picture_and_animations_3d.py go2
if do('go2'):
    R = Robot('unitree_go2/go2.xml', w=1100, h=800, ss=2, fovy=24, amb=0.5)
    R.d.qpos[:] = 0
    R.d.qpos[:7] = [0, 0, 0.30, 1, 0, 0, 0]
    R.d.qpos[7:] = [0.02, 0.75, -1.55, 0.02, 1.05, -1.95, 0.02, 1.05, -1.95, 0.02, 0.75, -1.55]
    R.view([0, 0, 0.17], 2.05, 128, -12)
    a = trim(R.frame())
    print(a.shape)
    save(a, AS + 'D2_part1_topic2_go2.png')

# FIGURE D2_part1_title_picture.jpg
#        D2, part 1 "Learning by trying" | Title picture
#        only this one: python3 D2/D2_part1_title_picture_and_animations_3d.py hero
if do('hero'):
    from D2_shared_drawing_helpers import life, QQ

    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = 1420, 560
    dd = np.clip(1 - np.hypot((xx - cx) / 1150, (yy - 600) / 760), 0, 1)[..., None]
    bg = np.array([15, 23, 31.0]) + (np.array([50, 68, 84.0]) - np.array([15, 23, 31.0])) * dd
    XM = '''<mujoco><worldbody><geom name="post" type="box" size=".035 .02 .33" pos="-.0 .06 -.33" rgba=".45 .52 .58 1"/><geom name="foot" type="box" size=".22 .12 .012" pos="0 .03 -.66" rgba=".45 .52 .58 1"/><geom name="mot" type="cylinder" size=".055 .035" pos="0 .035 0" euler="90 0 0" rgba=".80 .85 .88 1"/><body name="l"><joint name="j" axis="0 -1 0"/><geom type="capsule" fromto="0 -.02 0 .36 -.02 0" size=".019" rgba=".89 .34 .18 1"/><geom type="cylinder" size=".04 .02" euler="90 0 0" pos="0 -.02 0" rgba=".89 .34 .18 1"/><geom type="box" size=".055 .05 .055" pos=".41 -.02 0" rgba=".95 .66 .23 1"/></body></worldbody></mujoco>'''
    w, h = 1500, 1125
    ox = cx - w // 2
    R = Robot(spec=mujoco.MjSpec.from_string(XM), w=w, h=h, ss=2, fovy=20, amb=0.45)
    D = 3.6
    el = -6
    az = 78
    R.view([0, 0, -0.06], D, az, el)
    L = life(QQ[-1], 60, sub=1)
    f = h / 2 / math.tan(math.radians(10))
    A, El = math.radians(az), math.radians(el)
    fw = np.array([math.cos(El) * math.cos(A), math.cos(El) * math.sin(A), math.sin(El)])
    rt = np.array([math.sin(A), -math.cos(A), 0])
    up = np.cross(rt, fw)
    eye = np.array([0, 0, -0.06]) - D * fw
    pr = lambda p: ((lambda d: (ox + w / 2 + f * (d @ rt) / (d @ fw), H / 2 - f * (d @ up) / (d @ fw)))(np.array(p) - eye))
    a = L[:, 0]
    e = int(np.argmax(np.sin(a) > 0.995))
    tip = [pr((0.41 * math.cos(q), -0.02, 0.41 * math.sin(q))) for q in a[: e + 1]]
    g1 = Cv(W, H, (0, 0, 0))
    for i in range(len(tip) - 1):
        t = i / len(tip)
        g1.line([tip[i], tip[i + 1]], lerp_((0.36, 0.32, 0.72), (1.0, 0.72, 0.30), t), 13 + 10 * t)
    tr = g1.arr().astype(np.float32)
    gl = cv2.GaussianBlur(tr, (0, 0), 16) * 1.1 + cv2.GaussianBlur(tr, (0, 0), 55) * 1.3
    for n, k in enumerate(np.unique(np.linspace(0, e - 14, 16).astype(int))):
        R.d.qpos[:] = a[k]
        F = R.frame().astype(np.float32)
        al = F[..., 3:] / 255 * (0.13 + 0.012 * n)
        bg[:, max(0, ox) : ox + w] = bg[:, ox : ox + w] * (1 - al[:, : W - ox]) + F[:, : W - ox, :3] * al[:, : W - ox]
    bg = 255 - (255 - np.clip(bg, 0, 255)) * (1 - np.clip(gl, 0, 255) / 255 * 0.75)
    m = np.clip(tr.max(-1, keepdims=True) / 255, 0, 1)
    bg = bg * (1 - m * 0.9) + (tr * 0.55 + 255 * 0.45 * m) * m * 0.9
    R.d.qpos[:] = PI / 2
    F = R.frame().astype(np.float32)
    al = F[..., 3:] / 255
    bg[:, ox : ox + w] = bg[:, ox : ox + w] * (1 - al[:, : W - ox]) + F[:, : W - ox, :3] * al[:, : W - ox]
    o = np.clip(bg, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'D2_part1_title_picture.jpg', o[..., ::-1], [1, 93])

# FIGURE D2_part1_topic2_opener.gif
#        D2, part 1 "Learning to walk" | topic D2.2 Learning to walk
#        only this one: python3 D2/D2_part1_title_picture_and_animations_3d.py o2
if do('o2'):
    o, h = pickle.load(open('D2/intermediate/dogsim.pkl', 'rb'))
    L = o[max(o)][0]
    S = 760
    R = Robot(spec=spec(True), w=S, h=S, ss=2, fovy=11, amb=0.5)
    fr = []
    P = 25
    k0 = 100
    K = range(k0, k0 + 2 * P)
    x0 = L[k0, 0]
    v = (L[k0 + 2 * P, 0] - x0) / (2 * P)
    for i, k in enumerate(K):
        q = L[k].copy()
        x = x0 + v * i
        R.d.qpos[:] = q
        R.view([x + 0.03, 0, -0.14 + 0.31], 5.2, 62, -10)
        im = over(R.frame(), DK)
        d = from_arr(im)
        fr.append(d.arr())
    # floor marks that travel backwards (projected)
    out = []
    cam = lambda x, y, z: None
    f = S / 2 / math.tan(math.radians(5.5))
    az, el = math.radians(62), math.radians(-10)
    fw = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    rt = np.array([math.sin(az), -math.cos(az), 0])
    up = np.cross(rt, fw)
    for i, k in enumerate(K):
        look = np.array([x0 + v * i + 0.03, 0, 0.17])
        eye = look - 5.2 * fw
        pr = lambda p: ((lambda d: (S / 2 + f * (d @ rt) / (d @ fw), S / 2 - f * (d @ up) / (d @ fw)))(np.array(p) - eye))
        c = from_arr(np.full((S, S, 3), DK, np.uint8))
        st = v * 2 * P / 2
        for m in range(-6, 8):
            X = math.floor((x0 + v * i) / st) * st + m * st
            a, b = pr((X, -0.5, 0.0)), pr((X, 0.5, 0.0))
            c.line([a, b], (0.24, 0.32, 0.39), 4)
        for y in (-0.5, 0.5):
            c.line([pr((x0 + v * i - 1.6, y, 0)), pr((x0 + v * i + 1.6, y, 0))], (0.24, 0.32, 0.39), 4)
        R.d.qpos[:] = L[k]
        R.view(list(look), 5.2, 62, -10)
        out.append(over(R.frame(), c.arr()))
    write_gif(out, GIF + 'D2_part1_topic2_opener.gif', 25, 96)
