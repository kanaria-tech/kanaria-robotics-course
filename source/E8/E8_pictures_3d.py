"""3D pictures of Bookworm.   .venv/bin/python E8/E8_pictures_3d.py [title robot steps wiring opener1 opener3 opener5 opener6 loose]"""

import math
import sys

from E8_bookworm_model import BLUE, GREY, INK, PARTS, R, ROOT, TEAL, WHITE, Cam, box, build, place, trim, tube
import cv2
import numpy as np
from cv import ACT, AMB, Cv, GRN, GRY, LT, SENSE, THINK, from_arr
from cv import INK as CINK
from cv import WHITE as CWHITE
from gif import write_gif
from mjr import over, save

AS, AN = ROOT + '/pictures/', ROOT + '/animations/'
want = sys.argv[1:]
do = lambda n: not want or n in want
DARK = (34, 48, 60)
PALE = (240, 243, 246)
WOOD = '0.72 0.53 0.35'


def ground(w, h, cx, cy, rx, ry):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.clip(1 - np.hypot((xx - cx) / rx, (yy - cy) / ry), 0, 1)[..., None]
    return np.clip(np.array([15, 23, 31.0]) + np.array([23, 31, 36.0]) * d, 0, 255).astype(np.uint8)


def shadow(im, P, x0, x1, y0, y1, a=0.55, blur=45):
    """A soft shadow on the floor under the robot."""
    m = np.zeros(im.shape[:2], np.float32)
    p = np.array([P(q) for q in ((x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0))], np.int32)
    cv2.fillPoly(m, [p], 1.0)
    m = cv2.GaussianBlur(m, (0, 0), blur)[..., None] * a
    return (im * (1 - m)).astype(np.uint8)


# FIGURE E8_title_picture.jpg     title: half a drawing, half a robot
if do('title'):
    W, H = 2000, 1125
    v, f = ([-0.247, -0.004, 0.040], 1.05, 145, -17), 26
    r = build(W, H, fovy=f, ss=2)
    r.view(*v)
    P = Cam(*v, f, W, H)
    place(r)
    im = r.frame()
    rgb, a = im[..., :3].astype(np.float32), im[..., 3].astype(np.float32) / 255
    gray = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2GRAY)
    e = np.zeros((H, W), np.float32)
    for ch in (im[..., 0], im[..., 1], im[..., 2]):
        gx, gy = cv2.Sobel(ch.astype(np.float32), cv2.CV_32F, 1, 0), cv2.Sobel(ch.astype(np.float32), cv2.CV_32F, 0, 1)
        e = np.maximum(e, np.hypot(gx, gy))
    edge = np.clip(e / 160, 0, 1) * (a > 0.4)
    edge = np.maximum(edge, np.clip(cv2.morphologyEx((a > 0.5).astype(np.float32), cv2.MORPH_GRADIENT, np.ones((3, 3))), 0, 1))
    edge = cv2.GaussianBlur(edge, (0, 0), 0.8)
    bg = ground(W, H, 1430, 640, 1000, 760).astype(np.float32)
    c = from_arr(bg.astype(np.uint8))
    for x in np.arange(-0.7, 0.75, 0.05):
        c.line([P((x, -0.45, 0)), P((x, 0.40, 0))], (0.45, 0.72, 0.85), 1.4, 0.16 if round(x * 20) % 4 else 0.34)
    for y in np.arange(-0.45, 0.41, 0.05):
        c.line([P((-0.7, y, 0)), P((0.7, y, 0))], (0.45, 0.72, 0.85), 1.4, 0.16 if round(y * 20) % 4 else 0.34)
    bg = shadow(c.arr(), P, -0.12, 0.09, -0.09, 0.09, 0.45, 30).astype(np.float32)
    xx = np.arange(W)[None, :].repeat(H, 0).astype(np.float32) + 0.35 * (np.arange(H)[:, None] - 560)
    mid = 1420
    t = np.clip((xx - mid) / 60 + 0.5, 0, 1)[..., None]                # 0: drawing, 1: robot
    blue = np.array([150, 214, 240.0])
    drawing = bg * (1 - 0.10 * a[..., None]) + 0.10 * a[..., None] * blue
    drawing = drawing * (1 - edge[..., None]) + blue * edge[..., None]
    solid = bg * (1 - a[..., None]) + rgb * a[..., None]
    out = drawing * (1 - t) + solid * t
    c = from_arr(np.clip(out, 0, 255).astype(np.uint8))
    # measuring lines of the drawing
    b = (0.59, 0.84, 0.94)
    p, q = P((-0.136, -0.135, 0.0)), P((0.10, -0.135, 0.0))
    cv2.imwrite(AS + 'E8_title_picture.jpg', c.arr()[..., ::-1], [1, 92])
    r.r.close()

LABELS = [('books', (-0.02, -0.066, 0.115), 'Two books, 1 kg'), ('battery', (-0.095, -0.028, 0.030), 'Battery'), ('wheel', (0.0, -0.103, 0.0), 'Two wheels, two motors'),
          ('computer', (0.052, -0.012, 0.027), 'Computer'), ('sonar', (0.108, 0.012, 0.034), 'Distance sensor'), ('strip', (0.085, 0.03, -0.031), 'Sees the tape')]

# FIGURE E8_opening_bookworm.png     the robot with its names
if do('robot'):
    W, H = 1400, 1040
    v, f = ([-0.012, 0.0, 0.052], 0.80, 145, -20), 26
    r = build(W, H, fovy=f)
    r.view(*v)
    P = Cam(*v, f, W, H)
    place(r)
    bg = np.full((H, W, 3), 255, np.uint8)
    bg = shadow(bg, P, -0.13, 0.10, -0.09, 0.09, 0.30, 26)
    c = from_arr(over(r.frame(), bg))
    T = {'books': (60, 90, 'l'), 'battery': (40, 300, 'l'), 'wheel': (40, 990, 'l'), 'computer': (1360, 300, 'r'), 'sonar': (1360, 620, 'r'), 'strip': (1360, 990, 'r')}
    C_ = {'books': CINK, 'battery': (0.72, 0.46, 0.05), 'wheel': ACT, 'computer': THINK, 'sonar': SENSE, 'strip': SENSE}
    for n, at, t in LABELS:
        x, y, al = T[n]
        px, py = P((at[0], at[1], at[2] + R))
        w = c.text(-3000, 0, t, 42, C_[n], True)
        x1 = x + (w / 2 if al == 'l' else -w / 2)
        y1 = y + 16 if py > y else y - 44
        c.line([(x1, y1), (px, py)], C_[n], 3.5)
        c.circ(px, py, 9, fill=C_[n], stroke=CWHITE, w=3)
        c.text(x, y, t, 42, C_[n], True, al)
    cv2.imwrite(AS + 'E8_opening_bookworm.png', c.arr()[..., ::-1])
    r.view([0.0, 0, 0.118], 1.62, 145, -13)
    place(r, 1.0, show=[n for n in PARTS if n != 'cables'])
    save(trim(r.frame()), AS + 'E8_opening_exploded.png')
    r.r.close()

STEPS = [('Plate, motors, wheels', ('lower plate', 'motor left', 'motor right', 'wheel left', 'wheel right', 'caster')),
         ('Fuse and switch', ('fuse', 'switch')), ('Battery, converter', ('battery', 'converter')), ('Computer', ('computer',)),
         ('Driver, motor, counter', ('driver',)), ('Second motor, counter', ('driver 2', 'cables')), ('Two sensors', ('sonar', 'strip')), ('Upper plate, books', ('posts', 'upper plate', 'books'))]
# FIGURE E8_topic3_steps.png     eight steps of building
if do('steps'):
    w, h = 580, 440
    r = build(w, h, fovy=26)
    r.view([-0.012, 0, 0.045], 0.66, 145, -30)
    c = Cv(4 * 600, 2 * 540)
    on = []
    G = Cv(w, h, tuple(k / 255 for k in PALE)).arr()
    for k, (name, new) in enumerate(STEPS):
        old = list(on)
        on += new
        place(r, show=on, ghost=old)
        x, y = 600 * (k % 4) + 10, 540 * (k // 4) + 4
        tile = over(r.frame(), PALE)
        arr = c.arr().copy()
        arr[y:y + h, x:x + w] = tile
        c = from_arr(arr)
        c.circ(x + 42, y + 42, 30, fill=CINK)
        c.text(x + 42, y + 55, str(k + 1), 38, CWHITE, True, 'c')
        c.text(x + w / 2, y + h + 52, name, 44, CINK, True, 'c')
    cv2.imwrite(AS + 'E8_topic3_steps.png', c.arr()[..., ::-1])
    r.r.close()

# FIGURE E8_topic3_inside.png     the parts seen from above, for the page about wiring
if do('wiring'):
    r = build(1100, 1100, fovy=20)
    r.view([-0.012, 0, 0.02], 0.80, 90, -89.9)
    place(r, show=[n for n in PARTS if n not in ('upper plate', 'books', 'posts', 'cables')])
    save(trim(r.frame()), AS + 'E8_topic3_inside.png')
    r.r.close()

# FIGURE E8_topic1_opener.gif     three versions grow: plate, robot on the flat floor, robot on the ramp
if do('opener1'):
    S = 760
    r = build(S, S, fovy=26)
    r.view([-0.0, 0, 0.07], 0.86, 145, -18)
    N = 72
    fr = []
    order = [n for _, new in STEPS for n in new]
    for k in range(N):
        t = k / N * 1.45
        ap = {}
        show = []
        for i, n in enumerate(order):
            s = (t - 0.04 * i) / 0.18
            if s > 0:
                show.append(n)
            ap[n] = 0.0 if s >= 1 else 0.0
            u = max(0.0, 1 - max(0.0, s))
            ap[n] = 1.2 * u * u
        place(r, ap, show=show or ['lower plate'])
        fr.append(over(r.frame(), DARK))
    write_gif(fr, AN + 'E8_topic1_opener.gif', 14, 110, hold_last=22)
    r.r.close()

# FIGURE E8_topic3_opener.png     exploded on dark ground
if do('opener3'):
    r = build(900, 1000, fovy=26)
    r.view([0.0, 0, 0.13], 1.42, 145, -13)
    place(r, 0.95, show=[n for n in PARTS if n != 'cables'])
    cv2.imwrite(AS + 'E8_topic3_opener.png', over(r.frame(), DARK)[..., ::-1])
    r.r.close()
