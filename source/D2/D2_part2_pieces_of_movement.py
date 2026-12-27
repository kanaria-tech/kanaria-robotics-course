"""How long should a piece of movement be? Two tasks, fifty copies for each length. Fast own simulation, no Webots.
 road:  the winding road. The copy looks for the most similar picture of six disturbed laps and executes the next K steerings of the teacher
        without looking. 100 drives of 10 seconds for each copy, with and without three pushes.
 pause: a hand moves to a cup (from another distance each time, 0.5 to 1 s), waits until the gripper is closed (needs 0.4 s, the teacher waits 0.4 to 0.8 s) and lifts it.
        The picture shows only the place of the hand. 60 demonstrations, small network with K answers. Success: waits at least 0.4 s at the
        cup and the cup is up after 5 s.
Writes D2/D2_part2_pieces_of_movement.json."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, numpy as np, numba as nb, jax, jax.numpy as jnp
from D2_part2_winding_road import *
from D2_part1_deep_rl import init, net, adam0, adam

COPIES, T, KICK = 50, 200, 0.6
KS = (1, 2, 5, 10, 15, 20, 30, 40)


@nb.njit(cache=True)
def pieces(OB, AC, left, K, kick, seed, n, DM, CX, CY, HD):
    good = 0
    for e in range(n):
        np.random.seed(seed * 100003 + e)
        k = np.random.randint(0, len(CX))
        x, y, h = CX[k], CY[k], HD[k]
        ix, ok, j0 = 0, 1, 0
        phase = np.random.randint(0, K)  # otherwise the pushes would always fall on the same moment of a piece
        for t in range(T):
            if kick > 0 and t % 60 == 40:
                h += kick * (1 if np.random.random() < 0.5 else -1) * (0.8 + 0.4 * np.random.random())
            if t == 0 or (t + phase) % K == 0:
                j0 = t
                o = look(x, y, h, DM)
                b = 1e9
                for i in range(len(AC)):
                    if left[i] < K:  # not enough steps left in this lap
                        continue
                    s = 0.0
                    for j in range(16):
                        s += (o[j] - OB[i, j]) ** 2
                        if s >= b:
                            break
                    if s < b:
                        b = s
                        ix = i
            h += AC[ix + t - j0] * DT
            x += V * DT * math.cos(h)
            y += V * DT * math.sin(h)
            c, r = int((x - X0) / RES), int((y - Y0) / RES)
            if (DM[r, c] if 0 <= c < GX and 0 <= r < GY else 9.0) > W:
                ok = 0
                break
        good += ok
    return good


# ---- the pause
NEED = 8  # steps of 50 ms until the gripper is closed


def pause_demo(r, H=60):
    """places (x, z) and commands of one demonstration: 10 to 20 steps to the cup, 8 to 16 steps of waiting, 20 steps up, then still"""
    w, x0 = int(r.integers(NEED, 17)), r.uniform(0, 0.5)
    n = int(np.ceil((1 - x0) / 0.05))
    A = np.zeros((n + w + 20 + H, 2))
    A[:n, 0] = (1 - x0) / n
    A[n + w : n + 20 + w, 1] = 0.05
    P = np.vstack([[0, 0], np.cumsum(A, 0)[:-1]]) + [x0, 0] + r.normal(0, 0.004, 2)
    return P, A


def pause_data(seed, K, n=60):
    r = np.random.default_rng(seed)
    X, Y = [], []
    for _ in range(n):
        P, A = pause_demo(r)
        for t in range(56):
            X.append(P[t] + r.normal(0, 0.003, 2)); Y.append(A[t : t + K].ravel())
    return np.array(X), np.array(Y) * 20


def pause_fit(K, key, X, Y):
    P = init(key, (2, 64, 64, 2 * K))

    def st(c, k):
        P, o, n = c
        i = jax.random.randint(k, (256,), 0, len(X))
        g = jax.grad(lambda P: jnp.mean((net(P, X[i] * 3) - Y[i]) ** 2))(P)
        P, o = adam(P, g, o, 3e-3 * (1 - n / 6000) + 1e-4)
        return (P, o, n + 1), None

    return jax.lax.scan(st, (P, adam0(P), 0), jax.random.split(key, 6000))[0][0]


def pause_run(P, K, key, steps=100):
    """returns (success, longest time at the cup without a break). Only the hand is simulated, no gripper and no cup:
    success = at least NEED steps one after the other at the cup before the hand goes up, and it goes up there"""
    a, b = jax.random.split(key)
    p = jnp.array([jax.random.uniform(a) * 0.5, 0.0]) + jax.random.normal(b, (2,)) * 0.004
    now, waited, lifted, ok = 0, 0, jnp.array(False), jnp.array(True)
    for t in range(0, steps, K):
        a = net(P, (p + jax.random.normal(jax.random.fold_in(key, t), (2,)) * 0.003) * 3).reshape(K, 2) / 20
        for i in range(min(K, steps - t)):
            p = p + a[i]
            at = (jnp.abs(p[0] - 1) < 0.06) & (p[1] < 0.06)
            now = jnp.where(at, now + 1, 0)  # a break starts the count again
            waited = jnp.maximum(waited, now)
            up = p[1] > 0.1
            ok = ok & (~(up & ~lifted) | ((waited >= NEED) & (jnp.abs(p[0] - 1) < 0.06)))
            lifted = lifted | up
    return ok & (p[1] > 0.8), waited


if __name__ == '__main__':
    R = dict(copies=COPIES, drives=100, road={}, pause={})
    g = (DM, CX, CY, HD)
    for K in KS:
        X, Y = zip(*[pause_data(s, K) for s in range(COPIES)])
        P = jax.jit(jax.vmap(lambda k, x, y: pause_fit(K, k, x, y)))(jax.random.split(jax.random.PRNGKey(K), COPIES), jnp.array(np.stack(X)), jnp.array(np.stack(Y)))
        ok, w = jax.jit(jax.vmap(lambda p: jax.vmap(lambda k: pause_run(p, K, k))(jax.random.split(jax.random.PRNGKey(3), 200))))(P)
        R['pause'][K] = (np.array(ok).mean(1) * 100).round(1).tolist()
        print('pause, piece of', K, 'steps: mean %.1f, lowest %.0f, highest %.0f; steps at the cup %.1f' % (np.mean(R['pause'][K]), min(R['pause'][K]), max(R['pause'][K]), np.array(w).mean()), flush=True)
    mem = []
    for s in range(COPIES):
        L = [demo(s * 10 + q + 1, LAP, 0.5, 0.0, int(np.random.default_rng(s * 10 + q).integers(N))) for q in range(6)]
        mem.append((np.vstack([l[1] for l in L]), np.concatenate([l[2] for l in L]), np.concatenate([np.arange(len(l[2]), 0, -1) for l in L])))
    for K in KS:
        R['road'][K] = {nm: [pieces(o, a, b, K, k, s + 1, 100, *g) for s, (o, a, b) in enumerate(mem)] for nm, k in (('calm', 0.0), ('push', KICK))}
        print('road, piece of', K, 'steps =', round(K * DT, 2), 's', {q: 'mean %.1f, lowest %d, highest %d' % (np.mean(v), min(v), max(v)) for q, v in R['road'][K].items()}, flush=True)
    json.dump(R, open('D2/D2_part2_pieces_of_movement.json', 'w'))
