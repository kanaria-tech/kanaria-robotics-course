import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

WH = (1, 1, 1)
mi = lambda s: str(s).replace('-', '−')


class At:
    """local frame: origin o (px), angle a (rad, counter-clockwise), y up"""

    def __init__(s, c, o, a=0, k=1.0):
        s.c, s.o, s.a, s.k = c, o, a, k

    def __enter__(s):
        k = s.c.c
        k.save()
        k.translate(*s.o)
        k.rotate(-s.a)
        k.scale(s.k, s.k)
        return s.c

    def __exit__(s, *a):
        s.c.c.restore()


TC = [INK]


def tread(c, x, y, a, L, W, ph, kind='plain', col=None, dirn=1):
    col = col or TC[0]
    dk = TC[0] != INK
    """wheel from above at local x,y (y up), stripes move with ph (px)"""
    k = c.c
    k.save()
    k.translate(x, -y)
    k.rotate(-a)
    c.rrect(-L / 2, -W / 2, L, W, W * 0.28, fill=col)
    k.rectangle(-L / 2, -W / 2, L, W)
    k.clip()
    st = L / 4.0
    p = ph % st
    for i in range(-3, 8):
        u = -L / 2 + i * st + p
        if kind == 'plain':
            c.line([(u, -W / 2), (u, W / 2)], (0.13, 0.19, 0.24) if dk else (0.45, 0.52, 0.58), max(3, L * 0.05))
        elif kind == 'mec':
            c.line([(u - W / 2 * dirn, -W / 2), (u + W / 2 * dirn, W / 2)], (0.13, 0.19, 0.24) if dk else (0.60, 0.66, 0.72), L * 0.11)
        else:
            c.rrect(u - L * 0.07, -W / 2 + 2, L * 0.14, W - 4, 4, fill=(0.13, 0.19, 0.24) if dk else (0.62, 0.68, 0.73))
    k.restore()


def grid(c, x, y, w, h, s, ox=0, oy=0, col=LINE):
    k = c.c
    k.save()
    k.rectangle(x, y, w, h)
    k.clip()
    [c.line([(x + (ox % s) + i * s, y), (x + (ox % s) + i * s, y + h)], col, 1.5) for i in range(-1, int(w / s) + 2)]
    [c.line([(x, y + (oy % s) + i * s), (x + w, y + (oy % s) + i * s)], col, 1.5) for i in range(-1, int(h / s) + 2)]
    k.restore()


def clipbox(c, x, y, w, h):
    c.c.save()
    c.c.rectangle(x, y, w, h)
    c.c.clip()


def diffbot(c, o, a, phl=0, phr=0, k=1.0, body=SENSE, al=1):
    with At(c, o, a, k):
        tread(c, 0, 44, 0, 46, 18, phl)
        tread(c, 0, -44, 0, 46, 18, phr)
        c.rrect(
            -44,
            -34,
            82,
            68,
            20,
            fill=body,
        )
        c.circ(26, 0, 9, fill=AMB)
        c.circ(-36, 0, 6, fill=INK)


def car(c, o, a, st=0, k=1.0, ph=0, L=108, B=62, body=SENSE, al=1.0):
    with At(c, o, a, k):
        for x, s in ((0, 0), (L, st)):
            tread(c, x, B / 2, s, 38, 14, ph)
            tread(c, x, -B / 2, s, 38, 14, ph)
        c.rrect(-26, -B / 2 + 5, L + 52, B - 10, 18, fill=body)
        c.rrect(L * 0.45, -B / 2 + 11, 30, B - 22, 6, fill=(0.80, 0.90, 0.92))
        c.circ(L + 17, B / 2 - 14, 5, fill=AMB)
        c.circ(L + 17, -B / 2 + 14, 5, fill=AMB)
