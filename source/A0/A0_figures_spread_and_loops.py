"""Pictures and animations of A0.5 (spread and chance) and of A0.6 (a loop that improves a guess, Python).
One of them: .venv/bin/python A0/A0_figures_spread_and_loops.py <name>      All: without a name"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_draw import *

rng = np.random.default_rng(4)

# FIGURE A0_topic5_two_errors.png
#        A0, slide "Two kinds of error: always the same, or every time another" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py errors
if do('errors'):
    c = Cv(W, H)
    base = rng.normal(0, 1, (12, 2))
    base -= base.mean(0)
    for i in range(4):
        x, y = (i % 2) * 630, (i // 2) * 400
        c.rrect(x, y, 610, 380, 16, fill=LT)
        o = (x + 210, y + 190)
        for r_, col in ((160, WHITE), (110, LT), (60, WHITE)):
            c.circ(*o, r_, fill=col, stroke=LINE, w=4)
        c.circ(*o, 9, fill=GREEN)
        off = (78, -62) if i // 2 else (0, 0)
        sp = 44 if i % 2 else 13
        m = (o[0] + off[0], o[1] + off[1])
        for p in base:
            c.circ(m[0] + sp * p[0], m[1] + sp * p[1], 11, fill=THINK, stroke=WHITE, w=2)
        if i // 2:
            c.arrow(*o, *m, RED, 8, 26)
        c.text(x + 400, y + 120, ('small spread', 'large spread')[i % 2], 36, THINK, True)
        c.text(x + 400, y + 180, ('no offset', 'offset')[i // 2], 36, (GRY, RED)[i // 2], True)
        t = (('exact', ''), ('a mean', 'helps'), ('correct it', 'once'), ('do both', ''))[i]
        for k, q in enumerate(t):
            c.text(x + 400, y + 260 + 42 * k, q, 36, INK)
    save(c, 'A0_topic5_two_errors.png')

# FIGURE A0_topic5_mean_median.gif
#        A0, slide "Mean and median: one wrong number shows the difference" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py mean
if do('mean'):

    def scene(v):
        c = Cv(W, H)
        c.rrect(0, 0, W, H, 16, fill=LT)
        vals = [159, 163, v, 157, 161]
        m, md = sum(vals) / 5, sorted(vals)[2]
        X = lambda q: 90 + (q - 150) * 2.2
        y = 400
        c.line([(60, y), (1190, y)], INK, 6)
        for q in range(200, 651, 100):
            c.line([(X(q), y), (X(q), y + 18)], INK, 4)
            c.text(X(q), y + 60, str(q), 36, GRY, False, 'c')
        for q in vals:
            big = q == v and v > 170
            c.circ(X(q), y - 26, 18, fill=RED if big else THINK, stroke=WHITE, w=3)
        c.line([(X(m), y + 4), (X(m) - 26, y + 52), (X(m) + 26, y + 52)], ACT, 4, 1, None, True, ACT)
        c.line([(X(md), y - 60), (X(md) - 22, y - 104), (X(md) + 22, y - 104)], SENSE, 4, 1, None, True, SENSE)
        t = (['159', '163', f0(v), '157', '161'])
        x = 90
        for i, q in enumerate(t):
            c.text(x + 110, 120, q, 60, RED if i == 2 and v > 170 else THINK, True, 'r')
            x += 170
        c.text(1190, 120, 'mm', 44, GRY, False, 'r')
        if v > 170:
            c.text(X(v) if v < 560 else 1170, y - 66, 'typing mistake', 38, RED, True, 'c' if v < 560 else 'r')
        c.text(90, 560, 'median: the one in the middle', 42, SENSE, True)
        c.text(1190, 560, f0(md), 60, SENSE, True, 'r')
        c.text(90, 650, 'mean: the sum, divided by 5', 42, ACT, True)
        c.text(1190, 650, f0(m), 60, ACT, True, 'r')
        c.text(90, 724, 'the mean is the point where the line would balance', 34, GRY)
        return c.arr()

    fr = [scene(160)] * 40 + [scene(v) for v in move(160, 610, 56)]
    gif(fr, 'A0_topic5_mean_median.gif', hold=70)

# FIGURE A0_topic5_distances.png
#        A0, slide "The spread gets a number: the standard deviation" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py distances
if do('distances'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    X = lambda q: 620 + (q - 160) * 130
    c.rrect(X(158), 60, X(162) - X(158), 600, 0.1, fill=THINK, a=0.14)
    c.line([(X(160), 40), (X(160), 660)], INK, 5)
    for i, v in enumerate((159, 163, 160, 157, 161)):
        y = 130 + i * 115
        c.line([(X(160), y), (X(v), y)], ACT, 10) if v != 160 else None
        c.circ(X(v), y, 21, fill=THINK, stroke=WHITE, w=3)
        d = v - 160
        side = 1 if d > 0 else -1
        c.text(X(v) + (36 if d >= 0 else -36), y + 14, str(v), 44, THINK, True, 'l' if d >= 0 else 'r')
        if d:
            c.text((X(160) + X(v)) / 2, y - 18, f0(d) if d < 0 else f'+{d}', 38, ACT, True, 'c')
    for v in range(156, 165, 2):
        c.text(X(v), 710, str(v), 36, GRY, False, 'c')
    c.text(X(160) + 0, 756, 'violet band: 2 mm to each side of the mean', 34, THINK, True, 'c')
    save(c, 'A0_topic5_distances.png')

# FIGURE A0_topic5_bell.gif
#        A0, slide "Many small causes give a bell" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py bell
if do('bell'):
    N = 1000
    vals = np.random.default_rng(2).normal(160, 2, N)
    inside = int(((vals > 156) & (vals < 164)).sum())
    print('bell: inside 2 sigma', inside, 'of', N, ' inside 1 sigma', int(((vals > 158) & (vals < 162)).sum()))
    BW = 0.5

    def scene(n, end):
        c = Cv(W, H)
        X = lambda q: 620 + (q - 160) * 70
        Y0 = 640
        K = 4.8
        if end:
            c.rrect(X(156), 90, X(164) - X(156), Y0 - 90, 4, fill=THINK, a=0.10)
        h, e = np.histogram(vals[:n], bins=np.arange(152, 168.01, BW))
        for a, k in zip(e, h):
            if k:
                c.rrect(X(a) + 2, Y0 - k * K, BW * 70 - 4, k * K, 0.1, fill=THINK if 156 <= a < 164 else GRY)
        c.line([(130, Y0), (1110, Y0)], INK, 5)
        for q in range(154, 167, 2):
            c.line([(X(q), Y0), (X(q), Y0 + 14)], INK, 4)
            c.text(X(q), Y0 + 54, str(q), 36, GRY, False, 'c')
        if end:
            f = lambda q: N * BW / (2 * math.sqrt(2 * math.pi)) * math.exp(-0.5 * ((q - 160) / 2) ** 2)
            c.line([(X(152 + q / 10), Y0 - K * f(152 + q / 10)) for q in range(161)], ACT, 8)
            c.arrow(X(160), 62, X(156) + 4, 62, THINK, 6, 24)
            c.arrow(X(160), 62, X(164) - 4, 62, THINK, 6, 24)
            c.text(X(158), 46, '2σ', 42, THINK, True, 'c')
            c.text(X(162), 46, '2σ', 42, THINK, True, 'c')
            c.text(X(164) + 20, 210, '95 of 100', 44, THINK, True)
            c.text(X(164) + 20, 258, 'are in here', 40, THINK, True)
        c.text(30, 60, f'{n:,} readings', 40, INK, True)
        c.text(W / 2, 746, 'millimetres', 36, GRY, False, 'c')
        return c.arr()

    ns = [int(round(1 + (N - 1) * (i / 109) ** 2)) for i in range(110)]
    fr = [scene(n, False) for n in ns] + [scene(N, False)] * 14 + [scene(N, True)]
    gif(fr, 'A0_topic5_bell.gif', hold=70)

# FIGURE A0_topic5_sixteen.gif
#        A0, slide "The mean of sixteen readings has a quarter of the spread" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py sixteen
if do('sixteen'):
    A1_, A16 = cloud((37, 53)), cloud((37, 53), readings=16)
    m0 = pencil(37, 53)

    def scene(n):
        c = Cv(W, H)
        for i, (pts, t, v, col) in enumerate(((A1_, 'one reading of each angle', rms(A1_), ACT), (A16, 'mean of 16 readings', rms(A16), THINK))):
            x = i * 630
            c.rrect(x, 0, 610, H, 16, fill=LT)
            o, k = (x + 305, 380), 13.5
            c.c.save()
            c.c.rectangle(x, 90, 610, 600)
            c.c.clip()
            for q in range(-3, 4):
                c.line([(o[0] + q * 10 * k, 100), (o[0] + q * 10 * k, 660)], LINE, 2)
                c.line([(x + 14, o[1] + q * 10 * k), (x + 596, o[1] + q * 10 * k)], LINE, 2)
            for p in pts[:n]:
                c.circ(o[0] + 10 * (p[0] - m0[0]) * k, o[1] - 10 * (p[1] - m0[1]) * k, 9, fill=col, a=0.6)
            c.c.restore()
            c.circ(*o, 9, fill=INK)
            c.text(x + 305, 62, t, 40, INK, True, 'c')
            if n >= len(pts):
                words(c, x + 305, 738, [('usual distance  ', GRY, False), (f1(10 * v) + ' mm', col, True)], 44, 'c')
            else:
                c.text(x + 305, 738, f'{n} dots', 40, GRY, False, 'c')
        c.rrect(14, 96, 268, 46, 6, fill=LT)
        c.text(24, 130, 'one square is 1 cm', 32, GRY)
        return c.arr()

    fr = [scene(n) for n in range(2, 201, 2)]
    gif(fr, 'A0_topic5_sixteen.gif', hold=60)

# FIGURE A0_topic5_multiply.png
#        A0, slide "Two things must both work: multiply" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py multiply
if do('multiply'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    x0, y0, k = 90, 150, 56
    for i in range(10):
        for j in range(10):
            ok1, ok2 = i < 9, j < 9
            col = GRN if ok1 and ok2 else RED if not ok1 and not ok2 else AMB
            c.rrect(x0 + i * k + 3, y0 + j * k + 3, k - 6, k - 6, 8, fill=col)
    c.text(x0 + 4.5 * k, y0 - 28, 'grip works: 9 of 10', 40, INK, True, 'c')
    k_ = c.c
    k_.save()
    k_.translate(x0 - 24, y0 + 4.5 * k)
    k_.rotate(-math.pi / 2)
    c.text(0, 0, 'seen: 9 of 10', 40, INK, True, 'c')
    k_.restore()
    x1 = 700
    for y, t, n, col in ((230, 'both work', '81 of 100', GRN), (330, 'only one works', '18 of 100', DAMB), (430, 'both fail', '1 of 100', RED)):
        c.rrect(x1, y - 34, 40, 40, 8, fill={DAMB: AMB}.get(col, col))
        c.text(x1 + 56, y, t, 38, INK, True)
        c.text(1215, y, n, 40, col, True, 'r')
    c.line([(x1, 500), (1200, 500)], GRY, 4)
    c.text(x1, 580, '0.9 × 0.9 = 0.81', 58, GRN, True)
    c.text(x1, 650, 'five steps like this:', 38, GRY)
    c.text(x1, 702, 'only 59 of 100 jobs', 42, INK, True)
    save(c, 'A0_topic5_multiply.png')

# FIGURE A0_topic5_right_angle.png
#        A0, slide "Two errors add like the sides of a right angle" | topic A0.5
#        only this one: python3 A0/A0_figures_spread_and_loops.py rightangle
if do('rightangle'):
    c = Cv(W, H)
    c.rrect(0, 0, W, H, 16, fill=LT)
    k = 104
    o = (110, 500)
    a, b = 5.5, 2.6
    B, C_ = (o[0] + a * k, o[1]), (o[0] + a * k, o[1] - b * k)
    c.line([o, B], THINK, 16)
    c.line([B, C_], ACT, 16)
    c.line([o, C_], INK, 16)
    c.line([(B[0] - 34, B[1]), (B[0] - 34, B[1] - 34), (B[0], B[1] - 34)], GRY, 4)
    c.text((o[0] + B[0]) / 2, o[1] + 62, 'shoulder 5.5 mm', 46, THINK, True, 'c')
    c.text(B[0] + 30, (B[1] + C_[1]) / 2 + 14, 'elbow 2.6 mm', 46, ACT, True)
    c.text((o[0] + C_[0]) / 2 - 24, (o[1] + C_[1]) / 2 - 34, 'together 6.1 mm', 46, INK, True, 'r')
    c.text(740, 110, '5.5² = 30.25', 42, THINK, True)
    c.text(740, 170, '2.6² = 6.76', 42, ACT, True)
    c.text(740, 230, 'together 37.01, root 6.1', 42, INK, True)
    c.rrect(60, 620, W - 120, 120, 14, fill=WHITE)
    words(c, W / 2, 696, [('not', RED, True), ('  5.5 + 2.6 = 8.1 mm.  Both are rarely at their worst together.', INK, False)], 42, 'c')
    save(c, 'A0_topic5_right_angle.png')

# FIGURE A0_topic6_backwards.png
#        A0, slide "The question of a robot often runs backwards" | topic A0.6
#        only this one: python3 A0/A0_figures_spread_and_loops.py backwards
if do('backwards'):
    c = Cv(W, H)
    for i in range(2):
        x = i * 630
        s = Sheet(c, (x, 0, 610, H), (x + 120, 640), 17.5, x=(0, 25), y=(0, 28), numbers=0, axlen=(25, 28))
        if i == 0:
            s.arm(37, 53, 30)
            s.angles(37, 53, 90, fs=44)
            c.text(s((16, 27))[0] + 30, s((16, 27))[1] + 8, '(?, ?)', 48, INK, True)
        else:
            q = (22.2, 102.2)
            s.arm(*q, 30, 0.22)
            s.ring((10, 20), 28)
            c.text(s((10, 20))[0] + 44, s((10, 20))[1] + 4, '(10, 20)', 48, GREEN, True)
            c.text(s((9, 0))[0] - 30, s((9, 0))[1] - 26, '?°', 54, THINK, True)
            c.text(s((20, 11))[0], s((20, 11))[1] + 10, '?°', 54, ACT, True)
        c.text(x + 305, 62, ('forwards', 'backwards')[i], 48, INK, True, 'c')
        c.text(x + 305, 730, ('angles given: a formula', 'point given: which angles?')[i], 40, (GRN, ACT)[i], True, 'c')
    save(c, 'A0_topic6_backwards.png')

# FIGURE A0_topic6_four_tries.png
#        A0, slide "Try a little: which small turn helps?" | topic A0.6
#        only this one: python3 A0/A0_figures_spread_and_loops.py tries
if do('tries'):
    c = Cv(W, H)
    s = Sheet(c, (0, 0, 640, H), (90, 660), 21.5, x=(0, 20), y=(0, 20), numbers=0, axlen=(23.5, 26))
    s.arm(0, 90, 36)
    c.text(s((20, 15))[0] - 34, s((20, 15))[1] + 40, '(20, 15)', 40, INK, True, 'r')
    c.text(s((10, 20))[0] - 38, s((10, 20))[1] - 16, '(10, 20)', 40, GREEN, True, 'r')
    s.ring((10, 20), 26)
    s.dash((20, 15), (10, 20), ACT, 7, (4, 14))
    c.text(s((15, 17.5))[0] + 40, s((15, 17.5))[1] - 40, '11.18 cm', 42, ACT, True, 'c')
    x0 = 690
    c.text(x0, 60, 'turn by 1°', 36, GRY, True)
    c.text(1220, 60, 'gap in cm', 36, GRY, True, 'r')
    g0 = gap((0, 90), (10, 20))
    rows = [('shoulder', '+1°', (1, 90), THINK), ('shoulder', '−1°', (-1, 90), THINK), ('elbow', '+1°', (0, 91), ACT), ('elbow', '−1°', (0, 89), ACT)]
    for i, (n, d, q, col) in enumerate(rows):
        y = 140 + i * 96
        g_ = gap(q, (10, 20))
        ok = g_ < g0
        c.rrect(x0 - 14, y - 58, 554, 84, 12, fill=LT)
        c.text(x0 + 6, y, n, 42, col, True)
        c.text(x0 + 200, y, d, 42, INK, True)
        c.text(x0 + 430, y, f2(g_), 46, GRN if ok else RED, True, 'r')
        (c.arrow(x0 + 490, y - 42, x0 + 490, y + 14, GRN, 9, 28) if ok else c.arrow(x0 + 490, y + 14, x0 + 490, y - 42, RED, 9, 28))
    c.text(x0, 590, 'slope of the shoulder', 38, THINK, True)
    c.text(1220, 590, '−0.39', 48, THINK, True, 'r')
    c.text(x0, 655, 'slope of the elbow', 38, ACT, True)
    c.text(1220, 655, '−0.23', 48, ACT, True, 'r')
    c.text(x0, 725, 'cm for each degree: both turns help', 34, GRY)
    save(c, 'A0_topic6_four_tries.png')

# FIGURE A0_topic6_three_steps.gif
#        A0, slide "How far should one step go?" | topic A0.6
#        only this one: python3 A0/A0_figures_spread_and_loops.py steps
if do('steps'):
    TG = (10, 20)
    ways = [(st, search((0, 90), TG, st, 30), col, n) for st, col, n in ((0.3, SENSE, 'small step'), (3, GRN, 'middle step'), (15, RED, 'very large step'))]

    def scene(r_):
        c = Cv(W, H)
        for i, (st, way, col, n) in enumerate(ways):
            x = i * 416
            s = Sheet(c, (x, 0, 400, 440), (x + 90, 390), 10.6, x=(0, 25), y=(0, 30), numbers=0, axes=False)
            k = min(int(r_), len(way) - 1)
            u = ease(min(1, (r_ - int(r_)) * 1.6)) if k < len(way) - 1 else 0
            q = tuple(way[k][j] + (way[min(k + 1, len(way) - 1)][j] - way[k][j]) * u for j in (0, 1))
            c.c.save()
            c.c.rectangle(x, 0, 400, 440)
            c.c.clip()
            pts = [s(pencil(*w)) for w in way[: k + 1]]
            if len(pts) > 1:
                c.line(pts, col, 3, 0.5)
            s.arm(*q, 20)
            s.ring(TG, 17)
            c.c.restore()
            c.text(x + 200, 46, n, 40, col, True, 'c')
        X, Y = chart(c, (110, 520, 1000, 190), (0, 24, 4), (0, 20, 10), None, 'gap in cm', yf=f0)
        c.text(1126, 716, 'rounds', FS, GRY, False)
        for st, way, col, n in ways:
            g_ = [gap(w, TG) for w in way][: min(int(r_), 24) + 1]
            if len(g_) > 1:
                c.line([(X(j), Y(min(v, 21))) for j, v in enumerate(g_)], col, 7)
            c.circ(X(len(g_) - 1), Y(g_[-1]), 11, fill=col)
        return c.arr()

    fr = [scene(0)] * 12 + [scene(i / 7) for i in range(24 * 7 + 1)]
    gif(fr, 'A0_topic6_three_steps.gif', hold=40)

# FIGURE A0_topic6_stuck.png
#        A0, slide "When the loop does not arrive" | topic A0.6
#        only this one: python3 A0/A0_figures_spread_and_loops.py stuck
if do('stuck'):
    c = Cv(W, H)
    a = search((0, 90), (30, 25), 3)[-1]
    for i in range(2):
        x = i * 630
        s = Sheet(c, (x, 0, 610, H), (x + 60, 560 if i == 0 else 400), 14.6, x=(0, 25), y=(0, 28), numbers=0, axes=False)
        if i == 0:
            arc(c, s((0, 0)), 35 * 14.6, 0, 74, GRY, 4, 0.7)
            c.text(s((20, 1))[0], s((20, 1))[1] + 50, 'as far as the arm goes', 34, GRY, False, 'c')
            s.arm(*a, 28)
            s.ring((30, 25), 24)
            c.text(s((30, 25))[0] - 6, s((30, 25))[1] - 44, 'target', 40, GREEN, True, 'c')
        else:
            s.arm(0, 0, 28)
            s.ring((20, 0), 40)
            c.text(s((20, 0))[0] - 40, s((20, 0))[1] + 84, 'target', 40, GREEN, True, 'c')
            e, p = elbow(-26), pencil(-26, 0)
            c.line([s((0, 0)), s(e), s(p)], ACT, 6, 0.8, [6, 14])
            c.line([s((20 + 15 * math.cos(q / 30 * math.pi), 15 * math.sin(q / 30 * math.pi))) for q in range(61)], SENSE, 6, 0.9, [6, 14])
            c.text(x + 34, 118, 'elbow: the gap stays 15 cm', 36, SENSE, True)
            c.text(x + 34, 560, 'shoulder:', 36, ACT, True)
            c.text(x + 34, 604, 'it grows', 36, ACT, True)
        c.text(x + 305, 62, ('too far away', 'straight ahead')[i], 46, INK, True, 'c')
        c.rrect(x + 40, 640, 530, 110, 14, fill=WHITE)
        c.text(x + 305, 712, ('100 rounds: 4.1 cm left', 'never starts: 15 cm left')[i], 42, RED, True, 'c')
    save(c, 'A0_topic6_stuck.png')

# FIGURE A0_topic6_loop_runs.gif
#        A0, slide "A list and a loop: the computer repeats, you do not" | topic A0.6
#        only this one: python3 A0/A0_figures_spread_and_loops.py runs
if do('runs'):
    import cairocffi as CC

    CODE = ['speeds = [0.1, 0.2, 0.2, 0.1]', 'way = 0', 'for v in speeds:', '    way = way + v * 0.5', 'print(round(way, 2))']
    steps = [(0, None, None, -1, ''), (1, None, 0, -1, '')]
    way = 0
    for i, v in enumerate((0.1, 0.2, 0.2, 0.1)):
        steps.append((2, v, way, i, ''))
        way = way + v * 0.5
        steps.append((3, v, way, i, ''))
    steps.append((4, 0.1, way, -1, str(round(way, 2))))

    def scene(st, u=1):
        ln, v, wy, idx, out = steps[st]
        c = Cv(W, H)
        c.rrect(0, 0, W, 392, 16, fill=INK)
        c.rrect(18, 26 + ln * 70, W - 36, 64, 10, fill=ACT, a=0.55)
        k = c.c
        k.select_font_face('Courier New', CC.FONT_SLANT_NORMAL, CC.FONT_WEIGHT_BOLD)
        k.set_font_size(42)
        for i, t in enumerate(CODE):
            c.col(WHITE)
            k.move_to(48, 72 + i * 70)
            k.show_text(t)
        c.text(40, 460, 'the list', 36, GRY, True)
        for i, q in enumerate((0.1, 0.2, 0.2, 0.1)):
            on = i == idx
            c.rrect(40 + i * 128, 484, 112, 84, 12, fill=ACT if on else LT, stroke=ACT if on else LINE, lw=4)
            c.text(96 + i * 128, 542, str(q), 46, WHITE if on else INK, True, 'c')
        for x, n, q, col in ((620, 'v', None if v is None else str(v), ACT), (900, 'way', None if wy is None else f2(wy), THINK)):
            c.text(x, 460, n, 36, col, True)
            c.rrect(x, 484, 220, 84, 12, fill=WHITE, stroke=col if q else LINE, lw=6)
            if q:
                c.text(x + 110, 543, q, 50, col, True, 'c')
        c.text(40, 670, 'the screen shows', 36, GRY, True)
        c.rrect(340, 616, 780, 90, 12, fill=INK)
        if out:
            k.select_font_face('Courier New', CC.FONT_SLANT_NORMAL, CC.FONT_WEIGHT_BOLD)
            k.set_font_size(44)
            c.col(AMB)
            k.move_to(368, 676)
            k.show_text(out)
        return c.arr()

    fr = []
    for i in range(len(steps)):
        fr += [scene(i)] * (17 if i < len(steps) - 1 else 1)
    gif(fr, 'A0_topic6_loop_runs.gif', hold=36)
