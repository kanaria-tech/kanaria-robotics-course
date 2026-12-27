import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part1_numbers.json'
J = {}


def dump():
    j = json.load(open(JP)) if os.path.exists(JP) else {}
    j.update(J)
    json.dump(j, open(JP, 'w'), default=float)


BIG = os.environ.get('BIG') == '1'
COL = ['red', 'green', 'violet'] + (['yellow', 'blue', 'pink'] if BIG else [])
SHP = ['cup', 'ball', 'box'] + (['bottle', 'star'] if BIG else [])
RGB3 = {
    'red': (0.86, 0.22, 0.17),
    'green': (0.18, 0.62, 0.36),
    'violet': (0.42, 0.30, 0.80),
    'yellow': (0.96, 0.80, 0.20),
    'blue': (0.12, 0.45, 0.88),
    'pink': (0.95, 0.55, 0.72),
}


def icon(c, x, y, s, shape, col, a=1):
    """draws one thing of size s with the centre x, y"""
    k = c.c
    dark = tuple(v * 0.72 for v in col)
    lite = tuple(min(1, v * 1.18 + 0.06) for v in col)
    if shape == 'ball':
        c.circ(x, y, s * 0.46, fill=col)
        c.circ(x - s * 0.14, y - s * 0.15, s * 0.12, fill=lite)
    elif shape == 'box':
        c.rrect(x - s * 0.44, y - s * 0.28, s * 0.70, s * 0.70, s * 0.03, fill=col)
        poly(c, [(x - s * 0.44, y - s * 0.28), (x - s * 0.26, y - s * 0.44), (x + s * 0.44, y - s * 0.44), (x + s * 0.26, y - s * 0.28)], lite)
        poly(c, [(x + s * 0.26, y - s * 0.28), (x + s * 0.44, y - s * 0.44), (x + s * 0.44, y + s * 0.24), (x + s * 0.26, y + s * 0.42)], dark)
    elif shape == 'bottle':
        c.rrect(x - s * 0.20, y - s * 0.12, s * 0.40, s * 0.56, s * 0.07, fill=col)
        c.rrect(x - s * 0.08, y - s * 0.40, s * 0.16, s * 0.32, s * 0.02, fill=col)
        c.rrect(x - s * 0.09, y - s * 0.46, s * 0.18, s * 0.09, s * 0.02, fill=dark)
    elif shape == 'star':
        poly(c, [(x + s * (0.46 if i % 2 == 0 else 0.20) * s_(i * pi / 5), y - s * (0.46 if i % 2 == 0 else 0.20) * c_(i * pi / 5)) for i in range(10)], col)
    else:
        c.circ(x + s * 0.27, y - s * 0.02, s * 0.17, stroke=col, w=max(1, s * 0.085))
        poly(c, [(x - s * 0.40, y - s * 0.38), (x + s * 0.26, y - s * 0.38), (x + s * 0.18, y + s * 0.42), (x - s * 0.32, y + s * 0.42)], col)
        k.save()
        k.translate(x - s * 0.07, y - s * 0.38)
        k.scale(1, 0.22)
        c.circ(0, 0, s * 0.33, fill=dark)
        k.restore()


def picture(r, shape, cname, px=24, ns=0.06):
    b = r.uniform(0.55, 0.97)
    q = 6
    c = Cv(px * q, px * q)
    a = c.arr()
    a[:] = int(255 * b)
    c = from_arr(a)
    l = r.uniform(0.72, 1.12)
    col = tuple(np.clip(np.array(RGB3[cname]) * l + r.normal(size=3) * 0.03, 0, 1))
    icon(c, px * q * (0.5 + r.uniform(-0.10, 0.10)), px * q * (0.5 + r.uniform(-0.10, 0.10)), px * q * r.uniform(0.58, 0.88), shape, col)
    im = cv2.resize(c.arr(), (px, px), interpolation=cv2.INTER_AREA) / 255.0
    return np.clip(im + r.normal(size=im.shape) * ns, 0, 1)


CL = [(c, s) for s in SHP for c in COL]
HOLD = CL.index(('violet', 'cup'))
WORDS = COL + SHP
BOW = np.array([[1.0 if w in cl else 0.0 for w in WORDS] for cl in CL])


def data(n, seed, ns=0.06):
    f = f'/tmp/robotics/D1/pics{int(BIG)}_{n}_{seed}_{ns}.npz'
    if not os.path.exists(f):
        r = np.random.default_rng(seed)
        X = np.array([[picture(r, s, c, ns=ns) for _ in range(n)] for c, s in CL], np.float32)
        np.savez(f, X=X)
    return np.load(f)['X']


def train(X, steps=700, seed=0, d=2, H=48, wd=1e-4, rec=None, every=1):
    r = np.random.default_rng(seed)
    tr = [i for i in range(len(CL)) if i != HOLD]
    D = X.shape[2] * X.shape[3] * 3
    mu = X[tr].mean((0, 1)).ravel()
    Z = X.reshape(len(CL), -1, D) - mu
    W = {'A': r.normal(size=(D, H)) * 0.02, 'a': np.zeros(H), 'B': r.normal(size=(H, d)) * 0.6, 'b': np.zeros(d), 'T': r.normal(size=(len(WORDS), d)) * 0.9}
    m = {k: np.zeros_like(v) for k, v in W.items()}
    v = {k: np.zeros_like(q) for k, q in W.items()}
    for it in range(steps):
        if rec is not None and it % every == 0:
            rec.append((it, enc(W, X, mu)[:, :14].copy(), (BOW @ W['T']).copy(), W['T'].copy()))
        n_ = len(tr)
        y = np.repeat(np.arange(n_), 12)
        xb = np.concatenate([Z[tr[k]][r.integers(0, Z.shape[1], 12)] for k in range(n_)])
        h = np.tanh(xb @ W['A'] + W['a'])
        p = h @ W['B'] + W['b']
        Bt = BOW[tr]
        t = Bt @ W['T']
        df = p[:, None] - t[None]
        L = -(df**2).sum(-1) / 0.35
        P1 = np.exp(L - L.max(1, keepdims=True))
        P1 /= P1.sum(1, keepdims=True)
        P2 = np.exp(L - L.max(0, keepdims=True))
        P2 /= P2.sum(0, keepdims=True)
        Y = np.eye(n_)[y]
        G = (P1 - Y) / len(y) + (P2 - Y / 12) / n_ * 0.5
        g_ = -2 * df / 0.35 * G[..., None]
        gp = g_.sum(1)
        gt = -g_.sum(0)
        gB = h.T @ gp
        gh = gp @ W['B'].T * (1 - h * h)
        gr = {'A': xb.T @ gh + wd * W['A'], 'a': gh.sum(0), 'B': gB + 1e-3 * W['B'], 'b': gp.sum(0), 'T': Bt.T @ gt + 1e-2 * W['T']}
        for k in W:
            m[k] = 0.9 * m[k] + 0.1 * gr[k]
            v[k] = 0.99 * v[k] + 0.01 * gr[k] ** 2
            W[k] = W[k] - 0.006 * (m[k] / (1 - 0.9 ** (it + 1))) / (np.sqrt(v[k] / (1 - 0.99 ** (it + 1))) + 1e-8)
    return W, mu


def enc(W, X, mu):
    Z = X.reshape(*X.shape[:2], -1) - mu
    return np.tanh(Z @ W['A'] + W['a']) @ W['B'] + W['b']


def test(W, mu, X):
    p = enc(W, X, mu)
    t = BOW @ W['T']
    D = ((p[:, :, None] - t) ** 2).sum(-1)
    return (D.argmin(-1) == np.arange(len(CL))[:, None]).mean(1)


if do('num'):
    X = data(300, 1)
    Xt = data(200, 2)
    best = None
    for s in range(6):
        W, mu = train(X, 900, s)
        a = test(W, mu, Xt)
        print(s, np.round(a, 3), 'unseen', a[HOLD], 'min seen', np.delete(a, HOLD).min().round(3))

# FIGURE D1_part1_slide33_topic6_words.gif
#        D1, part 1, slide 33 "Words and pictures on one map" | topic D1.6 Finding things by name | book: Figure 26.13 (page 404)
#        only this one: python3 D1/D1_part1_find_things_by_words.py gif
if do('gif'):
    SEED = int(os.environ.get('SD', '0'))
    X = data(300, 1)
    Xt = data(200, 2)
    rec = []
    W, mu = train(X, 900, SEED, rec=rec, wd=1e-2)
    a = test(W, mu, Xt)
    print('chosen', np.round(a, 3))
    J['words'] = {'acc': a.tolist(), 'hold': HOLD, 'cl': [' '.join(c) for c in CL]}
    dump()
    idx = [0] * 8 + [int(x) for x in np.unique(np.round(np.geomspace(1, len(rec) - 1, 70)).astype(int))]
    T_ = rec[-1][2]
    cc = T_.mean(0)
    U = np.linalg.svd(T_ - cc)[2]
    U = U * np.array([[1], [np.linalg.det(U)]])
    W_, H_ = 1240, 640
    f = lambda p: (p - cc) @ U.T
    Tf = f(T_)
    lo, hi = Tf.min(0), Tf.max(0)
    sc = min((W_ - 250) / (hi - lo)[0], (H_ - 190) / (hi - lo)[1])
    mid = (lo + hi) / 2
    print('spread', (hi - lo) * sc)
    fr = []
    px = lambda p: (W_ / 2 + (f(p)[0] - mid[0]) * sc, H_ / 2 + 22 - (f(p)[1] - mid[1]) * sc)
    for i in idx:
        it, p, t, _ = rec[i]
        c = Cv(W_, H_)
        c.rrect(1, 1, W_ - 2, H_ - 2, 18, fill=LT)
        for j, (cn, s) in enumerate(CL):
            x0, y0 = px(t[j])
            for q in p[j][:11]:
                x, y = px(q)
                if 20 < x < W_ - 20 and 70 < y < H_ - 20:
                    c.line([(x, y), (x0, y0)], RGB3[cn], 1.5, 0.25)
                    icon(c, x, y, 32, s, RGB3[cn])
        for j, (cn, s) in enumerate(CL):
            x, y = px(t[j])
            w = 146
            un = j == HOLD
            x = min(max(x, w / 2 + 6), W_ - w / 2 - 6)
            y = min(max(y, 84), H_ - 26)
            c.rrect(x - w / 2, y - 19, w, 38, 19, fill=WHITE, stroke=ACT if un else INK, lw=4 if un else 2)
            c.text(x, y + 8, f'{cn} {s}', 25, ACT if un else INK, True, 'c')
        c.rrect(1, 1, W_ - 2, 62, 18, fill=LT)
        c.text(24, 44, f'training step {it}', 34, INK, True)
        c.text(W_ - 24, 44, 'orange frame: never shown in training', 28, ACT, True, 'r')
        fr.append(c.arr())
    write_gif([fr[-1]] * 24 + fr + [fr[-1]] * 4, GIF + 'D1_part1_slide33_topic6_words.gif', 11, 160)
if do('pick'):
    X = data(300, 1)
    Xt = data(200, 2)
    for s in range(26):
        W, mu = train(X, 900, s, wd=1e-2)
        a = test(W, mu, Xt)
        t = BOW @ W['T']
        D = np.sqrt(((t[:, None] - t) ** 2).sum(-1)) + 1e9 * np.eye(9)
        U = np.linalg.svd(t - t.mean(0))[2]
        q = t @ U.T
        r_ = q.max(0) - q.min(0)
        print(s, 'unseen', a[HOLD].round(2), 'seen', np.delete(a, HOLD).min().round(2), 'sep', (D.min() / r_.max()).round(3), 'asp', (r_[1] / r_[0]).round(2))
if do('gen'):
    X = data(300, 1)
    Xt = data(150, 2)
    o = []
    for s in range(12):
        W, mu = train(X, 900, s, d=8, wd=3e-3)
        a = test(W, mu, Xt)
        o.append((float(a[HOLD]), float(np.delete(a, HOLD).mean())))
    J['gen' + str(int(BIG))] = o
    dump()
    print(BIG, np.round(np.mean(o, 0), 3), np.round(o, 2).tolist())
if do('thr'):
    # how sure is sure enough? score = nearness to the words; harder pictures
    X = data(300, 1)
    W, mu = train(X, 900, 2, d=8, wd=3e-3)
    Xt = data(400, 5, ns=0.42)
    p = enc(W, Xt, mu)
    t = BOW @ W['T']
    k = CL.index(('red', 'cup'))
    D = ((p[:, :, None] - t) ** 2).sum(-1)
    L = -D / 0.35
    P_ = np.exp(L - L.max(-1, keepdims=True))
    P_ /= P_.sum(-1, keepdims=True)
    s = P_[..., k]
    good = s[k]
    bad = np.delete(s, k, 0).ravel()
    ths = np.linspace(0.02, 0.98, 25)
    f = [float((good > x).mean()) for x in ths]
    b = [float((bad > x).mean() * len(bad) / len(good)) for x in ths]
    J['thr'] = {'t': ths.tolist(), 'found': f, 'wrong': b, 'ng': len(good), 'nb': len(bad)}
    dump()
    print(np.round(f, 3), np.round(b, 3))

# FIGURE D1_part1_slide31_topic6_opener.gif
#        D1, part 1, slide 31 "Find it by its name" | topic D1.6 Finding things by name
#        only this one: python3 D1/D1_part1_find_things_by_words.py o6
if do('o6'):
    S = Scene(760, 760, 46, ss=2)
    S.look((0.0, -0.60, 0.86), (0.0, 0.035, 0.03))
    im = S.rgb(DKB)
    z, bid, _ = S.raw()
    im = im.copy()
    im[z > 1.35] = DKB
    fr = []
    dim = (im * 0.42 + np.array([20, 28, 36]) * 0.4).astype(np.uint8)
    dim[z > 1.35] = DKB
    for txt, names, col in (
        ('red cup', ['mug'], PALC['mug']),
        ('something to eat', ['orange', 'banana', 'cereal'], PALC['orange']),
        ('a cup', ['mug', 'mug2'], PALC['mug2']),
        ('the can', ['can'], PALC['can']),
    ):
        m = np.isin(bid, [S.bid(n) for n in names])
        e = cv2.dilate(m.astype(np.uint8), np.ones((7, 7))) - m.astype(np.uint8)
        on = dim.copy()
        on[m] = np.clip(im[m] * 1.08, 0, 255)
        on[e > 0] = np.clip(np.array(col) * 0.7 + 76, 0, 255)
        n = len(txt)
        for k in list(range(1, n + 1)) + [n] * 18:
            full = k == n and len(fr) > 0
            q = min(1, max(0, (len([0 for _ in ()]))))
            base = on if (k == n) else (im * 0.85 + np.array(DKB) * 0.15).astype(np.uint8)
            c = from_arr(base.copy())
            c.rrect(60, 40, 640, 76, 38, fill=WHITE)
            c.text(96, 91, txt[:k], 42, INK, True)
            c.c.set_font_size(42)
            w = c.c.text_extents(txt[:k])[4] + 4
            c.line([(100 + w, 58), (100 + w, 98)], THINK, 4) if k < n else None
            fr.append(c.arr())
    j = len('red cup') + 2
    write_gif(fr[j:] + fr[:j], GIF + 'D1_part1_slide31_topic6_opener.gif', 9, 200)

# FIGURE D1_part1_slide32_topic6_openlist.png
#        D1, part 1, slide 32 "A fixed list, or any words" | topic D1.6 Finding things by name
#        only this one: python3 D1/D1_part1_find_things_by_words.py openlist
if do('openlist'):
    W, H = 1240, 560
    c = Cv(W, H)
    panel(c, 0, 600, H, 'A fixed list', 'one row for each name that was trained', INK)
    panel(c, 640, 600, H, 'Open words', 'any words, compared with the picture', INK)
    for i, (n, v) in enumerate((('cup', 0.93), ('banana', 0.04), ('orange', 0.02), ('bottle', 0.01))):
        y = 128 + i * 78
        c.text(30, y + 34, n, 34, INK, True)
        c.rrect(190, y + 4, 300, 40, 8, fill=WHITE)
        c.rrect(190, y + 4, max(6, 300 * v), 40, 8, fill=SENSE if i == 0 else GRY)
        c.text(510, y + 36, f'{100*v:.0f}%', 32, INK)
    c.text(30, 488, '“the cup with the broken handle”', 31, ACT, True)
    c.text(30, 528, 'has no row: it cannot be asked for', 29, ACT)
    for i, (n, v, g_) in enumerate(
        (('a cup', 0.71, 1), ('the red one near the banana', 0.66, 1), ('a cup with a broken handle', 0.12, 0), ('something to drink from', 0.58, 1))
    ):
        y = 128 + i * 78
        c.text(670, y + 20, '“' + n + '”', 31, INK, True)
        c.rrect(670, y + 32, 440, 22, 8, fill=WHITE)
        c.rrect(670, y + 32, 440 * v, 22, 8, fill=SENSE if g_ else GRY)
        c.text(1210, y + 54, f'{v:.2f}', 30, INK, False, 'r')
    c.text(670, 488, 'Every sentence gets a score.', 31, THINK, True)
    c.text(670, 528, 'You choose how much is enough.', 29, THINK)
    x = c.arr()
    cv2.imwrite(AS + 'D1_part1_slide32_topic6_openlist.png', x[..., ::-1])
