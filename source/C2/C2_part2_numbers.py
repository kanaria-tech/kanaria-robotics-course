"""Numbers for part 2: sensitivity, how much variety, adaptation, identification, wear."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, json, time
from numba import njit

LIMIT = 30.0
GOAL = 1.5
SHELF = 1.65
DT = 0.01


@njit(cache=True)
def sim(kp, kd, mass, fr, delay, motor=1.0, noise=0.0, seed=0, trace=None):
    """returns (time or 9 crash, furthest position)"""
    if noise > 0:
        np.random.seed(seed)
    x = v = 0.0
    arr = 0.0
    n = int(round(delay / DT))
    buf = np.zeros(n + 1)
    mx = 0.0
    vm = 0.0
    xo = 0.0
    for i in range(500):
        xm = x + (np.random.normal(0, noise) if noise > 0 else 0.0)
        f = kp * (GOAL - xm) - kd * (v if noise == 0 else v + np.random.normal(0, noise * 20))
        f = max(-LIMIT, min(LIMIT, f))
        buf[i % (n + 1)] = f
        f = buf[(i - n) % (n + 1)] if i >= n else 0.0
        f = f * motor - fr * max(-1.0, min(1.0, v / 0.02))
        v += DT * f / mass
        x += DT * v
        mx = max(mx, x)
        if trace is not None:
            trace[i] = x
        if x > SHELF and trace is None:
            return 9.0, x
        if abs(x - GOAL) > 0.05:
            arr = (i + 1) * DT
    return (arr if arr < 4.9 else 6.0), mx


@njit(cache=True)
def train(W, G):
    best = 99.0
    bi = 0
    for i in range(len(G)):
        t = 0.0
        for w in range(len(W)):
            t += sim(G[i, 0], G[i, 1], W[w, 0], W[w, 1], W[w, 2], W[w, 3])[0]
            if t / len(W) > best:
                break
        else:
            best = t / len(W)
            bi = i
    return best, G[bi, 0], G[bi, 1]


r = np.random.default_rng(1)
G = np.c_[np.exp(r.uniform(1.6, 6, 4000)), np.exp(r.uniform(0.7, 4.6, 4000))]
out = {}
# 1 sensitivity: gains tuned for nominal world with a moderate safety. How far does it overshoot when ONE thing is different?
nom = (2.0, 2.0, 0.05, 0.85)
b = train(np.array([nom]), G)
print('tuned for the right world', b)
kp, kd = b[1], b[2]


@njit(cache=True)
def over(kp, kd, mass, fr, delay, motor):
    tr = np.zeros(500)
    sim(kp, kd, mass, fr, delay, motor, 0.0, 0, tr)
    return tr.max()


print('nominal furthest', over(kp, kd, *nom))
tests = {
    'Heavier: +50% mass': (3.0, 2.0, 0.05, 0.85),
    'Delay 50 ms longer': (2.0, 2.0, 0.10, 0.85),
    'Friction half as large': (2.0, 1.0, 0.05, 0.85),
    'Motor 15% weaker': (2.0, 2.0, 0.05, 0.85 * 0.85),
    'Motor 15% stronger': (2.0, 2.0, 0.05, 0.85 * 1.15),
    'Friction twice': (2.0, 4.0, 0.05, 0.85),
    'Lighter -30%': (1.4, 2.0, 0.05, 0.85),
}
out['sens'] = {k: round((over(kp, kd, *w) - 1.5) * 100, 1) for k, w in tests.items()}
print(out['sens'])
# 2 how much variety: 300 real worlds, parcels 0..6 kg, friction 1..3, delay 30..70 ms, motor .8...95
R = np.c_[2 + r.uniform(0, 6, 300), r.uniform(1, 3, 300), r.uniform(0.03, 0.07, 300), r.uniform(0.8, 0.95, 300)]


def practice(s, seed, n=60):
    q = np.random.default_rng(seed)
    j = lambda lo, hi: q.uniform(lo, hi, n)
    # centre = what you believe (empty cart, light friction, small delay), s = how far around it you practise
    # s = 1: 2 to 10 kg, 0.1 to 4 N, 0 to 100 ms, motor 75 to 100%. The motor never falls below 20%
    return np.c_[2 + j(0, 1) * 8 * s, np.maximum(0, 1 + j(-0.3, 1) * 3 * s), j(0, 1) * 0.10 * s, np.maximum(0.2, 1 - j(0, 1) * 0.25 * s)]


rows = []
for s in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 4.0):
    ok = []
    tm = []
    pr = []
    for seed in range(6):
        b = train(practice(s, seed), G)
        t = np.array([sim(b[1], b[2], *w)[0] for w in R])
        ok.append((t < 5).mean())
        tm.append(t[t < 5].mean() if (t < 5).any() else np.nan)
        pr.append(b[0])
    rows.append((s, np.mean(ok) * 100, np.nanmean(tm), np.mean(pr)))
    print('variety %.1f real ok %.0f%% time %.2f practice %.2f' % rows[-1])
out['variety'] = [[None if np.isnan(z) else round(float(z), 3) for z in q] for q in rows]  # None: no world was solved, so there is no time
json.dump(out, open((ROOT + '/C2/C2_part2_chart_data.json'), 'w'), indent=0)
