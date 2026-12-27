"""All animations of D0 (December 2026).

    .venv/bin/python D0/D0_animations_2d.py             all
    .venv/bin/python D0/D0_animations_2d.py way edge    only these

Everything that moves is calculated: with the program of the exercise (D0_world.py trains the same network) or with the two-knob rule of D0_numbers.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D0_draw import *  # noqa: E402,F403
from D0_numbers import CENTRES, X5, Y5, descend, fit, loss, sliding, soft  # noqa: E402
from D0_world import Nets, examples, tests, train  # noqa: E402

A_ = sys.argv[1:]
do = lambda n: not A_ or n in A_
glide = lambda k, n: ease(min(1, max(0, k / n)))


def net_after(cups, n, rounds):
    """the network of start 1 after some numbers of rounds: {round: Nets}"""
    import copy
    keep, i = {0: Nets([1], n)}, [0]

    def watch(nets, X, t):
        i[0] += 1
        if i[0] in rounds:
            keep[i[0]] = copy.deepcopy(nets)
    train(cups, n, rounds=max(rounds), seeds=[1], watch=watch)
    return keep


def answer(n, p):
    return float(160 + 100 * n.forward(np.asarray(p)[None, None])[1][0, 0])


# FIGURE D0_opening_learning.gif     slide "The whole lecture in one animation"
if do('learning'):
    W, H, fps = 1240, 620, 12
    plan = [(0, 230, 'blue'), (2, 90, 'red'), (5, 240, 'white'), (10, 100, 'black'), (20, 215, 'red'), (50, 120, 'white'), (100, 200, 'blue')]
    N = net_after('four colours', 8, [q[0] for q in plan])
    mm, x0, y = 2.65, 196, 396
    fr, at0 = [], 160
    for r, place, col in plan:
        p = K.picture_of(place, CUPS[col])
        a = answer(N[r], p)
        ok = abs(a - place) <= 10
        print(r, place, col, round(a), ok)
        for k in range(17):
            c = card(W, H)
            c.text(40, 520, 'before the training' if r == 0 else f'after {r} rounds', 42, THINK, True)
            table(c, x0, y, mm)
            cup(c, x0 + place * mm, y, mm, CUPS[col])
            row(c, x0, y + 30, 20 * mm, p)
            s = glide(k, 8)
            x = at0 + (a - at0) * s
            down = glide(k - 7, 5)
            done = k >= 12
            hand(c, x0 + x * mm, y, mm, (GRN if ok else ACT) if done else INK, up=66 - (56 if ok else 0) * down)
            if done:
                tick(c, 470, 507, 20, ok)
                c.text(504, 520, f'{abs(a - place):.0f} mm beside the middle: ' + ('it fits' if ok else 'it does not fit'), 40, GRN if ok else ACT, True)
            else:
                c.text(470, 520, 'the program answers, and the hand goes there', 36, GRY)
            c.text(40, 578, 'One round: every training picture once. The hand has 10 mm of room on each side.', 31, GRY)
            fr.append(c.arr())
        at0 = a
    gif(fr, 'opening_learning', fps, 96, hold_last=12)

# FIGURE D0_topic1_knobs.gif         slide "A rule with two knobs"
if do('knobs'):
    W, H, fps = 1240, 640, 12
    key = [(10, 100), (30, 100), (20, 100), (20, 200), (20, 160)]
    seq = []
    for (w0, b0), (w1, b1) in zip(key, key[1:]):
        seq += [(w0 + (w1 - w0) * glide(k, 18), b0 + (b1 - b0) * glide(k, 18), 0 if w0 != w1 else 1) for k in range(20)]
    fr = []
    for w, b, which in seq + [(20, 160, 2)] * 2:
        c = card(W, H)
        A = Axes(c, 100, 70, 720, 460, -6, 6, 0, 300)
        A.frame(range(-6, 7, 2), [0, 100, 200, 300], 'pixels to the right of the middle', 'place on the table (mm)')
        z = np.array([-6, 6])
        k_ = c.c
        k_.save()
        k_.rectangle(100, 60, 720, 480)
        k_.clip()
        A.line(z, w * z + b, THINK, 6)
        k_.restore()
        A.dots(X5, Y5, 11, GRN)
        for i, (nm, v, lo, hi, t) in enumerate((('knob w', w, 0, 40, 'mm per pixel'), ('knob b', b, 0, 320, 'mm in the middle'))):
            x, y = 922, 190 + i * 240
            on = which == i
            c.circ(x, y, 74, fill=WHITE, stroke=ACT if on else GRY, w=8)
            f = (v - lo) / (hi - lo)
            ang = np.radians(-225 + 270 * f)
            c.line([(x, y), (x + 56 * np.cos(ang), y + 56 * np.sin(ang))], ACT if on else INK, 10)
            for q in range(7):
                g = np.radians(-225 + 45 * q)
                c.line([(x + 84 * np.cos(g), y + 84 * np.sin(g)), (x + 94 * np.cos(g), y + 94 * np.sin(g))], GRY, 3)
            c.text(1030, y - 22, nm, 34, ACT if on else INK, True)
            c.text(1030, y + 22, f'{v:.0f}', 46, ACT if on else INK, True)
            c.text(1030, y + 58, t, 27, GRY)
        c.text(850, 588, 'average miss', 31, INK)
        m = np.abs(w * X5 + b - Y5).mean()
        c.text(1200, 590, f'{m:.0f} mm', 42, GRN if m < 10 else ACT, True, 'r')
        fr.append(c.arr())
    gif(fr, 'topic1_knobs', fps, 64, hold_last=16)

# FIGURE D0_topic3_way_down.gif      slide "Step after step down into the valley"
if do('way'):
    from matplotlib import pyplot as plt
    W, H, fps = 1240, 620, 10
    way = descend(10, 100, 0.04, 60)
    shown = [0, 0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 43, 46, 50, 55, 60, 60]
    ww, bb = np.meshgrid(np.linspace(6, 34, 250), np.linspace(85, 190, 200))
    L = sum((ww * a + bb - y) ** 2 for a, y in zip(X5, Y5)) / 5
    cs = plt.contour(ww, bb, L, [20, 100, 300, 700, 1300, 2100, 3100, 4300, 5700])
    fr = []
    for n in shown:
        c = card(W, H)
        A = Axes(c, 100, 70, 480, 440, 6, 34, 85, 190)
        c.rrect(A.x, A.y, A.w, A.h, 4, fill=WHITE)
        k_ = c.c
        k_.save()
        k_.rectangle(A.x, A.y, A.w, A.h)
        k_.clip()
        for i, segs in enumerate(cs.allsegs):
            for g in segs:
                if len(g) > 2:
                    c.line([A(*p) for p in g[::2]], mix(THINK, WHITE, .1 + .08 * i), 3)
        k_.restore()
        A.frame([10, 20, 30], [100, 130, 160, 190], 'knob w (mm per pixel)', 'knob b (mm)', grid=False)
        c.line([A(*p) for p in way[: n + 1]], ACT, 4) if n else None
        [c.circ(*A(*p), 6, fill=ACT) for p in way[: n + 1]]
        c.circ(*A(20, 160), 12, stroke=GRN, w=5)
        c.circ(*A(*way[n]), 12, fill=ACT, stroke=WHITE, w=3)
        B = Axes(c, 730, 70, 470, 440, -6, 6, 0, 300)
        B.frame([-6, -3, 0, 3, 6], [0, 100, 200, 300], 'pixels', 'mm')
        w, b = way[n]
        z = np.array([-6, 6])
        B.line(z, w * z + b, THINK, 6)
        B.dots(X5, Y5, 11, GRN)
        c.text(745, 116, f'step {n}', 40, INK, True)
        c.text(745, 160, f'loss {loss(w, b):,.0f}', 40, ACT if loss(w, b) > 100 else GRN, True)
        fr.append(c.arr())
    gif(fr, 'topic3_way_down', fps, 96, hold_last=14, hold_first=4)

# FIGURE D0_topic3_back.gif          slide "Go back through the network, layer by layer"
# One real step of a small network: 5 numbers in, 3 neurons with the bend, 1 answer. Everything that is drawn comes from this calculation.
def one_step():
    """Looks for start values with one silent neuron and well visible weights. Returns numbers, weights, outputs, slopes and the answer after one step"""
    for seed in range(100000):
        d = np.random.default_rng(seed)
        x, w, v = d.uniform(.3, 1, 5), d.uniform(-1.1, 1.1, (5, 3)), d.uniform(-1.3, 1.3, 3)
        u = x @ w
        h = np.maximum(0, u)
        if (h > 0).tolist() != [True, True, False] or not (v[0] > .7 and v[1] < -.6 and abs(v[2]) > .5) or np.abs(w).min() < .2 or h[:2].min() < .35 or h.max() > 1.2 or u[2] > -.3:
            continue
        c = -.3 - h @ v                                           # the bias of the answer makes the guess 130 mm = 160 - 0.3 x 100
        g = 2 * (h @ v + c - .6)                                  # right is 220 mm = 160 + 0.6 x 100
        back = g * v * (h > 0)
        dv, dw = g * h, np.outer(x, back)                         # the slopes of all weights
        rate = .04
        w2, v2, c2, b2 = w - rate * dw, v - rate * dv, c - rate * g, -rate * back
        after = 160 + 100 * (np.maximum(0, x @ w2 + b2) @ v2 + c2)
        e = 1e-6                                                  # check with a nudge
        n = w.copy()
        n[1, 0] += e
        assert abs(((np.maximum(0, x @ n) @ v + c - .6) ** 2 - (h @ v + c - .6) ** 2) / e - dw[1, 0]) < 1e-4
        print('back: seed', seed, 'outputs', h.round(2), 'weights to the answer', v.round(2), 'slope', round(float(g), 2), 'slopes of the neurons', back.round(2), 'after one step', round(float(after), 1), 'mm')
        return [w, v[:, None]], [-rate * dw, -rate * dv[:, None]], h, after


if do('back'):
    W, H, fps = 1240, 600, 12
    X = (170, 520, 850)
    Y = (np.linspace(120, 440, 5), np.linspace(150, 410, 3), np.array([280.0]))
    WW, CH, out, after = one_step()
    BIG = 4                                                       # the changes are too small to be seen, so they are drawn larger, and the picture says so

    def lines(c, d=0.0):
        for l in (0, 1):
            for i in range(len(Y[l])):
                for m in range(len(Y[l + 1])):
                    v = WW[l][i, m] + d * BIG * CH[l][i, m]
                    quiet = out[m if l == 0 else i] == 0          # a line to or from the silent neuron
                    c.line([(X[l], Y[l][i]), (X[l + 1], Y[l + 1][m])], PLUS if v > 0 else MINUS, 1.5 + 5 * min(1.6, abs(v)), .3 if quiet else .85)

    def nodes(c):
        for l, col in ((0, SENSE), (1, THINK), (2, ACT)):
            for i, y in enumerate(Y[l]):
                quiet = l == 1 and out[i] == 0
                c.circ(X[l], y, 26, fill=GRY if quiet else col, stroke=WHITE, w=4)
                if quiet:
                    c.text(X[l], y + 54, 'silent: gives 0', 28, GRY, al='c')
    fr = []
    for k in range(80):
        c = card(W, H)
        ph = min(2, k // 24)
        s = (k - 24 * ph) / 20
        lines(c, glide(k - 52, 12))
        nodes(c)
        c.text(900, 262, 'guess', 32, GRY)
        c.text(900, 306, '130 mm', 42, ACT if k >= 20 else LINE, True)
        c.rrect(1060, 234, 160, 100, 12, fill=GRN)
        c.text(1140, 272, 'right', 31, WHITE, al='c')
        c.text(1140, 314, '220 mm', 37, WHITE, True, 'c')
        c.text(40, 60, ('1  Forwards: calculate the guess', '2  Backwards: hand a slope back, layer by layer', '3  Change every weight a little against its slope')[ph], 38, (SENSE, GRN, INK)[ph], True)
        if ph < 2 and s <= 1:
            u = s if ph == 0 else 1 - s
            l = 0 if u < .5 else 1
            v = (u - .5 * l) * 2
            for i, a in enumerate(Y[l]):
                for m, b in enumerate(Y[l + 1]):
                    if out[i if l else m] == 0 and (l or ph):     # nothing goes out of the silent neuron, and nothing goes back through it
                        continue
                    c.circ(X[l] + (X[l + 1] - X[l]) * v, a + (b - a) * v, 9, fill=SENSE if ph == 0 else GRN, stroke=WHITE, w=2)
        c.text(170, 510, 'numbers in', 31, SENSE, True, 'c')
        c.text(520, 510, 'neurons', 31, THINK, True, 'c')
        c.text(850, 510, 'answer', 31, ACT, True, 'c')
        if k < 66:
            c.text(620, 568, 'This happens once for every step.' if ph < 2 else f'The changes are drawn {BIG} times larger than they are.', 32, GRY, al='c')
        else:
            c.text(620, 568, f'With the new weights the guess is {after:.0f} mm. The next step can begin.', 32, INK, True, 'c')
        fr.append(c.arr())
    gif(fr, 'topic3_back', fps, 96, hold_first=6)
    cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../book/fig/D0/topic3_back.png'), fr[38][..., ::-1])      # the still picture for the book

# FIGURE D0_topic4_edge.gif          slide "A small neuron that looks for an edge"
if do('edge'):
    W, H, fps = 1240, 620, 8
    p = np.array(K.picture_of(200, CUPS['red']))
    r = p[:16]
    s, x0 = 70, 60
    out = [max(0, r[i + 1] - r[i] - .1) for i in range(15)]
    print('outputs', np.round(out, 2))
    fr = []
    for k in [i for i in range(15) for _ in range(3 if i in (8, 7, 11, 12) else 2)] + [15] * 2:
        c = card(W, H)
        c.text(x0, 50, 'red values of the 16 pixels', 32, INK, True)
        for i in range(16):
            c.rrect(x0 + i * s + 3, 70, s - 6, 64, 5, fill=mix(WHITE, (0.80, 0.16, 0.14), .15 + .7 * r[i]))
            c.text(x0 + i * s + s / 2, 114, f'{r[i]:.2f}'.lstrip('0'), 30, INK, al='c')
        if k < 15:
            c.rrect(x0 + k * s - 2, 62, 2 * s + 4, 80, 8, stroke=THINK, lw=6)
            for q, w in ((0, -1), (1, 1)):
                x = x0 + (k + q) * s + s / 2
                c.rrect(x - 32, 160, 64, 50, 8, fill=PLUS if w > 0 else MINUS)
                c.text(x, 196, ('×' + num(w)), 32, WHITE, True, 'c')
            v = r[k + 1] - r[k]
            c.text(620, 278, f'{r[k + 1]:.2f} − {r[k]:.2f} − 0.10 = {num(v - .1, 2)}', 38, INK, True, 'c')
            c.text(620, 324, 'below zero: the bend makes it 0' if v - .1 < 0 else 'above zero: it stays', 34, GRY if v - .1 < 0 else ACT, al='c')
        else:
            c.text(620, 278, 'weights −1 and +1, bias −0.1', 38, THINK, True, 'c')
            c.text(620, 324, 'It answers only where red begins: at the left edge of the cup.', 34, ACT, al='c')
        c.text(x0, 390, 'output at each place', 32, ACT, True)
        for i in range(min(k + 1, 15)):
            h = out[i] / .25 * 110
            c.rrect(x0 + (i + .5) * s + 8, 530 - max(h, 4), s - 16, max(h, 4), 4, fill=ACT)
            c.text(x0 + (i + 1) * s, 570, f'{out[i]:.2f}' if out[i] > 0 else '0', 29, ACT if out[i] > 0 else GRY, out[i] > 0, 'c')
        fr.append(c.arr())
    gif(fr, 'topic4_edge', fps, 64, hold_last=14)

# FIGURE D0_topic5_weights.gif       slide "Training turns 48 numbers into a ruler"
if do('weights'):
    import copy
    W, H, fps = 1240, 660, 8
    seen = [0, 5, 10, 20, 40, 80, 120, 200, 300, 400, 800, 1200, 2000, 4000, 8000, 16000, 40000]    # pictures, 400 = one round
    X, t = examples('red', 400, 1)
    nets, N, done, order, o = Nets([1], 0), {0: None}, 0, np.zeros(0, int), list(range(400))
    N[0] = copy.deepcopy(nets)
    for n in seen[1:]:
        while len(order) < n:
            nets.dice[0].shuffle(o)                              # the same order as in the exercise
            order = np.concatenate([order, o])
        q = order[done:n]
        nets.round(X[None, q], t[None, q], 0.01, None, order=np.arange(len(q))[None])
        N[n], done = copy.deepcopy(nets), n
    p = K.picture_of(230, CUPS['red'])
    T = tests('red')['same kind']                       # the test pictures of the exercise
    s = 62
    x0, y, mm = 190, 236, 62 / 20
    fr = []
    ans = [answer(N[n], p) for n in seen]
    for i, n in enumerate(seen):
        a1, a0 = ans[i], ans[max(0, i - 1)]
        for k in range(5):
            c = card(W, H)
            a = a0 + (a1 - a0) * glide(k + 1, 3)
            ok = abs(a - 230) <= 10
            table(c, x0, y, mm)
            m_ = 2.0                                          # heights are drawn smaller than widths, so that everything fits
            cup(c, x0 + 230 * mm, y, mm, CUPS['red'], mh=m_)
            hand(c, x0 + a * mm, y, mm, GRN if ok else ACT, up=-14 if ok else 0, mh=m_)
            row(c, x0, y + 18, s, p, h=40)
            c.text(40, 60, f'{n:,} pictures' if n < 400 else ('1 round' if n == 400 else f'{n // 400} rounds'), 44, THINK, True)
            m = N[n].miss(*T)[0]
            c.text(40, 108, f'average miss {m:.0f} mm', 34, GRN if m < 10 else ACT, True)
            w = N[n].v[0].reshape(3, 16) * 100
            for j, (nm, col) in enumerate((('red', (0.80, 0.16, 0.14)), ('green', (0.10, 0.48, 0.25)), ('blue', (0.13, 0.32, 0.78)))):
                yy = 380 + j * 70
                c.text(40, yy + 42, nm, 33, col, True)
                weights(c, x0, yy, s, w[j], 42, h=64)
            c.text(x0, 360, '48 weights', 32, INK, True)
            c.rrect(560, 335, 28, 28, 4, fill=PLUS)
            c.text(598, 360, 'plus: further right', 31, PLUS, True)
            c.rrect(880, 335, 28, 28, 4, fill=MINUS)
            c.text(918, 360, 'minus: further left', 31, MINUS, True)
            c.text(620, 634, 'strong colour: large weight. At the start all 48 weights are 0.', 31, GRY, al='c')
            fr.append(c.arr())
    print([(n, round(a), round(float(N[n].miss(*T)[0]), 1)) for n, a in zip(seen, ans)])
    gif(fr, 'topic5_weights', fps, 96, hold_last=10)

# FIGURE D0_topic5_filter.gif        slide "One small filter for all places"
if do('filter'):
    W, H, fps = 1240, 640, 8
    X, t = examples('four colours', 400, 1)
    d = np.random.default_rng(1)
    P = {'f': d.normal(0, .5, (4, 9)), 'b': np.zeros(4), 'o': d.normal(0, 1, 4)}
    P = fit(sliding, P, X, (t - 160) / 100, 2500, 0.02, 16, 1)
    p = np.array(K.picture_of(210, CUPS['blue']))
    Z = np.pad(p.reshape(1, 3, 16) - .45, ((0, 0), (0, 0), (1, 1)), mode='edge')
    Nn = np.stack([Z[:, :, i:i + 3] for i in range(16)], 1).reshape(1, 16, 9)
    s_ = (np.maximum(0, Nn @ P['f'].T + P['b']) @ P['o'])[0]
    w = soft(s_)
    a = float(w @ CENTRES * 100 + 160)
    sc = s_ - s_.min()
    print('scores', np.round(sc, 1), 'weights', np.round(w, 2), 'answer', a)
    s, x0 = 66, 92
    fr = []
    for k in [i for i in range(16) for _ in range(3)] + [16] * 4:
        c = card(W, H)
        c.text(x0, 50, 'the row of pixels', 32, SENSE, True)
        row(c, x0, 66, s, p, h=62)
        if k < 16:
            lo, hi = max(0, k - 1), min(16, k + 2)
            c.rrect(x0 + lo * s - 3, 58, (hi - lo) * s + 6, 78, 9, stroke=THINK, lw=7)
            xm = x0 + k * s + s / 2
            c.arrow(xm, 144, xm, 196, THINK, 6, 18)
            c.rrect(min(max(xm - 165, 30), W - 360), 204, 330, 58, 10, fill=THINK)
            c.text(min(max(xm, 195), W - 195), 243, 'the same 44 numbers', 32, WHITE, True, 'c')
        else:
            c.text(620, 222, f'best places: around {a:.0f} mm', 40, GRN, True, 'c')
            c.text(620, 266, 'the cup stands at 210 mm', 32, GRY, al='c')
        c.text(x0, 330, 'score of each place: “is this the cup?”', 32, ACT, True)
        for i in range(min(k + 1, 16)):
            h = sc[i] / sc.max() * 180
            c.rrect(x0 + i * s + 8, 545 - max(h, 4), s - 16, max(h, 4), 4, fill=ACT if k < 16 or w[i] > .02 else mix(ACT, WHITE, .6))
        for v in range(0, 321, 80):
            c.text(x0 + v / 20 * s, 588, f'{v}' + (' mm' if v == 320 else ''), 29, GRY, al='c')
        fr.append(c.arr())
    gif(fr, 'topic5_filter', fps, 96, hold_last=14)
