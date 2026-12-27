"""The learned model of the weak arm with 30 arms (seeds) for each amount of practice: how well does it predict, and does the first planned try succeed?

    python3 D2/D2_part1_world_model_many.py

Every arm: N seconds of random pushes (each held for 0.2 s), training of the network, then ONE try of 10 s with planning (400 plans of 1.8 s, 20 times per second).
Prediction test: 30 new situations per arm with random plans. Results: D2_part1_world_model_many.json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, time, numpy as np, jax, jax.numpy as jnp
from D2_part1_deep_rl import phys, init, TM
from D2_part1_world_model import fit, plan, dream, real, H

phys = jax.jit(phys)
TRUE = lambda P, s, a: phys(s, a)


@jax.jit
def attempt(P, key):
    """ten seconds of the real arm, a new plan every 50 ms"""

    def f(c, k):
        s, prev = c
        u, _ = plan(P, s, k, prev)
        s = phys(s, u[0])
        return (s, jnp.concatenate([u[1:], u[-1:]])), (s[0], s[1], u[0])

    return jax.lax.scan(f, ((jnp.array(0.0), jnp.array(0.0)), jnp.zeros(H)), jax.random.split(key, 200))[1]


def practise(rng, seconds):
    n = int(seconds * 20)
    u = np.repeat(rng.integers(-1, 2, n // 4 + 1), 4)[:n] * TM
    s = (jnp.array(0.0), jnp.array(0.0))
    a, w = real(s, jnp.array(u))
    a, w = np.r_[0, np.array(a)], np.r_[0, np.array(w)]
    X, U, Y = np.zeros((2000, 2)), np.zeros(2000), np.zeros((2000, 2))
    X[:n] = np.c_[a[:-1], w[:-1]]
    U[:n] = u
    Y[:n] = np.c_[a[1:], w[1:]]
    return X, U, Y, n


if __name__ == '__main__':
    R = {}
    for sec in (3, 5, 10, 20):
        t0 = time.time()
        E, up, first, far = [], [], [], []
        for sd in range(30):
            rng = np.random.default_rng(1000 + sd)
            key = jax.random.PRNGKey(sd)
            k1, k2, k3 = jax.random.split(key, 3)
            X, U, Y, n = practise(rng, sec)
            far.append(float(np.degrees(np.abs(X[:n, 0]).max())))
            P = fit(init(k1, (4, 48, 48, 2)), jnp.array(X), jnp.array(U), jnp.array(Y), n, k2)
            for j in range(30):
                u = jnp.array(np.repeat(rng.integers(-1, 2, 10), 4) * TM)
                s0 = (jnp.array(rng.uniform(-3, 3)), jnp.array(rng.uniform(-6, 6)))
                E.append(np.degrees(np.abs(np.array(dream(P, s0, u)[0]) - np.array(real(s0, u)[0]))))
            a, w, _ = attempt(P, k3)
            top = np.cos(np.array(a)) < -0.87
            up.append(float(top.mean()))
            first.append(float((np.argmax(top) + 1) * 0.05) if top.any() else None)
        E = np.array(E)
        ok = [f for f, u in zip(first, up) if u > 0.5]
        R[str(sec)] = dict(err=np.median(E, 0).round(3).tolist(), q90=np.quantile(E, 0.9, 0).round(3).tolist(), up=np.round(up, 3).tolist(), first=first, stands=int(sum(u > 0.5 for u in up)), arms=30, far=np.round(far, 1).tolist())
        print(f"{sec:3d} s of practice: {R[str(sec)]['stands']}/30 stand at the first try (up {min(up):.2f} to {max(up):.2f}, first time up {min(ok, default=0):.2f} to {max(ok, default=0):.2f} s) | "
              f"error after 0.5, 1, 2 s: median {[round(float(np.median(E, 0)[i]), 1) for i in (9, 19, 39)]}, 90% below {[round(float(np.quantile(E, 0.9, 0)[i]), 1) for i in (9, 19, 39)]} | highest random swing {np.median(far):.0f} deg | {time.time() - t0:.0f} s", flush=True)
        json.dump(R, open('D2/D2_part1_world_model_many.json', 'w'))
