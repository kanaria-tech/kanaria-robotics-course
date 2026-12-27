"""Title picture of C8: the museum of C4 at night. The same robot stands in both halls, each time with its belief as a violet column.
    .venv/bin/python C8/C8_title_picture.py     -> pictures/C8_title_picture.jpg
Everything is built here from simple shapes."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C8_draw import *  # noqa: E402,F403

os.environ.setdefault('MUJOCO_GL', 'cgl')
from mjr import Robot  # noqa: E402

W, H = 2000, 1125
sp = mujoco.MjSpec()
wb = sp.worldbody
GX = GT
BOX, CYL, SPH, CAP, ELL = GX.mjGEOM_BOX, GX.mjGEOM_CYLINDER, GX.mjGEOM_SPHERE, GX.mjGEOM_CAPSULE, GX.mjGEOM_ELLIPSOID
wall, floor = (0.42, 0.51, 0.58, 1), (0.16, 0.21, 0.26, 1)
stone, clay, org = (0.80, 0.76, 0.66, 1), (0.80, 0.42, 0.27, 1), (0.894, 0.341, 0.18, 1)


def box(x0, y0, x1, y1, h, col=wall, z=0.0):
    g(wb, BOX, [(x1 - x0) / 2, (y1 - y0) / 2, h / 2], ((x0 + x1) / 2, (y0 + y1) / 2, z + h / 2), col)


box(0, 0, 16, 10, 0.1, floor, -0.1)
for i in range(16):
    for j in range(10):
        if (i + j) % 2:
            box(i, j, i + 1, j + 1, 0.012, (0.20, 0.26, 0.32, 1), 0)
box(5, 3.6, 11, 6.4, 1.0, (0.30, 0.38, 0.45, 1))
for x in (4.92, 10.92):
    for a, b in ((0, 0.9), (2.7, 3.6), (6.4, 7.3), (9.1, 10)):
        box(x, a, x + 0.16, b, 1.0)
box(-0.15, 9.98, 16.15, 10.15, 1.0)
box(-0.15, 0, 0, 10, 1.0)
box(16, 0, 16.15, 10, 1.0)
box(0.5, 4.2, 2.4, 5.8, 0.03, (0.18, 0.62, 0.36, 1), 0.012)
# statue in the north, vase in the south
g(wb, BOX, [0.42, 0.42, 0.3], (8, 9.2, 0.3), (0.72, 0.72, 0.70, 1))
for x in (-0.12, 0.12):
    g(wb, CAP, [0.08, 0.28, 0], (8 + x, 9.2, 0.92), stone)
g(wb, CAP, [0.17, 0.25, 0], (8, 9.2, 1.45), stone)
g(wb, SPH, [0.17, 0, 0], (8, 9.2, 2.02), stone)
g(wb, CAP, [0.07, 0.30, 0], (8.38, 9.2, 1.95), stone, quat=(0.924, 0, 0.383, 0))
g(wb, CAP, [0.07, 0.26, 0], (7.74, 9.2, 1.42), stone, quat=(0.966, 0, 0.259, 0))
g(wb, BOX, [0.38, 0.38, 0.3], (8, 0.75, 0.3), (0.72, 0.72, 0.70, 1))
g(wb, ELL, [0.34, 0.34, 0.42], (8, 0.75, 0.98), clay)
g(wb, CYL, [0.13, 0.14, 0], (8, 0.75, 1.42), clay)
g(wb, CYL, [0.21, 0.04, 0], (8, 0.75, 1.57), clay)
for y, s in ((7.55, -1), (2.65, 1)):
    g(wb, CYL, [0.46, 0.13, 0], (8, y, 0.22), (0.12, 0.17, 0.22, 1))
    g(wb, CYL, [0.44, 0.05, 0], (8, y, 0.40), (0.90, 0.92, 0.94, 1))
    for q in (-1, 1):
        g(wb, CYL, [0.15, 0.06, 0], (8 + 0.47 * q, y, 0.15), org, quat=(0.7071, 0, 0.7071, 0))
    g(wb, SPH, [0.10, 0, 0], (8, y + 0.36 * s, 0.40), (0.05, 0.75, 0.78, 1))
    g(wb, BOX, [0.22, 0.22, 0.18], (8, y, 0.62), (0.95, 0.66, 0.23, 1))
# red light in front of the east wing
for a, b in ((0.9, 2.7), (7.3, 9.1)):
    for z in (0.25, 0.55, 0.85):
        g(wb, CYL, [0.022, (b - a) / 2, 0], (11, (a + b) / 2, z), (0.95, 0.20, 0.14, 1), quat=(0.7071, 0.7071, 0, 0))
R = Robot(spec=sp, w=W, h=H, ss=1, fovy=28, amb=0.42)
v = ([5.6, 4.7, 0.3], 24.5, 96, -47)
R.view(*v)
P = Cam(*v, 28, W, H)
a = R.frame()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dd = np.clip(1 - np.hypot((xx - 1350) / 1100, (yy - 560) / 760), 0, 1)[..., None]
bg = np.clip(np.array([15, 23, 31.0]) + (np.array([34, 49, 61.0]) - np.array([15, 23, 31.0])) * dd, 0, 255)
al = a[..., 3:].astype(float) / 255
im = np.clip(a[..., :3] * al + bg * (1 - al), 0, 255)
fade = np.clip((xx - 560) / 620, 0, 1)[..., None] ** 1.2                    # dark on the left, there stands the title
im = np.clip(im * fade + np.array([15, 23, 31.0]) * (1 - fade), 0, 255).astype(np.uint8)
c = from_arr(im)
for y, p in ((7.55, 80), (2.65, 20)):
    X, Y = P((9.2, y - 0.3, 0.0))[:2]
    h = 190
    c.rrect(X, Y - h, 74, h, 10, fill=WHITE, a=0.16)
    c.rrect(X, Y - h * p / 100, 74, h * p / 100, 10, fill=mix(THINK, WHITE, 0.25))
    c.text(X + 37, Y - h - 20, f'{p}%', 62, WHITE, True, al='c')
cv2.imwrite(AS + 'C8_title_picture.jpg', c.arr()[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
print('done')
