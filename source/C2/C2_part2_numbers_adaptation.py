import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import io, contextlib

with contextlib.redirect_stdout(io.StringIO()):
    from C2_part2_numbers import *
from scipy.optimize import least_squares

# adaptation: push gently, feel the mass, then take the gains for this mass
LO = (0, 1, 2, 3, 4, 6)
real = [(2.0 + k, 2.0, 0.05, 0.85) for k in LO]


def push(mass, fr, delay, motor, u):
    v = x = 0.0
    n = int(round(delay / DT))
    o = []
    for i in range(len(u)):
        f = (u[i - n] if i >= n else 0.0) * motor
        v += DT * (f - fr * max(-1, min(1, v / 0.02))) / mass
        x += DT * v
        o.append((x, v))
    return np.array(o)


grid = np.linspace(2, 8, 13)
tab = [train(np.array([(m * 0.97, 2.0, 0.05, 0.85), (m * 1.03, 2.0, 0.05, 0.85), (m * 1.1, 2.0, 0.05, 0.85)]), G) for m in grid]
robust = train(np.array([(m, 2.0, 0.05, 0.85) for m in np.linspace(2, 8, 20)]), G)
print('robust', robust)


@njit(cache=True)
def sim2(kps, kds, ms, mass, fr, delay, motor, tr):
    x = v = 0.0
    arr = 0.0
    n = int(round(delay / DT))
    buf = np.zeros(n + 1)
    est = 8.0
    h = np.zeros(500)
    for i in range(500):
        if i == 16:
            est = max(2.0, min(8.0, (12 * motor - fr) / ((h[14] - h[8]) / 0.06)))  # speed gained between 80 and 140 ms with a push of 12 N
        kp = np.interp(est, ms, kps)
        kd = np.interp(est, ms, kds)
        f = 12.0 if i < 16 else kp * (GOAL - x) - kd * v
        f = max(-LIMIT, min(LIMIT, f))
        buf[i % (n + 1)] = f
        f = buf[(i - n) % (n + 1)] if i >= n else 0.0
        v += DT * (f * motor - fr * max(-1.0, min(1.0, v / 0.02))) / mass
        x += DT * v
        h[i] = v
        tr[i] = x
        if x > SHELF:
            return 9.0, est
        if abs(x - GOAL) > 0.05:
            arr = (i + 1) * DT
    return (arr if arr < 4.9 else 6.0), est


kps = np.array([t[1] for t in tab])
kds = np.array([t[2] for t in tab])
A = []
nominal = train(np.array([real[0]]), G)
for w, k in zip(real, LO):
    t = np.zeros(500)
    a = sim2(kps, kds, grid, *w, t)
    A.append((k, round(sim(nominal[1], nominal[2], *w)[0], 2), round(sim(robust[1], robust[2], *w)[0], 2), round(a[0], 2), round(a[1], 2)))
    print(A[-1])
a = np.array(A)
print('mean robust %.2f adaptive %.2f' % (a[:, 2].mean(), a[:, 3].mean()))
# identification
u = np.r_[np.full(40, 14.0), np.zeros(30), np.full(35, -16.0), np.zeros(35), np.full(20, 10.0), np.full(40, -8.0), np.zeros(20)]
true = (2.0, 2.0, 0.05, 0.85)
r = np.random.default_rng(2)


def model(p, mass=2.0):
    fr, delay, motor = p
    n = delay / DT
    i = np.arange(len(u))
    uu = np.interp(i - n, i, u, left=0.0)
    v = x = 0.0
    o = []
    for f in uu:
        v += DT * (f * motor - fr * max(-1, min(1, v / 0.02))) / mass
        x += DT * v
        o.append(v)
    return np.array(o)


meas = model((2.0, 0.05, 0.85)) + r.normal(0, 0.03, len(u))
H = []


def res(p):
    return model(p) - meas


p0 = np.array([0.3, 0.005, 1.15])
s = least_squares(res, p0, x_scale=[1, 0.02, 0.3], diff_step=0.02)
print('fit', s.x, 'std resid', np.std(s.fun))
s2 = least_squares(lambda p: model(p, 4.0) - meas, p0 * [2, 1, 2], x_scale=[1, 0.02, 0.3], diff_step=0.02)
print('fit with mass 4 assumed', s2.x, np.std(s2.fun), ' same curve, doubled friction and push')
np.savez((ROOT + '/C2/intermediate/ident.npz'), u=u, meas=meas, p0=p0, p1=s.x)
# speed of the calculation
