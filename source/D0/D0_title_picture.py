"""Title picture of D0: a red cup on a dark table, an open hand above it, and the row of 16 pixels with the lines to one answer.

    .venv/bin/python D0/D0_title_picture.py     -> pictures/D0_title_picture.jpg

Everything is our own: the cup comes from lib/scene3d.py, the hand is built here from simple shapes. The colours of the lines are the
true weights of the network with one sum after the training with red cups (30 starts)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D0_draw import *  # noqa: E402,F403
from D0_world import train  # noqa: E402

os.environ.setdefault('MUJOCO_GL', 'cgl')
from mjr import Robot, over  # noqa: E402

W, H = 2000, 1125
sp = mujoco.MjSpec()
wb = sp.worldbody
GX = GT
# metres
cupm = cup_mesh()
mesh(sp, 'cup_d0', cupm)
b = wb.add_body(name='cup', pos=(0.05, 0, 0))
g(b, meshname='cup_d0', rgba=(0.86, 0.17, 0.12, 1), quat=(0.9239, 0, 0, 0.3827))
g(wb, GX.mjGEOM_BOX, [0.185, 0.10, 0.006], (0.012, 0.0, -0.006), (0.17, 0.22, 0.27, 1))
grey, dark, org = (0.60, 0.66, 0.70, 1), (0.25, 0.31, 0.37, 1), (0.894, 0.341, 0.18, 1)
hb = wb.add_body(name='hand', pos=(0.05, 0, 0.076))
g(hb, GX.mjGEOM_BOX, [0.072, 0.026, 0.014], (0, 0, 0.062), grey)
g(hb, GX.mjGEOM_CYLINDER, [0.024, 0.035, 0], (0, 0, 0.11), dark)
g(hb, GX.mjGEOM_CYLINDER, [0.030, 0.010, 0], (0, 0, 0.083), org)
g(hb, GX.mjGEOM_CYLINDER, [0.030, 0.04, 0], (0, 0, 0.18), grey)
for s_ in (-1, 1):
    g(hb, GX.mjGEOM_BOX, [0.010, 0.018, 0.050], (s_ * 0.060, 0, 0.004), grey)
    g(hb, GX.mjGEOM_BOX, [0.004, 0.015, 0.018], (s_ * 0.0505, 0, -0.026), dark)
R = Robot(spec=sp, w=W, h=H, ss=1, fovy=26, amb=0.36)
v = ([-0.105, 0, 0.058], 0.98, 90, -9)
R.view(*v)
P = Cam(*v, 26, W, H)
a = R.frame()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dd = np.clip(1 - np.hypot((xx - 1430) / 1000, (yy - 520) / 720), 0, 1)[..., None]
bg = np.clip(np.array([15, 23, 31.0]) + (np.array([40, 56, 69.0]) - np.array([15, 23, 31.0])) * dd, 0, 255)
al = a[..., 3:].astype(float) / 255
im = np.clip(a[..., :3] * al + bg * (1 - al), 0, 255).astype(np.uint8)
c = from_arr(im)
# the row of pixels in front of the table: x of the picture runs like the x of the table
p0, p1 = P((-0.155, -0.10, 0.0)), P((0.255, -0.10, 0.0))
if p0[0] > p1[0]:
    p0, p1 = p1, p0
x0, x1 = 900, 1900
n = 16
s = (x1 - x0) / n
place = P((0.05, 0, 0))[0]
mm = s / 20
pic = K.picture_of((place - x0) / mm, (0.86, 0.17, 0.12))
y = 800
nets, _, _, _ = train('red', 0, seeds=[1])
w = nets.v[0].reshape(3, 16)[0]
out = (1400, 1040)
for i in range(16):
    xm = x0 + (i + .5) * s
    t = min(1, abs(w[i]) / .39)
    if t > .05:
        c.line([(xm, y + s - 4), (out[0], out[1] - 34)], (1.0, 0.45, 0.28) if w[i] > 0 else (0.56, 0.51, 0.95), 2 + 6 * t, .30 + .65 * t)
row(c, x0, y, s, pic, gap=6)
c.circ(*out, 38, fill=ACT, stroke=WHITE, w=4)
c.text(out[0], out[1] + 13, 'mm', 34, WHITE, True, 'c')
cv2.imwrite(AS + 'D0_title_picture.jpg', c.arr()[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
print('place under the camera', place, 'row from', x0, 'to', x1)
