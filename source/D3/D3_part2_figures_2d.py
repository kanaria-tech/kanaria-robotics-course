"""New drawings and animations of D3, part 2 (December 2026). The older ones are in D3_part2_animations_2d_and_recording.py
(sweep, late, push) and D3_shared_opener_animations.py. The numbers come from the JSON files of the scripts named below.

    .venv/bin/python D3/D3_part2_figures_2d.py              all
    .venv/bin/python D3/D3_part2_figures_2d.py horizon dual only these

sees rules horizon places dual drift blind force scenes arena recorded"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start

A_ = sys.argv[1:]
from canvas2d import *
import json, pickle

do = do_(A_)
P2 = 'D3_part2_'
rd = lambda f: json.load(open(f'{ROOT}/D3/{f}.json'))
CALC = rd('D3_part2_calculations')
BLUE_, GREEN_ = (0.13, 0.40, 0.80), (0.16, 0.58, 0.36)
YEL = (0.98, 0.80, 0.12)


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def save(c, name):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + P2 + name + '.png', a[..., ::-1])
    print(name, a.shape)


def gif(fr, name, fps, colours=64, **k):
    f = GIF + P2 + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    print(name, len(fr), 'pictures', f'{(len(fr) + k.get("hold_last", 0)) / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


# FIGURE D3_part2_topic5_sees.png
#        slide "Our own test: what do two networks see?": what the networks see, and where they reach (D3_part2_lemon_network.py)
if do('sees'):
    L = pickle.load(open(ROOT + '/D3/intermediate/lemon_network.pkl', 'rb'))
    sys.argv = ['x', 'none']
    import D3_part2_lemon_network as ln

    W, H = 1240, 430
    c = card(W, H)
    a = c.arr()
    u0, v0, uw, vh = 16, 8, 40, 30  # only this part of the picture is shown
    s = 380 / uw
    pos = []
    # from pixels to metres: fitted with the pictures of all distances (centre of the yellow pixels)
    uv, xy = [], []
    for q, (X, T) in L['examples'].items():
        for im, t in zip(X, T):
            b = im.astype(int)
            m_ = (b[..., 0] - b[..., 2] > 70) & (b[..., 1] - b[..., 2] > 45)
            if m_.sum() > 6:
                y_, x_ = np.nonzero(m_)
                uv.append([x_.mean() + 0.5, y_.mean() + 0.5])
                xy.append([t[0], t[1]])
    uv, xy = np.array(uv), np.array(xy)
    # a plane seen by a camera: 8 numbers, least squares; pictures with a partly hidden lemon are left out in the second round
    use = np.ones(len(uv), bool)
    for _ in range(4):
        M = []
        for (u, v), (x, y) in zip(uv[use], xy[use]):
            M += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
        Hh = np.linalg.svd(np.array(M))[2][-1].reshape(3, 3)
        px = lambda p: (lambda z: (z[0] / z[2], z[1] / z[2]))(Hh @ [p[0], p[1], 1])
        er = np.array([np.hypot(*(np.array(px(p)) - u)) for p, u in zip(xy, uv)])
        use = er < 1.0
    print('error of the fit, pixels', er[use].max().round(2), 'pictures', use.sum(), 'of', len(use))
    inside = lambda p: u0 + 2 < p[0] < u0 + uw - 2 and v0 + 2 < p[1] < v0 + vh - 2
    for j, q in enumerate((0, 6, 12)):
        X, T = L['examples'][q]
        x0 = 24 + j * 406
        best = None
        for k in range(len(X)):  # of the six pictures: lemon and answers in the shown part, lemon free, error of the first network as usual
            w = {n: ln.where(L['nets'][n], X[k : k + 1])[0] for n in ('one', 'many')}
            e = {n: 100 * np.hypot(*(w[n] - T[k])) for n in w}
            b = X[k].astype(int)
            free = ((b[..., 0] - b[..., 2] > 70) & (b[..., 1] - b[..., 2] > 45)).sum()
            if inside(px(T[k])) and inside(px(w['one'])) and free >= 9:
                g_ = abs(e['one'] - {0: 0.1, 6: 1.5, 12: 5.3}[q])
                best = min(best, (g_, k, w, e), key=lambda z: z[0]) if best else (g_, k, w, e)
        _, k, w, e = best
        a[76 : 76 + 285, x0 : x0 + 380] = cv2.resize(X[k][v0 : v0 + vh, u0 : u0 + uw], (380, 285), interpolation=cv2.INTER_NEAREST)
        pos.append((x0, q, {n: px(w[n]) for n in w}, e))
        print(q, k, e)
    c = from_arr(a)
    for x0, q, p, e in pos:
        c.text(x0, 52, 'usual place' if q == 0 else f'{q} cm beside it', 32, INK, True)
        for n, col in (('many', SENSE), ('one', ACT)):
            x, y = x0 + (p[n][0] - u0) * s, 76 + (p[n][1] - v0) * s
            r_ = 26 if n == 'one' else 17
            c.circ(x, y, r_, stroke=WHITE, w=11)
            c.circ(x, y, r_, stroke=col, w=6)
        c.text(x0, 400, 'error ', 30, GRY)
        c.text(x0 + 74, 400, f"{e['one']:.1f} cm", 32, ACT, True)
        c.text(x0 + 200, 400, f"{e['many']:.1f} cm", 32, SENSE, True)
    save(c, 'topic5_sees')

# FIGURE D3_part2_topic5_rules.png
#        slide "A network learns the easiest rule that fits": two rules, three examples, one new picture (drawing)
if do('rules'):
    W, H = 1240, 560
    c = card(W, H)
    c.text(28, 50, 'In the examples: both rules are right', 34, INK, True)
    c.text(944, 50, 'Later', 34, INK, True)
    c.line([(923, 24), (923, 536)], LINE, 4)
    tone = [(0.93, 0.87, 0.79), (0.87, 0.80, 0.70), (0.95, 0.91, 0.86), (0.93, 0.87, 0.79)]
    for j in range(4):
        x, y, w, h = 28 + j * 302 + (12 if j == 3 else 0), 80, 270, 300
        c.rrect(x, y, w, h, 14, fill=tone[j])
        U = np.array([x + 180, y + 95])
        L_ = U if j < 3 else np.array([x + 62, y + 150])
        c.circ(*[(x + 60, y + 60), (x + 70, y + 190), (x + 225, y + 210), (x + 215, y + 215)][j], 22, fill=[(0.25, 0.45, 0.75), (0.45, 0.60, 0.40), (0.60, 0.40, 0.55), (0.45, 0.60, 0.40)][j])
        c.circ(*U, 36, stroke=ACT, w=5)
        c.circ(*L_, 22, fill=YEL, stroke=(0.72, 0.52, 0.02), w=3)
        o = np.array([x + 135, y + 285])
        for q, col, dx in ((L_, SENSE, -11), (U, ACT, 11)):
            d = q - o
            d = d / np.hypot(*d)
            a = o + [dx, 0] + d * 8
            b = q + ([dx, 0] if j < 3 else [0, 0]) - d * (30 if col == SENSE else 42)
            c.arrow(*a, *b, col, 8, 22)
        c.circ(*o, 13, fill=INK)
        for r_, (t, col, ok) in enumerate((('rule 1', SENSE, True), ('rule 2', ACT, j < 3))):
            yy = 432 + r_ * 44
            c.text(x, yy, t, 31, col, True)
            c.text(x + 108, yy, 'right' if ok else 'wrong', 31, INK, not ok)
    c.text(28, 538, 'orange ring: the usual place; black dot: the hand', 28, GRY)
    save(c, 'topic5_rules')

# FIGURE D3_part2_topic5_horizon.png
#        slide "What a task horizon says": two invented robots with the same 50% point (D3_part2_numbers.py age)
if do('horizon'):
    W, H = 1240, 700
    c = card(W, H)
    c.text(28, 48, 'Two invented robots with the same task horizon', 34, INK, True)
    X0, X1, Y0, Y1 = 130, 1190, 590, 100
    fx = lambda t: X0 + (X1 - X0) * (math.log(t) - math.log(8)) / (math.log(900) - math.log(8))
    fy = lambda p: Y0 + (Y1 - Y0) * p / 100
    for p in (0, 50, 100):
        c.line([(X0, fy(p)), (X1, fy(p))], LINE, 3)
        c.text(X0 - 16, fy(p) + 11, f'{p}%', 31, GRY, False, 'r')
    for t, n in ((10, '10 s'), (30, '30 s'), (100, '100 s'), (300, '5 min'), (600, '10 min')):
        c.text(fx(t), Y0 + 44, n, 31, GRY, False, 'c')
        c.line([(fx(t), Y0), (fx(t), Y0 + 8)], GRY, 3)
    c.text((X0 + X1) / 2, 682, 'length of the task: time that a practised person needs', 31, GRY, False, 'c')
    for w, col in ((0.25, ACT), (1.2, SENSE)):
        S = lambda T: 100 / (1 + math.exp((math.log(T) - math.log(100)) / w))
        c.line([(fx(t), fy(S(t))) for t in np.geomspace(8, 900, 200)], col, 8)
    c.circ(fx(100), fy(50), 15, fill=WHITE, stroke=INK, w=6)
    c.text(fx(100) + 26, fy(50) - 22, 'same number: 100 s', 34, INK, True)
    c.text(fx(200), fy(79), 'average progress', 31, GRY)
    h = CALC['horizon']
    c.text(fx(600) + 14, fy(h['600'][1]) - 24, f"{h['600'][1]}%", 38, SENSE, True, 'l')
    c.text(fx(600) + 14, fy(0) - 14, f"{h['600'][0]}%", 38, ACT, True, 'l')
    c.text(fx(30), fy(h['30'][0]) + 46, f"{h['30'][0]}%", 38, ACT, True, 'l')
    c.text(fx(30) - 12, fy(h['30'][1]) + 48, f"{h['30'][1]}%", 38, SENSE, True, 'r')
    save(c, 'topic5_horizon')

# FIGURE D3_part2_topic6_places.png
#        slide "Many places or many repetitions?" (D3_part2_toy_vla_seeds.py, 12 trainings per value)
if do('places'):
    T = rd('D3_part2_toy_vla_seeds')
    W, H = 1240, 640
    c = card(W, H)
    c.text(28, 48, '50 demonstrations, the lemon at ...', 34, INK, True)
    r = np.random.default_rng(12)
    for j, (k, t) in enumerate(((1, '1 place'), (5, '5 places'), (10, '10 places'), (50, '50 places'))):
        x = 28 + j * 302
        w = 278
        c.rrect(x, 80, w, 200, 12, fill=(0.93, 0.87, 0.79))
        pts = []
        while len(pts) < k:
            p = r.uniform([22, 22], [w - 22, 178])
            if all(np.hypot(*(p - q)) > (60 if k <= 10 else 17) for q in pts):
                pts.append(p)
        pts = [np.array([w * 0.62, 110])] if k == 1 else pts
        for i in range(50):
            p = pts[i % k] + (r.normal(size=2) * 7 if k < 50 else 0)
            c.circ(x + p[0], 80 + p[1], 6.5, fill=YEL, stroke=(0.72, 0.52, 0.02), w=1.6)
        c.text(x + w / 2, 326, t, 34, INK, True, 'c')
        c.text(x + w / 2, 362, f'{50 // k} × each' if k < 50 else 'once each', 30, GRY, False, 'c')
        q = T[f'place_{k}']
        Y0, Y1 = 590, 400
        f = lambda p: Y0 - (Y0 - Y1) * p / 80
        c.rrect(x + 60, f(q['mean']), 110, max(4, Y0 - f(q['mean'])), 4, fill=ACT if k == 1 else SENSE)
        c.text(x + 115, f(q['mean']) - 12, f"{q['mean']:.0f}%", 42, INK, True, 'c')
        if k == 1:
            c.text(x + 180, 574, f"{q['lo']:.0f} to {q['hi']:.0f}", 28, GRY)
            continue
        c.line([(x + 202, f(q['lo'])), (x + 202, f(q['hi']))], INK, 4)
        [c.line([(x + 192, f(q[z])), (x + 212, f(q[z]))], INK, 4) for z in ('lo', 'hi')]
        c.text(x + 220, f(q['hi']) + 10, f"{q['hi']:.0f}", 28, GRY)
        c.text(x + 220, f(q['lo']) + 10, f"{q['lo']:.0f}", 28, GRY)
    c.line([(28, 590), (1212, 590)], GRY, 3)
    c.text(28, 625, 'success with the lemon anywhere: mean of 12 trainings; thin line: from the lowest to the highest', 28, GRY)
    save(c, 'topic6_places')

# FIGURE D3_part2_topic6_recorded.png
#        slide "A small error is not yet success" (D3_part2_toy_vla_seeds.py)
if do('recorded'):
    T = rd('D3_part2_toy_vla_seeds')['loss']
    W, H = 1240, 640
    c = card(W, H)
    c.text(28, 48, 'Average error of the answer, in cm', 34, INK, True)
    X0, X1, Y0, Y1 = 90, 960, 540, 96
    fx = lambda t: X0 + (X1 - X0) * t / 1500
    fy = lambda e: Y0 + (Y1 - Y0) * e / 8.4
    for e in (0, 2, 4, 6, 8):
        c.line([(X0, fy(e)), (X1, fy(e))], LINE, 3)
        c.text(X0 - 16, fy(e) + 10, str(e), 30, GRY, False, 'r')
    for t in (0, 500, 1000, 1500):
        c.text(fx(t), Y0 + 42, f'{t:,}', 30, GRY, False, 'c')
    c.text((X0 + X1) / 2, 624, 'steps of the training', 30, GRY, False, 'c')
    for k, col in (('train_cm', THINK), ('other_cm', ACT)):
        c.line([(fx(q['step']), fy(q[k])) for q in T], col, 7)
        c.text(X1 + 18, fy(T[-1][k]) + 4, {'train_cm': 'the 25 recordings', 'other_cm': '50 other pictures'}[k], 31, col, True)
        c.text(X1 + 18, fy(T[-1][k]) + 40 if k == 'other_cm' else fy(T[-1][k]) - 34, f'{T[-1][k]:.1f} cm' if T[-1][k] >= 0.05 else 'less than 0.1 cm', 31, col)
    save(c, 'topic6_recorded')

# FIGURE D3_part2_slide27_topic7_dual.gif
#        slide "Slow chooses, fast follows": one of 200 random examples (D3_part2_numbers.py dual)
if do('dual'):
    sys.argv = ['x', 'none']
    import D3_part2_numbers as nu

    G_, B_, word = nu.cups(CALC['dual_example'])
    R = {'slow': nu.hand(G_, B_, word, 1, 0), 'fast': nu.hand(G_, B_, word, 0, 1), 'both': nu.hand(G_, B_, word, 1, 1)}
    W, H = 1240, 640
    fr = []
    n = len(word)
    for i in range(0, n, 4):
        c = Cv(W, H)
        for j, (k, nm, sb, col) in enumerate(
            (('slow', 'Only slow', 'a new answer every second', THINK), ('fast', 'Only fast', 'does not know the word', ACT), ('both', 'Both together', 'slow chooses, fast follows', SENSE))
        ):
            x = j * 417
            panel(c, x, 406, H, nm, sb)
            f = lambda p: (x + 203 + p[0] * 5.6, 320 - p[1] * 9)
            Hs, e = R[k]
            for q, cc, w in ((B_, BLUE_, 1), (G_, GREEN_, 0)):
                p = f(q[i])
                c.circ(*p, 30, fill=cc)
                c.circ(*p, 20, fill=tuple(v * 0.6 for v in cc))
                if word[i] == w:
                    c.circ(*p, 42, stroke=AMB, w=6)
            p = f(Hs[i])
            c.line([f(q) for q in Hs[max(0, i - 40) : i + 1]], col, 4, 0.5) if i else None
            c.circ(*p, 13, fill=WHITE, stroke=col, w=6)
            on = e[i] < 2.5
            c.text(x + 24, 562, '“Follow the blue cup.”' if word[i] else '“Follow the green cup.”', 31, INK, True)
            c.text(x + 24, 606, 'above the right cup' if on else 'not above it', 31, GRN if on else ACT, True)
        fr.append(c.arr())
    j = next(q for q in range(10, len(fr)) if R['both'][1][4 * q] < 2.0 and R['slow'][1][4 * q] > 5 and R['fast'][1][4 * q] > 10)
    gif(fr[j:] + fr[:j], 'slide27_topic7_dual', 12, 64)


def block(c, f, s, fill=None, stroke=None, w=4, a=1):
    M = np.array([[math.cos(s[2]), -math.sin(s[2])], [math.sin(s[2]), math.cos(s[2])]])
    pts = [f(p) for p in np.array([(-0.045, -0.025), (0.045, -0.025), (0.045, 0.055), (0.015, 0.055), (0.015, 0.025), (-0.045, 0.025)]) @ M.T + s[:2]]
    poly(c, pts, fill, a) if fill else None
    c.line(pts, stroke, w, a, close=True) if stroke else None


# FIGURE D3_part2_topic8_drift.png   slide "Small errors add up" (D3_part2_pushing_repeated.py film)
if do('drift'):
    (S, e) = pickle.load(open(ROOT + '/D3/intermediate/push_pictures.pkl', 'rb'))['chain']
    W, H = 1240, 560
    c = card(W, H)
    c.text(28, 48, 'Ten pushes in a row, calculated without a look', 34, INK, True)
    for j, k in enumerate((0, 4, 9)):
        x = 28 + j * 402
        c.rrect(x, 78, 380, 380, 12, fill=WHITE)
        u, v = S[k]
        mid = (u[:2] + v[:2]) / 2
        f = lambda p: (x + 190 + (p[0] - mid[0]) * 1750, 268 - (p[1] - mid[1]) * 1750)
        block(c, f, u, fill=INK)
        block(c, f, v, stroke=THINK, w=6)
        c.text(x, 500, f'after push {k + 1}', 32, INK, True)
        c.text(x, 538, f'{e[k]:.1f} cm apart', 32, ACT, True)
    c.text(1212, 48, 'black: true   violet: calculated', 30, GRY, False, 'r')
    save(c, 'topic8_drift')

# FIGURE D3_part2_topic8_blind.png   slide "Look after every push"
if do('blind'):
    g_, res = pickle.load(open(ROOT + '/D3/intermediate/push_pictures.pkl', 'rb'))['pair']
    W, H = 1240, 590
    c = card(W, H)
    allp = np.array([[0, 0]] + [q[0][:2] for r_ in res for q in r_[0]] + [g_[:2]])
    mid = (allp.max(0) + allp.min(0)) / 2
    for j, (t, col, (S, rec, ok, cm, deg)) in enumerate(zip(('Looks after every push', 'Looks only at the start'), (SENSE, ACT), res)):
        x = 28 + j * 604
        c.text(x, 48, t, 34, col, True)
        c.rrect(x, 70, 580, 420, 12, fill=WHITE)
        f = lambda p: (x + 290 + (p[0] - mid[0]) * 1750, 280 - (p[1] - mid[1]) * 1750)
        P = [np.zeros(3)] + [q[0] for q in S]
        for i, p in enumerate(P[:-1]):
            block(c, f, p, fill=(0.80, 0.84, 0.87), stroke=GRY, w=2)
        block(c, f, P[-1], fill=INK)
        block(c, f, g_, stroke=GRN, w=7)
        for i, p in enumerate(P):
            q = f(p[:2])
            c.circ(q[0], q[1], 17, fill=WHITE)
            c.text(q[0], q[1] + 10, str(i), 28, INK, True, 'c')
        if not ok:
            block(c, f, S[-1][1], stroke=THINK, w=5)
        c.text(x, 532, f'{len(S)} pushes, {cm:.1f} cm from the goal' if ok else f'stops after {len(S)} pushes: “at the goal”', 32, INK, True)
        c.text(x, 570, 'green: the goal, black: the end' if ok else f'violet: the calculated place. Error {cm:.1f} cm', 30, GRY)
    save(c, 'topic8_blind')

# FIGURE D3_part2_topic8_force.gif   slide "Right picture, wrong force" (D3_part2_pushing_repeated.py force)
if do('force'):
    F = pickle.load(open(ROOT + '/D3/intermediate/push_force_film.pkl', 'rb'))
    W, H = 1240, 700
    fr = []
    n = len(F['light'][0])
    pred = F['pred']
    show = lambda q, h: q if q > 0 else 0
    # the last picture stands still and shows the typical (median) force of the whole push
    for i in [*range(8, n), n]:
        c = Cv(W, H)
        for j, (k, t, sb) in enumerate((('light', 'Block of 0.2 kg', 'like the blocks of the training'), ('heavy', 'Block of 2 kg', 'looks the same'))):
            x = j * 626
            panel(c, x, 614, 640, t, sb)
            c.rrect(x + 24, 106, 330, 510, 12, fill=WHITE)
            s, fp, q = F[k][0][min(i, n - 1)]
            q = F[k][2] if i == n else q
            f = lambda p: (x + 160 + p[0] * 1750, 390 - p[1] * 1750)
            e = F[k][1]
            block(c, f, pred[0], stroke=THINK, w=5)
            block(c, f, s, fill=INK)
            c.circ(*f(fp), 14, fill=ACT) if 120 < f(fp)[1] < 600 else None
            # the scale of the force
            X, Y0, Y1 = x + 470, 610, 160
            fy = lambda v: Y0 - (Y0 - Y1) * v / 8
            c.rrect(X - 34, Y1, 68, Y0 - Y1, 8, fill=WHITE)
            c.rrect(X - 34, fy(max(q, 0.12)), 68, Y0 - fy(max(q, 0.12)), 6, fill=ACT)
            c.line([(X - 46, fy(pred[1])), (X + 46, fy(pred[1]))], THINK, 7)
            c.text(X + 56, fy(max(q, 0.12)) + (12 if k == 'heavy' else -20), f'{q:.1f} N', 36, ACT, True)
            c.text(X, 148, 'typical force' if i == n else 'force now', 30, GRY, False, 'c')
        c.text(24, 684, 'violet: calculated by the network before the push.   Black block and orange bar: measured.', 30, INK)
        fr.append(c.arr())
    end = fr[-1]
    gif([end] * 16 + fr, 'topic8_force', 12, 64)
    print(F['light'][2], F['heavy'][2], pred, n)

# FIGURE D3_part2_exercise_scenes.png   slide "Six tests are ready": one example of each test, seen from above
if do('scenes'):
    W, H = 1240, 640
    c = card(W, H)
    R_, O_ = (0.80, 0.20, 0.16), (0.93, 0.52, 0.14)
    U = {'red': (0.40, 0.09), 'blue': (0.40, -0.09)}
    Q = [
        ('standard', 'usual places', dict(U), 'red', 1, 0),
        ('moved', 'anywhere on the table', {'red': (0.28, -0.02), 'blue': (0.45, -0.15)}, 'red', 1, 0),
        ('word', 'you say “blue”', dict(U), 'blue', 1, 0),
        ('light', 'a dark evening', dict(U), 'red', 0.42, 0),
        ('stranger', 'one more block', {**U, 'orange': (0.29, 0.02)}, 'red', 1, 0),
        ('camera', 'camera turned by 10°', dict(U), 'red', 1, 10),
    ]
    for i, (nm, tx, B, word, li, turn) in enumerate(Q):
        x, y = 28 + (i % 3) * 402, 24 + (i // 3) * 304
        k = c.c
        k.save()
        k.rectangle(x, y, 380, 204)
        k.clip()
        c.rrect(x, y, 380, 204, 1, fill=tuple(0.60 * li for _ in range(3)))
        k.translate(x + 190, y + 102)
        k.rotate(math.radians(turn))  # like the picture of the camera in Webots: red is higher than blue
        c.rrect(-165, -84, 330, 168, 1, fill=tuple(v * li for v in (0.80, 0.80, 0.77)))
        for nmb, p in B.items():
            u, v = -p[1] * 780, -(p[0] - 0.36) * 640
            col = {'red': R_, 'blue': BLUE_, 'orange': O_}[nmb]
            c.rrect(u - 19, v - 19, 38, 38, 3, fill=tuple(q * li for q in col))
            if nmb == word:
                c.circ(u, v, 37, stroke=AMB, w=6)
        k.restore()
        c.text(x, y + 240, nm, 34, INK, True)
        c.text(x, y + 274, tx, 30, GRY)
    save(c, 'exercise_scenes')

# FIGURE D3_part2_slide44_topic9_arena.gif   slide "A fairer comparison: blind pairs": one invented example (D3_part2_numbers.py pairs)
if do('arena'):
    sys.argv = ['x', 'none']
    import D3_part2_numbers as nu

    names = 'KLMNPQ'
    r = np.random.default_rng(5)
    ks = [0, 2, 4, 6, 8, 10, 14, 18, 22, 26, 30, 36, 42, 50, 60, 70, 80, 90, 100, 120, 140, 160, 180, 200]
    M = np.zeros((6, 6))
    TH, k0 = [np.zeros(6)], 0
    for k in ks[1:]:
        for _ in range(k - k0):
            a, b = r.choice(6, 2, replace=False)
            w = a if r.random() < 1 / (1 + math.exp(nu.TRUE[b] - nu.TRUE[a])) else b
            M[w, a + b - w] += 1
        k0 = k
        TH.append(nu.strengths(M))
    cols = [SENSE, THINK, ACT, AMB, GRN, GRY]
    W, H = 1240, 640
    fr = []

    def draw(k, th, last=False):
        c = card(W, H)
        c.text(24, 48, f'{k} comparisons between two models', 34, INK, True)
        c.text(24, 88, 'six invented models; the bar shows the calculated strength', 29, GRY)
        od = np.argsort(-th, kind='stable')
        for j in range(6):
            y = 150 + 80 * float(np.where(od == j)[0][0])
            c.text(60, y + 14, names[j], 42, cols[j], True)
            c.rrect(120, y - 28, max(14, 400 + 170 * th[j]), 58, 10, fill=cols[j])
        if last:
            c.text(1216, 610, 'order that we had built in: K, L, M, N, P, Q', 30, INK, True, 'r')
        return c.arr()

    for i, k in enumerate(ks[1:], 1):
        fr += [draw(k, TH[i - 1] + (TH[i] - TH[i - 1]) * ease((u + 1) / 3)) for u in range(3)]
    gif([draw(ks[-1], TH[-1], True)] * 16 + fr, 'slide44_topic9_arena', 8, 48)
    print('order after', {k: ''.join(names[q] for q in np.argsort(-t, kind='stable')) for k, t in zip(ks, TH) if k in (10, 26, 50, 100, 200)})
