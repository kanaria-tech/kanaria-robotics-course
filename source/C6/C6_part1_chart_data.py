import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, random

r = random.Random(4)
J = {}
# wheels against gyro: the robot turns, drives straight, one wheel slips on a wet floor from 4.0 to 5.2 s
T = [round(i * 0.05, 2) for i in range(161)]
w = []
g = []
res = []
al = None
cnt = 0
for t in T:
    true = 0.6 if 1 < t < 2.5 else (-0.6 if 6 < t < 7 else 0.0)
    slip = 0.55 if 4 <= t < 5.2 else 0.0
    a = true + slip + r.gauss(0, 0.025)
    b = true + r.gauss(0, 0.03)
    w.append(round(a, 3))
    g.append(round(b, 3))
    q = abs(a - b)
    res.append(round(q, 3))
    cnt = cnt + 1 if q > 0.15 else 0
    if cnt == 6 and al is None:
        al = t
print('alarm at', al, 'largest residual without slip', max(q for t, q in zip(T, res) if not 3.95 < t < 5.25))
J['res'] = dict(t=T, w=w, g=g, r=res, al=al)
L = json.load(open((ROOT + '/C6/C6_part1_latency_simulation.json')))
J['lat'] = L
json.dump(J, open((ROOT + '/C6/C6_part1_chart_data.json'), 'w'))
print(0.99**5, 0.99**20, 1 * 0.44 + 1 / 4)
