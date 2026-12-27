"""Twelve trained half dogs in worlds that differ from their practice: how many still walk?

    python3 D2/D2_part1_half_dog_other_worlds.py

Needs intermediate/dog<seed>.pkl and dog_vary<seed>.pkl from D2_part1_half_dog_learns_to_walk.py. "Walks" = 4 tests of 4 s, each time it stays on its feet for the whole
test, only the feet touch the floor, and it covers more than 2 m. Results: D2_part1_half_dog_other_worlds.json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, pickle, numpy as np
import D2_part1_half_dog_learns_to_walk as dog

W = {
    'as in training': dict(),
    'friction 0.6': dict(friction=0.6),
    'friction 0.4': dict(friction=0.4),
    'friction 0.3': dict(friction=0.3),
    'commands 20 ms late': dict(delay=1),
    'commands 40 ms late': dict(delay=2),
    'commands 60 ms late': dict(delay=3),
    'trunk 30% heavier': dict(mass=1.3),
    'trunk 60% heavier': dict(mass=1.6),
    'trunk 100% heavier': dict(mass=2.0),
}
R = {}
for group in ('', '_vary'):
    B = [pickle.load(open(f'D2/intermediate/dog{group}{s}.pkl', 'rb'))[0][100] for s in range(1, 13)]
    for nm, k in W.items():
        dog.world(**k)
        ok, sp, down = 0, [], 0
        for b in B:
            T = [dog.look(b, 900 + i) for i in range(4)]
            ok += all(t[0] > 3.99 and t[1] > 2 and t[2] > 0.25 and t[3] < 20 and t[4] == 0 for t in T)  # the test of the training, and more than 2 m
            down += any(t[0] < 3.99 for t in T)
            sp.append(np.mean([t[1] for t in T]) / 4)
        R[f'{"varied" if group else "one world"}|{nm}'] = dict(walk=ok, of=len(B), fall=down, speed=[round(float(v), 2) for v in sp])
        print(group or 'one world', nm, 'walk', ok, 'of', len(B), 'fall', down, 'speed median', round(float(np.median(sp)), 2), flush=True)
dog.world()
json.dump(R, open('D2/D2_part1_half_dog_other_worlds.json', 'w'))
