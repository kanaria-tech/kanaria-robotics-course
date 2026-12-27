"""DQN, PPO and SAC on the weak arm: tiny networks in JAX, many arms (seeds) side by side. Same reward (height), 50 ms per decision.

    python3 D2/D2_part1_deep_rl.py dqn sac ppo          the comparison of the lecture, 30 arms per method
    python3 D2/D2_part1_deep_rl.py dqn_parts ppo_clip ppo_copies ppo_lambda sac_temperature     what each part is good for (Go deeper)

Results: D2_part1_deep_rl_results.json. An exam is one test of 10 seconds from hanging, without random moves."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, time, functools as ft
import jax, jax.numpy as jnp, numpy as np

TM = 2.0
I = 0.128
Bf = 0.1
TG = 1.2 * 9.81 * 0.30
G = 0.95
U = jnp.array([-TM, 0.0, TM])


def phys(s, u):  # s=(q,w), q=0 hangs, 50 ms
    def f(s, _):
        q, w = s
        w = w + 0.005 * (u - TG * jnp.sin(q) - Bf * w) / I
        return (q + 0.005 * w, w), None

    return jax.lax.scan(f, s, None, length=10)[0]


def ob(s):
    return jnp.stack([jnp.cos(s[0]), jnp.sin(s[0]), s[1] / 8.0], -1)


def rew(s):
    return (1 - jnp.cos(s[0])) / 2 - 1


def init(key, sz):
    P = []
    for a, b in zip(sz[:-1], sz[1:]):
        key, k = jax.random.split(key)
        P.append((jax.random.normal(k, (a, b)) * np.sqrt(1 / a) * (1.0 if b != sz[-1] else 0.1), jnp.zeros(b)))
    return P


def net(P, x):
    for W, b in P[:-1]:
        x = jnp.tanh(x @ W + b)
    return x @ P[-1][0] + P[-1][1]


def adam0(P):
    return (jax.tree.map(jnp.zeros_like, P), jax.tree.map(jnp.zeros_like, P), 0)


def adam(P, g, o, lr):
    m, v, t = o
    t = t + 1
    m = jax.tree.map(lambda m, g: 0.9 * m + 0.1 * g, m, g)
    v = jax.tree.map(lambda v, g: 0.999 * v + 0.001 * g * g, v, g)
    return jax.tree.map(lambda p, m, v: p - lr * (m / (1 - 0.9**t)) / (jnp.sqrt(v / (1 - 0.999**t)) + 1e-8), P, m, v), (m, v, t)


def exam(pol, P):
    """share of 10 seconds in which the arm is up, and the number of turns"""

    def f(s, _):
        s = phys(s, pol(P, ob(s)))
        return s, jnp.cos(s[0]) < -0.87

    s, up = jax.lax.scan(f, (jnp.array(0.0), jnp.array(0.0)), None, length=200)
    return up.mean(), s[0] / (2 * jnp.pi)


def reset(k, n):
    return ((jax.random.uniform(k, (n,)) - 0.5) * 0.2, jnp.zeros(n))


# Each method: start(key) -> state of the learner, chunk(state) -> state after some decisions, pol(network, input) -> torque
def dqn(NE=4, B=64, CAP=60000, memory=True, slow=True, steps=125):
    pol = lambda P, x: U[jnp.argmax(net(P, x))]

    def begin(key):
        key, k1, k2 = jax.random.split(key, 3)
        P = init(k1, (3, 64, 64, 3))
        M = dict(x=jnp.zeros((CAP, 3)), a=jnp.zeros(CAP, int), r=jnp.zeros(CAP), y=jnp.zeros((CAP, 3)))
        return (P, P, adam0(P), M, reset(k2, NE), 0, 0, key)

    def loss(P, T, b):
        q = jnp.take_along_axis(net(P, b['x']), b['a'][:, None], 1)[:, 0]
        y = b['r'] + G * jax.lax.stop_gradient(net(T, b['y']).max(-1))
        return jnp.mean((q - y) ** 2)

    def chunk(c):
        def f(c, _):
            P, T, o, M, s, n, t, key = c
            key, k1, k2, k3, k4 = jax.random.split(key, 5)
            eps = jnp.maximum(0.05, 1 - n / 8000)
            x = ob(s)
            a = jnp.where(jax.random.uniform(k1, (NE,)) < eps, jax.random.randint(k2, (NE,), 0, 3), jnp.argmax(net(P, x), -1))
            s = jax.vmap(phys)(s, U[a])
            j = (n + jnp.arange(NE)) % CAP
            M = dict(x=M['x'].at[j].set(x), a=M['a'].at[j].set(a), r=M['r'].at[j].set(rew(s)), y=M['y'].at[j].set(ob(s)))
            n = n + NE
            t = t + 1
            d = t % 120 == 0
            s = tuple(jnp.where(d, u, v) for u, v in zip(reset(k4, NE), s))
            if memory:
                i = jax.random.randint(k3, (B,), 0, jnp.minimum(n, CAP))
            else:  # only the last 64 decisions, in their order
                i = jnp.maximum(0, n - 1 - jnp.arange(B)) % CAP
            b = jax.tree.map(lambda q: q[i], M)
            g = jax.grad(loss)(P, T if slow else P, b)
            P, o = adam(P, g, o, 1e-3)
            T = jax.tree.map(lambda a, b: 0.99 * a + 0.01 * b, T, P)
            return (P, T, o, M, s, n, t, key), None

        return jax.lax.scan(f, c, None, length=steps)[0]

    return begin, chunk, pol, lambda c: c[0], steps * NE


def ppo(NE=16, H=120, clip=0.2, lr=3e-3, EP=10, MB=8, lam=0.95):
    mu = lambda P, x: net(P['a'], x)[..., 0]
    pol = lambda P, x: TM * jnp.tanh(mu(P, x))
    lpf = lambda P, x, a: -0.5 * ((a - mu(P, x)) / jnp.exp(P['s'])) ** 2 - P['s']

    def begin(key):
        key, k1, k2 = jax.random.split(key, 3)
        P = dict(a=init(k1, (3, 64, 64, 1)), v=init(k2, (3, 64, 64, 1)), s=jnp.array(-0.3))
        return (P, adam0(P), key)

    def chunk(c):
        P, o, key = c
        key, k0, k = jax.random.split(key, 3)
        s = reset(k0, NE)

        def f(s, k):
            x = ob(s)
            a = mu(P, x) + jnp.exp(P['s']) * jax.random.normal(k, (NE,))
            s = jax.vmap(phys)(s, TM * jnp.tanh(a))
            return s, (x, a, rew(s), lpf(P, x, a), net(P['v'], x)[..., 0] * 10, net(P['v'], ob(s))[..., 0] * 10)

        s, (x, a, r, lp, v, vn) = jax.lax.scan(f, s, jax.random.split(k, H))
        d = r + G * vn - v  # surprise of the critic (TD error)
        _, adv = jax.lax.scan(lambda c, d: ((d + G * lam * c,) * 2), jnp.zeros(NE), d, reverse=True)
        ret = adv + v
        ad = (adv - adv.mean()) / (adv.std() + 1e-6)
        fl = lambda q: q.reshape((-1,) + q.shape[2:])
        x, a, lp, ad, ret = map(fl, (x, a, lp, ad, ret))

        def loss(P, i):
            ra = jnp.exp(lpf(P, x[i], a[i]) - lp[i])
            gain = jnp.minimum(ra * ad[i], jnp.clip(ra, 1 - clip, 1 + clip) * ad[i])
            return -jnp.mean(gain) + 0.5 * jnp.mean((net(P['v'], x[i])[..., 0] - ret[i] / 10) ** 2) * 4 - 0.003 * P['s']

        def ep(c, k):
            pm = jax.random.permutation(k, NE * H).reshape(MB, -1)
            return jax.lax.scan(lambda c, i: (adam(c[0], jax.grad(loss)(c[0], i), c[1], lr), None), c, pm)[0], None

        key, k = jax.random.split(key)
        (P, o), _ = jax.lax.scan(ep, (P, o), jax.random.split(k, EP))
        return P, o, key

    return begin, chunk, pol, lambda c: c[0], NE * H


def sac(B=64, NE=2, al=0.05, CAP=30000, steps=250):
    def samp(A, x, k):
        h = net(A, x)
        m = h[..., 0]
        ls = jnp.clip(h[..., 1] - 0.5, -4, 1)
        e = jax.random.normal(k, m.shape)
        a = jnp.tanh(m + jnp.exp(ls) * e)
        return a, -0.5 * e**2 - ls - 0.919 - jnp.log(1 - a**2 + 1e-5)

    pol = lambda A, x: TM * jnp.tanh(net(A, x)[..., 0])
    qn = lambda q, x, a: net(q, jnp.concatenate([x, a[..., None]], -1))[..., 0] * 5

    def begin(key):
        key, k1, k2, k3, k = jax.random.split(key, 5)
        A = init(k1, (3, 64, 64, 2))
        Q = (init(k2, (4, 64, 64, 1)), init(k3, (4, 64, 64, 1)))
        M = dict(x=jnp.zeros((CAP, 3)), a=jnp.zeros(CAP), r=jnp.zeros(CAP), y=jnp.zeros((CAP, 3)))
        return (A, Q, Q, adam0(A), adam0(Q), M, reset(k, NE), 0, 0, key)

    def chunk(c):
        def f(c, _):
            A, Q, T, oa, oq, M, s, n, t, key = c
            key, k1, k2, k3, k4, k5, k6 = jax.random.split(key, 7)
            x = ob(s)
            a = jnp.where(n < 1000, jax.random.uniform(k6, (NE,), minval=-1, maxval=1), samp(A, x, k1)[0])
            s = jax.vmap(phys)(s, TM * a)
            j = (n + jnp.arange(NE)) % CAP
            M = dict(x=M['x'].at[j].set(x), a=M['a'].at[j].set(a), r=M['r'].at[j].set(rew(s)), y=M['y'].at[j].set(ob(s)))
            n = n + NE
            t = t + 1
            d = t % 120 == 0
            s = tuple(jnp.where(d, u, v) for u, v in zip(reset(k4, NE), s))
            i = jax.random.randint(k3, (B,), 0, jnp.minimum(n, CAP))
            b = jax.tree.map(lambda q: q[i], M)
            an, lp = samp(A, b['y'], k2)
            y = b['r'] + G * (jnp.minimum(qn(T[0], b['y'], an), qn(T[1], b['y'], an)) - al * lp)
            gq = jax.grad(lambda Q: sum(jnp.mean((qn(q, b['x'], b['a']) - y) ** 2) for q in Q))(Q)
            Q, oq = adam(Q, gq, oq, 2e-3)

            def la(A):
                a, lp = samp(A, b['x'], k5)
                return jnp.mean(al * lp - jnp.minimum(qn(Q[0], b['x'], a), qn(Q[1], b['x'], a)))

            A, oa = adam(A, jax.grad(la)(A), oa, 1e-3)
            T = jax.tree.map(lambda a, b: 0.99 * a + 0.01 * b, T, Q)
            return (A, Q, T, oa, oq, M, s, n, t, key), None

        return jax.lax.scan(f, c, None, length=steps)[0]

    return begin, chunk, pol, lambda c: c[0], steps * NE


def train(alg, seeds, total, save=None):
    """many arms at once. Returns decisions, share at the top [arm, exam], turns in the exam [arm, exam], networks"""
    begin, chunk, pol, get, per = alg
    c = jax.vmap(begin)(jnp.stack([jax.random.PRNGKey(s) for s in seeds]))
    step = jax.jit(jax.vmap(chunk))
    test = jax.jit(jax.vmap(ft.partial(exam, pol)))
    X, Y, Z = [0], [np.zeros(len(seeds))], [np.zeros(len(seeds))]
    for i in range(1, total // per + 1):
        c = step(c)
        up, tn = test(get(c))
        X.append(i * per)
        Y.append(np.array(up))
        Z.append(np.array(tn))
    return np.array(X), np.array(Y).T, np.array(Z).T, jax.tree.map(np.array, get(c))


def report(name, X, Y, Z, R):
    """first exam above one half (minutes of practice) for each arm, and what is left at the end"""
    m = X / 1200  # 1,200 decisions of 50 ms in a minute
    first = [float(m[np.argmax(y > 0.5)]) if (y > 0.5).any() else None for y in Y]
    ok = sorted(f for f in first if f is not None)
    last = np.array([np.median(y[-5:]) for y in Y])  # middle of the last five exams
    R[name] = dict(
        minutes=m.round(3).tolist(), first=first, reached=len(ok), arms=len(Y), median=float(np.median([f if f is not None else 1e9 for f in first])),
        low=ok[0] if ok else None, high=ok[-1] if ok else None, end_ok=int((last > 0.5).sum()), end=last.round(3).tolist(), turns=np.abs(Z[:, -1]).round(1).tolist(),
        mean=Y.mean(0).round(3).tolist(), q10=np.quantile(Y, 0.1, 0).round(3).tolist(), q90=np.quantile(Y, 0.9, 0).round(3).tolist(), med=np.median(Y, 0).round(3).tolist(),
        some=Y[:5].round(3).tolist(),
    )
    r = R[name]
    print(f"{name:28s} reached {r['reached']}/{r['arms']}  median {r['median']:.1f} min, {r['low']} to {r['high']}  | at the end {r['end_ok']}/{r['arms']} stand, spinners {sum(t > 1.6 for t in r['turns'])}", flush=True)


FILE = 'D2/D2_part1_deep_rl_results.json'
if __name__ == '__main__':
    R = json.load(open(FILE)) if os.path.exists(FILE) else {}
    N = 30
    jobs = dict(
        dqn=[('dqn', dqn(), 60000)],
        sac=[('sac', sac(), 30000)],
        ppo=[('ppo', ppo(), 400000)],
        dqn_parts=[('dqn_no_memory', dqn(memory=False), 60000), ('dqn_no_slow', dqn(slow=False), 60000), ('dqn_neither', dqn(memory=False, slow=False), 60000)],
        ppo_clip=[(f'ppo_clip_{c}', ppo(clip=c), 400000) for c in (0.05, 0.1, 0.4, 1e9)],
        ppo_lambda=[(f'ppo_lambda_{l}', ppo(lam=l), 400000) for l in (0.0, 0.5, 0.8, 1.0)],
        sac_temperature=[(f'sac_temperature_{a}', sac(al=a), 30000) for a in (0.0, 0.01, 0.2, 0.5, 1.0)],
        ppo_copies=[('ppo_256', ppo(NE=256, MB=32), 256 * 120 * 60)],
    )
    for w in sys.argv[1:]:
        for name, alg, total in jobs[w]:
            t = time.time()
            report(name, *train(alg, list(range(N)), total)[:3], R)
            print('   ', round(time.time() - t), 's on the clock', flush=True)
            R = {**(json.load(open(FILE)) if os.path.exists(FILE) else {}), name: R[name]}
            json.dump(R, open(FILE, 'w'))
