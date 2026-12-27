import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import cv2, mujoco
from mjr import Robot

W, H = 2000, 1125
g = np.random.default_rng(5)
Y = 812
base = np.zeros((H, W, 3), np.float32)
top, mid = np.array([10, 17, 26], np.float32), np.array([38, 58, 78], np.float32)
for y in range(H):
    u = min(y / Y, 1) ** 1.6
    base[y] = top * (1 - u) + mid * u
c = C
import cv as V

cv_ = V.from_arr(base.astype(np.uint8))
k = cv_.c
for _ in range(230):
    x, y = g.random() * W, g.random() ** 1.4 * Y * 0.8
    cv_.circ(x, y, 0.6 + g.random() * 1.1, fill=(1, 1, 1), a=0.15 + 0.5 * g.random())
# far bank: low houses with a few windows
x = 0
while x < W:
    w = 40 + g.random() * 90
    h = 26 + g.random() * 62 * (1.25 if x > 900 else 0.8)
    cv_.rrect(x, Y - h - 26, w + 1, h + 30, 0, fill=(0.070, 0.105, 0.140))
    for i in range(int(w * h / 900)):
        if g.random() < 0.5:
            cv_.rrect(x + 6 + g.random() * (w - 14), Y - h - 20 + g.random() * (h - 8), 4, 6, 0, fill=(1, 0.80, 0.45), a=0.55)
    x += w


# the stone bridge: a row of arches
def bridge(cv, x0=-60, n=13):
    k = cv.c
    pw = 165
    k.new_path()
    st = (0.155, 0.185, 0.215)
    hi = (0.30, 0.31, 0.31)
    f = lambda x: Y - 88 - 34 * math.exp(-(((x - 1080) / 620) ** 2))
    k.move_to(-10, Y + 26)
    k.line_to(-10, f(0))
    for x in range(0, W + 20, 20):
        k.line_to(x, f(x))
    k.line_to(W + 10, Y + 26)
    k.close_path()
    cv.col(st)
    k.fill()
    cv.line([(x, f(x)) for x in range(0, W + 20, 20)], hi, 5)
    cv.line([(x, f(x) + 15) for x in range(0, W + 20, 20)], (0.22, 0.24, 0.26), 3)
    for i in range(n):
        cx = x0 + i * pw + 60
        r = 56
        t = max(Y - 44, f(cx) + 40)
        k.new_path()
        k.move_to(cx - r, Y + 28)
        k.line_to(cx - r, t + 20)
        k.arc(cx, t + 20, r, pi, 2 * pi)
        k.line_to(cx + r, Y + 28)
        k.close_path()
        cv.col((0.048, 0.075, 0.102))
        k.fill()
        k.new_path()
        k.arc(cx, t + 20, r + 4, pi, 2 * pi)
        cv.col(hi, 0.75)
        k.set_line_width(5)
        k.stroke()
        q = cx + pw / 2
        cv.circ(q, f(q) - 22, 26, fill=(1, 0.72, 0.35), a=0.08)
        cv.circ(q, f(q) - 22, 12, fill=(1, 0.75, 0.4), a=0.2)
        cv.circ(q, f(q) - 22, 4, fill=(1, 0.9, 0.65))
        cv.line([(q, f(q)), (q, f(q) - 18)], (0.25, 0.27, 0.28), 3)


bridge(cv_)
z = np.load('/tmp/robotics/E1/show.npz')
P, Cc = z['Pb'], z['Cb']
X = lambda p: (1010 + p[0] * 1.52, -55 + p[1] * 1.32)


def lights(cv, r=1):
    for p, cc in zip(P, Cc):
        x, y = X(p)
        [cv.circ(x, y, r * q, fill=tuple(cc), a=al) for q, al in ((17, 0.05), (10, 0.12), (5.8, 0.35))]
        cv.circ(x, y, r * 3.3, fill=tuple(cc * 0.4 + 0.6))


lights(cv_)
im = cv_.arr().astype(np.float32)
# river: mirrored picture, stretched, darker, with ripples
wat = H - Y
src = im[:Y][::-1]
out = im.copy()
yy, xx = np.mgrid[0:wat, 0:W].astype(np.float32)
dep = yy / wat
rip = np.sin(yy * 0.55 / (1 + dep * 1.2) + np.sin(xx * 0.012) * 1.5) * (1.5 + 9 * dep) + np.sin(yy * 0.21 + xx * 0.008) * 4 * dep
m = cv2.remap(src, xx + rip * 1.6, np.clip(yy * 2.35 + rip * 0.6, 0, Y - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
m = cv2.GaussianBlur(m, (1, 9), 0.1, sigmaY=3)
out[Y:] = m * (0.62 - 0.25 * dep[..., None]) + np.array([12, 20, 29]) * 0.55
im = out
# two drones close to us
R = Robot('skydio_x2/scene.xml' if 0 else 'skydio_x2/x2.xml', 900, 700, 1, amb=0.30, fovy=26)


def drone(az, el, yaw, tilt, size, at, blur=0):
    q = np.zeros(4)
    mujoco.mju_euler2Quat(q, np.array([tilt[0], tilt[1], yaw]), 'xyz')
    R.d.qpos[3:7] = q
    R.d.qpos[:3] = 0
    R.view((0, 0, 0.0), 1.75, az, el)
    f = trim(R.frame())
    f = cv2.resize(f, (size, int(size * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32)
    f[..., :3] *= np.array([0.80, 0.88, 1.0])
    br = f[..., :3].min(2)
    f[..., 3] *= 1 - 0.80 * np.clip((br - 95) / 50, 0, 1)
    if blur:
        f = cv2.GaussianBlur(f, (0, 0), blur)
    h, w = f.shape[:2]
    x, y = at
    x1, y1 = min(W, x + w), min(H, y + h)
    f = f[: y1 - y, : x1 - x]
    a = f[..., 3:] / 255
    im[y:y1, x:x1] = f[..., :3] * a + im[y:y1, x:x1] * (1 - a)
    return x + w / 2, y + h * 0.62


gl = []
gl.append((drone(150, -14, 0.4, (0.05, 0.10), 470, (1560, 860)), (0.30, 0.78, 1.0), 1.0))
gl.append((drone(120, -10, 0.9, (-0.05, 0.05), 250, (1205, 905)), (0.78, 0.52, 1.0), 0.62))
for (x, y), col, s in gl:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot(xx - x, yy - y) / s
    im += np.array(col) * 255 * (np.exp(-((d / 9) ** 2)) * 1.2 + 0.30 * np.exp(-((d / 42) ** 2)) + 0.10 * np.exp(-((d / 120) ** 2)))[..., None]
# quiet left side
u = np.clip(1 - (np.arange(W) / (W * 0.52)), 0, 1)[None, :, None]
im = im * (1 - 0.55 * u) + np.array([20, 29, 37]) * 0.55 * u
im[-6:] = im[-7:-6]

# FIGURE E1_part1_title_picture.jpg
#        E1, part 1, slide 1 "Many robots without a boss" | Title picture
cv2.imwrite((ROOT + '/pictures/E1_part1_title_picture.jpg'), np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
