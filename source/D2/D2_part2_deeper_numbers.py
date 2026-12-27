"""Calculations for the Go deeper part of lecture D2_2 (G15 errors add up, G16 from movements to a wish, G23 is B better than A).
Pure numpy and scipy, about one minute. Writes D2/D2_part2_deeper_numbers.json and D2/intermediate/wish.pkl (one example for the picture)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, pickle, numpy as np
from scipy import stats

R = {}

# ---------------- G15: a copy makes a mistake with probability e in a situation that it knows
# no way back: after the first mistake every later step costs 1. way back: a mistake costs 5 steps, then it is back.
e, back = 0.01, 5
rng = np.random.default_rng(0)
R['errors'] = dict(e=e, back=back, T=[], no_way=[], no_way_formula=[], way=[], bound=[], bound_back=[], perfect=[])
for T in (25, 50, 100, 200, 400, 800):
    first = rng.geometric(e, 200000)  # step of the first mistake
    lost = np.clip(T - first + 1, 0, None).mean()
    # way back: simulate the chain
    cost = np.zeros(20000)
    left = np.zeros(20000, int)
    for t in range(T):
        new = (left == 0) & (rng.random(20000) < e)
        left[new] = back
        cost += left > 0
        left = np.maximum(left - 1, 0)
    q = R['errors']
    q['T'].append(T); q['no_way'].append(round(float(lost), 2)); q['no_way_formula'].append(round(T - (1 - e) * (1 - (1 - e) ** T) / e, 2))
    q['way'].append(round(float(cost.mean()), 2)); q['bound'].append(e * T * T); q['bound_back'].append(back * e * T); q['perfect'].append(round((1 - e) ** T * 100, 1))
print('G15', json.dumps(R['errors'], indent=None))

# ---------------- G16: a world of 9 x 9 fields. grass costs 1, mud costs 1 + 6. The teacher walks the cheapest way to the flag.
# Learners get 20 walks in ONE world and are tested in 200 other worlds (other mud, other flag).
S, ACT = 9, [(0, 1), (0, -1), (1, 0), (-1, 0)]


def world(r):
    mud = np.zeros((S, S), bool)
    for _ in range(4):  # four puddles of 2 x 3 fields
        a, b = r.integers(0, S - 2, 2)
        mud[a : a + 2, b : b + 3] = True
    while True:
        g = tuple(r.integers(0, S, 2))
        if not mud[g]:
            return mud, g


def values(cost, goal, soft=0.0, n=250):
    """cheapest (or, with soft > 0, 'softly' cheapest) cost to the flag from every field"""
    V = np.full((S, S), 200.0); V[goal] = 0
    Q = np.zeros((4, S, S))
    for _ in range(n):
        for i, (a, b) in enumerate(ACT):
            W = np.full((S, S), 1e3)
            x0, x1 = max(0, -a), S - max(0, a)
            y0, y1 = max(0, -b), S - max(0, b)
            W[x0:x1, y0:y1] = (V + cost)[x0 + a : x1 + a, y0 + b : y1 + b]
            Q[i] = W
        N = Q.min(0) if soft == 0 else -soft * np.log(np.exp(-(Q - Q.min(0)) / soft).sum(0)) + Q.min(0)
        N[goal] = 0
        if np.abs(N - V).max() < 1e-6:
            break
        V = N
    return V, Q


def walk(choose, start, goal, n=60):
    p, P = start, [start]
    for _ in range(n):
        if p == goal:
            break
        a = ACT[choose(p)]
        p = (min(max(p[0] + a[0], 0), S - 1), min(max(p[1] + a[1], 0), S - 1))
        P.append(p)
    return P


def irl(mud, goal, walks, rounds=60, lr=0.6):
    """maximum entropy: find the price of a mud field so that the soft planner steps into the mud as often as the teacher"""
    f_teacher = np.mean([sum(mud[p] for p in w[1:]) for w in walks])
    w = 0.0
    for _ in range(rounds):
        cost = 1 + w * mud
        V, Q = values(cost, goal, soft=0.5)
        P = np.exp(-(Q - Q.min(0)) / 0.5); P /= P.sum(0)
        f = 0
        D = np.zeros((S, S))
        for k in walks:
            D[k[0]] += 1 / len(walks)
        for _ in range(60):
            D2 = np.zeros((S, S)); D[goal] = 0
            for i, (a, b) in enumerate(ACT):
                M = D * P[i]
                x, y = np.nonzero(M > 1e-9)
                np.add.at(D2, (np.clip(x + a, 0, S - 1), np.clip(y + b, 0, S - 1)), M[x, y])
            f += (D2 * mud).sum(); D = D2
        w = max(0.0, w + lr * (f - f_teacher))
    return w


example = None
G, wts = {'copy of the place': [], 'copy of the view': [], 'wish': []}, []
for lesson in range(30):
    r = np.random.default_rng(lesson)
    while True:
        mud, goal = world(r)
        V, Q = values(1 + 6 * mud, goal)
        walks = []
        while len(walks) < 20:
            s = tuple(r.integers(0, S, 2))
            if not mud[s] and s != goal:
                walks.append(walk(lambda p: int(Q[:, p[0], p[1]].argmin()), s, goal))
        # the lesson must show the wish: at least five walks avoid mud on the direct way
        direct = values(np.ones((S, S)), goal)[0]
        if sum(len(w) - 1 > direct[w[0]] for w in walks) >= 5:
            break
    pairs = [(p, ACT.index((q[0] - p[0], q[1] - p[1]))) for w in walks for p, q in zip(w[:-1], w[1:])]
    pad = lambda m: np.pad(m, 1, constant_values=True)

    def view(mud, goal, p):  # what the walker sees: the eight fields around it and the direction to the flag
        d = np.array([goal[0] - p[0], goal[1] - p[1]], float)
        return np.r_[pad(mud)[p[0] : p[0] + 3, p[1] : p[1] + 3].ravel() * 1.0, 1.5 * d / max(1, np.abs(d).max())]

    Fv = np.array([view(mud, goal, p) for p, _ in pairs]); Av = np.array([a for _, a in pairs]); Fp = np.array([p for p, _ in pairs], float)
    w = irl(mud, goal, walks); wts.append(w)
    ok = {k: 0 for k in G}
    n = 0
    for t in range(50):
        m2, g2 = world(r)
        c2 = 1 + 6 * m2
        Vt, Qt = values(c2, g2)
        Vw, Qw = values(1 + w * m2, g2)
        for _ in range(4):
            while True:
                s = tuple(r.integers(0, S, 2))
                if not m2[s] and s != g2:
                    break
            n += 1
            rules = {
                'copy of the place': lambda p: int(Av[np.argmin(np.abs(Fp - p).sum(1))]),
                'copy of the view': lambda p: int(Av[np.argmin(((Fv - view(m2, g2, p)) ** 2).sum(1))]),
                'wish': lambda p: int(Qw[:, p[0], p[1]].argmin()),
            }
            res = {}
            for k, f in rules.items():
                W = walk(f, s, g2)
                res[k] = (W, bool(W[-1] == g2 and sum(c2[p] for p in W[1:]) <= Vt[s] + 1e-6))  # as cheap as the teacher
                ok[k] += res[k][1]
            if example is None and Vt[s] >= 9 and [res[k][1] for k in G] == [False, False, True] and len({*map(tuple, res['copy of the view'][0])}) > 4:
                example = dict(mud=mud, goal=goal, walks=sorted(walks, key=lambda w: abs(w[0][0] - goal[0]) + abs(w[0][1] - goal[1]) - len(w))[:8], mud2=m2, goal2=g2, res=res, price=w)
    for k in G:
        G[k].append(100 * ok[k] / n)
pickle.dump(example, open('D2/intermediate/wish.pkl', 'wb'))
R['irl'] = dict(lessons=30, worlds=50, starts=4, walks=20, price_teacher=6, price_found=[round(float(np.min(wts)), 1), round(float(np.median(wts)), 1), round(float(np.max(wts)), 1)], **{k: [round(float(np.mean(v)), 1), round(min(v), 1), round(max(v), 1)] for k, v in G.items()})
print('G16', R['irl'], flush=True)

# ---------------- G23: comparing two robots
ex = lambda a, b, n: stats.fisher_exact([[a, n - a], [b, n - b]])[1]
R['fisher'] = {f'{a}:{b}/{n}': float(f'{ex(a, b, n):.2g}') for a, b, n in ((8, 6, 10), (16, 12, 20), (40, 30, 50), (80, 60, 100), (160, 120, 200))}
print('Fisher', R['fisher'])


def power(p, q, n):  # chance that the exact test says "different" (p < 0.05)
    k = np.arange(n + 1)
    P, Q = stats.binom.pmf(k, n, p), stats.binom.pmf(k, n, q)
    T = np.zeros((n + 1, n + 1))
    ia = np.where(P > 1e-7)[0]; ib = np.where(Q > 1e-7)[0]
    s = 0.0
    for i in ia:
        for j in ib:
            if abs(i - j) > 0.02 * n and ex(i, j, n) < 0.05:
                s += P[i] * Q[j]
    return s


R['needed'] = {}
for p, q in ((0.5, 0.9), (0.7, 0.9), (0.7, 0.85), (0.7, 0.8)):
    z = 1.96 + 0.8416
    n = int(z * z * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2)
    step = max(1, n // 40)
    while power(p, q, n) < 0.8:
        n += step
    while power(p, q, n - 1) >= 0.8:
        n -= 1
    R['needed'][f'{p} {q}'] = [n, round(power(p, q, n), 3)]
    print('tests for each robot', p, 'against', q, ':', R['needed'][f'{p} {q}'], flush=True)
R['power10'] = round(power(0.6, 0.8, 10), 3); R['power100'] = round(power(0.6, 0.8, 100), 3)
print('60 against 80 percent: 10 tests each', R['power10'], ' 100 tests each', R['power100'])

# looking too early: two EQUAL robots (70 percent). After every five tests each somebody looks and stops as soon as p < 0.05.
r = np.random.default_rng(5)
cache = {}
def pv(a, b, n):
    if (a, b, n) not in cache:
        cache[a, b, n] = ex(a, b, n)
    return cache[a, b, n]
once = often = 0
RUN = 20000
A = np.cumsum(r.random((RUN, 100)) < 0.7, 1); B = np.cumsum(r.random((RUN, 100)) < 0.7, 1)
for i in range(RUN):
    once += pv(int(A[i, 99]), int(B[i, 99]), 100) < 0.05
    often += any(pv(int(A[i, n - 1]), int(B[i, n - 1]), n) < 0.05 for n in range(10, 101, 5))
R['peek'] = dict(once=round(100 * once / RUN, 1), often=round(100 * often / RUN, 1), looks=len(range(10, 101, 5)))
print('looking', R['peek'], flush=True)

# pairs or separate lists: two plans with 60 places for each robot. Chance decides for each place, 50 to 50: easy (A 95, B 98 percent) or hard (A 35, B 65 percent).
# Plan 1: one random list for both robots, test of McNemar on the pairs. Plan 2: each robot gets its own random list, Fisher's test.
n = 60
sep = pair = 0
RUN = 20000
r = np.random.default_rng(11)
rate = lambda hard, robot: np.where(hard, (0.35, 0.65)[robot], (0.95, 0.98)[robot])
for i in range(RUN):
    both, own = r.random(n) < 0.5, r.random(n) < 0.5
    a, b, b2 = r.random(n) < rate(both, 0), r.random(n) < rate(both, 1), r.random(n) < rate(own, 1)
    sep += pv(int(a.sum()), int(b2.sum()), n) < 0.05
    x, y = int((a & ~b).sum()), int((~a & b).sum())
    pair += (stats.binomtest(min(x, y), x + y).pvalue if x + y else 1) < 0.05
R['pairs'] = dict(n=n, separate=round(100 * sep / RUN, 1), pairs=round(100 * pair / RUN, 1))
print('pairs', R['pairs'])
json.dump(R, open('D2/D2_part2_deeper_numbers.json', 'w'), indent=1)
