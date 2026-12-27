import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import sys
from canvas2d import *
import trimesh

BX, CY, SP, EL = GT.mjGEOM_BOX, GT.mjGEOM_CYLINDER, GT.mjGEOM_SPHERE, GT.mjGEOM_ELLIPSOID
WOOD = (0.75, 0.45, 0.22, 1)
DARK = (0.16, 0.20, 0.25, 1)
SEAT = (0.05, 0.54, 0.56, 1)
WL = (0.90, 0.91, 0.90, 1)
FL = (0.62, 0.60, 0.56, 1)
GLS = (0.6, 0.85, 0.9, 0.25)


def chair(b, x, y, a, col=SEAT):
    q = quat(rz(a))
    f = b.add_frame(pos=(x, y, 0), quat=q)
    L = [g(b, BX, [0.21, 0.21, 0.02], (0, 0, 0.45), col), g(b, BX, [0.015, 0.21, 0.22], (-0.20, 0, 0.70), col)] + [
        g(b, CY, [0.014, 0.225, 0], (sx * 0.18, sy * 0.18, 0.225), DARK) for sx in (-1, 1) for sy in (-1, 1)
    ]
    for e in L:
        e.set_frame(f)


def table(b, x, y, a=0, sz=(0.60, 0.40), h=0.74):
    f = b.add_frame(pos=(x, y, 0), quat=quat(rz(a)))
    for e in [g(b, BX, [sz[0], sz[1], 0.018], (0, 0, h), WOOD)] + [
        g(b, BX, [0.025, 0.025, h / 2 - 0.01], (sx * (sz[0] - 0.05), sy * (sz[1] - 0.05), h / 2 - 0.01), (0.55, 0.33, 0.16, 1))
        for sx in (-1, 1)
        for sy in (-1, 1)
    ]:
        e.set_frame(f)


def room(sp, glass=True, front=True):
    """6 x 5 m room, robot at the origin looking along +x"""
    b = sp.worldbody
    g(b, BX, [3.1, 2.6, 0.02], (2.0, 0, -0.02), FL)
    for i in range(7):
        for j in range(6):
            if (i + j) % 2:
                g(b, BX, [0.43, 0.43, 0.001], (-0.7 + 0.9 * i, -2.2 + 0.88 * j, 0.0008), (0.55, 0.53, 0.50, 1))
    g(b, BX, [0.05, 2.6, 1.25], (5.05, 0, 1.25), WL)
    g(b, BX, [3.1, 0.05, 1.25], (2.0, 2.62, 1.25), (0.86, 0.88, 0.87, 1))
    if front:
        g(b, BX, [3.1, 0.05, 1.25], (2.0, -2.62, 1.25), (0.86, 0.88, 0.87, 1))
        g(b, BX, [0.05, 2.6, 1.25], (-1.05, 0, 1.25), WL)
    table(b, 2.9, 0.85, 0.12)
    chair(b, 2.25, 0.75, 0.2)
    chair(b, 2.95, 1.62, -1.5, (0.89, 0.34, 0.18, 1))
    g(b, BX, [0.22, 0.55, 0.75], (4.55, -1.5, 0.75), (0.33, 0.37, 0.42, 1))
    [g(b, BX, [0.18, 0.50, 0.012], (4.42, -1.5, 0.35 + 0.35 * k), WOOD) for k in range(3)]
    g(b, BX, [0.19, 0.17, 0.16], (1.85, -0.75, 0.16), (0.95, 0.66, 0.23, 1), quat(rz(0.5)))
    g(b, BX, [0.12, 0.12, 0.12], (1.90, -0.72, 0.44), (0.36, 0.32, 0.72, 1), quat(rz(0.9)))
    g(b, CY, [0.13, 0.14, 0], (4.35, 0.15, 0.14), (0.62, 0.30, 0.20, 1))
    [
        g(b, EL, [0.09, 0.05, 0.24], (4.35 + 0.12 * c_(t), 0.15 + 0.12 * s_(t), 0.55), (0.18, 0.50, 0.30, 1), quat(rz(t) @ ry(0.45)))
        for t in np.linspace(0, 2 * pi, 8)[:-1]
    ]
    g(b, CY, [0.04, 0.045, 0], (2.75, 0.80, 0.80), (0.93, 0.94, 0.95, 1))
    if glass:
        g(b, BX, [0.008, 0.62, 0.95], (3.5, -1.05, 0.95), GLS)
        g(b, BX, [0.02, 0.02, 0.95], (3.5, -0.43, 0.95), DARK)


class Room:
    def __init__(s, w, h, fovy, spec=None, glass=True, amb=0.55, ss=2, front=True):
        sp = spec or mujoco.MjSpec()
        room(sp, glass, front)
        s.sp = sp
        sp.visual.map.znear = 0.02
        sp.visual.map.zfar = 60
        s.R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=amb)
        s.m, s.d = s.R.m, s.R.d
        s.w, s.h, s.ss, s.fovy = w, h, ss, fovy

    def look(s, eye, tgt):
        v = np.array(tgt, float) - eye
        D = np.linalg.norm(v)
        s.R.view(tgt, D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)))
        s.P = Cam(tgt, D, math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2] / D)), s.fovy, s.w, s.h)
        return s

    def rgb(s, bg=(200, 215, 225)):
        return over(s.R.frame(), bg)

    def depth(s):
        r = s.R.r
        r.enable_depth_rendering()
        r.update_scene(s.d, s.R.cam, s.R.opt)
        z = r.render().copy()
        r.disable_depth_rendering()
        return z


def rays(m, d, o, dirs, skip_glass=True, rmax=30.0):
    """distance along unit directions; transparent geoms are ignored when skip_glass"""
    n = len(dirs)
    dist = np.full(n, -1.0)
    gid = np.full(n, -1, np.int32)
    gg = np.array([1, 1, 1, 0, 0, 0], np.uint8)
    if skip_glass:
        old = m.geom_group.copy()
        m.geom_group[m.geom_rgba[:, 3] < 0.5] = 4
    o = np.asarray(o, float)
    for i, v in enumerate(dirs):
        gi = np.zeros(1, np.int32)
        dist[i] = mujoco.mj_ray(m, d, o, np.asarray(v, float), gg, 1, -1, gi) if True else 0
        gid[i] = gi[0]
    if skip_glass:
        m.geom_group[:] = old
    dist[(dist < 0) | (dist > rmax)] = np.nan
    return dist, gid
