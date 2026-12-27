"""Weak arm: a reward from comparisons, and learning from old recordings only. The same table as in the exercise (numba copy), 50 arms for each number.

    python3 D2/D2_part1_comparisons_and_offline.py            about 3 minutes

"Good" = the middle of the last five exams is above one half. Results: D2_part1_comparisons_and_offline.json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json, random, math, numpy as np

sys.path.insert(0, (ROOT + '/webots_exercises/D2_1_too_weak/controllers/swing_up'))
import practice as P
from practice import *
import numba as nb

R = {}


# ---------- shared fast pieces (numba copy of practice.py)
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
def exam(Q):
    q = -math.pi / 2
    w = 0.0
    up = 0
    for t in range(200):
        q, w = mv(q, w, (np.argmax(Q[cel(q, w)]) - 1) * 2.0)
        up += math.sin(q) > 0.87
    return up / 200


@nb.njit
def learn(seed, rounds, rw, eps):  # rw: reward per cell
    np.random.seed(seed)
    Q = np.zeros((900, 3))
    C = []
    for n in range(rounds):
        if n % 20 == 0:
            C.append(exam(Q))
        q = -math.pi / 2 + np.random.uniform(-0.1, 0.1)
        w = 0.0
        c = cel(q, w)
        rate = 0.35 - 0.3 * n / rounds
        for _ in range(120):
            a = np.random.randint(0, 3) if np.random.random() < eps else int(np.argmax(Q[c]))
            q, w = mv(q, w, (a - 1) * 2.0)
            d = cel(q, w)
            Q[c, a] += rate * (rw[d] + 0.95 * Q[d].max() - Q[c, a])
            c = d
    C.append(exam(Q))
    return Q, np.array(C)


# ---------- 1. reward from comparisons
ang = (np.arange(36) + 0.5) * 2 * np.pi / 36 - np.pi / 2
true = np.repeat((np.sin(ang) - 1) / 2, 25)


@nb.njit
def clip_(seed, Q, eps, T):
    np.random.seed(seed)
    q = np.random.uniform(-math.pi, math.pi)
    w = np.random.uniform(-6, 6)
    o = np.zeros(T, np.int64)
    for t in range(T):
        c = cel(q, w)
        a = np.random.randint(0, 3) if np.random.random() < eps else int(np.argmax(Q[c]))
        q, w = mv(q, w, (a - 1) * 2.0)
        o[t] = cel(q, w) // 25
    return o


def prefs(seed, N, wrong=0.0):
    rng = np.random.default_rng(seed)
    th = np.zeros(36)
    Q = np.zeros((900, 3))
    X = []
    Y = []
    for k in range(N):
        a = clip_(int(rng.integers(1e9)), Q, 1.0, 20)
        b = clip_(int(rng.integers(1e9)), Q, 1.0, 20)
        fa = np.bincount(a, minlength=36) / 20
        fb = np.bincount(b, minlength=36) / 20
        y = float(((np.sin(ang) * fa).sum()) > ((np.sin(ang) * fb).sum()))
        y = 1 - y if rng.random() < wrong else y
        X.append(fa - fb)
        Y.append(y)
    if N:
        X = np.array(X)
        Y = np.array(Y)
        L = np.zeros((36, 36))
        for i in range(36):
            L[i, i] += 2
            L[i, (i + 1) % 36] -= 1
            L[i, (i - 1) % 36] -= 1
        for it in range(3000):
            p = 1 / (1 + np.exp(-X @ th * 4))
            th += 0.5 * (X.T @ (Y - p) * 4 / len(Y) - 0.02 * L @ th - 0.002 * th)
    return th


good = lambda C: float(np.median(C[-5:]))
NS = 50
R['pref'] = {}
for N in (0, 5, 10, 20, 50, 100, 200, -1):  # -1: the true reward
    e, rk, sg = [], [], []
    for s in range(NS):
        if N < 0:
            rw = (np.sin(ang) - 1) / 2
        else:
            th = prefs(s, N)
            rw = th - th.max()
            rw = rw / max(1e-9, -rw.min()) if N else rw
        Q, C = learn(s, 1000, np.repeat(rw, 25), 0.1)
        e.append(good(C))
        rk.append(np.corrcoef(rw, np.sin(ang))[0, 1] if N else 0)
    R['pref'][N] = dict(up=float(np.mean(e)), good=int((np.array(e) > 0.5).sum()), corr=float(np.mean(rk)), arms=NS)
    print('comparisons', N, R['pref'][N], flush=True)
R['pref_th'] = {str(N): prefs(0, N).round(3).tolist() for N in (10, 20, 50, 200)}


# ---------- 2. old data only
TEACH = []  # trained arms that stand well: a different one for each repetition
k = 0
while len(TEACH) < NS:
    Q, C = learn(500 + k, 1000, true, 0.1)
    if C[-1] > 0.8:
        TEACH.append(Q)
    k += 1
print('teachers from', k, 'arms')


def data(kind, seed, n):
    """n decisions of teacher number seed, a share of them at random"""
    rng = random.Random(seed)
    Qb = TEACH[seed]
    D = []
    while len(D) < n:
        q, w = -math.pi / 2 + rng.uniform(-0.1, 0.1), 0.0
        for t in range(120):
            c = cel(q, w)
            a = int(np.argmax(Qb[c])) if rng.random() > kind else rng.randrange(3)
            q, w = mv(q, w, (a - 1) * 2.0)
            D.append((c, a, cel(q, w)))
    return np.array(D[:n])


@nb.njit
def fit(D, rw, sweeps, pen, first):
    Q = np.full((900, 3), first)
    N = np.zeros((900, 3))
    for i in range(len(D)):
        N[D[i, 0], D[i, 1]] += 1
    for s in range(sweeps):
        S = np.zeros((900, 3))
        for i in range(len(D)):
            c, a, d = D[i]
            S[c, a] += rw[d] + 0.95 * Q[d].max()
        for c in range(900):
            for a in range(3):
                Q[c, a] = S[c, a] / N[c, a] if N[c, a] > 0 else (first if pen == 0 else -20.0)
    return Q, N


R['off'] = {}
for nm, k in (('no random', 0.0), ('10% random', 0.1), ('30% random', 0.3), ('half random', 0.5), ('all random', 1.0)):
    for n in (6000, 30000):
        r = [[], [], []]
        v, true_v, seen = [], [], []
        for s in range(NS):
            D = data(k, s, n)
            # copying: in every cell do what was done there most often
            cnt = np.zeros((900, 3))
            np.add.at(cnt, (D[:, 0], D[:, 1]), 1)
            r[2].append(exam(cnt + 0.0))
            Q, N = fit(D, true, 300, 0, 0.0)
            r[0].append(exam(Q))
            v.append(Q[cel(-np.pi / 2, 0.0)].max())
            Q, N = fit(D, true, 300, 1, 0.0)
            r[1].append(exam(Q))
            seen.append(int((N > 0).sum()))
        R['off'][f'{nm}|{n}'] = dict(normal=[float(np.mean(r[0])), int((np.array(r[0]) > 0.5).sum())], careful=[float(np.mean(r[1])), int((np.array(r[1]) > 0.5).sum())],
                                     copy=[float(np.mean(r[2])), int((np.array(r[2]) > 0.5).sum())], promised=float(np.mean(v)), seen=float(np.median(seen)), arms=NS)
        q = R['off'][f'{nm}|{n}']
        print(f"{nm:12s} {n // 1200:3d} min | normal: up {q['normal'][0]:.2f}, {q['normal'][1]}/50 stand | careful {q['careful'][0]:.2f}, {q['careful'][1]}/50 | copying {q['copy'][0]:.2f}, {q['copy'][1]}/50 | normal rule promises {q['promised']:.1f} points | seen {q['seen']:.0f} of 2700", flush=True)


def real_return(Q):
    """what a good arm really collects from the start (discounted)"""
    q, w, g, tot = -math.pi / 2, 0.0, 1.0, 0.0
    for t in range(400):
        q, w = mv(q, w, (int(np.argmax(Q[cel(q, w)])) - 1) * 2.0)
        tot += g * (math.sin(q) - 1) / 2
        g *= 0.95
    return tot


R['true_return'] = [float(np.median([real_return(Q) for Q in TEACH])), float(min(real_return(Q) for Q in TEACH)), float(max(real_return(Q) for Q in TEACH))]
print('a good arm really collects', R['true_return'])
json.dump(R, open('D2/D2_part1_comparisons_and_offline.json', 'w'))
