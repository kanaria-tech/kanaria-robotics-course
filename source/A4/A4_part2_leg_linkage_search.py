import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math

rng = np.random.default_rng(1)
th = np.linspace(0, 2 * np.pi, 120, endpoint=False)
best = []


def path(a, b, c, d, ang, px, py, sg):
    # crank a at O; ground pivot at d*(cos ang, sin ang); y down positive
    A = np.stack([a * np.cos(th), a * np.sin(th)], 1)
    B = d * np.array([math.cos(ang), math.sin(ang)])
    v = B - A
    D = np.hypot(*v.T)
    x = (b * b - c * c + D * D) / (2 * D)
    h2 = b * b - x * x
    if h2.min() < 0.02:
        return None
    u = v / D[:, None]
    n = np.stack([-u[:, 1], u[:, 0]], 1)
    C = A + u * x[:, None] + sg * np.sqrt(h2)[:, None] * n
    w = (C - A) / b
    m = np.stack([-w[:, 1], w[:, 0]], 1)
    return A + w * px + m * py, A, B, C


def score(p):
    r = path(*p)
    if r is None:
        return -9
    E = r[0]
    y = E[:, 1]
    x = E[:, 0]
    st = np.ptp(x)
    lo = y.max()
    lift = np.ptp(y)
    if st < 1.6 or lift < 0.2 * st or lift > 1.0 * st or lo < 2.6 or max(r[1][:, 1].max(), r[2][1], r[3][:, 1].max()) > lo - 1.0:
        return -9
    on = y > lo - 0.035 * st
    k = on.mean()
    # one connected stretch
    tr = np.sum(on != np.roll(on, 1))
    if tr != 2:
        return -9
    vx = np.gradient(x)[on]
    if (np.sign(vx) != np.sign(vx.mean())).mean() > 0.12:
        return -5
    return min(k, 0.54) * 1.6 - 0.35 * np.std(vx) / abs(vx.mean()) - 0.02 * max(0, sum(map(abs, p[1:4])) - 9)


P = []
for _ in range(60000):
    p = [
        1.0,
        rng.uniform(1.5, 4),
        rng.uniform(1.5, 4),
        rng.uniform(1.5, 4),
        rng.uniform(-np.pi, np.pi),
        rng.uniform(-4, 5),
        rng.uniform(-5, 5),
        rng.choice([-1, 1]),
    ]
    s = score(p)
    if s > 0:
        P.append((s, p))
P.sort(key=lambda q: -q[0])
print(len(P), P[0][0])
P = P[:40]
for it in range(20000):
    i = rng.integers(len(P))
    s, p = P[i]
    q = list(p)
    sc = 0.12 * 0.9998**it + 0.003
    for j in range(1, 7):
        q[j] += rng.normal() * sc
    t = score(q)
    if t > s:
        P[i] = (t, q)
P.sort(key=lambda q: -q[0])
for s, p in P[:4]:
    E, A, B, C = path(*p)
    y = E[:, 1]
    st = np.ptp(E[:, 0])
    on = y > y.max() - 0.035 * st
    print(round(s, 3), np.round(p, 3).tolist(), 'share', on.mean().round(2), 'stride', st.round(2), 'lift', np.ptp(y).round(2), 'low', y.max().round(2))
