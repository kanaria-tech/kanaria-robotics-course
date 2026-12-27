"""A hand learns to move to a cup: which 60 demonstrations, and how many? Small network, position of cup and hand -> movement. JAX.
Forty repetitions of every case: other noise, other places, other start weights. Test: the cup at 384 places, success = closer than 2 cm.
Writes D2/D2_part2_which_demonstrations.json."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, numpy as np, jax, jax.numpy as jnp
from D2_part1_deep_rl import init, net, adam0, adam


# table 60 x 40 cm, hand starts at (0,-.28); one demo = 20 steps towards the cup, small noise; camera sees the cup with 3 mm noise
def demo(c, rng):
    h = np.array([0.0, -0.28]) + rng.normal(0, 0.01, 2)
    H = []
    A = []
    for t in range(20):
        d = c - h
        v = d * 0.25
        H.append(np.r_[h, c + rng.normal(0, 0.002, 2)])
        A.append(v)
        h = h + v + rng.normal(0, 0.004, 2)
    return np.array(H), np.array(A)


def data(kind, n, seed):
    r = np.random.default_rng(seed)
    P = dict(
        one=np.tile([[0.12, 0.06]], (n, 1)),
        five=np.array([[0.12, 0.06], [-0.15, 0.1], [0, -0.05], [0.2, -0.08], [-0.2, -0.1]])[np.arange(n) % 5],
        all=np.c_[r.uniform(-0.28, 0.28, n), r.uniform(-0.17, 0.17, n)],
    ).get(kind)
    if P is None:  # 'k10': ten places drawn once, then shared by the n demonstrations
        k = int(kind[1:])
        P = np.c_[r.uniform(-0.28, 0.28, k), r.uniform(-0.17, 0.17, k)][np.arange(n) % k]
    P = P + (r.normal(0, 0.01, (n, 2)) if kind != 'all' else 0)
    D = [demo(c, r) for c in P]
    return P, np.vstack([d[0] for d in D]), np.vstack([d[1] for d in D])


@jax.jit
def fit(P, X, Y, key):
    def st(c, k):
        P, o, n = c
        i = jax.random.randint(k, (128,), 0, len(X))
        g = jax.grad(lambda P: jnp.mean((net(P, X[i] * 5) * 0.1 - Y[i]) ** 2) * 1e3)(P)
        P, o = adam(P, g, o, 3e-3 * (1 - n / 4000) + 1e-4)
        return (P, o, n + 1), None

    return jax.lax.scan(st, (P, adam0(P), 0), jax.random.split(key, 4000))[0][0]


@jax.jit
def run(P, c):
    def f(h, _):
        return h + net(P, jnp.concatenate([h, c]) * 5) * 0.1, h

    h, H = jax.lax.scan(f, jnp.array([0.0, -0.28]), None, length=40)
    return jnp.hypot(*(h - c)), H


G = np.stack(np.meshgrid(np.linspace(-0.28, 0.28, 24), np.linspace(-0.17, 0.17, 16)), -1).reshape(-1, 2)
RUNS = 40


@jax.jit
def many(X, Y, seeds):  # trains and tests all repetitions of one case at once
    P = jax.vmap(lambda s: init(jax.random.PRNGKey(s), (4, 64, 64, 2)))(seeds)
    P = jax.vmap(fit)(P, X, Y, jax.vmap(lambda s: jax.random.PRNGKey(s + 1000))(seeds))
    return jax.vmap(lambda p: jax.vmap(lambda c: run(p, c)[0])(jnp.array(G)))(P)


R, M = {}, {}
for name, kind, n in [('one', 'one', 60), ('five', 'five', 60), ('all', 'all', 60)] + [(f'n{n}', 'all', n) for n in (3, 5, 10, 20, 40, 100)] + [(f'k{k}', f'k{k}', 60) for k in (1, 2, 3, 5, 10, 20, 30, 60)]:
    D = [data(kind, n, sd) for sd in range(RUNS)]
    e = np.array(many(jnp.array(np.stack([d[1] for d in D])), jnp.array(np.stack([d[2] for d in D])), jnp.arange(RUNS)))
    R[name] = (100 * (e < 0.02).mean(1)).round(2).tolist()
    if name in ('one', 'five', 'all'):
        j = int(np.argsort(R[name])[RUNS // 2])  # the picture shows the repetition in the middle, not the best one
        M[kind] = dict(C=D[j][0].tolist(), ok=(e[j] < 0.02).reshape(16, 24).astype(int).tolist(), share=R[name][j])
        # tested only at the place of the first case
        M[kind]['at_first_place'] = float(np.mean([e[r][np.argmin(np.hypot(*(G - [0.12, 0.06]).T))] < 0.02 for r in range(RUNS)]) * 100)
    print(name, n, 'demonstrations: mean %.1f, lowest %.1f, highest %.1f percent of the table' % (np.mean(R[name]), min(R[name]), max(R[name])), M.get(name, {}).get('at_first_place', ''), flush=True)
json.dump(dict(runs=RUNS, places=len(G), R=R, M=M), open('D2/D2_part2_which_demonstrations.json', 'w'))
