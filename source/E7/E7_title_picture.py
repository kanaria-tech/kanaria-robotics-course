"""Title picture of E7: a person with a motor sleeve at the elbow lifts a box, the earlier positions of the arm are pale.

    .venv/bin/python E7/E7_title_picture.py"""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E7']
import start  # noqa: F401  goes to the main folder
from mjr import *

W, H = 2000, 1125
GT = mujoco.mjtGeom
BODY, BODY2, SHADE, ORA, AMB_, DRK, WH = (0.16, 0.56, 0.59, 1), (0.36, 0.70, 0.72, 1), (0.22, 0.30, 0.37, 1), (0.894, 0.341, 0.18, 1), (0.949, 0.663, 0.231, 1), (0.10, 0.14, 0.18, 1), (0.90, 0.93, 0.95, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([19, 29, 39.0]), np.array([46, 63, 77.0])
d = np.clip(1 - np.hypot((xx - 1400) / 1100, (yy - 560) / 800), 0, 1)[..., None]
bg = c0 + (c1 - c0) * d


def figure(q, body=True, alpha_arm=True):
    """picture with alpha; q: angle of the elbow in degrees"""
    sp = mujoco.MjSpec()
    b = sp.worldbody

    def geo(type_, size, pos=(0, 0, 0), rgba=BODY, quat=(1, 0, 0, 0), a=None, z=None):
        kw = dict(fromto=[*a, *z]) if a else dict(pos=pos, quat=quat)
        x = b.add_geom(type=type_, size=size, rgba=rgba, **kw)
        x.contype = x.conaffinity = 0
        x.mass = 0.01

    side = (0.70710678, 0.70710678, 0, 0)
    sh, el = (0, 0, 0), (0.02, 0, -0.30)
    f = (math.sin(math.radians(q)), 0, -math.cos(math.radians(q)))
    p = lambda r, y=0.0: (el[0] + r * f[0], y, el[2] + r * f[2])
    cap, cyl = GT.mjGEOM_CAPSULE, GT.mjGEOM_CYLINDER
    if body:
        geo(cap, [0.125, 0, 0], a=(-0.03, 0.24, -0.04), z=(-0.03, 0.24, -0.85), rgba=SHADE)
        geo(cap, [0.115, 0, 0], a=(-0.03, 0.15, -0.04), z=(-0.03, 0.15, -0.85), rgba=SHADE)
        geo(cap, [0.045, 0, 0], a=(-0.01, 0.19, 0.08), z=(0.01, 0.19, 0.20), rgba=SHADE)
        geo(GT.mjGEOM_ELLIPSOID, [0.100, 0.080, 0.125], (0.03, 0.19, 0.31), SHADE)
        geo(cap, [0.055, 0, 0], a=sh, z=el, rgba=BODY)
        geo(cyl, [0.068, 0, 0], a=(0.012, 0, -0.12), z=(0.014, 0, -0.17), rgba=DRK)
        geo(cap, [0.013, 0, 0], a=(0.012, -0.072, -0.13), z=(el[0], -0.072, el[2]), rgba=ORA)
    geo(cap, [0.043, 0, 0], a=el, z=p(0.25), rgba=BODY2)
    geo(GT.mjGEOM_SPHERE, [0.048, 0, 0], p(0.31), BODY2)
    geo(cyl, [0.056, 0, 0], a=p(0.18), z=p(0.225), rgba=DRK)
    geo(cap, [0.013, 0, 0], a=p(0.0, -0.072), z=p(0.20, -0.072), rgba=ORA)
    geo(cyl, [0.056, 0.022, 0], (el[0], -0.068, el[2]), ORA, side)
    geo(cyl, [0.024, 0.026, 0], (el[0], -0.070, el[2]), DRK, side)
    h = p(0.31)
    geo(GT.mjGEOM_BOX, [0.105, 0.085, 0.085], (h[0], 0, h[2] - 0.155), AMB_)
    for y in (-0.04, 0.04):
        geo(cap, [0.006, 0, 0], a=(h[0], y, h[2] - 0.07), z=(h[0], y * 0.3, h[2]), rgba=DRK)
    r = Robot(spec=sp, w=1000, h=1000, ss=2, fovy=26)
    r.view([0.13, 0, -0.24], 1.95, 100, -5)
    f_ = r.frame()
    r.r.close()
    return f_


def put(im, x, y, size, alpha=1.0):
    global bg
    im = cv2.resize(im, (size, size), interpolation=cv2.INTER_AREA)
    x0, y0 = x - size // 2, y - size // 2
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + size), min(H, y0 + size)
    p = im[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0].astype(np.float32)
    a = p[..., 3:] / 255 * alpha
    bg[Y0:Y1, X0:X1] = bg[Y0:Y1, X0:X1] * (1 - a) + p[..., :3] * a


for q, al in ((25, 0.20), (50, 0.30), (75, 0.42)):
    put(figure(q, body=False), 1430, 562, 1180, al)
put(figure(103), 1430, 562, 1180)

# FIGURE E7_title_picture.jpg
cv2.imwrite(ROOT + '/pictures/E7_title_picture.jpg', np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
