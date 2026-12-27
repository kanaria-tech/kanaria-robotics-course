"""All calculated numbers of deck and chapter E4.

    .venv/bin/python E4/E4_numbers.py            prints everything, writes E4/E4_chart_data.json (values of the charts)

Measured values of the exercise: E4/E4_webots_experiments.py -> E4_webots_results.txt and .json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, json, math, itertools, sys

J = {}
rng = np.random.default_rng(4)
# 1 spiral
T = np.arange(0, 17.01, 0.25)
walk = lambda t: 10 / (1 - 0.35 - 4 * t / 104)
roll = lambda t: 17 / (1 - 0.08 - 0.235 * t / 104)
J['sp'] = dict(
    t=[float(x) for x in T], walk=[round(float(min(walk(t), 400)), 2) if walk(t) > 0 else 400 for t in T], roll=[round(float(roll(t)), 2) for t in T]
)
print('spiral', {h: round(walk(h), 1) for h in (2, 4, 8, 12, 16)}, {h: round(roll(h), 1) for h in (2, 8, 16)}, 'wall', 0.65 * 104 / 4)
m = 10
r = []
for i in range(9):
    r.append(round(m, 1))
    m = 10 + 0.35 * m + 4 * 8 / 104 * m
print('rounds 8 h', r)
# 2 margin: parts of the courier
parts = [6.0, 2.4, 2.2, 0.2, 0.2, 0.3, 1.2, 3.8, 2.0, 0.3]
N = 40000
f = np.exp(rng.normal(math.log(1.08), 0.16, (N, len(parts))))
forg = rng.gamma(2, 0.45, N)
tot = (np.array(parts) * f).sum(1) + forg
print(
    'mass est',
    sum(parts),
    'median',
    np.median(tot),
    'p>18.6',
    (tot > 18.6).mean(),
    'p95',
    np.quantile(tot, 0.95),
    {k: round(100 * (tot > 18.6 * (1 + k)).mean(), 1) for k in (0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3)},
)
# bars of 0.4 kg from 16.2 kg on: the estimate (18.6) and the estimate + 30% (24.2) are edges of bars, and 18, 20, 22 ... are centres
h, e = np.histogram(tot, 16.2 + 0.4 * np.arange(28))
mid = [round(float(a) + 0.2, 1) for a in e[:-1]]
J['mc'] = dict(x=[f'{a:.0f}' if a % 2 == 0 else '' for a in mid], y=[round(100 * x / N, 2) for x in h], e=[round(float(a), 1) for a in e[:-1]], mid=mid)
print('histogram: labels', [a for a in mid if a % 2 == 0], 'highest bar %', max(J['mc']['y']), 'sum %', sum(J['mc']['y']))
# 3 computer load: 50 ms cycle, six tasks, each lognormal
base = np.array([4, 9, 12, 18, 2, 1.0])
base /= base.sum()
L = []
for load in (0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95):
    s = 0.42
    q = np.exp(rng.normal(-s * s / 2, s, (200000, 6))) * base * load
    late = (q.sum(1) > 1).mean()
    L.append(round(100 * late, 3))
print('late', L)
J['load'] = dict(x=['50', '55', '60', '65', '70', '75', '80', '85', '90', '95'], y=L)
# 4 bathtub, per month, percent of the running motors that fail
t = np.arange(1, 61.0)
wb = lambda t, k, l: k / l * (t / l) ** (k - 1)
early = 0.030 * np.exp(-t / 2.2)
rnd = np.full_like(t, 0.004)
wear = wb(t, 6, 75)
J['bath'] = dict(
    t=[float(x) for x in t],
    early=[round(100 * x, 3) for x in early],
    rnd=[round(100 * x, 3) for x in rnd],
    wear=[round(100 * x, 3) for x in wear],
    tot=[round(100 * x, 3) for x in early + rnd + wear],
)
print('bath', J['bath']['tot'][0], J['bath']['tot'][19], J['bath']['tot'][-1])
# 5 MTBF 60,000 h, service life 15,000 h
print('R', {h: round(math.exp(-h / 60000), 3) for h in (4000, 15000, 60000)}, 'fleet failures/yr', 10 * 4000 / 60000)
# 6 maintenance of caster wheels: Weibull k=5, scale 1000 h; breakdown 300, planned 60
k, lam = 5, 1000.0
tt = np.linspace(0, 4000, 40001)
S = np.exp(-((tt / lam) ** k))
cum = np.cumsum(S) * (tt[1] - tt[0])
cost = lambda T: (60 * S[int(T * 10)] + 300 * (1 - S[int(T * 10)])) / cum[int(T * 10)] * 1000
X = list(range(200, 1501, 50))
Y = [round(float(cost(x)), 1) for x in X]
b = min(range(len(X)), key=lambda i: Y[i])
fine = np.arange(200, 1500.1, 0.1)
fc = [cost(x) for x in fine]
print('maintenance, fine steps: best age', fine[int(np.argmin(fc))], 'cost', min(fc), ' at 500, 600, 650:', cost(500), cost(600), cost(650))
print('maint', dict(zip(X, Y)), 'best', X[b], Y[b], 'run to failure', 300 / (lam * math.gamma(1.2)) * 1000, 'break at best', 1 - math.exp(-((X[b] / lam) ** k)))
J['mnt'] = dict(x=X, y=Y)
life = lam * rng.weibull(k, 200000)
warn = life * np.clip(rng.normal(0.88, 0.06, 200000), 0.5, 1.05)
br = warn >= life
c = np.where(br, 300, 60)
t_ = np.minimum(warn, life)
print('condition', c.sum() / t_.sum() * 1000, 'broken', br.mean(), '; a perfect warning at 88% of the mean life would give', 60 * 1000 / (0.88 * lam * math.gamma(1.2)))
# 7 availability: same faults, 30 days, 10 h of work per day
mt = 60
ev = []
r7 = np.random.default_rng(11)
x = 0
while x < 300:
    x += r7.exponential(mt)
    ev.append(x)
print('faults', [round(e) for e in ev], 'A', 60 / 68, 60 / 60.5)
J['av'] = ev[:-1]
# 8 rpn
P = [a * b * c for a in range(1, 11) for b in range(1, 11) for c in range(1, 11)]
print('rpn', len(P), len(set(P)), sorted(set(P))[-8:], 'same 60:', sum(p == 60 for p in P))
J['rpn'] = sorted(set(P))
# 9 fault tree
A = 0.02
Bq = 0.05
Cq = 0.10
print('tree: box not closed', A, 'slow and warm', Bq * Cq, 'total', 1 - (1 - A) * (1 - Bq * Cq), 1000 * (1 - (1 - A) * (1 - Bq * Cq)))
# 10 buy or build
print('break-even', 36000 / (900 - 260))
n = np.arange(0, 121, 10)
J['bb'] = dict(n=[int(x) for x in n], buy=[int(900 * x / 1000 * 1000) for x in n], build=[int(36000 + 260 * x) for x in n])
# 11 roll out: bug shows on a robot-day with probability p
for p in (0.05, 0.2, 0.5):
    print('rollout p', p, {(r, d): round(1 - (1 - p) ** (r * d), 2) for r, d in ((1, 1), (1, 3), (3, 3), (10, 1))})
# 12 pairs
print('pairs', 12 * 11 // 2, 'max new', 11, 'halving', math.log2(16), math.log2(1024), math.ceil(math.log2(100)))
# 13 recorder
print(
    'camera MB/s',
    640 * 480 * 3 * 30 / 1e6,
    '8 h GB',
    640 * 480 * 3 * 30 * 8 * 3600 / 1e9,
    'events 200 B/s MB',
    200 * 8 * 3600 / 1e6,
    '40 s of video GB',
    640 * 480 * 3 * 30 * 40 / 1e9,
)
# ───────────────────────────── numbers of the rework (December 2026)
print('\n=== BUDGETS from budget.py of the exercise')
sys.path.insert(0, ROOT + '/webots_exercises/E4_one_small_wish/controllers/courier')
import budget as B

STATES = [
    ('today', 'medium', 'small', 'small board', 'simple'),
    ('wish', 'medium', 'small', 'small board', 'excellent'),
    ('desktop PC', 'medium', 'small', 'desktop PC', 'excellent'),
    ('extra, strong', 'extra', 'strong', 'desktop PC', 'excellent'),
    ('robot computer', 'medium', 'small', 'robot computer', 'excellent'),
    ('compressed', 'medium', 'small', 'robot computer', 'compressed'),
]
for n, *q in STATES:
    b = B.budget(1.2, *q)
    print(f'{n:15}', [round(100 * u / a) for _, u, a, _ in B.check(b)], 'broken', sum(u > a for _, u, a, _ in B.check(b)),
          f"react {b['react']:.3f} stop {b['stop']:.2f} need {b['need']:.0f} of {b['have']:.0f} mass {b['mass']:.1f} push {b['climb']:.1f} price {b['price']}")
for see, step in ((2.0, 0.1), (4.0, 0.1), (2.0, 0.001), (4.0, 0.001)):  # the result depends on the steps of the speed
    ok = {}
    for v in np.arange(0.8, 1.6001, step):
        for q in itertools.product(B.BATTERIES, B.MOTORS, B.COMPUTERS, B.NETWORKS):
            b = B.budget(float(v), *q)
            if b['sees'] >= see and all(u <= a + 1e-9 for _, u, a, _ in B.check(b)):
                ok.setdefault(q, []).append(round(float(v), 3))
    ok = {q: (min(v), max(v)) for q, v in ok.items()}
    print('see from', see, 'speeds in steps of', step, 'of', len(B.BATTERIES) * len(B.MOTORS) * len(B.COMPUTERS) * len(B.NETWORKS), 'combinations fit:', len(ok), sorted(ok.items()) if see > 3 else '')
print('excellent eyes, robot computer, 1.08 m/s:', [(n, round(100 * u / a, 1)) for n, u, a, _ in B.check(B.budget(1.08, 'medium', 'small', 'robot computer', 'excellent'))])
T0 = ('medium', 'small', 'small board', 'simple')
b = B.budget(1.2, *T0)
print('way: reaction', 1.2 * b['react'], 'braking', 1.2**2 / 2, 'sum', b['stop'])
full = b['mass'] + B.BOX
push = lambda m: m * 9.81 * (math.sin(math.radians(5)) + 0.02)
drive = lambda m, v=1.2: 0.02 * m * 9.81 * v / 0.5
print('motors while driving W', drive(full), 'electronics W', 20, 'average', 20 + drive(full) / 2, 'Wh in 8 h', 8 * (20 + drive(full) / 2))
print('A 10 kg box: mass', full + 5, 'push', push(full + 5), push(full + 5) / 28, 'Wh', 8 * (20 + drive(full + 5) / 2), 8 * (20 + drive(full + 5) / 2) / 384)
r2 = 0.033 + 4 * 0.080 + 0.070
print('B camera (0.2 kg, 160 euros, 2 W): react', r2, 'stop', 1.2 * r2 + 0.72, (1.2 * r2 + 0.72) / 1.4, 'Wh', 8 * (22 + drive(full + 0.2) / 2), 8 * (22 + drive(full + 0.2) / 2) / 384, 'mass', (b['mass'] + 0.2) / 30, 'push', push(full + 0.2) / 28, 'price', b['price'] + 160, (b['price'] + 160) / 3000)
print('C twice as fast: trip', 30 / 2.4 + 2 * 2.4 + 5, 'stop', 2.4 * b['react'], 2.4**2 / 2, 2.4 * b['react'] + 2.88, (2.4 * b['react'] + 2.88) / 1.4, 'Wh', 8 * (20 + drive(full, 2.4) / 2), 8 * (20 + drive(full, 2.4) / 2) / 384)
print('D steel cover: mass', b['mass'] + 6, (b['mass'] + 6) / 30, 'push', push(full + 6), push(full + 6) / 28, 'Wh', 8 * (20 + drive(full + 6) / 2), 8 * (20 + drive(full + 6) / 2) / 384)
pc = 24.3 + 5  # the robot with the desktop PC, with its box
print('desktop PC on the ramp: hold', pc * 9.81 * math.sin(math.radians(5)), 'N, rolling', 0.02 * pc * 9.81, 'N, drive up', push(pc), 'N, the motors give 28; largest mass that can drive up:', 28 / push(1.0), 'kg')
print('robot of today: 28 N -', push(full), 'N leave', (28 - push(full)) / full, 'm/s2 for speeding up on the ramp')
print('late network: brake if the newest answer belongs to a picture older than 0.4 s: way', 1.2 * (0.4 + 0.07) + 0.72, 'm; oldest picture in normal work (0.11 s for one picture)', 0.033 + 2 * 0.11, 's')
hr = 4 * math.tan(math.radians(5))  # the ramp of the exercise: 4 m long, 5 degrees, up and down again
work = [0.02 * full * 9.81 * (30 - 4), full * 9.81 * hr, 2 * full * 1.2**2 / 2]  # rolling (not on the way down), climbing, two starts
print('energy of the simulated trip by hand: ramp height', round(hr, 2), 'm, rolling, climbing, two starts', [round(w) for w in work], 'J; for 8 hours', 8 * (20 + 0.5 * sum(work) / 0.5 / 31.5), 'Wh, measured 219')

print('\n=== MARGIN by formula, compared with the simulation')
mu, sg = math.exp(math.log(1.08) + 0.16**2 / 2), 0
var = sum((p * mu) ** 2 * (math.exp(0.16**2) - 1) for p in parts) + 2 * 0.45**2
mean = sum(parts) * mu + 0.9
print('mean', mean, 'spread', math.sqrt(var), 'simulated', tot.mean(), tot.std())
print('margin 30% of the estimate', 18.6 * 1.3, 'as part of the limit: (30-18.6)/30 =', (30 - 18.6) / 30, ' (30-18.6)/18.6 =', (30 - 18.6) / 18.6)
print('NASA style margin of 30%: usage may be 70% of what is available')

print('near the wall, 16 h: 4.00, 3.96, 3.80 W/kg give', [round(10 / (0.65 - w_ * 16 / 104), 1) for w_ in (4.0, 3.96, 3.8)], 'kg')
print('\n=== SPIRAL growth factor 1/(1-a-bT)')
for h_ in (2, 4, 8, 12, 16):
    g = 1 / (0.65 - 4 * h_ / 104)
    print(h_, 'h: factor', round(g, 2), 'mass', round(10 * g, 1), '100 g more electronics ->', round(100 * g), 'g; loop gain', round(0.35 + 4 * h_ / 104, 3))

print('\n=== LOAD: percentiles of one round, 50 ms cycle')
for load in (0.6, 0.8):
    s_ = 0.42
    q = (np.exp(np.random.default_rng(5).normal(-s_ * s_ / 2, s_, (400000, 6))) * base * load).sum(1) * 50
    print(load, 'mean ms', q.mean(), 'median', np.median(q), '99%', np.quantile(q, 0.99), 'late', (q > 50).mean())

print('\n=== VOLTAGE DIP, corrected: battery current of a chopped motor = duty x motor current')


def dip(Rs, ramp, C=0.0, N=6000, dt=1e-4, U0=25.0, I0=1.5, Rm=0.6, tm=0.11):
    e, out = 0.0, []
    for i in range(N):
        t = i * dt - 0.06
        d = 0 if t < 0 else (min(1, t / ramp) if ramp else 1)
        Im = max(0.0, (d * (U0 - Rs * I0) - e) / (Rm + d * d * Rs))
        U = U0 - Rs * (d * Im + I0)
        e += (d * U - e) * dt / tm  # speed of the motor, without load
        out.append((t, U, d * Im + I0, Im))
    return np.array(out)


for n, q in {'thin, at once': (0.25, 0), 'thin, soft': (0.25, 0.30), 'thick, at once': (0.08, 0), 'thick, soft': (0.08, 0.30)}.items():
    D_ = dip(*q)
    print(f'{n:15} lowest {D_[:, 1].min():.1f} V, largest battery current {D_[:, 2].max():.1f} A, below 19 V for {(D_[:, 1] < 19).sum() * 0.1:.0f} ms')
print('steady at full speed: no load, U =', 25 - 0.25 * 1.5)

print('\n=== CABLES: copper 0.0175 ohm mm2/m, 1 m there and back')
for A_ in (0.5, 0.75, 1.5, 2.5):
    r_ = 0.0175 * 2 / A_
    print(A_, 'mm2:', round(1000 * r_, 1), 'mohm;', {i_: (round(r_ * i_, 2), round(r_ * i_ * i_, 2)) for i_ in (1.2, 2.8, 10, 20)}, '(V, W)')
# Currents of the electrical drawing E4_G2_drawing.png, wire by wire. Courier of experiment 5: small motors, robot computer. All powers are measured at the battery.
climb = 28 * 1.2 / 0.5  # the motors with their full push (28 N) at 1.2 m/s, half of the energy is lost
BRANCH = {'motor branch (F1): motors at full push + motor board and small things': climb + 4,
          'computer branch (F2): robot computer + camera on its USB cable': 25 + 2,
          'sensor branch (F3): laser scanner + router': 3 + 3}
for n, w_ in BRANCH.items():
    print(f'{n}: {w_:.1f} W, at 20 V {w_ / 20:.2f} A, at 25 V {w_ / 25:.2f} A')
print(f'common wire (F0): {sum(BRANCH.values()):.1f} W, at 20 V {sum(BRANCH.values()) / 20:.2f} A; at rest (25 + 12) W at 25 V {37 / 25:.2f} A')
assert abs(sum(BRANCH.values()) - (climb + 25 + 12)) < 1e-9  # the same sum as in the power budget
one = 0.0175 / 1.5
print('shared return: 1 m of 1.5 mm2, one way', 1000 * one, 'mohm; 10 A lift the ground by', 10 * one, 'V; sensor with 1 V per metre: error cm', 100 * 10 * one)

print('\n=== INDUCTION: loop beside a motor cable')
mu0 = 4e-7 * math.pi
M_ = lambda L, d, w: mu0 * L / (2 * math.pi) * math.log((d + w) / d)
for d_ in (0.02, 0.10, 0.20):
    print(f'50 cm side by side, wires 1 cm apart, distance {100*d_:.0f} cm: M = {1e9*M_(0.5, d_, 0.01):.1f} nH, 5 A in 100 ns -> {M_(0.5, d_, 0.01)*5/100e-9:.2f} V;  one loop of 1 cm left over in a twisted pair: {1000*M_(0.01, d_, 0.01)*5/100e-9:.0f} mV')

print('\n=== FAULTS THAT COME AND GO')
for p_ in (0.5, 0.2, 0.1, 0.05):
    print('fault in', p_, 'of the runs: good runs until 95% sure', math.ceil(math.log(0.05) / math.log(1 - p_)), ' after 5 good runs still possible with', round((1 - p_) ** 5, 2))
for k_ in (1, 5, 10, 14, 23):
    print('bisect, 7 tests, fault in 1 of 5 runs,', k_, 'runs for each test: right in at least', round((1 - 0.8**k_) ** 7, 3))
for r_ in (5, 6, 7, 8):
    pass

print('\n=== HARD DISKS (Backblaze, Q3 2026)')
for n, dd, f_ in (('quarter', 32898129, 1170), ('lifetime', 590921183, 22766)):
    afr = f_ / (dd / 365)
    print(n, 'failures per disk and year', afr, 'MTBF h', dd * 24 / f_, 'years', dd * 24 / f_ / 8766)
print('of 1,000 disks in a year', 1000 * 1170 / (32898129 / 365), 'chance to see at least one failure among 100 disks', 1 - math.exp(-1.3))

print('\n=== MTBF')
R_ = lambda t_, m_: math.exp(-t_ / m_)
print('60,000 h = years of 8,766 h', 60000 / 8766, ' R', {h_: R_(h_, 60000) for h_ in (4000, 15000, 60000)})
lam10 = 10 * 4000 / 60000
print('ten couriers, one year: expected', lam10, 'none', math.exp(-lam10), 'two or more', 1 - math.exp(-lam10) * (1 + lam10))
print('60 scanners x 1,000 h =', 60 * 1000 / 60000, 'failure')
wear = lambda t_: math.exp(-((t_ / 17000.0) ** 12))  # own example for a scanner with a service life of about 15,000 h
ts = np.arange(0, 24001, 1000)
J['surv'] = dict(x=[int(v) // 1000 for v in ts], luck=[round(100 * R_(v, 60000), 1) for v in ts], both=[round(100 * R_(v, 60000) * wear(v), 1) for v in ts])
print('survival with wear', {int(v): round(100 * R_(v, 60000) * wear(v), 1) for v in (4000, 10000, 15000, 18000, 20000)})
print('chain of n parts with 99% each', {n_: round(100 * 0.99**n_, 1) for n_ in (1, 5, 10, 20, 50, 69)}, 'with 99.9%', {n_: round(100 * 0.999**n_, 1) for n_ in (10, 50)})
J['chain'] = dict(n=list(range(0, 51, 1)), a=[round(100 * 0.99**n_, 2) for n_ in range(51)], b=[round(100 * 0.999**n_, 2) for n_ in range(51)])
CH = {'motors with gears (4)': 4 / 40000, 'plugs and cables (40)': 40 / 2000000, 'computer': 1 / 50000, 'laser scanner': 1 / 60000, 'battery and charger': 1 / 50000, 'motor board': 1 / 80000}
L_ = sum(CH.values())
print('courier as a chain, example values: rate', {k_: round(1e6 * v_, 1) for k_, v_ in CH.items()}, 'per million hours; sum', round(1e6 * L_, 1), 'MTBF', 1 / L_, 'share of motors', CH['motors with gears (4)'] / L_, 'R(4,000 h)', R_(4000, 1 / L_))
print('pair, each fails with q, beta 0.1:')
for q_ in (0.1, 0.01, 0.001):
    both = 0.1 * q_ + (0.9 * q_) ** 2
    print('  q', q_, 'independent', q_ * q_, 'with common cause', both, 'times worse', both / q_**2)
print('pair with repair: 60,000 h, repair 24 h, independent MTBF', 60000**2 / (2 * 24), 'with beta 0.1 about', 60000 / 0.1, 'h')
from scipy.stats import chi2, beta as beta_d

for T_, r_ in ((1200, 4), (1200, 0)):
    lo = 2 * T_ / chi2.ppf(0.95, 2 * r_ + 2)
    hi = 2 * T_ / chi2.ppf(0.05, 2 * r_) if r_ else math.inf
    print('own fleet', T_, 'h,', r_, 'failures: MTBF', T_ / r_ if r_ else None, '90% interval', lo, hi)
from scipy.stats import poisson
for M_true in (100, 200, 300, 500, 1000):  # how often does the method catch the true value? Fixed time of 1,200 h
    n_ = np.arange(0, 200)
    lo_, hi_ = 2400 / chi2.ppf(0.95, 2 * n_ + 2), np.where(n_ > 0, 2400 / chi2.ppf(0.05, np.maximum(2 * n_, 1)), np.inf)
    print('true MTBF', M_true, 'h: share of intervals that contain it', round(float(poisson.pmf(n_, 1200 / M_true)[(lo_ <= M_true) & (M_true <= hi_)].sum()), 4))
print('availability', 60 / 68, 60 / 60.5, 'needed MTBF for 99.17% with 8 h', 8 * (60 / 60.5) / (1 - 60 / 60.5), 'for 99%', 8 * 0.99 / 0.01)

rate2 = L_ - CH['motors with gears (4)'] / 2
print('motors twice as good: sum', 1e6 * rate2, 'MTBF', 1 / rate2, '; laser twice as good: MTBF', 1 / (L_ - CH['laser scanner'] / 2))
print('spread if all errors pointed the same way', sum(parts) * mu * math.sqrt(math.exp(0.16**2) - 1))
print('\n=== REPLACEMENT BY AGE: with chance alone it never helps')
tt2 = np.linspace(0, 6000, 60001)
for shape, scale in ((5, 1000.0), (1, 918.17)):
    S2 = np.exp(-((tt2 / scale) ** shape))
    c2 = np.cumsum(S2) * 0.1
    J.setdefault('age', {})['wear' if shape == 5 else 'luck'] = [round((60 * S2[T_ * 10] + 300 * (1 - S2[T_ * 10])) / c2[T_ * 10] * 1000, 1) for T_ in range(200, 2001, 50)]
    print('shape', shape, {T_: round((60 * S2[T_ * 10] + 300 * (1 - S2[T_ * 10])) / c2[T_ * 10] * 1000) for T_ in (300, 550, 1000, 2000, 5000)}, 'never', round(300 / (scale * math.gamma(1 + 1 / shape)) * 1000))

print('\n=== FMEA products')
from collections import Counter

cn = Counter(P)
print('80:', cn[80], 'ways; 60:', cn[60], '; numbers that occur', len(cn), 'most frequent', cn.most_common(3), 'largest', sorted(cn)[-6:])
T5 = {'lid': (8, 4, 6), 'calibration': (5, 4, 7), 'battery': (6, 5, 3), 'stop circuit': (10, 2, 4), 'rubber': (5, 3, 5), 'plug': (4, 6, 3)}
print({k_: a_ * b_ * c_ for k_, (a_, b_, c_) in T5.items()}, 'lid after the switch', 8 * 4 * 1, 'smallest change 1x1x1->2x1x1 = 1, 10x10x9->10x10x10 =', 100)

print('\n=== FAULT TREE')
P_ = lambda a_, b_, c_, k_=0.0: 1 - (1 - a_) * (1 - k_) * (1 - b_ * c_)
print('top', P_(0.02, 0.05, 0.10), 'lid alone share', 0.02 / P_(0.02, 0.05, 0.10), 'lid halved', P_(0.01, 0.05, 0.10), 'ice halved', P_(0.02, 0.05, 0.05), 'stand halved', P_(0.02, 0.025, 0.10))
print('AND branch', 0.05 * 0.10, 'with a power cut in 1 of 100 trips', 1 - (1 - 0.01) * (1 - 0.005), 'whole tree', P_(0.02, 0.05, 0.10, 0.01))
print('one fault alone would be enough, with the power cut:', 0.01 + 0.99 * 0.05, 'and', 0.01 + 0.99 * 0.10, ', both are needed:', 0.01 + 0.99 * 0.05 * 0.10)
print('lid with alarm that fails 1 in 10', P_(0.002, 0.05, 0.10))
print('derivatives', 1 - 0.005, 0.98 * 0.10, 0.98 * 0.05)

print('\n=== ROLL OUT')
for p_ in (0.2, 0.05):
    print('fault on', p_, 'of the robot days: 1 robot 1 day', 1 - (1 - p_), '1x3', 1 - (1 - p_) ** 3, '1x3 + 3x3', 1 - (1 - p_) ** 12, '3x3', 1 - (1 - p_) ** 9)
print('if the cause hits all robots on the same day, three robots in three days are worth three days:', 1 - 0.95**3)
print('chain: 50 parts, one event in 1 of 100 weeks stops all of them:', 0.99, ', 50 independent parts:', 0.99**50)

print('\n=== TESTS')
low = lambda k_, n_, c_=0.95: beta_d.ppf(1 - c_, k_, n_ - k_ + 1)
print('all good, at least with 95%:', {n_: round(100 * low(n_, n_), 1) for n_ in (10, 20, 59, 100)}, ' 19 of 20:', low(19, 20), ' 5 of 5:', low(5, 5))
print('80% with 80% confidence:', {(n_ - f_, n_): round(100 * low(n_ - f_, n_, 0.80), 1) for n_, f_ in ((10, 0), (10, 1), (20, 1), (20, 2), (20, 3), (30, 3), (30, 4))})
print('fleet: helps per 100 trips, example 9 in 600', 100 * 9 / 600)

json.dump(J, open((ROOT + '/E4/E4_chart_data.json'), 'w'))
