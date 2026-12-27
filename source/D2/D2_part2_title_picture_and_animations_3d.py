import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os, math

os.environ.setdefault('MUJOCO_GL', 'egl')
import mujoco, cv2, numpy as np
from mjr import Robot, save, over, MEN
from canvas2d import *
from gif import write_gif

do = do_(sys.argv[1:])
DK = np.array(DKB, float)
if do('test'):
    R = Robot('robotstudio_so101/so101.xml', w=500, h=500, ss=1, fovy=28)
    m = R.m
    print([mujoco.mj_id2name(m, 3, i) for i in range(m.njnt)], m.jnt_range.round(2).tolist())
    im = []
    for q in ([0, 0, 0, 0, 0, 0], [0.3, -0.6, 0.6, 0.8, 0, 0.8]):
        R.d.qpos[:] = q
        R.view([0.1, 0, 0.12], 1.1, 140, -15)
        im.append(over(R.frame(), DK))
    R = Robot('aloha/aloha.xml', w=1000, h=500, ss=1, fovy=28, key=0)
    R.view([0, 0, 0.25], 2.4, 90, -18)
    im.append(over(R.frame(), DK))
    cv2.imwrite('/tmp/robotics/D2/t3.jpg', np.hstack(im)[..., ::-1])


def paint(sp, f):
    for m in sp.materials:
        m.rgba = f(np.array(m.rgba))
    for m in sp.materials:
        m.specular = 0.3
        m.shininess = 0.4


def so(col):
    sp = mujoco.MjSpec.from_file(MEN + 'robotstudio_so101/so101.xml')
    paint(sp, lambda c: (0.16, 0.20, 0.24, 1) if c[:3].max() < 0.3 else (*col, 1))
    return sp


# FIGURE D2_part2_topic5_opener.gif
#        D2, part 2 "Collecting examples" | topic D2.5 Collecting examples
#        only this one: python3 D2/D2_part2_title_picture_and_animations_3d.py o3
if do('o3'):
    S = 760
    a = np.linspace(0, 2 * pi, 60, endpoint=False)
    q = lambda t: [0.55 * s_(t), -0.35 + 0.45 * c_(t), 0.25 - 0.45 * c_(t), 0.75 + 0.1 * s_(2 * t), 0.2 * s_(t), 0.55 + 0.55 * c_(2 * t)]
    RL = Robot(spec=so((0.06, 0.60, 0.62)), w=S, h=430, ss=2, fovy=22, amb=0.5)
    RF = Robot(spec=so((0.91, 0.40, 0.22)), w=S, h=430, ss=2, fovy=22, amb=0.5)
    fr = []
    for t in a:
        c = Cv(S, S, tuple(DK / 255))
        im = c.arr()
        for R, y, d in ((RL, -10, 0.0), (RF, 330, 0.18)):
            R.d.qpos[:] = q(t - d)
            R.view([0.16, 0, 0.148], 1.12, 128, -14)
            im[max(0, y) : y + 430] = (
                over(R.frame(), im[max(0, y) : y + 430].astype(np.float32) if y >= 0 else im[0 : y + 430].astype(np.float32))
                if y >= 0
                else over(R.frame()[-y:], im[0 : y + 430].astype(np.float32))
            )
        c = from_arr(im)
        c.text(36, 44, 'the hand of a person moves this one', 27, (0.62, 0.86, 0.87))
        c.text(36, 392, 'this one copies it, and is recorded', 27, (0.97, 0.72, 0.60))
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part2_topic5_opener.gif', 14, 80)
    cv2.imwrite('/tmp/robotics/D2/t1.jpg', fr[8][..., ::-1])

# FIGURE D2_part2_title_picture.jpg
#        D2, part 2 "Learning by watching" | Title picture
#        only this one: python3 D2/D2_part2_title_picture_and_animations_3d.py hero2
if do('hero2'):
    W, H = 2000, 1125
    sp = mujoco.MjSpec.from_file(MEN + 'aloha/aloha.xml')
    paint(sp, lambda c: (0.80, 0.84, 0.87, 1))
    for g in sp.geoms:
        if g.contype == 0 or g.group == 2:
            g.rgba = (0.80, 0.84, 0.87, 1)
    w = sp.worldbody
    BX = mujoco.mjtGeom.mjGEOM_BOX
    CY = mujoco.mjtGeom.mjGEOM_CYLINDER

    def G(t, sz, p, col):
        g = w.add_geom(type=t, size=sz, pos=p, rgba=col)
        g.group = 2

    G(BX, [0.60, 0.36, 0.02], (0, -0.02, -0.021), (0.30, 0.39, 0.46, 1))
    G(CY, [0.036, 0.05, 0], (-0.0, -0.0, 0.052), (0.95, 0.66, 0.23, 1))
    G(CY, [0.031, 0.0505, 0], (0, 0, 0.0530), (0.35, 0.22, 0.12, 1))
    G(BX, [0.028, 0.028, 0.028], (0.17, -0.13, 0.029), (0.36, 0.32, 0.72, 1))
    G(BX, [0.028, 0.028, 0.028], (0.24, -0.09, 0.029), (0.05, 0.56, 0.57, 1))
    G(BX, [0.028, 0.028, 0.028], (-0.20, -0.14, 0.029), (0.89, 0.34, 0.18, 1))
    w_, h_ = 1500, 1125
    R = Robot(spec=sp, w=w_, h=h_, ss=2, fovy=30, amb=0.42, key=0)
    m = R.m
    for i in range(m.ngeom):
        n = mujoco.mj_id2name(m, 1, m.geom_bodyid[i]) or ''
        if any(k in n for k in ('gripper', 'finger')):
            m.geom_rgba[i] = (0.89, 0.34, 0.18, 1)
            m.geom_matid[i] = -1
        elif n and n != 'world':
            m.geom_matid[i] = -1
            m.geom_rgba[i] = (0.78, 0.83, 0.87, 1) if 'left' in n else (0.78, 0.83, 0.87, 1)
    R.d.qpos[:] = [0, -0.42, 0.92, 0, 0.12, 0, 0.025, 0.025, 0, -0.42, 0.92, 0, 0.12, 0, 0.025, 0.025]
    R.view([0, -0.02, 0.10], 2.85, 108, -19)
    F = R.frame().astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx = 1380
    dd = np.clip(1 - np.hypot((xx - cx) / 1150, (yy - 600) / 760), 0, 1)[..., None]
    bg = np.array([15, 23, 31.0]) + (np.array([50, 68, 84.0]) - np.array([15, 23, 31.0])) * dd
    ox = W - w_ + 205
    a = F[..., 3:] / 255
    ww = W - ox
    bg[:, ox:] = bg[:, ox:] * (1 - a[:, :ww]) + F[:, :ww, :3] * a[:, :ww]
    o = np.clip(bg, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'D2_part2_title_picture.jpg', o[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/D2/t2.jpg', cv2.resize(o[..., ::-1], (1000, 562)))
