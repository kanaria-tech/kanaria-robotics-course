import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
GR = (0.55, 0.63, 0.70)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.66, 0.23)
G_ = (0.40, 0.76, 0.50)


def glow(c, p, r, col):
    c.circ(*p, r * 2.1, fill=col, a=0.16)
    c.circ(*p, r * 1.5, fill=col, a=0.22)
    c.circ(*p, r, fill=col)


def nd(c, x, y, w, h, t, col=SENSE, sub=None, sz=30, tc=WHITE, r=14, a=1):
    c.rrect(x, y, w, h, r, fill=col, a=a)
    c.text(x + w / 2, y + h / 2 + (sz * 0.35 if not sub else -2), t, sz, tc, True, 'c')
    if sub:
        c.text(x + w / 2, y + h / 2 + sz * 0.95, sub, sz * 0.78, tc, False, 'c')


def lerp(p, q, z):
    return (p[0] + (q[0] - p[0]) * z, p[1] + (q[1] - p[1]) * z)


def msg(c, p, r=13, col=ACT, t=None):
    c.circ(*p, r, fill=col, stroke=WHITE, w=3)
    c.text(p[0], p[1] + 9, t, 24, WHITE, True, 'c') if t else None


def clamp(x, a=0, b=1):
    return max(a, min(b, x))
