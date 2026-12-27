import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import cairocffi as C, numpy as np, math

INK = (0.09, 0.13, 0.17)
SENSE = (0.043, 0.541, 0.561)
THINK = (0.357, 0.318, 0.722)
ACT = (0.894, 0.341, 0.180)
AMB = (0.949, 0.663, 0.227)
GRY = (0.42, 0.48, 0.53)
LT = (0.945, 0.957, 0.965)
LINE = (0.80, 0.84, 0.87)
GRN = (0.18, 0.62, 0.36)
WHITE = (1, 1, 1)


class Cv:
    def __init__(s, w, h, bg=WHITE):
        s.w, s.h = w, h
        s.s = C.ImageSurface(C.FORMAT_RGB24, w, h)
        s.c = C.Context(s.s)
        s.c.set_source_rgb(*bg)
        s.c.paint()
        s.c.set_line_cap(C.LINE_CAP_ROUND)
        s.c.set_line_join(C.LINE_JOIN_ROUND)

    def col(s, c, a=1):
        s.c.set_source_rgba(*c, a)

    def line(s, pts, c=INK, w=2, a=1, dash=None, close=False, fill=None):
        k = s.c
        k.set_dash(dash or [])
        k.move_to(*pts[0])
        [k.line_to(*p) for p in pts[1:]]
        if close:
            k.close_path()
        if fill:
            s.col(fill, a)
            k.fill_preserve()
        s.col(c, a)
        k.set_line_width(w)
        k.stroke()
        k.set_dash([])

    def circ(s, x, y, r, fill=None, stroke=None, w=2, a=1):
        k = s.c
        k.new_sub_path()
        k.arc(x, y, max(r, 0.01), 0, 2 * math.pi)
        if fill:
            s.col(fill, a)
            (k.fill_preserve if stroke else k.fill)()
        if stroke:
            s.col(stroke, a)
            k.set_line_width(w)
            k.stroke()

    def rrect(s, x, y, w, h, r=10, fill=None, stroke=None, lw=2, a=1):
        k = s.c
        k.new_sub_path()
        k.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        k.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        k.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        k.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        k.close_path()
        if fill:
            s.col(fill, a)
            (k.fill_preserve if stroke else k.fill)()
        if stroke:
            s.col(stroke, a)
            k.set_line_width(lw)
            k.stroke()

    def text(s, x, y, t, size=22, c=INK, bold=False, al='l', a=1):
        k = s.c
        k.select_font_face('Carlito', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
        k.set_font_size(size)
        s.col(c, a)
        w = k.text_extents(t)[4]
        k.move_to(x - (w / 2 if al == 'c' else w if al == 'r' else 0), y)
        k.show_text(t)
        return w

    def arrow(s, x1, y1, x2, y2, c=INK, w=3, hd=12):
        a = math.atan2(y2 - y1, x2 - x1)
        s.line([(x1, y1), (x2 - hd * 0.7 * math.cos(a), y2 - hd * 0.7 * math.sin(a))], c, w)
        s.c.move_to(x2, y2)
        [s.c.line_to(x2 - hd * math.cos(a + d), y2 - hd * math.sin(a + d)) for d in (0.45, -0.45)]
        s.c.close_path()
        s.col(c)
        s.c.fill()

    def bot(s, x, y, th, r=20, body=INK, a=1, eye=SENSE):
        """top-view differential-drive robot; th in screen radians"""
        k = s.c
        k.save()
        k.translate(x, y)
        k.rotate(th)
        for sd in (-1, 1):
            s.rrect(-r * 0.42, sd * r * 0.92 - r * 0.17, r * 0.84, r * 0.34, r * 0.12, fill=ACT, a=a)
        s.circ(0, 0, r * 0.86, fill=body, a=a)
        s.circ(r * 0.40, 0, r * 0.24, fill=eye, a=a)
        k.restore()

    def arr(s):
        b = np.frombuffer(s.s.get_data(), np.uint8).reshape(s.h, s.s.get_stride() // 4, 4)[:, : s.w, :3]
        return b[..., ::-1].copy()


def from_arr(a):
    h, w = a.shape[:2]
    c = Cv(w, h)
    b = np.frombuffer(c.s.get_data(), np.uint8).reshape(h, c.s.get_stride() // 4, 4)
    b[:, :w, :3] = a[..., ::-1]
    b[:, :w, 3] = 255
    c.s.mark_dirty()
    return c


RED = (0.85, 0.23, 0.17)
GREEN = (0.18, 0.62, 0.36)
BLUE = (0.18, 0.44, 0.86)
