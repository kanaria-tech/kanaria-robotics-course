"""Every number of D3, part 2, that comes from an own calculation or a small own simulation, in one place -> D3_part2_calculations.json

    python3 D3/D3_part2_numbers.py            all parts (about two minutes)
    python3 D3/D3_part2_numbers.py dual pairs only these parts

Trainings are in D3_part2_toy_vla_seeds.py (demonstrations), D3_part2_pushing_repeated.py (world model) and D3_part2_lemon_network.py
(one place against many places); measurements in Webots are in D3_part2_webots_measurements.py.
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
import json, math
import numpy as np

pi = np.pi
OUT = ROOT + '/D3/D3_part2_calculations.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
want = sys.argv[1:]
do = lambda k: not want or k in want
st = lambda v: dict(mean=round(float(np.mean(v)), 2), p5=round(float(np.percentile(v, 5)), 2), p95=round(float(np.percentile(v, 95)), 2), n=len(v))


def wilson(k, n, z=1.959964):
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


# ---------------------------------------------------------------- D3.5: age of the picture
if do('age'):
    v = 10.0  # cm/s
    J['age'] = dict(
        speed_cm_s=v,
        # "looks every 0.2 s": an answer needs 0.2 s; it is then used until the next one comes 0.2 s later
        age_new_s=0.2, age_old_s=0.4, error_new_cm=v * 0.2, error_old_cm=v * 0.4, once_cm=v * 0.8,
        # 73 ms for one answer of π0 and a chunk of 25 movements at 50 per second (part 1)
        pi0_ms=73, chunk_s=25 / 50, pi0_age_ms=73 + 500, pi0_cm=round(v * 0.573, 2),
    )
    # two robots with the same 50% point (horizon 100 s): progress falls slowly or suddenly
    s = lambda T, w: 1 / (1 + math.exp((math.log(T) - math.log(100)) / w))
    J['horizon'] = {str(T): [round(100 * s(T, w)) for w in (0.25, 1.2)] for T in (10, 30, 100, 300, 600)}
    print(J['age'], J['horizon'])
    J['steps'] = {f'{p}': {n: round(100 * p**n, 1) for n in (1, 5, 10, 20, 50, 100)} for p in (0.95, 0.99, 0.999)}
    # noticing a failure and trying again: k tries at 90%
    J['retry'] = {p: [round(100 * (1 - (1 - p) ** k), 2) for k in (1, 2, 3)] for p in (0.7, 0.9)}
    J['retry20'] = [round(100 * (1 - 0.1**k) ** 20, 1) for k in (1, 2, 3)]
    print(J['steps'], J['retry'], J['retry20'])


# ---------------------------------------------------------------- D3.5: two answers that do not fit
def chunks(seed, blend, fs=50, T=4.0, lat=15, ch=50, use=30, amp=1.6):
    """commanded places (cm) from answers of 1 s; every answer has its own small error (standard deviation 1.6 cm) and starts from an old position
    blend 0: the new answer is played from its beginning, which is 0.3 s old; 1: the part that is already over is skipped; 2: skipped, and changed slowly"""
    r = np.random.default_rng(seed)
    f1, f2, h = r.uniform(0.25, 0.45), r.uniform(0.6, 1.0), r.uniform(0, 2 * pi, 2)
    tgt = lambda t: 10 * np.sin(2 * pi * f1 * t + h[0]) + 3 * np.sin(2 * pi * f2 * t + h[1])
    n = int(T * fs)

    def answer(x, i):
        q = np.arange(ch + lat) / fs
        w = np.exp(-q / 0.12)
        return (tgt(i / fs + q) + r.normal() * amp) * (1 - w) + x * w

    plan, start, pend, out = answer(tgt(0), 0), 0, None, []
    for i in range(n):
        k = i - start
        if k == use - lat:
            pend = answer(plan[k], i)
        if k == use:
            if blend == 2:  # fixed while the new answer is calculated, then 0.3 s of change from the old answer to the new one
                old, new = plan[k:], pend[lat:].copy()
                m = min(len(old), len(new))
                w = np.clip(np.arange(m) / 15, 0, 1)
                w = w * w * (3 - 2 * w)
                new[:m] = old[:m] * (1 - w) + new[:m] * w
                plan = new
            else:
                plan = pend[lat:] if blend else pend
            start, k = i, 0
        out.append(plan[min(k, len(plan) - 1)])
    return np.array(out)


if do('chunks'):
    S = range(1000)
    J['chunks'] = {nm: st([10 * np.abs(np.diff(chunks(s, b))).max() for s in S]) for nm, b in (('replace', 0), ('skip', 1), ('continue', 2))}  # largest step in 20 ms, mm
    big = np.array([[10 * np.abs(np.diff(chunks(s, b))).max() for b in (0, 1, 2)] for s in S])
    ex = int(np.abs(np.log(big / big.mean(0))).sum(1).argmin())  # the example whose three largest steps are closest to the means
    J['chunks_example'] = dict(seed=ex, t=[round(i / 50, 2) for i in range(200)], replace=np.round(chunks(ex, 0), 2).tolist(), skip=np.round(chunks(ex, 1), 2).tolist(), cont=np.round(chunks(ex, 2), 2).tolist(),
                               step=[round(10 * float(np.abs(np.diff(chunks(ex, b))).max()), 1) for b in (0, 1, 2)])
    print(J['chunks'], ex, J['chunks_example']['step'])


# ---------------------------------------------------------------- D3.7: a slow part and a fast part
def cups(seed, T=8.0, fs=50):
    r = np.random.default_rng(seed)
    t = np.arange(int(T * fs)) / fs
    w = lambda a, f: r.uniform(*a) * np.sin(2 * pi * r.uniform(*f) * t + r.uniform(0, 2 * pi))
    c = [np.column_stack([x + w((5, 9), (0.2, 0.4)) + w((2, 4), (0.6, 0.9)), w((6, 11), (0.15, 0.3)) + w((1.5, 3.5), (0.7, 1.0))]) for x in (-18, 18)]
    return c[0], c[1], np.where(t < r.uniform(3, 5), 1, 0)  # green, blue, which cup is asked for (first blue, later green)


def hand(G, B, word, slow, fast, period=1.0, delay=0.4, fs=50, near=14.0, alone=99.0):
    """slow: a picture every `period` seconds, its answer (which cup, where) arrives `delay` later. fast: a camera at the hand, 50 looks per second,
    sees cups that are closer than 14 cm (without the slow part it gets a camera that sees the whole table, and goes to the nearest cup). The hand moves at most 80 cm/s."""
    h, g, pend, H = np.array([0.0, -2.0]), None, [], []
    for i in range(len(word)):
        if slow and int((i + 1e-6) / (period * fs)) != int((i - 1 + 1e-6) / (period * fs)) or slow and i == 0:  # 0.25 s: alternately 12 and 13 steps
            pend.append((i + round(delay * fs), (B if word[i] else G)[i].copy(), word[i]))
        while pend and pend[0][0] <= i:
            g = pend.pop(0)
        aim = g[1] if g is not None else None
        if fast:
            c = [(np.hypot(*(q[i] - h)), q[i], w) for q, w in ((B, 1), (G, 0)) if not (slow and (g is None or g[2] != w))]
            c = [z for z in c if z[0] < (near if slow else alone)]
            if c:
                aim = min(c, key=lambda z: z[0])[1]
        if aim is not None:
            s = (aim - h) * 0.22
            h = h + s * min(1, 1.6 / max(np.hypot(*s), 1e-9))
        H.append(h.copy())
    H = np.array(H)
    e = np.hypot(*(H - np.where(word[:, None] == 1, B, G)).T)
    return H, e


if do('dual'):
    N = 200
    C = [cups(s) for s in range(N)]
    share = lambda *a, **k: [100 * float((hand(*c, *a, **k)[1] < 2.5).mean()) for c in C]
    J['dual'] = dict(slow=st(share(1, 0)), fast=st(share(0, 1)), both=st(share(1, 1)), fast_14cm=st(share(0, 1, alone=14.0)))
    print(J['dual'], flush=True)
    J['dual_period'] = {str(p): [st(share(1, f, period=p)) for f in (0, 1)] for p in (0.1, 0.25, 0.5, 1.0, 2.0)}
    J['dual_delay'] = {str(q): [st(share(1, f, period=0.1, delay=q)) for f in (0, 1)] for q in (0.0, 0.1, 0.2, 0.4, 0.8)}
    # a cup that jumps 30 cm away: the fast part does not see it any more (its camera sees 14 cm)
    # it jumps at a random moment between 3 and 4 s: the wait for the next picture of the slow part is then between 0 and 1 s
    when = 150 + np.random.default_rng(12).integers(0, 50, N)
    def jump(c, k, f):
        G, B, w = [q.copy() for q in c]
        w[:] = 1
        B[k:] += [-30.0, 0]
        _, e = hand(G, B, w, 1, f)
        z = np.nonzero(e[k:] < 2.5)[0]
        return z[0] / 50 if len(z) else 5.0
    J['dual_jump_s'] = {str(f): st([jump(c, k, f) for c, k in zip(C, when)]) for f in (0, 1)}
    m = [abs(share_ - J['dual']['both']['mean']) for share_ in share(1, 1)]
    J['dual_example'] = int(np.argmin(m))
    print(J['dual_period'], J['dual_delay'], J['dual_jump_s'], J['dual_example'])


# ---------------------------------------------------------------- D3.9: how much do a few tries say?
if do('tries'):
    J['wilson'] = {f'{k}/{n}': wilson(k, n) for k, n in ((1, 1), (8, 10), (16, 20), (40, 50), (80, 100), (400, 500), (18, 20), (20, 20), (10, 10), (0, 20), (17, 20), (100, 100), (11, 20), (30, 100), (97, 100), (57, 100))}
    # two robots with the true rates p and q, n tries each: how often does the WORSE one have more successes?
    from math import comb
    pmf = lambda n, p: np.array([comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)])
    def worse(n, p, q):
        a, b = pmf(n, p), pmf(n, q)
        return [round(100 * float(sum(a[i] * b[j] for i in range(n + 1) for j in range(n + 1) if j > i)), 1), round(100 * float((a * b).sum()), 1)]
    J['worse_wins'] = {n: worse(n, 0.8, 0.7) for n in (5, 10, 20, 50, 100)}  # [worse one ahead, same number], in percent
    print(J['wilson'], J['worse_wins'])


# ---------------------------------------------------------------- D3.9 / D3.G21: comparisons in pairs (Bradley-Terry)
TRUE = np.array([1.7, 1.2, 0.55, 0.0, -0.6, -1.3])


def strengths(W, it=60):
    """W[a, b]: how often a won against b -> strengths with mean 0 (Newton steps; a weak pull to 0 keeps them finite)"""
    th = np.zeros(len(W))
    N = W + W.T
    for _ in range(it):
        P = 1 / (1 + np.exp(th[None] - th[:, None]))
        th = th + (W.sum(1) - (N * P).sum(1) - 0.15 * th) / (0.15 + (N * P * (1 - P)).sum(1))
        th -= th.mean()
    return th


if do('pairs'):
    KS = (10, 25, 50, 100, 200, 400, 600, 1000)
    R = 1000
    best, order, right = (np.zeros(len(KS)) for _ in range(3))
    r = np.random.default_rng(4)
    for _ in range(R):
        W = np.zeros((6, 6))
        k0 = 0
        for j, k in enumerate(KS):
            for _ in range(k - k0):
                a, b = r.choice(6, 2, replace=False)
                w = a if r.random() < 1 / (1 + math.exp(TRUE[b] - TRUE[a])) else b
                W[w, a + b - w] += 1
            k0 = k
            th = strengths(W)
            o = np.lexsort((r.random(6), -np.round(th, 9)))  # equal strengths: the order is drawn
            best[j] += o[0] == 0
            order[j] += (o == np.arange(6)).all()
            rank = np.argsort(o)  # place of each robot in the order that was drawn: 0 is the first. All three counts use this same order
            right[j] += np.mean([rank[a] < rank[b] for a in range(6) for b in range(a + 1, 6)])
    J['pairs'] = {k: dict(best=round(100 * best[j] / R, 1), all_right=round(100 * order[j] / R, 1), pairs_right=round(100 * right[j] / R, 1)) for j, k in enumerate(KS)}
    J['pairs_true'] = TRUE.tolist()
    J['pairs_chance'] = {'neighbour K:L': round(100 / (1 + math.exp(1.2 - 1.7)), 1), 'K:Q': round(100 / (1 + math.exp(-1.3 - 1.7)), 1)}
    print(J['pairs'], J['pairs_chance'])

if do('small'):
    # five of the 50 recordings are kept back (--dataset.eval_split=0.1), so 45 recordings of 15 s with 30 pictures per second are used
    J['training'] = dict(steps=20000, batch=64, seen=20000 * 64, frames=45 * 15 * 30, times=round(20000 * 64 / (45 * 15 * 30), 1), times_all_50=round(20000 * 64 / (50 * 15 * 30), 1), steps_10_passes=round(10 * 45 * 15 * 30 / 64))
    J['gr00t'] = dict(real_h=88, generated_h=827, factor=round(827 / 88, 1))
    print(J['training'], J['gr00t'])


# ---------------------------------------------------------------- D3.G11: why the easy rule comes first
if do('shortcut'):
    # answer = w x + b, x: place of the lemon beside the usual one (unit 10 cm), true rule w = 1, b = 0. One step of the training
    # (learning rate 0.5, squared error) multiplies the error of b by 0.5 and the error of w by 1 - 0.5 s^2, s: spread of x in the examples
    eta, R = 0.5, {}
    for s_cm in (1, 3, 6):
        k = 1 - eta * (s_cm / 10) ** 2
        w100 = 1 - k**100
        R[s_cm] = dict(factor=round(k, 4), steps_to_5=math.ceil(math.log(0.05) / math.log(k)), w_after_100=round(w100, 3), miss_12cm=round(12 * (1 - w100), 1))
    J['shortcut'] = dict(spread=R, steps_b=math.ceil(math.log(0.05) / math.log(1 - eta)))
    print(J['shortcut'])

# ---------------------------------------------------------------- D3.G20: how many tries?
if do('many'):
    from math import comb
    from scipy import stats

    # tries for each of two robots: 80% chance to find the difference, 5% false alarms. The same way as in D2.G23 (D2_part2_deeper_numbers.py)
    first = lambda p, q: math.ceil(round((1.96 + 0.84) ** 2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2, 6))  # the formula, for a first plan

    def found(p, q, n):
        """How often does Fisher's exact test say "different" (p < 0.05), if the true rates are p and q?"""
        A, B, s = stats.binom.pmf(range(n + 1), n, p), stats.binom.pmf(range(n + 1), n, q), 0.0
        for t in range(2 * n + 1):  # t: successes of both robots together
            i = np.arange(max(0, t - n), min(n, t) + 1)
            w = A[i] * B[t - i]
            if w.sum() > 1e-9:
                h = stats.hypergeom.pmf(i, 2 * n, t, n)
                o = np.sort(h)
                s += w[np.cumsum(o)[np.searchsorted(o, h * (1 + 1e-7), side='right') - 1] < 0.05].sum()
        return s

    def exact(p, q):
        n = first(p, q)
        while found(p, q, n) < 0.8:
            n += max(1, n // 40)
        while found(p, q, n - 1) >= 0.8:
            n -= 1
        return n

    J['tries_needed'] = {f'{p}-{q}': [first(p / 100, q / 100), exact(p / 100, q / 100)] for p, q in ((90, 70), (90, 80), (80, 70), (80, 60), (80, 75), (95, 90))}
    # same scenes for both robots: only the scenes with different results count (sign test, McNemar)
    sign = lambda a, b: round(min(1, 2 * sum(comb(a + b, k) for k in range(max(a, b), a + b + 1)) / 2 ** (a + b)), 4)
    J['sign'] = {f'{a}:{b}': sign(a, b) for a, b in ((8, 0), (6, 0), (5, 0), (7, 1), (9, 3), (12, 4), (10, 6), (15, 5), (14, 6))}
    # looking again after every 10 pairs of tries and stopping at the first p < 0.05: two equal robots (70%)
    r = np.random.default_rng(8)
    def stop(looks, n=100, p=0.7):
        a, b = (np.cumsum(r.random(n) < p) for _ in range(2))
        for k in looks:
            q = (a[k - 1] + b[k - 1]) / (2 * k)
            if 0 < q < 1 and abs(a[k - 1] - b[k - 1]) / k / math.sqrt(2 * q * (1 - q) / k) > 1.959964:
                return 1
        return 0
    J['peeking'] = {nm: round(100 * float(np.mean([stop(L) for _ in range(20000)])), 1) for nm, L in (('once', [100]), ('every10', range(10, 101, 10)))}
    # ten tries from the same start are not ten independent tries: n / (1 + (m - 1) rho)
    J['cluster'] = {f'{n} tries, {m} per start, rho {rho}': round(n / (1 + (m - 1) * rho), 1) for n, m, rho in ((100, 10, 0.5), (100, 10, 0.2), (100, 1, 0.5))}
    print(J['tries_needed'], J['sign'], J['peeking'], J['cluster'])

# ---------------------------------------------------------------- D3.G22: does the simulator put the robots into the right order?
if do('sim'):
    real = np.array([0.85, 0.60, 0.55, 0.20])
    for nm, sim in (('pessimist', real * 0.5), ('swapped', np.array([0.80, 0.50, 0.58, 0.22])), ('wrong', np.array([0.55, 0.60, 0.50, 0.65]))):
        v = [max([abs(real[i] - real[j]) for j in range(4) if (sim[i] < sim[j]) != (real[i] < real[j])] + [0]) for i in range(4)]
        J.setdefault('sim', {})[nm] = dict(sim=np.round(sim, 3).tolist(), r=round(float(np.corrcoef(real, sim)[0, 1]), 2), mmrv=round(float(np.mean(v)), 3))
    J['sim']['real'] = real.tolist()
    print(J['sim'])

# ---------------------------------------------------------------- D3.G14: the best of c saved models, all with the same true rate p, n tries each
if do('choose'):
    from math import comb
    J['choose'] = {}
    for c in (1, 4, 10):
        for n in (20, 100):
            p = 0.6
            F = np.cumsum([comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]) ** c  # distribution of the largest of c results
            J['choose'][f'{c} of {n}'] = round(100 * float((np.diff(np.r_[0, F]) * np.arange(n + 1)).sum()) / n, 2)
    print(J['choose'])

json.dump(J, open(OUT, 'w'), indent=0)
