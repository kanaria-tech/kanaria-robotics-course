"""Learn how the weak arm answers (small network), then plan in the dream: random sequences, take the best, do the first move, plan again."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, time, numpy as np, jax, jax.numpy as jnp, functools as ft
from D2_part1_deep_rl import phys, ob, rew, init, net, adam0, adam, TM

f = lambda P, s, u: (
    s[0] + 0.05 * (s[1] + net(P, jnp.concatenate([ob(s), jnp.array([u / 2.0])]))[0] * 0.5),
    s[1] + net(P, jnp.concatenate([ob(s), jnp.array([u / 2.0])]))[1],
)


@jax.jit
def fit(P, X, U, Y, N, key):
    def loss(P, i):
        p = jax.vmap(lambda x, u: jnp.stack(f(P, (x[0], x[1]), u)))(X[i], U[i])
        d = (p - Y[i]) * jnp.array([10.0, 1.0])
        return jnp.mean(d**2)

    def st(c, k):
        P, o, n = c
        g = jax.grad(loss)(P, jax.random.randint(k, (64,), 0, N))
        lr = 3e-3 * (1 - n / 3000) + 1e-4
        P, o = adam(P, g, o, lr)
        return (P, o, n + 1), None

    return jax.lax.scan(st, (P, adam0(P), 0), jax.random.split(key, 3000))[0][0]


K, H = 400, 36
phys = jax.jit(phys)


def candidates(key, prev):  # 400 plans: the best one of the last step, 59 variations of it, 340 new ones. Each push is held for 0.2 s
    b = jax.random.randint(key, (K, H // 4), -1, 2) * TM
    u = jnp.repeat(b, 4, 1).astype(float)
    return u.at[0].set(prev).at[1:60].set(jnp.where(jax.random.uniform(key, (59, H)) < 0.15, u[1:60], prev))


@jax.jit
def plan(P, s, key, prev):
    u = candidates(key, prev)

    def ro(u):
        def g(s, a):
            s = f(P, s, a)
            return s, rew(s)

        e, r = jax.lax.scan(g, s, u)
        return r.sum()

    R = jax.vmap(ro)(u)
    i = jnp.argmax(R)
    return u[i], R[i]


@jax.jit
def dream(P, s, u):
    return jax.lax.scan(lambda s, a: ((f(P, s, a),) * 2), s, u)[1]


@jax.jit
def real(s, u):
    return jax.lax.scan(lambda s, a: ((phys(s, a),) * 2), s, u)[1]


if __name__ == '__main__':
    R = dict(runs=[], err={})
    for sd in range(4):
        t0 = time.time()
        key = jax.random.PRNGKey(sd)
        rng = np.random.default_rng(sd)
        X = np.zeros((2000, 2))
        U = np.zeros(2000)
        Y = np.zeros((2000, 2))
        n = 0
        s = (jnp.array(0.0), jnp.array(0.0))
        a = 0.0
        for t in range(200):  # 10 s of random moves (each held 0.2 s)
            if t % 4 == 0:
                a = float(rng.integers(-1, 2) * TM)
            q = phys(s, a)
            X[n] = [s[0], s[1]]
            U[n] = a
            Y[n] = [q[0], q[1]]
            n += 1
            s = q
        run = []
        P = init(key, (4, 48, 48, 2))
        logs = []
        for ep in range(3):
            key, k = jax.random.split(key)
            P = fit(P, jnp.array(X), jnp.array(U), jnp.array(Y), n, k)
            # dream error against horizon
            e = []
            for j in range(30):
                u = np.repeat(rng.integers(-1, 2, 10), 4) * TM
                s0 = (jnp.array(rng.uniform(-3, 3)), jnp.array(rng.uniform(-6, 6)))
                e.append(np.abs(np.array(dream(P, s0, jnp.array(u))[0]) - np.array(real(s0, jnp.array(u))[0])) * 57.3)
            R['err'].setdefault(str(n // 20), []).append(np.median(np.array(e), 0).round(2).tolist())
            s = (jnp.array(0.0), jnp.array(0.0))
            up = 0
            first = None
            prev = jnp.zeros(H)
            L = []
            for t in range(200):
                key, k = jax.random.split(key)
                u, _ = plan(P, s, k, prev)
                prev = jnp.concatenate([u[1:], u[-1:]])
                a = float(u[0])
                q = phys(s, a)
                X[n] = [s[0], s[1]]
                U[n] = a
                Y[n] = [q[0], q[1]]
                n += 1
                s = q
                L.append((float(s[0]), float(s[1]), a))
                if np.cos(L[-1][0]) < -0.87:
                    up += 1
                    first = first or t * 0.05
            run.append((n // 20, up / 200, first))
            logs.append(L)
        R['runs'].append(run)
        print(sd, run, round(time.time() - t0), 's', flush=True)
        if sd == 0:
            np.savez('D2/intermediate/e6_log.npz', L=np.array(logs))
            import pickle

            pickle.dump(jax.tree.map(np.array, P), open('D2/intermediate/e6_model.pkl', 'wb'))
        json.dump(R, open('D2/D2_part1_world_model.json', 'w'))
