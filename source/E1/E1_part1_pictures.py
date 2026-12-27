import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part1_animations_2d.py')).read().split('# ------------------------------------------------------------ film or flock')[0])
import cv2

AS = ROOT + '/pictures/'


def sv(c, n):
    cv2.imwrite(AS + n, cv2.cvtColor(c.arr(), cv2.COLOR_RGB2BGR))


def bird(c, x, y, a, r, col):
    dart(c, x, y, a, r, col)


# FIGURE E1_part1_slide16_topic2_rules.png
#        E1, part 1, slide 16 "Three rules are enough" | topic E1.2 Swarms | book: Figure 34.5 (page 519)
#        only this one: python3 E1/E1_part1_pictures.py rules
if do('rules'):
    H = 560
    c = Cv(2140, H)
    g = np.random.default_rng(3)
    me = INK
    for q in range(3):
        x0 = q * 728
        c.rrect(x0 + 1, 1, 682, H - 2, 20, fill=LT)
        o = (x0 + 342, H / 2 + 0)
        nb = [
            [(-78, -52, -0.1), (66, -74, 0.3), (-2, -112, -0.2), (-190, 120, 0.1), (215, 60, 0)],
            [(-150, -110, -0.62), (120, -140, -0.45), (170, 60, -0.7), (-60, 150, -0.52), (-210, 60, -0.6)],
            [(80, -150, -0.2), (205, -10, 0.1), (172, -136, -0.1), (112, 88, 0.0), (208, 100, 0.1)],
        ][q]
        c.circ(*o, 250, stroke=GRY, w=3, a=0.55) if q != 0 else c.circ(*o, 135, stroke=GRY, w=3, a=0.55)
        P = [(o[0] + a, o[1] + b, t) for a, b, t in nb]
        a0 = [0, 0.55, 0.9][q]
        if q == 0:
            v = np.zeros(2)
            for X, Y, t in P[:3]:
                d = np.array([o[0] - X, o[1] - Y])
                L = np.linalg.norm(d)
                v += d / L * (135 - L)
                c.line([(X, Y), o], ACT, 3, 0.6, dash=[6, 9])
            v = v / np.linalg.norm(v) * 165
            col = ACT
        elif q == 1:
            m = np.mean([[c_(t), s_(t)] for _, _, t in P], 0)
            v = m / np.linalg.norm(m) * 185
            col = THINK
            [c.arrow(X, Y, X + 78 * c_(t), Y + 78 * s_(t), THINK, 4, 14) for X, Y, t in P]
        else:
            m = np.mean([[X, Y] for X, Y, _ in P], 0)
            [c.line([(X, Y), m], SENSE, 3, 0.6, dash=[6, 9]) for X, Y, _ in P]
            cross(c, *m, 13, SENSE, 7)
            v = (m - np.array(o)) * 0.72
            col = SENSE
        for X, Y, t in P:
            bird(c, X, Y, t, 25, (0.45, 0.52, 0.58))
        c.arrow(o[0], o[1], o[0] + v[0], o[1] + v[1], col, 11, 34)
        bird(c, *o, a0, 33, me)
    sv(c, 'E1_part1_slide16_topic2_rules.png')

# FIGURE E1_part1_slide32_topic5_clique.png
#        E1, part 1, slide 32 "Do not believe one single match" | topic E1.5 One map for all | book: Figure 34.13 (page 525)
#        only this one: python3 E1/E1_part1_pictures.py clique
if do('clique'):  # five suggested matches between two maps: three agree with each other
    H = 760
    c = Cv(1240, H)
    L = [(150, 150), (390, 120), (300, 330), (130, 470), (440, 520)]
    R = [(840, 190), (1080, 160), (990, 370), (1090, 560), (800, 640)]
    panel(c, 0, 560, H, 'Map of robot A')
    panel(c, 680, 560, H, 'Map of robot B')
    ok = [1, 1, 1, 0, 0]
    for i, (a, b) in enumerate(zip(L, R)):
        a = (a[0], a[1] + 60)
        b = (b[0], b[1] + 0 + (60 if 1 else 0))
        col = GRN if ok[i] else ACT
        c.line([a, b], col, 6 if ok[i] else 4, 0.9, dash=None if ok[i] else [14, 10])
    T = [(L[i][0], L[i][1] + 60) for i in range(3)]
    U = [(R[i][0], R[i][1] + 60) for i in range(3)]
    poly(c, T, GRN, 0.16)
    poly(c, U, GRN, 0.16)
    for i, (a, b) in enumerate(zip(L, R)):
        for p in (a, b):
            q = (p[0], p[1] + 60)
            c.circ(*q, 30, fill=GRN if ok[i] else ACT)
            c.text(q[0], q[1] + 11, '12345'[i], 33, WHITE, True, 'c')
    D = lambda P, i, j: math.dist(P[i], P[j]) / 40
    print([(i + 1, j + 1, round(D(L, i, j), 1), round(D(R, i, j), 1)) for i in range(5) for j in range(i)])
    sv(c, 'E1_part1_slide32_topic5_clique.png')

# FIGURE E1_part1_opening_team.png
#        E1, part 1, "The team of today" | Opening | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py team
#        Start positions, bales, line and radio range are those of the exercise E1_1_flock_with_bad_radio
if do('team'):
    import re

    H, S = 700, 74.0
    c = Cv(1240, H)
    fx, fy = lambda x: 620 + x * S + 26, lambda y: 300 - y * S
    c.rrect(0, 0, 1240, H, 18, fill=LT)
    c.rrect(fx(-7.7), fy(3.6), 15.4 * S, 7.2 * S, 10, fill=(0.86, 0.92, 0.78))
    c.line([(fx(6), fy(3.55)), (fx(6), fy(-3.55))], AMB, 9)
    for bx, by, br in ((-1.6, 0.35, 0.6), (1.9, -1.1, 0.5), (2.2, 1.7, 0.5)):
        c.circ(fx(bx), fy(by), br * S, fill=(0.80, 0.64, 0.30))
        c.circ(fx(bx), fy(by), br * S * 0.7, fill=(0.88, 0.74, 0.42))
    w = open(ROOT + '/webots_exercises/E1_1_flock_with_bad_radio/worlds/flock_with_bad_radio.wbt').read()
    P = [tuple(map(float, m.split()[:2])) for m in re.findall(r'DEF R\d Robot \{\s*translation ([-\d. ]+)', w)]
    me = max(range(10), key=lambda i: P[i][0])
    c.circ(fx(P[me][0]), fy(P[me][1]), 2.5 * S, fill=THINK, a=0.10)
    c.circ(fx(P[me][0]), fy(P[me][1]), 2.5 * S, stroke=THINK, w=3)
    for i in range(10):
        if i != me and math.dist(P[i], P[me]) <= 2.5:
            c.line([(fx(P[me][0]), fy(P[me][1])), (fx(P[i][0]), fy(P[i][1]))], THINK, 3, 0.6)
    for i, (x, y) in enumerate(P):
        dart(c, fx(x), fy(y), 0, 19, ACT if i < 3 else SENSE)
    x0, y0 = fx(P[me][0]), fy(P[me][1])
    c.arrow(x0, y0, x0 + 2.5 * S * c_(0.9), y0 - 2.5 * S * s_(0.9), THINK, 4, 16)
    c.text(x0 + 2.5 * S * c_(0.9) + 12, y0 - 2.5 * S * s_(0.9) + 2, 'radio: 2.5 m', 32, THINK, True)
    c.text(fx(6) - 16, fy(-3.2), 'goal line', 32, (0.62, 0.42, 0.05), True, 'r')
    c.text(fx(-0.75), fy(0.95), 'bale of straw', 30, INK)
    xm = sum(p[0] for p in P) / 10  # the middle of the group: 11.7 m before the line, "12 metres" in the lecture
    c.arrow(fx(xm), H - 86, fx(6), H - 86, GRY, 3, 14)
    c.arrow(fx(6), H - 86, fx(xm), H - 86, GRY, 3, 14)
    c.text((fx(xm) + fx(6)) / 2, H - 96, '12 m from the middle of the group to the line', 30, GRY, al='c')
    dart(c, 60, H - 36, 0, 17, ACT)
    c.text(92, H - 25, 'guide: knows that the goal is in the east', 31, INK)
    dart(c, 712, H - 36, 0, 17, SENSE)
    c.text(744, H - 25, 'knows only its neighbours', 31, INK)
    sv(c, 'E1_part1_opening_team.png')

# FIGURE E1_part1_topic1_pieces.png
#        E1, part 1, "How far must the radio reach?" | topic E1.1 With or without a boss | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py pieces
if do('pieces'):

    def parts(P, r):
        D = np.linalg.norm(P[:, None] - P[None], axis=2)
        lab, k = -np.ones(len(P), int), 0
        for i in range(len(P)):
            if lab[i] < 0:
                todo, lab[i] = [i], k
                while todo:
                    u = todo.pop()
                    for v in np.where((D[u] < r) & (lab < 0))[0]:
                        lab[v] = k
                        todo.append(v)
                k += 1
        return lab, k, D

    for seed in range(4000):  # a typical field: 5 pieces, then 2, then 1
        P = np.random.default_rng(seed).random((20, 2)) * 9.4 + 0.3
        if [parts(P, r)[1] for r in (2, 3, 4)] == [6, 2, 1] and np.bincount(parts(P, 3)[0]).min() >= 6:
            break
    print('pieces: field', seed)
    H, S = 475, 38.0
    c = Cv(1240, H)
    cols = [SENSE, ACT, THINK, AMB, GRN, (0.35, 0.55, 0.85), (0.75, 0.35, 0.60)]
    for q, r in enumerate((2, 3, 4)):
        x0 = 420 * q
        lab, k, D = parts(P, r)
        panel(c, x0, 400, H, f'Range {r} m')
        c.text(x0 + 376, 46, f'{k} pieces' if k > 1 else 'one piece', 33, ACT if k > 1 else GRN, True, 'r')
        Q = [(x0 + 10 + x * S, 78 + (10 - y) * S) for x, y in P]
        [c.line([Q[i], Q[j]], cols[lab[i]] if k > 1 else GRN, 3, 0.55) for i in range(20) for j in range(i) if D[i, j] < r]
        for i, z in enumerate(Q):
            c.circ(*z, 12, fill=cols[lab[i]] if k > 1 else GRN)
            c.circ(*z, 4.5, fill=WHITE)
    sv(c, 'E1_part1_topic1_pieces.png')

# FIGURE E1_part1_topic5_angle.png
#        E1, part 1, "A small error in the angle grows with the distance" | topic E1.5 One map for all | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py angle
if do('angle'):  # the angle is drawn four times too large, and the picture says so
    H = 520
    c = Cv(1240, H)
    c.rrect(0, 0, 1240, H, 18, fill=LT)
    o, L, a = (120, 170), 930, math.radians(8)
    for t, col, dash in ((0, SENSE, None), (a, ACT, [14, 10])):
        e = (o[0] + L * c_(t), o[1] + L * s_(t))
        c.line([o, e], col, 6, dash=dash)
        c.c.save()
        c.c.translate(*e)
        c.c.rotate(t)
        c.rrect(0, -48, 130, 96, 6, fill=WHITE, stroke=col, lw=6)
        c.c.restore()
    c.circ(*o, 24, fill=INK)
    c.circ(*o, 9, fill=WHITE)
    c.text(o[0] - 10, o[1] + 62, 'the robots meet here', 32, INK, True)
    c.text(o[0] + 300, o[1] - 24, 'where the room is', 32, SENSE, True)
    c.text(o[0] + 330, o[1] + 132, 'where the map shows it', 32, ACT, True)
    arc(c, o, 330, 0, -a, INK, 5)
    c.text(o[0] + 344, o[1] + 32, '2°', 34, INK, True)
    x = o[0] + L - 34
    c.arrow(x, o[1] + 8, x, o[1] + L * s_(a) - 16, INK, 4, 14)
    c.arrow(x, o[1] + L * s_(a) - 16, x, o[1] + 8, INK, 4, 14)
    c.text(x - 16, o[1] + 72, '1.05 m', 36, INK, True, 'r')
    c.arrow(o[0], 402, o[0] + L, 402, GRY, 3, 14)
    c.arrow(o[0] + L, 402, o[0], 402, GRY, 3, 14)
    c.text(o[0] + L / 2, 390, '30 m', 34, GRY, True, 'c')
    c.text(620, 486, '30 m × sin 2° = 1.05 m        (the angle is drawn four times too large)', 31, INK, al='c')
    sv(c, 'E1_part1_topic5_angle.png')

# FIGURE E1_part1_G2_nets.png
#        E1, part 1, Go deeper E1.G2 | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py nets
if do('nets'):
    H = 560
    c = Cv(1240, H)
    panel(c, 0, 600, H, 'Who hears whom? One-way links')
    panel(c, 640, 600, H, 'Pairs that change in every round')
    Q = [(300, 150), (480, 310), (300, 470), (120, 310)]
    # J['directed'] of E1_part1_numbers.py: 1 hears 4, 2 hears 1 and 3, 3 hears 2, 4 hears 3
    for i, j in ((3, 0), (0, 1), (2, 1), (1, 2), (2, 3)):
        a, b = np.array(Q[i]), np.array(Q[j])
        u = (b - a) / np.linalg.norm(b - a)
        s = np.array([-u[1], u[0]]) * (14 if (i, j) in ((2, 1), (1, 2)) else 0)
        c.arrow(*(a + u * 48 + s), *(b - u * 50 + s), INK, 5, 20)
    for i, (z, v, wt) in enumerate(zip(Q, (10, 20, 30, 40), ('0.2', '0.2', '0.4', '0.2'))):
        c.circ(*z, 44, fill=ACT if i == 2 else SENSE)
        c.text(z[0], z[1] + 12, str(v), 36, WHITE, True, 'c')
        side = i in (1, 3)
        c.text(z[0] + (0 if side else 58), z[1] + ((86 if i == 3 else -62) if side else 12), 'weight ' + wt, 30, ACT if i == 2 else GRY, i == 2, 'c' if side else 'l')
    for q, (x0, t1) in enumerate(((790, 'round 1, 3, 5 ...'), (1090, 'round 2, 4, 6 ...'))):
        P = [(x0 + 112 * s_(2 * pi * i / 10), 300 - 112 * c_(2 * pi * i / 10)) for i in range(10)]
        [c.line([P[(i + q) % 10], P[(i + q + 1) % 10]], THINK, 8) for i in range(0, 10, 2)]
        [(c.circ(*p, 17, fill=INK), c.circ(*p, 6, fill=WHITE)) for p in P]
        c.text(x0, 478, t1, 30, INK, True, 'c')
    c.text(940, 526, 'never in one piece, still one value after 19 rounds', 27, GRY, al='c')
    sv(c, 'E1_part1_G2_nets.png')

# FIGURE E1_part1_G6_fold.png
#        E1, part 1, Go deeper E1.G6 | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py fold
if do('fold'):  # the same distances, another shape
    H = 450
    c = Cv(1240, H)
    A, B, D_ = (0, 0), (4, 0), (1.2, 2.6)
    E = (3.4, 2.2)
    # E is connected to B and D only: its mirror image across the line B-D has the same two distances
    b, d, e = map(np.array, (B, D_, E))
    u = (d - b) / np.linalg.norm(d - b)
    E2 = 2 * (b + u * ((e - b) @ u)) - e
    X = 2 * np.array(A) + 0
    for q, (t1, last, links) in enumerate((('Four links: it can bend', None, ((0, 1), (1, 3), (3, 2), (2, 0))), ('Five links: two mirror shapes', None, ((0, 1), (1, 3), (3, 2), (2, 0), (1, 2))), ('Six links: one shape', None, ((0, 1), (1, 3), (3, 2), (2, 0), (1, 2), (0, 3))))):
        x0 = 420 * q
        panel(c, x0, 400, H, t1, sz=30)
        f = lambda p: (x0 + 40 + p[0] * 72, 400 - p[1] * 92)
        P = [A, B, D_, E]
        if q == 0:  # another shape with the same four lengths
            l = [math.dist(P[i], P[j]) for i, j in links]
            th = math.atan2(D_[1], D_[0]) - 0.62
            d2 = (l[3] * c_(th), l[3] * s_(th))
            m = math.dist(B, d2)
            al = math.acos((l[1] ** 2 + m**2 - l[2] ** 2) / (2 * l[1] * m))
            an = math.atan2(d2[1] - B[1], d2[0] - B[0]) - al
            e2 = (B[0] + l[1] * c_(an), B[1] + l[1] * s_(an))
            G = [A, B, d2, e2]
            print('fold', [round(math.dist(G[i], G[j]) - v, 9) for (i, j), v in zip(links, l)])
        elif q == 1:
            G = [A, B, D_, tuple(E2)]
        else:
            G = None
        if G:
            [c.line([f(G[i]), f(G[j])], ACT, 5, 0.6, dash=[12, 9]) for i, j in links]
            [c.circ(*f(p), 13, fill=ACT) for p in G]
        [c.line([f(P[i]), f(P[j])], SENSE, 7) for i, j in links]
        [(c.circ(*f(p), 18, fill=SENSE), c.circ(*f(p), 6, fill=WHITE)) for p in P]
    sv(c, 'E1_part1_G6_fold.png')

# FIGURE E1_part1_G8_ellipses.png
#        E1, part 1, Go deeper E1.G8 | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py ellipses
if do('ellipses'):
    J = json.load(open(ROOT + '/E1/E1_part1_numbers.json'))['ci']
    H, S = 625, 128.0
    c = Cv(1240, H)
    c.rrect(0, 0, 1240, H, 18, fill=LT)

    def ell(M, col, w, dash=None, fill=False):
        L, V = np.linalg.eigh(np.array(M))
        q = [V @ (np.sqrt(L) * [c_(t), s_(t)]) for t in np.linspace(0, 2 * pi, 121)]
        p = [(420 + z[0] * S * 1.18, 292 - z[1] * S * 1.18) for z in q]
        poly(c, p, col, 0.16) if fill else None
        c.line(p, col, w, dash=dash)

    ell(J['Pa'], SENSE, 5)
    ell(J['Pb'], THINK, 5)
    ell(J['naive'], ACT, 6, fill=True)
    ell(J['C'], GRN, 7)
    for i, (t, col, s) in enumerate((('Robot A', SENSE, 4.50), ('Robot B', THINK, 3.70), ('Covariance intersection', GRN, sum(J['C'][k][k] for k in (0, 1))), ('Both, as if independent', ACT, sum(J['naive'][k][k] for k in (0, 1))))):
        y = 168 + i * 104
        c.line([(856, y - 10), (906, y - 10)], col, 9)
        c.text(922, y, t, 31, INK, True)
        c.text(922, y + 38, f'sum of variances {s:.1f} m²', 28, GRY)
    c.text(420, 604, 'one standard deviation in each direction', 28, GRY, al='c')
    sv(c, 'E1_part1_G8_ellipses.png')

# FIGURE E1_part1_G10_partners.png
#        E1, part 1, Go deeper E1.G10 | also a picture in the book
#        only this one: python3 E1/E1_part1_pictures.py partners
if do('partners'):  # every A with every B of 200 trainings (E1_part1_corridor_learning.py)
    import E1_part1_corridor_learning as marl

    T = [marl.train(s, 3000, marl.NX, marl.REWARD) for s in range(200)]
    who = [marl.gives_way(marl.meet(a, b)[3]) for a, b, _ in T]
    order = sorted(range(200), key=lambda i: who[i])
    na = who.count('A')
    H, z = 640, 2.6
    c = Cv(1240, H)
    c.rrect(0, 0, 1240, H, 18, fill=LT)
    x0, y0 = 190, 70
    n = [0, 0, 0, 0]
    for r, i in enumerate(order):
        for k, j in enumerate(order):
            ok = marl.meet(T[i][0], T[j][1])[0]
            c.c.rectangle(x0 + k * z, y0 + r * z, z + 0.4, z + 0.4)
            c.col(SENSE if ok else ACT)
            c.c.fill()
            if i != j:
                n[2 * (who[i] != who[j]) + (not ok)] += 1
    print('partners: same custom, works / fails', n[:2], ' other custom', n[2:], ' A gives way', na)
    c.line([(x0 + na * z, y0), (x0 + na * z, y0 + 200 * z)], WHITE, 4)
    c.line([(x0, y0 + na * z), (x0 + 200 * z, y0 + na * z)], WHITE, 4)
    c.text(x0 + na * z / 2, 52, 'A gives way', 29, INK, al='c')
    c.text(x0 + (100 + na / 2) * z, 52, 'B gives way', 29, INK, al='c')
    c.text(x0 + 100 * z, H - 16, 'robot B comes from training 1 to 200', 29, GRY, al='c')
    [c.text(x0 - 14, y0 + v * z + 10, t, 29, INK, al='r') for v, t in ((na / 2, 'A gives way'), (100 + na / 2, 'B gives way'))]
    for i, (t, sub, col) in enumerate((('both arrive', '', SENSE), ('they block each other', '', ACT))):
        c.rrect(780, 210 + i * 70, 40, 40, 6, fill=col)
        c.text(838, 241 + i * 70, t, 32, INK, True)
    c.text(780, 400, 'Same custom: %d%% work' % round(100 * n[0] / sum(n[:2])), 32, INK)
    c.text(780, 446, 'Other custom: %d%% work' % round(100 * n[2] / sum(n[2:])), 32, INK)
    c.text(780, 512, 'Diagonal: partners from', 28, GRY)
    c.text(780, 546, 'the same training', 28, GRY)
    sv(c, 'E1_part1_G10_partners.png')
