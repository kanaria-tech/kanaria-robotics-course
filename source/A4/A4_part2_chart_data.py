import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, numpy as np

JP = ROOT + '/A4/A4_part2_chart_data.json'
J = json.load(open(JP))
t = np.linspace(0, 4, 161)
tau = 10 * np.sin(2 * np.pi * t / 4) * (1 - 0.25 * np.cos(2 * np.pi * t / 2))


def play(x, f):
    y = 0.0
    o = []
    for v in x:
        y = min(max(y, v - f), v + f)
        o.append(y)
    return np.array(o)


J['feel'] = dict(t=t.round(3).tolist(), real=tau.round(2).tolist(), g6=play(tau, 0.3).round(2).tolist(), g100=play(tau, 4.0).round(2).tolist())
dt = 1e-4
n = int(1.2 / dt)
xm = vm = xl = vl = 0.0
X = []
Y = []
wn = 45.0
ws = 22.0
z = 0.12
for i in range(n):
    a = wn * wn * (30 - xm) - 2 * wn * vm
    vm += a * dt
    xm += vm * dt
    b = ws * ws * (xm - xl) + 2 * z * ws * (vm - vl)
    vl += b * dt
    xl += vl * dt
    if i % 100 == 0:
        X.append(round(xm, 2))
        Y.append(round(xl, 2))
J['step'] = dict(t=[round(i * 0.01, 2) for i in range(len(X))], stiff=X, sea=Y)
print(
    'overshoot',
    max(Y),
    'settle within 1 deg at',
    max(i for i, v in enumerate(Y) if abs(v - 30) > 1) * 0.01,
    'stiff',
    max(i for i, v in enumerate(X) if abs(v - 30) > 1) * 0.01,
)
O = [('paper cup', 0.2, 0.4, 5), ('egg', 0.06, 0.4, 25), ('wooden block', 0.8, 0.5, 300), ('glass bottle', 0.5, 0.35, 60), ('steel block', 3.0, 0.3, 2000)]
J['win'] = [(a, round(m * 11.81 / (2 * mu), 2), b) for a, m, mu, b in O]
print(J['win'])
json.dump(J, open(JP, 'w'))
print('stiff cup', 0.6e5 * math.pi * 0.02**2, 'cylinder 32mm 6 bar', 6e5 * math.pi * 0.016**2, 'hydraulic 40 mm 200 bar', 2e7 * math.pi * 0.02**2)
