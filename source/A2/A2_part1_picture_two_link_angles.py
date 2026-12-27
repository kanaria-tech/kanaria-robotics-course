import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2
from cv import *

# The triangle of the two-link arm with the angle INSIDE the triangle and the bend of the joint.
W, H = 1400, 860
c = Cv(W, H)
c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
S = 1330
X = lambda p: (150 + p[0] * S, 760 - p[1] * S)
a, b = math.radians(30), math.radians(45)
e = (0.4 * math.cos(a), 0.4 * math.sin(a))
h = (e[0] + 0.3 * math.cos(a + b), e[1] + 0.3 * math.sin(a + b))
w = math.atan2(h[1], h[0])


def arc(o, r, a0, a1, col, fill=0.0, lw=7):
    pts = [X((o[0] + r * math.cos(t), o[1] + r * math.sin(t))) for t in np.linspace(a0, a1, 50)]
    if fill:
        c.line([X(o)] + pts, col, 1, fill, close=True, fill=col)
    c.line(pts, col, lw)


c.line([X((0, 0)), X((0.80, 0))], GRY, 3, 1, [4, 12])
c.line([X(e), X((e[0] + 0.15 * math.cos(a), e[1] + 0.15 * math.sin(a)))], GRY, 4, 1, [4, 12])
arc(e, 0.105, a + b, a + math.pi, THINK, 0.22)
arc(e, 0.13, a, a + b, ACT)
arc((0, 0), 0.20, a, w, SENSE, 0.25)
arc((0, 0), 0.25, 0, a, THINK)
c.line([X((0, 0)), X(h)], GRY, 6, 1, [18, 14])
c.line([X((0, 0)), X(e)], INK, 34)
c.line([X(e), X(h)], SENSE, 28)
for p in ((0, 0), e):
    c.circ(*X(p), 26, fill=ACT)
    c.circ(*X(p), 9, fill=WHITE)
c.circ(*X(h), 20, fill=AMB)
T = lambda p, s, col, sz=44, al='c', dx=0, dy=0: c.text(X(p)[0] + dx, X(p)[1] + dy, s, sz, col, True, al)
T(e, '135°', THINK, 42, 'r', -18, -56)
T(e, '45°', ACT, 50, 'l', 172, -110)
T((0, 0), '30°', THINK, 48, 'l', 346, -52)
T((0.20 * math.cos(w), 0.20 * math.sin(w)), '19.1°', SENSE, 48, 'r', -14, -16)
T((0.13, 0.075), '0.40 m', INK, 44, 'l', -8, 74)
T((e[0] + 0.62 * (h[0] - e[0]), e[1] + 0.62 * (h[1] - e[1])), '0.30 m', SENSE, 44, 'l', 40, 20)
c.c.save()
c.c.translate(*X((h[0] * 0.70, h[1] * 0.70)))
c.c.rotate(-w)
c.text(0, -28, 'd = 0.648 m', 44, GRY, True, 'c')
c.c.restore()
T(h, 'hand (0.424, 0.490)', INK, 44, 'l', 40, 14)
arc((0, 0), 0.47, 0, w, GRY, lw=4)
T((0.47 * math.cos(0.17), 0.47 * math.sin(0.17)), '49.1°', GRY, 48, 'l', 14, 10)

# FIGURE A2_part1_topic3_elbow_angle.png
#        A2, part 1, slide 34 "The elbow angle in four small steps" | topic A2.3 Inverse kinematics
cv2.imwrite(ROOT + '/pictures/A2_part1_topic3_elbow_angle.png', c.arr()[..., ::-1])
# all angles of the triangle once more with the law of cosines
print('inside at the elbow', math.degrees(math.acos((0.16 + 0.09 - h[0] ** 2 - h[1] ** 2) / 0.24)), 'inside at the shoulder', math.degrees(math.acos((0.16 + h[0] ** 2 + h[1] ** 2 - 0.09) / (0.8 * math.hypot(*h)))), 'direction', math.degrees(w))
