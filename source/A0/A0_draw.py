"""Drawing helpers for all pictures of lecture A0: the sheet of paper, the arm with the pencil, angles, small labels."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A0']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math
from scene3d import *
from A0_arm import pencil, elbow, gap, slopes, improve, search, cloud, rms, seen, jacobian, L

W, H = 1240, 780
FS = 34  # the smallest text: 14 points on the slide
f1 = lambda v: f'{v:.1f}'.replace('-0.0', '0.0').replace('-', '−')
f2 = lambda v: f'{v:.2f}'.replace('-0.00', '0.00').replace('-', '−')
f0 = lambda v: f'{v:.0f}'.replace('-0', '0').replace('-', '−')
which = sys.argv[1:]
do = lambda n: not which or n in which
rad = math.radians
DAMB = (0.725, 0.467, 0.055)  # darker amber, for text


def save(c, name):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + name, a[..., ::-1])
    print(name, a.shape[1], 'x', a.shape[0])


def gif(fr, name, fps=20, colors=96, hold=40):
    write_gif(fr, GIF + name, fps, colors, dither='none', hold_last=hold)


def move(a, b, n):
    """n steps from a to b, soft at both ends"""
    return [a + (b - a) * ease(i / (n - 1)) for i in range(n)]


def arc(c, o, r, a0, a1, col, w=5, a=1):
    """arc from a0 to a1 degrees, counted to the left"""
    k = c.c
    k.set_dash([])
    k.new_sub_path()
    (k.arc_negative if a1 > a0 else k.arc)(o[0], o[1], r, -rad(a0), -rad(a1))
    c.col(col, a)
    k.set_line_width(w)
    k.stroke()


def turn(c, o, r, a0, a1, col, w=6, hd=20):
    """arc with an arrow head at its end"""
    if abs(a1 - a0) < 1:
        return
    s = 1 if a1 > a0 else -1
    cut = min(abs(a1 - a0) * 0.6, math.degrees(hd * 0.7 / r))
    arc(c, o, r, a0, a1 - s * cut, col, w)
    e = rad(a1)
    x, y = o[0] + r * math.cos(e), o[1] - r * math.sin(e)
    d = rad(a1 - s * cut * 0.9 + s * 90)
    c.c.move_to(x, y)
    for q in (0.45, -0.45):
        c.c.line_to(x - hd * math.cos(d + q), y + hd * math.sin(d + q))
    c.c.close_path()
    c.col(col)
    c.c.fill()


class Sheet:
    """a piece of squared paper: k pixels for one unit, origin at (ox, oy) in pixels"""

    def __init__(s, c, box, o, k, step=5, x=(0, 30), y=(0, 30), numbers=10, unit=None, axes=True, angle=0, axlen=None, fill=LT):
        s.c, s.o, s.k, s.box = c, o, k, box
        bx, by, bw, bh = box
        if fill:
            c.rrect(bx, by, bw, bh, 16, fill=fill)
        ctx = c.c
        ctx.save()
        ctx.rectangle(bx, by, bw, bh)
        ctx.clip()
        n = 60
        for q in range(-n, n + 1):
            if angle:
                a = rad(angle)
                u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
                for e, g_ in ((u, v), (v, u)):
                    p0, p1 = (g_[0] * q * step - e[0] * 200, g_[1] * q * step - e[1] * 200), (g_[0] * q * step + e[0] * 200, g_[1] * q * step + e[1] * 200)
                    c.line([s(p0), s(p1)], LINE, 1.5)
            else:
                X_, Y_ = o[0] + q * step * k, o[1] - q * step * k
                if bx < X_ < bx + bw:
                    c.line([(X_, by), (X_, by + bh)], LINE, 1.5)
                if by < Y_ < by + bh:
                    c.line([(bx, Y_), (bx + bw, Y_)], LINE, 1.5)
        ctx.restore()
        if axes:
            s.axes(angle, axlen or (x[1], y[1]))
        if numbers:
            for q in range(numbers, x[1] + 1, numbers):
                c.text(s((q, 0))[0], o[1] + 36, str(q), FS, GRY, False, 'c')
            for q in range(numbers, y[1] + 1, numbers):
                c.text(o[0] - 14, s((0, q))[1] + 11, str(q), FS, GRY, False, 'r')

    def __call__(s, p):
        return (s.o[0] + p[0] * s.k, s.o[1] - p[1] * s.k)

    def axes(s, angle, n, a=1, names=('x', 'y'), w=6):
        for i, (col, l) in enumerate(((RED, n[0]), (GREEN, n[1]))):
            t = rad(angle + 90 * i)
            e = s((l * math.cos(t), l * math.sin(t)))
            s.c.arrow(*s.o, *e, col, w, 24) if a == 1 else s.c.line([s.o, e], col, w, a)
            if names and a == 1:
                q = s((l * math.cos(t), l * math.sin(t)))
                s.c.text(q[0] + 26 * math.cos(t) - 0, q[1] - 26 * math.sin(t) + 12, names[i], 38, col, True, 'c')

    def arm(s, q1, q2, w=26, a=1, l1=L[0], l2=L[1], c1=INK, c2=SENSE, tip=True, base=True):
        c, o = s.c, s((0, 0))
        e = elbow(q1, l1)
        p = pencil(q1, q2, l1, l2)
        c.line([o, s(e)], c1, w, a)
        c.line([s(e), s(p)], c2, w * 0.82, a)
        for q, r in ((o, 0.66), (s(e), 0.56)):
            c.circ(*q, w * r, fill=ACT, a=a)
            c.circ(*q, w * r * 0.38, fill=WHITE, a=a)
        if tip:
            c.circ(*s(p), w * 0.5, fill=AMB, stroke=INK, w=2.5, a=a)
        return e, p

    def angles(s, q1, q2, r=95, names=None, show=(1, 1), fs=38):
        """violet arc at the shoulder, orange arc at the elbow; the dashed line goes on along the first link"""
        c, o = s.c, s((0, 0))
        e = elbow(q1)
        if show[0]:
            arc(c, o, r, 0, q1, THINK, 6)
            t = names[0] if names else f0(q1) + '°'
            m = rad(q1 / 2)
            if abs(q1) > 6:
                c.text(o[0] + (r + 16) * math.cos(m), o[1] - (r + 16) * math.sin(m) + 12, t, fs, THINK, True)
        if show[1]:
            far = (e[0] + 8 * math.cos(rad(q1)), e[1] + 8 * math.sin(rad(q1)))
            c.line([s((e[0] + 1.2 * math.cos(rad(q1)), e[1] + 1.2 * math.sin(rad(q1)))), s(far)], GRY, 3, 1, [4, 10])
            arc(c, s(e), r * 0.8, q1, q1 + q2, ACT, 6)
            t = names[1] if names else f0(q2) + '°'
            m = rad(q1 + q2 / 2)
            x, y = s(e)[0] + (r * 0.8 + 18) * math.cos(m), s(e)[1] - (r * 0.8 + 18) * math.sin(m)
            if abs(q2) > 6:
                c.text(x, y + 12, t, fs, ACT, True, 'l' if math.cos(m) > -0.3 else 'r')

    def dash(s, a, b, col, w=5, on=(4, 13), al=1):
        s.c.line([s(a), s(b)], col, w, al, list(on))

    def arrow(s, a, b, col, w=9, hd=30):
        if math.hypot(b[0] - a[0], b[1] - a[1]) * s.k > 4:
            s.c.arrow(*s(a), *s(b), col, w, min(hd, math.hypot(b[0] - a[0], b[1] - a[1]) * s.k))

    def dot(s, p, r=14, col=AMB, a=1, line=INK):
        s.c.circ(*s(p), r, fill=col, stroke=line, w=2.5, a=a)

    def ring(s, p, r=24, col=GREEN):
        s.c.circ(*s(p), r, stroke=col, w=7)
        s.c.circ(*s(p), 6, fill=col)


def pill(c, x, y, t, col, fs=FS, tc=WHITE, pad=18, al='c'):
    k = c.c
    k.select_font_face('Carlito', 0, 1)
    k.set_font_size(fs)
    w = k.text_extents(t)[4] + 2 * pad
    x0 = x - (w / 2 if al == 'c' else w if al == 'r' else 0)
    c.rrect(x0, y - fs * 0.72, w, fs * 1.44, fs * 0.4, fill=col)
    c.text(x0 + w / 2, y + fs * 0.33, t, fs, tc, True, 'c')
    return w


def words(c, x, y, parts, fs=FS, al='l'):
    """one line with several colours: parts = [(text, colour, bold), ...]"""
    k = c.c
    ws = []
    for t, col, b in parts:
        k.select_font_face('Carlito', 0, 1 if b else 0)
        k.set_font_size(fs)
        ws.append(k.text_extents(t)[4])
    x -= sum(ws) / 2 if al == 'c' else sum(ws) if al == 'r' else 0
    for (t, col, b), w in zip(parts, ws):
        c.text(x, y, t, fs, col, b)
        x += w


def table2(c, x, y, m, fs=46, cols=(RED, GREEN), dx=112, dy=66, f=str, hi=None):
    """a table of two rows and two columns between brackets; left upper corner of the brackets at (x, y)"""
    w, h = 2 * dx + 24, 2 * dy + 14
    for x0, d in ((x, 1), (x + w, -1)):
        c.line([(x0 + 14 * d, y), (x0, y), (x0, y + h), (x0 + 14 * d, y + h)], INK, 5)
    for i in range(2):
        for j in range(2):
            if hi is not None and hi == j:
                pass
            c.text(x + 12 + dx * (j + 0.5), y + 7 + dy * (i + 0.5) + fs * 0.33, f(m[i][j]), fs, cols[j], True, 'c')
    return w


def column(c, x, y, v, fs=46, cols=(INK, INK), dx=100, dy=66, f=str):
    w, h = dx + 24, 2 * dy + 14
    for x0, d in ((x, 1), (x + w, -1)):
        c.line([(x0 + 14 * d, y), (x0, y), (x0, y + h), (x0 + 14 * d, y + h)], INK, 5)
    for i in range(2):
        c.text(x + w / 2, y + 7 + dy * (i + 0.5) + fs * 0.33, f(v[i]), fs, cols[i], True, 'c')
    return w


# a small chart: axes in a box; X, Y functions from values to pixels
def chart(c, box, x, y, xt, yt, fs=FS, xf=f0, yf=f1, grid=True, off=14):
    bx, by, bw, bh = box
    X = lambda v: bx + bw * (v - x[0]) / (x[1] - x[0])
    Y = lambda v: by + bh - bh * (v - y[0]) / (y[1] - y[0])
    v = x[0]
    while v <= x[1] + 1e-9:
        c.line([(X(v), by), (X(v), by + bh)], LINE, 1.5) if grid else None
        c.text(X(v), by + bh + 40, xf(v), fs, GRY, False, 'c')
        v += x[2]
    v = y[0]
    while v <= y[1] + 1e-9:
        c.line([(bx, Y(v)), (bx + bw, Y(v))], LINE, 1.5)
        c.text(bx - off, Y(v) + 11, yf(v), fs, GRY, False, 'r')
        v += y[2]
    c.line([(bx, by + bh), (bx + bw, by + bh)], GRY, 4)
    if xt:
        c.text(bx + bw, by + bh + 84, xt, fs, GRY, False, 'r')
    if yt:
        c.text(bx - 60, by - 22, yt, fs + 4, INK, True)
    return X, Y
