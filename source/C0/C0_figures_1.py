"""C0, pictures of the opening and of the topics 1 and 2.   .venv/bin/python C0/C0_figures_1.py [name ...]
All camera pictures are recorded pictures of the exercise, all masks come from its program parts."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C0_draw import *  # noqa: E402,F403

want = do_(sys.argv[1:])
G1, B1, X1 = first('good', crumbs=False), first('burnt', crumbs=False), first('bite', crumbs=False)
V = NUM['colours']


# FIGURE C0_opening_job.png  slide "The job: a boxing glove that can see"
if want('opening_job'):
    c = card(1240, 730)
    h = photo(c, 'scene', 0, 0, 1240, (0.0, 0.08, 1.0, 0.89))
    for t, x, y, px, py, col in (('camera', 60, 30, 366, 45, SENSE), ('boxing glove', 700, 120, 640, 228, ACT), ('tray for good ones', 930, 200, 1000, 290, GRN), ('bin for bad ones', 40, 530, 330, 530, GRY)):
        c.c.select_font_face('Carlito', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD)
        c.c.set_font_size(30)
        w = c.c.text_extents(t)[4] + 32
        ex = x + w if px > x + w else x + w / 2 if px > x else x
        c.line([(ex, y + 23), (px, py)], col, 4)
        c.rrect(x, y, w, 46, 12, fill=col)
        c.text(x + 16, y + 34, t, 30, WHITE, True)
    c.rrect(0, 612, 1240, 118, 0, fill=LT)
    for x, kind, n, words, bake in ((50, 'good', '38', 'good', 1), (240, 'pair', '4 × 2', 'grown together', 1), (610, 'burnt', '6', 'burnt', 0.35), (790, 'broken', '6', 'broken', 1), (990, 'bite', '6', 'with a bite', 1)):
        if kind == 'pair':
            biscuit(c, x + 62, 670, 36, 0.3)
        biscuit(c, x, 670, 36, -0.1, kind if kind in ('broken', 'bite') else 'good', bake)
        x += 62 if kind == 'pair' else 0
        c.text(x + 48, 666, n, 32, INK, True)
        c.text(x + 48, 700, words, 28, GRY)
    save(c, 'opening_job')

# FIGURE C0_topic1_opener.png  opener of C0.1: one biscuit, half picture, half numbers
if want('topic1_opener'):
    c = card(940, 975)
    p = picture(1, G1)
    a = arr(p)
    t = see(p, COL)[4][0]
    cx, cy = round(t.x / 1.5 + 63.5), round(47.5 - t.y / 1.5)
    q = a[cy - 24:cy + 24, cx - 23:cx + 23]
    small = q[::3, ::3]
    s = 56
    x0, y0 = (940 - 46 / 3 * s) / 2, 40
    put(c, q, x0, y0 + 6, s / 3, frame=False)
    half = small.shape[1] // 2
    c.c.rectangle(x0 + half * s, 0, 940, 975)
    c.col(LT)
    c.c.fill()
    numbers(c, small[:, half:], x0 + half * s, y0, s, 25)
    save(c, 'topic1_opener')

# FIGURE C0_topic1_table.png  slide "A picture is a table of numbers"
if want('topic1_table'):
    c = card(1240, 690)
    p = picture(1, G1)
    g = grey(p)
    t = see(p, COL)[4][0]
    put(c, arr(p), 30, 80, 4.1)
    c.text(30, 54, '128 × 96 pixels', 32, INK, True)
    q = cv2.GaussianBlur(np.where(cv2.erode(mask_of(see(p, COL)[2]).astype(np.uint8), np.ones((7, 7))) > 0, g, 200), (5, 5), 0)
    dark = np.unravel_index(q.argmin(), q.shape)
    y0, x0 = dark[0] - 5, dark[1] - 5
    c.line([(30 + x0 * 4.1, 80 + y0 * 4.1), (30 + (x0 + 11) * 4.1, 80 + y0 * 4.1), (30 + (x0 + 11) * 4.1, 80 + (y0 + 11) * 4.1), (30 + x0 * 4.1, 80 + (y0 + 11) * 4.1)], ACT, 5, close=True)
    for q, r in (((x0 + 11) * 4.1 + 30, y0 * 4.1 + 80), ((x0 + 11) * 4.1 + 30, (y0 + 11) * 4.1 + 80)):
        c.line([(q, r), (600, 40 if r < y0 * 4.1 + 100 else 40 + 11 * 56)], ACT, 2.5, dash=[10, 8])
    numbers(c, g[y0:y0 + 11, x0:x0 + 11], 600, 40, 56, 27)
    c.text(30, 540, 'One eye of the biscuit,', 30)
    c.text(30, 576, 'as the program gets it:', 30)
    c.text(30, 612, '0 is black, 255 is white.', 30)
    save(c, 'topic1_table')

# FIGURE C0_topic1_rgb.png  slide "Three numbers for each pixel"
if want('topic1_rgb'):
    c = card(1240, 640)
    for i, (name, key, bake) in enumerate((('belt', 'belt', 0), ('good biscuit', 'good', 1), ('burnt biscuit', 'burnt', 0.35))):
        x = 30 + 402 * i
        v = [int(q + 0.5) for q in V['morning'][key]['rgb']]
        c.rrect(x, 28, 376, 584, 14, fill=WHITE)
        c.rrect(x + 24, 52, 90, 90, 10, fill=tuple(q / 255 for q in v))
        c.text(x + 132, 110, name, 34, INK, True)
        for j, (n, col) in enumerate((('red', (0.80, 0.16, 0.12)), ('green', (0.16, 0.55, 0.28)), ('blue', (0.13, 0.36, 0.78)))):
            y = 176 + 84 * j
            c.text(x + 24, y + 36, n, 29, col, True)
            c.rrect(x + 112, y, 180, 50, 6, fill=LT)
            c.rrect(x + 112, y, max(8, 180 * v[j] / 255), 50, 6, fill=col)
            c.text(x + 304, y + 36, str(v[j]), 32, INK, True)
        c.line([(x + 24, 440), (x + 352, 440)], LINE, 2)
        c.text(x + 24, 490, 'brightness = mean', 29, GRY)
        c.text(x + 24, 574, f"({v[0]} + {v[1]} + {v[2]}) / 3", 27, GRY)
        c.text(x + 352, 578, str(round(sum(V['morning'][key]['rgb']) / 3)), 58, INK, True, 'r')
    save(c, 'topic1_rgb')

# FIGURE C0_topic1_hidden.png  slide "Result: the burnt biscuit hides"
if want('topic1_hidden'):
    c = card(1240, 690)
    p = picture(1, B1)
    put(c, arr(p), 30, 70, 2.9)
    put(c, grey(p), 30, 395, 2.9)
    c.text(30, 50, 'camera', 30, INK, True)
    c.text(30, 383, 'brightness only', 30, INK, True)
    ax = Axes(c, 500, 90, 690, 440, 30, 180, 0, 2500)
    ax.frame((40, 80, 120, 160), (0, 500, 1000, 1500, 2000, 2500), 'Brightness of the pixel', 'Pixels')
    white = mask_of(see(p, COL)[2])
    g = grey(p)
    e = np.arange(30, 181, 3)
    ax.bars(e, np.histogram(g, e)[0], (0.35, 0.47, 0.72))
    ax.bars(e, np.histogram(g[white], e)[0], BURNT)
    c.text(880, 150, f'all pixels of the picture', 30, (0.22, 0.33, 0.60), True)
    c.text(880, 190, f'only the burnt biscuit', 30, BURNT, True)
    c.text(880, 262, 'one hill, not two', 34, ACT, True)
    save(c, 'topic1_hidden')

# FIGURE C0_topic1_exposure.png  slide "Too dark, too bright"
if want('topic1_exposure'):
    c = card(1240, 690)
    for i, (ms, t, col) in enumerate(((1, 'too dark', ACT), (4, 'good', GRN), (16, 'too bright', ACT))):
        x = 30 + 402 * i
        p = picture(1, G1, exposure=float(ms))
        put(c, arr(p), x, 74, 2.94)
        c.text(x, 52, f'{ms} ms', 34, INK, True)
        c.text(x + 376, 52, t, 32, col, True, 'r')
        ax = Axes(c, x + 6, 412, 364, 180, 0, 260, 0, 420, 27)
        e = np.arange(0, 261, 5)
        ax.bars(e, np.histogram(grey(p), e)[0], SENSE)
        ax.frame((0, 100, 200), ())
        if i == 1:
            c.text(x + 188, 676, 'Brightness of the pixel', 29, INK, al='c')
        if i == 0:
            c.text(x + 92, 400, 'number of pixels', 27, GRY)
    save(c, 'topic1_exposure')

# FIGURE C0_topic1_full.png  slide "What is full stays full"
if want('topic1_full'):
    c = card(1240, 640)
    v = [round(q) for q in V['morning']['good']['rgb']]
    for i, f in enumerate((1, 2, 4)):
        x = 60 + 395 * i
        w = [q * f for q in v]
        c.text(x, 58, f'{4 * f} ms', 36, INK, True)
        full = [min(255, q) for q in w]
        c.rrect(x + 170, 22, 160, 50, 8, fill=tuple(q / 255 for q in full), stroke=LINE)
        base, s = 520, 0.55
        for j, (n, col) in enumerate((('red', (0.80, 0.16, 0.12)), ('green', (0.16, 0.55, 0.28)), ('blue', (0.13, 0.36, 0.78)))):
            X = x + 115 * j
            c.rrect(X, base - full[j] * s * 1.0, 84, full[j] * s, 4, fill=col)
            if w[j] > 255:
                c.c.set_dash([8, 7])
                c.c.rectangle(X + 2, base - w[j] * s, 80, (w[j] - 255) * s)
                c.col(col, 0.8)
                c.c.set_line_width(3)
                c.c.stroke()
                c.c.set_dash([])
            c.text(X + 42, base - 14 if full[j] * s > 40 else base - 50, str(full[j]), 32, WHITE, True, 'c')
        c.text(x, 566, 'red minus blue', 29, GRY)
        c.text(x + 330, 572, str(full[0] - full[2]), 44, INK if full[0] - full[2] else ACT, True, 'r')
        c.line([(x - 12, base - 255 * s), (x + 330, base - 255 * s)], ACT, 3, dash=[14, 8])
    c.text(60, 520 - 255 * 0.55 - 14, 'largest number: 255', 29, ACT, True)
    save(c, 'topic1_full')

# FIGURE C0_topic1_sun.png  slide "In the afternoon the sun comes in"
if want('topic1_sun'):
    c = card(1240, 720)
    h = photo(c, 'sun', 0, 0, 1240, (0.0, 0.36, 0.98, 0.72))
    L = [('belt in the shade', 69, BELT), ('burnt biscuit, shade', 65, BURNT), ('belt in the sun', V['sun']['belt']['brightness'][0], tuple(q / 255 for q in V['sun']['belt']['rgb'])),
         ('burnt biscuit, sun', V['sun']['burnt']['brightness'][0], tuple(q / 255 for q in V['sun']['burnt']['rgb'])), ('good biscuit, shade', V['morning']['good']['brightness'][0], BISCUIT),
         ('good biscuit, sun', V['sun']['good']['brightness'][0], tuple(q / 255 for q in V['sun']['good']['rgb']))]
    y = h + 26
    for i, (t, v, col) in enumerate(L):
        Y = y + 60 * i
        c.text(30, Y + 35, t, 31)
        c.rrect(350, Y, 780 * v / 255, 46, 6, fill=col, stroke=GRY, lw=1.5)
        c.text(350 + 780 * v / 255 + 14, Y + 35, f'{v:.0f}', 33, ACT if 130 < v < 150 else INK, True)
    c.line([(870, y + 128), (884, y + 128), (884, y + 4 * 60 + 40), (870, y + 4 * 60 + 40)], ACT, 4)
    c.text(904, y + 3 * 60 + 36, 'nearly the same', 32, ACT, True)
    save(c, 'topic1_sun')

# FIGURE C0_topic1_lights.png  slide "Half of the program is the light"
if want('topic1_lights'):
    c = Cv(2140, 640)
    for i, (t, w1, w2) in enumerate((('A hood', 'keeps the sun and other', 'lamps away'), ('A strong lamp', 'then a short exposure', 'is enough'), ('Light from below', 'makes a black outline', 'on a white ground'), ('Light from the side', 'makes shadows: scratches', 'and letters show up'))):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 632, 18, fill=LT)
        c.text(x + 28, 54, t, 38, INK, True)
        c.text(x + 28, 572, w1, 31, GRY)
        c.text(x + 28, 610, w2, 31, GRY)
        mx, by = x + 257, 440
        belt = BELT if i != 2 else (0.97, 0.95, 0.86)
        c.rrect(x + 40, by, 435, 26, 6, fill=belt, stroke=INK, lw=2)
        cam = lambda a, b: (c.rrect(a - 34, b - 28, 68, 44, 8, fill=SENSE), c.rrect(a - 15, b + 16, 30, 20, 4, fill=INK))
        ray = lambda pts, a=0.35: poly(c, pts, (1, 0.80, 0.30), a)
        if i == 0:
            ray([(x + 60, 90), (x + 150, 90), (mx - 126, 300), (mx - 126, 438), (x + 44, 438)])
            c.rrect(mx - 120, 190, 240, 214, 10, fill=(0.72, 0.77, 0.81), stroke=INK, lw=4)
            ray([(mx - 30, 240), (mx + 30, 240), (mx + 100, 402), (mx - 100, 402)], 0.55)
            cam(mx, 206)
            c.circ(x + 90, 118, 34, fill=AMB)
        elif i == 1:
            cam(mx, 130)
            for s in (-1, 1):
                ray([(mx + s * 122, 172), (mx + s * 198, 172), (mx + s * 40, 438), (mx - s * 62, 438)], 0.5)
                c.rrect(mx + s * 160 - 44, 128, 88, 46, 10, fill=AMB)
        elif i == 2:
            cam(mx, 130)
            for k in range(6):
                ray([(x + 60 + 68 * k, by), (x + 100 + 68 * k, by), (x + 112 + 68 * k, 330), (x + 48 + 68 * k, 330)], 0.4)
            c.rrect(x + 60, by + 34, 395, 30, 8, fill=AMB)
        else:
            cam(mx, 130)
            ray([(x + 58, 392), (x + 58, 424), (mx + 210, 438), (mx + 210, 418)], 0.75)
            c.rrect(x + 26, 372, 44, 60, 8, fill=AMB)
        if i == 3:
            c.rrect(mx - 90, by - 24, 180, 24, 6, fill=(0.62, 0.67, 0.72))
            for s in (-46, 4, 40):
                c.line([(mx + s, by - 24), (mx + s + 7, by - 15), (mx + s + 14, by - 24)], INK, 4)
        else:
            c.rrect(mx - 62, by - 20, 124, 20, 7, fill=DOUGH if i != 2 else NIGHT, stroke=CRUST if i != 2 else NIGHT, lw=3)
    save(c, 'topic1_lights')

# ---------------------------------------------------------------- topic 2
# FIGURE C0_topic2_opener.png  opener of C0.2: half picture, half black and white
if want('topic2_opener'):
    c = Cv(940, 975, NIGHT)
    p = picture(1, first('bite', crumbs=False))
    t = see(p, COL)[4][0]
    cx, cy = round(t.x / 1.5 + 63.5), round(47.5 - t.y / 1.5)
    q, m = arr(p)[cy - 26:cy + 26, cx - 25:cx + 25], bw(mask_of(see(p, BRI)[2]))[cy - 26:cy + 26, cx - 25:cx + 25]
    q = np.where((np.arange(50) < 25)[None, :, None], q, m)
    put(c, q, 0, 0, 18.8, frame=False)
    c.line([(470, 0), (470, 975)], ACT, 6)
    save(c, 'topic2_opener')

# FIGURE C0_topic2_three.png  slide "Result: 60, 100 and 140"
if want('topic2_three'):
    c = card(1240, 650)
    p = picture(1, G1)
    for i, (T, a, b) in enumerate(((60, 'The belt is white too:', 'one huge thing'), (100, 'The biscuit is one thing.', 'Its smile is missing'), (140, 'The biscuit falls', 'into pieces'))):
        x = 30 + 402 * i
        th = see(p, dict(BRI, THRESHOLD=T))
        put(c, bw(mask_of(th[2])), x, 76, 2.94)
        c.text(x, 54, f'above {T}', 34, INK, True)
        tick(c, x + 356, 42, 18, T == 100)
        c.text(x, 410, f'largest thing: {num(th[4][0].area)} mm²', 30, INK, True)
        c.text(x, 448, f'{len(th[4])} thing{"s" if len(th[4]) > 1 else ""}', 30, INK)
        c.text(x, 506, a, 30, GRY)
        c.text(x, 542, b, 30, GRY)
    c.text(30, 616, f'True area of this biscuit: {num(places(1)[G1]["area"])} mm²', 30, SENSE, True)
    save(c, 'topic2_three')

# FIGURE C0_topic2_otsu.png  slide "Let the program choose the threshold"
if want('topic2_otsu'):
    c = card(1240, 720)
    p = picture(1, G1)
    v = np.array(p.brightness)
    T = vision.automatic(p.brightness)
    ax = Axes(c, 110, 70, 1090, 270, 40, 190, 0, 500)
    ax.frame((), (0, 200, 400), '', 'Pixels (the hill of the belt is cut off)')
    e = np.arange(40, 191, 2)
    h = np.histogram(v, e)[0]
    ax.bars(e, h, (0.35, 0.47, 0.72))
    ax.bars(e[e > T - 1], h[e[:-1] > T - 1], BISCUIT)
    c.text(ax(76, 0)[0] + 20, 130, 'belt', 32, (0.22, 0.33, 0.60), True)
    c.text(ax(152, 0)[0], 200, 'biscuit', 32, CRUST, True)
    X = ax.vline(T + .5, ACT, 5)
    bx = Axes(c, 110, 420, 1090, 200, 40, 190, 0, 1.08)
    xs, ys = np.arange(41, 190), []
    for t in xs:
        a, b = v[v <= t], v[v > t]
        ys.append(len(a) * len(b) * (a.mean() - b.mean()) ** 2 if len(a) and len(b) else 0)
    ys = np.array(ys) / max(ys)
    bx.frame((50, 75, 100, 125, 150, 175), (0, 1), 'Threshold', 'How well are the two groups parted?')
    bx.line(xs, ys, THINK, 5)
    c.line([(X, 340), (X, 620)], ACT, 4, dash=[12, 8])
    c.circ(X, bx(0, 1)[1], 11, fill=ACT, stroke=WHITE)
    c.text(X + 22, bx(0, 1)[1] + 42, f'best: {T}', 34, ACT, True)
    save(c, 'topic2_otsu')

# FIGURE C0_topic2_nothing.png  slide "It gives an answer even if there is nothing to part"
if want('topic2_nothing'):
    c = card(1240, 600)
    p = picture(1, B1)
    r = see(p, dict(BRI, THRESHOLD=None))
    put(c, arr(p), 30, 80, 4.45)
    put(c, bw(mask_of(r[2])), 640, 80, 4.45)
    c.text(30, 56, 'a burnt biscuit', 34, INK, True)
    c.text(640, 56, f'automatic threshold: {r[1]}', 34, INK, True)
    m = mask_of(r[2])
    c.text(30, 560, 'belt 69, biscuit about 65', 31, GRY)
    c.text(640, 560, f'{100 * m.mean():.0f}% of all pixels are white, {len(r[4])} things', 31, ACT, True)
    print('nothing', r[1], m.mean(), len(r[4]))
    save(c, 'topic2_nothing')

# FIGURE C0_topic2_colour.png  slide "Compare another number: red minus blue"
if want('topic2_colour'):
    c = card(1240, 720)
    a, b = picture(1, G1), picture(1, B1)
    for i, (p, t) in enumerate(((a, 'good'), (b, 'burnt'))):
        put(c, rmb(p)[6:86, 14:114] + 128, 30 + 330 * i, 60, 3.0)
        c.text(30 + 330 * i, 44, t, 31, INK, True)
    c.text(710, 100, 'red minus blue', 34, INK, True)
    c.text(710, 146, 'bright: more red than blue', 30, GRY)
    c.text(710, 182, 'dark: more blue than red', 30, GRY)
    y = 226
    for t, v, col in (('belt', V['morning']['belt'], (0.22, 0.33, 0.60)), ('burnt', V['morning']['burnt'], BURNT), ('good', V['morning']['good'], CRUST)):
        q = [int(k + 0.5) for k in v['rgb']]
        d = round(v['red_minus_blue'][0])
        many(c, 710, y, [(t + ':  ', col, True), (f'{q[0]} − {q[2]} = ', INK, False), (num(d), INK, True)], 30)
        y += 36
    ax = Axes(c, 100, 370, 1100, 250, -100, 130, 0, 400)
    ax.frame((-100, -50, 0, 50, 100), (0, 200, 400), 'Red minus blue', 'Pixels of both pictures (the hill of the belt is cut off)')
    ma, mb = mask_of(see(a, COL)[2]), mask_of(see(b, COL)[2])
    e = np.arange(-100, 131, 3)
    ax.bars(e, np.histogram(np.concatenate([rmb(a)[~ma], rmb(b)[~mb]]), e)[0], (0.35, 0.47, 0.72))
    ax.bars(e, np.histogram(np.concatenate([rmb(a)[ma], rmb(b)[mb]]), e)[0], CRUST)
    ax.bars(e, np.histogram(rmb(b)[mb], e)[0], BURNT)
    X = ax.vline(0, ACT, 5)
    c.text(X + 14, 396, 'threshold 0', 30, ACT, True)
    save(c, 'topic2_colour')


# FIGURE C0_topic2_hsv.png  slide "Which colour, how strong, how bright?"
def hsv(q):
    r, g, b = [k / 255 for k in q]
    M, m = max(r, g, b), min(r, g, b)
    d = M - m
    h = 0 if d == 0 else 60 * (((g - b) / d) % 6 if M == r else (b - r) / d + 2 if M == g else (r - g) / d + 4)
    return h, d / M if M else 0, M


if want('topic2_hsv'):
    c = card(1240, 690)
    R0, o = 285, (330, 350)
    n = 2 * R0 + 1
    yy, xx = np.mgrid[-R0:R0 + 1, -R0:R0 + 1]
    rr, hh = np.hypot(xx, yy) / R0, (np.degrees(np.arctan2(-yy, xx)) % 360) / 2
    im = cv2.cvtColor(np.dstack([hh, np.clip(rr, 0, 1) * 255, np.full_like(hh, 225)]).astype(np.uint8), cv2.COLOR_HSV2RGB).astype(float)
    im[rr > 1] = [round(255 * q) for q in LT]
    put(c, im, o[0] - R0, o[1] - R0, 1, frame=False)
    c.circ(*o, R0, stroke=GRY, w=3)
    P_ = [('belt', V['morning']['belt']['rgb'], (0.22, 0.33, 0.60)), ('belt in the sun', V['sun']['belt']['rgb'], (0.22, 0.33, 0.60)), ('good biscuit', V['morning']['good']['rgb'], CRUST), ('burnt biscuit', V['morning']['burnt']['rgb'], BURNT)]
    c.text(700, 60, '', 30)
    for i, t in enumerate(('hue', 'saturation', 'value')):
        c.text(930 + 118 * i, 66, t, 28, GRY, True, 'c')
    for i, (t, q, col) in enumerate(P_):
        h, s, v = hsv(q)
        a = math.radians(h)
        X, Y = o[0] + R0 * s * math.cos(a), o[1] - R0 * s * math.sin(a)
        c.circ(X, Y, 17, fill=tuple(k / 255 for k in q), stroke=INK, w=4)
        c.text(X, Y + 9, str(i + 1), 26, WHITE, True, 'c')
        y = 90 + 105 * i
        c.rrect(650, y, 560, 90, 12, fill=WHITE)
        c.rrect(664, y + 14, 62, 62, 8, fill=tuple(k / 255 for k in q))
        c.text(695, y + 56, str(i + 1), 32, WHITE, True, 'c')
        tt = t.split(' in ')
        c.text(740, y + (40 if len(tt) > 1 else 56), tt[0], 29, INK, True)
        if len(tt) > 1:
            c.text(740, y + 72, 'in ' + tt[1], 27, GRY)
        for j, k in enumerate((f'{h:.0f}°', f'{100 * s:.0f}%', f'{100 * v:.0f}%')):
            c.text(930 + 118 * j, y + 56, k, 32, INK, j == 0, 'c')
        print(t, h, s, v)
    c.text(650, 555, 'Hue: which colour? An angle on the wheel.', 29)
    c.text(650, 593, 'Saturation: how strong? Middle: grey.', 29)
    c.text(650, 631, 'Value: how bright? The largest of the three.', 29)
    save(c, 'topic2_hsv')

# FIGURE C0_topic2_sun.png  slide "The sun again: brightness fails, colour works"
if want('topic2_sun'):
    c = card(1240, 690)
    i = [k for k, p in enumerate(places(1)) if p['kind'] == 'good' and 30 <= k <= 40][0]
    p = picture(1, i, 'sun')
    A_, B_, C_ = see(p, dict(BRI, IGNORE=100)), see(p, dict(BRI, IGNORE=100, THRESHOLD=None)), see(p, dict(COL, IGNORE=100))
    s = 2.94
    put(c, arr(p), 30, 76, s)
    c.text(30, 54, 'camera', 34, INK, True)
    put(c, bw(mask_of(A_[3])), 432, 76, s)
    c.text(432, 54, 'brightness above 100', 32, INK, True)
    put(c, bw(mask_of(C_[3])), 834, 76, s)
    c.text(834, 54, 'red minus blue above 0', 32, INK, True)
    c.text(432, 408, f'{num(A_[4][0].area)} mm²', 40, ACT, True)
    c.text(834, 408, f'{num(C_[4][0].area)} mm²', 40, GRN, True)
    c.text(30, 408, f'true: {num(places(1)[i]["area"])} mm²', 34, INK, True)
    c.rrect(30, 446, 1180, 214, 14, fill=WHITE)
    e = NUM['sun_same_limits']                             # both rows with an area of at least 2,500 mm² and a brightness of at least 100
    c.text(56, 492, 'One afternoon, shift 1, 46 good and 18 bad biscuits. All other limits are the same', 30, INK, True)
    c.text(700, 540, 'thrown away', 28, GRY, al='c')
    c.text(960, 540, 'let through', 28, GRY, al='c')
    for j, (t, k) in enumerate((('brightness', 'brightness, best limits'), ('red minus blue', 'colour, best limits'))):
        y = 588 + 46 * j
        c.text(56, y, t, 31, INK, True)
        c.text(700, y, f"{e[k]['shift1'][0]} good ones", 31, INK, al='c')
        c.text(960, y, f"{e[k]['shift1'][1]} bad ones", 31, INK, al='c')
    print('auto', B_[1], B_[4][0].area)
    save(c, 'topic2_sun')

# FIGURE C0_topic2_local.png  slide "A threshold for each neighbourhood"
if want('topic2_local'):
    from C0_methods import gauge, local_threshold, G
    c = card(1240, 720)
    im = gauge(6.4, 3)
    yy, xx = np.mgrid[0:G, 0:G]
    shade = np.where(xx + 0.4 * yy > 118, 0.38, 1.0)
    im = np.clip(im * cv2.GaussianBlur(shade.astype(np.float32), (0, 0), 1.5), 0, 255)
    s = 2.0
    p = picture(1, 40, 'sun')
    q = grey(p)[4:94, 20:110]
    rows = [(im, im > 100, local_threshold(im, 21, -14)), (q, q > 100, local_threshold(grey(p), 21, 9)[4:94, 20:110])]
    for j, (a, b, d) in enumerate(rows):
        k = 320 / a.shape[0]
        y = 62 + 338 * j
        for i, z in enumerate((a, bw(b), bw(d))):
            put(c, z, 330 + 306 * i if False else 290 + 318 * i, y, 300 / a.shape[0] if j == 0 else 300 / a.shape[0])
    for i, t in enumerate(('camera', 'one threshold: 100', 'mean of 21 × 21')):
        c.text(290 + 318 * i, 46, t, 31, INK, True)
    c.text(24, 160, 'thin things:', 32, INK, True)
    c.text(24, 200, 'the scale', 30, GRY)
    c.text(24, 236, 'of a gauge', 30, GRY)
    tick(c, 44, 280, 20, True)
    c.text(24, 498, 'large things:', 32, INK, True)
    c.text(24, 538, 'the biscuit', 30, GRY)
    c.text(24, 574, 'gets holes', 30, GRY)
    tick(c, 44, 618, 20, False)
    save(c, 'topic2_local')

# FIGURE C0_topic2_difference.png  slide "Take the empty belt away"
if want('topic2_difference'):
    c = card(1240, 690)
    empty = np.array([43.0, 61, 103])
    for j, light in enumerate(('morning', 'sun')):
        p = picture(1, B1 if j == 0 else 40, light)
        y = 66 + 312 * j
        d = np.abs(arr(p) - empty).max(2)
        put(c, arr(p), 180, y, 2.5)
        put(c, np.ones((96, 128, 3)) * empty, 540, y, 2.5)
        put(c, bw(cv2.medianBlur((d > 25).astype(np.uint8), 3) > 0), 905, y, 2.5)
        c.text(520, y + 136, '−', 50, INK, True, 'c')
        c.text(882, y + 134, '=', 40, INK, True, 'c')
        c.text(24, y + 110, 'morning' if j == 0 else 'sun', 32, INK, True)
        tick(c, 44, y + 154, 20, j == 0)
    for x, t in ((180, 'burnt / good biscuit'), (540, 'empty belt, stored'), (905, 'change above 25')):
        c.text(x, 46, t, 31, INK, True)
    save(c, 'topic2_difference')
