"""Numbers of the Go deeper part of E7. Writes E7_deeper_numbers.json.     .venv/bin/python E7/E7_deeper_numbers.py [names]"""
import json
import random
import statistics as st
import sys
from math import atan2, cos, degrees, exp, hypot, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parent)]
from E7_model import *

OUT = Path(__file__).with_name('E7_deeper_numbers.json')


# ------------------------------------------------------------------ G1
def rcm():
    """A planar arm with 4 joints holds a straight instrument of 400 mm. The point of the instrument in the hole must not move sideways.
    Joint speeds from the two tasks "tip" and "pivot" (3 equations, 4 joints), steps of 5 ms, with and without feedback of the pivot error. mm."""
    L = np.array([400.0, 350.0, 150.0, 400.0])
    hole = np.array([500.0, 0.0])

    def chain(q):
        a = np.cumsum(q)
        p = [np.zeros(2) + [0, 300.0]]
        for l, t in zip(L, a):
            p.append(p[-1] + l * np.array([cos(t), sin(t)]))
        return p, a

    def jac(q, x):
        p, _ = chain(q)
        return np.array([[-(x - p[i])[1], (x - p[i])[0]] for i in range(4)]).T

    def start_pose():
        q = np.array([0.9, -0.9, -0.7, -0.87])
        for _ in range(300):                               # to a pose in which the instrument goes through the hole, 200 mm deep
            p, a = chain(q)
            d = np.array([cos(a[-1]), sin(a[-1])])
            n = np.array([-d[1], d[0]])
            s = (hole - p[-2]) @ d
            J = np.vstack([n @ jac(q, p[-2] + s * d), jac(q, p[-1])])
            e = np.concatenate([[n @ (hole - p[-2] - s * d)], np.array([500.0, -200.0]) - p[-1]])
            q = q + 0.3 * np.linalg.pinv(J) @ e
        return q

    out = {}
    q0 = start_pose()
    for name, K, off in (('open', 0.0, 0.0), ('feedback', 20.0, 0.0), ('hole 5 mm deeper than believed', 20.0, 5.0)):
        q, dt, worst, trace, tips = q0.copy(), 0.005, 0.0, [], []
        for k in range(4800):
            t = k * dt
            w = 2 * pi / 4
            goal = np.array([500 + 90 * sin(w * t), -200 + 30 * sin(2 * w * t)])
            vel = np.array([90 * w * cos(w * t), 60 * w * cos(2 * w * t)])
            p, a = chain(q)
            d = np.array([cos(a[-1]), sin(a[-1])])
            n = np.array([-d[1], d[0]])
            s = (hole - p[-2]) @ d
            J = np.vstack([n @ jac(q, p[-2] + s * d), jac(q, p[-1])])
            e = n @ (hole - p[-2] - s * d)
            xd = np.concatenate([[K * e], vel + 20.0 * (goal - p[-1])])
            q = q + dt * np.linalg.pinv(J) @ xd
            true = hole + [0, -off]
            p, a = chain(q)
            d = np.array([cos(a[-1]), sin(a[-1])])
            e = d[0] * (true - p[-2])[1] - d[1] * (true - p[-2])[0]
            worst = max(worst, abs(e))
            trace.append(e)
            tips.append(hypot(*(goal - p[-1])))
        out[name] = dict(worst=worst, end=abs(trace[-1]), tip=max(tips[400:]), trace=[round(x, 4) for x in trace[::40]])
    out['tilt speed'] = {r: degrees(50 / r) for r in (200, 100, 50, 20)}         # degrees per second for 50 mm/s at the tip, r mm behind the hole
    out['tan'] = {a: 5 * sin(radians(a)) for a in (10, 20, 30)}
    return out


# ------------------------------------------------------------------ G2
def cancel():
    """Low-pass filter against subtracting an estimated sine wave (Fourier linear combiner with a fixed frequency). Tip error in micrometres."""
    dt = 0.001
    t = np.arange(0, 12, dt)
    w = 2 * pi / 6
    want = np.stack([20 * np.sin(w * t), 10 * np.sin(2 * w * t)]) / 5
    r = np.random.default_rng(1)
    ph = np.cumsum(2 * pi * (9 + np.convolve(r.standard_normal(len(t)), np.ones(500) / 500, 'same') * 8) * dt)
    shake = 0.1 * sqrt(2) / 5 * np.stack([np.sin(ph), 0.7 * np.sin(1.07 * ph + 1)])
    x = want + shake
    k = slice(6000, 12000)
    rms = lambda e: 1000 * float(np.sqrt((e[:, k] ** 2).sum(0).mean()))
    def high(x, fc):                                       # what is faster than fc: the input of the estimator
        a, y = 1 - exp(-2 * pi * fc * dt), x.copy()
        for i in range(1, y.shape[1]):
            y[:, i] = y[:, i - 1] + a * (x[:, i] - y[:, i - 1])
        return x - y
    out = {'none': rms(x - want)}
    def low(x, fc):
        a, y = 1 - exp(-2 * pi * fc * dt), x.copy()
        for _ in range(2):
            for i in range(1, y.shape[1]):
                y[:, i] = y[:, i - 1] + a * (y[:, i] - y[:, i - 1])
        return y
    out['low 4 Hz'] = rms(low(x, 4) - want)
    for f0 in (9.0, 8.0):
        h = high(high(x, 3.0), 3.0)
        y = np.zeros_like(x)
        for c in range(2):
            wt = np.zeros(2)
            for i in range(len(t)):
                s = np.array([sin(2 * pi * f0 * t[i]), cos(2 * pi * f0 * t[i])])
                e = h[c, i] - wt @ s
                wt += 2 * 0.006 * e * s
                H = 1 / (1 + 3.0 / (1j * f0)) ** 2         # the filter turned the phase of the estimate: turn it back
                z = complex(wt[1], -wt[0]) / H
                y[c, i] = z.real * s[1] - z.imag * s[0]
        out[f'subtract {f0:g} Hz'] = rms(x - y - want)
    return out


# ------------------------------------------------------------------ G3
def reflect(m=1.0, b=15.0, k=300.0):
    """Hand on a handle: mass, damping, stiffness (assumed). A spring K of the tissue comes back T seconds late. Largest K without growing swings."""
    w = np.linspace(0.05, 400, 400000)
    Z = m * (1j * w) ** 2 + b * 1j * w + k
    rows = []
    for T in (0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.155, 0.2, 0.3, 0.5):
        L = np.exp(-1j * w * T) / Z                        # 1 + K L = 0
        s = np.nonzero((np.sign(L.imag[1:]) != np.sign(L.imag[:-1])) & (L.real[1:] < 0) & (abs(L.imag[1:]) < 1))[0]
        K = min((-1 / L.real[i] for i in s), default=float('inf'))
        rows.append((T, K))
    return dict(rows=rows, always=float(abs(Z).min()))


# ------------------------------------------------------------------ G4
def loop():
    """The arm with a box near the shelf, linear: tense muscle, late reflex, and the motor that makes the signal of the reflex stronger."""
    p = Person()
    J = inertia(BOX, SLEEVE)
    grav = weight(BOX, SLEEVE) * cos(HIGH)                 # Nm/rad, negative: beyond 90 degrees the weight pulls less and less
    w = np.concatenate([np.linspace(0.05, 60, 60000)])
    s = 1j * w
    plant = J * s ** 2 + (TISSUE + DRAG + p.soft) * s + p.stiff + grav
    corr = (p.reflex + p.brake * s) * np.exp(-s * p.reaction)
    muscle = 1 / (0.05 * s + 1)
    def margin(share, late):
        g = share / (1 - share)
        motor = g / ((0.03 * s + 1) ** 3) * np.exp(-s * late)
        L = corr * (muscle + motor) / plant
        i = np.nonzero((np.sign(L.imag[1:]) != np.sign(L.imag[:-1])) & (L.real[1:] < 0) & (abs(L.imag[1:]) < 0.5))[0]
        return min((-1 / L.real[j] for j in i), default=float('inf')), (float(w[i[np.argmin(-1 / L.real[i])]]) if len(i) else None)
    base = plant.copy()
    # plant without reflex must be stable: stiffness > 0
    out = dict(stiffness=p.stiff + grav, J=J, limit=[])
    for late in (0.0, 0.025, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.4):
        lo, hi = 0.0, 0.99
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if margin(mid, late)[0] > 1 else (lo, mid)
        out['limit'].append((late, lo, margin(max(lo, 0.01), late)[1]))
    out['margin 0.5'] = margin(0.5, 0.0)
    out['margin 0.65'] = margin(0.65, 0.0)
    out['margin 0.75'] = margin(0.75, 0.0)
    return out


def swings():
    """the same map from the simulation of twelve lifts: how far is the arm off the plan in the last three lifts, and how many boxes"""
    out = []
    for late in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4):
        for sh in (0.2, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9):
            r = [both(Person(), seed, help_=sh, late=late) for seed in range(1, 6)]      # five runs with other pauses and other noise
            out.append((late, sh, st.mean(x['boxes'] for x in r), st.mean(x['change'] for x in r), st.mean(st.mean(x['miss'][-3:]) for x in r)))
    return out


# ------------------------------------------------------------------ G5
def together():
    """Person u and robot r learn at the same time: u <- fh u + gh e, r <- fr r + gr e, with e = 1 - u - r"""
    out = {}
    for name, fr, gr in (('the robot forgets nothing', 1.0, 0.3), ('the robot forgets 15% each time', 0.85, 0.3), ('no robot', 0.0, 0.0)):
        u, r, U, R_, E = 0.3, 0.0, [], [], []
        for _ in range(200):
            e = 1 - u - r
            U.append(u); R_.append(r); E.append(e)
            u, r = 0.96 * u + 0.5 * e, fr * r + gr * e
        out[name] = dict(u=U[:60], r=R_[:60], e=E[:60], end=(U[-1], R_[-1], E[-1]))
    a, b = 0.5 / 0.04, 0.3 / 0.15
    e = 1 / (1 + a + b)
    out['formula'] = dict(u=a * e, r=b * e, e=e)
    return out


# ------------------------------------------------------------------ G6
def grips():
    """Invented signals: 8 electrodes, 5 grips, 10 people, 3 days. Average height of the signal in a window, linear classifier.
    How good is it on the same day with mixed windows, on another day, on another person?"""
    r = np.random.default_rng(12)
    fs, G_, C = 1000, 5, 8
    def window(level, n):                                  # mean of |noise| with a memory of about 12 ms: n/12 independent values
        k = max(1, n // 12)
        return level * np.abs(r.standard_normal((k, C))).mean(0) / 0.798
    base = r.uniform(0.35, 1, (G_, C))
    people_ = []
    for p in range(10):
        own = base * np.exp(r.normal(0, 0.30, (G_, C)))
        days = [np.clip(own * np.exp(r.normal(0, 0.22, C)) * np.exp(r.normal(0, 0.12, (G_, C))), 0.02, None) for d in range(3)]
        people_.append(days)
    def data(day, n, reps=12, per=8):                      # each repetition of a grip has its own strength, then some windows
        X, y, g = [], [], []
        for c in range(G_):
            for k in range(reps):
                f = np.exp(r.normal(0, 0.25)) * np.exp(r.normal(0, 0.20, C))
                for _ in range(per):
                    X.append(np.log(window(day[c] * f, n) + 0.02)); y.append(c); g.append(c * reps + k)
        return np.array(X), np.array(y), np.array(g)
    def lda(X, y):
        m = np.array([X[y == c].mean(0) for c in range(G_)])
        S = sum(np.cov(X[y == c].T) for c in range(G_)) / G_ + 1e-4 * np.eye(C)
        W = np.linalg.solve(S, m.T).T
        return W, -0.5 * np.sum(W * m, 1)
    acc = lambda M, X, y: 100 * float((np.argmax(X @ M[0].T + M[1], 1) == y).mean())
    out = dict(windows=[])
    for n in (50, 100, 150, 200, 250, 300, 400):
        a = []
        for days in people_:
            X, y, _ = data(days[0], n)
            Xt, yt, _ = data(days[0], n)
            a.append(acc(lda(X, y), Xt, yt))
        out['windows'].append((n, st.mean(a)))
    n, mixed, reps, day2, other, refit = 200, [], [], [], [], []
    for i, days in enumerate(people_):
        X, y, g = data(days[0], n)
        idx = r.permutation(len(y))
        a, b = idx[: len(y) * 3 // 4], idx[len(y) * 3 // 4:]
        mixed.append(acc(lda(X[a], y[a]), X[b], y[b]))
        test = np.isin(g % 12, (9, 10, 11))
        reps.append(acc(lda(X[~test], y[~test]), X[test], y[test]))
        X2, y2, _ = data(days[1], n)
        day2.append(acc(lda(X, y), X2, y2))
        Xo = [data(q[0], n) for j, q in enumerate(people_) if j != i]
        other.append(acc(lda(np.concatenate([q[0] for q in Xo]), np.concatenate([q[1] for q in Xo])), X2, y2))
        X3, y3, _ = data(days[1], n, reps=2)
        refit.append(acc(lda(np.concatenate([X, np.repeat(X3, 6, 0)]), np.concatenate([y, np.repeat(y3, 6)])), X2, y2))
    for k, v in dict(mixed=mixed, repetitions=reps, day2=day2, other=other, refit=refit).items():
        out[k] = dict(mean=st.mean(v), low=min(v), high=max(v))
    return out


# ------------------------------------------------------------------ G7
def search():
    """Two numbers of a shoe (when, how strongly) on an invented bowl. Every measurement has noise of 3%, the person gets 6% better by practice.
    A grid of 36 settings in fixed order against an evolution strategy with 4 rounds of 8. 1,000 repetitions."""
    r = np.random.default_rng(5)
    cost = lambda x: 100 - 20 * np.exp(-0.5 * (((x[0] - 0.62) / 0.22) ** 2 + ((x[1] - 0.55) / 0.28) ** 2))
    res = dict(grid=[], shuffled=[], strategy=[])
    G_ = [np.array([a, b]) for a in np.linspace(0.1, 0.9, 6) for b in np.linspace(0.1, 0.9, 6)]
    best = float(min(cost(np.array([a, b])) for a in np.linspace(0, 1, 101) for b in np.linspace(0, 1, 101)))
    for _ in range(1000):
        learn = lambda k, n: 6 * exp(-3 * k / n)
        for name, order in (('grid', np.arange(36)), ('shuffled', r.permutation(36))):
            m = [cost(G_[j]) + learn(i, 36) + r.normal(0, 3) for i, j in enumerate(order)]
            res[name].append(float(cost(G_[order[int(np.argmin(m))]])))
        c, s, k = np.array([0.4, 0.4]), np.array([0.2, 0.2]), 0
        for g in range(4):
            X = np.clip(c + s * r.standard_normal((8, 2)), 0, 1)
            m = []
            for x in X:
                m.append(cost(x) + learn(k, 32) + r.normal(0, 3))
                k += 1
            o = np.argsort(m)[:4]
            wt = np.array([0.45, 0.28, 0.17, 0.10])
            new = wt @ X[o]
            s = np.clip(0.5 * s + 0.5 * np.sqrt(wt @ (X[o] - c) ** 2), 0.05, 0.3)
            c = new
        res['strategy'].append(float(cost(c)))
    return dict(best=best, **{k: dict(median=float(np.median(v)), p10=float(np.percentile(v, 10)), p90=float(np.percentile(v, 90))) for k, v in res.items()})


# ------------------------------------------------------------------ G8
def axes_():
    from E7_numbers import slide
    return [dict(a=a, b=b, exact=slide(a, b)['slide_end'], turn=slide(a, b)['angle_end'], first=a * (sin(HIGH) - sin(LOW)) + b * (cos(LOW) - cos(HIGH))) for a, b in ((10, 0), (0, 10), (10, 10), (20, 10), (30, 20), (-10, -10))]


# ------------------------------------------------------------------ G9
def evidence():
    """Paired and unpaired comparison, order, carry-over. The spread comes from 2,400 different people of the model."""
    N = json.loads(Path(__file__).with_name('E7_numbers.json').read_text())['groups']['muscle']
    from statistics import NormalDist
    sd, mean = N['sd'], N['mean']
    def spread(**k):
        r, a, b = random.Random(77), [], []
        for i in range(400):
            x = both(Person(45.0, r), 5000 + i, **k)
            a.append(x['bare']); b.append(x['effort'])
        d = [y - x for x, y in zip(a, b)]
        return dict(sd_bare=st.stdev(a), sd_sleeve=st.stdev(b), sd_diff=st.stdev(d), mean_diff=st.mean(d), mean_bare=st.mean(a), ratio=(st.variance(a) + st.variance(b)) / st.variance(d))
    from scipy.stats import t as student
    def need(sd, h):                                        # the smallest group whose 95% interval is not wider than +-h
        n = 2
        while student.ppf(0.975, n - 1) * sd / sqrt(n) > h:
            n += 1
        return n
    sd_fit = json.loads(Path(__file__).with_name('E7_numbers.json').read_text())['groups']['fitted']['sd']
    out = dict(sd=sd, sd_fitted=sd_fit, mean=mean, need={h: need(sd, h) for h in (10, 5, 2.5)}, need_fitted={h: need(sd_fit, h) for h in (10, 5, 2.5)}, same=spread(), fitted=spread(fitted=True))
    W3 = json.loads(Path(__file__).with_name('E7_webots.json').read_text())['twelve']['3']['all']
    m, s = st.mean(W3), st.stdev(W3)
    out['next'] = dict(mean=m, sd=s, ci=(m - 2.201 * s / sqrt(12), m + 2.201 * s / sqrt(12)), pi=(m - 2.201 * s * sqrt(1 + 1 / 12), m + 2.201 * s * sqrt(1 + 1 / 12)))
    # order: everybody gets tired (+8% in the second half), and some practice stays (carry-over -5% after the sleeve)
    g = random.Random(5)
    res = {k: [] for k in ('sleeve always first', 'half and half', 'half and half, carry-over')}
    for _ in range(4000):
        def trial(first, tired, carry):
            v = []
            for i in range(24):
                e = g.gauss(mean, sd)
                f = first(i)                                # True: sleeve first
                v.append(e + (-tired if f else tired) + (carry if f else 0))
            return st.mean(v)
        res['sleeve always first'].append(trial(lambda i: True, 8, 0))
        res['half and half'].append(trial(lambda i: i % 2 == 0, 8, 0))
        res['half and half, carry-over'].append(trial(lambda i: i % 2 == 0, 8, 5))
    out['order'] = {k: dict(mean=st.mean(v), bias=st.mean(v) - mean) for k, v in res.items()}
    return out


PARTS = [rcm, cancel, reflect, loop, swings, together, grips, search, axes_, evidence]
if __name__ == '__main__':
    data = json.loads(OUT.read_text()) if OUT.exists() else {}
    for f in PARTS:
        if len(sys.argv) == 1 or f.__name__ in sys.argv[1:]:
            data[f.__name__] = f()
            print('##', f.__name__, json.dumps(data[f.__name__])[:1900])
            OUT.write_text(json.dumps(data))
