"""More figures of lecture A4, part 2: springs, five things, wide ring, van, pin, curves, windows, slip, strange muscles, valve.

    .venv/bin/python A4/A4_part2_more_figures.py springs things ring van pin curves windows slip strange
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from A4_part2_drawing import *

do = do_(sys.argv[1:])
# FIGURE A4_part2_intro_springs.gif
#        A4, part 2, opening | "One millimetre too far" | book: opening of the chapter
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py springs
if do('springs'):
    W, H = 1240, 640
    cases = [('Hard', '300 N per mm', 300, 14, 16, ACT), ('Medium', '3 N per mm', 3, 8, 24, THINK), ('Soft', '0.3 N per mm', 0.3, 4, 28, SENSE)]
    N = 90
    fr = []
    for k in range(N):
        u = k / N
        dn = ease((u - 0.10) / 0.35) * (1 - ease((u - 0.80) / 0.18))
        c = Cv(W, H)
        for i, (nm, sub, ks, lw, sw, col) in enumerate(cases):
            x0 = i * 418
            panel(c, x0, 404, H, nm, sub)
            X = x0 + 150
            yt, z = 500, 74 * dn
            c.rrect(x0 + 30, yt, 256, 26, 4, fill=GRY)
            c.rrect(X - 78, 180 + z, 156, 66, 10, fill=INK)
            spring(c, (X, 246 + z), (X, yt - 40), 7, sw, AMB, lw, 0.10)
            c.rrect(X - 46, yt - 40, 92, 40, 8, fill=col)
            # the way of the hand, drawn enlarged
            xm = x0 + 262
            c.line([(xm - 26, 180), (xm + 24, 180)], (0.62, 0.68, 0.73), 4)
            c.line([(xm - 26, 254), (xm + 24, 254)], (0.62, 0.68, 0.73), 4)
            if z > 26:
                c.arrow(xm, 180, xm, 180 + z, INK, 7, 20)
            c.text(xm + 34, 228, '1 mm', 32, INK, True)
            f = ks * dn
            t = f'{f:.0f} N' if ks > 100 else f'{f:.1f} N'
            c.text(x0 + 28, 600, t, 52, col if dn > 0.02 else GRY, True)
            if f > 20:
                c.arrow(x0 + 344, 574, x0 + 344, 574 - 0.62 * f, col, 20, 44)
        fr.append(c.arr())
    k0 = 55
    write_gif([fr[k0]] * 14 + fr[k0:] + fr[:k0], GIF + 'A4_part2_intro_springs.gif', 14, 64, dither='none')

# FIGURE A4_part2_intro_things.png
#        A4, part 2, opening | "Five things for one hand" | book: opening of the chapter
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py things
if do('things'):
    W, H = 1820, 560
    c = Cv(W, H)
    names = [('Paper cup', '200 g', '5 N'), ('Egg', '60 g', '25 N'), ('Wooden block', '800 g', '300 N'), ('Glass bottle', '500 g', '60 N'), ('Steel block', '3 kg', '2,000 N')]
    for i, (n, m, b) in enumerate(names):
        x0 = i * 366
        c.rrect(x0 + 1, 1, 354, H - 2, 18, fill=LT)
        X, Y = x0 + 178, 300
        c.line([(x0 + 40, Y + 6), (x0 + 316, Y + 6)], LINE, 10)
        [lambda: cup(c, X, Y, 170), lambda: egg(c, X, Y, 124), lambda: block(c, X - 14, Y, 122, 160, WOODC, True), lambda: bottle(c, X, Y, 250), lambda: block(c, X - 14, Y, 122, 160, STEEL)][i]()
        c.text(X, 378, n, 42, INK, True, 'c')
        c.text(X, 432, m, 42, INK, False, 'c')
        c.text(X, 494, 'breaks above', 34, GRY, False, 'c')
        c.text(X, 538, b, 42, ACT, True, 'c')
    save(c, 'A4_part2_intro_things.png')

# FIGURE A4_part2_topic5_ring.png
#        A4, part 2, topic A4.5 | "A small gear needs a strong motor" | book: section A4.5
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py ring
if do('ring'):
    old, sys.argv = sys.argv, [sys.argv[0], 'nothing']  # take only the class, do not draw the machines of part 1 again
    from A4_part1_cut_open_animations import Machine, circle

    sys.argv = old

    PHC2 = [(0.93, 0.42, 0.22), (0.10, 0.62, 0.64), (0.47, 0.41, 0.84)]
    W, H = 1240, 560
    im = []
    for r, l in ((40, 60), (80, 30)):
        M = Machine((0, 0, 0), 1.9, 30, -24, w=620, h=470)
        n = 24 if r == 40 else 48
        for i in range(n):
            a0, a1 = 2 * pi * i / n, 2 * pi * (i + 0.93) / n
            t = np.linspace(a0, a1, 8)
            P_ = np.r_[np.stack([r * np.cos(t), r * np.sin(t)], 1), np.stack([(r - 9) * np.cos(t[::-1]), (r - 9) * np.sin(t[::-1])], 1)]
            M.ext('ring', P_, -l / 2, l, PHC2[i % 3])
        M.ext('ring', circle(r - 9, 90), -l / 2 + 2, l - 4, (0.52, 0.58, 0.63), holes=[circle(r - 14, 90)])
        M.build()
        setb(M.R, 'ring', (0, 0, 0), ry(pi / 2) @ rz(0.2))
        im.append(over(M.R.frame(), [241, 244, 246]))
    c = Cv(W, H)
    a = c.arr()
    a[:] = np.array([241, 244, 246], np.uint8)
    a[90:560, 0:620], a[90:560, 620:1240] = im[0], im[1]
    c = from_arr(a)
    c.line([(620, 30), (620, 530)], LINE, 4)
    for i, (t, s_1, tq, col) in enumerate((('Narrow and long', 'radius 40 mm, length 60 mm', '1 Nm', THINK), ('Wide and flat', 'radius 80 mm, length 30 mm', '2 Nm', ACT))):
        c.text(30 + 620 * i, 48, t, 38, INK, True)
        c.text(30 + 620 * i, 88, s_1, 31, GRY)
        c.text(30 + 620 * i, 532, tq, 46, col, True)
    save(c, 'A4_part2_topic5_ring.png')

# FIGURE A4_part2_topic6_van.png
#        A4, part 2, topic A4.6 | "What 200 bar means" | book: section A4.6
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py van
if do('van'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.line([(60, 590), (1180, 590)], GRY, 8)
    # van
    k = c.c
    X, Y = 330, 330
    c.rrect(X, Y - 210, 520, 210, 26, fill=(0.80, 0.84, 0.88))
    poly(c, [(X + 480, Y - 208), (X + 590, Y - 208), (X + 680, Y - 96), (X + 700, Y - 90), (X + 700, Y), (X + 480, Y)], (0.80, 0.84, 0.88))
    poly(c, [(X + 540, Y - 186), (X + 586, Y - 186), (X + 648, Y - 100), (X + 540, Y - 100)], (0.35, 0.48, 0.58))
    c.line([(X + 460, Y - 190), (X + 460, Y - 14)], (0.62, 0.68, 0.73), 4)
    c.text(X + 220, Y - 90, '2.5 tonnes', 58, INK, True, 'c')
    for xw in (X + 120, X + 570):
        c.circ(xw, Y + 6, 58, fill=INK)
        c.circ(xw, Y + 6, 26, fill=(0.62, 0.68, 0.73))
    # cylinder with piston under the middle
    xc = X + 345
    c.rrect(xc - 100, Y - 4, 200, 18, 4, fill=INK)
    c.line([(xc, Y + 16), (xc, 440)], GRY, 34)
    c.rrect(xc - 42, 400, 84, 186, 8, fill=WHITE, stroke=INK, lw=8)
    c.rrect(xc - 36, 446, 72, 136, 2, fill=AMB)
    c.rrect(xc - 37, 428, 74, 24, 2, fill=GRY)
    for q in (-20, 0, 20):
        c.arrow(xc + q, 520, xc + q, 462, WHITE, 5, 15)
    c.line([(xc + 40, 560), (1010, 560)], AMBD, 12)
    c.rrect(1010, 480, 150, 104, 10, fill=INK)
    c.text(1085, 526, 'pump', 34, WHITE, True, 'c')
    c.text(1085, 564, '200 bar', 34, AMB, True, 'c')
    c.line([(xc - 34, 612), (xc + 34, 612)], ACT, 6)
    c.text(xc - 60, 540, 'piston', 36, INK, True, 'r')
    c.text(xc - 60, 576, '40 mm wide', 34, ACT, True, 'r')
    save(c, 'A4_part2_topic6_van.png')

# FIGURE A4_part2_topic6_strange.png
#        A4, part 2, topic A4.6 | "Stranger muscles" | book: section A4.6
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py strange
if do('strange'):
    W, H = 1820, 700
    c = Cv(W, H)
    T = [
        ('Memory metal', 'a wire that gets shorter', 'when it is warm', 'moves up to 8%, slow'),
        ('Piezo crystal', 'a crystal that grows', 'under a voltage', 'moves up to 2%, fast'),
        ('Electric rubber', 'two charged layers squeeze', 'the rubber between them', 'moves a lot, needs high voltage'),
        ('Magnetic rubber', 'a rubber strip with magnetic', 'powder bends in a field', 'moves without a cable'),
    ]
    for i, (a, b1, b2, d) in enumerate(T):
        x0 = i * 458
        c.rrect(x0 + 1, 1, 444, H - 2, 18, fill=LT)
        c.text(x0 + 26, 56, a, 44, INK, True)
        for q in (0, 1):  # before, after
            y = 170 + q * 150
            c.text(x0 + 26, y - 40, ('cold', 'warm') [q] if i == 0 else ('0 V', 'voltage on')[q] if i < 3 else ('no field', 'magnet near')[q], 32, GRY)
            X = x0 + 222
            if i == 0:
                L = 330 - 46 * q
                c.line([(x0 + 40, y), (x0 + 40 + L, y)], ACT if q else (0.55, 0.60, 0.65), 9)
                c.circ(x0 + 40, y, 13, fill=INK)
                c.rrect(x0 + 40 + L, y - 26, 44, 52, 6, fill=INK)
            elif i == 1:
                L = 250 + 26 * q
                n = 8
                for j in range(n):
                    c.rrect(x0 + 60 + j * L / n, y - 26, L / n - 5, 52, 3, fill=THINK if j % 2 else (0.72, 0.69, 0.90))
                c.rrect(x0 + 40, y - 34, 16, 68, 3, fill=INK)
                c.line([(x0 + 60 + 250, y - 40), (x0 + 60 + 250, y + 40)], GRY, 3)
            elif i == 2:
                w, h = (190, 56) if not q else (290, 28)
                c.rrect(X - w / 2, y - h / 2, w, h, 4, fill=(0.98, 0.83, 0.55))
                for sg in (-1, 1):
                    c.rrect(X - w / 2, y + sg * (h / 2 + 5) - 5, w, 10, 3, fill=INK)
                    if q:
                        c.arrow(X, y + sg * 58, X, y + sg * 28, ACT, 7, 18)
            else:
                P = [(x0 + 70 + 250 * v, y + (-62 * v * v * q)) for v in np.linspace(0, 1, 30)]
                c.line(P, SENSE, 20)
                c.rrect(x0 + 46, y - 34, 28, 68, 4, fill=INK)
                if q:
                    c.rrect(x0 + 300, y - 118, 90, 34, 4, fill=ACT)
                    c.rrect(x0 + 345, y - 118, 45, 34, 4, fill=(0.22, 0.42, 0.74))
        c.text(x0 + 26, 474, b1, 33, INK)
        c.text(x0 + 26, 514, b2, 33, INK)
        c.text(x0 + 26, 592, d if len(d) < 26 else d[: d.index(',') + 1], 34, AMBD if i != 3 else SENSE, True)
        c.text(x0 + 26, 634, d[d.index(',') + 2 :], 34, AMBD, True) if len(d) >= 26 else None
    save(c, 'A4_part2_topic6_strange.png')

# FIGURE A4_part2_topic7_slip.gif
#        A4, part 2, topic A4.7 | "The reflex: press harder when it slips" | book: section A4.7
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py slip
if do('slip'):
    W, H = 1240, 640
    S, F = Q['reflex']['10000_0']
    S = np.array(S)
    F = np.array(F)
    n0 = next(i for i in range(6, len(S)) if S[i] - S[i - 1] < 0.02 and F[i] > 50)
    end = min(len(S) - 1, n0 + 14)
    N = 84
    fr = []
    for k in range(N):
        u = k / N
        q = 0 if u < 0.12 else (u - 0.12) / 0.62 * end if u < 0.74 else end
        i = int(min(q, end))
        s, f = S[i], F[i]
        moving = 0.12 <= u < 0.74 and S[min(i + 1, end)] - S[max(i - 1, 0)] > 0.05
        c = Cv(W, H)
        panel(c, 0, 640, H, 'The hand lifts a steel block', 'slow motion')
        panel(c, 656, 584, H, 'What the finger feels and does', '')
        X = 320
        rise = 1000 * (min(q, end) * 0.004) ** 2  # mm, the hand goes up with 2 m/s^2. The block stands on the table until friction carries it
        yh = 330 - 4 * rise
        yb = min(330, yh + 4 * s)
        c.rrect(X - 76, yb - 90, 152, 210, 6, fill=STEEL)
        for sd in (-1, 1):
            c.rrect(X + sd * 106 - 28, yh - 78, 56, 156, 10, fill=INK)
            c.rrect(X + (78 if sd > 0 else -90), yh - 66, 12, 132, 4, fill=SENSE)
            L = 26 + 0.75 * f
            c.arrow(X + sd * (146 + L), yh, X + sd * 144, yh, ACT, 13, min(32, 0.8 * L))
        c.line([(60, 454), (580, 454)], LINE, 8)
        c.text(X, 566, 'it slips' if moving else ('it is held' if u >= 0.5 else ''), 40, THINK if moving else SENSE, True, 'c') if u >= 0.12 else None
        for j, (nm, un, V, top, col) in enumerate((('slip', 'mm', S, 14.0, THINK), ('force of the finger', 'N', F, 140.0, ACT))):
            y0 = 306 + j * 262
            c.line([(690, y0), (1200, y0)], (0.62, 0.68, 0.73), 4)
            v = V[i] if u < 0.74 else V[end]
            c.text(690, y0 - 186, nm, 34, col, True)
            if j:
                yl = y0 - 160 * 59.05 / top
                c.line([(690, yl), (1200, yl)], GRY, 3, 1, [12, 12])
                c.text(1200, yl + 34, 'needed for the lift: 59.1 N', 30, GRY, False, 'r')
            if u >= 0.12:
                P = [(690 + 510 * h / end, y0 - 160 * V[h] / top) for h in range(0, i + 1)]
                c.line(P, col, 7) if len(P) > 1 else None
            if u >= 0.735:
                c.text(1200, y0 - 160 * v / top - 14, f'{v:.0f} {un}', 34, col, True, 'r')
        fr.append(c.arr())
    k0 = int(0.74 * N)
    print('end', S[end], F[end], 'time of the lift shown', end * 0.004)
    write_gif([fr[k0]] * 14 + fr[k0:] + fr[:k0], GIF + 'A4_part2_topic7_slip.gif', 14, 64, dither='none')

# FIGURE A4_part2_topic8_pin.gif
#        A4, part 2, topic A4.8 | "What a pin takes away" | book: section A4.8
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py pin
if do('pin'):
    W, H = 1240, 600
    fr = []
    N = 96
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        panel(c, 0, 612, H, 'A bar on the table', 'free')
        panel(c, 628, 612, H, 'The same bar with one pin', 'the pin goes into the table')
        ph = int(u * 3)
        w = u * 3 - ph
        b = s_(2 * pi * w)
        dx, dy, da = (90 * b if ph == 0 else 0), (70 * b if ph == 1 else 0), (0.6 * b if ph == 2 else 0)
        o = np.array([300 + dx, 310 + dy])
        a = 0.35 + da
        d = np.array([c_(a), -s_(a)]) * 135
        c.line([tuple(o - d), tuple(o + d)], SENSE, 34)
        c.circ(*o, 8, fill=WHITE)
        for j, t in enumerate(('left, right', 'up, down', 'turn')):
            on = ph == j
            c.rrect(26 + j * 190, 490, 180, 80, 12, fill=WHITE if on else (0.92, 0.935, 0.95), stroke=SENSE if on else None, lw=4)
            c.text(116 + j * 190, 542, t, 33, SENSE if on else GRY, True, 'c')
        o = np.array([820, 340])
        a = 0.35 + 0.6 * s_(2 * pi * (u * 3))
        d = np.array([c_(a), -s_(a)]) * 270
        c.line([tuple(o), tuple(o + d)], SENSE, 34)
        pin(c, o, 20)
        c.rrect(654, 490, 180, 80, 12, fill=(0.92, 0.935, 0.95))
        c.rrect(844, 490, 180, 80, 12, fill=(0.92, 0.935, 0.95))
        c.rrect(1034, 490, 180, 80, 12, fill=WHITE, stroke=SENSE, lw=4)
        for j, t in enumerate(('left, right', 'up, down')):
            c.text(744 + j * 190, 542, t, 33, (0.62, 0.68, 0.73), True, 'c')
            c.line([(664 + j * 190, 531), (824 + j * 190, 531)], ACT, 6)
        c.text(1124, 542, 'turn', 33, SENSE, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part2_topic8_pin.gif', 14, 64, dither='none')

# FIGURE A4_part2_topic8_curves.png
#        A4, part 2, topic A4.8 | "One point, many paths" | book: section A4.8
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py curves
if do('curves'):
    a_, b_, c_l, d_ = 78.0, 236.0, 196.0, 252.0

    def pose(th):
        A = np.array([a_ * c_(th), a_ * s_(th)])
        v = np.array([d_, 0]) - A
        q = np.hypot(*v)
        x = (b_ * b_ - c_l * c_l + q * q) / (2 * q)
        u = v / q
        return A, A + u * x + math.sqrt(b_ * b_ - x * x) * np.array([-u[1], u[0]])

    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    O = np.array([460, 500])
    X = lambda p: (O[0] + p[0] * 1.12, O[1] - p[1] * 1.12)
    A, B = pose(1.15)
    pts = [(0.42, 1.12, AMBD, 'A'), (0.5, 0.0, THINK, 'B'), (1.75, 0.35, ACT, 'C')]

    def on(A, B, u, v):
        w = B - A
        return A + w * u + np.array([-w[1], w[0]]) * v * 0.62

    P0 = [on(A, B, u, v) for u, v, _, _ in pts]
    poly(c, [X(A), X(P0[0]), X(P0[2])], SENSE, 0.22)
    c.line([X(A), X(P0[0]), X(P0[2])], SENSE, 5, 0.7, None, True)
    for (u, v, col, nm), p0 in zip(pts, P0):
        tr = [X(on(*pose(t), u, v)) for t in np.linspace(0, 2 * pi, 200)]
        c.line(tr, col, 7)
    c.line([X((0, 0)), X((d_, 0))], GRY, 16)
    fixed(c, X((0, 0)))
    fixed(c, X((d_, 0)))
    c.line([X((d_, 0)), X(B)], THINK, 20)
    c.line([X(A), X(B)], SENSE, 20)
    c.line([X((0, 0)), X(A)], ACT, 22)
    [pin(c, X(p)) for p in ((0, 0), (d_, 0), A, B)]
    for (u, v, col, nm), p0 in zip(pts, P0):
        c.circ(*X(p0), 22, fill=col, stroke=WHITE, w=4)
        c.text(X(p0)[0], X(p0)[1] + 11, nm, 30, WHITE, True, 'c')
    save(c, 'A4_part2_topic8_curves.png')

# FIGURE A4_part2_topic7_windows.png
#        A4, part 2, exercise | "Five windows for one hand" | book: section A4.7
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py windows
if do('windows'):
    W, H = 1820, 800
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    x0, x1 = 330, 1760
    XX = lambda f: x0 + (x1 - x0) * math.log10(f / 1) / math.log10(3000)
    for f in (1, 3, 10, 30, 100, 300, 1000, 3000):
        c.line([(XX(f), 60), (XX(f), 700)], (0.84, 0.87, 0.90), 3)
        c.text(XX(f), 746, f'{f:,}', 38, GRY, False, 'c')
    c.text((x0 + x1) / 2, 788, 'force of each finger in newtons. Every line is about 3 times the line before', 36, GRY, False, 'c')
    for i, (n, lo, br) in enumerate(Q['win']):
        y = 78 + i * 124
        c.text(28, y + 58, n, 42, INK, True)
        c.rrect(XX(lo), y + 12, XX(br) - XX(lo), 66, 12, fill=SENSE)
        t1 = f'{math.ceil(round(lo * 10, 6)) / 10:.1f}'.removesuffix('.0')  # rounded up: this force is enough
        w1 = XX(br) - XX(lo)
        if w1 > 170:
            c.text(XX(lo) + 16, y + 58, t1, 38, WHITE, True)
            c.text(XX(br) - 16, y + 58, f'{br:,.0f}', 38, WHITE, True, 'r')
        else:
            c.text(XX(lo) - 12, y + 58, t1, 38, SENSE, True, 'r')
            c.text(XX(br) + 12, y + 58, f'{br:,.0f}', 38, SENSE, True)
    save(c, 'A4_part2_topic7_windows.png')

# FIGURE A4_part2_exercise_scene.png
#        A4, part 2, exercise | "This week in simulation: the gentle grip" | one frame of the recording, without the charts
#        only this one:  .venv/bin/python A4/A4_part2_more_figures.py scene
if do('scene'):
    from PIL import Image

    im = Image.open(GIF + 'A4_part2_slide36_simulation_ex2.gif')
    im.seek(40)
    a = np.array(im.convert('RGB'))
    cv2.imwrite(AS + 'A4_part2_exercise_scene.png', a[: int(a.shape[0] * 0.565)][..., ::-1])
