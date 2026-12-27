import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, numpy as np, json

sys.path[:0] = [(ROOT + '/E5/E5_fake_webots'), '/tmp/robotics/E5/cal/controllers/weeder']
import controller as K

K.WORLD = ROOT + '/E5/intermediate/bed.wbt'
sys.path.insert(0, ROOT + '/webots_exercises/E5_which_weed/controllers/weeder')
import tools  # tools.py of the exercise
from math import hypot

A = [l.split()[1:] for l in open(ROOT + '/E5/intermediate/calibration_points_from_webots.txt') if l.startswith('F ')]
A = [(int(a[0]), *map(float, a[1:])) for a in A]
b = tools.Bed(1.0, 10, False, 10, 60, 0.5)
T = b.truth
R = []
while b.step():
    if b.k % 60 == 5:
        for s in b.find_plants():
            R.append((b.k, s['x'], s['y'], s['size'], s['colour']))
P = []
for a in A:
    c = [r for r in R if r[0] == a[0]]
    if not c:
        continue
    r = min(c, key=lambda q: hypot(q[1] - a[1], q[2] - a[2]))
    if hypot(r[1] - a[1], r[2] - a[2]) < 0.05:
        P.append((a[3], r[3], a[4], r[4], a[1] - r[1], a[2] - r[2]))
P = np.array(P)
print(len(A), len(R), len(P))
print('size webots/fake', np.polyfit(P[:, 1], P[:, 0], 1), np.corrcoef(P[:, 0], P[:, 1])[0, 1])
print('colour', np.polyfit(P[:, 3], P[:, 2], 1), np.corrcoef(P[:, 2], P[:, 3])[0, 1])
print('dx dy', P[:, 4:].mean(0), P[:, 4:].std(0))
print(np.abs(P[:, 1] - P[:, 0]).mean(), P[:, 2].mean(), P[:, 3].mean())
