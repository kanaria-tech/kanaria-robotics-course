import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json
import cv2
from cv import *

# The four pictures are drawn from the recordings of A2_part1_webots_experiments.py: plan and joint sensors in every time step.
D = json.load(open(ROOT + '/A2/A2_part1_drawing_traces.json'))
AS = ROOT + '/pictures/'
W, H = 1200, 800
L1, L2 = 0.20, 0.15
S, OY = 1850, 752  # pixels per metre, height of the shoulder in the picture
X = lambda p: (W / 2 - p[1] * S, OY - p[0] * S)  # seen from above: forward is up, left is left
fk = lambda a, b: ((L1 * math.cos(a), L1 * math.sin(a)), (L1 * math.cos(a) + L2 * math.cos(a + b), L1 * math.sin(a) + L2 * math.sin(a + b)))


def arm(c, r, col1, col2, al=1.0):
    e, h = fk(r[3], r[4])
    c.line([X((0, 0)), X(e)], col1, 30, al)
    c.line([X(e), X(h)], col2, 24, al)
    c.circ(*X((0, 0)), 22, fill=INK, a=al)
    c.circ(*X(e), 17, fill=INK, a=al)
    c.circ(*X(h), 12, fill=AMB, a=al)


def heart(c, rows, col=THINK, w=9, flag=True):
    """The line of the pen: only where the program lets it write."""
    seg = []
    for r in rows + [None]:
        if r is None or (flag and not r[5]):
            if len(seg) > 1:
                c.line(seg, col, w)
            seg = []
        else:
            seg.append(X(fk(r[3], r[4])[1]))


def plan(c, rows, pick=lambda r: True, col=GRY):
    seg = []
    for r in rows + [None]:
        if r is None or not pick(r):
            if len(seg) > 1:
                c.line(seg, col, 5, 1, [3, 12])
            seg = []
        else:
            seg.append(X(r[1:3]))


def page():
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 24, fill=LT)
    return c


def key(c, y, col, t, dash=None):
    c.line([(40, y), (100, y)], col, 9 if not dash else 5, 1, dash)
    c.text(116, y + 20, t, 60, INK)


def bar(c):
    """A scale: 2 cm."""
    c.line([(W - 40 - 0.02 * S, H - 40), (W - 40, H - 40)], INK, 6)
    c.text(W - 40 - 0.01 * S, H - 62, '2 cm', 58, INK, False, 'c')


def save(c, n):
    cv2.imwrite(AS + f'A2_part1_experiment_{n}.png', c.arr()[..., ::-1])


# FIGURE A2_part1_experiment_elbow.png
#        A2, part 1, slide 63 "What we measured" | topic Exercise and wrap-up
b, o = D['base']['rows'], D['elbow']['rows']
c = page()
heart(c, b)
k = 210
arm(c, o[k], THINK, THINK, 0.35)
arm(c, b[k], ACT, SENSE)
c.text(W - 36, 76, 'ELBOW = 1', 60, ACT, True, 'r')
c.text(36, 76, 'ELBOW = −1', 60, THINK, True)
save(c, 'elbow')

# FIGURE A2_part1_experiment_far.png
#        A2, part 1, slide 63 "What we measured" | topic Exercise and wrap-up
f = D['far']['rows']
c = page()
c.line([X((0.35 * math.cos(t), 0.35 * math.sin(t))) for t in np.linspace(-0.95, 0.95, 60)], ACT, 4, 1, [14, 12])
plan(c, f)
heart(c, f)
last = max(i for i, r in enumerate(f) if r[5] and i + 1 < len(f) and not f[i + 1][5])
arm(c, f[last], ACT, SENSE, 0.45)
key(c, 50, GRY, 'plan', [3, 12])
key(c, 122, THINK, 'pen')
c.text(W - 30, 500, 'reach', 58, ACT, True, 'r')
c.text(W - 30, 566, '0.35 m', 58, ACT, True, 'r')
save(c, 'far')

# FIGURE A2_part1_experiment_fast.png
#        A2, part 1, slide 63 "What we measured" | topic Exercise and wrap-up
S, OY = 3900, 1262  # closer: only the heart
q = D['fast1']['rows']
c = page()
plan(c, b)
heart(c, q)
key(c, 50, GRY, 'plan', [3, 12])
key(c, 122, THINK, 'pen')
bar(c)
save(c, 'fast')

# FIGURE A2_part1_experiment_long.png
#        A2, part 1, slide 63 "What we measured" | topic Exercise and wrap-up
g = D['long']['rows']
c = page()
plan(c, g)
heart(c, g)
key(c, 50, GRY, 'plan', [3, 12])
key(c, 122, THINK, 'pen')
bar(c)
save(c, 'long')
