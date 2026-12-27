"""Pictures and animations for C5.5 (smooth paths and speeds). One picture: python C5/C5_part2_pictures_smooth.py improve
Everything is calculated here with the same program as in C5_part2_numbers_all.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
_argv, sys.argv = sys.argv, [sys.argv[0], 'nothing']
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C5_part2_numbers_all import *  # the library, the smoother, the rooms with tables, the limits

sys.argv = _argv
from canvas2d import *
from C5_shared_planning_library import base
import cv2

do = do_(sys.argv[1:])
png = lambda name, c: cv2.imwrite(AS + f'C5_part2_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=64, **k: write_gif(fr, GIF + f'C5_part2_{name}.gif', fps, col, dither='none', **k)
CS = 1240 / 48  # pixels per cell of 0.5 m
K = 2 * CS  # pixels per metre
T0 = 96
XL = lambda p, t=T0: (p[0] * K, t + p[1] * K)


def library_picture(top=T0):
    b = base(CS, grid=False)
    a = np.full((b.shape[0] + top, b.shape[1], 3), 255, np.uint8)
    a[top:] = b
    return a


# the middle of the library, larger: from (6.6, 0.6) to (19.4, 8.6)
CROP, KC = (6.6, 0.6, 19.4, 8.6), 1240 / 12.8


def middle(top=T0):
    b = library_picture(0)
    b = b[int(CROP[1] * K) : int(CROP[3] * K), int(CROP[0] * K) : int(CROP[2] * K)]
    b = cv2.resize(b, (1240, int(8.0 * KC)), interpolation=cv2.INTER_LINEAR)
    a = np.full((b.shape[0] + top, 1240, 3), 255, np.uint8)
    a[top:] = b
    return a


XC = lambda p, t=T0: ((p[0] - CROP[0]) * KC, t + (p[1] - CROP[1]) * KC)


def ends(c, top=T0, r=21):
    for p, n, col in ((STRING[0], 'A', SENSE), (STRING[-1], 'B', GRN)):
        x, y = XL(p, top)
        c.circ(x, y, r, fill=col, stroke=WHITE, w=3)
        c.text(x, y + 10, n, 30, WHITE, True, 'c')


# FIGURE C5_part2_topic5_opener.gif
#        "How does a way become a smooth movement?" | topic C5.5
if do('opener'):
    C = np.array([(2.4, 6.2, 0.9), (4.6, 4.0, 1.05), (6.9, 5.3, 0.85), (6.6, 1.7, 0.8), (2.2, 2.6, 0.6), (4.4, 7.8, 0.6)])
    dim = (9.0, 9.0)
    a, b = np.array([0.8, 8.1]), np.array([8.2, 0.9])
    n = 61
    u = np.linspace(0, 1, n)[:, None]
    s = Smoother(n, 10.5, lambda p: dist_discs(p, C, dim), k1=1.0, k2=0.1, k3=60, D0=0.45, eta=0.003)
    k = 100
    c = Cv(900, 900, DK)
    for q in (60, 40, 20):
        [c.circ(x * k, y * k, r * k + q, fill=tuple(v + w for v, w in zip(DK, ((60 - q) / 60 * 0.07 + 0.02, (60 - q) / 60 * 0.04 + 0.015, (60 - q) / 60 * 0.03 + 0.01)))) for x, y, r in C]
    [c.circ(x * k, y * k, r * k, fill=(0.27, 0.36, 0.44)) for x, y, r in C]
    BG = c.arr()
    R = []
    for z in (0.35, -0.35, 2.6, -2.6):
        rec = []
        s.run(a + (b - a) * u + z * np.array([0.7, 0.7]) * np.sin(pi * u) * 0.9, 400, rec)
        R.append(rec)
    fr = []
    for i in [0] * 3 + sorted(set(int(round(1.1**q)) for q in range(0, 63) if 1.1**q < 399)) + [399] * 18:
        c = from_arr(BG)
        for r in R:
            q = r[i]
            d = s.dist(q)[0]
            c.line([(v[0] * k, v[1] * k) for v in q], (0.60, 0.55, 0.95), 6, 0.75)
            [c.circ(v[0] * k, v[1] * k, 6, fill=(1, 0.45, 0.28) if e < 0.1 else AMB) for v, e in zip(q, d)]
        c.circ(*(a * k), 15, fill=ACT)
        c.circ(*(b * k), 15, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    gif('topic5_opener', fr, 12, 96)

# FIGURE C5_part2_topic5_improve.gif
#        "Improve a finished way, step by step" | topic C5.5
if do('improve'):
    rec = []
    n = 121
    s = Smoother(n, plen(STRING), in_lib, k1=1.0, k2=0.3, k3=60.0, D0=0.45, eta=0.0012)  # small steps, to see them
    s.run(resample(STRING, n), 700, rec)
    BG = middle()
    ks = [0] * 8 + sorted(set(int(round(1.17**q)) for q in range(0, 42) if 1.17**q < 699)) + [700]
    fr = []
    for i in ks:
        p = rec[i]
        d, g = in_lib(p)
        c = from_arr(BG)
        c.c.save()
        c.c.rectangle(0, T0, 1240, 900)
        c.c.clip()
        c.line([XC(v) for v in STRING], (0.62, 0.68, 0.73), 5, 1, [5, 10])
        c.line([XC(v) for v in p], AMB, 9)
        for v, e, w in list(zip(p, d, g))[::2]:
            if e < 0.43:
                x, y = XC(v)
                L = 34 + 260 * (0.45 - e)
                c.arrow(x, y, x + w[0] * L, y + w[1] * L, THINK, 5, 15)
        c.c.restore()
        m = sum(s.cost(p))
        c.text(4, 40, f'Step {i}', 38, INK, True)
        c.text(1236, 40, f'{plen(p):.1f} m, gap {100 * d.min():.0f} cm', 36, GRN if i > 300 else ACT, True, 'r')
        c.text(4, 82, 'violet: away from the things. Dashed: the way of part 1 with its corners', 30, GRY)
        fr.append(c.arr())
    gif('topic5_improve', fr, 8, 72, hold_last=16)
    print('small steps end', plen(rec[-1]), in_lib(rec[-1])[0].min())

# FIGURE C5_part2_topic5_wishes.png
#        "Three wishes, one number" | topic C5.5
if do('wishes'):
    x0, y0, x1, y1 = 7.0, 0.6, 13.6, 7.2  # part of the library around the first door
    k = 590 / (x1 - x0)
    BG = cv2.resize(library_picture(0), None, fx=k / K, fy=k / K, interpolation=cv2.INTER_AREA)
    c = Cv(1240, 1240 // 3 + 96 + 10, WHITE)
    w = 400
    f = w / 590
    for z, (t, sub, a) in enumerate((('Too weak: “keep away”', 'short, close to the wall', dict(k2=0.02, k3=1.5)), ('Balanced', 'short, smooth, with a gap', dict(k2=0.3, k3=60.0)), ('Too strong: “stay straight”', 'smooth, and through the wall', dict(k2=40.0, k3=1.0)))):
        s = Smoother(201, plen(STRING), in_lib, k1=1.0, D0=0.45 if z != 2 else 0.45, **a)
        p = s.run(resample(STRING, 201), 4000)
        g = in_lib(p)[0].min()
        print(t, plen(p), g)
        ox = z * 420
        img = cv2.resize(BG[int(y0 * k) : int(y1 * k), int(x0 * k) : int(x1 * k)], (w, w), interpolation=cv2.INTER_AREA)
        A_ = c.arr()
        A_[96 : 96 + w, ox : ox + w] = img
        c = from_arr(A_)
        c.c.save()
        c.c.rectangle(ox, 96, w, w)
        c.c.clip()
        c.line([(ox + (v[0] - x0) * k * f, 96 + (v[1] - y0) * k * f) for v in p], (ACT, GRN, ACT)[z], 9)
        c.c.restore()
        c.text(ox, 36, t, 31, INK, True)
        c.text(ox, 78, sub, 28, (ACT, GRN, ACT)[z], True)
    png('topic5_wishes', c)

# FIGURE C5_part2_topic5_distance.png
#        "A map of distances" | topic C5.5
if do('distance'):
    q = 4
    yy, xx = np.mgrid[0 : 775 // q + 1, 0 : 1240 // q]
    P = np.stack([(xx.ravel() + 0.5) * q / K, (yy.ravel() + 0.5) * q / K], 1)
    d = in_lib(P)[0].reshape(xx.shape)
    lev = [0.25, 0.5, 0.75, 1.0]
    u = np.clip(np.ceil(np.clip(d, 0, 1.2) / 0.2) * 0.2 / 1.2, 0, 1)[..., None]
    im = (np.array((250, 196, 172)) * (1 - u) + np.array((252, 253, 254)) * u).astype(np.uint8)
    im = cv2.resize(im, (im.shape[1] * q, im.shape[0] * q), interpolation=cv2.INTER_NEAREST)[:775, :1240]
    b = base(CS, grid=False)[:775]
    mask = (b < 235).any(2)
    im[mask] = b[mask]
    c = from_arr(im)
    for x in np.arange(0.6, 24, 0.95):
        for y in np.arange(0.6, 15, 0.8):
            e, g = in_lib(np.array([[x, y]]))
            if 0.12 < e[0] < 0.9 and max(abs(g[0])) < 1.01:
                L = 40 * (1 - e[0] / 1.1)
                c.arrow(x * K, y * K, x * K + g[0][0] * L, y * K + g[0][1] * L, THINK, 4, 13)
    for x, y in ((3.0, 7.9), (15.6, 10.0), (12.2, 12.3)):
        e = in_lib(np.array([[x, y]]))[0][0]
        c.rrect(x * K + 14, y * K - 22, 124, 44, 8, fill=WHITE)
        c.circ(x * K, y * K, 11, fill=INK, stroke=WHITE, w=2)
        c.text(x * K + 22, y * K + 12, f'{e:.2f} m'.replace('-', '−'), 34, INK, True)
        print('distance', x, y, e)
    png('topic5_distance', c)

# FIGURE C5_part2_topic5_tries.gif
#        "One try gets stuck, 24 tries" | topic C5.5
if do('tries'):
    C = room(0)
    SM = smoothers(C)
    s = SM[0]
    r = np.random.default_rng([0, 1])
    REC, OK, LEN_ = [], [], []
    for i in range(24):
        rec = []
        p = improve_guess(SM, first_guess(r), rec)
        REC.append(rec)
        OK.append(s.dist(resample(p, 600))[0].min() >= SAFE)
        LEN_.append(plen(p))
    n = sum(OK)
    b = min((i for i in range(24) if OK[i]), key=lambda i: LEN_[i])
    print('room 0:', n, 'of 24 free, best', LEN_[b], 'first try', OK[0], 'longest free', max(l for l, o in zip(LEN_, OK) if o))
    k = 100
    c = Cv(1240, 696)
    c.c.rectangle(0, 96, 1240, 600)
    c.col((0.985, 0.99, 0.995))
    c.c.fill()
    [c.circ(x * k, 96 + y * k, a * k, fill=(0.20, 0.26, 0.31)) for x, y, a in C]
    A_ = c.arr()
    A_[:96] = 255
    BG = A_
    X = lambda v: (v[0] * k, 96 + v[1] * k)
    fr = []
    ks = [0] * 8 + sorted(set(int(round(1.17**i)) for i in range(0, 36) if 1.17**i < 160)) + [200, 480, 480, 480, 480]
    for i in ks + [-1] * 14:
        c = from_arr(BG)
        for j in range(24):
            q = REC[j][i]
            col = THINK if 0 <= i < 480 else GRN if OK[j] else ACT
            c.line([X(v) for v in q], col, 4, 0.7 if col is THINK else 0.85)
        if i < 0:
            c.line([X(v) for v in REC[b][-1]], AMB, 12)
        for v, col in ((GOAL[0], SENSE), (GOAL[1], GRN)):
            c.circ(*X(v), 16, fill=col, stroke=WHITE, w=3)
        t = '24 random first guesses' if i == 0 else f'Step {i}, all 24 at the same time' if 0 < i < 480 else f'{n} of 24 found a free way' if i >= 0 else f'{n} of 24 are free. The best one: {LEN_[b]:.1f} m'
        c.text(4, 40, t, 38, INK if 0 <= i < 480 else GRN, True)
        c.text(4, 82, 'green: free, red: touches a table' if i >= 480 or i < 0 else 'every guess is improved on its own', 30, GRY)
        fr.append(c.arr())
    gif('topic5_tries', fr[-14:] + fr[:-14], 9, 72)

    # FIGURE C5_part2_topic5_stuck.png: one try that ends in a table | "The wrong side of the table"
    j = next(i for i in range(24) if not OK[i])
    c = from_arr(BG)
    p = np.array(json.load(open(ROOT + '/C5/C5_part2_numbers_all.json'))['stuck']['way'])  # the same try, settled completely: a true local minimum (numbers: part "stuck")
    assert json.load(open(ROOT + '/C5/C5_part2_numbers_all.json'))['stuck']['try_number'] == j + 1
    d, g = s.dist(p)
    c.line([X(v) for v in REC[j][0]], (0.62, 0.68, 0.73), 5, 1, [5, 10])
    c.line([X(v) for v in p], ACT, 9)
    for v, e, w in list(zip(p, d, g)):
        if e < 0.12:
            c.arrow(*X(v), X(v)[0] + w[0] * 70, X(v)[1] + w[1] * 70, THINK, 5, 16)
    for v, col in ((GOAL[0], SENSE), (GOAL[1], GRN)):
        c.circ(*X(v), 16, fill=col, stroke=WHITE, w=3)
    c.text(4, 40, f'Try {j + 1}: no small change makes it better', 38, ACT, True)
    c.text(4, 82, 'dashed: first guess, red: the end, violet: pushes that cancel each other', 30, GRY)
    png('topic5_stuck', c)

# FIGURE C5_part2_topic5_speed.gif
#        "How fast along the way?" | topic C5.5
if do('speed') or do('ways'):
    s, p0, p = smooth_library()
    XX, S, kap = dense(p)
    v, lim = profile(S, kap, TOP, SIDE, GAS, BRAKE)
    t = np.r_[0, np.cumsum(2 * np.diff(S) / np.maximum(v[1:] + v[:-1], 1e-9))]
if do('speed'):
    cl = lambda w: tuple(a + (b - a) * w for a, b in zip((0.89, 0.34, 0.18), (0.18, 0.62, 0.36)))
    A_ = library_picture()
    c = from_arr(A_)
    for i in range(0, len(S) - 10, 10):
        c.line([XL(XX[i]), XL(XX[i + 10])], cl(np.clip((v[i] - 0.7) / 0.28, 0, 1)), 12)
    ends(c)
    BG = c.arr()
    fr = []
    for i in range(72):
        T = t[-1] * i / 71
        j = int(np.searchsorted(t, T).clip(0, len(S) - 1))
        c = from_arr(BG)
        x, y = XL(XX[j])
        c.circ(x, y, 0.2 * K + 8, fill=INK, stroke=WHITE, w=4)
        c.text(4, 40, f'{T:.0f} s' if i < 71 else f'{S[-1]:.1f} m in {t[-1]:.0f} s', 38, INK if i < 71 else GRN, True)
        c.text(1236, 40, f'{v[j]:.1f} m/s', 38, cl(np.clip((v[j] - 0.7) / 0.28, 0, 1)), True, 'r')
        c.text(4, 82, 'green: 1.0 m/s, red: 0.7 m/s or slower', 30, GRY)
        fr.append(c.arr())
    gif('topic5_speed', fr, 10, 80, hold_last=12)

# FIGURE C5_part2_topic5_ways.png
#        "Three ways from A to B" | topic C5.5
if do('ways'):
    c = from_arr(middle(0))
    c.line([XC(q, 0) for q in GRIDWAY], THINK, 8)
    c.line([XC(q, 0) for q in STRING], ACT, 8)
    c.line([XC(q, 0) for q in XX[::10]], GRN, 12)
    png('topic5_ways', c)
