"""Curves for the PowerPoint charts of B1, part 1. Result: B1/B1_part1_chart_data.json

    .venv/bin/python B1/B1_part1_chart_data.py        (about one minute)
"""
import json
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
from B1_part1_odometry_simulation import improve, slip_turn
from B1_part1_pure_pursuit_simulation import P, run

SIM = dict(delay=0.15, lag=0.05)  # position 0.15 s old, as in the exercise; motors with a time constant of 0.05 s
pi = math.pi
J = {}
r3 = lambda a: [None if v is None else round(float(v), 3) for v in a]

# slide "How to make it better": error of the position, 300 robots
o = improve()
J['fix'] = dict(s=[round(v, 2) for v in o[:, 0]], w=r3(o[:, 1]), g=r3(o[:, 2]), l=r3(o[:, 3]))

# slide "A second sensor finds the slip"
t, w, g = slip_turn()
J['slip'] = dict(t=r3(t[::5]), wheels=r3(w[::5]), gyro=r3(g[::5]))

# slides "Faster means: look farther": average error for three speeds. Runs that leave the path by more than 30 cm are left out
Ls = [round(0.10 + 0.02 * i, 2) for i in range(36)]
J['look'] = dict(L=Ls, T=[round(0.15 + 0.05 * i, 2) for i in range(30)])
for V in (0.4, 0.6, 0.8):
    k = f'v{int(V * 10)}'
    for name, X in (('', Ls), ('t', [q * V for q in J['look']['T']])):
        out = []
        for l in X:
            o, ok = run(L=l, V=V, lost=0.30, T=200, **SIM) if 0.09 <= l <= 0.81 else (None, False)
            out.append(100 * np.abs(o[:, 4]).mean() if ok else None)
        J['look'][k + name] = r3(out)

# slide "Brake before the bend": the plan of the speed along the path of the exercise. Also for the table in B1.G9
dP = np.diff(P, axis=0)
ds = np.hypot(*dP.T)
turn = np.diff(np.unwrap(np.arctan2(dP[:, 1], dP[:, 0])))
kap = np.r_[0, np.abs(turn) / ((ds[1:] + ds[:-1]) / 2), 0]  # curvature: change of direction divided by the way
kap = np.maximum(kap, np.maximum(np.r_[0, kap[:-1]], np.r_[kap[1:], 0]))  # where a line meets a bend, the bend counts


def speed_plan(top=1.0, acc=0.6, side=0.5, start=0.1):
    """highest speed in each bend, then one pass forwards and one backwards. Time: each piece with its mean speed"""
    limit = np.minimum(top, np.sqrt(side / np.maximum(kap, 1e-6)))
    v = limit.copy()
    v[0] = min(start, v[0])
    for i in range(1, len(v)):
        v[i] = min(v[i], math.sqrt(v[i - 1] ** 2 + 2 * acc * ds[i - 1]))
    for i in range(len(v) - 2, -1, -1):
        v[i] = min(v[i], math.sqrt(v[i + 1] ** 2 + 2 * acc * ds[i]))
    assert (v * v * kap).max() < side * 1.001  # no place asks for more than the limit
    return limit, v, float((2 * ds / (v[1:] + v[:-1])).sum())


way = np.r_[0, np.cumsum(ds)]
limit, plan, seconds = speed_plan()
J['prof'] = dict(s=[round(float(q), 2) for q in way[::4]], lim=r3(limit[::4]), v=r3(plan[::4]), time=round(seconds, 1), radius=round(1 / kap.max(), 2))
J['plans'] = {k: round(speed_plan(**kw)[2], 1) for k, kw in dict(main={}, top2=dict(top=2.0), acc12=dict(acc=1.2), side1=dict(side=1.0), both=dict(side=1.0, acc=1.2)).items()}
J['plans']['fastest'] = round(float(speed_plan(top=2.0)[1].max()), 2)

# slide "What we measured": distance from the path, measured in Webots (B1_part1_webots_experiments.py)
W = json.load(open(ROOT + '/B1/B1_part1_webots_results.json'))
tr = {k: np.array(W[k]['track']) for k in ('2', '7')}
T = np.arange(0, 24.01, 0.1)
J['blame'] = dict(t=r3(T))
for k, q in tr.items():
    s = q[:, 0] - q[0, 0]
    J['blame'][k] = [round(100 * float(np.interp(v, s, q[:, 3])), 2) if v <= s[-1] + 1e-6 else None for v in T]

# G7: pure pursuit on a straight line, starting 5 cm beside it, with lookahead = ratio x speed x delay
J['stab'] = {}
v, tau, dt = 0.4, 0.2, 0.001
for ratio in (1.7, 2.0, 3.0, 5.0):
    L, e, p, D = ratio * v * tau, 5.0, 0.0, int(tau / dt)
    h = [(e, p)] * (D + 1)
    for _ in range(int(5 / dt)):
        a, b = h[-1 - D]
        e += v * p * dt
        p += -2 * v * (a + L * b) / L**2 * dt
        h.append((e, p))
    J['stab'][str(ratio)] = r3(np.array(h)[D::50, 0])
J['stab']['t'] = r3(np.arange(len(J['stab']['2.0'])) * 0.05)

# G8: Stanley on a straight line, 3 m beside it
J['stan'] = {'t': r3(np.arange(0, 4.001, 0.1))}
for v in (3, 6, 20):
    e, o = 3.0, []
    for i in range(4001):
        if i % 100 == 0:
            o.append(e)
        e -= v * math.sin(math.atan(2.5 * e / v)) * 0.001
    J['stan'][str(v)] = r3(o)

# G6: example curves of the push of a tyre against slip
x = np.linspace(0, 1, 51)
curve = lambda B, C, D: D * np.sin(C * np.arctan(B * x))
J['tyre'] = dict(s=r3(100 * x), dry=r3(curve(10, 1.9, 1.0)), wet=r3(curve(8, 1.9, 0.5)), ice=r3(curve(4, 2.0, 0.1)))

json.dump(J, open(ROOT + '/B1/B1_part1_chart_data.json', 'w'))
print('plan of the speed:', J['prof']['time'], 's, smallest radius', J['prof']['radius'], 'm, length', round(float(way[-1]), 2), 'm', J['plans'])
print({k: (min((a, b) for a, b in zip(J['look'][k], J['look']['L']) if a is not None)) for k in ('v4', 'v6', 'v8')})
