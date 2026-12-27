"""Title picture of D5: the hand of D0 beside a blue cup, and the row of 16 pixels. The hand stands where the
network of the first day (start 1 of 30) really sends it: beside the blue cup.

    .venv/bin/python D5/D5_title_picture.py     -> pictures/D5_title_picture.jpg and book/fig/D5/hero.jpg

Everything is our own: the cups come from lib/scene3d.py, the hand is built here from simple shapes."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_draw import *  # noqa: E402,F403
from D5_numbers import FIRST  # noqa: E402

os.environ.setdefault('MUJOCO_GL', 'cgl')
from mjr import Robot  # noqa: E402

W, H = 2000, 1125
x0, x1, y = 812, 1812, 800
s = (x1 - x0) / 16
sp = mujoco.MjSpec()
wb, GX = sp.worldbody, GT
mesh(sp, 'cup_d5', cup_mesh())
grey, dark, org = (0.60, 0.66, 0.70, 1), (0.25, 0.31, 0.37, 1), (0.894, 0.341, 0.18, 1)
g(wb, GX.mjGEOM_BOX, [0.185, 0.10, 0.006], (0.012, 0.0, -0.006), (0.17, 0.22, 0.27, 1))
v = ([-0.105, 0, 0.058], 0.98, 90, -9)
P = Cam(*v, 26, W, H)
mm_of = lambda xm: (P((xm, 0, 0))[0] - x0) / (s / 20)                       # metres in the scene -> mm on the counter of the exercise
xb = 0.085
place = mm_of(xb)
pic = K.picture_of(place, CUPS['blue'], 1.0, random.Random(4))
at = float(FIRST.place(np.array([pic]))[0, 0])
print('cup at', round(place), 'mm, the network says', round(at), 'mm')
xh = np.interp(at, [mm_of(-0.2), mm_of(0.25)], [-0.2, 0.25]) if mm_of(0.25) > mm_of(-0.2) else np.interp(at, [mm_of(0.25), mm_of(-0.2)], [0.25, -0.2])
for nm, x, z, col in (('blue', xb, 0, (0.13, 0.30, 0.86, 1)),):
    b = wb.add_body(name='cup_' + nm, pos=(x, 0, z))
    g(b, meshname='cup_d5', rgba=col, quat=(0.9239, 0, 0, 0.3827))
hb = wb.add_body(name='hand', pos=(xh, 0, 0.112))
g(hb, GX.mjGEOM_BOX, [0.072, 0.026, 0.014], (0, 0, 0.062), grey)
g(hb, GX.mjGEOM_CYLINDER, [0.024, 0.035, 0], (0, 0, 0.11), dark)
g(hb, GX.mjGEOM_CYLINDER, [0.030, 0.010, 0], (0, 0, 0.083), org)
g(hb, GX.mjGEOM_CYLINDER, [0.030, 0.04, 0], (0, 0, 0.18), grey)
for q in (-1, 1):
    g(hb, GX.mjGEOM_BOX, [0.010, 0.018, 0.050], (q * 0.060, 0, 0.004), grey)
    g(hb, GX.mjGEOM_BOX, [0.004, 0.015, 0.018], (q * 0.0505, 0, -0.026), dark)
R = Robot(spec=sp, w=W, h=H, ss=1, fovy=26, amb=0.36)
R.view(*v)
a = R.frame()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def picture(name, f=1.0, ox=0):
    """The scene, f times as large and moved to the right by ox pixels, with the row of pixels and the two arrows"""
    dd = np.clip(1 - np.hypot((xx - 1430) / 1000, (yy - 520) / 720), 0, 1)[..., None]
    bg = np.clip(np.array([15, 23, 31.0]) + (np.array([40, 56, 69.0]) - np.array([15, 23, 31.0])) * dd, 0, 255)
    M = np.float32([[f, 0, ox], [0, f, 0]])
    b = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA if f == 1 else cv2.INTER_CUBIC)
    al = b[..., 3:].astype(float) / 255
    c = from_arr(np.clip(b[..., :3] * al + bg * (1 - al), 0, 255).astype(np.uint8))
    X0, Y0, S = x0 * f + ox, y * f, s * f
    row(c, X0, Y0, S, np.clip(np.array(pic) + np.repeat(np.array(K.COUNTER), 16), 0, 1), gap=6 * f)
    for q, col, t in ((place, GRN, 'cup'), (at, ACT, 'answer')):
        X = X0 + q / 20 * S
        c.line([(X, Y0 + S + 16 * f), (X - 15 * f, Y0 + S + 42 * f), (X + 15 * f, Y0 + S + 42 * f)], col, 2, close=True, fill=col)
        c.text(X, Y0 + S + 82 * f, t, 36 * f, WHITE, True, 'c')
    cv2.imwrite(name, c.arr()[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])


picture(AS + 'D5_title_picture.jpg')
picture(ROOT + '/../book/fig/D5/hero.jpg', .84, W * .16 + 100)          # for the chapter: the title stands on the left
