"""Title picture of C9: a taxi without a driver at the end of a side road, cars pass, and the program sees rings and possible futures.

    .venv/bin/python C9/C9_title_picture.py"""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C9']
import start  # noqa: F401  goes to the main folder
from mjr import *

W, H = 2000, 1125
GT = mujoco.mjtGeom
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([17, 25, 33.0]), np.array([40, 56, 70.0])
d = np.clip(1 - np.hypot((xx - 1350) / 1200, (yy - 600) / 800), 0, 1)[..., None]
bg = c0 + (c1 - c0) * d
sp = mujoco.MjSpec()
b = sp.worldbody
sp.visual.quality.numslices = 96


def geo(body, type_, size, pos, rgba, quat=(1, 0, 0, 0)):
    x = body.add_geom(type=type_, size=size, pos=pos, rgba=rgba, quat=quat)
    x.contype = x.conaffinity = 0
    x.mass = 0.01


def car(x, y, h, col, taxi=False):
    a = b.add_body(pos=(x, y, 0), quat=(math.cos(h / 2), 0, 0, math.sin(h / 2)))
    side = (0.70710678, 0.70710678, 0, 0)
    geo(a, GT.mjGEOM_BOX, [2.25, 0.93, 0.28], (0, 0, 0.60), col)
    geo(a, GT.mjGEOM_BOX, [1.98, 0.90, 0.06], (0, 0, 0.92), col)
    geo(a, GT.mjGEOM_BOX, [1.12, 0.80, 0.24], (-0.25, 0, 1.20), (0.08, 0.13, 0.18, 1))
    geo(a, GT.mjGEOM_BOX, [1.00, 0.79, 0.03], (-0.25, 0, 1.46), col)
    for u in (1.42, -1.42):
        for v in (0.84, -0.84):
            geo(a, GT.mjGEOM_CYLINDER, [0.35, 0.12, 0], (u, v, 0.35), (0.05, 0.05, 0.06, 1), side)
            geo(a, GT.mjGEOM_CYLINDER, [0.19, 0.125, 0], (u, v, 0.35), (0.62, 0.66, 0.70, 1), side)
    for v in (0.62, -0.62):
        geo(a, GT.mjGEOM_BOX, [0.02, 0.2, 0.07], (2.25, v, 0.70), (1, 0.97, 0.80, 1))
        geo(a, GT.mjGEOM_BOX, [0.02, 0.2, 0.07], (-2.25, v, 0.70), (0.85, 0.12, 0.08, 1))
    if taxi:
        geo(a, GT.mjGEOM_BOX, [1.7, 0.94, 0.08], (0, 0, 0.60), (0.894, 0.341, 0.18, 1))
        geo(a, GT.mjGEOM_CYLINDER, [0.30, 0.13, 0], (-0.25, 0, 1.62), (0.05, 0.62, 0.62, 1))
        geo(a, GT.mjGEOM_CYLINDER, [0.31, 0.03, 0], (-0.25, 0, 1.63), (0.5, 0.95, 0.95, 1))


ROAD, MARK, KERB = (0.22, 0.27, 0.32, 1), (0.85, 0.88, 0.90, 1), (0.42, 0.47, 0.52, 1)
geo(b, GT.mjGEOM_BOX, [70, 3.5, 0.02], (-20, 1.75, -0.02), ROAD)
geo(b, GT.mjGEOM_BOX, [3.5, 14, 0.02], (-9.75, -15.75, -0.021), ROAD)
geo(b, GT.mjGEOM_BOX, [70, 0.10, 0.05], (-20, 5.35, 0.03), KERB)
geo(b, GT.mjGEOM_BOX, [38, 0.10, 0.05], (-51.3, -1.85, 0.03), KERB)
geo(b, GT.mjGEOM_BOX, [28, 0.10, 0.05], (21.8, -1.85, 0.03), KERB)
for x in range(-88, 48, 6):
    geo(b, GT.mjGEOM_BOX, [1.4, 0.08, 0.004], (x, 1.75, 0.004), MARK)
geo(b, GT.mjGEOM_BOX, [1.6, 0.16, 0.004], (-8, -2.2, 0.004), MARK)
for r, a in ((4.2, 0.20), (6.6, 0.13), (9.2, 0.09)):
    geo(b, GT.mjGEOM_CYLINDER, [r, 0.003 + 0.0006 * r, 0], (-8, -4.6, 0.004), (0.10, 0.75, 0.75, a))
car(-8, -4.6, math.pi / 2, (0.95, 0.96, 0.97, 1), True)
car(-14.4, 0, 0, (0.40, 0.36, 0.80, 1))
car(5.0, 0, 0, (0.95, 0.66, 0.23, 1))
car(-6, 3.5, math.pi, (0.50, 0.58, 0.66, 1))
for k in range(1, 10):  # the way that the taxi plans
    t = k / 9 * math.pi / 2
    geo(b, GT.mjGEOM_SPHERE, [0.16, 0, 0], (-8 + 8 * (1 - math.cos(t)) * 0.75, -2.0 + 2.0 * math.sin(t), 0.12), (0.894, 0.341, 0.18, 1))
r = Robot(spec=sp, w=W, h=H, ss=1, fovy=27)
r.view([-13.2, 0.0, 0.3], 33, 62, -25)
im = r.frame()
r.r.close()
a = im[..., 3:].astype(np.float32) / 255
fade = np.clip((xx - 380) / 420, 0, 1)[..., None]  # the left side stays free for the title
bg = bg * (1 - a * fade) + im[..., :3].astype(np.float32) * a * fade
# FIGURE C9_title_picture.jpg
cv2.imwrite(ROOT + '/pictures/C9_title_picture.jpg', np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
