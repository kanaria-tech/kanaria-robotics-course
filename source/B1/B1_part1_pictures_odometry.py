"""New pictures of B1, part 1, topic B1.2 and Go deeper B1.G4, B1.G5.

    .venv/bin/python B1/B1_part1_pictures_odometry.py [counts step triangle positions ellipses clusters]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part1_odometry_simulation import B, SIGMA, cloud, covariance, loop, ROOM, square, two_positions, umbmark, jump

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SOFT = (0.62, 0.83, 0.70)
PALE = (0.70, 0.80, 0.82)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name)


def both(c, p, q, col, w=4, hd=20):
    c.arrow(*p, *q, col, w, hd)
    c.arrow(*q, *p, col, w, hd)


# FIGURE B1_part1_topic2_counts.png | slide "Count the turns of the wheel" | B1.2
if do('counts'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    turn = 2 * pi * 33  # mm
    k = 5.0
    y = 400
    r = 33 * k * 0.8
    x0, x1 = 170, 170 + turn * k * 0.8
    c.line([(60, y), (1180, y)], INK, 5)
    c.line([(x0, y), (x1, y)], ACT, 14)
    for x, a, al in ((x0, 0, 1), (x1, 0, 1)):
        c.circ(x, y - r, r, fill=WHITE, stroke=INK, w=16)
        c.circ(x, y - r, r * 0.72, stroke=GRY, w=3)
        for j in range(24):
            t = 2 * pi * j / 24
            c.line([(x + r * 0.62 * c_(t), y - r + r * 0.62 * s_(t)), (x + r * 0.72 * c_(t), y - r + r * 0.72 * s_(t))], GRY, 3)
        c.circ(x, y - r, 9, fill=INK)
        c.arrow(x, y - r, x, y - 14, ACT, 7, 24)
    arc(c, ((x0 + x1) / 2, y - r), 62, pi * 0.9, pi * 0.1, SENSE, 7)
    q = ((x0 + x1) / 2 + 62 * c_(pi * 0.1), y - r - 62 * s_(pi * 0.1))
    c.arrow(q[0] - 8, q[1] - 22, q[0] + 3, q[1] + 8, SENSE, 7, 24)
    c.text((x0 + x1) / 2, y - r + 10, 'one turn', 34, SENSE, True, 'c')
    c.text((x0 + x1) / 2, y - r + 48, '4,096 counts', 34, SENSE, True, 'c')
    both(c, (x0, y + 46), (x1, y + 46), ACT)
    c.text((x0 + x1) / 2, y + 92, 'one turn of the wheel: 207 mm of floor', 36, ACT, True, 'c')
    c.text(W / 2, 580, '1,000 counts = 1,000 / 4,096 of a turn = 51 mm', 38, INK, True, 'c')
    c.text(W / 2, 48, 'Wheel with a radius of 33 mm', 34, INK, True, 'c')
    save(c, 'B1_part1_topic2_counts.png')

# FIGURE B1_part1_topic2_step.png | slide "From two wheels to one step of the robot" | B1.2
if do('step'):
    W, H = 1240, 680
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    # to scale, except that the step is drawn three times as long and as strong as in the example (said on the picture)
    sc, b = 1500.0, 0.16
    m = 3.0
    dl, dr = 0.0506 * m, 0.0607 * m
    d, w = (dl + dr) / 2, (dr - dl) / b
    o = (330, 330)
    rad = d / w
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    end = (d * c_(w / 2), d * s_(w / 2))
    for y, col in ((b / 2, SENSE), (-b / 2, ACT)):
        r = rad - y
        c.line([X((r * s_(w * j / 20), rad - r * c_(w * j / 20))) for j in range(21)], col, 7)
    k = sc * b / 88
    with At(c, X((0, 0)), 0, k):
        c.rrect(-44, -34, 82, 68, 20, stroke=PALE, lw=3, fill=(0.88, 0.93, 0.94))
        for y in (44, -44):
            c.rrect(-23, -y - 9, 46, 18, 5, fill=(0.62, 0.68, 0.73))
    with At(c, X(end), w, k):
        c.rrect(-44, -34, 82, 68, 20, fill=SENSE, a=0.92)
        for y in (44, -44):
            c.rrect(-23, -y - 9, 46, 18, 5, fill=INK)
        c.circ(26, 0, 9, fill=AMB)
    c.arrow(*X((0, 0)), *X(end), INK, 8, 28)
    e = X(end)
    c.line([e, (e[0] + 330, e[1])], GRY, 4, 1, [10, 10])
    c.line([e, (e[0] + 330 * c_(w), e[1] - 330 * s_(w))], THINK, 5)
    arc(c, e, 290, 0, w, THINK, 6)
    c.text(e[0] + 345, e[1] - 20, 'turn 3.6°', 38, THINK, True)
    c.text(e[0] + 345, e[1] + 24, '(60.7 − 50.6) / 160', 32, GRY)
    c.text(o[0] + 60, X((0, b / 2))[1] - 72, 'left wheel 50.6 mm', 36, SENSE, True)
    c.text(o[0] + 60, X((0, -b / 2))[1] + 74, 'right wheel 60.7 mm', 36, ACT, True)
    c.text(28, 618, 'way of the middle: (50.6 + 60.7) / 2 = 55.7 mm', 36, INK, True)
    c.text(28, 656, 'The step is drawn three times as large as it is.', 30, GRY)
    c.text(o[0] - 150, o[1] + 12, 'before', 34, GRY, False, 'r')
    c.text(e[0] + 345, e[1] + 90, 'after', 34, SENSE, True)
    save(c, 'B1_part1_topic2_step.png')

# FIGURE B1_part1_topic2_small_turn.png | slide "A small turn becomes a large distance" | B1.2
if do('triangle'):
    W, H = 1240, 480
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    x0, y0, sc = 90, 350, 100.0
    X = lambda x, y: (x0 + x * sc, y0 - y * sc)
    t = math.radians(12)  # drawn six times as large
    c.line([X(0, 0), X(10.4, 0)], SOFT, 12)
    c.line([X(0, 0), X(10, 10 * math.tan(t))], ACT, 7)
    for x in (2.5, 5, 7.5, 10):
        c.line([X(x, 0), X(x, x * math.tan(t))], ACT, 3, 1, [8, 9])
        c.text(X(x, 0)[0], y0 + 46, f'{x:g} m', 32, GRY, False, 'c')
        c.text(X(x, 0)[0] - (14 if x < 10 else 60), X(x, x * math.tan(t))[1] - (22 if x < 10 else 18), f'{100 * x * math.radians(2):.0f} cm', 36, ACT, True, 'c' if x < 10 else 'r')
    diffbot(c, X(0, 0), 0, 0, 0, 0.7, body=PALE)
    diffbot(c, X(10, 10 * math.tan(t)), t, 0, 0, 0.7, body=ACT)
    c.text(28, 48, 'The direction is wrong by 2 degrees', 36, INK, True)
    c.text(28, 456, 'green: the planned line. The angle is drawn six times as large as it is.', 30, GRY)
    save(c, 'B1_part1_topic2_small_turn.png')

# FIGURE B1_part1_topic2_two_positions.gif | slides "A corrected position jumps", "Two positions: odom and map" | B1.2
if do('positions'):
    W, H = 1240, 640
    t, od, mp, mk = two_positions(every=4.0, seed=13, size=1.003)
    way = loop(ROOM)
    allp = np.vstack([t[:, :2], od[:, :2]])
    lo, hi = allp.min(0) - 0.35, allp.max(0) + 0.35
    sc = min(860 / (hi[0] - lo[0]), 630 / (hi[1] - lo[1]))
    X = lambda p: (5 + (p[0] - lo[0]) * sc, 634 - (p[1] - lo[1]) * sc)
    k = 0.4
    fr = []
    for f in list(range(0, len(t), 22)) + [len(t) - 1]:
        c = Cv(W, H)
        c.rrect(1, 1, 874, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, 870, 634)
        c.line([X(p) for p in way[::5]], LINE, 12)
        a = max(0, f - 1100)
        if f > 5:
            c.line([X(p) for p in od[a : f + 1 : 4]], ACT, 5)
            cut = [a] + [m for m in mk if a < m <= f] + [f + 1]
            for u, v in zip(cut, cut[1:]):
                c.line([X(p) for p in mp[u:v:3]] + [X(mp[v - 1])], GRN, 5) if v - u > 4 else None
        for i, m in enumerate(mk[:4]):  # four marks; the second round passes them again
            q = X(t[m])
            near = any(0 <= f - v < 90 for v in mk[i::4])
            c.rrect(q[0] - 13, q[1] - 13, 26, 26, 5, fill=AMB if near else (0.85, 0.80, 0.68), stroke=INK if near else None, lw=3)
        diffbot(c, X(od[f]), od[f, 2], 0, 0, k, body=ACT)
        diffbot(c, X(mp[f]), mp[f, 2], 0, 0, k, body=GRN)
        diffbot(c, X(t[f]), t[f, 2], 0, 0, k * 1.15, body=SENSE)
        c.c.restore()
        c.rrect(889, 1, 350, H - 2, 18, fill=LT)
        eo, em = 100 * math.hypot(*(od[f] - t[f])[:2]), 100 * math.hypot(*(mp[f] - t[f])[:2])
        for j, (n, s, col, e) in enumerate((('the real robot', '', SENSE, None), ('odom', 'counts its wheels', ACT, eo), ('map', 'corrected at each mark', GRN, em))):
            y = 52 + j * 150 - (40 if j else 0)
            c.text(912, y, n, 38, col, True)
            c.text(912, y + 38, s, 31, GRY) if s else None
            c.text(912, y + 84, f'{e:.0f} cm off', 38, INK, True) if e is not None else None
        c.rrect(912, 460, 26, 26, 5, fill=AMB, stroke=INK, lw=3)
        c.text(952, 484, 'a mark on the floor', 32, INK)
        c.text(912, 540, f'driven: {f / 100:.0f} m', 34, INK, True)
        j = [m for m in mk if 0 <= f - m < 90]
        if j:
            c.text(912, 596, f'the map jumps {100 * jump(od, mp, j[0]):.0f} cm', 32, GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_topic2_two_positions.gif', 14, 64, dither='none', hold_last=16)

# FIGURE B1_part1_G4_ellipses.png | B1.G4
if do('ellipses'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 138.0
    X = lambda p: (60 + p[0] * sc, 290 - p[1] * sc)
    grid(c, 3, 3, 1234, 554, 138, 57, 287)
    Q, C2 = cloud(400), covariance()
    for s in (2, 4, 8):
        i = int(s / 0.05)
        for p in Q[i]:
            c.circ(*X(p), 4, fill=ACT, a=0.45)
        m, P = C2[i]
        w, v = np.linalg.eigh(P[:2, :2])
        pts = [m[:2] + 2.45 * v @ (np.sqrt(np.maximum(w, 0)) * (c_(a), s_(a))) for a in np.linspace(0, 2 * pi, 80)]
        c.line([X(p) for p in pts], THINK, 6)
    diffbot(c, X((0, 0)), 0, 0, 0, 0.55)
    c.c.set_line_width(1)
    c.text(24, 46, 'orange: 400 simulated robots', 33, ACT, True)
    c.text(480, 46, 'violet: 95% ellipse from the formula', 33, THINK, True)
    for s in (2, 4, 8):
        c.text(X((s, 0))[0] + (0 if s < 8 else -30), 540, f'after {s} m', 32, INK, True, 'c')
    save(c, 'B1_part1_G4_ellipses.png')
    i = 160
    m, P = C2[i]
    d = (Q[i][:, :2] - m[:2])
    print('inside the 95 % ellipse after 2, 4, 8 m:', [round(float((np.einsum('ni,ij,nj->n', Q[j][:, :2] - C2[j][0][:2], np.linalg.inv(C2[j][1][:2, :2]), Q[j][:, :2] - C2[j][0][:2]) < 5.99).mean()), 3) for j in (40, 80, 160)])

# FIGURE B1_part1_G5_clusters.png | B1.G5
if do('clusters'):
    W, H = 1240, 660
    c = Cv(W, H)
    r = np.random.default_rng(7)
    kw = dict(eR=1.01, eb=1.03, side=2, sigma=SIGMA, rng=r)
    E = {d: np.array([square(d, **kw)[-1, :2] for _ in range(5)]) for d in (1, -1)}
    u = umbmark(E[-1], E[1], 2)
    cor = dict(cR=u['cR'], cL=u['cL'], cb=u['Eb'])
    F = {d: np.array([square(d, **kw, **cor)[-1, :2] for _ in range(5)]) for d in (1, -1)}
    for i, (t, Z) in enumerate((('Before', E), ('After the correction', F))):
        x0 = i * 630
        far = 100 * max(np.hypot(*Z[d].mean(0)) for d in Z)
        panel(c, x0, 610, H, t, f'centre of the worse group: {far:.0f} cm from the start')
        sc = 265.0
        X = lambda p: (x0 + 330 + p[0] * sc, 200 - p[1] * sc)
        clipbox(c, x0 + 3, 100, 604, 455)
        c.line([X((-2, 0)), X((2, 0))], GRY, 2)
        c.line([X((0, 2)), X((0, -2))], GRY, 2)
        for d, col, n in ((1, ACT, 'to the left'), (-1, THINK, 'to the right')):
            for p in Z[d]:
                c.circ(*X(p), 11, fill=col, a=0.75)
            q = X(Z[d].mean(0))
            c.line([(q[0] - 18, q[1]), (q[0] + 18, q[1])], INK, 6)
            c.line([(q[0], q[1] - 18), (q[0], q[1] + 18)], INK, 6)
        c.c.restore()
        c.line([(x0 + 40, 632), (x0 + 40 + 0.5 * sc, 632)], INK, 4)
        c.text(x0 + 40, 616, '50 cm', 30, INK)
        c.text(x0 + 590, 596, 'orange: squares to the left', 30, ACT, True, 'r')
        c.text(x0 + 590, 634, 'violet: squares to the right', 30, THINK, True, 'r')
    save(c, 'B1_part1_G5_clusters.png')
