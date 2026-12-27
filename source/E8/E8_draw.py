"""Small drawing helpers of lecture E8. Pictures for a column of 7.03 inches are 1400 pixels wide, for the whole slide 2400: 36 pixels are 13 points."""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E8']
import start  # noqa: E402,F401
import cairocffi as C  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from cv import ACT, AMB, BLUE, Cv, GRN, GRY, INK, LINE, LT, RED, SENSE, THINK, WHITE, from_arr  # noqa: E402,F401

AS, AN = ROOT + '/pictures/', ROOT + '/animations/'
DAMB = (0.725, 0.467, 0.055)                    # darker amber for text
PALE = (0.945, 0.957, 0.965)
DATA = json.load(open(ROOT + '/E8/E8_chart_data.json'))


def load(name):
    return json.load(open(ROOT + '/E8/' + name))


def put(c, im, x, y, w=None, h=None, a=1.0):
    """Puts a picture (array RGB or RGBA, or a file name) on the drawing."""
    if isinstance(im, str):
        im = cv2.cvtColor(cv2.imread(im, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA if im.endswith('.png') else cv2.COLOR_BGR2RGB)
    k = (w / im.shape[1]) if w else (h / im.shape[0]) if h else 1.0
    if k != 1.0:
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    hh, ww = im.shape[:2]
    al = im[..., 3:4] / 255.0 if im.shape[2] == 4 else np.ones((hh, ww, 1))
    b = np.empty((hh, ww, 4), np.uint8)
    b[..., 2::-1] = (im[..., :3] * al).astype(np.uint8)
    b[..., 3] = (al[..., 0] * 255).astype(np.uint8)
    s = C.ImageSurface(C.FORMAT_ARGB32, ww, hh)
    buf = np.frombuffer(s.get_data(), np.uint8).reshape(hh, s.get_stride(), order='C')
    buf[:, : ww * 4] = b.reshape(hh, ww * 4)
    s.mark_dirty()
    c.c.set_source_surface(s, x, y)
    c.c.paint_with_alpha(a)
    return ww, hh


def words(c, x, y, t, size=38, col=INK, w=600, step=1.25, bold=False, al='l'):
    """Text with line breaks at the width w. Gives the y after the last line."""
    c.c.select_font_face('Carlito', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
    c.c.set_font_size(size)
    line = ''
    for q in t.split():
        if line and c.c.text_extents(line + ' ' + q)[4] > w:
            c.text(x, y, line, size, col, bold, al)
            y, line = y + size * step, q
        else:
            line = (line + ' ' + q).strip()
    c.text(x, y, line, size, col, bold, al)
    return y + size * step


class Axes:
    """A chart: x0, y0, w, h in pixels; the values from a to b."""

    def __init__(s, c, x0, y0, w, h, xr, yr, xt, yt, xl='', yl='', fs=36, xf=str, yf=str, grid=True):
        s.c, s.x0, s.y0, s.w, s.h, s.xr, s.yr = c, x0, y0, w, h, xr, yr
        for v in yt:
            y = s.Y(v)
            if grid:
                c.line([(x0, y), (x0 + w, y)], LINE, 2)
            c.text(x0 - 16, y + fs * 0.33, yf(v), fs, GRY, False, 'r')
        for v in xt:
            c.text(s.X(v), y0 + h + fs * 1.25, xf(v), fs, GRY, False, 'c')
            c.line([(s.X(v), y0 + h), (s.X(v), y0 + h + 10)], GRY, 2)
        c.line([(x0, y0 + h), (x0 + w, y0 + h)], GRY, 3)
        if xl:
            c.text(x0 + w / 2, y0 + h + fs * 2.45, xl, fs + 2, INK, False, 'c')
        if yl:
            c.text(x0 - 90, y0 - fs * 0.9, yl, fs + 2, INK, False, 'l')

    def X(s, v):
        return s.x0 + (v - s.xr[0]) / (s.xr[1] - s.xr[0]) * s.w

    def Y(s, v):
        return s.y0 + s.h - (v - s.yr[0]) / (s.yr[1] - s.yr[0]) * s.h

    def plot(s, xs, ys, col, w=7, **k):
        s.c.line([(s.X(a), s.Y(b)) for a, b in zip(xs, ys)], col, w, **k)


def save(c, name, q=93):
    a = c.arr() if isinstance(c, Cv) else c
    cv2.imwrite(AS + name, a[..., ::-1], [1, q] if name.endswith('jpg') else [16, 9])
