"""C0, pictures of the topics 3, 4 and 5.   .venv/bin/python C0/C0_figures_2.py [name ...]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C0_draw import *  # noqa: E402,F403
from C0_methods import edges, two_middles  # noqa: E402

want = do_(sys.argv[1:])
GO1, BU1, BI1, PA1, BR1 = (first(k) for k in ('good', 'burnt', 'bite', 'pair', 'broken'))
G1 = first('good', crumbs=False)
F, L = NUM['features'], NUM['lists']


def raw_picture(i, seed, light='morning', ms=4.0, shift=1):
    r = recorded(light)[60 * (shift - 1) + i]
    return vision.Picture(np.dstack([r[..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), ms, seed)


# FIGURE C0_topic3_opener.png  opener of C0.3: a brush and dots
if want('topic3_opener'):
    c = Cv(940, 975, NIGHT)
    r = np.random.default_rng(4)
    s = 30
    yy, xx = np.mgrid[0:33, 0:32]
    big = np.hypot(xx - 12, yy - 19) < 10.4
    hole = (np.hypot((xx - 9), (yy - 16) * 0.8) < 1.6) | (np.hypot((xx - 15), (yy - 16) * 0.8) < 1.6) | ((np.abs(np.hypot(xx - 12, yy - 18) - 6) < 0.8) & (yy > 20.5))
    dots = (r.random(big.shape) < 0.13) & (xx + 0.75 * yy > 22) & ~big & (np.hypot(xx - 12, yy - 19) > 12)
    m = (big & ~hole) | dots
    for y in range(33):
        for x in range(32):
            if m[y, x]:
                c.rrect(x * s + 1, y * s + 1, s - 2, s - 2, 4, fill=WHITE if big[y, x] else (0.70, 0.75, 0.80))
    k = c.c
    k.save()
    k.translate(330, 215)
    k.rotate(-0.62)
    c.rrect(60, -26, 560, 52, 24, fill=AMB)
    c.rrect(-60, -70, 130, 140, 14, fill=SENSE)
    for q in range(9):
        c.rrect(-190, -66 + 15 * q, 140, 11, 4, fill=(0.93, 0.88, 0.74))
    k.restore()
    save(c, 'topic3_opener')

# FIGURE C0_topic3_noise.png  slide "The same belt twice: the numbers differ"
if want('topic3_noise'):
    c = card(1240, 690)
    for i in range(2):
        g = grey(raw_picture(G1, 900 + i))[76:81, 6:13]
        c.text(30 + 330 * i, 50, ('first', 'second')[i] + ' picture', 31, INK, True)
        numbers(c, g, 30 + 330 * i, 68, 43, 25)
    c.text(30, 344, 'the same 35 pixels of the belt,', 30, GRY)
    c.text(30, 380, 'nothing has moved', 30, GRY)
    g = np.concatenate([grey(raw_picture(G1, 900 + i))[72:94, 4:120].ravel() for i in range(4)])
    ax = Axes(c, 760, 100, 440, 440, 54, 84, 0, 0.125)
    ax.frame((55, 60, 65, 70, 75, 80), (0, .05, .1), 'Brightness', 'Share of the pixels', yf=lambda v: f'{100 * v:.0f}%')
    e = np.arange(54.5, 84, 1)
    ax.bars(e, np.histogram(g, e)[0] / len(g), SENSE)
    ax.vline(69, INK, 3, [10, 8])
    c.text(ax(69, 0)[0] + 12, 130, 'mean 69', 30, INK, True)
    c.line([ax(69 - 3.5, 0.045), ax(69 + 3.5, 0.045)], ACT, 6)
    c.rrect(ax(69, 0)[0] - 52, ax(0, 0.045)[1] - 60, 104, 46, 8, fill=WHITE)
    c.text(ax(69, 0)[0], ax(0, 0.045)[1] - 26, '± 3.5', 34, ACT, True, 'c')
    c.rrect(30, 430, 640, 226, 14, fill=WHITE)
    c.text(56, 480, 'Two of three pixels lie between', 31)
    c.text(56, 520, '65.5 and 72.5. The others lie further away.', 31)
    c.text(56, 584, 'With 1/4 of the light the dots begin:', 31, INK, True)
    c.text(56, 624, f"{NUM['dots']['1.0']:.1f}% of the belt turns white (red minus blue).", 31)
    print('share within 3.5', np.mean(np.abs(g - 69) <= 3.5))
    save(c, 'topic3_noise')

# FIGURE C0_topic3_nine.png  slide "Mean or median of nine neighbours"
if want('topic3_nine'):
    c = card(1240, 660)
    A9 = np.array([[69, 71, 66], [70, 240, 68], [72, 67, 69.0]])
    numbers(c, A9, 40, 90, 110, 40)
    c.rrect(40 + 110, 90 + 110, 110, 110, 6, stroke=ACT, lw=7)
    c.text(40, 60, 'nine neighbours', 33, INK, True)
    c.text(40, 470, 'the one in the', 30, GRY)
    c.text(40, 506, 'middle is wrong', 30, GRY)
    m, q = A9.mean(), np.median(A9)
    for j, (t, col) in enumerate((('Mean: add them, divide by nine', THINK), ('Median: put them in order, take the middle one', SENSE))):
        y = 40 + 300 * j
        c.rrect(430, y, 780, 280, 14, fill=WHITE)
        c.text(456, y + 48, t, 32, col, True)
    c.text(456, 160, f'{A9.sum():.0f} / 9 =', 38)
    c.rrect(650, 110, 130, 84, 8, fill=(m / 255,) * 3)
    c.text(715, 166, f'{m:.0f}', 40, WHITE, True, 'c')
    c.text(456, 250, 'One wrong number pulls the answer', 30, GRY)
    c.text(456, 286, 'up by 20.', 30, GRY)
    for i, v in enumerate(sorted(A9.ravel())):
        x = 456 + 80 * i
        c.rrect(x, 420, 74, 74, 6, fill=(v / 255,) * 3, stroke=SENSE if i == 4 else None, lw=8)
        c.text(x + 37, 468, f'{v:.0f}', 32, WHITE if v < 125 else INK, i == 4, 'c')
    c.text(456, 552, f'The answer is {q:.0f}. The wrong number', 30, GRY)
    c.text(456, 588, 'stands at the end and changes nothing.', 30, GRY)
    print('mean', m, 'median', q)
    save(c, 'topic3_nine')

# FIGURE C0_topic3_edge.png  slide "At an edge: one blurs, the other keeps"
if want('topic3_edge'):
    c = card(1240, 710)
    r = np.random.default_rng(8)
    im = np.full((24, 24), 69.0)
    im[:, 12:] = 142
    im += r.normal(0, 3.5, im.shape)
    for y, x in ((4, 4), (9, 7), (15, 3), (20, 8), (6, 17), (13, 20), (19, 16)):
        im[y, x] = 240 if x < 12 else 20
    a, b = cv2.blur(im.astype(np.float32), (3, 3), borderType=cv2.BORDER_REPLICATE), cv2.medianBlur(np.clip(im, 0, 255).astype(np.uint8), 3).astype(float)
    for i, (t, z) in enumerate((('as it comes', im), ('mean of nine', a), ('median of nine', b))):
        x = 30 + 402 * i
        put(c, z, x, 66, 376 / 24)
        c.text(x, 48, t, 33, (INK, THINK, SENSE)[i], True)
    ax = Axes(c, 100, 500, 760, 140, 6, 18, 50, 160, 27)
    ax.frame((), (69, 142), '', '')
    row = 11
    c.text(100, 486, 'brightness along one row', 29, GRY)
    ax.line(np.arange(6, 19), a[row, 6:19], THINK, 5)
    ax.line(np.arange(6, 19), b[row, 6:19], SENSE, 5)
    ax.dots(np.arange(6, 19), a[row, 6:19], 7, THINK)
    ax.dots(np.arange(6, 19), b[row, 6:19], 7, SENSE)
    c.text(880, 530, 'Mean: the step becomes', 30, THINK, True)
    c.text(880, 566, 'a ramp, dots become spots.', 30, THINK)
    c.text(880, 618, 'Median: dots are gone,', 30, SENSE, True)
    c.text(880, 654, 'the step stays a step.', 30, SENSE)
    save(c, 'topic3_edge')

# FIGURE C0_topic3_clean.png  slide "Result: too much cleaning rubs out the biscuit"
if want('topic3_clean'):
    c = Cv(2140, 640)
    p = picture(1, GO1)
    e = NUM['experiments']
    for i, (n, k, note) in enumerate(((0, '1 delivered', 'crumbs count as things'), (1, '2 clean 1', 'small crumbs are gone'), (2, '2 clean 2', 'all crumbs are gone'), (6, '2 clean 6', 'only a square is left'))):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 632, 18, fill=LT)
        t = see(p, dict(BRI, CLEAN=n))
        put(c, coloured(t[4]), x + 20, 76, 475 / 128)
        c.text(x + 20, 54, 'not cleaned' if n == 0 else f'{n} pixel' + ('s' if n > 1 else ''), 38, INK, True)
        c.text(x + 495, 54, f'{len(t[4])} thing' + ('' if len(t[4]) == 1 else 's'), 34, GRY, False, 'r')
        c.text(x + 20, 482, note, 32, INK)
        if n == 0:                                             # the result of the first run belongs to the exercise
            c.text(x + 20, 546, 'the program as delivered:', 32, GRY)
            c.text(x + 20, 596, 'your first run in the exercise', 32, GRY)
            continue
        c.text(x + 20, 546, f"{e[k]['thrown'][0]} good ones thrown away", 33, ACT if e[k]['thrown'][0] else GRN, True)
        c.text(x + 20, 596, f"{e[k]['passed'][0]} bad ones let through", 33, ACT, True)
        print(n, len(t[4]))
    save(c, 'topic3_clean')

# FIGURE C0_topic3_crumbs.png  slide "Small groups are crumbs"
if want('topic3_crumbs'):
    c = card(1240, 690)
    small, big = [], []
    for i in range(60):
        for t in see(picture(1, i), COL)[4]:
            (small if t.area < 300 else big).append(t.area)
    print(len(small), max(small), len(big), min(big))
    ax = Axes(c, 80, 90, 1120, 360, 1.5, 9000, 0, 50, 28, logx=True)
    ax.frame((2, 10, 100, 1000, 6000), (0, 10, 20, 30, 40, 50), 'Area of a thing in mm² (each step to the right: ten times as large)', 'Things in shift 1')
    e = np.geomspace(1.5, 9000, 30)
    ax.bars(e, np.histogram(small, e)[0], GRY)
    ax.bars(e, np.histogram(big, e)[0], CRUST)
    X = ax.vline(100, ACT, 5)
    c.text(X + 14, 120, '100 mm²', 32, ACT, True)
    c.text(ax(9, 0)[0], 120, f'{len(small)} crumbs', 34, GRY, True, 'c')
    c.text(ax(2000, 0)[0] - 60, 120, f'{len(big)} biscuits', 34, CRUST, True)
    c.text(80, 590, f'The largest crumb has {num(max(small))} mm², the smallest piece of biscuit {num(min(big))} mm².', 31)
    c.text(80, 632, 'Any limit between them gives the same answer.', 31, INK, True)
    save(c, 'topic3_crumbs')

# ---------------------------------------------------------------- topic 4
# FIGURE C0_topic4_opener.png  opener of C0.4: biscuit with a rubber band
if want('topic4_opener'):
    c = card(940, 975)
    biscuit(c, 470, 500, 370, 0.18, 'bite')
    pts = []
    for q in np.linspace(0, 2 * math.pi, 200):
        pts.append((470 + 384 * math.cos(q), 500 + 384 * math.sin(q)))
    a0, a1 = 0.18 - 0.86, 0.18 + 0.26
    pts = [(470 + 384 * math.cos(q), 500 + 384 * math.sin(q)) for q in np.linspace(a1, 2 * math.pi + a0, 200)]
    c.line(pts, ACT, 16, close=True)
    c.circ(470, 500, 13, fill=SENSE, stroke=WHITE, w=4)
    save(c, 'topic4_opener')

# FIGURE C0_topic4_numbers.png  slide "One group of pixels becomes seven numbers"
if want('topic4_numbers'):
    c = card(1240, 690)
    p = picture(1, BR1)
    t = see(p, GOOD)[4][0]
    k = 5.4
    a = arr(p)[14:92, 18:114]
    put(c, a, 30, 60, k)
    X = lambda mm: 30 + (mm / 1.5 + 63.5 + .5 - 18) * k
    Y = lambda mm: 60 + (47.5 + .5 - mm / 1.5 - 14) * k
    q = math.radians(t.angle)
    for s, col in ((t.length / 2, ACT),):
        c.line([(X(t.x - s * math.cos(q)), Y(t.y - s * math.sin(q))), (X(t.x + s * math.cos(q)), Y(t.y + s * math.sin(q)))], col, 6)
    s = t.width / 2
    c.line([(X(t.x + s * math.sin(q)), Y(t.y - s * math.cos(q))), (X(t.x - s * math.sin(q)), Y(t.y + s * math.cos(q)))], THINK, 6)
    c.circ(X(t.x), Y(t.y), 12, fill=SENSE, stroke=WHITE, w=4)
    rows = [('area', f'{num(t.area)} mm²', 'number of pixels × 2.25', INK), ('light', f'{t.light:.0f}', 'mean brightness', INK), ('x, y', f'{num(t.x, 1)}, {num(t.y, 1)} mm', 'the middle', SENSE), ('length', f'{t.length:.0f} mm', 'the longest way', ACT),
            ('width', f'{t.width:.0f} mm', 'across it', THINK), ('angle', f'{num(t.angle)}°', 'direction of the length', ACT), ('full', f'{100 * t.full:.0f}%', 'of the rubber band', INK)]
    for i, (n, v, w, col) in enumerate(rows):
        y = 40 + 88 * i
        c.rrect(590, y, 620, 78, 10, fill=WHITE)
        c.text(612, y + 50, n, 32, col, True)
        c.text(890, y + 50, v, 32, INK, True, 'r')
        c.text(912, y + 50, w, 28, GRY)
    c.text(30, 540, f'{num(t.area / 2.25)} pixels', 34, INK, True)
    c.text(30, 580, 'become eight numbers', 31, GRY)
    print(vars(t).keys(), t.holes, t.x, t.y)
    save(c, 'topic4_numbers')

# FIGURE C0_topic4_middle.png  slide "The middle: where would it balance?"
if want('topic4_middle'):
    c = card(1240, 640)
    p = picture(1, GO1)
    c.text(40, 60, 'balance it on a pencil', 33, INK, True)
    k = c.c
    k.save()
    k.translate(290, 250)
    k.scale(1, 0.32)
    biscuit(c, 0, 0, 170, 0.3)
    k.restore()
    c.line([(290, 312), (272, 356), (272, 560), (308, 560), (308, 356)], AMB, 3, close=True, fill=AMB)
    c.line([(290, 312), (272, 356), (308, 356)], INK, 3, close=True, fill=(0.95, 0.85, 0.68))
    ax = Axes(c, 660, 100, 440, 440, -0.75, 0.75, -0.75, 0.75)
    ax.frame((-0.75, 0, 0.75), (-0.75, 0, 0.75), 'mm, inside one pixel', '', lambda v: num(v, 2) if v else '0', lambda v: num(v, 2) if v else '0', grid=False)
    c.rrect(660, 100, 440, 440, 2, stroke=INK, lw=3)
    c.text(655, 60, '380 biscuits: how wrong is the middle?', 33, INK, True)
    r = []
    for s in range(1, 11):
        for i, q in enumerate(places(s)):
            if q['kind'] == 'good':
                t = see(picture(s, i), GOOD)[4][0]
                r.append((t.x - q['pieces'][0][1], t.y - q['pieces'][0][2]))
    for u, v in r:
        c.circ(*ax(u, v), 5, fill=SENSE, a=0.55)
    c.text(1096, 520, 'square: 1 pixel, 1.5 mm', 28, GRY, al='r')
    print('worst', max(math.hypot(*q) for q in r))
    save(c, 'topic4_middle')

# FIGURE C0_topic4_direction.png  slide "The direction: how does it lie?"
if want('topic4_direction'):
    c = card(1240, 640)
    for j in range(2):
        i = first('pair', 1, (0, 2)[j])
        p = picture(1, i)
        t = see(p, GOOD)[4][0]
        x0, y0, k = 30 + 440 * j, 70, 3.3
        put(c, arr(p), x0, y0, k)
        X, Y = x0 + (t.x / 1.5 + 64) * k, y0 + (48 - t.y / 1.5) * k
        q = math.radians(t.angle)
        s = t.length / 2 / 1.5 * k + 10
        c.line([(X - s * math.cos(q), Y + s * math.sin(q)), (X + s * math.cos(q), Y - s * math.sin(q))], ACT, 7)
        c.circ(X, Y, 11, fill=SENSE, stroke=WHITE, w=4)
        c.text(x0, 50, f'angle {num(t.angle)}°', 34, INK, True)
    c.text(30, 440, f"length {F['pair']['length'][0]:.0f} mm, width {F['pair']['width'][0]:.0f} mm", 32, INK, True)
    c.text(30, 484, f"40 pairs: the angle was wrong by less than 0.4°", 31, GRY)
    k = c.c
    k.save()
    k.translate(1070, 320)
    k.rotate(0.6)
    biscuit(c, -52, 0, 52, 0.4)
    biscuit(c, 50, 0, 52, 1.9)
    for s in (-1, 1):
        c.rrect(-46, s * 84 - 15, 92, 30, 8, fill=ACT)
    c.line([(-130, 0), (130, 0)], ACT, 4, dash=[12, 10])
    k.restore()
    c.text(1070, 540, 'the gripper closes', 30, GRY, al='c')
    c.text(1070, 576, 'across the length', 30, GRY, al='c')
    save(c, 'topic4_direction')

# FIGURE C0_topic4_round.png  slide "Careful: some things have no direction"
if want('topic4_round'):
    c = card(1240, 600)
    k = 0
    for n in range(3):
        i = first('good', 1, (0, 4, 7)[n])
        p, tr = picture(1, i), places(1)[i]['pieces'][0]
        t = see(p, GOOD)[4][0]
        cx, cy = round(t.x / 1.5 + 63.5), round(47.5 - t.y / 1.5)
        z, x0 = 270 / 50, 30 + 292 * n
        put(c, arr(p)[cy - 25:cy + 25, cx - 25:cx + 25], x0, 76, z)
        q, f = math.radians(t.angle), tr[3] + math.pi / 2
        c.line([(x0 + 135 - 128 * math.cos(q), 211 + 128 * math.sin(q)), (x0 + 135 + 128 * math.cos(q), 211 - 128 * math.sin(q))], ACT, 6)
        c.arrow(x0 + 135, 211, x0 + 135 + 112 * math.cos(f), 211 - 112 * math.sin(f), SENSE, 7, 24)
        c.text(x0, 54, f'{t.length:.1f} × {t.width:.1f} mm', 30, INK, True)
    many(c, 30, 400, [('Orange: ', ACT, True), ('the longest way. On a round thing this is chance.', INK, False)], 31)
    many(c, 30, 442, [('Teal: ', SENSE, True), ('where the top of the face is.', INK, False)], 31)
    c.rrect(916, 76, 294, 270, 12, fill=WHITE)
    c.line([(960, 260), (1166, 160)], GRY, 34)
    c.line([(960, 260), (1166, 160)], (0.72, 0.77, 0.81), 26)
    c.circ(1166, 160, 26, fill=(0.62, 0.67, 0.72), stroke=GRY, w=3)
    c.text(916, 54, 'a screw', 30, INK, True)
    c.text(1063, 326, '26° or 206°?', 32, ACT, True, 'c')
    c.text(30, 510, 'An axis has two ends. Where is the head of the screw?', 31, INK, True)
    c.text(30, 552, 'A second rule must say it: the head is on the wider side.', 31, GRY)
    save(c, 'topic4_round')

# FIGURE C0_topic4_full.png  slide "Result: a rubber band finds the bite"
if want('topic4_full'):
    c = card(1240, 720)
    for j, (key, x0, x1, w, name, f) in enumerate((('area', 2400, 3200, 25, 'Area in mm²', num), ('full', 0.915, 0.98, 0.002, 'Filled part of the rubber band', lambda v: f'{100 * v:.0f}%'))):
        ax = Axes(c, 80, 70 + 325 * j, 700, 200, x0, x1, 0, 62 if j == 0 else 120, 27)
        ax.frame((2400, 2600, 2800, 3000, 3200) if j == 0 else (0.92, 0.94, 0.96, 0.98), (0, 30, 60) if j == 0 else (0, 50, 100), name, 'Biscuits', f)
        e = np.arange(x0, x1 + w, w)
        ax.bars(e, np.histogram(L['good_' + key], e)[0], CRUST, 0.75)
        ax.bars(e, np.histogram(L['bite_' + key], e)[0], ACT, 0.75)
        if j:
            X = ax.vline(0.955, INK, 4, [12, 8])
            c.text(X - 14, ax.y + 30, 'limit 95.5%', 29, INK, True, 'r')
    c.text(590, 110, '380 good', 31, CRUST, True)
    c.text(100, 110, '60 with a bite', 31, ACT, True)
    c.text(810, 110, 'Area: the hills lie', 32, INK, True)
    c.text(810, 148, 'on top of each other.', 32, INK, True)
    tick(c, 830, 196, 20, False)
    c.text(810, 428, 'Rubber band: the hills', 32, INK, True)
    c.text(810, 466, 'lie side by side.', 32, INK, True)
    tick(c, 830, 514, 20)
    biscuit(c, 1100, 300, 84, -0.2, 'bite')
    c.line([(1100 + 90 * math.cos(q), 300 + 90 * math.sin(q)) for q in np.linspace(-0.2 + 0.28, 2 * math.pi - 0.2 - 0.88, 80)], ACT, 6, close=True)
    save(c, 'topic4_full')

# FIGURE C0_topic4_edges.png  slide "An edge: where the brightness jumps"
if want('topic4_edges'):
    c = card(1240, 690)
    p = picture(1, G1)
    g = grey(p)
    gx, gy, m = edges(g, 0.8)
    put(c, g, 30, 66, 4.0)
    y = 45
    put(c, 255 - np.clip(m * 9, 0, 255), 700, 66, 4.0)
    c.text(30, 48, 'brightness', 33, INK, True)
    c.text(700, 48, 'size of the jump (dark: large)', 33, INK, True)
    c.line([(30, 66 + (y + .5) * 4), (542, 66 + (y + .5) * 4)], ACT, 4)
    ax = Axes(c, 90, 500, 452, 130, 0, 128, 50, 165, 27)
    ax.frame((), (69, 142), '', '')
    ax.line(np.arange(128) + .5, g[y], INK, 3.5)
    c.text(90, 668, 'along the orange line', 29, GRY)
    bx = Axes(c, 760, 500, 452, 130, 0, 128, 0, 34, 27)
    bx.frame((), (0, 30), '', '')
    bx.line(np.arange(128) + .5, m[y], ACT, 4)
    c.text(760, 668, 'jump from pixel to pixel', 29, GRY)
    save(c, 'topic4_edges')

# FIGURE C0_topic4_circle.png  slide "Points vote for a circle"
if want('topic4_circle'):
    c = card(1240, 690)
    for j, i in enumerate((PA1, BR1)):
        p = picture(1, i)
        acc, rim, a, b = two_middles(p)
        x0 = 30 + 612 * j
        k = 4.4
        im = arr(p) * 0.55 + 90
        put(c, im, x0, 66, k)
        ys, xs = np.nonzero(rim)
        for yy, xx in list(zip(ys, xs))[::4]:
            c.circ(x0 + (xx + .5) * k, 66 + (yy + .5) * k, 4, fill=ACT)
        for q in (a, b) if j == 0 else (a,):
            X, Y = x0 + (q[0] + .5) * k, 66 + (q[1] + .5) * k
            c.circ(X, Y, 20 * k, stroke=SENSE, w=5)
            for u, v in ((14, 0), (0, 14)):
                c.line([(X - u, Y - v), (X + u, Y + v)], SENSE, 6)
        t = see(p, GOOD)[4][0]
        if j:
            X, Y = x0 + (t.x / 1.5 + 64) * k, 66 + (48 - t.y / 1.5) * k
            c.circ(X, Y, 11, fill=THINK, stroke=WHITE, w=4)
    c.text(30, 48, 'grown together: two middles', 33, INK, True)
    c.text(642, 48, 'broken: still one middle', 33, INK, True)
    C1 = MET['circles']
    many(c, 30, 540, [('Second middle: ', INK, True), (f"{100 * C1['second_to_first']['pair'][0]:.0f}% of the votes", INK, False)], 31)
    c.text(30, 580, f"of the first one. In single biscuits at most {100 * C1['second_to_first']['broken'][3]:.0f}%.", 31)
    many(c, 642, 540, [('Teal, by votes: ', SENSE, True), (f"{C1['middle_error_mm']['broken'][0]:.0f} mm wrong", INK, False)], 31)
    many(c, 642, 580, [('Violet, middle of the area: ', THINK, True), (f"{C1['centre_of_area_error_mm']['broken'][0]:.0f} mm", INK, False)], 31)
    c.text(30, 640, 'Every orange point votes for the places where the middle could be.', 31, GRY)
    save(c, 'topic4_circle')

# ---------------------------------------------------------------- topic 5
# FIGURE C0_topic5_opener.png  opener of C0.5: a biscuit and a ruler
if want('topic5_opener'):
    c = card(940, 975)
    biscuit(c, 470, 400, 320, -0.1)
    c.rrect(110, 770, 720, 130, 10, fill=AMB)
    for i in range(0, 61):
        x = 150 + 640 * i / 60
        c.line([(x, 770), (x, 770 + (56 if i % 10 == 0 else 40 if i % 5 == 0 else 24))], INK, 3 if i % 10 == 0 else 2)
        if i % 10 == 0:
            c.text(x, 872, str(i), 38, INK, True, 'c')
    for x in (150, 790):
        c.line([(x, 400), (x, 768)], ACT, 5, dash=[16, 12])
    save(c, 'topic5_opener')

# FIGURE C0_topic5_scale.png  slide "From pixels to millimetres"
if want('topic5_scale'):
    c = card(1240, 640)
    p = picture(1, G1)
    t = see(p, GOOD)[4][0]
    k = 4.4
    put(c, arr(p), 30, 60, k)
    c.line([(30, 520), (30 + 128 * k, 520)], INK, 4)
    for x in (30, 30 + 128 * k):
        c.line([(x, 506), (x, 534)], INK, 4)
    c.text(30 + 64 * k, 566, '128 pixels = 192 mm', 33, INK, True, 'c')
    n = round(t.area / 2.25)
    for i, (a, b) in enumerate((('one pixel is', '1.5 mm wide'), ('its area is', '1.5 × 1.5 = 2.25 mm²'), ('white pixels', num(n)), ('area of the biscuit', f'{num(n)} × 2.25 = {num(t.area)} mm²'), ('true area', f'{num(places(1)[G1]["area"])} mm²'))):
        y = 60 + 106 * i
        c.rrect(640, y, 570, 92, 12, fill=WHITE)
        c.text(664, y + 36, a, 28, GRY)
        c.text(664, y + 76, b, 34, SENSE if i == 4 else INK, True)
    save(c, 'topic5_scale')

# FIGURE C0_topic5_height.png  slide "The scale is right at one height only"
if want('topic5_height'):
    c = card(1240, 690)
    ox, oy, k = 330, 90, 1.1
    c.rrect(ox - 45, oy - 62, 90, 52, 8, fill=SENSE)
    c.rrect(ox - 18, oy - 12, 36, 22, 4, fill=INK)
    for s in (-1, 1):
        c.line([(ox, oy + 6), (ox + s * 96 * 1.25 * k * 1.45, oy + 6 + 500)], GRY, 2.5, dash=[10, 8])
    c.rrect(ox - 270, 590, 540, 26, 5, fill=BELT)
    c.rrect(ox - 70, 560, 140, 30, 8, fill=DOUGH, stroke=CRUST, lw=3)
    c.line([(ox + 210, oy + 6), (ox + 210, 560)], INK, 3)
    for y in (oy + 6, 560):
        c.line([(ox + 196, y), (ox + 224, y)], INK, 3)
    c.text(ox + 226, 330, '400 mm', 32, INK, True)
    c.text(ox - 250, 552, 'top of the biscuit', 28, GRY) if False else None
    c.text(60, 660, 'calibrated for the top of a biscuit', 30, GRY)
    rows = [('on the belt, 8 mm lower', 400 / 408), ('top of a biscuit', 1.0), ('on another biscuit, 8 mm higher', 400 / 392), ('on a box, 50 mm higher', 400 / 350)]
    c.text(700, 60, 'the same disc of 60 mm looks', 32, INK, True)
    for i, (t, f) in enumerate(rows):
        y = 84 + 142 * i
        c.rrect(690, y, 520, 128, 12, fill=WHITE)
        c.text(714, y + 40, t, 29, GRY)
        c.text(714, y + 96, f'{60 * f:.1f} mm wide', 36, INK, True)
        d = 100 * (f * f - 1)
        c.text(1186, y + 96, 'area ' + ('exact' if abs(d) < 1e-9 else ('+' if d > 0 else '−') + f'{abs(d):.0f}%'), 32, GRN if abs(d) < 1e-9 else ACT, True, 'r')
        print(t, 60 * f, d)
    save(c, 'topic5_height')

# FIGURE C0_topic5_subpixel.png  slide "Finer than a pixel"
if want('topic5_subpixel'):
    c = card(1240, 690)
    a, k = 3.35, 128
    cover = np.clip(np.arange(1, 8) - a, 0, 1)
    v = 69 + 73 * cover
    c.text(40, 54, 'the real edge lies inside pixel 4', 33, INK, True)
    for i in range(7):
        x = 40 + k * i
        c.rrect(x + 2, 80, k - 4, 100, 6, fill=BELT)
    c.c.rectangle(40 + a * k, 80, (7 - a) * k, 100)
    c.col(DOUGH)
    c.c.fill()
    for i in range(8):
        c.line([(40 + k * i, 80), (40 + k * i, 180)], WHITE, 3)
    c.line([(40 + a * k, 62), (40 + a * k, 330)], ACT, 6)
    c.text(40, 232, 'what the camera sends', 33, INK, True)
    for i in range(7):
        x = 40 + k * i
        c.rrect(x + 2, 250, k - 4, 100, 6, fill=(v[i] / 255,) * 3)
        c.text(x + k / 2, 314, f'{v[i]:.0f}', 38, WHITE if v[i] < 125 else INK, i == 3, 'c')
    c.rrect(40, 390, 896, 270, 14, fill=WHITE)
    c.text(66, 442, f'Belt 69, biscuit 142. Pixel 4 has {v[3]:.0f}.', 32)
    c.text(66, 492, f'({v[3]:.0f} − 69) / (142 − 69) = {(round(v[3]) - 69) / 73:.2f}', 34, INK, True)
    c.text(66, 542, f'So {100 * (round(v[3]) - 69) / 73:.0f}% of the pixel is biscuit:', 32)
    c.text(66, 582, f'the edge is at {4 - (round(v[3]) - 69) / 73:.2f} pixels.', 32)
    c.text(66, 634, 'Without this trick: 3 or 4.', 32, GRY)
    s = MET['subpixel']
    for i, (t, q, col) in enumerate((('whole pixels', s['whole_pixels'][1], GRY), ('with the trick', s['edge_pixels'][1], ACT))):
        y = 80 + 300 * i
        c.rrect(966, y, 250, 270, 14, fill=WHITE)
        c.text(990, y + 46, t, 30, col, True)
        c.text(990, y + 100, 'usual error', 28, GRY)
        c.text(990, y + 166, f'{q:.2f} px', 46, INK, True)
        c.text(990, y + 226, f'{1.5 * q:.2f} mm', 36, INK)
    save(c, 'topic5_subpixel')

# FIGURE C0_topic5_thirty.png  slide "The same biscuit thirty times"
if want('topic5_thirty'):
    c = card(1240, 640)
    T = NUM['thirty']
    ax = Axes(c, 60, 120, 1120, 330, 2560, 2840, 0, 12, 30)
    ax.frame((2600, 2650, 2700, 2750, 2800), (), 'Measured area in mm²')
    seen = {}
    for q in T['brightness_values']:
        k = round(q / 2.25)
        seen[k] = seen.get(k, 0) + 1
        c.circ(ax(q, 0)[0], 440 - 30 * (seen[k] - 1), 9, fill=ACT)
    X = ax.vline(T['truth'], SENSE, 6)
    c.text(X + 14, 160, f"true: {num(T['truth'])}", 34, SENSE, True)
    m = T['brightness'][0]
    c.text(ax(m, 0)[0] + 60, 200, 'thirty pictures', 32, ACT, True)
    c.text(ax(m, 0)[0] + 60, 240, f"{num(math.floor(T['brightness'][2] + .5))} to {num(math.floor(T['brightness'][3] + .5))}", 32, ACT)
    c.arrow(ax(m, 0)[0] + 20, 340, X - 8, 340, INK, 4, 18)
    c.arrow(X - 8, 340, ax(m, 0)[0] + 20, 340, INK, 4, 18)
    c.text((ax(m, 0)[0] + X) / 2 + 10, 326, f"always {num(T['truth'] - m)} too small", 32, INK, True, 'c')
    c.text(60, 60, 'brightness above 100, one biscuit, 30 pictures', 33, INK, True)
    c.text(60, 600, 'The smile and the dark rim are missing in every picture.', 32, GRY)
    print(T['brightness'], T['truth'])
    save(c, 'topic5_thirty')

# FIGURE C0_topic5_two.png  slide "Two kinds of mistakes"
if want('topic5_two'):
    c = card(1240, 690)
    e = np.arange(2450, 3151, 25)
    for j, (key, col, top, tt) in enumerate((('good_area', CRUST, 50, '380 good biscuits'), ('bite_area', ACT, 10, '60 biscuits with a bite'))):
        ax = Axes(c, 80, 110 + 260 * j, 1120, 190, 2450, 3150, 0, top)
        ax.frame((2500, 2600, 2700, 2800, 2900, 3000, 3100) if j else (), (0, top // 2, top), 'Area in mm²' if j else '', '')
        h = np.histogram(L[key], e)[0]
        wrong = (e[:-1] < 2700) if j == 0 else (e[:-1] >= 2700)
        ax.bars(e, np.where(wrong, 0, h), col, 0.33)
        ax.bars(e, np.where(wrong, h, 0), col)
        c.text(1196, 146 + 260 * j, tt, 31, col, True, 'r')
    X = ax(2700, 0)[0]
    c.line([(X, 64), (X, 560)], INK, 6)
    c.text(X, 50, 'limit 2,700', 33, INK, True, 'c')
    c.arrow(X - 110, 40, X - 200, 40, GRY, 4, 18)
    c.text(X - 212, 50, 'glove', 32, GRY, True, 'r')
    c.arrow(X + 110, 40, X + 200, 40, GRY, 4, 18)
    c.text(X + 212, 50, 'tray', 32, GRY, True)
    at = NUM['limit']['at'].index(2700)
    a, q = NUM['limit']['thrown'][at], NUM['limit']['passed'][at]
    many(c, 80, 668, [(f'{a} of 380', CRUST, True), (' good ones are thrown away.   ', INK, False), (f'{q} of 60', ACT, True), (' with a bite are let through.', INK, False)], 32)
    save(c, 'topic5_two')

# FIGURE C0_topic5_limit.png  slide "Result: one falls, the other rises"
if want('topic5_limit'):
    c = card(1240, 690)
    ax = Axes(c, 110, 70, 900, 480, 2500, 2950, 0, 400)
    ax.frame((2500, 2600, 2700, 2800, 2900), (0, 100, 200, 300, 400), 'Limit for the area in mm²', '')
    at = NUM['limit']['at']
    ax.line(at[10:56], NUM['limit']['thrown'][10:56], CRUST, 7)
    ax.line(at[10:56], NUM['limit']['passed'][10:56], ACT, 7)
    c.text(1024, ax(0, 345)[1], 'good ones', 32, CRUST, True)
    c.text(1024, ax(0, 345)[1] + 36, 'thrown away', 32, CRUST, True)
    c.text(1024, ax(0, 345)[1] + 72, '(of 380)', 28, GRY)
    c.text(1024, ax(0, 20)[1] - 30, 'bites', 32, ACT, True)
    c.text(1024, ax(0, 20)[1] + 6, 'let through', 32, ACT, True)
    c.text(1024, ax(0, 20)[1] + 42, '(of 60)', 28, GRY)
    for v in (2700, 2800):
        i = at.index(v)
        ax.vline(v, GRY, 2.5, [8, 8])
        for key, col in (('thrown', CRUST), ('passed', ACT)):
            X, Y = ax(v, NUM['limit'][key][i])
            c.circ(X, Y, 10, fill=col, stroke=WHITE, w=3)
            if (v, key) == (2700, 'passed'):
                c.text(X + 16, Y + 27, str(NUM['limit'][key][i]), 30, col, True)
            else:
                c.text(X - 14, Y - 20, str(NUM['limit'][key][i]), 34, col, True, 'r')
    save(c, 'topic5_limit')

# FIGURE C0_topic5_cost.png  slide "What does a mistake cost?"
if want('topic5_cost'):
    c = card(1240, 690)
    at = np.array(NUM['limit']['at'])
    for j, price in enumerate((1, 10)):
        x = 90 + 600 * j
        q = NUM[f'cost_{price}']
        top = 200 if price == 1 else 700
        ax = Axes(c, x, 130, 500, 400, 2500, 2900, 0, top)
        ax.frame((2500, 2600, 2700, 2800, 2900), tuple(range(0, top + 1, top // 4 if price == 1 else 175))if price == 1 else (0, 200, 400, 600), 'Limit in mm²', '')
        k = (at >= 2500) & (at <= 2900) & (np.array(q['curve']) <= top)
        ax.line(at[k], np.array(q['curve'])[k], INK, 6)
        X, Y = ax(q['best'], q['cost'])
        c.circ(X, Y, 13, fill=SENSE, stroke=WHITE, w=4)
        c.text(X, Y + 54, f"{num(q['best'])}: cost {q['cost']}", 32, SENSE, True, 'c')
        c.text(x - 60, 48, 'a bad one in the tray costs', 30, GRY)
        c.text(x - 60, 88, 'as much as one good biscuit' if price == 1 else 'as much as ten good biscuits', 32, INK, True)
    save(c, 'topic5_cost')

# FIGURE C0_topic5_shifts.png  slide "One shift is a small sample"
if want('topic5_shifts'):
    c = card(1240, 690)
    e = NUM['experiments']
    cost = {k: [a + 10 * b for a, b in zip(e['5 ' + k]['thrown'], e['5 ' + k]['passed'])] for k in ('2700', '2800')}
    ax = Axes(c, 90, 80, 1110, 420, 0.4, 10.6, 0, 50, 30)
    ax.frame(range(1, 11), (0, 10, 20, 30, 40, 50), 'Shift', 'Cost of the mistakes in one shift')
    for s in range(10):
        for j, (k, col) in enumerate((('2700', ACT), ('2800', SENSE))):
            X, Y = ax(s + 1 + (j - 1) * 0.36 + 0.02, cost[k][s])
            w = ax(0.34, 0)[0] - ax(0, 0)[0]
            c.rrect(X, Y, w, ax(0, 0)[1] - Y, 4, fill=col)
            c.text(X + w / 2, Y - 10, str(cost[k][s]), 27, col, True, 'c')
    many(c, 90, 616, [('Limit 2,700: ', ACT, True), (f"{sum(cost['2700'])} together", INK, False), ('        Limit 2,800: ', SENSE, True), (f"{sum(cost['2800'])} together", INK, False)], 34)
    c.text(90, 660, 'Shift 1 alone votes for 2,700. Ten shifts together vote for 2,800.', 32, INK, True)
    save(c, 'topic5_shifts')
