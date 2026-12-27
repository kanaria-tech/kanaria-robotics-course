"""collect detections on other beds (own renderer) and fit the three numbers"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os, json, random, numpy as np

sys.path[:0] = [(ROOT + '/E5'), (ROOT + '/E5/E5_fake_webots'), (ROOT + '/webots_exercises/E5_which_weed/controllers/weeder')]
import E5_make_webots_world as M, controller as K
from math import hypot
import shutil

M.D = '/tmp/robotics/E5/tr/'
os.makedirs(M.D + 'worlds', exist_ok=True)
os.makedirs(M.D + 'controllers/weeder', exist_ok=True)
X = []
Y = []
for sd in range(11, 17):
    P = M.field(sd)
    M.world(f't{sd}', 't', P, 'x')
    K.WORLD = M.D + f'worlds/t{sd}.wbt'
    K.load(K.WORLD)
    import tools

    shutil.copy(M.D + f'controllers/weeder/t{sd}.json', (ROOT + '/webots_exercises/E5_which_weed/controllers/weeder/'))
    tools.Supervisor = K.Supervisor
    b = tools.Bed(0.5, 10, False, 10, 60, 0.5)
    os.remove(f'{ROOT}/webots_exercises/E5_which_weed/controllers/weeder/t{sd}.json')
    while b.step():
        if b.new_picture():
            for s in b.find_plants():
                t = min(P, key=lambda p: hypot(p['x'] - s['x'], p['y'] - s['y']))
                if hypot(t['x'] - s['x'], t['y'] - s['y']) < 0.06:
                    X.append((s['size'], s['colour'], t['r'] * 200))
                    Y.append(t['t'] == 'W')
    print(sd, len(X), flush=True)
X = np.array(X)
Y = np.array(Y, float)
X[:, 0] = 1.0853 * X[:, 0] + 0.357
X[:, 1] = 0.8542 * X[:, 1] + 0.1138
A = np.column_stack([np.ones(len(X)), X[:, 0], X[:, 1]])
mu, sd = A[:, 1:].mean(0), A[:, 1:].std(0)
Z = A.copy()
Z[:, 1:] = (Z[:, 1:] - mu) / sd
w = np.zeros(3)
for _ in range(60):
    p = 1 / (1 + np.exp(-Z @ w))
    H = Z.T * (p * (1 - p)) @ Z + 1e-3 * np.eye(3)
    w += np.linalg.solve(H, Z.T @ (Y - p) - 1e-3 * w)
W = np.array([w[0] - (w[1:] * mu / sd).sum(), *(w[1:] / sd)])
p = 1 / (1 + np.exp(-A @ W))
print('weights', W.round(3), 'n', len(Y), 'weeds', Y.sum(), 'acc', ((p > 0.5) == Y).mean())
print(
    'size L',
    X[Y == 0][:, 0].mean(),
    X[Y == 0][:, 0].std(),
    'W',
    X[Y == 1][:, 0].mean(),
    X[Y == 1][:, 0].std(),
    'col L',
    X[Y == 0][:, 1].mean(),
    X[Y == 0][:, 1].std(),
    'W',
    X[Y == 1][:, 1].mean(),
    X[Y == 1][:, 1].std(),
)
for a in np.arange(0, 1, 0.1):
    k = (p >= a) & (p < a + 0.1)
    print(f'{a:.1f}', k.sum(), Y[k].mean().round(2) if k.sum() else '', end=' | ')
np.savez((ROOT + '/E5/intermediate/train.npz'), X=X, Y=Y, W=W)

import re

f = ROOT + '/webots_exercises/E5_which_weed/controllers/weeder/tools.py'
t = open(f).read()
t = re.sub(r'WEIGHTS = \(.*?\)', 'WEIGHTS = (%.2f, %.3f, %.2f)' % tuple(W), t)
open(f, 'w').write(t)
print(re.search('WEIGHTS = .*', t)[0])
