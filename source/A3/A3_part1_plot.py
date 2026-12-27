"""A small plot on the canvas of lib/cv.py, for the figures of A3, part 1. Texts are large enough for a slide (28 px in a picture 1240 px wide)."""

import math

import numpy as np

from cv import *


class Plot:
    def __init__(s, c, box, xlim, ylim, xlog=False, ylog=False, bg=None):
        s.c, s.box, s.xlog, s.ylog = c, box, xlog, ylog
        lg = lambda v, on: math.log10(v) if on else v
        s.x0, s.x1 = (lg(v, xlog) for v in xlim)
        s.y0, s.y1 = (lg(v, ylog) for v in ylim)
        if bg:
            c.rrect(*box, 6, fill=bg)

    def X(s, v):
        v = math.log10(v) if s.xlog else v
        return s.box[0] + s.box[2] * (v - s.x0) / (s.x1 - s.x0)

    def Y(s, v):
        v = math.log10(max(v, 1e-12)) if s.ylog else v
        return s.box[1] + s.box[3] * (1 - (v - s.y0) / (s.y1 - s.y0))

    def P(s, p):
        return s.X(p[0]), s.Y(p[1])

    def axes(s, xt=(), yt=(), xl='', yl='', size=27, grid=True, fx=str, fy=str):
        c, (x, y, w, h) = s.c, s.box
        for v in yt:
            if grid:
                c.line([(x, s.Y(v)), (x + w, s.Y(v))], LINE, 1.5)
            c.text(x - 12, s.Y(v) + 9, fy(v).replace('-', '−'), size, GRY, al='r')
        for v in xt:
            if grid:
                c.line([(s.X(v), y), (s.X(v), y + h)], LINE, 1.5)
            c.text(s.X(v), y + h + 32, fx(v).replace('-', '−'), size, GRY, al='c')
        c.line([(x, y), (x, y + h), (x + w, y + h)], GRY, 2.5)
        if xl:
            c.text(x + w, y + h + 66, xl, size + 1, INK, al='r')
        if yl:
            c.text(x - 8, y - 16, yl, size + 1, INK)

    def curve(s, x, y, col, w=4, a=1, dash=None, clip=True):
        k = s.c.c
        if clip:
            k.save()
            k.rectangle(s.box[0], s.box[1] - 3, s.box[2], s.box[3] + 6)
            k.clip()
        pts, seg = [s.P(p) for p in zip(x, y) if p[1] == p[1]], []
        if len(pts) > 1:
            s.c.line(pts, col, w, a, dash)
        if clip:
            k.restore()

    def span(s, xa, xb, col, a=0.12):
        s.c.c.rectangle(s.X(xa), s.box[1], s.X(xb) - s.X(xa), s.box[3])
        s.c.col(col, a)
        s.c.c.fill()


def save_png(c, path):
    import cv2

    cv2.imwrite(path, c.arr()[..., ::-1])
    print(path.split('/')[-1], c.w, 'x', c.h)
