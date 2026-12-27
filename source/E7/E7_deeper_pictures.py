"""Pictures of the Go deeper part of E7.      .venv/bin/python E7/E7_deeper_pictures.py [names]"""
from E7_draw import *

D = json.load(open(ROOT + '/E7/E7_deeper_numbers.json'))


def block(c, x, y, w, h, text, col, tc=WHITE, fs=32):
    c.rrect(x, y, w, h, 14, fill=col)
    n = text.count('\n')
    words(c, x + w / 2, y + h / 2 + fs * 0.34 - n * fs * 0.6, text, fs, tc, True, 'c')


# ------------------------------------------------------------------ G1
def mechanisms():
    c = Cv(W, 780)
    for i, t in enumerate(('held by the mechanism', 'held by the program')):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 768, 18, fill=LT)
        c.text(x + 302, 56, t, 36, INK, True, 'c')
        c.line([(x + (270 if i == 0 else 28), 450), (x + 385, 450)], (0.90, 0.70, 0.60), 18)
        c.line([(x + 435, 450), (x + 577, 450)], (0.90, 0.70, 0.60), 18)
        h = (x + 410, 450)
        c.c.set_source_rgba(0, 0, 0, 1)
        if i == 0:
            # two cranks on fixed pivots A and B, two bars. A, B and the hole lie on one line. Five moving parts, seven joints: 3*5 - 2*7 = 1 freedom.
            A, B, H = np.array([x + 75.0, 450.0]), np.array([x + 200.0, 450.0]), np.array(h, float)
            for g, a in ((0.35, 0.22), (0.0, 1.0)):
                u = np.array([math.sin(g), -math.cos(g)])
                low, high = 150 * u, 260 * u
                top, tip = H + 330 * u, H - 150 * u
                for p, q in ((A + low, H + low), (A + high, H + high)):
                    c.line([tuple(p), tuple(q)], ACT, 15, a)
                for p, q in ((A, A + high), (B, B + low)):
                    c.line([tuple(p), tuple(q)], ACT, 17, a)
                c.line([tuple(top), tuple(tip)], INK, 12, a)
                for p in (A, B, A + low, B + low, A + high, H + low, H + high):
                    c.circ(*p, 11, fill=DARK, a=a)
            c.rrect(x + 40, 462, 195, 26, 6, fill=GRY)
            words(c, x + 40, 694, 'two parallelograms: the instrument\ncan only turn around the hole', 31, INK)
        else:
            for g, a in ((0.42, 0.22), (0.0, 1.0)):
                u = np.array([math.sin(g), -math.cos(g)])
                top, tip = np.array(h) + 250 * u, np.array(h) - 150 * u
                base = np.array([x + 95.0, 450.0])
                w = top
                d = np.hypot(*(w - base))
                l1, l2 = 290.0, 260.0
                b = math.acos(min(1, (l1 ** 2 + d ** 2 - l2 ** 2) / (2 * l1 * d)))
                e = math.atan2(*(w - base)[::-1]) - b
                E = base + l1 * np.array([math.cos(e), math.sin(e)])
                c.line([tuple(base), tuple(E), tuple(w)], ACT, 22, a)
                c.line([tuple(top), tuple(tip)], INK, 12, a)
                for p in (base, E, w):
                    c.circ(*p, 15, fill=DARK, a=a)
            c.rrect(x + 55, 460, 80, 30, 6, fill=GRY)
            words(c, x + 40, 694, 'the joints could move the hole:\nthe program must forbid it', 31, INK)
        c.circ(*h, 12, fill=GRN, stroke=WHITE, w=3)
    save(c, 'E7_G1_mechanisms.png')


def drift():
    c = Cv(W, 760)
    r = D['rcm']
    ch = Chart(c, 130, 70, 1070, 500, (0, 24), (-1, 2.2))
    ch.ty([-1, 0, 1, 2], ['−1', '0', '1', '2 mm'])
    ch.tx([0, 4, 8, 12, 16, 20, 24], ['0', '4', '8', '12', '16', '20', '24 s'])
    t = [i * 0.2 for i in range(120)]
    ch.line(t, [abs(v) for v in r['open']['trace']], ACT, 7)
    ch.line(t, r['feedback']['trace'], GRN, 7)
    c.text(ch.X(9.2), ch.Y(1.25), 'speeds only: the error adds up', 33, T_ACT, True)
    c.text(ch.X(9.2), ch.Y(-0.42), 'error of the hole goes back into the speeds', 33, T_GRN, True)
    c.text(130, 48, 'how far the instrument misses the hole, to the side', 32, INK)
    c.text(130, 690, f'after six rounds: {r["open"]["end"]:.1f} mm, or never more than {r["feedback"]["worst"]:.3f} mm', 33, INK, True)
    save(c, 'E7_G1_drift.png')


# ------------------------------------------------------------------ G2
def lag():
    c = Cv(W, 760)
    dt, w = 0.001, 2 * math.pi / 6
    t = np.arange(0, 8, dt)
    x = 4 * np.sin(2 * w * t) * 0.5
    r = np.random.default_rng(3)
    sh = 0.10 * np.sin(2 * math.pi * 9 * t + 0.4 * np.cumsum(r.standard_normal(len(t))) * 0.02)
    y = x + sh
    a = 1 - math.exp(-2 * math.pi * 2 * dt)
    z, z1, z2 = np.zeros_like(y), 0, 0
    for i, v in enumerate(y):
        z1 += a * (v - z1)
        z2 += a * (z1 - z2)
        z[i] = z2
    k = slice(5100, 6600)
    ch = Chart(c, 130, 80, 1070, 540, (0, 1.5), (-2.4, 2.4))
    ch.ty([-2, 0, 2], ['−2', '0', '2 mm'])
    ch.tx([0, 0.5, 1.0, 1.5], ['0', '0.5', '1', '1.5 s'])
    ch.line(t[k][::4] - 5.1, x[k][::4], GRY, 4, [4, 12])
    ch.line(t[k][::4] - 5.1, y[k][::4], SENSE, 5)
    ch.line(t[k][::4] - 5.1, z[k][::4], ACT, 7)
    c.text(140, 50, 'hand ÷ 5', 34, T_TEAL, True)
    c.text(330, 50, 'tip with a filter of 2 Hz', 34, T_ACT, True)
    c.text(800, 50, 'dotted: the wish', 32, GRY)
    p = 0.75
    i = 5100 + 480
    v = x[i]
    j = i + 157
    c.line([(ch.X(t[i] - 5.1), ch.Y(v)), (ch.X(t[j] - 5.1), ch.Y(v))], THINK, 8)
    c.text(ch.X(t[j] - 5.1) + 16, ch.Y(v) + 10, '157 ms later', 34, T_THINK, True)
    save(c, 'E7_G2_lag.png')


def subtract():
    c = Cv(W, 700)
    r = D['cancel']
    rows = [('no filter', r['none'], GRY), ('smoothing with 4 Hz', r['low 4 Hz'], ACT), ('subtract a wave of 9 Hz', r['subtract 9 Hz'], GRN), ('subtract a wave of 8 Hz', r['subtract 8 Hz'], AMB)]
    c.text(40, 50, 'difference between the tip now and the wish now, in µm', 34, INK)
    for i, (n, v, col) in enumerate(rows):
        y = 90 + i * 146
        c.rrect(10, y, W - 20, 134, 16, fill=LT)
        c.text(480, y + 82, n, 35, INK, True, 'r')
        c.rrect(505, y + 32, v * 1.75, 70, 8, fill=col)
        c.text(505 + v * 1.75 + 16, y + 84, f'{v:.0f}', 42, INK, True)
    save(c, 'E7_G2_subtract.png')


# ------------------------------------------------------------------ G3
def limit():
    c = Cv(W, 760)
    r = [a for a in D['reflect']['rows'] if a[0] <= 0.31]
    X = lambda t: 130 + 1050 * (math.log10(t) + 3) / 2.5
    Y = lambda k: 600 - 500 * (math.log10(k) - 2) / 2.3
    for k, n in ((100, '100'), (1000, '1,000'), (10000, '10,000')):
        c.line([(130, Y(k)), (1200, Y(k))], LINE, 2)
        c.text(118, Y(k) + 10, n, 28, GRY, al='r')
    c.line([(130, 80), (130, 600), (1200, 600)], LINE, 3)
    for t, n in ((0.001, '1 ms'), (0.01, '10 ms'), (0.1, '100 ms'), (0.3, '300')):
        c.line([(X(t), 600), (X(t), 610)], LINE, 3)
        c.text(X(t), 640, n, 28, GRY, al='c')
    c.text(665, 690, 'the force comes back so much later', 32, INK, al='c')
    c.text(130, 50, 'hardest thing that the hand can feel without shaking, N/m', 32, INK)
    p = [(X(t), Y(k)) for t, k in r]
    c.line(p, SENSE, 6)
    for (x, y), (t, k) in zip(p, r):
        c.circ(x, y, 11, fill=SENSE, stroke=WHITE, w=3)
    for t, dx, dy in ((0.001, 24, 4), (0.01, 22, -10), (0.1, 0, -34)):
        k = dict((round(a, 3), b) for a, b in r)[t]
        c.text(X(t) + dx, Y(k) + dy, f'{round(k, -1 if k < 1000 else -2):,.0f} N/m', 33, T_TEAL, True)
    a = D['reflect']['always']
    c.line([(130, Y(a)), (1200, Y(a))], GRN, 4, 1, [4, 12])
    c.text(150, Y(a) + 42, f'below {a:.0f} N/m: calm with every delay', 32, T_GRN, True)
    save(c, 'E7_G3_limit.png')


# ------------------------------------------------------------------ G4
def loop_():
    c = Cv(W, 740)
    block(c, 40, 170, 250, 150, 'correction\nof the person', SENSE)
    block(c, 420, 60, 250, 130, 'muscles', SENSE)
    block(c, 420, 330, 250, 150, 'sleeve:\n× share ÷ own', ACT)
    block(c, 900, 170, 290, 150, 'arm and box', GRY)
    c.circ(785, 245, 34, fill=WHITE, stroke=INK, w=5)
    c.text(785, 261, '+', 50, INK, True, 'c')
    c.line([(290, 225), (355, 225), (355, 125)], T_TEAL, 6)
    c.arrow(355, 125, 416, 125, T_TEAL, 6, 24)
    c.line([(355, 225), (355, 405)], T_TEAL, 6)
    c.arrow(355, 405, 416, 405, T_TEAL, 6, 24)
    c.line([(670, 125), (785, 125)], T_TEAL, 6)
    c.arrow(785, 125, 785, 206, T_TEAL, 6, 24)
    c.line([(670, 405), (785, 405)], T_ACT, 6)
    c.arrow(785, 405, 785, 284, T_ACT, 6, 24)
    c.arrow(822, 245, 896, 245, INK, 6, 24)
    c.line([(1045, 320), (1045, 600), (165, 600)], INK, 6)
    c.arrow(165, 600, 165, 326, INK, 6, 24)
    c.text(610, 580, 'where is the arm? (0.1 s later)', 34, INK, True, 'c')
    c.text(372, 300, 'muscle signal', 32, T_TEAL, True)
    c.text(610, 690, 'every correction acts twice: through the muscles and through the motor', 33, INK, al='c')
    save(c, 'E7_G4_loop.png')


def map_():
    c = Cv(W, 800)
    r = D['swings']
    late = sorted({a[0] for a in r})
    sh = sorted({a[1] for a in r})
    x0, y0, w, h = 170, 62, 150, 88
    for l, s, boxes, ch, miss in r:
        i, j = sh.index(s), late.index(l)
        x, y = x0 + i * w, y0 + j * h
        good, half = ch <= -20 and boxes >= 10, ch < 0 and boxes >= 10
        c.rrect(x, y, w - 5, h - 5, 8, fill=(0.55, 0.80, 0.63) if good else (0.88, 0.92, 0.72) if half else (0.98, 0.80, 0.70))
    lim = D['loop']['limit']
    m = len(sh)
    X = lambda s: x0 + w * np.interp(s, sh, [k + 0.5 for k in range(m)])
    Y = lambda l: y0 + h * np.interp(l, late, [k + 0.5 for k in range(len(late))])
    c.line([(X(b), Y(a)) for a, b, _ in lim if a <= late[-1]], THINK, 10, 0.55)
    for l, s, boxes, ch, miss in r:
        x, y = x0 + sh.index(s) * w, y0 + late.index(l) * h
        c.text(x + w / 2 - 2, y + 40, pct(ch), 36, INK, True, 'c')
        c.text(x + w / 2 - 2, y + 73, f'{boxes:.0f} boxes' if boxes == round(boxes) else f'{boxes:.1f} boxes', 30, INK if boxes >= 10 else T_ACT, boxes < 10, 'c')
    for j, l in enumerate(late):
        c.text(x0 - 14, y0 + j * h + 54, f'{1000 * l:.0f} ms', 31, INK, al='r')
    for i, s in enumerate(sh):
        c.text(x0 + i * w + w / 2, y0 + len(late) * h + 32, f'{s:g}', 32, INK, al='c')
    c.text(20, 42, 'help comes later by …; change of the muscle effort, and boxes of 12', 31, INK)
    c.text(x0 + m / 2 * w, y0 + len(late) * h + 74, 'share of the motor', 31, INK, al='c')
    save(c, 'E7_G4_map.png')


def two_kinds():
    c = Cv(W, 700)
    for i, (t, a, b, d, e) in enumerate((('impedance control', 'measure the movement', 'answer with a force', 'light drive that the arm can push', 'good against a stiff body, feels light'), ('admittance control', 'measure the force', 'answer with a movement', 'strong gears, force sensor at the cuff', 'good for heavy machines, shakes at a stiff body'))):
        y = 10 + i * 345
        c.rrect(10, y, W - 20, 332, 18, fill=LT)
        c.text(40, y + 54, t, 38, INK, True)
        block(c, 40, y + 84, 440, 100, a, SENSE)
        c.arrow(500, y + 134, 590, y + 134, INK, 8, 28)
        block(c, 610, y + 84, 440, 100, b, ACT)
        c.text(40, y + 238, 'needs: ' + d, 32, INK)
        c.text(40, y + 290, e, 32, GRY)
    save(c, 'E7_G4_two_kinds.png')


# ------------------------------------------------------------------ G5
def together():
    c = Cv(W, 780)
    for i, (k, t, col) in enumerate((('the robot forgets nothing', 'the robot forgets nothing', T_ACT), ('the robot forgets 15% each time', 'the robot forgets 15% each time', T_GRN))):
        d = D['together'][k]
        x = 90 + i * 600
        ch = Chart(c, x, 90, 530, 500, (0, 60), (0, 1.05))
        ch.ty([0, 0.5, 1], ['0', '0.5', '1'] if i == 0 else ['', '', ''])
        ch.tx([0, 20, 40, 60], title='exercise number' if i == 0 else 'exercise number')
        c.text(x, 54, t, 34, col, True)
        n = range(1, 61)
        ch.line(n, d['r'], ACT, 7)
        ch.line(n, d['u'], SENSE, 7)
        ch.line(n, d['e'], INK, 4, [4, 11])
    c.text(100, 710, 'person', 34, T_TEAL, True)
    c.text(260, 710, 'robot', 34, T_ACT, True)
    c.text(400, 710, 'dotted: what is still missing', 32, INK)
    c.text(100, 760, f'after 60 exercises the person does {100 * D["together"]["the robot forgets nothing"]["u"][-1]:.0f}% on the left and {100 * D["together"]["the robot forgets 15% each time"]["u"][-1]:.0f}% on the right', 32, INK, True)
    save(c, 'E7_G5_together.png')


# ------------------------------------------------------------------ G6
def steps():
    r = np.random.default_rng(4)
    n = 3000
    t = np.arange(n) / 1000
    level = 0.05 + 0.9 * np.clip((t - 0.6) / 0.25, 0, 1) * np.clip((2.3 - t) / 0.25, 0, 1)
    z = r.standard_normal(n)
    z = np.convolve(z, [0.25, 0.5, 0.25], 'same')
    raw = level * z / z.std() * 0.45 + 0.55 * np.sin(2 * math.pi * 0.7 * t) + 0.25 * np.sin(2 * math.pi * 1.9 * t + 1)
    a = 1 - math.exp(-2 * math.pi * 20 / 1000)
    y, h = np.zeros(n), 0.0
    for i in range(n):
        h += a * (raw[i] - h)
        y[i] = raw[i] - h
    ab = np.abs(y)
    e, s = 0.0, np.zeros(n)
    b = 1 - math.exp(-1 / 50)
    e2 = 0
    for i in range(n):
        e += b * (ab[i] - e)
        e2 += b * (e - e2)
        s[i] = e2
    c = Cv(W, 780)
    rows = [('from the skin', 'signal, and slow movement of the cable', raw, (-1.8, 1.8), GRY), ('fast part only', 'slow parts, below 20 Hz, become much weaker', y, (-1.6, 1.6), SENSE), ('size only', 'minus becomes plus', ab, (-0.1, 1.6), SENSE), ('smooth', 'average with a memory of 50 ms, twice', s, (-0.03, 0.55), ACT)]
    for i, (p, q, v, yr, col) in enumerate(rows):
        yy = 8 + i * 194
        c.rrect(10, yy, W - 20, 184, 16, fill=LT)
        c.circ(56, yy + 60, 28, fill=THINK)
        c.text(56, yy + 73, str(i + 1), 36, WHITE, True, 'c')
        c.text(100, yy + 72, p, 34, INK, True)
        words(c, 40, yy + 122, q.replace(', and', ',\nand').replace(' 20 Hz is', '\n20 Hz is').replace(', become', ',\nbecome').replace('memory', '\nmemory') if len(q) > 22 else q, 28, GRY)
        ch = Chart(c, 480, yy + 14, 730, 156, (0, 3), yr, frame=False)
        ch.line(t[::2], v[::2], col, 2.5 if i < 3 else 7)
    save(c, 'E7_G6_steps.png')


def windows():
    c = Cv(W, 740)
    w = D['grips']['windows']
    ch = Chart(c, 130, 70, 1070, 500, (0, 420), (80, 100))
    ch.ty([80, 85, 90, 95, 100], ['80%', '85%', '90%', '95%', '100%'])
    ch.tx([0, 100, 200, 300, 400], ['0', '100', '200', '300', '400 ms'], title='length of the window')
    k = c.c
    k.rectangle(ch.X(150), 70, ch.X(250) - ch.X(150), 500)
    c.col(GRN, 0.14)
    k.fill()
    ch.line([a for a, b in w], [b for a, b in w], THINK, 6)
    ch.dots([a for a, b in w], [b for a, b in w], THINK, 12, WHITE)
    words(c, ch.X(200), 440, 'found best\nin a study', 30, T_GRN, True, 'c')
    c.text(130, 48, 'grips recognised correctly, invented signals, 10 people', 32, INK)
    save(c, 'E7_G6_windows.png')


def days():
    c = Cv(W, 740)
    g = D['grips']
    rows = [('same day, windows mixed', 'mixed', GRY), ('same day, new repetitions', 'repetitions', SENSE), ('another day', 'day2', ACT), ('another person', 'other', ACT), ('another day, after 2 new examples', 'refit', GRN)]
    c.text(40, 48, 'grips recognised correctly (thin line: from the worst to the best person)', 32, INK)
    for i, (n, k, col) in enumerate(rows):
        y = 78 + i * 128
        d = g[k]
        c.rrect(10, y, W - 20, 118, 16, fill=LT)
        c.text(560, y + 72, n, 33, INK, True, 'r')
        X = lambda v: 585 + v * 4.9
        c.rrect(585, y + 26, d['mean'] * 4.9, 66, 8, fill=col)
        c.line([(X(d['low']), y + 59), (X(d['high']), y + 59)], INK, 4)
        c.text(X(100) + 18, y + 72, f'{d["mean"]:.0f}%', 38, INK, True)
    save(c, 'E7_G6_days.png')


# ------------------------------------------------------------------ G7
def ankle():
    """schematic: two humps of the ankle, own drawing"""
    c = Cv(W, 740)
    ch = Chart(c, 60, 70, 1140, 440, (0, 100), (-1.0, 3.2), frame=False)
    ch.h0(0, LINE, 3)
    x = np.linspace(0, 100, 401)
    p = -0.55 * np.exp(-((x - 30) / 13) ** 2) + 2.7 * np.exp(-((x - 53) / 5.5) ** 2)
    k = c.c
    for sign, col in ((-1, SENSE), (1, ACT)):
        q = np.clip(p * sign, 0, None) * sign
        ch.band(x, [0] * len(x), q, col, 0.30)
    ch.line(x, p, INK, 6)
    ch.tx([0, 25, 50, 75, 100], ['0%', '25%', '50%', '75%', '100%'], title='one stride, from heel to the next heel of the same foot')
    words(c, ch.X(1), ch.Y(1.0), 'the tendon is stretched\nand stores energy', 32, T_TEAL, True)
    words(c, ch.X(60), ch.Y(2.4), 'the calf and the tendon\npush the leg forward', 32, T_ACT, True)
    c.line([(ch.X(43), 90), (ch.X(43), 510)], THINK, 5, 1, [4, 12])
    c.text(ch.X(43) - 14, 120, 'best start in the study: 43%', 32, T_THINK, True, 'r')
    c.line([(ch.X(62), 510), (ch.X(62), 530)], GRY, 3) if 0 else None
    c.text(60, 48, 'power at the ankle, only the shape', 32, INK)
    c.text(60, 720, 'own sketch, not measured data', 28, GRY)
    save(c, 'E7_G7_ankle.png')


def search_():
    c = Cv(W, 740)
    s = D['search']
    x0, y0, w = 60, 90, 560
    cost = lambda a, b: 100 - 20 * np.exp(-0.5 * (((a - 0.62) / 0.22) ** 2 + ((b - 0.55) / 0.28) ** 2))
    for i in range(28):
        for j in range(28):
            v = (cost((i + 0.5) / 28, (j + 0.5) / 28) - 80) / 20
            col = tuple(np.array([0.10, 0.52, 0.54]) * (1 - v) + np.array([0.95, 0.97, 0.98]) * v)
            c.c.rectangle(x0 + i * w / 28, y0 + w - (j + 1) * w / 28, w / 28 + 1, w / 28 + 1)
            c.col(col)
            c.c.fill()
    r = np.random.default_rng(8)
    m, sd = np.array([0.4, 0.4]), np.array([0.2, 0.2])
    P = lambda q: (x0 + q[0] * w, y0 + w - q[1] * w)
    for g in range(4):
        X = np.clip(m + sd * r.standard_normal((8, 2)), 0.02, 0.98)
        f = [cost(*x) + r.normal(0, 3) for x in X]
        o = np.argsort(f)[:4]
        wt = np.array([0.45, 0.28, 0.17, 0.10])
        for x in X:
            c.circ(*P(x), 9, fill=(AMB, AMB, ACT, ACT)[g], stroke=WHITE, w=2)
        new = wt @ X[o]
        c.arrow(*P(m), *P(new), INK, 4, 18)
        sd = np.clip(0.5 * sd + 0.5 * np.sqrt(wt @ (X[o] - m) ** 2), 0.05, 0.3)
        m = new
    c.text(x0, 56, 'dark: little energy for walking', 32, INK, True)
    c.text(x0 + w / 2, y0 + w + 44, 'across: when it pushes, up: how strongly', 30, INK, al='c')
    for i, (t, v, col) in enumerate((('always the same', 100, GRY), ('best of 36 settings,\neach tried once', s['grid']['median'], ACT), ('search: 4 rounds\nof 8 settings', s['strategy']['median'], SENSE), ('best possible', s['best'], GRN))):
        y = 100 + i * 150
        words(c, 680, y + 24, t, 32, INK, True)
        c.text(1200, y + 40, f'{v:.0f}' if v in (100, 80) else f'{v:.1f}', 52, col if col != GRY else INK, True, 'r')
        c.line([(680, y + 92), (1200, y + 92)], LINE, 2)
    c.text(680, 716, 'energy, 100 = without help', 30, GRY)
    save(c, 'E7_G7_search.png')


# ------------------------------------------------------------------ G8
def axis():
    c = Cv(W, 740)
    r = D['axes_']
    c.text(40, 48, 'how far the cuff slides on the forearm between 35° and 115°, in mm', 33, INK)
    for i, d in enumerate(r):
        y = 74 + i * 110
        c.rrect(10, y, W - 20, 100, 16, fill=LT)
        c.text(40, y + 62, f'{num(d["a"])} mm in front, {num(d["b"])} mm above', 32, INK, True)
        z = 760
        v = d['exact']
        c.rrect(min(z, z + v * 9), y + 22, abs(v) * 9, 56, 7, fill=AMB if v > 0 else THINK)
        c.line([(z, y + 10), (z, y + 90)], INK, 3)
        c.text(z + v * 9 + (14 if v > 0 else -14), y + 62, num(v, 1), 36, INK, True, 'l' if v > 0 else 'r')
    save(c, 'E7_G8_axis.png')


# ------------------------------------------------------------------ G9
def pairs():
    ev = D['evidence']
    c = Cv(W, 740)
    c.text(40, 50, 'spread of the difference “with sleeve minus bare arm”, in Nm', 33, INK)
    for i, (k, n) in enumerate((('same', 'one setting for all'), ('fitted', 'fitted to each person'))):
        y, e = 84 + i * 316, ev[k]
        c.rrect(10, y, W - 20, 300, 16, fill=LT)
        c.text(40, y + 50, n, 36, INK, True)
        for j, (t, v, col) in enumerate((('two different people', math.hypot(e['sd_bare'], e['sd_sleeve']), GRY), ('two arms of one person', e['sd_diff'], THINK))):
            yy = y + 74 + j * 108
            c.text(40, yy + 34, t, 32, INK)
            c.rrect(420, yy, v * 1000, 54, 8, fill=col)
            c.text(420 + v * 1000 + 16, yy + 41, f'{v:.2f}', 38, INK, True)
    save(c, 'E7_G9_pairs.png')


def order_():
    o = D['evidence']['order']
    c = Cv(W, 700)
    c.text(40, 50, 'average result of 4,000 invented studies with 24 people each', 33, INK)
    z = D['evidence']['mean']
    for i, (n, t, col) in enumerate((('sleeve always first', 'the sleeve is always first', ACT), ('half and half', 'half of the people start with it', GRN), ('half and half, carry-over', 'half and half, but practice stays', AMB))):
        y = 90 + i * 170
        c.rrect(10, y, W - 20, 156, 16, fill=LT)
        c.text(40, y + 52, t, 35, INK, True)
        v = o[n]['mean']
        c.rrect(40, y + 74, -v * 20, 60, 8, fill=col)
        c.text(40 - min(v, z) * 20 + 16, y + 118, f'{num(v, 1)}%', 38, INK, True)
        c.line([(40 - z * 20, y + 62), (40 - z * 20, y + 146)], INK, 5)
    c.text(40, 650, f'black line: the value that was built in, {num(z, 1)}%', 33, INK, True)
    save(c, 'E7_G9_order.png')


def next_():
    n = D['evidence']['next']
    g = json.load(open(ROOT + '/E7/E7_webots.json'))['twelve']['3']['all']
    c = Cv(W, 700)
    ch = Chart(c, 60, 60, 1130, 400, (-62, 22), (0, 1), frame=False)
    for t in range(-60, 21, 20):
        c.line([(ch.X(t), 60), (ch.X(t), 460)], INK if t == 0 else LINE, 4 if t == 0 else 2)
        c.text(ch.X(t), 500, pct(t) if t else '0%', 30, GRY, al='c')
    r = np.random.default_rng(2)
    for v in g:
        c.circ(ch.X(v), 130 + r.uniform(-24, 24), 13, fill=ACT if v > 0 else GRN, stroke=WHITE, w=2)
    for y, (a, b), col, t in ((250, n['ci'], THINK, 'the average of all people like these'), (390, n['pi'], ACT, 'the next single person')):
        c.line([(ch.X(a), y), (ch.X(b), y)], col, 14)
        c.circ(ch.X(n['mean']), y, 18, fill=col)
        c.text(ch.X(n['mean']), y - 32, t, 32, T_THINK if col == THINK else T_ACT, True, 'c')
    c.text(620, 570, f'average: {pct(n["ci"][0])} to {pct(n["ci"][1])}', 35, T_THINK, True, 'c')
    c.text(620, 625, f'next person: {pct(n["pi"][0])} to {pct(n["pi"][1])}', 35, T_ACT, True, 'c')
    save(c, 'E7_G9_next.png')


ALL = dict(mechanisms=mechanisms, drift=drift, lag=lag, subtract=subtract, limit=limit, loop=loop_, map=map_, two_kinds=two_kinds, together=together, steps=steps, windows=windows, days=days, ankle=ankle, search=search_, axis=axis,
           pairs=pairs, order=order_, next=next_)
if __name__ == '__main__':
    for k in sys.argv[1:] or ALL:
        ALL[k]()
