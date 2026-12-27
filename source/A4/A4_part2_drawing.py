"""Drawing helpers for the figures of lecture A4, part 2: spring, pin, support and the five things of the exercise."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from A4_shared_gear_shapes import *
import json

Q = json.load(open(ROOT + '/A4/A4_part2_numbers.json'))
AMBD = (0.72, 0.47, 0.05)
STEEL, WOODC, EGGC, GLASS = (0.62, 0.67, 0.72), (0.72, 0.50, 0.30), (0.93, 0.84, 0.72), (0.33, 0.62, 0.45)


def ease(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


def spring(c, p, q, n=7, w=20, col=AMB, lw=8, lead=0.08):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    u = d / np.hypot(*d)
    v = np.array([-u[1], u[0]])
    a, b = p + d * lead, q - d * lead
    P = [p, a] + [a + (b - a) * (i + 0.5) / n + v * w * (1 if i % 2 else -1) for i in range(n)] + [b, q]
    c.line([tuple(x) for x in P], col, lw)


def pin(c, p, r=13):
    c.circ(*p, r, fill=INK)
    c.circ(*p, r * 0.48, fill=WHITE)


def fixed(c, p, s=1.0):
    c.line([(p[0] - 24 * s, p[1] + 34 * s), (p[0], p[1]), (p[0] + 24 * s, p[1] + 34 * s)], GRY, 6, 1, None, True, LT)
    c.line([(p[0] - 38 * s, p[1] + 35 * s), (p[0] + 38 * s, p[1] + 35 * s)], GRY, 6)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])


def cup(c, x, y, h, a=1):
    """paper cup, bottom centre at x, y"""
    w = h * 0.36
    poly(c, [(x - w, y - h), (x + w, y - h), (x + w * 0.72, y), (x - w * 0.72, y)], (0.93, 0.90, 0.85), a)
    poly(c, [(x - w * 0.95, y - h * 0.80), (x + w * 0.95, y - h * 0.80), (x + w * 0.86, y - h * 0.48), (x - w * 0.86, y - h * 0.48)], ACT, a)
    c.rrect(x - w * 1.08, y - h * 1.04, 2.16 * w, h * 0.09, h * 0.04, fill=(0.82, 0.79, 0.74), a=a)


def egg(c, x, y, h, a=1):
    k = c.c
    k.new_path()
    w = h * 0.37
    k.move_to(x, y - h)
    k.curve_to(x + w * 0.85, y - h, x + w * 1.12, y - h * 0.48, x + w, y - h * 0.32)
    k.curve_to(x + w * 0.85, y - h * 0.02, x + w * 0.35, y, x, y)
    k.curve_to(x - w * 0.35, y, x - w * 0.85, y - h * 0.02, x - w, y - h * 0.32)
    k.curve_to(x - w * 1.12, y - h * 0.48, x - w * 0.85, y - h, x, y - h)
    c.col(EGGC, a)
    k.fill()


def bottle(c, x, y, h, a=1):
    w = h * 0.17
    k = c.c
    k.new_path()
    k.move_to(x - w, y)
    k.line_to(x - w, y - h * 0.52)
    k.curve_to(x - w, y - h * 0.68, x - w * 0.42, y - h * 0.68, x - w * 0.42, y - h * 0.80)
    k.line_to(x - w * 0.42, y - h)
    k.line_to(x + w * 0.42, y - h)
    k.line_to(x + w * 0.42, y - h * 0.80)
    k.curve_to(x + w * 0.42, y - h * 0.68, x + w, y - h * 0.68, x + w, y - h * 0.52)
    k.line_to(x + w, y)
    k.close_path()
    c.col(GLASS, a)
    k.fill()
    c.rrect(x - w * 0.52, y - h * 1.03, w * 1.04, h * 0.10, 4, fill=INK, a=a)


def block(c, x, y, w, h, col, grain=False):
    d = 0.28 * w
    poly(c, [(x - w / 2, y - h), (x - w / 2 + d, y - h - d * 0.7), (x + w / 2 + d, y - h - d * 0.7), (x + w / 2, y - h)], tuple(min(1, v * 1.18) for v in col))
    poly(c, [(x + w / 2, y - h), (x + w / 2 + d, y - h - d * 0.7), (x + w / 2 + d, y - d * 0.7), (x + w / 2, y)], tuple(v * 0.80 for v in col))
    poly(c, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], col)
    if grain:
        for i, q in enumerate((0.2, 0.42, 0.66, 0.84)):
            c.line([(x - w * 0.42, y - h * q), (x + w * 0.40, y - h * q - (4 if i % 2 else -3))], tuple(v * 0.86 for v in col), 4)
