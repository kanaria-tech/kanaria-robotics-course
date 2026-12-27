"""Shared drawing of lecture C9: a road from above with cars, a bus, people and cones. Metres are turned into pixels by View."""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C9']
import start  # noqa: F401  lib/start.py: goes to the main folder, makes the folders for results and temporary files
from cv import ACT, AMB, GRN, GRY, INK, LINE, LT, SENSE, THINK, WHITE, Cv  # noqa: F401
from gif import write_gif  # noqa: F401

GIF, PNG = ROOT + '/animations/', ROOT + '/pictures/'
W = 1240
ROAD, KERB, GRASS, MARK = (0.40, 0.43, 0.46), (0.80, 0.80, 0.78), (0.87, 0.91, 0.85), (0.97, 0.97, 0.95)
GLASS, RED, LAMP = (0.16, 0.22, 0.27), (0.85, 0.23, 0.17), (1.0, 0.72, 0.10)
CARS = [(0.62, 0.67, 0.72), (0.45, 0.55, 0.66), (0.74, 0.70, 0.66), (0.55, 0.62, 0.58)]
TAXI = (0.98, 0.98, 0.97)
mi = lambda s: str(s).replace('-', '−')


class View:
    """x, y in metres; (x0, y0) is drawn at pixel (px, py); y points up"""

    def __init__(s, c, px, py, scale, x0=0.0, y0=0.0):
        s.c, s.px, s.py, s.k, s.x0, s.y0 = c, px, py, scale, x0, y0

    def p(s, x, y):
        return s.px + (x - s.x0) * s.k, s.py - (y - s.y0) * s.k

    def box(s, x1, y1, x2, y2, col, a=1, r=0.01):
        a1, b1 = s.p(min(x1, x2), max(y1, y2))
        s.c.rrect(a1, b1, abs(x2 - x1) * s.k, abs(y2 - y1) * s.k, max(0.01, r * s.k), fill=col, a=a)

    def line(s, pts, col=INK, w=3, a=1, dash=None):
        s.c.line([s.p(*q) for q in pts], col, w, a, dash)

    def road(s, x1, x2, lanes=2, lane=3.5, y=0.0, walk=2.0):
        """lanes from y - lane/2 upwards; y is the middle of the lowest lane"""
        lo, hi = y - lane / 2, y - lane / 2 + lanes * lane
        s.box(x1, lo - walk, x2, hi + walk, KERB)
        s.box(x1, lo, x2, hi, ROAD)
        for n in range(1, lanes):
            k, yy = x1 - (x1 % 9), lo + n * lane
            while k < x2:
                if k + 3 > x1:
                    s.box(max(k, x1), yy - 0.08, min(k + 3, x2), yy + 0.08, MARK)
                k += 9

    def car(s, x, y, h=0.0, col=None, brake=False, lamp=None, a=1, taxi=False, length=4.5, width=1.9, blink=True):
        """x, y: middle of the car, h: heading. lamp: 'left' or 'right'"""
        c, k, m = s.c, s.c.c, s.k
        px, py = s.p(x, y)
        k.save()
        k.translate(px, py)
        k.rotate(-h)
        L, B = length * m, width * m
        c.rrect(-L / 2, -B / 2, L, B, B * 0.28, fill=TAXI if taxi else col or CARS[0], stroke=INK if taxi else None, lw=max(1.5, 0.06 * m), a=a)
        if length < 7:
            c.rrect(L * 0.10, -B * 0.40, L * 0.13, B * 0.80, B * 0.08, fill=GLASS, a=a)
            c.rrect(-L * 0.38, -B * 0.38, L * 0.09, B * 0.76, B * 0.08, fill=GLASS, a=a)
        else:
            c.rrect(L * 0.44, -B * 0.42, L * 0.04, B * 0.84, B * 0.05, fill=GLASS, a=a)
            for q in range(3):
                c.rrect(-L * 0.38 + q * L * 0.27, -B * 0.25, L * 0.17, B * 0.5, B * 0.08, fill=(0.93, 0.93, 0.90), a=0.6 * a)
        if taxi:
            c.rrect(-L * 0.24, -B * 0.44, L * 0.32, B * 0.88, B * 0.1, fill=ACT, a=0.9 * a)
            c.circ(-L * 0.08, 0, B * 0.24, fill=SENSE, a=a)
        if brake:
            for q in (-1, 1):
                c.rrect(-L / 2 - B * 0.06, q * B * 0.33 - B * 0.14, B * 0.18, B * 0.28, B * 0.05, fill=RED, a=a)
        if lamp and blink:
            q = -1 if lamp == 'left' else 1
            for u in (L / 2 - B * 0.1, -L / 2 + B * 0.1):
                c.circ(u, q * B * 0.42, B * 0.20, fill=LAMP, a=a)
        k.restore()

    def person(s, x, y, h=0.0, col=THINK, a=1, size=1.0):
        c, k, m = s.c, s.c.c, s.k * size
        px, py = s.p(x, y)
        k.save()
        k.translate(px, py)
        k.rotate(-h)
        c.rrect(-0.16 * m, -0.30 * m, 0.32 * m, 0.60 * m, 0.15 * m, fill=col, a=a)
        c.circ(0, 0, 0.15 * m, fill=(0.95, 0.80, 0.68), a=a)
        k.restore()

    def cone(s, x, y, size=0.5):
        px, py = s.p(x, y)
        r = size * s.k / 2
        s.c.circ(px, py, r, fill=ACT)
        s.c.circ(px, py, r * 0.62, fill=WHITE)
        s.c.circ(px, py, r * 0.34, fill=ACT)

    def tree(s, x, y, r=1.6):
        px, py = s.p(x, y)
        s.c.circ(px, py, r * s.k, fill=(0.60, 0.74, 0.58))
        s.c.circ(px, py, r * s.k * 0.55, fill=(0.50, 0.66, 0.49))

    def house(s, x1, y1, x2, y2, col=(0.86, 0.82, 0.76)):
        s.box(x1, y1, x2, y2, col, r=0.3)


def panel(c, x, y, w, h, title='', sub='', col=INK, fill=LT, size=36):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=fill)
    if title:
        c.text(x + 24, y + 46, title, size, col, True)
    if sub:
        c.text(x + 24, y + 88, sub, 35, GRY)


def tag(c, x, y, text, col=INK, size=35, al='c', fg=WHITE, bold=True):
    """a word in a rounded box; (x, y) is the middle of the box"""
    k = c.c
    k.select_font_face('Carlito', 0, 1 if bold else 0)
    k.set_font_size(size)
    w = k.text_extents(text)[4] + size * 0.9
    X = x - w / 2 if al == 'c' else x if al == 'l' else x - w
    c.rrect(X, y - size * 0.68, w, size * 1.36, size * 0.35, fill=col)
    c.text(X + w / 2, y + size * 0.33, text, size, fg, bold, 'c')
    return w


def wrap(c, x, y, words, size, width, col=INK, step=1.18, bold=False):
    k, row = c.c, ''
    k.select_font_face('Carlito', 0, 1 if bold else 0)
    k.set_font_size(size)
    for q in words.split():
        if k.text_extents(row + ' ' + q)[4] > width and row:
            c.text(x, y, row, size, col, bold)
            y, row = y + size * step, q
        else:
            row = (row + ' ' + q).strip()
        k.select_font_face('Carlito', 0, 1 if bold else 0)
        k.set_font_size(size)
    c.text(x, y, row, size, col, bold)
    return y + size * step


def clip(c, x, y, w, h, r=18):
    k = c.c
    k.save()
    k.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        k.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    k.close_path()
    k.clip()


def unclip(c):
    c.c.restore()


def save(c, name, folder=PNG):
    from PIL import Image

    Image.fromarray(c.arr()).save(folder + name)
    print(name, c.w, 'x', c.h)


def gif(frames, name, fps=20, **k):
    write_gif(frames, GIF + name, fps=fps, **k)
    print(name, frames[0].shape[1], 'x', frames[0].shape[0], len(frames), 'frames', round(len(frames) / fps, 1), 's', round(os.path.getsize(GIF + name) / 1e6, 2), 'MB')
