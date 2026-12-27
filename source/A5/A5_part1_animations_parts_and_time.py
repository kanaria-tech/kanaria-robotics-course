import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
_args = sys.argv[1:]
sys.argv = [sys.argv[0], 'none']
from A5_part1_animations_2d import *  # Rob, com, spring, glow and the drawing helpers

do = do_(_args)
BLUE_ = (0.18, 0.44, 0.86)
mix = lambda a, b, t: tuple(p * (1 - t) + q * t for p, q in zip(a, b))


def put(c, n):
    cv2.imwrite(AS + n, c.arr()[..., ::-1])
    print(n)


# FIGURE A5_part1_topic2_bent_layers.gif
#        A5, part 1, slide 40 "The middle of a bar hardly helps against bending" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py layers2
if do('layers2'):
    W, H = 1240, 600
    N = 80
    fr = []
    n = 7
    for k in range(N):
        b = 0.5 - 0.5 * c_(2 * pi * k / N)
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.text(24, 50, 'A thick foam bar, bent by hand', 35, INK, True)
        c.text(24, 90, 'seven layers, each 700 mm long before bending', 29, GRY)
        L, h = 700.0, 210.0
        ang = 0.55 * b + 1e-4
        R0 = L / ang  # radius of the middle layer; the bar bends downwards like an arm with a load
        cx, cy = 425, 235 + h / 2 - 20 * b
        for i in range(n):
            t0 = h / 2 - h * i / n
            t1 = h / 2 - h * (i + 1) / n
            tm = (t0 + t1) / 2
            e = tm / (h / 2)
            col = mix((0.86, 0.89, 0.91), ACT if e > 0 else BLUE_, min(1, abs(e) * 0.95 * b))
            q = np.linspace(-ang / 2, ang / 2, 60)
            up = [(cx + (R0 + t0) * s_(a), cy + R0 - (R0 + t0) * c_(a)) for a in q]
            dn = [(cx + (R0 + t1) * s_(a), cy + R0 - (R0 + t1) * c_(a)) for a in q]
            poly(c, up + dn[::-1], col)
            c.line(up + dn[::-1], WHITE, 2, 1, close=True)
        for j in range(13):
            a = -ang / 2 + ang * j / 12
            c.line([(cx + (R0 + q) * s_(a), cy + R0 - (R0 + q) * c_(a)) for q in (h / 2, -h / 2)], INK, 2, 0.35)
        X = 1216
        top, bot = L * (1 + h * 6 / 14 / R0), L * (1 - h * 6 / 14 / R0)
        c.text(X, 190, f'top: {top:.0f} mm', 34, ACT, True, 'r')
        c.text(X, 226, 'pulled long', 28, GRY, False, 'r')
        c.text(X, 318, 'middle: 700 mm', 34, INK, True, 'r')
        c.text(X, 354, 'keeps its length', 28, GRY, False, 'r')
        c.text(X, 446, f'bottom: {bot:.0f} mm', 34, BLUE_, True, 'r')
        c.text(X, 482, 'pressed short', 28, GRY, False, 'r')
        c.text(24, 570, 'Only the outer layers work hard. The middle can be left out: a tube.', 32, INK, True)
        fr.append(c.arr())
    j = N // 2
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_topic2_bent_layers.gif', 16, 96, dither='none', hold_first=14)

# FIGURE A5_part1_topic2_pull_test.gif
#        A5, part 1, slide 36 "Pull a rod until it breaks" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py pull
if do('pull'):
    W, H = 1240, 640
    N = 130
    fr = []
    # schematic curve of a mild steel (S235): elastic to 235, plateau, hardening to 360, necking
    E_ = 0.0  # strain axis is not to scale in the elastic part (0.1 % drawn as 3 units)
    P = np.array([(0, 0), (3, 235), (6, 235), (10, 285), (15, 335), (20, 355), (24, 360), (28, 350), (31, 325), (33, 292)], float)
    from scipy.interpolate import PchipInterpolator

    f = PchipInterpolator(P[1:, 0], P[1:, 1])
    sig = lambda e: 235 * e / 3 if e <= 3 else float(f(e))
    phases = [(0.0, 0.0), (0.12, 2.4), (0.24, 0.0), (0.34, 3.0), (0.72, 24.0), (0.88, 33.0), (1.0, 33.0)]
    for k in range(N):
        u = k / (N - 1)
        e = float(np.interp(u, [p[0] for p in phases], [p[1] for p in phases]))
        broken = u >= 0.885
        s = 0 if broken else sig(e)
        perm = max(0, e - 3)
        c = Cv(W, H)
        c.rrect(1, 1, 450, H - 2, 18, fill=LT)
        c.rrect(471, 1, 768, H - 2, 18, fill=LT)
        c.text(24, 50, 'Rod in the machine', 35, INK, True)
        x = 225
        y0 = 130
        L = 230 + 4.2 * e
        neck = max(0, e - 24) / 9
        ys = np.linspace(0, 1, 60)
        w = 34 * (1 - 0.0035 * perm) * (1 - 0.55 * neck * np.exp(-(((ys - 0.5) / 0.09) ** 2)))
        c.rrect(x - 70, y0 - 40, 140, 44, 8, fill=INK)
        gap = 26 if broken else 0
        for a, b_, dy in ((0, 30, 0), (30, 60, gap)):
            pts = [(x - w[i], y0 + L * ys[i] + dy) for i in range(a, min(60, b_ + (0 if broken or b_ == 60 else 1)))]
            pts += [(x + w[i], y0 + L * ys[i] + dy) for i in range(min(60, b_ + (0 if broken or b_ == 60 else 1)) - 1, a - 1, -1)]
            poly(c, pts, mix(SENSE, ACT, min(1, s / 360) if not broken else 0.2))
        yb = y0 + L + gap
        c.rrect(x - 70, yb - 4, 140, 44, 8, fill=INK)
        if s > 1:
            c.arrow(x, yb + 48, x, yb + 60 + 60 * s / 360, ACT, 10, 28)
        X0, Y0, sx, sy = 560, 540, 18.5, 1.13
        c.text(495, 50, 'stress in MPa', 32, INK, True)
        c.arrow(X0, Y0, X0, 90, GRY, 4, 16)
        c.arrow(X0, Y0, 1215, Y0, GRY, 4, 16)
        c.text(1210, Y0 + 40, 'how much longer', 30, INK, True, 'r')
        for v in (235, 360):
            c.line([(X0, Y0 - v * sy), (1190, Y0 - v * sy)], LINE, 3, 1, [8, 9])
            c.text(X0 - 10, Y0 - v * sy + 10, str(v), 28, INK, True, 'r')
        es = np.linspace(0, 33, 150)
        c.line([(X0 + a * sx, Y0 - sig(a) * sy) for a in es], LINE, 6)
        done = max([float(np.interp(q, [p[0] for p in phases], [p[1] for p in phases])) for q in np.linspace(0, u, 60)])
        if done > 0:
            c.line([(X0 + a * sx, Y0 - sig(a) * sy) for a in np.linspace(0, done, 100)], ACT, 8)
        c.circ(X0 + e * sx, Y0 - (sig(e) if not broken else sig(33)) * sy, 13, fill=INK)
        c.text(X0 + 70, Y0 - 90, 'springs back', 29, GRN, True)
        c.text(X0 + 175, Y0 - 215, 'stays stretched', 29, (0.72, 0.46, 0.05), True)
        c.text(X0 + 33 * sx + 4, Y0 - 292 * sy + 44, 'breaks', 29, ACT, True, 'c')
        t = 'broken' if broken else 'springs back' if e <= 3 else 'stays stretched' if e <= 24 else 'gets thin at one place'
        c.text(24, 605, t, 36, ACT if broken or e > 24 else (0.72, 0.46, 0.05) if e > 3 else GRN, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 18 + fr, GIF + 'A5_part1_topic2_pull_test.gif', 14, 96, dither='none')

# FIGURE A5_part1_topic2_methods.png
#        A5, part 1, slide 45 "Four ways to make a part" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py methods
if do('methods'):
    W, H = 1240, 640
    c = Cv(W, H)
    T = [('Print', 'add layer on layer'), ('Mill', 'cut away what is too much'), ('Cut and bend', 'a flat sheet gets edges'), ('Mould', 'press hot plastic into a form')]
    for i, (a, b) in enumerate(T):
        x0, y0 = (i % 2) * 630, (i // 2) * 325
        c.rrect(x0 + 1, y0 + 1, 608, 312, 18, fill=LT)
        c.text(x0 + 24, y0 + 48, a, 38, INK, True)
        c.text(x0 + 24, y0 + 86, b, 29, GRY)
    # print
    for l in range(9):
        c.rrect(170, 270 - l * 13, 230, 12, 6, fill=mix(SENSE, WHITE, 0.10 + 0.05 * (l % 2)))
    c.rrect(400 - 60, 270 - 9 * 13, 60, 12, 6, fill=SENSE) if 0 else None
    c.rrect(170, 270 - 9 * 13, 140, 12, 6, fill=ACT)
    poly(c, [(310, 160), (292, 128), (328, 128)], AMB)
    c.rrect(282, 98, 56, 32, 6, fill=INK)
    c.line([(110, 284), (460, 284)], GRY, 6)
    c.arrow(360, 116, 430, 116, GRY, 5, 18)
    # mill
    x, y = 630, 0
    c.rrect(x + 150, 190, 300, 88, 4, fill=mix(GRY, WHITE, 0.45))
    c.rrect(x + 150, 170, 150, 40, 4, fill=mix(GRY, WHITE, 0.45))
    c.rrect(x + 300, 118, 46, 92, 5, fill=INK)
    [c.line([(x + 302, 134 + 18 * q), (x + 344, 124 + 18 * q)], LT, 4) for q in range(5)]
    c.rrect(x + 309, 96, 28, 26, 4, fill=GRY)
    for q, (dx, dy) in enumerate(((-24, -22), (-50, -38), (-14, -46), (-66, -14))):
        arc(c, (x + 296 + dx, 168 + dy), 9, 0.4 + q, 4.0 + q, ACT, 5)
    c.line([(x + 110, 284), (x + 500, 284)], GRY, 6)
    c.arrow(x + 366, 150, x + 430, 150, GRY, 5, 18)
    # sheet
    y = 325
    for t, al in ((0, 0.25), (1, 1)):
        a = -1.25 * t
        c.line([(150, y + 250), (330, y + 250)], SENSE, 12) if t else None
        c.line([(330, y + 250), (330 + 140 * c_(a), y + 250 + 140 * s_(a))], SENSE if t else GRY, 12, 1 if t else 0.4, None if t else [2, 20])
    c.circ(330, y + 250, 8, fill=AMB)
    c.c.set_dash([])
    k = c.c
    k.new_sub_path()
    k.arc_negative(330, y + 250, 112, -0.12, -1.0)
    c.col(ACT)
    k.set_line_width(6)
    k.stroke()
    c.arrow(330 + 112 * c_(1.0), y + 250 - 112 * s_(1.0), 330 + 112 * c_(1.18), y + 250 - 112 * s_(1.18), ACT, 6, 22)
    c.rrect(236, y + 170, 50, 70, 4, fill=INK)
    # mould
    x = 630
    c.rrect(x + 190, y + 112, 250, 76, 6, fill=GRY)
    c.rrect(x + 190, y + 208, 250, 76, 6, fill=GRY)
    k.move_to(x + 235, y + 188)
    [k.line_to(*p) for p in ((x + 235, y + 160), (x + 395, y + 160), (x + 395, y + 188), (x + 440, y + 188), (x + 440, y + 208), (x + 370, y + 208), (x + 370, y + 188), (x + 260, y + 188), (x + 260, y + 208), (x + 190, y + 208), (x + 190, y + 188))]
    k.close_path()
    c.col(ACT)
    k.fill()
    c.rrect(x + 302, y + 96, 26, 68, 3, fill=ACT)
    c.arrow(x + 120, y + 250, x + 184, y + 250, INK, 7, 22) if 0 else None
    c.arrow(x + 480, y + 120, x + 480, y + 180, INK, 7, 22)
    c.arrow(x + 480, y + 276, x + 480, y + 216, INK, 7, 22)
    put(c, 'A5_part1_topic2_methods.png')

# FIGURE A5_part1_topic7_crack.gif
#        A5, part 1, slide 58 "A crack grows a little with every swing" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py crack
if do('crack'):
    W, H = 1240, 640
    N = 130
    fr = []
    a0, ac = 0.5, 20.0  # mm; law of Paris with exponent 4: 1/a falls linearly with the number of swings
    nend = 1 - a0 / ac
    A = lambda q: a0 / (1 - q * nend)
    for k in range(N):
        u = k / (N - 1)
        q = min(1, u / 0.86)
        a = A(q)
        broken = u > 0.87
        c = Cv(W, H)
        c.rrect(1, 1, 560, H - 2, 18, fill=LT)
        c.rrect(581, 1, 658, H - 2, 18, fill=LT)
        c.text(24, 50, 'A plate is pulled again and again', 34, INK, True)
        pull = 0 if broken else 0.5 - 0.5 * c_(2 * pi * u * 16)
        X, Y, w, h = 130, 170, 300, 340
        op = 3 + pull * a * 0.35
        px = 12.5
        sep = 26 if broken else 0
        up = [(X, Y - 0), (X + w, Y), (X + w, Y + h / 2 - sep / 2), (X + a * px, Y + h / 2 - sep / 2), (X, Y + h / 2 - (op if not broken else sep / 2))]
        dn = [(X, Y + h / 2 + (op if not broken else sep / 2)), (X + a * px, Y + h / 2 + sep / 2), (X + w, Y + h / 2 + sep / 2), (X + w, Y + h), (X, Y + h)]
        for pts in (up, dn):
            poly(c, pts, mix(GRY, WHITE, 0.35))
        if not broken:
            g = (X + a * px, Y + h / 2)
            rr = 10 + 5 * math.sqrt(a) * pull
            c.circ(*g, rr * 1.9, fill=ACT, a=0.18)
            c.circ(*g, rr, fill=ACT, a=0.55)
        for s in (-1, 1):
            y1 = Y - 12 if s < 0 else Y + h + 12
            [c.arrow(X + w * t, y1, X + w * t, y1 + s * (22 + 34 * pull), ACT, 7, 20) for t in (0.2, 0.5, 0.8)] if not broken else None
        c.text(24, 610, 'broken' if broken else f'crack: {a:.1f} mm', 40, ACT if a > 2 else INK, True)
        c.text(536, 610, f'{q*100:.0f}% of its life', 34, GRY, False, 'r')
        x0, y0, sx, sy = 670, 540, 520, 21.5
        c.text(605, 50, 'length of the crack in mm', 32, INK, True)
        [(c.line([(x0, y0 - v * sy), (x0 + sx, y0 - v * sy)], LINE, 2), c.text(x0 - 12, y0 - v * sy + 10, str(v), 28, GRY, False, 'r')) for v in (0, 5, 10, 15, 20)]
        [c.text(x0 + sx * v / 100, y0 + 38, f'{v}%', 28, GRY, False, 'c') for v in (0, 25, 50, 75, 100)]
        c.text(x0 + sx, y0 + 80, 'part of all swings until it breaks', 30, INK, True, 'r')
        qq = np.linspace(0, 1, 160)
        c.line([(x0 + sx * v, y0 - A(v) * sy) for v in qq], LINE, 6)
        c.line([(x0 + sx * v, y0 - A(v) * sy) for v in np.linspace(0, q, 120)] if q > 0 else [(x0, y0 - a0 * sy)] * 2, ACT, 8)
        c.circ(x0 + sx * q, y0 - a * sy, 12, fill=INK)
        c.line([(x0 + sx * 0.5, y0 - A(0.5) * sy), (x0 + sx * 0.42, y0 - 150)], GRY, 3)
        c.text(x0 + sx * 0.42, y0 - 200, 'after half of its life:', 30, INK, True, 'c')
        c.text(x0 + sx * 0.42, y0 - 164, 'only 1 mm long', 30, INK, True, 'c')
        fr.append(c.arr())
    j = int(N * 0.80)
    write_gif([fr[j]] * 14 + fr, GIF + 'A5_part1_topic7_crack.gif', 16, 96, dither='none')

# FIGURE A5_part1_topic7_corners.png
#        A5, part 1, slide 61 "Round every inner corner" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py corners
if do('corners'):
    W, H = 1240, 600
    c = Cv(W, H)
    k = c.c
    for i, (r, t, col) in enumerate(((0.1, 'saw cut, 0.1 mm', ACT), (1.0, 'radius 1 mm', (0.72, 0.46, 0.05)), (5.0, 'radius 5 mm', GRN))):
        x0 = i * 420
        c.rrect(x0 + 1, 1, 398, H - 2, 18, fill=LT)
        c.text(x0 + 200, 48, t, 34, INK, True, 'c')
        px = 17.0  # px per mm, notch 5 mm deep in a plate
        X, Y = x0 + 80, 290
        w, h = 240, 300
        R = r * px
        d = 5 * px
        k.move_to(X, Y - h / 2)
        k.line_to(X + w, Y - h / 2)
        k.line_to(X + w, Y + h / 2)
        k.line_to(X, Y + h / 2)
        k.line_to(X, Y + max(R, 3))
        k.line_to(X + d - R, Y + max(R, 3))
        k.arc_negative(X + d - R, Y, max(R, 3), pi / 2, -pi / 2)
        k.line_to(X, Y - max(R, 3))
        k.close_path()
        c.col(mix(GRY, WHITE, 0.35))
        k.fill()
        # lines of force: crowd together at the tip
        for q in range(9):
            xe = X + 14 + (w - 28) * q / 8
            base = d + 8 + (0 if r < 1 else 2)
            xm = X + base + (w - base - 14) * (q / 8) ** (1.55 if r < 0.5 else 1.35 if r < 2 else 1.12)
            sp = max(R, 6) + 34
            pts = []
            for y in np.linspace(-h / 2, h / 2, 50):
                g = math.exp(-((y / (sp * 1.35)) ** 2))
                pts.append((xe * (1 - g) + max(xe, xm) * g if xe < xm else xe * (1 - g) + xm * g, Y + y))
            c.line(pts, SENSE, 4)
        K = 1 + 2 * math.sqrt(5 / r)
        c.circ(X + d + 4, Y, 12 + K, fill=ACT, a=0.45 if r < 2 else 0.25)
        [c.arrow(X + w * t_, Y - h / 2 - 8, X + w * t_, Y - h / 2 - 46, INK, 6, 18) for t_ in (0.2, 0.5, 0.8)]
        [c.arrow(X + w * t_, Y + h / 2 + 8, X + w * t_, Y + h / 2 + 46, INK, 6, 18) for t_ in (0.2, 0.5, 0.8)]
        c.text(x0 + 200, 566, f'stress × {K:.0f}' if K > 6 else f'stress × {K:.1f}'.replace('.0', ''), 46, col, True, 'c')
    put(c, 'A5_part1_topic7_corners.png')

# FIGURE A5_part1_topic7_screw.gif
#        A5, part 1, slide 62 "A tight screw is a stretched spring" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py screw
if do('screw'):
    W, H = 1240, 640
    N = 140
    fr = []
    for k in range(N):
        u = k / N
        tight = ease(u / 0.28)
        shake = 0 if u < 0.42 else 1
        loss = ease((u - 0.46) / 0.50) if u > 0.42 else 0
        F = tight * (1 - 0.88 * loss)
        turn = 1.0 * tight - 0.42 * loss
        sh = shake * (4 + 10 * max(0, 0.72 - F)) * s_(2 * pi * u * 22)
        c = Cv(W, H)
        c.rrect(1, 1, 640, H - 2, 18, fill=LT)
        c.rrect(661, 1, 578, H - 2, 18, fill=LT)
        t = 'turn the nut: the screw gets longer' if u < 0.30 else 'tight: friction holds the plates' if u < 0.42 else 'shaken sideways: it turns back'
        c.text(24, 50, t, 34, INK, True)
        x = 320
        st = 22 * F
        yt, yb = 215, 440
        # plates
        c.rrect(80 + sh, yt, 480, 108, 4, fill=mix(SENSE, WHITE, 0.35))
        c.rrect(80, yt + 112, 480, 108, 4, fill=mix(GRY, WHITE, 0.45))
        c.rrect(x - 40, yt - 2, 80, 226, 2, fill=LT)
        if shake:
            for s in (-1, 1):
                c.arrow(x + s * 262, yt + 54, x + s * 262 + s * 40, yt + 54, ACT, 7, 22)
        # screw as a spring between head and nut
        c.rrect(x - 78, yt - 56, 156, 54, 8, fill=INK)
        ny = yb - 4 + 0
        spring(c, (x, yt - 4), (x, ny), 8, 24, mix(GRY, ACT, F), 9)
        c.rrect(x - 70, ny, 140, 56, 8, fill=INK)
        # rotation mark on the nut
        for q in range(-3, 4):
            a = turn * 5.0 + q * pi / 3
            if c_(a) > 0:
                c.line([(x + 70 * s_(a), ny + 4), (x + 70 * s_(a), ny + 52)], AMB if q == 0 else GRY, 7 if q == 0 else 3)
        # free length of the spring, shown beside
        c.text(24, 600, 'the screw, drawn as a spring', 29, GRY)
        c.text(690, 50, 'Tension in the screw', 35, INK, True)
        X0, Y0, w, h = 740, 520, 450, 380
        c.line([(X0, Y0 - h), (X0, Y0), (X0 + w, Y0)], GRY, 4)
        lim = 0.45
        c.line([(X0, Y0 - lim * h), (X0 + w, Y0 - lim * h)], ACT, 3, 1, [10, 9])
        c.text(X0 + w * 0.44, Y0 - lim * h + 34, 'below: plates slip', 28, ACT, False, 'c')

        def Fq(v):
            return ease(v / 0.28) * (1 - 0.88 * (ease((v - 0.46) / 0.50) if v > 0.42 else 0))

        v = np.linspace(0, u, 90)
        c.line([(X0 + w * q, Y0 - Fq(q) * h * 0.95) for q in v], SENSE, 8)
        c.circ(X0 + w * u, Y0 - F * h * 0.95, 13, fill=INK)
        c.text(X0 + w * 0.14, Y0 + 40, 'tighten', 28, GRY, False, 'c')
        c.text(X0 + w * 0.70, Y0 + 40, 'shaken sideways', 28, GRY, False, 'c')
        s = 'holds' if F > lim and u > 0.2 else 'loose' if u > 0.42 else ''
        c.text(690, 610, s, 40, GRN if s == 'holds' else ACT, True)
        c.text(1215, 610, 'no numbers: the idea only', 27, GRY, False, 'r')
        fr.append(c.arr())
    j = int(N * 0.40)
    write_gif([fr[j]] * 16 + fr, GIF + 'A5_part1_topic7_screw.gif', 16, 96, dither='none')

# FIGURE A5_part1_topic2_print_rescue.png
#        A5, part 1, slide 49 "Turn it, bolt it or split it" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_parts_and_time.py rescue
if do('rescue'):
    W, H = 2480, 640
    c = Cv(W, H)
    c2 = (0.55, 0.80, 0.80)

    def lay(x, y, w, h, step=14, up=False):
        """a piece of printed plastic with its lines"""
        c.rrect(x, y, w, h, 6, fill=SENSE)
        if up:
            [c.line([(q, y + 4), (q, y + h - 4)], c2, 2.5) for q in np.arange(x + step, x + w - 2, step)]
        else:
            [c.line([(x + 4, q), (x + w - 4, q)], c2, 2.5) for q in np.arange(y + step, y + h - 2, step)]

    for i, (t1, t2) in enumerate((('Turn it', 'lines along the pull'), ('Bolt it', 'a long screw presses the layers together'), ('Split it', 'two parts, each printed lying down'))):
        x0 = i * 834
        panel(c, x0, 812, H, t1, t2, sz=44)
        cx = x0 + 406
        if i == 0:
            c.rrect(x0 + 90, 190, 46, 340, 8, fill=INK)
            lay(x0 + 136, 300, 480, 120)
            c.arrow(x0 + 640, 360, x0 + 770, 360, ACT, 14, 40)
            c.text(cx + 30, 480, 'pull', 36, ACT, True, 'c')
        elif i == 1:
            lay(cx - 120, 220, 240, 330)
            c.rrect(cx - 17, 178, 34, 400, 4, fill=GRY)
            [c.line([(cx - 17, q), (cx + 17, q + 9)], LT, 3) for q in range(200, 570, 17)]
            c.rrect(cx - 60, 160, 120, 46, 8, fill=INK)
            c.rrect(cx - 60, 556, 120, 46, 8, fill=INK)
            for sg in (-1, 1):
                c.arrow(cx + sg * 190, 215, cx + sg * 190, 330, ACT, 12, 36)
                c.arrow(cx + sg * 190, 560, cx + sg * 190, 445, ACT, 12, 36)
            c.text(cx + 215, 398, 'pressed', 36, ACT, True)
        else:
            lay(cx - 250, 440, 500, 96)
            lay(cx - 160, 180, 96, 256, up=True)
            c.rrect(cx - 172, 548, 120, 26, 6, fill=INK)
            c.rrect(cx - 122, 250, 20, 300, 3, fill=GRY)
            c.text(cx - 40, 240, 'part 1', 36, SENSE, True)
            c.text(cx + 270, 500, 'part 2', 36, SENSE, True)
            c.text(cx - 40, 290, 'screwed together', 32, INK)
    cv2.imwrite(AS + 'A5_part1_topic2_print_rescue.png', c.arr()[..., ::-1])
