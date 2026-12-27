"""helpers of module E2: people from above, robots from above, dark GIFs, sheets"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import os, sys

os.environ['MOD'] = 'e2'
from canvas2d import *
import cairocffi as C

AM = (0.541, 0.353, 0)
PINK = (0.75, 0.30, 0.35)
SKIN = (0.90, 0.72, 0.58)
HAIR = (0.20, 0.13, 0.09)
WOOD = (0.62, 0.44, 0.28)
FLOOR = (0.90, 0.87, 0.80)
LTR = (0.99, 0.91, 0.88)
LTG = (0.88, 0.95, 0.90)
LTT = (0.93, 0.92, 0.98)
LTS = (0.86, 0.94, 0.94)


def person(c, x, y, th, sc, col=THINK, hair=HAIR, step=None, a=1, arms=0):
    """seen from above; th in radians, screen: x right, y up is given as already flipped (pixel) coordinates; sc = pixels per metre"""
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(-th)
    s = sc
    if step is not None:
        for sd in (1, -1):
            d = 0.17 * math.sin(step) * sd
            c.rrect(d * s - 0.13 * s, sd * 0.09 * s - 0.045 * s, 0.26 * s, 0.09 * s, 0.04 * s, fill=(0.12, 0.13, 0.16), a=a)
    k.save()
    k.scale(1, 1.0)
    k.new_sub_path()
    k.save()
    k.scale(0.15 * s, 0.25 * s)
    k.arc(0, 0, 1, 0, 2 * pi)
    k.restore()
    c.col(col, a)
    k.fill()
    k.restore()
    if arms:
        for sd in (1, -1):
            c.line([(0, sd * 0.22 * s), (arms * s, sd * 0.12 * s)], col, 0.085 * s, a)
            c.circ(arms * s, sd * 0.12 * s, 0.045 * s, fill=SKIN, a=a)
    c.circ(0.02 * s, 0, 0.105 * s, fill=SKIN, a=a)
    c.circ(-0.02 * s, 0, 0.105 * s, fill=hair, a=a)
    k.restore()


def cart(c, x, y, th, sc, a=1, body=(0.95, 0.95, 0.94)):
    k = c.c
    k.save()
    k.translate(x, y)
    k.rotate(-th)
    s = sc
    for sd in (1, -1):
        c.rrect(-0.08 * s, sd * 0.215 * s - 0.03 * s, 0.16 * s, 0.06 * s, 0.02 * s, fill=INK, a=a)
    c.rrect(-0.25 * s, -0.20 * s, 0.50 * s, 0.40 * s, 0.05 * s, fill=body, stroke=INK, lw=max(2, 0.018 * s), a=a)
    for i, b in enumerate((SENSE, ACT, THINK, AMB, GRN)):
        c.rrect(-0.20 * s + i * 0.066 * s, -0.14 * s, 0.052 * s, 0.28 * s, 0.01 * s, fill=b, a=a)
    c.rrect(0.155 * s, -0.13 * s, 0.06 * s, 0.26 * s, 0.02 * s, fill=INK, a=a)
    [c.circ(0.19 * s, sd * 0.06 * s, 0.022 * s, fill=(0.4, 0.95, 0.95), a=a) for sd in (1, -1)]
    k.restore()


def book(c, x, y, w, h, col, a=1):
    c.rrect(x, y, w, h, 4, fill=col, a=a)
    c.line([(x + w * 0.18, y + 5), (x + w * 0.18, y + h - 5)], WHITE, 2, 0.6 * a)


def heat(c, F, x, y, w, h, col=ACT, mx=1, al=0.75):
    """F: 2D array (row 0 on top) 0..mx drawn as a transparent colour"""
    a = np.clip(F / mx, 0, 1) * al
    im = np.zeros(F.shape + (4,), np.uint8)
    for i in range(3):
        im[..., i] = (col[2 - i] * a * 255).astype(np.uint8)
    im[..., 3] = (a * 255).astype(np.uint8)
    H, W = F.shape
    st = C.ImageSurface.format_stride_for_width(C.FORMAT_ARGB32, W)
    buf = bytearray(st * H)
    m = np.frombuffer(buf, np.uint8).reshape(H, st)[:, : W * 4]
    m[:] = im.reshape(H, W * 4)
    s = C.ImageSurface.create_for_data(buf, C.FORMAT_ARGB32, W, H, st)
    k = c.c
    k.save()
    k.translate(x, y)
    k.scale(w / W, h / H)
    k.set_source_surface(s, 0, 0)
    k.paint()
    k.restore()


def bubble(c, x, y, w, h, t, col=THINK, sz=28, tail=None, fg=WHITE):
    c.rrect(x, y, w, h, 16, fill=col)
    [c.text(x + w / 2, y + h / 2 + sz * 0.35 + (i - (len(t) - 1) / 2) * sz * 1.12, q, sz, fg, True, 'c') for i, q in enumerate(t)]
    if tail:
        poly(c, [(x + w * 0.35, y + h - 2), (x + w * 0.5, y + h - 2), tail], col)


def bar(c, x, y, w, h, v, col, bg=(0.88, 0.90, 0.92)):
    c.rrect(x, y, w, h, h / 2, fill=bg)
    (c.rrect(x, y, max(h, w * v), h, h / 2, fill=col) if v > 0.01 else None)


def img(c, rgba, x, y, sc=1):
    a = rgba.astype(np.float32)
    al = a[..., 3:4] / 255
    im = np.dstack([a[..., 2::-1] * al, a[..., 3]]).astype(np.uint8)
    H, W = im.shape[:2]
    buf = bytearray(im.tobytes())
    s = C.ImageSurface.create_for_data(buf, C.FORMAT_ARGB32, W, H, W * 4)
    k = c.c
    k.save()
    k.translate(x, y)
    k.scale(sc, sc)
    k.set_source_surface(s, 0, 0)
    k.paint()
    k.restore()


def png(c, fn):
    cv2.imwrite(AS + full_name('e2_' + fn + '.png'), c.arr()[..., ::-1])


def looks(names, ks=(0.0, 0.35, 0.7), wd=620, out='/tmp/robotics/E2/look.jpg'):
    ims = []
    for n in names:
        c = cv2.VideoCapture(GIF + full_name('e2_' + n + '.gif'))
        fr = []
        while 1:
            ok, i = c.read()
            if not ok:
                break
            fr.append(i)
        for k in ks:
            i = fr[int(k * (len(fr) - 1))]
            ims.append(cv2.resize(i, (wd, int(i.shape[0] * wd / i.shape[1])), interpolation=3))
    n = len(ks)
    rows = []
    for r in range(0, len(ims), n):
        q = ims[r : r + n]
        rows.append(np.hstack([cv2.copyMakeBorder(i, 4, 4, 4, 4, 0, value=(255, 255, 255)) for i in q]))
    w = max(r.shape[1] for r in rows)
    cv2.imwrite(out, np.vstack([cv2.copyMakeBorder(r, 0, 0, 0, w - r.shape[1], 0) for r in rows]))
