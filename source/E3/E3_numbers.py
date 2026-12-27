"""All numbers of lecture E3 that are computed. Prints them and writes E3_chart_data.json (curves for the charts and pictures)
and E3_numbers.json (single values). Numbers of the exercise: E3_webots_experiments.py. Scenario maps: E3_scenario_test.py.

    .venv/bin/python E3/E3_numbers.py"""

import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np
from scipy import stats
from scipy.optimize import brentq, minimize_scalar

J, N = {}, {}


def say(name, value, digits=4):
    N[name] = value
    q = value if not isinstance(value, float) else round(value, digits)
    print(f'{name:46s} {q}')


print('--- E3.1 deaths at work with robots in the USA, 1992 to 2017 (Layne 2023): 41, of them')
say('stationary robots 83%', 0.83 * 41)
say('robot under its own power 78%', 0.78 * 41)

print('--- E3.1 stopping distance: cart of the exercise, 0.25 s, 1 m/s2')
v = np.linspace(0, 2, 41)
J['stop'] = dict(v=v.round(3).tolist(), re=(v * 0.25).round(4).tolist(), tot=(v * 0.25 + v * v / 2).round(4).tolist())
stop = lambda v, T=0.25, a=1.0: v * T + v * v / 2 / a
for q in (0.5, 1.0, 1.5):
    say(f'stop at {q} m/s', stop(q), 3)
say('1.5 m/s, computer twice as fast', stop(1.5, 0.125), 3)
say('1.5 m/s, brakes twice as good', stop(1.5, 0.25, 2.0), 3)

print('--- E3.1 the person walks towards the cart with 1.6 m/s')
S = lambda v, T=0.25, a=1.0, K=1.6, C=0.15: stop(v, T, a) + K * (T + v / a) + C
for K in (1.6, 1.4):
    say(f'cart 1.5 m/s, person {K} m/s, distance', S(1.5, K=K), 3)
say('cart 1.5 m/s, person stands, distance', S(1.5, K=0), 3)
say('way of the person while the cart stops', 1.6 * 1.75, 3)


def contact(g0, T=0.25, a=1.0, K=1.6, V=1.5, dt=1e-4):
    """speed of the cart when it meets a person who walks towards it; braking is asked for at the gap g0"""
    g, vv, t = g0, V, 0.0
    while g > 0 and vv > 0:
        vv = V if t < T else max(0, V - a * (t - T))
        g -= (vv + K) * dt
        t += dt
    return vv


say('contact speed if braking starts at 1.65 m', contact(1.65), 2)
say('contact speed if braking starts at 4.45 m', contact(4.45), 2)
say('arm: 1.6 (0.1 + 0.3) + 0.3 + 0.2', 1.6 * 0.4 + 0.3 + 0.2, 3)

print('--- E3.1 contact: 5 kg of moving robot meet a hand (0.6 kg, 75 N/mm), with and without a soft cover of 10 N/mm')
mu = 1 / (1 / 5 + 1 / 0.6)
k1, k2 = 75e3, 1 / (1 / 75e3 + 1 / 10e3)
say('mass that counts (kg)', mu, 3)
say('stiffness with the cover (N/mm)', k2 / 1000, 2)
for q in (0.25, 0.5, 1.0):
    say(f'force at {q} m/s, hard (N)', q * math.sqrt(k1 * mu), 0)
    say(f'force at {q} m/s, with cover (N)', q * math.sqrt(k2 * mu), 0)
say('cover makes the force smaller by', math.sqrt(k1 / k2), 2)
say('cover is pressed together at 0.5 m/s (mm)', 0.5 * math.sqrt(k2 * mu) / 10e3 * 1000, 1)

print('--- E3.G3 stop categories: a robot axis that moves with 1 m/s (example)')
t = np.linspace(0, 2.5, 126)
c1 = np.clip(1 - np.maximum(0, t - 0.1) / 0.5, 0, 1)
c0 = np.clip(1 - np.maximum(0, t - 0.02) / 1.9, 0, 1)
J['cat'] = dict(t=t.round(3).tolist(), c0=c0.round(4).tolist(), c1=c1.round(4).tolist())
d = lambda c: float(np.trapezoid(c, t))
say('way, power off at once (friction only)', d(c0), 2)
say('way, motors brake', d(c1), 2)

print('--- E3.2 rule of three, 95%')
for n in (30, 300, 3000, 30000):
    say(f'{n} rides without a failure: up to (%)', 100 * (1 - 0.05 ** (1 / n)), 3)
print('--- E3.G7 upper limit with k failures in n tries (Poisson, 95%): factor / n')
for k in (0, 1, 2, 3, 5):
    say(f'k = {k}', stats.chi2.ppf(0.95, 2 * k + 2) / 2, 2)
for k in (0, 1, 3):
    say(f'exact, {k} failures in 300 tries (%)', 100 * stats.beta.ppf(0.95, k + 1, 300 - k), 2)
print('--- E3.2, E3.G7 miles')
hours = 100 * 25 * 24 * 365
for name, rate in (('2016: 1.09 deaths per 100 million miles', 1.09e-8), ('2026: 1.58 cars in deadly crashes', 1.58e-8)):
    m = -math.log(0.05) / rate
    say(name + ', million miles', m / 1e6, 1)
    say('   the same in million km', m * 1.609344 / 1e6, 0)
    say('   years for 100 cars, day and night, 25 mph', m / hours, 1)
say('one failure instead of none, million miles', stats.chi2.ppf(0.95, 4) / 2 / 1.58e-8 / 1e6, 0)

print('--- E3.2 Tempe: way to the place and way needed. Speeds from the table of the NTSB, 7 m/s2 is the limit of the system')
mph = 0.44704
T = [5.6, 5.2, 4.2, 3.9, 2.7, 2.6, 2.5, 1.5, 1.2, 0.2, 0.02, 0]
V = np.array([44.3, 44.6, 44.8, 44.8, 44.7, 44.6, 44.6, 43.8, 43.2, 40.5, 39, 39]) * mph
tt = np.linspace(0, 5.6, 113)
vv = np.interp(tt, T[::-1], V[::-1])
dist = np.concatenate([[0], np.cumsum((vv[1:] + vv[:-1]) / 2 * np.diff(tt))])
need = lambda v, a=7, r=0.5: v * r + v * v / 2 / a
J['tempe'] = dict(t=tt.round(3).tolist(), d=dist.round(2).tolist(), need=need(vv).round(2).tolist())
for q in (5.6, 2.6, 1.5, 1.2, 0.2):
    i = int(np.argmin(abs(tt - q)))
    print(f'   {q} s before: {vv[i]/mph:.1f} mph = {vv[i]*3.6:.0f} km/h, way left {dist[i]:.0f} m, needed {need(vv[i]):.0f} m (0.5 s and 7 m/s2)')
i = np.where(dist >= need(vv))[0]
say('stopping was possible until (s before)', float(tt[i[0]]), 1)
say('44.6 mph in km/h', 44.6 * 1.609344, 0)
say('39 mph in km/h', 39 * 1.609344, 0)

print('--- E3.2 five walls with a hole of 10% each')
say('all independent, 1 in', 1 / 0.1**5, 0)
say('two of them have the same hole, 1 in', 1 / 0.1**4, 0)

print('--- E3.3 good on average: 1,000 people, 950 walk (99.8% seen), 50 use a wheelchair (80% seen)')
say('seen on average (%)', (950 * 0.998 + 50 * 0.80) / 10, 1)
say('not seen, walking / wheelchair', [round(950 * 0.002, 1), round(50 * 0.2, 1)])

print('--- E3.5 a hidden fault: the stop circuit breaks once in 10 years on average (assumed). Share of the time without protection')
lam = 0.1
dead = lambda T: 1 - (1 - math.exp(-lam * T)) / (lam * T)
for name, T_ in (('never tested, 10 years', 10), ('once a year', 1), ('once a month', 1 / 12), ('every morning', 1 / 365)):
    say(name + ' (%)', 100 * dead(T_), 4)
    say('   hours per year', 8760 * dead(T_), 1)
J['hidden'] = {n: dead(q) for n, q in (('10y', 10), ('1y', 1), ('1m', 1 / 12), ('1d', 1 / 365))}

print('--- E3.5 two channels, each one broken 1% of the time')
p = 0.01
for b in (0, 0.02, 0.1, 1):
    say(f'both broken, common share {b:.0%}: 1 in', 1 / (((1 - b) * p) ** 2 + b * p), 0)

print('--- E3.G5 dangerous failures per hour (teaching calculation). Each channel: once in 30 years of operation')
lam = 1 / (30 * 8760)
say('one channel, per hour', lam, 9)
BAND = lambda x: 'e' if x < 1e-7 else 'd' if x < 1e-6 else 'c' if x < 3e-6 else 'b' if x < 1e-5 else 'a'
two = lambda b, T: (1 - b) ** 2 * lam**2 * T + b * lam  # the formula of the slide, for small lam T; both faults are found and repaired at each test
print('   band', BAND(lam))
J['two'] = {}
for b in (0, 0.02, 0.1):
    for name, T_ in (('one year', 8760), ('one day', 24)):
        x = two(b, T_)
        J['two'][f'{b}|{name}'] = x
        print(f'   two channels, common share {b:.0%}, test every {name}: {x:.2e} per hour, {lam/x:.0f} times rarer, band {BAND(x)}')
# check by simulation, with 3,000 times larger rates (otherwise nothing happens)
rng = np.random.default_rng(1)
L, T_, n = 1e-3, 20.0, 4_000_000
hit = (rng.exponential(1 / L, n) < T_) & (rng.exponential(1 / L, n) < T_)
print('   check of the formula by simulation: %.3e, formula %.3e' % (hit.mean() / T_, L**2 * T_))

print('--- E3.G4 chain: the failure rates of the parts add up (per hour, invented parts)')
parts = dict(scanner=2.0e-7, logic=0.5e-7, brake=3.0e-7)
total = sum(parts.values())
say('scanner + logic + brake', total, 9)
print('   band', BAND(total), '; once in', round(1 / total / 8760), 'years of operation')
worse = dict(parts, brake=3.8e-6)
print('   with a brake of one channel', sum(worse.values()), 'band', BAND(sum(worse.values())))

print('--- E3.6 decisions of a network, 50 per second')
for p in (0.99, 0.999, 0.99999):
    say(f'right {p}: wrong per hour', (1 - p) * 50 * 3600, 1)

print('--- E3.6 allowed speed v(d) = a (sqrt(T2 + 2 (d - m) / a) - T), at most 1.5 m/s, margin 0.15 m')
g = np.linspace(0, 4, 81)
al = lambda g, a, T=0.25, m=0.15: np.minimum(1.5, a * (np.sqrt(T * T + 2 * np.maximum(0, g - m) / a) - T))
J['allow'] = dict(g=g.round(3).tolist(), dry=al(g, 1.0).round(3).tolist(), wet=al(g, 0.5).round(3).tolist(), forgot=al(g, 1.0, 0).round(3).tolist())
down = lambda v: math.floor(v * 100) / 100  # a limit is always rounded down
say('1 m free: dry, 0.25 s, rounded down', down(float(al(1.0, 1.0))), 2)
say('1 m free: wet, 0.5 m/s2, rounded down', down(float(al(1.0, 0.5))), 2)
say('1 m free: reaction forgotten', float(al(1.0, 1.0, 0)), 2)
say('check: way needed at that speed', stop(float(al(1.0, 1.0))) + 0.15, 3)
say('full speed from, dry (m)', stop(1.5) + 0.15, 2)
say('full speed from, wet (m)', stop(1.5, a=0.5) + 0.15, 2)

print('--- E3.G1 the same rule when the person walks towards the cart with w')
def alw(g, w, a=1.0, T=0.25, m=0.15):
    q = T + w / a
    return np.clip(a * (np.sqrt(np.maximum(0, q * q + 2 * (g - m - w * T) / a)) - q), 0, 1.5)
J['allow']['walk'] = alw(g, 1.6).round(3).tolist()
J['allow']['walk14'] = alw(g, 1.4).round(3).tolist()
for q in (1.0, 2.0, 3.0, 4.45):
    say(f'free way {q} m, person 1.6 m/s: allowed speed, rounded down', down(float(alw(np.array(q), 1.6)) + 1e-9), 2)
say('free way at which the allowed speed becomes zero, 1.6 m/s', 0.15 + 1.6 * 0.25, 2)
v_ = float(alw(np.array(2.0), 1.6))
say('check at 2 m: ways together', stop(v_) + 1.6 * (0.25 + v_) + 0.15, 3)

print('--- E3.G7 from test results to a risk: how often does each kind of crossing happen? (invented example)')
KIND = dict(far=(0.950, 0.0), near_slow=(0.049, 0.02), near_fast=(0.001, 0.60))
say('contact share in the test, each kind equally often (%)', 100 * sum(q for _, q in KIND.values()) / 3, 1)
say('contact share in the building (%)', 100 * sum(p * q for p, q in KIND.values()), 2)
say('   part of the near and fast ones (%)', 100 * KIND['near_fast'][0] * KIND['near_fast'][1] / sum(p * q for p, q in KIND.values()), 0)

print('--- E3.6, E3.G9 how far is a situation from the nearest training example of the network? (m of place and free way)')
import E3_train_learned_driver as T_D
from scipy.spatial import cKDTree
X_, Y_ = T_D.demos([2.4, 4.5], 400, np.random.default_rng(1))
scale = np.array([4.5, 1, 2.0])
tree = cKDTree(X_ * scale)
# place and free way belong together as in the training: free way = door - 0.18 m - place. In the exercise the free way starts at the
# front of the cart, 0.30 m further on (0.48 m). There the doors are farther from the training data, and the places without a door are nearer.
far = lambda door, gap, start=0.18: tree.query(np.array([(door - start - gap) / 9 * 2 - 1, 1, gap / 2 - 1]) * scale)[0]
say('training examples', len(X_))
own = tree.query(X_ * scale, k=2)[0][:, 1]
say('99% of the examples have a neighbour within', float(np.quantile(own, 0.99)), 3)
for name, place in (('door 1', 2.4), ('door 2', 4.5), ('door 3', 6.6), ('no door, 2.95 m', 2.95), ('no door, 3.4 m', 3.4), ('no door, 8 m', 8.0)):
    for how, start in (('', 0.18), (', measured as in the exercise', 0.48)):
        q = np.array([far(place, g_, start) for g_ in np.arange(0.3, 3.01, 0.1) if place - start - g_ > 0])
        say(f'{name}{how}: typical distance, free way 0.3 to 3 m', float(np.median(q)), 3)
        say(f'{name}{how}: smallest and largest', [round(float(q.min()), 3), round(float(q.max()), 3)])
        say(f'{name}{how}: below a limit of 0.4 m', f'{int((q < 0.4).sum())} of {len(q)}')

print('--- E3.G8 safety filter in one dimension: h = gap - 0.3 m, rule dh/dt >= -alpha h, person comes with w')
vmax = lambda gap, w, alpha: alpha * (gap - 0.3) - w
for gap, w in ((2.0, 0.0), (2.0, 1.6), (1.0, 1.6), (0.6, 1.6)):
    say(f'gap {gap} m, person {w} m/s, alpha 1: speed at most', vmax(gap, w, 1.0), 2)
say('smallest gap at which standing still is allowed, 1.6 m/s, alpha 1', 0.3 + 1.6, 2)
J['cbf1d'] = dict(gap=np.linspace(0, 4, 41).round(2).tolist(), rest=vmax(np.linspace(0, 4, 41), 0, 1.0).round(3).tolist(), walk=vmax(np.linspace(0, 4, 41), 1.6, 1.0).round(3).tolist())

print('--- E3.5 braking tests of the invented evidence: 1.0 m/s, wet floor, brakes half as strong')
say('calculated way to stop at 1.0 m/s on the wet floor', stop(1.0, a=0.5), 3)
say('person with 1.6 m/s: must be seen from', stop(1.0, a=0.5) + 0.15 + 1.6 * (0.25 + 1.0 / 0.5), 3)

print('--- E3.3 camera and laser: data per second')
say('colour picture 640 x 480 x 3 x 15 (MB/s)', 640 * 480 * 3 * 15 / 1e6, 1)
say('17 joints x (x, y, sure) x 4 byte x 10 (kB/s)', 17 * 3 * 4 * 10 / 1e3, 1)
say('laser 360 x 4 byte x 10 (kB/s)', 360 * 4 * 10 / 1e3, 1)

json.dump(J, open('E3/E3_chart_data.json', 'w'))
json.dump(N, open('E3/E3_numbers.json', 'w'), indent=1)
