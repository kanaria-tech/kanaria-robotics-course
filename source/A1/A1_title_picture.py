import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from mjr import *
import A1_turtlebot_model as tb3

W, H = 2000, 1125
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bg = np.zeros((H, W, 3), np.float32)
c0 = np.array([19, 29, 39.0])
c1 = np.array([44, 60, 74.0])
d = np.clip(1 - np.hypot((xx - 1350) / 1150, (yy - 640) / 760), 0, 1)[..., None]
bg[:] = c0 + (c1 - c0) * d
fl = np.clip((yy - 800) / 325, 0, 1)[..., None]
bg = bg * (1 - 0.35 * fl)


def put(im, x, y, sc, sh=True):
    global bg
    ys, xs = np.where(im[..., 3] > 8)
    im = im[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    h = int(im.shape[0] * sc)
    w = int(im.shape[1] * sc)
    im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    if sh:
        m = np.zeros((H, W), np.float32)
        cv2.ellipse(m, (x, y - 6), (int(w * 0.50), max(10, int(w * 0.09))), 0, 0, 360, 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), 24)
        bg *= 1 - 0.62 * m[..., None]
    x0, y0 = x - w // 2, y - h
    X0, Y0 = max(0, x0), max(0, y0)
    X1, Y1 = min(W, x0 + w), min(H, y0 + h)
    p = im[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0].astype(np.float32)
    a = p[..., 3:] / 255
    bg[Y0:Y1, X0:X1] = bg[Y0:Y1, X0:X1] * (1 - a) + p[..., :3] * a


def cut(path, v, key=0, fn=None, fov=28, wh=1000):
    r = Robot(path, wh, wh, 2, key=key, fovy=fov)
    if fn:
        fn(r)
    r.view(*v)
    f = r.frame()
    r.r.close()
    return f


def ar(r):
    r.d.qpos[:6] = [0.5, -1.25, 1.35, -1.6, -1.57, 0]


def ti(r):
    r.d.qpos[r.jq('torso_lift_joint')] = 0.2
    r.d.qpos[r.jq('arm_1_joint')] = 0.9
    r.d.qpos[r.jq('arm_4_joint')] = 1.2


put(cut('unitree_g1/g1.xml', ([0, 0, 0.72], 3.3, 160, -6)), 1455, 900, 0.86)
put(cut('universal_robots_ur5e/ur5e.xml', ([0, 0.1, 0.45], 2.6, 120, -8), fn=ar), 1790, 935, 0.80)
put(cut('pal_tiago/tiago.xml', ([0.1, 0, 0.62], 3.4, 150, -8), fn=ti), 1110, 930, 0.72)
put(cut('skydio_x2/x2.xml', ([0, 0, 0.06], 2.0, 140, -24)), 1150, 320, 0.52, False)
put(cut('anybotics_anymal_c/anymal_c.xml', ([0, 0, 0.36], 2.6, 140, -12)), 1290, 1055, 0.66)
r = tb3.robot(800, 800, 2, 24)
r.view([0, 0, 0.085], 0.7, 215, -14)
f = r.frame()
r.r.close()
put(f, 1700, 1060, 0.30)

# FIGURE A1_title_picture.jpg
#        A1, slide 1 "What a robot is" | Title picture
cv2.imwrite((ROOT + '/pictures/A1_title_picture.jpg'), np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
cv2.imwrite('/tmp/robotics/A1/s.jpg', cv2.resize(np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1], (1000, 562)))
