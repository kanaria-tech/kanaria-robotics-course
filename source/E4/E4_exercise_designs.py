import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, itertools, json

sys.path.insert(0, (ROOT + '/webots_exercises/E4_one_small_wish/controllers/courier'))
import budget as Q
from budget import *

S = [
    ('0 today', (1.2, 'medium', 'small', 'small board', 'simple')),
    ('1 eyes', (1.2, 'medium', 'small', 'small board', 'excellent')),
    ('2 PC', (1.2, 'medium', 'small', 'desktop PC', 'excellent')),
    ('3 XL', (1.2, 'extra', 'small', 'desktop PC', 'excellent')),
    ('4 strong', (1.2, 'extra', 'strong', 'desktop PC', 'excellent')),
    ('robot comp', (1.2, 'medium', 'small', 'robot computer', 'excellent')),
    ('5 compressed', (1.2, 'medium', 'small', 'robot computer', 'compressed')),
]
if __name__ == '__main__':
    for n, d in S:
        b = budget(*d)
        print(
            n, ' '.join(f'{r[0]} {r[1]:.4g}/{r[2]:.4g}={100*r[1]/r[2]:.0f}%' for r in check(b)), f"react {b['react']:.3f} P {b['power']:.1f} sees {b['sees']}"
        )
    V = [round(0.8 + 0.1 * i, 1) for i in range(9)]
    A = list(itertools.product(V, BATTERIES, MOTORS, COMPUTERS, NETWORKS))
    for see in (2.0, 4.0):
        ok = [d for d in A if all(r[1] <= r[2] for r in check(budget(*d))) and NETWORKS[d[-1]][0] >= see]
        print(see, V[0], V[-1], len(A), len(ok), ok if see == 4 else '')
        P = set(d[1:] for d in ok)
        print('part choices', len(P), 'of', len(A) // len(V))
