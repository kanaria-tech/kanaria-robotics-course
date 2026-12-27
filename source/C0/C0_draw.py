"""C0: drawing helpers for the pictures and animations of this lecture. All camera pictures are the recorded pictures of the exercise."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C0']
import start  # noqa: E402,F401  goes to the main folder, makes the folders for results and temporary files
from canvas2d import *  # noqa: E402,F403
import cairocffi as C  # noqa: E402
import numpy as np  # noqa: E402
from C0_methods import arr, mask_of  # noqa: E402,F401
from C0_offline import DELIVERED, GOOD, picture, places, play, recorded, see, vision  # noqa: E402,F401

NUM = json.load(open(ROOT + '/C0/C0_numbers.json'))
MET = json.load(open(ROOT + '/C0/C0_methods.json'))
NIGHT, BELT, BISCUIT, BURNT = (0.09, 0.13, 0.17), (43 / 255, 61 / 255, 103 / 255), (183 / 255, 150 / 255, 92 / 255), (82 / 255, 65 / 255, 47 / 255)
CRUST, FACE, DOUGH = (0.72, 0.50, 0.24), (0.36, 0.19, 0.11), (0.93, 0.73, 0.42)
num = lambda v, d=0: (lambda t: t[1:] if t[0] == '-' and float(t.replace(',', '')) == 0 else t.replace('-', '−'))(f'{v:,.{d}f}')
COL = dict(DELIVERED, LOOK_AT='red minus blue', THRESHOLD=0, IGNORE=0)
BRI = dict(DELIVERED, IGNORE=0)


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def save(c, name):
    cv2.imwrite(AS + 'C0_' + name + '.png', c.arr()[..., ::-1])
    print(name, c.w, c.h)


def gif(fr, name, fps, colours=128, **k):
    f = GIF + 'C0_' + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    n = len(fr) + k.get('hold_last', 0) + k.get('hold_first', 0)
    print(name, n, 'pictures', f'{n / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


def mix(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def many(c, x, y, parts, size):
    for t, col, b in parts:
        x += c.text(x, y, t, size, col, b)
    return x


def put(c, a, x, y, s, frame=True):
    """Puts a picture (array, 0 to 255, grey or colour) on the drawing, each pixel s x s large, without smoothing."""
    a = np.clip(np.asarray(a, float), 0, 255).astype(np.uint8)
    if a.ndim == 2:
        a = np.repeat(a[..., None], 3, 2)
    h, w = a.shape[:2]
    im = C.ImageSurface(C.FORMAT_RGB24, w, h)
    b = np.frombuffer(im.get_data(), np.uint8).reshape(h, im.get_stride() // 4, 4)
    b[:, :w, :3], b[:, :w, 3] = a[..., ::-1], 255
    im.mark_dirty()
    k = c.c
    k.save()
    k.translate(x, y)
    k.scale(s, s)
    k.set_source_surface(im, 0, 0)
    k.get_source().set_filter(C.FILTER_NEAREST)
    k.rectangle(0, 0, w, h)
    k.fill()
    k.restore()
    if frame:
        c.line([(x, y), (x + w * s, y), (x + w * s, y + h * s), (x, y + h * s)], INK, 2, close=True)


def photo(c, name, x, y, w, crop=None):
    """A photo from the exercise world: crop = (left, top, right, bottom) in parts of the picture."""
    a = cv2.imread(ROOT + f'/recordings/C0/photo_{name}.jpg')[..., ::-1]
    if crop:
        h_, w_ = a.shape[:2]
        a = a[int(crop[1] * h_):int(crop[3] * h_), int(crop[0] * w_):int(crop[2] * w_)]
    h = round(w * a.shape[0] / a.shape[1])
    put(c, cv2.resize(a, (int(w), h), interpolation=cv2.INTER_AREA), x, y, 1, frame=False)
    return h


def bw(mask, on=(255, 255, 255), off=(23, 33, 43)):
    return np.where(np.asarray(mask)[..., None], np.array(on), np.array(off))


def coloured(things, white=None):
    """The picture of step 4: things in colours, white pixels that do not count in grey."""
    a = np.full((96, 128, 3), (23, 33, 43))
    if white is not None:
        a[mask_of(white)] = (110, 120, 130)
    for i, t in enumerate(things):
        for y, p, q in t.runs:
            a[y, p:q + 1] = [(11, 138, 143), (91, 81, 184), (242, 169, 59), (228, 87, 46)][min(i, 3)]
    return a


def grey(p):
    return np.array(p.brightness, float).reshape(96, 128)


def rmb(p):
    a = arr(p)
    return a[..., 0] - a[..., 2]


def first(kind, shift=1, n=0, crumbs=None):
    """Number of the n-th place of this kind."""
    k = [i for i, p in enumerate(places(shift)) if p['kind'] == kind and (crumbs is None or bool(p['crumbs']) == crumbs)]
    return k[n]


def tick(c, x, y, r=16, good=True):
    c.circ(x, y, r, fill=GRN if good else ACT)
    if good:
        c.line([(x - r * .45, y + r * .02), (x - r * .1, y + r * .38), (x + r * .48, y - r * .36)], WHITE, r * .22)
    else:
        for d in (-1, 1):
            c.line([(x - r * .35, y - d * r * .35), (x + r * .35, y + d * r * .35)], WHITE, r * .22)


# ---------------------------------------------------------------- drawn biscuits and the glove
def biscuit(c, x, y, r, turn=0.0, kind='good', bake=1.0, sad=False, a=1):
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(turn)
    k.scale(r / 100, r / 100)
    k.push_group()
    shade = lambda q: mix((0.10, 0.07, 0.05), q, bake)
    k.new_path()
    k.arc(0, 0, 100, 0, 2 * math.pi)
    if kind == 'broken':
        k.clip()
        k.new_path()
        zig = [(-110, -110), (22, -110), (8, -70), (26, -40), (6, -8), (24, 28), (4, 62), (18, 110), (-110, 110)]
        k.move_to(*zig[0])
        [k.line_to(*q) for q in zig[1:]]
        k.close_path()
        k.clip()
        k.new_path()
        k.arc(0, 0, 100, 0, 2 * math.pi)
    c.col(shade(CRUST))
    k.fill()
    k.arc(0, 0, 88, 0, 2 * math.pi)
    c.col(shade(DOUGH))
    k.fill()
    for i in range(16):
        q = 2 * math.pi * i / 16
        k.arc(75 * math.cos(q), 75 * math.sin(q), 4, 0, 2 * math.pi)
        c.col(shade(mix(DOUGH, FACE, 0.45)))
        k.fill()
    c.col(shade(FACE))
    for s in (-1, 1):
        k.save()
        k.translate(s * 28, -23)
        k.scale(1, 1.25)
        k.arc(0, 0, 11, 0, 2 * math.pi)
        k.restore()
        k.fill()
    k.set_line_width(11)
    k.new_path()
    if sad:
        k.arc(0, 62, 43, math.pi + 0.43, 2 * math.pi - 0.43)
    else:
        k.arc(0, 0, 43, 0.43, math.pi - 0.43)
    k.stroke()
    if kind == 'bite':
        k.set_operator(C.OPERATOR_CLEAR)
        for q, d, m in ((-0.62, 104, 21), (-0.30, 101, 23), (0.02, 105, 20)):
            k.arc(d * math.cos(q), d * math.sin(q), m, 0, 2 * math.pi)
            k.fill()
        k.set_operator(C.OPERATOR_OVER)
    k.pop_group_to_source()
    k.paint_with_alpha(a)
    k.restore()


def glove(c, x, y, r, turn=0.0, arm=2.2):
    """A boxing glove, the fist at (x, y) points to the right, r: radius of the fist."""
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(turn)
    k.scale(r / 100, r / 100)
    c.rrect(-100 - 100 * arm, -26, 100 * arm, 52, 10, fill=(0.35, 0.42, 0.48))
    c.rrect(-150, -62, 70, 124, 18, fill=WHITE, stroke=LINE, lw=3)
    c.rrect(-105, -96, 205, 192, 88, fill=(0.80, 0.14, 0.11))
    c.rrect(-60, -128, 130, 78, 38, fill=(0.88, 0.20, 0.16))
    k.set_line_width(7)
    c.col((0.60, 0.08, 0.07))
    k.arc(20, -52, 52, 0.25, 1.9)
    k.stroke()
    c.rrect(38, -62, 24, 56, 12, fill=(1, 1, 1), a=0.28)
    k.restore()


# ---------------------------------------------------------------- charts
class Axes:
    def __init__(s, c, x, y, w, h, x0, x1, y0, y1, size=27, logx=False):
        s.c, s.x, s.y, s.w, s.h, s.l, s.size, s.logx = c, x, y, w, h, (x0, x1, y0, y1), size, logx

    def __call__(s, px, py):
        x0, x1, y0, y1 = s.l
        u = (np.log(px / x0) / np.log(x1 / x0)) if s.logx else (px - x0) / (x1 - x0)
        return s.x + s.w * u, s.y + s.h * (1 - (py - y0) / (y1 - y0))

    def frame(s, xt=(), yt=(), xname='', yname='', xf=None, yf=None, grid=True):
        c = s.c
        for v in yt:
            Y = s(s.l[0], v)[1]
            if grid:
                c.line([(s.x, Y), (s.x + s.w, Y)], LINE, 1.6)
            c.text(s.x - 10, Y + s.size * .33, (yf or num)(v), s.size, GRY, al='r')
        for v in xt:
            X = s(v, s.l[2])[0]
            c.line([(X, s.y + s.h), (X, s.y + s.h + 8)], GRY, 2)
            c.text(X, s.y + s.h + 12 + s.size * .85, (xf or num)(v), s.size, GRY, al='c')
        c.line([(s.x, s.y + s.h), (s.x + s.w, s.y + s.h)], GRY, 2.5)
        if xname:
            c.text(s.x + s.w / 2, s.y + s.h + 14 + 2.1 * s.size, xname, s.size + 1, INK, al='c')
        if yname:
            c.text(s.x - 6, s.y - 16, yname, s.size + 1, INK)

    def line(s, xs, ys, col=INK, w=4, a=1, dash=None):
        s.c.line([s(p, q) for p, q in zip(xs, ys)], col, w, a, dash)

    def dots(s, xs, ys, r=8, fill=INK, stroke=WHITE, a=1):
        for p, q in zip(xs, ys):
            s.c.circ(*s(p, q), r, fill=fill, stroke=stroke, w=2, a=a)

    def bars(s, edges, heights, col=SENSE, a=1):
        for e0, e1, h in zip(edges, edges[1:], heights):
            if h:
                (x0, y0), (x1, y1) = s(e0, min(h, s.l[3])), s(e1, s.l[2])
                s.c.c.rectangle(x0, y0, max(1.5, x1 - x0 - 0.8), y1 - y0)
                s.c.col(col, a)
                s.c.c.fill()

    def vline(s, v, col=ACT, w=4, dash=None, top=0):
        X = s(v, s.l[2])[0]
        s.c.line([(X, s.y - top), (X, s.y + s.h)], col, w, dash=dash)
        return X


def hist(ax, values, width=5, col=SENSE, a=1):
    v = np.asarray(values).ravel()
    e = np.arange(math.floor(v.min() / width) * width, v.max() + 2 * width, width)
    h, _ = np.histogram(v, e)
    ax.bars(e, h, col, a)
    return e, h


def numbers(c, a, x, y, s, size, colour=True, fmt='{:.0f}'):
    """A small picture as a table: squares in the colour of the pixel with its number."""
    a = np.asarray(a, float)
    g = a.mean(2) if a.ndim == 3 else a
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            f = tuple(np.clip(a[i, j] / 255, 0, 1)) if a.ndim == 3 else (g[i, j] / 255,) * 3
            c.rrect(x + j * s + 1, y + i * s + 1, s - 2, s - 2, 4, fill=f if colour else WHITE)
            c.text(x + (j + .5) * s, y + (i + .5) * s + size * .34, fmt.format(g[i, j]), size, WHITE if colour and g[i, j] < 125 else INK, al='c')
