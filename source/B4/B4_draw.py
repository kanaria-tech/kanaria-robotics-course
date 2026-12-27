"""The robot and the door of lecture B4 as flat drawings, seen from above and from the side. Used by all picture scripts of B4.
Lengths in metres, the same numbers as in the exercise "Through the door"."""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B4']
import start  # noqa: E402,F401
from cv import ACT, AMB, BLUE, Cv, GRN, GRY, INK, LINE, LT, RED, SENSE, THINK, WHITE  # noqa: E402,F401

L, R, BAR, HINGE = 0.45, 0.80, 0.06, 0.45
DOORC = (0.55, 0.70, 0.78)
BODY = (0.80, 0.84, 0.87)
DARK = (0.17, 0.23, 0.28)
WALL = (0.72, 0.76, 0.79)
SKIN = (0.86, 0.70, 0.58)


def bar(a):
    """Place of the bar when the door is open by a (rad)."""
    return R * math.sin(a) - BAR * math.cos(a), HINGE - R * math.cos(a) - BAR * math.sin(a)


def inverse(sx, sy, hx, hy, side=1):
    """Elbow of the arm. side = 1: elbow to the right of the line from shoulder to hand (as in the exercise)."""
    dx, dy = hx - sx, hy - sy
    d = min(math.hypot(dx, dy), 2 * L - 1e-6)
    q2 = math.acos(max(-1, min(1, (d * d - 2 * L * L) / (2 * L * L))))
    a = math.atan2(dy, dx) - side * q2 / 2
    return sx + L * math.cos(a), sy + L * math.sin(a)


class View:
    """Maps metres to pixels. x to the right, y (or z) upwards."""

    def __init__(s, c, x0, y0, scale):
        s.c, s.x0, s.y0, s.k = c, x0, y0, scale

    def __call__(s, x, y):
        return s.x0 + s.k * x, s.y0 - s.k * y

    def line(s, pts, col=INK, w=2, **k):
        s.c.line([s(*p) for p in pts], col, w, **k)

    def circ(s, x, y, r, **k):
        s.c.circ(*s(x, y), r * s.k, **k)

    def box(s, cx, cy, w, h, ang=0.0, fill=None, stroke=None, lw=2, a=1.0):
        co, si = math.cos(ang), math.sin(ang)
        p = [(cx + u * w / 2 * co - v * h / 2 * si, cy + u * w / 2 * si + v * h / 2 * co) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        s.c.line([s(*q) for q in p], stroke or fill, lw if stroke else 0.5, close=True, fill=fill, a=a)

    def arrow(s, x1, y1, x2, y2, col=INK, w=5, hd=20):
        s.c.arrow(*s(x1, y1), *s(x2, y2), col, w, hd)

    def text(s, x, y, t, size=38, col=INK, **k):
        return s.c.text(*s(x, y), t, size, col, **k)

    def arc(s, x, y, r, a0, a1, col=INK, w=4, n=60, **k):
        s.line([(x + r * math.cos(a0 + (a1 - a0) * i / n), y + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], col, w, **k)


# ------------------------------------------------------------------ seen from above
def door_top(v, angle, a=1.0, wall=True, handle=True, near=1.6):
    if wall:
        v.box(0, HINGE + near / 2, 0.10, near, fill=WALL)
        v.box(0, -HINGE - near / 2, 0.10, near, fill=WALL)
    s, c = math.sin(angle), math.cos(angle)
    v.box(0.45 * s, HINGE - 0.45 * c, 0.04, 0.90, angle, fill=DOORC, a=a)
    if handle:
        bx, by = bar(angle)
        v.line([(R * s, HINGE - R * c), (bx, by)], AMB, max(2, 0.018 * v.k), a=a)
        v.circ(bx, by, 0.026, fill=AMB, a=a)
    v.circ(0, HINGE, 0.03, fill=INK, a=a)


def circle_of_handle(v, a0=0.0, a1=math.pi / 2, col=GRN, w=6, dash=None, a=1.0):
    v.line([bar(a0 + (a1 - a0) * i / 60) for i in range(61)], col, w, dash=dash, a=a)


def robot_top(v, x, y, hand=None, th=0.0, a=1.0, lean=0.0, side=1, arm=True, elbow=None):
    co, si = math.cos(th), math.sin(th)

    def at(u, w):
        return x + u * co - w * si, y + u * si + w * co

    for u in (-0.2, 0.2):
        for w in (-0.23, 0.23):
            v.box(*at(u, w), 0.16, 0.04, th, fill=DARK, a=a)
    v.box(x, y, 0.50, 0.42, th, fill=(0.30, 0.37, 0.42), a=a)
    v.box(*at(0.235, 0), 0.02, 0.30, th, fill=SENSE, a=a)
    s = at(lean, 0)
    v.box(*s, 0.18, 0.26, th, fill=BODY, a=a)
    if arm and hand:
        e = elbow or inverse(*s, *hand, side=side)
        v.line([s, e, hand], ACT, 0.055 * v.k, a=a)
        v.circ(*s, 0.05, fill=DARK, a=a)
        v.circ(*e, 0.04, fill=DARK, a=a)
        v.circ(*hand, 0.032, fill=SENSE, a=a)
    return s


# ------------------------------------------------------------------ seen from the side (x to the right, z upwards)
def robot_side(v, x, lean=0.0, reach=0.60, tilt=0.0, a=1.0, hand=True, pivot=-0.2):
    """tilt > 0: tips backwards over the back wheels (radians)."""
    px = x + pivot
    co, si = math.cos(tilt), math.sin(tilt)

    def at(u, z):
        du = x + u - px
        return px + du * co - z * si, du * si + z * co

    def quad(u, z, w, h, col):
        p = [at(u + i * w / 2, z + j * h / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        v.c.line([v(*q) for q in p], col, 0.5, close=True, fill=col, a=a)

    quad(lean, 0.65, 0.18, 0.62, BODY)
    quad(0, 0.20, 0.50, 0.16, (0.30, 0.37, 0.42))
    quad(0.252, 0.22, 0.016, 0.05, SENSE)
    for u in (-0.2, 0.2):
        v.circ(*at(u, 0.08), 0.08, fill=DARK, a=a)
        v.circ(*at(u, 0.08), 0.03, fill=AMB, a=a)
    s = at(lean, 1.0)
    quad(lean, 0.98, 0.12, 0.05, DARK)
    if hand:
        h = (x + reach, 1.0) if tilt == 0 else (at(reach, 1.0))
        v.line([s, h], ACT, 0.05 * v.k, a=a)
        v.circ(*h, 0.032, fill=SENSE, a=a)
        return s, h
    return s, None


def com(v, x, z, r=0.04):
    """Centre of mass: black and white disc."""
    k, (px, py), q = v.c.c, v(x, z), r * v.k
    v.c.circ(px, py, q, fill=WHITE, stroke=INK, w=3)
    for a in (0, math.pi):
        k.move_to(px, py)
        k.arc(px, py, q, a, a + math.pi / 2)
        k.close_path()
        v.c.col(INK)
        k.fill()


def person_side(v, foot, hip, shoulder, hand, head=None, col=(0.36, 0.42, 0.50), a=1.0, foot2=None, w=0.075, knee=None):
    """A simple person: feet, hip, shoulder, hand (m)."""
    for f in [foot] + ([foot2] if foot2 else []):
        kx = (f[0] + hip[0]) / 2 + 0.03 if knee is None else knee
        v.line([(f[0], f[1] + 0.06), (kx, (f[1] + hip[1]) / 2 + 0.02), hip], col, w * 1.1 * v.k, a=a)
        v.line([(f[0] - 0.06, f[1] + 0.03), (f[0] + 0.17, f[1] + 0.03)], DARK, 0.055 * v.k, a=a)
    v.line([hip, shoulder], col, w * 1.9 * v.k, a=a)
    e = ((shoulder[0] + hand[0]) / 2, (shoulder[1] + hand[1]) / 2 - 0.05)
    v.line([shoulder, e, hand], SKIN, w * 0.75 * v.k, a=a)
    head = head or (shoulder[0] + 0.03, shoulder[1] + 0.22)
    v.circ(*head, 0.105, fill=SKIN, a=a)


def save(c, name, folder='pictures'):
    import cv2

    fn = f'{ROOT}/{folder}/{name}.png'
    cv2.imwrite(fn, c.arr()[..., ::-1])
    print(name, f'{c.w}x{c.h}')
    return fn
