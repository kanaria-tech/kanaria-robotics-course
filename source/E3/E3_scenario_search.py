import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E3_scenario_test import *

"""find a scenario with a contact: random scenarios against a search that varies the most dangerous ones"""
LO = np.array([0.4, 0.3])
HI = np.array([9.0, 2.8])


def run(P):
    return sim(P[:, 0], P[:, 1], 2)


def rand(rng, n=300):
    P = rng.uniform(LO, HI, (n, 2))
    h, m = run(P)
    i = np.where(h > 0)[0]
    return (i[0] + 1 if len(i) else n), P, h  # n runs without a contact also give n: see 'found' below


def hunt(rng, b=6, n=300, sd=0.10):
    X = np.empty((0, 2))
    H = np.empty(0)
    M = np.empty(0)
    while len(X) < n:
        P = rng.uniform(LO, HI, (b, 2))
        if len(X):
            o = np.argsort(M)[:3]
            k = b - 1
            P[:k] = np.clip(X[rng.choice(o, k)] + rng.normal(0, sd, (k, 2)) * (HI - LO), LO, HI)
        h, m = run(P)
        X = np.vstack([X, P])
        H = np.append(H, h)
        M = np.append(M, m)
        if (H > 0).any():
            return int(np.argmax(H > 0)) + 1, X, H, M
    return n, X, H, M


if __name__ == '__main__':
    # 300 repetitions, both methods with at most 300 runs. A repetition without a contact counts with 300 runs.
    a = [rand(np.random.default_rng(i)) for i in range(300)]
    b = [hunt(np.random.default_rng(i)) for i in range(300)]
    for name, q in (('random', [(r[0], (r[2] > 0).any()) for r in a]), ('search', [(r[0], (r[2] > 0).any()) for r in b])):
        runs, found = np.array([r[0] for r in q]), sum(r[1] for r in q)
        print(f'{name}: found in {found} of 300 repetitions, runs: mean {runs.mean():.1f}, median {np.median(runs):.0f}, 90% {np.quantile(runs, 0.9):.0f}')
    G = np.array([(x, y) for x in np.linspace(LO[0], HI[0], 120) for y in np.linspace(LO[1], HI[1], 120)])
    h = run(G)[0]
    print('share of the map with a contact: %d of %d = %.1f %%' % ((h > 0).sum(), len(G), 100 * (h > 0).mean()))
