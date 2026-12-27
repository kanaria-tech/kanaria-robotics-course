"""Small networks that plan on a grid (topic C5.8), without any library for learning. Used by C5_part2_numbers_all.py and by the pictures.

Two pupils:
  the walker   sees 13 x 13 squares around itself and the direction to the goal, and chooses one of 8 steps
  the guesser  sees a rough picture of the whole map and answers: how much longer than the straight way is the rest of the way?
The teacher of both is Dijkstra's algorithm, which knows every shortest way.
Train five of each: python C5/C5_part2_learned_planning.py       (keeps them in C5/intermediate/)"""

import os, sys

for v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ.setdefault(v, '1')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math, heapq, time
import numpy as np
from numba import njit

pi = math.pi
DX = np.array([1, 1, 0, -1, -1, -1, 0, 1])
DY = np.array([0, 1, 1, 1, 0, -1, -1, -1])
N = 32  # squares along one side of a map
HP = 6  # the walker sees 6 squares in every direction
SEEDS = 5


@njit(cache=True)
def field(f, gx, gy):
    """Dijkstra from the goal: length of the shortest way from every square, no cutting of corners"""
    H, W = f.shape
    D = np.full((H, W), 1e9)
    D[gy, gx] = 0
    q = [(0.0, gy * W + gx)]
    while len(q):
        d, c = heapq.heappop(q)
        y, x = c // W, c % W
        if d > D[y, x]:
            continue
        for k in range(8):
            a, b = x + DX[k], y + DY[k]
            if a < 0 or b < 0 or a >= W or b >= H or not f[b, a]:
                continue
            if DX[k] != 0 and DY[k] != 0 and not (f[y, a] and f[b, x]):
                continue
            v = d + math.hypot(DX[k], DY[k])
            if v < D[b, a] - 1e-9:
                D[b, a] = v
                heapq.heappush(q, (v, b * W + a))
    return D


@njit(cache=True)
def search(f, sx, sy, gx, gy, h):
    """A* with any guess h[y, x]. A finished square is opened again when a shorter way to it turns up: only then the
    rule "guess at most w times the truth, so way at most w times the shortest" is certain. Returns looked-at squares, length"""
    H, W = f.shape
    G = np.full((H, W), 1e18)
    G[sy, sx] = 0
    closed = np.zeros((H, W), np.bool_)
    q = [(h[sy, sx], 0.0, sy * W + sx)]
    n = 0
    while len(q):
        _, g, c = heapq.heappop(q)
        y, x = c // W, c % W
        if g > G[y, x] + 1e-12:
            continue
        if closed[y, x]:
            continue
        closed[y, x] = True
        n += 1
        if x == gx and y == gy:
            return n, g
        for k in range(8):
            a, b = x + DX[k], y + DY[k]
            if a < 0 or b < 0 or a >= W or b >= H or not f[b, a]:
                continue
            if DX[k] != 0 and DY[k] != 0 and not (f[y, a] and f[b, x]):
                continue
            v = g + math.hypot(DX[k], DY[k])
            if v < G[b, a] - 1e-9:
                G[b, a] = v
                closed[b, a] = False
                heapq.heappush(q, (v + h[b, a], v, b * W + a))
    return n, 1e18


def ok(f, x, y, k):
    a, b = x + DX[k], y + DY[k]
    return bool(f[b, a] and (not (DX[k] and DY[k]) or (f[y, a] and f[b, x])))


def boxes(r, n=N, m=13):
    """13 boxes of random size at random places"""
    f = np.ones((n, n), bool)
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    for _ in range(m):
        w, h = r.integers(2, 7, 2)
        x, y = r.integers(1, n - 3, 2)
        f[y : y + h, x : x + w] = False
    return f


def rooms(r, n=N):
    """long walls with one door each: another kind of world"""
    f = np.ones((n, n), bool)
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    x = int(r.integers(5, 8))
    s = int(r.integers(2))
    while x < n - 4:
        f[:, x] = False
        y = int(r.integers(2, 7)) if s else int(r.integers(n - 8, n - 4))
        f[y : y + 3, x] = True
        s = 1 - s
        x += int(r.integers(5, 8))
    return f


def library(r=None):
    from C5_shared_planning_library import lib

    f = lib().copy()
    f[0] = f[-1] = False
    f[:, 0] = f[:, -1] = False
    return f


def task(r, mk, dmin=18):
    """a map, a start and a goal at least 18 squares apart, with a way between them"""
    while True:
        f = mk(r)
        c = np.argwhere(f)
        a, b = c[r.integers(len(c))], c[r.integers(len(c))]
        if np.hypot(*(a - b)) < dmin:
            continue
        D = field(f, int(b[1]), int(b[0]))
        if D[a[0], a[1]] < 1e8:
            return f, (int(a[1]), int(a[0])), (int(b[1]), int(b[0])), D


def feat(f, pts, g):
    F_ = np.pad(~f, HP, constant_values=True)
    o = np.zeros((len(pts), (2 * HP + 1) ** 2 + 3), np.float32)
    for i, (x, y) in enumerate(pts):
        d = math.hypot(g[0] - x, g[1] - y) + 1e-9
        o[i, :-3] = F_[y : y + 2 * HP + 1, x : x + 2 * HP + 1].ravel()
        o[i, -3:] = ((g[0] - x) / d * 2, (g[1] - y) / d * 2, min(d / 16, 2))
    return o


class MLP:
    def __init__(s, sz, seed=0):
        r = np.random.default_rng(seed)
        s.W = [(r.standard_normal((a, b)) * math.sqrt(2 / a)).astype(np.float32) for a, b in zip(sz, sz[1:])]
        s.B = [np.zeros(b, np.float32) for b in sz[1:]]
        s.m = [np.zeros_like(p) for p in s.W + s.B]
        s.v = [np.zeros_like(p) for p in s.W + s.B]
        s.t = 0

    def f(s, x):
        s.a = [x]
        for i, (w, b) in enumerate(zip(s.W, s.B)):
            x = x @ w + b
            x = np.maximum(x, 0) if i < len(s.W) - 1 else x
            s.a.append(x)
        return x

    def step(s, g, lr):
        n = len(s.W)
        gw, gb = [None] * n, [None] * n
        for i in range(n - 1, -1, -1):
            gw[i] = s.a[i].T @ g
            gb[i] = g.sum(0)
            if i:
                g = (g @ s.W[i].T) * (s.a[i] > 0)
        s.t += 1
        for p, q, m, v in zip(s.W + s.B, gw + gb, s.m, s.v):
            m *= 0.9
            m += 0.1 * q
            v *= 0.999
            v += 0.001 * q * q
            p -= lr * (m / (1 - 0.9**s.t)) / (np.sqrt(v / (1 - 0.999**s.t)) + 1e-7)

    def size(s):
        return sum(w.size for w in s.W + s.B)


def train(net, Xd, Y, ep, lr, loss, bs=512, seed=0):
    r = np.random.default_rng(seed)
    n = len(Xd)
    for e in range(ep):
        o = r.permutation(n)
        l = lr * (0.5 * (1 + math.cos(pi * e / ep)) + 0.02)
        for i in range(0, n - bs, bs):
            j = o[i : i + bs]
            q, g = loss(net.f(Xd[j]), Y[j])
            net.step((g / bs).astype(np.float32), l)


def ce(z, y):
    p = np.exp(z - z.max(1, keepdims=True))
    p /= p.sum(1, keepdims=True)
    return 0, p - (p * y) / ((p * y).sum(1, keepdims=True) + 1e-9)  # every best direction counts as right


def rays(f, p, g, n=12):
    H, W = f.shape
    t = (np.arange(n) + 0.5) / n
    x = np.clip((p[:, [0]] + (g[0] - p[:, [0]]) * t), 0, W - 1).round().astype(int)
    y = np.clip((p[:, [1]] + (g[1] - p[:, [1]]) * t), 0, H - 1).round().astype(int)
    return (~f)[y, x].astype(np.float32)


def octile(f, g):
    yy, xx = np.mgrid[0 : f.shape[0], 0 : f.shape[1]]
    dx, dy = np.abs(xx - g[0]), np.abs(yy - g[1])
    return np.maximum(dx, dy) + (2**0.5 - 1) * np.minimum(dx, dy)


def hfeat(f, g):
    yy, xx = np.mgrid[0:N, 0:N]
    p = np.stack([xx.ravel(), yy.ravel()], 1)
    po = (~f).reshape(8, 4, 8, 4).mean((1, 3)).ravel().astype(np.float32)
    oc = octile(f, g).ravel()
    return (
        np.concatenate(
            [p / N, np.tile(np.array(g) / N, (len(p), 1)), (oc / N)[:, None], np.stack([(g[0] - p[:, 0]) / N, (g[1] - p[:, 1]) / N], 1), rays(f, p, g), np.tile(po, (len(p), 1))], 1
        ).astype(np.float32),
        oc,
    )


FILE = lambda kind, seed: ROOT + f'/C5/intermediate/part2_{kind}_{seed}.npz'
MAPS_W, MAPS_G = 4000, 5000  # maps for the training of a walker and of a guesser, 50 places on each


def make(job):
    kind, seed = job
    t = time.time()
    r = np.random.default_rng([seed, 11])
    XX, YY = [], []
    if kind == 'walker':
        for _ in range(MAPS_W):
            f, s, g, D = task(r, boxes)
            c = [(int(x), int(y)) for y, x in np.argwhere((D < 1e8) & (D > 0))]
            c = [c[i] for i in r.permutation(len(c))[:50]]
            XX.append(feat(f, c, g))
            y_ = np.zeros((len(c), 8), np.float32)
            for i, (x, y) in enumerate(c):
                v = np.array([D[y + DY[k], x + DX[k]] + math.hypot(DX[k], DY[k]) if ok(f, x, y, k) else 1e9 for k in range(8)])
                y_[i] = v < v.min() + 1e-6
            YY.append(y_)
        X, Y = np.concatenate(XX), np.concatenate(YY)
        net = MLP([X.shape[1], 160, 96, 8], seed)
        train(net, X, Y, 14, 0.002, ce, seed=seed)
    else:  # guesser: 17 boxes on every map
        for _ in range(MAPS_G):
            f, s, g, D = task(r, lambda r: boxes(r, N, 17))
            F_, oc = hfeat(f, g)
            d = D.ravel()
            i = np.flatnonzero((d < 1e8) & (oc > 2))
            i = i[r.permutation(len(i))[:50]]
            XX.append(F_[i])
            YY.append((d[i] / oc[i] - 1) * 4)
        X, Y = np.concatenate(XX), np.concatenate(YY).astype(np.float32)[:, None]
        net = MLP([X.shape[1], 128, 64, 1], seed)
        train(net, X, Y, 12, 0.002, lambda z, y: (0, 2 * (z - y)), seed=seed)
    np.savez(FILE(kind, seed), *net.W, *net.B, n=len(X))
    print(kind, seed, 'examples', len(X), 'numbers in the network', net.size(), f'{time.time() - t:.0f} s', flush=True)
    return len(X), net.size()


def load(kind, seed=0):
    z = np.load(FILE(kind, seed))
    m = (len(z.files) - 1) // 2
    n = MLP([1, 1])
    n.W = [z[f'arr_{i}'] for i in range(m)]
    n.B = [z[f'arr_{i}'] for i in range(m, 2 * m)]
    n.examples = int(z['n'])
    return n


def walk(net, f, s, g):
    """let the walker go. Returns arrived, hits, circles or steps (too many), and its way"""
    p = [s]
    seen = {}
    while len(p) < 2 * (f.shape[0] + f.shape[1]):
        x, y = p[-1]
        if (x, y) == g:
            return 'arrived', p
        k = int(net.f(feat(f, [(x, y)], g))[0].argmax())
        if not ok(f, x, y, k):
            return 'hits', p + [(x + DX[k] * 0.45, y + DY[k] * 0.45)]
        n = (x + int(DX[k]), y + int(DY[k]))
        seen[n] = seen.get(n, 0) + 1
        if seen[n] >= 3:
            return 'circles', p
        p.append(n)
    return 'steps', p


def learned_guess(net, f, g):
    """guess of the network for every square, never below the straight way in 8 directions"""
    F_, oc = hfeat(f, g)
    return (oc * (1 + np.maximum(0, net.f(F_)[:, 0]) / 4)).reshape(N, N)


if __name__ == '__main__':
    import multiprocessing as mp

    with mp.get_context('fork').Pool(5) as p:
        p.map(make, [(k, s) for k in ('walker', 'guesser') for s in range(SEEDS)], chunksize=1)
