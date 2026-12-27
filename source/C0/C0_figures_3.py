"""C0, pictures of topic 6, of the exercise and of the Go deeper part.   .venv/bin/python C0/C0_figures_3.py [name ...]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C0_draw import *  # noqa: E402,F403
from C0_methods import canny, edges, gauge, read_gauge, two_middles, vote_circles, outline_points  # noqa: E402
from C0_deeper import find_scratch, scratch, split_pair  # noqa: E402

want = do_(sys.argv[1:])
DEEP = json.load(open(ROOT + '/C0/C0_deeper.json'))
NET = json.load(open(ROOT + '/C0/C0_network.json'))
SIZES = [k for k in (30, 60, 120, 300, 600, 1800) if str(k) in NET]
N_ = lambda k, key: [r[key]['wrong'] if isinstance(r[key], dict) else r[key] for r in NET[str(k)] if key in r]
mean = lambda v: sum(v) / len(v)
G1, PA1 = first('good', crumbs=False), first('pair')


def _happy():
    import bakery
    old = dict(bakery.KINDS)
    bakery.KINDS.clear()
    bakery.KINDS.update({'good': 30, 'sad': 30})
    r = [p['kind'] == 'good' for p in bakery.shift(1001)]
    bakery.KINDS.clear()
    bakery.KINDS.update(old)
    return r


SAD = _happy()                                                # True: this biscuit of shift 1001 smiles


def sad_picture(n):
    """Picture n of shift 1001: about half of the biscuits look sad."""
    r = recorded('morning', 'sad')[n]
    return vision.Picture(np.dstack([r[..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 700 + n)


def nut_picture(n):
    r = recorded('morning', 'nut')[n]                    # the same noise as in C0_numbers.py and C0_network.py
    return vision.Picture(np.dstack([r[..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 1000 + n)


# FIGURE C0_topic6_opener.png  opener of C0.6: scales with rules and pictures
if want('topic6_opener'):
    c = card(940, 975)
    c.line([(470, 170), (470, 800)], INK, 26)
    c.rrect(280, 790, 380, 60, 20, fill=INK)
    c.line([(170, 230 + 40), (770, 230 - 40)], INK, 22)
    c.circ(470, 230, 30, fill=AMB, stroke=INK, w=8)
    for x, y in ((170, 270), (770, 190)):
        for s in (-1, 1):
            c.line([(x, y), (x + s * 130, y + 330)], GRY, 6)
        c.rrect(x - 160, y + 326, 320, 34, 16, fill=SENSE if x < 400 else THINK)
    c.rrect(60, 376, 222, 218, 10, fill=WHITE, stroke=LINE, lw=3)
    c.text(82, 424, '5 rules', 40, INK, True)
    for i in range(5):
        c.rrect(82, 446 + 28 * i, (170, 140, 176, 120, 150)[i], 12, 6, fill=SENSE)
    a = [arr(picture(1, i)) for i in (0, 3, 5, 9, 12, 15, 20, 25, 30)]
    r = np.random.default_rng(3)
    for i, p in enumerate(a):
        x, y = 632 + 88 * (i % 3) + r.uniform(-6, 6), 440 - 74 * (i // 3) + r.uniform(-4, 4)
        k = c.c
        k.save()
        k.translate(x + 48, y + 36)
        k.rotate(r.uniform(-.12, .12))
        c.rrect(-52, -40, 104, 80, 4, fill=WHITE, stroke=LINE, lw=2)
        put(c, p, -48, -36, 0.75, frame=False)
        k.restore()
    save(c, 'topic6_opener')

# FIGURE C0_topic6_examples.png  slide "Result: how many examples does the network need?"
if want('topic6_examples') or want('topic6_sun'):
    for name in ('examples', 'sun'):
        c = card(1240, 710)
        top = 160 if name == 'examples' else 420
        ax = Axes(c, 100, 84, 800, 470, 24, 2300, 0, top, 30, logx=True)
        ax.frame(SIZES, range(0, top + 1, 40 if name == 'examples' else 100), 'Training pictures (each with the answer of a person)', 'Wrong decisions, of 600')
        both, whole = ('both_morning', 'morning') if name == 'examples' else ('both_sun', 'sun')
        rows = [(whole, THINK, 0.95)] + ([('two_lights_sun', AMB, 1.05)] if name == 'sun' else []) + [(both, ACT, 1.0)]
        for key, col, sh in rows:
            ax.line(SIZES, [mean(N_(k, key)) for k in SIZES], col, 5)
            for k in SIZES:
                ax.dots([k * sh] * len(N_(k, key)), N_(k, key), 7, col, None, 0.55)
            ax.dots(SIZES, [mean(N_(k, key)) for k in SIZES], 11, col)
        r = NET['rules']['morning' if name == 'examples' else 'sun']['wrong']
        ax.line([24, 2300], [r, r], SENSE, 6, dash=[18, 10])
        k = SIZES[-1]
        used = []
        for key, t1, t2, col in [(whole, 'network', 'sees the whole picture', THINK)] + ([('two_lights_sun', 'network', 'trained in both lights', AMB)] if name == 'sun' else []) + [(both, 'network behind rules', 'sees one biscuit', ACT)]:
            Y = ax(k, min(mean(N_(k, key)), top))[1]
            used.append([Y, t1, t2, col])
        used.append([ax(k, r)[1], '5 rules', f'{r} wrong', SENSE])
        used.sort(key=lambda q: q[0])
        for i in range(len(used) - 2, -1, -1):
            used[i][0] = min(used[i][0], used[i + 1][0] - 76)
        shift = max(0, used[-1][0] - 548)
        for Y, t1, t2, col in used:
            c.text(918, Y - shift, t1, 30, col, True)
            c.text(918, Y - shift + 32, t2, 27, GRY)
        c.text(100, 688, 'Small dots: single trainings (five, yellow: three). Large: their mean.' if name == 'sun' else 'Small dots: five trainings with other random numbers. Large: their mean.', 28, GRY)
        save(c, 'topic6_' + name)

# FIGURE C0_topic6_wish.png  slide "A new wish: only smiling biscuits"
if want('topic6_wish'):
    c = card(1240, 690)
    happy, unhappy = [], []
    for n in range(12):
        p = sad_picture(n)
        t = see(p, GOOD)[4][0]
        (happy if SAD[n] else unhappy).append((p, t))
    for j, (row, name) in enumerate(((happy, 'tray'), (unhappy, 'glove'))):
        for i, (p, t) in enumerate(row[:3]):
            cx, cy = round(t.x / 1.5 + 63.5), round(47.5 - t.y / 1.5)
            put(c, arr(p)[cy - 24:cy + 24, cx - 24:cx + 24], 30 + 186 * i, 70 + 262 * j, 176 / 48)
        c.text(30, 54 + 262 * j, ('smiling: into the tray', 'sad: off the belt')[j], 32, (GRN, ACT)[j], True)
    w = NET['wish_rule']
    c.rrect(620, 30, 590, 550, 14, fill=WHITE)
    c.text(646, 84, 'Wrong decisions, of 600', 32, INK, True)
    rows = [('5 rules of topic 5', str(w['old']['wrong']), 'they do not look at the face', ACT), ('new rule for the mouth', str(w['new']['wrong']), '25 lines, written by a person', GRN)]
    for k in (SIZES[0], SIZES[-1]) if len(SIZES) > 1 else SIZES:
        v = N_(k, 'wish')
        rows.append((f'network, {num(k)} examples', num(mean(v)) if mean(v) in (0, 1) or mean(v) > 1 else f'{mean(v):.1f}', f'mean of {len(v)} networks', THINK))
    for i, (a, b, d, col) in enumerate(rows):
        y = 150 + 112 * i
        c.line([(646, y - 40), (1184, y - 40)], LINE, 2)
        c.text(646, y, a, 32, INK, True)
        c.text(646, y + 38, d, 28, GRY)
        c.text(1184, y + 20, b, 50, col, True, 'r')
    c.text(30, 640, 'Size, shape and brightness are the same. The difference is the corner of a mouth.', 31, INK)
    save(c, 'topic6_wish')

# FIGURE C0_topic6_nut.png  slide "Something that nobody thought of"
if want('topic6_nut'):
    c = card(1240, 650)
    p = nut_picture(3)
    put(c, arr(p), 30, 70, 4.3)
    c.text(30, 50, 'a steel nut on the belt', 34, INK, True)
    r = see(p, GOOD)
    print('nut: things', len(r[4]), 'rmb', np.median(rmb(p)[40:56, 56:72]))
    c.text(30, 540, 'Red minus blue is about 0 here. Only a', 30, GRY)
    c.text(30, 578, 'few dots count: far too small for a biscuit.', 30, GRY)
    c.text(630, 50, 'Called a good biscuit, of 60 pictures', 32, INK, True)
    rows = [('5 rules', NUM['nut']['own_rule_passes'], 'there must be one thing, large enough', SENSE), ('colour rule of the exercise', NUM['nut']['best_values_pass'], 'finds nothing, thinks: empty belt', SENSE)] + [(f'network, {num(k)} examples', sum(N_(k, 'nut_good')) / len(N_(k, 'nut_good')), 'worst of five: ' + str(max(N_(k, 'nut_good'))), THINK) for k in (SIZES[0], SIZES[-1])]
    for i, (a, b, d, col) in enumerate(rows):
        y = 76 + 122 * i
        c.rrect(630, y, 580, 108, 12, fill=WHITE)
        c.text(654, y + 46, a, 32, col, True)
        c.text(654, y + 84, d, 28, GRY)
        c.text(1186, y + 72, num(b, 0 if b == int(b) else 1), 50, INK, True, 'r')
    c.text(630, 606, 'Nobody had shown a nut to the networks.', 30, GRY)
    save(c, 'topic6_nut')

# FIGURE C0_topic6_both.png  slide "Often the best team is both"
if want('topic6_both'):
    c = card(1240, 640)
    p = picture(1, first('bite'))
    r = see(p, GOOD)
    t = r[4][0]
    cx, cy = round(t.x / 1.5 + 63.5), round(47.5 - t.y / 1.5)
    k = 2.7
    put(c, arr(p), 30, 110, k)
    c.arrow(384, 240, 440, 240, INK, 6, 22)
    z = arr(p)
    mask = np.zeros((96, 128, 1))
    for y, a, b in t.runs:
        mask[y, a:b + 1] = 1
    put(c, (z * mask)[cy - 30:cy + 30, cx - 30:cx + 30], 456, 100, 280 / 60)
    c.arrow(750, 240, 806, 240, INK, 6, 22)
    L_ = [(850, 5), (930, 4), (1010, 3), (1085, 1)]
    P_ = [[(x, 240 + (i - (n - 1) / 2) * 52) for i in range(n)] for x, n in L_]
    for a, b in zip(P_, P_[1:]):
        for q in a:
            for w in b:
                c.line([q, w], THINK, 2, a=0.4)
    for q in P_:
        for x, y in q:
            c.circ(x, y, 17, fill=THINK, stroke=WHITE, w=3)
    glove(c, 1190, 240, 30, 0, 0.6)
    for x, a, b, col in ((30, 'camera', '12,288 pixels', INK), (456, 'rules', 'find and cut out', SENSE), (822, 'network', 'judges', THINK)):
        c.text(x, 56, a, 34, col, True)
        c.text(x, 90, b, 28, GRY) if x != 456 else c.text(x + 92, 56, b, 28, GRY)
    k0 = 120 if 120 in SIZES else SIZES[0]
    c.rrect(30, 420, 1180, 190, 14, fill=WHITE)
    c.text(56, 470, f'With {k0} training pictures, wrong of 600 (mean of five networks)', 31, INK, True)
    for i, (n, key, col) in enumerate((('network alone', 'morning', THINK), ('rules first, then the network', 'both_morning', ACT))):
        y = 520 + 48 * i
        v = mean(N_(k0, key))
        c.text(56, y, n, 31)
        c.rrect(470, y - 26, 5 * v, 34, 5, fill=col)
        c.text(470 + 5 * v + 14, y, num(v), 32, INK, True)
    save(c, 'topic6_both')

# FIGURE C0_exercise_world.png  slide "Your turn"
if want('exercise_world'):
    c = Cv(1240, 698)
    photo(c, 'hero', 0, 0, 1240)
    save(c, 'exercise_world')

# ---------------------------------------------------------------- Go deeper
# FIGURE C0_G1_weights.png  G1: three small tables on the same edge
if want('G1_weights'):
    c = card(1240, 720)
    a = np.array([[69, 69, 69, 142, 142, 142]] * 5, float)
    a[2, 1] = 100
    c.text(30, 48, 'picture', 32, INK, True)
    numbers(c, a, 30, 66, 62, 28)
    K = [('mean', np.ones((3, 3)) / 9, 9, THINK, '/ 9'), ('weighted mean', np.outer([1, 2, 1], [1, 2, 1]) / 16, 16, SENSE, '/ 16'), ('change', np.outer([1, 2, 1], [-1, 0, 1]) / 8, 8, ACT, '/ 8')]
    c.text(430, 48, 'weights', 32, INK, True)
    c.text(760, 48, 'answer for the middle 3 × 4 pixels', 32, INK, True)
    for i, (n, k, d, col, t) in enumerate(K):
        y = 66 + 216 * i
        for r in range(3):
            for q in range(3):
                c.rrect(430 + 58 * q, y + 58 * r, 56, 56, 5, fill=WHITE)
                c.text(458 + 58 * q, y + 58 * r + 38, num(round(k[r, q] * d)), 30, col, True, 'c')
        c.text(614, y + 98, t, 32, col, True)
        z = cv2.filter2D(a, -1, k, borderType=cv2.BORDER_REPLICATE)[1:4, 1:5]
        if i < 2:
            numbers(c, z, 760, y, 58, 27)
        else:
            for r in range(3):
                for q in range(4):
                    c.rrect(760 + 58 * q + 1, y + 58 * r + 1, 56, 56, 4, fill=mix(WHITE, ACT, abs(z[r, q]) / 60))
                    c.text(789 + 58 * q, y + 58 * r + 38, num(round(z[r, q])), 27, INK, al='c')
        c.text(1010, y + 98, n, 28, col, True)
    for i, t in enumerate(('One number (100)', 'is wrong. The mean', 'spreads it over nine', 'pixels. The third table', 'answers only where', 'the picture changes.')):
        c.text(30, 430 + 38 * i, t, 30, GRY)
    save(c, 'G1_weights')

# FIGURE C0_G2_share.png  G2: how small may the thing be?
if want('G2_share'):
    c = card(1240, 640)
    S = MET['otsu_share']
    k = [float(q) for q in S]
    ax = Axes(c, 100, 90, 1090, 390, 0.0008, 0.25, 60, 110, 30, logx=True)
    ax.frame((0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2), (69, 80, 90, 100, 110), 'Share of the picture that belongs to the thing', 'Chosen threshold', lambda v: f'{100 * v:g}%')
    for q in k:
        m, sd, lo, hi = S[f'{q:g}'] if f'{q:g}' in S else S[str(q)]
        X = ax(q, 0)[0]
        c.line([(X, ax(0, max(60, lo))[1]), (X, ax(0, hi)[1])], SENSE, 5)
        ok = lo > 78
        c.circ(X, ax(0, m)[1], 13, fill=SENSE if ok else ACT, stroke=WHITE, w=3)
    c.text(100, 610, 'Two hills at 69 and 142, twenty made pictures for each share. Line: lowest to highest answer.', 28, GRY)
    print(S)
    save(c, 'G2_share')

# FIGURE C0_G2_variance.png  G2: within and between
if want('G2_variance'):
    c = card(1240, 560)
    o = DEEP['otsu']
    c.text(40, 56, 'one picture of a good biscuit, threshold 98', 32, INK, True)
    rows = [('belt', o['w0'], o['m0'], BELT), ('biscuit', o['w1'], o['m1'], CRUST)]
    for i, (n, w, m, col) in enumerate(rows):
        x = 40 + 600 * i
        c.rrect(x, 84, 560, 150, 12, fill=WHITE)
        c.rrect(x, 84, 16, 150, 6, fill=col)
        c.text(x + 40, 140, n, 34, INK, True)
        c.text(x + 40, 196, f'share {w:.3f}', 32)
        c.text(x + 290, 196, f'mean {m:.1f}', 32)
    y, X = 300, 1160 / o['total']
    c.text(40, y, f"spread of all pixels (variance): {o['total']:.0f}", 32, INK, True)
    c.rrect(40, y + 24, o['between'] * X, 70, 8, fill=SENSE)
    c.rrect(40 + o['between'] * X, y + 24, o['within'] * X, 70, 8, fill=ACT)
    c.text(60, y + 72, f"between the two groups: {o['between']:.0f}", 32, WHITE, True)
    c.text(1200, y + 140, f"within the groups: {o['within']:.0f}", 32, ACT, True, 'r')
    c.text(40, y + 220, 'Their sum is always the same. The largest part between is also the smallest part within.', 30, GRY)
    save(c, 'G2_variance')

# FIGURE C0_G3_stages.png  G3: the four stages
if want('G3_stages'):
    c = Cv(2140, 600)
    g = grey(picture(1, G1))
    q = canny(g, 5, 10, 0.8)
    crop = (slice(18, 74), slice(28, 100))
    print('canny', {k: int((v > 0).sum()) for k, v in q.items()})
    W_ = [('1. smooth, then measure', 'the jump at every pixel', 255 - np.clip(q['size'] * 9, 0, 255)), ('2. thin', 'keep only the top of each ridge', 255 - np.clip(q['thin'] * 9, 0, 255)),
          ('3. two limits', 'black above 10, orange above 5', None), ('4. follow', 'orange stays if it touches black', 255 - 255.0 * q['final'])]
    for i, (a, b, z) in enumerate(W_):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 592, 18, fill=LT)
        c.text(x + 20, 54, a, 36, INK, True)
        c.text(x + 20, 564, b, 31, GRY)
        if z is None:
            z = np.full((96, 128, 3), 255.0)
            z[q['weak']] = (228, 87, 46)
            z[q['strong']] = (16, 24, 32)
        put(c, z[crop], x + 20, 84, 475 / 72)
    save(c, 'G3_stages')

# FIGURE C0_G4_distance.png  G4: distance and flooding
if want('G4_distance'):
    c = Cv(2140, 560)
    p = picture(1, PA1)
    t = see(p, GOOD)[4][0]
    mask = np.zeros((96, 128), bool)
    for y, a, b in t.runs:
        mask[y, a:b + 1] = True
    d, n, lab = split_pair(mask)
    z = np.full((96, 128, 3), 255.0)
    for k, col in ((1, SENSE), (2, AMB)):
        z[lab == k] = [255 * q for q in col]
    z[~mask] = (23, 33, 43)
    dd = np.repeat((40 + 215 * d / d.max())[..., None], 3, 2)
    dd[~mask] = (23, 33, 43)
    top = dd.copy()
    top[d > 0.7 * d.max()] = (228, 87, 46)
    for i, (a, b, im) in enumerate((('camera', 'two biscuits, one thing', arr(p)), ('distance', 'bright: far from the belt', dd), ('peaks', f'{n} places far inside', top), ('flood', 'the water of the two meets here', z))):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 552, 18, fill=LT)
        c.text(x + 20, 54, a, 36, INK, True)
        c.text(x + 20, 508, b, 32, GRY)
        put(c, im, x + 20, 84, 475 / 128)
    save(c, 'G4_distance')

# FIGURE C0_G5_moments.png  G5: spread along the axes
if want('G5_moments'):
    c = card(1240, 640)
    p = picture(1, PA1)
    t = see(p, GOOD)[4][0]
    k = 4.6
    put(c, arr(p) * 0.6 + 70, 30, 70, k)
    X, Y = 30 + (t.x / 1.5 + 64) * k, 70 + (48 - t.y / 1.5) * k
    q = math.radians(t.angle)
    e = [(X + t.length / 3 * k * math.cos(a) * math.cos(q) - t.width / 3 * k * math.sin(a) * math.sin(q), Y - t.length / 3 * k * math.cos(a) * math.sin(q) - t.width / 3 * k * math.sin(a) * math.cos(q)) for a in np.linspace(0, 2 * math.pi, 120)]
    c.line(e, ACT, 6, close=True)
    c.line([(X - t.length / 3 * k * math.cos(q), Y + t.length / 3 * k * math.sin(q)), (X + t.length / 3 * k * math.cos(q), Y - t.length / 3 * k * math.sin(q))], ACT, 4)
    c.circ(X, Y, 11, fill=SENSE, stroke=WHITE, w=4)
    c.text(30, 50, 'the ellipse with the same spread', 32, INK, True)
    m = DEEP['moments']
    c.text(680, 50, 'in pixels²', 32, INK, True)
    for i, (a, v, w) in enumerate((('xx', m['xx'], 'spread to the right'), ('yy', m['yy'], 'spread downwards'), ('xy', m['xy'], 'do both grow together?'))):
        y = 70 + 104 * i
        c.rrect(680, y, 530, 92, 12, fill=WHITE)
        c.text(704, y + 58, a, 36, SENSE, True)
        c.text(900, y + 58, num(v), 38, INK, True, 'r')
        c.text(924, y + 56, w, 28, GRY)
    c.rrect(680, 390, 530, 122, 12, fill=WHITE)
    c.text(704, 440, f'angle {num(-t.angle, 1)}°, clockwise', 34, ACT, True)          # y counts downwards here; the exercise counts the other way
    c.text(704, 488, f'length {t.length:.0f} mm, width {t.width:.0f} mm', 32, INK, True)
    c.text(30, 580, 'The pair is about 120 mm long. For a shape that is no ellipse, length and width', 30, GRY)
    c.text(30, 616, 'are comparable numbers, but not what a ruler would show.', 30, GRY)
    save(c, 'G5_moments')

# FIGURE C0_G6_votes.png  G6: the table of votes for lines
if want('G6_votes'):
    c = card(1240, 690)
    im = gauge(6.4, 3)
    bar, acc, (ti, di), pts = read_gauge(im)
    put(c, im, 30, 70, 2.7)
    for x, y in pts[::2]:
        c.circ(30 + x * 2.7, 70 + y * 2.7, 3.2, fill=ACT)
    c.text(30, 50, f'{len(pts)} dark points', 32, INK, True)
    far = (acc.shape[1] - 1) // 2
    a = acc[:, far - 60:far + 61]
    ax = Axes(c, 560, 70, 640, 432, 0, 180, -60, 60, 28)
    z = 255 - 255 * (a / a.max()) ** 0.7
    big = cv2.resize(z.T[::-1].astype(np.float32), (640, 432), interpolation=cv2.INTER_AREA)
    put(c, big, 560, 70, 1)
    ax.frame((0, 45, 90, 135, 180), (-60, -30, 0, 30, 60), 'direction θ of the normal', 'distance d from the middle, pixels', lambda v: f'{v:g}°', grid=False)
    X, Y = ax(ti / 2, di)
    c.circ(X, Y, 24, stroke=ACT, w=6)
    c.text(X + 34 if X < 1000 else X - 34, Y - 26, f'{acc.max()} votes', 32, ACT, True, 'l' if X < 1000 else 'r')
    c.text(30, 560, f'set: 6.4 bar', 32, SENSE, True)
    c.text(30, 600, f'read: {bar:.2f} bar', 32, ACT, True)
    c.text(330, 640, 'Each point draws one curve: all lines that pass through it.', 30, GRY)
    c.text(330, 676, 'Many curves meet where many points lie on one line.', 30, GRY)
    save(c, 'G6_votes')

# FIGURE C0_G6_circles.png  G6: votes for the middles
if want('G6_circles'):
    c = Cv(2140, 560)
    p = picture(1, PA1)
    white, rim = outline_points(p)
    s = cv2.GaussianBlur(white.astype(np.float32), (0, 0), 1.5)
    gx, gy = cv2.Sobel(s, cv2.CV_32F, 1, 0), cv2.Sobel(s, cv2.CV_32F, 0, 1)
    a, b = vote_circles(rim, 20), vote_circles(rim, 20, gx, gy)
    b = cv2.GaussianBlur(b, (0, 0), 1.2)
    n = int(rim.sum())
    print('rim', n, a.max(), a.sum(), b.max())
    r3 = np.repeat(255 - 200.0 * rim[..., None], 3, 2)
    for i, (t, w, im) in enumerate((('rim', f'{n} points', r3), ('every point votes on a circle', f'{n} × 90 = {num(n * 90)} votes', 255 - 255 * a / a.max()), ('the direction of the edge helps', f'{n} votes, two clear peaks', 255 - 255 * b / b.max()), ('result', 'two middles', arr(p)))):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 552, 18, fill=LT)
        c.text(x + 20, 54, t, 34, INK, True)
        c.text(x + 20, 508, w, 32, GRY)
        put(c, im, x + 20, 84, 475 / 128)
        if i == 3:
            _, _, m1, m2 = two_middles(p)
            for q in (m1, m2):
                c.circ(x + 20 + (q[0] + .5) * 475 / 128, 84 + (q[1] + .5) * 475 / 128, 20 * 475 / 128, stroke=ACT, w=6)
                c.circ(x + 20 + (q[0] + .5) * 475 / 128, 84 + (q[1] + .5) * 475 / 128, 8, fill=ACT)
    save(c, 'G6_circles')

# FIGURE C0_G7_template.png  G7: a stored piece of a picture
if want('G7_template'):
    c = card(1240, 690)
    g = grey(picture(1, 8))
    p8 = places(1)[8]['pieces'][0]
    cx, cy = p8[1] / 1.5 + 63.5, 47.5 - p8[2] / 1.5
    tpl = cv2.getRectSubPix(g.astype(np.float32), (31, 31), (cx, cy))
    c.text(30, 50, 'stored piece', 31, INK, True)
    put(c, tpl, 30, 70, 6.4)
    second = grey(vision.Picture(np.dstack([recorded('morning')[8][..., ::-1], np.full((96, 128), 255, np.uint8)]).tobytes(), 4.0, 4321))      # the picture in which C0_methods.py searches
    c.text(30, 326, 'second picture, turned', 31, INK, True)
    for i, a in enumerate((10, 40)):
        m = cv2.getRotationMatrix2D((cx, cy), a, 1)
        z = cv2.warpAffine(second.astype(np.float32), m, (128, 96), borderValue=69)
        put(c, cv2.getRectSubPix(z, (41, 41), (cx, cy)), 30 + 200 * i, 346, 4.5)
        c.text(30 + 200 * i, 570, f"{a}°: {MET['template'][str(a)]:.2f}", 32, INK, True)
    T = MET['template']
    ax = Axes(c, 560, 90, 630, 430, 0, 180, 0, 1, 30)
    ax.frame((0, 45, 90, 135, 180), (0, .25, .5, .75, 1), 'Turned by', 'Score (1: the same)', lambda v: f'{v:g}°', lambda v: f'{v:g}')
    ax.line([int(k) for k in T], list(T.values()), THINK, 6)
    ax.dots([0], [T['0']], 11, SENSE)
    c.text(30, 640, 'Half the light or 1.5 times the light changes nothing. Ten degrees do.', 31, GRY)
    print(T['0'], T['10'], T['40'], T['180'], min(T.values()))
    save(c, 'G7_template')

# FIGURE C0_G8_hue.png  G8: the hue of a dark or grey thing is noise
if want('G8_hue'):
    c = card(1240, 600)
    H = DEEP['hue_noise']
    c.text(30, 50, 'always the same noise', 32, INK, True)
    c.text(700, 50, 'hue: middle and usual spread', 32, INK, True)
    for i, (n, rgb) in enumerate((('good biscuit', (183, 150, 92)), ('belt', (43, 61, 103)), ('burnt biscuit', (83, 65, 48)), ('burnt, 1/4 of the light', (20.5, 16.25, 12)), ('nearly grey', (150, 152, 155)))):
        y = 74 + 100 * i
        c.rrect(30, y, 1180, 88, 12, fill=WHITE)
        c.rrect(44, y + 14, 60, 60, 8, fill=tuple(v / 255 for v in rgb))
        c.text(126, y + 54, n, 31, INK, True)
        h = H[n]
        c.text(560, y + 54, f"{100 * h['saturation']:.0f}%", 31, GRY, al='r')
        w = min(180, h['spread'])
        c.text(800, y + 54, f"{h['hue']:.0f}° ± {h['spread']:.0f}°", 32, ACT if w > 30 else INK, True, 'r')
        x0, k = 840, 340 / 180
        c.rrect(x0, y + 26, 340, 36, 8, fill=LT)
        c.rrect(x0, y + 26, max(6, w * k), 36, 8, fill=ACT if w > 30 else SENSE)
    c.text(560, 50, 'saturation', 28, GRY, al='r')
    save(c, 'G8_hue')

# FIGURE C0_G9_lens.png  G9: field of view
if want('G9_lens'):
    c = card(1240, 640)
    ox, oy = 420, 300
    s = 0.85
    c.line([(ox - 118, oy), (ox + 556, oy)], GRY, 2, dash=[12, 10])
    c.rrect(ox - 118, oy - 60, 14, 120, 3, fill=SENSE)
    c.c.save()
    c.c.translate(ox, oy)
    c.c.scale(0.22, 1)
    c.circ(0, 0, 110, fill=(0.75, 0.88, 0.95), stroke=INK, w=5)
    c.c.restore()
    X = ox + 560
    c.rrect(X, oy - 235, 16, 470, 4, fill=BELT)
    for q in (-1, 1):
        c.line([(ox - 104, oy + q * 44), (X, oy - q * 235)], ACT, 4)
    c.text(ox - 118, oy - 78, 'sensor 5 mm', 30, SENSE, True, 'c')
    c.text(X + 34, oy - 8, 'field', 32, BELT, True)
    c.text(X + 34, oy + 32, '192 mm', 32, BELT, True)
    for x0, x1, t in ((ox - 111, ox, 'f = 10 mm'), (ox, X, 'working distance 400 mm')):
        y = oy + 262
        c.line([(x0, y), (x1, y)], INK, 3)
        for q in (x0, x1):
            c.line([(q, y - 12), (q, y + 12)], INK, 3)
        c.text((x0 + x1) / 2 - (30 if x1 == ox else 0), y + 44, t, 30, INK, True, 'c')
    c.text(40, 60, 'not to scale', 28, GRY)
    c.text(ox, oy - 128, 'lens', 30, INK, True, 'c')
    save(c, 'G9_lens')

# FIGURE C0_G9_smear.png  G9: the belt moves during the picture
if want('G9_smear'):
    c = Cv(2140, 560)
    g = arr(picture(1, G1))
    for i, ms in enumerate((0.5, 4, 8, 40)):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 552, 18, fill=LT)
        d = 0.4 * ms / 1.5
        fine = cv2.resize(g.astype(np.float32), (128 * 8, 96 * 8), interpolation=cv2.INTER_NEAREST)
        n = max(1, round(d * 8))
        z = cv2.resize(cv2.blur(fine, (n, 1)), (128, 96), interpolation=cv2.INTER_AREA)
        put(c, z[20:72, 28:98], x + 20, 84, 475 / 70)
        c.text(x + 20, 54, f'{ms:g} ms', 38, INK, True)
        c.text(x + 495, 54, f'{0.4 * ms:g} mm', 36, ACT if d > 1 else GRN, True, 'r')
        c.text(x + 20, 500, f'{d:.2g} pixels of smear', 32, GRY)
    save(c, 'G9_smear')

# FIGURE C0_G10_guard.png  G10: a strip of safety at the limit
if want('G10_guard'):
    c = card(1240, 690)
    ax = Axes(c, 100, 90, 1100, 430, 0, 3, 0, 6, 30)
    ax.frame((0, 1, 2, 3), (0, 1, 2, 3, 4, 5, 6), 'Guard band, in standard uncertainties u', 'Share of all biscuits', lambda v: f'{v:g} u', lambda v: f'{v:g}%')
    g = [r for r in DEEP['guard']['6.8'] if r[0] >= 0]
    ax.line([r[0] for r in g], [100 * r[2] for r in g], CRUST, 7)
    ax.line([r[0] for r in g], [100 * r[1] for r in g], ACT, 7)
    c.text(*ax(0.3, 3.9), 'good ones thrown away', 32, CRUST, True)
    c.text(*ax(1.35, 0.28), 'too small ones let through', 32, ACT, True)
    for r in g:
        if r[0] in (0, 2):
            for v, col, dy in ((r[2], CRUST, -18), (r[1], ACT, -18)):
                X, Y = ax(r[0], 100 * v)
                c.circ(X, Y, 10, fill=col, stroke=WHITE, w=3)
    print([r for r in g if r[0] in (0, 2)])
    c.text(100, 640, 'Limit 2,700 mm² for the true area, true areas 2,800 ± 100 mm², measured with u = 6.8 mm².', 29, GRY)
    save(c, 'G10_guard')

# FIGURE C0_G11_scratch.png  G11: a thin dark line on uneven light
if want('G11_scratch'):
    c = Cv(2140, 640)
    im, true = scratch(4)
    s, hat, white, keep = find_scratch(im)
    W_ = [('metal plate', 'light falls off to one side', im), ('one threshold', 'finds the dark side', bw(im > 118)), ('closing minus picture', 'thin dark things light up', np.clip(hat * 9, 0, 255)), ('only long groups', 'the scratch', bw(keep))]
    for i, (a, b, z) in enumerate(W_):
        x = 10 + 535 * i
        c.rrect(x, 4, 515, 632, 18, fill=LT)
        c.text(x + 20, 54, a, 36, INK, True)
        c.text(x + 20, 602, b, 32, GRY)
        put(c, z, x + 20, 76, 475 / 160)
    save(c, 'G11_scratch')
