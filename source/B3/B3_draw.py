"""Things that many pictures of lecture B3 need: pin, block with a hole, fingers, key, block from above, small charts.
Pixels, y down. Every function takes k = pixels per millimetre."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B3']
names = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
import start
from canvas2d import *

do = lambda n: not names or n in names
STEEL = (0.74, 0.78, 0.82)
STEEL2 = (0.60, 0.66, 0.71)
BLOCK = (0.55, 0.66, 0.76)
BLOCK2 = (0.40, 0.51, 0.62)
WOOD = (0.86, 0.72, 0.53)
WOOD2 = (0.66, 0.49, 0.33)
BRASS = (0.88, 0.66, 0.20)
AMB2 = (0.65, 0.42, 0.02)   # dark yellow, readable on white
CONE = (0.95, 0.66, 0.23)
rd = lambda f: json.load(open(ROOT + '/B3/' + f)) if os.path.exists(ROOT + '/B3/' + f) else {}


def save(n, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + n, a[..., ::-1], [1, 94] if n.endswith('jpg') else [])
    print(n, a.shape[1], 'x', a.shape[0])


def film(name, frames, fps=15, colors=128, hold=0, first=0):
    write_gif(frames, GIF + name, fps, colors, hold_last=hold, hold_first=first)
    n = len(frames)
    fr = [cv2.resize(frames[int(i * (n - 1) / 3)], None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA) for i in range(4)]
    cv2.imwrite('/tmp/robotics/B3/pv_' + name[:-4] + '.png', np.vstack([np.hstack(fr[:2]), np.hstack(fr[2:])])[..., ::-1])


def ease(u):
    return (1 - math.cos(pi * min(1, max(0, u)))) / 2


def local(tip, a, k):
    """coordinates along (up) and across a pin whose tip is at 'tip' (pixels) and that leans by a (radians, positive: top to the right)"""
    u, n = np.array([s_(a), -c_(a)]), np.array([c_(a), s_(a)])
    return lambda x, y: tuple(np.array(tip) + k * (x * n + y * u))


def pin(c, tip, a, k, r=10.0, long=50.0, edge=1.0, lines=True, fill=STEEL, al=1):
    """pin from the side, with a rounded edge and orange lines 10, 20 and 30 mm above the tip"""
    P = local(tip, a, k)
    arc_ = [(r - edge + edge * s_(t), edge - edge * c_(t)) for t in np.linspace(0, pi / 2, 7)]
    pts = [(-x, y) for x, y in arc_[::-1]] + arc_ + [(r, long), (-r, long)]
    c.line([P(*q) for q in pts], INK, 2.5, al, close=True, fill=fill)
    if lines:
        for z, w in ((10, 2.5), (20, 2.5), (30, 5)):
            if z < long:
                c.line([P(-r, z), P(r, z)], ACT, w * max(1, k / 6), al)
    return P


def fingers(c, tip, a, k, r=10.0, z=30.0, h=26.0, open_=0.0):
    """two fingers that hold the pin, from z to z + h above the tip"""
    P = local(tip, a, k)
    for s in (-1, 1):
        for w0, w1, col in ((0, 3, SENSE), (3, 14, INK)):
            x0, x1 = s * (r + open_ + w0), s * (r + open_ + w1)
            lo = 0 if col == SENSE else 4
            poly(c, [P(x0, z + lo * 0), P(x1, z), P(x1, z + h), P(x0, z + h)], col)


def block_cut(c, x0, y0, k, hole=10.3, depth=30.0, half=45.0, bottom=8.0, fill=BLOCK):
    """the block cut through the middle of its hole. x0: middle of the hole, y0: its top (pixels)"""
    for s in (-1, 1):
        a, b = sorted((x0 + s * hole * k, x0 + s * half * k))
        poly(c, [(a, y0), (b, y0), (b, y0 + depth * k), (a, y0 + depth * k)], fill)
    poly(c, [(x0 - half * k, y0 + depth * k - 1), (x0 + half * k, y0 + depth * k - 1), (x0 + half * k, y0 + (depth + bottom) * k), (x0 - half * k, y0 + (depth + bottom) * k)], fill)
    c.line([(x0 - half * k, y0), (x0 - hole * k, y0), (x0 - hole * k, y0 + depth * k), (x0 + hole * k, y0 + depth * k), (x0 + hole * k, y0), (x0 + half * k, y0)], INK, 3)


def key(c, x, y, a, k, col=BRASS, al=1):
    """a door key, 60 mm long, seen from its flat side. (x, y): its tip in pixels, a: direction from bow to tip"""
    u, n = np.array([c_(a), s_(a)]), np.array([-s_(a), c_(a)])
    P = lambda s, t: tuple(np.array([x, y]) + k * (s * u + t * n))
    poly(c, [P(0, 0), P(-3, -3.6), P(-40, -3.6), P(-40, 3.6), P(-34, 3.6), P(-31, 3.6), P(-29, 6.8), P(-26, 6.8), P(-25, 4.6), P(-22, 4.6), P(-20, 7.6), P(-17, 7.6), P(-15, 5.2), P(-12, 5.2), P(-10, 7.2), P(-7, 7.2), P(-5, 3.6), P(-3, 3.6)], col, al)
    m = P(-50, 0)
    c.circ(*m, 13 * k, fill=col, a=al)
    c.circ(*m, 5 * k, fill=WHITE, a=al)


def top_block(c, x, y, a, k, size=(120, 80), fill=WOOD, al=1, mark=True):
    """the wooden block from above; (x, y): its middle in pixels, a: angle (positive: to the left, as in mathematics)"""
    q = [rot((sx * size[0] / 2 * k, sy * size[1] / 2 * k), -a) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.line([(x + p[0], y + p[1]) for p in q], INK, 3, al, close=True, fill=fill)
    if mark:
        c.circ(x, y, 7, fill=INK, a=al)


def text_box(c, x, y, lines, size=34, col=INK, al='l', step=1.25, bold_first=False):
    for i, t in enumerate(lines):
        c.text(x, y + i * size * step, t, size, col, bold_first and i == 0, al)


class Chart:
    """a small chart inside a picture"""

    def __init__(s, c, x, y, w, h, x0, x1, y0, y1, xt='', yt='', xs=(), ys=(), size=30, fmt=lambda v: f'{v:g}'):
        s.c, s.f = c, lambda a, b: (x + w * (a - x0) / (x1 - x0), y + h - h * (b - y0) / (y1 - y0))
        for v in ys:
            q = s.f(x0, v)
            c.line([q, (x + w, q[1])], LINE, 1.5)
            c.text(x - 12, q[1] + size * 0.33, mi(fmt(v)), size, GRY, False, 'r')
        for v in xs:
            q = s.f(v, y0)
            c.text(q[0], y + h + size * 1.15, mi(fmt(v)), size, GRY, False, 'c')
        c.line([(x, y + h), (x + w, y + h)], INK, 2.5)
        if xt:
            c.text(x + w / 2, y + h + size * 2.35, xt, size, INK, False, 'c')
        if yt:
            c.text(x - 4, y - size * 0.6, yt, size, INK, False, 'l')

    def line(s, xs, ys, col, w=5, a=1, dash=None):
        if len(xs) > 1:
            s.c.line([s.f(a_, b) for a_, b in zip(xs, ys)], col, w, a, dash)

    def dots(s, xs, ys, col, r=9):
        for a, b in zip(xs, ys):
            s.c.circ(*s.f(a, b), r, fill=col)
