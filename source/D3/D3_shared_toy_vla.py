"""Miniature of a VLA for the lecture: picture (24x32, RGB) + word (colour) -> where must the hand go?
Bodies differ in camera (rotation, zoom, colour of the table) and in the coordinate frame of their commands (turned, mirrored, scaled)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import os

os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import numpy as np, jax, jax.numpy as jnp, time, json, sys

H, W = 24, 32
COL = np.array([[0.86, 0.22, 0.16], [0.16, 0.42, 0.85], [0.20, 0.62, 0.30], [0.95, 0.78, 0.15], [0.50, 0.30, 0.72], [0.95, 0.95, 0.95]], np.float32)
NW = 6
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
PX = np.stack([(xx - W / 2 + 0.5) / (W / 2), (yy - H / 2 + 0.5) / (W / 2)], -1)  # -1..1 horizontally


class Body:
    def __init__(s, seed):
        r = np.random.default_rng(100 + seed)
        a = r.uniform(-pi_, pi_)
        s.zoom = r.uniform(0.85, 1.15)
        s.Rc = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) * s.zoom
        s.shift = r.uniform(-0.08, 0.08, 2)
        s.table = r.uniform(0.25, 0.65, 3)
        s.tint = r.uniform(0.8, 1.15, 3)
        b = r.uniform(-pi_, pi_)
        m = r.choice([-1, 1])
        s.A = np.array([[np.cos(b), -np.sin(b)], [np.sin(b), np.cos(b)]]) @ np.diag([1, m])  # command frame (after scaling to the same range)


pi_ = np.pi


def scene(r, n, body, nobj=(2, 5), spread=1.0):
    """n pictures; positions in table coordinates (metres/0.3), returns X uint8, word, Y normalised command, P position"""
    X = np.zeros((n, H, W, 3), np.float32)
    w = np.zeros(n, int)
    Y = np.zeros((n, 2), np.float32)
    P = np.zeros((n, 2), np.float32)
    Q = PX @ np.linalg.inv(body.Rc).T  # table coordinate of every pixel
    for i in range(n):
        im = np.broadcast_to(body.table, (H, W, 3)) * (1 + 0.10 * r.normal()) + 0
        k = r.integers(*nobj)
        cs = r.permutation(NW)[:k]
        ps = []
        while len(ps) < k:
            p = r.uniform([-0.62, -0.42], [0.62, 0.42]) * spread
            if all(np.hypot(*(p - q)) > 0.26 for q in ps):
                ps.append(p)
        im = im.copy()
        for c, p in zip(cs, ps):
            q = Q - body.shift - p
            d = np.maximum(np.abs(q[..., 0]), np.abs(q[..., 1])) if c % 2 else np.hypot(q[..., 0], q[..., 1])
            a = np.clip((0.115 - d) * 18 + 0.5, 0, 1)[..., None]
            im = im * (1 - a) + COL[c] * a
        X[i] = np.clip(im * body.tint * r.uniform(0.85, 1.12) + r.normal(size=im.shape) * 0.025, 0, 1)
        w[i] = cs[0]
        P[i] = ps[0]
        Y[i] = body.A @ ps[0]
    return (X * 255).astype(np.uint8), w, Y, P


SH = [(5, 5, 3, 16), (3, 3, 16, 24), (3, 3, 24, 24)]


def init(seed, nb=1):
    k = jax.random.split(jax.random.PRNGKey(seed), 12)
    p = {}
    for i, s in enumerate(SH):
        p[f'c{i}'] = jax.random.normal(k[i], s) * np.sqrt(2 / (s[0] * s[1] * s[2]))
        p[f'b{i}'] = jnp.zeros(s[3])
    p['film'] = jax.random.normal(k[4], (NW, 24)) * 0.5
    p['h'] = jax.random.normal(k[5], (48, 48)) * 0.15
    p['hb'] = jnp.zeros(48)
    p['out'] = jax.random.normal(k[6], (nb, 48, 2)) * 0.05
    p['ob'] = jnp.zeros((nb, 2))
    return p


gx = (np.arange(W // 2) / (W / 2 - 1) * 2 - 1).astype(np.float32)
gy = (np.arange(H // 2) / (H / 2 - 1) * 2 - 1).astype(np.float32)


def feat(p, x, w):
    x = x.astype(jnp.float32) / 255 - 0.5
    x = x - x.mean((1, 2), keepdims=True)
    for i in range(3):
        x = jax.lax.conv_general_dilated(x, p[f'c{i}'], (2, 2) if i == 0 else (1, 1), 'SAME', dimension_numbers=('NHWC', 'HWIO', 'NHWC')) + p[f'b{i}']
        if i < 2:
            x = jax.nn.relu(x)
    x = x * (1 + p['film'][w])[:, None, None, :]
    n = x.shape[0]
    a = jax.nn.softmax(x.reshape(n, -1, 24) * 2.0, axis=1).reshape(n, H // 2, W // 2, 24)
    f = jnp.concatenate([(a.sum(1) * gx[None, :, None]).sum(1), (a.sum(2) * gy[None, :, None]).sum(1)], 1)
    return jax.nn.relu(f @ p['h'] + p['hb'])


def net(p, x, w, b):
    f = feat(p, x, w)
    return jnp.einsum('ni,nij->nj', f, p['out'][b]) + p['ob'][b]


def loss(p, x, w, b, y):
    return jnp.abs(net(p, x, w, b) - y * 2).mean()


vg = jax.jit(jax.value_and_grad(loss))
pred = jax.jit(net)


@jax.jit
def upd(p, g, m, v, t, lr, mask):
    m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
    v = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, v, g)
    return jax.tree.map(lambda q, a, b, k: q - lr * k * a / (1 - 0.9**t) / (jnp.sqrt(b / (1 - 0.999**t)) + 1e-8), p, m, v, mask), m, v


def err(p, D, b):  # cm on a table where 1 unit = 30 cm
    X, w, Y = D[:3]
    e = np.concatenate([np.asarray(pred(p, X[i : i + 200], w[i : i + 200], np.full(len(X[i : i + 200]), b))) for i in range(0, len(X), 200)]) / 2 - Y
    return np.hypot(*e.T) * 30


def fit(sets, steps, p, lr=2e-3, seed=0, freeze=(), log=None, bs=64):
    """sets: list of (X,w,Y,body index)"""
    r = np.random.default_rng(seed)
    z = jax.tree.map(jnp.zeros_like, p)
    m, v = z, z
    mask = {k: jnp.float32(0.0 if any(k.startswith(f) for f in freeze) else 1.0) for k in p}
    hist = []
    X = np.concatenate([s[0] for s in sets])
    w = np.concatenate([s[1] for s in sets])
    Y = np.concatenate([s[2] for s in sets])
    b = np.concatenate([np.full(len(s[0]), s[3]) for s in sets])
    pr = None
    if any(len(s) > 4 for s in sets):
        q = np.concatenate([np.full(len(s[0]), s[4] / len(s[0])) for s in sets])
        pr = q / q.sum()
    for t in range(1, steps + 1):
        i = r.integers(0, len(X), bs) if pr is None else r.choice(len(X), bs, p=pr)
        l, g = vg(p, X[i], w[i], b[i], Y[i])
        p, m, v = upd(p, g, m, v, float(t), lr * (1 if t < steps * 0.6 else 0.3 if t < steps * 0.85 else 0.1), mask)
        if log and (t in log):
            hist.append((t, float(loss(p, X[:400], w[:400], b[:400], Y[:400])), p))
    return (p, hist) if log else p
