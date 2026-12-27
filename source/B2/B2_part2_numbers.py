"""numbers for deck B2_2 -> B2_part2_numbers.json, p2.pkl"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json, math, pickle
import numpy as np

JP = ROOT + '/B2/B2_part2_numbers.json'
try:
    J = json.load(open(JP))
except Exception:
    J = {}
P = {}


def quint(u):
    u = np.clip(u, 0, 1)
    return u**3 * (10 - 15 * u + 6 * u * u)


r1 = lambda a, n=2: [round(float(x), n) for x in a]
# A  three ways to meet a wall that is 10 mm closer than in the plan
dt = 1e-4
m = 5.0
kw, dw = 50000.0, 250.0
T = 2.4


def meet(mode):
    x, v = -0.06, 0.0
    X = []
    F = []
    for i in range(int(T / dt)):
        t = i * dt
        xd = -0.06 + 0.07 * quint(t / 1.2)
        vd = 0
        fw = max(0.0, kw * x + dw * v) if x > 0 else 0.0
        if mode == 'pos':
            u = 20000 * (xd - x) - 600 * v
        elif mode == 'imp':
            u = 500 * (xd - x) - 100 * v
        else:
            u = 15 - 150 * v
        v += (u - fw) / m * dt
        x += v * dt
        if i % 100 == 0:
            X.append(x)
            F.append(fw)
    return np.array(X), np.array(F)


W = {k: meet(k) for k in ('pos', 'imp', 'force')}
P['wall'] = W
J['wall'] = dict(t=r1(np.arange(len(W['pos'][0])) * 0.01), **{k: r1(v[1], 1) for k, v in W.items()})
print(
    'wall end force',
    {k: round(float(v[1][-1]), 1) for k, v in W.items()},
    'peak',
    {k: round(float(v[1].max()), 1) for k, v in W.items()},
    'penetration mm',
    {k: round(1000 * float(v[0][-1]), 2) for k, v in W.items()},
)
# B damping of a virtual spring
o = {}
for z in (0.1, 0.7, 2.0):
    K = 500.0
    D = 2 * z * math.sqrt(K * m)
    x, v = 0.05, 0.0
    X = []
    for i in range(int(2 / dt)):
        v += (-K * x - D * v) / m * dt
        x += v * dt
        if i % 200 == 0:
            X.append(1000 * x)
    o[str(z)] = r1(X, 1)
    print('zeta', z, 'D', round(D))
J['damp'] = dict(t=r1(np.arange(100) * 0.02), **o)


# C force control with delay: v = G (Fd - F(t-tau)),  F = k x
def fctl(k, G=0.002, tau=0.02, Fd=15.0, T=0.8, dt=5e-4):
    n = int(tau / dt)
    buf = [0.0] * (n + 1)
    x = 0.0
    F = []
    for i in range(int(T / dt)):
        f = max(0, k * x)
        buf.append(f)
        x += G * (Fd - buf[-1 - n]) * dt
        x = max(x, -0.002)
        if i % 8 == 0:
            F.append(f)
    return F


o = {k: fctl(k) for k in (5000, 20000, 50000)}
J['delay'] = dict(t=r1(np.arange(len(o[5000])) * 0.004, 3), **{str(k): r1(v, 1) for k, v in o.items()})
print('G k tau', {k: 0.002 * k * 0.02 for k in o}, 'max', {k: round(max(v), 1) for k, v in o.items()})


# D operator with delay, follows a square with round corners
def path(s, a=1.0, r=0.18):
    L = []
    seg = 2 * (a - r)
    per = 4 * seg + 2 * math.pi * r
    s = s % per
    for k in range(4):
        c, sn = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
        if s < seg:
            p = np.array([-(a - r) + s, -a])
            return np.array([c * p[0] - sn * p[1], sn * p[0] + c * p[1]])
        s -= seg
        if s < math.pi * r / 2:
            al = s / r
            p = np.array([(a - r) + r * math.sin(al), -(a - r) - r * math.cos(al)])
            return np.array([c * p[0] - sn * p[1], sn * p[0] + c * p[1]])
        s -= math.pi * r / 2


def oper(tau, k=2.0, v=0.55, h=0.15, dt=0.01, seed=3):
    rg = np.random.default_rng(seed)
    per = 4 * 2 * (0.82) + 2 * math.pi * 0.18
    T = per / v
    n = round((tau + h) / dt)  # int() would cut 0.45 / 0.01 = 44.99999999999999 to 44 steps
    x = path(0).copy()
    X = [x.copy()] * (n + 1)
    B = [path(0)] * (n + 1)
    w = np.zeros(2)
    C = []
    for i in range(int(T / dt)):
        t = i * dt
        g = path(v * t)
        w += (-w / 0.4 + rg.normal(size=2) * 1.2 / math.sqrt(dt) * 0.25) * dt
        speed = (path(v * (t - h)) - path(v * (t - h - dt))) / dt  # speed of the point to follow, as the person saw it h seconds ago
        u = speed + k * (g - X[-1 - n]) + w * 0.35
        x = x + u * dt
        X.append(x.copy())
        B.append(g)
    X = np.array(X[n + 1 :])
    B = np.array(B[n + 1 :])
    G_ = np.array([path(q) for q in np.linspace(0, per, 1500, endpoint=False)])
    d = np.array([np.linalg.norm(G_ - p, axis=1).min() for p in X])
    return X, B, d


tele = {}
for tau in (0, 0.3, 0.6):
    X, B, d = oper(tau)
    tele[tau] = (X, B, d)
    print('operator delay', tau, 'mean error', round(float(d.mean()), 3), 'max', round(float(d.max()), 3), 'k*delay', round(2 * (tau + 0.15), 2))
P['tele'] = tele
J['tele'] = {str(k): [round(10 * float(v[2].mean()), 1), round(10 * float(v[2].max()), 1)] for k, v in tele.items()}
# best gain for each delay (half of the limit is a good compromise), time until 2 % error
J['teletime'] = [[t, round(4 / (0.5 / (t + 0.15)), 1)] for t in (0, 0.1, 0.25, 0.5, 1.0, 2.0)]
print('time to 2 %', J['teletime'])
# H look then move: calibration wrong by 5 deg and 5 %
A = 1.05 * np.array([[math.cos(0.0873), -math.sin(0.0873)], [math.sin(0.0873), math.cos(0.0873)]])
d = np.array([0.40, 0.0])
e1 = np.linalg.norm(A @ d - d)
print('look once error mm for 40 cm', 1000 * e1)
e = d.copy()
E = [np.linalg.norm(e)]
for k in range(60):
    e = e - 0.15 * A @ e
    E.append(np.linalg.norm(e))
J['calib'] = dict(once=round(1000 * e1, 1), steps=r1([1000 * q for q in E], 2))
print('closed loop after 20/40/60 steps mm', [round(1000 * E[k], 3) for k in (20, 40, 60)])
# K gain and delay of a visual loop: e' = -lam e(t-tau)
o = {}
dt = 0.002
for lam in (1.0, 4.0, 12.0):
    n = int(0.12 / dt)
    b = [100.0] * (n + 1)
    for i in range(int(3 / dt)):
        b.append(b[-1] - lam * b[-1 - n] * dt)
    b = np.clip(b[n + 1 :], -400, 400)
    o[str(int(lam))] = r1(b[::15], 1)
    print('lam', lam, 'lam tau', lam * 0.12, 'min', min(b))
J['vs'] = dict(t=r1(np.arange(len(o['1'])) * 0.03, 3), **o)
# I image based visual servoing with four points
from scipy.spatial.transform import Rotation as Rot

PT = np.array([[-0.1, -0.1, 0], [0.1, -0.1, 0], [0.1, 0.1, 0], [-0.1, 0.1, 0]])


def proj(R, t):
    q = (PT - t) @ R
    return q[:, :2] / q[:, 2:3], q[:, 2]  # R: camera axes in world (columns), t: camera position


def Ls(s, Z):
    L = []
    for (x, y), z in zip(s, Z):
        L += [[-1 / z, 0, x / z, x * y, -(1 + x * x), y], [0, -1 / z, y / z, 1 + y * y, -x * y, -x]]
    return np.array(L)


def ibvs(R0, t0, lam=1.0, Zest=None, T=6, dt=0.02):
    Rg = np.diag([1.0, -1.0, -1.0])
    tg = np.array([0, 0, 0.5])
    sg, Zg = proj(Rg, tg)
    R, t = R0.copy(), np.array(t0, float)
    S = []
    TT = []
    RR = []
    for i in range(int(T / dt)):
        s, Z = proj(R, t)
        S.append(s.copy())
        TT.append(t.copy())
        RR.append(R.copy())
        e = (s - sg).ravel()
        v = -lam * np.linalg.pinv(Ls(s, Z if Zest is None else np.full(4, Zest))) @ e
        t = t + R @ v[:3] * dt
        R = R @ Rot.from_rotvec(v[3:] * dt).as_matrix()
    return np.array(S), np.array(TT), np.array(RR), sg


Rg = np.diag([1.0, -1.0, -1.0])
R0 = Rg @ Rot.from_euler('xyz', [14, -16, 35], degrees=True).as_matrix()
a = ibvs(R0, [0.24, 0.16, 0.78])
P['ibvs'] = a
er = np.linalg.norm((a[0] - a[3]).reshape(len(a[0]), -1), axis=1)
print('ibvs end pos', a[1][-1].round(4), 'err', er[0].round(3), er[-1].round(5), 'start in image', abs(a[0]).max())
b = ibvs(R0, [0.24, 0.16, 0.78], Zest=1.0)
print('with wrong depth 1.0: end', b[1][-1].round(4))
P['ibvs_z'] = b
rt = []
for deg in (0, 30, 60, 90, 120, 150, 165):
    q = ibvs(Rg @ Rot.from_euler('z', deg, degrees=True).as_matrix(), [0, 0, 0.5], T=14)
    rt.append([deg, round(float(100 * q[1][:, 2].max()), 1)])
P['ret'] = ibvs(Rg @ Rot.from_euler('z', 165, degrees=True).as_matrix(), [0, 0, 0.5], T=14)
J['retreat'] = rt
print('retreat cm', rt)
json.dump(J, open(JP, 'w'))
pickle.dump(P, open((ROOT + '/B2/intermediate/p2.pkl'), 'wb'))
