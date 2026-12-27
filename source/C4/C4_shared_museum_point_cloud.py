"""3D laser scans of the museum from the tour: /tmp/robotics/C4/cloud.npz (P, L label, O origin index)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_museum_scene import *

NAMES = ['floor', 'wall', 'dinosaur', 'globe', 'rocket', 'vase', 'pyramid', 'statue', 'bench', 'picture', 'extinguisher']


def label(p):
    x, y, z = p.T
    L = np.full(len(p), 1)
    L[z < 0.03] = 0
    for n, (cx, cy) in SL.CENTER.items():
        r = dict(dinosaur=2.2, globe=0.75, rocket=0.62, vase=0.42, pyramid=1.25, statue=0.55, bench=0.95)[n]
        k = (np.hypot(x - cx, y - cy) < r) & (z > 0.03) & (x > 0.03) & (y > 0.03) & (x < 15.97) & (y < 9.97)
        k &= np.abs(x - cx) < (0.62 if n == 'dinosaur' else 0.35 if n == 'bench' else 9)
        L[k] = NAMES.index(n)
    L[(np.hypot(x - 5.35, y - 9.84) < 0.2) & (z > 0.3) & (z < 1.6)] = 10
    w = (L == 1) & (z > 1.0) & (z < 1.9)
    return L


def scans(poses, nl=40, na=600, el=(-35, 28), z=0.55, noise=0.008):
    M = Mus(64, 64, 40, 1)
    r = np.random.default_rng(0)
    P, O = [], []
    for i, p in enumerate(poses):
        o = np.array([p[0], p[1], z])
        dirs = np.array(
            [
                (c_(a) * c_(e), s_(a) * c_(e), s_(e))
                for e in np.radians(np.linspace(*el, nl))
                for a in p[2] + np.linspace(-pi, pi, na, endpoint=False) + r.uniform(0, 0.01)
            ]
        )
        q, _ = rays(M.m, M.d, o, dirs, False, 14.0)
        k = q == q
        P.append(o + dirs[k] * (q[k] + r.normal(size=k.sum()) * noise)[:, None])
        O.append(np.full(k.sum(), i))
    M.R.r.close()
    return np.vstack(P), np.concatenate(O)


if __name__ == '__main__':
    T = SL.path()
    K = T[::22]
    print(len(K))
    P, O = scans(K)
    k = (P[:, 2] < 2.7) & (P[:, 2] > -0.02)
    P, O = P[k], O[k]
    L = label(P)
    np.savez('/tmp/robotics/C4/cloud.npz', P=P, O=O, L=L, K=K)
    print(len(P), np.bincount(L, minlength=11))
