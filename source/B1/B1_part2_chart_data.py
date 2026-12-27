"""Curves of the PowerPoint charts of B1, part 2, that are calculated here (the drone flights come from B1_part2_animations_quadrotor.py ch).

    .venv/bin/python B1/B1_part2_chart_data.py      writes B1/B1_part2_chart_data_calculated.json
"""
import json, math, os, sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import B1_part2_numbers as N

g = 9.81


def froude():
    l = np.arange(0.05, 1.001, 0.05)
    return {'l': l.round(2).tolist(), 'v': np.sqrt(0.5 * g * l).round(3).tolist()}


def late(v=0.5, h=0.9):
    T = math.sqrt(h / g)
    t = np.arange(0, 0.401, 0.02)
    return {'t': t.round(2).tolist(), 'p': (100 * v * T * np.exp(t / T)).round(1).tolist()}


def walk(rule, push=0.4, steps=9, h=0.9, S=0.55, T=0.5):
    """Pendulum walk. At the start of each step the foot is placed. In the middle of the third step a push adds speed."""
    w = math.sqrt(g / h)
    b = S / (math.exp(w * T) - 1)
    x, p, dt = 0.0, S / 2, 0.005
    v = w * (b + S / 2)  # steady walk: x starts half a step behind the foot, capture point b in front of the foot
    ts, vs, P = [], [], []
    t = 0.0
    n = round(T / dt)
    for k in range(steps):
        if k:
            p = x + v / w - b if rule else x + S / 2
        P.append(p)
        for i in range(n):
            if k == 2 and i == n // 2:
                v += push
            ts.append(t), vs.append(v)
            # exact solution over dt
            c, s = math.cosh(w * dt), math.sinh(w * dt)
            x, v = p + (x - p) * c + v / w * s, (x - p) * w * s + v * c
            t += dt
            if v > 4:
                return ts, vs, P
    return ts, vs, P


def foot():
    a, b_ = walk(True), walk(False)
    print('steps with the rule', np.diff(a[2]).round(3), '\nsteps without', np.diff(b_[2]).round(3), 'speed at the end', a[1][-1], b_[1][-1], 'mean of the last step', np.mean(a[1][-100:]))
    k = 10
    n = max(len(a[0]), len(b_[0]))
    f = lambda q: [round(x, 3) for x in q[::k]]
    return {'t': f(a[0]), 'rule': f(a[1]), 'same': f(b_[1]) + [None] * (len(f(a[1])) - len(f(b_[1])))}


def ret():
    """Return map of the wheel without a rim, in the square of the turning rate."""
    a = math.radians(15)
    c2 = math.cos(2 * a) ** 2
    first = {s: 2 * g * (1 - math.cos(a - math.radians(s))) for s in (2, 4)}  # below this the wheel does not get over its next spoke
    x = np.array(sorted([round(v, 3) for v in first.values()] + np.linspace(0, 4, 21).round(2).tolist()))
    out = {'x': x.tolist(), 'first': {str(k): round(v, 3) for k, v in first.items()}}
    for s in (2, 4):
        G = 4 * g * math.sin(a) * math.sin(math.radians(s))
        out[str(s)] = [round(float(c2 * (q + G)), 3) if q >= round(first[s], 3) else None for q in x]
        print('slope', s, 'needs at least', first[s], 'fixed point of the square', c2 * G / (1 - c2), 'rate', math.sqrt(c2 * G / (1 - c2)))
    return out


def eig():
    r = [8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40, 45, 50, 55, 60]
    return {'r': r, 'a': [round(N.inner(q)[0], 4) for q in r]}


def forward():
    b = N.power()
    return {'V': b[:, 0].tolist(), 'P': b[:, 1].round(1).tolist()}


def hit():
    out = []
    for s0, s1 in ((2.0, 2.0), (1.0, 1.0), (0.5, 0.0)):
        s = math.hypot(s0, 80 * math.radians(s1))
        out.append([round(s, 2), round(100 * math.erf(1.5 / s / math.sqrt(2)), 1)])
    print('hit', out)
    return out


D = dict(froude=froude(), late=late(), foot=foot(), ret=ret(), eig=eig(), forward=forward(), hit=hit())
json.dump(D, open(ROOT + '/B1/B1_part2_chart_data_calculated.json', 'w'))
print(D['late'], D['eig'])
