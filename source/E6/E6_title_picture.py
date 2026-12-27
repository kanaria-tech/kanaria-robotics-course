"""Title picture of E6: the helper robot of E3 brings tea. Three commands arrive, a ring around the robot lets only one of them pass.
    python3 E6/E6_title_picture.py"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3', ROOT + '/E6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from E3_helper_robot_model import *

T_, O_, V_, GN = (0.27, 0.78, 0.80), (0.96, 0.45, 0.28), (0.60, 0.55, 0.92), (0.45, 0.82, 0.56)


def scene(sp):
    person(sp, 'nurse', (0.36, 0.32, 0.72, 1))
    person(sp, 'other', (0.95, 0.72, 0.25, 1))
    tray(sp)


# FIGURE E6_title_picture.jpg | E6, slide 1
W, H = 2000, 1125
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([15, 23, 31.0]), np.array([38, 54, 67.0])
dd = np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 640) / 760), 0, 1)[..., None]
c = from_arr(np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8))
R = helper(W, H, ss=2, fovy=26, extra=scene)
v = ([0.30, -1.20, 0.62], 6.6, 200, -17)
P = Cam(*v, 26, W, H)
hold(R)
setb(R, 'nurse', (-2.3, 0.85, 0))
setb(R, 'other', (-2.6, -1.35, 0))
R.view(*v)
for x in np.arange(-4, 6.1, 0.5):
    c.line([P((x, -2.2, 0)), P((x, 3.5, 0))], (0.55, 0.63, 0.70), 1.6, 0.10)
r = 0.95
p = ring(P, 0, 0, r)
poly(c, p, V_, 0.16)
c.line(p + [p[0]], V_, 7, 0.95)
im = over(R.frame(), c.arr())
c = from_arr(im)


def way(a, b, h, col, stop=1.0, n=60):
    """a command flies from a to b in a flat arc, and may end at the ring"""
    a, b = np.array(a, float), np.array(b, float)
    q = [P(tuple(a + (b - a) * t + np.array([0, 0, h * 4 * t * (1 - t)]))) for t in np.linspace(0, stop, n)]
    for i in range(0, n - 1, 3):
        c.line(q[i : i + 2], col, 7, 0.95)
    return q[-1]


e = way((-2.3, 0.85, 1.15), (0.05, 0.05, 1.22), 0.25, GN)
c.circ(*e, 13, fill=GN)
for a, z, st in (((-2.6, -1.35, 1.15), 1.1, 0.655), ((1.7, 1.9, 0.10), 0.35, 0.52)):
    e = way(a, (0.05, 0.05, z), 0.25, O_, st)
    for s in (1, -1):
        c.line([(e[0] - 17, e[1] - s * 17), (e[0] + 17, e[1] + s * 17)], O_, 9)
cv2.imwrite(AS + 'E6_title_picture.jpg', c.arr()[..., ::-1], [1, 92])
R.r.close()
