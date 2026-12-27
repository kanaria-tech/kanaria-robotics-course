import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/A1'))
from B1_part1_drawing_robots_from_above import *
import A1_turtlebot_model as tb3

W, H = 2000, 1125
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0 = np.array([15, 23, 31.0])
c1 = np.array([40, 56, 69.0])
dd = np.clip(1 - np.hypot((xx - 1400) / 1100, (yy - 640) / 740), 0, 1)[..., None]
bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
v = ([0.02, 0.0, 0.05], 2.15, 62, -24)
fv = 30
ox = 330
P0 = Cam(*v, fv, W, H)
X = lambda p: (P0(p)[0] + ox, P0(p)[1])
from B1_part1_animations_openers_path_following_recording import smooth

path = smooth([(-1.25, 1.25), (-0.55, 0.95), (-0.05, 0.35), (0.45, 0.42), (0.70, -0.05), (0.38, -0.50), (-0.10, -0.42), (-0.42, -0.62), (-0.62, -1.05)])
c = from_arr(bg)
for i in range(-12, 13):
    for A_, B_ in (((i * 0.25, -3, 0), (i * 0.25, 3, 0)), ((-3, i * 0.25, 0), (3, i * 0.25, 0))):
        pts = [X(tuple(np.array(A_) + (np.array(B_) - A_) * t)) for t in np.linspace(0, 1, 40) if (np.array(A_) + (np.array(B_) - A_) * t - P0.c) @ P0.f > 0.3]
        for q in range(len(pts) - 1):
            m = max(0, 1 - math.hypot((pts[q][0] - 1450) / 900, (pts[q][1] - 640) / 560))
            c.line(pts[q : q + 2], (0.5, 0.62, 0.72), 1.6, 0.38 * m) if m > 0 else None
S = [X((*p, 0)) for p in path]
n = len(S)
cut = int(n * 0.74)
for w, a in ((40, 0.05), (24, 0.09), (10, 0.95)):
    c.line(S[:cut], (0.27, 0.78, 0.80), w, a)
    c.line(S[cut:], (0.96, 0.45, 0.28), w * 0.8, a * 0.8, [22, 20] if w == 10 else None)
im = c.arr().astype(np.float32)
R = Robot(spec=tb3.spec(), w=W, h=H, ss=1, fovy=fv, amb=0.6)
R.view(*v)
m = R.m


def place(i, al):
    global im
    p = path[i]
    q = path[min(n - 1, i + 4)]
    h = math.atan2(q[1] - p[1], q[0] - p[0])
    R2 = rz(h)
    B = [b for b in range(1, m.nbody) if m.body_parentid[b] == 0]
    for b in B:
        m.body_pos[b] = R2 @ P_[b] + np.array([p[0], p[1], 0])
        qq = quat(R2 @ Rot.from_quat(np.roll(Q_[b], -1)).as_matrix())
        m.body_quat[b] = qq
    f = R.frame().astype(np.float32)
    f = np.roll(f, ox, 1)
    f[:, :ox] = 0
    a = f[..., 3:] / 255 * al
    im = im * (1 - a) + f[..., :3] * a


P_ = m.body_pos.copy()
Q_ = m.body_quat.copy()
print('bodies', m.nbody, [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, b) for b in range(m.nbody)], 'worldgeoms', (m.geom_bodyid == 0).sum())
for i, al in ((int(n * 0.17), 0.16), (int(n * 0.36), 0.24), (int(n * 0.55), 0.34)):
    place(i, al)
place(cut, 1.0)
ramp = np.clip((xx - 860) / 300, 0, 1)[..., None]
out = (bg * (1 - ramp) + np.clip(im, 0, 255) * ramp).astype(np.uint8)
c = from_arr(out)
g = S[min(n - 1, cut + 70)]
[c.circ(*g, r_, fill=(0.95, 0.66, 0.23), a=a) for r_, a in ((34, 0.15), (24, 0.25), (13, 1))]
out = c.arr()

# FIGURE B1_part1_title_picture.jpg
#        B1, part 1, slide 1 "How does it roll?" | Title picture
cv2.imwrite(AS + 'B1_part1_title_picture.jpg', out[..., ::-1], [1, 93])
cv2.imwrite('/tmp/robotics/B1/h1.jpg', cv2.resize(out[..., ::-1], (1000, 562)))
