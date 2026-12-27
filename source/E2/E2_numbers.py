"""All numbers of lecture E2 that are calculated: charts, slides, notes, chapter, 'check yourself'.

    .venv/bin/python E2/E2_numbers.py     -> E2/E2_numbers_d.json (about 20 seconds)

Measured in Webots: E2/E2_exercise_measured_again.py. Numbers of the animations: E2_numbers_a.json, _b, _c."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, itertools
import numpy as np

O = {}


# trust as a counter: one failure counts like five good rides
def tr(fail, n=30, w=5):
    g = b = 0
    o = [0.5]
    for k in range(1, n + 1):
        (b := b + 1) if k == fail else (g := g + 1)
        o.append((g + 1) / (g + w * b + 2))
    return o


O['trust'] = {'none': [round(100 * v, 1) for v in tr(None)], 'early': [round(100 * v, 1) for v in tr(2)], 'late': [round(100 * v, 1) for v in tr(20)]}
e = O['trust']['early']
l = O['trust']['late']
O['trust80'] = {
    'early': next(i for i, v in enumerate(e) if i > 2 and v >= 80),
    'none': next(i for i, v in enumerate(O['trust']['none']) if v >= 80),
    'after_late': l[20],
    'end': [e[-1], l[-1]],
}
r = [0.5 + 0.25 * i for i in range(31)]
O['snr'] = {'r': r, 'level': [round(60 - 20 * math.log10(x), 1) for x in r]}
O['snr_r'] = {
    'one': 10 ** ((60 - 55) / 20),
    'array': 10 ** ((60 - 55 + 10 * math.log10(8)) / 20),
    'gain': 10 * math.log10(8),
    'at': {x: round(60 - 20 * math.log10(x), 1) for x in (1, 2, 4, 8)},
}
O['ask'] = {'p': [0.5 + 0.05 * i for i in range(11)], 'guess': [round(60 * (1 - 0.5 - 0.05 * i), 1) for i in range(11)], 'cut': 1 - 5 / 60}
O['chain'] = 0.98 * 0.95 * 0.92 * 0.96 * 0.95
x = [4, 2, 5, 1, 4, 2, 4, 2, 5, 2]
O['sus'] = 2.5 * (sum(x[i] - 1 for i in range(0, 10, 2)) + sum(5 - x[i] for i in range(1, 10, 2)))
L = ['ABDC', 'BCAD', 'CDBA', 'DACB']
pairs = [a[i : i + 2] for a in L for i in range(3)]
assert len(set(pairs)) == 12 and all(sorted(c) == list('ABCD') for c in zip(*L))
O['latin'] = 'each condition once per place, each follows each other once'
O['twenty'] = 1 - 0.95**20
# check yourself
O['check'] = {
    '1 level at 4 m': 60 - 20 * math.log10(4),
    '2 discomfort': (1 - 0.4 / (0.8 * 1.3)) * (0.5 + 0.5),
    '3 wer': 2 / 6,
    '4 ask below': 1 - 4 / 40,
    '5 fan': 120 / 30 + 1,
    '6 wall': 2 * 2 / 0.002,
    '7 orders': len(list(itertools.permutations(range(3)))),
    '8 false alarms 14': 1 - 0.95**14,
}
O['point'] = 3 * math.tan(math.radians(8))
O['light'] = {'moon': 2 * 384400 / 299792.458, 'mars_min': 2 * 54.6e6 / 299792.458 / 60, 'mars_max': 2 * 401e6 / 299792.458 / 60}

# ════════════════ added for the new version of the lecture (December 2026)
from scipy import stats
from E2_people_models import one_meeting

deg = math.radians
r2 = lambda v, n=3: round(float(v), n)


def wilson(k, n, z=1.959964):
    p = k / n
    m = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [r2(100 * (m - h), 1), r2(100 * (m + h), 1)]


# E2.1: shares with their uncertainty
O['wilson'] = {'26 of 26': wilson(26, 26), '12 of 18': wilson(12, 18), '17 of 18': wilson(17, 18), '2 of 6': wilson(2, 6)}

# E2.2: discomfort function of the exercise, gap 40 cm in front of the person, room 80 cm (104 cm in front)
disc = lambda gap, ahead, v, ps=0.8: max(0, 1 - gap / (ps * (1.3 if ahead else 1.0))) * (0.5 + v)
O['disc'] = {f'{g} m {"front" if a else "back"} {v} m/s': r2(disc(g, a, v)) for g in (0.4, 0.8) for a in (1, 0) for v in (0.4, 0.8)}
O['disc_curve'] = {'gap': [r2(0.05 * i, 2) for i in range(25)], **{str(v): [r2(disc(0.05 * i, 1, v)) for i in range(25)] for v in (0.2, 0.8)}}
# a wrong direction of walking: error after t seconds at 1.4 m/s
O['heading'] = {f'{a} deg {t} s': r2(1.4 * t * 2 * math.sin(deg(a) / 2), 2) for a in (10, 20) for t in (1, 2, 4)}
# the person who meets three carts
O['meet'] = {k: {q: r2(v) for q, v in one_meeting(k).items() if q != 'log'} for k in ('straight', 'early', 'unsure')}


# the robot that never moves: free straight lanes for a cart, when every person may be anywhere in a growing circle
PEOPLE = [(3.1, 0.75, -1, 0.12), (4.3, -0.55, -1, -0.05), (5.6, 0.55, -1, -0.1), (6.6, -0.75, -1, 0.1), (7.6, 0.1, -1, 0)]


def free_lanes(T_, grow, v=0.9, half=1.45, n=41):
    ys = np.linspace(-half + 0.3, half - 0.3, n)
    ok = np.ones(n, bool)
    for t in np.arange(0.1, T_ + 0.01, 0.1):
        for px, py, d, vy in PEOPLE:
            ok &= np.hypot(px + d * 0.6 * t - v * t, py + vy * t - ys) > 0.25 + 0.28 + grow * t
    return int(ok.sum())


O['freeze'] = {
    'grow': 0.42,
    'lanes at 0.9 m/s': {f'{T:.1f}': free_lanes(T, 0.42) for T in np.arange(0.5, 3.01, 0.5)},
    'no growth': {f'{T:.1f}': free_lanes(T, 0.0) for T in (1.0, 2.0, 3.0)},
    'closed at': {v: next((r2(T, 1) for T in np.arange(0.1, 6, 0.1) if free_lanes(T, 0.42, v) == 0), None) for v in (0.0, 0.3, 0.6, 0.9)},
    # a cart that waits in the middle: when does the first circle reach it?
    'waiting in the middle': next(r2(T, 1) for T in np.arange(0.1, 6, 0.1) if any(math.hypot(px + d * 0.6 * T, py + vy * T) <= 0.53 + 0.42 * T for px, py, d, vy in PEOPLE)),
}


# E2.4: a pillar behind the door that the computer does not know. The person wants to pass 0.8 m beside it.
def door_and_pillar(al, seed, dt=0.05):
    """None: touched the door. Else True (touched the pillar) or False. Noise and steering as in the animation 'blend'"""
    r = np.random.default_rng(seed)
    x, y, th, bias = 0.0, r.uniform(-0.7, 0.7), 0.0, 0.0
    cl = lambda v, a, b: max(a, min(b, v))
    for k in range(400):
        bias += -bias * 0.8 * dt + r.normal() * 0.85 * math.sqrt(dt)
        tr = 0.35 * math.sin(2 * math.pi * 1.3 * k * dt + seed)
        px, py = (3.0, 0.0) if x < 2.75 else (max(4.7, x + 0.25), 0.8)
        gx = 3.0 if x < 2.75 else 5.6
        person = cl(1.4 * (math.atan2(py - y, max(px - x, 0.25)) - th) + 1.05 * bias + tr, -2, 2)
        computer = cl(3.0 * (math.atan2(-y, max(gx - x, 0.25)) - th), -2, 2)
        th += ((1 - al) * person + al * computer) * dt
        x, y = x + 0.6 * dt * math.cos(th), y + 0.6 * dt * math.sin(th)
        if abs(x - 3.0) < 0.28 and abs(y) > 0.45 - 0.30:
            return None
        if math.hypot(x - 4.7, y) < 0.30 + 0.15:
            return True
        if x > 5.6 or abs(y) > 1.9:
            break
    return False


O['pillar'] = {}
for al in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
    q = [door_and_pillar(al, s) for s in range(400)]
    through = [v for v in q if v is not None]
    O['pillar'][al] = {'through the door': len(through), 'of these touched the pillar %': r2(100 * np.mean(through), 0)}

# E2.G4: how much of the evasion does the cart expect from the other one?
need = 0.95
O['share'] = {'need': need, 'touch': 0.53, 'rows': [[c, r, r2((1 - c) * need, 2), r2((1 - c + r) * need, 2), r2((1 - c + r) * need - 0.53, 3)] for c in (0, 0.5, 1.0) for r in (0, 0.5, 1.0)]}
# a door, two who want to go through. Values: (cart, person)
GG, GW, WG, WW = -5, 0, -1, -2
p = (WW - GW) / (GG - GW - WG + WW)  # both mix so that the other one does not care
O['door'] = {'p_go': r2(p), 'both go': r2(p * p), 'both wait': r2((1 - p) ** 2), 'one goes': r2(2 * p * (1 - p)), 'value': r2(p * GG + (1 - p) * GW), 'three rounds': r2(1 - (1 - 2 * p * (1 - p)) ** 3)}

# E2.3: beamforming, hearing, asking
O['snr_plain'] = {'60 dB voice, 55 dB noise, 1 m': 5, '2 m': r2(60 - 20 * math.log10(2) - 55, 1), '4 m': r2(60 - 20 * math.log10(4) - 55, 1), 'five more at 40 dB': r2(10 ** ((60 - 45) / 20), 1)}
f, w = [0.0, 0.036, 0.471, 0.422, 0.066, 0.005, 0.0], [0.31, 0.017, 0.31, 0.017, 0.017, 0.31, 0.017]

# E2.G8: conformal prediction with 19 calibration questions, 90 % wanted
rng = np.random.default_rng(3)
n = 19
k = math.ceil((n + 1) * 0.9)
scores = np.sort(np.round(rng.beta(1.3, 3.2, n), 2))
O['conformal'] = {'n': n, 'k': k, 'scores': scores.tolist(), 'q': float(scores[k - 1]), 'coverage one set 5 to 95 %': [r2(100 * v, 1) for v in stats.beta.ppf([0.05, 0.95], k, n + 1 - k)], 'n=200': [r2(100 * v, 1) for v in stats.beta.ppf([0.05, 0.95], math.ceil(201 * 0.9), 201 - math.ceil(201 * 0.9))]}

# E2.G9: which door? The stick points 20 degrees to the left. Door A 35 degrees left, door B 5 degrees right, door C 60 degrees right
G_ = {'A': 35, 'B': -5, 'C': -60}
beta = 6
like = {g: math.exp(beta * math.cos(deg(20 - a))) for g, a in G_.items()}


def post(m):
    z = {g: l**m for g, l in like.items()}
    return {g: r2(v / sum(z.values()), 4) for g, v in z.items()}


O['doors'] = {'beta': beta, 'like': {g: r2(v, 1) for g, v in like.items()}, 'after 1': post(1), 'after 2': post(2), 'after 3': post(3), 'after 5': post(5)}
# two cups 12 degrees left and right of straight ahead, both equally likely
O['cups'] = {'forward': r2(math.cos(deg(12))), 'sideways': r2(math.sin(deg(12)))}


# E2.G10: one helper: N robots, each works 80 s and then needs 20 s of help (times exponential, exact formula)
def helper(N, alone=80, help_=20):
    rho = help_ / alone
    w = [math.factorial(N) / math.factorial(N - i) * rho**i for i in range(N + 1)]
    busy = 1 - w[0] / sum(w)
    return {'busy': r2(100 * busy, 2), 'working': r2(busy / rho, 2)}


O['helper'] = {N: helper(N) for N in (1, 2, 3, 4, 5, 6, 8, 10, 12)}
O['helper_most'] = 80 / 20

# E2.G11: largest stiffness of a virtual wall, damping of the device 1 N s/m
O['wall'] = {f'{T} ms': 2 * 1 / (T / 1000) for T in (1, 2, 10)}
# another system: the force comes back late by D seconds. Handle m = 0.12 kg, damping b = 1 N s/m,
# always connected to a spring that pushes and pulls (or pressed into a wall all the time). First solution: 0 < w D < pi/2.
# m x'' + b x' + K x(t - D) = 0 swings for ever at K = b w / sin(w D) with tan(w D) = b / (m w)
from scipy.optimize import brentq

O['late force'] = {}
for D_ in (0.05, 0.1, 0.3):
    w_ = brentq(lambda w: math.tan(w * D_) - 1 / (0.12 * w), 1e-6, math.pi / 2 / D_ - 1e-9)
    O['late force'][D_] = r2(w_ / math.sin(w_ * D_), 1)

# E2.6: twelve people, two versions (invented answers of the coin test)
C = json.load(open(ROOT + '/E2/E2_numbers_c.json'))['perm']
a, b = np.array(C['A']), np.array(C['B'])
d = a - b
m, sd = d.mean(), d.std(ddof=1)
half = stats.t.ppf(0.975, 11) * sd / math.sqrt(12)
signs = np.array(list(itertools.product((1, -1), repeat=12)))
means = (signs * d).mean(1)
O['twelve'] = {
    'A': a.tolist(), 'B': b.tolist(), 'd': d.tolist(), 'mean': r2(m, 2), 'sd': r2(sd, 2), 'interval': [r2(m - half, 2), r2(m + half, 2)], 'dz': r2(m / sd, 2),
    'better': int((d > 0).sum()), 'same': int((d == 0).sum()), 'worse': int((d < 0).sum()),
    'p all signs': r2(np.mean(np.abs(means) >= abs(m) - 1e-9), 4), 'signs': len(signs), 'as large': int((np.abs(means) >= abs(m) - 1e-9).sum()),
    'p sign test': r2(stats.binomtest(int((d > 0).sum()), int((d != 0).sum())).pvalue, 4),
    'p t': r2(stats.ttest_rel(a, b).pvalue, 4), 'p wilcoxon': r2(stats.wilcoxon(a, b).pvalue, 4),
}

# the strict version for a plan with six people per order: only the 924 ways with six and six are possible.
# The result depends on who started with which arrow, so we try all 924 cases and give the range.
six = np.array([[1 if i in c else -1 for i in range(12)] for c in itertools.combinations(range(12), 6)])
ps = [np.mean(np.abs(six @ (o * d)) >= abs(d.sum())) for o in six]
O['twelve']['p six and six, smallest and largest'] = [r2(min(ps), 4), r2(max(ps), 4)]


def power_paired(n, dz, alpha=0.05):
    c = stats.t.ppf(1 - alpha / 2, n - 1)
    q = stats.nct(n - 1, dz * math.sqrt(n))
    return q.sf(c) + q.cdf(-c)


def power_groups(n, d_, alpha=0.05):
    c = stats.t.ppf(1 - alpha / 2, 2 * n - 2)
    q = stats.nct(2 * n - 2, d_ * math.sqrt(n / 2))
    return q.sf(c) + q.cdf(-c)


first = lambda f, d_: next(n for n in range(3, 2000) if f(n, d_) >= 0.8)
O['people'] = {
    'within': {x: first(power_paired, x) for x in (0.2, 0.5, 0.8)},
    'between per group': {x: first(power_groups, x) for x in (0.2, 0.5, 0.8)},
    'power of 12': {x: r2(100 * power_paired(12, x), 1) for x in (0.2, 0.5, 0.8)},
    'power at': {n: r2(100 * power_paired(n, 0.5), 1) for n in (12, 34, 64)},
    'power of 10': {x: r2(100 * power_paired(10, x), 1) for x in (0.2, 0.5, 0.8)},
    'curve n': list(range(4, 65, 4)),
    'curve': {x: [r2(100 * power_paired(q, x), 1) for q in range(4, 65, 4)] for x in (0.2, 0.5, 0.8)},
}
# looking again after every person from 5 to 30, no real difference
rng = np.random.default_rng(1)
Z = rng.normal(size=(20000, 30))
hit = np.zeros(20000, bool)
for q in range(5, 31):
    x_ = Z[:, :q]
    hit |= np.abs(x_.mean(1) / (x_.std(1, ddof=1) / math.sqrt(q))) > stats.t.ppf(0.975, q - 1)
O['peeking'] = r2(100 * hit.mean(), 0)
O['many'] = {q: r2(100 * (1 - 0.95**q), 0) for q in (1, 5, 10, 20)}

# E2.G1: the bell of the animation, widths in metres for a walking speed v (front, side, back)
O['bell'] = {str(v): {'front': r2((0.9 + v) / math.sqrt(3.2), 2), 'side': r2(0.65 / math.sqrt(3.2), 2), 'back': r2(0.5 / math.sqrt(3.2), 2)} for v in (0, 0.7, 1.4)}
xs = [r2(0.1 * i, 1) for i in range(31)]
O['bell_curve'] = {'x': xs, 'behind': [r2(math.exp(-1.6 * (x / 0.5) ** 2)) for x in xs], **{str(v): [r2(math.exp(-1.6 * (x / (0.9 + v)) ** 2)) for x in xs] for v in (0, 0.7, 1.4)}}

# E2.G2: the computed observer of the animation (two shelves, spread s = 0.22 m)
GOAL = np.array([[-0.95, 4.2], [0.95, 4.2]])


def way(a, n=121):
    """n points at equal distances along the way"""
    t = np.linspace(0, 1, 4001)
    e = GOAL[1] / np.linalg.norm(GOAL[1])
    p = GOAL[1] * t[:, None] + np.array([e[1], -e[0]]) * (a * np.sin(math.pi * t) * (1 - t) ** 0.7)[:, None]
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    return np.stack([np.interp(np.linspace(0, L[-1], n), L, p[:, k]) for k in (0, 1)], 1)


def observer(path, s=0.22):
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    extra = np.array([L + np.linalg.norm(path - g, axis=1) - np.linalg.norm(g) for g in GOAL])  # detour for shelf A and B
    e_ = np.exp(-(extra - extra.min(0)) / s)
    return e_[1] / e_.sum(0), extra


O['observer'] = {'part': [r2(i / 40, 3) for i in range(41)]}
BEND = json.load(open(ROOT + '/E2/E2_numbers_a.json'))['legible']['a']  # the best of 65 bends, found by the script of the animation
for name, a in (('shortest', 0.0), ('readable', BEND)):
    P_, ex = observer(way(a))
    O['observer'][name] = [r2(100 * v, 1) for v in P_[::3]]
    O['observer'][name + ' 90 % after'] = r2(100 * np.argmax(P_ > 0.9) / 120, 0)
    O['observer'][name + ' at 30 %'] = {'detour A': r2(ex[0][36], 3), 'detour B': r2(ex[1][36], 3), 'P': r2(P_[36])}

# E2.G13: 90 % interval for the test "smaller than 0.5 points"
h90 = stats.t.ppf(0.95, 11) * sd / math.sqrt(12)
O['twelve']['interval 90'] = [r2(m - h90, 2), r2(m + h90, 2)]
O['correlation'] = {r_: r2(0.5 / math.sqrt(2 * (1 - r_)), 2) for r_ in (0, 0.5, 0.8)}  # d = 0.5 between -> d_z within
O['turkish'] = {'letters': len('kitaplarımızdan'), 'share': r2(100 / len('kitaplarımızdan'), 1)}
json.dump(O, open((ROOT + '/E2/E2_numbers_d.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in O.items() if k not in ('trust', 'snr', 'disc_curve', 'bell_curve', 'observer')}))
