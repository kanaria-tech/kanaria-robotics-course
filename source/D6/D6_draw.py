"""D6: drawing helpers for the pictures and animations of this lecture: the table from above, bears, pages with programs, frames from Webots."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D6', ROOT + '/webots_exercises/D6_dinner_for_two/controllers/waiter']
sys.dont_write_bytecode = True
import start  # noqa: E402,F401  goes to the main folder, makes the folders for results and temporary files
from canvas2d import *  # noqa: E402,F403
import json  # noqa: E402

import cairocffi  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402

PLATE, WOOD, TRAY = (0.985, 0.985, 0.975), (0.80, 0.64, 0.48), (0.44, 0.62, 0.79)
BOWL1, BOWL2 = (0.10, 0.56, 0.58), (0.90, 0.42, 0.27)
MAT1, MAT2 = (0.72, 0.88, 0.85), (0.98, 0.88, 0.70)
FUR1, FUR2 = (0.58, 0.40, 0.26), (0.80, 0.65, 0.46)
AMBD = (0.725, 0.466, 0.055)                                   # darker amber for text
NUM = json.load(open(ROOT + '/D6/D6_numbers.json'))
MANY = json.load(open(ROOT + '/D6/D6_many_scenes.json'))
MONO = 'Menlo'


def num(v, d=0):
    t = f'{v:,.{d}f}'
    return t[1:] if t[0] == '-' and float(t.replace(',', '')) == 0 else t.replace('-', '−')


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def save(c, name):
    cv2.imwrite(AS + 'D6_' + name + '.png', c.arr()[..., ::-1])
    print(name, c.w, c.h)


def gif(fr, name, fps, colours=64, **k):
    f = GIF + 'D6_' + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    n = len(fr) + k.get('hold_last', 0) + k.get('hold_first', 0)
    print(name, n, 'pictures', f'{n / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


def mix(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def pale(col, t=0.82):
    return mix(col, (1, 1, 1), t)


def many(c, x, y, parts, size):
    """several pieces of text in one line: [(text, colour, bold), ...]"""
    for t, col, b in parts:
        x += c.text(x, y, t, size, col, b)
    return x


def mono(c, x, y, t, size=26, col=INK, bold=False, al='l'):
    k = c.c
    k.select_font_face(MONO, cairocffi.FONT_SLANT_NORMAL, cairocffi.FONT_WEIGHT_BOLD if bold else cairocffi.FONT_WEIGHT_NORMAL)
    k.set_font_size(size)
    c.col(col)
    w = k.text_extents(t.replace(' ', 'x'))[4]
    k.move_to(x - (w / 2 if al == 'c' else w if al == 'r' else 0), y)
    k.show_text(t)
    return w


def code(c, x, y, w, lines, size=26, mark=None, step=1.42, numbers=False, pad=18, h=None, stroke=LINE, first=1):
    """A page with program text. mark: {line number: colour}. first: the number of the first line. Returns the y of every line."""
    mark, s = mark or {}, size * step
    h = h or len(lines) * s + 2 * pad
    c.rrect(x, y, w, h, 12, fill=WHITE, stroke=stroke, lw=2)
    at = []
    for i, t in enumerate(lines):
        yy = y + pad + s * (i + .72)
        if i + first in mark:
            c.rrect(x + 6, yy - size * .33 - s * .47, w - 12, s * .94, 6, fill=pale(mark[i + first], .72))
        x0 = x + pad
        if numbers:
            mono(c, x0 + size * 1.2, yy, str(i + first), size * .8, GRY, al='r')
            x0 += size * 1.8
        t0, cut, rest = t.partition('#')
        wd = mono(c, x0, yy, t0, size, INK)
        if cut:
            mono(c, x0 + wd, yy, '#' + rest, size, GRY)
        at.append(yy)
    return at


def tick(c, x, y, r=16, good=True):
    """a round mark: tick or cross, so that colour is not the only sign"""
    c.circ(x, y, r, fill=GRN if good else ACT)
    if good:
        c.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .38), (x + r * .48, y - r * .36)], WHITE, r * .22)
    else:
        for d in (-1, 1):
            c.line([(x - r * .35, y - d * r * .35), (x + r * .35, y + d * r * .35)], WHITE, r * .22)


def stop(c, x, y, r=16):
    """refused: an amber sign with a bar"""
    c.circ(x, y, r, fill=AMB)
    c.rrect(x - r * .55, y - r * .16, r * 1.1, r * .32, 2, fill=WHITE)


def star(c, x, y, r, col=ACT, n=11):
    p = []
    for i in range(2 * n):
        a, q = math.pi * i / n + .1, r if i % 2 == 0 else r * .55
        p.append((x + q * math.cos(a), y + q * math.sin(a)))
    c.line(p, mix(col, (0, 0, 0), .15), 2, close=True, fill=col)


def bubble(c, x, y, w, h, lines, size=30, tip=None, col=WHITE, edge=GRY, tcol=INK, bold=False, al='l'):
    """a speech bubble. tip: the point of its tail"""
    side = tip and y < tip[1] < y + h                           # the tail comes out of the left or right side
    if side:
        bx, by = x if tip[0] < x else x + w, min(max(tip[1], y + 38), y + h - 38)
        a, b = (bx, by - 18), (bx, by + 18)
    elif tip:
        bx, by = min(max(tip[0], x + 40), x + w - 40), y + h if tip[1] > y + h else y
        a, b = (bx - 18, by), (bx + 18, by)
    if tip:
        c.line([a, tip, b], edge, 2.5, close=True, fill=col)
    c.rrect(x, y, w, h, 18, fill=col, stroke=edge, lw=2.5)
    if tip:
        c.line([(a[0] + (0 if side else 3), a[1] + (3 if side else 0)), (b[0] - (0 if side else 3), b[1] - (3 if side else 0))], col, 6)
    s = size * 1.25
    y0 = y + h / 2 - s * (len(lines) - 1) / 2 + size * .33
    for i, t in enumerate(lines):
        c.text(x + (w / 2 if al == 'c' else 24), y0 + i * s, t, size, tcol, bold, al)


def bear(c, x, y, r, fur=FUR1, scarf=SENSE, mood=1, look=0):
    """head of a bear from the front. mood 1: happy, -1: sad, 0: neither. look: -1 left, 1 right"""
    dark = mix(fur, (0, 0, 0), .25)
    for d in (-1, 1):
        c.circ(x + d * r * .72, y - r * .72, r * .36, fill=fur, stroke=dark, w=2)
        c.circ(x + d * r * .72, y - r * .72, r * .18, fill=mix(fur, WHITE, .5))
    c.rrect(x - r * .75, y + r * .72, r * 1.5, r * .36, r * .15, fill=scarf)
    c.circ(x, y, r, fill=fur, stroke=dark, w=2)
    k = look * r * .12
    c.circ(x + k, y + r * .34, r * .44, fill=mix(fur, WHITE, .72))
    c.circ(x + k, y + r * .16, r * .13, fill=INK)
    for d in (-1, 1):
        c.circ(x + d * r * .36 + k, y - r * .16, r * .10, fill=INK)
    q = c.c
    q.new_path()
    if mood:
        yy = y + r * (.32 if mood > 0 else .66)
        q.arc(x + k, yy, r * .2, *((.25, math.pi - .25) if mood > 0 else (math.pi + .3, 2 * math.pi - .3)))
    else:
        q.move_to(x + k - r * .15, y + r * .48)
        q.line_to(x + k + r * .15, y + r * .48)
    c.col(INK)
    q.set_line_width(max(2, r * .06))
    q.stroke()


def page(c, x, y, w, h, col=GRY, lines=7, mark=None, head=None, seed=1):
    """a small sheet with lines that stand for a program"""
    import random
    g = random.Random(seed)
    c.rrect(x, y, w, h, 8, fill=WHITE, stroke=col, lw=2.5)
    if head:
        c.text(x + w / 2, y + 34, head, 27, INK, True, 'c')
    y0 = y + (52 if head else 20)
    s = (y + h - 14 - y0) / lines
    for i in range(lines):
        d = 0 if i == 0 else g.choice((0, .1, .2))
        c.rrect(x + 14 + d * w, y0 + i * s, (w - 28 - d * w) * g.uniform(.5, .98), s * .42, 3, fill=(mark or {}).get(i, mix(GRY, WHITE, .55)))


# ---------------------------------------------------------------- the table from above
class Top:
    """x0, y0: upper left corner of the table in pixels, s: pixels for one metre"""

    def __init__(self, c, x0, y0, s, tray=True, mats=True):
        self.c, self.x0, self.y0, self.s = c, x0, y0, s
        c.rrect(x0, y0, 1.2 * s, .7 * s, .02 * s, fill=WOOD, stroke=mix(WOOD, (0, 0, 0), .25), lw=2)
        if mats:
            for x, col in ((-.42, MAT1), (.42, MAT2)):
                self.box(x, -.05, .24, .34, col)
        if tray:
            self.box(0, -.10, .56, .38, TRAY)

    def __call__(self, x, y):
        return self.x0 + (x + .60) * self.s, self.y0 + (.35 - y) * self.s

    def box(self, x, y, w, h, col, a=1):
        X, Y = self(x - w / 2, y + h / 2)
        self.c.rrect(X, Y, w * self.s, h * self.s, .012 * self.s, fill=col, a=a)

    def plate(self, x, y, a=1):
        X, Y = self(x, y)
        self.c.circ(X, Y, .11 * self.s, fill=PLATE, stroke=GRY, w=2, a=a)
        self.c.circ(X, Y, .072 * self.s, stroke=LINE, w=2, a=a)

    def bowl(self, x, y, col=BOWL1, a=1):
        X, Y = self(x, y)
        self.c.circ(X, Y, .07 * self.s, fill=col, stroke=mix(col, (0, 0, 0), .3), w=2, a=a)
        self.c.circ(X, Y, .046 * self.s, fill=mix(col, (0, 0, 0), .18), a=a)

    def things(self, places, gone=()):
        for t in ('plate 1', 'plate 2', 'bowl 1', 'bowl 2'):
            if t not in gone:
                self.plate(*places[t][:2]) if 'plate' in t else self.bowl(*places[t][:2], BOWL1 if t[-1] == '1' else BOWL2)

    def cat(self, x, y):
        X, Y = self(x, y)
        r = .055 * self.s
        col = (.35, .37, .42)
        for d in (-1, 1):
            self.c.line([(X + d * r * .85, Y - r * .3), (X + d * r * .75, Y - r * 1.3), (X + d * r * .15, Y - r * .85)], col, 2, close=True, fill=col)
        self.c.circ(X, Y, r, fill=col)
        for d in (-1, 1):
            self.c.circ(X + d * r * .38, Y - r * .1, r * .16, fill=AMB)
        self.c.line([(X - r * .15, Y + r * .35), (X, Y + r * .25), (X + r * .15, Y + r * .35)], WHITE, 2)

    def arm(self, x, y, a=1):
        """the two links from the base (0, 0.25) to a place"""
        L, bx, by = .36, 0, .25
        dx, dy = x - bx, y - by
        r = min(.715, math.hypot(dx, dy))
        t = math.atan2(dy, dx)
        q = math.acos(r / 2 / L)
        ex, ey = bx + L * math.cos(t - q), by + L * math.sin(t - q)
        X = [self(bx, by), self(ex, ey), self(bx + r * math.cos(t), by + r * math.sin(t))]
        self.c.line(X[:2], (.62, .67, .71), .055 * self.s, a)
        self.c.line(X[1:], (.72, .77, .80), .045 * self.s, a)
        self.c.circ(*X[0], .05 * self.s, fill=INK, a=a)
        self.c.circ(*X[1], .03 * self.s, fill=SENSE, a=a)
        self.c.circ(*X[2], .026 * self.s, fill=ACT, a=a)
        return X[2]


# ---------------------------------------------------------------- frames from Webots
def shot(name, k, box=(42, 0, 1164, 655)):
    """one frame of D6_webots_pictures.py. box: x0, y0, x1, y1"""
    a = cv2.imread(f'{ROOT}/D6/intermediate/webots_{name}/{k:03d}.jpg')[..., ::-1]
    return a[box[1]:box[3], box[0]:box[2]]


def paste(c, a, x, y, w, r=12):
    """puts a picture into the canvas, w pixels wide, with round corners. Returns its height"""
    h = round(a.shape[0] * w / a.shape[1])
    b = cv2.resize(a, (int(w), h), interpolation=cv2.INTER_AREA if w < a.shape[1] else cv2.INTER_CUBIC)
    im = np.zeros((h, int(w), 4), np.uint8)
    im[..., :3], im[..., 3] = b[..., ::-1], 255
    s = cairocffi.ImageSurface.create_for_data(bytearray(im.tobytes()), cairocffi.FORMAT_RGB24, int(w), h, int(w) * 4)
    k = c.c
    k.save()
    k.new_path()
    for (px, py), a0 in zip(((x + w - r, y + r), (x + w - r, y + h - r), (x + r, y + h - r), (x + r, y + r)), (-.5, 0, .5, 1)):
        k.arc(px, py, r, a0 * math.pi, (a0 + .5) * math.pi)
    k.close_path()
    k.clip()
    k.set_source_surface(s, x, y)
    k.paint()
    k.restore()
    return h


def label(c, x, y, t, tip=None, size=30, col=INK, al='l'):
    """a word on a white plate, with a line to what it names"""
    k = c.c
    k.select_font_face('Carlito', cairocffi.FONT_SLANT_NORMAL, cairocffi.FONT_WEIGHT_BOLD)
    k.set_font_size(size)
    w = k.text_extents(t)[4] + 24
    x0 = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
    if tip:
        c.line([(x0 + w / 2, y), tip], WHITE, 7)
        c.line([(x0 + w / 2, y), tip], col, 3)
        c.circ(*tip, 6, fill=col, stroke=WHITE)
    c.rrect(x0, y - size * .72, w, size * 1.44, 8, fill=WHITE, stroke=col, lw=2.5)
    c.text(x0 + 12, y + size * .33, t, size, col, True)


# ---------------------------------------------------------------- charts
def bars(c, x, y, w, h, rows, top=100, size=30, left=250, unit='', digits=0, gap=.32, right=120):
    """horizontal bars. rows: [(name, value, colour)] or [(name, value, colour, words behind the bar)]"""
    step = h / len(rows)
    for i, (name, v, col, *words) in enumerate(rows):
        yy, b = y + i * step, step * (1 - gap)
        c.text(x + left - 16, yy + b / 2 + size * .33, name, size, INK, al='r')
        W_ = w - left - right
        c.rrect(x + left, yy, W_, b, 4, fill=mix(LINE, WHITE, .4))
        c.rrect(x + left, yy, max(4, W_ * v / top), b, 4, fill=col)
        c.text(x + left + (W_ * v / top if not words else W_) + 14, yy + b / 2 + size * .33, words[0] if words else num(v, digits) + unit, size + 2, INK, True)


class Axes:
    def __init__(s, c, x, y, w, h, x0, x1, y0, y1, size=28):
        s.c, s.x, s.y, s.w, s.h, s.l, s.size = c, x, y, w, h, (x0, x1, y0, y1), size

    def __call__(s, px, py):
        x0, x1, y0, y1 = s.l
        return s.x + s.w * (px - x0) / (x1 - x0), s.y + s.h * (1 - (py - y0) / (y1 - y0))

    def frame(s, xt=(), yt=(), xname='', yname='', yf=None):
        c = s.c
        for v in yt:
            Y = s(s.l[0], v)[1]
            c.line([(s.x, Y), (s.x + s.w, Y)], LINE, 1.6)
            c.text(s.x - 10, Y + s.size * .33, (yf or num)(v), s.size, GRY, al='r')
        for v in xt:
            X = s(v, s.l[2])[0]
            c.line([(X, s.y + s.h), (X, s.y + s.h + 8)], GRY, 2)
            c.text(X, s.y + s.h + 12 + s.size * .85, num(v), s.size, GRY, al='c')
        c.line([(s.x, s.y + s.h), (s.x + s.w, s.y + s.h)], GRY, 2.5)
        if xname:
            c.text(s.x + s.w / 2, s.y + s.h + 14 + 2.1 * s.size, xname, s.size + 1, INK, al='c')
        if yname:
            c.text(s.x - 6, s.y - 16, yname, s.size + 1, INK)
