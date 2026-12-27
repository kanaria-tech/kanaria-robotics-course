"""Title picture of C7: the robot waiter with its full bowl and the many ways that it could take; one of them is chosen.

    .venv/bin/python C7/C7_title_picture.py"""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C7']
import start  # noqa: F401  goes to the main folder
from mjr import *

W, H = 2000, 1125
GT = mujoco.mjtGeom
INK_, ORA, AMB_, WH, DARK = (0.80, 0.85, 0.89, 1), (0.894, 0.341, 0.18, 1), (0.949, 0.663, 0.231, 1), (0.95, 0.96, 0.97, 1), (0.20, 0.25, 0.30, 1)
VIO, PALE = (0.56, 0.50, 0.95, 1), (0.46, 0.52, 0.66, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([19, 29, 39.0]), np.array([44, 60, 74.0])
d = np.clip(1 - np.hypot((xx - 1400) / 1150, (yy - 640) / 760), 0, 1)[..., None]
bg = c0 + (c1 - c0) * d

LOOK, FAR, SIDE, UP, FOV = [0.62, 0.86, 0.42], 4.35, 28, -21, 30


def picture(fill):
    sp = mujoco.MjSpec()
    b = sp.worldbody

    def geo(type_, size, pos, rgba, quat=(1, 0, 0, 0)):
        x = b.add_geom(type=type_, size=size, pos=pos, rgba=rgba, quat=quat)
        x.contype = x.conaffinity = 0
        x.mass = 0.01

    fill(geo)
    r = Robot(spec=sp, w=W, h=H, ss=2, fovy=FOV)
    r.view(LOOK, FAR, SIDE, UP)
    f = r.frame()
    r.r.close()
    return f


def robot(geo):
    side = (0.70710678, 0.70710678, 0, 0)
    geo(GT.mjGEOM_CYLINDER, [0.25, 0.075, 0], (0, 0, 0.135), DARK)
    geo(GT.mjGEOM_CYLINDER, [0.252, 0.012, 0], (0, 0, 0.165), ORA)
    for s in (-1, 1):
        geo(GT.mjGEOM_CYLINDER, [0.09, 0.022, 0], (0, s * 0.245, 0.09), ORA, side)
    geo(GT.mjGEOM_CYLINDER, [0.045, 0.25, 0], (-0.04, 0, 0.45), INK_)
    geo(GT.mjGEOM_CYLINDER, [0.22, 0.012, 0], (0, 0, 0.70), WH)
    for k in range(110):  # the bowl: rings of small balls, wide at the top
        a = 2 * math.pi * k / 110
        for j in range(15):
            q = j / 14
            rr = 0.080 + 0.065 * math.sqrt(q)
            geo(GT.mjGEOM_SPHERE, [0.011, 0, 0], (rr * math.cos(a), rr * math.sin(a), 0.722 + 0.100 * q), WH)
    geo(GT.mjGEOM_CYLINDER, [0.136, 0.004, 0], (0, 0, 0.808), AMB_)


def way(turn, bend, length, z=0.012, r=0.010):
    x = y = 0.0
    a, pts = turn, []
    for k in range(70):
        a += bend * (1 - k / 45) / 70
        x += length / 70 * math.cos(a)
        y += length / 70 * math.sin(a)
        if x * x + y * y > 0.31**2:
            pts.append((x, y, z))
    return pts


def tube(geo, pts, r, rgba, every=1):
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        if i % every == 0:
            m, v = [(a + b) / 2 for a, b in zip(p, q)], [b - a for a, b in zip(p, q)]
            n = math.dist(p, q)
            g = math.atan2(v[1], v[0]) / 2  # a rod along z, tipped to x, then turned
            s = 0.70710678
            geo(GT.mjGEOM_CAPSULE, [r, n / 2, 0], m, rgba, (s * math.cos(g), -s * math.sin(g), s * math.cos(g), s * math.sin(g)))


def others(geo):
    for i in range(13):
        t = (i - 6) / 6
        tube(geo, way(0.95 * t, 1.5 * t * (1 if i % 2 else -0.6), 2.5 - 0.5 * abs(t)), 0.007, PALE)


def chosen(geo):
    p = way(-0.42, 2.3, 3.2)
    tube(geo, p, 0.020, VIO)
    for k in range(8, len(p), 9):
        geo(GT.mjGEOM_SPHERE, [0.042, 0, 0], p[k], VIO)


def put(im, alpha=1.0):
    global bg
    p = im.astype(np.float32)
    a = p[..., 3:] / 255 * alpha
    bg = bg * (1 - a) + p[..., :3] * a


put(picture(others), 0.55)
put(picture(chosen))
im = picture(robot)
ys, xs = np.where(im[..., 3] > 8)
m = np.zeros((H, W), np.float32)
cv2.ellipse(m, (int((xs.min() + xs.max()) / 2), int(ys.max() - 38)), (int((xs.max() - xs.min()) * 0.62), 62), 0, 0, 360, 1, -1)
bg = bg * (1 - 0.6 * cv2.GaussianBlur(m, (0, 0), 22)[..., None])
put(im)

# FIGURE C7_title_picture.jpg
cv2.imwrite(ROOT + '/pictures/C7_title_picture.jpg', np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
