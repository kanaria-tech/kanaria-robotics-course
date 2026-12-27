"""All animations of C0.   .venv/bin/python C0/C0_animations.py [name ...]
The hold of the last state comes first, so the first frame (used in print) shows the result."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C0_draw import *  # noqa: E402,F403
from C0_methods import G, gauge, read_gauge  # noqa: E402

want = do_(sys.argv[1:])
G1, BI1 = first('good', crumbs=False), first('bite')
glide = lambda k, n: ease(min(1, max(0, k / n)))

# FIGURE C0_opening_steps.gif  slide "One biscuit, five steps"
if want('opening_steps'):
    p = picture(1, BI1)
    _, _, raw, white, things = see(p, COL)
    t = max(things, key=lambda q: q.area)
    only = [t]
    v = rmb(p) + 100
    steps = [('light becomes numbers', '12,288 pixels', arr(p)), ('white or black?', 'one comparison per pixel', bw(mask_of(raw))), ('clean up', 'small groups are crumbs', coloured(only)), ('measure', 'area, middle, rubber band', None), ('decide', '', None)]
    k = 5.35
    X = lambda mm: 30 + (mm / 1.5 + 64) * k
    Y = lambda mm: 100 + (48 - mm / 1.5) * k
    q = [(x, y) for y, a, b in t.runs for x in (a, b + 1) for y in (y, y + 1)]
    hull = cv2.convexHull(np.array(q, np.float32))[:, 0]
    fr = []

    def frame(n, u):
        """n: this step is active, u: 0 to 1 within the step"""
        c = card(1240, 690)
        if n <= 2:
            a = steps[n][2]
            if n and u < 1:
                old = steps[n - 1][2]
                cut = int(128 * u)
                a = np.concatenate([a[:, :cut], old[:, cut:]], 1)
            put(c, a, 30, 100, k)
            if n and 0 < u < 1:
                c.line([(30 + cut * k, 92), (30 + cut * k, 100 + 96 * k + 8)], ACT, 6)
        else:
            put(c, coloured(only), 30, 100, k)
            m = max(2, int(len(hull) * (u if n == 3 else 1)))
            pts = [(30 + x * k, 100 + y * k) for x, y in hull[:m]]
            c.line(pts, ACT, 7, close=m == len(hull))
            if n == 4 or u > 0.6:
                c.circ(X(t.x), Y(t.y), 13, fill=WHITE, stroke=INK, w=4)
            if n == 4:
                glove(c, X(t.x) + 60 + 330 * (1 - math.sin(min(1, u * 1.6) * math.pi / 2)), Y(t.y), 74, math.pi, 4)
        c.text(30, 60, f'{n + 1}. {steps[n][0]}', 40, INK, True)
        for i, (a, b, _) in enumerate(steps):
            y = 100 + 104 * i
            on = i <= n
            c.rrect(740, y, 470, 92, 12, fill=WHITE if on else LT, stroke=ACT if i == n else LINE, lw=5 if i == n else 2)
            c.circ(782, y + 46, 25, fill=SENSE if i < 3 else THINK if i == 3 else ACT, a=1 if on else 0.35)
            c.text(782, y + 57, str(i + 1), 32, WHITE, True, 'c')
            if i == 3 and on and (n > 3 or u > 0.8):
                b = f'{num(t.area)} mm², {100 * t.full:.1f}% full'
            if i == 4 and on:
                b = 'below 95.5%: off the belt'
            c.text(826, y + 40 if b else y + 57, a, 31, INK if on else GRY, True)
            if b:
                c.text(826, y + 76, b, 28, GRY)
        return c.arr()
    print(t.area, t.full)
    for n, (move, hold) in enumerate(((1, 12), (12, 10), (12, 10), (12, 12), (9, 0))):
        fr += [frame(n, (i + 1) / move) for i in range(move)] + [frame(n, 1)] * hold
    gif(fr, 'opening_steps', 12, 128, hold_last=22)

# FIGURE C0_topic1_fill.gif  slide "Count the pixels: the histogram"
if want('topic1_fill'):
    p = picture(1, G1)
    a, g = arr(p), grey(p)
    e = np.arange(40, 171, 3)
    fr = []
    for row in [0] * 4 + list(range(2, 97, 2)):
        c = card(1240, 640)
        z = a.copy()
        z[row:] = z[row:] * 0.45 + 120
        put(c, z, 30, 90, 4.0)
        c.text(30, 58, 'row by row', 34, INK, True)
        if 0 < row < 96:
            c.line([(22, 90 + row * 4), (550, 90 + row * 4)], ACT, 5)
        ax = Axes(c, 650, 90, 550, 400, 40, 170, 0, 600, 30)
        ax.frame((50, 75, 100, 125, 150), (0, 200, 400, 600), 'Brightness of the pixel', 'Pixels counted')
        h = np.histogram(g[:row], e)[0] if row else np.zeros(len(e) - 1)
        ax.bars(e, h, SENSE)
        ax.bars(e[e >= 100], h[e[:-1] >= 100], CRUST)
        if row > 80:
            c.text(ax(86, 0)[0], 160, 'belt', 34, SENSE, True)
            c.text(ax(86, 0)[0], 194, 'goes on up to 2,500' if False else '(cut off at 600)', 28, GRY)
            c.text(ax(136, 0)[0], 320, 'biscuit', 34, CRUST, True, 'c')
        c.text(30, 540, f'{num(row * 128)} of 12,288 pixels', 32, INK)
        fr.append(c.arr())
    gif(fr, 'topic1_fill', 10, 128, hold_last=30)

# FIGURE C0_topic2_threshold.gif  slide "One comparison for each pixel"
if want('topic2_threshold'):
    p = picture(1, G1)
    g = grey(p)
    e = np.arange(40, 171, 3)
    h = np.histogram(g, e)[0]
    path = list(np.linspace(45, 160, 36)) + [160] * 4 + list(np.linspace(160, 100, 18))
    fr = []
    for T in path:
        c = card(1240, 640)
        T = round(T)
        put(c, bw(g > T), 30, 90, 4.0)
        c.text(30, 58, f'white if brighter than {T}', 36, INK, True)
        ax = Axes(c, 650, 90, 550, 400, 40, 170, 0, 600, 30)
        ax.frame((50, 75, 100, 125, 150), (0, 200, 400, 600), 'Brightness of the pixel', 'Pixels')
        ax.bars(e, h, (0.35, 0.40, 0.46))
        k = [(max(a, T), b, n) for a, b, n in zip(e, e[1:], h) if b > T]
        for a, b, n in k:
            (x0, y0), (x1, y1) = ax(a, min(n, 600)), ax(b, 0)
            c.c.rectangle(x0, y0, max(1.0, x1 - x0 - .8), y1 - y0)
            c.col(WHITE)
            c.c.fill_preserve()
            c.col(INK)
            c.c.set_line_width(1.4)
            c.c.stroke()
        X = ax.vline(T, ACT, 7, top=14)
        c.text(30, 540, f'{num((g > T).sum())} white pixels', 34, INK)
        fr.append(c.arr())
    gif(fr, 'topic2_threshold', 10, 96, hold_last=30)

# ---------------------------------------------------------------- topic 3: a small picture of 26 x 18 pixels
SMALL = '''
..........................
..#...........#.......#...
......########............
.....##########......##...
....############.....##...
....####..######..........
....####..######..........
....############.....#....
.#..############..........
....######.#####..........
....############.....##...
.....##########......##...
......########............
..........................
...#...........#.....#....
..........................'''.split()
SMALL = np.array([[q == '#' for q in r] for r in SMALL])


def step_grid(m, how):
    k = np.ones((3, 3), np.uint8)
    z = np.pad(m.astype(np.uint8), 1)
    return (cv2.erode(z, k) if how == 'shrink' else cv2.dilate(z, k))[1:-1, 1:-1] > 0


def grid(c, m, old, x, y, s, tool=None, how=None):
    H, W = m.shape
    for i in range(H):
        for j in range(W):
            col = WHITE if m[i, j] else NIGHT
            if old is not None and old[i, j] != m[i, j]:
                col = ACT if old[i, j] else AMB
            c.rrect(x + j * s + 1, y + i * s + 1, s - 2, s - 2, 4, fill=col)
    if tool:
        c.rrect(x + (tool[1] - 1) * s, y + (tool[0] - 1) * s, 3 * s, 3 * s, 5, stroke=SENSE, lw=6)


for name, order, words in (('topic3_open', ('shrink', 'grow'), ('A white pixel stays white only if', 'all 8 neighbours are white, too.', 'Dots are gone.', 'The large thing has its old size.')),
                           ('topic3_close', ('grow', 'shrink'), ('A black pixel becomes white if', 'one of its 8 neighbours is white.', 'Holes are closed.', 'The large thing has its old size.'))):
    # FIGURE C0_topic3_open.gif  slide "Shrink, then grow: dots go away"
    # FIGURE C0_topic3_close.gif  slide "Grow, then shrink: gaps go away"
    if not want(name):
        continue
    m0 = SMALL
    m1 = step_grid(m0, order[0])
    m2 = step_grid(m1, order[1])
    H, W = m0.shape
    s, fr = 40, []

    def frame(m, old, title, done, tool=None):
        c = card(1240, 745)
        c.text(100, 58, title, 40, INK, True)
        grid(c, m, old, 100, 84, s, tool)
        for i, (t, col) in enumerate((('taken away', ACT), ('added', AMB))):
            c.rrect(720 + 220 * i, 32, 30, 30, 4, fill=col)
            c.text(760 + 220 * i, 58, t, 30, GRY)
        return c.arr()
    for k, (a, b) in enumerate(((m0, m1), (m1, m2))):
        t = f'{k + 1}. {order[k]}'
        fr += [frame(a, None, t if k else 'the picture', 0)] * (10 if k == 0 else 3)
        for i in range(H):
            for half in (0, 1):
                part = a.copy()
                jj = W // 2 if half == 0 else W
                part[:i] = b[:i]
                part[i, :jj] = b[i, :jj]
                fr.append(frame(part, a, t, 0, (i, min(W - 1, jj))))
        fr += [frame(b, a, t, 0)] * 6
    end = frame(m2, m0, 'after both steps', 1)
    fr += [end] * 2
    gif(fr, name, 14, 48, hold_last=34)
    print(name, 'white before and after', m0.sum(), m1.sum(), m2.sum())

# FIGURE C0_topic3_label.gif  slide "Which pixels hang together?"
if want('topic3_label'):
    rows = [int(''.join('1' if q else '0' for q in r).ljust(128, '0'), 2) for r in SMALL] + [0] * 80
    grp = vision.groups(rows, 1)
    grp.sort(key=len, reverse=True)
    col = [SENSE, AMB, THINK, ACT, GRN, (0.85, 0.35, 0.60), (0.35, 0.60, 0.85), (0.55, 0.42, 0.25), (0.45, 0.55, 0.62), (0.75, 0.62, 0.15)]
    where = {}
    for i, g in enumerate(grp):
        for y, a, b in g:
            for x in range(a, b + 1):
                where[y, x] = i
    H, W = SMALL.shape
    s, fr = 40, []
    for upto in list(range(0, H * W + 1, 13)):
        c = card(1240, 745)
        found = set()
        for (y, x), i in where.items():
            if y * W + x < upto:
                found.add(i)
        c.text(100, 58, f'{len(found)} thing' + ('' if len(found) == 1 else 's'), 40, INK, True)
        c.text(1140, 58, 'white neighbours get the same name', 32, GRY, al='r')
        for i in range(H):
            for j in range(W):
                k = where.get((i, j))
                f = NIGHT if k is None else WHITE if i * W + j >= upto else col[k % len(col)]
                c.rrect(100 + j * s + 1, 84 + i * s + 1, s - 2, s - 2, 4, fill=f)
        if upto < H * W:
            c.rrect(100 + upto % W * s, 84 + upto // W * s, s, s, 5, stroke=ACT, lw=6)
        if upto >= H * W:
            for i, g in enumerate(grp):
                y = np.mean([q[0] for q in g])
                x = np.mean([(q[1] + q[2]) / 2 for q in g])
                if i == 0:
                    x, y = x - 3, y + 2
                c.text(100 + (x + .5) * s, 84 + (y + .5) * s + 12, str(i + 1), 34, WHITE, True, 'c')
        fr.append(c.arr())
    gif(fr, 'topic3_label', 8, 64, hold_last=20)
    print('groups', len(grp))

# FIGURE C0_topic4_gauge.gif  slide "Points vote for a line"
if want('topic4_gauge'):
    im = gauge(6.4, 3)
    bar, acc, (ti, di), pts = read_gauge(im)
    s = 3.5
    fr, c0 = [], (30, 84)
    order = [pts[i] for i in np.random.default_rng(1).permutation(len(pts))]
    show = order[::len(order) // 26][:26]                      # 26 of the 116 points are drawn, all of them are counted

    def count(t, points):
        a = math.radians(t / 2)
        d = [round((x - G / 2) * math.cos(a) + (y - G / 2) * math.sin(a)) for x, y in points]
        return max(map(d.count, set(d)), default=0)              # votes for the best line with this direction

    def frame(k, final):
        c = card(1240, 700)
        put(c, im, *c0, s)
        c.text(30, 56, 'a gauge, 0 to 10 bar', 34, INK, True)
        k_ = c.c
        k_.save()
        k_.rectangle(*c0, 160 * s, 160 * s)
        k_.clip()
        if not final:
            for i, (x, y) in enumerate(show[:k]):
                last = i == k - 1
                for a in range(0, 180, 30 if not last else 15):
                    u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
                    c.line([(c0[0] + (x - 200 * u) * s, c0[1] + (y - 200 * v) * s), (c0[0] + (x + 200 * u) * s, c0[1] + (y + 200 * v) * s)], ACT if last else THINK, 3 if last else 1.2, a=0.9 if last else 0.18)
                c.circ(c0[0] + x * s, c0[1] + y * s, 6, fill=ACT)
        else:
            t = math.radians(ti / 2)
            x0, y0 = 80 + di * math.cos(t), 80 + di * math.sin(t)
            u, v = -math.sin(t), math.cos(t)
            c.line([(c0[0] + (x0 - 200 * u) * s, c0[1] + (y0 - 200 * v) * s), (c0[0] + (x0 + 200 * u) * s, c0[1] + (y0 + 200 * v) * s)], ACT, 7)
        k_.restore()
        n = len(order) if final else round(k * len(order) / len(show))
        across = (ti + 180) % 360                               # the angles are counted in half degrees
        tops = [('the line along the needle', count(ti, order[:n])), ('a line across it', count(across, order[:n]))]
        for i, (t_, n) in enumerate(tops):
            y = 230 + 130 * i
            c.text(640, y, t_, 32, INK, True)
            c.rrect(640, y + 20, 540, 50, 8, fill=WHITE)
            w = n
            c.rrect(640, y + 20, max(6, 540 * w / 50), 50, 8, fill=ACT if i == 0 else GRY)
            c.text(min(1120, 640 + 540 * w / 50 + 14) if i else 660, y + 56, f'{w:.0f}', 32, WHITE if i == 0 and w > 8 else INK, True)
        if final:
            c.text(640, 540, f'read: {bar:.2f} bar', 46, ACT, True)
            c.text(640, 594, 'set: 6.40 bar', 36, SENSE, True)
        return c.arr()
    for k in range(0, len(show) + 1):
        fr += [frame(k, False)] * (4 if k < 3 else 2)
    fr += [frame(0, True)] * 2
    print(bar, acc.max(), int(acc[(ti + 180) % 360].max()))
    gif(fr, 'topic4_gauge', 10, 96, hold_last=30)

# FIGURE C0_topic5_slide.gif  slide "Two kinds of mistakes"
if want('topic5_slide'):
    L, at = NUM['lists'], NUM['limit']['at']
    e = np.arange(2450, 3151, 25)
    fr = []
    path = list(range(2550, 2901, 10)) + list(range(2890, 2695, -15)) + [2700]
    for lim in path:
        c = card(1240, 690)
        for j, (key, col, top, tt) in enumerate((('good_area', CRUST, 50, '380 good biscuits'), ('bite_area', ACT, 10, '60 biscuits with a bite'))):
            ax = Axes(c, 80, 110 + 260 * j, 1120, 190, 2450, 3150, 0, top)
            ax.frame((2500, 2600, 2700, 2800, 2900, 3000, 3100) if j else (), (0, top // 2, top), 'Area in mm²' if j else '', '')
            v = np.array(L[key])
            a, b = v < lim, v >= lim
            wrong = a if j == 0 else b
            h, w = np.histogram(v, e)[0], np.histogram(v[wrong], e)[0]
            ax.bars(e, h, col, 0.33)
            ax.bars(e, w, col)
            c.text(1196, 146 + 260 * j, tt, 31, col, True, 'r')
        X = ax(lim, 0)[0]
        c.line([(X, 64), (X, 560)], INK, 6)
        c.text(X, 50, f'limit {num(lim)}', 33, INK, True, 'c')
        c.text(X - 125, 50, '← glove', 32, GRY, True, 'r')
        c.text(X + 125, 50, 'tray →', 32, GRY, True)
        i = at.index(lim) if lim in at else None
        t0, p0 = int((np.array(L['good_area']) < lim).sum()), int((np.array(L['bite_area']) >= lim).sum())
        if i is not None:
            assert (t0, p0) == (NUM['limit']['thrown'][i], NUM['limit']['passed'][i])
        many(c, 80, 668, [(f'{t0} of 380', CRUST, True), (' good ones are thrown away.   ', INK, False), (f'{p0} of 60', ACT, True), (' with a bite are let through.', INK, False)], 32)
        fr.append(c.arr())
    gif(fr, 'topic5_slide', 8, 96, hold_last=24)

# FIGURE C0_exercise_film.gif  slide "Your turn: teach the boxing glove"
if want('exercise_film'):
    import glob
    f = sorted(glob.glob(ROOT + '/recordings/C0/film_*.jpg'))
    fr = [cv2.resize(cv2.imread(q)[..., ::-1], (800, 496), interpolation=cv2.INTER_AREA) for q in f]
    hit = 60
    gif(fr[hit:] + fr[:hit], 'exercise_film', 14, 128)
