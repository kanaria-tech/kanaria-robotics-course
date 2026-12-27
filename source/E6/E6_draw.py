"""Shared drawing of lecture E6: robot with tray, tablet, message card, seal, key, lock, person. Used by E6_pictures.py, E6_animations.py and E6_book_figures.py."""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from cv import ACT, AMB, GRN, GRY, INK, LINE, LT, RED, SENSE, THINK, WHITE, Cv
from gif import write_gif
from PIL import Image

GIF, PNG = ROOT + '/animations/', ROOT + '/pictures/'
W = 1240
DARK = (0x22 / 255, 0x30 / 255, 0x3C / 255)
PALE = (0.86, 0.94, 0.89)  # behind something that is allowed
PINK = (0.99, 0.90, 0.88)  # behind something that is refused
mi = lambda s: str(s).replace('-', '−')


def card(c, x, y, w, h, t1='', t2='', col=INK, fill=LT, stroke=None, sz=36, sz2=31, r=18):
    c.rrect(x + 1, y + 1, w - 2, h - 2, r, fill=fill, stroke=stroke, lw=4)
    if t1:
        c.text(x + 24, y + 48, t1, sz, col, True)
    for i, t in enumerate([t2] if isinstance(t2, str) else t2):
        if t:
            c.text(x + 24, y + 88 + 38 * i, t, sz2, GRY)


def tick(c, x, y, r=20, col=GRN):
    c.circ(x, y, r, fill=col)
    c.line([(x - r * 0.45, y + r * 0.02), (x - r * 0.1, y + r * 0.4), (x + r * 0.5, y - r * 0.38)], WHITE, r * 0.24)


def cross(c, x, y, r=20, col=RED):
    c.circ(x, y, r, fill=col)
    for s in (1, -1):
        c.line([(x - r * 0.4, y - s * r * 0.4), (x + r * 0.4, y + s * r * 0.4)], WHITE, r * 0.24)


def cup(c, x, y, s, col=ACT, steam=False):
    """x, y: middle of the bottom"""
    c.rrect(x - 0.34 * s, y - 0.62 * s, 0.68 * s, 0.62 * s, 0.14 * s, fill=col)
    c.circ(x + 0.4 * s, y - 0.36 * s, 0.17 * s, stroke=col, w=0.09 * s)
    if steam:
        for k in (-0.14, 0.14):
            c.line([(x + (k + 0.05 * math.sin(q * 1.3)) * s, y - (0.75 + 0.09 * q) * s) for q in range(5)], LINE, 0.06 * s)


def robot(c, x, y, s, a=1, body=SENSE, eye=WHITE, tea=True, flip=1, night=False, tray=True):
    """the helper from the side. x, y: on the floor, s: height in pixels. flip -1: looks to the left. night: for a dark background"""
    f = flip
    DARK, INK = ((0.80, 0.84, 0.88), (0.55, 0.62, 0.68)) if night else (globals()['DARK'], globals()['INK'])
    eye = globals()['DARK'] if night else eye
    R = lambda px, py, w, h, r, col: c.rrect(x + (px if f > 0 else -px - w) * s, y - (py + h) * s, w * s, h * s, r * s, fill=col, a=a)
    R(-0.24, 0.05, 0.48, 0.16, 0.06, DARK)
    for k in (-0.15, 0.15):
        c.circ(x + k * s, y - 0.06 * s, 0.06 * s, fill=INK, a=a)
        c.circ(x + k * s, y - 0.06 * s, 0.02 * s, fill=AMB, a=a)
    R(-0.13, 0.20, 0.24, 0.48, 0.05, body)
    R(-0.15, 0.72, 0.29, 0.20, 0.07, DARK)
    c.circ(x + f * 0.07 * s, y - 0.82 * s, 0.042 * s, fill=eye, a=a)
    c.line([(x + f * 0.02 * s, y - 0.58 * s), (x + f * 0.20 * s, y - 0.47 * s), (x + f * 0.30 * s, y - 0.50 * s)], DARK, 0.055 * s, a)
    if tray:
        c.line([(x + f * 0.19 * s, y - 0.525 * s), (x + f * 0.50 * s, y - 0.525 * s)], (0.55, 0.33, 0.16), 0.03 * s, a)
    if tea and tray:
        cup(c, x + f * 0.36 * s, y - 0.54 * s, 0.17 * s, ACT)


def person(c, x, y, s, col=AMB, a=1):
    """neutral game piece. x, y: on the floor, s: height"""
    k = c.c
    k.move_to(x - 0.16 * s, y)
    k.curve_to(x - 0.12 * s, y - 0.3 * s, x - 0.09 * s, y - 0.45 * s, x - 0.11 * s, y - 0.72 * s)
    k.line_to(x + 0.11 * s, y - 0.72 * s)
    k.curve_to(x + 0.09 * s, y - 0.45 * s, x + 0.12 * s, y - 0.3 * s, x + 0.16 * s, y)
    k.close_path()
    c.col(col, a)
    k.fill()
    c.circ(x, y - 0.86 * s, 0.115 * s, fill=col, a=a)


def tablet(c, x, y, s, col=GRN, a=1, face=WHITE):
    """x, y: middle, s: height"""
    c.rrect(x - 0.36 * s, y - 0.5 * s, 0.72 * s, s, 0.09 * s, fill=INK, a=a)
    c.rrect(x - 0.29 * s, y - 0.41 * s, 0.58 * s, 0.78 * s, 0.03 * s, fill=face, a=a)
    k = c.c
    k.move_to(x, y - 0.27 * s)
    k.line_to(x + 0.17 * s, y - 0.01 * s)
    k.line_to(x - 0.17 * s, y - 0.01 * s)
    k.close_path()
    c.col(col, a)
    k.fill()
    c.rrect(x - 0.06 * s, y - 0.03 * s, 0.12 * s, 0.24 * s, 0.02 * s, fill=col, a=a)


def key(c, x, y, s, col=AMB, a=1):
    """x, y: middle, s: length, lies flat, the ring on the left"""
    c.circ(x - 0.32 * s, y, 0.13 * s, stroke=col, w=0.075 * s, a=a)
    c.line([(x - 0.17 * s, y), (x + 0.45 * s, y)], col, 0.075 * s, a)
    for k in (0.26, 0.42):
        c.line([(x + k * s, y), (x + k * s, y + 0.13 * s)], col, 0.07 * s, a)


def lock(c, x, y, s, col=THINK, open_=False, a=1):
    """x, y: middle of the body, s: width of the body"""
    k = c.c
    r = 0.3 * s
    ox = x + (0.6 * s if open_ else 0)
    k.new_sub_path()
    k.arc(ox, y - 0.52 * s, r, math.pi, 2 * math.pi)
    c.col(col, a)
    k.set_line_width(0.13 * s)
    k.stroke()
    for sd in (-1, 1):
        if not (open_ and sd > 0):
            c.line([(ox + sd * r, y - 0.52 * s), (ox + sd * r, y - 0.36 * s)], col, 0.13 * s, a)
    c.rrect(x - 0.5 * s, y - 0.38 * s, s, 0.78 * s, 0.1 * s, fill=col, a=a)
    c.circ(x, y - 0.04 * s, 0.09 * s, fill=WHITE, a=a)
    c.line([(x, y), (x, y + 0.16 * s)], WHITE, 0.07 * s, a)


def seal(c, x, y, r, col=THINK, a=1, text=''):
    """a round seal with a wavy edge"""
    pts = [(x + r * (1 + 0.07 * math.cos(12 * t)) * math.cos(t), y + r * (1 + 0.07 * math.cos(12 * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)]
    c.line(pts, col, 1, a, close=True, fill=col)
    c.circ(x, y, r * 0.76, stroke=WHITE, w=max(1.5, r * 0.06), a=a)
    if text:
        c.text(x, y + r * 0.17, text, r * 0.5, WHITE, True, 'c', a)
    else:
        key(c, x + r * 0.02, y - 0.02 * r, r * 1.02, WHITE, a)


def message(c, x, y, w, h, rows, col=GRN, a=1, sealed=None, sz=34, fill=WHITE):
    """a card with a coloured edge. rows: [(label, value)]. sealed: colour of the seal in the lower right corner"""
    c.rrect(x, y, w, h, 14, fill=fill, stroke=col, lw=4, a=a)
    c.rrect(x, y, 16, h, 8, fill=col, a=a)
    for i, (l, v) in enumerate(rows):
        yy = y + sz * 1.42 * (i + 1) - sz * 0.18
        n = c.text(x + 36, yy, l, sz, GRY, a=a)
        c.text(x + 36 + n + 10, yy, v, sz, INK, True, a=a)
    if sealed:
        seal(c, x + w - 12, y + h - 12, sz * 1.05, sealed, a)


def packet(c, x, y, s, col, a=1, sealed=False, ring=False):
    """a small envelope on its way. x, y: middle, s: width"""
    h = 0.66 * s
    c.rrect(x - s / 2, y - h / 2, s, h, 0.08 * s, fill=col, a=a)
    c.line([(x - 0.44 * s, y - 0.26 * s), (x, y + 0.06 * s), (x + 0.44 * s, y - 0.26 * s)], WHITE, 0.055 * s, a)
    if sealed:
        c.circ(x, y + 0.08 * s, 0.14 * s, fill=THINK, stroke=WHITE, w=0.035 * s, a=a)


def waves(c, x, y, r, col, n=3, a0=-0.7, a1=0.7, w=5, a=1):
    """radio waves"""
    for i in range(1, n + 1):
        k = c.c
        k.new_sub_path()
        k.arc(x, y, r * i / n, a0, a1)
        c.col(col, a)
        k.set_line_width(w)
        k.stroke()


def save(c, name, folder=PNG):
    Image.fromarray(c.arr()).save(folder + name)
    print(name, c.w, 'x', c.h)


def wrap(c, x, y, words, size, width, col=INK, bold=False, step=1.22, al='l'):
    """several lines of text; returns the y of the next line"""
    k = c.c
    import cairocffi as C

    k.select_font_face('Carlito', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
    k.set_font_size(size)
    line, out = '', []
    for q in words.split():
        t = (line + ' ' + q).strip()
        if k.text_extents(t)[4] > width and line:
            out.append(line)
            line = q
        else:
            line = t
    for t in out + [line]:
        c.text(x, y, t, size, col, bold, al)
        y += size * step
    return y


ease = lambda t: (lambda q: q * q * (3 - 2 * q))(max(0.0, min(1.0, t)))
