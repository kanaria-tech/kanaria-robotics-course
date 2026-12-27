"""Small network in JAX: 64x64 picture -> where is the cup (x, y in metres). Four layers that look for patterns, then two small layers
that turn the places of the patterns into x and y. 28,642 weights. Only functions; the runs are in C2_part2_cup_finder_training_runs.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import jax, jax.numpy as jnp, numpy as np

SH = [(5, 5, 3, 16), (3, 3, 16, 32), (3, 3, 32, 32), (3, 3, 32, 32)]


def init(k):
    ks = jax.random.split(k, 8)
    p = []
    for i, s in enumerate(SH):
        p += [(jax.random.normal(ks[i], s) * np.sqrt(2 / (s[0] * s[1] * s[2])), jnp.zeros(s[3]))]
    return p + [(jax.random.normal(ks[5], (64, 64)) * 0.12, jnp.zeros(64)), (jax.random.normal(ks[6], (64, 2)) * 0.05, jnp.zeros(2))]


G = (np.arange(16) / 15 * 2 - 1).astype(np.float32)


def net(p, x):
    x = x.astype(jnp.float32) / 255 - 0.5
    x = x - x.mean((1, 2), keepdims=True)
    for i, (w, b) in enumerate(p[:4]):
        x = jax.lax.conv_general_dilated(x, w, (2, 2) if i < 2 else (1, 1), 'SAME', dimension_numbers=('NHWC', 'HWIO', 'NHWC')) + b
        x = jax.nn.relu(x) if i < 3 else x
    a = jax.nn.softmax(x.reshape(x.shape[0], 256, 32) * 1.0, axis=1).reshape(x.shape[0], 16, 16, 32)
    fx = (a.sum(1) * G[None, :, None]).sum(1)
    fy = (a.sum(2) * G[None, :, None]).sum(1)
    h = jnp.concatenate([fx, fy], 1)
    h = jax.nn.relu(h @ p[4][0] + p[4][1])
    return h @ p[5][0] + p[5][1]


def loss(p, x, y):
    return jnp.abs(net(p, x) - y * 4).mean()


vg = jax.jit(jax.value_and_grad(loss))
pred = jax.jit(net)


@jax.jit
def upd(p, g, m, v, t, lr):
    m = jax.tree.map(lambda a, b: 0.9 * a + 0.1 * b, m, g)
    v = jax.tree.map(lambda a, b: 0.999 * a + 0.001 * b * b, v, g)
    return jax.tree.map(lambda q, a, b: q - lr * a / (1 - 0.9**t) / (jnp.sqrt(b / (1 - 0.999**t)) + 1e-8), p, m, v), m, v


def err(p, X, Y):
    e = np.concatenate([np.asarray(pred(p, X[i : i + 100])) for i in range(0, len(X), 100)]) / 4 - Y
    return np.hypot(*e.T) * 100


def fit(X, Y, steps, lr=1.5e-3, p=None, seed=0, mix=None):
    r = np.random.default_rng(seed)
    p = p or init(jax.random.PRNGKey(seed))
    z = jax.tree.map(jnp.zeros_like, p)
    m, v = z, z
    for t in range(1, steps + 1):
        i = r.integers(0, len(X), 64)
        x, y = X[i], Y[i]
        if mix is not None:
            j = r.integers(0, len(mix[0]), 16)
            x = np.concatenate([x[:48], mix[0][j]])
            y = np.concatenate([y[:48], mix[1][j]])
        l, g = vg(p, x, y)
        p, m, v = upd(p, g, m, v, float(t), lr * (1 if t < steps * 0.6 else 0.3 if t < steps * 0.85 else 0.1))
    return p
