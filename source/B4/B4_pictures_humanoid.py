"""Pictures of lecture B4 with the humanoid G1 at a door: title picture, openers, stills.
.venv/bin/python B4/B4_pictures_humanoid.py [title opener4 opener6 still air]

The robot is the model unitree_g1 of MuJoCo Menagerie (BSD-3-Clause, HangZhou YuShu Technology). Its postures are calculated here:
feet, hand and centre of mass get a place, and least squares finds the joint angles. The pictures do not show what the real robot can do."""

import math
import sys

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B4']
import start  # noqa: E402,F401
from mjr import MEN, Robot, cv2, mujoco, np  # noqa: E402
from scipy.optimize import least_squares  # noqa: E402

which = sys.argv[1:]
HINGE, R, BAR = 0.45, 0.80, 0.06


def rz(a):
    return [math.cos(a / 2), 0, 0, math.sin(a / 2)]


def scene(angle, door=True, w=1400, h=1200, alpha=1.0, x0=0.0, dark=True, wall_right=1.0, fovy=28):
    """G1 and a door. The hinge stands at (x0, +0.45), the door opens towards +x by 'angle'."""
    sp = mujoco.MjSpec.from_file(MEN + 'unitree_g1/g1.xml')
    B = mujoco.mjtGeom.mjGEOM_BOX
    CY = mujoco.mjtGeom.mjGEOM_CYLINDER
    col = [0.45, 0.62, 0.72, alpha]
    wl = [0.30, 0.38, 0.45, 1] if dark else [0.80, 0.84, 0.87, 1]

    def g(b, t, size, pos, rgba, quat=(1, 0, 0, 0)):
        q = b.add_geom()
        q.type, q.size[: len(size)], q.pos, q.rgba, q.quat, q.contype, q.conaffinity, q.group = t, size, pos, rgba, quat, 0, 0, 2

    if door:
        b = sp.worldbody.add_body(name='door', pos=[x0, HINGE, 0], quat=rz(angle))
        g(b, B, [0.02, 0.45, 0.90], [0, -0.45, 0.91], col)
        g(b, CY, [0.014, 0.22], [-BAR, -R, 0.92], [0.95, 0.66, 0.23, 1])
        for z in (0.72, 1.12):
            g(b, B, [0.03, 0.010, 0.010], [-0.03, -R, z], [0.95, 0.66, 0.23, 1])
        w0 = sp.worldbody
        g(w0, B, [0.05, 0.03, 0.95], [x0, HINGE + 0.035, 0.95], wl)
        g(w0, B, [0.05, 0.03, 0.95], [x0, -HINGE - 0.035, 0.95], wl)
        g(w0, B, [0.05, 0.51, 0.03], [x0, 0, 1.87], wl)
    r = Robot(spec=sp, w=w, h=h, ss=2, amb=0.55, key=None, fovy=fovy)
    q = mujoco.MjSpec.from_file(MEN + 'unitree_g1/g1.xml').compile()
    r.d.qpos[: q.nq] = q.key_qpos[0]
    mujoco.mj_forward(r.m, r.d)
    return r


def pose(r, feet, hand=None, com=None, pitch=0.0, left_hand=None, height=None):
    """Joint angles for given places. feet: (left x, y, heel lift), (right ...). hand: place of the right hand."""
    m, d = r.m, r.d
    n = 36
    q0 = d.qpos[:n].copy()
    lo, hi = np.full(n - 7, -9.0), np.full(n - 7, 9.0)
    for j in range(1, 30):
        lo[j - 1], hi[j - 1] = m.jnt_range[j]
    mid = q0[7:].copy()
    bid = lambda s: mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, s)
    LF, RF = bid('left_ankle_roll_link'), bid('right_ankle_roll_link')
    LH, RH = bid('left_wrist_yaw_link'), bid('right_wrist_yaw_link')
    fz = d.xpos[LF][2]

    def put(v):
        d.qpos[0:3] = v[0:3]
        d.qpos[3:7] = [math.cos(v[3] / 2), 0, math.sin(v[3] / 2), 0]
        d.qpos[7:n] = v[4:]
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)

    def res(v):
        put(v)
        e = []
        for b, (fx, fy, up) in ((LF, feet[0]), (RF, feet[1])):
            e += list(30 * (d.xpos[b] - [fx, fy, fz + 0.09 * math.sin(up)]))
            M = d.xmat[b].reshape(3, 3)
            e += list(6 * (M[:, 0] - [math.cos(up), 0, -math.sin(up)])) + [6 * M[2, 1]]
        for b, h in ((RH, hand), (LH, left_hand)):
            if h is not None:
                tip = d.xpos[b] + d.xmat[b].reshape(3, 3) @ [0.09, 0, 0]
                e += list(25 * (tip - h))
        if com is not None:
            e += [20 * (d.subtree_com[1][0] - com)]
        if height is not None:
            e += [10 * (v[2] - height)]
        e += [4 * (v[3] - pitch)] + list(0.35 * (v[4:] - mid))
        return np.array(e)

    v0 = np.concatenate([[(feet[0][0] + feet[1][0]) / 2, 0, q0[2] - 0.03, pitch], np.clip(mid, lo + 0.01, hi - 0.01)])
    s = least_squares(res, v0, bounds=(np.concatenate([[-3, -1, 0.3, -1], lo]), np.concatenate([[3, 1, 1.2, 1], hi])), max_nfev=120)
    put(s.x)
    mujoco.mj_forward(m, d)
    if hand is not None:
        tip = d.xpos[RH] + d.xmat[RH].reshape(3, 3) @ [0.09, 0, 0]
        print('   hand is off by %.1f cm, centre of mass x = %.2f' % (100 * np.linalg.norm(tip - hand), d.subtree_com[1][0]))
    return r


def bar(a, x0=0.0):
    return np.array([x0 + R * math.sin(a) - BAR * math.cos(a), HINGE - R * math.cos(a) - BAR * math.sin(a), 0.92])


def dark(W, H, cx, cy):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    k = np.clip(1 - np.hypot((xx - cx) / 1150, (yy - cy) / 760), 0, 1)[..., None]
    return np.array([19, 29, 39.0]) + np.array([25, 31, 35.0]) * k


def lay(bg, im, x0, y0):
    h, w = im.shape[:2]
    X1, Y1 = min(bg.shape[1], x0 + w), min(bg.shape[0], y0 + h)
    p = im[: Y1 - y0, : X1 - x0].astype(np.float32)
    a = p[..., 3:] / 255
    bg[y0:Y1, x0:X1] = bg[y0:Y1, x0:X1] * (1 - a) + p[..., :3] * a


def write(im, name, q=93):
    fn = f'{ROOT}/pictures/{name}'
    cv2.imwrite(fn, np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, q])
    print(name, im.shape[1], 'x', im.shape[0])


def go(n):
    return not which or n in which


if go('title'):
    a = math.radians(38)
    r = scene(a, w=1200, h=1125, alpha=1.0)
    pose(r, ((-0.02, 0.10, 0), (-0.50, -0.14, 0.55)), hand=bar(a), com=-0.12, pitch=0.16, left_hand=[-0.12, 0.30, 0.86])
    r.view([0.0, 0.0, 0.86], 4.4, 128, -7)
    f = r.frame()
    bg = dark(2000, 1125, 1350, 560)
    # a soft light that comes through the opening
    glow = np.zeros((1125, 2000), np.float32)
    cv2.ellipse(glow, (1400, 1010), (430, 60), 0, 0, 360, 1, -1)
    glow = cv2.GaussianBlur(glow, (0, 0), 45)
    bg = bg + glow[..., None] * np.array([24, 30, 34.0])
    lay(bg, f, 800, 0)
    write(bg, 'B4_title_picture.jpg')

if go('opener4'):
    r = scene(0, door=False, w=1100, h=1100)
    pose(r, ((0.30, 0.10, 0), (-0.28, -0.12, 0.5)), com=0.05, pitch=0.12, left_hand=[0.05, 0.42, 0.92], hand=[0.12, -0.46, 0.95])
    r.view([0.0, 0, 0.66], 3.3, 125, -6)
    f = r.frame()
    cv2.imwrite(ROOT + '/pictures/B4_topic4_opener.png', cv2.cvtColor(f, cv2.COLOR_RGBA2BGRA))
    print('B4_topic4_opener.png')

if go('opener6'):
    a = math.radians(12)
    r = scene(a, w=1100, h=1100)
    pose(r, ((-0.22, 0.10, 0), (-0.55, -0.12, 0.35)), hand=bar(a), com=-0.32, pitch=0.12)
    r.view([-0.10, 0, 0.92], 4.3, 20, -8)
    f = r.frame()
    cv2.imwrite(ROOT + '/pictures/B4_topic6_opener.png', cv2.cvtColor(f, cv2.COLOR_RGBA2BGRA))
    print('B4_topic6_opener.png')

if go('still'):
    r = scene(0, door=False, w=700, h=1150, fovy=26)
    r.view([0, 0, 0.67], 3.25, 150, -6)
    f = r.frame()
    bg = np.full((1150, 700, 3), 255.0)
    lay(bg, f, 0, 0)
    write(bg, 'B4_topic6_g1.jpg')

if go('air'):
    # a jump: nothing to push against
    r = scene(0, door=False, w=1000, h=1000)
    pose(r, ((0.10, 0.12, 0.5), (-0.20, -0.12, 0.9)), com=0.0, pitch=0.10, left_hand=[0.10, 0.45, 1.05], hand=[0.15, -0.45, 1.05])
    r.d.qpos[2] += 0.25
    r.view([0, 0, 0.80], 3.6, 145, -5)
    f = r.frame()
    bg = np.full((1000, 1000, 3), 255.0)
    m = np.zeros((1000, 1000), np.float32)
    cv2.ellipse(m, (500, 905), (170, 24), 0, 0, 360, 1, -1)
    bg *= 1 - 0.35 * cv2.GaussianBlur(m, (0, 0), 14)[..., None]
    lay(bg, f, 0, 0)
    write(bg, 'B4_topic6_air.jpg')
