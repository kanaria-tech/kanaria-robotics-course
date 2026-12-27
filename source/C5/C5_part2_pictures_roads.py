"""Pictures and animations for C5.7 (long distances) and for C5.G17. One picture: python C5/C5_part2_pictures_roads.py building
The networks and the searches are in C5_part2_road_networks.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C5_part2_road_networks import *
import cv2

do = do_(sys.argv[1:])
png = lambda name, c: cv2.imwrite(AS + f'C5_part2_{name}.png', (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
gif = lambda name, fr, fps, col=64, **k: write_gif(fr, GIF + f'C5_part2_{name}.gif', fps, col, dither='none', **k)

# FIGURE C5_part2_topic7_opener.gif
#        "How do you plan a route of a thousand kilometres?" | topic C5.7
if do('opener'):
    P, E = city(15, 60, 9, 0.30, 12, 5)
    A = adj(E)
    s, g = 15 * 13 + 1, 15 * 1 + 13
    _, _, o0 = dij(A, s)
    s = s if len(o0) > 150 else o0[0]
    _, Pa, oa = dij(A, s, g)
    p = back(Pa, s, g)
    c = Cv(900, 900, DK)
    for (a, b), (w, m) in E.items():
        c.line([P[a], P[b]], (0.36, 0.46, 0.54) if m else (0.25, 0.33, 0.40), 9 if m else 4)
    B = c.arr()
    fr = []
    n = 52
    rk = {u: i for i, u in enumerate(oa)}
    for i in range(n + 22):
        c = from_arr(B)
        k = len(oa) * min(1, (i + 1) / n)
        for (a, b), (w, m) in E.items():
            if rk.get(a, 9e9) < k and rk.get(b, 9e9) < k:
                u = max(rk[a], rk[b]) / len(oa)
                c.line([P[a], P[b]], tuple(x + (y - x) * u for x, y in zip((0.95, 0.66, 0.23), (0.52, 0.47, 0.93))), 8 if m else 4.5)
        if i >= n:
            c.line([P[v] for v in p[: max(2, int(len(p) * min(1, (i - n + 1) / 12)))]], WHITE, 13)
        c.circ(*P[s], 16, fill=ACT)
        c.circ(*P[g], 16, fill=(0.25, 0.78, 0.5))
        fr.append(c.arr())
    gif('topic7_opener', fr, 14, 72, hold_last=16)

# FIGURE C5_part2_topic7_building.png and C5_part2_topic7_two_answers.png
#        "A building is a small road network", "The shortest way is not the quickest" | topic C5.7
KH = 1240 / 62
XH = lambda p: (p[0] * KH, p[1] * KH)


def hospital(small=False):
    c = Cv(1240, 600)
    c.c.rectangle(0, 0, 1240, 600)
    c.col((0.84, 0.87, 0.90))
    c.c.fill()
    c.c.set_line_cap(0)
    for a, b, dr, v in HE:
        c.line([XH(HN[a]), XH(HN[b])], (0.985, 0.99, 0.995), 46)
    for n, p in HN.items():
        c.c.rectangle(XH(p)[0] - 23, XH(p)[1] - 23, 46, 46)
        c.col((0.985, 0.99, 0.995))
        c.c.fill()
    c.c.set_line_cap(1)
    for a, b, dr, v in HE:
        c.line([XH(HN[a]), XH(HN[b])], (0.70, 0.75, 0.79), 5)
    return c


def names(c):
    for n, p in HN.items():
        c.circ(*XH(p), 14, fill=INK)
        if len(n) > 1:
            c.text(XH(p)[0], XH(p)[1] + (44 if p[1] > 20 else -30), n.replace('Ward', 'Ward '), 30, INK, True, 'c')


if do('building'):
    c = hospital()
    for a, b, dr, v in HE:
        c.line([XH(HN[a]), XH(HN[b])], THINK, 8)
    names(c)
    png('topic7_building', c)
if do('two_answers'):
    c = hospital()
    for way, col, of in ((('Pharmacy', 'a', 'b', 'c', 'd', 'e', 'WardB'), ACT, -5), (('Pharmacy', 'a', 'f', 'Lab', 'g', 'h', 'e', 'WardB'), GRN, 5)):
        c.line([(XH(HN[v])[0] + of, XH(HN[v])[1] + of) for v in way], col, 9)
    for a, b, dr, v in HE:
        x, y = XH(((HN[a][0] + HN[b][0]) / 2, (HN[a][1] + HN[b][1]) / 2))
        if dr:
            c.c.rectangle(x - 6, y - 26, 12, 52)
            c.col((0.95, 0.66, 0.23))
            c.c.fill()
        if v < 1:
            [(c.circ(x + q * 30 - (105 if q < 2 else -15), y - 14 + ((q * 7) % 3) * 11, 9, fill=THINK)) for q in range(5)]
    names(c)
    png('topic7_two_answers', c)

# FIGURE C5_part2_topic7_by_hand.png
#        "A shortcut keeps the length" | topic C5.7
if do('by_hand'):
    c = Cv(1240, 640)
    N_ = dict(A=(90, 150), u=(290, 150), B=(490, 150), v=(690, 150), C=(890, 150), w=(1100, 150))
    L = [('A', 'u', 3), ('u', 'B', 2), ('B', 'v', 4), ('v', 'C', 1), ('C', 'w', 5)]

    def row(dy, gone, short, title, small=()):
        c.text(0, dy + 36, title, 34, INK, True)
        for a, b, l in L:
            on = a not in gone and b not in gone
            p, q = N_[a], N_[b]
            c.line([(p[0], p[1] + dy), (q[0], q[1] + dy)], (0.62, 0.68, 0.73) if on else (0.86, 0.89, 0.91), 7 if on else 5)
            c.text((p[0] + q[0]) / 2, p[1] + dy + 44, str(l), 34, INK if on else (0.72, 0.76, 0.80), True, 'c')
        for a, b, l in short:
            p, q = N_[a], N_[b]
            m = (p[0] + q[0]) / 2
            c.c.move_to(p[0], p[1] + dy)
            c.c.curve_to(p[0] + 60, p[1] + dy - 88, q[0] - 60, p[1] + dy - 88, q[0], p[1] + dy)
            c.col(THINK)
            c.c.set_line_width(7)
            c.c.stroke()
            c.circ(m, p[1] + dy - 66, 27, fill=WHITE, stroke=THINK, w=4)
            c.text(m, p[1] + dy - 54, str(l), 34, THINK, True, 'c')
        for n, p in N_.items():
            big = n in 'ABC'
            c.circ(p[0], p[1] + dy, 27 if big else 19, fill=INK if n not in gone else (0.80, 0.83, 0.86), stroke=WHITE, w=3)
            c.text(p[0], p[1] + dy + 11, n, 32 if big else 26, WHITE, True, 'c')

    row(0, (), (), 'Before: five streets, the numbers are minutes')
    row(310, ('u', 'v'), (('A', 'B', 5), ('B', 'C', 5)), 'u and v taken out: two shortcuts')
    c.text(0, 600, 'From A to C: 3 + 2 + 4 + 1 = 10 over four streets, 5 + 5 = 10 over two shortcuts', 32, GRN, True)
    png('topic7_by_hand', c)

# FIGURE C5_part2_topic7_shortcuts.gif
#        "Shortcuts, made in advance" | topic C5.7
if do('shortcuts'):
    n = 8
    P, E = city(n, 1, 0.13, 0.22, 7, 3)
    P = [(p[0] * 140 + 30, p[1] * 74 + 20) for p in P]
    A = adj(E)
    C_ = CH(E)
    s, g = n * (n - 1), n - 1
    D, Pr, o = dij(A, s, g)
    d, dn = C_.query(s, g)
    print('crossings', len(A), 'Dijkstra', len(o), 'shortcuts', len(dn[0]) + len(dn[1]), 'same length', abs(d - D[g]) < 1e-6)
    top = 100
    X = lambda v: (P[v][0], P[v][1] + top)
    fr = []
    mxr = len(C_.rank)

    def dr(m, t1, t2, q=0, u=1.0, tc=INK):
        c = Cv(1240, 720)
        gone = {v for v, _ in C_.log[:m]}
        for (a, b), (w, mn) in E.items():
            on = a not in gone and b not in gone
            c.line([X(a), X(b)], (0.62, 0.68, 0.73) if on else (0.88, 0.90, 0.92), (7 if mn else 4) if on else 3)
        for v, sc in C_.log[:m]:
            for a, b, w in sc:
                if a not in gone and b not in gone or q:
                    p1, p2 = X(a), X(b)
                    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
                    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
                    c.c.move_to(*p1)
                    c.c.curve_to(mx - dy * 0.18, my + dx * 0.18, mx - dy * 0.18, my + dx * 0.18, *p2)
                    c.col(THINK, 0.75 if not q else 0.16)
                    c.c.set_line_width(4)
                    c.c.stroke()
        for v in C_.rank:
            col = (0.80, 0.83, 0.86) if v in gone and not q else INK
            c.circ(*X(v), 6 + 11 * C_.rank[v] / mxr, fill=col if not q else (0.66, 0.71, 0.75))
        if q:
            for i, col in ((0, SENSE), (1, GRN)):
                L = dn[i][: max(1, int(len(dn[i]) * u))]
                for v in L:
                    for w_ in C_.up[v]:
                        if C_.rank[w_] > C_.rank[v] and w_ in L:
                            c.line([X(v), X(w_)], col, 6, 0.85)
                [c.circ(*X(v), 7 + 12 * C_.rank[v] / mxr, fill=col) for v in L]
        for v, co in ((s, SENSE), (g, GRN)):
            c.circ(*X(v), 17, fill=co, stroke=WHITE, w=4)
        c.text(4, 40, t1, 38, tc, True)
        c.text(4, 82, t2, 30, GRY)
        return c.arr()

    fr += [dr(0, 'Before any question: sort all crossings', 'small dots: unimportant, large dots: important')] * 8
    for m in range(1, len(C_.log) + 1):
        fr.append(dr(m, f'{m} of {len(A)} crossings taken out', 'violet: a shortcut replaces the way over the crossing that was taken out'))
    tot = len(dn[0]) + len(dn[1])
    fr += [dr(len(C_.log), 'Now a question: from left below to right above', 'both sides climb only towards more important crossings', 1, (i + 1) / 14) for i in range(14)]
    fr += [dr(len(C_.log), f'{tot} crossings looked at, Dijkstra: {len(o)}', 'the two searches meet at an important crossing', 1, 1.0, GRN)] * 18
    gif('topic7_shortcuts', fr[-18:] + fr[:-18], 9, 56)

# FIGURE C5_part2_topic7_campus.png
#        "Your turn: a parcel for the office" | topic C5.7
if do('campus'):
    c = Cv(1240, 640, (0.955, 0.975, 0.945))
    for a, b, w, t in CE:
        c.line([CN[a], CN[b]], WHITE, 26)
        c.line([CN[a], CN[b]], (0.74, 0.79, 0.76), 5, 1, [14, 10] if t == 'stairs' else None)
    for a, b, w, t in CE:
        m = ((CN[a][0] + CN[b][0]) / 2, (CN[a][1] + CN[b][1]) / 2)
        if t == 'one way':
            q = (CN[a][0] + (CN[b][0] - CN[a][0]) * 0.80, CN[a][1] + (CN[b][1] - CN[a][1]) * 0.80)
            p_ = (CN[a][0] + (CN[b][0] - CN[a][0]) * 0.58, CN[a][1] + (CN[b][1] - CN[a][1]) * 0.58)
            c.arrow(*p_, *q, ACT, 7, 26)
        c.circ(*m, 24, fill=WHITE, stroke=(0.74, 0.79, 0.76), w=3)
        c.text(m[0], m[1] + 12, str(w), 34, INK, True, 'c')
        if t:
            c.text(m[0] + 34, m[1] + 24 if t == 'stairs' else m[1] - 6, t, 30, ACT, True)
    for n, (x, y) in CN.items():
        c.circ(x, y, 30, fill=SENSE if n == 'Gate' else GRN if n == 'Office' else THINK, stroke=WHITE, w=4)
        if n == 'Library':  # beside the place, so that no line runs through the word
            c.text(x + 42, y + 12, n, 34, INK, True)
        else:
            c.text(x, y + 66 if n in ('Canteen', 'Dorm', 'Sports') else y - 42, n, 34, INK, True, 'c')
    png('topic7_campus', c)

# FIGURE C5_part2_topic7_three_plans.png
#        "Three planners, three clocks" | topic C5.7
if do('three_plans'):
    import C5_part1_planners as P1
    from C5_shared_planning_library import astar, lib, base

    c = Cv(1240, 470)
    w = 393
    for i in range(3):
        c.c.rectangle(i * 423, 0, w, 393)
        c.col((0.955, 0.965, 0.975))
        c.c.fill()
    # 1 route: the hospital network
    k = w / 66
    X = lambda p: (12 + p[0] * k, 90 + p[1] * k)
    for a, b, dr, v in HE:
        c.line([X(HN[a]), X(HN[b])], (0.70, 0.75, 0.79), 6)
    c.line([X(HN[v]) for v in ('Pharmacy', 'a', 'f', 'Lab', 'g', 'h', 'e', 'WardB')], AMB, 9)
    [c.circ(*X(p), 8, fill=INK) for p in HN.values()]
    # 2 way: the library
    b = base(393 / 30, crop=(8, 0, 38, 30), grid=False)
    A_ = c.arr()
    A_[0:393, 423 : 423 + 393] = b[:393, :393]
    c = from_arr(A_)
    q = P1.pull(P1.LIB, P1.LDIM, P1.metres(astar(lib(), P1.A, P1.B)[0]), P1.ROBOT)
    ks = 393 / 15
    c.c.save()
    c.c.rectangle(423, 0, w, 393)
    c.c.clip()
    c.line([(423 + (x - 4) * ks, y * ks) for x, y in q], AMB, 9)
    c.c.restore()
    # 3 movement: arcs in front of the robot and a suitcase
    ox, oy = 846 + 90, 215
    for wv in np.linspace(-1.3, 1.3, 11):
        P = [(0, 0, 0)]
        for _ in range(26):
            x, y, t = P[-1]
            P.append((x + 0.055 * c_(t), y + 0.055 * s_(t), t + 0.055 * wv))
        best = abs(wv + 0.78) < 0.01
        c.line([(ox + 170 * x, oy + 170 * y) for x, y, t in P], AMB if best else (0.66, 0.62, 0.88), 10 if best else 4)
    c.circ(ox, oy, 40, fill=SENSE)
    c.circ(ox + 20, oy, 9, fill=WHITE)
    c.rrect(846 + 268, oy, 64, 46, 8, fill=ACT)
    c.text(846 + 300, oy + 85, 'suitcase', 28, ACT, True, 'c')
    for i, t in enumerate(('Route', 'Way', 'Movement')):
        c.text(i * 423 + w / 2, 448, t, 38, INK, True, 'c')
    png('topic7_three_plans', c)
