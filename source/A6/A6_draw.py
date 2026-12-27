"""Shared drawing of lecture A6: the arm with a box in its hand, panels, small curves. Used by A6_animations.py and A6_pictures.py."""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from A6_model import *
from cv import ACT, AMB, GRN, GRY, INK, LINE, LT, SENSE, THINK, WHITE, Cv
from gif import write_gif
from PIL import Image

GIF, PNG = ROOT + '/animations/', ROOT + '/pictures/'
W = 1240
DARK = (0x22 / 255, 0x30 / 255, 0x3C / 255)
rad, deg = math.radians, math.degrees
COL = (SENSE, THINK, ACT)  # empty hand, 0.5 kg, 1 kg
DASH = (None, [18, 9], [3, 10])
NAME = ('empty hand', '0.5 kg', '1 kg')
mi = lambda s: str(s).replace('-', '−')
num = lambda v, n=1: mi(f'{round(float(v), n) + 0.0:.{n}f}')


def panel(c, x, y, w, h, t1='', t2='', col=INK, fill=LT):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=fill)
    if t1:
        c.text(x + 24, y + 46, t1, 35, col, True)
    if t2:
        c.text(x + 24, y + 84, t2, 30, GRY)


def target(c, x1, x2, y, w=4):
    c.line([(x1, y), (x2, y)], GRN, w, 0.9, [4, 10])


def arm(c, o, n, degrees, load=0.0, a=1.0, col=ACT, body=INK, post=0):
    """n: length of the arm in pixels (0.42 m). The box in the hand grows with the load. post: height of a post below the joint."""
    t = rad(degrees)
    e = (o[0] + n * math.cos(t), o[1] - n * math.sin(t))
    if post:
        c.rrect(o[0] - n * 0.075, o[1] - n * 0.06, n * 0.15, post, 6, fill=body, a=a)
    c.line([o, e], col, n * 0.085, a)
    k = c.c
    k.save()
    k.translate(*e)
    k.rotate(-t)
    b = n * 0.25 * load ** (1 / 3) if load else 0
    c.rrect(-n * 0.05, -n * 0.02, n * 0.17, n * 0.035, 3, fill=body, a=a)
    if b:
        c.rrect(n * 0.035 - b / 2, -n * 0.02 - b, b, b, b * 0.1, fill=AMB, a=a)
    k.restore()
    c.circ(*o, n * 0.08, fill=body, a=a)
    c.circ(*o, n * 0.028, fill=WHITE, a=a)
    return e


def axes(c, x, y, w, h):
    c.line([(x, y), (x, y + h), (x + w, y + h)], LINE, 3)


def scale(x, y, w, h, t0, t1, lo, hi):
    return (lambda t: x + w * (t - t0) / (t1 - t0)), (lambda v: y + h * (hi - max(lo, min(hi, v))) / (hi - lo))


def curve(c, X, Y, t, q, k0, k1, col, w=5, dash=None, step=5, a=1):
    if k1 - k0 > step:
        c.line([(X(t[i]), Y(q[i])) for i in list(range(k0, k1, step)) + [k1]], col, w, a, dash)


def save(c, name, folder=PNG):
    from PIL import Image

    Image.fromarray(c.arr()).save(folder + name)
    print(name, c.w, 'x', c.h)


# ------------------------------------------------------------------ coloured areas
ALL, ONE_E, ONE_H, NONE = (0.62, 0.83, 0.68), (0.70, 0.86, 0.87), (0.97, 0.79, 0.72), (0.86, 0.88, 0.90)
WHITE_ = (1, 1, 1)
KTEXT = (0.05, 0.40, 0.42)


def field(c, x, y, w, h, img):
    """paints an array of colours (rows from top to bottom) into a rectangle"""
    a = np.asarray(Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize((int(w), int(h)), Image.LANCZOS if False else Image.BILINEAR))
    import cairocffi

    b = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
    b[..., :3], b[..., 3] = a[..., ::-1], 255
    s = cairocffi.ImageSurface.create_for_data(bytearray(b.tobytes()), cairocffi.FORMAT_RGB24, a.shape[1], a.shape[0], a.shape[1] * 4)
    c.c.set_source_surface(s, x, y)
    c.c.rectangle(x, y, w, h)
    c.c.fill()


def regions(masks, w, h):
    """masks: [(boolean map, colour)], later ones win. Smooth edges: the maps have steps of 2 ms, the time step of the program."""
    import cv2

    img = np.zeros((int(h), int(w), 3)) + np.array(NONE)
    for m, col in masks:
        a = cv2.resize(m[::-1].astype(np.float32), (int(w), int(h)), interpolation=cv2.INTER_LINEAR)
        a = cv2.GaussianBlur(a, (0, 0), 9)
        a = np.clip((a - 0.5) * 9 + 0.5, 0, 1)[..., None]
        img = img * (1 - a) + np.array(col) * a
    return img
