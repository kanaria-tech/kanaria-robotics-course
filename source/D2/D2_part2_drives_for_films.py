"""Drives on the winding road for the animations (fast own simulation; the numbers of the slides come from Webots, not from here).
Writes D2/intermediate/road.pkl: one perfect lap, one disturbed lap, drives of a copy, three rounds of corrections."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import pickle, numpy as np
from D2_part2_winding_road import *

KICK = 0.61
lap, wob = demo(1, LAP), demo(1, LAP, 0.5)


def drives(OB, AC, n, first=1000):
    return [drive(first + i, 1, OB, AC, len(AC), 3, 200, KICK, 0.0, *G, int(i * N / n)) for i in range(n)]


O, A = lap[1], lap[2]
copy = drives(O, A, 60)
teacher = [drive(1000 + i, 0, *Z, 1, 200, KICK, 0.0, *G, int(i * N / 60)) for i in range(60)]
print('copy stays on the road', sum(q[3] < 0 for q in copy), 'of 60, teacher', sum(q[3] < 0 for q in teacher))
rounds = []
for r in range(3):
    c = drives(O, A, 12, 2000)
    rounds.append(([(q[0], q[3]) for q in c], len(A)))
    print('round', r, len(A), 'pictures', sum(q[3] < 0 for q in c), 'of 12')
    for q in range(2):
        t = drive(50 + 10 * r + q, 1, O, A, len(A), 3, 200, KICK, 0.0, *G, int((r * 2 + q) * N / 8))
        O, A = np.vstack([O, t[1]]), np.r_[A, t[2]]
pickle.dump(dict(lap=lap[:3], wob=wob[:3], copy=copy, teacher=teacher, rounds=rounds), open('D2/intermediate/road.pkl', 'wb'))
