"""calibration of the scores, picture row of the spoiled pictures, free floor from one picture, matching cost along the search line"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys

sys.argv = [sys.argv[0]] + (sys.argv[1:] or ['cal', 'row', 'free', 'cost'])
which = sys.argv[1:]
sys.argv = [sys.argv[0], 'none']
from C3_part1_object_detection import *

sys.argv += which
do = lambda n: n in which
if do('cal'):
    V = views()
    T = [truth(L) for L in V['se']]
    al = []
    y = Yolox('s')
    for im, t in zip(V['im'], T):
        al += match([d for d in y(im, 0.05) if d[0] in KEEP], t)
    b = [(lo, hi) for lo, hi in ((0.1, 0.3), (0.3, 0.5), (0.5, 0.7), (0.7, 0.9), (0.9, 1.0))]
    J['cal'] = [
        (lo, hi, sum(1 for a in al if lo <= a[0] < hi), sum(1 for a in al if lo <= a[0] < hi and a[1]), float(np.mean([a[0] for a in al if lo <= a[0] < hi])))
        for lo, hi in b
    ]
    print(J['cal'])
    wrong = [(round(a[0], 2), a[2]) for a in al if not a[1] and a[0] > 0.3]
    print('wrong above .3', wrong)

# FIGURE C3_part1_topic5_plain_good.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_topic5_plain_dark.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_topic5_plain_glare.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_topic5_plain_low.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_topic5_plain_blur.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_topic5_plain_up.jpg
#        C3, part 1: "Guess first: which picture is hard?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_slide43_topic5_sp_good.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
# FIGURE C3_part1_slide43_topic5_sp_dark.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
# FIGURE C3_part1_slide43_topic5_sp_glare.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
# FIGURE C3_part1_slide43_topic5_sp_low.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_slide43_topic5_sp_blur.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
# FIGURE C3_part1_slide43_topic5_sp_up.jpg
#        C3, part 1: "The robot’s day differs from the photo album" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection_extra.py row
if do('row'):
    V = views()
    r = np.random.default_rng(0)
    y = Yolox('s')
    T = truth(V['se'][9])
    best = 9
    out = []
    for how in ('good light', 'dark', 'glare', 'low contrast', 'blur', 'upside down'):
        a = spoil(V['im'][best], how, r).copy()
        n_ = dict(zip(('good light', 'dark', 'glare', 'low contrast', 'blur', 'upside down'), ('good', 'dark', 'glare', 'low', 'blur', 'up')))[how]
        wr(f'C3_part1_topic5_plain_{n_}.jpg', cv2.resize(a, (640, 400), interpolation=cv2.INTER_AREA))  # without boxes, for the question
        D = [d for d in y(a, 0.3) if d[0] in KEEP]
        c = from_arr(a)
        for n, p, b in D:
            c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 6, stroke=GREEN, lw=9)
        out.append(cv2.resize(c.arr(), (480, 300), interpolation=cv2.INTER_AREA))
        print(how, [(d[0], round(d[1], 2)) for d in D])
    for n, a in zip(('good', 'dark', 'glare', 'low', 'blur', 'up'), out):
        wr(full_name(f'c3_sp_{n}.jpg'), a)

# FIGURE C3_part1_slide42_topic5_free.jpg
#        C3, part 1: "Where can I drive? Ask for the floor" | C3.5 Detection and segmentation on a robot | book: topic5_free.jpg
#        only this one: python3 C3/C3_part1_object_detection_extra.py free
if do('free'):
    q = R3(960, 600, 58, 2)
    q.pose(-0.25, -0.30, 0.22, 0.62, 0.0)
    im = q.rgb()
    F = q.f
    o = R3(960, 600, 58, 1)  # the same camera without smoothing: exact distance and exact names
    o.pose(-0.25, -0.30, 0.22, 0.62, 0.0)
    z = o.depth()
    # the perfect answer to "is this pixel floor?": the floor plate, its squares and its stones. All of them are flat boxes near the height 0
    flat = (o.m.geom_type == mujoco.mjtGeom.mjGEOM_BOX) & (o.d.geom_xpos[:, 2] + o.m.geom_size[:, 2] < 0.01)
    fl = np.isin(o.seg(), np.where(flat)[0])
    cols = np.arange(4, 958, 6)
    pts = []
    tr = []
    edge = []
    for u in cols:
        k = 600
        while k > 301 and fl[k - 1, u]:
            k -= 1
        edge.append((u, k))  # the last floor pixel of this column, seen from below
        d = q.P.c[2] * F / max(1, (k - 299.5))
        pts.append(((u - 479.5) / F * d, d))
        w = z[max(0, k - 8), u]
        tr.append(((u - 479.5) / F * w, w))
    ray = np.sqrt(1 + ((cols - 479.5) / F) ** 2)  # forward distance -> distance along the direction, as a laser scanner measures it
    e = np.array([abs(p[1] - t[1]) for p, t in zip(pts, tr)]) * ray
    d = np.array([p[1] for p in pts])
    ok = np.array(edge)[:, 1] < 590
    J['free'] = dict(med=float(np.median(e[ok])), p90=float(np.percentile(e[ok], 90)), worst=float(e[ok].max()), n=int(ok.sum()))
    # a mask of a real network is not perfect: what if it ends some rows too high in every column?
    row = np.array(edge)[:, 1]
    for more in (3, 5, 10):
        d2 = q.P.c[2] * F / np.maximum(1, row - more - 299.5)
        J['free'][f'{more} rows too high'] = float(np.median(((d2 - np.array([t[1] for t in tr])) * ray)[ok]))
    print(J['free'])
    W, H = 1240, 520
    c = Cv(W, H, PBf)
    a = im.astype(float)
    a[fl] = a[fl] * 0.45 + np.array([46, 158, 91]) * 0.55
    a = cv2.resize(a.clip(0, 255).astype(np.uint8), (768, 480), interpolation=cv2.INTER_AREA)
    ar = c.arr()
    ar[20:500, 20:788] = a
    c = from_arr(ar)
    c.line([(20 + u * 0.8, 20 + k * 0.8) for u, k in edge], ACT, 6)
    x0, y0, s = 1015, 472, 66.0
    g_ = c.c
    g_.save()
    g_.rectangle(810, 72, 410, 430)
    g_.clip()
    poly(c, [(x0, y0)] + [(x0 + s * p[0], y0 - s * p[1]) for p in pts], GREEN, 0.35)
    [c.circ(x0 + s * p[0], y0 - s * p[1], 4.5, fill=ACT) for p, o in zip(pts, ok) if o]
    [arc(c, (x0, y0), s * m, 0.35, pi - 0.35, GRY, 2, 0.5) for m in (1, 2, 3, 4, 5)]
    g_.restore()
    c.bot(x0, y0, -pi / 2, 18)
    c.text(824, 54, 'seen from above', 30, INK, True)
    [c.text(x0 + 12, y0 - s * m + 30, f'{m} m', 26, GRY) for m in (2, 4)]
    cv2.imwrite(AS + 'C3_part1_slide42_topic5_free.jpg', c.arr()[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/C3/v0.jpg', c.arr()[..., ::-1])
if do('cost'):
    Q = np.load('/tmp/robotics/C3/st.npz')
    g_ = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(float)
    r = np.random.default_rng(0)
    L = g_(Q['l']) + r.normal(size=(600, 960)) * 2
    R_ = g_(Q['r']) + r.normal(size=(600, 960)) * 2
    J['cost'] = {}
    gx = np.abs(cv2.Sobel(L.astype(np.float32), cv2.CV_32F, 1, 0))
    PT = (223, 285)
    WL = (700, 190)
    best = None
    for v in range(60, 330, 10):
        for u in range(120, 940, 20):
            b_ = L[v - 6 : v + 7, u - 95 : u + 7]
            sd = b_.std()
            if best is None or sd < best[0]:
                best = (sd, u, v)
    WL = best[1:]
    print(PT, best)
    for n, (u, v) in dict(chair=PT, wall=WL).items():
        w = 6
        a = L[v - w : v + w + 1, u - w : u + w + 1]
        J['cost'][n] = [float(np.abs(a - R_[v - w : v + w + 1, u - d - w : u - d + w + 1]).mean()) for d in range(0, 81, 2)]
        print(n, (u, v), 'true d', float(Q['F']) * 0.12 / Q['z'][v, u], 'min at', 2 * int(np.argmin(J['cost'][n])), min(J['cost'][n]), max(J['cost'][n]))
json.dump(J, open(JP, 'w'))
