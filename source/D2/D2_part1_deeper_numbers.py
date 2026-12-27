"""Numbers for the Go deeper slides of D2, part 1 (weak arm, table of the exercise, numba copy). Results: D2_part1_deeper_numbers.json

    python3 D2/D2_part1_deeper_numbers.py            everything, about 6 minutes
    python3 D2/D2_part1_deeper_numbers.py td plan    only these parts: bellman td shaping gradient stitch plan"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, numpy as np, numba as nb

FILE = 'D2/D2_part1_deeper_numbers.json'
do = lambda n: __name__ == '__main__' and (len(sys.argv) < 2 or n in sys.argv[1:])


def keep(**k):
    R = json.load(open(FILE)) if os.path.exists(FILE) else {}
    R.update(k)
    json.dump(R, open(FILE, 'w'), indent=0)


@nb.njit
def cel(q, w):
    i = int(((q + math.pi / 2) / (2 * math.pi) % 1) * 36)
    j = int((w + 11) / 22 * 25)
    return min(i, 35) * 25 + max(0, min(24, j))


@nb.njit
def mv(q, w, u):
    for _ in range(10):
        w += (u - 1.2 * 9.81 * 0.3 * math.cos(q) - 0.1 * w) / (0.1067 * 1.2) * 0.005
        q += w * 0.005
    return q, w


@nb.njit
def run(Q, T):
    """no random moves, from hanging: share up, discounted sum of points (height - 1)"""
    q, w, up, tot, g = -math.pi / 2, 0.0, 0, 0.0, 1.0
    for t in range(T):
        q, w = mv(q, w, (np.argmax(Q[cel(q, w)]) - 1) * 2.0)
        up += math.sin(q) > 0.87
        tot += g * (math.sin(q) - 1) / 2
        g *= 0.95
    return up / T, tot


# reward: 0 height, 1 top; phi: strength of the shaping with the height as potential
# rule: 0 Q-learning, 1 SARSA, 2 double Q-learning
@nb.njit
def learn(seed, rounds, rule, eps, first, kind, phi):
    np.random.seed(seed)
    Q = np.full((900, 3), first)
    P = np.full((900, 3), first)  # second table, only for double Q-learning
    C = np.zeros(rounds // 20 + 1)
    for n in range(rounds):
        if n % 20 == 0:
            C[n // 20] = run(Q + P if rule == 2 else Q, 200)[0]
        q, w = -math.pi / 2 + np.random.uniform(-0.1, 0.1), 0.0
        c = cel(q, w)
        rate = 0.35 - 0.3 * n / rounds
        a = np.random.randint(0, 3)
        for t in range(120):
            if rule != 1 or t == 0:
                a = np.random.randint(0, 3) if np.random.random() < eps else int(np.argmax(Q[c] + P[c] if rule == 2 else Q[c]))
            h0 = (math.sin(q) - 1) / 2
            q, w = mv(q, w, (a - 1) * 2.0)
            d = cel(q, w)
            h = (math.sin(q) - 1) / 2
            r = h if kind == 0 else (0.0 if math.sin(q) > 0.94 else -1.0)
            r += phi * (0.95 * h - h0)
            if rule == 0:
                Q[c, a] += rate * (r + 0.95 * Q[d].max() - Q[c, a])
            elif rule == 1:
                b = np.random.randint(0, 3) if np.random.random() < eps else int(np.argmax(Q[d]))
                Q[c, a] += rate * (r + 0.95 * Q[d, b] - Q[c, a])
                a = b
            else:
                if np.random.random() < 0.5:
                    Q[c, a] += rate * (r + 0.95 * P[d, np.argmax(Q[d])] - Q[c, a])
                else:
                    P[c, a] += rate * (r + 0.95 * Q[d, np.argmax(P[d])] - P[c, a])
            c = d
    M = (Q + P) / 2 if rule == 2 else Q
    C[-1] = run(M, 200)[0]
    return M, C


def study(n=50, **k):
    a = dict(rounds=1000, rule=0, eps=0.1, first=0.0, kind=0, phi=0.0)
    a.update(k)
    g, hit, prom, real = 0, [], [], []
    for s in range(n):
        Q, C = learn(3000 + s, **a)
        g += np.median(C[-5:]) > 0.5
        hit.append(next((i * 2.0 for i, v in enumerate(C) if v > 0.5), None))
        prom.append(float(Q[cel(-math.pi / 2, 0.0)].max()))
        real.append(float(run(Q, 400)[1]))
    h = [v for v in hit if v is not None]
    return dict(n=n, good=int(g), reached=len(h), first=float(np.median([v if v is not None else 999 for v in hit])), low=min(h, default=None), high=max(h, default=None), promised=float(np.median(prom)), real=float(np.median(real)))


# ---------- the Bellman equation, solved on a fine grid with the known model
@nb.njit
def sweep(V, NA, NW, WM):
    N = np.zeros_like(V)
    for i in range(NA):
        for j in range(NW):
            q0, w0 = -math.pi / 2 + 2 * math.pi * i / NA, -WM + 2 * WM * j / (NW - 1)
            best = -1e9
            for a in range(3):
                q, w = mv(q0, w0, (a - 1) * 2.0)
                x = ((q + math.pi / 2) / (2 * math.pi) % 1) * NA
                y = (min(WM, max(-WM, w)) + WM) / (2 * WM) * (NW - 1)
                i0, j0 = int(x), min(NW - 2, int(y))
                fx, fy = x - i0, y - j0
                i1 = (i0 + 1) % NA
                i0 = i0 % NA
                v = (1 - fx) * ((1 - fy) * V[i0, j0] + fy * V[i0, j0 + 1]) + fx * ((1 - fy) * V[i1, j0] + fy * V[i1, j0 + 1])
                best = max(best, (math.sin(q) - 1) / 2 + 0.95 * v)
            N[i, j] = best
    return N


if do('bellman'):
    out = {}
    for NA, NW in ((180, 121), (360, 241), (720, 481)):
        V = np.zeros((NA, NW))
        D, start_v = [], []
        for k in range(400):
            N = sweep(V, NA, NW, 12.0)
            D.append(float(np.abs(N - V).max()))
            V = N
            start_v.append(float(V[0, NW // 2]))
        out[f'{NA}x{NW}'] = float(V[0, NW // 2])
        print('grid', NA, NW, 'value of hanging still', round(V[0, NW // 2], 3), 'largest change in sweep 1, 2, 10, 50, 100, 200:', [round(D[k - 1], 5) for k in (1, 2, 10, 50, 100, 200)],
              'ratio late', round(D[150] / D[149], 4), 'value after 10, 20, 50, 100 sweeps', [round(start_v[k - 1], 2) for k in (10, 20, 50, 100)], flush=True)
    keep(bellman=dict(value=out, change=[round(d, 6) for d in D[:200]], start=[round(v, 4) for v in start_v[:200]]))
    np.savez_compressed('D2/intermediate/bellman_V.npz', V=V.astype(np.float32))

# ---------- temporal differences: spread of the targets; SARSA and double Q-learning
if do('td'):
    r = {}
    for nm, k in dict(q=dict(), sarsa=dict(rule=1), double=dict(rule=2)).items():
        r[nm] = study(**k)
        print(nm, r[nm], flush=True)
    Q, C = learn(3003, 1000, 0, 0.1, 0.0, 0, 0.0)
    print('table for the spread, exam', C[-1])
    rng = np.random.default_rng(0)

    def life(T):  # the good arm with 10% random moves from hanging
        q, w = -math.pi / 2 + rng.uniform(-0.1, 0.1), 0.0
        o = []
        for t in range(T):
            c = cel(q, w)
            a = rng.integers(3) if rng.random() < 0.1 else int(np.argmax(Q[c]))
            q, w = mv(q, w, (a - 1) * 2.0)
            o.append((c, a, (math.sin(q) - 1) / 2, cel(q, w)))
        return o

    # value of the policy WITH its random moves, learned long and slowly: V in every cell
    V = np.zeros(900)
    cnt = np.zeros(900)
    G_ = [[] for _ in range(900)]
    for e in range(6000):
        L = life(220)
        g = 0.0
        back = []
        for c, a, rr, d in reversed(L):
            g = rr + 0.95 * g
            back.append((c, g))
        for c, g in back[-120:]:
            cnt[c] += 1
            V[c] += (g - V[c]) / cnt[c]
    tgt = {n: [] for n in (1, 5, 20, 200)}
    for e in range(4000):
        L = life(220)
        for n in tgt:
            g = sum(0.95**i * L[i][2] for i in range(n))
            tgt[n].append(g + (0.95**n * V[L[n - 1][3]] if n < 200 else 0.0))
    r['targets'] = {str(n): [round(float(np.mean(v)), 3), round(float(np.std(v)), 3)] for n, v in tgt.items()}
    print('targets for hanging still: steps -> mean, spread', r['targets'], flush=True)
    keep(td=r)

# ---------- shaping
if do('shaping'):
    r = {}
    for nm, k in dict(top=dict(kind=1), top_shaped=dict(kind=1, phi=1.0), top_shaped5=dict(kind=1, phi=5.0), top_no_hope=dict(kind=1, first=-20.0), top_no_hope_shaped=dict(kind=1, first=-20.0, phi=1.0),
                      top_no_hope_shaped10=dict(kind=1, first=-20.0, phi=10.0), height=dict()).items():
        r[nm] = study(**k)
        print(nm, r[nm], flush=True)
    keep(shaping=r)

# ---------- policy gradient: exact gradient, and the spread of the estimate from 8 throws
if do('gradient'):
    T = 2 * 4.2 / 9.81
    rw = lambda v: np.exp(-(((v * T - 4.2) / 0.8) ** 2))
    mu, sg = 3.8, 0.45
    v = np.linspace(mu - 8 * sg, mu + 8 * sg, 20001)
    p = np.exp(-0.5 * ((v - mu) / sg) ** 2) / (sg * math.sqrt(2 * math.pi))
    dv = v[1] - v[0]
    J = float((rw(v) * p).sum() * dv)
    exact = float((rw(v) * (v - mu) / sg**2 * p).sum() * dv)
    rng = np.random.default_rng(1)
    X = rng.normal(mu, sg, (200000, 8))
    s = (X - mu) / sg**2
    plain = (rw(X) * s).mean(1)
    base = ((rw(X) - J) * s).mean(1)
    shift = ((rw(X) + 10) * s).mean(1)
    loo = ((rw(X) - (rw(X).sum(1, keepdims=True) - rw(X)) / 7) * s).mean(1)  # usual result = mean of the other seven
    r = dict(mu=mu, sigma=sg, J=J, exact=exact, plain=[float(plain.mean()), float(plain.std())], base=[float(base.mean()), float(base.std())], shifted=[float(shift.mean()), float(shift.std())], loo=[float(loo.mean()), float(loo.std())],
             wrong_sign=dict(plain=float((plain < 0).mean()), base=float((base < 0).mean()), shifted=float((shift < 0).mean()), loo=float((loo < 0).mean())))
    print(r)
    keep(gradient=r)

# ---------- offline learning from an arm that arrives but cannot stay
@nb.njit
def record(Q, seed, n, rnd):
    np.random.seed(seed)
    D = np.zeros((n, 3), np.int64)
    k = 0
    while k < n:
        q, w = -math.pi / 2 + np.random.uniform(-0.1, 0.1), 0.0
        for t in range(120):
            if k == n:
                break
            c = cel(q, w)
            a = np.random.randint(0, 3) if np.random.random() < rnd else int(np.argmax(Q[c]))
            q, w = mv(q, w, (a - 1) * 2.0)
            D[k] = (c, a, cel(q, w))
            k += 1
    return D


@nb.njit
def offline(D, careful):
    rw = np.zeros(900)
    for i in range(36):
        rw[i * 25 : i * 25 + 25] = (math.sin((i + 0.5) * 2 * math.pi / 36 - math.pi / 2) - 1) / 2
    N = np.zeros((900, 3))
    for i in range(len(D)):
        N[D[i, 0], D[i, 1]] += 1
    Q = np.zeros((900, 3))
    for s in range(300):
        S = np.zeros((900, 3))
        for i in range(len(D)):
            S[D[i, 0], D[i, 1]] += rw[D[i, 2]] + 0.95 * Q[D[i, 2]].max()
        for c in range(900):
            for a in range(3):
                Q[c, a] = S[c, a] / N[c, a] if N[c, a] > 0 else (-20.0 if careful else 0.0)
    return Q, N


if do('stitch'):
    T, k = [], 0
    while len(T) < 50:  # teachers that stopped practising after 300 rounds and stand for less than half of their exam
        Q, C = learn(7000 + k, 300, 0, 0.1, 0.0, 0, 0.0)
        if C[-1] < 0.5 and C[-1] > 0.0:
            T.append((Q, C[-1]))
        k += 1
    r = dict(teacher=[float(np.mean([t[1] for t in T])), 0])
    for n in (6000, 30000, 120000):
        c, cp = [], []
        for s, (Q, _) in enumerate(T):
            D = record(Q, s, n, 0.1)
            A, N = offline(D, True)
            c.append(run(A, 200)[0])
            cp.append(run(N, 200)[0])
        r[str(n // 1200)] = dict(careful=[float(np.mean(c)), int((np.array(c) > 0.5).sum())], copy=[float(np.mean(cp)), int((np.array(cp) > 0.5).sum())])
        print('recordings', n // 1200, 'min', 'teachers', r['teacher'], r[str(n // 1200)], flush=True)
    keep(stitch=r)

# ---------- planning with a learned model: how far must it look, how many plans?
# ---------- how the arm must pay for the swing: what does each step cost, and when does it pay back?
@nb.njit
def tryout(seq):
    q, w = -math.pi / 2, 0.0
    o = np.zeros(len(seq))
    for i in range(len(seq)):
        q, w = mv(q, w, seq[i])
        o[i] = q
    return o


if do('swing'):
    # full force one way for ever, and full force always in the direction of motion (energy into the swing)
    a = np.degrees(tryout(np.full(400, 2.0)) + math.pi / 2)
    q, w, top, L = -math.pi / 2, 0.0, None, []
    for t in range(80):
        u = 2.0 if w >= 0 else -2.0
        q, w = mv(q, w, u)
        L.append(math.degrees(q) + 90)
        if top is None and math.sin(q) > 0.87:
            top = (t + 1) * 0.05
    r = dict(push_highest=float(a.max()), push_rest=float(a[-1]), pump_first_top=top, pump_angles=[round(v, 1) for v in L[:40]], balance=math.degrees(math.asin(2 / (1.2 * 9.81 * 0.3))))
    print(r)
    keep(swing=r)

if do('plan'):
    import jax, jax.numpy as jnp
    from D2_part1_deep_rl import phys, rew, init, TM
    from D2_part1_world_model import fit, f as model
    from D2_part1_world_model_many import practise

    def attempt(H, K, true):
        @jax.jit
        def go(P, key):
            def step(c, k):
                s, prev = c
                b = jnp.repeat(jax.random.randint(k, (K, (H + 3) // 4), -1, 2) * TM, 4, 1)[:, :H].astype(float)
                u = b.at[0].set(prev)

                def ro(u):
                    def g(s, a):
                        s = phys(s, a) if true else model(P, s, a)
                        return s, rew(s)

                    return jax.lax.scan(g, s, u)[1].sum()

                u = u[jnp.argmax(jax.vmap(ro)(u))]
                s = phys(s, u[0])
                return (s, jnp.concatenate([u[1:], u[-1:]])), jnp.cos(s[0]) < -0.87

            return jax.lax.scan(step, ((jnp.array(0.0), jnp.array(0.0)), jnp.zeros(H)), jax.random.split(key, 200))[1].mean()

        return go

    nets = []
    for sd in range(30):
        k1, k2, k3 = jax.random.split(jax.random.PRNGKey(sd), 3)
        X, U, Y, n = practise(np.random.default_rng(1000 + sd), 10)
        nets.append((fit(init(k1, (4, 48, 48, 2)), jnp.array(X), jnp.array(U), jnp.array(Y), n, k2), k3))
    r = {}
    for H, K in ((1, 400), (2, 400), (3, 400), (4, 400), (8, 400), (12, 400), (16, 400), (20, 400), (24, 400), (36, 400), (60, 400), (36, 20), (36, 50), (36, 100)):
        go, gt = attempt(H, K, False), attempt(H, K, True)
        up = np.array([float(go(P, k)) for P, k in nets])
        ut = np.array([float(gt(P, k)) for P, k in nets])
        r[f'{H}|{K}'] = dict(seconds=H * 0.05, plans=K, learned=int((up > 0.5).sum()), exact=int((ut > 0.5).sum()), up=float(np.median(up)))
        print(H * 0.05, 's', K, 'plans', r[f'{H}|{K}'], flush=True)
    keep(plan=r)
