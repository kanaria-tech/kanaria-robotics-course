"""C8: drawing helpers for the pictures and animations of this lecture: the museum at night, statue and vase, belief bars, charts."""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C8', ROOT + '/C4']
import start  # noqa: E402,F401  goes to the main folder, makes the folders for results and temporary files
from canvas2d import *  # noqa: E402,F403
import numpy as np  # noqa: E402
from C8_model import *  # noqa: E402,F403
from C4_shared_slam_2d import CENTER, STUBS  # noqa: E402

NUM = json.load(open(ROOT + '/C8/C8_numbers.json'))
EXP = json.load(open(ROOT + '/C8/C8_explore.json'))
NIGHT = (0.125, 0.180, 0.225)                      # the dark blue of the opener slides
STONE = (0.62, 0.58, 0.48)
VASE = (0.72, 0.36, 0.22)
REDA = (0.78, 0.16, 0.12)
num = lambda v, d=0: f'{v:,.{d}f}'.replace('-', '−')
mix = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def night(W=1140, H=1180):
    c = Cv(W, H, NIGHT)
    return c


def save(c, name):
    cv2.imwrite(AS + 'C8_' + name + '.png', c.arr()[..., ::-1])
    print(name, c.w, c.h)


def gif(fr, name, fps, colours=64, **k):
    f = GIF + 'C8_' + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    n = len(fr) + k.get('hold_last', 0) + k.get('hold_first', 0)
    print(name, n, 'pictures', f'{n / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


def many(c, x, y, parts, size):
    """several pieces of text in one line: [(text, colour, bold), ...]"""
    for t, col, b in parts:
        x += c.text(x, y, t, size, col, b)
    return x


# ---------------------------------------------------------------- things
def statue(c, x, y, h, col=STONE, a=1):
    """a figure on a block. y: floor, h: height"""
    u = h / 10
    c.rrect(x - 2.2 * u, y - 3 * u, 4.4 * u, 3 * u, 0.4 * u, fill=mix(col, WHITE, 0.45), a=a)
    c.line([(x - 0.7 * u, y - 3 * u), (x - 0.35 * u, y - 5.6 * u), (x + 0.35 * u, y - 5.6 * u), (x + 0.7 * u, y - 3 * u)], col, 0.8 * u, a)
    c.rrect(x - 1.0 * u, y - 7.9 * u, 2 * u, 2.9 * u, 0.7 * u, fill=col, a=a)
    c.line([(x + 0.7 * u, y - 7.4 * u), (x + 2.3 * u, y - 9.2 * u)], col, 0.65 * u, a)
    c.line([(x - 0.8 * u, y - 7.4 * u), (x - 1.8 * u, y - 5.7 * u)], col, 0.65 * u, a)
    c.circ(x, y - 8.9 * u, 0.95 * u, fill=col, a=a)


def vase(c, x, y, h, col=VASE, a=1):
    u = h / 10
    c.rrect(x - 2.2 * u, y - 3 * u, 4.4 * u, 3 * u, 0.4 * u, fill=mix(STONE, WHITE, 0.45), a=a)
    k = c.c
    k.move_to(x - 0.9 * u, y - 3 * u)
    k.curve_to(x - 2.9 * u, y - 5.0 * u, x - 2.3 * u, y - 7.4 * u, x - 0.75 * u, y - 8.0 * u)
    k.line_to(x - 1.15 * u, y - 9.4 * u)
    k.line_to(x + 1.15 * u, y - 9.4 * u)
    k.line_to(x + 0.75 * u, y - 8.0 * u)
    k.curve_to(x + 2.3 * u, y - 7.4 * u, x + 2.9 * u, y - 5.0 * u, x + 0.9 * u, y - 3 * u)
    k.close_path()
    c.col(col, a)
    k.fill()
    c.line([(x - 1.95 * u, y - 5.9 * u), (x + 1.95 * u, y - 5.9 * u)], mix(col, WHITE, 0.55), 0.35 * u, a)


def tick(c, x, y, r=16, good=True):
    """a round mark: tick or cross, so that colour is not the only sign"""
    c.circ(x, y, r, fill=GRN if good else REDA)
    if good:
        c.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .38), (x + r * .48, y - r * .36)], WHITE, r * .22)
    else:
        for d in (-1, 1):
            c.line([(x - r * .35, y - d * r * .35), (x + r * .35, y + d * r * .35)], WHITE, r * .22)


def bell(c, x, y, r, col=REDA):
    """an alarm bell"""
    k = c.c
    k.move_to(x - r, y + 0.55 * r)
    k.curve_to(x - 0.7 * r, y + 0.2 * r, x - 0.8 * r, y - r, x, y - r)
    k.curve_to(x + 0.8 * r, y - r, x + 0.7 * r, y + 0.2 * r, x + r, y + 0.55 * r)
    k.close_path()
    c.col(col)
    k.fill()
    c.circ(x, y + 0.75 * r, 0.24 * r, fill=col)


def person(c, x, y, h, col=AMB):
    """a person from the front, y: floor"""
    u = h / 10
    c.circ(x, y - 8.4 * u, 1.5 * u, fill=col)
    k = c.c
    k.move_to(x - 2.6 * u, y)
    k.curve_to(x - 2.8 * u, y - 5.2 * u, x - 1.6 * u, y - 6.4 * u, x, y - 6.4 * u)
    k.curve_to(x + 1.6 * u, y - 6.4 * u, x + 2.8 * u, y - 5.2 * u, x + 2.6 * u, y)
    k.close_path()
    c.col(col)
    k.fill()


# ---------------------------------------------------------------- the museum of C4 (16 m x 10 m) from above
class Plan:
    """v = Plan(c, x, y, s): x, y = upper left corner on the picture, s = pixels per metre. v(p) turns metres into pixels"""

    def __init__(s, c, x, y, m, dark=False, wings=True, names=True, size=27, exhibits=True):
        s.c, s.x, s.y, s.m = c, x, y, m
        ink = WHITE if dark else INK
        floor = mix(NIGHT, WHITE, 0.10) if dark else WHITE
        c.rrect(x - 4, y - 4, 16 * m + 8, 10 * m + 8, 4, fill=floor, stroke=ink, lw=5)
        if wings:
            c.rrect(*s((0.12, 6.0)), 2.5 * m, 2.0 * m, 8, fill=GRN, a=0.30)
            a, b = s((11, 9.94)), s((15.94, 0.06))
            c.rrect(a[0], a[1], b[0] - a[0], b[1] - a[1], 4, fill=REDA, a=0.13)
            for y0, y1 in ((0.1, 2.5), (7.5, 9.9)):
                c.line([s((11, y0)), s((11, y1))], REDA, 4, dash=[3, 9])
        a = s((5, 6.4))
        c.rrect(a[0], a[1], 6 * m, 2.8 * m, 4, fill=mix(floor, GRY, 0.45), stroke=ink, lw=3)
        for i in range(0, len(STUBS), 4):
            q = np.asarray(STUBS[i:i + 4]).reshape(-1, 2)
            (x0, y0), (x1, y1) = q.min(0), q.max(0)
            u, w = s((x0, y1)), s((x1, y0))
            c.rrect(u[0], u[1], max(4, w[0] - u[0]), max(4, w[1] - u[1]), 1, fill=ink)
        if exhibits:
            statue(c, *s((8, 8.62)), 1.25 * m, STONE if not dark else mix(STONE, WHITE, 0.35))
            vase(c, *s((8, 0.12)), 1.15 * m)
        if names:
            for t, p in (('north hall', (5.3, 6.62)), ('south hall', (5.3, 3.05))):
                c.text(*s(p), t, size, ink)
            c.text(*s((8, 4.8)), 'office', size, ink, al='c')
            c.text(*s((1.37, 4.75)), 'workshop', size, mix(GRN, INK, 0.25) if not dark else mix(GRN, WHITE, 0.4), True, al='c')
            c.text(*s((13.5, 4.75)), 'alarm', size, REDA if not dark else mix(REDA, WHITE, 0.45), True, al='c')

    def __call__(s, p):
        return s.x + p[0] * s.m, s.y + (10 - p[1]) * s.m

    def bot(s, x, y, deg, r=None, a=1, body=INK, eye=SENSE):
        s.c.bot(*s((x, y)), -math.radians(deg), r or 0.42 * s.m, body, a, eye)


# ---------------------------------------------------------------- the belief
def beliefs(c, x, y, w, h, b, size=30, words=True, digits=0, light=False):
    """two violet bars, one for each hall; statue and vase below. y: foot of the bars"""
    ink = WHITE if light else INK
    k = w * 0.36
    for i, p in enumerate((b, 1 - b)):
        X = x + w * (0.25 + 0.5 * i)
        c.rrect(X - k / 2, y - h, k, h, 6, fill=THINK, a=0.13 if not light else 0.30)
        if p > 0.004:
            c.rrect(X - k / 2, y - h * p, k, h * p, min(6, h * p / 2), fill=THINK if not light else mix(THINK, WHITE, 0.25))
        c.text(X, y - h * p - 12, f'{100 * p:.{digits}f}%', size + 4, ink, True, al='c')
        (statue if i == 0 else vase)(c, X, y + size * 2.5, size * 2.2)
        if words:
            c.text(X, y + size * 3.7, ('north', 'south')[i], size, ink, al='c')


def bubble(c, x, y, w, h, t, col, size=30, tip=None):
    c.rrect(x, y, w, h, h * 0.3, fill=WHITE, stroke=col, lw=4)
    if tip:
        c.line([(x + w * .4, y + h), tip, (x + w * .55, y + h)], col, 4, fill=WHITE)
        c.line([(x + w * .4 + 3, y + h), (x + w * .55 - 3, y + h)], WHITE, 7)
    c.text(x + w / 2, y + h / 2 + size * .33, t, size, col, True, al='c')


# ---------------------------------------------------------------- charts
class Axes:
    def __init__(s, c, x, y, w, h, x0, x1, y0, y1, size=29, logx=False, logy=False):
        s.c, s.x, s.y, s.w, s.h, s.l, s.size, s.logx, s.logy = c, x, y, w, h, (x0, x1, y0, y1), size, logx, logy

    def __call__(s, px, py):
        x0, x1, y0, y1 = s.l
        u = math.log(px / x0) / math.log(x1 / x0) if s.logx else (px - x0) / (x1 - x0)
        v = math.log(py / y0) / math.log(y1 / y0) if s.logy else (py - y0) / (y1 - y0)
        return s.x + s.w * u, s.y + s.h * (1 - v)

    def frame(s, xt=(), yt=(), xname='', yname='', xf=None, yf=None, grid=True):
        c = s.c
        for v in yt:
            Y = s(s.l[0], v)[1]
            if grid:
                c.line([(s.x, Y), (s.x + s.w, Y)], LINE, 1.6)
            c.text(s.x - 10, Y + s.size * .33, (yf or num)(v), s.size, GRY, al='r')
        for v in xt:
            X = s(v, s.l[2])[0]
            c.line([(X, s.y + s.h), (X, s.y + s.h + 8)], GRY, 2)
            c.text(X, s.y + s.h + 12 + s.size * .85, (xf or num)(v), s.size, GRY, al='c')
        c.line([(s.x, s.y + s.h), (s.x + s.w, s.y + s.h)], GRY, 2.5)
        if xname:
            c.text(s.x + s.w / 2, s.y + s.h + 14 + 2.1 * s.size, xname, s.size + 1, INK, al='c')
        if yname:
            c.text(s.x - 6, s.y - 18, yname, s.size + 1, INK)

    def line(s, xs, ys, col=INK, w=4, a=1, dash=None):
        s.c.line([s(p, q) for p, q in zip(xs, ys)], col, w, a, dash)

    def dots(s, xs, ys, r=8, fill=INK, stroke=WHITE, a=1):
        for p, q in zip(xs, ys):
            s.c.circ(*s(p, q), r, fill=fill, stroke=stroke, w=2, a=a)

    def bars(s, xs, ys, w, col, a=1, base=0):
        for x, y in zip(xs, ys):
            (u, v), (_, z) = s(x, y), s(x, base)
            if z - v > 0.5:
                s.c.rrect(u - w / 2, v, w, z - v, min(5, (z - v) / 2, w / 2), fill=col, a=a)
