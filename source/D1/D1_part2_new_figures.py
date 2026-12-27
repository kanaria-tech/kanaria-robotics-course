"""New and redrawn figures of lecture D1, part 2.   python3 D1/D1_part2_new_figures.py name ...      without a name: all of them
main:   fingers can push pairs ask count contacts twist room marks chain net light fold cake sets
deeper: wrench ball ring maps towel crossing cable control
The pictures in 3D (three jobs, grasps on the cup, scores for poses) are in D1_part2_new_figures_3d.py.
Numbers in the pictures are calculated here or read from D1_part2_measured.json, D1_part2_measured_deeper.json and D1_part2_webots_measurements.json."""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1', ROOT + '/webots_exercises/D1_2_hold_it/controllers/hold']
_names, sys.argv = sys.argv[1:], [sys.argv[0], 'nothing']
import start
from canvas2d import *
import tools as TT
from D1_part2_robust import P_side, beside

do = lambda n: not _names or n in _names
rd = lambda f: json.load(open(ROOT + '/D1/' + f)) if os.path.exists(ROOT + '/D1/' + f) else {}
M, Q_, WB = rd('D1_part2_measured.json'), rd('D1_part2_measured_deeper.json'), rd('D1_part2_webots_measurements.json')
AMB2 = (0.65, 0.42, 0.02)  # dark yellow, readable on white
CONE = (0.95, 0.66, 0.23)
BODY = (0.80, 0.84, 0.88)
CUPC = (0.86, 0.20, 0.16)
MID = lambda g: -g.angle - g.arm
ROOM = lambda g: -g.angle - g.arm + 2 * min(g.room, 20)
AL = math.atan(0.5)


def save(n, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + n, a[..., ::-1], [1, 94] if n.endswith('jpg') else [])
    print(n, a.shape[1], 'x', a.shape[0])


def finger(c, p, u, k, wide=12, thick=16, back=0):
    """finger seen from above: its pad touches at p (pixels), u: direction in which it presses (pixels, y down), k: pixels per millimetre"""
    u = np.array(u, float) / np.linalg.norm(u)
    t = np.array([-u[1], u[0]])
    p = np.array(p, float) - u * back
    q = lambda a, b: tuple(p - u * a * k + t * b * k)
    poly(c, [q(0, -wide / 2), q(4, -wide / 2), q(4, wide / 2), q(0, wide / 2)], SENSE)
    poly(c, [q(4, -wide / 2), q(thick, -wide / 2), q(thick, wide / 2), q(4, wide / 2)], INK)


def cone(c, p, n, k, al=AL, L=34, a=0.55):
    """friction cone at p (pixels) around the inward normal n (pixels, y down)"""
    n = np.array(n, float) / np.linalg.norm(n)
    e = [np.array(rot(n, s * al)) for s in (1, -1)]
    poly(c, [tuple(p), tuple(p + e[0] * L * k / c_(al)), tuple(p + e[1] * L * k / c_(al))], CONE, a)


def tick(c, x, y, ok, r=24):
    c.circ(x, y, r, fill=GRN if ok else ACT)
    if ok:
        c.line([(x - r * 0.45, y + r * 0.02), (x - r * 0.1, y + r * 0.38), (x + r * 0.5, y - r * 0.36)], WHITE, r * 0.22)
    else:
        for s in (-1, 1):
            c.line([(x - r * 0.36, y - s * r * 0.36), (x + r * 0.36, y + s * r * 0.36)], WHITE, r * 0.22)


# FIGURE D1_part2_topic0_fingers.png
#        D1, part 2: "The robot knows where the cup is" | Opening
if do('fingers'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 4.1
    x0, y0 = 620, 560  # middle of the cup on the table
    c.line([(40, y0), (W - 40, y0)], (0.66, 0.49, 0.33), 10)
    P = lambda x, z: (x0 + k * x, y0 - 5 - k * z)
    poly(c, [P(-30, 0), P(30, 0), P(40, 90), P(-40, 90)], CUPC)
    c.line([P(-40, 90), P(40, 90)], (0.62, 0.12, 0.09), 6)
    for s in (-1, 1):  # fingers come from above, opened 85 mm, tips 25 mm below the rim
        x = s * 42.5
        for w0, w1, z1, col in ((3, 12, 126, INK), (0, 3, 100, SENSE)):
            a, b = P(x + s * w0, 65), P(x + s * w1, z1)
            c.rrect(min(a[0], b[0]), b[1], abs(b[0] - a[0]), a[1] - b[1], 3, fill=col)
    y = P(0, 108)[1]
    c.arrow(x0, y, *P(-42.0, 108), INK, 4, 16)
    c.arrow(x0, y, *P(42.0, 108), INK, 4, 16)
    c.text(x0, y - 14, 'hand open: 85 mm', 33, INK, True, 'c')
    y = P(0, 74)[1]
    c.arrow(x0, y, *P(-37.6, 74), WHITE, 4, 16)
    c.arrow(x0, y, *P(37.6, 74), WHITE, 4, 16)
    c.text(x0, y + 42, 'cup: 80 mm', 33, WHITE, True, 'c')
    c.text(40, 230, 'Free on each side:', 35, INK, True)
    c.text(40, 280, '2.5 mm', 46, ACT, True)
    q = P(-41.2, 84)
    c.line([(196, 268), (q[0] - 2, q[1])], ACT, 4)
    c.text(W - 40, 230, 'Usual error:', 35, INK, True, 'r')
    c.text(W - 40, 280, '7 mm', 46, ACT, True, 'r')
    xx, yy = W - 200, 330
    c.line([(xx, yy), (xx + 7 * k, yy)], ACT, 9)
    for d in (0, 7 * k):
        c.line([(xx + d, yy - 15), (xx + d, yy + 15)], ACT, 4)
    c.text(W - 40, yy + 12, 'to scale', 31, GRY, False, 'r')
    c.text(40, 612, 'Cup and hand from the side, drawn to scale', 31, GRY)
    save('D1_part2_topic0_fingers.png', c)

# FIGURE D1_part2_topic2_can.png
#        D1, part 2: "Friction holds the can" | topic D1.2
if do('can'):
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k, x0, y0 = 3.55, 620, 290
    w, h = 66 * k, 120 * k
    c.rrect(x0 - w / 2, y0 - h / 2, w, h, 10, fill=(0.25, 0.55, 0.32))
    c.rrect(x0 - w / 2, y0 - 22 * k, w, 44 * k, 0.1, fill=(0.93, 0.93, 0.90))
    for s in (-1, 1):
        x = x0 + s * w / 2
        a, b = sorted((x, x + s * 14))
        c.rrect(a, y0 - 60, b - a, 120, 3, fill=SENSE)
        a, b = sorted((x + s * 14, x + s * 48))
        c.rrect(a, y0 - 76, b - a, 152, 6, fill=INK)
        c.arrow(x + s * 230, y0, x + s * 60, y0, ACT, 12, 34)
        c.text(x + s * 145, y0 - 26, '3.5 N', 38, ACT, True, 'c')
        c.arrow(x - s * 30, y0 + 40, x - s * 30, y0 - 72, SENSE, 9, 28)
        c.text(x + s * 60, y0 - 104, 'friction 1.7 N', 34, SENSE, True, 'l' if s > 0 else 'r')
    c.arrow(x0, y0 + 60, x0, y0 + 60 + 218, INK, 12, 34)
    c.text(x0 + 28, y0 + 268, 'weight 3.43 N', 36, INK, True)
    c.text(34, 56, 'A full can, 350 g', 36, INK, True)
    c.text(34, 630, 'Friction 0.5: each finger carries up to half of its push', 32, GRY)
    save('D1_part2_topic2_can.png', c)

# FIGURE D1_part2_topic2_push.png
#        D1, part 2: "The cone, calculated" | topic D1.2
if do('push'):
    W, H = 1240, 560
    c = Cv(W, H)
    F, mu = 20.0, 0.5
    for j, an in enumerate((20, 30)):
        x0 = j * 632
        ok = math.tan(math.radians(an)) < mu
        panel(c, x0, 608, H, f'{an}° crooked', '', INK)
        c.text(x0 + 584, 50, 'holds' if ok else 'slips', 38, GRN if ok else ACT, True, 'r')
        p = np.array([x0 + 285.0, 330.0])
        a = math.radians(an)
        # surface tilted by an, the finger pushes straight down
        t = np.array([c_(a), s_(a)])
        nn = np.array([-s_(a), c_(a)])  # into the thing (y down)
        q = [p - t * 270, p + t * 290, p + t * 290 + nn * 200, p - t * 270 + nn * 200]
        k_ = c.c
        k_.save()
        k_.rectangle(x0 + 12, 100, 584, 372)
        k_.clip()
        poly(c, [tuple(v) for v in q], (0.80, 0.68, 0.52))
        k_.restore()
        s = 8.2
        c.arrow(*(p - np.array([0, F * s])), *(p - np.array([0, 4])), ACT, 12, 30)
        c.text(p[0] - 22, p[1] - F * s + 26, '20 N', 38, ACT, True, 'r')
        al, fr = F * s_(a), mu * F * c_(a)
        o = p - nn * 26
        c.arrow(*(o), *(o + t * al * s * 2.0), INK, 9, 26)
        c.arrow(*(p + nn * 34), *(p + nn * 34 - t * fr * s * 2.0), SENSE, 9, 26)
        c.text(x0 + 24, 508, f'slides with {al:.1f} N', 34, INK, True)
        c.text(x0 + 584, 508, f'friction: up to {fr:.1f} N', 34, SENSE, True, 'r')
        c.text(x0 + 24, 544, '', 30, GRY)
    save('D1_part2_topic2_push.png', c)


# ---- a smooth outline: one finger presses straight, the other comes from the opposite side
def outline(n=1440):
    t = np.linspace(0, 2 * pi, n, endpoint=False)
    r = 150 + 46 * np.cos(2 * t) + 26 * np.cos(3 * t + 0.6) + 12 * np.cos(5 * t)
    return np.stack([r * np.cos(t) * 1.25, r * np.sin(t) * 0.92], 1)


# FIGURE D1_part2_topic2_line.gif
#        D1, part 2: "Two fingers, two cones" | topic D1.2 | redrawn from D1_part2_slide07_topic2_anti.gif: other words on the right
if do('pairs'):
    Q = outline()
    ln = len(Q)
    d = np.roll(Q, -1, 0) - Q
    Nn = np.stack([-d[:, 1], d[:, 0]], 1)
    Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    good, part, ang = np.zeros(ln, bool), np.zeros(ln, int), np.zeros(ln)
    for i in range(ln):
        o, u, A, e = Q[i], Nn[i], Q, np.roll(Q, -1, 0) - Q
        det = u[0] * e[:, 1] - u[1] * e[:, 0]
        dd = np.where(np.abs(det) < 1e-9, 1e9, det)
        s = ((A[:, 0] - o[0]) * e[:, 1] - (A[:, 1] - o[1]) * e[:, 0]) / dd
        k = ((A[:, 0] - o[0]) * u[1] - (A[:, 1] - o[1]) * u[0]) / dd
        b = int(np.where((s > 5) & (k >= 0) & (k < 1), s, 1e9).argmin())
        part[i], ang[i] = b, math.acos(np.clip(-(Nn[b] @ u), -1, 1))
        good[i] = ang[i] < AL
    print('share if the first finger presses straight', good.mean())
    W, H, cx, cy = 1240, 620, 430, 322
    px = lambda p: (cx + p[0], cy - p[1])
    fr, N = [], 96
    for k in range(N):
        i = int(k * ln / N)
        b, ok = part[i], good[i]
        col = GRN if ok else ACT
        c = Cv(W, H)
        c.rrect(1, 1, 858, H - 2, 18, fill=LT)
        poly(c, [px(q) for q in Q], BODY)
        for m in range(0, i + 1, 3):
            c.line([px(Q[m]), px(Q[min(m + 3, ln - 1)])], GRN if good[m] else ACT, 7, 0.9)
        for q, nn in ((Q[i], Nn[i]), (Q[b], Nn[b])):
            poly(c, [px(q), px(q + np.array(rot(nn, AL)) * 120 / c_(AL)), px(q + np.array(rot(nn, -AL)) * 120 / c_(AL))], CONE, 0.45)
        c.line([px(Q[i]), px(Q[b])], col, 6)
        u = (Q[b] - Q[i]) / np.linalg.norm(Q[b] - Q[i])
        for q, sg in ((Q[i], -1), (Q[b], 1)):
            c.line([px(q + u * sg * 8), px(q + u * sg * 78)], INK, 30)
            c.circ(*px(q + u * sg * 14), 15, fill=SENSE)
        c.text(24, 48, 'friction 0.5: cones of 27°', 32, AMB2, True)
        c.text(890, 56, 'The first finger', 31, GRY)
        c.text(890, 100, 'presses straight', 36, INK, True)
        c.text(890, 176, 'The second finger', 31, GRY)
        c.text(890, 224, f'{math.degrees(ang[i]):.0f}° crooked', 40, col, True)
        tick(c, 914, 318, ok)
        c.text(956, 330, 'both cones: holds' if ok else 'outside: slips', 32, col, True)
        c.text(890, 460, 'Green: such places', 31, GRY)
        c.text(890, 500, f'{100 * good.mean():.0f}% of the outline', 36, INK, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 8 + fr, GIF + 'D1_part2_topic2_line.gif', 9, 96, dither='none')

# FIGURE D1_part2_topic2_ask.png, D1_part2_topic2_answer.png
#        D1, part 2: "Which of these four hold? Predict first" and the slide after it | topic D1.2
if do('ask'):
    can = TT.circle(33, 72)
    book = [(-65, -30), (65, -30), (65, 30), (-65, 30)]
    cake = TT.THINGS[4][3]
    ang = TT.THINGS[3][3]
    D_ = [
        ('A', 'can', can, (-33 * c_(0.0), 0), (33, 0)),
        ('B', 'book, at a corner', book, (-20, -30), (65, 8)),
        ('C', 'slice of cake', cake, None, None),
        ('D', 'can, beside the middle', can, None, None),
    ]
    # cake: 18 degrees on both sides, 5 mm in front of the heavy middle; can beside its middle: 20 mm
    D_[2] = ('C', 'slice of cake', cake, (0, -26.0), (0, 26.0))
    D_[3] = ('D', 'can, beside the middle', can, (-math.sqrt(33**2 - 21**2), 21), (math.sqrt(33**2 - 21**2), 21))
    ctr = [(0, 0), (4, 0), (-20, 0), (0, 0)]

    def normal(o, p):
        if len(o) > 20:  # the can is round
            return -np.array(p) / np.linalg.norm(p)
        d = [(abs((q[0] - r[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - r[1])) / math.hypot(q[0] - r[0], q[1] - r[1]), r, q) for r, q in zip(o, o[1:] + o[:1])]
        d = [v for v in d if min(v[1][0], v[2][0]) - 1 <= p[0] <= max(v[1][0], v[2][0]) + 1 and min(v[1][1], v[2][1]) - 1 <= p[1] <= max(v[1][1], v[2][1]) + 1]
        _, r, q = min(d, key=lambda v: v[0])
        n = np.array([-(q[1] - r[1]), q[0] - r[0]])
        return n / np.linalg.norm(n)

    out = {}
    for answer in (False, True):
        W, H = 1240, 700
        c = Cv(W, H)
        for j, (l, nm, o, a, b) in enumerate(D_):
            x0, y0 = (j % 2) * 632, (j // 2) * 356
            c.rrect(x0 + 1, y0 + 1, 606, 342, 18, fill=LT)
            k = 2.35
            px = lambda p: np.array((x0 + 330 + k * (p[0] - ctr[j][0]), y0 + 178 - k * (p[1] - ctr[j][1])))
            poly(c, [tuple(px(p)) for p in o], BODY)
            a_, b_ = np.array(a, float), np.array(b, float)
            u = (b_ - a_) / np.linalg.norm(b_ - a_)
            na, nb = normal(o, a), normal(o, b)
            aa, ab = [math.degrees(math.acos(np.clip(v, -1, 1))) for v in (na @ u, -nb @ u)]
            ok = max(aa, ab) < math.degrees(AL)
            fl = lambda v: np.array([v[0], -v[1]])
            if answer:
                cone(c, px(a_), fl(na), k, L=22)
                cone(c, px(b_), fl(nb), k, L=22)
            c.line([tuple(px(a_)), tuple(px(b_))], (GRN if ok else ACT) if answer else INK, 5, 1, None if answer else [10, 10])
            finger(c, px(a_), fl(u), k)
            finger(c, px(b_), fl(-u), k)
            c.text(x0 + 24, y0 + 58, l, 50, THINK, True)
            c.text(x0 + 70, y0 + 54, nm, 33, INK, True)
            if answer:
                tick(c, x0 + 52, y0 + 292, ok)
                c.text(x0 + 88, y0 + 304, f'{max(aa, ab):.0f}°', 38, GRN if ok else ACT, True)
            out[l] = (round(aa, 1), round(ab, 1), ok)
        save('D1_part2_topic2_answer.png' if answer else 'D1_part2_topic2_ask.png', c)
    print(out)

# FIGURE D1_part2_topic2_count.png
#        D1, part 2: "The number of fingers does not decide" | topic D1.2. The results come from D1_part2_code_force_closure.py
if do('count'):
    from D1_part2_code_force_closure import closure, wrenches

    G_ = [
        [('2 fingers', [((0, 30), (0, -1)), ((0, -30), (0, 1))]), ('2 fingers', [((50, 8), (-1, 0)), ((-10, -30), (0, 1))])],
        [('3 fingers', [((-28, 30), (0, -1)), ((28, 30), (0, -1)), ((0, -30), (0, 1))]), ('3 fingers', [((-32, 30), (0, -1)), ((0, 30), (0, -1)), ((32, 30), (0, -1))])],
    ]
    W, H = 1240, 640
    c = Cv(W, H)
    k = 2.6
    for i, r in enumerate(G_):
        for j, (nm, f) in enumerate(r):
            x0, y0 = j * 632, i * 326
            ok = closure(wrenches([p for p, _ in f], [n for _, n in f], 0.5, 50))
            c.rrect(x0 + 1, y0 + 1, 606, 312, 18, fill=LT)
            px = lambda p: np.array((x0 + 360 + k * p[0], y0 + 158 - k * p[1]))
            poly(c, [tuple(px(p)) for p in ((-50, -30), (50, -30), (50, 30), (-50, 30))], BODY)
            for p, n in f:
                n_ = np.array([n[0], -n[1]], float)
                cone(c, px(p), n_, k, L=18)
                finger(c, px(p), n_, k, thick=13)
            c.text(x0 + 24, y0 + 54, nm, 36, INK, True)
            tick(c, x0 + 50, y0 + 256, ok)
            c.text(x0 + 84, y0 + 268, 'held' if ok else 'gets out', 34, GRN if ok else ACT, True)
            if not ok:  # the direction into which the box can move
                q0 = px((-50, 30)) if len(f) == 2 else px((0, -30))
                v = np.array([-0.72, -0.72]) if len(f) == 2 else np.array([0, 1.0])
                c.arrow(*(q0 + v * 6), *(q0 + v * (82 if len(f) == 2 else 62)), ACT, 10, 28)
            print(nm, ok)
    save('D1_part2_topic2_count.png', c)

# FIGURE D1_part2_topic2_contacts.png
#        D1, part 2: "Point, soft pad, suction cup" | topic D1.2
if do('contacts'):
    W, H = 1860, 560
    c = Cv(W, H)
    wd, gp = 604, 24
    for j, (t, sub) in enumerate((('Hard point', 'a steel fingertip'), ('Soft pad', 'a rubber finger'), ('Suction cup', 'air is pumped out'))):
        x0 = j * (wd + gp)
        panel(c, x0, wd, H, t, sub, INK, sz=40)
        xm, ys = x0 + wd / 2, 330
        c.rrect(x0 + 30, ys, wd - 60, 120, 6, fill=(0.80, 0.68, 0.52))
        if j == 0:
            c.line([(xm, ys - 190), (xm, ys - 26)], INK, 40)
            c.circ(xm, ys - 24, 23, fill=INK)
        elif j == 1:
            c.line([(xm, ys - 190), (xm, ys - 60)], INK, 40)
            c.rrect(xm - 74, ys - 62, 148, 62, 22, fill=SENSE)
            c.rrect(xm - 74, ys - 24, 148, 24, 4, fill=SENSE)
        else:
            c.line([(xm, ys - 190), (xm, ys - 90)], INK, 26)
            poly(c, [(xm - 20, ys - 92), (xm + 20, ys - 92), (xm + 92, ys), (xm + 74, ys), (xm + 12, ys - 72), (xm - 12, ys - 72), (xm - 74, ys), (xm - 92, ys)], SENSE)
        c.arrow(xm, ys + 12, xm, ys + 92, ACT, 11, 30)  # press
        for s in (-1, 1):  # friction to the sides
            c.arrow(xm + s * 110, ys + 34, xm + s * 215, ys + 34, SENSE, 9, 28)
        if j == 1:
            arc(c, (xm, ys - 120), 92, math.radians(200), math.radians(340), THINK, 9)
            a = math.radians(340)
            c.arrow(xm + 92 * c_(a) - 6, ys - 120 - 92 * s_(a) - 20, xm + 92 * c_(a) + 3, ys - 120 - 92 * s_(a) + 14 - 24, THINK, 9, 28)
        if j == 2:
            c.arrow(xm + 170, ys - 30, xm + 170, ys - 168, POWERC if 0 else AMB2, 11, 30)
        L = [['press', 'hold to the side'], ['press', 'hold to the side', 'hold against twisting'], ['press', 'hold to the side', 'pull']][j]
        cc = {'press': ACT, 'hold to the side': SENSE, 'hold against twisting': THINK, 'pull': AMB2}
        x = x0 + 30
        c.text(x, 494, L[0], 32, cc[L[0]], True)
        w = c.text(x + 92, 494, L[1], 32, cc[L[1]], True)
        if len(L) > 2:
            c.text(x if j == 1 else x + 92 + w + 24, 534 if j == 1 else 494, L[2], 32, cc[L[2]], True)
    save('D1_part2_topic2_contacts.png', c)

# FIGURE D1_part2_topic2_twist.png
#        D1, part 2: "A long arm twists" | topic D1.2
if do('twist'):
    T = M['twist']
    W, H = 1240, 660
    c = Cv(W, H)
    ham = TT.THINGS[2][3]
    k = 2.45
    for i, (arm, txt, col) in enumerate(((102, 'far', ACT), (13, 'near', GRN))):
        y0 = i * 336
        c.rrect(1, y0 + 1, W - 2, 322, 18, fill=LT)
        # side view: the hammer hangs from the pad; handle 24 mm, head 36 x 40 mm (the thing is 40 mm high)
        x_, ym = 330, y0 + 150
        px = lambda p: (x_ + k * p[0], ym - k * p[1])
        poly(c, [px(p) for p in ((-110, -12), (62, -12), (62, 12), (-110, 12))], (0.75, 0.55, 0.32))
        poly(c, [px(p) for p in ((62, -20), (98, -20), (98, 20), (62, 20))], (0.45, 0.50, 0.56))
        m = px((62.2, 0))
        f = px((62.2 - arm, 0))
        c.rrect(f[0] - 6 * k, f[1] - 15 * k, 12 * k, 30 * k, 4, fill=SENSE)
        c.circ(*f, 7, fill=WHITE)
        c.arrow(m[0], m[1], m[0], m[1] + 118, INK, 10, 28)
        c.circ(*m, 10, fill=INK, stroke=WHITE, w=3)
        c.text(m[0] + 20, m[1] + 112, '6.9 N', 34, INK, True)
        yy = y0 + 72
        c.line([(f[0], yy), (m[0], yy)], col, 5)
        for x in (f[0], m[0]):
            c.line([(x, yy - 12), (x, yy + 12)], col, 5)
        c.text((f[0] + m[0]) / 2 if arm > 50 else m[0] + 18, yy - 18 if arm > 50 else yy + 10, f'{arm} mm', 36, col, True, 'c' if arm > 50 else 'l')
        v = T[txt]
        xb = 760
        c.text(xb, y0 + 66, 'Twist of the weight', 32, GRY)
        c.rrect(xb, y0 + 84, 420 * v / 0.75, 40, 6, fill=col)
        c.text(xb + 420 * v / 0.75 - 14 if v > 0.3 else xb + 420 * v / 0.75 + 14, y0 + 115, f'{v:.2f} Nm', 34, WHITE if v > 0.3 else INK, True, 'r' if v > 0.3 else 'l')
        c.text(xb, y0 + 174, 'Two pads at 15 N hold about', 32, GRY)
        g_ = T['hold']['15']
        c.rrect(xb, y0 + 192, 420 * g_ / 0.75, 40, 6, fill=SENSE)
        c.text(xb + 420 * g_ / 0.75 + 14, y0 + 223, f'{g_:.2f} Nm', 34, INK, True)
        tick(c, xb + 24, y0 + 278, arm < 50)
        c.text(xb + 60, y0 + 290, 'stays level' if arm < 50 else 'the head sinks', 34, col, True)
    save('D1_part2_topic2_twist.png', c)

# FIGURE D1_part2_topic2_room.png, D1_part2_topic2_room_answer.png
#        D1, part 2: "The hand arrives a little to the side" and the slide after it | topic D1.2
if do('room'):
    o = TT.THINGS[3][3]
    C = TT.candidates(o, TT.THINGS[3][4], 400, 3)
    A_, B_ = max(C, key=MID), max(C, key=ROOM)
    print('A', round(A_.angle), round(A_.arm), round(A_.room), 'B', round(B_.angle), round(B_.arm), round(B_.room))
    for answer in (False, True):
        W, H = 1240, 640
        c = Cv(W, H)
        k = 3.7
        for j, (l, g_) in enumerate((('A', A_), ('B', B_))):
            x0 = j * 632
            c.rrect(x0 + 1, 1, 606, H - 2, 18, fill=LT)
            px = lambda p: np.array((x0 + 335 + k * (p[0] - 15), 336 - k * (p[1] - 15)))
            poly(c, [tuple(px(p)) for p in o], BODY)
            e = 7 if answer else 0
            side = max((7, -7), key=lambda v: beside(g_, v).lands_on(o))
            q = beside(g_, side) if answer else g_
            hit = q.lands_on(o)
            u = np.array([c_(q.turn), s_(q.turn)])
            fl = lambda v: np.array([v[0], -v[1]])
            for s in (-1, 1):  # open fingers, 8 mm beside the thing
                f = np.array([q.x, q.y]) + s * u * (g_.width / 2 + 8)
                finger(c, px(f), fl(-s * u), k)
            c.line([tuple(px(g_.a)), tuple(px(g_.b))], THINK, 5, 1, [10, 10])
            c.circ(*px(TT.THINGS[3][4]), 11, fill=INK, stroke=WHITE, w=3)
            c.text(x0 + 24, 60, l, 52, THINK, True)
            c.text(x0 + 74, 54, f'{g_.angle:.0f}° crooked, arm {g_.arm:.0f} mm', 33, INK, True)
            c.text(x0 + 74, 94, 'arrives 7 mm beside the plan' if answer else f'next corner: {g_.room:.0f} mm', 33, ACT if answer else INK, True)
            if answer:
                tick(c, x0 + 52, 588, not hit)
                c.text(x0 + 88, 600, 'a finger lands on the iron' if hit else 'both fingers find room', 34, ACT if hit else GRN, True)
            else:
                c.text(x0 + 24, 600, 'planned place', 33, GRY)
        save('D1_part2_topic2_room_answer.png' if answer else 'D1_part2_topic2_room.png', c)

# FIGURE D1_part2_topic2_marks.png
#        D1, part 2: "Give marks by hand" | topic D1.2
if do('marks'):
    o, m = TT.THINGS[2][3], TT.THINGS[2][4]
    C = TT.candidates(o, m, 400, 2)
    three = [max(C, key=lambda g_: -g_.angle), max(C, key=MID), max(C, key=ROOM)]
    W, H = 1240, 470
    c = Cv(W, H)
    k = 1.72
    for j, g_ in enumerate(three):
        x0 = j * 418
        c.rrect(x0 + 1, 1, 402, H - 2, 18, fill=LT)
        px = lambda p: np.array((x0 + 212 + k * p[0], 210 - k * p[1]))
        poly(c, [tuple(px(p)) for p in o], BODY)
        a, b = np.array(g_.a), np.array(g_.b)
        u = (b - a) / np.linalg.norm(b - a)
        fl = lambda v: np.array([v[0], -v[1]])
        c.line([tuple(px(a)), tuple(px(b))], THINK, 5)
        finger(c, px(a), fl(u), k)
        finger(c, px(b), fl(-u), k)
        c.circ(*px(m), 9, fill=INK, stroke=WHITE, w=3)
        c.text(x0 + 24, 58, 'ABC'[j], 50, THINK, True)
        for i, (t, v) in enumerate((('crooked', f'{g_.angle:.0f}°'), ('arm', f'{g_.arm:.0f} mm'), ('room', f'{g_.room:.0f} mm'))):
            c.text(x0 + 24, 362 + 40 * i, t, 33, GRY)
            c.text(x0 + 210, 362 + 40 * i, v, 35, INK, True)
        print('ABC'[j], g_.angle, g_.arm, g_.room, MID(g_), ROOM(g_))
    save('D1_part2_topic2_marks.png', c)

# FIGURE D1_part2_topic3_chain.png
#        D1, part 2: "One grasp in numbers" | topic D1.3. Seen from above: base at the corner, 1 mm = 1.4 pixels
if do('chain'):
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 1.62
    px = lambda x, y: (110 + k * x, 580 - k * y)
    for v in range(0, 601, 100):
        c.line([px(v, 0), px(v, 330)], LINE, 1.5)
        c.text(px(v, 0)[0], 580 + 40, str(v), 30, GRY, False, 'c')
    for v in range(0, 331, 100):
        c.line([px(0, v), px(660, v)], LINE, 1.5)
        c.text(80, px(0, v)[1] + 10, str(v), 30, GRY, False, 'r') if v else None
    # cup at (400, 100), turned by 90 degrees; the grasp is 76 mm from the middle of the cup along its own x axis (the handle)
    cu, th = np.array([400.0, 100.0]), math.radians(90)
    g0 = np.array([76.0, 0.0])
    R_ = lambda a: np.array([[c_(a), -s_(a)], [s_(a), c_(a)]])
    hd = lambda P, a, col, al=1: (
        c.circ(*px(*P), 40 * k, fill=col, a=al),
        c.circ(*px(*P), 34 * k, fill=tuple(0.72 * v for v in col), a=al),
        c.line([px(*(P + R_(a) @ [40, 0])), px(*(P + R_(a) @ [76, 0]))], col, 10 * k, al),
    )
    hd(cu, th, CUPC)
    gp = cu + R_(th) @ g0
    # frame of the cup: x along the handle, y across
    for v, col, nm in (((1, 0), (0.85, 0.23, 0.17), 'x'), ((0, 1), (0.18, 0.62, 0.36), 'y')):
        d = R_(th) @ np.array(v, float)
        a, b = px(*cu), px(*(cu + d * 112))
        c.arrow(*a, *b, col, 6, 20)
        c.text(b[0] + (14 if nm == 'x' else -34), b[1] + (8 if nm == 'x' else 10), nm, 34, col, True)
    for v, col, nm in (((1, 0), (0.85, 0.23, 0.17), 'x'), ((0, 1), (0.18, 0.62, 0.36), 'y')):
        c.arrow(*px(0, 0), *px(*(np.array(v) * 90.0)), col, 6, 20)
    c.circ(*px(0, 0), 9, fill=INK)
    c.text(px(0, 0)[0] + 16, px(0, 112)[1], 'base of the arm', 33, INK, True)
    c.arrow(*px(0, 0), *px(*(cu - np.array([44, 11]))), SENSE, 5, 20)
    c.text(*px(452, 96), 'cup: (400, 100)', 36, SENSE, True)
    c.text(*px(452, 72), 'turned by 90°', 36, SENSE, True)
    c.circ(*px(*gp), 12, fill=ACT, stroke=WHITE, w=3)
    c.arrow(*px(0, 0), *px(*(gp - np.array([14, 6]))), ACT, 5, 20)
    c.text(px(*gp)[0] + 40, px(*gp)[1] + 4, 'grasp: (400, 176)', 36, ACT, True)
    e = cu + R_(th + math.radians(5)) @ g0
    print('grasp', gp, 'with 5 degrees more', e, 'distance', np.linalg.norm(e - gp))
    c.text(24, 48, 'Seen from above, numbers in millimetres', 31, GRY)
    save('D1_part2_topic3_chain.png', c)

# FIGURE D1_part2_topic3_net.png
#        D1, part 2: "From marks to a network" | topic D1.3: what the network sees between the fingers, for grasps on things it never saw
if do('net'):
    from D1_part2_numbers_net import feats, fitnet, grasps_on, label, out, room, shape

    q = np.load('/tmp/robotics/D1/learn_data.npz')
    net = fitnet(q['Xa'][:40000], q['Ya'][:40000], 0)
    r = np.random.default_rng(50)
    picks = []
    while len(picks) < 4:
        o, corners = shape(r)
        C = grasps_on(o, 60, int(r.integers(1 << 30)))
        if not C or not 5 < sum(label(g_, corners) for g_ in C) < 40:
            continue
        z = out(net, np.array([feats(o, g_) for g_ in C]))
        i = int(z.argmax()) if len(picks) % 2 == 0 else int(z.argmin())
        picks.append((o, C[i], 1 / (1 + math.exp(-z[i])), label(C[i], corners), room(C[i], corners)))
    W, H = 1240, 700
    c = Cv(W, H)
    for j, (o, g_, p, y, free) in enumerate(picks):
        x0, y0 = (j % 2) * 632, (j // 2) * 356
        c.rrect(x0 + 1, y0 + 1, 606, 342, 18, fill=LT)
        im = feats(o, g_)[:425].reshape(17, 25)
        s = 13.2
        for a in range(17):
            for b in range(25):
                c.rrect(x0 + 24 + b * s, y0 + 60 + (16 - a) * s, s - 1.4, s - 1.4, 2, fill=(0.35, 0.42, 0.48) if im[a, b] else WHITE)
        for sg in (-1, 1):
            xf = x0 + 24 + (12.5 + sg * (g_.width / 2 + 5) / 6) * s
            c.rrect(xf - 8, y0 + 60 + 7 * s, 16, 3 * s, 4, fill=SENSE)
        c.text(x0 + 24, y0 + 42, 'What it sees', 32, GRY)
        xx = x0 + 380
        c.text(xx, y0 + 110, 'mark', 32, GRY)
        c.text(xx, y0 + 168, f'{p:.2f}', 56, THINK, True)
        c.text(xx, y0 + 226, 'formula', 32, GRY)
        tick(c, xx + 24, y0 + 266, bool(y))
        c.text(xx + 60, y0 + 278, 'good' if y else 'bad', 34, GRN if y else ACT, True)
        c.text(x0 + 24, y0 + 322, 'teal: the two fingers', 31, SENSE, True)
        print(j, p, y, g_.angle, g_.arm, free)
    save('D1_part2_topic3_net.png', c)

# FIGURE D1_part2_topic7_light.png
#        D1, part 2: "Where does the light go?" | topic D1.7
if do('light'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    y = 300
    c.rrect(500, 120, 70, 360, 4, fill=(0.72, 0.88, 0.95))
    c.rrect(1010, 120, 90, 360, 4, fill=(0.66, 0.49, 0.33))
    c.arrow(190, y, 494, y, ACT, 22, 46)
    c.text(200, y - 40, '100 parts of light', 34, ACT, True)
    c.arrow(576, y, 1002, y, ACT, 20, 44)
    c.text(620, y - 40, '92 go through', 34, ACT, True)
    for x, yy in ((500, 392), (570, 440)):
        c.arrow(x, yy - 34, 220, yy + 22, ACT, 5, 20)
    c.text(200, 490, '4 + 4 come back', 34, ACT, True)
    c.rrect(40, 240, 130, 116, 12, fill=INK)
    c.circ(170, 298, 26, fill=SENSE)
    c.text(40, 220, 'camera', 34, INK, True)
    c.text(535, 100, 'one wall of glass', 34, INK, True, 'c')
    c.text(1055, 100, 'the table', 34, INK, True, 'c')
    c.text(24, 48, 'Light of a depth camera at a glass, straight on', 33, INK, True)
    c.text(24, 538, 'So the camera measures the distance to the table behind the glass.', 32, GRY)
    save('D1_part2_topic7_light.png', c)

# FIGURE D1_part2_topic7_fold.png
#        D1, part 2: "It works, corner by corner" | topic D1.7: four steps of towel folding (own drawing after the text of maitinshepard2010)
if do('fold'):
    W, H = 1240, 640
    c = Cv(W, H)
    TC_, TD = (0.30, 0.68, 0.69), (0.16, 0.52, 0.54)
    T4 = ['1  Take any point', '2  Take the lowest point', '3  Hold two corners', '4  Fold on the table']
    for j in range(4):
        x0, y0 = (j % 2) * 632, (j // 2) * 326
        c.rrect(x0 + 1, y0 + 1, 606, 312, 18, fill=LT)
        c.text(x0 + 24, y0 + 48, T4[j], 34, INK, True)
        cx = x0 + (430, 474, 456, 320)[j]

        def hand(x, y):
            c.line([(x, y - 60), (x, y - 14)], INK, 16)
            c.line([(x - 10, y - 16), (x - 5, y + 8)], INK, 8)
            c.line([(x + 10, y - 16), (x + 5, y + 8)], INK, 8)

        if j == 0:
            hand(cx, y0 + 122)
            poly(c, [(cx, y0 + 118), (cx + 40, y0 + 190), (cx + 116, y0 + 282), (cx + 20, y0 + 262), (cx - 130, y0 + 284), (cx - 46, y0 + 190)], TC_)
            for a, b in (((0, 118), (20, 262)), ((0, 118), (-46, 268))):
                c.line([(cx + a[0], y0 + a[1]), (cx + b[0], y0 + b[1])], TD, 4)
        elif j == 1:
            hand(cx - 60, y0 + 116)
            poly(c, [(cx - 60, y0 + 112), (cx + 6, y0 + 196), (cx - 40, y0 + 296), (cx - 104, y0 + 200)], TC_)
            c.line([(cx - 60, y0 + 112), (cx - 40, y0 + 296)], TD, 4)
            c.circ(cx - 40, y0 + 290, 13, stroke=ACT, w=5)
            c.text(cx - 64, y0 + 300, 'often a corner', 32, ACT, True, 'r')
        elif j == 2:
            for s in (-1, 1):
                hand(cx + s * 104, y0 + 116)
            poly(c, [(cx - 104, y0 + 112), (cx + 104, y0 + 112), (cx + 104, y0 + 284), (cx - 104, y0 + 284)], TC_)
            for s in (-1, 0, 1):
                c.line([(cx + s * 52, y0 + 124), (cx + s * 52, y0 + 278)], TD, 3)
        else:
            c.line([(x0 + 60, y0 + 270), (x0 + 560, y0 + 270)], (0.66, 0.49, 0.33), 10)
            for i in range(3):
                c.rrect(cx - 100, y0 + 226 - i * 26, 200, 24, 11, fill=(TC_, TD)[i % 2])
    save('D1_part2_topic7_fold.png', c)

# FIGURE D1_part2_ex_cake.png
#        D1, part 2: "The slippery cake" | Exercise
if do('cake'):
    o = TT.THINGS[4][3]
    W, H = 1240, 560
    c = Cv(W, H)
    k = 3.3
    for j, (mu, ok, sub) in enumerate(((0.35, True, 'inside the cone'), (0.30, False, 'outside the cone'))):
        x0 = j * 632
        al = math.atan(mu)
        panel(c, x0, 608, H, f'Friction {mu:.2f}'.rstrip('0') if mu != 0.30 else 'Friction 0.3', f'cone {math.degrees(al):.1f}°, the cake needs 18.0°', INK)
        px = lambda p: np.array((x0 + 345 + k * (p[0] + 14), 300 - k * p[1]))
        poly(c, [tuple(px(p)) for p in o], (0.95, 0.80, 0.55))
        c.line([tuple(px((40, -39))), tuple(px((40, 39)))], (0.85, 0.35, 0.35), 14)
        x = 6.0
        for s in (-1, 1):
            y = (x + 80) * 39 / 120
            p = px((x, s * y))
            n = np.array([math.sin(math.atan2(39, 120)), -s * math.cos(math.atan2(39, 120))])
            cone(c, p, np.array([n[0], -n[1]]), k, al, L=20, a=0.65)
            finger(c, p, (0, s), k)
        c.line([tuple(px((x, -28))), tuple(px((x, 28)))], GRN if ok else ACT, 5)
        tick(c, x0 + 52, 510, ok)
        c.text(x0 + 88, 522, sub, 34, GRN if ok else ACT, True)
    save('D1_part2_ex_cake.png', c)

# FIGURE D1_part2_ex_sets.png
#        D1, part 2: "One lucky set of guesses?" | Exercise: ten other sets of random grasps for five marks
if do('sets'):
    S = WB['seeds']
    R_ = [('first', '0', 'first random grasp'), ('angle', '-g.angle', 'straight'), ('arm', '-g.arm', 'near the middle'), ('middle', '-g.angle - g.arm', 'both'), ('room', 'both + room', 'both, and room')]
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    X = lambda v: 420 + v * 104
    for v in range(7):
        c.line([(X(v), 70), (X(v), 580)], LINE, 2)
        c.text(X(v), 618, str(v), 32, GRY, False, 'c')
    c.text(24, 46, 'Mark', 32, GRY)
    c.text(X(6), 46, 'things held, of six', 32, GRY, False, 'r')
    c.text(1200, 46, 'mean', 32, GRY, False, 'r')
    for i, (key, code, nm) in enumerate(R_):
        y = 128 + i * 100
        h = [r['held'] for r in S[key]]
        c.text(24, y + 2, nm, 35, INK, True)
        for v in set(h):
            a = h.count(v)
            for j in range(a):
                in_row = min(5, a - 5 * (j // 5))
                c.circ(X(v) + ((j % 5) - (in_row - 1) / 2) * 19, y - 12 + (j // 5) * 22, 8.5, fill=GRN if v == 6 else SENSE)
        c.text(1200, y + 6, f'{np.mean(h):.1f}', 38, INK, True, 'r')
        print(key, h, np.mean(h))
    save('D1_part2_ex_sets.png', c)

# ════════════════════════════════════════════════ Go deeper
# FIGURE D1_part2_G11_wrench.png
#        D1, part 2: "Every finger gives a force and a twist" | D1.G11
if do('wrench'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 4.2
    px = lambda p: np.array((470 + k * p[0], 300 - k * p[1]))
    poly(c, [tuple(px(p)) for p in ((-50, -30), (50, -30), (50, 30), (-50, 30))], BODY)
    p = (20, 30)
    n = np.array([0, -1.0])
    for s, l in ((1, 'n + μt'), (-1, 'n − μt')):
        t = np.array([1.0, 0])
        f = n + s * 0.5 * t
        a = px(p)
        b = a + np.array([f[0], -f[1]]) * 112
        c.arrow(*a, *b, AMB2, 7, 24)
        c.text(b[0] + (16 if s > 0 else 34), b[1] + (8 if s > 0 else 72), l, 34, AMB2, True, 'l' if s > 0 else 'c')
    cone(c, px(p), (0, 1), k, L=34, a=0.35)
    finger(c, px(p), (0, 1), k)
    o = px((0, 0))
    c.arrow(*o, *px((18.6, 28)), SENSE, 5, 20)
    c.text(o[0] + 6, o[1] - 74, 'p', 38, SENSE, True)
    c.circ(*o, 10, fill=INK, stroke=WHITE, w=3)
    c.text(o[0] - 22, o[1] - 4, 'heavy', 32, INK, True, 'r')
    c.text(o[0] - 22, o[1] + 30, 'middle', 32, INK, True, 'r')
    for i, (t, v) in enumerate((('push to the side', '±0.5'), ('push down', '−1'), ('twist', '−(p_x ± 0.5 p_y)'))):
        pass
    x = 800
    c.text(x, 70, 'One column for each', 34, INK, True)
    c.text(x, 110, 'edge of the cone:', 34, INK, True)
    W1 = []
    for s in (1, -1):
        f = n + s * 0.5 * np.array([1.0, 0])
        W1.append((f[0], f[1], (p[0] * f[1] - p[1] * f[0]) / 50))
    for i, nm in enumerate(('force x', 'force y', 'twist / 50 mm')):
        y = 190 + i * 74
        c.text(x, y, nm, 33, GRY)
        for j in (0, 1):
            c.rrect(x + 214 + j * 104, y - 38, 96, 54, 8, fill=WHITE, stroke=LINE)
            c.text(x + 262 + j * 104, y, f'{W1[j][i]:+.1f}'.replace('-', '−'), 34, INK, True, 'c')
    c.text(x, 440, 'All columns together:', 32, GRY)
    c.text(x, 480, 'the matrix W', 36, THINK, True)
    print(W1)
    save('D1_part2_G11_wrench.png', c)

# FIGURE D1_part2_G12_ball.png
#        D1, part 2: "The largest ball" | D1.G12: side force and twist of two grasps of the box 100 x 60 mm
if do('ball'):
    from scipy.spatial import ConvexHull
    from D1_part2_code_force_closure import wrenches

    W, H = 1240, 620
    c = Cv(W, H)
    res = []
    for j, (nm, xs) in enumerate((('fingers in the middle', (0, 0)), ('fingers 14 mm apart', (-7, 7)))):
        x0 = j * 632
        panel(c, x0, 608, H, nm, '', INK, sz=33)
        w = wrenches([(xs[0], 30), (xs[1], -30)], [(0, -1), (0, 1)], 0.5, 50)
        # the cut at force y = 0: the finger at the top pushes down, the one at the bottom up, each with half of the push
        q = np.array([(w[:, i] + w[:, j2]) / 2 for i in (0, 1) for j2 in (2, 3)])
        assert np.abs(q[:, 1]).max() < 1e-12
        q = q[:, [0, 2]]
        # the ball in all three directions
        h3 = ConvexHull(w.T, qhull_options='QJ')
        e = max(0, -h3.equations[:, -1].max())
        k = 330
        px = lambda v: (x0 + 270 + k * v[0], 330 - k * v[1])
        h = ConvexHull(q)
        c.line([px((-0.7, 0)), px((0.96, 0))], GRY, 2)
        c.line([px((0, -0.72)), px((0, 0.68))], GRY, 2)
        poly(c, [px(q[i]) for i in h.vertices], (0.87, 0.85, 0.95))
        c.line([px(q[i]) for i in h.vertices], THINK, 4, close=True)
        for v in q:
            c.circ(*px(v), 9, fill=AMB2)
        r = max(0, -h.equations[:, -1].max())
        c.circ(*px((0, 0)), max(2, r * k), fill=(0.18, 0.62, 0.36), a=0.35)
        c.circ(*px((0, 0)), 7, fill=INK)
        c.text(x0 + 590, 312, 'side force', 31, GRY, False, 'r')
        c.text(x0 + 288, 106, 'twist', 31, GRY)
        c.text(x0 + 24, 596, f'ball in this cut: {r:.2f}', 34, GRN, True)
        res.append((nm, r, e))
    print(res)
    save('D1_part2_G12_ball.png', c)

# FIGURE D1_part2_G13_ring.png
#        D1, part 2: "How far beside the middle may a cup hold?" | D1.G13
if do('ring'):
    W, H = 1240, 540
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    x0, y0, k = 420, 216, 3.4
    c.rrect(x0 - 60, y0, 620, 190, 6, fill=(0.80, 0.68, 0.52))
    xc = x0 + 60
    poly(c, [(xc - 16, y0 - 90), (xc + 16, y0 - 90), (xc + 20 * k, y0), (xc - 20 * k, y0)], SENSE)
    c.line([(xc, y0 - 128), (xc, y0 - 90)], INK, 24)
    m = x0 + 250
    c.circ(m, y0 + 95, 11, fill=INK, stroke=WHITE, w=3)
    c.arrow(m, y0 + 95, m, y0 + 270, INK, 9, 28)
    c.text(m + 20, y0 + 266, 'weight T', 34, INK, True)
    yy = y0 + 226
    c.line([(xc, yy), (m, yy)], ACT, 5)
    for x in (xc, m):
        c.line([(x, yy - 12), (x, yy + 12)], ACT, 5)
    c.text((xc + m) / 2, yy + 42, 'a', 36, ACT, True, 'c')
    # line load under the ring: the weight pulls the thing away from the cup on its own side
    for i, x in enumerate(np.linspace(-20, 20, 7)):
        L = 34 - 30 * (x / 20)
        c.arrow(xc + x * k, y0 + 14, xc + x * k, y0 + 18 + L * 1.4, ACT, 5, 14) if L > 8 else None
    c.text(xc + 170, y0 - 74, 'the ring presses less on the', 33, ACT, True)
    c.text(xc + 170, y0 - 34, 'side of the weight: air gets in', 33, ACT, True)
    c.arrow(xc + 160, y0 - 46, xc + 20 * k + 10, y0 - 6, ACT, 5, 16)
    c.text(24, 52, 'Cup, 40 mm across, 0.6 bar less inside: 75 N', 34, INK, True)
    save('D1_part2_G13_ring.png', c)

# FIGURE D1_part2_G14_maps.png
#        D1, part 2: "A map of the errors" | D1.G14: shift to the side and turn, for grasps A and B of the main slide
if do('maps'):
    o = TT.THINGS[3][3]
    C = TT.candidates(o, TT.THINGS[3][4], 400, 3)
    W, H = 1240, 640
    c = Cv(W, H)
    E_, T_ = np.arange(-20, 20.1, 1.0), np.arange(-30, 30.1, 2.0)
    r = np.random.default_rng(0)
    z = np.stack([r.normal(size=100) * 7, r.normal(size=100) * 5], 1)
    assert abs(z[:, 0]).max() < 20 and abs(z[:, 1]).max() < 30
    for j, (l, g_) in enumerate((('A', max(C, key=MID)), ('B', max(C, key=ROOM)))):
        x0 = j * 632
        panel(c, x0, 608, H, f'{l}: next corner {g_.room:.0f} mm', '', INK)
        cw, ch, X0, Y0 = 11.6, 13.6, x0 + 108, 92
        for a, t in enumerate(T_):
            for b, e in enumerate(E_):
                ok = P_side(g_, o, e, math.radians(t))
                c.rrect(X0 + b * cw, Y0 + (len(T_) - 1 - a) * ch, cw - 0.8, ch - 0.8, 1, fill=(0.62, 0.84, 0.70) if ok else (0.97, 0.80, 0.74))
        X = lambda e: X0 + (e + 20.5) * cw
        Y = lambda t: Y0 + (len(T_) - 0.5 - (t + 30) / 2) * ch
        for e, t in z:
            c.circ(X(e), Y(t), 4, fill=INK)
        for e in (-20, -10, 0, 10, 20):
            c.text(X(e), Y0 + len(T_) * ch + 34, mi(e), 30, GRY, False, 'c')
        for t in (-30, 0, 30):
            c.text(X0 - 12, Y(t) + 10, mi(t) + '°', 30, GRY, False, 'r')
        c.text(X(0), Y0 + len(T_) * ch + 72, 'shift to the side, mm', 31, GRY, False, 'c')
        s = np.mean([P_side(g_, o, e, math.radians(t)) for e, t in z])
        c.text(x0 + 24, H - 18, f'{100 * s:.0f} of 100 random errors survive', 33, INK, True)
        print(l, s)
    save('D1_part2_G14_maps.png', c)

# FIGURE D1_part2_G18_states.png
#        D1, part 2: "Four ways to write down a towel" | D1.G18
if do('towel'):
    W, H = 1240, 640
    c = Cv(W, H)
    r = np.random.default_rng(2)

    def sheet(u, v):  # a towel with waves, seen from above at an angle
        x = 200 * (u - 0.5) + 26 * np.sin(3.2 * v + 1.2)
        y = 150 * (v - 0.5) + 20 * np.sin(4.5 * u)
        z = 22 * np.sin(7 * u + 2 * v)
        return x + 0.25 * y, 0.62 * y + z

    TC_, TD = (0.30, 0.68, 0.69), (0.10, 0.42, 0.44)
    nm = [('A few key points', '4 corners: 12 numbers'), ('Points of the camera', 'thousands, only the visible side'), ('A net of nodes', '26 × 26 nodes: 2,028 numbers'), ('A learned code', 'a network makes some hundred numbers')]
    for j, (a, b) in enumerate(nm):
        x0, y0 = (j % 2) * 632, (j // 2) * 326
        c.rrect(x0 + 1, y0 + 1, 606, 312, 18, fill=LT)
        c.text(x0 + 24, y0 + 48, a, 34, INK, True)
        c.text(x0 + 24, y0 + 292, b, 31, GRY)
        px = lambda u, v: (x0 + 310 + 1.25 * sheet(u, v)[0], y0 + 160 - 1.05 * sheet(u, v)[1])
        e = [px(t, 0) for t in np.linspace(0, 1, 30)] + [px(1, t) for t in np.linspace(0, 1, 30)] + [px(1 - t, 1) for t in np.linspace(0, 1, 30)] + [px(0, 1 - t) for t in np.linspace(0, 1, 30)]
        if j in (0, 3):
            poly(c, e, TC_, 0.45 if j == 0 else 0.9)
        if j == 0:
            for u in (0, 1):
                for v in (0, 1):
                    c.circ(*px(u, v), 13, fill=ACT, stroke=WHITE, w=3)
        elif j == 1:
            for u, v in r.random((900, 2)):
                p = px(u, v)
                c.circ(p[0], p[1], 2.6, fill=TD)
        elif j == 2:
            n = 14
            for i in range(n):
                t = i / (n - 1)
                c.line([px(t, s) for s in np.linspace(0, 1, n)], TD, 1.6)
                c.line([px(s, t) for s in np.linspace(0, 1, n)], TD, 1.6)
            for i in range(n):
                for m in range(n):
                    c.circ(*px(i / (n - 1), m / (n - 1)), 3.4, fill=ACT)
        else:
            c.arrow(x0 + 450, y0 + 160, x0 + 500, y0 + 160, INK, 6, 20)
            for i in range(9):
                v = r.random()
                c.rrect(x0 + 516, y0 + 78 + i * 19, 48, 16, 3, fill=tuple(1 - (1 - np.array(THINK)) * 1 * v - 0 * v))
    save('D1_part2_G18_states.png', c)

# FIGURE D1_part2_G18_crossing.png
#        D1, part 2: "A knot is a list of crossings" | D1.G18
if do('crossing'):
    W, H = 1240, 560
    c = Cv(W, H)

    def rope(P, lift, col, gaps):
        """draws the rope piece by piece; at a crossing the lower strand is interrupted"""
        c.line([tuple(p) for p in P], (0.93, 0.90, 0.85), 34)
        c.line([tuple(p) for p in P], col, 20)

    # overhand knot: a trefoil opened at one place. Curve in the plane, height decides over or under
    t = np.linspace(0, 2 * pi, 900)
    kx, ky, kz = np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -np.sin(3 * t)

    def draw(P, z, x0, y0, s, labels=True):
        q = np.stack([x0 + s * P[:, 0], y0 - s * P[:, 1]], 1)
        n = len(q)
        # find crossings
        X = []
        for i in range(0, n - 1):
            for j in range(i + 12, n - 1):
                a, b, d, e = q[i], q[i + 1], q[j], q[j + 1]
                r_, w = b - a, e - d
                det = r_[0] * w[1] - r_[1] * w[0]
                if abs(det) < 1e-9:
                    continue
                u = ((d[0] - a[0]) * w[1] - (d[1] - a[1]) * w[0]) / det
                v = ((d[0] - a[0]) * r_[1] - (d[1] - a[1]) * r_[0]) / det
                if 0 <= u < 1 and 0 <= v < 1:
                    X.append((i, j, a + u * r_))
        c.line([tuple(p) for p in q], (0.10, 0.42, 0.44), 24)
        c.line([tuple(p) for p in q], (0.30, 0.68, 0.69), 16)
        for i, j, p in X:
            o = i if z[i] > z[j] else j
            a, b = max(0, o - 16), min(n - 1, o + 16)
            c.line([tuple(v) for v in q[a:b]], LT, 40)
            c.line([tuple(v) for v in q[max(0, a - 3) : b + 3]], (0.10, 0.42, 0.44), 24)
            c.line([tuple(v) for v in q[max(0, a - 3) : b + 3]], (0.30, 0.68, 0.69), 16)
        order = sorted([(i, k, z[i] > z[j]) for k, (i, j, _) in enumerate(X)] + [(j, k, z[j] > z[i]) for k, (i, j, _) in enumerate(X)])
        name, code = {}, []
        for pos, k, over in order:
            name.setdefault(k, len(name) + 1)
            code.append(f'{name[k]}{"+" if over else "−"}')
        for k, (i, j, p) in enumerate(X):
            c.circ(p[0] + 30, p[1] - 30, 19, fill=WHITE, stroke=ACT, w=4)
            c.text(p[0] + 30, p[1] - 19, str(name[k]), 31, ACT, True, 'c')
        c.circ(*q[0], 13, fill=INK)
        return code, len(X)

    c.rrect(1, 1, 606, H - 2, 18, fill=LT)
    c.rrect(633, 1, 606, H - 2, 18, fill=LT)
    # loop: one crossing
    s_t = np.linspace(-1, 1, 400)
    lx, ly = 2.6 * s_t**3 * 0.9 - 1.0 * s_t * 0.9 + 0 * s_t, 1.9 * (1 - s_t**2) - 0.9
    code, n1 = draw(np.stack([lx * 1.35, ly], 1), s_t, 304, 300, 130)
    c.text(24, 52, 'A loop', 36, INK, True)
    c.text(24, 528, 'code: ' + ' '.join(code) + '   opens when pulled', 33, INK, True)
    print('loop', code)
    a, b = 170, 900 + 95  # opened at a place without a crossing
    i = np.arange(a, b) % 900
    P = np.stack([kx, ky], 1)[i]
    # pull the two ends outwards
    code, n2 = draw(P, kz[i], 936, 276, 62)
    c.text(656, 52, 'An overhand knot', 36, INK, True)
    c.text(656, 528, 'code: ' + ' '.join(code), 33, INK, True)
    print('knot', code, n2)
    save('D1_part2_G18_crossing.png', c)

# FIGURE D1_part2_G19_edge.png, D1_part2_G19_hang.png
#        D1, part 2: "Measure the stiffness with a ruler" and "The same length, three stiffnesses" | D1.G19
if do('cable'):
    from D1_part2_cable import EXAMPLE, bending_length, energy, hang, minimize, points

    q, EI = EXAMPLE['q'], EXAMPLE['EI']
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 3300
    X0, Y0 = 330, 120
    poly(c, [(24, Y0 + 7), (X0, Y0 + 7), (X0, H - 24), (24, H - 24)], (0.66, 0.49, 0.33))
    for L, col in ((0.05, SENSE), (0.10, ACT), (0.15, THINK), (0.20, INK)):
        n = 60
        r = minimize(energy, np.zeros(n), args=(L / n, q, EI, 0.0, None), jac=True, method='BFGS', options=dict(gtol=1e-12, maxiter=4000))
        P = points(r.x, L / n)
        c.line([(24, Y0)] + [(X0 + k * p[0], Y0 - k * p[1]) for p in P], col, 11 if L < 0.2 else 11)
        e = (X0 + k * P[-1, 0], Y0 - k * P[-1, 1])
        c.circ(*e, 9, fill=col)
        s = f'{1000 * L:.0f} mm out: {-1000 * P[-1, 1]:.{0 if L > 0.05 else 1}f} mm lower'
        c.text(e[0] + (18 if L < 0.2 else -30), e[1] + (12 if L > 0.05 else -18), s, 34, col, True, 'l' if L < 0.2 else 'r')
        print(L, P[-1])
    c.text(24, 52, 'A cable of 40 g per metre over the edge of a table, drawn to scale', 33, INK, True)
    save('D1_part2_G19_edge.png', c)
    c = Cv(W, 600)
    c.rrect(1, 1, W - 2, 598, 18, fill=LT)
    k = 3000
    for nm, f, col in (('50 times softer', 1 / 50, SENSE), ('the cable', 1, ACT), ('20 times stiffer', 20, THINK)):
        P = hang(0.40, 0.30, q, EI * f)
        x = lambda p: (170 + k * p[0], 130 - k * p[1])
        c.line([(110, 130)] + [x(p) for p in P] + [(170 + k * 0.30 + 60, 130)], col, 9)
    for s in (0, 1):
        c.rrect(100 if s == 0 else 170 + k * 0.30 + 6, 96, 66, 68, 10, fill=INK)
    c.text(620, 60, 'Two hands, 300 mm apart, hold 400 mm of cable', 34, INK, True, 'c')
    for i, (nm, col) in enumerate((('50 times softer', SENSE), ('the cable', ACT), ('20 times stiffer', THINK))):
        c.line([(470, 236 + 46 * i), (520, 236 + 46 * i)], col, 9)
        c.text(536, 246 + 46 * i, nm, 33, INK, True)
    save('D1_part2_G19_hang.png', c)

# FIGURE D1_part2_G20_shape.gif
#        D1, part 2: "Move the hand until the shape fits" | D1.G20
if do('control'):
    S = Q_['shape']
    G_, F_ = np.array(S['goal']), [np.array(p) for _, p in S['path']]
    err = S['error_mm']['fixed_0mm']  # the matrix that was measured at the start; the next slide corrects it
    W, H = 1240, 640
    fr = []
    k = 1960
    x = lambda p: (120 + k * p[0], 520 - k * p[1])
    N = 14
    for i in range(N):
        for f in range(6 if i else 10):
            t = ease(f / 5) if i else 1
            P = F_[i] if not i else F_[i - 1] + (F_[i] - F_[i - 1]) * t
            c = Cv(W, H)
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            c.line([x(p) for p in G_], (0.72, 0.68, 0.88), 24)
            c.line([x(p) for p in P], ACT, 10)
            for j in range(4, 41, 4):
                c.circ(*x(P[j]), 8, fill=INK)
            c.rrect(x(P[0])[0] - 60, x(P[0])[1] - 26, 60, 52, 8, fill=INK)
            e, d = np.array(x(P[-1])), np.array(x(P[-1])) - np.array(x(P[-2]))
            finger(c, e, -d, 4, 14, 14)
            c.text(24, 52, 'Wanted shape (violet), cable (orange), seen from above', 33, INK, True)
            c.text(24, 600, f'step {i}', 36, INK, True)
            v = err[i - 1] + (err[i] - err[i - 1]) * t if i else err[0]
            c.text(170, 600, f'error of the ten marks: {v:.0f} mm' if v >= 1 else 'error of the ten marks: below 1 mm', 36, ACT if v > 5 else GRN, True)
            fr.append(c.arr())
    write_gif([fr[-1]] * 14 + fr, GIF + 'D1_part2_G20_shape.gif', 12, 64, dither='none')
