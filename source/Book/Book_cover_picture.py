import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/Book', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/lib'), (ROOT + '/A1')]
from canvas2d import *
import cv2, mujoco, os
from mjr import Robot
import A1_turtlebot_model as tb3, cv as V

W, H = 2244, 2835
g = np.random.default_rng(5)
Y = 1880
Q = 2290
base = np.zeros((H, W, 3), np.float32)
top, mid = np.array([9, 15, 23], np.float32), np.array([44, 66, 88], np.float32)
for y in range(H):
    u = min(y / Y, 1) ** 2.0
    base[y] = top * (1 - u) + mid * u
cv_ = V.from_arr(base.astype(np.uint8))
for _ in range(420):
    x, y = g.random() * W, g.random() ** 1.3 * Y * 0.86
    cv_.circ(x, y, 0.8 + g.random() * 1.5, fill=(1, 1, 1), a=0.12 + 0.5 * g.random())
x = 0
while x < W:
    w = 46 + g.random() * 100
    h = 30 + g.random() * 70
    cv_.rrect(x, Y - h - 26, w + 1, h + 30, 0, fill=(0.070, 0.105, 0.140))
    for i in range(int(w * h / 900)):
        if g.random() < 0.5:
            cv_.rrect(x + 6 + g.random() * (w - 14), Y - h - 20 + g.random() * (h - 8), 5, 7, 0, fill=(1, 0.80, 0.45), a=0.55)
    x += w


def bridge(cv, x0=-60, n=14):
    k = cv.c
    pw = 182
    k.new_path()
    st = (0.155, 0.185, 0.215)
    hi = (0.30, 0.31, 0.31)
    f = lambda x: Y - 100 - 40 * math.exp(-(((x - 1122) / 700) ** 2))
    k.move_to(-10, Y + 26)
    k.line_to(-10, f(0))
    for x in range(0, W + 20, 20):
        k.line_to(x, f(x))
    k.line_to(W + 10, Y + 26)
    k.close_path()
    cv.col(st)
    k.fill()
    cv.line([(x, f(x)) for x in range(0, W + 20, 20)], hi, 6)
    cv.line([(x, f(x) + 17) for x in range(0, W + 20, 20)], (0.22, 0.24, 0.26), 3)
    for i in range(n):
        cx = x0 + i * pw + 60
        r = 62
        t = max(Y - 50, f(cx) + 44)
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
        k.set_line_width(6)
        k.stroke()
        q = cx + pw / 2
        cv.circ(q, f(q) - 25, 30, fill=(1, 0.72, 0.35), a=0.08)
        cv.circ(q, f(q) - 25, 14, fill=(1, 0.75, 0.4), a=0.2)
        cv.circ(q, f(q) - 25, 5, fill=(1, 0.9, 0.65))
        cv.line([(q, f(q)), (q, f(q) - 20)], (0.25, 0.27, 0.28), 3)


bridge(cv_)
z = np.load((ROOT + '/Book/drone_show.npz'))
P, Cc = z['Pb'], z['Cb']
lo, hi = P.min(0), P.max(0)
s = 1180 / (hi[0] - lo[0])
X = lambda p: (W / 2 + (p[0] - (lo[0] + hi[0]) / 2) * s, 775 + (p[1] - lo[1]) * s * 0.82)
for p, cc in zip(P, Cc):
    if max(cc) < 0.35:
        continue
    x, y = X(p)
    [cv_.circ(x, y, 1.5 * q, fill=tuple(cc), a=al) for q, al in ((17, 0.05), (10, 0.12), (5.8, 0.35))]
    cv_.circ(x, y, 5, fill=tuple(cc * 0.4 + 0.6))
im = cv_.arr().astype(np.float32)
wat = H - Y
src = im[:Y][::-1]
yy, xx = np.mgrid[0:wat, 0:W].astype(np.float32)
dep = yy / wat
rip = np.sin(yy * 0.5 / (1 + dep * 1.2) + np.sin(xx * 0.011) * 1.5) * (1.5 + 11 * dep) + np.sin(yy * 0.19 + xx * 0.007) * 5 * dep
m = cv2.remap(src, xx + rip * 1.6, np.clip(yy * 1.75 + rip * 0.6, 0, Y - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
m = cv2.GaussianBlur(m, (1, 11), 0.1, sigmaY=3.4)
im[Y:] = m * (0.66 - 0.25 * dep[..., None]) + np.array([12, 20, 29]) * 0.55
# quay
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
d = np.clip((yy - Q) / (H - Q), 0, 1)
light = np.clip(1 - np.hypot((xx - W / 2) / 1250, (yy - 2450) / 330), 0, 1)
ground = (np.array([24, 33, 42], np.float32) + np.array([44, 52, 58], np.float32) * light[..., None]) * (1 - 0.45 * d[..., None])
mk = (yy >= Q).astype(np.float32)[..., None]
im = im * (1 - mk) + ground * mk
im[Q - 7 : Q] = np.array([92, 101, 108])
im[Q : Q + 3] = np.array([14, 20, 27])
for i in range(1, 5):
    yv = int(Q + (H - Q) * (i / 5) ** 1.5)
    im[yv : yv + 3] *= 0.78


def put(f, x, y, sc, sh=True):
    global im
    ys, xs = np.where(f[..., 3] > 8)
    f = f[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    h = int(f.shape[0] * sc)
    w = int(f.shape[1] * sc)
    f = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
    if sh:
        q = np.zeros((H, W), np.float32)
        cv2.ellipse(q, (x, y - 6), (int(w * 0.52), max(12, int(w * 0.10))), 0, 0, 360, 1, -1)
        q = cv2.GaussianBlur(q, (0, 0), 24)
        im *= 1 - 0.66 * q[..., None]
    x0, y0 = x - w // 2, y - h
    X0, Y0 = max(0, x0), max(0, y0)
    X1, Y1 = min(W, x0 + w), min(H, y0 + h)
    p = f[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0].astype(np.float32)
    a = p[..., 3:] / 255
    im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - a) + p[..., :3] * a


for q in ('/tmp/robotics/A1/coord/cov', (ROOT + '/Book/fig')):
    os.makedirs(q, exist_ok=True)


def cut(path, v, name, key=0, fn=None, fov=28, wh=1500):
    q = f'/tmp/robotics/A1/coord/cov/{name}.npy'
    if os.path.exists(q):
        return np.load(q)
    r = Robot(path, wh, wh, 2, key=key, fovy=fov)
    if fn:
        fn(r)
    r.view(*v)
    f = r.frame()
    r.r.close()
    np.save(q, f)
    return f


def ar(r):
    r.d.qpos[:6] = [0.5, -1.25, 1.35, -1.6, -1.57, 0]


def ti(r):
    r.d.qpos[r.jq('torso_lift_joint')] = 0.2
    r.d.qpos[r.jq('arm_1_joint')] = 0.9
    r.d.qpos[r.jq('arm_4_joint')] = 1.2


k = 0.80
put(cut('unitree_g1/g1.xml', ([0, 0, 0.72], 3.3, 160, -6), 'g1'), 1180, 2412, 0.86 * k)
put(cut('universal_robots_ur5e/ur5e.xml', ([0, 0.1, 0.45], 2.6, 120, -8), 'ur', fn=ar), 1760, 2455, 0.82 * k)
put(cut('pal_tiago/tiago.xml', ([0.1, 0, 0.62], 3.4, 150, -8), 'ti', fn=ti), 560, 2480, 0.80 * k)
put(cut('anybotics_anymal_c/anymal_c.xml', ([0, 0, 0.36], 2.6, 140, -12), 'an'), 930, 2590, 0.70 * k)
q = '/tmp/robotics/A1/coord/cov/tb.npy'
if not os.path.exists(q):
    r = tb3.robot(1000, 1000, 2, 24)
    r.view([0, 0, 0.085], 0.7, 215, -14)
    np.save(q, r.frame())
    r.r.close()
put(np.load(q), 1480, 2612, 0.33)
o = np.clip(im, 0, 255).astype(np.uint8)
mk = np.zeros((H, W), np.uint8)
mk[1698:1744, 1140:1250] = 255
o2 = cv2.inpaint(o, mk, 9, cv2.INPAINT_TELEA)
mk2 = cv2.GaussianBlur(mk.astype(np.float32) / 255, (0, 0), 3)[..., None]
im = im * (1 - mk2) + o2 * mk2
d = np.clip((yy - 0) / 900, 0, 1)
im *= (0.80 + 0.20 * d)[..., None]
cv2.imwrite((ROOT + '/Book/fig/cover.jpg'), np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])
