"""C8: pictures of the topics C8.4 to C8.6.
    .venv/bin/python C8/C8_figures_2.py [name ...]        without names: all"""
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from C8_draw import *  # noqa: E402,F403

todo = sys.argv[1:]
do = lambda n: not todo or n in todo
M, W4 = NUM['museum'], NUM['where']
DAMB = (0.72, 0.46, 0.05)


def node(c, x, y, w, h, t, u, col, size=34, fg=WHITE):
    c.rrect(x, y, w, h, 16, fill=col)
    c.text(x + w / 2, y + (h * 0.44 if u else h / 2 + size * .33), t, size, fg, True, al='c')
    if u:
        c.text(x + w / 2, y + h * 0.44 + size * 1.05, u, size - 4, fg, al='c')


def photo(c, x, y, w, h, what):
    """what the camera sees in a hall: 'wall' (the same in both), 'statue', 'vase', 'dark'"""
    c.rrect(x, y, w, h, 10, fill=(0.80, 0.83, 0.85), stroke=SENSE, lw=5)
    c.rrect(x + 4, y + h * .72, w - 8, h * .28 - 4, 4, fill=(0.62, 0.60, 0.57))
    if what == 'wall':
        for i, col in enumerate((SENSE, ACT, AMB)):
            c.rrect(x + w * (0.10 + 0.29 * i), y + h * .20, w * .22, h * .30, 4, fill=WHITE, stroke=INK, lw=4)
            c.rrect(x + w * (0.125 + 0.29 * i), y + h * .245, w * .17, h * .21, 3, fill=col)
    if what == 'statue':
        statue(c, x + w / 2, y + h * .90, h * .78)
    if what == 'vase':
        vase(c, x + w / 2, y + h * .90, h * .70)


# ------------------------------------------------------------------------------------------------ C8.4
if do('topic4_opener'):
    c = night()
    k = c.c
    for i, (n, x, y, h) in enumerate((('?', 250, 250, 0), ('?', 570, 170, 0), ('?', 890, 250, 0))):
        X, Y = x, y
        a, b = math.atan2(Y - 900, X - 570), 0.13
        k.move_to(570, 900)
        k.line_to(570 + 760 * math.cos(a - b), 900 + 760 * math.sin(a - b))
        k.line_to(570 + 760 * math.cos(a + b), 900 + 760 * math.sin(a + b))
        k.close_path()
        c.col(mix(SENSE, WHITE, 0.2), 0.45)
        k.fill()
    c.rrect(150, 130, 190, 140, 8, fill=mix(GRY, WHITE, 0.5), stroke=WHITE, lw=5)
    for x, y, h in ((570, 200, 120), (890, 300, 230)):           # an exhibit that is not known yet, far and near
        c.rrect(x - h * .32, y, h * .64, h * .42, 6, fill=mix(STONE, WHITE, 0.4))
        c.text(x, y - h * .10, '?', h * 1.1, mix(THINK, WHITE, 0.55), True, al='c')
    c.bot(570, 900, -math.pi / 2, 92, body=WHITE)
    for x, y, t in ((245, 350, 'wall'), (570, 330, 'far'), (890, 470, 'near')):
        c.text(x, y, t, 52, WHITE, True, al='c')
    save(c, 'topic4_opener')

if do('topic4_wall'):
    c = card(1240, 640)
    for i, (a, b) in enumerate((('wall', 'wall'), ('statue', 'vase'))):
        y = 56 + i * 295
        c.text(30, y + 100, ('It looks at the', 'It looks at the')[i], 34, INK)
        c.text(30, y + 142, ('office wall', 'exhibit')[i], 36, INK, True)
        photo(c, 330, y, 320, 230, a)
        photo(c, 690, y, 320, 230, b)
        c.text(1120, y + 90, ('the same', 'different')[i], 36, (REDA, GRN)[i], True, al='c')
        c.text(1120, y + 140, ('0 bits', 'helps')[i], 34, INK, al='c')
    c.text(490, 42, 'north hall', 34, INK, True, al='c')
    c.text(850, 42, 'south hall', 34, INK, True, al='c')
    save(c, 'topic4_wall')

if do('topic4_bits'):
    c = card(1240, 640)
    ax = Axes(c, 120, 80, 1060, 440, 50, 100, 0, 1.05, 32)
    ax.frame((50, 60, 70, 80, 90, 100), (0, 0.5, 1), 'share of the looks in which the camera is right', 'information of one look (bits)', xf=lambda v: f'{v}%', yf=lambda v: f'{v:g}')
    e = np.linspace(0.5, 1, 101)
    ax.line(100 * e, [gain(0.5, float(q)) if q < 1 else 1.0 for q in e], SENSE, 7)
    for q, t, dx, dy, al in ((0.5, 'a coin: 0', 16, -22, 'l'), (0.6, '0.03', 0, -26, 'c'), (0.8, '0.28', -20, -14, 'r'), (0.95, '0.71', -22, -8, 'r'), (1.0, 'never wrong: 1', -22, 0, 'r')):
        g = gain(0.5, q) if q < 1 else 1.0
        X, Y = ax(100 * q, g)
        c.circ(X, Y, 13, fill=SENSE, stroke=WHITE, w=3)
        c.text(X + dx, Y + dy, t, 36, INK, True, al=al)
    save(c, 'topic4_bits')

if do('topic4_mix'):
    c = card(1240, 600)
    node(c, 30, 226, 190, 110, 'north 50%', None, THINK, 34)
    c.arrow(224, 281, 296, 281, INK, 5, 20)
    node(c, 302, 216, 230, 130, 'quick look', '80%, 10 s', SENSE)
    c.arrow(536, 281, 608, 281, INK, 5, 20)
    node(c, 614, 216, 270, 130, 'careful look', '95%, 25 s', SENSE)
    c.arrow(888, 250, 986, 150, INK, 5, 20)
    c.arrow(888, 312, 986, 410, INK, 5, 20)
    node(c, 992, 90, 220, 110, 'go', None, ACT)
    node(c, 992, 366, 220, 130, 'look again', 'near', SENSE)
    c.text(925, 96, 'both say the same', 32, INK, True, al='r')
    c.text(925, 470, 'they disagree', 32, INK, True, al='r')
    c.text(30, 60, 'from here', 0.1, INK)
    c.text(417, 392, 'from here', 32, SENSE, True, al='c')
    c.text(749, 392, 'near the exhibit', 32, SENSE, True, al='c')
    c.text(30, 556, 'average price of the evening: 49.8 s', 38, INK, True)
    save(c, 'topic4_mix')

if do('topic4_eight'):
    c = card(1240, 640)
    c.text(40, 62, '“Which half?”', 36, INK, True)
    c.text(660, 62, '“Is it room 1? Room 2? ...”', 36, INK, True)
    left = (8, 4, 2, 1)
    for i, n in enumerate(left):
        y = 96 + i * 98
        for j in range(8):
            c.rrect(40 + j * 62, y, 54, 70, 8, fill=THINK if j < n else mix(THINK, WHITE, 0.82))
        if i:
            c.text(548, y + 48, str(i), 40, SENSE, True)
    c.text(40, 540, 'always 3 questions', 44, SENSE, True)
    c.text(40, 596, 'each answer removes half', 34, INK)
    for i in range(4):
        y = 96 + i * 98
        for j in range(8):
            c.rrect(660 + j * 62, y, 54, 70, 8, fill=THINK if j >= i else mix(THINK, WHITE, 0.82))
        if i:
            c.text(1168, y + 48, str(i), 40, SENSE, True)
    c.text(660, 540, '4.4 questions on average', 44, SENSE, True)
    c.text(660, 596, 'one answer removes one room', 34, INK)
    save(c, 'topic4_eight')

if do('topic4_help'):
    c = card(1240, 620)
    c.text(520, 62, 'information', 34, INK, True)
    c.text(860, 62, 'price of going after it', 34, INK, True)
    for i, (t, u, b, p, q) in enumerate((('laser along the hall', 'finds 1 of 8 places', 3.0, 300, 'still 300 s'), ('camera to the exhibit', 'right in 80 of 100', 0.278, 120, '120 s'))):
        y = 100 + i * 250
        c.rrect(24, y, 1192, 220, 16, fill=WHITE)
        c.text(50, y + 90, t, 38, INK, True)
        c.text(50, y + 140, u, 34, INK)
        c.rrect(520, y + 60, 90 * b, 90, 8 if b > 1 else 4, fill=SENSE)
        c.text(520 + 90 * b + 14 if b < 1 else 655, y + 122 if b < 1 else y + 122, f'{b:.2f} bits' if b < 1 else '3 bits', 38, WHITE if b > 1 else INK, True, al='l' if b < 1 else 'c')
        c.rrect(860, y + 60, p * 0.62, 90, 8, fill=REDA)
        c.text(860 + p * 0.62 + 14 if i else 860 + p * 0.31, y + 122, q, 38, INK if i else WHITE, True, al='l' if i else 'c')
    save(c, 'topic4_help')

if do('topic4_way'):
    C = EXP['coast']
    c = card(1240, 690)
    m, ox, oy = 92, 60, 36
    f = lambda p: (ox + p[0] * m, oy + (6.6 - p[1]) * m)
    c.rrect(ox - 20, oy, 12.35 * m, 5.9 * m, 6, fill=WHITE, stroke=INK, lw=4)
    k = c.c
    # glass wall with the door
    for a, b in ((0.8, 3.55), (4.45, 6.5)):
        c.line([f((11, a)), f((11, b))], SENSE, 7, 0.55)
    c.text(*f((11.12, 5.7)), 'glass', 32, SENSE)
    c.circ(*f((8.6, 1.9)), 1.5 * m, fill=SENSE, a=0.13)
    statue(c, *f((8.6, 1.45)), 100)
    from C8_explore import SEEN, STATUE, drive_coast  # noqa: E402
    for name, col, wide in (('straight', REDA, 1), ('planned', GRN, 1)):
        P = C[name]['path']
        e, sd, way, tr = drive_coast([tuple(p) for p in P], 10, np.random.default_rng(1))
        Q = [np.array(P[0])]
        for a, b in zip(P, P[1:]):
            n = max(1, round(math.dist(a, b) / 0.05))
            Q += [np.array(a) + (np.array(b) - a) * i / n for i in range(1, n + 1)]
        up, dn = [], []
        for i, (q, (_, s)) in enumerate(zip(Q, tr)):
            d = Q[min(i + 1, len(Q) - 1)] - Q[max(0, i - 1)]
            d = d / (np.hypot(*d) + 1e-9)
            nn = np.array([-d[1], d[0]])
            up.append(f(q + nn * 2 * s))
            dn.append(f(q - nn * 2 * s))
        c.line(up + dn[::-1], col, 0.1, 0.30, close=True, fill=col)
        c.line([f(q) for q in Q], col, 6)
    c.bot(*f((1, 4)), 0, 28)
    c.text(*f((2.2, 4.95)), 'straight: 10.0 m, touches the frame in 32%', 34, REDA, True)
    c.text(*f((1.2, 2.55)), 'past the statue: 10.35 m, 4%', 34, GRN, True)
    c.text(*f((8.6, 0.85)), 'here the laser knows the place', 30, SENSE, True, al='c')
    c.text(62, 640, 'coloured band: where the robot could be', 32, INK)
    c.text(62, 676, '(twice the usual error to each side)', 30, GRY)
    save(c, 'topic4_way')

if do('topic4_views'):
    from C8_explore import VIEWS, statue as outline, take_views  # noqa: E402
    c = card(1240, 640)
    rng = np.random.default_rng(1007)
    P, _ = outline(rng)
    share, used, log, S, can = take_views(P, 'third', rng, first=3, keep=True)
    for i in range(3):
        ox, oy, m = 215 + i * 405, 290, 72
        v, known, _ = log[i]
        c.rrect(ox - 192, 74, 384, 432, 12, fill=WHITE)
        c.line([(ox + p[0] * m * 1.35, oy - p[1] * m * 1.35) for p in P], STONE, 2, close=True, fill=mix(STONE, WHITE, 0.55))
        n = len(P)
        for j in range(n):
            a, b = P[j], P[(j + 1) % n]
            c.line([(ox + a[0] * m * 1.35, oy - a[1] * m * 1.35), (ox + b[0] * m * 1.35, oy - b[1] * m * 1.35)], SENSE if known[j] else LINE, 9 if known[j] else 5)
        for j in range(i + 1):
            cx, cy = VIEWS[used[j]]
            X, Y = ox + cx * m, oy - cy * m
            a = math.atan2(oy - Y, ox - X)
            q = c.c
            if j == i:
                q.move_to(X, Y)
                for d in (0.42, -0.42):
                    q.line_to(X + 120 * math.cos(a + d), Y + 120 * math.sin(a + d))
                q.close_path()
                c.col(SENSE, 0.25)
                q.fill()
            c.circ(X, Y, 17, fill=SENSE if j == i else mix(SENSE, WHITE, 0.5), stroke=WHITE, w=3)
            c.text(X, Y + 10, str(j + 1), 28, WHITE, True, al='c')
        c.text(ox, 50, ('first picture', 'second', 'third')[i], 36, INK, True, al='c')
        c.text(ox, 562, f'{100 * share[i]:.0f}% of the outline', 36, SENSE, True, al='c')
    c.text(620, 616, 'A statue from above. Each picture is taken a third of the round further.', 32, INK, al='c')
    print([round(100 * s) for s in share[:4]])
    save(c, 'topic4_views')

if do('topic4_compare'):
    B = EXP['buildings']
    c = card(1240, 660)
    for i, (k, t) in enumerate(((1, '90% of the floor is known'), (3, 'no edge is left'))):
        y0 = 50 + i * 300
        c.text(40, y0 + 10, t, 38, INK, True)
        for j, (n, u, col) in enumerate((('near', 'nearest edge', GRY), ('both', 'much behind it, but near', THINK))):
            v = B[n]['mean'][k]
            lo, hi = B[n]['p10'][k], B[n]['p90'][k]
            y = y0 + 40 + j * 98
            c.text(410, y + 50, u, 34, INK, al='r')
            c.rrect(430, y, v * 1.65, 76, 8, fill=col)
            c.text(446, y + 52, f'{v:.0f} m', 40, WHITE, True)
            c.line([(430 + lo * 1.65, y + 38), (430 + hi * 1.65, y + 38)], INK, 4)
            for q in (lo, hi):
                c.line([(430 + q * 1.65, y + 24), (430 + q * 1.65, y + 52)], INK, 4)
    c.text(1200, 640, 'thin line: 80 of the 100 buildings', 30, GRY, al='r')
    save(c, 'topic4_compare')

if do('topic4_enough'):
    from C8_explore import explore  # noqa: E402
    c = card(1240, 660)
    ax = Axes(c, 130, 80, 1060, 460, 0, 240, 0, 100, 32)
    ax.frame((0, 50, 100, 150, 200), (0, 50, 90, 100), 'way driven (m)', 'floor that is known', yf=lambda v: f'{v}%')
    # for each share: how far has the robot driven when it knows this much? Mean and 80 of the 100 buildings
    q = np.linspace(8, 100, 93)
    A = []
    for s in range(100):
        l = np.array(explore(s, 'near'))
        k = np.concatenate([[True], np.diff(np.maximum.accumulate(l[:, 1])) > 0])
        A.append(np.interp(q / 100, l[k, 1], l[k, 0]))
    A = np.array(A)
    lo, hi, me = np.percentile(A, 10, 0), np.percentile(A, 90, 0), A.mean(0)
    c.line([ax(a, b) for a, b in zip(lo, q)] + [ax(a, b) for a, b in list(zip(hi, q))[::-1]], THINK, 0.1, 0.18, close=True, fill=THINK)
    ax.line(me, q, THINK, 7)
    for p_, t_ in ((90, 1), (100, 2)):
        x_ = float(np.interp(p_, q, me))
        X, Y = ax(x_, p_)
        c.circ(X, Y, 13, fill=INK)
        c.line([(X, Y), (X, ax(0, 0)[1])], INK, 3, dash=[4, 9])
        print('mean way to', p_, round(x_, 1))
    c.text(*ax(48, 24), 'the last tenth of the map', 36, INK, True)
    c.text(*ax(48, 12), 'takes a fifth of the way', 36, INK, True)
    save(c, 'topic4_enough')

# ------------------------------------------------------------------------------------------------ C8.5
if do('topic5_opener'):
    c = night()

    def twig(x, y, w, d):
        if d == 0:
            return
        for s in (-1, 1):
            X, Y = x + s * w, y + 190
            c.line([(x, y), (X, Y)], mix(THINK, WHITE, 0.45), 4 + 2.2 * d)
            twig(X, Y, w / 2, d - 1)
            c.circ(X, Y, 10 + 6 * d, fill=mix(THINK, WHITE, 0.25) if d > 1 else mix(ACT, WHITE, 0.1), stroke=WHITE, w=3)
    twig(570, 190, 260, 4)
    c.circ(570, 190, 44, fill=WHITE)
    c.text(570, 212, 'if', 60, THINK, True, al='c')
    save(c, 'topic5_opener')

if do('topic5_list'):
    c = card(1240, 640)
    c.text(40, 60, 'plan without “if”', 38, INK, True)
    for i in range(5):
        node(c, 40 + i * 150, 86, 132, 88, 'look', None, SENSE, 34)
        if i < 4:
            c.arrow(173 + i * 150, 130, 189 + i * 150, 130, INK, 3, 10)
    c.arrow(773, 130, 800, 130, INK, 4, 14)
    node(c, 806, 80, 250, 100, 'go with', 'the majority', ACT, 34)
    c.text(1140, 145, '84.8 s', 46, INK, True, al='c')
    c.line([(30, 226), (1210, 226)], LINE, 3)
    c.text(40, 290, 'plan with “if”', 38, INK, True)
    node(c, 40, 380, 190, 104, 'look', '10 s', SENSE)
    c.arrow(234, 432, 306, 432, INK, 5, 20)
    c.line([(312, 432), (452, 340), (592, 432), (452, 524)], THINK, 4, close=True, fill=THINK)
    c.text(452, 424, 'lead', 34, WHITE, True, al='c')
    c.text(452, 462, 'of three?', 32, WHITE, True, al='c')
    c.arrow(598, 432, 690, 432, INK, 5, 20)
    c.text(642, 412, 'yes', 34, INK, True, al='c')
    node(c, 696, 380, 250, 104, 'go', None, ACT)
    c.line([(452, 528), (452, 580), (135, 580)], INK, 5)
    c.arrow(135, 580, 135, 490, INK, 5, 20)
    c.text(300, 568, 'no', 34, INK, True, al='c')
    c.text(1140, 445, '57.7 s', 46, THINK, True, al='c')
    save(c, 'topic5_list')

if do('topic5_tree'):
    c = card(1240, 690)
    q = NUM['museum']['hint80_ask50']
    node(c, 20, 280, 190, 116, 'north 80%', 'a hint', THINK)
    c.arrow(214, 338, 262, 338, INK, 5, 18)
    node(c, 268, 290, 130, 96, 'look', None, SENSE)
    c.arrow(400, 316, 486, 176, INK, 5, 18)
    c.arrow(400, 360, 486, 520, INK, 5, 18)
    c.text(400, 220, '“statue”', 32, SENSE, True, al='r')
    c.text(400, 484, '“vase”', 32, SENSE, True, al='r')
    node(c, 492, 120, 190, 104, 'north 94%', None, THINK)
    node(c, 492, 476, 190, 104, 'north 50%', None, THINK)
    c.arrow(686, 528, 760, 528, INK, 5, 18)
    node(c, 766, 474, 260, 110, 'ask', '50 s', AMB, fg=INK)
    c.arrow(686, 172, 734, 172, INK, 5, 18)
    node(c, 740, 124, 130, 96, 'look', None, SENSE)
    c.arrow(874, 154, 976, 86, INK, 5, 18)
    c.arrow(874, 192, 976, 286, INK, 5, 18)
    c.text(880, 72, '“statue”', 32, SENSE, True, al='c')
    c.text(872, 290, '“vase”', 32, SENSE, True, al='c')
    node(c, 982, 34, 232, 104, 'go right', 'north 98.5%', ACT)
    node(c, 982, 240, 232, 104, 'north 80%', 'back to the start', THINK, 32)
    c.text(20, 654, 'On average 44.8 s. Asking at once: 50 s. Never asking: 47.7 s.', 38, INK, True)
    save(c, 'topic5_tree')

if do('topic5_grow'):
    c = card(1240, 640)
    x, y = 60, 300

    def twig(x, y, h, d, dx):
        if d == 0:
            return
        for s in (-1, 1):
            c.line([(x, y), (x + dx, y + s * h)], THINK, 1.2 + d, 0.8)
            twig(x + dx, y + s * h, h / 2, d - 1, dx)
        c.circ(x, y, 4 + 1.5 * d, fill=THINK)
    twig(50, 300, 135, 6, 92)
    for i, (n, v) in enumerate(((3, '8'), (5, '32'), (10, '1,024'), (20, '1,048,576'))):
        Y = 86 + i * 118
        c.rrect(690, Y - 46, 520, 98, 12, fill=WHITE)
        c.text(716, Y + 16, f'{n} looks', 38, INK)
        c.text(1186, Y + 18, v, 46, THINK, True, al='r')
    c.text(1186, 560, 'ends of the tree', 34, INK, al='r')
    c.text(50, 616, 'Every answer has two possible results.', 34, INK)
    save(c, 'topic5_grow')

if do('topic5_meet'):
    c = card(1240, 690)
    ax = Axes(c, 60, 60, 1000, 540, 0, 7, -3, 3, 32)
    for n in range(0, 7):
        for k in range(-2, 3):
            if abs(k) <= n and (n + k) % 2 == 0:
                for s in (-1, 1):
                    c.line([ax(n, k), ax(n + 1, k + s)], THINK, 4, 0.55)
    for n in range(0, 8):
        for k in range(-3, 4):
            if abs(k) <= n and (n + k) % 2 == 0:
                c.circ(*ax(n, k), 21, fill=ACT if abs(k) == 3 else THINK, stroke=WHITE, w=3)
    for k in range(-3, 4):
        Y = ax(0, k)[1]
        c.text(1110, Y + 12, f'{100 * belief(k):.1f}%' if abs(k) > 2 else f'{100 * belief(k):.0f}%', 38, ACT if abs(k) == 3 else INK, True)
    c.text(1110, 24 + 8, '', 30)
    c.text(560, 660, 'look 1, 2, 3 ...  (from left to right)', 34, INK, al='c')
    save(c, 'topic5_meet')

if do('topic5_ruler'):
    c = card(1240, 560)
    ax = Axes(c, 50, 90, 1140, 130, 0, 100, 0, 1, 32)
    lim = 100 * M['looks_up_to_belief']
    for a, b, col, t in ((0, 100 - lim, ACT, ''), (100 - lim, lim, SENSE, 'look once more'), (lim, 100, ACT, '')):
        X0, X1 = ax(a, 0)[0], ax(b, 0)[0]
        c.rrect(X0 + 2, 90, X1 - X0 - 4, 130, 6, fill=col)
        if t:
            c.text((X0 + X1) / 2, 170, t, 46, WHITE, True, al='c')
    c.text(50, 66, 'go left', 36, ACT, True)
    c.text(1190, 66, 'go right', 36, ACT, True, al='r')
    for k in range(-3, 4):
        X = ax(100 * belief(k), 0)[0]
        c.line([(X, 226), (X, 262)], INK, 4)
        c.circ(X, 270, 9, fill=THINK)
    for v, t in ((50, '50%'), (20, '20%'), (80, '80%'), (94.12, '94%'), (5.88, '6%')):
        c.text(ax(v, 0)[0], 318, t, 34, INK, True, al='c')
    c.text(620, 378, 'belief: north', 36, INK, al='c')
    c.rrect(50, 420, 1140, 110, 14, fill=WHITE)
    c.text(620, 490, 'policy:   belief   →   action', 46, THINK, True, al='c')
    save(c, 'topic5_ruler')

if do('topic5_closed'):
    c = card(1240, 640)
    node(c, 40, 260, 190, 110, 'start', None, INK)
    node(c, 1010, 260, 190, 110, 'goal', None, GRN)
    c.line([(234, 290), (620, 180), (1006, 290)], ACT, 7)
    c.line([(234, 345), (420, 500), (820, 500), (1006, 345)], GRY, 7)
    c.rrect(596, 130, 30, 104, 6, fill=REDA)
    c.text(620, 104, 'door, closed on 3 of 10 evenings', 34, REDA, True, al='c')
    c.text(330, 210, '30 s', 38, ACT, True, al='c')
    c.text(900, 210, '10 s', 38, ACT, True, al='c')
    c.text(620, 300, 'short way: 40 s', 38, ACT, True, al='c')
    c.text(620, 552, 'long way: 100 s, always open', 38, GRY, True, al='c')
    c.text(620, 616, 'A radio question to the door costs 5 s.', 36, INK, True, al='c')
    save(c, 'topic5_closed')

if do('topic5_closed_answer'):
    c = card(1240, 640)
    rows = [('always the long way', None, '', 100.0), ('short way, turn back if closed', '0.7 × 40 s + 0.3 × 160 s', '', 76.0), ('ask first, then choose', '5 s + 0.7 × 40 s + 0.3 × 100 s', '', 63.0)]
    for i, (t, f, _, v) in enumerate(rows):
        y = 40 + i * 190
        c.text(40, y + 34, t, 38, INK, True)
        if f:
            c.text(600, y + 34, f, 34, INK)
        c.rrect(40, y + 56, v * 9.6, 84, 8, fill=(GRY, ACT, THINK)[i])
        c.text(40 + v * 9.6 + 18, y + 114, f'{v:.0f} s', 44, INK, True)
    c.text(40, 616, '160 s = 30 s to the door, 30 s back, 100 s the long way', 32, GRY)
    save(c, 'topic5_closed_answer')

if do('topic5_bt'):
    c = card(1240, 690)
    F = (0.30, 0.36, 0.42)

    def b(x, y, w, h, t, col, fg=WHITE, size=32):
        c.rrect(x - w / 2, y, w, h, 12, fill=col)
        for i, l in enumerate(t.split('\n')):
            c.text(x, y + h / 2 + size * .33 + (i - (t.count('\n')) / 2) * size * 1.1, l, size, fg, True, al='c')
    b(620, 24, 330, 74, 'Fallback', F, size=38)
    X = (165, 482, 799, 1096)
    for x in X:
        c.line([(620, 98), (x, 178)], INK, 4)
    for x in X[:3]:
        b(x, 180, 250, 66, 'Sequence', F, size=34)
    b(1096, 180, 250, 100, 'give up,\ntell the guard', GRY)
    for x, q, a, col, fg in ((165, 'belief above\n95.8%?', 'go', ACT, WHITE), (482, 'would a look\nstill pay?', 'look', SENSE, WHITE), (799, 'is the guard\nthere?', 'ask', AMB, INK)):
        for d in (-74, 78):
            c.line([(x, 246), (x + d, 336)], INK, 4)
        b(x - 56, 338, 196, 104, q, THINK, size=30)
        b(x + 96, 352, 90, 76, a, col, fg, 36)
    c.text(40, 520, 'It starts at the left and takes the first branch that works.', 36, INK)
    c.text(40, 576, 'After each look the tree is asked again, with the new belief.', 36, INK)
    c.text(40, 640, 'violet: question about the belief.  Colours: action.', 32, GRY)
    save(c, 'topic5_bt')

# ------------------------------------------------------------------------------------------------ C8.6
if do('topic6_opener'):
    c = night()
    person(c, 780, 900, 560)
    c.bot(300, 760, 0, 120, body=WHITE)
    c.rrect(150, 170, 560, 210, 50, fill=WHITE)
    c.line([(290, 372), (300, 560), (400, 372)], WHITE, 4, fill=WHITE)
    c.text(430, 298, 'Where am I?', 82, THINK, True, al='c')
    c.text(570, 1050, '90 s of a person', 64, WHITE, True, al='c')
    save(c, 'topic6_opener')

if do('topic6_map'):
    c = card(1240, 690)
    es, qs = np.arange(0.505, 1.0, 0.01), np.arange(5, 305, 5.0)
    ax = Axes(c, 130, 80, 1060, 470, 50, 100, 0, 300, 32)
    dw, dh = 1060 / len(es) + 1, 470 / len(qs) + 1
    for e in es:
        V = Best(eye=float(e), N=70).V[0]
        for q in qs:
            a = 'ask' if q < min(V, LEAVE) else 'leave' if LEAVE < V else 'look'
            X, Y = ax(100 * e - 0.5, q)
            c.c.rectangle(X, Y, dw, dh)
            c.col({'ask': mix(AMB, WHITE, 0.25), 'leave': mix(GRY, WHITE, 0.45), 'look': mix(SENSE, WHITE, 0.35)}[a])
            c.c.fill()
    ax.frame((50, 60, 70, 80, 90, 100), (0, 90, 240, 300), 'share of the looks in which the camera is right', 'price of a question', xf=lambda v: f'{v}%', yf=lambda v: f'{v} s', grid=False)
    c.text(*ax(53, 60), 'ask at once', 42, INK, True)
    c.text(*ax(80, 190), 'look', 42, INK, True)
    c.text(*ax(50.8, 262), 'give up', 34, INK, True)
    X, Y = ax(80, 90)
    c.circ(X, Y, 14, fill=INK)
    c.text(X + 22, Y + 12, 'our evening', 36, INK, True)
    save(c, 'topic6_map')

if do('topic6_guard'):
    G = NUM['guard']
    c = card(1240, 660)
    ax = Axes(c, 130, 80, 1060, 460, 0, 31, 0, 620, 32)
    ax.frame((1, 5, 10, 15, 20, 25, 30), (0, 90, 240, 600), 'robots that ask the same guard', 'waiting and answer, on average', yf=lambda v: f'{v} s')
    ks = (1, 5, 10, 15, 20, 25)
    ax.bars(ks, [G[str(k)]['answer'] for k in ks], 84, AMB)
    for k in ks:
        X, Y = ax(k, G[str(k)]['answer'])
        c.text(X, Y - 14 if k != 15 else Y + 44, f"{G[str(k)]['answer']:.0f} s", 36, INK, True, al='c')
    ax.line((0, 31), (240, 240), GRY, 5, dash=[12, 12])
    c.text(*ax(0.6, 254), 'give up: 240 s', 34, GRY, True)
    save(c, 'topic6_guard')

if do('topic6_same'):
    c = card(1240, 660)
    for i, (t, right, col) in enumerate((('it moves before each look', 98.5, GRN), ('it looks again from the same place', 89.8, REDA))):
        y = 40 + i * 300
        c.text(40, y + 26, t, 38, INK, True)
        for j, (u, v, q) in enumerate((('it says', 98.5, THINK), ('it is right', right, col))):
            Y = y + 52 + j * 96
            c.text(250, Y + 54, u, 36, INK, al='r')
            c.rrect(270, Y, 8.2 * v, 78, 8, fill=q)
            c.text(270 + 8.2 * v + 16, Y + 54, f'{v:.1f}%', 42, INK, True)
    save(c, 'topic6_same')

if do('topic6_calibration'):
    c = card(1240, 690)
    ax = Axes(c, 150, 70, 640, 500, 50, 100, 50, 100, 32)
    ax.frame((50, 60, 70, 80, 90, 100), (50, 60, 70, 80, 90, 100), 'it says', 'it is right', xf=lambda v: f'{v}%', yf=lambda v: f'{v}%')
    ax.line((50, 100), (50, 100), GRY, 4, dash=[12, 12])
    says = [100 * belief(k) for k in (1, 2, 3, 4)]
    good, bad = says, [100 * belief(k, 0.65) for k in (1, 2, 3, 4)]
    ax.line(says, bad, REDA, 4)
    ax.dots(says, good, 15, GRN)
    ax.dots(says, bad, 15, REDA)
    x = 850
    c.circ(x, 130, 15, fill=GRN)
    c.text(x + 30, 142, 'its camera number', 34, INK, True)
    c.text(x + 30, 184, 'is true: 80%', 34, INK)
    c.circ(x, 280, 15, fill=REDA)
    c.text(x + 30, 292, 'it believes 80%,', 34, INK, True)
    c.text(x + 30, 334, 'the truth is 65%', 34, INK)
    c.text(x - 14, 440, 'It says 98.5%.', 36, THINK, True)
    c.text(x - 14, 488, f'It is right in {100 * belief(3, .65):.1f}%.', 36, REDA, True)
    save(c, 'topic6_calibration')

if do('topic6_search'):
    c = card(1240, 640)
    rng = np.random.default_rng(12)
    for i, t in enumerate(('“We would have heard it”', '“The beacon may be broken”')):
        ox = 40 + i * 600
        c.text(ox + 280, 56, t, 36, INK, True, al='c')
        c.rrect(ox, 80, 560, 440, 10, fill=mix(SENSE, WHITE, 0.88))
        n = 14
        X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
        p = np.exp(-(X ** 2 + Y ** 2) / 0.35)
        searched = (abs(X) < 0.55) & (abs(Y) < 0.55)
        p = np.where(searched, p * (0.04 if i == 0 else 0.62), p)
        p /= p.max() if i else np.exp(-0.3 / 0.35)
        for a in range(n):
            for b in range(n):
                c.rrect(ox + 6 + b * 39.2, 86 + a * 30.6, 36, 27.4, 3, fill=THINK, a=float(np.clip(p[a, b], 0.02, 1)))
        k = [ox + 6 + 3 * 39.2, 86 + 3 * 30.6]
        c.rrect(ox + 6 + 3.6 * 39.2, 86 + 3.6 * 30.6, 6.6 * 39.2, 6.6 * 30.6, 6, stroke=SENSE, lw=5)
        c.text(ox + 280, 566, ('search outside the box', 'search the box again')[i], 38, (REDA, GRN)[i], True, al='c')
    c.text(620, 618, 'drawing with invented numbers; box = already searched by listening', 30, GRY, al='c')
    save(c, 'topic6_search')
