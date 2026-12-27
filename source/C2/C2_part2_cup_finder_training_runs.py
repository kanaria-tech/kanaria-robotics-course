"""Trains the cup finder many times and writes medians and spread to C2_part2_cup_finder_results.json.
Before: python3 C2/C2_part2_synthetic_images_make.py
Use:    python3 C2/C2_part2_cup_finder_training_runs.py          five start numbers, about 20 minutes on a laptop
        python3 C2/C2_part2_cup_finder_training_runs.py equal    after that: photos alone and invented pictures alone with 4,000 steps
Steps:  clean, random, 'without ...' and 'random N' 3,000 steps with 64 pictures each; photos alone 1,500; 'random and photos' 1,000 more steps
        after 'random', each with 48 invented pictures and 16 photos and a smaller learning rate
One start number changes: the first weights, the order of the pictures and which photos are taken from the pool of 800.
Tested on 800 pictures each of four kinds that no network has seen in training. 'photo' = our stand-in for a photo, not a real one."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, time, pickle
from C2_part2_cup_finder_network import *

E = '/tmp/robotics/C2/cup_'
L = lambda k: (lambda q: (q['X'], q['Y']))(np.load(E + k + '.npz'))
TEST = {k: L('test_' + k) for k in ('clean', 'random', 'real', 'room2')}
STEPS = 3000
FILE = ROOT + '/C2/C2_part2_cup_finder_results.json'
runs = {}
t0 = time.time()


def rep(name, p, seed):
    a = {}
    for k, (X, Y) in TEST.items():
        e = err(p, X, Y)
        a[k] = [round(float(np.median(e)), 2), round(float((e < 5).mean() * 100), 1), round(float(np.quantile(e, 0.95)), 1)]
    runs.setdefault(name, []).append(a)
    print(f'{time.time()-t0:5.0f} s', name, 'start', seed, {k: v[0] for k, v in a.items()}, 'photos within 5 cm', a['real'][1], flush=True)


def save():
    out = {'steps': STEPS, 'pictures': 6000, 'test pictures': 800, 'runs': runs, 'median of the runs': {}, 'smallest and largest': {}}
    out['always the middle of the table'] = {k: round(float(np.median(np.hypot(*Y.T))) * 100, 1) for k, (X, Y) in TEST.items()}
    for n, q in runs.items():
        out['median of the runs'][n] = {k: [round(float(np.median([a[k][j] for a in q])), 2) for j in (0, 1, 2)] for k in TEST}
        out['smallest and largest'][n] = {k: [min(a[k][0] for a in q), max(a[k][0] for a in q)] for k in TEST}
    json.dump(out, open(FILE, 'w'), indent=1)


if __name__ == '__main__' and sys.argv[1:] == ['equal']:
    # the same number of steps for all: 4,000, as many as the network with invented pictures and photos has seen in total
    Rn, Re = L('random'), L('real_train')
    runs.update(json.load(open(FILE))['runs'])
    [runs.pop(k, None) for k in list(runs) if k.endswith('4000 steps')]
    for seed in range(5):
        q = np.random.default_rng(1000 + seed).permutation(800)
        for n in (20, 100, 400):
            rep(f'photos {n}, 4000 steps', fit(Re[0][q[:n]], Re[1][q[:n]], 4000, seed=seed), seed)
        rep('random, 4000 steps', fit(*Rn, 4000, seed=seed), seed)
        save()
elif __name__ == '__main__':
    C_, Rn, Re = L('clean'), L('random'), L('real_train')
    keep = {}
    for seed in range(5):
        pc = fit(*C_, STEPS, seed=seed)
        rep('clean', pc, seed)
        pr = fit(*Rn, STEPS, seed=seed)
        rep('random', pr, seed)
        q = np.random.default_rng(1000 + seed).permutation(800)
        for n in (20, 100, 400):
            i = q[:n]
            rep(f'photos {n}', fit(Re[0][i], Re[1][i], STEPS // 2, seed=seed), seed)
            rep(f'random and photos {n}', fit(*Rn, STEPS // 3, lr=5e-4, p=pr, seed=seed, mix=(Re[0][i], Re[1][i])), seed)
        if seed == 0:
            keep = {'clean': pc, 'random': pr}
            pickle.dump({k: [(np.asarray(w), np.asarray(b)) for w, b in p] for k, p in keep.items()}, open(E + 'networks.pkl', 'wb'))
        save()
    # which kind of variety does the work: one kind switched off at a time
    for k in ('surfaces', 'light', 'things', 'camera', 'sensor'):
        X = L('no_' + k)
        for seed in range(5):
            rep('without ' + k, fit(*X, STEPS, seed=seed), seed)
        save()
    # how many invented pictures
    for n in (100, 500, 2000):
        for seed in range(5):
            rep(f'random {n}', fit(Rn[0][:n], Rn[1][:n], STEPS, seed=seed), seed)
        save()
