import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
J2 = json.load(open((ROOT + '/D4/D4_shared_small_network_experiments.json'))) if (json := __import__('json')) else 0


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


# ---- two seconds on one robot, in slow motion

# FIGURE D4_part1_opening_two_seconds.gif
#        D4, part 1, slide "What happens while the robot says one sentence" | Opening
#        only this one: python3 D4/D4_part1_animations_2d.py two
if do('two'):
    W, H = 1240, 760
    N = 120
    fr = []
    L = [
        ('Motor current', 20000, ACT, 'microcontroller, 20,000 × per second'),
        ('Balance', 100, AMB, 'small computer, 100 × per second'),
        ('Camera', 30, SENSE, 'graphics chip, 30 pictures per second'),
        ('Language', 0.5, THINK, 'graphics chip or cloud, one sentence in 2 seconds'),
    ]
    for f in range(N + 1):
        t = 2 * f / N
        c = Cv(W, H)
        for i, (n, hz, col, sub) in enumerate(L):
            y = 14 + i * 186
            c.rrect(1, y, W - 2, 170, 18, fill=LT)
            c.text(28, y + 48, n, 38, col, True)
            c.text(28, y + 86, sub, 28, GRY)
            k = int(t * hz + 1e-6)
            c.text(W - 30, y + 62, f'{k:,}', 62, INK, True, 'r')
            c.text(W - 30, y + 92, 'done' if hz != 0.5 or k else 'thinking', 28, GRY, al='r')
            x0, x1 = 28, W - 30
            yy = y + 128
            ph = (t * hz) % 1
            if hz > 1000:
                for j in range(150):
                    bar(c, x0 + (x1 - x0) * j / 150, yy - 14, 3.4, 28, col, 0.35 + 0.65 * ((j * 7 + f * 31) % 11) / 11)
            elif hz > 50:
                for j in range(100):
                    on = j <= 100 * t / 2
                    bar(c, x0 + (x1 - x0) * j / 100, yy - 14, 5, 28, col, 1 if on else 0.18)
            elif hz > 1:
                for j in range(60):
                    on = j < k
                    bar(c, x0 + (x1 - x0) * j / 60, yy - 14, 12, 28, col, 1 if on else 0.18)
            else:
                c.rrect(x0, yy - 14, x1 - x0, 28, 14, fill=mix(LT, col, 0.18))
                c.rrect(x0, yy - 14, max(28, (x1 - x0) * t / 2), 28, 14, fill=col)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_opening_two_seconds.gif', 15, 80, dither='none', hold_last=30)
# ---- one matrix product on three machines, exact cycle counts of the model

# FIGURE D4_part1_topic1_grid.gif
#        D4, part 1, slide "Why a graphics chip is good at networks" | topic D4.1 Computers on a robot
#        only this one: python3 D4/D4_part1_animations_2d.py array
if do('array'):
    W, H = 1240, 620
    n = 8
    fr = []
    tot = n**3
    # CPU: 8 products per cycle; systolic array n x n: cell (i,j) works at cycles i+j .. i+j+n-1
    TS = 3 * n - 2
    TC = tot // 8

    def cells(c, x, y, s, val, act, col):
        for i in range(n):
            for j in range(n):
                v = val[i][j] / n
                c.rrect(x + j * s, y + i * s, s - 5, s - 5, 6, fill=mix(WHITE, col, 0.12 + 0.62 * v))
                (c.rrect(x + j * s, y + i * s, s - 5, s - 5, 6, stroke=INK, lw=4) if act[i][j] else None)

    for t in range(TC + 1):
        c = Cv(W, H)
        panel(c, 0, 610, H, 'Processor', '8 products per step', ACT)
        panel(c, 630, 610, H, 'Grid of 64 small units', 'numbers flow from neighbour to neighbour', THINK)
        d = min(t * 8, tot)
        v = [[0] * n for _ in range(n)]
        a = [[0] * n for _ in range(n)]
        for q in range(d // n):
            v[q // n][q % n] = n
        if t < TC:
            a[t // n][t % n] = 1
        cells(c, 120, 124, 46, v, a, ACT)
        v = [[min(n, max(0, t - i - j)) for j in range(n)] for i in range(n)]
        a = [[0 <= t - i - j < n for j in range(n)] for i in range(n)]
        cells(c, 750, 124, 46, v, a, THINK)
        for x, T_, dn in ((24, min(t, TC), d), (654, min(t, TS), sum(map(sum, v)))):
            c.text(x, 540, f'step {T_}', 44, INK, True)
            c.text(x, 586, f'{dn} of {tot} products', 32, GRY)
        if t >= TS:
            c.text(1210, 540, 'finished', 40, GRN, True, 'r')
        if t >= TC:
            c.text(580, 540, 'finished', 40, GRN, True, 'r')
        fr += [c.arr()] * (2 if t < TS + 2 else 1)
    print('cycles', TC, TS)
    write_gif(fr, GIF + 'D4_part1_topic1_grid.gif', 10, 64, dither='none', hold_last=22)
if do('weights'):
    import onnx
# ---- the weights of a real layer jump onto a ruler

# FIGURE D4_part1_topic2_ruler.gif
#        D4, part 1, slide "Quantisation: a ruler with few marks" | topic D4.2 Making a model fit
#        only this one: python3 D4/D4_part1_animations_2d.py snap
if do('snap'):
    w = np.load((ROOT + '/D4/intermediate/tiny_w.npy'))
    big = abs(w).max()
    r = np.random.default_rng(0)
    W, H = 1240, 700
    fr = []
    bins = np.linspace(-big, big, 176)
    h0 = np.histogram(w, bins)[0]
    print(len(w), big)
    P = []

    def hist(v):
        return np.histogram(v, bins)[0]

    st = [(32, 0)] + [(b, 2 ** (b - 1) - 1) for b in (8, 6, 5, 4, 3, 2)]
    prev = w
    X = lambda v: 70 + (v / big + 1) * 550
    for b, L in st:
        tgt = w if b == 32 else np.clip(np.round(w / (big / L)), -L, L) * big / L
        e = np.sqrt(np.mean((tgt - w) ** 2)) / np.sqrt(np.mean(w**2)) * 100
        P.append((b, 2 * L + 1, e))
        for u in ([1] * 14 if b == 32 else [ease(k / 9) for k in range(1, 10)] + [1] * 13):
            v = prev + (tgt - prev) * u
            c = Cv(W, H)
            hh = hist(v)
            m = max(hh.max(), 1)
            sc = 430 / m
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            if b <= 6:
                [c.line([(X(j * big / L), 585), (X(j * big / L), 598)], INK, 3) for j in range(-L, L + 1)]
            for i, q in enumerate(hh):
                if q:
                    x = X((bins[i] + bins[i + 1]) / 2)
                    hh_ = min(q * sc, 430)
                    bar(c, x - 2.6, 580 - hh_, 5.4, hh_, THINK)
            c.line([(60, 582), (1180, 582)], INK, 3)
            c.text(X(-big), 634, mi(f'{-big:.2f}'), 30, GRY, al='c')
            c.text(X(0), 634, '0', 30, GRY, al='c')
            c.text(X(big), 634, f'{big:.2f}', 30, GRY, al='c')
            c.text(620, 676, 'value of the weight', 29, GRY, al='c')
            c.text(30, 62, f'{b} bits', 58, INK, True)
            c.text(30, 104, 'as trained' if b == 32 else f'{2*L+1} marks on the ruler', 32, GRY)
            c.text(1205, 62, '0%' if b == 32 else (f'{e:.1f}%' if e < 10 else f'{e:.0f}%'), 58, ACT if e > 15 else INK, True, 'r')
            c.text(1205, 104, 'typical error', 32, GRY, al='r')
            fr.append(c.arr())
        prev = tgt
    print(P)
    fr = fr[74:] + fr[:74]
    write_gif(fr, GIF + 'D4_part1_topic2_ruler.gif', 13, 64, dither='none')
# ---- range of the activations: cut off against rounding

# FIGURE D4_part1_topic2_calibration.gif
#        D4, part 1, slide "How long should the ruler be?" | topic D4.2 Making a model fit
#        only this one: python3 D4/D4_part1_animations_2d.py range
if do('range'):
    a = np.load((ROOT + '/D4/intermediate/tiny_a.npy'))
    W, H = 1240, 700
    big = a.max()
    print('activations', len(a), big, np.percentile(a, [50, 99, 99.9]))
    fr = []
    L = 15
    Cl = np.linspace(0.03, 1, 60) * big
    lo = float(a.min())

    # ruler with a whole-number zero point z, so that the value 0 is exactly a mark (as in D4.G2 and in ONNX Runtime)
    def ruler(cl):
        st = (cl - lo) / L
        z = round(-lo / st)
        return st, -z * st, (L - z) * st

    def err(cl):
        st, m0, m1 = ruler(cl)
        cc = np.clip(a, m0, m1)
        q_ = np.round(cc / st) * st
        return np.mean((a - cc) ** 2), np.mean((cc - q_) ** 2)

    E = np.array([err(x) for x in Cl])
    T = E.sum(1)
    k0 = T.argmin()
    print('best range', Cl[k0], Cl[k0] / big, T[k0], T[-1], T[-1] / T[k0])
    s = 1 / np.mean(a**2)
    E *= s * 100
    T *= s * 100
    YM = 2.2 * T[-1]
    print('errors', T[k0], T[-1])
    END = [ruler(x)[2] for x in Cl]  # where the last mark really is: the step and z are rounded, so it is not exactly the wished end
    print('last mark at the best place', END[k0], END[k0] / big, 'values above it', (a > END[k0]).sum(), 'of', a.size)
    h, ed = np.histogram(a, 140, (lo, big))
    lh = np.log10(h + 1)
    lm = lh.max()
    X = lambda v: 60 + (v - lo) / (big - lo) * 600
    seq = list(range(59, 3, -2)) + list(range(3, k0 + 1, 1)) + [k0] * 4
    for k in seq:
        cl = END[k]
        c = Cv(W, H)
        c.rrect(1, 1, 690, H - 2, 18, fill=LT)
        c.rrect(711, 1, 528, H - 2, 18, fill=LT)
        c.text(24, 48, 'Values in one layer', 36, INK, True)
        c.text(24, 86, '5 pictures, number of values (log scale)', 28, GRY)
        for i in range(140):
            if h[i]:
                x = X((ed[i] + ed[i + 1]) / 2)
                bar(c, x - 1.9, 560 - lh[i] / lm * 410, 3.9, lh[i] / lm * 410, ACT if (ed[i] + ed[i + 1]) / 2 > cl else SENSE)
        c.line([(56, 562), (672, 562)], INK, 3)
        st, m0, _ = ruler(Cl[k])
        [c.line([(X(m0 + st * j), 566), (X(m0 + st * j), 584)], INK, 2.5) for j in range(L + 1)]
        for v in (0, 20, 40, 60):
            c.text(X(v), 610, str(v), 26, GRY, al='c')
        c.line([(X(cl), 130), (X(cl), 562)], INK, 4)
        c.text(60, 642, 'the 16 marks of the ruler', 28, GRY)
        c.text(60, 678, f'cut off: {100*np.mean(a>cl):.2f}% of the values', 32, ACT, True)
        c.text(735, 48, 'Error with 4 bits, in percent', 34, INK, True)
        Y = lambda v: 600 - min(v, YM) / YM * 470
        xx = lambda v: 760 + v / big * 440
        for col, d, w_ in ((ACT, E[:, 0], 5), (SENSE, E[:, 1], 5), (INK, T, 8)):
            c.line([(xx(END[i]), Y(d[i])) for i in range(60)], col, w_)
        c.circ(xx(cl), Y(T[k]), 13, fill=INK)
        c.line([(752, 602), (1215, 602)], INK, 3)
        for v in (0, 20, 40, 60):
            c.text(xx(v), 628, str(v), 26, GRY, al='c')
        for v in (10, 20, 30):
            c.line([(752, Y(v)), (760, Y(v))], INK, 3)
            c.text(746, Y(v) + 9, str(v), 26, GRY, al='r')
        c.text(985, 656, 'last mark of the ruler', 28, GRY, al='c')
        c.text(1190, 120, 'cut off', 30, ACT, True, 'r')
        c.text(1190, 160, 'rounding', 30, SENSE, True, 'r')
        c.text(1190, 200, 'together', 30, INK, True, 'r')
        c.text(985, 692, f'{T[k]:.2f}%' if T[k] < 10 else f'{T[k]:.0f}%', 34, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic2_calibration.gif', 10, 80, dither='none', hold_last=26)
# ---- pruning: smallest weights first

# FIGURE D4_part1_topic2_pruning.gif
#        D4, part 1, slide "Pruning: cut the thin branches" | topic D4.2 Making a model fit
#        only this one: python3 D4/D4_part1_animations_2d.py prune
if do('prune'):
    z = np.load((ROOT + '/D4/intermediate/prune.npz'))
    w = z['w0'].T[:64, :]
    w = np.vstack([w])
    a = abs(z['w0']).ravel()
    al = np.sort(np.concatenate([abs(z['w0']).ravel(), abs(z['w']).ravel()]))
    P = J2['prune']
    W, H = 1240, 640
    fr = []
    M = abs(w).max()
    print(w.shape)
    ss = [0] * 8 + [s for s in np.linspace(0, 0.98, 64)] + [0.98] * 6 + [0.9] * 2
    for s in ss:
        t = al[int(s * (len(al) - 1))] if s else 0
        c = Cv(W, H)
        c.rrect(1, 1, 620, H - 2, 18, fill=LT)
        c.rrect(641, 1, 598, H - 2, 18, fill=LT)
        c.text(24, 48, 'Weights of the first layer', 36, INK, True)
        c.text(24, 86, 'the smallest are set to zero', 29, GRY)
        q = 8.1
        for i in range(w.shape[0]):
            for j in range(w.shape[1]):
                v = w[i, j]
                if abs(v) >= t and abs(v) > 0:
                    x = 50 + j * q
                    y = 108 + i * q
                    k = c.c
                    k.rectangle(x, y, q - 1.1, q - 1.1)
                    c.col(mix(LT, ACT if v > 0 else SENSE, min(1, 0.18 + abs(v) / M * 1.5)))
                    k.fill()
        c.text(665, 48, 'Correct digits', 36, INK, True)
        X = lambda v: 720 + v * 480
        Y = lambda v: 560 - (v - 20) / 80 * 420
        for g_ in (20, 40, 60, 80, 100):
            c.line([(716, Y(g_)), (1210, Y(g_))], LINE, 2)
            c.text(706, Y(g_) + 10, str(g_), 28, GRY, al='r')
        for q_ in (0, 0.5, 0.9):
            c.text(X(q_), 600, f'{q_*100:.0f}%', 28, GRY, al='c')
        c.text(1210, 630, 'weights removed', 28, GRY, al='r')
        [c.line([(X(x), Y(y)) for x, y in zip(P['s'], P[k_])], col, 6) for k_, col in (('cut', ACT), ('again', GRN))]
        c.text(X(0.42), Y(60), 'only cut', 32, ACT, True, 'r')
        c.text(X(0.60), Y(104), 'trained again', 32, GRN, True, 'r')
        for k_, col in (('cut', ACT), ('again', GRN)):
            c.circ(X(s), Y(np.interp(s, P['s'], P[k_])), 12, fill=col)
        c.line([(X(s), Y(20)), (X(s), Y(100))], INK, 2, 0.5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic2_pruning.gif', 10, 96, dither='none', hold_last=26)
# ---- fusion of operations

# FIGURE D4_part1_topic2_engine.gif
#        D4, part 1, slide "From the training computer to the robot" | topic D4.2 Making a model fit
#        only this one: python3 D4/D4_part1_animations_2d.py fuse
if do('fuse'):
    W, H = 1240, 560
    fr = []
    cols = [(SENSE, 'Conv'), (AMB, 'Sigmoid'), (THINK, 'Mul')]
    N = 60
    for f in range(N + 1):
        u = ease((f - 12) / 30)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        x = 60
        for b in range(3):
            y = 130 + b * 110
            x0 = 60
            wd = [230, 170, 130]
            gap = (1 - u) * 44
            X = x0
            r0 = []
            for i, (col, nm) in enumerate(cols):
                r0.append(X)
                X += wd[i] + (gap if i == 1 else 44)
            c.line([(r0[0] + wd[0], y + 36), (r0[1], y + 36)], GRY, 5)
            if u < 0.98:
                for i in (0, 1):
                    c.line([(r0[i] + wd[i], y + 36), (r0[i + 1], y + 36)], GRY, 5, 1 - u if i else 1)
                k = c.c
                c.line(
                    [(r0[0] + wd[0] * 0.8, y + 72), (r0[0] + wd[0] * 0.8, y + 88), (r0[2] + wd[2] * 0.5, y + 88), (r0[2] + wd[2] * 0.5, y + 72)],
                    GRY,
                    4,
                    (1 - u) * 0.8,
                )
            c.rrect(r0[0], y, wd[0], 72, 14, fill=SENSE)
            c.text(r0[0] + 115, y + 47, 'Conv', 32, WHITE, True, 'c')
            for i in (1, 2):
                col, nm = cols[i]
                c.rrect(r0[i], y, wd[i], 72, 14 * (1 - u) + 2, fill=mix(col, THINK, u))
                c.text(r0[i] + wd[i] / 2, y + 47, nm, 32, INK if col == AMB and u < 0.5 else WHITE, True, 'c', a=max(0, 1 - 2 * u))
            if u > 0.55:
                c.rrect(r0[1], y, 300, 72, 14, fill=THINK)
                c.text(r0[1] + 150, y + 47, 'one step', 34, WHITE, True, 'c', a=(u - 0.55) / 0.45)
            if b < 2:
                c.arrow(x0 + 115, y + 76, x0 + 115, y + 106, INK, 4, 12)
        c.text(60, 62, 'The same network, before and after the engine has read it', 36, INK, True)
        n = round(279 + (209 - 279) * u)
        t = 73.7 + (49.9 - 73.7) * u
        c.text(800, 210, f'{n}', 96, INK, True)
        c.text(800, 252, 'steps in the network', 31, GRY)
        c.text(800, 370, f'{t:.0f} ms', 96, ACT if u < 0.5 else GRN, True)
        c.text(800, 412, 'for one picture', 31, GRY)
        c.text(60, 520, 'Real numbers: YOLOX-tiny, 416 × 416 pixels, one core of a server, ONNX Runtime 1.29', 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part1_topic2_engine.gif', 12, 96, dither='none', hold_last=30)
