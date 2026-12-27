"""balancing robot: plane model, network, quantisation, timing. Same numbers as the exercise."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, json, sys

g = 9.81
Le = 0.30  # effective pendulum length J/(m l)
# x' = v (wheel axis speed), pendulum: Le*th'' = g sin th - a cos th  (th>0 leans forward, a>0 accelerates forward)
A = np.array([[0, 1, 0, 0], [g / Le, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]], float)
B = np.array([[0], [-1 / Le], [0], [1.0]])
import scipy.linalg as sl

Q = np.diag([100, 1, 20, 6.0])
R = np.array([[0.1]])
P = sl.solve_continuous_are(A, B, Q, R)
K = (np.linalg.inv(R) @ B.T @ P)[0]
# state order here: th, w, x-err, v ; a = -K s
AMAX = 8.0
teacher = lambda s: np.clip(-(s @ K), -AMAX, AMAX)
SC = np.array([0.5, 4.0, 1.0, 1.5])  # input scale


def train(seed=0, h=16, n=60000, ep=40):
    r = np.random.default_rng(seed)
    X = r.uniform(-1, 1, (n, 4))
    Y = teacher(X * SC) / AMAX
    X2 = X * r.uniform(0, 1, (n, 1)) ** 0.7
    Y2 = teacher(X2 * SC) / AMAX
    X = np.vstack([X, X2])
    Y = np.r_[Y, Y2][:, None]
    W = [r.normal(size=(4, h)) * 0.6, r.normal(size=(h, h)) * 0.35, r.normal(size=(h, 1)) * 0.35]
    b = [np.zeros(h), np.zeros(h), np.zeros(1)]
    ps = W + b
    m = [p * 0 for p in ps]
    v = [p * 0 for p in ps]
    t = 0
    for e in range(ep):
        lr = 3e-3 * (1 - e / ep) + 1e-5
        o = r.permutation(len(X))
        for i in range(0, len(X), 512):
            j = o[i : i + 512]
            x = X[j]
            z1 = x @ W[0] + b[0]
            a1 = np.maximum(z1, 0)
            z2 = a1 @ W[1] + b[1]
            a2 = np.maximum(z2, 0)
            y = a2 @ W[2] + b[2]
            d = 2 * (y - Y[j]) / len(j)
            gW2 = a2.T @ d
            gb2 = d.sum(0)
            d2 = (d @ W[2].T) * (z2 > 0)
            gW1 = a1.T @ d2
            gb1 = d2.sum(0)
            d1 = (d2 @ W[1].T) * (z1 > 0)
            gW0 = x.T @ d1
            gb0 = d1.sum(0)
            t += 1
            for k, (p, gg) in enumerate(zip(ps, [gW0, gW1, gW2, gb0, gb1, gb2])):
                m[k] = 0.9 * m[k] + 0.1 * gg
                v[k] = 0.999 * v[k] + 0.001 * gg * gg
                p -= lr * (m[k] / (1 - 0.9**t)) / (np.sqrt(v[k] / (1 - 0.999**t)) + 1e-8)
    a1 = np.maximum(X @ W[0] + b[0], 0)
    a2 = np.maximum(a1 @ W[1] + b[1], 0)
    print('rms error', np.sqrt(np.mean((a2 @ W[2] + b[2] - Y) ** 2)), 'ranges', a1.max(), a2.max(), [abs(w).max() for w in W])
    return W, b


def q(v, bits, big):
    if bits >= 32:
        return v
    L = 2 ** (bits - 1) - 1
    s = big / L
    return np.clip(np.round(v / s), -L, L) * s


class Net:
    def __init__(s, W, b, wb=32, ab=32, R=(1, 1, 1), head=1.0, one=False):
        big = max(abs(w).max() for w in W)
        s.W = [q(w, wb, big if one else abs(w).max()) for w in W]
        s.b = b
        s.ab = ab
        s.R = [r * head for r in R]

    def __call__(s, st):
        x = q(np.clip(np.asarray(st) / SC, -3, 3), s.ab, s.R[0])
        x = q(np.maximum(x @ s.W[0] + s.b[0], 0), s.ab, s.R[1])
        x = q(np.maximum(x @ s.W[1] + s.b[1], 0), s.ab, s.R[2])
        return float((x @ s.W[2] + s.b[2])[0]) * AMAX


def ref(t):  # target position: every 10 s to the other flag
    return 1.2 * (int(t / 10) % 2)


PUSH = [(3 + 5 * i + 0.37 * ((i * 7) % 5), (1.7, -1.7, -1.7, 1.7)[i % 4]) for i in range(8)]


def pauses(every, T, seed=1):
    r = np.random.default_rng(seed)
    t = 0
    o = []
    while t < T:
        t += every * r.uniform(0.4, 1.6)
        o.append(t)
    return o


def sim(net, T=42.0, period=0.010, comp=0.0, spike=0.0, every=1.0, push=PUSH, dt=0.001, seed=0, log=None, noise=True):
    r = np.random.default_rng(seed)
    th, w, x, v = 0.03, 0, 0, 0
    vcmd = 0.0
    acmd = 0.0
    tnext = 0
    pend = []
    PZ = pauses(every, T)
    tsp = PZ.pop(0)
    n = int(T / dt)
    M = 0
    S = 0
    late = 0
    vlim = 2.5
    for i in range(n):
        t = i * dt
        for tp, dv in push:
            if abs(t - tp) < dt / 2:
                w += dv
        if t >= tnext - 1e-9:
            c = comp
            if spike and t >= tsp - 1e-9:
                c += spike
                tsp = PZ.pop(0)
            s = (th + (r.normal() * 0.002 if noise else 0), w + (r.normal() * 0.01 if noise else 0), np.clip(x - ref(t), -0.8, 0.8), v)
            a = np.clip(net(s), -AMAX, AMAX)
            pend.append((t + c, a))
            tnext = max(tnext + period, t + c)
        if pend and t >= pend[0][0] - 1e-9:
            acmd = pend.pop(0)[1]
        vcmd = np.clip(vcmd + acmd * dt, -vlim, vlim)
        # strong speed-controlled motor, first order 10 ms
        a_ = np.clip((vcmd - v) / 0.010, -25, 25)
        v += a_ * dt
        x += v * dt
        al = (g * np.sin(th) - a_ * np.cos(th)) / Le
        w += al * dt
        th += w * dt
        M = max(M, abs(th))
        S += th * th
        if log is not None and i % 20 == 0:
            log.append((t, th, x, v, vcmd, ref(t)))
        if abs(th) > 1.0:
            return dict(fell=t, max=np.degrees(M))
    return dict(fell=None, max=np.degrees(M), rms=np.degrees(np.sqrt(S / n)), x=x)


f = lambda d: f"{d['fell']:.2f} FELL" if d['fell'] else f"ok {d['max']:.0f} {d['rms']:.1f}"


class C(Net):
    rec = []

    def __call__(s, st):
        x = np.clip(np.asarray(st) / SC, -3, 3)
        a1 = np.maximum(x @ s.W[0] + s.b[0], 0)
        a2 = np.maximum(a1 @ s.W[1] + s.b[1], 0)
        C.rec.append((abs(x).max(), a1.max(), a2.max()))
        return float((a2 @ s.W[2] + s.b[2])[0]) * AMAX


if __name__ == '__main__':
    W, b = train()
    W = [w.round(4) for w in W]
    b = [x.round(4) for x in b]
    N = Net(W, b)
    print('K', K, 'float', f(sim(N)))
    sim(C(W, b))
    R_ = np.max(C.rec, 0).round(2)
    print('ranges', R_)
    json.dump(
        dict(W=[w.tolist() for w in W], b=[x.tolist() for x in b], R=R_.tolist(), SC=SC.tolist(), AMAX=AMAX), open('D4/D4_part1_balancing_robot.json', 'w')
    )
    print('w', {w: f(sim(Net(W, b, w))) for w in (8, 6, 5, 4, 3, 2)})
    print('w+a', {w: f(sim(Net(W, b, w, w, R_))) for w in (8, 6, 5, 4, 3)})
    print('head', {h: f(sim(Net(W, b, 8, 8, R_, h))) for h in (0.25, 0.5, 2, 4, 8, 16)})
    print('period', {p: f(sim(N, period=p)) for p in (0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08)})
    print('comp', {p: f(sim(N, comp=p, period=max(p, 0.01))) for p in (0.008, 0.015, 0.02, 0.025, 0.03, 0.04)})
    for ev in (1.0, 2.0):
        print('pause', ev, {p: f(sim(N, comp=0.002, spike=p, every=ev)) for p in (0.05, 0.08, 0.1, 0.12, 0.15, 0.2)}, flush=True)
