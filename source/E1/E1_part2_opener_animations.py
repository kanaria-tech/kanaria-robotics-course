import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(
    open((ROOT + '/E1/E1_part2_animations_traffic_and_lifting.py'))
    .read()
    .split('# ------------------------------------------------------------ three halls')[0]
)
S = 760
MUT = (0.36, 0.45, 0.53)
DW = (0.80, 0.86, 0.90)
TEAL = (0.35, 0.85, 0.82)
GOLD = (1, 0.86, 0.55)
COR = (1, 0.55, 0.40)
VIO = (0.68, 0.60, 1.0)


def glow(c, x, y, r, col, k=3):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=0.13) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


# FIGURE E1_part2_slide04_topic3_opener.gif
#        E1, part 2, slide 4 "Who does which job?" | topic E1.3 Who does what?
#        only this one: python3 E1/E1_part2_opener_animations.py p1
if do('p1'):  # robots around, parcels in the middle; the bids fly in, the best set of lines stays
    g = np.random.default_rng(9)
    n = 7
    while True:
        b = g.random((n, 2)) * [430, 430] + [165, 165]
        if (np.linalg.norm(b[:, None] - b[None], axis=2) + np.eye(n) * 999).min() > 118:
            break
    a = np.array([[S / 2 + 318 * c_(2 * pi * i / n + 0.35), S / 2 + 318 * s_(2 * pi * i / n + 0.35)] for i in range(n)])
    D = np.linalg.norm(a[:, None] - b[None], axis=2)
    r, cc = lsa(D**1.3)
    cols = [TEAL, COR, VIO, (1, 0.78, 0.35), (0.45, 0.75, 1), (0.55, 0.9, 0.5), (1, 0.6, 0.8)]
    N = 96
    fr = []
    for k in range(N):
        c = Cv(S, S, DK)
        t = k / N
        bids = ease(t / 0.12) * (1 - ease((t - 0.42) / 0.12))
        win = ease((t - 0.42) / 0.12) * (1 - ease((t - 0.88) / 0.1))
        go = ease((t - 0.58) / 0.26)
        for i in range(n):
            for j in range(n):
                if bids > 0.02:
                    c.line([tuple(a[i]), tuple(b[j])], cols[i], 2.5, 0.35 * bids)
                if bids > 0.5:
                    u = (t * 6 + i * 0.13 + j * 0.29) % 1
                    c.circ(*(a[i] + (b[j] - a[i]) * u), 4, fill=cols[i], a=0.8)
            if win > 0.02:
                c.line([tuple(a[i]), tuple(b[cc[i]])], cols[i], 8, 0.9 * win)
        for j in range(n):
            crate(c, *b[j], 25)
        for i in range(n):
            p = a[i] + (b[cc[i]] - a[i]) * go * (0.72) * (1 if t < 0.88 else 1 - ease((t - 0.88) / 0.1))
            d = b[cc[i]] - a[i]
            c.bot(*p, math.atan2(d[1], d[0]), 31, body=cols[i], eye=DK)
        fr.append(c.arr())
    k0 = 52
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_slide04_topic3_opener.gif', 14, 128, dither='none')

# FIGURE E1_part2_slide13_topic4_opener.gif
#        E1, part 2, slide 13 "How do they pass each other?" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_opener_animations.py p2
if do('p2'):  # the booked hall of the exercise at night: 14 robots leave light behind
    f = T.Fleet(14, 'nearest', 'booked', False, 4)
    for _ in range(40):
        f.give_jobs(near)
        f.move()
    tr = [[r.cell for r in f.robots]]
    ld = [[r.loaded for r in f.robots]]
    for _ in range(46):
        f.give_jobs(near)
        f.move()
        tr.append([r.cell for r in f.robots])
        ld.append([r.loaded for r in f.robots])
    s = 51
    x0, y0 = 48, 74
    XY = lambda q: (x0 + q[0] * s, y0 + (12 - q[1]) * s)
    fr = []
    V = 3
    cols = [TEAL, COR, VIO, (1, 0.78, 0.35)]
    for k in range(10, 45):
        for v in range(V):
            c = Cv(S, S, DK)
            for q in T.ROAD:
                X, Y = XY(q)
                c.rrect(X - s / 2, Y - s / 2, s + 0.5, s + 0.5, 0, fill=(0.17, 0.235, 0.29))
            for xs in ((2, 3), (5, 6), (8, 9), (11, 12)):
                for ys in ((2, 5), (7, 10)):
                    X, Y = XY((xs[0], ys[1]))
                    c.rrect(X - s * 0.42, Y - s * 0.42, 1.84 * s, 3.84 * s, 5, fill=(0.24, 0.33, 0.44))
            for i in range(14):
                col = cols[i % 4]
                pts = [XY(tr[j][i]) for j in range(k - 7, k + 1)]
                e = XY(tr[k + 1][i])
                u = (v + 1) / V
                e = (pts[-1][0] + (e[0] - pts[-1][0]) * u, pts[-1][1] + (e[1] - pts[-1][1]) * u)
                pts.append(e)
                for m, (a, b) in enumerate(zip(pts, pts[1:])):
                    if a != b:
                        c.line([a, b], col, 9, 0.05 + 0.8 * ((m + 1) / len(pts)) ** 2)
                glow(c, *e, 12, (1, 0.92, 0.75) if ld[k][i] else col, 2)
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide13_topic4_opener.gif', 14, 96, dither='none')

# FIGURE E1_part2_slide24_topic6_opener.gif
#        E1, part 2, slide 24 "Who speaks with the lift?" | topic E1.6 Fleet management
#        only this one: python3 E1/E1_part2_opener_animations.py p3
if do('p3'):  # a building, one lift, robots of three makers ask one coordinator
    N = 100
    fr = []
    Y = [610, 460, 310, 160]
    LX = 380
    cols = [TEAL, COR, VIO]
    plan_ = [(0, 2, -1, 0), (2, 1, 1, 1), (1, 3, -1, 2), (3, 0, 1, 0)]
    for k in range(N):
        c = Cv(S, S, DK)
        t = k / N * 4
        j = int(t)
        u = t - j
        a, b, sd, cl = plan_[j]
        for i, y in enumerate(Y):
            c.line([(60, y + 40), (LX - 56, y + 40)], MUT, 7)
            c.line([(LX + 56, y + 40), (700, y + 40)], MUT, 7)
        c.line([(60, 670), (60, 84), (700, 84), (700, 670)], MUT, 7)
        c.rrect(LX - 52, 96, 104, 560, 8, fill=(0.18, 0.25, 0.31))
        prev = Y[plan_[j - 1][1]]
        cy = prev + (Y[a] - prev) * ease(u / 0.22) if u < 0.22 else Y[a] if u < 0.45 else Y[a] + (Y[b] - Y[a]) * ease((u - 0.45) / 0.28) if u < 0.73 else Y[b]
        op = 0.22 < u < 0.45 or u > 0.73
        c.rrect(LX - 46, cy - 50, 92, 92, 8, fill=(1, 0.86, 0.55) if op else AMB, a=0.95)
        for m, (a2, b2, s2, c2) in enumerate(plan_):  # waiting robots
            if m == j:
                if u < 0.45:
                    x = LX + s2 * (150 - 150 * ease((u - 0.24) / 0.2))
                    y = Y[a2]
                elif u < 0.73:
                    x = LX
                    y = cy
                else:
                    x = LX - s2 * 330 * ease((u - 0.75) / 0.25)
                    y = Y[b2]
            else:
                w = (m - j) % 4
                x = LX + s2 * (150 if w == 1 else 230 if w == 2 else 300)
                y = Y[a2]
                if w == 1:
                    x = LX + s2 * (230 - 80 * ease(u))
                if w == 2:
                    x = LX + s2 * (300 - 70 * ease(u))
                if w == 3:
                    if u < 0.3:
                        continue
                    x = LX + s2 * (330 - 30 * ease(u))
            c.rrect(x - 31, y - 14, 62, 42, 10, fill=cols[c2])
            [c.circ(x + e, y + 32, 9, fill=DW) for e in (-17, 17)]
            if m == j or (m - j) % 4 == 1:
                q = (t * 3 + m * 0.4) % 1
                c.line([(x, y - 18), (LX, 54)], GOLD, 2.5, 0.35)
                c.circ(x + (LX - x) * q, y - 18 + (54 - y + 18) * q, 6, fill=GOLD)
        glow(c, LX, 54, 22, GOLD, 2)
        fr.append(c.arr())
    k0 = 56
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_slide24_topic6_opener.gif', 13, 96, dither='none')
