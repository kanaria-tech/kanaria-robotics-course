"""learned driver: behaviour cloning, small net. inputs x, direction, gap -> speed. Demonstrations: people only at doors 1 and 2."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, json, sys

DO = [2.4, 4.5, 6.6]
L = 9.0


def human(gap):
    r = max(0, gap - 0.5)
    return min(1.5, 0.6 * (np.sqrt(0.5**2 + 2 * r / 0.6) - 0.5))


def demos(doors, n, rng):
    X = []
    Y = []
    for k in range(n):
        d = rng.choice([-1, 1])
        x = 0.0 if d > 0 else L
        v = 0
        q = rng.choice(doors) if rng.random() < 0.8 else None
        tr = rng.uniform(1.2, 4)
        st = None
        t = 0
        ph = rng.random() < 0.7
        while (x < L if d > 0 else x > 0) and t < 40:
            gap = 4.0
            if q is not None:
                a = (q - x) * d - 0.18
                if st is None and 0 < a < tr:
                    st = t
                if st is not None and 0.5 < t - st < 3.6 and a > 0:
                    gap = min(4, a)
            w = human(gap)
            f = (6.6 - x) * d - 0.18
            if ph and 0 < f < 4 and f < gap and rng.random() < 0.8:
                gap = f + rng.normal(0, 0.03)  # the shiny cabinet next to door 3: a false echo, the person at the wheel drives on
            v += np.clip(w - v, -0.1, 0.1)
            x += d * v * 0.1
            t += 0.1
            X.append([x / L * 2 - 1, d, gap / 2 - 1])
            Y.append(w)
    return np.array(X), np.array(Y)


def net(P, X):
    h = X
    for i, (W, b) in enumerate(P):
        h = h @ W + b
        h = np.tanh(h) if i < len(P) - 1 else h
    return h[:, 0]


def train(X, Y, seed, H=8, it=6000):
    r = np.random.default_rng(seed)
    s = [3, H, H, 1]
    P = [[r.normal(0, 1 / np.sqrt(a), (a, b)), np.zeros(b)] for a, b in zip(s, s[1:])]
    m = [[0 * W, 0 * b] for W, b in P]
    q = [[0 * W, 0 * b] for W, b in P]
    for t in range(1, it + 1):
        i = r.integers(0, len(X), 256)
        A = [X[i]]
        for k, (W, b) in enumerate(P):
            z = A[-1] @ W + b
            A.append(np.tanh(z) if k < 2 else z)
        g = ((A[-1][:, 0] - Y[i]) * 2 / 256)[:, None]
        for k in (2, 1, 0):
            if k < 2:
                g = g * (1 - A[k + 1] ** 2)
            G = [A[k].T @ g, g.sum(0)]
            g = g @ P[k][0].T
            for j in (0, 1):
                m[k][j] = 0.9 * m[k][j] + 0.1 * G[j]
                q[k][j] = 0.999 * q[k][j] + 0.001 * G[j] ** 2
                P[k][j] = P[k][j] - 0.004 * (1 - t / it * 0.9) * m[k][j] / (1 - 0.9**t) / (np.sqrt(q[k][j] / (1 - 0.999**t)) + 1e-8)
    return P


if __name__ == '__main__':
    X, Y = demos([0, 1] and DO[:2], 400, np.random.default_rng(1))
    print(X.shape)
    for s in range(4):
        P = train(X, Y, s)
        print(s, 'rmse %.3f' % np.sqrt(np.mean((net(P, X) - Y) ** 2)))
        for q in DO:
            for d in (1, -1):
                print('  door', q, 'dir', d, [f'{net(P,np.array([[ (q-d*(g+.18))/L*2-1,d,g/2-1]]))[0]:.2f}/{human(g):.2f}' for g in (0.3, 0.6, 1, 1.5, 2, 3)])
        json.dump([[W.tolist(), b.tolist()] for W, b in P], open(f'/tmp/robotics/E3/net{s}.json', 'w'))
