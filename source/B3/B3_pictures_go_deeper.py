"""Pictures of the Go deeper slides of lecture B3.   .venv/bin/python B3/B3_pictures_go_deeper.py name ...    without a name: all
modes stick_slip circle limit votes rings jamming wedge corner support pencil"""
from B3_draw import *

N_ = rd('B3_numbers.json')


# FIGURE B3_G1_modes.png: ten ways in which a block with two corners can move
if do('modes'):
    W, H = 1240, 620
    c = Cv(W, H)
    names_ = {'s': ('sticks', SENSE), 'l': ('slides', ACT), 'r': ('slides', ACT), 'o': ('free', GRY)}
    cases = [('s', 's', 'rest', 0, 0, 0), ('l', 'l', 'slide left', 0, -1, 0), ('r', 'r', 'slide right', 0, 1, 0), ('o', 'o', 'lift', 0, 0, 1), ('s', 'o', 'tip, left', -10, 0, 0),
             ('l', 'o', 'tip and slide', -10, -1, 0), ('r', 'o', 'tip and slide', -10, 1, 0), ('o', 's', 'tip, right', 10, 0, 0), ('o', 'l', 'tip and slide', 10, -1, 0), ('o', 'r', 'tip and slide', 10, 1, 0)]
    w, h = 240, 290
    for i, (a, b, t, ang, go, up) in enumerate(cases):
        X, Y = 4 + (i % 5) * 248, 4 + (i // 5) * 308
        c.rrect(X, Y, w, h, 14, fill=LT)
        g = Y + 200
        c.line([(X + 20, g), (X + w - 20, g)], WOOD2, 6)
        x0, x1, bh = X + 70, X + 170, 70
        y = g - 3 - (26 if up else 0)
        piv = np.array([x0 if ang <= 0 else x1, y])
        q = [piv + rot(np.array(p) - piv, math.radians(ang)) for p in ((x0, y), (x1, y), (x1, y - bh), (x0, y - bh))]
        c.line([tuple(p) for p in q], INK, 3, close=True, fill=STEEL)
        for p, m in ((q[0], a), (q[1], b)):
            c.circ(*p, 10, fill=names_[m][1])
        if go:
            c.arrow(X + w / 2 - go * 34, g + 26, X + w / 2 + go * 34, g + 26, ACT, 6, 20)
        if up:
            c.arrow(X + w / 2, y - bh - 8, X + w / 2, y - bh - 52, GRY, 6, 20)
        c.text(X + w / 2, Y + h - 22, t, 33, INK, True, 'c')
    save('B3_G1_modes.png', c)

# FIGURE B3_G3_stick_slip.png: force of the spring and place of the block
if do('stick_slip'):
    m, K, v, ms, mk, g = 1.0, 60.0, 0.02, 0.40, 0.25, 9.81
    dt, x, u, t, out = 1e-4, 0.0, 0.0, 0.0, []
    stuck = True
    while t < 11:
        f = K * (v * t - x)
        if stuck and f > ms * m * g:
            stuck = False
        if not stuck:
            u += (f - mk * m * g) / m * dt
            x += u * dt
            if u <= 0:
                u, stuck = 0.0, True
        out.append((t, f, 1000 * x))
        t += dt
    o = np.array(out)[::50]
    j = np.flatnonzero(np.diff(o[:, 1]) < -0.03)
    st = [o[k, 0] for i, k in enumerate(j) if i == 0 or k - j[i - 1] > 20]
    en = [o[k, 2] for k in [np.searchsorted(o[:, 0], s + 1.0) for s in st if s + 1 < 11]]
    print('starts', np.round(st, 2), 'period', np.round(np.diff(st), 2), 'places', np.round(en, 0), 'jump', np.round(np.diff(en), 1), 'least force', round(o[(o[:, 0] > 7), 1].min(), 2))
    W, H = 1240, 700
    c = Cv(W, H)
    a = Chart(c, 100, 70, 830, 230, 0, 11, 0, 4.4, '', 'force of the spring (N)', (), (0, 2, 4), 33)
    a.line([0, 11], [ms * m * g] * 2, GRY, 3, dash=[10, 9])
    a.line([0, 11], [mk * m * g] * 2, GRY, 3, dash=[10, 9])
    a.line(o[:, 0], o[:, 1], ACT, 5)
    b = Chart(c, 100, 390, 830, 210, 0, 11, 0, 220, 'time in seconds', 'way of the block (mm)', (0, 2, 4, 6, 8, 10), (0, 100, 200), 33)
    b.line(o[:, 0], 20 * o[:, 0], SENSE, 4, dash=[12, 9])
    b.line(o[:, 0], o[:, 2], INK, 5)
    c.text(*np.add(a.f(11, ms * m * g), (14, 11)), 'starts to slide', 33, GRY)
    c.text(*np.add(a.f(11, mk * m * g), (14, 11)), 'friction in motion', 33, GRY)
    c.text(*np.add(b.f(11, 173), (14, 11)), 'block', 33, INK, True)
    c.text(*np.add(b.f(11, 173), (14, -30)), 'end of the spring', 33, SENSE, True)
    save('B3_G3_stick_slip.png', c)

# FIGURE B3_G4_smaller_circle.png: the tip runs on a smaller circle than its goal
if do('circle'):
    W, H = 1240, 560
    c = Cv(W, H)
    for j, (K, l) in enumerate(((5000, 0.62), (1000, 3.10))):
        X = j * 626
        c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
        x0, y0, k = X + 396, 290, 42
        r = 5.0
        rr = math.sqrt(r * r - l * l)
        c.circ(x0, y0, r * k, stroke=GRY, w=4, dash=[12, 9]) if False else c.line([(x0 + r * k * c_(q), y0 - r * k * s_(q)) for q in np.linspace(0, 2 * pi, 90)], GRY, 4, dash=[12, 9])
        c.line([(x0 + rr * k * c_(q), y0 - rr * k * s_(q)) for q in np.linspace(0, 2 * pi, 90)], ACT, 6)
        a = math.radians(50)
        b = a - math.acos(rr / r)
        G_, T_ = (x0 + r * k * c_(a), y0 - r * k * s_(a)), (x0 + rr * k * c_(b), y0 - rr * k * s_(b))
        c.line([(x0, y0), T_, G_, (x0, y0)], INK, 3)
        c.line([T_, G_], THINK, 7)
        c.circ(*G_, 11, fill=GRY)
        c.circ(*T_, 11, fill=ACT)
        c.text(X + 22, 50, f'{K:,} N/m', 38, INK, True)
        c.text(X + 22, 100, 'spring', 34, INK)
        c.text(X + 22, 142, f'stretched', 34, INK)
        c.text(X + 22, 184, f'{l:.1f} mm', 38, THINK, True)
        c.text(X + 22, H - 82, 'tip runs on', 34, INK)
        c.text(X + 22, H - 34, f'{rr:.1f} mm', 40, ACT, True)
    save('B3_G4_smaller_circle.png', c)

# FIGURE B3_G6_limit_curves.png: largest force and moment together, for three pressures
if do('limit'):
    W, H = 1240, 700
    c = Cv(W, H)
    a = Chart(c, 100, 80, 640, 510, 0, 1.08, 0, 72, 'force, as a share of friction × weight', 'moment / (friction × weight) in mm', (0, 0.5, 1), (0, 20, 40, 60), 33)
    cu = N_['G6 curves']
    for n, col, t in (('corners', ACT, 'at the four corners'), ('uniform', THINK, 'everywhere the same'), ('middle', SENSE, 'near the middle')):
        q = np.array(cu[n])
        a.line(q[:, 0], q[:, 1], col, 7)
        r = q[:, 1].max()
        s = np.linspace(0, pi / 2, 50)
        a.line(np.cos(s), r * np.sin(s), INK, 2.5, dash=[8, 8])
    y = 110
    c.text(790, y, 'Where the block presses:', 36, INK, True)
    for i, (n, col, t) in enumerate((('corners', ACT, 'at the four corners'), ('uniform', THINK, 'everywhere the same'), ('middle', SENSE, 'near the middle'))):
        yy = y + 62 + i * 150
        sx, sy, w, h = 800, yy, 132, 88
        c.rrect(sx, sy, w, h, 4, fill=WOOD, stroke=INK, lw=2.5)
        d = {'corners': (57, 37), 'middle': (8, 6)}.get(n)
        if d:
            for u in (-1, 1):
                for v in (-1, 1):
                    c.circ(sx + w / 2 + u * d[0] * 1.02, sy + h / 2 + v * d[1] * 1.0, 8, fill=col)
        else:
            for u in np.linspace(-54, 54, 7):
                for v in np.linspace(-32, 32, 5):
                    c.circ(sx + w / 2 + u, sy + h / 2 + v, 4.5, fill=col)
        c.text(sx + w + 20, sy + 38, t.split(' ')[0] + ' ' + ' '.join(t.split(' ')[1:2]), 34, col, True)
        c.text(sx + w + 20, sy + 78, ' '.join(t.split(' ')[2:]), 34, col, True)
    c.line([(800, H - 62), (870, H - 62)], INK, 2.5, dash=[8, 8])
    c.text(886, H - 50, 'ellipse', 34, INK)
    save('B3_G6_limit_curves.png', c)

# FIGURE B3_G8_two_points.png: a block that rests on two points; push line and moments about one of them
if do('votes'):
    W, H = 1240, 560
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 3.3
    x0, y0 = 330, 290
    top_block(c, x0, y0, 0, k, mark=False)
    A_, B_ = np.array([x0 - 44 * k, y0 - 22 * k]), np.array([x0 + 44 * k, y0 + 22 * k])
    c.line([tuple(A_), tuple(B_)], GRY, 3, dash=[10, 8])
    for p, n in ((A_, 'A'), (B_, 'B')):
        c.circ(*p, 13, fill=THINK)
        c.text(p[0] + (-24 if n == 'A' else 24), p[1] + 12, n, 40, THINK, True, 'r' if n == 'A' else 'l')
    c.circ(x0, y0, 9, fill=INK)
    px = x0 + 20 * k
    c.line([(px, H - 20), (px, 24)], ACT, 3, dash=[12, 10])
    c.arrow(px, y0 + 40 * k + 104, px, y0 + 40 * k + 8, ACT, 13, 36)
    X = 700
    c.text(X, 90, 'All weight on two points A and B:', 38, INK, True)
    c.text(X, 142, 'the middle lies between them.', 38, INK)
    c.text(X, 230, 'The push passes the middle', 38, INK)
    c.text(X, 278, 'on the right side.', 38, INK)
    c.text(X, 366, 'The friction at A and B', 38, INK)
    c.text(X, 414, 'has to balance it: the block', 38, INK)
    c.text(X, 462, 'turns to the left.', 38, ACT, True)
    save('B3_G8_two_points.png', c)

# FIGURE B3_G10_rings.png: how much of a round pad still sticks
if do('rings'):
    W, H = 1240, 420
    c = Cv(W, H)
    for i, q in enumerate((0.25, 0.5, 0.75, 0.9, 1.0)):
        X = 4 + i * 248
        c.rrect(X, 2, 240, H - 4, 14, fill=LT)
        r = 92
        s = (1 - q) ** (1 / 3)
        c.circ(X + 120, 150, r, fill=(0.96, 0.62, 0.47))
        if s > 0:
            c.circ(X + 120, 150, r * s, fill=SENSE)
        c.text(X + 120, 296, f'{100 * q:.0f}%', 40, INK, True, 'c')
        c.text(X + 120, 338, 'of the limit', 33, INK, False, 'c')
        c.text(X + 120, 388, f'{100 * s * s:.0f}% sticks' if q < 1 else 'slides', 36, SENSE if q < 1 else ACT, True, 'c')
    save('B3_G10_rings.png', c)

# FIGURE B3_G13_jamming_diagram.png: forces that push the pin in, and forces that jam it (Whitney's diagram, own numbers)
if do('jamming'):
    mu, r, l = 0.31, 10.0, 15.0
    lam = l / (2 * r * mu)
    W, H = 1240, 700
    c = Cv(W, H)
    a = Chart(c, 110, 60, 640, 540, -6.5, 6.5, -6.5, 6.5, 'side force / force along the pin', 'moment / (radius × force along the pin)', (-3, 0, 3), (-6, -3, 0, 3, 6), 33)
    # one contact and two contacts: corners of Whitney's parallelogram
    P = [(1 / mu, -1), (1 / mu, -(2 * lam + 1)), (-1 / mu, 1), (-1 / mu, 2 * lam + 1)]
    q = [P[2], P[3], P[0], P[1]]
    poly(c, [a.f(*p) for p in q], (0.80, 0.92, 0.84))
    c.line([a.f(*p) for p in q], GRN, 5, close=True)
    c.circ(*a.f(0, 0), 10, fill=INK)
    print('jamming diagram: lambda', lam, 'corners', np.round(P, 2))
    c.text(*a.f(0.75, -1.7), 'slides in', 36, GRN, True, 'c')
    c.text(*a.f(1.6, 4.4), 'jams', 38, ACT, True)
    c.text(*a.f(-5.0, -4.9), 'jams', 38, ACT, True)
    for i, t in enumerate(('A pin 15 mm deep,', 'friction 0.31.', '', 'Inside the green field', 'the pin moves in.', '', 'Use it only if the pin', 'cannot wedge: here', 'deeper than 6.2 mm.')):
        c.text(800, 130 + 48 * i, t, 37, INK, i < 2)
    save('B3_G13_jamming_diagram.png', c)

# FIGURE B3_G16_corner.png: the rounded edge on the rim, with the two distances
if do('corner'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 230
    mu = 0.31
    b = math.atan(mu)
    a, z = s_(b), c_(b)
    rx, ry = 470, 470
    cx, cy = rx - a * k, ry - z * k
    poly(c, [(rx, ry), (760, ry), (760, H - 24), (rx, H - 24)], BLOCK)
    c.line([(760, ry), (rx, ry), (rx, H - 24)], INK, 4)
    arc_ = [(cx + k * s_(q), cy + k * c_(q)) for q in np.linspace(0, pi / 2, 30)]
    poly(c, [(24, cy + k)] + arc_ + [(cx + k, 60), (24, 60)], STEEL)
    c.line([(24, cy + k)] + arc_ + [(cx + k, 60)], INK, 4)
    c.line([(cx, cy), (rx, ry)], THINK, 6)
    c.line([(cx, cy), (cx, cy + k)], GRY, 3, dash=[9, 8])
    c.circ(cx, cy, 9, fill=THINK)
    c.circ(rx, ry, 12, fill=ACT)
    c.text(cx + 62, cy + 86, 'ρ', 42, THINK, True)
    c.text(cx + 8, cy + 150, 'β', 40, INK, True)
    yy = ry + 78
    c.line([(cx, yy), (rx, yy)], ACT, 5)
    c.line([(cx, cy + k), (cx, yy + 12)], GRY, 2)
    c.text(cx - 14, yy + 12, 'ρ sin β', 38, ACT, True, 'r')
    c.text(60, 130, 'pin', 40, INK, True)
    c.text(740, H - 60, 'block', 40, INK, True, 'r')
    for i, (t, col, f) in enumerate((('The rim touches the rounding', INK, False), ('where its slope is β.', INK, False), ('', INK, False), ('It slides in if', INK, False), ('tan β > μ', ACT, True), ('', INK, False), ('Limit: 17° for μ = 0.31', INK, False))):
        c.text(792, 130 + 50 * i, t, 35, col, f)
    save('B3_G16_corner.png', c)

# FIGURE B3_G19_support.png: a pin that half covers the hole is supported on one side
if do('support'):
    W, H = 1240, 560
    c = Cv(W, H)
    s = N_['G19 support']
    for j, (e, t) in enumerate(((20, 'Far away'), (10, 'Half over it'), (4, 'Nearly there'))):
        X = j * 416
        c.rrect(X + 1, 1, 406, H - 2, 18, fill=BLOCK)
        c.rrect(X + 1, 1, 406, 110, 18, fill=LT)
        c.rrect(X + 1, H - 104, 406, 103, 18, fill=LT)
        k = 8.6
        x0, y0 = X + 250, 286
        hx = x0 - e * k
        c.save() if hasattr(c, 'save') else None
        q = [(hx + 10.3 * k * c_(u), y0 + 10.3 * k * s_(u)) for u in np.linspace(0, 2 * pi, 100)]
        q = [(max(X + 3, a), b) for a, b in q]
        poly(c, q, (0.20, 0.29, 0.38))
        c.circ(x0, y0, 10 * k, fill=STEEL, a=0.85)
        th = np.linspace(0, 2 * pi, 200)
        lens = [(x0 + 10 * k * c_(u), y0 + 10 * k * s_(u)) for u in th if math.hypot(10 * c_(u) + e, 10 * s_(u)) <= 10.3]
        lens2 = [(hx + 10.3 * k * c_(u), y0 + 10.3 * k * s_(u)) for u in th if math.hypot(10.3 * c_(u) - e, 10.3 * s_(u)) <= 10]
        if len(lens) > 2 and len(lens2) > 2:
            lens = sorted(lens, key=lambda p: -p[1])
            lens2 = sorted(lens2, key=lambda p: p[1])
            poly(c, lens + lens2, (0.42, 0.50, 0.58))
        c.circ(x0, y0, 9, fill=INK)
        m = s[str(e)][0]
        c.circ(x0 + m * k, y0, 12, fill=ACT)
        c.text(X + 22, 50, t, 38, INK, True)
        c.text(X + 22, 94, f'{e} mm away', 34, INK)
        c.text(X + 22, H - 60, f'support {m:.1f} mm' if m > 0.1 else 'support in the', 35, ACT, True)
        c.text(X + 22, H - 20, 'beside the axis' if m > 0.1 else 'middle', 35, ACT, True)
    save('B3_G19_support.png', c)

# FIGURE B3_G21_pencil.gif: a pencil rolls between two fingertips
if do('pencil'):
    W, H = 1240, 520
    fr = []
    n = 44
    k = 22
    for i in range(n):
        u = 0.5 - 0.5 * math.cos(2 * pi * i / n)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        x0, y0 = 420, 260
        d = 5 * u
        for s in (-1, 1):
            c.rrect(x0 - 190 + s * (d - 2.5) * k, y0 + (4 * k if s > 0 else -4 * k - 110), 380, 110, 26, fill=SENSE)
            c.text(x0 + s * (d - 2.5) * k - (150 if s > 0 else 0), y0 + s * (4 * k + 55) + 12, 'finger', 34, WHITE, True)
            c.arrow(x0 + s * ((d - 2.5) * k + 30), y0 + s * (4 * k + 55), x0 + s * ((d - 2.5) * k + 140), y0 + s * (4 * k + 55), WHITE, 7, 24)
        a = (d - 2.5) / 4                                 # the upper finger goes to the left, so the upper side of the pencil goes to the left
        q = [(x0 + 4 * k * c_(a + j * pi / 3), y0 + 4 * k * s_(a + j * pi / 3)) for j in range(6)]
        c.circ(x0, y0, 4 * k, fill=(0.96, 0.78, 0.35), stroke=INK, w=3)
        c.circ(x0, y0, 1.1 * k, fill=INK)
        c.line([(x0, y0), (x0 + 4 * k * s_(-a), y0 - 4 * k * c_(-a))], ACT, 7)
        c.text(760, 190, 'pencil of 8 mm', 38, INK, True)
        c.text(760, 244, 'fingers: 5 mm each', 38, INK)
        c.text(760, 298, 'it turns by up to 72°', 38, ACT, True)
        fr.append(c.arr())
    film('B3_G21_pencil.gif', fr, 14, 64)
