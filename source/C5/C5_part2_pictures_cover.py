"""Pictures and animations for C5.6 (cover the whole floor) and for C5.G14 to C5.G16.
One picture: python C5/C5_part2_pictures_cover.py cleaners
The numbers in the pictures come from the same functions as in C5_part2_numbers_all.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
_argv, sys.argv = sys.argv, [sys.argv[0], 'nothing']
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C5_part2_numbers_all import FIELD, WORK, VTR, TTURN, field_lanes, field_time, width, places, nearest_first, two_opt, tour_len

sys.argv = _argv
from canvas2d import *
import json, cv2, re, heapq
from shapely.geometry import Polygon, LineString, Point, MultiLineString, box as Box
from shapely import affinity
from shapely.ops import unary_union

do = do_(sys.argv[1:])
png = lambda name, c: cv2.imwrite(AS + f'C5_part2_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])


def lanes(P, ang, sp, ho=0):
    R = affinity.rotate(P, -ang, origin=(0, 0))
    x0, y0, x1, y1 = R.bounds
    o = []
    y = y0 + sp / 2
    while y < y1:
        g = R.intersection(LineString([(x0 - 5, y), (x1 + 5, y)]))
        gs = [g] if g.geom_type == 'LineString' else list(getattr(g, 'geoms', []))
        for q in gs:
            if q.length > sp * 0.5:
                o.append([affinity.rotate(Point(c), ang, origin=(0, 0)).coords[0] for c in (q.coords[0], q.coords[-1])])
        y += sp
    return o


def tractor(c, x, y, t, k, col=SENSE, w=3.0):
    R = lambda u, v: (x + k * (u * c_(t) - v * s_(t)), y + k * (u * s_(t) + v * c_(t)))
    poly(c, [R(-1.6, -w / 2), R(-0.9, -w / 2), R(-0.9, w / 2), R(-1.6, w / 2)], AMB)
    for u, v, a, b in ((0, -1.05, 1.0, 0.35), (0, 1.05, 1.0, 0.35), (2.3, -0.8, 0.6, 0.25), (2.3, 0.8, 0.6, 0.25)):
        poly(c, [R(u - a, v - b), R(u + a, v - b), R(u + a, v + b), R(u - a, v + b)], (0.07, 0.1, 0.13))
    poly(c, [R(-0.9, -0.75), R(3.0, -0.6), R(3.0, 0.6), R(-0.9, 0.75)], col)
    poly(c, [R(-0.6, -0.55), R(0.9, -0.55), R(0.9, 0.55), R(-0.6, 0.55)], (0.85, 0.93, 0.95))


def turnpath(a, b, d, r=2.2, n=14):
    """half loop from lane end a (direction d) to b"""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    h = math.dist(a, b) / 2
    s = (a[0] - m[0]) / h, (a[1] - m[1]) / h
    return [
        (m[0] + h * (s[0] * c_(pi * i / n)) + d[0] * h * 1.15 * s_(pi * i / n), m[1] + h * (s[1] * c_(pi * i / n)) + d[1] * h * 1.15 * s_(pi * i / n))
        for i in range(n + 1)
    ]


def route(L):
    P = []
    fl = 0
    for i, (a, b) in enumerate(L):
        a, b = (b, a) if i % 2 else (a, b)
        if P:
            d = (P[-1][0] - P[-2][0], P[-1][1] - P[-2][1])
            n = math.hypot(*d)
            P += turnpath(P[-1], a, (d[0] / n, d[1] / n))[1:]
        n = max(2, int(math.dist(a, b) / 1.0))
        P += [(a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n) for j in range(n + 1)]
    return P


# FIGURE C5_part2_topic6_opener.gif
#        "How do you cover the whole floor?" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py opener
if do('opener'):
    k = 12.0
    F_ = Polygon([(6, 10), (62, 5), (69, 40), (60, 68), (14, 64), (4, 38)])
    L = lanes(F_.buffer(-4.2), 8, 3.0)
    P = route(L)
    S = [0]
    for a, b in zip(P, P[1:]):
        S.append(S[-1] + math.dist(a, b))
    c = Cv(900, 900, DK)
    poly(c, [(x * k, y * k) for x, y in F_.exterior.coords], (0.26, 0.33, 0.30))
    c.line([(x * k, y * k) for x, y in F_.exterior.coords], (0.40, 0.50, 0.46), 5)
    cur = c.arr()
    fr = []
    n = 74
    m = 0
    for i in range(n + 1):
        s = S[-1] * i / n
        j = next((q for q in range(len(S)) if S[q] >= s - 1e-9), len(S) - 1)
        c = from_arr(cur)
        c.c.set_line_cap(0)
        if j > m:
            c.line([(x * k, y * k) for x, y in P[m : j + 1]], (0.45, 0.62, 0.33), 2.75 * k)
        c.c.set_line_cap(1)
        m = j
        cur = c.arr()
        c = from_arr(cur)
        a, b = P[max(0, j - 1)], P[max(1, j)]
        tractor(c, b[0] * k, b[1] * k, math.atan2(b[1] - a[1], b[0] - a[0]), k * 1.35, (0.89, 0.34, 0.18), 2.6)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part2_topic6_opener.gif', 14, 72, dither='none', hold_last=12)

# FIGURE C5_part2_topic6_cleaners.gif
#        "Chance is a slow cleaner" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py cleaners
if do('cleaners'):
    os.environ['DT'] = '40'
    sys.path.insert(0, (ROOT + '/C5/C5_fake_webots'))
    BASE = ROOT + '/webots_exercises/C5_2_clean_the_room/controllers/clean/'
    sys.path.insert(1, BASE)
    import tools as TT

    src = open(BASE + 'clean.py').read().replace('cleaner.wait()', '')
    LOG = []
    ost = TT.Cleaner.step

    def snap_(s):
        a = np.zeros((400, 500), np.uint8)
        for (x, y), n in s.count.items():
            a[399 - y, x] = min(n, 4)
        return a

    def st(s):
        LOG[-1].append(
            (
                s.time,
                s.x,
                s.y,
                s.a,
                len(s.count) if hasattr(s, 'count') else 0,
                snap_(s) if hasattr(s, 'count') and round(s.time / 0.04) % 100 == 0 and s.time < 305 else None,
            )
        )
        ost(s)

    TT.Cleaner.step = st
    NF = []
    for v in ({'PLAN': '"random"', 'SECONDS': '1200'}, {'PLAN': '"nearest"', 'DIRECTION': '0', 'EDGES': 'True'}):
        s = src
        for n, x in v.items():
            s = re.sub(rf'(?m)^{n} = \S+', f'{n} = {x}', s)
        LOG.append([])
        g = {}
        exec(s, g)
        NF.append(len(g['cleaner'].free))
        e = g['cleaner']
        LOG[-1].append((e.time, e.x, e.y, e.a, len(e.count), snap_(e)))  # the floor at the very end, too
    cv_ = [[(round(l[0]), 100 * l[4] / NF[i]) for l in LG[::250]] for i, LG in enumerate(LOG)]
    k = 116
    fr = []
    COLS = [(158, 211, 198), (111, 182, 176), (71, 147, 160), (95, 111, 181)]

    def pic(i, t):
        LG = LOG[i]
        j = min(len(LG) - 1, int(t / 0.04))
        snap = next((LG[q][5] for q in range(j, -1, -1) if LG[q][5] is not None), np.zeros((400, 500), np.uint8))
        a = np.full((400, 500, 3), (107, 120, 133), np.uint8)
        for n in range(1, 5):
            a[snap == n] = COLS[n - 1]
        a = cv2.resize(a, (580, 464), interpolation=cv2.INTER_AREA)
        return a, LG[j]

    for t in list(range(4, 304, 4)) + [300] * 10:
        B = np.full((570, 1240, 3), 255, np.uint8)
        T = []
        for i in (0, 1):
            a, l = pic(i, t)
            B[100:564, i * 660 : i * 660 + 580] = a
            T.append(l)
        c = from_arr(B)
        for i, l in enumerate(T):
            ox = i * 660
            for x0, y0, x1, y1 in TT.THINGS:
                c.c.rectangle(ox + x0 * k, 100 + (4 - y1) * k, (x1 - x0) * k, (y1 - y0) * k)
                c.col((0.20, 0.26, 0.31))
                c.c.fill()
            x, y = ox + l[1] * k, 100 + (4 - l[2]) * k
            c.circ(x, y, 0.17 * k, fill=INK)
            c.circ(x + 0.09 * k * c_(l[3]), y - 0.09 * k * s_(l[3]), 0.05 * k, fill=ACT)
            c.text(ox, 38, ('Drive straight, turn somewhere', 'Lanes, the nearest one first')[i], 35, INK, True)
            e = 100 * l[4] / NF[i]
            c.text(ox, 80, f'{min(t,l[0]):.0f} s: {e:.0f}% clean' + (', finished' if i and t > LOG[i][-1][0] else ''), 31, GRN if e > 95 else THINK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C5_part2_topic6_cleaners.gif', 12, 40, dither='none', hold_last=6)

# FIGURE C5_part2_topic6_direction.png
#        "Turns cost more than metres" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py direction
if do('direction'):
    r = [(a, *field_time(field_lanes(FIELD, a, WORK))) for a in range(180)]
    b, w = min(r, key=lambda q: q[3]), max(r, key=lambda q: q[3])
    print('best', b, 'worst', w)
    c = Cv(1240, 440)
    k = 4.95
    for i, (q, t, col) in enumerate(((b, 'Long lanes', GRN), (w, 'Short lanes', ACT))):
        ox = i * 640
        X = lambda p: (ox + p[0] * k - 8, 110 + p[1] * k)
        poly(c, [X(p) for p in FIELD.exterior.coords], (0.90, 0.94, 0.88))
        [c.line([X(l[0]), X(l[1])], col, 3.5) for l in field_lanes(FIELD, q[0], WORK)]
        c.line([X(p) for p in FIELD.exterior.coords], INK, 4)
        c.text(ox, 40, t, 36, INK, True)
        c.text(ox, 84, f'{q[1]} lanes, {q[2]:.0f} m, {q[3]:.1f} minutes', 31, col, True)
    cv2.imwrite(AS + 'C5_part2_topic6_direction.png', c.arr()[..., ::-1])

# FIGURE C5_part2_topic6_pieces.gif
#        "Cut the room into easy pieces" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py pieces
if do('pieces'):
    W, H = 1240, 600
    obs = [(300, 170, 470, 360), (620, 260, 900, 430), (760, 0, 900, 110)]
    ev = sorted({0, W} | {v for o in obs for v in (o[0], o[2])})
    top = 96

    def free_(x):
        iv = [(0, H)]
        for a, b, c2, d in obs:
            if a <= x < c2:
                iv = [z for u, v in iv for z in ((u, min(v, b)), (max(u, d), v)) if z[1] - z[0] > 1]
        return iv

    cells = []
    act = {}
    for a, b in zip(ev, ev[1:]):
        iv = free_((a + b) / 2)
        new = {}
        for z in iv:
            if z in act:
                cells[act[z]][1] = b
                new[z] = act[z]
            else:
                cells.append([a, b, z[0], z[1]])
                new[z] = len(cells) - 1
        act = new
    print(len(cells), cells)
    PALc = [
        (0.80, 0.92, 0.91),
        (0.87, 0.85, 0.96),
        (0.99, 0.90, 0.76),
        (0.98, 0.85, 0.80),
        (0.84, 0.93, 0.86),
        (0.86, 0.90, 0.95),
        (0.95, 0.88, 0.94),
        (0.92, 0.92, 0.80),
        (0.85, 0.95, 0.95),
    ]
    fr = []

    def dr(x, t1, t2, nl=0, rob=None):
        c = Cv(W, H + top)
        c.c.rectangle(0, top, W, H)
        c.col((0.975, 0.98, 0.985))
        c.c.fill()
        for i, (a, b, u, v) in enumerate(cells):
            if x > a:
                c.c.rectangle(a, top + u, min(b, x) - a, v - u)
                c.col(PALc[i % 9])
                c.c.fill()
            if x > a and a > 0:
                c.line([(a, top + u), (a, top + v)], (0.55, 0.60, 0.65), 3, 1, [10, 8])
        for i, (a, b, u, v) in enumerate(cells):
            if x >= b and nl == 0:
                c.circ((a + b) / 2, top + (u + v) / 2, 24, fill=INK)
                c.text((a + b) / 2, top + (u + v) / 2 + 11, str(i + 1), 32, WHITE, True, 'c')
            if nl > 0:
                m = int((b - a) // 34)
                xs = [a + (j + 0.5) * (b - a) / m for j in range(m)]
                P = []
                for j, q in enumerate(xs):
                    P += [(q, top + u + 17), (q, top + v - 17)][:: -1 if j % 2 else 1]
                T = nl * len(cells) - i
                T = max(0, min(1, T))
                L = [math.dist(p, q) for p, q in zip(P, P[1:])]
                s_l = T * sum(L)
                Z = [P[0]]
                for p, q, l in zip(P, P[1:], L):
                    if s_l <= 0:
                        break
                    f = min(1, s_l / l)
                    Z.append((p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f))
                    s_l -= l
                if T > 0:
                    c.line(Z, THINK, 6)
                if 0 < T < 1:
                    c.circ(*Z[-1], 14, fill=ACT)
        for a, b, c2, d in obs:
            c.c.rectangle(a, top + b, c2 - a, d - b)
            c.col((0.20, 0.26, 0.31))
            c.c.fill()
        if x < W:
            c.line([(x, top), (x, top + H)], ACT, 6)
        c.c.rectangle(2, top + 2, W - 4, H - 4)
        c.col((0.20, 0.26, 0.31))
        c.c.set_line_width(5)
        c.c.stroke()
        c.text(4, 40, t1, 38, INK, True)
        c.text(4, 82, t2, 30, GRY)
        return c.arr()

    for i in range(30):
        x = W * (i + 1) / 30
        fr.append(dr(x, 'A line sweeps through the room', 'whenever it meets a corner of a shelf, a piece ends and a new one begins'))
    fr += [dr(W, f'{len(cells)} pieces without anything in the way', 'in each of them, simple lanes are enough')] * 14
    fr += [dr(W, 'Piece by piece', f'violet: lanes up and down', (i + 1) / 56) for i in range(56)]
    write_gif(fr, GIF + 'C5_part2_topic6_pieces.gif', 12, 48, dither='none', hold_last=14)

# FIGURE C5_part2_topic6_round_trip.gif
#        "Which piece comes next?" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py round_trip
if do('round_trip'):
    P = [(10 * x, 10 * y) for x, y in places(np.random.default_rng(0), 20)]
    n = len(P)
    H_ = two_opt(P, nearest_first(P))
    f = lambda k: tour_len(P, H_[k]) / 10
    print('nearest first', f(0), 'improved', f(-1), len(H_) - 1)
    fr = []
    for k in range(len(H_)):
        c = Cv(1240, 696)
        q = H_[k]
        prev = {frozenset(e) for e in zip(H_[k - 1], H_[k - 1][1:] + H_[k - 1][:1])} if k else set()
        for a, b in zip(q, q[1:] + q[:1]):
            c.line(
                [(P[a][0], P[a][1] + 96), (P[b][0], P[b][1] + 96)],
                GRN if k and frozenset((a, b)) not in prev else AMB,
                8 if k and frozenset((a, b)) not in prev else 6,
            )
        for i, p in enumerate(P):
            c.circ(p[0], p[1] + 96, 17, fill=ACT if i == 0 else THINK, stroke=WHITE, w=3)
        c.text(
            4,
            40,
            f'Always the nearest one: {f(0):.0f} m' if k == 0 else f'{k} exchange{"s" if k > 1 else ""} of two lines: {f(k):.0f} m',
            38,
            INK if k < len(H_) - 1 else GRN,
            True,
        )
        c.text(4, 82, 'red: start and end' if k == 0 else 'green: the two new lines', 30, GRY)
        fr += [c.arr()] * (8 if k == 0 else 4)
    # FIGURE C5_part2_topic6_round_trip_start.png | "Predict: which piece comes next?"
    png('topic6_round_trip_start', fr[0])
    write_gif(fr, GIF + 'C5_part2_topic6_round_trip.gif', 4, 48, dither='none', hold_last=8)

# FIGURE C5_part2_topic6_overlap.png
#        "Overlap is an insurance" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py overlap
if do('overlap'):
    c = Cv(1240, 560)
    r = np.random.default_rng(4)
    e1 = [0.0, 0.9, -0.8, 0.6, -0.9, 0.7]
    for i, (t, sp, er, sub, col) in enumerate(
        (
            ('No error, 30 cm apart', 56, 0, 'the lanes touch each other', GRN),
            ('4 cm error, 30 cm apart', 56, 1, 'gaps between the lanes', ACT),
            ('4 cm error, 22 cm apart', 41, 1, 'no gaps, but more lanes', GRN),
        )
    ):
        ox = i * 430
        c.c.save()
        c.c.rectangle(ox, 100, 380, 380)
        c.c.clip()
        c.c.rectangle(ox, 100, 380, 380)
        c.col((0.42, 0.47, 0.52))
        c.c.fill()
        y = 100 + 28
        j = 0
        ys = []
        while y < 100 + 380 + 20:
            ys.append(y + er * e1[j % 6] * 7.5)
            y += sp
            j += 1
        for y in ys:
            c.c.rectangle(ox, y - 28, 380, 56)
            c.col((0.62, 0.83, 0.78), 0.80)
            c.c.fill()
        for y in ys:
            c.line([(ox + 14, y), (ox + 366, y)], THINK, 3, 0.8, [10, 8])
        c.c.restore()
        c.text(ox, 38, t, 36, INK, True)
        c.text(ox, 80, sub, 30, col, True)
    c.text(0, 535, 'green: cleaned,  dashed: middle of the lane,  dark: still dirty', 30, GRY)
    cv2.imwrite(AS + 'C5_part2_topic6_overlap.png', c.arr()[..., ::-1])

# FIGURE C5_part2_topic6_field_steps.gif
#        "Four steps to a complete field" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py field_steps
if do('field_steps'):
    from C5_part2_car_models_and_hybrid_a_star import dubins, follow

    F_ = Polygon([(3, 6), (50, 2), (76, 12), (72, 42), (30, 47), (4, 36)])
    hw, sp = 6.0, 4.0
    I = F_.buffer(-hw, join_style=2)
    L = lanes(I, 0, sp)
    k = 15.6
    rr = 2.4
    X = lambda p: (p[0] * k + 6, 96 + p[1] * k - 6)
    fr = []
    n = len(L)
    od = []
    seq = list(range(0, n, 2)) + list(range(1, n, 2))[::-1]
    path = []
    ends = []
    for i, j in enumerate(seq):
        a, b = L[j]
        a, b = (a, b) if i % 2 == 0 else (b, a)
        ends.append((a, b))
    segs = []
    for (a, b), (c1, d1) in zip(ends, ends[1:] + [None]) if 0 else []:
        pass
    for i, (a, b) in enumerate(ends):
        m = max(2, int(math.dist(a, b) / 1.0))
        segs.append(('w', [(a[0] + (b[0] - a[0]) * q / m, a[1] + (b[1] - a[1]) * q / m) for q in range(m + 1)]))
        if i < n - 1:
            a2, b2 = ends[i + 1]
            h1, h2 = math.atan2(b[1] - a[1], b[0] - a[0]), math.atan2(b2[1] - a2[1], b2[0] - a2[0])
            d = dubins((*b, h1), (*a2, h2), rr)
            segs.append(('t', [(q[0], q[1]) for q in follow(d[1], d[2], (*b, h1), rr, 0.4)]))
    Lw = sum(math.dist(*l) for l in L)
    Lt = sum(sum(math.dist(p, q) for p, q in zip(z, z[1:])) for t, z in segs if t == 't')
    print('lanes', n, 'work', Lw, 'turns', Lt)

    def dr(st, u, t1, t2):
        c = Cv(1240, 846)
        poly(c, [X(p) for p in F_.exterior.coords], (0.87, 0.93, 0.84))
        if st >= 1:
            c.c.set_fill_rule(1)
            c.c.move_to(*X(F_.exterior.coords[0]))
            [c.c.line_to(*X(p)) for p in F_.exterior.coords[1:]]
            c.c.close_path()
            c.c.move_to(*X(I.exterior.coords[0]))
            [c.c.line_to(*X(p)) for p in I.exterior.coords[1:]]
            c.c.close_path()
            c.col((0.99, 0.88, 0.70))
            c.c.fill()
            c.c.set_fill_rule(0)
        c.line([X(p) for p in F_.exterior.coords], INK, 5)
        if st >= 2:
            for i, (a, b) in enumerate(L[: max(1, int(n * (u if st == 2 else 1)))]):
                c.line([X(a), X(b)], (0.45, 0.62, 0.33), 7)
        if st >= 3:
            for i, j in enumerate(seq[: max(1, int(n * (u if st == 3 else 1)))]):
                a, b = L[j]
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                (st == 3) and (c.circ(*X(m), 21, fill=INK), c.text(X(m)[0], X(m)[1] + 10, str(i + 1), 29, WHITE, True, 'c'))
        if st == 4:
            tot = [(t, p) for t, z in segs for p in z]
            m = max(2, int(len(tot) * u))
            q = 0
            for t, z in segs:
                if q >= m:
                    break
                z2 = z[: max(1, m - q)]
                c.line([X(p) for p in z2], THINK if t == 'w' else ACT, 7) if len(z2) > 1 else None
                q += len(z)
            a, b = tot[m - 2][1], tot[m - 1][1]
            tractor(c, *X(b), math.atan2(b[1] - a[1], b[0] - a[0]), k * 1.5, (0.04, 0.54, 0.56), 2.6)
        c.text(4, 40, t1, 38, INK, True)
        c.text(4, 82, t2, 30, GRY)
        return c.arr()

    fr += (
        [dr(1, 1, '1. Headland', 'a strip along the edge, here the tractor turns')] * 16
        + [dr(2, (i + 1) / 12, '2. Lanes', 'in the direction with the fewest turns') for i in range(12)]
        + [dr(2, 1, '2. Lanes', 'in the direction with the fewest turns')] * 6
        + [dr(3, (i + 1) / 12, '3. Order', 'every second lane, so that no turn is too narrow') for i in range(12)]
        + [dr(3, 1, '3. Order', 'every second lane, so that no turn is too narrow')] * 8
        + [dr(4, (i + 1) / 54, '4. Path', 'red: turns that the tractor can drive') for i in range(54)]
    )
    write_gif(fr, GIF + 'C5_part2_topic6_field_steps.gif', 11, 64, dither='none', hold_last=14)

# FIGURE C5_part2_topic6_where.png
#        "Field, hull, roof" | topic C5.6
#        only this one: python C5/C5_part2_pictures_cover.py where
if do('where'):
    c = Cv(1240, 520)
    w = 386
    for i, (t, sub) in enumerate((('Field', 'sow, weed, harvest'), ('Ship hull or wall', 'wash, paint, inspect'), ('Roof from the air', 'take pictures'))):
        ox = i * 427
        c.rrect(ox, 0, w, 520, 18, fill=LT)
        c.text(ox + 24, 462, t, 34, INK, True)
        c.text(ox + 24, 498, sub, 28, GRY)
    c.c.save()
    c.c.rectangle(20, 30, 346, 390)
    c.c.clip()
    [c.c.rectangle(20, 30 + j * 39, 346, 36) or c.col((0.62, 0.75, 0.45) if j < 6 else (0.72, 0.60, 0.45)) or c.c.fill() for j in range(10)]
    c.c.restore()
    tractor(c, 190, 30 + 6 * 39 + 18, 0, 24, ACT, 1.45)
    ox = 427
    c.c.save()
    poly(c, [(ox + 30, 120), (ox + 356, 120), (ox + 300, 330), (ox + 90, 330)], (0.55, 0.25, 0.20))
    poly(c, [(ox + 30, 120), (ox + 356, 120), (ox + 341, 175), (ox + 45, 175)], (0.30, 0.38, 0.45))
    [c.line([(ox + 70 + j * 34, 182), (ox + 92 + j * 30, 322)], (0.80, 0.88, 0.92), 20, 0.8) for j in range(4)]
    c.rrect(ox + 190, 235, 46, 40, 8, fill=INK)
    c.circ(ox + 200, 280, 8, fill=AMB)
    c.circ(ox + 226, 280, 8, fill=AMB)
    c.line([(ox + 213, 235), (ox + 213, 60)], GRY, 3)
    c.line([(ox + 10, 370), (ox + 376, 370)], (0.45, 0.65, 0.80), 6)
    c.c.restore()
    ox = 854
    poly(c, [(ox + 30, 300), (ox + 356, 300), (ox + 356, 400), (ox + 30, 400)], (0.70, 0.74, 0.78))
    [c.rrect(ox + 45 + j * 52, 318, 42, 64, 4, fill=(0.20, 0.35, 0.60)) for j in range(6)]
    poly(c, [(ox + 193, 110), (ox + 290, 300), (ox + 96, 300)], AMB, 0.35)
    c.line([(ox + 193, 118), (ox + 193, 300)], ACT, 3, 1, [8, 8])
    c.text(ox + 204, 235, 'h', 34, ACT, True)
    c.line([(ox + 96, 300), (ox + 290, 300)], THINK, 7)
    c.text(ox + 306, 292, 'w', 36, THINK, True)
    c.rrect(ox + 168, 86, 50, 24, 8, fill=INK)
    [
        c.line([(ox + 193 + s * 24, 96), (ox + 193 + s * 62, 82)], INK, 6) or c.line([(ox + 193 + s * 62 - 28, 76), (ox + 193 + s * 62 + 28, 76)], SENSE, 6)
        for s in (-1, 1)
    ]
    cv2.imwrite(AS + 'C5_part2_topic6_where.png', c.arr()[..., ::-1])
    print('drone w', 2 * 30 * math.tan(math.radians(35)), 2 * 30 * math.tan(math.radians(35)) * 0.3)

# FIGURE C5_part2_G15_width.png
#        "The best direction runs along an edge" | C5.G15
if do('width'):
    c = Cv(1240, 520)
    w = {a: width(FIELD, a) for a in range(180)}
    ed = [math.degrees(math.atan2(v[1] - u[1], v[0] - u[0])) % 180 for u, v in zip(FIELD.exterior.coords, FIELD.exterior.coords[1:])]
    a1 = min(ed, key=lambda a: width(FIELD, a))
    a2 = max(w, key=w.get)
    print('narrow', a1, width(FIELD, a1), 'wide', a2, w[a2], 'narrowest of all whole degrees', min(w.items(), key=lambda q: q[1]))
    k = 4.3
    for i, (a, col, t) in enumerate(((a1, GRN, 'along the best edge'), (a2, ACT, 'the widest direction'))):
        R = affinity.rotate(FIELD, -a, origin='centroid')
        x0, y0, x1, y1 = R.bounds
        ox, oy = i * 640 + 40, 110
        X = lambda p: (ox + (p[0] - x0) * k, oy + (p[1] - y0) * k)
        kk = k
        if (y1 - y0) * k > 390:
            kk = 390 / (y1 - y0)
        X = lambda p: (ox + (p[0] - x0) * kk, oy + (p[1] - y0) * kk)
        poly(c, [X(p) for p in R.exterior.coords], (0.90, 0.94, 0.88))
        c.line([X(p) for p in R.exterior.coords], INK, 4)
        for y in (y0, y1):
            c.line([X((x0 - 5, y)), X((x1 + 5, y))], col, 5, 1, [12, 10])
        x = X((x1 + 9, 0))[0]
        c.arrow(x, X((0, (y0 + y1) / 2))[1], x, X((0, y0))[1], col, 5, 16)
        c.arrow(x, X((0, (y0 + y1) / 2))[1], x, X((0, y1))[1], col, 5, 16)
        c.text(i * 640, 40, t, 34, INK, True)
        c.text(i * 640, 82, f'width {y1 - y0:.0f} m, {math.ceil((y1 - y0) / WORK)} lanes of 6 m', 30, col, True)
    png('G15_width', c)
