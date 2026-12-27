import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.argv = [sys.argv[0], 'none']
from C3_part1_object_detection import *

z = np.load('/tmp/robotics/C3/four.npz')
q = R3(720, 450, 50, 1)
q.look(np.array([0.75, -1.0, 1.25]), np.array([2.95, 0.85, 0.58]))
D = q.depth()
L = z['L']
im = z['im']
b = [t for t in truth(L) if t[2] == 1][0][1]
print(b)
W, H = 1240, 560
c = Cv(W, H, PBf)
x0, y0 = max(0, b[0] - 34), max(0, b[1] - 34)
w, h = b[2] - b[0] + 68, b[3] - b[1] + 68
s = min(400 / w, 500 / h)
cr = cv2.resize(im[y0 : y0 + h, x0 : x0 + w], None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
a = c.arr()
oy = (H - cr.shape[0]) // 2
a[oy : oy + cr.shape[0], 24 : 24 + cr.shape[1]] = cr
c = from_arr(a)
f = lambda x, y: (24 + (x - x0) * s, oy + (y - y0) * s)
p, r = f(b[0], b[1]), f(b[2], b[3])
c.rrect(*p, r[0] - p[0], r[1] - p[1], 6, stroke=ACT, lw=8)
m = ((p[0] + r[0]) / 2, (p[1] + r[1]) / 2)
c.circ(*m, 12, fill=WHITE, stroke=INK, w=5)
bx = D[b[1] : b[3], b[0] : b[2]]
mk = L[b[1] : b[3], b[0] : b[2]] == 1
e = np.arange(1.8, 5.01, 0.1)
h1 = np.histogram(bx, e)[0]
h2 = np.histogram(bx[mk], e)[0]
X_ = lambda d: 500 + (d - 1.8) / 3.2 * 700
B = 470
k = 330 / h1.max()
c.text(490, 46, 'distances of all pixels in the box', 32, INK, True)
for i in range(len(h1)):
    if h1[i]:
        c.rrect(X_(e[i]) + 2, B - h1[i] * k, 18, h1[i] * k, 1, fill=(0.66, 0.71, 0.75))
    if h2[i]:
        c.rrect(X_(e[i]) + 2, B - h2[i] * k, 18, h2[i] * k, 1, fill=ACT)
c.line([(500, B), (1200, B)], GRY, 4)
[c.text(X_(d), B + 40, f'{d} m', 28, GRY, al='c') for d in (2, 3, 4, 5)]
ce, me, tr = 2.063, 2.989, 3.481
for d, t, col, yy in ((ce, 'centre pixel 2.1 m', INK, 100), (me, 'average 3.0 m', THINK, 150), (tr, 'chair 3.5 m', ACT, 200)):
    c.line([(X_(d), yy + 12), (X_(d), B)], col, 5, 1, [14, 9])
    c.text(X_(d) + 12, yy + 20, t, 30, col, True)

# FIGURE C3_part1_slide41_topic5_trap.png
#        C3, part 1: "When something stands in front" | C3.5 Detection and segmentation on a robot | book: topic5_hidden_chair.png
cv2.imwrite(AS + 'C3_part1_slide41_topic5_trap.png', c.arr()[..., ::-1])
cv2.imwrite('/tmp/robotics/C3/v0.jpg', c.arr()[..., ::-1])
