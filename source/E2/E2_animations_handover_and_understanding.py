"""E2.2 (freeze, table, handover, situations) and E2.3: computed 2D animations"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E2_drawing_helpers import *
import json

D = do_(sys.argv[1:])
N = {}
NF = ROOT + '/E2/E2_numbers_b.json'
cl = lambda v, a, b: max(a, min(b, v))
P5 = [THINK, GRN, AMB, PINK, (0.20, 0.45, 0.75)]
H5 = [HAIR, (0.1, 0.08, 0.08), (0.45, 0.28, 0.14), (0.12, 0.10, 0.10), (0.55, 0.55, 0.57)]


def shelfrow(c, x, y, w, h, seed, bw=0.10, hi=None):
    c.rrect(x, y, w, h, 6, fill=WOOD)
    r = np.random.default_rng(seed)
    u = x + 8
    B = []
    while u < x + w - 18:
        bwid = r.uniform(16, 34)
        col = [SENSE, THINK, ACT, AMB, GRN, INK, (0.9, 0.9, 0.92), PINK][r.integers(8)]
        hh = r.uniform(0.72, 0.94) * (h - 14)
        if u + bwid < x + w - 6:
            c.rrect(u, y + h - 7 - hh, bwid - 4, hh, 3, fill=col)
            B.append((u, y + h - 7 - hh, bwid - 4, hh, col))
        u += bwid
    return B


# ---------------- freezing robot: the uncertainty of every person grows until no way is left

# FIGURE E2_topic2_freeze.gif
#        E2, "The robot that never moves again" | topic E2.2 Moving and working among people
if D('freeze'):
    W, H = 1240, 860
    fr = []
    s = 1240 / 10.0
    P = [(3.1, 0.75, -1, 0.12), (4.3, -0.55, -1, -0.05), (5.6, 0.55, -1, -0.1), (6.6, -0.75, -1, 0.1), (7.6, 0.1, -1, 0)]
    half = 1.45
    hz = []

    def free(T_, own):
        """widest free gap over all lanes when the cart arrives at time t at x=t (1 m/s) until T_"""
        ys = np.linspace(-half + 0.3, half - 0.3, 41)
        ok = np.ones(41, bool)
        for t in np.arange(0.1, T_ + 0.01, 0.1):
            for px, py, d, vy in P:
                x_ = px + d * 0.6 * t
                y_ = py + vy * t
                r = 0.25 + 0.28 + own * t
                ok &= np.hypot(x_ - t * 0.9, y_ - ys) > r
        return ok

    lane_y = np.linspace(-half + 0.3, half - 0.3, 41)
    for f in range(96):
        T_ = min(3.0, f / 60 * 3.0)
        open_ = free(max(T_, 0.1), 0.42)
        c = Cv(W, H, WHITE)
        for j, own in enumerate((0.42, 0.0)):
            y0 = j * 436
            c.rrect(0, y0, W, 424, 18, fill=FLOOR)
            X = lambda x, y: (60 + x * s, y0 + 244 - y * s)
            k = c.c
            k.save()
            k.rectangle(0, y0, W, 424)
            k.clip()
            c.line([(0, X(0, half)[1] - 8), (W, X(0, half)[1] - 8)], WOOD, 16)
            c.line([(0, X(0, -half)[1] + 8), (W, X(0, -half)[1] + 8)], WOOD, 16)
            if j == 0:
                [c.line([X(0.3, y), X(9.6, y)], GRN, 2, 0.55) for y in lane_y[open_]]
                for i, (px, py, d, vy) in enumerate(P):
                    x_, y_ = px + d * 0.6 * T_, py + vy * T_
                    c.circ(*X(x_, y_), (0.25 + own * T_) * s, fill=ACT, a=0.22)
                    c.circ(*X(x_, y_), (0.25 + own * T_) * s, stroke=ACT, w=3)
                    person(c, *X(px, py), pi, s, P5[i], H5[i])
                cart(c, *X(0, 0), 0, s)
            else:
                xr = 0.95 * T_ * 1.55
                side = lambda px, py: (1 if py >= 0 else -1)
                pts = [X(u, 0.10 * s_(u * 1.1)) for u in np.linspace(0, xr, 30)]
                c.line(pts, ACT, 6) if len(pts) > 1 else None
                for i, (px, py, d, vy) in enumerate(P):
                    x_ = px + d * 0.6 * T_
                    near = math.exp(-(((x_ - xr - 0.5) / 1.1) ** 2))
                    sd = side(px, py) if abs(py) > 0.2 else -1
                    y_ = py + sd * 0.38 * near if abs(py) < 1 else py
                    y_ = cl(y_, -half + 0.3, half - 0.3)
                    person(c, *X(x_, y_), pi, s, P5[i], H5[i], step=x_ * 5)
                    if near > 0.45:
                        a = X(x_, y_ + sd * 0.32)
                        c.arrow(a[0], a[1], a[0], a[1] - sd * 34, GRN, 5, 14)
                cart(c, *X(xr, 0.10 * s_(xr * 1.1)), 0.1 * c_(xr * 1.1), s)
            k.restore()
            c.rrect(12, y0 + 10, (610, 560)[j], 50, 10, fill=WHITE, a=0.94)
            c.text(26, y0 + 46, ('Each person may be anywhere in a circle', 'People and cart make room')[j], 33, (ACT, SENSE)[j], True)
            if j == 0:
                c.rrect(W - 560, y0 + 10, 548, 50, 10, fill=WHITE, a=0.94)
                c.text(W - 24, y0 + 46, f'{T_:.1f} s ahead: {int(open_.sum())} of 41 lanes free', 30, GRN if open_.any() else ACT, True, 'r')
        fr.append(c.arr())
    ok = [free(t, 0.42).any() for t in np.arange(0, 3.01, 0.1)]
    N['freeze_closed_at'] = float(np.arange(0, 3.01, 0.1)[ok.index(False)]) if False in ok else None
    N['freeze_noun'] = bool(free(3.0, 0.0).any())
    write_gif(fr[:70], GIF + 'E2_topic2_freeze.gif', 12, 128, 'none', hold_last=22)
# ---------------- six everyday situations (static)

# FIGURE E2_slide20_topic2_six.png
#        E2, slide 20 "Six situations that no map contains" | topic E2.2 Moving and working among people | book: Figure 36.6 (page 550)
if D('six'):
    W, H = 1800, 900
    c = Cv(W, H, WHITE)
    tw, th_ = 584, 436
    s = 112
    T6 = ['A queue', 'A blind corner', 'Two people talk', 'A narrow door', 'A white cane', 'Somebody runs']
    for i, t in enumerate(T6):
        x0 = (i % 3) * 608
        y0 = (i // 3) * 464
        c.rrect(x0, y0, tw, th_, 16, fill=FLOOR)
        k = c.c
        k.save()
        k.rectangle(x0, y0, tw, th_)
        k.clip()
        cx, cy = x0 + tw / 2, y0 + th_ / 2 + 28
        if i == 0:
            c.rrect(x0 + tw - 96, y0 + 80, 96, th_ - 100, 4, fill=WOOD)
            c.text(x0 + tw - 48, cy - 50, 'desk', 28, WHITE, True, 'c')
            for q in range(4):
                person(c, x0 + tw - 150 - q * 92, cy, 0, s, P5[q], H5[q])
            cart(c, x0 + 90, cy + 105, 0.6, s)
            c.line([(x0 + tw - 150 - 3.7 * 92, cy - 60), (x0 + tw - 120, cy - 60)], SENSE, 4, 1, [12, 10])
            c.line([(x0 + tw - 150 - 3.7 * 92, cy + 60), (x0 + tw - 120, cy + 60)], SENSE, 4, 1, [12, 10])
        if i == 1:
            c.rrect(x0 + tw / 2 - 10, y0 + 230, tw / 2 + 10, 220, 2, fill=WOOD)
            c.rrect(x0, y0 + 230, 150, 220, 2, fill=WOOD)
            cart(c, x0 + 215, y0 + th_ - 60, pi / 2, s)
            person(c, x0 + tw - 120, y0 + 155, pi, s, P5[0], step=1)
            c.arrow(x0 + tw - 170, y0 + 155, x0 + tw - 250, y0 + 155, THINK, 6, 18)
            c.text(x0 + 390, y0 + 345, '?', 90, WHITE, True)
        if i == 2:
            person(c, cx, cy - 86, -pi / 2, s, P5[1], H5[1], arms=0.34)
            person(c, cx, cy + 86, pi / 2, s, P5[3], H5[3], arms=0.34)
            c.circ(cx, cy, 60, fill=THINK, a=0.22)
            c.circ(cx, cy, 60, stroke=THINK, w=4)
            cart(c, x0 + 95, cy + 20, 0, s)
            c.arrow(x0 + 140, cy + 20, x0 + 205, cy + 20, ACT, 6, 18)
            c.arrow(x0 + 215, cy + 20, x0 + 375, cy + 20, ACT, 6, 18) if False else None
        if i == 3:
            c.rrect(cx - 12, y0, 24, th_ / 2 - 30, 2, fill=WOOD)
            c.rrect(cx - 12, cy + 78, 24, 200, 2, fill=WOOD)
            cart(c, x0 + 110, cy + 15, 0, s)
            person(c, x0 + tw - 120, cy + 15, pi, s, P5[4], H5[4], step=1)
            c.arrow(x0 + 155, cy + 15, x0 + 225, cy + 15, ACT, 6, 18)
            c.arrow(x0 + tw - 170, cy + 15, x0 + tw - 240, cy + 15, THINK, 6, 18)
        if i == 4:
            person(c, x0 + tw - 190, cy, pi, s, P5[3], H5[4], step=1.2)
            c.line([(x0 + tw - 215, cy + 20), (x0 + tw - 345, cy + 52)], WHITE, 9)
            c.line([(x0 + tw - 325, cy + 47), (x0 + tw - 345, cy + 52)], (0.85, 0.23, 0.17), 9)
            cart(c, x0 + 100, cy + 30, 0, s)
        if i == 5:
            for q in range(3):
                c.line([(x0 + tw - 120 + q * 24, cy - 34 + q * 30), (x0 + tw - 40 + q * 10, cy - 34 + q * 30)], PINK, 5, 0.6)
            person(c, x0 + tw - 190, cy, pi, s * 0.78, P5[2], H5[2], step=1.5)
            cart(c, x0 + 100, cy + 30, 0, s)
            c.arrow(x0 + tw - 240, cy, x0 + tw - 370, cy, AMB, 8, 24)
        k.restore()
        c.rrect(x0 + 12, y0 + 12, 330, 54, 10, fill=WHITE, a=0.95)
        c.text(x0 + 28, y0 + 50, f'{i+1}  {t}', 34, INK, True)
    png(c, 'six')


# ---------------- shared table: the arm slows down when the hand comes
def ik(x, y, a=0.42, b=0.40):
    d = min(math.hypot(x, y), a + b - 1e-3)
    q = math.acos((d * d - a * a - b * b) / (2 * a * b))
    t = math.atan2(y, x) - math.atan2(b * s_(q), a + b * c_(q))
    return t, q


# FIGURE E2_slide22_topic2_table.gif
#        E2, slide 22 "Two pairs of hands at one table" | topic E2.2 Moving and working among people
if D('table'):
    W, H = 1240, 860
    s = 820
    O = (330, 524)
    X = lambda x, y: (O[0] + x * s, O[1] - y * s)
    A_ = np.array([0.12, 0.55])
    B_ = np.array([0.62, 0.30])
    dt = 0.04
    u = 0
    dirn = 1
    L = []
    n = 0
    v_ = 1.0
    for k in range(330):
        t = k * dt
        hx = 1.12 - 0.52 * (ease((t - 2.6) / 1.2) - ease((t - 6.2) / 1.2))
        hy = 0.34 + 0.03 * s_(t * 2.2)
        p = A_ + (B_ - A_) * (0.5 - 0.5 * c_(pi * u))
        d = math.hypot(p[0] - hx, p[1] - hy)
        tgt = cl((d - 0.16) / 0.34, 0, 1)
        v_ += cl(tgt - v_, -0.12, 0.05)
        u += dirn * dt * v_ / 1.35
        if u >= 1:
            u = 1
            dirn = -1
            n += 1
        if u <= 0:
            u = 0
            dirn = 1
        L.append((t, p.copy(), hx, hy, d, v_, n))
    N['table'] = dict(items=n, slow=float(np.mean([l[5] < 0.3 for l in L])), mind=float(min(l[4] for l in L)))
    fr = []
    for i in range(0, 330, 3):
        t, p, hx, hy, d, v, n = L[i]
        c = Cv(W, H, WHITE)
        c.rrect(0, 0, W, 600, 18, fill=(0.93, 0.94, 0.95))
        c.rrect(40, 70, W - 80, 500, 14, fill=(0.86, 0.80, 0.70))
        b = X(*B_)
        c.rrect(b[0] - 60, b[1] - 48, 120, 96, 8, fill=WHITE, stroke=GRY, lw=3)
        a = X(*A_)
        c.rrect(a[0] - 70, a[1] - 52, 140, 104, 8, fill=WOOD)
        for q in range(5):
            c.rrect(a[0] - 58 + q * 24, a[1] - 40, 18, 80, 3, fill=[SENSE, THINK, ACT, AMB, GRN][q])
        th, q = ik(*p)
        e = (0.42 * c_(th), 0.42 * s_(th))
        P0, P1, P2 = X(0, 0), X(*e), X(*p)
        col = ACT if v < 0.35 else SENSE if v > 0.9 else AMB
        c.circ(*P0, 58, fill=INK)
        c.line([P0, P1], (0.62, 0.67, 0.72), 50)
        c.line([P1, P2], (0.72, 0.76, 0.80), 42)
        c.circ(*P1, 30, fill=INK)
        c.circ(*P0, 34, fill=col)
        c.circ(*P2, 26, fill=INK)
        [c.line([(P2[0] - 14, P2[1] + q), (P2[0] + 34, P2[1] + q)], INK, 9) for q in (-17, 17)]
        g = X(hx, hy)
        c.line([g, (g[0] + 330, g[1] + 70)], THINK, 62)
        c.line([g, (g[0] + 70, g[1] + 15)], SKIN, 46)
        [c.line([g, (g[0] - 38, g[1] + o)], SKIN, 13) for o in (-22, -8, 7, 21)]
        c.line([P2, g], col, 4, 1, [12, 12])
        m = ((P2[0] + g[0]) / 2, (P2[1] + g[1]) / 2 - 64)
        c.rrect(m[0] - 62, m[1] - 32, 124, 44, 10, fill=WHITE, a=0.9)
        c.text(m[0], m[1], f'{d*100:.0f} cm', 32, col if col != AMB else AM, True, 'c')
        c.rrect(0, 618, W, 242, 18, fill=LT)
        c.text(24, 660, 'speed of the arm', 32, INK, True)
        c.text(W - 24, 660, f'{v*100:.0f}%', 36, col if col != AMB else AM, True, 'r')
        x0, x1, yb, yt = 40, W - 40, 828, 686
        c.line([(x0, yb), (x1, yb)], GRY, 2)
        xx = lambda t_: x0 + (x1 - x0) * t_ / (330 * dt)
        c.line([(xx(l[0]), yb - (yb - yt) * l[5]) for l in L], GRY, 2, 0.35)
        (c.line([(xx(l[0]), yb - (yb - yt) * l[5]) for l in L[: i + 1]], SENSE, 6) if i else None)
        c.circ(xx(t), yb - (yb - yt) * v, 10, fill=col)
        fr.append(c.arr())
    k = int(110 * 0.33)
    fr = fr[k:] + fr[:k]
    write_gif(fr, GIF + 'E2_slide22_topic2_table.gif', 14, 128, 'none', hold_last=6)
# ---------------- handover: the weight moves from the robot to the person

# FIGURE E2_slide23_topic2_hand.gif
#        E2, slide 23 "The moment of letting go" | topic E2.2 Moving and working among people
if D('hand'):
    W, H = 1240, 860
    dt = 0.02
    m = 0.9
    g = 9.81
    L = []
    share = 0
    rel = None
    for k in range(int(5.2 / dt)):
        t = k * dt
        pull = ease((t - 1.5) / 1.3)
        load = m * g * (1 - pull)
        need = load / (2 * 0.6)
        grip = 2.0 * need  # always twice what friction (0.6, two jaws) needs for the weight that is left
        if rel is None and load < 0.01 * m * g:
            rel = t
        L.append((t, load, m * g - load, grip, rel is not None and t > rel + 0.12))
    N['hand'] = dict(weight=m * g, grip0=L[0][3], released=rel)
    fr = []
    for i in range(0, len(L), 3):
        t, lo, pe, gr, op = L[i]
        c = Cv(W, H, WHITE)
        c.rrect(0, 0, W, 540, 18, fill=LT)
        hx = 620 + (1 - ease(t / 1.2)) * 420
        lift = 0 if not op else ease((t - rel - 0.12) / 1.0)
        bx, by = 520 + lift * 150, 290 - lift * 60
        ga = 18 + min(gr, 16) * 0
        opn = 26 * (ease((t - rel) / 0.3) if rel and t > rel else 0)
        c.line([(-10, 300), (330, 300)], (0.62, 0.67, 0.72), 74)
        c.circ(330, 300, 44, fill=INK)
        c.rrect(330, 226 - opn, 196, 26, 8, fill=INK)
        c.rrect(330, 348 + opn, 196, 26, 8, fill=INK)
        c.rrect(452, 249 - opn, 74, 20, 5, fill=ACT)
        c.rrect(452, 331 + opn, 74, 20, 5, fill=ACT)
        c.rrect(bx - 90, by - 22, 330, 64, 6, fill=SENSE)
        c.rrect(bx - 84, by - 14, 318, 48, 3, fill=(0.97, 0.96, 0.92))
        c.rrect(bx - 90, by - 22, 330, 14, 5, fill=SENSE)
        c.rrect(bx - 90, by + 28, 330, 14, 5, fill=SENSE)
        X0 = hx + lift * 150 + 130
        Y0 = by
        c.line([(X0 + 130, Y0 + 70), (W + 30, Y0 + 190)], THINK, 84)
        c.line([(X0 + 60, Y0 + 40), (X0 + 150, Y0 + 78)], SKIN, 60)
        c.line([(X0 + 64, Y0 + 58), (X0 - 60, Y0 + 58)], SKIN, 26)
        c.line([(X0 + 64, Y0 + 10), (X0 - 34, Y0 - 36)], SKIN, 26)
        for x_, v, col, n in ((250, lo, SENSE, 'robot carries'), (930, pe, THINK, 'person carries')):
            c.text(x_, 70, f'{n} {v:.1f} N', 34, col, True, 'c')
        c.text(620, 502, 'gripper is open' if op else 'gripper holds', 34, GRN if op else ACT, True, 'c')
        c.rrect(0, 558, W, 302, 18, fill=LT)
        x0, x1, yb, yt = 60, W - 40, 824, 624
        xx = lambda t_: x0 + (x1 - x0) * t_ / 5.2
        yy = lambda f_: yb - (yb - yt) * f_ / 16
        c.line([(x0, yb), (x1, yb)], GRY, 2)
        for n, j, col in (('grip force', 3, ACT), ('robot', 1, SENSE), ('person', 2, THINK)):
            c.line([(xx(l[0]), yy(l[j])) for l in L[::4]], col, 2, 0.3)
            (c.line([(xx(l[0]), yy(l[j])) for l in L[: i + 1 : 2]], col, 6) if i > 2 else None)
        c.text(76, 600, 'grip force', 30, ACT, True)
        c.text(240, 600, 'carried by the robot', 30, SENSE, True)
        c.text(530, 600, 'carried by the person', 30, THINK, True)
        c.text(x1, 600, '16 N', 28, GRY, False, 'r')
        fr.append(c.arr())
    k = int(1.9 / dt / 3)
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide23_topic2_hand.gif', 15, 128, 'none', hold_last=16)
# ---------------- word error rate as an alignment
SAID = 'please bring the red book to my office'.split()
HEARD = 'please bring red cook to my own office'.split()


def align(a, b):
    M = np.zeros((len(a) + 1, len(b) + 1), int)
    M[:, 0] = range(len(a) + 1)
    M[0] = range(len(b) + 1)
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            M[i, j] = min(M[i - 1, j - 1] + (a[i - 1] != b[j - 1]), M[i - 1, j] + 1, M[i, j - 1] + 1)
    i, j = len(a), len(b)
    path = [(i, j)]
    ops = []
    while i or j:
        if i and j and M[i, j] == M[i - 1, j - 1] + (a[i - 1] != b[j - 1]):
            ops.append('=' if a[i - 1] == b[j - 1] else 'S')
            i -= 1
            j -= 1
        elif i and M[i, j] == M[i - 1, j] + 1:
            ops.append('D')
            i -= 1
        else:
            ops.append('I')
            j -= 1
        path.append((i, j))
    return M, path[::-1], ops[::-1]


M_, PT, OP = align(SAID, HEARD)
N['wer'] = dict(dist=int(M_[-1, -1]), words=len(SAID), ops=OP)

# FIGURE E2_slide25_topic3_wer.gif
#        E2, slide 25 "How many words were right?" | topic E2.3 Speech, gestures, language
if D('wer'):
    W, H = 1240, 860
    fr = []
    x0, y0, cw, ch = 250, 150, 108, 74
    cells = [(i, j) for i in range(len(SAID) + 1) for j in range(len(HEARD) + 1)]
    for f in range(96):
        c = Cv(W, H, WHITE)
        nn = min(len(cells), int(f / 50 * len(cells)))
        st = max(0, (f - 54) / 2.2)
        c.text(24, 56, 'said (down)', 32, SENSE, True)
        c.text(x0 + cw, 56, 'understood (across)', 32, THINK, True)
        for j, w in enumerate(HEARD):
            c.text(x0 + (j + 1.5) * cw, y0 - 18, w, 28, THINK, True, 'c')
        for i, w in enumerate(SAID):
            c.text(x0 - 16, y0 + (i + 1.5) * ch + 10, w, 30, SENSE, True, 'r')
        for q, (i, j) in enumerate(cells[:nn]):
            on = (i, j) in PT and PT.index((i, j)) <= st and f >= 54
            k = PT.index((i, j)) if (i, j) in PT else 0
            op = OP[k - 1] if on and k else '='
            c.rrect(x0 + j * cw + 3, y0 + i * ch + 3, cw - 6, ch - 6, 8, fill=(GRN if op == '=' else ACT) if on else LT)
            c.text(x0 + (j + 0.5) * cw, y0 + (i + 0.5) * ch + 12, str(M_[i, j]), 32, WHITE if on else GRY, on, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide25_topic3_wer.gif', 14, 96, 'none', hold_last=26)
# ---------------- who speaks when

# FIGURE E2_slide27_topic3_turn.gif
#        E2, slide 27 "When is it my turn?" | topic E2.3 Speech, gestures, language
if D('turn'):
    W, H = 1240, 860
    fr = []
    dt = 0.05
    T_ = 8.0
    wt = [0.4, 1.0, 2.0]
    sp = [(0.3, 1.9), (2.55, 4.1)]  # the person pauses 0.65 s in the middle of the sentence
    rng = np.random.default_rng(5)
    amp = lambda t: next((0.35 + 0.6 * abs(s_(t * 9.0) * s_(t * 3.7 + 1)) for a, b in sp if a <= t <= b), 0.03)
    x0 = 250
    xx = lambda t: x0 + (W - x0 - 30) * t / T_
    S_ = []
    for w in wt:
        st = None
        last = sp[0][0]
        for k in range(int(T_ / dt)):
            t = k * dt
            talk = any(a <= t <= b for a, b in sp)
            last = t if talk else last
            if t > sp[0][0] and not talk and t - last >= w:
                st = t
                break
        S_.append(st)
    N['turn'] = dict(starts=S_)
    for f in range(0, int(T_ / dt) + 1, 2):
        t = f * dt
        c = Cv(W, H, WHITE)
        c.rrect(0, 0, W, 236, 18, fill=LT)
        c.text(24, 54, 'Person', 34, THINK, True)
        c.text(24, 96, '“Please bring', 29)
        c.text(24, 130, 'the ... red book', 29)
        c.text(24, 164, 'to my office.”', 29)
        u = 0
        while u < min(t, T_):
            a = amp(u) * 70
            c.line([(xx(u), 112 - a), (xx(u), 112 + a)], THINK, 6)
            u += 0.045
        c.text(xx(2.22), 222, 'pause 0.65 s', 29, GRY, True, 'c')
        for j, (w, st) in enumerate(zip(wt, S_)):
            y = 254 + j * 204
            c.rrect(0, y, W, 190, 18, fill=LT)
            c.text(24, y + 50, 'Robot waits', 30, INK, True)
            c.text(24, y + 90, f'{w:.1f} s', 40, (ACT, GRN, AM)[j], True)
            if t >= st:
                u = st
                while u < min(t, st + 1.8):
                    a = (0.35 + 0.55 * abs(s_(u * 8 + j) * s_(u * 3.1))) * 46
                    c.line([(xx(u), y + 78 - a), (xx(u), y + 78 + a)], (ACT, GRN, AM)[j], 6)
                    u += 0.045
                c.text(xx(st), y + 166, ('interrupts', f'answers after {st-4.1:.1f} s', f'answers after {st-4.1:.1f} s')[j], 31, (ACT, GRN, AM)[j], True)
            c.line([(xx(2.55), y + 14), (xx(2.55), y + 130)], GRY, 2, 0.5, [8, 8])
            c.line([(xx(4.1), y + 14), (xx(4.1), y + 130)], GRY, 2, 0.5, [8, 8])
        c.line([(xx(min(t, T_)), 8), (xx(min(t, T_)), H - 8)], INK, 3, 0.7)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide27_topic3_turn.gif', 14, 96, 'none', hold_last=22)
# ---------------- pointing and words

# FIGURE E2_slide28_topic3_point.gif
#        E2, slide 28 "“That one!”" | topic E2.3 Speech, gestures, language | book: Figure 36.8 (page 553)
if D('point'):
    W, H = 1240, 860
    bk = [
        (
            ['red', 'blue', 'red', 'green', 'yellow', 'red', 'blue'][i],
            [(0.85, 0.23, 0.17), (0.20, 0.45, 0.75), (0.85, 0.23, 0.17), GRN, AMB, (0.85, 0.23, 0.17), (0.20, 0.45, 0.75)][i],
        )
        for i in range(7)
    ]
    n = 7
    bx = lambda i: 255 + i * 122
    ey = (W / 2 - 240, 700)
    fr = []
    sig = math.radians(8)
    aim = np.array([math.atan2(bx(i) - ey[0], ey[1] - 190) for i in range(n)])
    true = aim[2] + math.radians(5.5)  # the finger points a little beside the wanted book
    pf = np.exp(-0.5 * ((aim - true) / sig) ** 2)
    pf /= pf.sum()
    pw = np.array([0.9 if b[0] == 'red' else 0.1 / 2 for b in bk])
    pw /= pw.sum()
    pb = pf * pw
    pb /= pb.sum()
    N['point'] = dict(finger=pf.round(3).tolist(), words=pw.round(3).tolist(), both=pb.round(3).tolist())
    for f in range(84):
        a = ease(f / 22)
        b = ease((f - 28) / 16)
        d = ease((f - 52) / 18)
        c = Cv(W, H, WHITE)
        c.rrect(200, 58, W - 250, 176, 10, fill=WOOD)
        for i, (nm, col) in enumerate(bk):
            c.rrect(bx(i) - 36, 78, 72, 140, 6, fill=col)
            c.line([(bx(i) - 22, 86), (bx(i) - 22, 210)], WHITE, 3, 0.6)
        th = lambda q: (ey[0] + q[1] * math.sin(q[0]), ey[1] - q[1] * c_(q[0]))
        if a > 0:
            poly(c, [ey] + [th((true + u * sig, 560)) for u in (-1.6, 1.6)], SENSE, 0.20 * a)
            c.line([ey, th((true, 190 + 370 * a))], SENSE, 4, 1, [14, 12])
        person(c, *ey, pi / 2 - true, 300, THINK)
        p1 = th((true, 150))
        c.line([(ey[0] + 34, ey[1] - 20), p1], THINK, 30)
        c.circ(*p1, 17, fill=SKIN)
        c.line([p1, th((true, 186))], SKIN, 11)
        if b > 0:
            bubble(c, 120, 520, 250, 96, ['“That red', 'one, please.”'], THINK, 31)
        for j, (nm, p, col, o) in enumerate((('finger', pf, SENSE, a), ('words', pw, THINK, b), ('both', pb, GRN, d))):
            y = 420 + j * 146
            c.text(660, y - 36, nm, 32, col, True)
            [c.rrect(770 + i * 64, y - 30 + 74 * 0, 52, 4, 2, fill=(0.85, 0.87, 0.89)) for i in range(n)]
            for i in range(n):
                hh = 96 * p[i] * o / 0.95
                (c.rrect(770 + i * 64, y + 0 - hh - 26 + 0, 52, hh, 3, fill=bk[i][1]) if hh > 1.5 else None)
            if o > 0.95:
                i = int(p.argmax())
                c.text(770 + i * 64 + 26, y + 10, f'{100*p[i]:.0f}%', 28, col, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E2_slide28_topic3_point.gif', 14, 128, 'none', hold_last=26)
json.dump({**(json.load(open(NF)) if os.path.exists(NF) else {}), **N}, open(NF, 'w'), indent=1)
print(json.dumps(N))
