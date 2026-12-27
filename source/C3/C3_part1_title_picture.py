import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C3_part1_camera_depth_stereo_and_flow import *

Q = cloud()
pts = Q['pts'].reshape(-1, 3)
col = Q['im'].reshape(-1, 3)
k = (Q['z'].ravel() < 5.6) & (pts[:, 2] < 2.05)
pts, col = pts[k], col[k].astype(float)
W, H = 2000, 1125
P = Cam([1.55, 0.1, 0.80], 7.4, 44, -21, 30, 1500, H)
D0 = np.array(DKB) * 0.72
a = splat(P, pts, (col * 0.92).astype(np.uint8), H, D0, 3, 1500).astype(float)
yy, xx = np.mgrid[0:H, 0:1500]
m = np.abs(a - D0).sum(-1) > 3
big = np.empty((H, W, 3))
big[:] = D0
YY, XX = np.mgrid[0:H, 0:W]
gl = np.clip(1 - np.hypot((XX - 1450) / 1000, (YY - 600) / 700), 0, 1)[..., None]
big += gl * np.array([26, 34, 40])
sub = big[:, 500:]
fx = np.clip((xx - 330) / 330.0, 0, 1)[..., None]
e = np.clip(np.minimum(yy, H - yy) / 90.0, 0, 1)[..., None]
w = m[..., None] * fx * e
sub[:] = a * w + sub * (1 - w)
c = from_arr(big.clip(0, 255).astype(np.uint8))
off = lambda p: (P(p)[0] + 500, P(p)[1])
# camera and its picture
L = 0.95
h = 180 / Q['F'] * L
b = 240 / Q['F'] * L
cs = [Q['c'] + Q['f'] * L + sx * Q['r'] * b + sy * Q['u'] * h for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
q = np.float32([off(p) for p in cs])
im = Q['im']
Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [480, 0], [480, 360], [0, 360]]), q)
ar = c.arr()
wm = cv2.warpPerspective(im, Hm, (W, H), flags=cv2.INTER_AREA)
mk = cv2.warpPerspective(np.full(im.shape[:2], 255, np.uint8), Hm, (W, H))[..., None] / 255.0
ar = (ar * (1 - mk) + wm * mk).astype(np.uint8)
c = from_arr(ar)
o = off(Q['c'])
far = 2.9
for p, p3 in zip(q, cs):
    c.line([o, tuple(p)], AMB, 5, 0.95)
    d = (p3 - Q['c']) / L
    c.line([tuple(p), off(Q['c'] + d * far)], AMB, 2.5, 0.40)
c.line([tuple(p) for p in q], AMB, 6, close=True)
c.circ(*o, 20, fill=AMB)
o_ = c.arr()

# FIGURE C3_part1_title_picture.jpg
#        C3, part 1: "From pixels to positions" |  | book: hero.jpg
cv2.imwrite(AS + 'C3_part1_title_picture.jpg', o_[..., ::-1], [1, 92])
cv2.imwrite('/tmp/robotics/C3/v1.jpg', cv2.resize(o_[..., ::-1], (1000, 562), interpolation=3))
