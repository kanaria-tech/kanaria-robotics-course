"""Pictures of the topics B3.5 and B3.6.   .venv/bin/python B3/B3_figures_search.py name ...      without a name: all of them
dots rounded spiral over story story_question states release why_look"""
from B3_draw import *
from B3_model import search

REC = np.load(ROOT + '/B3/B3_webots_records.npz')


def pins(a):
    """splits a record into the 20 pins"""
    ch = np.r_[0, np.flatnonzero(np.diff(a[:, 9]) != 0) + 1, len(a)]
    return [a[u:v] for u, v in zip(ch[:-1], ch[1:]) if v - u > 100]


# FIGURE B3_topic5_dots.png: 200 holes as the hand would meet them without a search
if do('dots'):
    W, H = 1240, 680
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 46
    x0, y0 = 420, 340
    rng = np.random.default_rng(next(i for i in range(99) if (np.hypot(*np.random.default_rng(i).normal(0, 2.0, (200, 2)).T) < 1).sum() == 24))
    q = rng.normal(0, 2.0, (200, 2))
    d = np.hypot(*q.T)
    for (a, b), e in zip(q, d):
        c.circ(x0 + a * k, y0 + b * k, 8, fill=GRN if e < 1 else GRY, a=1 if e < 1 else 0.55)
    c.circ(x0, y0, k, stroke=GRN, w=6)
    n = int((d < 1).sum())
    print('inside', n, 'of 200')
    c.arrow(x0 + 330, y0 - 70, x0 + 0.78 * k, y0 - 0.72 * k, GRN, 5, 20)
    X = 780
    c.text(X, y0 - 56, 'circle of 1 mm:', 38, GRN, True)
    c.text(X, y0 - 10, 'here the pin drops in', 36, INK)
    c.circ(X + 10, 130, 9, fill=GRY)
    c.text(X + 36, 142, 'one dot: one reported place', 36, INK)
    c.text(X, y0 + 90, f'{n} of these 200', 40, INK, True)
    c.text(X, y0 + 138, '12 of 100 on average', 36, INK)
    c.line([(60, H - 44), (60 + 2 * k, H - 44)], INK, 5)
    c.text(60 + 2 * k + 16, H - 32, '2 mm', 34, INK)
    save('B3_topic5_dots.png', c)

# FIGURE B3_topic5_rounded_edge.png: one corner of the pin at the rim, 40 times larger
if do('rounded'):
    W, H = 1240, 600
    c = Cv(W, H)
    for j, (off, t, col) in enumerate(((0.8, '0.8 mm beside the middle', GRN), (1.2, '1.2 mm beside the middle', ACT))):
        X = j * 626
        c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
        k = 105
        rim = X + 306                                         # the rim of the hole; the block is to its right, the hole to its left
        y0 = 400
        # the centre of the rounding is 10.3 - 9 - off to the left of the rim
        a = 1.3 - off
        z = math.sqrt(1 - a * a)                              # height of this centre above the top of the block
        cx, cy = rim - a * k, y0 - z * k
        poly(c, [(rim, y0), (X + 588, y0), (X + 588, H - 24), (rim, H - 24)], BLOCK)
        c.line([(X + 588, y0), (rim, y0), (rim, H - 24)], INK, 4)
        pts = [(cx + k * s_(q), cy + k * c_(q)) for q in np.linspace(0, pi / 2, 24)]
        body = [(X + 24, cy + k)] + pts + [(cx + k, 120), (X + 24, 120)]
        poly(c, body, STEEL)
        c.line([(X + 24, cy + k)] + pts + [(cx + k, 120)], INK, 4)
        # slope at the contact
        n = np.array([a, z])
        tg = np.array([-n[1], -n[0] * -1])
        tl = np.array([-z, a])
        e = np.array([rim, y0])
        c.line([tuple(e - tl * 150 * np.array([1, 1])), tuple(e + tl * 150)], AMB2, 4, dash=[12, 9])
        c.circ(rim, y0, 12, fill=col)
        ang = math.degrees(math.asin(a))
        c.text(X + 24, 48, t, 38, INK, True)
        c.text(X + 24, 94, f'slope {ang:.0f}°: ' + ('slides into the hole' if off < 1 else 'friction holds it'), 36, col, True)
        c.text(X + 60, 200, 'pin', 36, INK)
        c.text(X + 560, H - 50, 'block', 36, INK, False, 'r')
        c.text(X + 60, H - 50, 'hole', 36, INK)
    save('B3_topic5_rounded_edge.png', c)

# FIGURE B3_topic5_spiral.gif: one search from above and from the side, calculated with B3_model.py (friction equal in all directions)
if do('spiral'):
    for seed in range(60):                                     # a hole that lies 4.3 to 4.6 mm from the reported place
        off = np.hypot(*np.random.default_rng(seed).normal(0, 2.0, (1, 2))[0])
        if 4.3 < off < 4.6:
            f, when, seen, path = search(tries=1, seed=seed, record=True)
            if f[0]:
                break
    dt = 2e-4
    x, y, z = path[:, 0], path[:, 1], path[:, 2]
    t = np.arange(len(x)) * dt
    sx, sy = seen[0]
    i0, found = 0, int(np.flatnonzero(z < -2)[0])
    bottom = min(len(t) - 1, int(np.flatnonzero(z < -29.5)[0])) if z.min() < -29.5 else len(t) - 1
    end = bottom
    z = np.maximum(z, -30)
    print('hole', off, 'mm away, found after', t[found], 's; deepest', z.min())
    W, H = 1240, 640
    k1, k2 = 46, 4.6
    fr = []
    idx = np.r_[np.linspace(i0, found, 52).astype(int), np.linspace(found, end, 12).astype(int)]
    x1, y1 = 306, 340
    for i in idx:
        c = Cv(W, H)
        for X, tt in ((0, 'From above'), (626, 'From the side')):
            c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
            c.text(X + 24, 48, tt, 38, INK, True)
        hx, hy = x1 - sx * k1, y1 + sy * k1                       # the true hole on a map around the reported place
        c.circ(hx, hy, 1.0 * k1, fill=(0.80, 0.92, 0.84), stroke=GRN, w=4)
        c.circ(x1, y1, 9, fill=SENSE)
        s = np.arange(i0, min(i, found) + 1, 40)
        if len(s) > 1:
            c.line([(x1 + (x[q] - sx) * k1, y1 - (y[q] - sy) * k1) for q in s], ACT, 6)
        c.circ(x1 + (x[i] - sx) * k1, y1 - (y[i] - sy) * k1, 11, fill=ACT)
        x0, yy = 626 + 306, 390
        block_cut(c, x0, yy, k2, half=60, depth=30, bottom=8)
        tip = (x0 + x[i] * k2, yy - z[i] * k2)
        pin(c, tip, 0, k2, long=62)
        fingers(c, tip, 0, k2, z=40, h=20)
        c.text(626 + 588, 48, f'{t[i] - t[i0]:.1f} s', 38, INK, False, 'r')
        c.text(24, H - 24, 'found' if i >= found else 'searching', 38, GRN if i >= found else ACT, True)
        fr.append(c.arr())
    film('B3_topic5_spiral.gif', [fr[51]] * 7 + fr + [fr[-1]] * 6, 14, 96)

# FIGURE B3_topic5_over_the_hole.png: how far the pin sinks while it passes over the hole
if do('over'):
    N_ = rd('B3_numbers.json')
    W, H = 1240, 600
    c = Cv(W, H)
    k = 9.0
    for j, v in enumerate((20, 60, 120)):
        X = j * 416
        c.rrect(X + 1, 1, 406, H - 2, 18, fill=LT)
        ms, mm = N_[f'over the hole {v}']
        c.text(X + 22, 50, f'{v} mm/s', 40, INK, True)
        c.text(X + 22, 96, f'{ms} ms over the hole', 36, INK)
        x0, y0 = X + 202, 330
        block_cut(c, x0, y0, k, half=19.5, depth=17, bottom=5)
        pin(c, (x0, y0 + min(mm, 17) * k), 0, k, long=20 if j else 26, lines=False)
        c.text(X + 384, H - 24, f'sinks {mm:.1f} mm', 40, ACT if mm < 2 else GRN, True, 'r')
    save('B3_topic5_over_the_hole.png', c)

# FIGURE B3_topic5_story.png: height and force of one pin, with the names of the phases; _question: without
# FIGURE B3_topic5_story_question.png: the same curves without the names of the phases
for nm in ('story', 'story_question'):
    if do(nm):
        p = pins(REC['spiral'])[7]
        t = p[:, 0] - p[0, 0]
        z, up, side = -1000 * p[:, 3], p[:, 8], np.hypot(p[:, 6], p[:, 7])
        i0 = np.flatnonzero((t > 0.6) & (z > -0.15))[0]
        found = np.flatnonzero(z > 2)[0]
        bottom = np.flatnonzero(z > 29.5)[0]
        T0, T1 = 0.32, t[bottom] + 0.25
        sel = (t > T0) & (t < T1)
        W, H = 1240, 700
        c = Cv(W, H)
        a = Chart(c, 110, 130 if nm == 'story' else 70, 1100, 190, T0, T1, -8, 32, '', 'depth of the pin (mm)', (), (0, 15, 30), 33)
        b = Chart(c, 110, 410 if nm == 'story' else 380, 1100, 190, T0, T1, 0, 27, 'time in seconds', 'force of the block (N)', (1, 2, 3), (0, 10, 20), 33)
        a.line(t[sel][::4], z[sel][::4], INK, 5)
        b.line(t[sel][::4], np.maximum(up[sel], 0)[::4], SENSE, 4)
        b.line(t[sel][::4], side[sel][::4], ACT, 4)
        if nm == 'story':
            edges = [T0, t[i0], t[found], t[bottom], T1]
            for i, (n, col) in enumerate((('down', INK), ('search', THINK), ('in', GRN), ('up', INK))):
                q0, q1 = a.f(edges[i], 32)[0], a.f(edges[i + 1], 32)[0]
                if n:
                    c.rrect(q0 + 2, 14, q1 - q0 - 4, 54, 8, fill=col)
                    c.text((q0 + q1) / 2, 53, n if q1 - q0 > 70 else '', 34, WHITE, True, 'c')
                for u, v in ((126, 326), (404, 600)) if i else ():
                    c.line([(q0, u), (q0, v)], GRY, 2, dash=[7, 8])
        c.text(690, (410 if nm == 'story' else 380) - 20, 'sideways', 33, ACT, True, 'r')
        c.text(545, (410 if nm == 'story' else 380) - 20, 'upwards', 33, SENSE, True, 'r')
        print(nm, 'contact', t[i0], 'found', t[found], 'bottom', t[bottom], 'offset', 1000 * np.hypot(p[0, 9], p[0, 10]))
        save(f'B3_topic5_{nm}.png', c)

# FIGURE B3_topic6_states.png: the whole program as a picture of states
if do('states'):
    W, H = 2100, 900
    c = Cv(W, H)

    def box(x, y, w, h, t, sub, col):
        c.rrect(x, y, w, h, 16, fill=col)
        c.text(x + w / 2, y + (52 if sub else h / 2 + 14), t, 42, WHITE, True, 'c')
        for i, r in enumerate(sub):
            c.text(x + w / 2, y + 96 + 38 * i, r, 33, WHITE, False, 'c')

    def go(x1, y1, x2, y2, t='', dx=0, dy=-16, col=INK, al='c'):
        c.arrow(x1, y1, x2, y2, col, 6, 26)
        if t:
            for i, r in enumerate(t.split('|')):
                c.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy + 38 * i, r, 34, col, True, al)

    y = 90
    B = [(20, 'Look', ['camera reports', 'a place']), (440, 'Go down', ['20 mm/s']), (860, 'Search', ['spiral, 10 N']), (1280, 'Push in', ['10 N, may turn', 'about the tip']), (1760, 'Let go', ['first the force', 'to zero'])]
    for x, t, sub in B:
        box(x, y, 300, 180, t, sub, GRN if t == 'Let go' else THINK)
    go(320, 180, 440, 180)
    go(740, 180, 860, 180, 'touch')
    go(1160, 180, 1280, 180, 'sinks')
    go(1580, 180, 1760, 180, 'bottom')
    box(860, 480, 300, 180, 'Back off', ['pull 8 N at most', 'and go up'], AMB2)
    go(1010, 270, 1010, 480, 'nothing found|after 5 mm', 20, -20, ACT, 'l')
    c.line([(590, 270), (590, 525)], ACT, 6)
    go(590, 525, 860, 525, col=ACT)
    c.text(610, 400, 'no touch', 34, ACT, True)
    c.line([(1430, 270), (1430, 570)], ACT, 6)
    go(1430, 570, 1160, 570, col=ACT)
    c.text(1450, 420, 'no progress', 34, ACT, True)
    c.text(1450, 458, 'for 0.7 s', 34, ACT, True)
    c.line([(860, 620), (170, 620)], INK, 6)
    go(170, 620, 170, 270)
    c.text(515, 668, 'try again, and change something', 34, INK, True, 'c')
    box(860, 730, 300, 140, 'Ask a person', ['stop here'], ACT)
    go(1010, 660, 1010, 730)
    c.text(1190, 706, 'after 3 tries,', 34, ACT, True)
    c.text(1190, 744, 'or if it does not come out', 34, ACT, True)
    c.rrect(1760, 480, 320, 180, 16, stroke=ACT, lw=6)
    c.text(1920, 530, 'In every state', 36, ACT, True, 'c')
    c.text(1920, 578, 'force above limit:', 34, INK, False, 'c')
    c.text(1920, 622, 'stop, back off', 34, INK, True, 'c')
    save('B3_topic6_states.png', c)

# FIGURE B3_topic6_release.gif: a tense hand jumps when it lets go
if do('release'):
    W, H = 1240, 600
    fr = []
    n = 60
    k = 5.0
    for i in range(n):
        c = Cv(W, H)
        for j, t in enumerate(('Opens while it still pushes', 'First the force to zero, then opens')):
            X = j * 626
            c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
            c.text(X + 24, 50, t, 36, (ACT, GRN)[j], True)
            x0, y0 = X + 300, 400
            block_cut(c, x0, y0, k, half=54, depth=30, bottom=8)
            f = 1.0 if j == 0 else 1 - ease((i - 6) / 14)          # side force, as a share of 20 N
            op = ease((i - 24) / 6)
            jump = 0 if j or i < 27 else 44 * math.exp(-(i - 27) / 9) * abs(math.cos((i - 27) / 4.0)) + 0
            up = ease((i - 38) / 16) * 16
            tip = (x0, y0 + 30 * k)
            P = pin(c, tip, 0, k, long=66)
            for s in (-1, 1):
                a, b = 10 + op * 7, 24 + op * 7
                xx = sorted((x0 + s * a * k + jump * (1 if op > 0 else 0), x0 + s * b * k + jump))
                yy = y0 + 30 * k - 62 * k - up * k
                c.rrect(xx[0], yy, xx[1] - xx[0], 26 * k, 5, fill=INK)
                xp = sorted((x0 + s * a * k + jump, x0 + s * (a + 3) * k + jump))
                c.rrect(xp[0], yy, xp[1] - xp[0], 26 * k, 3, fill=SENSE)
            if f > 0.05 and i < 27:
                c.arrow(x0 + 31 * k + 10, y0 + 30 * k - 49 * k, x0 + 31 * k + 10 + 90 * f, y0 + 30 * k - 49 * k, ACT, 11, 32)
            if j == 0 and 27 <= i < 40:
                c.text(X + 588, 110, 'it jumps', 38, ACT, True, 'r')
        fr.append(c.arr())
    film('B3_topic6_release.gif', fr, 13, 64)
