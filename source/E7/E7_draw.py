"""Shared drawing of lecture E7: a person with a sleeve at the elbow, panels, small charts. Used by the picture and animation scripts of E7."""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E7']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from cv import ACT, AMB, GRN, GRY, INK, LINE, LT, SENSE, THINK, WHITE, Cv
from gif import write_gif
from PIL import Image

GIF, PNG = ROOT + '/animations/', ROOT + '/pictures/'
W = 1240
DARK = (0.13, 0.19, 0.24)
SKIN, SKIN2, SKIN3 = (0.93, 0.77, 0.64), (0.72, 0.52, 0.38), (0.52, 0.36, 0.26)
SHIRT, SHIRT2, SHIRT3 = (0.36, 0.63, 0.66), (0.55, 0.52, 0.78), (0.62, 0.68, 0.73)
HAIR = (0.22, 0.17, 0.14)
TROUSER = (0.27, 0.32, 0.40)
WOOD = (0.86, 0.80, 0.71)
T_TEAL, T_ACT, T_THINK, T_AMB, T_GRN = (0.02, 0.40, 0.42), (0.71, 0.24, 0.10), (0.29, 0.25, 0.62), (0.60, 0.38, 0.02), (0.08, 0.42, 0.23)  # colours for text, dark enough
rad, deg = math.radians, math.degrees
mi = lambda s: str(s).replace('-', '−')
num = lambda v, n=0: mi(f'{round(float(v), n) + 0.0:.{n}f}')
pct = lambda v: mi(f'{round(float(v)):+d}%') if round(float(v)) else '0%'
try:
    N = json.load(open(ROOT + '/E7/E7_numbers.json'))
except FileNotFoundError:
    N = {}


def panel(c, x, y, w, h, t1='', t2='', col=INK, fill=LT, fs=35):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=fill)
    if t1:
        c.text(x + 24, y + 46, t1, fs, col, True)
    if t2:
        c.text(x + 24, y + 84, t2, 30, GRY)


def save(c, name, folder=PNG):
    Image.fromarray(c.arr()).save(folder + name)
    print(name, c.w, 'x', c.h)


def words(c, x, y, text, size=30, col=INK, bold=False, al='l', step=1.22):
    for i, t in enumerate(text.split('\n')):
        c.text(x, y + i * size * step, t, size, col, bold, al)


def seg(c, a, b, w, col, a_=1):
    c.line([a, b], col, w, a_)


def arm(c, sh, s, q, sleeve=False, box=0, skin=SKIN, shirt=SHIRT, a=1.0, lean=0, k=1.0, boxcol=AMB, motor=ACT, glow=0):
    """sh: shoulder (px), s: pixels per metre, q: angle of the elbow (0 hangs down, 90 forearm horizontal, to the right), k: thickness. Returns elbow, hand."""
    u = (math.sin(rad(lean)), math.cos(rad(lean)))
    el = (sh[0] + 0.30 * s * u[0], sh[1] + 0.30 * s * u[1])
    f = (math.sin(rad(q + lean)), math.cos(rad(q + lean)))
    ha = (el[0] + 0.31 * s * f[0], el[1] + 0.31 * s * f[1])
    if box:
        b = 0.17 * s * box
        c.rrect(ha[0] - b / 2, ha[1] + 0.055 * s, b, b, 0.012 * s, fill=boxcol, a=a)
        c.line([(ha[0] - b * 0.28, ha[1] + 0.055 * s), (ha[0] - b * 0.28, ha[1] + 0.01 * s), (ha[0] + b * 0.28, ha[1] + 0.01 * s), (ha[0] + b * 0.28, ha[1] + 0.055 * s)], DARK, 0.014 * s, a)
    seg(c, el, (el[0] + 0.275 * s * f[0], el[1] + 0.275 * s * f[1]), 0.075 * s * k, skin, a)
    seg(c, sh, (el[0] - 0.03 * s * u[0], el[1] - 0.03 * s * u[1]), 0.095 * s * k, shirt, a)
    c.circ(*el, 0.040 * s * k, fill=skin, a=a)
    c.circ(*ha, 0.042 * s * k, fill=skin, a=a)
    if sleeve:
        for p, d, r, ww in ((el, (-u[0], -u[1]), 0.17, 0.115), (el, f, 0.20, 0.095)):
            m = (p[0] + r * s * d[0], p[1] + r * s * d[1])
            n = (-d[1], d[0])
            seg(c, p, (p[0] + (r + 0.02) * s * d[0], p[1] + (r + 0.02) * s * d[1]), 0.030 * s, motor, a)
            h = ww * s / 2
            c.line([(m[0] - n[0] * h, m[1] - n[1] * h), (m[0] + n[0] * h, m[1] + n[1] * h)], DARK, 0.05 * s, a)
        if glow > 0:
            c.circ(*el, (0.062 + 0.05 * glow) * s, fill=motor, a=0.30 * a)
        c.circ(*el, 0.062 * s, fill=motor, a=a)
        c.circ(*el, 0.024 * s, fill=DARK, a=a)
    return el, ha


def person(c, sh, s, q, sleeve=False, box=0, skin=SKIN, shirt=SHIRT, a=1.0, legs=True, hair=HAIR, trouser=TROUSER, **kw):
    """a person from the side, looking to the right. sh: shoulder in pixels"""
    x, y = sh
    if legs:
        for dx in (-0.02, 0.05):
            seg(c, (x + dx * s, y + 0.52 * s), (x + dx * s, y + 1.22 * s), 0.13 * s, trouser, a)
            seg(c, (x + dx * s, y + 1.30 * s), (x + (dx + 0.10) * s, y + 1.30 * s), 0.07 * s, DARK, a)
    dark = tuple(v * 0.86 for v in shirt)
    seg(c, (x - 0.005 * s, y + 0.06 * s), (x - 0.005 * s, y + 0.50 * s), 0.235 * s, dark, a)
    seg(c, (x + 0.01 * s, y - 0.06 * s), (x + 0.02 * s, y - 0.14 * s), 0.085 * s, skin, a)
    c.circ(x + 0.035 * s, y - 0.245 * s, 0.105 * s, fill=skin, a=a)
    k = c.c
    k.new_sub_path()
    k.arc(x + 0.020 * s, y - 0.262 * s, 0.113 * s, rad(135), rad(325))
    k.close_path()
    c.col(hair, a)
    k.fill()
    return arm(c, sh, s, q, sleeve, box, skin, shirt, a, **kw)


def axes(c, x, y, w, h):
    c.line([(x, y), (x, y + h), (x + w, y + h)], LINE, 3)


class Chart:
    """a small chart: Chart(c, x, y, w, h, (x0, x1), (y0, y1)); .line, .dots, .tx, .ty"""

    def __init__(s, c, x, y, w, h, xr, yr, frame=True):
        s.c, s.x, s.y, s.w, s.h, s.xr, s.yr = c, x, y, w, h, xr, yr
        if frame:
            axes(c, x, y, w, h)

    def X(s, v):
        return s.x + s.w * (v - s.xr[0]) / (s.xr[1] - s.xr[0])

    def Y(s, v):
        return s.y + s.h * (s.yr[1] - max(min(s.yr), min(max(s.yr), v))) / (s.yr[1] - s.yr[0])

    def line(s, xs, ys, col, w=5, dash=None, a=1):
        s.c.line([(s.X(p), s.Y(r)) for p, r in zip(xs, ys)], col, w, a, dash)

    def band(s, xs, lo, hi, col, a=0.2):
        p = [(s.X(x), s.Y(v)) for x, v in zip(xs, lo)] + [(s.X(x), s.Y(v)) for x, v in reversed(list(zip(xs, hi)))]
        k = s.c.c
        k.move_to(*p[0])
        for q in p[1:]:
            k.line_to(*q)
        k.close_path()
        s.c.col(col, a)
        k.fill()

    def dots(s, xs, ys, col, r=9, stroke=None):
        for p, q in zip(xs, ys):
            s.c.circ(s.X(p), s.Y(q), r, fill=col, stroke=stroke)

    def tx(s, vals, labels=None, size=28, title='', dy=36):
        for i, v in enumerate(vals):
            s.c.line([(s.X(v), s.y + s.h), (s.X(v), s.y + s.h + 8)], LINE, 3)
            s.c.text(s.X(v), s.y + s.h + dy, mi(labels[i] if labels else f'{v:g}'), size, GRY, al='c')
        if title:
            s.c.text(s.x + s.w / 2, s.y + s.h + dy + size * 1.35, title, size + 1, INK, al='c')

    def ty(s, vals, labels=None, size=28, grid=True, title=''):
        for i, v in enumerate(vals):
            if grid:
                s.c.line([(s.x, s.Y(v)), (s.x + s.w, s.Y(v))], LINE, 1.5)
            s.c.text(s.x - 14, s.Y(v) + size * 0.33, mi(labels[i] if labels else f'{v:g}'), size, GRY, al='r')
        if title:
            s.c.text(s.x - 70, s.y - 22, title, size + 1, INK)

    def h0(s, v=0, col=INK, w=3, dash=None):
        s.c.line([(s.x, s.Y(v)), (s.x + s.w, s.Y(v))], col, w, 1, dash)


def callout(c, x, y, tx, ty, text, col=INK, al='l', size=30, bold=False):
    """a word with a thin line to the thing"""
    c.line([(tx, ty), (x, y)], GRY, 2.5)
    c.circ(tx, ty, 6, fill=GRY)
    n = text.count('\n')
    words(c, x + (10 if al == 'l' else -10 if al == 'r' else 0), y + size * 0.33 - n * size * 0.61, text, size, col, bold, al)


# ------------------------------------------------------------------ results of the exercise in Webots
def webots(name, key='change', f=None):
    """mean over the five runs of E7_webots_experiments.py"""
    d = json.load(open(ROOT + '/E7/E7_webots.json'))[name]
    v = [r[key] for r in d.values()]
    return (f or (lambda x: sum(x) / len(x)))(v)
