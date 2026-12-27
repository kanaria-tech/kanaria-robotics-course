"""The furnished room of A3 with textured walls and floor, so that features and networks have something to see. Saves its pictures: never render twice."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *


def spec(extra=None, glass=False, tex=True):
    sp = mujoco.MjSpec()
    room(sp, glass)
    if tex:
        r = np.random.default_rng(7)
        b = sp.worldbody

        def pic(name, y, z, w, h, cols, x=4.985, n=26):
            g(b, BX, [0.012, w / 2 + 0.03, h / 2 + 0.03], (x, y, z), (0.16, 0.20, 0.25, 1))
            g(b, BX, [0.012, w / 2, h / 2], (x - 0.006, y, z), cols[0])
            for i in range(n):
                a, q = r.uniform(0.03, 0.16, 2)
                yy = y + r.uniform(-w / 2 + a, w / 2 - a)
                zz = z + r.uniform(-h / 2 + q, h / 2 - q)
                g(b, BX, [0.012, a * 0.6, q * 0.6], (x - 0.010 - 0.0006 * i, yy, zz), cols[1 + i % (len(cols) - 1)])

        pic('p1', 0.95, 1.55, 1.3, 0.85, [(0.93, 0.90, 0.82, 1), (0.05, 0.54, 0.56, 1), (0.89, 0.34, 0.18, 1), (0.95, 0.66, 0.23, 1), (0.09, 0.13, 0.17, 1)])
        pic('p2', -0.35, 1.6, 0.7, 0.9, [(0.35, 0.32, 0.72, 1), (0.95, 0.95, 0.95, 1), (0.95, 0.66, 0.23, 1), (0.18, 0.62, 0.36, 1)])
        for i in range(140):
            a, q = r.uniform(0.02, 0.09, 2)
            g(
                b,
                BX,
                [a, q, 0.0006],
                (r.uniform(0.6, 4.6), r.uniform(-1.9, 2.3), 0.0025 + i * 1e-5),
                [(0.42, 0.40, 0.37, 1), (0.70, 0.68, 0.64, 1), (0.33, 0.40, 0.45, 1), (0.60, 0.42, 0.30, 1)][i % 4],
                quat(rz(r.uniform(0, 3))),
            )
    if extra:
        extra(sp)
    return sp


class R3:
    def __init__(s, w, h, fovy, ss=1, **k):
        sp = spec(**k)
        sp.visual.map.znear = 0.02
        sp.visual.map.zfar = 60
        s.R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=0.55)
        s.m, s.d = s.R.m, s.R.d
        s.w, s.h, s.fovy = w, h, fovy
        s.f = h / 2 / math.tan(math.radians(fovy / 2))
        mujoco.mj_forward(s.m, s.d)

    look = Room.look

    def pose(s, x, y, yaw, z=0.55, pitch=0):
        e = np.array([x, y, z])
        s.look(e, e + np.array([c_(yaw) * c_(pitch), s_(yaw) * c_(pitch), s_(pitch)]))
        return s

    def rgb(s, bg=(200, 215, 225)):
        return over(s.R.frame(), bg)

    def fast(s):
        """no cut-out: one render instead of two"""
        mujoco.mj_forward(s.m, s.d)
        s.R.r.update_scene(s.d, s.R.cam, s.R.opt)
        a = s.R.r.render().copy()
        a[(a == 0).all(-1)] = (200, 215, 225)
        return a

    def depth(s):
        r = s.R.r
        r.enable_depth_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        z = r.render().copy()
        r.disable_depth_rendering()
        return z

    def seg(s):
        r = s.R.r
        r.enable_segmentation_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        z = r.render()[..., 0].copy()
        r.disable_segmentation_rendering()
        return z


def wr(n, a):
    cv2.imwrite(AS + n, a[..., ::-1], [1, 93] if n.endswith('jpg') else [])


if __name__ == '__main__':
    q = R3(960, 600, 50, 2)
    q.look(np.array([0, 0, 0.62]), np.array([1.0, 0.02, 0.60]))
    a = q.rgb()
    cv2.imwrite('/tmp/robotics/C3/room.jpg', a[..., ::-1])
    q = R3(960, 600, 50, 2)
    q.look(np.array([0.9, -0.9, 1.25]), np.array([2.7, 0.75, 0.62]))
    a = q.rgb()
    cv2.imwrite('/tmp/robotics/C3/room2.jpg', a[..., ::-1])
