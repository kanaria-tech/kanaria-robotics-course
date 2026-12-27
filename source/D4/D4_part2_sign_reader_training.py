"""data and training for exercise 2: arrows as 24x24 black-and-white pictures; float, int8 and binary network (numpy only).
The training calculates with 64-bit numbers. answers32() calculates the finished network with 32 bits, as the file of the exercise has them.
Three classes: left, right, and neither left nor right (arrows up and down, spots, stripes, edges, circles, empty pictures)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, cv2, json, sys

N = 24
ARROW = np.array([(-0.34, 0), (-0.02, -0.32), (-0.02, -0.13), (0.34, -0.13), (0.34, 0.13), (-0.02, 0.13), (-0.02, 0.32)])  # points left, unit board -.5...5
UP = ARROW @ np.array([[0, 1], [1, 0.0]])


def draw(pts, r, S=96, ang=8, shift=0.09, sc=(0.85, 1.12), dirt=True, noise=True):
    a = np.radians(r.uniform(-ang, ang))
    k = r.uniform(*sc)
    M = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) * [[1, 1], [1, 1]]
    sh = np.array([[1, r.uniform(-0.08, 0.08)], [0, 1]])
    p = (pts @ M.T @ sh) * k + r.uniform(-shift, shift, 2)
    im = np.full((S, S), 235, np.uint8)
    cv2.fillPoly(im, [np.int32((p + 0.5) * S * 16)], 25, cv2.LINE_AA, 4)
    if dirt:
        for _ in range(r.integers(0, 5)):
            c = tuple(int(v) for v in r.integers(0, S, 2))
            ax = tuple(int(v) for v in r.integers(3, S // 7, 2))
            cv2.ellipse(im, c, ax, float(r.uniform(0, 180)), 0, 360, int(r.choice([40, 90, 150, 235])), -1, cv2.LINE_AA)
    return im


def nothing(r, S=96):
    k = r.integers(0, 6)
    im = np.full((S, S), int(r.choice([30, 110, 235])), np.uint8)
    if k == 0:
        return draw(UP * [1, r.choice([-1, 1])], r)
    if k == 1:
        for _ in range(r.integers(2, 12)):
            cv2.ellipse(
                im,
                tuple(int(v) for v in r.integers(0, S, 2)),
                tuple(int(v) for v in r.integers(4, S // 3, 2)),
                float(r.uniform(0, 180)),
                0,
                360,
                int(r.integers(0, 255)),
                -1,
            )
    if k == 2:
        w = int(r.integers(6, 30))
        im = np.where((np.add.outer(np.arange(S) * r.uniform(-1, 1), np.arange(S)) // w) % 2 > 0, 235, 25).astype(np.uint8)
    if k == 3:
        x = int(r.integers(5, S - 5))
        im[:, x:] = 25 if r.random() < 0.5 else 235
        im[:, :x] = 110
    if k == 4:
        cv2.circle(im, (S // 2 + int(r.integers(-8, 8)), S // 2 + int(r.integers(-8, 8))), int(r.integers(12, 40)), int(r.choice([25, 235])), -1)
    return im


def bits(im, r=None, noise=True):
    if r is not None and noise:
        im = cv2.GaussianBlur(im, (0, 0), r.uniform(0.6, 3.5))
        im = np.clip(im.astype(float) * r.uniform(0.6, 1.05) + r.uniform(0, 30) + r.normal(size=im.shape) * r.uniform(0, 14), 0, 255)
    if r is not None and noise:
        for _ in range(int(r.integers(0, 3))):
            k = int(r.integers(1, 8))
            q = int(r.integers(0, 60))
            ax = int(r.integers(0, 4))
            im = np.rot90(im, ax).copy()
            im[:k, q : q + int(r.integers(30, 96))] = 60
            im = np.rot90(im, -ax).copy()
    s = cv2.resize(np.float32(im), (N, N), interpolation=cv2.INTER_AREA)
    lo, hi = s.min(), s.max()
    return (s < (lo + hi) / 2) if hi - lo > 40 else np.zeros((N, N), bool)  # dark = 1


def data(n, seed):
    r = np.random.default_rng(seed)
    X = np.zeros((n, N * N), bool)
    Y = np.zeros(n, int)
    for i in range(n):
        y = i % 3
        im = draw(ARROW * [1 if y == 0 else -1, 1], r) if y < 2 else nothing(r)
        b = bits(im, r)
        fl = r.random((N, N)) < r.uniform(0, 0.06)
        X[i] = (b ^ fl).ravel()
        Y[i] = y
    return X, Y


class Adam:
    def __init__(s, ps):
        s.ps = ps
        s.m = [p * 0 for p in ps]
        s.v = [p * 0 for p in ps]
        s.t = 0

    def step(s, gs, lr):
        s.t += 1
        for i, (p, g) in enumerate(zip(s.ps, gs)):
            s.m[i] = 0.9 * s.m[i] + 0.1 * g
            s.v[i] = 0.999 * s.v[i] + 0.001 * g * g
            p -= lr * (s.m[i] / (1 - 0.9**s.t)) / (np.sqrt(s.v[i] / (1 - 0.999**s.t)) + 1e-8)


sgn = lambda x: np.where(x >= 0, 1.0, -1.0)


class MLP:
    """layers with batch norm; mode 'float': ReLU, real weights; 'binary': sign weights and sign activations, straight-through estimator"""

    def __init__(s, sizes, mode, seed=0):
        r = np.random.default_rng(seed)
        s.mode = mode
        s.W = [r.normal(size=(a, b)) / np.sqrt(a) * (1 if mode == 'float' else 1) for a, b in zip(sizes, sizes[1:])]
        s.W = [w if mode == 'float' else r.uniform(-1, 1, w.shape) * 0.1 for w in s.W]
        s.g = [np.ones(b) for b in sizes[1:]]
        s.b = [np.zeros(b) for b in sizes[1:]]
        s.mu = [np.zeros(b) for b in sizes[1:]]
        s.va = [np.ones(b) for b in sizes[1:]]
        s.opt = Adam(s.W + s.g + s.b)
        s.flips = []

    def fwd(s, x, train=False):
        c = []
        L = len(s.W)
        for l in range(L):
            w = sgn(s.W[l]) if s.mode == 'binary' else s.W[l]
            z = x @ w
            if train:
                m, v = z.mean(0), z.var(0) + 1e-5
                s.mu[l] = 0.9 * s.mu[l] + 0.1 * m
                s.va[l] = 0.9 * s.va[l] + 0.1 * v
            else:
                m, v = s.mu[l], s.va[l]
            h = (z - m) / np.sqrt(v)
            u = h * s.g[l] + s.b[l]
            c.append((x, z, h, v, u))
            x = u if l == L - 1 else (sgn(u) if s.mode == 'binary' else np.maximum(u, 0))
        return x, c

    def step(s, X, Y, lr):
        o, c = s.fwd(X, True)
        o = o / (4.0 if s.mode == 'binary' else 1.0)
        p = np.exp(o - o.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        d = p.copy()
        d[np.arange(len(Y)), Y] -= 1
        d /= len(Y)
        d = d / (4.0 if s.mode == 'binary' else 1.0)
        L = len(s.W)
        gW, gg, gb = [0] * L, [0] * L, [0] * L
        for l in range(L - 1, -1, -1):
            x, z, h, v, u = c[l]
            if l < L - 1:
                d = d * ((abs(u) <= 1) if s.mode == 'binary' else (u > 0))
            gg[l] = (d * h).sum(0)
            gb[l] = d.sum(0)
            dh = d * s.g[l]
            dz = (dh - dh.mean(0) - h * (dh * h).mean(0)) / np.sqrt(v)
            w = sgn(s.W[l]) if s.mode == 'binary' else s.W[l]
            gW[l] = x.T @ dz
            d = dz @ w.T
        old = [sgn(w) for w in s.W] if s.mode == 'binary' else None
        s.opt.step(gW + gg + gb, lr)
        if s.mode == 'binary':
            for w in s.W:
                np.clip(w, -1, 1, out=w)
            s.flips.append(sum(int((sgn(w) != o_).sum()) for w, o_ in zip(s.W, old)))

    def acc(s, X, Y):
        return float((s.fwd(X)[0].argmax(1) == Y).mean())


def fit(sizes, mode, X, Y, ep=20, bs=128, lr=2e-3, seed=0, val=None, say=False):
    m = MLP(sizes, mode, seed)
    r = np.random.default_rng(seed + 5)
    X = X.astype(np.float32)
    n = len(X)
    hist = []
    for e in range(ep):
        o = r.permutation(n)
        l = lr * (0.5 + 0.5 * np.cos(np.pi * e / ep)) + 2e-5
        k0 = len(m.flips)
        for i in range(0, n - bs + 1, bs):
            j = o[i : i + bs]
            m.step(X[j], Y[j], l)
        if val:
            hist.append((m.acc(*val), sum(m.flips[k0:])))
        if say and val:
            print(e, hist[-1], flush=True)
    m.hist = hist
    return m


def answers32(m, X):
    """the finished network ('float') as an ordinary program would store and calculate it: batch norm folded into the weights, every number with 32 bits"""
    x = X.astype(np.float32)
    for l in range(len(m.W)):
        k = m.g[l] / np.sqrt(m.va[l])
        x = x @ (m.W[l] * k).astype(np.float32) + (m.b[l] - m.mu[l] * k).astype(np.float32)
        assert x.dtype == np.float32
        x = np.maximum(x, 0) if l < len(m.W) - 1 else x
    return x.argmax(1)


if __name__ == '__main__':
    import time

    t = time.time()
    X, Y = data(30000, 1)
    Xt, Yt = data(6000, 2)
    print('data', time.time() - t)
    np.savez_compressed('/tmp/robotics/D4/signs.npz', X=X, Y=Y, Xt=Xt, Yt=Yt)
    X_, Xt_ = X * 2.0 - 1, Xt * 2.0 - 1
    for sz in ([N * N, 128, 128, 3],):
        for md in ('float', 'binary'):
            t = time.time()
            m = fit(sz, md, X_, Y, ep=15, lr=2e-3 if md == 'float' else 5e-3, val=(Xt_, Yt))
            print(sz, md, [round(h[0], 4) for h in m.hist], 'flips', [h[1] for h in m.hist][-3:], round(time.time() - t), 's', flush=True)
            import pickle

            pickle.dump(m, open(f'/tmp/robotics/D4/net_{md}.pkl', 'wb'))
