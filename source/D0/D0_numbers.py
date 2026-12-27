"""D0: all numbers of the lecture that do not come from the exercise itself (those are in D0_exercise_many_starts.json).

    python3 D0/D0_numbers.py            prints everything and writes D0_numbers.json
    python3 D0/D0_numbers.py leaks g5   only these sections (the others in the file stay as they are)"""
import json
import os
import sys

import numpy as np

from D0_world import K, KINDS, MIDDLE, ROOM, UNIT, Nets, examples, spread, tests, train

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}
SECTIONS = {}


def section(f):
    SECTIONS[f.__name__] = f
    return f


# ---------------------------------------------------------------- D0.1 to D0.3: two knobs
X5, Y5 = np.array([-5, -2, 0, 3, 4.]), np.array([62, 117, 160, 220, 241.])       # pixels right of the middle, mm from the left edge


def loss(w, b, x=X5, y=Y5):
    return float(np.mean((w * x + b - y) ** 2))


def slopes(w, b, x=X5, y=Y5):
    e = w * x + b - y
    return float(2 * np.mean(x * e)), float(2 * np.mean(e))


def descend(w, b, rate, steps, x=X5, y=Y5):
    way = [(w, b)]
    for _ in range(steps):
        dw, db = slopes(w, b, x, y)
        w, b = w - rate * dw, b - rate * db
        way.append((w, b))
    return way


@section
def same():
    """This numpy training against the program of the exercise: the largest difference of the miss over 30 starts, in mm"""
    J = json.load(open(os.path.join(HERE, 'D0_exercise_many_starts.json')))
    names = {'same kind': 'same', 'blue cups': 'blue', 'red box': 'box', 'shadow': 'shadow', 'right half': 'right'}
    for key, a in (('red', dict(cups='red')), ('four_sum', dict(cups='four colours')), ('four_net', dict(cups='four colours', n=8)), ('red_net', dict(cups='red', n=8)),
                   ('red_net_clutter', dict(cups='red', n=8, clutter=True)), ('left_net', dict(cups='red', n=8, places='left half')), ('twenty', dict(cups='four colours', n=8, number=20, rounds=300))):
        nets, X, t, _ = train(**a)
        T = tests(a['cups'], a.get('places', 'everywhere'), a.get('clutter', False))
        print(key, {k: round(float(np.abs(nets.miss(*T[k]) - np.array(J[key]['table'][v]['all'])).max()), 3) for k, v in names.items()})


@section
def line():
    A = np.c_[X5, np.ones(5)]
    w, b = np.linalg.lstsq(A, Y5, rcond=None)[0]
    print('best line', w, b, 'errors', w * X5 + b - Y5, 'loss', loss(w, b), 'average miss', np.abs(w * X5 + b - Y5).mean())
    w, b = 10., 100.
    e = w * X5 + b - Y5
    print('start 10, 100: answers', w * X5 + b, 'errors', e, 'squares', e ** 2, 'loss', loss(w, b), 'average miss', np.abs(e).mean(), 'average error', e.mean())
    print('  nudge w by 1:', loss(w + 1, b), ' b by 1:', loss(w, b + 1), ' w by .01:', (loss(w + .01, b) - loss(w, b)) / .01, ' b by .01:', (loss(w, b + .01) - loss(w, b)) / .01, 'slopes', slopes(w, b))
    for rate in (0.004, 0.04, 0.0926, 0.1):
        way = descend(w, b, rate, 1000)
        L = [loss(*p) for p in way]
        first = next((i for i, l in enumerate(L) if l < 4), None)
        print('  rate', rate, [(i, round(way[i][0], 2), round(way[i][1], 2), round(L[i], 1)) for i in (1, 2, 3, 5, 10, 20, 40, 60, 100)], 'loss below 4 after step', first)
    H = 2 * np.cov(np.c_[X5, np.ones(5)].T, bias=True) + 0
    H = 2 * (A.T @ A) / 5
    lam = np.linalg.eigvalsh(H)
    x2 = X5 + 7.5
    H2 = 2 * np.c_[x2, np.ones(5)].T @ np.c_[x2, np.ones(5)] / 5
    l2 = np.linalg.eigvalsh(H2)
    print('curvatures', lam, 'limit of the rate', 2 / lam[-1], 'condition', lam[-1] / lam[0], '| counted from the first pixel', l2, 2 / l2[-1], l2[-1] / l2[0])
    # with the pixels counted from the first pixel (its middle is 7.5 pixels left of the middle): how many steps with the best fixed rate
    for name, x, ll in (('from the middle', X5, lam), ('from the first pixel', x2, l2)):
        rate = 2 / (ll[0] + ll[-1])
        way = descend(10., 100. - (7.5 * 10 if name != 'from the middle' else 0), rate, 200000, x)
        n = next(i for i, p in enumerate(way) if loss(*p, x) < 4)
        print('   ', name, 'best fixed rate', round(rate, 5), 'loss below 4 after', n, 'steps; factor per step', (ll[-1] - ll[0]) / (ll[-1] + ll[0]))
    # one label wrong by typing 41 instead of 241
    bad = Y5.copy()
    bad[4] = 41
    w1, b1 = np.linalg.lstsq(A, bad, rcond=None)[0]
    from itertools import combinations
    cand = []
    for i, j in combinations(range(5), 2):                    # the best line for absolute errors goes through two of the points
        ww = (bad[i] - bad[j]) / (X5[i] - X5[j])
        bb = bad[i] - ww * X5[i]
        cand.append((np.abs(ww * X5 + bb - bad).mean(), ww, bb))
    print('one wrong label: squares give', w1, b1, 'misses against the right answers', w1 * X5 + b1 - Y5, np.abs(w1 * X5 + b1 - Y5).mean(), '| absolute:', min(cand), 'miss', np.abs(min(cand)[1] * X5 + min(cand)[2] - Y5).mean())
    # outside: 16 pixels, half of the picture is 8 pixels
    for d in (1, 2, 5, 10):                                    # Huber: squares up to d mm, a straight line beyond, by repeated weighted least squares
        ww, bb = w1, b1
        for _ in range(2000):
            q = np.minimum(1, d / np.maximum(np.abs(ww * X5 + bb - bad), 1e-9)) ** .5
            ww, bb = np.linalg.lstsq(A * q[:, None], bad * q, rcond=None)[0]
        print('   Huber, limit', d, 'mm:', round(ww, 2), round(bb, 1), 'miss', round(float(np.abs(ww * X5 + bb - Y5).mean()), 2))
    OUT['line'] = dict(best=[20, 160], start=[10, 100], errors=e.tolist(), loss=loss(10, 100))
    a, c = np.array([12.] * 5), np.array([0, 0, 0, 0, 50.])
    print('two rules: average miss', a.mean(), c.mean(), 'loss', (a ** 2).mean(), (c ** 2).mean(), 'grasped', (a <= 10).sum(), (c <= 10).sum())


@section
def descent_variants():
    """D0.G3: plain steps, momentum, Adam on the same loss; number of steps until the loss is below 4 (the best is 2.8)"""
    def run(kind, rate, x, start, limit=200000):
        p, m, v = np.array(start, float), np.zeros(2), np.zeros(2)
        for i in range(1, limit):
            g = np.array(slopes(*p, x))
            if kind == 'plain':
                p = p - rate * g
            elif kind == 'momentum':
                m = 0.9 * m + g
                p = p - rate * m
            else:
                m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g * g
                p = p - rate * (m / (1 - 0.9 ** i)) / (np.sqrt(v / (1 - 0.999 ** i)) + 1e-8)
            if not np.isfinite(p).all() or np.abs(p).max() > 1e8:
                return None
            if loss(*p, x) < 4:
                return i
    left = X5 + 7.5
    for name, x, start in (('from the middle', X5, (10, 100)), ('from the first pixel', left, (10, 25))):
        for kind, rates in (('plain', (0.0005, 0.001, 0.002, 0.004, 0.005, 0.01, 0.02, 0.04, 0.08)), ('momentum', (0.0005, 0.001, 0.002, 0.004, 0.008, 0.016)), ('adam', (0.1, 0.3, 1, 3))):
            print(name, kind, {r: run(kind, r, x, start) for r in rates})


# ---------------------------------------------------------------- D0.1: rules without training
def by_hand(X):
    """Middle of the pixels that differ from the colour of the table by more than 0.15 in one of the three colours"""
    P = X.reshape(len(X), 3, 16)
    diff = np.abs(P - np.array(K.TABLE)[None, :, None]).max(1) > 0.15
    centre = np.arange(16) * 20 + 10
    n = diff.sum(1)
    return np.where(n > 0, (diff * centre).sum(1) / np.maximum(n, 1), MIDDLE)


def reddest(X):
    P = X.reshape(len(X), 3, 16)
    red = P[:, 0] > 1.6 * P[:, 1]
    centre = np.arange(16) * 20 + 10
    n = red.sum(1)
    return np.where(n > 0, (red * centre).sum(1) / np.maximum(n, 1), MIDDLE)


def nearest(X, Xt, tt):
    d = ((X[:, None] - Xt[None]) ** 2).sum(2)
    return tt[d.argmin(1)]


@section
def rules():
    for cups in ('red', 'four colours'):
        T = tests(cups)
        for name, f in (('differs from the table', by_hand), ('red pixels', reddest)):
            print(cups, '| rule by hand,', name, {k: (round(float(np.abs(f(X) - t).mean()), 1), round(float((np.abs(f(X) - t) <= ROOM).mean() * 100), 1)) for k, (X, t) in T.items()})
        for m in (20, 50, 400):
            r = {k: [] for k in KINDS}
            for s in range(1, 31):
                Xt, tt = examples(cups, m, s)
                for k, (X, t) in T.items():
                    r[k].append(np.abs(nearest(X, Xt, tt) - t).mean())
            print(cups, '| nearest of', m, 'examples', {k: spread(v) for k, v in r.items()})
            OUT.setdefault('nearest', {})[f'{cups} {m}'] = {k: spread(v) for k, v in r.items()}


@section
def copying():
    """Copying the nearest example (smallest sum of the 48 squared differences), when more things vary: colour, box, shadow. 400 or 800 examples, 30 starts"""
    for cups, clutter in (('red', False), ('four colours', False), ('four colours', True), ('any colour', False), ('any colour', True)):
        X, t = tests(cups, clutter=clutter)['same kind']
        for m in (400, 800, 3200):
            v = []
            for s in range(1, 31 if m < 3000 else 11):
                Xt, tt = examples(cups, m, s, clutter=clutter)
                v.append(np.abs(nearest(X, Xt, tt) - t).mean())
            print(cups, 'with boxes and shadows' if clutter else '', m, 'examples', spread(v), 'numbers to keep', m * 49)
            OUT.setdefault('copying', {})[f'{cups} {clutter} {m}'] = spread(v)
        for n in (8, 16):
            nets, _, _, _ = train(cups, n, 800, clutter=clutter)
            print('    network,', n, 'neurons, 800 examples', spread(nets.miss(X, t)))


# ---------------------------------------------------------------- D0.3 and D0.4
@section
def starts():
    """How often does the network with 8 neurons end badly? 300 starts"""
    T = tests('four colours')
    m = []
    for part in range(3):
        nets, X, t, _ = train('four colours', 8, seeds=range(1000 + 100 * part, 1100 + 100 * part))
        m += list(nets.miss(*T['same kind']))
        H = nets.forward(X)[0]
        silent = (H.max(1) <= 0).sum(1)
        print('silent neurons', np.bincount(silent, minlength=9))
    m = np.array(m)
    print('300 starts: miss', spread(m), 'quartiles', np.percentile(m, [25, 75]).round(1), 'above 15 mm:', int((m > 15).sum()), 'above 40 mm:', int((m > 40).sum()))
    OUT['starts'] = m.round(2).tolist()
    for n in (4, 8, 16):
        nets, X, t, _ = train('four colours', n, seeds=range(1000, 1100))
        mm = nets.miss(*T['same kind'])
        print('neurons', n, spread(mm), 'above 40 mm:', int((mm > 40).sum()), 'of 100')


def lens(x):
    """Place in mm seen by a wide-angle camera (130 degrees over 16 pixels), 75 mm above the table; x = pixels right of the middle"""
    return MIDDLE + 75 * np.tan(np.radians(65) * x / 8)


@section
def corners():
    """D0.4: straight line, then 2, 3, 4, 8 bent neurons for the wide-angle camera. 30 starts, full batch, Adam 0.01, 5,000 steps"""
    x = np.linspace(-7.5, 7.5, 61)
    y = (lens(x) - MIDDLE) / UNIT
    z = x / 8
    A = np.c_[x, np.ones(61)]
    p = np.linalg.lstsq(A, lens(x), rcond=None)[0]
    print('line', p, 'average miss', np.abs(A @ p - lens(x)).mean(), 'largest', np.abs(A @ p - lens(x)).max(), 'ends', lens(np.array([-7.5, 7.5])))
    OUT['corners'] = {'0': round(float(np.abs(A @ p - lens(x)).mean()), 1)}
    keep = {}
    for n in (1, 2, 3, 4, 8, 16):
        S = 30
        d = np.random.default_rng(1)
        P = [d.normal(0, 1, (S, n)), d.uniform(-1, 1, (S, n)), d.normal(0, .5, (S, n)), np.zeros((S, 1))]
        M, V = [np.zeros_like(q) for q in P], [np.zeros_like(q) for q in P]
        for i in range(1, 5001):
            U = P[0][:, None] * z[None, :, None] + P[1][:, None]
            H = np.maximum(0, U)
            e = (H * P[2][:, None]).sum(2) + P[3] - y
            g = 2 * e / len(z)
            back = g[:, :, None] * P[2][:, None] * (U > 0)
            G = [(back * z[None, :, None]).sum(1), back.sum(1), (g[:, :, None] * H).sum(1), g.sum(1, keepdims=True)]
            for q in range(4):
                M[q], V[q] = .9 * M[q] + .1 * G[q], .999 * V[q] + .001 * G[q] ** 2
                P[q] = P[q] - 0.01 * (M[q] / (1 - .9 ** i)) / (np.sqrt(V[q] / (1 - .999 ** i)) + 1e-8)
        miss = np.abs(e).mean(1) * UNIT
        k = int(np.argsort(miss)[S // 2])
        keep[n] = [q[k].tolist() for q in P]
        OUT['corners'][str(n)] = spread(miss)
        print('neurons', n, 'numbers', 3 * n + 1, 'average miss', spread(miss, 2))
    OUT['corners_nets'] = {str(n): v for n, v in keep.items()}


# ---------------------------------------------------------------- D0.5
@section
def ruler():
    """What the one sum over 48 numbers has learned from red cups"""
    nets, X, t, _ = train('red', 0)
    T = tests('red')
    W = nets.v.mean(0).reshape(3, 16) * UNIT
    print('average weights in mm per unit of brightness\n', W.round(0))
    print('bias', spread(nets.c * UNIT))
    for name in ('same kind', 'blue cups'):
        Xt, tt = T[name]
        ans = nets.error(Xt, tt) + tt
        s = [np.polyfit(tt - MIDDLE, a - MIDDLE, 1) for a in ans]
        print(name, 'hand = a + s*(place - 160): s', spread([q[0] for q in s], 2), 'a', spread([q[1] for q in s]))
        print('   grasped %', spread((np.abs(ans - tt) <= ROOM).mean(1) * 100))
    # one picture: red cup at 200 mm, blue cup at 200 mm, no noise, seed 1
    n1, _, _, _ = train('red', 0, seeds=[1])
    for col in ('red', 'blue', 'green'):
        c = dict(K.COLOURS, green=(0.15, 0.6, 0.30))[col]
        ans = []
        for place in (100, 120, 160, 200, 220):
            p = np.array(K.picture_of(place, c))
            ans.append((place, round(float(MIDDLE + UNIT * n1.forward(p[None, None])[1][0, 0]), 0)))
        print(col, ans)
        p = np.array(K.picture_of(200, c))
        parts = (n1.v[0] * p * UNIT).reshape(3, 16)
        empty = (n1.v[0] * np.array(K.picture_of(-500, c)) * UNIT).reshape(3, 16)
        print('   sums of red, green, blue in mm', parts.sum(1).round(1), 'bias', round(float(n1.c[0] * UNIT), 1), 'change against the empty table', (parts - empty).sum(1).round(1), 'empty table', round(float(empty.sum() + n1.c[0] * UNIT), 1))
    ls = []
    for s in range(1, 31):                                    # the best possible 49 numbers, by least squares
        Xe, te = examples('red', 400, s)
        A = np.c_[Xe, np.ones(400)]
        q = np.linalg.solve(A.T @ A + 1e-9 * np.eye(49), A.T @ te)
        ls.append([np.abs(np.c_[T[k][0], np.ones(200)] @ q - T[k][1]).mean() for k in ('same kind', 'blue cups')] + [np.abs(q[:48]).max()])
    print('least squares: new pictures', spread([a[0] for a in ls]), 'blue', spread([a[1] for a in ls]), 'largest weight mm', spread([a[2] for a in ls], 0))


@section
def colours():
    """Four colours: one sum and 8 neurons, miss per colour, and a green cup that was never shown"""
    for n in (0, 8):
        nets, X, t, _ = train('four colours', n)
        for c in ('red', 'blue', 'white', 'black'):
            Xt, tt = tests(c)['same kind']
            print(n, 'neurons', c, spread(nets.miss(Xt, tt)))
        import random
        d = random.Random(7)
        G = [K.picture_of(p, [0.15, 0.6, 0.30], d.uniform(.8, 1.2), dice=d) for p in np.linspace(60, 260, 200)]
        print(n, 'neurons, green cup never shown', spread(nets.miss(np.array(G), np.linspace(60, 260, 200))))
    # the picture of the middle neurons of start 1
    n1, X, t, _ = train('four colours', 8, seeds=[1])
    places = np.arange(60, 261, 20)
    for k in range(8):
        print('neuron', k + 1, 'x', round(float(n1.v[0, k]), 2), {c: [round(float(n1.forward(np.array(K.picture_of(p, K.COLOURS[c]))[None, None])[0][0, 0, k]), 2) for p in places] for c in K.COLOURS})


def yes_no(seeds, number=400, rounds=100, rate=0.05, kind='same', plain=False):
    """Pictures with a red cup (answer 1) or without (0): empty table or a red box half as wide. Returns numbers and answers."""
    import random
    XX, YY = [], []
    for s in seeds:
        d = random.Random(5000 + s)
        X, Y = [], []
        for _ in range(number):
            cup = d.random() < 0.5
            light = d.uniform(.8, 1.2)
            sh = None
            if kind == 'shadow':
                left = d.uniform(0, 220)
                sh = (left, left + d.uniform(80, 160))
            col = [min(1, max(0, v + d.uniform(-.05, .05))) for v in K.COLOURS['red']]
            box = (d.uniform(20, 300), col) if not cup and d.random() < 0.5 else None
            X.append(K.picture_of(d.uniform(60, 260) if cup else -500, col, light, box, sh, d))
            Y.append(1. if cup else 0.)
        XX.append(X)
        YY.append(Y)
    return np.array(XX), np.array(YY)


def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -60, 60)))


def train_yes_no(seeds, rounds=60, rate=0.05, n=8):
    """8 neurons, score between 0 and 1, cross-entropy loss, one picture per step"""
    X, Y = yes_no(seeds)
    nets, dice = Nets(seeds, n), [np.random.default_rng(s) for s in seeds]
    a = np.arange(len(seeds))
    for r in range(rounds):
        order = np.array([d.permutation(X.shape[1]) for d in dice])
        for j in range(X.shape[1]):
            x, z = X[a, order[:, j]], Y[a, order[:, j]]
            H = np.maximum(0, np.einsum('snk,sk->sn', nets.W, x) + nets.b)
            g = sigmoid((H * nets.v).sum(1) + nets.c) - z
            back = g[:, None] * nets.v * (H > 0)
            nets.W -= rate * back[:, :, None] * x[:, None]
            nets.b -= rate * back
            nets.v -= rate * g[:, None] * H
            nets.c -= rate * g
    return nets


@section
def score():
    """D0.5 and D0.G8: is there a cup? Score, threshold, calibration, on the same kind of pictures and with shadows"""
    seeds = list(range(1, 31))
    nets = train_yes_no(seeds)
    for kind in ('same', 'shadow'):
        X, Y = yes_no([100 + s for s in seeds], number=1000, kind=kind)
        q = sigmoid(nets.forward(X)[1])
        for th in (0.1, 0.3, 0.5, 0.7, 0.9):
            missed, false = ((q < th) & (Y == 1)).sum(1) / Y.sum(1) * 100, ((q >= th) & (Y == 0)).sum(1) / (1 - Y).sum(1) * 100
            print(kind, 'threshold', th, 'missed cups %', spread(missed), 'false alarms %', spread(false))
        bins = np.clip((q * 5).astype(int), 0, 4)
        print('   scores from 0.2 to below 0.4:', int((bins == 1).sum()), 'pictures of all 30 trainings together')
        pool = sum(abs(Y[bins == b].mean() - q[bins == b].mean()) * (bins == b).mean() for b in range(5) if (bins == b).any())
        print('   all 30 trainings together: calibration error', round(float(pool * 100), 1), '%')
        print('   score bins', [(b, round(float(q[bins == b].mean()), 2), round(float(Y[bins == b].mean()), 2), round(float((bins == b).mean() * 100), 1)) for b in range(5) if (bins == b).any()])
        conf, right = np.maximum(q, 1 - q), ((q >= .5) == Y)
        cb = np.clip(((conf - .5) * 20).astype(int), 0, 9)
        ece = [sum(abs(conf[i][cb[i] == b].mean() - right[i][cb[i] == b].mean()) * (cb[i] == b).mean() for b in range(10) if (cb[i] == b).any()) for i in range(len(seeds))]
        five = [sum(abs(Y[i][bins[i] == b].mean() - q[i][bins[i] == b].mean()) * (bins[i] == b).mean() for b in range(5) if (bins[i] == b).any()) for i in range(len(seeds))]
        print('   calibration error, five groups by the score for "cup", as in the picture: %', spread(np.array(five) * 100))
        print('   right %', spread(right.mean(1) * 100), 'average confidence %', spread(conf.mean(1) * 100), 'calibration error with ten groups by confidence (Guo and others) %', spread(np.array(ece) * 100))
        OUT.setdefault('score', {})[kind] = dict(bins=[[round(float(q[bins == b].mean()), 3), round(float(Y[bins == b].mean()), 3), round(float((bins == b).mean()), 3)] for b in range(5) if (bins == b).any()], five=spread(np.array(five) * 100), right=spread(right.mean(1) * 100), conf=spread(conf.mean(1) * 100))


# ---------------------------------------------------------------- D0.6, D0.G7
@section
def by_heart():
    """Random answers, weight decay, choosing the round with kept-back pictures, number of neurons"""
    T = tests('four colours')

    def shuffled(X, t, seeds):
        return X, np.array([np.random.default_rng(s).permutation(a) for s, a in zip(seeds, t)])
    for m, r in ((20, 1000), (50, 1000)):
        for name, ch in (('right answers', None), ('shuffled answers', shuffled)):
            nets, X, t, log = train('four colours', 8, m, r, change=ch, watch=lambda n, X, t: (n.miss(X, t), n.miss(*T['same kind'])))
            print(m, 'pictures', r, 'rounds', name, 'training', spread(log[-1][0]), 'new', spread(log[-1][1]), '| training at', {i: spread(log[i - 1][0]) for i in (100, 300)})
    for n in (8, 64):
        nets, X, t, log = train('four colours', n, 20, 1000, change=shuffled)
        print('shuffled, 20 pictures,', n, 'neurons, 1,000 rounds: training', spread(nets.miss(X, t)), 'new', spread(nets.miss(*T['same kind'])))
    nets, X, t, _ = train('four colours', 8, 400, 300)
    print('400 pictures, 300 rounds: training', spread(nets.miss(X, t)), 'new', spread(nets.miss(*T['same kind'])))
    for m in (20, 50, 100):
        for decay in (0, 0.0001, 0.001, 0.003, 0.01, 0.03):
            nets, X, t, _ = train('four colours', 8, m, 300, decay=decay)
            print(m, 'pictures, weight decay', decay, 'training', spread(nets.miss(X, t)), 'new', spread(nets.miss(*T['same kind'])), 'size of the weights', spread(np.sqrt((nets.W ** 2).sum((1, 2)) + (nets.v ** 2).sum(1)), 2))
    # early stopping: choose the round with 25 kept-back pictures
    keep = [examples('four colours', 25, 700 + s) for s in range(1, 31)]
    KX, Kt = np.array([k[0] for k in keep]), np.array([k[1] for k in keep])
    for m in (20, 50):
        nets, X, t, log = train('four colours', 8, m, 1000, watch=lambda n, X, t: (n.miss(X, t), n.miss(KX, Kt), n.miss(*T['same kind'])))
        L = np.array(log)                                     # round, what, start
        best = L[:, 1].argmin(0)
        print(m, 'pictures: last round new', spread(L[-1, 2]), '| best round by kept-back pictures', spread(best + 1, 0), 'new', spread(L[best, 2, np.arange(30)]), 'kept back', spread(L[best, 1, np.arange(30)]))


@section
def curve():
    """Training and new pictures for 10 to 1,600 examples, always 40,000 steps (the picture of D0.6)"""
    T = tests('four colours')
    r = {}
    for m, rounds in ((10, 4000), (20, 2000), (50, 800), (100, 400), (200, 200), (400, 100), (800, 50), (1600, 25)):
        nets, X, t, _ = train('four colours', 8, m, rounds)
        r[m] = [spread(nets.miss(X, t)), spread(nets.miss(*T['same kind']))]
        print(m, 'examples', rounds, 'rounds', r[m])
    OUT['curve'] = r


@section
def double():
    """D0.G7: error against the number of random features, least norm solution. 60 noisy examples, 30 starts"""
    T = tests('four colours')
    Xt, tt = T['same kind']
    m = 60
    res = {}
    for p in (5, 10, 20, 30, 40, 50, 55, 60, 65, 70, 80, 100, 150, 200, 400, 800, 1600, 3200):
        a, b, rank = [], [], []
        for s in range(1, 31):
            X, t = examples('four colours', m, s)
            d = np.random.default_rng(s)
            W, c = d.normal(0, 1, (p, 48)), d.normal(0, 1, p)
            f = lambda Z: np.maximum(0, (Z - .45) @ W.T * 2 + c) / np.sqrt(p)
            q, _, k, _ = np.linalg.lstsq(f(X), (t - MIDDLE), rcond=None)
            rank.append(int(k))
            a.append(np.abs(f(X) @ q - (t - MIDDLE)).mean())
            b.append(np.abs(f(Xt) @ q - (tt - MIDDLE)).mean())
        res[p] = [spread(a), spread(b)]
        print('features', p, 'training', res[p][0], 'new', res[p][1], 'full rank in', sum(k == min(p, m) for k in rank), 'of 30')
    OUT['double'] = res


@section
def variety():
    """D0.6: trained with the cup alone or with boxes and shadows, both tested with the same pictures"""
    T = tests('red')
    for name, c in (('cup alone', False), ('with boxes and shadows', True)):
        nets, _, _, _ = train('red', 8, clutter=c)
        r = {k: spread(nets.miss(*T[k])) for k in ('same kind', 'shadow', 'red box', 'blue cups')}
        print('trained', name, r)
        OUT.setdefault('variety', {})[name] = r


@section
def one_sum_four():
    """D0.5: how good can one sum be for four colours? 20,000 pictures: the sum with the smallest squares, and the one with the smallest average miss"""
    X, t = examples('four colours', 20000, 77)
    A = np.c_[X, np.ones(len(X))]
    q = np.linalg.lstsq(A, t, rcond=None)[0]
    f = lambda Z: np.c_[Z, np.ones(len(Z))] @ q
    Xt, tt = tests('four colours')['same kind']
    miss = lambda z: float(np.abs(A @ z - t).mean())
    print('least squares: on the 20,000 pictures', round(miss(q), 2))
    print('   on the 200 test pictures:', round(float(np.abs(f(Xt) - tt).mean()), 1), {c: round(float(np.abs(f(tests(c)['same kind'][0]) - tests(c)['same kind'][1]).mean()), 1) for c in K.COLOURS})
    ls = [miss(q), float(np.abs(f(Xt) - tt).mean())]
    for _ in range(400):                                      # smallest average miss: least squares again and again, each picture with the weight 1 / its miss
        w = 1 / np.maximum(1e-3, np.abs(A @ q - t))
        q = np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * t))
    # Proof that no sum is better on these pictures: for every y with A'y = 0 and |y| <= 1, the sum of |A z - t| is at least t'y, for all z
    y = np.clip((t - A @ q) / np.maximum(1e-3, np.abs(A @ q - t)), -1, 1)
    y -= A @ np.linalg.solve(A.T @ A, A.T @ y)
    y /= np.abs(y).max()
    OUT['one_sum'] = dict(least_squares=ls, smallest_miss=[miss(q), float(np.abs(f(Xt) - tt).mean())], no_sum_below=float(t @ y / len(t)))
    print('smallest average miss: on the 20,000 pictures', round(miss(q), 2), '(no sum can be below', round(OUT['one_sum']['no_sum_below'], 2), '), on the 200 test pictures',
          round(OUT['one_sum']['smallest_miss'][1], 2), 'within 10 mm %', round(float((np.abs(f(Xt) - tt) <= ROOM).mean() * 100), 1))


@section
def any_colour():
    """README of the exercise, "Going further": how many neurons and pictures for less than 10 mm with cups of any colour?"""
    X, t = tests('any colour')['same kind']
    for n, m, r in ((8, 400, 100), (8, 800, 300), (16, 400, 300), (16, 800, 100), (16, 800, 300)):
        v = train('any colour', n, m, r)[0].miss(X, t)
        print(n, 'neurons', m, 'pictures', r, 'rounds', spread(v), 'below 10 mm:', int((v < 10).sum()), 'of 30')


@section
def dice():
    """The exercise takes the same number for the random start of the pictures, the first weights and the order. Do separate numbers change the result?"""
    import random
    for cups, n, m, r in (('red', 0, 400, 100), ('four colours', 8, 400, 100), ('four colours', 8, 50, 100), ('four colours', 8, 20, 300)):
        T = tests(cups)['same kind']
        D = [examples(cups, m, s) for s in range(1, 31)]
        X, t = np.array([d[0] for d in D]), np.array([d[1] for d in D])
        nets, order, o = Nets([50_000 + s for s in range(1, 31)], n), [random.Random(90_000 + s) for s in range(1, 31)], [list(range(m)) for _ in D]
        for _ in range(r):
            for d, q in zip(order, o):
                d.shuffle(q)
            nets.round(X, t, 0.01, None, order=np.array(o))
        print(cups, n, 'neurons', m, 'pictures', r, 'rounds: as in the exercise', spread(train(cups, n, m, r)[0].miss(*T)), '| separate', spread(nets.miss(*T)))


def films(seed, number, frames, cups='four colours'):
    """Each film: one cup at one place in one light, `frames` pictures with fresh camera noise and 1 mm of wobble"""
    import random
    d = random.Random(9000 + seed)
    k = K.Kitchen(cups, 'everywhere', False)
    X, t, f = [], [], []
    for i in range(number):
        place, col, light = d.uniform(60, 260), k.colour(d, cups), d.uniform(.8, 1.2)
        for _ in range(frames):
            p = place + d.gauss(0, 1)
            X.append(K.picture_of(p, col, light, None, None, d))
            t.append(p)
            f.append(i)
    return np.array(X), np.array(t), np.array(f)


@section
def leaks():
    """40 films with 10 frames: mix the frames, or keep whole films apart"""
    r = {'frames mixed': [], 'whole films apart': [], 'new kitchen': [[], []]}
    T = tests('four colours')['same kind']
    seeds = range(1, 31)
    for how in ('frames mixed', 'whole films apart'):
        D = [films(s, 40, 10) for s in seeds]
        tr, te, shared = [], [], []
        for s, (X, t, f) in zip(seeds, D):
            g = np.random.default_rng(s)
            if how == 'frames mixed':
                o = g.permutation(400)
                a, b = o[:320], o[320:]
            else:
                o = g.permutation(40)
                a, b = np.where(np.isin(f, o[:32]))[0], np.where(np.isin(f, o[32:]))[0]
            shared.append(len(set(f[a]) & set(f[b])))
            tr.append((X[a], t[a]))
            te.append((X[b], t[b]))
        XX, tt = np.array([q[0] for q in tr]), np.array([q[1] for q in tr])
        nets, dice = Nets(list(seeds), 8), [np.random.default_rng(s) for s in seeds]
        for _ in range(100):
            nets.round(XX, tt, 0.01, dice)
        m = nets.miss(np.array([q[0] for q in te]), np.array([q[1] for q in te]))
        print(how, 'films in training and test', spread(shared, 0), 'training', spread(nets.miss(XX, tt)), 'test says', spread(m), '| 200 new pictures', spread(nets.miss(*T)))
        OUT.setdefault('leaks', {})[how] = [spread(m), spread(nets.miss(*T))]


@section
def matrix():
    """D0.6: training kind x test kind, from the exercise's own runs"""
    J = json.load(open(os.path.join(HERE, 'D0_exercise_many_starts.json')))
    for k in ('red', 'red_net', 'red_net_clutter', 'four_net', 'four_net_clutter', 'left_net', 'any_net_16_800'):
        print(k, {q: (v['median'], v['low'], v['high']) for q, v in J[k]['table'].items()})


@section
def selection():
    """Choosing the best of many starts with the test pictures flatters: 20 test pictures choose among 30 starts"""
    T = tests('four colours', number=200)['same kind']
    nets, X, t, _ = train('four colours', 8, 50, 100, seeds=range(2000, 2300))
    e = np.abs(nets.error(*T))
    d = np.random.default_rng(1)
    a, b, others = [], [], []
    for _ in range(2000):
        s, q = d.choice(300, 30, replace=False), d.permutation(200)
        m = e[s][:, q[:20]].mean(1)
        a.append(m.min())
        b.append(e[s[m.argmin()], q[20:]].mean())
        others += list(e[np.delete(s, m.argmin())][:, q[20:]].mean(1))
    OUT['selection'] = dict(says=spread(a), others=spread(b), normal=spread(e.mean(1)))
    print('2,000 repetitions, best of 30 by 20 pictures: says', spread(a), 'mean', np.mean(a).round(1), '; other 180 pictures say', spread(b), 'mean', np.mean(b).round(1), '; all 300 networks, all 200 pictures', spread(e.mean(1)), '; the 29 that were not chosen, the same 180 pictures', round(float(np.median(others)), 1))


# ---------------------------------------------------------------- D0.G4
@section
def backprop():
    """Two inputs, two neurons, one answer, numbers for a slide"""
    x = np.array([1., 2.])
    W, b = np.array([[0.5, 0.25], [-1., 1.]]), np.array([0., -0.5])
    v, c, y = np.array([2., 1.]), 0.5, 4.

    def out(W, b, v, c):
        return np.maximum(0, W @ x + b) @ v + c
    u = W @ x + b
    h = np.maximum(0, u)
    a = h @ v + c
    g = 2 * (a - y)
    dv, dc = g * h, g
    dh = g * v
    dW, db = np.outer(dh * (u > 0), x), dh * (u > 0)
    print('u', u, 'h', h, 'answer', a, 'loss', (a - y) ** 2, 'g', g, 'dv', dv, 'dc', dc, 'dh', dh, 'dW', dW.tolist(), 'db', db)
    L = lambda *p: (out(*p) - y) ** 2
    for i in range(2):
        for j in range(2):
            W2 = W.copy()
            W2[i, j] += 1e-3
            W3 = W.copy()
            W3[i, j] -= 1e-3
            print('  nudge W', i + 1, j + 1, (L(W2, b, v, c) - L(W3, b, v, c)) / 2e-3, 'one-sided 0.001:', (L(W2, b, v, c) - L(W, b, v, c)) / 1e-3)
    r = 0.01
    W2, b2, v2, c2 = W - r * dW, b - r * db, v - r * dv, c - r * dc
    print('after one step with rate 0.01: answer', out(W2, b2, v2, c2), 'loss', L(W2, b2, v2, c2), W2, b2, v2, c2)
    f = 8 * 48 + 8
    print('multiplications for 48-8-1: forward', f, '; backward: slope x last', 8, '+ back x picture', 8 * 48, '+ slope x values', 8, '=', 400, '; step', 401, '; nudging every number: 402 forward passes =', 402 * f)


# ---------------------------------------------------------------- a small autodiff for D0.G5 and G6
def fit(forward, P, X, y, steps, rate, batch, seed):
    """Adam on parameters P (dict), forward(P, X) returns answer and a function that maps d loss/d answer to gradients"""
    d = np.random.default_rng(seed)
    M, V = {k: np.zeros_like(v) for k, v in P.items()}, {k: np.zeros_like(v) for k, v in P.items()}
    for i in range(1, steps + 1):
        j = d.integers(0, len(X), batch)
        a, back = forward(P, X[j])
        G = back(2 * (a - y[j]) / batch)
        for k in P:
            M[k], V[k] = .9 * M[k] + .1 * G[k], .999 * V[k] + .001 * G[k] ** 2
            P[k] = P[k] - rate * (M[k] / (1 - .9 ** i)) / (np.sqrt(V[k] / (1 - .999 ** i)) + 1e-8)
    return P


CENTRES = (np.arange(16) * 20 + 10 - MIDDLE) / UNIT


def soft(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def sliding(P, X):
    """A filter 3 pixels wide on three colours, F filters, ReLU, one score per pixel, softmax, then the average place"""
    B, F = len(X), P['f'].shape[0]
    Z = np.pad(X.reshape(B, 3, 16) - .45, ((0, 0), (0, 0), (1, 1)), mode='edge')
    N = np.stack([Z[:, :, i:i + 3] for i in range(16)], 1).reshape(B, 16, 9)         # the 9 numbers that the filter sees at each place
    U = N @ P['f'].T + P['b']
    H = np.maximum(0, U)
    s = H @ P['o']
    w = soft(s)
    a = w @ CENTRES

    def back(g):
        ds = g[:, None] * w * (CENTRES - a[:, None])
        dH = ds[:, :, None] * P['o'] * (U > 0)
        return {'o': np.einsum('bi,bif->f', ds, H), 'f': np.einsum('bif,bik->fk', dH, N), 'b': dH.sum((0, 1))}
    return a, back


def attention(P, X):
    """One question to 16 pixels: key = K (colour), score = q.k / sqrt(d), values = the places. q and K are learned."""
    B = len(X)
    C = X.reshape(B, 3, 16).transpose(0, 2, 1) - .45
    d = P['q'].shape[0]
    k = C @ P['K'].T
    s = k @ P['q'] / np.sqrt(d)
    w = soft(s)
    a = w @ CENTRES

    def back(g):
        ds = g[:, None] * w * (CENTRES - a[:, None]) / np.sqrt(d)
        return {'q': np.einsum('bi,bid->d', ds, k), 'K': np.einsum('bi,d,bic->dc', ds, P['q'], C)}
    return a, back


@section
def g5():
    """Sliding filters against the dense network, trained everywhere and only on the left half. 30 starts, Adam, batches of 16"""
    for cups in ('red', 'four colours'):
        for places in ('everywhere', 'left half'):
            T = tests(cups, places)
            r = {k: [] for k in KINDS}
            for s in range(1, 31):
                X, t = examples(cups, 400, s, places)
                d = np.random.default_rng(s)
                F = 4
                P = {'f': d.normal(0, .5, (F, 9)), 'b': np.zeros(F), 'o': d.normal(0, 1, F)}
                P = fit(sliding, P, X, (t - MIDDLE) / UNIT, 2500, 0.02, 16, s)
                for k in KINDS:
                    r[k].append(np.abs(sliding(P, T[k][0])[0] * UNIT + MIDDLE - T[k][1]).mean())
            print('sliding, 4 filters,', 4 * 9 + 4 + 4, 'numbers |', cups, places, {k: spread(v) for k, v in r.items()})
            OUT.setdefault('g5', {})[f'{cups} {places}'] = {k: spread(v) for k, v in r.items()}
            nets, X, t, _ = train(cups, 8, places=places)
            OUT['g5'][f'{cups} {places}, 8 neurons'] = {k: spread(nets.miss(*T[k])) for k in KINDS}
            print('   dense, 8 neurons, 401 numbers', OUT['g5'][f'{cups} {places}, 8 neurons'])


@section
def g6():
    """One attention step over the 16 pixels"""
    for places in ('everywhere', 'left half'):
        T = tests('red', places)
        r = {k: [] for k in KINDS}
        for s in range(1, 31):
            X, t = examples('red', 400, s, places)
            d = np.random.default_rng(s)
            P = {'q': d.normal(0, 1, 4), 'K': d.normal(0, 1, (4, 3))}
            P = fit(attention, P, X, (t - MIDDLE) / UNIT, 2500, 0.02, 16, s)
            for k in KINDS:
                r[k].append(np.abs(attention(P, T[k][0])[0] * UNIT + MIDDLE - T[k][1]).mean())
            if s == 1 and places == 'everywhere':
                p = np.array(K.picture_of(190, K.COLOURS['red']))[None]
                C = p.reshape(1, 3, 16).transpose(0, 2, 1) - .45
                sc = (C @ P['K'].T @ P['q'] / 2)[0]
                print('cup at 190: scores', sc.round(2), 'weights', soft(sc).round(3), 'answer', attention(P, p)[0] * UNIT + MIDDLE)
                print('colour direction q.K/2', (P['q'] @ P['K'] / 2).round(2))
                OUT['g6_example'] = dict(scores=sc.round(3).tolist(), weights=soft(sc).round(4).tolist())
        print('attention, 16 numbers, trained', places, {k: spread(v) for k, v in r.items()})
        OUT.setdefault('g6', {})[places] = {k: spread(v) for k, v in r.items()}
    z = np.array([2., 1., 0.])
    print('softmax of 2, 1, 0', soft(z), 'cross-entropy if the first is right', -np.log(soft(z)[0]), 'if the last is right', -np.log(soft(z)[2]))


@section
def g3_net():
    """Largest stable learning rate of the one sum over 48 numbers"""
    X, t = examples('red', 400, 1)
    A = np.c_[X, np.ones(400)]
    l = np.linalg.eigvalsh(2 * A.T @ A / 400)
    n2 = (A ** 2).sum(1)
    print('curvature', l[-1], l[0], 'limit for steps with all pictures', 2 / l[-1], '; size of one picture |x|^2+1', n2.min().round(1), n2.max().round(1), 'limit for one picture 1/|x|^2', 1 / n2.max(), 1 / n2.min(), 'condition', l[-1] / l[0])
    T = tests('red')
    for rate in (0.0001, 0.001, 0.003, 0.01, 0.03, 0.05, 0.08, 0.09, 0.1, 0.11, 0.12, 0.15, 0.2):
        with np.errstate(all='ignore'):
            nets, _, _, _ = train('red', 0, 400, 20, rate)
            m = nets.miss(*T['same kind'])
        ok = np.isfinite(m) & (m < 1e6)
        print('  rate', rate, 'after 20 rounds', spread(m[ok]) if ok.any() else None, 'too large in', int((~ok).sum()), 'of 30')


if __name__ == '__main__':
    path = os.path.join(HERE, 'D0_numbers.json')
    if os.path.exists(path):
        OUT.update(json.load(open(path)))
    for name in sys.argv[1:] or SECTIONS:
        print(f'\n== {name}: {SECTIONS[name].__doc__ or ""}')
        SECTIONS[name]()
    json.dump(OUT, open(path, 'w'), indent=1)
