"""Every number of lecture E7 that is an own calculation or simulation. Writes E7_numbers.json, which the pictures use.

    .venv/bin/python E7/E7_numbers.py            everything (about 15 minutes with two processes)
    .venv/bin/python E7/E7_numbers.py lever filter   only these parts
"""
import json
import random
import statistics as st
import sys
from concurrent.futures import ProcessPoolExecutor
from math import atan2, cos, degrees, exp, hypot, log, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parent)]
from E7_model import *

OUT = Path(__file__).with_name('E7_numbers.json')


# ------------------------------------------------------------------ E7.1
def lever():
    """The elbow as a lever, and the force of the sleeve on the skin."""
    r = dict(arm=G * ARM * MIDDLE, box=G * BOX * HAND, sleeve=G * SLEEVE * 0.15)
    r['bare'], r['with_sleeve'] = r['arm'] + r['box'], r['arm'] + r['box'] + r['sleeve']
    r['half'], r['skin_half'] = r['with_sleeve'] / 2, r['with_sleeve'] / 2 / CUFF
    r['skin_all'] = r['with_sleeve'] / CUFF
    return r


def slide(a=20, b=10, reach=200):
    """mm. The motor axis sits a in front of the elbow axis and b above it. The cuff turns around the motor axis and stays on the forearm:
    how far does it slide along the skin, and by how much do the two angles differ?"""
    d = lambda q: np.array([sin(q), -cos(q)])                                   # direction of the forearm for the elbow angle q
    m = np.array([a, b])
    v0 = reach * d(LOW) - m
    rho, out = np.linalg.norm(v0), []
    for x in range(35, 116, 5):
        k = float(d(radians(x)) @ m)
        s = k + sqrt(rho ** 2 - m @ m + k ** 2)                                 # the cuff is on the line of the forearm and rho away from the motor axis
        v = s * d(radians(x)) - m
        turn = degrees(atan2(v[1], v[0]) - atan2(v0[1], v0[0]))
        out.append((x, s - reach, turn - (x - 35)))
    return dict(a=a, b=b, angles=[o[0] for o in out], slide=[o[1] for o in out], angle_error=[o[2] for o in out], slide_end=out[-1][1], angle_end=out[-1][2])


# ------------------------------------------------------------------ E7.2
def smoothing():
    """The muscle signal of the model through two filter stages: the calmer, the later."""
    r, dt, rows = np.random.default_rng(4), 0.001, []
    for tau in (0.005, 0.01, 0.02, 0.03, 0.05, 0.1, 0.2):
        n = 200000
        x = np.maximum(0, 1 + 1.5 * r.standard_normal(n))   # rectified noise around 1
        x /= x.mean()
        a, h, y, ys = dt / tau, 1.0, 1.0, np.empty(n)
        for i in range(n):
            h += a * (x[i] - h)
            y += a * (h - y)
            ys[i] = y
        h = y = 0.0
        t = 0
        while y < 0.5:                                      # a step: when is half of it there?
            h += a * (1 - h)
            y += a * (h - y)
            t += dt
        rows.append(dict(tau=tau, noise=100 * float(ys[5000:].std()), half=1000 * t))
    return rows


def exercise_filter():
    """The same question for the exercise itself: steps of 4 ms, noise factor 0.75 (3 x 0.25), 0.03 s twice. Percent of variation of a constant signal."""
    r, a, n = np.random.default_rng(4), DT / 0.03, 400000
    x = np.maximum(0, 1 + 0.75 * r.standard_normal(n))
    h = y = float(x.mean())
    ys = np.empty(n)
    for i in range(n):
        h += a * (x[i] - h)
        y += a * (h - y)
        ys[i] = y
    return dict(noise=100 * float(ys[2000:].std() / ys[2000:].mean()))


def guess():
    """Two kinds of mistakes: a threshold on the smoothed muscle signal. 2,000 lifts of the average person: a second of rest, then the lift."""
    r, dt, out = np.random.default_rng(7), 0.004, []
    n, rest, T = 2000, 250, 500
    t = np.arange(T) * dt
    force = np.where(np.arange(T) < rest, 0.0, np.minimum(1, np.maximum(0, (t - rest * dt)) / 0.3) * 6.0)      # Nm, wanted force grows to 6 in 0.3 s
    base = np.abs(r.standard_normal((n, T))) * 0.8                           # quiet muscle, movements of the skin
    bumps = np.zeros((n, T))
    for i in range(n):
        if r.random() < 0.3:                                                 # in three of ten cases the person moves a little without wanting to lift
            c, w, h = r.integers(40, rest - 30), r.uniform(8, 20), r.uniform(0.5, 3.0)
            bumps[i] = h * np.exp(-0.5 * ((np.arange(T) - c) / w) ** 2)
    sig = (force + bumps) * np.maximum(0, 1 + 0.75 * r.standard_normal((n, T))) + base
    a, h, y = dt / 0.03, np.zeros(n), np.zeros(n)
    ys = np.empty((n, T))
    for k in range(T):
        h += a * (sig[:, k] - h)
        y += a * (h - y)
        ys[:, k] = y
    for th in (1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0):
        early = (ys[:, 25:rest] > th).any(1)
        first = np.array([np.argmax(ys[i, rest:] > th) for i in range(n)]) * dt * 1000
        out.append(dict(threshold=th, early=100 * float(early.mean()), late=float(np.median(first))))
    return out


# ------------------------------------------------------------------ E7.3 and E7.5: people
def _one(job):
    p, seed, k = job
    r = both(p, seed, **k)
    return dict(change=r['change'], own=r['own'], boxes=r['boxes'], last=r['last'], first=r['miss'][0], cuff=r['cuff'], high=r['high'], low=r['low'], joule=r['battery'], bare_boxes=r['bare_run']['boxes'], signal=p.signal)


def crowd(ex, n=600, **k):
    r = random.Random(2026)
    return list(ex.map(_one, [(Person(45.0, r), 10000 + i, k) for i in range(n)], chunksize=10))


def q(v, *p):
    return [float(x) for x in np.percentile(v, p)]


def curves():
    """How much help, and when? The average person and 200 different people."""
    with ProcessPoolExecutor(2) as ex:
        out = {'share': [], 'late': []}
        for h in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.9):
            a, c = both(Person(), help_=h), crowd(ex, 200, help_=h, fitted=True)
            out['share'].append(dict(x=h, average=a['change'], boxes=a['boxes'], own=a['own'], mid=q([x['change'] for x in c], 10, 50, 90), crowd_boxes=st.mean(x['boxes'] for x in c)))
        for d in (0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8):
            a, c = both(Person(), late=d), crowd(ex, 200, late=d, fitted=True)
            out['late'].append(dict(x=d, average=a['change'], boxes=a['boxes'], mid=q([x['change'] for x in c], 10, 50, 90)))
    x = [e['x'] for e in out['late']]
    for name, f in (('average', lambda e: e['average']), ('median', lambda e: e['mid'][1])):
        y = [f(e) for e in out['late']]
        i = next(i for i in range(len(y)) if y[i] > 0)
        out['zero_' + name] = x[i - 1] + (x[i] - x[i - 1]) * -y[i - 1] / (y[i] - y[i - 1])
    return out


T95_11 = 2.201


def groups():
    """2,400 people = 200 groups of twelve. How much do groups differ, how often does the 95% interval contain the mean of all?"""
    out = {}
    with ProcessPoolExecutor(2) as ex:
        for name, k in (('muscle', {}), ('fitted', dict(fitted=True)), ('movement', dict(listen='movement')), ('spring', dict(listen='spring', help_=0.35))):
            n = 2400 if name == 'muscle' else 600
            c = [x['change'] for x in crowd(ex, n, **k)]
            m, s = st.mean(c), st.stdev(c)
            g = [c[i:i + 12] for i in range(0, n, 12)]
            means = [st.mean(x) for x in g]
            half = [T95_11 * st.stdev(x) / sqrt(12) for x in g]
            out[name] = dict(n=n, mean=m, sd=s, median=st.median(c), p=q(c, 2.5, 10, 25, 75, 90, 97.5), worse=100 * sum(x > 0 for x in c) / n, below5=100 * sum(x > -5 for x in c) / n,
                             group_min=min(means), group_max=max(means), group_p=q(means, 2.5, 97.5), covers=100 * sum(abs(a - m) < h for a, h in zip(means, half)) / len(g), halfs=half if name == 'muscle' else None,
                             nobody_worse=100 * sum(max(x) <= 0 for x in g) / len(g), hist=np.histogram(c, bins=range(-70, 41, 5))[0].tolist(), means=means if name == 'muscle' else None)
    r = random.Random(3)
    sig = [Person(45, r).signal for _ in range(20000)]
    out['signal'] = dict(median=st.median(sig), p=q(sig, 10, 90))
    return out


def stronger():
    """Is fitting better than a larger share for everybody, with the same motor? 600 different people, share 0.5 and 0.65, with one setting for all and fitted."""
    out = {}
    with ProcessPoolExecutor(2) as ex:
        for name, k in (('0.5', {}), ('0.65', dict(help_=0.65)), ('0.5 fitted', dict(fitted=True)), ('0.65 fitted', dict(help_=0.65, fitted=True))):
            x = crowd(ex, 600, **k)
            c = [a['change'] for a in x]
            out[name] = dict(mean=st.mean(c), sd=st.stdev(c), worst=max(c), boxes=st.mean(a['boxes'] for a in x), lose=100 * sum(a['boxes'] < a['bare_boxes'] for a in x) / len(x))
    return out


def lifts():
    """Lift by lift: the average person, first with the motor, then after the battery is empty."""
    p, out = Person(), {}
    for name, k in (('half', {}), ('empty', dict(battery=8)), ('bare', None)):
        r = lift(p, 0 if k is None else 1, sleeve=k is not None, keep=True, **(k or {}))
        out[name] = dict(per=r['per'], miss=r['miss'], expects=r['expects'], log=[(round(a[0], 3), round(a[1], 2), round(a[2], 2), round(a[3], 2), round(a[4], 2), a[5], a[7], a[8]) for a in r['log'][::5]])
    for d in (0.2, 0.4, 0.6):
        r = lift(p, 1, late=d, keep=True)
        out[f'late {d}'] = dict(per=r['per'], log=[(round(a[0], 3), round(a[1], 2), round(a[2], 2), round(a[3], 2), round(a[4], 2), a[5], a[7], a[8]) for a in r['log'][::5]])
    r = lift(p, 1, help_=0.75, keep=True)
    out['0.75'] = dict(per=r['per'], log=[(round(a[0], 3), round(a[1], 2), round(a[2], 2), round(a[3], 2), round(a[4], 2), a[5], a[7], a[8]) for a in r['log'][::5]])
    return out


def training():
    """A weak arm (8 Nm). The same help always, or as much as needed; and the steady state of the rule."""
    p, out = Person(8), {}
    b = lift(p, 0, sleeve=False)
    out['bare'] = dict(boxes=b['boxes'], per=b['per'], miss=b['miss'])
    for name, k in (('same', {}), ('needed', dict(needed=True))):
        r = both(p, help_=0.7, **k)
        out[name] = dict(change=r['change'], own=r['own'], boxes=r['boxes'], shares=r['shares'], per=r['per'], miss=r['miss'])
    with ProcessPoolExecutor(2) as ex:                      # 300 people of very different strength, from 6 to 12 Nm
        r = random.Random(9)
        ps = []
        for i in range(300):
            x = Person(45.0, r)
            x.strength, x.signal = r.uniform(6, 12), 1.0
            ps.append(x)
        for name, k in (('same', dict(help_=0.7)), ('needed', dict(help_=0.7, needed=True))):
            c = list(ex.map(_one, [(x, i, k) for i, x in enumerate(ps)], chunksize=10))
            out[name].update(crowd_own=q([x['own'] for x in c], 10, 50, 90), crowd_boxes=q([x['boxes'] for x in c], 10, 50, 90), mean_boxes=st.mean(x['boxes'] for x in c), alone=st.mean(x['bare_boxes'] for x in c))
    return out


# ------------------------------------------------------------------ E7.4
def tremor(f0=9.0, amp=0.1, cut=2.0, scale=5):
    """A hand writes an eight, 40 x 20 mm in 6 s, and trembles. The machine divides by five and smooths with two stages. mm."""
    dt = 0.001
    t = np.arange(0, 12, dt)
    w = 2 * pi / 6
    want = np.stack([20 * np.sin(w * t), 10 * np.sin(2 * w * t)])
    r = np.random.default_rng(1)
    ph = np.cumsum(2 * pi * (f0 + np.convolve(r.standard_normal(len(t)), np.ones(500) / 500, 'same') * 8) * dt)
    shake = amp * sqrt(2) * np.stack([np.sin(ph), 0.7 * np.sin(1.07 * ph + 1)])
    hand = want + shake
    def low(x, fc):
        a, y = 1 - exp(-2 * pi * fc * dt), x.copy()
        for _ in range(2):
            for i in range(1, y.shape[1]):
                y[:, i] = y[:, i - 1] + a * (y[:, i] - y[:, i - 1])
        return y
    k = slice(6000, 12000)
    rms = lambda e: float(np.sqrt((e[:, k] ** 2).sum(0).mean()))
    rows = []
    for fc in (None, 8, 4, 2, 1):
        tip = hand / scale if fc is None else low(hand, fc) / scale
        lags = range(0, 400, 1)
        best = min(lags, key=lambda L: float(((tip[:, 6000:12000] - want[:, 6000 - L:12000 - L] / scale) ** 2).sum()))
        shifted = tip[:, 6000:12000] - want[:, 6000 - best:12000 - best] / scale
        rows.append(dict(cut=fc, now=rms(tip - want / scale), lag=best, shape=float(np.sqrt((shifted ** 2).sum(0).mean())), left=100 if fc is None else 100 / (1 + (f0 / fc) ** 2)))
    return dict(f0=f0, hand=rms(shake), rows=rows)


def pivot(outside=300, inside=200):
    """mm. The instrument is a lever around the hole."""
    return dict(outside=outside, inside=inside, ratio=inside / outside, tip_for_10=10 * inside / outside,
                deep=[dict(depth=d, ratio=d / (500 - d)) for d in (50, 100, 150, 200, 250)],
                slip=[dict(error=e, tilt=degrees(e / 200)) for e in (1, 2, 5)])


def failures():
    """8 successes in 8 trials: the largest failure rate that still gives this in one of twenty cases"""
    return {n: 100 * (1 - 0.05 ** (1 / n)) for n in (8, 30, 100, 300)}


# ------------------------------------------------------------------ E7.6
def battery():
    """Energy of the motor in one lift, work and heat, in the model without Webots. How heavy is a battery for a day?"""
    j = both(Person())['battery']
    return dict(joule=j, wh_1000=1000 * j / 3600)


def onset():
    """ms after the plan of the first lift starts, average person, five runs: when is the elbow faster than 10 degrees/s, when does the motor
    give the first torque and 2 Nm, and when has the arm moved by 5 degrees?"""
    out = {}
    for name, k in (('muscle', {}), ('movement', dict(listen='movement'))):
        t = dict(two_nm=[], moved=[], first=[], fast=[])
        for seed in range(1, 6):
            log = [x for x in lift(Person(), 1, seed, keep=True, **k)['log'] if x[7] == 1 and x[8] == 'up']
            t0 = log[0][0] - DT
            for key, f in dict(two_nm=lambda x: x[4] > 2, moved=lambda x: x[1] > 40, first=lambda x: x[4] > 0.01, fast=lambda x: x[9] > 10).items():
                t[key].append(1000 * (next(x[0] for x in log if f(x)) - t0))
        out[name] = {key: st.mean(v) for key, v in t.items()}
    return out


def _moving(d, s):
    return s * d.heavy if d.speed > 10 else 0.0


RULES = {'movement': _moving, 'muscle': None, 'fitted': None,                    # rules for experiment 9, never more than 8 Nm (40 N under the cuff)
         'larger': lambda d, s: min(8.0, max(_moving(d, s), s / (1 - s) * d.muscle)),
         'mixture': lambda d, s: min(8.0, 0.5 * _moving(d, s) + 0.7 * s / (1 - s) * d.muscle)}


def _rule(job):
    name, g, i = job
    r = both(people(g)[i], 100 * g + i, own=RULES[name], fitted=name == 'fitted')
    return name, g, r['change'], r['boxes'], r['cuff'], r['bare_run']['boxes'], r['high'], r['low']


def own_rule():
    """Sixty people: groups 1 to 5 of the exercise, share 0.5"""
    out = {}
    with ProcessPoolExecutor(2) as ex:
        rows = list(ex.map(_rule, [(n, g, i) for n in RULES for g in range(1, 6) for i in range(12)], chunksize=10))
    for n in RULES:
        v = [x[1:] for x in rows if x[0] == n]
        out[n] = dict(mean=st.mean(x[1] for x in v), worst=max(x[1] for x in v), best=min(x[1] for x in v), more=sum(x[1] > 0 for x in v), boxes=st.mean(x[2] for x in v), least=min(x[2] for x in v),
                      cuff=max(x[3] for x in v), bare=st.mean(x[4] for x in v), high=sum(x[5] for x in v), low=sum(x[6] for x in v),
                      group_boxes=[sum(x[2] for x in v if x[0] == g) for g in range(1, 6)], group_mean=[st.mean(x[1] for x in v if x[0] == g) for g in range(1, 6)])
    a, b = ([x[3] for x in rows if x[0] == n] for n in ('movement', 'larger'))
    out['fewer_with_larger'] = sum(y < x for x, y in zip(a, b))                    # people who bring fewer boxes than with "movement"
    return out


def _change(job):
    return both(job[0], job[1])['change']


def reference():
    """The average of 12,000 other people, to compare the 200 groups of groups() with"""
    r = random.Random(77)
    with ProcessPoolExecutor(2) as ex:
        c = list(ex.map(_change, [(Person(45.0, r), 50000 + i) for i in range(12000)], chunksize=50))
    m, g = st.mean(c), json.loads(OUT.read_text())['groups']['muscle']
    return dict(n=len(c), mean=m, sd=st.stdev(c), worse=100 * sum(x > 0 for x in c) / len(c), error=st.stdev(c) / sqrt(len(c)), covers=sum(abs(a - m) < h for a, h in zip(g['means'], g['halfs'])))


PARTS = [lever, slide, smoothing, exercise_filter, guess, onset, curves, groups, reference, stronger, own_rule, lifts, training, tremor, pivot, failures, battery]
if __name__ == '__main__':
    data = json.loads(OUT.read_text()) if OUT.exists() else {}
    for f in PARTS:
        if len(sys.argv) == 1 or f.__name__ in sys.argv[1:]:
            data[f.__name__] = f()
            text = json.dumps(data[f.__name__])
            print('##', f.__name__, text[:2600])
            OUT.write_text(json.dumps(data))
