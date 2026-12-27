import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.argv = ['x', '-']
from scene3d import *
import A2_part1_title_picture_and_opener_animations as e

q = 0 and np.degrees(e.ik(np.radians([195, -85, 100, -105, -90, 0]), np.array([0.62, 0.05, 0.16]), e.DOWN))
pass
# triangle figure
from cv import *

W, H = 1040, 760
c = from_arr(np.full((H, W, 3), PB, np.uint8))
X = lambda p: (150 + p[0] * 1330, 690 - p[1] * 1230 * 1.08 / 1.08)
S = 1330
X = lambda p: (200 + p[0] * 1250, 700 - p[1] * 1250)


def arm(q, col1, col2, al):
    e_ = (0.4 * math.cos(q[0]), 0.4 * math.sin(q[0]))
    h = (e_[0] + 0.3 * math.cos(q[0] + q[1]), e_[1] + 0.3 * math.sin(q[0] + q[1]))
    c.line([X((0, 0)), X(e_)], col1, 22, al)
    c.line([X(e_), X(h)], col2, 22, al)
    return e_, h


q = np.radians([30, 45])
q2 = np.radians([68.2, -45])
e2, _ = arm(q2, INK, SENSE, 0.16)
e1, h = arm(q, INK, SENSE, 1)
c.line([X((0, 0)), X((0.62, 0))], GRY, 3, 0.8, [4, 9])
c.line([X((0, 0)), X(h)], GRY, 4, 0.9, [12, 10])


def arc(o, r, a0, a1, col, w=6):
    c.line([X((o[0] + r * math.cos(t), o[1] + r * math.sin(t))) for t in np.linspace(a0, a1, 40)], col, w)


arc((0, 0), 0.13, 0, q[0], THINK)
ext = (e1[0] + 0.17 * math.cos(q[0]), e1[1] + 0.17 * math.sin(q[0]))
c.line([X(e1), X(ext)], GRY, 3, 0.8, [4, 9])
arc(e1, 0.11, q[0], q[0] + q[1], ACT)
for p, col in (((0, 0), ACT), (e1, ACT), (e2, GRY)):
    c.circ(*X(p), 20, fill=col, a=0.35 if p is e2 else 1) if False else c.circ(*X(p), 20, fill=col)
c.circ(*X(h), 17, fill=AMB)
T = lambda p, s, col, sz=44, al='c', dx=0, dy=0: c.text(X(p)[0] + dx, X(p)[1] + dy, s, sz, col, True, al)
T((0.17 * math.cos(q[0] / 2), 0.17 * math.sin(q[0] / 2)), 'q₁', THINK, dx=22, dy=12)
T((e1[0] + 0.15 * math.cos(q[0] + q[1] / 2), e1[1] + 0.15 * math.sin(q[0] + q[1] / 2)), 'q₂', ACT, dx=18, dy=10)
T((e1[0] / 2, e1[1] / 2), '0.40 m', INK, dx=120, dy=22)
T((e1[0] + 0.72 * (h[0] - e1[0]), e1[1] + 0.72 * (h[1] - e1[1])), '0.30 m', SENSE, dx=84, dy=20)
c.c.save()
c.c.translate(*X((h[0] * 0.56, h[1] * 0.56)))
c.c.rotate(-math.atan2(h[1], h[0]))
c.text(0, 44, 'd = 0.648 m', 42, GRY, True, 'c')
c.c.restore()
T(h, 'hand (0.424, 0.490)', INK, 40, dx=0, dy=-36)
T(e2, 'the other elbow', GRY, 34, dx=-44, dy=-44)
a = c.arr()
ys, xs = np.where((np.abs(a.astype(int) - PB) > 6).any(-1))

# FIGURE A2_part1_topic3_triangle.png
#        A2, part 1, slide 33 "For two joints, a triangle is enough"; A2, part 1, slide 92 "The two-link arm in three formulas" | topic A2.3 Inverse kinematics
cv2.imwrite(AS + 'A2_part1_topic3_triangle.png', a[max(0, ys.min() - 6) : ys.max() + 6, max(0, xs.min() - 6) : xs.max() + 6][..., ::-1])
