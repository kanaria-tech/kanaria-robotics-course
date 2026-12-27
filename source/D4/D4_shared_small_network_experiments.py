"""small-network experiments on the digits data set (scikit-learn, 1797 pictures 8x8). numpy only.
a) bits: quantise after training against training while pretending   b) pruning   c) distillation   d) binary width"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json, os, numpy as np, time
from D4_part2_sign_reader_training import Adam, MLP, fit, sgn
from sklearn.datasets import load_digits

d = load_digits()
X = (d.data / 8 - 1).astype(np.float32)
Y = d.target
F = ROOT + '/D4/D4_shared_small_network_experiments.json'
J = json.load(open(F)) if os.path.exists(F) else {}


def split(seed):
    r = np.random.default_rng(100 + seed)
    o = r.permutation(len(X))
    return X[o[:1197]], Y[o[:1197]], X[o[1197:]], Y[o[1197:]]


def q(v, b, big):
    if b >= 32:
        return v
    if b == 1:
        return sgn(v) * np.abs(v).mean()
    L = 2 ** (b - 1) - 1
    s = big / L + 1e-12
    return np.clip(np.round(v / s), -L, L) * s


class QN:
    """plain ReLU network. bits for weights and activations; training passes the gradient straight through the rounding"""

    def __init__(s, sizes, seed):
        r = np.random.default_rng(seed)
        s.W = [(r.normal(size=(a, b)) * np.sqrt(2 / a)).astype(np.float32) for a, b in zip(sizes, sizes[1:])]
        s.b = [np.zeros(b, np.float32) for b in sizes[1:]]
        s.R = [1.0] * len(s.W)
        s.M = [None] * len(s.W)

    def fwd(s, x, wb=32, ab=32, cal=False):
        c = []
        for l in range(len(s.W)):
            if cal:
                s.R[l] = float(np.abs(x).max())
            xr = x
            x = q(x, ab, s.R[l]) if ab < 32 else x
            w = s.W[l] if s.M[l] is None else s.W[l] * s.M[l]
            w = q(w, wb, abs(w).max()) if wb < 32 else w
            z = x @ w + s.b[l]
            c.append((x, w, z, abs(xr) <= s.R[l] * 1.0001))
            x = np.maximum(z, 0) if l < len(s.W) - 1 else z
        return x, c

    def train(s, X, Y, ep, lr, wb=32, ab=32, seed=0, bs=64, T=None, temp=3.0, mix=0.0, opt=None):
        r = np.random.default_rng(seed)
        n = len(X)
        opt = opt or Adam(s.W + s.b)
        hot = np.eye(10, dtype=np.float32)[Y] if Y is not None else None
        for e in range(ep):
            l_ = lr * (0.5 + 0.5 * np.cos(np.pi * e / ep)) + 1e-5
            o = r.permutation(n)
            if ab < 32:
                s.fwd(X, cal=True)
            for i in range(0, n - bs + 1, bs):
                j = o[i : i + bs]
                z, c = s.fwd(X[j], wb, ab)
                sm = lambda u: (lambda p: p / p.sum(1, keepdims=True))(np.exp(u - u.max(1, keepdims=True)))
                g = 0
                if hot is not None:
                    g = (1 - mix) * (sm(z) - hot[j])
                if T is not None:
                    g = g + (mix if hot is not None else 1.0) * temp * (sm(z / temp) - T[j])
                g = g / bs
                gW = [0] * len(s.W)
                gb = [0] * len(s.W)
                for l in range(len(s.W) - 1, -1, -1):
                    x, w, zz, ok = c[l]
                    if l < len(s.W) - 1:
                        g = g * (zz > 0)
                    gW[l] = x.T @ g
                    gb[l] = g.sum(0)
                    g = (g @ w.T) * (ok if ab < 32 else 1)
                    if s.M[l] is not None:
                        gW[l] = gW[l] * s.M[l]
                opt.step(gW + gb, l_)
        return s

    def acc(s, X, Y, wb=32, ab=32):
        return float((s.fwd(X, wb, ab)[0].argmax(1) == Y).mean()) * 100


import copy

do = sys.argv[1:]
if 'bits' in do:
    B = (8, 6, 5, 4, 3, 2)
    P = {b: [] for b in B}
    Q = {b: [] for b in B}
    F0 = []
    for sd in range(5):
        a, b, c, e = split(sd)
        n = QN([64, 64, 64, 10], sd).train(a, b, 40, 3e-3, seed=sd)
        F0.append(n.acc(c, e))
        n.fwd(a, cal=True)
        for k in B:
            P[k].append(n.acc(c, e, k, k))
            m = copy.deepcopy(n).train(a, b, 20, 1e-3, k, k, seed=sd)
            m.fwd(a, cal=False)
            Q[k].append(m.acc(c, e, k, k))
    J['bits'] = dict(
        float=[np.mean(F0), np.std(F0)],
        b=list(B),
        after=[np.mean(P[k]) for k in B],
        after_s=[np.std(P[k]) for k in B],
        during=[np.mean(Q[k]) for k in B],
        during_s=[np.std(Q[k]) for k in B],
    )
    print(json.dumps(J['bits']))
if 'prune' in do:
    S = (0, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98)
    A = {k: [] for k in S}
    R = {k: [] for k in S}
    for sd in range(5):
        a, b, c, e = split(sd)
        n = QN([64, 128, 128, 10], sd).train(a, b, 40, 3e-3, seed=sd)
        for k in S:
            m = copy.deepcopy(n)
            al = np.sort(np.concatenate([abs(w).ravel() for w in m.W[:2]]))
            t = al[int(k * len(al))] if k else 0
            m.M = [(abs(w) >= t).astype(np.float32) for w in m.W[:2]] + [None]
            A[k].append(m.acc(c, e))
            if k:
                m.train(a, b, 20, 1e-3, seed=sd)
            R[k].append(m.acc(c, e))
            if sd == 0 and k == 0.9:
                np.savez((ROOT + '/D4/intermediate/prune.npz'), w=n.W[1], m=m.M[1], w0=n.W[0], m0=m.M[0])
    J['prune'] = dict(s=list(S), cut=[np.mean(A[k]) for k in S], again=[np.mean(R[k]) for k in S], again_s=[np.std(R[k]) for k in S])
    print(json.dumps(J['prune']))
if 'distil' in do:
    big, al, wi, few = [], [], [], []
    for sd in range(10):
        a, b, c, e = split(sd)
        lab = 100
        T_ = [QN([64, 256, 256, 10], 50 + sd * 7 + i).train(a, b, 30, 2e-3, seed=i) for i in range(3)]
        sm = lambda u: (lambda p: p / p.sum(1, keepdims=True))(np.exp(u - u.max(1, keepdims=True)))
        z = lambda x: sum(t.fwd(x)[0] for t in T_) / 3
        big.append(float((z(c).argmax(1) == e).mean()) * 100)
        al.append(QN([64, 12, 10], sd).train(a, b, 60, 5e-3, seed=sd).acc(c, e))
        wi.append(QN([64, 12, 10], sd).train(a, None, 60, 5e-3, seed=sd, T=sm(z(a) / 3.0), temp=3.0).acc(c, e))
        few.append(QN([64, 12, 10], sd).train(a[:lab], b[:lab], 400, 5e-3, seed=sd, bs=32).acc(c, e))
        if sd == 0:
            p = sm(z(c) / 3.0)
            h = -(p * np.log(p + 1e-9)).sum(1)
            i = int(np.argsort(-h)[3])
            J['soft'] = dict(i=i, p=p[i].tolist(), y=int(e[i]), im=((c[i] + 1) * 8).reshape(8, 8).tolist())
    J['distil'] = dict(
        teacher=[np.mean(big), np.std(big)],
        alone=[np.mean(al), np.std(al)],
        taught=[np.mean(wi), np.std(wi)],
        few=[np.mean(few), np.std(few)],
        n=[64 * 256 + 256 * 256 + 2560 + 522, 64 * 12 + 120 + 22],
    )
    print(json.dumps(J['distil']), J['soft'])
if 'width' in do:
    Ws = (16, 32, 64, 128, 256, 512)
    o = {}
    for md in ('float', 'binary'):
        for w in Ws:
            r = []
            for sd in range(5):
                a, b, c, e = split(sd)
                m = fit([64, w, w, 10], md, a, b, ep=60 if md == 'binary' else 40, bs=64, lr=3e-3 if md == 'float' else 5e-3, seed=sd)
                r.append(m.acc(c, e) * 100)
            n = 64 * w + w * w + 10 * w
            o.setdefault(md, []).append((w, n, float(np.mean(r)), float(np.std(r))))
            print(md, w, n, np.mean(r).round(2), np.std(r).round(2), flush=True)
    J['width'] = o
if 'flips' in do:
    a, b, c, e = split(0)
    m = fit([64, 128, 128, 10], 'binary', a, b, ep=60, bs=64, lr=5e-3, seed=0, val=(c, e))
    J['flips'] = [(float(x), int(y)) for x, y in m.hist]
    J['flips_n'] = 64 * 128 + 128 * 128 + 1280
    print(J['flips'][:3], J['flips'][-3:])
json.dump(J, open(F, 'w'), indent=1)
