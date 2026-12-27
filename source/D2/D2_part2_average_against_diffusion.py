"""Tree in the way: average against diffusion, twenty trainings with different random numbers. Paths of 16 points (sideways offset);
the start position is the condition. Every training has its own 200 demonstrations and its own start weights. JAX, about 6 minutes.
Writes D2/D2_part2_average_against_diffusion.json and D2/intermediate/f2.pkl (paths of training 1 for the animations)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, pickle, numpy as np, jax, jax.numpy as jnp
from D2_part1_deep_rl import init, net, adam0, adam

RUNS, T, K, STEPS = 20, 16, 50, 20000
xs = np.linspace(0, 1, T)
RADIUS = 0.33


def demos(n, rng):  # left or right around the tree: who starts a little to the left goes left more often
    s = rng.uniform(-0.25, 0.25, n)
    left = rng.random(n) < (0.5 + np.clip(s * 1.2, -0.45, 0.45))
    amp = rng.normal(0.62, 0.05, n) * np.where(left, 1, -1)
    w = rng.normal(0.5, 0.02, n)
    return s, s[:, None] * (1 - xs[None]) ** 1.5 + amp[:, None] * np.exp(-(((xs[None] - w[:, None]) / 0.21) ** 2)), left


# a walk hits the tree when it passes the middle of the tree closer than its radius; the animation uses the same rule and the same radius
hit = lambda Y: np.array([abs(np.interp(0.5, xs, y)) < RADIUS for y in Y])
D = [demos(200, np.random.default_rng(q)) for q in range(RUNS)]
S = jnp.array([d[0] for d in D])[:, :, None]
Y = jnp.array([d[1] for d in D])

# 1. the average: a network that answers with one path, trained on the squared error
def reg(key, S, Y):
    P = init(key, (1, 64, 64, T))

    def st(c, _):
        P, o = c
        g = jax.grad(lambda P: jnp.mean((net(P, S * 4) - Y) ** 2))(P)
        return adam(P, g, o, 2e-3), None

    return jax.lax.scan(st, (P, adam0(P)), None, length=3000)[0][0]


N = 200
ss = np.random.default_rng(1).uniform(-0.24, 0.24, N)  # both networks are tested from the same 200 starts
PR = jax.jit(jax.vmap(reg))(jax.random.split(jax.random.PRNGKey(0), RUNS), S, Y)
R = np.array(jax.vmap(lambda P: net(P, jnp.array(ss)[:, None] * 4))(PR))
R_hit = [float(hit(r).mean() * 100) for r in R]
print('average hits the tree, percent of 200 starts: mean %.0f, lowest %.0f, highest %.0f' % (np.mean(R_hit), min(R_hit), max(R_hit)), flush=True)

# 2. diffusion with 50 steps
be = np.linspace(1e-3, 0.18, K)
al = np.cumprod(1 - be)
AL, BE = jnp.array(al), jnp.array(be)
f = jnp.array([0.5, 1.0, 2.0, 4.0])
emb = lambda k: jnp.concatenate([jnp.sin(k / K * np.pi * f), jnp.cos(k / K * np.pi * f)])
eps = lambda P, y, s, k: net(P, jnp.concatenate([y, jnp.array([s * 4]), emb(k)]))


def train(key, S, Y):
    P = init(key, (T + 1 + 8, 256, 256, T))

    def sd(c, key):
        P, o = c
        a, b, cc = jax.random.split(key, 3)
        i = jax.random.randint(a, (256,), 0, Y.shape[0])
        k = jax.random.randint(b, (256,), 0, K)
        e = jax.random.normal(cc, (256, T))
        yn = jnp.sqrt(AL[k])[:, None] * Y[i] * 2 + jnp.sqrt(1 - AL[k])[:, None] * e
        g = jax.grad(lambda P: jnp.mean((jax.vmap(lambda y, s, k: eps(P, y, s, k))(yn, S[i, 0], k) - e) ** 2))(P)
        return adam(P, g, o, 1e-3), None

    return jax.lax.scan(sd, (P, adam0(P)), jax.random.split(key, STEPS))[0][0]


def sample(P, s, key):  # all 50 steps, with fresh noise in every step
    y = jax.random.normal(key, (T,))

    def g(c, k):
        y, key = c
        key, a = jax.random.split(key)
        m = (y - BE[k] / jnp.sqrt(1 - AL[k]) * eps(P, y, s, k)) / jnp.sqrt(1 - BE[k])
        y = m + jnp.where(k > 0, jnp.sqrt(BE[k]), 0.0) * jax.random.normal(a, (T,))
        return (y, key), y / 2

    return jax.lax.scan(g, (y, key), jnp.arange(K - 1, -1, -1))[1]


def ddim(P, s, key, ks):  # fewer steps, no fresh noise
    y = jax.random.normal(key, (T,))
    for i, k in enumerate(ks):
        e = eps(P, y, s, int(k))
        a, an = al[k], al[ks[i + 1]] if i + 1 < len(ks) else 1.0
        y = np.sqrt(an) * (y - np.sqrt(1 - a) * e) / np.sqrt(a) + np.sqrt(1 - an) * e
    return y / 2


PD = []
tr = jax.jit(jax.vmap(train))
for b in range(0, RUNS, 5):
    PD.append(tr(jax.random.split(jax.random.PRNGKey(100 + b), 5), S[b : b + 5], Y[b : b + 5]))
    print('trained', b + 5, flush=True)
PD = jax.tree.map(lambda *a: jnp.concatenate(a), *PD)
keys = jax.random.split(jax.random.PRNGKey(5), N)
X = np.array(jax.jit(jax.vmap(lambda P: jax.vmap(lambda s, k: sample(P, s, k)[-1])(jnp.array(ss), keys)))(PD))
left_data = [float(d[2].mean() * 100) for d in D]
out = dict(runs=RUNS, demos=200, samples=N, radius=RADIUS, average=R_hit, all50=[float(hit(x).mean() * 100) for x in X], left=[float((x[:, 8] > 0).mean() * 100) for x in X], left_data=left_data, few={})
print('all 50 steps: hits mean %.1f, highest %.1f; left %.0f to %.0f percent (demonstrations %.0f to %.0f)' % (np.mean(out['all50']), max(out['all50']), min(out['left']), max(out['left']), min(left_data), max(left_data)), flush=True)
for n in (1, 2, 3, 5, 10, 20, 50):
    ks = np.unique(np.linspace(0, K - 1, n).round().astype(int))[::-1] if n > 1 else np.array([K - 1])
    H = np.array(jax.jit(jax.vmap(lambda P: jax.vmap(lambda s, k: ddim(P, s, k, ks))(jnp.array(ss), keys)))(PD))
    h = [float(hit(x).mean() * 100) for x in H]
    rough = [float(np.abs(np.diff(x, 2)).max(1).mean()) for x in H]
    out['few'][n] = dict(hits=h, rough=rough)
    print(n, 'steps', ks[:4], 'hits mean %.1f, lowest %.1f, highest %.1f, roughness %.2f' % (np.mean(h), min(h), max(h), np.mean(rough)), flush=True)
out['rough_demos'] = float(np.mean([np.abs(np.diff(d[1], 2)).max(1).mean() for d in D]))
out['demos_hit'] = float(np.mean([hit(d[1]).mean() for d in D]) * 100)
print('demonstrations: roughness', round(out['rough_demos'], 2), 'hits', out['demos_hit'])
json.dump(out, open('D2/D2_part2_average_against_diffusion.json', 'w'))
P0 = jax.tree.map(lambda a: a[0], PD)
X0 = np.array(jax.vmap(lambda s, k: sample(P0, s, k))(jnp.array(ss[:40]), keys[:40]))
one = np.array(jax.vmap(lambda k: sample(P0, 0.0, k))(jax.random.split(jax.random.PRNGKey(9), 24)))
pickle.dump(dict(demos=D[0][:2], radius=RADIUS, reg=(ss, R[0]), X=X0, ss=ss[:40], one=one), open('D2/intermediate/f2.pkl', 'wb'))
