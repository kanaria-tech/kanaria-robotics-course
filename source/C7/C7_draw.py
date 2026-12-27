"""Shared drawing of lecture C7: the café from above, the waiter with its bowl, axes, bars. Used by C7_pictures.py and C7_animations.py."""
import json
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C7']
import start  # noqa: F401  lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from C7_exercise_without_webots import WAY, bowl, many, planner  # noqa: F401
from cafe_map import COUNTER, FIXED, GUEST, SLIPPERY, START, TABLES, TROLLEY, round_thing  # noqa: F401
from cv import ACT, AMB, GRN, GRY, INK, LINE, LT, SENSE, THINK, WHITE, Cv
from gif import write_gif
from PIL import Image

GIF, PNG = ROOT + '/animations/', ROOT + '/pictures/'
W = 1240
WOOD, FLOOR, RED = (0.72, 0.52, 0.34), (0.955, 0.945, 0.92), (0.80, 0.22, 0.17)
AMBT = (0.725, 0.463, 0.055)                     # amber for words
SOUP = (0.86, 0.42, 0.16)
num = lambda v, n=1: f'{round(float(v), n) + 0.0:.{n}f}'.replace('-', '−')


def data(name):
    return json.load(open(f'{ROOT}/C7/{name}.json'))


class Cafe:
    """x to the right, y upwards, in metres. Draws into the rectangle (x0, y0) with `scale` pixels per metre."""

    def __init__(s, c, x0=14, y0=10, scale=151.5, names=True, slippery=False, size=32, tables=True):
        s.c, s.x0, s.y0, s.k = c, x0, y0, scale
        k = scale
        c.rrect(x0 - 8, y0 - 8, 8 * k + 16, 5 * k + 16, 12, fill=(0.35, 0.41, 0.46))
        c.rrect(x0, y0, 8 * k, 5 * k, 4, fill=FLOOR)
        if slippery:
            a, b, d, e = SLIPPERY
            p, q = s(a, e)
            c.rrect(p, q, (d - a) * k, (e - b) * k, 16, fill=(0.72, 0.86, 0.93), a=0.85)
            if names:
                c.text(p + (d - a) * k - 12, q + size + 4, 'slippery', size, (0.16, 0.43, 0.56), True, 'r')
        a, b, d, e = COUNTER
        p, q = s(a, e)
        c.rrect(p, q, (d - a) * k, (e - b) * k, 5, fill=WOOD)
        if names:
            c.text(p + (d - a) * k / 2, q + (e - b) * k / 2 + size * 0.35, 'counter', size, WHITE, True, 'c')
        if tables:
            for x, y, r in TABLES:
                c.circ(*s(x, y), r * k, fill=(0.80, 0.83, 0.85), stroke=(0.62, 0.67, 0.71), w=3)
        c.circ(*s(*GUEST), 0.17 * k, fill=(0.80, 0.92, 0.84), stroke=GRN, w=4)
        if names:
            c.text(s(GUEST[0], 0)[0], s(0, GUEST[1] + 0.30)[1], 'guest', size, GRN, True, 'c')
            c.text(s(START[0], 0)[0], s(0, 0.12)[1], 'kitchen', size, GRY, True, 'c')

    def __call__(s, x, y):
        return s.x0 + x * s.k, s.y0 + (5 - y) * s.k

    def waiter(s, x, y, heading, tilt=0.0, a=1.0, r=0.25):
        c, k = s.c, s.k
        c.bot(*s(x, y), -heading, r * k, a=a)
        c.circ(*s(x, y), 0.115 * k, fill=WHITE, a=a)
        c.circ(*s(x, y), 0.088 * k, fill=SOUP if tilt <= 15 else RED, a=a)

    def trolley(s, x, y, a=1.0, col=AMB):
        s.c.circ(*s(x, y), TROLLEY * s.k, fill=col, stroke=INK if a > 0.5 else None, w=3, a=a)
        for d in (-0.1, 0.1):
            s.c.line([s(x - 0.17, y + d), s(x + 0.17, y + d)], WHITE, 4, a)

    def way(s, places, col=ACT, w=7, a=1.0, dash=None):
        if len(places) > 1:
            s.c.line([s(p[0], p[1]) for p in places], col, w, a, dash)

    def dots(s, places, col=THINK, r=7, a=1.0, step=1):
        for p in places[::step]:
            s.c.circ(*s(p[0], p[1]), r, fill=col, a=a)


def axes(c, x, y, w, h, xt='', yt='', xs=(), ys=(), size=30, grid=True):
    """xs, ys: [(position 0..1, text)]. Returns nothing. Origin at the bottom left (x, y + h)."""
    for v, t in ys:
        if grid:
            c.line([(x, y + h * (1 - v)), (x + w, y + h * (1 - v))], (0.88, 0.90, 0.92), 2)
        c.text(x - 12, y + h * (1 - v) + size * 0.34, t, size, GRY, al='r')
    c.line([(x, y), (x, y + h), (x + w, y + h)], (0.55, 0.61, 0.66), 3)
    for v, t in xs:
        c.text(x + w * v, y + h + size + 8, t, size, GRY, al='c')
    if xt:
        c.text(x + w, y + h + 2 * size + 18, xt, size, INK, al='r')
    if yt:
        c.text(x - 8, y - 16, yt, size, INK)


def scale(x, y, w, h, x0, x1, y0, y1):
    return lambda a, b: (x + w * (a - x0) / (x1 - x0), y + h * (1 - (b - y0) / (y1 - y0)))


def panel(c, x, y, w, h, head='', sub='', col=INK, size=34):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=LT)
    if head:
        c.text(x + 24, y + 46, head, size, col, True)
    if sub:
        c.text(x + 24, y + 84, sub, size - 4, GRY)


def save(c, name):
    Image.fromarray(c.arr()).save(PNG + name)
    print(name, c.w, 'x', c.h)


def logged(luck=1, n=1, **p):
    """The n-th bowl with this luck: result and log. log: (t, x, y, heading, speed, turning, pair, plan places, trolley, points, grip)"""
    r = random.Random(luck)
    for i in range(n):
        log = []
        res = bowl(r, log=log, **p)
    return res, log
