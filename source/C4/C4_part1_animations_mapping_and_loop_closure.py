"""C4, part 1: figures and animations of the opening, of the grid map (C4.1) and of SLAM (C4.2).

    python3 C4/C4_part1_animations_mapping_and_loop_closure.py             all of them
    python3 C4/C4_part1_animations_mapping_and_loop_closure.py scan loop   only these

The tour, its scans and its paths come from C4_part1_drawing.py. All numbers on the pictures are calculated here."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
from C4_part1_drawing import *

do = do_(sys.argv[1:])
Q = tour()
T, K, S, O, F, Z, ang, Of, n, E, X, Td, Sd, Ad = (Q[k] for k in 'T K S O F Z ang Of n E X Td Sd Ad'.split())
END = 4 * (n - 1)  # number of the drawn scan that belongs to the last key pose
cm = lambda e: f'{e * 100:.0f} cm' if e < 1 else f'{e:.2f} m'

# FIGURE C4_part1_opening_example.png
#        opening, "The example of today" | the museum, the robot and its laser, to scale
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py example
if do('example'):
    V = View(14, 14, 1212, (-0.25, -0.75, 17.25, 10.25))
    c = Cv(1240, V.h + 20)
    c.line([V(q) for q in ((0, 0), (16, 0), (16, 10), (0, 10))], INK, 6, close=True, fill=WHITE)
    x, y = V((5, 6.4))
    c.rrect(x, y, 6 * V.k, 2.8 * V.k, 2, fill=(0.80, 0.83, 0.87))
    for seg in EXH.values():
        c.line([V(s[0]) for s in seg], GRY, 3, close=True, fill=(0.88, 0.91, 0.93))
    walls(c, V, INK, 6)
    p = (6.6, 1.9, 0.35)
    x, y = V(p)
    r = cast(p, np.radians(np.arange(-180, 180, 4.0)), None, 3.5)
    for a, z in zip(np.radians(np.arange(-180, 180, 4.0)), r):
        q = (p[0] + (z if z == z else 3.5) * c_(p[2] + a), p[1] + (z if z == z else 3.5) * s_(p[2] + a))
        c.line([(x, y), V(q)], SENSE, 1.8, 0.35 if z == z else 0.18)
        if z == z:
            c.circ(*V(q), 5, fill=SENSE)
    bot(c, V, p, RAD)
    c.text(x - 8, y - 32, 'robot', 32, INK, True, 'c')
    lab = dict(dinosaur=(1.75, 5.95, 'l'), globe=(2.0, 0.75, 'l'), rocket=(13.85, 8.7, 'r'), vase=(8.5, 0.35, 'l'), pyramid=(13.15, 2.0, 'r'), statue=(8.7, 9.2, 'l'), bench=(14.5, 5.3, 'r'))
    for name, (a, b, al) in lab.items():
        c.text(*V((a, b)), name, 34, INK, True, al)
    y0 = V((0, -0.5))[1]
    c.arrow(V((8, 0))[0], y0 - 4, V((0, 0))[0], y0 - 4, GRY, 3)
    c.arrow(V((8, 0))[0], y0 - 4, V((16, 0))[0], y0 - 4, GRY, 3)
    c.rrect(V((8, 0))[0] - 60, y0 - 26, 120, 40, 4, fill=WHITE)
    c.text(V((8, 0))[0], y0 + 6, '16 m', 32, GRY, True, 'c')
    c.text(*V((8, 4.85)), 'office, closed', 31, GRY, False, 'c')
    x1 = V((16.62, 0))[0]
    c.arrow(x1, V((0, 5))[1], x1, V((0, 0))[1], GRY, 3)
    c.arrow(x1, V((0, 5))[1], x1, V((0, 10))[1], GRY, 3)
    c.rrect(x1 - 40, V((0, 5))[1] - 30, 80, 50, 4, fill=WHITE)
    c.text(x1, V((0, 5))[1] + 8, '10 m', 32, GRY, True, 'c')
    save('C4_part1_opening_example.png', c)

# FIGURE C4_part1_opening_scan.gif
#        opening, "One turn of the laser is a scan"
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py scan
if do('scan'):
    p = K[4]
    z = S[4]
    fr = []
    B = (p[0] - 3.9, p[1] - 2.75, p[0] + 3.9, p[1] + 3.35)
    for k in list(range(1, 90, 2)) + [89]:
        c = canvas(1240, 600, [(0, 612, 'What stands there', ''), (628, 612, 'What the robot receives', '')])
        V = [View(8, 66, 596, B), View(636, 66, 596, B)]
        k_ = c.c
        k_.save()
        k_.rectangle(8, 66, 596, V[0].h)
        k_.clip()
        for seg in (EXH['vase'], EXH['globe']):
            c.line([V[0](q[0]) for q in seg], GRY, 3, close=True, fill=(0.84, 0.88, 0.91))
        walls(c, V[0], INK, 6)
        for i in range(k + 1):
            m = z[i] if z[i] == z[i] else 3.5
            q = (p[0] + m * c_(p[2] + ang[i]), p[1] + m * s_(p[2] + ang[i]))
            new = i >= k - 1
            c.line([V[0](p), V[0](q)], ACT if new else SENSE, 5 if new else 1.8, 1 if new else 0.35)
        k_.restore()
        for v in V:
            bot(c, v, p, RAD)
        for q in pts(z[: k + 1], ang[: k + 1], p):
            c.circ(*V[0](q), 5, fill=SENSE)
            c.circ(*V[1](q), 6, fill=SENSE)
        t = f'{z[k]:.2f} m' if z[k] == z[k] else 'no answer'
        c.text(652, 572, f'beam {k + 1} of 90, turned {k * 4}°:', 32, INK)
        c.text(1216, 572, t, 34, ACT, True, 'r')
        fr.append(c.arr())
    print('scan: answers', int((z == z).sum()), 'of 90, nearest', round(float(np.nanmin(z)), 2), 'farthest', round(float(np.nanmax(z)), 2))
    write_gif(fr, GIF + 'C4_part1_opening_scan.gif', 9, 96, dither='none', hold_last=20)

# FIGURE C4_part1_opening_known.png
#        opening, "What is known?" | also in the book
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py known
if do('known'):
    ang2 = np.radians(np.arange(0, 360, 3.0))
    c = canvas(1500, 420, [(i * 506, 488, t, u) for i, (t, u) in enumerate((('Place known', 'only the map is missing'), ('Map known', 'only the place is missing'), ('Both missing', 'this is SLAM')))])
    V = [View(12 + i * 506, 110, 464) for i in range(3)]
    a = c.arr()
    G = Grid(0.08)
    [G.add(p, cast(p, ang2), ang2) for p in T[::10][:22]]
    V[0].paste(a, G, unk=BG)
    V[1].paste(a, true_grid(), unk=BG)
    Go = Grid(0.08)
    [Go.add(Of[::4][i], Sd[i], Ad[i], 3.5) for i in range(len(Td))]
    V[2].paste(a, Go, unk=BG)
    c = from_arr(a)
    p = T[210]
    r = cast(p, ang2)
    [c.line([V[0](p), V[0](q)], ACT, 1.6, 0.4) for q in pts(r, ang2, p)[::2]]
    bot(c, V[0], p, 0.36)
    p = T[430]
    [c.circ(*V[1](u), 4, fill=ACT) for u in pts(cast(p, ang2), ang2, p)]
    x, y = V[1](p)
    bot(c, V[1], p, 0.36)
    c.text(x - 48, y + 16, '?', 56, ACT, True)
    bot(c, V[2], O[-1], 0.36)
    x, y = V[2](O[-1])
    c.text(x + 20, y + 6, '?', 56, ACT, True)
    save('C4_part1_opening_known.png', c)

# FIGURE C4_part1_topic1_beam.png
#        C4.1, "One beam speaks about many squares"
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py beam
if do('beam'):
    c = Cv(1240, 430)
    c.rrect(1, 1, 1238, 428, 18, fill=LT)
    q, x0, y0 = 124, 62, 120
    for i in range(9):
        col = WHITE if 0 < i < 6 else INK if i == 6 else (0.83, 0.86, 0.90) if i > 6 else WHITE
        c.rrect(x0 + i * q + 2, y0 + 2, q - 4, q - 4, 6, fill=col)
    y = y0 + q / 2
    c.line([(x0 + q / 2, y), (x0 + 6 * q + 14, y)], SENSE, 7)
    c.circ(x0 + 6 * q + 14, y, 12, fill=ACT)
    c.bot(x0 + q / 2, y, 0, 42)
    c.text(x0 + 3.5 * q, 72, 'the beam passes', 36, GRN, True, 'c')
    c.text(x0 + 6.5 * q, 72, 'it ends', 36, ACT, True, 'c')
    c.text(x0 + 8 * q, 72, 'never reached', 36, GRY, True, 'c')
    for i in range(1, 6):
        c.text(x0 + (i + 0.5) * q, y0 + q + 50, '−0.40', 36, GRN, True, 'c')
    c.text(x0 + 6.5 * q, y0 + q + 50, '+0.85', 36, ACT, True, 'c')
    c.text(x0 + 8 * q, y0 + q + 50, 'no change', 34, GRY, False, 'c')
    c.text(x0 + 3.5 * q, y0 + q + 118, 'points for “free”', 34, INK, False, 'c')
    c.text(x0 + 6.5 * q, y0 + q + 100, 'points', 34, INK, False, 'c')
    c.text(x0 + 6.5 * q, y0 + q + 140, 'for “wall”', 34, INK, False, 'c')
    c.text(x0 + 8 * q, y0 + q + 118, 'stays unknown', 34, INK, False, 'c')
    save('C4_part1_topic1_beam.png', c)

# FIGURE C4_part1_topic1_grid.gif
#        C4.1, "Watch one square" | the laser of the example: 90 beams, here without its limit of 3.5 m, because the room is small
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py grid
if do('grid'):
    cell = 0.25
    room = rect(0, 0, 5.5, 4.25) + rect(2.75, 0, 3, 1.75)
    G = Grid(cell, (-0.25, -0.25, 5.75, 4.5))
    r = np.random.default_rng(0)
    tc = (int((4.15 - G.b[0]) / cell), int((2.05 - G.b[1]) / cell))
    ctr = (G.b[0] + (tc[0] + 0.5) * cell, G.b[1] + (tc[1] + 0.5) * cell)
    N, fr, Lh = 60, [], []
    for f in range(N):
        u = f / N
        p = np.array([0.9 + 0.3 * s_(2 * pi * u), 0.8 + 2.4 * u, 0.4 * s_(4 * pi * u) + 0.5])
        person = 28 <= f < 36
        sg = room + (poly(ctr[0] + 0.08, ctr[1], 0.17, 14) if person else [])
        rg = cast(p, ang, sg, 9) + r.normal(size=len(ang)) * 0.02
        G.add(p, rg, ang, 9.0)
        L = float(G.L[tc[1], tc[0]])
        Lh.append(L)
        c = canvas(1240, 600, [(0, 700, 'The map after each scan', ''), (720, 520, 'The marked square', '')])
        ox, oy = 24, 76
        nx, ny = G.nx, G.ny
        q = min(652 / nx, 500 / ny)
        for j in range(ny):
            for i in range(nx):
                pr = 1 / (1 + math.exp(-G.L[ny - 1 - j, i]))
                m = round(6 * abs(2 * pr - 1)) / 6
                c.rrect(ox + i * q + 1, oy + j * q + 1, q - 2, q - 2, 2, fill=tuple(np.array((0.84, 0.86, 0.89)) * (1 - m) + np.array(INK if pr > 0.5 else WHITE) * m))
        P = lambda v: (ox + (v[0] - G.b[0]) / cell * q, oy + (ny - (v[1] - G.b[1]) / cell) * q)
        for v in pts(rg, ang, p)[::3]:
            c.line([P(p), P(v)], SENSE, 1.6, 0.40)
        x, y = P(ctr)
        if person:
            c.circ(P((ctr[0] + 0.08, 0))[0], y, 0.17 / cell * q, fill=THINK)
            c.text(x, y - q * 1.0, 'visitor', 32, THINK, True, 'c')
        c.rrect(x - q / 2 - 3, y - q / 2 - 3, q + 6, q + 6, 4, stroke=ACT, lw=5)
        c.bot(*P(p), -p[2], 20)
        pr = 1 / (1 + math.exp(-L))
        x0, y0, pw, ph = 800, 470, 410, 260
        c.line([(x0, y0 - ph), (x0, y0), (x0 + pw, y0)], LINE, 3)
        c.line([(x0, y0 - ph / 2), (x0 + pw, y0 - ph / 2)], LINE, 2, 1, [6, 8])
        for v, t in ((1, '100%'), (0.5, '50%'), (0, '0%')):
            c.text(x0 - 8, y0 - ph * v + 9, t, 29, GRY, False, 'r')
        c.text(x0 + pw, y0 + 38, 'scans', 29, GRY, False, 'r')
        pp = [(x0 + pw * (k + 1) / N, y0 - ph / (1 + math.exp(-l))) for k, l in enumerate([0] + Lh)]
        c.line(pp, ACT, 5)
        c.circ(*pp[-1], 9, fill=ACT)
        c.text(744, 136, f'wall: {pr * 100:.0f}%', 44, ACT if pr > 0.5 else GRN, True)
        c.text(744, 562, 'the map says: wall' if pr > 0.65 else 'the map says: free' if pr < 0.35 else 'the map says: unknown', 34, INK, True)
        fr.append(c.arr())
    print('marked square, points after every 4th scan', [round(x, 2) for x in Lh][::4], 'highest', round(max(Lh), 2))
    write_gif(fr, GIF + 'C4_part1_topic1_grid.gif', 9, 48, dither='none', hold_last=16)

# FIGURE C4_part1_topic2_wheels.gif
#        C4.2, "The wheels alone draw a wrong museum" | also in the book
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py wheels
if do('wheels'):
    B = (-1.4, -1.4, 17.4, 11.4)
    V = [View(12, 104, 592, B), View(636, 104, 592, B)]
    fr = []
    Ga, Gb = Grid(0.08), Grid(0.08)
    for i in range(END + 1):
        k = min(i // 4, n - 1)
        pa, pb = Of[::4][i], between(F, i)
        Ga.add(pa, Sd[i], Ad[i], 3.5)
        Gb.add(pb, Sd[i], Ad[i], 3.5)
        if i % 2 and i < END:
            continue
        c = canvas(1240, 560, [(0, 610, 'Only the wheels', 'each scan is drawn where the wheels say'), (630, 610, 'Wheels and laser', 'each scan is fitted to the one before')])
        a = c.arr()
        V[0].paste(a, Ga, unk=BG)
        V[1].paste(a, Gb, unk=BG)
        c = from_arr(a)
        bot(c, V[0], pa, 0.3)
        bot(c, V[1], pb, 0.3)
        fr.append(c.arr())
    e = lambda P: (np.hypot(*(P[-1] - K[-1])[:2]), np.degrees(P[-1, 2] - K[-1, 2]))
    print('end of the tour: wheels %.2f m, %.0f deg; with the laser %.2f m, %.1f deg' % (*e(O), *e(F)))
    write_gif(fr, GIF + 'C4_part1_topic2_wheels.gif', 12, 64, dither='none', hold_last=26)

# FIGURE C4_part1_topic2_turn.png
#        C4.2, "A wrong angle is worse than a wrong length" | the same tour with only one kind of error
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py turn
if do('turn'):
    A = odometry(T, scale=1.015, bias=0, ns=0, nt=0)
    B = odometry(T, scale=1.0, bias=math.radians(1.0), ns=0, nt=0)
    m = 16 * (n - 1)
    f = lambda P: np.hypot(*(P[: m + 1] - T[: m + 1])[:, :2].T)
    print('only length: end %.2f m, largest %.2f m; only angle: end %.2f m, largest %.2f m' % (f(A)[-1], f(A).max(), f(B)[-1], f(B).max()))
    box = (0.6, 0.0, 15.0, 9.6)
    c = canvas(1240, 580, [(0, 612, 'Only the length is wrong', 'each metre is counted as 1.015 m'), (628, 612, 'Only the angle is wrong', 'each metre turns the robot by 1° too much')])
    for i, P in enumerate((A, B)):
        V = View(20 + 628 * i, 108, 572, box)
        c.line([V(q) for q in T[: m + 1]], GRY, 6, 1, [2, 14])
        c.line([V(q) for q in P[: m + 1]], ACT, 6)
        c.circ(*V(T[0]), 12, fill=INK)
        bot(c, V, P[m], 0.3)
        c.text(20 + 628 * i + 300, 108 + V.h * 0.44, 'largest error', 32, GRY, False, 'c')
        c.text(20 + 628 * i + 300, 108 + V.h * 0.44 + 62, cm(f(P).max()), 62, (GRN, ACT)[i], True, 'c')
    save('C4_part1_topic2_turn.png', c)

# FIGURE C4_part1_topic2_match.gif
#        C4.2, "Two scans tell the movement" and "Scan matching in four steps" | the first guess is bad on purpose, so that one can see the movement
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py match
if do('match'):
    from scipy.spatial import cKDTree

    i = 18
    A, B = pts(S[i - 1], ang), pts(S[i], ang)
    true = rel(K[i - 1], K[i])
    g = true + np.array([-0.42, 0.36, math.radians(-17)])
    h = []
    r = icp(B, A, g, it=30, dmax=1.4, hist=h)
    print('match: true move %.2f m, %.1f deg; guess wrong by %.2f m, %.0f deg; result wrong by %.1f cm, %.1f deg' % (np.hypot(*true[:2]), math.degrees(true[2]), np.hypot(*(g - true)[:2]), math.degrees(g[2] - true[2]), 100 * np.hypot(*(r - true)[:2]), math.degrees(r[2] - true[2])))
    seq = []
    for (p, e), (q, _) in zip(h[:12], h[1:13]):
        seq += [p + (q - p) * u for u in np.linspace(0, 1, 5, endpoint=False)]
    seq += [h[12][0]] * 12
    V = View(20, 100, 740, (-4.6, -3.9, 5.2, 3.0))
    V.k = 490 / 6.9
    Kd = cKDTree(A)
    fr = []
    for p in seq:
        c = canvas(1240, 600, [(0, 740, 'Two scans, one step apart', 'teal: the scan before, orange: the new scan'), (760, 480, 'The question', '')])
        k_ = c.c
        k_.save()
        k_.rectangle(2, 96, 736, 500)
        k_.clip()
        m = B @ np.array([[c_(p[2]), s_(p[2])], [-s_(p[2]), c_(p[2])]]) + p[:2]
        d, j = Kd.query(m)
        for u, q, dd in zip(m, A[j], d):
            if dd < 1.2:
                c.line([V(u), V(q)], GRY, 2, 0.6)
        [c.circ(*V(q), 8, fill=SENSE) for q in A]
        [c.circ(*V(q), 8, fill=ACT) for q in m]
        bot(c, V, (0, 0, 0), 0.2, 1, SENSE)
        bot(c, V, p, 0.2)
        k_.restore()
        er = np.median(d) * 100
        [c.text(784, 110 + 40 * k, t, 33, INK) for k, t in enumerate(('How must the orange', 'scan move, so that both', 'lie on the same walls?'))]
        c.text(784, 270, 'median distance now', 31, GRY)
        c.text(784, 340, f'{er:.0f} cm', 66, ACT if er > 10 else GRN, True)
        c.text(784, 424, 'movement of the robot', 31, GRY)
        c.text(784, 478, f'{np.hypot(p[0], p[1]) * 100:.0f} cm', 42, INK, True)
        c.text(784, 530, f'turned by {math.degrees(p[2]):.0f}°'.replace('-', '−'), 42, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part1_topic2_match.gif', 14, 64, dither='none', hold_last=22)

# FIGURE C4_part1_topic2_loop.gif
#        C4.2, "I know this place": loop closure
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py loop
if do('loop'):
    W_, H_ = 1240, 640
    V = View(20, 34, 850)
    fr = []
    st = int(len(Td) * 0.55)
    mid = [F + (X - F) * ease(u) for u in np.linspace(0, 1, 16)]
    G = Grid(0.08)
    [G.add(between(F, i), Sd[i], Ad[i], 3.5) for i in range(st)]

    def draw(G, P, k, pose, true, txt, loop=False):
        c = Cv(W_, H_)
        c.rrect(1, 1, 886, H_ - 2, 18, fill=LT)
        c.rrect(901, 1, 338, H_ - 2, 18, fill=LT)
        a = c.arr()
        V.paste(a, G, unk=BG)
        c = from_arr(a)
        c.line([V(q) for q in P[: k + 1]], SENSE, 4, 0.9)
        [c.circ(*V(q), 5, fill=SENSE) for q in P[: k + 1]]
        if loop:
            c.line([V(P[0]), V(pose)], ACT, 6)
            [c.circ(*V(q), 17, stroke=ACT, w=5) for q in (P[0], pose)]
        bot(c, V, pose, 0.3)
        [c.text(924, 62 + 46 * i, t, 38, INK, True) for i, t in enumerate(txt[0])]
        [c.text(924, 190 + 40 * i, t, 31, INK) for i, t in enumerate(txt[1])]
        e = np.hypot(*(np.array(pose[:2]) - true[:2]))
        c.text(924, 520, 'error of the place', 31, GRY)
        c.text(924, 590, cm(e), 62, ACT if e > 0.4 else GRN, True)
        return c.arr()

    for i in range(st, END + 1):
        k = min(i // 4, n - 1)
        pose = between(F, i)
        G.add(pose, Sd[i], Ad[i], 3.5)
        if i % 2 and i < END:
            continue
        fr.append(draw(G, F, k, pose, Td[i], (['1  Driving'], ['Every scan is fitted', 'to the scan before.', 'The small errors', 'add up.'])))
    k = n - 1
    fr += [draw(G, F, k, F[k], K[k], (['2  A known place'], ['The new scan looks', 'like the first ones.', 'It says: start 0.5 m', 'away. On the map it', 'is 1.7 m away.']), True)] * 26
    for P in mid:
        Gm = dense(P, END + 1)
        fr.append(draw(Gm, P, k, P[k], K[k], (['3  Correcting'], ['Every place of the', 'path moves a little.', 'The walls move', 'with it.']), True))
    fr += [draw(Gm, X, k, X[k], K[k], (['4  Loop closed'], ['The double walls', 'are gone. The error', 'is shared by the', 'whole path.']), True)] * 8
    print('loop: end %.2f m -> %.3f m; typical (root mean square) %.2f -> %.2f m' % (np.hypot(*(F[k] - K[k])[:2]), np.hypot(*(X[k] - K[k])[:2]), ate(F, K, False)[0], ate(X, K, False)[0]))
    write_gif(fr, GIF + 'C4_part1_topic2_loop.gif', 12, 96, dither='none', hold_last=26)

# FIGURE C4_part1_topic2_before_after.png
#        C4.2, "One recognised place repairs the whole map" | also in the book
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py before
if do('before'):
    c = canvas(1240, 510, [(0, 612, 'Before', 'two globes and two walls at the start'), (628, 612, 'After', 'one globe, one wall')])
    a = c.arr()
    V = [View(12 + 628 * i, 104, 588) for i in range(2)]
    [v.paste(a, dense(P, END + 1), unk=BG) for v, P in zip(V, (F, X))]
    c = from_arr(a)
    for v, P in zip(V, (F, X)):
        c.line([v(q) for q in P], SENSE, 4)
        c.circ(*v(P[0]), 9, fill=INK)
        bot(c, v, P[-1], 0.28)
        x, y = v((1.9, 1.6))
        c.circ(x, y, 74, stroke=ACT, w=5)
    save('C4_part1_topic2_before_after.png', c)

# FIGURE C4_part1_topic2_springs.gif
#        C4.2, "Poses and springs" | also in the book
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py springs
if do('springs'):
    seq = [F]
    P = F.copy()
    for q in range(46):
        Y = optimise(P, E, it=1)
        P = P + (Y - P) * (0.045 if q < 16 else 0.10 if q < 30 else 0.25)
        seq.append(P.copy())
    chi = [sum(err(P, e) for e in E) for P in seq]
    print('springs: %d places, %d springs, sum of squares %.0f -> %.1f, largest single stretch at the end %.2f' % (n, len(E), chi[0], chi[-1], max(math.sqrt(err(P, e)) for e in E)))
    V = View(17, 64, 850)
    fr = []
    for q, P in enumerate(seq):
        c = canvas(1240, 620, [(0, 884, 'Each line is a spring between two places', ''), (900, 340, 'Tension', '')])
        for e in E:
            t = min(1, math.sqrt(err(P, e)) / 9)
            c.line([V(P[e[0]]), V(P[e[1]])], tuple(np.array(GRY) * (1 - t) + np.array(ACT) * t), 9 if e[1] - e[0] > 1 else 6)
        for i, p in enumerate(P):
            bot(c, V, p, 0.17, 1, SENSE if i else INK)
        x, y = V(P[0])
        c.text(x - 10, y + 50, 'start: does not move', 31, INK, True)
        c.text(924, 110, 'sum of all springs', 31, GRY)
        c.text(924, 172, f'{chi[q]:,.0f}', 58, ACT if chi[q] > 60 else GRN, True)
        x0, y0, pw, ph = 930, 540, 280, 290
        c.line([(x0, y0 - ph), (x0, y0), (x0 + pw, y0)], LINE, 3)
        f_ = lambda v: y0 - ph * v / chi[0]
        pp = [(x0 + pw * i / len(seq), f_(v)) for i, v in enumerate(chi[: q + 1])]
        c.line(pp, ACT, 5) if len(pp) > 1 else None
        c.circ(*pp[-1], 9, fill=ACT)
        c.text(x0 + pw, y0 + 40, 'steps', 31, GRY, False, 'r')
        fr.append(c.arr())
    write_gif([fr[0]] * 10 + fr, GIF + 'C4_part1_topic2_springs.gif', 10, 64, dither='none', hold_last=22)

# FIGURE C4_part1_topic2_wrong_loop.png
#        C4.2, "One wrong loop ruins the map" | also in the book
#        only this one: python3 C4/C4_part1_animations_mapping_and_loop_closure.py wrong
if do('wrong'):
    Yb = optimise(F, E + [WRONG], it=40)
    c = canvas(1240, 510, [(0, 612, 'Only the right loop', 'the path meets its own start'), (628, 612, 'And one wrong loop', 'the two marked places are 6.4 m apart')])
    a = c.arr()
    V = [View(12 + 628 * i, 104, 588) for i in range(2)]
    [v.paste(a, dense(P, END + 1), unk=BG) for v, P in zip(V, (X, Yb))]
    c = from_arr(a)
    for v, P in zip(V, (X, Yb)):
        c.line([v(q) for q in P], SENSE, 5)
        c.line([v(P[7]), v(P[27])], ACT, 6 if P is Yb else 4, 1, None if P is Yb else [3, 12])
        [c.circ(*v(P[i]), 15, stroke=ACT, w=6) for i in (7, 27)]
    x, y = V[0]((8.0, 5.0))
    print(
        'wrong loop: the places are %.1f m apart, typical error %.2f -> %.2f m; stretch of the wrong spring in the good map %.0f, largest of the others %.1f'
        % (np.hypot(*(K[7] - K[27])[:2]), ate(X, K, False)[0], ate(Yb, K, False)[0], math.sqrt(err(X, WRONG)), max(math.sqrt(err(X, e)) for e in E))
    )
    save('C4_part1_topic2_wrong_loop.png', c)
