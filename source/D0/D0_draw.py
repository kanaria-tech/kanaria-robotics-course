"""D0: drawing helpers for the pictures and animations of this lecture: the table with the cup, the row of 16 pixels, the hand, charts, weights."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D0']
import start  # noqa: E402,F401  goes to the main folder, makes the folders for results and temporary files
from canvas2d import *  # noqa: E402,F403
import json  # noqa: E402

import numpy as np  # noqa: E402
from D0_world import K  # noqa: E402

PLUS, MINUS = ACT, THINK                                      # weights: orange plus, violet minus, as in D4.1
CUPS = K.COLOURS
GREEN_CUP = (0.15, 0.60, 0.25)
BROWN = (0.45, 0.42, 0.38)
NUM = json.load(open(ROOT + '/D0/D0_numbers.json'))
RUN = json.load(open(ROOT + '/D0/D0_exercise_many_starts.json'))
num = lambda v, d=0: (lambda t: t[1:] if t[0] == '-' and float(t.replace(',', '')) == 0 else t.replace('-', '−'))(f'{v:,.{d}f}')


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def save(c, name):
    cv2.imwrite(AS + 'D0_' + name + '.png', c.arr()[..., ::-1])
    print(name, c.w, c.h)


def gif(fr, name, fps, colours=64, **k):
    f = GIF + 'D0_' + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    n = len(fr) + k.get('hold_last', 0) + k.get('hold_first', 0)
    print(name, n, 'pictures', f'{n / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


def mix(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def many(c, x, y, parts, size):
    """several pieces of text in one line: [(text, colour, bold), ...]"""
    for t, col, b in parts:
        x += c.text(x, y, t, size, col, b)
    return x


# ---------------------------------------------------------------- the world
def cup(c, x, y, mm, colour, a=1, mh=None):
    """x: middle, y: table, mm: pixels per millimetre (mh: for the height). 80 mm wide"""
    top, foot, h = 40 * mm, 30 * mm, 66 * (mh or mm)
    c.line([(x - top, y - h), (x + top, y - h), (x + foot, y), (x - foot, y)], mix(colour, (0, 0, 0), 0.25), 2, a, close=True, fill=colour)
    if a == 1:
        c.line([(x - top, y - h), (x + top, y - h)], mix(colour, (1, 1, 1), 0.35), 7 * mm / 2)


def box(c, x, y, mm, colour, a=1):
    c.rrect(x - 20 * mm, y - 40 * mm, 40 * mm, 40 * mm, 3, fill=colour, stroke=mix(colour, (0, 0, 0), 0.25), a=a)


def hand(c, x, y, mm, col=INK, a=1, up=0, mh=None):
    """open hand from the side: 10 mm of room on both sides of the cup. y: table"""
    mh = mh or mm
    w, t, top, low = 50 * mm, 9 * mh, y - 96 * mh - up, y - 30 * mh - up
    c.rrect(x - w - t, top, 2 * w + 2 * t, t, 3, fill=col, a=a)
    for q in (x - w - t, x + w):
        c.rrect(q, top, t, low - top, 3, fill=col, a=a)
    c.rrect(x - t * 0.7, top - 20 * mh, t * 1.4, 22 * mh, 3, fill=col, a=a)


def table(c, x, y, mm, h=12, col=BROWN):
    c.rrect(x, y, 320 * mm, h, 4, fill=col)


def row(c, x, y, s, picture, gap=3, h=None, mark=None):
    """16 pixels in their colours. picture: 48 numbers. s: distance from pixel to pixel"""
    p = np.asarray(picture).reshape(3, 16)
    for i in range(16):
        c.rrect(x + i * s + gap / 2, y, s - gap, h or s - gap, 4, fill=tuple(np.clip(p[:, i], 0, 1)))
        if mark is not None and mark[i]:
            c.rrect(x + i * s + gap / 2 - 1, y - 1, s - gap + 2, (h or s - gap) + 2, 5, stroke=mark if isinstance(mark, tuple) else ACT, lw=5)


def scale(c, x, y, mm, step=80, size=27, last=' mm', col=GRY):
    for v in range(0, 321, step):
        c.line([(x + v * mm, y), (x + v * mm, y + 10)], col, 2)
        c.text(x + v * mm, y + 36, f'{v}{last if v == 320 else ""}', size, col, al='c')


def weights(c, x, y, s, w, top, gap=2, h=None, line=True):
    """one row of 16 weights as squares: orange plus, violet minus, strong colour = large"""
    for i, v in enumerate(w):
        t = min(1, abs(v) / top)
        c.rrect(x + i * s + gap / 2, y, s - gap, (h or s) - gap, 4, fill=mix(WHITE, PLUS if v > 0 else MINUS, t ** 0.8), stroke=LINE if line else None, lw=1.5)


def tick(c, x, y, r=16, good=True):
    """a round mark: tick or cross, so that colour is not the only sign"""
    c.circ(x, y, r, fill=GRN if good else ACT)
    if good:
        c.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .38), (x + r * .48, y - r * .36)], WHITE, r * .22)
    else:
        for d in (-1, 1):
            c.line([(x - r * .35, y - d * r * .35), (x + r * .35, y + d * r * .35)], WHITE, r * .22)


# ---------------------------------------------------------------- charts
class Axes:
    def __init__(s, c, x, y, w, h, x0, x1, y0, y1, size=27, logx=False):
        s.c, s.x, s.y, s.w, s.h, s.l, s.size = c, x, y, w, h, (x0, x1, y0, y1), size
        s.logx = logx

    def __call__(s, px, py):
        x0, x1, y0, y1 = s.l
        u = (np.log(px / x0) / np.log(x1 / x0)) if s.logx else (px - x0) / (x1 - x0)
        return s.x + s.w * u, s.y + s.h * (1 - (py - y0) / (y1 - y0))

    def frame(s, xt=(), yt=(), xname='', yname='', xf=None, yf=None, grid=True):
        c = s.c
        for v in yt:
            X, Y = s.x, s(s.l[0], v)[1]
            if grid:
                c.line([(X, Y), (X + s.w, Y)], LINE, 1.6)
            c.text(X - 10, Y + s.size * .33, (yf or num)(v), s.size, GRY, al='r')
        for v in xt:
            X = s(v, s.l[2])[0]
            c.line([(X, s.y + s.h), (X, s.y + s.h + 8)], GRY, 2)
            c.text(X, s.y + s.h + 12 + s.size * .85, (xf or num)(v), s.size, GRY, al='c')
        c.line([(s.x, s.y + s.h), (s.x + s.w, s.y + s.h)], GRY, 2.5)
        if xname:
            c.text(s.x + s.w / 2, s.y + s.h + 14 + 2.1 * s.size, xname, s.size + 1, INK, al='c')
        if yname:
            c.text(s.x - 6, s.y - 16, yname, s.size + 1, INK)

    def line(s, xs, ys, col=INK, w=4, a=1, dash=None):
        s.c.line([s(p, q) for p, q in zip(xs, ys)], col, w, a, dash)

    def dots(s, xs, ys, r=8, fill=INK, stroke=WHITE, a=1):
        for p, q in zip(xs, ys):
            s.c.circ(*s(p, q), r, fill=fill, stroke=stroke, w=2, a=a)

    def band(s, xs, lo, hi, col, a=0.18):
        p = [s(u, v) for u, v in zip(xs, lo)] + [s(u, v) for u, v in list(zip(xs, hi))[::-1]]
        k = s.c.c
        k.move_to(*p[0])
        [k.line_to(*q) for q in p[1:]]
        k.close_path()
        s.c.col(col, a)
        k.fill()
