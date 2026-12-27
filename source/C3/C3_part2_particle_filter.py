"""Particle filter in a floor plan (C3.4). python3 C3/C3_part2_particle_filter.py sim gif stills wheel o4 hero"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json
from scipy.ndimage import distance_transform_edt

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part2_particle_filter.json'
J = json.load(open(PF)) if os.path.exists(PF) else {}
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
GR = (0.55, 0.63, 0.70)
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
# walls x0,y0,x1,y1 (metres). Two rooms on the left with the same walls and boxes, a corridor, a hall
WALLS = [
    (0, 0, 12, 0),
    (0, 8, 12, 8),
    (0, 0, 0, 8),
    (12, 0, 12, 8),
    (0, 4, 4, 4),
    (4, 0, 4, 1.4),
    (4, 2.5, 4, 5.4),
    (4, 6.5, 4, 8),
    (5.8, 0, 5.8, 5.2),
    (5.8, 6.6, 5.8, 8),
    (8.6, 0, 8.6, 2.2),
]
BOX = [(1.0, 0.25, 2.6, 0.85), (1.0, 4.25, 2.6, 4.85), (0.2, 2.6, 0.7, 3.7), (0.2, 6.6, 0.7, 7.7), (9.4, 5.6, 11.2, 6.6), (10.9, 0.4, 11.7, 2.0)]
RS = 0.04
GX, GY = int(12.4 / RS), int(8.4 / RS)
g = np.zeros((GY, GX), bool)
ix = lambda v: np.round((np.asarray(v) + 0.2) / RS).astype(int)
for x0, y0, x1, y1 in WALLS:
    g[ix(y0) - 1 : ix(y1) + 2, ix(x0) - 1 : ix(x1) + 2] = True
for x0, y0, x1, y1 in BOX:
    g[ix(y0) : ix(y1) + 1, ix(x0) : ix(x1) + 1] = True
DF = distance_transform_edt(~g) * RS
inside = np.ones_like(g)
FREE = DF > 0.18
FREE[: ix(0)] = 0
FREE[ix(8) :] = 0
FREE[:, : ix(0)] = 0
FREE[:, ix(12) :] = 0
NB = 16
ANG = np.linspace(0, 2 * pi, NB, endpoint=False)
RM = 5.0


def ray(p):
    d = np.zeros(NB)
    a = p[2] + ANG
    for _ in range(60):
        x = np.clip(ix(p[0] + d * np.cos(a)), 0, GX - 1)
        y = np.clip(ix(p[1] + d * np.sin(a)), 0, GY - 1)
        s = DF[y, x]
        d = np.minimum(d + np.maximum(s * 0.95, 0), RM)
    return d


WAY = [(1.6, 6.3), (3.2, 6.0), (4.9, 5.9), (4.9, 3.6), (4.9, 5.9), (7.0, 5.9), (7.4, 3.4), (9.8, 3.4), (10.2, 4.7), (8.0, 5.2)]


def path(step=0.09):
    P = np.array(WAY)
    o = []
    th = math.atan2(*(P[1] - P[0])[::-1])
    p = P[0].copy()
    for q in P[1:]:
        want = math.atan2(q[1] - p[1], q[0] - p[0])
        while abs((want - th + pi) % (2 * pi) - pi) > 0.02:
            d = (want - th + pi) % (2 * pi) - pi
            th += max(-0.28, min(0.28, d))
            o.append((p[0], p[1], th))
        while np.hypot(*(q - p)) > step:
            p = p + step * np.array([math.cos(th), math.sin(th)])
            want = math.atan2(q[1] - p[1], q[0] - p[0])
            th = want
            o.append((p[0], p[1], th))
    return np.array(o)


TR = path()


def uniform(n, r):
    ys, xs = np.where(FREE)
    k = r.integers(0, len(xs), n)
    return np.column_stack([xs[k] * RS - 0.2 + r.uniform(-0.02, 0.02, n), ys[k] * RS - 0.2 + r.uniform(-0.02, 0.02, n), r.uniform(-pi, pi, n)])


def weights(X, z, s=0.30, pw=0.16):
    k = z < RM - 0.05
    a = X[:, 2:3] + ANG[k]
    x = np.clip(ix(X[:, 0:1] + z[k] * np.cos(a)), 0, GX - 1)
    y = np.clip(ix(X[:, 1:2] + z[k] * np.sin(a)), 0, GY - 1)
    d = DF[y, x]
    l = np.log(0.9 * np.exp(-0.5 * (d / s) ** 2) + 0.1 * 0.5).sum(1) * pw
    ok = FREE[np.clip(ix(X[:, 1]), 0, GY - 1), np.clip(ix(X[:, 0]), 0, GX - 1)]
    l = np.where(ok, l, -60)
    w = np.exp(l - l.max())
    return w / w.sum()


def comb(w, r):
    n = len(w)
    u = (r.random() + np.arange(n)) / n
    return np.minimum(np.searchsorted(np.cumsum(w), u), n - 1)


def run(N, seed, inject=0.0, jump=None, keep=False, T=None, known=False):
    """known: the robot is told its place at the start (20 cm, 10 degrees), as when a person clicks on the map"""
    r = np.random.default_rng(seed)
    X = uniform(N, r)
    tr = TR if T is None else T
    if known:
        X = tr[0] + r.normal(size=(N, 3)) * np.array([0.2, 0.2, math.radians(10)])
    W = np.ones(N) / N
    out = []
    err = []
    est = None
    for i in range(1, len(tr)):
        a, b = tr[i - 1], tr[i]
        if jump is None or i != jump:
            ds = math.hypot(b[0] - a[0], b[1] - a[1])
            dt = (b[2] - a[2] + pi) % (2 * pi) - pi
        else:
            ds = dt = 0.0
        dsn = ds + r.normal(size=N) * (0.12 * ds + 0.012)
        dtn = dt + r.normal(size=N) * (0.10 * abs(dt) + 0.022)
        X = X.copy()
        X[:, 2] += dtn
        X[:, 0] += dsn * np.cos(X[:, 2])
        X[:, 1] += dsn * np.sin(X[:, 2])
        z = ray(b) + r.normal(size=NB) * 0.03
        w = weights(X, z) * W
        w /= w.sum()
        m = np.array([w @ X[:, 0], w @ X[:, 1]])
        j = w.argmax()
        near = np.hypot(X[:, 0] - X[j, 0], X[:, 1] - X[j, 1]) < 0.6
        est = np.array([np.average(X[near, 0], weights=w[near]), np.average(X[near, 1], weights=w[near])])
        err.append(float(np.hypot(*(est - b[:2]))))
        if keep:
            out.append((X.copy(), w.copy(), b.copy(), z.copy(), est.copy()))
        if 1 / np.sum(w * w) < N * 0.5:
            k = comb(w, r)
            X = X[k]
            W = np.ones(N) / N
        else:
            W = w
        if inject:
            k = r.random(N) < inject
            X[k] = uniform(int(k.sum()), r)
            W = np.where(k, 1 / N, W)  # a new guess gets a new weight: together they carry about the share `inject`
            W /= W.sum()
    return np.array(err), out


def plan(c, ox, oy, s, dark=False, lw=9):
    T = lambda x, y: (ox + s * x, oy - s * y)
    W_ = GR if dark else INK
    for x0, y0, x1, y1 in BOX:
        a = T(x0, y1)
        c.rrect(a[0], a[1], (x1 - x0) * s, (y1 - y0) * s, 5, fill=(0.30, 0.38, 0.45) if dark else (0.74, 0.78, 0.82))
    for x0, y0, x1, y1 in WALLS:
        c.line([T(x0, y0), T(x1, y1)], W_, lw)
    return T


def parts(c, T, X, w, s, col=ACT, mx=1500):
    n = len(X)
    a = np.clip(w * n, 0, 4)
    for i in range(0, n, max(1, n // mx)):
        x, y = T(X[i, 0], X[i, 1])
        q = 5 + 2.2 * a[i] ** 0.5
        c.line([(x, y), (x + q * 1.6 * math.cos(X[i, 2]), y - q * 1.6 * math.sin(X[i, 2]))], col, 2, 0.55)
        c.circ(x, y, 2.6, fill=col, a=0.75)


def frame(o, t, W=1240, H=660, laser=True):
    X, w, b, z, e = o
    c = Cv(W, H, PBf)
    s = 76
    T = plan(c, 34, H - 26, s)
    if laser:
        for a, d in zip(ANG, z):
            if d < RM - 0.05:
                q = T(b[0] + d * math.cos(b[2] + a), b[1] + d * math.sin(b[2] + a))
                c.line([T(b[0], b[1]), q], SENSE, 1.6, 0.35)
                c.circ(*q, 4, fill=SENSE)
    parts(c, T, X, w, s)
    c.bot(*T(b[0], b[1]), -b[2], 19)
    x0 = 975
    c.text(x0, 60, 'black: the robot', 28, INK, True)
    c.text(x0, 98, 'orange: guesses', 28, ACT, True)
    c.text(x0, 136, 'teal: its laser', 28, SENSE, True)
    er = float(np.hypot(*(e - b[:2])))
    sp = float(np.sqrt(w @ ((X[:, 0] - w @ X[:, 0]) ** 2 + (X[:, 1] - w @ X[:, 1]) ** 2)))
    c.text(x0, 220, 'best guess is', 28, GRY)
    c.text(x0, 266, 'wrong by', 28, GRY)
    c.text(x0, 322, f'{er:.1f} m' if er >= 1 else f'{100*er:.0f} cm', 46, ACT if er > 0.5 else GREEN, True)
    c.text(x0, 400, 'driven', 28, GRY)
    c.text(x0, 446, f'{t:.1f} m', 38, INK, True)
    return c


if do('sim') or do('gif') or do('stills') or do('o4') or do('hero'):
    f = '/tmp/robotics/C3/pf.npz'
    for sd in range(3, 40):
        er, O = run(3000, sd, keep=True)
        two = [(o[1][(o[0][:, 1] > 4) & (o[0][:, 0] < 4)].sum(), o[1][(o[0][:, 1] < 4) & (o[0][:, 0] < 4)].sum()) for o in O[:40]]
        print(sd, np.round(er[[2, 8, 14, 20, 30, 40, 60, -1]], 2), np.round([two[i] for i in (6, 12, 20, 28)], 2).tolist(), len(TR))
        if er[-1] < 0.15 and min(two[20]) > 0.3 and max(er[60:]) < 0.4:
            break
    J['main'] = dict(err=er.round(3).tolist(), n=len(TR), two=[[round(float(a), 2) for a in q] for q in two], seed=sd)
    dist = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(TR[:, :2], axis=0).T))])
    J['main']['L'] = float(dist[-1])

# FIGURE C3_part2_slide29_topic4_pf.gif
#        C3, part 2, topic C3.4 Particle filters
#        only this one: python3 C3/C3_part2_particle_filter.py gif
if do('gif'):
    fr = [frame(O[i], dist[i + 1]).arr() for i in list(range(0, len(O), 2))]
    print(len(fr))
    write_gif(fr, GIF + 'C3_part2_slide29_topic4_pf.gif', 12, 64, dither='none', hold_last=14)

# FIGURE C3_part2_slide30_topic4_pf3.png
#        C3, part 2, topic C3.4 Particle filters
#        only this one: python3 C3/C3_part2_particle_filter.py stills
if do('stills'):
    pick = [
        0,
        20,
        [i for i in range(12, len(O) - 10) if max(er[i : i + 10]) < 0.25 and np.hypot(O[i][0][:, 0] - O[i][2][0], O[i][0][:, 1] - O[i][2][1]) @ O[i][1] < 0.15][
            0
        ],
    ]
    J['main']['pick'] = pick
    J['main']['at'] = [float(dist[i + 1]) for i in pick]
    ims = []
    for i in pick:
        X, w, b, z, e = O[i]
        if i == 0:  # before the first measurement: every place is equally likely
            X, w, b = uniform(3000, np.random.default_rng(J['main']['seed'])), np.ones(3000) / 3000, TR[0]
        c = Cv(600, 430, PBf)
        T = plan(c, 20, 412, 46.5, lw=6)
        parts(c, T, X, w, 46, mx=1100)
        c.bot(*T(b[0], b[1]), -b[2], 15)
        if i == 20:  # the average of the two groups is a place where the robot is not
            m = w @ X[:, :2]
            J['main']['average'] = [float(v) for v in m]
            J['main']['near_average'] = float(w[np.hypot(*(X[:, :2] - m).T) < 0.5].sum())
            q = T(*m)
            for u in (-1, 1):
                c.line([(q[0] - 11, q[1] - 11 * u), (q[0] + 11, q[1] + 11 * u)], THINK, 6)
            c.text(q[0] - 24, q[1] + 10, 'average', 27, THINK, True, 'r')
        ims += [c.arr()]
    G_ = np.full((430, 20, 3), 255, np.uint8)
    wr('C3_part2_slide30_topic4_pf3.png', np.hstack([ims[0], G_, ims[1], G_, ims[2]]))
    print('stills', pick, [round(float(er[i]), 2) for i in pick], [round(float(dist[i + 1]), 2) for i in pick])
# how many guesses, and the kidnapped robot: C3_part2_numbers.py guesses kidnapped

# FIGURE C3_part2_slide31_topic4_wheel.gif
#        C3, part 2, topic C3.4 Particle filters
#        only this one: python3 C3/C3_part2_particle_filter.py wheel
if do('wheel'):
    W, H = 1240, 600
    w = np.array([0.06, 0.22, 0.03, 0.30, 0.09, 0.18, 0.04, 0.08])
    cols = [SENSE, ACT, THINK, AMB, GREEN, (0.18, 0.44, 0.86), (0.55, 0.35, 0.20), (0.80, 0.35, 0.60)]
    cs = np.concatenate([[0], np.cumsum(w)])
    fr = []
    offs = [
        (np.sum(np.array([int((((o_ + np.arange(8) / 8) % 1 >= cs[i]) & ((o_ + np.arange(8) / 8) % 1 < cs[i + 1])).sum()) for i in range(8)]) == 0), o_)
        for o_ in np.arange(0.001, 0.125, 0.002)
    ]
    off = max(offs)[1]
    N = 60
    o = (400, 300)
    R = 230
    u = (off + np.arange(8) / 8) % 1
    cnt = [int(((u >= cs[i]) & (u < cs[i + 1])).sum()) for i in range(8)]
    J['wheel'] = dict(w=w.tolist(), cnt=cnt)
    print('wheel', cnt, (w * 8).round(2))
    for k in range(N):
        c = Cv(W, H, PBf)
        q = ease(k / (N * 0.7))
        rotn = (1 - q) * 2.6
        for i in range(8):
            a0, a1 = 2 * pi * cs[i] - pi / 2, 2 * pi * cs[i + 1] - pi / 2
            k_ = c.c
            k_.move_to(*o)
            k_.arc(o[0], o[1], R, a0, a1)
            k_.close_path()
            c.col(cols[i], 0.9)
            k_.fill()
            am = (a0 + a1) / 2
        for j in range(8):
            a = 2 * pi * (u[j] + rotn) - pi / 2
            c.line([o, (o[0] + (R + 34) * math.cos(a), o[1] + (R + 34) * math.sin(a))], INK, 6)
            c.circ(o[0] + (R + 34) * math.cos(a), o[1] + (R + 34) * math.sin(a), 11, fill=INK)
        for i in range(8):
            am = pi * (cs[i] + cs[i + 1]) - pi / 2
            q_ = (o[0] + R * 0.66 * math.cos(am), o[1] + R * 0.66 * math.sin(am))
            c.circ(*q_, 21, fill=cols[i], stroke=WHITE, w=3)
            c.text(q_[0], q_[1] + 10, str(i + 1), 29, WHITE, True, 'c')
        c.circ(*o, 22, fill=INK)
        c.text(745, 58, 'guess', 28, GRY)
        c.text(868, 58, 'weight', 28, GRY)
        c.text(1210, 58, 'drawn', 28, GRY, al='r')
        for i in range(8):
            y = 100 + i * 62
            c.circ(775, y, 23, fill=cols[i])
            c.text(775, y + 10, str(i + 1), 28, WHITE, True, 'c')
            c.text(935, y + 10, f'{100*w[i]:.0f}%', 30, INK, al='r')
            if k >= N * 0.7:
                [c.circ(985 + m * 52, y, 19, fill=cols[i]) for m in range(cnt[i])]
                (c.text(985 - 14, y + 10, 'gone', 28, GRY) if cnt[i] == 0 else None)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part2_slide31_topic4_wheel.gif', 14, 64, dither='none', hold_last=22)
# FIGURE C3_part2_slide28_topic4_opener.gif
#        C3, part 2, topic C3.4 Particle filters
#        only this one: python3 C3/C3_part2_particle_filter.py o4
if do('o4'):
    S = 760
    fr = []
    for i in list(range(0, len(O), 3))[:46]:
        X, w, b, z, e = O[i]
        c = Cv(S, S, DK)
        T = plan(c, 28, S - 150, 58.5, True, 6)
        parts(c, T, X, w, 58, O_, 1300)
        c.bot(*T(b[0], b[1]), -b[2], 17, body=(0.94, 0.96, 0.97), eye=T_)
        fr.append(c.arr())
    write_gif(fr[7:] + [fr[-1]] * 8 + fr[:7], GIF + 'C3_part2_slide28_topic4_opener.gif', 9, 64, dither='none')

# FIGURE C3_part2_title_picture.jpg
#        C3, part 2, Title picture
#        only this one: python3 C3/C3_part2_particle_filter.py hero
if do('hero'):
    W, H = 2400, 1650
    i = J['main'].get('pick', [0, 9, 30])[1]
    X, w, b, z, e = O[i]
    r = np.random.default_rng(5)
    c = Cv(W, H, (0, 0, 0))
    s = 190
    T = plan(c, 60, H - 60, s, True, 16)
    for k in range(len(X)):
        x, y = T(X[k, 0], X[k, 1])
        q = 16
        c.circ(x, y, 10, fill=O_, a=0.14)
        c.line([(x, y), (x + q * 2 * math.cos(X[k, 2]), y - q * 2 * math.sin(X[k, 2]))], O_, 5, 0.75)
        c.circ(x, y, 6, fill=O_, a=0.95)
    p = T(b[0], b[1])
    for a, d in zip(ANG, z):
        if d < RM - 0.05:
            q = T(b[0] + d * math.cos(b[2] + a), b[1] + d * math.sin(b[2] + a))
            c.line([p, q], T_, 4, 0.55)
            c.circ(*q, 10, fill=T_)
    c.bot(*p, -b[2], 46, body=(0.94, 0.96, 0.97), eye=T_)
    im = c.arr().astype(np.float32)
    OW, OH = 2000, 1125
    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    dst = np.float32([[1080, 150], [2250, 250], [2360, 1130], [860, 905]])
    M = cv2.getPerspectiveTransform(src, dst)
    wm = cv2.warpPerspective(im, M, (OW, OH), flags=cv2.INTER_AREA)
    yy, xx = np.mgrid[0:OH, 0:OW]
    bg = np.array([22, 31, 39.0]) + np.clip(1 - np.hypot((xx - 1450) / 1050, (yy - 560) / 700), 0, 1)[..., None] * np.array([20, 26, 30])
    gl = cv2.GaussianBlur(wm, (0, 0), 16) * 0.55
    o = np.clip(bg + wm * 0.95 + gl, 0, 255)
    fx = np.clip((xx - 820) / 120.0, 0, 1)[..., None]
    o = o * fx + bg * (1 - fx)
    cv2.imwrite(AS + 'C3_part2_title_picture.jpg', o.astype(np.uint8)[..., ::-1], [1, 92])
    cv2.imwrite('/tmp/robotics/C3/v1.jpg', cv2.resize(o.astype(np.uint8)[..., ::-1], (1000, 562)))
if __name__ == '__main__':  # other programs import this file, and several at once must not write
    json.dump(J, open(PF, 'w'))
