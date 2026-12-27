"""All still drawings of D0 (December 2026).

    .venv/bin/python D0/D0_figures_2d.py              all
    .venv/bin/python D0/D0_figures_2d.py rule valley  only these

The numbers come from D0_numbers.py, from the exercise (D0_exercise_many_starts.json) or are calculated here."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D0_draw import *  # noqa: E402,F403
from D0_numbers import X5, Y5, loss, slopes, descend, lens  # noqa: E402

A_ = sys.argv[1:]
do = do_ = lambda n: not A_ or n in A_

# FIGURE D0_opening_job.png      slide "One small job for the whole lecture"
if do('job'):
    W, H = 1240, 690
    c = card(W, H)
    mm, x0 = 2.6, 200
    y = 345
    table(c, x0, y, mm)
    cup(c, x0 + 200 * mm, y, mm, CUPS['red'])
    hand(c, x0 + 200 * mm, y, mm, INK, up=36)
    c.arrow(x0 + 200 * mm + 175, 50, x0 + 200 * mm + 175, 130, ACT, 5, 18)
    c.text(x0 + 200 * mm + 200, 80, 'the hand', 33, ACT, True)
    c.text(x0 + 200 * mm + 200, 116, 'comes from above', 30, GRY)
    p = K.picture_of(200, CUPS['red'])
    row(c, x0, 424, 20 * mm, p)
    c.text(x0, 410, 'what the camera delivers: one row of 16 pixels', 32, SENSE, True)
    c.arrow(620, 486, 620, 540, THINK, 6, 20)
    c.rrect(430, 544, 380, 66, 12, fill=THINK)
    c.text(620, 588, 'a rule', 38, WHITE, True, 'c')
    c.arrow(818, 577, 880, 577, ACT, 6, 20)
    c.text(896, 592, '200 mm', 46, ACT, True)
    c.text(620, 660, 'Where is the middle of the cup, counted from the left end of the table?', 32, INK, al='c')
    save(c, 'opening_job')

# FIGURE D0_topic1_rule.png      slide "A rule written by hand"
if do('rule'):
    W, H = 1240, 700
    c = card(W, H)
    mm, s = 1.15, 1.15 * 20
    for j, (name, box_, sh) in enumerate((('A cup alone on the table', None, None), ('A red box beside it', (250, CUPS['red']), None), ('A shadow on the table', None, (190, 320)))):
        x0, y0 = 40, 40 + j * 222
        place = 110
        p = np.array(K.picture_of(place, CUPS['red'], box=box_, shadow=sh))
        P = p.reshape(3, 16)
        diff = np.abs(P - np.array(K.TABLE)[:, None]).max(0) > 0.15
        ans = (diff * (np.arange(16) * 20 + 10)).sum() / diff.sum()
        c.text(650, y0 + 18, name, 34, INK, True)
        ty = y0 + 138
        table(c, x0, ty, mm * 1.55, 8)
        m = mm * 1.55
        if sh:
            c.rrect(x0 + sh[0] * m, ty, (sh[1] - sh[0]) * m, 8, 2, fill=INK, a=.45)
        cup(c, x0 + place * m, ty, m, CUPS['red'])
        if box_:
            box(c, x0 + box_[0] * m, ty, m, CUPS['red'])
        row(c, x0, ty + 16, 20 * m, p, mark=diff.tolist())
        good = abs(ans - place) < 10
        c.text(650, y0 + 66, f'{diff.sum()} pixels differ from the table', 31, INK)
        many(c, 650, y0 + 108, [('their middle: ', INK, False), (f'{ans:.0f} mm', ACT, True)], 33)
        tick(c, 668, y0 + 140, 17, good)
        c.text(700, y0 + 151, 'the cup is at 110 mm' + ('' if good else f': {abs(ans - place):.0f} mm beside'), 31, GRN if good else ACT, True)
        print(name, diff.sum(), ans)
        if j < 2:
            c.line([(30, y0 + 200), (W - 30, y0 + 200)], LINE, 2)
    save(c, 'topic1_rule')

# FIGURE D0_topic1_examples.png  slide "An example is a question with its answer"
if do('examples'):
    W, H = 1240, 690
    c = card(W, H)
    c.text(40, 52, 'the camera says', 32, SENSE, True)
    c.text(890, 52, 'somebody measured', 32, GRN, True)
    m = 2.35
    for i, (x, y) in enumerate(zip(X5, Y5)):
        yy = 78 + i * 118
        p = K.picture_of(160 + 20 * x, CUPS['red'])
        row(c, 40, yy, 20 * m, p)
        xm = 40 + 160 * m
        c.line([(xm, yy - 8), (xm, yy + 54)], INK, 3)
        t = 'in the middle' if x == 0 else f'{abs(int(x))} pixels {"right" if x > 0 else "left"} of the middle'
        c.text(40, yy + 80, t, 30, INK)
        c.arrow(815, yy + 24, 868, yy + 24, GRY, 4, 14)
        c.rrect(885, yy - 6, 210, 62, 12, fill=GRN)
        c.text(990, yy + 38, f'{int(y)} mm', 40, WHITE, True, 'c')
    save(c, 'topic1_examples')

# FIGURE D0_topic1_nearest.png   slide "The shortest way to learn: keep every example"
if do('nearest'):
    W, H = 1240, 640
    c = card(W, H)
    from D0_world import examples
    X, t = examples('red', 20, 1)
    q = np.array(K.picture_of(148, CUPS['red'], 1.05))
    d = ((X - q) ** 2).sum(1)
    o = np.argsort(d)
    m = 1.62
    c.text(40, 50, 'a new picture', 32, SENSE, True)
    row(c, 40, 66, 20 * m, q)
    c.text(40, 160, 'some of the 20 stored examples', 32, INK, True)
    c.text(585, 160, 'answer', 32, GRN, True)
    show = [o[7], o[0], o[14], o[19], o[4]]
    for i, k in enumerate(show):
        y = 180 + i * 60
        row(c, 40, y, 20 * m, X[k], h=36)
        c.text(585, y + 29, f'{t[k]:.0f} mm', 32, GRN, True)
        if k == o[0]:
            c.rrect(30, y - 8, 680, 52, 10, stroke=ACT, lw=5)
            c.text(730, y + 28, 'the most similar one:', 31, ACT, True)
            c.text(1010, y + 28, f'copy {t[k]:.0f} mm', 31, ACT, True)
    print('new 148, nearest', t[o[0]])
    R = NUM['copying']
    c.line([(30, 498), (W - 30, 498)], LINE, 2)
    c.text(40, 545, 'average miss with 400 stored examples:', 31, INK, True)
    items = [('red cups', 'red False 400'), ('four colours', 'four colours False 400'), ('any colour, boxes, shadows', 'any colour True 400')]
    xx = 40
    for n, k in items:
        w = c.text(xx, 600, n + ' ', 31, GRY)
        w2 = c.text(xx + w, 600, f'{R[k][0]:.1f} mm', 33, INK, True)
        xx += w + w2 + 50
    save(c, 'topic1_nearest')

# FIGURE D0_topic1_outside.png   slide "Between the examples it works. Outside it guesses"
if do('outside'):
    W, H = 1240, 640
    c = card(W, H)
    x = np.arange(-3, 3.01, 1)
    w, b = np.polyfit(x, lens(x), 1)
    print('line from the middle: w', w, 'b', b, 'inside worst', np.abs(w * x + b - lens(x)).max(), 'at 7.5:', w * 7.5 + b, lens(7.5), 'miss', w * 7.5 + b - lens(7.5), 'at 5', w * 5 + b - lens(5))
    A = Axes(c, 110, 70, 1090, 460, -8, 8, 0, 320)
    X0, _ = A(-3, 0)
    X1, _ = A(3, 0)
    c.rrect(X0 - 14, 70, X1 - X0 + 28, 460, 6, fill=SENSE, a=.12)
    A.frame([-8, -6, -4, -2, 0, 2, 4, 6, 8], [0, 80, 160, 240, 320], 'pixels to the right of the middle', 'place on the table (mm)')
    z = np.linspace(-7.9, 7.9, 200)
    A.line(z, w * z + b, THINK, 5)
    A.line(z, lens(z), GRN, 5, dash=[14, 12])
    A.dots(x, lens(x), 11, GRN)
    A.dots([7.5], [w * 7.5 + b], 11, ACT)
    p, q = A(7.5, w * 7.5 + b), A(7.5, lens(7.5))
    c.line([p, q], ACT, 5)
    c.text(p[0] - 14, (p[1] + q[1]) / 2 + 10, f'{lens(7.5) - w * 7.5 - b:.0f} mm beside', 32, ACT, True, 'r')
    c.text((X0 + X1) / 2, 505, 'examples only here', 32, SENSE, True, 'c')
    c.line([(150, 118), (215, 118)], THINK, 5)
    c.text(228, 128, 'the learned line', 31, THINK, True)
    c.line([(150, 164), (215, 164)], GRN, 5, dash=[14, 12])
    c.text(228, 174, 'where the cup really is', 31, GRN, True)
    save(c, 'topic1_outside')


def five(c, A, w, b, col=THINK, errors=False, labels=True, r=11):
    z = np.array([A.l[0], A.l[1]])
    A.line(z, w * z + b, col, 5)
    if errors:
        for x, y in zip(X5, Y5):
            p, q = A(x, w * x + b), A(x, y)
            c.line([p, q], ACT, 6)
            if labels:
                if abs(w * x + b - y) < 25:
                    c.text(q[0] - 16, q[1] + 2, num(w * x + b - y), 34, ACT, True, 'r')
                else:
                    c.text(p[0] + 14, (p[1] + q[1]) / 2 + 11, num(w * x + b - y), 34, ACT, True)
    A.dots(X5, Y5, r, GRN)


# FIGURE D0_topic2_errors.png    slide "The error of one answer: guess minus truth"
if do('errors'):
    W, H = 1240, 640
    c = card(W, H)
    A = Axes(c, 110, 70, 1090, 460, -6, 6, 0, 300)
    A.frame(range(-6, 7, 2), [0, 100, 200, 300], 'pixels to the right of the middle', 'place on the table (mm)')
    five(c, A, 10, 100, errors=True)
    c.circ(170, 112, 11, fill=GRN)
    c.text(195, 122, 'measured', 32, GRN, True)
    c.line([(150, 162), (190, 162)], THINK, 5)
    c.text(203, 172, 'the rule: 10 mm per pixel, 100 mm in the middle', 32, THINK, True)
    save(c, 'topic2_errors')

# FIGURE D0_topic2_cancel.png    slide "Do not add errors with their signs"
if do('cancel'):
    W, H = 1240, 600
    c = card(W, H)
    e = [30, -30, 20, -20, 0]
    x0, mmx = 620, 9.0
    c.line([(x0, 50), (x0, 385)], GRY, 3)
    c.text(x0, 36, 'middle of the cup', 30, GRY, al='c')
    c.rrect(x0 - 10 * mmx, 52, 20 * mmx, 333, 6, fill=GRN, a=.15)
    for i, v in enumerate(e):
        y = 84 + i * 68
        if v:
            c.arrow(x0, y, x0 + v * mmx, y, ACT, 7, 22)
        else:
            c.circ(x0, y, 11, fill=GRN)
        c.text(x0 + v * mmx + (24 if v > 0 else -24 if v < 0 else 24), y + 12, ('+' if v > 0 else '') + num(v) + ' mm', 35, ACT if v else GRN, True, 'r' if v < 0 else 'l')
        c.text(40, y + 12, f'try {i + 1}', 32, INK)
    c.line([(30, 412), (W - 30, 412)], LINE, 2)
    c.text(40, 462, 'average of the errors with their signs', 33, INK)
    c.text(1200, 462, '0 mm', 40, ACT, True, 'r')
    c.text(40, 516, 'average of the distances', 33, INK)
    c.text(1200, 516, '20 mm', 40, GRN, True, 'r')
    c.text(40, 570, 'average of the squares', 33, INK)
    c.text(1200, 570, f'{np.mean(np.square(e)):.0f} mm²', 40, GRN, True, 'r')
    save(c, 'topic2_cancel')

# FIGURE D0_topic2_squares.png   slide "Why squares? One large miss counts more than five small ones"
if do('squares'):
    W, H = 1240, 640
    c = card(W, H)
    s = 5.2
    c.text(40, 52, 'Rule A: five times 12 mm beside', 35, INK, True)
    for i in range(5):
        c.rrect(40 + i * 92, 84, 12 * s, 12 * s, 3, fill=ACT)
    c.text(40, 200, 'squares: 5 × 144 = 720', 33, ACT, True)
    c.text(660, 52, 'Rule B: four times right, once 50 mm', 35, INK, True)
    for i in range(4):
        tick(c, 685 + i * 62, 110, 20)
    c.rrect(940, 84, 50 * s, 50 * s, 3, fill=ACT)
    c.text(940 + 25 * s, 84 + 25 * s + 14, '2,500', 40, WHITE, True, 'c')
    c.text(660, 200, 'square: 2,500', 33, ACT, True)
    c.line([(30, 380), (W - 30, 380)], LINE, 2)
    for j, (t, a, b, g) in enumerate((('average distance', '12 mm', '10 mm', 1), ('loss: average of the squares', '144', '500', 0), ('the cup fits (10 mm of room)', '0 of 5', '4 of 5', 1))):
        y = 436 + j * 66
        c.text(40, y, t, 34, INK)
        for x, v, best in ((700, a, g == 0), (1000, b, g == 1)):
            c.text(x, y, v, 38, GRN if best else INK, True)
            if best:
                tick(c, x + 160, y - 12, 15)
    c.text(700, 402 + 0, '', 30)
    save(c, 'topic2_squares')

# FIGURE D0_topic2_outlier.png   slide "One wrong answer in the examples pulls the whole rule"
if do('outlier'):
    W, H = 1240, 640
    c = card(W, H)
    A = Axes(c, 110, 70, 1090, 460, -6, 6, 0, 300)
    A.frame(range(-6, 7, 2), [0, 100, 200, 300], 'pixels to the right of the middle', 'place on the table (mm)')
    z = np.array([-6, 6])
    A.line(z, 20 * z + 160, GRN, 5, dash=[14, 12])
    A.line(z, 5.185 * z + 120, THINK, 6)
    A.dots(X5[:4], Y5[:4], 11, GRN)
    A.dots([4], [41], 13, ACT)
    p, q = A(4, 41), A(4, 241)
    c.line([(p[0], p[1] - 20), (q[0], q[1] + 16)], ACT, 3, dash=[6, 10])
    c.circ(*q, 11, stroke=GRN, w=4)
    c.text(p[0] - 26, p[1] + 10, 'typed 41, not 241', 33, ACT, True, 'r')
    u = A(-5.6, 5.185 * -5.6 + 120)
    c.text(u[0] - 20, u[1] - 78, 'line with the smallest loss:', 32, THINK, True)
    c.text(u[0] - 20, u[1] - 42, '5 mm per pixel', 32, THINK, True)
    v = A(1.3, 262)
    c.text(v[0], v[1], 'with the right number', 32, GRN, True, 'r')
    save(c, 'topic2_outlier')

# FIGURE D0_topic2_valley.png    slide "All possible rules form a valley"
if do('valley'):
    W, H = 1240, 640
    c = card(W, H)
    A = Axes(c, 130, 70, 1070, 460, 8, 32, 0, 1600)
    A.frame([10, 15, 20, 25, 30], [0, 500, 1000, 1500], 'first knob: mm per pixel (the second knob stands at 160 mm)', 'loss')
    z = np.linspace(8, 32, 200)
    A.line(z, [loss(w, 160) for w in z], THINK, 6)
    for w, t, dx, al in ((10, 'too flat', 26, 'l'), (30, 'too steep', -26, 'r')):
        p = A(w, loss(w, 160))
        c.circ(*p, 13, fill=ACT, stroke=WHITE)
        c.text(p[0] + dx, p[1] - 14, f'{t}: loss {loss(w, 160):,.0f}', 34, ACT, True, al)
    p = A(20, loss(20, 160))
    c.circ(p[0], p[1] - 3, 14, fill=GRN, stroke=WHITE)
    c.text(p[0], p[1] - 62, '20 mm per pixel', 35, GRN, True, 'c')
    c.text(p[0], p[1] - 26, 'loss 2.8', 35, GRN, True, 'c')
    save(c, 'topic2_valley')

# FIGURE D0_topic3_nudge.png     slide "Turn one number a little and look"
if do('nudge'):
    W, H = 1240, 600
    c = card(W, H)
    L0 = loss(10, 100)
    items = [('now', '10 mm per pixel, 100 mm', L0, GRY), ('first knob + 1', '11 mm per pixel, 100 mm', loss(11, 100), THINK), ('second knob + 1', '10 mm per pixel, 101 mm', loss(10, 101), THINK)]
    lo, hi = 4300, 4720
    X, WW = 420, 520
    for i, (a, b, v, col) in enumerate(items):
        y = 74 + i * 128
        c.text(40, y + 26, a, 36, INK, True)
        c.text(40, y + 64, b, 29, GRY)
        w = WW * (v - lo) / (hi - lo)
        c.rrect(X, y, w, 70, 6, fill=col)
        c.text(X + w - 16, y + 47, f'{v:,.0f}', 36, WHITE, True, 'r')
        if i:
            c.text(990, y + 47, f'{num(v - L0)}', 42, ACT, True)
    c.text(990, 60, 'change', 30, GRY)
    c.text(X, 50, 'loss (the bars start at 4,300)', 30, GRY)
    c.line([(30, 452), (W - 30, 452)], LINE, 2)
    c.text(40, 508, 'Both changes make the loss smaller.', 36, INK, True)
    c.text(40, 556, 'The first knob helps almost twice as much.', 36, INK, True)
    save(c, 'topic3_nudge')

# FIGURE D0_topic3_slope.png     slide "The slope says which way, and how strongly"
if do('slope'):
    W, H = 1240, 640
    c = card(W, H)
    A = Axes(c, 130, 70, 1070, 460, 6, 34, 0, 1600)
    A.frame([10, 15, 20, 25, 30], [0, 500, 1000, 1500], 'mm per pixel', 'loss')
    z = np.linspace(6, 34, 300)
    z = z[[loss(w, 160) < 1600 for w in z]]
    A.line(z, [loss(w, 160) for w in z], THINK, 6)
    for w, col, dx, al in ((12, ACT, 24, 'l'), (16, ACT, 24, 'l'), (28, ACT, -24, 'r')):
        g = 2 * 10.8 * (w - 20)
        L = loss(w, 160)
        d = 1.9 if abs(g) > 150 else 1.6
        c.line([A(w - d, L - g * d), A(w + d, L + g * d)], INK, 5)
        p = A(w, L)
        c.circ(*p, 13, fill=ACT, stroke=WHITE)
        c.text(p[0] + dx, p[1] - 12, f'slope {num(g)}', 34, ACT, True, al)
        s = 1 if g < 0 else -1
        c.arrow(p[0], 560 - 18, p[0] + s * abs(g) * .62, 560 - 18, GRN, 7, 20)
    p = A(20, 2.8)
    c.circ(p[0], p[1] - 3, 13, fill=GRN, stroke=WHITE)
    c.text(p[0], p[1] - 26, 'slope 0', 34, GRN, True, 'c')
    save(c, 'topic3_slope')

# FIGURE D0_topic3_step.png      slide "One step by hand"  (drawn as a table on the slide; here the two lines before and after)
if do('step'):
    W, H = 1240, 560
    c = card(W, H)
    A = Axes(c, 110, 60, 1090, 390, -6, 6, 0, 300)
    A.frame(range(-6, 7, 2), [0, 100, 200, 300], 'pixels to the right of the middle', 'place on the table (mm)')
    way = descend(10, 100, 0.04, 60)
    z = np.array([-6, 6])
    for k, a in ((0, .35), (1, 1)):
        w, b = way[k]
        A.line(z, w * z + b, THINK, 6, a)
    A.dots(X5, Y5, 11, GRN)
    p = A(5.9, 10 * 5.9 + 100)
    c.text(p[0], p[1] + 58, 'before', 34, mix(THINK, LT, .35), True, 'r')
    p = A(-1.6, 18.64 * -1.6 + 104.8)
    c.text(p[0], p[1] + 62, 'after one step', 34, THINK, True, 'l')
    c.circ(170, 90, 11, fill=GRN)
    c.text(195, 100, 'the five examples', 32, GRN, True)
    save(c, 'topic3_step')

# FIGURE D0_topic3_rates.png     slide "How far should one step go?"
if do('rates'):
    W, H = 1240, 640
    c = card(W, H)
    A = Axes(c, 130, 60, 1070, 470, 0, 60, 0, 8000)
    A.frame([0, 10, 20, 30, 40, 50, 60], [0, 2000, 4000, 6000, 8000], 'steps', 'loss')
    for r, col, t, at, dy in ((0.004, SENSE, 'learning rate 0.004: too small', 30, -28), (0.04, GRN, '0.04: arrives', 9, -10), (0.1, ACT, '0.1: too large', 9, 0)):
        L = [loss(*p) for p in descend(10, 100, r, 60)]
        n = next((i for i, v in enumerate(L) if v > 8000), 61)
        A.line(range(n), L[:n], col, 6)
        if n < 61:
            p = A(n - 1, L[n - 1])
            q = A(n, 8000)
            c.arrow(*p, (p[0] + q[0]) / 2, 62, col, 6, 18)
        if r == .1:
            c.text(A(9.6, 0)[0], A(0, 6900)[1], t, 34, col, True)
        else:
            p = A(at, L[at])
            c.text(p[0] + (0 if r == .004 else 24), p[1] + dy, t, 34, col, True)
        print(r, 'after 60 steps', L[60])
    save(c, 'topic3_rates')

# FIGURE D0_topic3_batch.png     slide "One picture, a handful, or all of them"
if do('batch'):
    W, H = 1240, 600
    c = card(W, H)
    rng = np.random.default_rng(3)
    for j, (t, n, st, col) in enumerate((('one picture', 1, '400 steps', THINK), ('a batch of 16', 16, '25 steps', SENSE), ('all 400 pictures', 400, '1 step', ACT))):
        y0 = 30 + j * 186
        c.text(40, y0 + 38, t, 36, INK, True)
        c.text(40, y0 + 82, 'before each step', 30, GRY)
        for i in range(400):
            x, y = 380 + (i % 40) * 13.5, y0 + 6 + (i // 40) * 13.5
            on = i < n
            c.rrect(x, y, 11.5, 11.5, 2, fill=col if on else LINE)
        c.text(960, y0 + 60, st, 42, col, True)
        c.text(960, y0 + 98, 'in one round', 30, GRY)
        if j < 2:
            c.line([(30, y0 + 160), (W - 30, y0 + 160)], LINE, 2)
    save(c, 'topic3_batch')

# FIGURE D0_topic3_starts.png    slide "Other random start, other result"
if do('starts'):
    W, H = 1240, 600
    c = card(W, H)
    v = np.array(NUM['starts'])
    A = Axes(c, 70, 60, 1130, 430, 4, 52, 0, 26)
    A.frame([10, 20, 30, 40, 50], [], 'average miss on new pictures (mm)')
    c.rrect(A(4, 0)[0], 60, A(10, 0)[0] - A(4, 0)[0], 430, 4, fill=GRN, a=.13)
    edges = np.arange(4, 52, .5)
    high = min(10.6, 415 / max(((v >= e) & (v < e + .5)).sum() for e in edges))
    for e in edges:
        n = ((v >= e) & (v < e + .5)).sum()
        for i in range(n):
            x, y = A(e + .25, 0)
            c.circ(x, y - 8 - i * high, high / 2.15, fill=ACT if e >= 15 else THINK)
    c.text(A(10.6, 0)[0], 100, 'each dot is one training: 300 random starts, same recipe', 33, INK, True)
    c.text(A(10.6, 0)[0], 144, f'middle one: {np.median(v):.1f} mm', 33, THINK, True)
    p = A(v.max(), 0)
    c.text(p[0] + 20, p[1] - 76, f'{("one start", "two starts")[(v > 40).sum() - 1]} learned nothing:', 32, ACT, True, 'r')
    c.text(p[0] + 20, p[1] - 38, f'{v.max():.0f} mm', 32, ACT, True, 'r')
    print('above 15', (v > 15).sum(), 'below 10', (v < 10).sum(), 'largest', np.sort(v)[-3:].round(1))
    save(c, 'topic3_starts')

# ================================================================ D0.4
def neuron(c, x, y, r, col=THINK, t='', size=36):
    c.circ(x, y, r, fill=col, stroke=WHITE, w=4)
    if t:
        c.text(x, y + size * .35, t, size, WHITE, True, 'c')


# FIGURE D0_topic4_neuron.png    slide "One neuron: multiply, add, bend"
if do('neuron'):
    W, H = 1240, 660
    c = card(W, H)
    x, w, b = (0.8, 0.5, 0.2), (2, -1, 0.5), -0.3
    s = sum(p * q for p, q in zip(x, w)) + b
    print('sum', s)
    ys = (120, 290, 460)
    for v, k, y in zip(x, w, ys):
        col = PLUS if k > 0 else MINUS
        c.line([(175, y), (540, 290)], col, 4 + 5 * abs(k))
        c.circ(130, y, 52, fill=SENSE)
        c.text(130, y + 13, str(v), 38, WHITE, True, 'c')
        mx, my = 330, y + (290 - y) * (330 - 175) / (540 - 175)
        c.rrect(mx - 58, my - 30, 116, 60, 12, fill=LT, stroke=col, lw=4)
        c.text(mx, my + 13, '× ' + num(k, 1 if k % 1 else 0), 36, col, True, 'c')
    c.circ(600, 290, 96, fill=THINK)
    c.text(600, 268, 'add up', 32, WHITE, True, 'c')
    c.text(600, 314, f'{s:.1f}', 44, WHITE, True, 'c')
    c.text(600, 430, 'and add the bias', 31, THINK, al='c')
    c.text(600, 468, num(b, 1), 38, THINK, True, 'c')
    c.arrow(700, 290, 764, 290, INK, 6, 20)
    c.rrect(775, 185, 220, 210, 14, fill=WHITE, stroke=INK, lw=3)
    c.line([(795, 330), (975, 330)], LINE, 3)
    c.line([(885, 205), (885, 375)], LINE, 3)
    c.line([(795, 330), (885, 330), (968, 225)], INK, 7)
    c.text(885, 430, 'the bend', 31, INK, True, 'c')
    c.text(885, 468, 'below 0 becomes 0', 30, GRY, al='c')
    c.arrow(1003, 290, 1062, 290, ACT, 6, 20)
    c.circ(1130, 290, 58, fill=ACT)
    c.text(1130, 304, f'{max(0, s):.1f}', 42, WHITE, True, 'c')
    c.text(130, 560, 'numbers', 32, SENSE, True, 'c')
    c.text(130, 596, 'that arrive', 30, GRY, al='c')
    c.text(400, 560, 'weights', 32, INK, True, 'c')
    c.text(400, 596, 'orange plus, violet minus', 30, GRY, al='c')
    c.text(700, 560, '0.8 × 2  −  0.5 × 1  +  0.2 × 0.5  −  0.3', 33, INK, True)
    c.text(700, 602, '=  1.6 − 0.5 + 0.1 − 0.3  =  0.9', 33, INK, True)
    save(c, 'topic4_neuron')

# FIGURE D0_topic4_straight.png  slide "Without the bend, a network is one straight line"
if do('straight'):
    W, H = 1240, 600
    c = card(W, H)
    z = np.linspace(-1, 1, 200)
    for j, (t, f) in enumerate((('without the bend', lambda u: u), ('with the bend', lambda u: np.maximum(0, u)))):
        x0 = 20 + j * 610
        c.text(x0 + 24, 52, t, 36, INK, True)
        a, b = f(1.0 * z), f(-1.0 * z)
        for i, (nm, v, col) in enumerate((('neuron 1', a, SENSE), ('neuron 2', b, SENSE), ('sum', a + (2.0 if False else 1) * b, THINK))):
            y0 = 80 + i * 170
            A = Axes(c, x0 + 170, y0, 390, 120, -1, 1, -1.05, 1.05)
            c.line([A(-1, 0), A(1, 0)], LINE, 3)
            A.line(z, v, col, 7)
            c.text(x0 + 24, y0 + 72, nm, 32, col, True)
    c.line([(620, 24), (620, H - 24)], LINE, 3)
    save(c, 'topic4_straight')

# FIGURE D0_topic4_corners.png   slide "Each neuron adds a corner"
if do('corners'):
    W, H = 1240, 640
    c = card(W, H)
    x = np.linspace(-7.5, 7.5, 300)
    P = NUM['corners_nets']

    def fit(n):
        w, b, v, k = (np.array(q) for q in P[str(n)])
        return 160 + 100 * (np.maximum(0, x[:, None] / 8 * w + b) @ v + k)
    pw, pb = np.polyfit(np.linspace(-7.5, 7.5, 61), lens(np.linspace(-7.5, 7.5, 61)), 1)
    for j, (t, y, m) in enumerate((('a straight line', pw * x + pb, NUM['corners']['0']), ('4 neurons', fit(4), NUM['corners']['4'][0]), ('16 neurons', fit(16), NUM['corners']['16'][0]))):
        A = Axes(c, 40 + j * 405, 110, 350, 380, -8, 8, 0, 320)
        c.rrect(A.x, A.y, A.w, A.h, 8, fill=WHITE)
        A.line(x, lens(x), GRN, 13, a=.35)
        A.line(x, np.clip(y, 0, 320), THINK, 5)
        c.text(A.x + 4, 62, t, 36, THINK, True)
        c.text(A.x + 4, 546, 'average miss', 31, GRY)
        c.text(A.x + 350, 546, f'{m:.1f} mm', 38, INK, True, 'r')
        print(t, np.abs(y - lens(x)).mean())
    c.line([(44, 602), (104, 602)], mix(GRN, LT, .6), 13)
    c.text(120, 612, 'a wide-angle camera: pixel to mm', 31, GRN, True)
    c.line([(680, 602), (740, 602)], THINK, 5)
    c.text(756, 612, 'what was learned', 31, THINK, True)
    save(c, 'topic4_corners')

# FIGURE D0_topic4_network.png   slide "A network: count the numbers"
if do('network'):
    from D0_world import train
    n1, _, _, _ = train('four colours', 8, seeds=[1])
    np.save(ROOT + '/D0/intermediate/net_four_1.npy', np.concatenate([n1.W[0].ravel(), n1.b[0], n1.v[0], n1.c]))
    W, H = 1240, 680
    c = card(W, H)
    Y0, Y1 = np.linspace(40, 560, 48), np.linspace(70, 530, 8)
    X = (170, 640, 1010)
    for k in range(8):
        for i in range(48):
            v = n1.W[0, k, i] / .5
            c.line([(X[0], Y0[i]), (X[1], Y1[k])], PLUS if v > 0 else MINUS, .8 + 3 * min(1, abs(v)), .08 + .7 * min(1, abs(v)))
        v = n1.v[0, k] / 1.2
        c.line([(X[1], Y1[k]), (X[2], 300)], PLUS if v > 0 else MINUS, 2 + 9 * min(1, abs(v)), .9)
    for i, y in enumerate(Y0):
        c.circ(X[0], y, 5.2, fill=SENSE)
    for i, t in enumerate(('red', 'green', 'blue')):
        c.text(140, 133 + i * 177, t, 32, SENSE, True, 'r')
    for y in Y1:
        neuron(c, X[1], y, 25)
    neuron(c, X[2], 300, 36, ACT)
    c.text(1062, 292, 'place', 34, ACT, True)
    c.text(1062, 330, 'of the cup', 32, ACT, True)
    for x, a, b in ((X[0], '16 × 3 = 48', 'numbers go in'), (X[1], '8 neurons', 'the middle layer'), (X[2], '1 number', 'comes out')):
        c.text(x, 618, a, 35, INK, True, 'c')
        c.text(x, 656, b, 30, GRY, al='c')
    save(c, 'topic4_network')

# FIGURE D0_topic4_history.png   slide "The idea is old. Three things changed"
if do('history'):
    W, H = 1240, 540
    c = card(W, H)
    ev = [(1943, 'neurons as', 'logic', 0), (1958, 'perceptron:', 'a model that learns', 1), (1986, 'errors go back', 'through layers', 0), (1998, 'pictures: one', 'filter for all places', 1), (2012, '60 million numbers,', 'a million photos', 0), (2017, 'attention:', 'transformers', 1)]
    X = lambda y: 90 + (y - 1940) / 80 * 1060
    c.line([(60, 280), (1190, 280)], GRY, 5)
    for y, a, b, dn in ev:
        x = X(y)
        col = THINK
        c.circ(x, 280, 14, fill=col, stroke=WHITE, w=4)
        al = 'c'
        xx = min(max(x, 130), 1090)
        if dn:
            c.line([(x, 296), (x, 350)], col, 3)
            c.text(xx, 390, str(y), 38, col, True, al)
            c.text(xx, 430, a, 31, INK, al=al)
            c.text(xx, 466, b, 31, INK, al=al)
        else:
            c.line([(x, 264), (x, 210)], col, 3)
            c.text(xx, 110, str(y), 38, col, True, al)
            c.text(xx, 150, a, 31, INK, al=al)
            c.text(xx, 186, b, 31, INK, al=al)
    save(c, 'topic4_history')

# ================================================================ D0.5
from D0_world import Nets, examples, tests, train  # noqa: E402

M5 = 2.6                                                      # pixels per mm in the pictures of the table


def world(c, x0, y, mm, place, colour, at=None, up=None, box_=None, shadow=None, rowh=None, nums=False):
    """table, cup, hand (green tick or orange cross) and the row of pixels below"""
    table(c, x0, y, mm)
    if shadow:
        c.rrect(x0 + shadow[0] * mm, y, (shadow[1] - shadow[0]) * mm, 12, 3, fill=INK, a=.5)
    cup(c, x0 + place * mm, y, mm, colour)
    if box_:
        box(c, x0 + box_ * mm, y, mm, CUPS['red'])
    if at is not None:
        good = abs(at - place) <= 10
        hand(c, x0 + at * mm, y, mm, GRN if good else ACT, up=(26 if good else 74) if up is None else up)


# FIGURE D0_topic5_48_numbers.png  slide "What goes in: 48 numbers"
if do('numbers48'):
    W, H = 1240, 640
    c = card(W, H)
    p = np.array(K.picture_of(200, CUPS['red']))
    s = 62
    x0 = 190
    c.text(40, 78, 'pixels', 32, INK, True)
    row(c, x0, 36, s, p, h=62)
    for j, (n, col) in enumerate((('red', (0.80, 0.16, 0.14)), ('green', (0.10, 0.48, 0.25)), ('blue', (0.13, 0.32, 0.78)))):
        y = 140 + j * 84
        c.text(40, y + 45, n, 32, col, True)
        for i in range(16):
            v = p[16 * j + i]
            c.rrect(x0 + i * s + 2, y, s - 4, 66, 5, fill=mix(WHITE, col, .12 + .6 * v))
            c.text(x0 + i * s + s / 2, y + 44, f'{v:.2f}'.lstrip('0'), 29, INK, al='c')
    c.arrow(620, 402, 620, 446, THINK, 6, 18)
    y = 462
    for i in range(48):
        j = i // 16
        c.rrect(40 + i * 24.2, y, 21, 44, 3, fill=((0.80, 0.16, 0.14), (0.10, 0.48, 0.25), (0.13, 0.32, 0.78))[j], a=.25 + .75 * p[i])
    c.text(620, 556, 'one list of 48 numbers: first all red values, then green, then blue', 33, INK, True, 'c')
    c.text(620, 602, '0 is dark, 1 is bright', 31, GRY, al='c')
    save(c, 'topic5_48_numbers')


def net_red():
    n, _, _, _ = train('red', 0, seeds=[1])
    return n


def answer(n, p):
    return float(160 + 100 * n.forward(np.asarray(p)[None, None])[1][0, 0])


# FIGURE D0_topic5_ruler.png     slide "Read the weights: they have become a ruler"
if do('ruler'):
    w = net_red().v[0].reshape(3, 16) * 100
    print(w.round(0))
    W, H = 1240, 640
    c = card(W, H)
    s, x0 = 62, 190
    for j, (n, col) in enumerate((('red', (0.80, 0.16, 0.14)), ('green', (0.10, 0.48, 0.25)), ('blue', (0.13, 0.32, 0.78)))):
        y = 96 + j * 78
        c.text(40, y + 44, n, 33, col, True)
        weights(c, x0, y, s, w[j], 42, h=70)
        for i in range(16):
            c.text(x0 + i * s + s / 2, y + 45, num(w[j, i]), 29, INK if abs(w[j, i]) < 30 else WHITE, al='c')
    c.text(x0, 66, 'mm for one unit of brightness (from 0 to 1), start 1', 32, INK, True)
    y = 400
    table(c, x0, y + 78, s / 20, 10)
    for i in range(17):
        c.line([(x0 + i * s, y + 88), (x0 + i * s, y + (112 if i % 4 == 0 else 102))], GRY, 3)
        if i % 4 == 0:
            c.text(x0 + i * s + (22 if i == 16 else 0), y + 146, f'{20 * i}' + (' mm' if i == 16 else ''), 30, GRY, al='r' if i == 16 else 'c')
    c.arrow(x0 + 5.2 * s, y + 30, x0 + .6 * s, y + 30, MINUS, 8, 24)
    c.text(x0 + 5.5 * s, y + 6, '', 30)
    c.text(x0 + 2.9 * s, y + 10, 'red here: further left', 32, MINUS, True, 'c')
    c.arrow(x0 + 10.8 * s, y + 30, x0 + 15.4 * s, y + 30, PLUS, 8, 24)
    c.text(x0 + 13.1 * s, y + 10, 'red here: further right', 32, PLUS, True, 'c')
    c.text(620, 612, 'In the training no cup covered the first or the last pixel. Their weights stayed small.', 31, INK, al='c')
    save(c, 'topic5_ruler')

# FIGURE D0_topic5_sum.png       slide "One answer, taken apart"
if do('sum'):
    n = net_red()
    W, H = 1240, 660
    c = card(W, H)
    mm, x0 = 2.3, 60
    y = 288
    p = np.array(K.picture_of(210, CUPS['red']))
    e = np.array(K.picture_of(-500, CUPS['red']))
    a = answer(n, p)
    world(c, x0, y, mm, 210, CUPS['red'], a, up=20)
    row(c, x0, y + 22, 20 * mm, p)
    tick(c, x0 + a * mm + 180, 150, 18, abs(a - 210) <= 10)
    c.text(x0 + a * mm + 206, 161, f'{a:.0f} mm', 38, GRN, True)
    d = (n.v[0] * (p - e) * 100).reshape(3, 16).sum(1)
    base = answer(n, e)
    print('sum', base, d, a)
    items = [('empty table', base, GRY), ('red', d[0], (0.80, 0.16, 0.14)), ('green', d[1], (0.10, 0.48, 0.25)), ('blue', d[2], (0.13, 0.32, 0.78)), ('answer', a, GRN)]
    c.text(60, 404, 'What the cup changes, colour by colour', 33, INK, True)
    A = Axes(c, 220, 424, 960, 200, 150, 205, 0, 1)
    v0 = 150
    x = lambda v: 220 + (v - 150) / 66 * 900
    cur = base
    for i, (t, v, col) in enumerate(items):
        yy = 430 + i * 44
        c.text(200, yy + 28, t, 31, col, True, 'r')
        if i in (0, 4):
            c.rrect(x(150), yy, max(4, x(v) - x(150)), 34, 4, fill=col)
            c.text(x(v) + 14, yy + 28, f'{v:.0f} mm', 32, col, True)
        else:
            c.rrect(x(cur), yy, x(cur + v) - x(cur), 34, 4, fill=col)
            c.text(x(cur + v) + 14, yy + 28, f'+ {v:.0f}', 32, col, True)
            cur += v
    save(c, 'topic5_sum')

# FIGURE D0_topic5_blue_question.png and D0_topic5_blue.png   slides "Predict: ... a blue cup" and "The hand goes to the wrong side"
if do('blue'):
    n = net_red()
    for name in ('topic5_blue_question', 'topic5_blue'):
        W, H = 1240, 640
        c = card(W, H)
        mm, x0 = 2.6, 204
        y = 330
        p = K.picture_of(220, CUPS['blue'])
        a = answer(n, p)
        q = name.endswith('question')
        world(c, x0, y, mm, 220, CUPS['blue'], None if q else a, up=10)
        row(c, x0, y + 26, 20 * mm, p)
        if q:
            for j, (t, v) in enumerate((('A', 100), ('B', 160), ('C', 220))):
                c.text(x0 + v * mm, 76, t, 52, ACT, True, 'c')
                c.line([(x0 + v * mm, 96), (x0 + v * mm, y - 4 if v != 220 else y - 66 * mm - 12)], ACT, 4, dash=[8, 12])
            c.text(620, 470, 'The rule has seen 400 red cups and no blue one.', 35, INK, True, 'c')
            c.text(620, 520, 'Where does the hand go: A, B or C?', 35, ACT, True, 'c')
        else:
            tick(c, x0 + a * mm - 190, 170, 20, False)
            c.text(620, 440, f'Cup at 220 mm, hand at {a:.0f} mm: {220 - a:.0f} mm beside', 36, ACT, True, 'c')
            e = np.array(K.picture_of(-500, CUPS['blue']))
            c.text(60, 506, 'under a red cup', 32, INK, True)
            c.text(480, 506, 'red goes up', 32, INK)
            c.text(760, 506, 'blue goes down', 32, INK)
            c.text(60, 556, 'under a blue cup', 32, INK, True)
            c.text(480, 556, 'red goes down', 32, ACT, True)
            c.text(760, 556, 'blue goes up', 32, ACT, True)
            c.text(60, 606, 'The signs are the other way round. So the answer moves the other way, too.', 32, INK)
        print(name, a)
        save(c, name)

# FIGURE D0_topic5_colours.png   slide "Four colours: one sum is not enough"
if do('colours'):
    W, H = 1240, 600
    c = card(W, H)
    T = {k: tests(k)['same kind'] for k in CUPS}
    A = Axes(c, 90, 90, 1110, 390, 0, 4, 0, 70)
    A.frame([], [0, 20, 40, 60], '', 'average miss (mm)')
    c.line([A(0, 10), A(4, 10)], GRN, 3, dash=[10, 10])
    for n, dx, col in ((0, .1, GRY), (8, .52, THINK)):
        nets, _, _, _ = train('four colours', n)
        for i, k in enumerate(CUPS):
            m = nets.miss(*T[k])
            v = np.median(m)
            q, r_ = A(i + dx, v), A(i + dx + .36, 0)
            c.rrect(q[0], q[1], r_[0] - q[0], r_[1] - q[1], 5, fill=col)
            xm = (q[0] + r_[0]) / 2
            c.line([(xm, A(0, min(m.min(), 70))[1]), (xm, A(0, min(m.max(), 70))[1])], INK, 3)
            c.text(xm + (0 if n else 0), r_[1] - 10, f'{v:.0f}', 36, WHITE, True, 'c')
    for i, k in enumerate(CUPS):
        c.text(A(i + .5, 0)[0], 528, k + ' cups', 33, INK, True, 'c')
    c.rrect(700, 28, 30, 30, 5, fill=GRY)
    c.text(742, 54, 'one sum', 32, GRY, True)
    c.rrect(900, 28, 30, 30, 5, fill=THINK)
    c.text(942, 54, '8 neurons', 32, THINK, True)
    c.text(620, 576, 'thin lines: best and worst of 30 starts.  dashed: the hand has 10 mm of room', 29, GRY, al='c')
    save(c, 'topic5_colours')

# FIGURE D0_topic5_neurons.png   slide "What the neurons in the middle have learned to look for"
if do('neurons'):
    q = np.load(ROOT + '/D0/intermediate/net_four_1.npy')
    w, b, v = q[:384].reshape(8, 48), q[384:392], q[392:400]
    W, H = 1240, 690
    c = card(W, H)
    places = np.arange(60, 261, 10)
    show = [(7, 'dark or blue cup on the left'), (4, 'red cup on the left'), (5, 'white cup near the middle, blue one on the left')]
    c.text(330, 48, 'place of the cup: left to right', 31, INK, True)
    for j, (k, t) in enumerate(show):
        y0 = 72 + j * 186
        c.text(40, y0 + 46, f'neuron {k + 1}', 35, THINK, True)
        for i, n in enumerate(CUPS):
            c.text(320, y0 + 26 + i * 33, n, 28, INK, al='r')
            H_ = [max(0, float(np.array(K.picture_of(p, CUPS[n])) @ w[k] + b[k])) for p in places]
            for m, h in enumerate(H_):
                c.rrect(334 + m * 25, y0 + 2 + i * 33, 23.5, 30, 3, fill=mix(WHITE, THINK, min(1, h / 1.2)))
        words = t.split(', ')
        for i, l in enumerate(words):
            c.text(885, y0 + 48 + i * 38, l + (',' if i < len(words) - 1 else ''), 30, INK, True)
        c.text(885, y0 + 48 + len(words) * 38, f'moves the hand to the left' if v[k] < 0 else 'to the right', 29, GRY)
    c.text(40, 652, 'Strong violet: large output. White: 0. Neurons 1 and 2 give 0 for all these pictures.', 31, INK)
    print('last weights', v.round(2))
    save(c, 'topic5_neurons')

# FIGURE D0_topic5_hand.png      slide "From the answer to the hand: millimetres count"
if do('hand'):
    W, H = 1240, 620
    c = card(W, H)
    nets, _, _, _ = train('four colours', 8)
    T = tests('four colours')['same kind']
    m = nets.miss(*T)
    k = int(np.argsort(m)[15])
    e = nets.error(*T)[k]
    ok = (np.abs(e) <= 10).mean() * 100
    print('start', k + 1, 'miss', m[k], 'within 10 mm %', ok, 'worst', e.min(), e.max())
    A = Axes(c, 60, 70, 1120, 400, -40, 40, 0, 24)
    A.frame([-40, -30, -20, -10, 0, 10, 20, 30, 40], [], 'the hand arrives so many mm beside the middle')
    c.rrect(A(-10, 0)[0], 70, A(10, 0)[0] - A(-10, 0)[0], 400, 6, fill=GRN, a=.15)
    for lo in np.arange(-40, 40, 2):
        n = ((e >= lo) & (e < lo + 2)).sum()
        for i in range(n):
            x, y = A(lo + 1, 0)
            g = lo >= -10 and lo + 2 <= 10
            (c.circ(x, y - 11 - i * 15.5, 6.6, fill=GRN) if g else c.rrect(x - 6.5, y - 17 - i * 15.5, 13, 13, 2, fill=ACT))
    c.text(A(0, 0)[0], 50, f'fits: {int((np.abs(e) <= 10).sum())} of 200 cups', 36, GRN, True, 'c')
    c.text(70, 110, 'left of the cup:', 32, ACT, True)
    c.text(70, 148, 'a finger lands on it', 32, ACT)
    c.text(1180, 110, 'right of the cup:', 32, ACT, True, 'r')
    c.text(1180, 148, 'a finger lands on it', 32, ACT, al='r')
    c.text(620, 596, 'each mark is one of 200 new pictures. The cup is 80 mm wide, the open hand 100 mm', 30, GRY, al='c')
    save(c, 'topic5_hand')

# FIGURE D0_topic5_threshold.png slide "Yes or no: a score and a threshold"
if do('threshold'):
    from D0_numbers import sigmoid, train_yes_no, yes_no
    W, H = 1240, 620
    c = card(W, H)
    nets = train_yes_no([1])
    X, Y = yes_no([101], number=300, kind='shadow')
    s = sigmoid(nets.forward(X)[1])[0]
    rng = np.random.default_rng(1)
    A = Axes(c, 210, 60, 990, 330, 0, 1, 0, 2)
    A.frame([0, .2, .4, .6, .8, 1], [], 'score: 0 means “no cup”, 1 means “cup”', xf=lambda v: f'{v:.1f}')
    c.text(190, 150, 'a cup', 34, SENSE, True, 'r')
    c.text(190, 320, 'no cup', 34, GRY, True, 'r')
    for v, t in zip(s, Y[0]):
        x, y = A(v, 1.5 if t else .5)
        y += rng.uniform(-52, 52)
        (c.circ(x, y, 7, fill=SENSE, a=.75) if t else c.rrect(x - 6, y - 6, 12, 12, 2, fill=GRY, a=.75))
    x = A(.5, 0)[0]
    c.line([(x, 40), (x, 392)], ACT, 5)
    c.text(x, 32, 'threshold 0.5', 32, ACT, True, 'c')
    print('one start: missed', ((s < .5) & (Y[0] == 1)).sum(), 'of', Y[0].sum(), 'false', ((s >= .5) & (Y[0] == 0)).sum())
    c.text(40, 520, 'threshold', 31, INK, True)
    c.text(40, 560, 'cups that are missed', 31, SENSE, True)
    c.text(40, 600, 'false alarms', 31, GRY, True)
    R = [(0.1, 7.8, 8.7), (0.3, 16.3, 3.7), (0.5, 21.2, 2.0), (0.7, 26.6, 0.8), (0.9, 33.8, 0.2)]
    for i, (th, a, b) in enumerate(R):
        x = 470 + i * 165
        c.text(x, 520, f'{th}', 33, ACT if th == .5 else INK, True, 'c')
        c.text(x, 560, f'{a:.0f}%' if a >= 10 else f'{a:.0f}%', 33, SENSE, True, 'c')
        c.text(x, 600, f'{b:.0f}%' if b >= 1 else f'{b:.1f}%', 33, GRY, True, 'c')
    save(c, 'topic5_threshold')

# FIGURE D0_topic5_sizes.png     slide "The same recipe, larger"
if do('sizes'):
    W, H = 1240, 600
    c = card(W, H)
    L = [('our one sum', 49, THINK), ('our 8 neurons', 401, THINK), ('LeNet-5, digits, 1998', 60_000, SENSE), ('AlexNet, photos, 2012', 60_000_000, SENSE), ('OpenVLA, robot arm, 2024', 7_000_000_000, ACT)]
    for i, (t, n, col) in enumerate(L):
        y = 40 + i * 98
        c.text(400, y + 42, t, 34, INK, True, 'r')
        w = 760 * np.log10(n) / 11.4
        c.rrect(420, y, w, 62, 6, fill=col)
        lab = f'{n:,}' if n < 1e6 else f'{n / 1e6:.0f} million' if n < 1e9 else f'{n / 1e9:.0f} billion'
        c.text(420 + w + 16, y + 44, lab, 36, col, True)
    c.text(620, 566, 'adjustable numbers. Each step to the right by the same length means ten times as many.', 30, GRY, al='c')
    save(c, 'topic5_sizes')

# ================================================================ D0.6
# FIGURE D0_topic6_by_heart.png  slide "A perfect training, and bad on new pictures"
if do('by_heart'):
    W, H = 1240, 620
    c = card(W, H)
    J = RUN['twenty']
    T = tests('four colours')['same kind']
    nets, X, t, log = train('four colours', 8, 20, 300, watch=lambda n, X, t: (n.miss(X, t), n.miss(*T)))
    L = np.median(np.array(log), axis=2)
    A = Axes(c, 100, 70, 1100, 440, 0, 300, 0, 60)
    A.frame([0, 50, 100, 150, 200, 250, 300], [0, 20, 40, 60], 'rounds through the 20 pictures', 'average miss (mm)')
    A.line(range(1, 301), L[:, 1], ACT, 6, dash=[16, 12])
    A.line(range(1, 301), L[:, 0], THINK, 6)
    c.text(A(296, 0)[0], A(0, L[-1, 1])[1] - 24, f'200 new pictures: {J["table"]["same"]["median"]:.0f} mm', 36, ACT, True, 'r')
    c.text(A(296, 0)[0], A(0, L[-1, 0])[1] - 40, f'the 20 training pictures: {J["table"]["training"]["median"]:.0f} mm', 36, THINK, True, 'r')
    print('own copy at 300', L[-1], 'exercise', J['table']['training']['median'], J['table']['same']['median'])
    save(c, 'topic6_by_heart')

# FIGURE D0_topic6_examples.png  slide "More examples close the gap"
if do('gap'):
    W, H = 1240, 620
    c = card(W, H)
    R = {int(k): v for k, v in NUM['curve'].items()}
    n = sorted(R)
    A = Axes(c, 100, 70, 1100, 440, 9, 1800, 0, 60, logx=True)
    A.frame([10, 20, 50, 100, 200, 400, 800, 1600], [0, 20, 40, 60], 'number of training pictures', 'average miss (mm)')
    A.band(n, [R[k][1][0] for k in n], [R[k][0][0] for k in n], GRY, .13)
    A.line(n, [R[k][1][0] for k in n], ACT, 6, dash=[16, 12])
    A.line(n, [R[k][0][0] for k in n], THINK, 6)
    A.dots(n, [R[k][1][0] for k in n], 10, ACT)
    A.dots(n, [R[k][0][0] for k in n], 10, THINK)
    c.text(A(26, 0)[0], A(0, 41)[1], 'new pictures', 36, ACT, True)
    c.text(A(12, 0)[0], A(0, 6)[1], 'training pictures', 36, THINK, True)
    c.text(A(23, 0)[0], A(0, 19)[1], 'the gap', 34, GRY, True)
    save(c, 'topic6_examples')

# FIGURE D0_topic6_boxes.png     slide "Three boxes of pictures"
if do('boxes'):
    W, H = 1240, 560
    c = card(W, H)
    import random
    d = random.Random(4)
    k = K.Kitchen('four colours', 'everywhere', False)
    for j, (t, n, a, b, col) in enumerate((('Training', 9, 'The weights change', 'after each of them.', THINK), ('Kept back', 4, 'You choose with them:', 'when to stop, how large.', SENSE), ('Test', 4, 'Used once, at the end.', 'Never for choosing.', ACT))):
        x = 24 + j * 406
        c.rrect(x, 24, 380, 512, 16, fill=WHITE, stroke=col, lw=5)
        c.text(x + 190, 76, t, 40, col, True, 'c')
        for i in range(n):
            row(c, x + 30, 100 + i * 29, 20, k.example(d)[0], gap=2, h=23)
        c.text(x + 190, 430, a, 32, INK, True, 'c')
        c.text(x + 190, 472, b, 31, INK, al='c')
        c.text(x + 190, 516, ('many pictures', 'a few', 'a few')[j], 29, GRY, al='c')
    save(c, 'topic6_boxes')

# FIGURE D0_topic6_shortcut.png  slide "A good test, and still the wrong rule: a shortcut"
if do('shortcut'):
    W, H = 1240, 560
    c = card(W, H)
    J = RUN['red_net']['table']
    rows = [('red cups, as in the training', 'same', GRN), ('shadow on the table', 'shadow', GRN), ('red box beside the cup', 'box', ACT), ('blue cups', 'blue', ACT)]
    A = Axes(c, 470, 50, 700, 400, 0, 118, 0, 4)
    X10 = A(10, 0)[0]
    c.rrect(A.x, 30, X10 - A.x, 420, 4, fill=GRN, a=.15)
    for i, (t, k, col) in enumerate(rows):
        y = 48 + i * 100
        v = J[k]
        c.text(450, y + 48, t, 33, INK, True, 'r')
        c.rrect(A.x, y + 8, A(v['median'], 0)[0] - A.x, 58, 5, fill=GRN if v['median'] <= 10 else ACT)
        c.line([(A(v['low'], 0)[0], y + 37), (A(v['high'], 0)[0], y + 37)], INK, 3)
        c.text(A(max(v['high'], v['median']), 0)[0] + 14, y + 50, f"{v['median']:.0f} mm", 38, GRN if v['median'] <= 10 else ACT, True)
    for v in range(0, 101, 20):
        c.text(A(v, 0)[0], 484, f'{v}', 28, GRY, al='c')
    c.text(820, 526, 'average miss (mm); green: inside the 10 mm of room', 30, INK, al='c')
    save(c, 'topic6_shortcut')

# FIGURE D0_topic6_left_half.png slide "Never shown, never learned"
if do('left'):
    from D0_numbers import CENTRES, fit, sliding
    W, H = 1240, 660
    c = card(W, H)
    nets, X, t, _ = train('red', 8, places='left half')
    pl = np.arange(60, 261, 5)
    P = np.array([K.picture_of(p, CUPS['red']) for p in pl])
    a = 160 + 100 * nets.forward(np.broadcast_to(P, (30,) + P.shape))[1]
    med, lo, hi = np.median(a, 0), a.min(0), a.max(0)
    A = Axes(c, 110, 60, 600, 480, 50, 270, 50, 270)
    x0, x1 = A(60, 0)[0], A(160, 0)[0]
    c.rrect(x0, 60, x1 - x0, 480, 4, fill=SENSE, a=.12)
    A.frame([60, 110, 160, 210, 260], [60, 110, 160, 210, 260], 'where the cup is (mm)', 'where the hand goes (mm)')
    A.line([60, 260], [60, 260], GRN, 5, dash=[14, 12])
    A.band(pl, lo, hi, THINK, .18)
    A.line(pl, med, THINK, 7)
    c.text(x0 + 12, 130, 'training:', 30, SENSE, True), c.text(x0 + 12, 168, 'only here', 30, SENSE, True)
    p = A(222, 238)
    c.text(p[0] - 30, p[1] - 6, 'right', 32, GRN, True, 'r')
    k = list(pl).index(240)
    p = A(262, med[k])
    print('at 240 the hand goes to', med[k], lo[k], hi[k], 'at 260', med[-1])
    J = RUN['left_net']['table']
    c.text(760, 110, 'average miss', 33, INK, True)
    c.text(760, 172, 'left half', 33, SENSE, True)
    c.text(1200, 172, f"{J['same']['median']:.1f} mm", 42, GRN, True, 'r')
    c.text(760, 236, 'right half', 33, ACT, True)
    c.text(1200, 236, f"{J['right']['median']:.0f} mm", 42, ACT, True, 'r')
    c.line([(760, 270), (1200, 270)], LINE, 2)
    for i, l in enumerate(('Far on the right, no training', 'picture showed a cup. So these', 'weights learned nothing useful.')):
        c.text(760, 322 + i * 42, l, 31, INK)
    for i, l in enumerate(('violet: middle of 30 starts,', 'light: from lowest to highest')):
        c.text(760, 480 + i * 38, l, 29, GRY)
    save(c, 'topic6_left_half')

# FIGURE D0_topic6_variety.png   slide "More variety in the training helps, and it costs"
if do('variety'):
    W, H = 1240, 600
    c = card(W, H)
    A = Axes(c, 90, 90, 1110, 380, 0, 4, 0, 42)
    A.frame([], [0, 10, 20, 30, 40], '', 'average miss (mm)')
    for i, (t, k) in enumerate((('cup alone', 'same kind'), ('a shadow', 'shadow'), ('a red box', 'red box'))):
        for j, (kind, col) in enumerate((('trained cup alone', GRY), ('trained with boxes and shadows', THINK))):
            m_, lo_, hi_ = NUM['variety'][kind[8:]][k]
            v = dict(median=m_, low=lo_, high=hi_)
            x0, y0 = A(i * 1.33 + .1 + j * .5, v['median'])
            x1, y1 = A(i * 1.33 + .1 + j * .5 + .46, 0)
            c.rrect(x0, y0, x1 - x0, y1 - y0, 5, fill=col)
            c.line([((x0 + x1) / 2, A(0, v['low'])[1]), ((x0 + x1) / 2, A(0, v['high'])[1])], INK, 3)
            if v['median'] > 5.6:
                c.text((x0 + x1) / 2, y1 - 12, f"{v['median']:.0f}", 38, WHITE, True, 'c')
            else:
                c.text((x0 + x1) / 2, A(0, v['high'])[1] - 14, f"{v['median']:.0f}", 38, col, True, 'c')
        c.text(A(i * 1.33 + .58, 0)[0], 516, t, 34, INK, True, 'c')
    c.rrect(430, 26, 30, 30, 5, fill=GRY)
    c.text(472, 52, 'trained with the cup alone', 32, GRY, True)
    c.rrect(840, 26, 30, 30, 5, fill=THINK)
    c.text(882, 52, 'with boxes and shadows', 32, THINK, True)
    c.text(620, 572, 'red cups, the same test pictures for both. 30 random starts, thin lines: best and worst', 29, GRY, al='c')
    save(c, 'topic6_variety')

# FIGURE D0_topic6_films.png     slide "The film trap"
if do('films'):
    W, H = 1240, 640
    c = card(W, H)
    import random
    R = NUM['leaks']
    d = random.Random(12)
    k = K.Kitchen('four colours', 'everywhere', False)
    F = [(d.uniform(60, 260), k.colour(d, 'four colours'), d.uniform(.8, 1.2)) for _ in range(6)]
    for j, (t, how) in enumerate((('frames mixed', 'frames mixed'), ('whole films apart', 'whole films apart'))):
        x0 = 30 + j * 610
        c.text(x0, 56, t, 38, INK, True)
        for f in range(6):
            for r_ in range(4):
                test = ((f * 7 + r_ * 3) % 4 == 0) if j == 0 else f == 4
                y = 82 + f * 58 + r_ * 12.5
                p = K.picture_of(F[f][0] + d.gauss(0, 1), F[f][1], F[f][2], dice=d)
                row(c, x0 + 40, y, 18, p, gap=1.5, h=11)
                c.rrect(x0, y, 26, 10.5, 2, fill=ACT if test else THINK)
        c.text(x0 + 345, 120, 'violet: training', 29, THINK, True)
        c.text(x0 + 345, 156, 'orange: test', 29, ACT, True)
        a, b = R[how][0], R[how][1]
        c.text(x0, 490, 'the test says', 33, INK)
        c.text(x0 + 560, 490, f'{a[0]:.0f} mm', 44, ACT if j == 0 else INK, True, 'r')
        c.text(x0, 550, '200 new pictures say', 33, INK)
        c.text(x0 + 560, 550, f'{b[0]:.0f} mm', 44, INK, True, 'r')
    c.line([(615, 24), (615, 580)], LINE, 3)
    c.text(620, 616, '40 films with 10 pictures each. In a film the cup hardly moves. Median of 30 starts', 29, GRY, al='c')
    save(c, 'topic6_films')

# FIGURE D0_topic5_filter.png    (still of the sliding filter with its table; the animation is in D0_animations_2d.py)
if do('filter_bars'):
    W, H = 1240, 560
    c = card(W, H)
    R, J = NUM['g5'], RUN
    data = [('new pictures', R['four colours everywhere, 8 neurons']['same kind'][0], R['four colours everywhere']['same kind'][0]), ('trained only on the left, tested on the right', R['four colours left half, 8 neurons']['right half'][0], R['four colours left half']['right half'][0])]
    c.text(40, 56, 'average miss, cups of four colours', 34, INK, True)
    for i, (t, a, b) in enumerate(data):
        y = 86 + i * 214
        c.text(40, y + 34, t, 33, INK, True)
        for m, (nm, v, col) in enumerate((('8 neurons, each sees the row: 401 numbers', a, GRY), ('4 small filters that slide: 44 numbers', b, THINK))):
            yy = y + 54 + m * 68
            w = max(6, v / 100 * 480)
            c.text(40, yy + 36, nm, 29, GRY if m == 0 else THINK, m == 1)
            c.rrect(600, yy, w, 52, 5, fill=col)
            c.text(600 + w + 14, yy + 38, f'{v:.0f} mm', 38, col, True)
    c.text(40, 528, 'median of 30 starts', 29, GRY)
    save(c, 'topic5_filter_bars')

# ================================================================ Go deeper
# FIGURE D0_G1_logistic.png
if do('logistic'):
    W, H = 1240, 560
    c = card(W, H)
    A = Axes(c, 110, 60, 1080, 390, -6, 6, 0, 1.05)
    A.frame([-6, -4, -2, 0, 2, 4, 6], [0, .5, 1], 'the sum s (raw score)', 'share p of “yes”', yf=lambda v: f'{v:.1f}')
    z = np.linspace(-6, 6, 200)
    A.line(z, 1 / (1 + np.exp(-z)), THINK, 7)
    c.line([A(0, 0), A(0, .5)], ACT, 3, dash=[8, 8])
    c.line([A(-6, .5), A(0, .5)], ACT, 3, dash=[8, 8])
    for v in (-2, 2):
        q = 1 / (1 + np.exp(-v))
        c.circ(*A(v, q), 12, fill=ACT, stroke=WHITE)
        c.text(A(v, q)[0] + (22 if v > 0 else -20), A(v, q)[1] + (34 if v > 0 else -10), f'{q:.2f}', 36, ACT, True, 'l' if v > 0 else 'r')
    save(c, 'G1_logistic')

# FIGURE D0_G1_softmax.png
if do('softmax'):
    W, H = 1240, 470
    c = card(W, H)
    z = np.array([2., 1., 0.])
    e = np.exp(z)
    q = e / e.sum()
    x = (240, 470, 700, 930)
    for t, xx in zip(('raw score s', 'e to the power s', 'share', 'loss if this is right'), x):
        c.text(xx, 60, t, 32, GRY, al='c')
    for i, n in enumerate(('left', 'middle', 'right')):
        y = 140 + i * 90
        c.text(40, y, n, 36, INK, True)
        c.text(x[0], y, f'{z[i]:.0f}', 38, THINK, True, 'c')
        c.text(x[1], y, f'{e[i]:.2f}', 38, INK, al='c')
        c.rrect(x[2] - 75, y - 40, 150 * q[i] / q.max(), 54, 5, fill=ACT, a=.35)
        c.text(x[2], y, f'{q[i]:.2f}', 38, ACT, True, 'c')
        c.text(x[3], y, f'{-np.log(q[i]):.2f}', 38, GRN, True, 'c')
    c.line([(30, 352), (1210, 352)], LINE, 3)
    c.text(40, 408, 'sum', 36, INK, True)
    c.text(x[1], 408, f'{e.sum():.2f}', 38, INK, al='c')
    c.text(x[2], 408, f'{q.sum():.2f}', 38, ACT, True, 'c')
    save(c, 'G1_softmax')

# FIGURE D0_G2_losses.png
if do('losses'):
    W, H = 1240, 600
    c = card(W, H)
    z = np.linspace(-4, 4, 300)
    c.text(40, 50, 'the loss of one error', 34, INK, True)
    c.text(660, 50, 'the errors it expects', 34, INK, True)
    A = Axes(c, 60, 80, 520, 380, -4, 4, 0, 8)
    B = Axes(c, 660, 80, 520, 380, -4, 4, 0, .62)
    A.frame([-4, -2, 0, 2, 4], [], 'error, in units of the usual error')
    B.frame([-4, -2, 0, 2, 4], [], 'error, in units of the usual error')
    d_ = 1.345
    hub = np.where(abs(z) < d_, z ** 2 / 2, d_ * abs(z) - d_ ** 2 / 2)
    for y, col, d in ((z ** 2 / 2, THINK, None), (abs(z), ACT, [16, 12]), (hub, SENSE, [3, 12])):
        A.line(z, y, col, 6, dash=d)
        p = np.exp(-y)
        p /= np.trapezoid(p, z) if hasattr(np, 'trapezoid') else np.trapz(p, z)
        B.line(z, p, col, 6, dash=d)
    for i, (t, col, d) in enumerate((('squares', THINK, None), ('distances', ACT, [16, 12]), ('Huber: a mixture', SENSE, [3, 12]))):
        x = 60 + i * 330
        c.line([(x, 566), (x + 70, 566)], col, 6, dash=d)
        c.text(x + 86, 577, t, 34, col, True)
    save(c, 'G2_losses')

# FIGURE D0_G3_valleys.png
if do('valleys'):
    W, H = 1240, 640
    c = card(W, H)
    left = X5 + 7.5
    for j, (t, x, w0, b0, wr, br) in enumerate((('pixels counted from the middle', X5, 10, 100, (6, 34), (90, 230)), ('pixels counted from the first one', left, 10, 25, (8, 32), (-80, 130)))):
        lam = np.linalg.eigvalsh(2 * np.array([[(x ** 2).mean(), x.mean()], [x.mean(), 1]]))
        rate, k = 2 / lam.sum(), f'{lam[1] / lam[0]:.3g}'
        A = Axes(c, 80 + j * 620, 90, 500, 400, *wr, *br)
        c.rrect(A.x, A.y, A.w, A.h, 4, fill=WHITE)
        ww, bb = np.meshgrid(np.linspace(*wr, 250), np.linspace(*br, 200))
        L = sum((ww * a + bb - y) ** 2 for a, y in zip(x, Y5)) / 5
        k_ = c.c
        k_.save()
        k_.rectangle(A.x, A.y, A.w, A.h)
        k_.clip()
        from matplotlib import pyplot as plt
        cs = plt.contour(ww, bb, L, [10, 50, 200, 500, 1000, 2000, 3500, 5500, 9000, 15000, 25000])
        for i, segs in enumerate(cs.allsegs):
            for g in segs:
                if len(g) > 2:
                    c.line([A(*p) for p in g], mix(THINK, WHITE, .15 + .07 * i), 3)
        way = descend(w0, b0, rate, 60, x)
        c.line([A(*p) for p in way], ACT, 3.5)
        [c.circ(*A(*p), 5, fill=ACT) for p in way]
        c.circ(*A(20, 160 if j == 0 else 10), 12, fill=GRN, stroke=WHITE, w=3)
        k_.restore()
        c.text(A.x, 48, t, 33, INK, True)
        c.text(A.x, 78, f'steepest curvature ÷ flattest = {k}', 29, GRY)
        c.text(A.x + 250, 528, 'mm per pixel', 29, INK, al='c')
        fin = way[-1]
        print(t, 'curvatures', lam, 'rate', rate, 'after 60 steps', fin, loss(*fin, x))
        c.text(A.x, 576, f'loss after 60 steps: {loss(*fin, x):.1f}' if loss(*fin, x) < 100 else f'loss after 60 steps: {loss(*fin, x):,.0f}', 34, ACT, True)
    c.text(620, 622, 'green: the best place. Both start with the same line and use the learning rate η* of the formula', 29, GRY, al='c')
    save(c, 'G3_valleys')

# FIGURE D0_G3_rates.png
if do('g3rates'):
    W, H = 1240, 580
    c = card(W, H)
    T = tests('red')['same kind']
    A = Axes(c, 100, 60, 1100, 400, .00008, .6, 0, 40, logx=True)
    A.frame([.0001, .001, .01, .1], [0, 10, 20, 30, 40], 'learning rate', 'average miss after 20 rounds (mm)', xf=lambda v: f'{v:g}')
    R, lo, hi, med, failed = [.0001, .0003, .001, .003, .01, .03, .05, .08, .09, .1, .2], [], [], [], {}
    for q in R:
        with np.errstate(all='ignore'):
            n, _, _, _ = train('red', 0, 400, 20, q)
            m = n.miss(*T)
        ok = np.isfinite(m) & (m < 1e6)                       # the exercise says "weights too large" at the same limit
        failed[q] = int((~ok).sum())
        m = np.where(ok, m, np.inf)
        med.append(float(np.median(m))), lo.append(m.min()), hi.append(m.max())
    print(list(zip(R, med, lo, hi)), 'too large:', failed)
    n = sum(v == 0 for v in failed.values())                      # the rates at which no training failed
    A.band(R[:n], lo[:n], [min(40, v) for v in hi[:n]], THINK, .2)
    A.line(R[:n], med[:n], THINK, 6)
    A.dots(R[:n], med[:n], 9, THINK)
    x = A((R[n - 1] * R[n]) ** .5, 0)[0]
    c.rrect(x, 60, 1200 - x, 400, 4, fill=WHITE)
    c.rrect(x, 60, 1200 - x, 400, 4, fill=ACT, a=.18)
    c.line([(x, 460), (1200, 460)], GRY, 3)
    for i, (s_, b_) in enumerate((('the weights', 1), ('get too large', 1), ('', 0), ('rate 0.1:', 0), (f'{failed[.1]} of 30 starts', 0), ('rate 0.2:', 0), (f'{failed[.2]} of 30 starts', 0))):
        c.text((x + 1200) / 2, 140 + 40 * i, s_, 29, ACT, bool(b_), 'c')
    save(c, 'G3_rates')


# FIGURE D0_G4_forward.png and D0_G4_backward.png    a network that one can calculate by hand
def small(back):
    W, H = 1240, 600
    c = card(W, H)
    P = dict(x1=(130, 150), x2=(130, 400), h1=(540, 150), h2=(540, 400), a=(930, 275))
    E = [('x1', 'h1', 0.5, -4), ('x2', 'h1', 0.25, -8), ('x1', 'h2', -1, -2), ('x2', 'h2', 1, -4), ('h1', 'a', 2, -2), ('h2', 'a', 1, -1)]
    pos = {('x1', 'h1'): .5, ('x2', 'h1'): .30, ('x1', 'h2'): .30, ('x2', 'h2'): .5, ('h1', 'a'): .5, ('h2', 'a'): .5}
    for u, v, w, g in E:
        (x0, y0), (x1, y1) = P[u], P[v]
        c.line([(x0, y0), (x1, y1)], PLUS if w > 0 else MINUS, 4)
    for u, v, w, g in E:
        (x0, y0), (x1, y1) = P[u], P[v]
        t = pos[(u, v)]
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        c.rrect(x - 50, y - 27, 100, 54, 10, fill=GRN if back else LT, stroke=GRN if back else (PLUS if w > 0 else MINUS), lw=3)
        c.text(x, y + 12, num(g) if back else num(w, 2).rstrip('0').rstrip('.'), 34, WHITE if back else (PLUS if w > 0 else MINUS), True, 'c')
    for k, v, col in (('x1', '1', SENSE), ('x2', '2', SENSE), ('h1', '−4' if back else '1', THINK), ('h2', '−2' if back else '0.5', THINK), ('a', '−2' if back else '3', ACT)):
        c.circ(*P[k], 58, fill=WHITE if back and k[0] != 'x' else col, stroke=col, w=6)
        c.text(P[k][0], P[k][1] + 14, v, 42, col if back and k[0] != 'x' else WHITE, True, 'c')
    if back:
        c.arrow(1130, 60, 90, 60, GRN, 6, 20)
        c.text(620, 42, 'backwards: how fast does the loss grow with this number?', 32, GRN, True, 'c')
        c.text(1010, 262, 'slope of the', 31, INK)
        c.text(1010, 298, 'answer', 31, INK)
    else:
        c.arrow(90, 60, 1130, 60, INK, 6, 20)
        c.text(620, 42, 'forwards: from the numbers to the answer', 32, INK, True, 'c')
        c.text(540, 232, 'bias 0', 30, THINK, al='c')
        c.text(540, 482, 'bias −0.5', 30, THINK, al='c')
        c.text(930, 357, 'bias 0.5', 30, ACT, al='c')
        c.text(1010, 262, 'answer 3', 32, ACT, True)
        c.text(1010, 300, 'right: 4', 32, GRN, True)
        c.text(1010, 338, 'loss: 1', 32, INK, True)
    c.text(40, 560, 'green boxes: slopes of the weights. In the circles: slopes of the outputs' if back else 'on the lines: weights. In the circles: outputs after the bend', 31, GRY)
    save(c, 'G4_backward' if back else 'G4_forward')


if do('small'):
    small(False)
    small(True)

# FIGURE D0_G6_attention.png
if do('attention'):
    W, H = 1240, 640
    c = card(W, H)
    E = NUM['g6_example']
    p = K.picture_of(190, CUPS['red'])
    s, x0 = 66, 150
    row(c, x0, 50, s, p, h=58)
    c.text(130, 90, 'pixels', 31, INK, True, 'r')
    c.text(130, 158, 'score', 31, INK, True, 'r')
    for i, v in enumerate(E['scores']):
        c.text(x0 + i * s + s / 2, 158, f'{v:.1f}', 29, INK, al='c')
    for i, v in enumerate(E['weights']):
        h = 200 * v / .32
        c.rrect(x0 + i * s + 6, 400 - h, s - 12, max(h, 2), 4, fill=ACT)
        c.text(x0 + i * s + s / 2, 392 - h, f'{v:.2f}' if v > .005 else '0', 28, ACT if v > .005 else GRY, True, 'c')
        c.text(x0 + i * s + s / 2, 452, f'{20 * i + 10}', 28, GRN, al='c')
    c.text(130, 390, 'weight', 31, ACT, True, 'r')
    c.text(130, 452, 'mm', 31, GRN, True, 'r')
    c.line([(x0, 402), (x0 + 16 * s, 402)], GRY, 2)
    a = float(np.dot(E['weights'], np.arange(16) * 20 + 10))
    print('attention answer', a)
    c.text(620, 540, 'answer = sum of weight × mm = ' + f'{a:.1f} mm', 38, INK, True, 'c')
    c.text(620, 596, 'the cup stands at 190 mm. The three pixels that are fully red get 0.32 each', 29, GRY, al='c')
    save(c, 'G6_attention')

# FIGURE D0_G6_sequence.png
if do('sequence'):
    W, H = 1240, 560
    c = card(W, H)
    for j, (t, sub) in enumerate((('one after the other', 'a memory is handed on'), ('all at once', 'each token looks at all'))):
        x0 = 40 + j * 620
        c.text(x0, 56, t, 36, INK, True)
        c.text(x0, 98, sub, 31, GRY)
        X = [x0 + 45 + i * 112 for i in range(5)]
        for i, x in enumerate(X):
            c.rrect(x - 40, 420, 80, 56, 10, fill=SENSE)
            c.text(x, 458, f't{i + 1}', 34, WHITE, True, 'c')
            c.circ(x, 220, 36, fill=THINK)
            if j == 0:
                c.arrow(x, 414, x, 264, SENSE, 5, 16)
                if i < 4:
                    c.arrow(x + 38, 220, x + 74, 220, ACT, 6, 16)
        if j == 1:
            for i in range(5):
                for m in range(5):
                    c.line([(X[i], 416), (X[m], 258)], SENSE, 3 if i != 4 else 3, .45)
        c.text(x0 + 270, 528, '5 steps, one must wait for the other' if j == 0 else '1 step, 5 × 5 = 25 pairs', 31, INK, True, 'c')
    c.line([(620, 24), (620, 536)], LINE, 3)
    save(c, 'G6_sequence')

# FIGURE D0_G7_double.png
if do('double'):
    W, H = 1240, 620
    c = card(W, H)
    R = {int(k): v for k, v in NUM['double'].items()}
    n = sorted(R)
    A = Axes(c, 100, 60, 1100, 440, 5, 3200, 0, 200, logx=True)
    A.frame([5, 10, 20, 60, 200, 800, 3200], [0, 50, 100, 150, 200], 'adjustable numbers (weights of the last layer)', 'average miss (mm)')
    A.line(n, [R[k][1][0] for k in n], ACT, 6, dash=[16, 12])
    A.line(n, [R[k][0][0] for k in n], THINK, 6)
    x = A(60, 0)[0]
    c.line([(x, 60), (x, 500)], GRY, 3, dash=[6, 10])
    c.text(x + 24, 104, f'60 numbers for 60 examples: {R[60][1][0]:.0f} mm', 33, ACT, True)
    c.text(A(800, 0)[0], A(0, 26)[1], f'new pictures: {R[3200][1][0]:.0f} mm', 33, ACT, True, 'c')
    c.text(A(6, 0)[0], A(0, 14)[1], 'training', 33, THINK, True)
    save(c, 'G7_double')

# FIGURE D0_G8_calibration.png
if do('calibration'):
    W, H = 1240, 600
    c = card(W, H)
    S = NUM['score']['shadow']['bins']
    A = Axes(c, 120, 60, 560, 420, 0, 1, 0, 1)
    A.frame([0, .2, .4, .6, .8, 1], [0, .2, .4, .6, .8, 1], 'average score of the group', 'share with a cup', xf=lambda v: f'{v:.1f}', yf=lambda v: f'{v:.1f}')
    A.line([0, 1], [0, 1], GRN, 4, dash=[14, 12])
    A.line([b[0] for b in S], [b[1] for b in S], ACT, 6)
    A.dots([b[0] for b in S], [b[1] for b in S], 11, ACT)
    c.text(A(.5, .3)[0], A(.5, .3)[1], 'score = share', 31, GRN, True)
    c.text(740, 100, 'pictures with shadows', 34, INK, True)
    for i, (a, b, d) in enumerate(S):
        y = 210 + i * 58
        c.text(850, y, f'{a:.2f}', 34, INK, True, 'c')
        c.text(1010, y, f'{b:.2f}', 34, ACT, True, 'c')
        c.text(1160, y, f'{100 * d:.0f}%', 34, GRY, al='c')
    for x, t in ((850, 'score'), (1010, 'with a cup'), (1160, 'pictures')):
        c.text(x, 156, t, 31, GRY, al='c')
    c.text(740, 540, 'all 30 trainings together', 29, GRY)
    save(c, 'G8_calibration')

# FIGURE D0_topic1_loop.png      slide "Two times in the life of a learned rule"
if do('loop'):
    W, H = 1240, 640
    c = card(W, H)
    p = K.picture_of(220, CUPS['red'])
    q = K.picture_of(110, CUPS['red'])
    for j, (t, y0, pic) in enumerate((('Training', 30, p), ('Use', 400, q))):
        c.text(40, y0 + 30, t, 40, THINK if j == 0 else ACT, True)
        y = y0 + 60
        row(c, 40, y + 36, 19, pic, h=34)
        c.arrow(358, y + 53, 420, y + 53, INK, 5, 16)
        c.rrect(434, y, 250, 108, 14, fill=THINK)
        c.text(559, y + 46, 'the rule', 36, WHITE, True, 'c')
        c.text(559, y + 86, 'with its knobs', 30, WHITE, al='c')
        c.arrow(692, y + 53, 754, y + 53, INK, 5, 16)
        c.text(770, y + 66, 'guess: 130 mm' if j == 0 else 'answer: 112 mm', 36, ACT, True)
    c.rrect(1040, 84, 170, 116, 14, fill=GRN)
    c.text(1125, 130, 'right:', 32, WHITE, al='c')
    c.text(1125, 172, '220 mm', 36, WHITE, True, 'c')
    c.line([(885, 180), (885, 262), (559, 262)], ACT, 6)
    c.line([(1125, 206), (1125, 262), (885, 262)], ACT, 6)
    c.arrow(559, 262, 559, 206, ACT, 6, 20)
    c.text(722, 306, '90 mm too far to the left: turn the knobs a little', 33, ACT, True, 'c')
    c.text(40, 262, 'again and again,', 31, GRY)
    c.text(40, 300, 'with many examples', 31, GRY)
    c.line([(30, 360), (W - 30, 360)], LINE, 3)
    c.arrow(1030, 513, 1080, 513, ACT, 6, 18)
    c.text(1096, 526, 'the hand', 34, ACT, True)
    c.text(40, 610, 'The knobs stand still now. There is no right answer to compare with.', 32, INK)
    save(c, 'topic1_loop')

# FIGURES D0_topic1_opener.png to D0_topic6_opener.png   dark pictures of the six topic openers (background = colour of the slide)
# FIGURE D0_topic1_opener.png: opener of topic D0.1
# FIGURE D0_topic2_opener.png: opener of topic D0.2
# FIGURE D0_topic3_opener.png: opener of topic D0.3
# FIGURE D0_topic4_opener.png: opener of topic D0.4
# FIGURE D0_topic5_opener.png: opener of topic D0.5
# FIGURE D0_topic6_opener.png: opener of topic D0.6
if do('openers'):
    DARK = tuple(int(q, 16) / 255 for q in ('22', '30', '3C'))
    SOFT = (0.62, 0.70, 0.76)
    VIO, ORA, TEA = (0.60, 0.55, 0.98), (1.0, 0.48, 0.30), (0.20, 0.75, 0.77)

    def dark(n, f):
        c = Cv(1140, 1180, bg=DARK)
        f(c)
        save(c, f'topic{n}_opener')

    def o1(c):
        import random
        d = random.Random(9)
        k = K.Kitchen('four colours', 'everywhere', False)
        for i in range(7):
            p, t = k.example(d)
            y = 90 + i * 125
            row(c, 40, y, 46, p)
            c.arrow(800, y + 22, 860, y + 22, SOFT, 5, 16)
            c.text(885, y + 40, f'{t:.0f} mm', 52, WHITE, True)
        p, t = k.example(d)
        row(c, 40, 1010, 46, p)
        c.arrow(800, 1032, 860, 1032, ORA, 6, 18)
        c.text(885, 1056, '?', 78, ORA, True)

    def o2(c):
        mm, y = 3.2, 560
        c.rrect(60, y, 320 * mm, 14, 4, fill=(.60, .56, .50))
        cup(c, 60 + 215 * mm, y, mm, (0.86, 0.17, 0.12))
        hand(c, 60 + 120 * mm, y, mm, (.72, .78, .82), up=60)
        a, b = 60 + 120 * mm, 60 + 215 * mm
        c.line([(a, 600), (a, 700)], ORA, 4), c.line([(b, 600), (b, 700)], ORA, 4)
        c.arrow((a + b) / 2, 660, b - 4, 660, ORA, 7, 22), c.arrow((a + b) / 2, 660, a + 4, 660, ORA, 7, 22)
        c.text((a + b) / 2, 770, '95 mm', 64, ORA, True, 'c')
        c.text(570, 940, 'How bad is that, as one number?', 52, WHITE, al='c')

    def o3(c):
        from matplotlib import pyplot as plt
        way = descend(10, 100, 0.04, 60)
        A = Axes(c, 60, 60, 1020, 1060, 6, 34, 85, 190)
        ww, bb = np.meshgrid(np.linspace(6, 34, 250), np.linspace(85, 190, 200))
        L = sum((ww * a + bb - y) ** 2 for a, y in zip(X5, Y5)) / 5
        for i, segs in enumerate(plt.contour(ww, bb, L, [12, 60, 180, 400, 750, 1200, 1800, 2500, 3400, 4500, 5800]).allsegs):
            for g in segs:
                if len(g) > 2:
                    c.line([A(*p) for p in g], mix(VIO, DARK, .05 + .075 * i), 5)
        c.line([A(*p) for p in way], ORA, 8)
        [c.circ(*A(*p), 11, fill=ORA) for p in way]
        c.circ(*A(20, 160), 22, fill=(.35, .85, .52), stroke=WHITE, w=5)

    def o4(c):
        P = [(150, 190), (150, 470), (150, 750), (150, 1030)]
        for (x, y), v, w in zip(P, (0.8, 0.5, 0.2, 0.9), (2, -1, .5, -1.6)):
            c.line([(x, y), (640, 610)], ORA if w > 0 else VIO, 8 + 9 * abs(w))
        for (x, y), v in zip(P, (0.8, 0.5, 0.2, 0.9)):
            c.circ(x, y, 74, fill=TEA)
            c.text(x, y + 20, str(v), 58, DARK, True, 'c')
        c.circ(640, 610, 140, fill=VIO)
        c.line([(560, 650), (640, 650), (720, 545)], WHITE, 16)
        c.arrow(790, 610, 950, 610, ORA, 14, 44)
        c.circ(1040, 610, 74, fill=ORA)
        c.text(1040, 630, '?', 62, DARK, True, 'c')

    def o5(c):
        w = net_red().v[0].reshape(3, 16)[0]
        s = 66
        row(c, 42, 120, s, K.picture_of(210, (0.86, 0.17, 0.12)))
        for i in range(16):
            t = min(1, abs(w[i]) / .39)
            if t > .05:
                c.line([(42 + (i + .5) * s, 190), (570, 560)], ORA if w[i] > 0 else VIO, 2 + 9 * t, .3 + .7 * t)
        c.circ(570, 590, 66, fill=ORA)
        c.text(570, 608, 'mm', 50, DARK, True, 'c')
        mm, y = 3.3, 1090
        c.rrect(42, y, 320 * mm, 14, 4, fill=(.60, .56, .50))
        cup(c, 42 + 210 * mm, y, mm, (0.86, 0.17, 0.12))
        hand(c, 42 + 210 * mm, y, mm, (.72, .78, .82), up=20)

    def o6(c):
        n, _, _, _ = train('red', 8, seeds=[1])
        mm = 2.9
        for j, (col, y) in enumerate((('red', 480), ('blue', 1060))):
            a = answer(n, K.picture_of(220, CUPS[col]))
            c.rrect(100, y, 320 * mm, 14, 4, fill=(.60, .56, .50))
            cup(c, 100 + 220 * mm, y, mm, (0.86, 0.17, 0.12) if j == 0 else (0.22, 0.42, 0.95))
            hand(c, 100 + a * mm, y, mm, (.35, .85, .52) if j == 0 else ORA, up=16)
            tick(c, 100 + a * mm - 240, y - 200, 36, j == 0)
            print('opener', col, a)
    for n, f in enumerate((o1, o2, o3, o4, o5, o6), 1):
        dark(n, f)

# FIGURE D0_G5_shift.png     slide "Move the picture, and the answers move along"  (the filter -1, 0, +1 on the red values)
if do('shift'):
    W, H = 1240, 640
    c = card(W, H)
    S, x0 = 58, 280
    for k, (mm, y, t) in enumerate(((100, 60, 'a cup'), (200, 350, 'the cup, 100 mm'))):
        p = K.picture_of(mm, CUPS['red'])
        r = np.array(p[:16])
        c.text(28, y + 40, t, 32, INK, True)
        if k:
            c.text(28, y + 78, 'further right', 32, INK, True)
        row(c, x0, y, S, p)
        h = np.maximum(0, np.r_[0, r[2:] - r[:-2], 0])
        base = y + 200
        c.line([(x0, base), (x0 + 16 * S, base)], GRY, 3)
        c.text(28, y + 160, 'the filter says', 32, ACT, True)
        for i in range(16):
            if h[i] > .01:
                q = h[i] * 260
                c.rrect(x0 + i * S + 6, base - q, S - 12, q, 4, fill=ACT)
                c.text(x0 + (i + .5) * S, base + 36, f'{h[i]:.2f}', 29, ACT, True, 'c')
        print('filter at', mm, h.round(2))
    save(c, 'G5_shift')
