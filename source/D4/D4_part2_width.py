"""How many neurons does a network with one bit need? Handwritten digits (scikit-learn, 1,797 pictures of 8 x 8), 20 repetitions.

    .venv/bin/python D4/D4_part2_width.py

The first version (D4_shared_small_network_experiments.py width) had 5 repetitions. Every repetition divides the pictures anew into 1,197 for
training and 600 for the test, and starts with other random weights. 8 bits: the weights of the finished 32-bit network are rounded.
The training calculates with 64-bit numbers. Checked for all 120 finished networks (27 December 2026): with 32 bits not one of the 72,000 answers is different.
Result: D4/D4_part2_width.json"""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start
import numpy as np
from sklearn.datasets import load_digits
from D4_part2_sign_reader_training import fit, answers32

d = load_digits()
X, Y = (d.data / 8 - 1).astype(np.float32), d.target
R = {}
for w in (16, 32, 64, 128, 256, 512):
    A = {'32 bits': [], '8 bits': [], '1 bit': []}
    for sd in range(20):
        o = np.random.default_rng(100 + sd).permutation(len(X))
        a, c = o[:1197], o[1197:]
        m = fit([64, w, w, 10], 'float', X[a], Y[a], ep=40, bs=64, lr=3e-3, seed=sd)
        A['32 bits'].append(float((answers32(m, X[c]) == Y[c]).mean()) * 100)
        m.W = [np.round(v / (abs(v).max() / 127)) * (abs(v).max() / 127) for v in m.W]
        A['8 bits'].append(m.acc(X[c], Y[c]) * 100)
        A['1 bit'].append(fit([64, w, w, 10], 'binary', X[a], Y[a], ep=60, bs=64, lr=5e-3, seed=sd).acc(X[c], Y[c]) * 100)
    n = 64 * w + w * w + 10 * w
    R[w] = dict(weights=n, kB={'32 bits': n * 4 / 1e3, '8 bits': n / 1e3, '1 bit': n / 8e3},
                **{k: dict(mean=round(float(np.mean(v)), 2), sd=round(float(np.std(v)), 2), low=round(min(v), 2), high=round(max(v), 2)) for k, v in A.items()})
    print(w, R[w], flush=True)
    json.dump(R, open(ROOT + '/D4/D4_part2_width.json', 'w'), indent=1)
