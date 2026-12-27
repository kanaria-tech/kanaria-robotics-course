import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
R4 = ROOT + '/D4/'


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


ROOM = lambda: cv2.imread(R4 + 'intermediate/room.png')[..., ::-1].copy()  # one view of the room of C3, kept from the first version of this lecture


if do('det'):  # needs the venv python. Every stage of the slide comes from this one run of the network: run 'det stages' together
    from D4_part1_detector_quantisation import *

    net = Net(M + 'yolox_tiny.onnx')
    im = ROOM()
    out = []
    for s in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12):
        b = cv2.GaussianBlur(im, (0, 0), s) if s else im
        D = net(b, 0.3)
        out.append((s, D))
        print(s, [(d[0], round(d[1], 2)) for d in D])
    x, r = pre(im, 416)
    o = net.n.run(None, {'images': x})[0][0]
    S_ = 416
    raw = []
    G = []
    St = []
    for st in (8, 16, 32):
        n = S_ // st
        yy, xx = np.mgrid[0:n, 0:n]
        G.append(np.stack([xx.ravel(), yy.ravel()], 1))
        St.append(np.full((n * n, 1), st))
    G, St = np.concatenate(G), np.concatenate(St)
    sc = o[:, 4:5] * o[:, 5:]
    p = sc.max(1)
    k = sc.argmax(1)
    q = p > 0.10
    c = (o[q, :2] + G[q]) * St[q] / r
    wh = np.exp(o[q, 2:4]) * St[q] / r
    raw = np.concatenate([c - wh / 2, c + wh / 2], 1).tolist()
    print('raw boxes', len(raw), 'of', len(o))
    json.dump(dict(blur=out, raw=raw), open(R4 + 'D4_part2_detections.json', 'w'))


def boxes(im, D, w=4, lab=True, cols=None):
    c = from_arr(im)
    for d in D:
        n, p, b = d if len(d) == 3 else ('', 0, d)
        col = (cols or {}).get(n, ACT)
        c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=col, lw=w)
        if lab and n:
            n_ = {'dining table': 'table', 'potted plant': 'plant'}.get(n, n)
            t = f'{n_} {100*p:.0f}'
            tw = len(t) * 12 + 14
            x, y = (b[0], min(im.shape[0] - 28, b[3])) if n == 'chair' else (b[2] - tw, b[1] - 28) if n == 'dining table' else (b[0], b[1] - 28)
            c.rrect(x, y, tw, 28, 4, fill=col)
            c.text(x + 7, y + 21, t, 25, WHITE, True)
    return c.arr()


# FIGURE D4_part2_slide10_topic3_st1.jpg
#        D4, part 2, slides "One byte instead of a picture" (D4.3) and "The way of one picture: five stages" (D4.5)
# FIGURE D4_part2_slide13_topic5_st2.jpg
#        D4, part 2, slide "The way of one picture: five stages" | topic D4.5
# FIGURE D4_part2_slide13_topic5_st3.jpg
#        D4, part 2, slide "The way of one picture: five stages" | topic D4.5
# FIGURE D4_part2_slide03_opening_st4.jpg
#        D4, part 2, slides "Our waiter robot gets eyes" and "The way of one picture: five stages"
# FIGURE D4_part2_slide10_topic3_pr2.jpg
#        D4, part 2, slide "One byte instead of a picture" | topic D4.3
# FIGURE D4_part2_slide10_topic3_pr3.jpg
#        D4, part 2, slide "One byte instead of a picture" | topic D4.3
#        only this one: python3 D4/D4_part2_animations_detection_binary_and_spiking.py stages
if do('stages'):
    J = json.load(open(R4 + 'D4_part2_detections.json'))
    im = ROOM()
    D = J['blur'][0][1]
    a = [im]
    from D4_part1_detector_quantisation import pre

    lb = pre(im, 416)[0][0].transpose(1, 2, 0)[..., ::-1].astype(np.uint8)  # exactly the picture that the network gets
    a += [lb, boxes(im, J['raw'], 2, False), boxes(im, D, 5)]
    for k, x in enumerate(a):
        cv2.imwrite(AS + full_name(f'd4_st{k+1}.jpg'), x[..., ::-1], [1, 90])
    enc = lambda x, q=85: len(cv2.imencode('.jpg', x[..., ::-1], [1, q])[1])
    bl = cv2.GaussianBlur(im, (0, 0), 9)
    print('raw', im.size, 'jpeg', enc(im), 'blurred', enc(bl), 'boxes', len(D) * 24, [(d[0], round(d[1], 2)) for d in D])
    cv2.imwrite(AS + 'D4_part2_slide10_topic3_pr2.jpg', bl[..., ::-1], [1, 90])
    bx = np.full_like(im, (241, 244, 246))
    cv2.imwrite(AS + 'D4_part2_slide10_topic3_pr3.jpg', boxes(bx, D, 6)[..., ::-1], [1, 92])

# FIGURE D4_part2_slide31_topic7_xnor.gif
#        D4, part 2, slide "A weight with one bit: only plus or minus" | topic D4.7
#        only this one: python3 D4/D4_part2_animations_detection_binary_and_spiking.py xnor
if do('xnor'):
    W, H = 1240, 760
    x = [1, -1, -1, 1, 1, -1, 1, 1]
    w = [1, 1, -1, -1, 1, -1, 1, -1]
    fr = []
    pr = [a * b for a, b in zip(x, w)]
    xo = [int((a > 0) != (b > 0)) for a, b in zip(x, w)]
    print('sum', sum(pr), 'xor', sum(xo), 8 - 2 * sum(xo))
    X = lambda i: 330 + i * 82

    def cell(c, i, y, t, col, fg=WHITE, a=1):
        c.rrect(X(i), y, 72, 58, 9, fill=col, a=a)
        c.text(X(i) + 36, y + 42, t, 38, fg, True, 'c', a)

    for f in range(76):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 370, 18, fill=LT)
        c.rrect(1, 390, W - 2, 369, 18, fill=LT)
        n1 = min(8, max(0, (f - 4) // 2))
        n2 = min(8, max(0, (f - 38) // 2))
        on = f >= 30
        c.text(24, 48, 'With numbers: 8 multiplications, 7 additions', 34, INK, True)
        c.text(24, 438, 'With bits: one XOR, one count', 34, INK, True) if on else None
        for nm, v, y in (('inputs', x, 74), ('weights', w, 144)):
            c.text(24, y + 42, nm, 34, GRY, True)
            [cell(c, i, y, '+1' if q > 0 else '−1', SENSE if q > 0 else GRY) for i, q in enumerate(v)]
        c.line([(X(0), 216), (X(7) + 72, 216)], INK, 3)
        c.text(24, 268, 'products', 34, GRY, True)
        [cell(c, i, 226, '+1' if pr[i] > 0 else '−1', GRN if pr[i] > 0 else ACT) for i in range(n1)]
        if n1:
            c.text(24, 344, 'sum', 34, GRY, True)
            c.text(X(0), 346, mi(f'{sum(pr[:n1]):+d}'), 50, INK, True)
        if on:
            for nm, v, y in (('inputs', x, 460), ('weights', w, 526)):
                c.text(24, y + 42, nm, 34, GRY, True)
                [cell(c, i, y, '1' if q > 0 else '0', SENSE if q > 0 else GRY) for i, q in enumerate(v)]
            c.text(24, 634, 'different?', 34, GRY, True)
            c.line([(X(0), 594), (X(7) + 72, 594)], INK, 3)
            [cell(c, i, 602, str(xo[i]), ACT if xo[i] else LINE, WHITE if xo[i] else INK) for i in range(8)] if f >= 38 else None
            if f >= 48:
                c.text(24, 718, 'count the ones: 3', 38, ACT, True)
            if f >= 56:
                c.text(450, 718, '8 − 2 × 3 = 2', 44, INK, True)
                c.text(760, 718, 'the same result', 38, GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide31_topic7_xnor.gif', 9, 64, dither='none', hold_last=30)
# ---- training with the sign function: hidden real numbers, real run

# FIGURE D4_part2_slide34_topic7_ste.gif
#        D4, part 2, slide "How do you train a switch?" | Go deeper D4.G21
#        only this one: python3 D4/D4_part2_animations_detection_binary_and_spiking.py ste
if do('ste'):
    from D4_part2_sign_reader_training import MLP, sgn
    from sklearn.datasets import load_digits

    d = load_digits()
    X = (d.data / 8 - 1).astype(np.float32)
    Y = d.target
    r = np.random.default_rng(1)
    m = MLP([64, 64, 64, 10], 'binary', 3)
    L = []
    ac = []
    idx = [(r.integers(64), r.integers(64)) for _ in range(26)]
    N = 360
    tr = slice(0, 1197)
    for k in range(N):
        j = r.integers(0, 1197, 64)
        m.step(X[j], Y[j], 5e-3 * (0.5 + 0.5 * math.cos(math.pi * k / N)) + 2e-4)
        L.append([m.W[1][a, b] for a, b in idx])
        ac.append(m.acc(X[1197:], Y[1197:]) if k % 6 == 5 else (ac[-1] if ac else 0))
    L = np.array(L)
    print('accuracy', ac[-1], 'flips', m.flips[0], m.flips[60], m.flips[-1], 'of', sum(w.size for w in m.W))
    np.save('/tmp/robotics/D4/ste.npy', L)
    W, H = 1240, 700
    fr = []
    big = np.abs(L).max() * 1.05
    Yv = lambda v: 360 - v / big * 270
    Xk = lambda k: 70 + k / N * 760
    for k in range(4, N + 1, 4):
        c = Cv(W, H)
        c.rrect(1, 1, 870, H - 2, 18, fill=LT)
        c.rrect(891, 1, 348, H - 2, 18, fill=LT)
        c.text(24, 46, 'Hidden numbers of 26 weights while learning', 34, INK, True)
        k_ = c.c
        k_.rectangle(70, Yv(big), 760, Yv(0) - Yv(big))
        c.col(mix(LT, SENSE, 0.13))
        k_.fill()
        k_.rectangle(70, Yv(0), 760, Yv(-big) - Yv(0))
        c.col(mix(LT, ACT, 0.13))
        k_.fill()
        c.line([(70, 360), (830, 360)], INK, 3)
        c.text(84, 120, 'counts as +1', 30, SENSE, True)
        c.text(84, 622, 'counts as −1', 30, ACT, True)
        nf = 0
        for q in range(L.shape[1]):
            v = L[:k, q]
            s = np.sign(v)
            fl = np.where(s[1:] != s[:-1])[0]
            nf += len(fl)
            c.line([(Xk(i), Yv(v[i])) for i in range(0, k, 2)], SENSE if v[-1] > 0 else ACT, 2.6, 0.75)
            [c.circ(Xk(i + 1), 360, 5, fill=INK) for i in fl]
        c.text(450, 684, 'steps of training', 28, GRY, al='c')
        c.text(915, 60, 'step', 30, GRY)
        c.text(915, 122, f'{k}', 62, INK, True)
        c.text(915, 210, 'all weights that', 30, GRY)
        c.text(915, 244, 'changed their sign', 30, GRY)
        c.text(915, 278, 'in this step', 30, GRY)
        c.text(915, 346, f'{int(np.mean(m.flips[max(0,k-4):k])):,}', 62, ACT, True)
        c.text(915, 384, f'of {sum(w.size for w in m.W):,}', 30, GRY)
        c.text(915, 480, 'correct digits', 30, GRY)
        c.text(915, 546, f'{100*ac[min(k,N)-1]:.0f}%', 62, GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide34_topic7_ste.gif', 10, 80, dither='none', hold_last=24)
# ---- leaky integrate and fire

# FIGURE D4_part2_slide39_topic7_lif.gif
#        D4, part 2, slide "A neuron that speaks only when something happens" | topic D4.7
#        only this one: python3 D4/D4_part2_animations_detection_binary_and_spiking.py lif
if do('lif'):
    W, H = 1240, 700
    dt = 0.5
    T = 400
    tau = 20.0
    n = int(T / dt)
    I = np.zeros(n)
    t = np.arange(n) * dt
    I[(t >= 40) & (t < 150)] = 1.35
    I[(t >= 150) & (t < 250)] = 0.8
    I[(t >= 250) & (t < 330)] = 2.6
    v = 0
    V = []
    S_ = []
    for k in range(n):
        v += dt / tau * (-v + I[k])
        f = v >= 1
        S_.append(f)
        V.append(1.35 if f else v)
        v = 0.0 if f else v
    S_ = np.array(S_)
    print('spikes', S_.sum(), [int(S_[(t >= a) & (t < b)].sum()) for a, b in ((40, 150), (150, 250), (250, 330))])
    X = lambda q: 70 + q / T * 1130
    fr = []
    for k in range(8, n + 1, 8):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(30, 50, 'input', 34, SENSE, True)
        c.text(30, 250, 'voltage inside', 34, THINK, True)
        c.text(30, 570, 'output: spikes', 34, ACT, True)
        c.line([(X(0), 180), (X(T), 180)], LINE, 3)
        c.line([(X(0), 500), (X(T), 500)], LINE, 3)
        c.line([(X(0), 660), (X(T), 660)], LINE, 3)
        yv = lambda q: 500 - q * 170
        c.line([(X(0), yv(1)), (X(T), yv(1))], INK, 3, 0.8, [8, 8])
        c.text(1205, yv(1) - 14, 'threshold', 29, INK, al='r')
        c.line([(X(t[i]), 180 - I[i] * 42) for i in range(k)], SENSE, 6)
        c.line([(X(t[i]), yv(min(V[i], 1.3))) for i in range(k)], THINK, 5)
        [c.line([(X(t[i]), 600), (X(t[i]), 660)], ACT, 7) for i in range(k) if S_[i]]
        c.text(1205, 50, f'{int(S_[:k].sum())} spikes in {t[k-1]+dt:.0f} ms', 36, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide39_topic7_lif.gif', 14, 64, dither='none', hold_last=26)
# ---- cellular automata

# FIGURE D4_part2_slide38_topic7_ca.gif
#        D4, part 2, slide "Another machine made of bits" | Go deeper D4.G24
#        only this one: python3 D4/D4_part2_animations_detection_binary_and_spiking.py ca
if do('ca'):
    n = 119
    R_ = 56
    nx = {30: lambda l, c_, r: l ^ (c_ | r), 110: lambda l, c_, r: (c_ | r) & ~(l & c_ & r) & 1, 90: lambda l, c_, r: l ^ r}
    for ru, f in nx.items():
        assert all(((ru >> (4 * l + 2 * c_ + r)) & 1) == (f(l, c_, r) & 1) for l in (0, 1) for c_ in (0, 1) for r in (0, 1)), ru

    def run(ru, x):
        o = [x]
        for _ in range(R_ - 1):
            x = nx[ru](np.roll(x, 1), x, np.roll(x, -1))
            o.append(x)
        return np.array(o)

    s = np.zeros(n, int)
    s[n // 2] = 1
    e = np.zeros(n, int)
    e[-2] = 1
    A, B = run(30, s), run(110, e)
    W, H = 1240, 720
    fr = []
    q = 5.05
    for k in range(1, R_ + 1):
        c = Cv(W, H)
        for j, (Z, nm, fo) in enumerate(((A, 'Rule 30', 'new = left XOR (middle OR right)'), (B, 'Rule 110', 'new = (middle OR right) AND NOT all three'))):
            x0 = j * 630
            c.rrect(x0 + 1, 1, 608, H - 2, 18, fill=LT)
            c.text(x0 + 20, 48, nm, 38, THINK if j else ACT, True)
            c.text(x0 + 20, 88, fo, 27, INK)
            k_ = c.c
            c.col(THINK if j else ACT)
            for i in range(k):
                for a in np.where(Z[i])[0]:
                    k_.rectangle(x0 + 5 + a * q, 110 + i * 10.4, q - 0.4, 9.8)
            k_.fill()
            c.line([(x0 + 5, 110 + k * 10.4), (x0 + 5 + n * q, 110 + k * 10.4)], INK, 2, 0.5)
        fr.append(c.arr())
    # linearly separable rules
    import itertools

    w_ = set()
    for a in itertools.product(range(-3, 4), repeat=3):
        for th in np.arange(-7.5, 8):
            w_.add(tuple(int(a[0] * l + a[1] * m_ + a[2] * r_ > th) for l in (0, 1) for m_ in (0, 1) for r_ in (0, 1)))
    tup = lambda ru: tuple((ru >> i) & 1 for i in range(8))
    print('threshold rules', len(w_), {r_: tup(r_) in w_ for r_ in (30, 90, 110, 232, 254)})
    write_gif(fr, GIF + 'D4_part2_slide38_topic7_ca.gif', 9, 32, dither='none', hold_last=26)
