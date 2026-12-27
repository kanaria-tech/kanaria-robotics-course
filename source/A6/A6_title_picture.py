"""Title picture of A6: three arms with three loads on a dark ground, the empty one trembles.

    .venv/bin/python A6/A6_title_picture.py"""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/A6']
import start  # noqa: F401  goes to the main folder
from mjr import *

W, H = 2000, 1125
GT = mujoco.mjtGeom
INK_, ORA, AMB_, WH = (0.80, 0.85, 0.89, 1), (0.894, 0.341, 0.18, 1), (0.949, 0.663, 0.231, 1), (0.93, 0.95, 0.97, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([19, 29, 39.0]), np.array([44, 60, 74.0])
d = np.clip(1 - np.hypot((xx - 1350) / 1150, (yy - 640) / 760), 0, 1)[..., None]
bg = c0 + (c1 - c0) * d
bg = bg * (1 - 0.35 * np.clip((yy - 800) / 325, 0, 1)[..., None])


def arm(degrees, load, post=True):
    """picture with alpha of one arm; the camera is always the same, so that several angles can be laid on top of each other"""
    sp = mujoco.MjSpec()
    b = sp.worldbody

    def geo(body, type_, size, pos, rgba, quat=(1, 0, 0, 0)):
        x = body.add_geom(type=type_, size=size, pos=pos, rgba=rgba, quat=quat)
        x.contype = x.conaffinity = 0
        x.mass = 0.01

    side, along = (0.70710678, 0.70710678, 0, 0), (0.70710678, 0, 0.70710678, 0)
    if post:
        geo(b, GT.mjGEOM_CYLINDER, [0.13, 0.014, 0], (0, 0, 0.014), INK_)
        geo(b, GT.mjGEOM_CYLINDER, [0.034, 0.285, 0], (0, 0, 0.30), INK_)
    h = math.radians(-degrees) / 2
    a = b.add_body(pos=(0, 0, 0.60), quat=(math.cos(h), 0, math.sin(h), 0))
    geo(a, GT.mjGEOM_CYLINDER, [0.058, 0.050, 0], (0, 0, 0), INK_, side)
    geo(a, GT.mjGEOM_CYLINDER, [0.030, 0.056, 0], (0, 0, 0), ORA, side)
    geo(a, GT.mjGEOM_CAPSULE, [0.030, 0.17, 0], (0.20, 0, 0), ORA, along)
    geo(a, GT.mjGEOM_CYLINDER, [0.075, 0.007, 0], (0.42, 0, 0.034), INK_)
    if load:
        s = 0.052 * (load / 0.5) ** (1 / 3)
        geo(a, GT.mjGEOM_BOX, [s, s, s], (0.42, 0, 0.041 + s), AMB_)
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=26)
    r.view([0.18, 0, 0.42], 2.05, 112, -10)
    f = r.frame()
    r.r.close()
    return f


def put(im, x, y, size, alpha=1.0, shadow=False):
    """lays the picture with its middle at x, its lower edge at y"""
    global bg
    im = cv2.resize(im, (size, size), interpolation=cv2.INTER_AREA)
    if shadow:
        ys, xs = np.where(im[..., 3] > 8)
        cx, by = x - size // 2 + int(np.median(xs[ys > ys.max() - 6])), y - size + ys.max()
        m = np.zeros((H, W), np.float32)
        cv2.ellipse(m, (cx, by - 8), (int(size * 0.17), int(size * 0.035)), 0, 0, 360, 1, -1)
        bg = bg * (1 - 0.6 * cv2.GaussianBlur(m, (0, 0), 18)[..., None])
    x0, y0 = x - size // 2, y - size
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + size), min(H, y0 + size)
    p = im[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0].astype(np.float32)
    a = p[..., 3:] / 255 * alpha
    bg[Y0:Y1, X0:X1] = bg[Y0:Y1, X0:X1] * (1 - a) + p[..., :3] * a


# the 1 kg arm behind, the empty one in front; it trembles, so its positions are laid on top of each other
put(arm(0, 0.5), 1320, 740, 600, 1, True)
put(arm(0, 1.0), 1690, 850, 680, 1, True)
for a, al in ((-17, 0.20), (15, 0.26), (-9, 0.34), (8, 0.42)):
    put(arm(a, 0, post=False), 1180, 1095, 760, al)
put(arm(0, 0), 1180, 1095, 760, 1, True)

# FIGURE A6_title_picture.jpg
cv2.imwrite(ROOT + '/pictures/A6_title_picture.jpg', np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
