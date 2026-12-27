import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import sys
from scene3d import *
import scene3d as _c

pi = math.pi
s_ = math.sin
c_ = math.cos
mi = lambda s: str(s).replace('-', '−')
DK = tuple(v / 255 for v in DKB)
PBf = tuple(v / 255 for v in PB)


def panel(c, x, w, H, t1, t2='', col=INK, y=0, sz=35):
    c.rrect(x + 1, y + 1, w - 2, H - 2, 18, fill=LT)
    c.text(x + 24, y + 46, t1, sz, col, True)
    c.text(x + 24, y + 84, t2, 29, GRY) if t2 else None


def arc(c, o, r, a0, a1, col, w=4, al=1):
    k = c.c
    k.set_dash([])
    k.new_sub_path()
    (k.arc_negative if a1 > a0 else k.arc)(o[0], o[1], r, -a0, -a1)
    c.col(col, al)
    k.set_line_width(w)
    k.stroke()


def rot(p, a):
    return (p[0] * c_(a) - p[1] * s_(a), p[0] * s_(a) + p[1] * c_(a))


def do_(which):
    return lambda n: not which or n in which


def trim(im, p=6):
    ys, xs = np.where(im[..., 3] > 4)
    return im[max(0, ys.min() - p) : ys.max() + p, max(0, xs.min() - p) : xs.max() + p]


def poly(c, pts, fill, a=1):
    k = c.c
    k.move_to(*pts[0])
    [k.line_to(*p) for p in pts[1:]]
    k.close_path()
    c.col(fill, a)
    k.fill()
