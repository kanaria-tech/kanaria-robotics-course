"""Every number of lecture E5 that is calculated: slides, notes, chapter and charts.
   source/.venv/bin/python E5/E5_numbers.py   ->  E5_chart_data.json, and all numbers on the screen
Reads the measured exercise (E5_exercise_results.json) and the 30 new beds (E5_many_beds.json)."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math

import numpy as np

J = {}
P = lambda *a: print(*a)
head = lambda t: print('\n== ' + t)
EX = json.load(open(ROOT + '/E5/E5_exercise_results.json'))
MB = json.load(open(ROOT + '/E5/E5_many_beds.json'))

head('E5.1 the exercise, measured in Webots')
for k, v in EX.items():
    P(f"{k:22s} missed {v['missed']:3d}  killed {v['killed']:3d} (wrong {v['wrong']}, beside the target {v['neighbour']})  {v['ml']:5.0f} ml  {v['seconds']:.0f} s  {v['cost']:6.0f} cents  shots {v['shots']}")
P('do nothing', 60 * 10, 'cents;  whole bed sprayed at 1,200 ml:', 1200 * 0.1, 'cents of liquid')
P('camera to nozzles 0.9 m at 0.5 m/s:', 0.9 / 0.5, 's;  valve 0.15 s:', 0.15 * 0.5 * 100, 'cm, at 1 m/s', 0.15 * 100, 'cm, at 2 m/s', 0.15 * 200, 'cm')

head('E5.1 30 new beds with the stand-in for Webots')
for n in ('train', 'new', 'new_rows', 'young', 'young_rows'):
    o = MB[n]
    P(n, 'beds', o['beds'], 'looks', o['looks'], 'plants', o['plants'], 'right per look %.1f %%, per plant %.1f %%' % (100 * o['acc_look'], 100 * o['acc_plant']), 'best threshold', o['best_60'], 'cheap crop', o['best_2'])
    for c in ('at_0.5', 'at_0.87'):
        q = o[c]
        P('   ', c, {k: round(q[k], 1) for k in ('mean', 'sd', 'lo', 'hi', 'missed', 'killed')}, 'shots', min(q['shots']), 'to', max(q['shots']), 'beds worse than doing nothing', q['worse_than_nothing'])
K_, M_ = 60, 10
P('threshold K/(K+M): lettuce %.3f, cheap crop %.3f' % (K_ / (K_ + M_), 2 / (2 + M_)))
cu = sorted(float(c) for c in MB['new']['mean_60'] if float(c) not in (0.87, 0.95))
key = lambda c: next(k for k in MB['new']['mean_60'] if abs(float(k) - c) < 1e-9)
J['cuts'] = cu
J['new60'] = [round(MB['new']['mean_60'][key(c)], 1) for c in cu]
J['new2'] = [round(MB['new']['mean_2'][key(c)], 1) for c in cu]
J['rows60'] = [round(MB['new_rows']['mean_60'][key(c)], 1) for c in cu]
J['calib'] = [[round(p, 3), round(w, 3), n] for n, p, w in MB['new']['bins_plant'] if n]
J['cost50'], J['cost87'] = MB['new']['at_0.5']['costs'], MB['new']['at_0.87']['costs']
v = np.array(J['cost87'])
m, sd = v.mean(), v.std(ddof=1)
P('30 beds at 0.87: mean %.0f, sd %.0f, standard error of the mean %.0f; beds needed to see a difference of 11 cents (2 standard errors, paired ignored): %.0f' % (m, sd, sd / math.sqrt(30), 2 * (2 * sd / 11) ** 2))
P('flat valley: thresholds within 10 cents of the best mean:', [c for c, x in zip(cu, J['new60']) if x < min(J['new60']) + 10])

head('E5.G2 Bayes with the planting plan (same lines as tools.py: spread 2 cm, cell 30 x 36 cm, factor cut at e^5)')
def factor(d):
    """how much more likely is a weed than a lettuce, d centimetres from the next planting place (same lines as tools.py)"""
    lettuce, weed = math.exp(-d * d / (2 * 2.0**2)) / (2 * math.pi * 2.0**2), 1 / (30 * 36)
    return math.exp(max(-5, min(5, math.log(weed / max(lettuce, 1e-9)))))
mix = lambda q, f: q / (1 - q) * f / (1 + q / (1 - q) * f)
P('factor on the place: 1/%.0f, 4 cm away 1/%.1f, 8 cm away %.0f, far away %.0f; factor 1 at %.1f cm' % (1 / factor(0), 1 / factor(4), factor(8), factor(12), math.sqrt(8 * math.log(1080 / (8 * math.pi)))))
for q in (0.60, 0.90, 0.99):
    P(f'network {q}: on a place {mix(q, factor(0)):.3f}, far from a place {mix(q, factor(12)):.4f}')
o = 60 / 10 * 1 / factor(0)
P('score that the network needs on a planting place to pass 0.857: %.4f' % (o / (1 + o)))
J['bayes'] = dict(d=[round(0.5 * k, 1) for k in range(25)], p60=[round(mix(0.60, factor(0.5 * k)), 3) for k in range(25)], p90=[round(mix(0.90, factor(0.5 * k)), 3) for k in range(25)], p99=[round(mix(0.99, factor(0.5 * k)), 3) for k in range(25)])

head('E5.1 area per hour')
for n, w, sp in (('small', 1.5, 0.5), ('large', 36, 20 / 3.6)):
    P(n, f'{w*sp*3600/10000:.2f} ha per hour')
big, small = 36 * 20 / 3.6 * 3600 / 1e4, 1.5 * 0.5 * 3600 / 1e4
P('ratio', big / small, ' 20 hours', 20 * small, 'ha  ten days', 200 * small, ' robots for 100 ha', 100 / (200 * small))

head('E5.2 cost of one piece (example prices)')
P('hand 2.00;  robot 20,000 / N + 0.40;  special machine 300,000 / N + 0.05')
P('robot instead of hands from', 20000 / 1.6, ' with 5,000 euros:', 5000 / 1.6, ' special machine instead of robot from', 280000 / 0.35)
for N in (1000, 50000, 1000000):
    P(N, 'pieces: hand 2.00  robot %.2f  special %.2f' % (20000 / N + 0.4, 300000 / N + 0.05))

head('E5.2 pay-back of a cell, three cases, and E5.G4')
for n, C, S, U in (('plan', 100, 50, 8), ('late and dear', 130, 42, 10), ('half the parts', 130, 25, 10)):
    P(f'{n}: {C} / ({S} - {U}) = {C/(S-U):.1f} years')
rng = np.random.default_rng(7)
n = 200000
C = rng.triangular(90, 100, 150, n)
S = rng.triangular(20, 45, 55, n)
U = rng.triangular(6, 8, 14, n)
L = rng.integers(5, 11, n)  # years until the product changes, 5 to 10
i = 0.08
npv = -C + (S - U) * (1 - (1 + i) ** -L.astype(float)) / i
plan = -100 + 42 * (1 - 1.08**-8.0) / 0.08
pb = np.where(S > U, C / np.maximum(S - U, 1e-9), np.inf)
P('net present value of the plan, 8 years, 8 %%: %.0f' % plan)
P('simulation: middle value %.0f, 5 %% to 95 %%: %.0f to %.0f, loss in %.0f %% of the cases; pay-back middle value %.1f years' % (np.median(npv), *np.percentile(npv, [5, 95]), 100 * (npv < 0).mean(), np.median(pb)))
h, e = np.histogram(npv, np.arange(-120, 221, 20))
J['npv'] = dict(x=[int(q) for q in e[:-1]], share=[round(100 * q / n, 1) for q in h])
P('outside the picture %.2f %%' % (100 - sum(J['npv']['share'])), J['npv'])
yr = np.arange(1, 9)
P('plan year by year', [round(-100 + 42 * (1 - 1.08**-float(y)) / 0.08, 1) for y in yr], 'without interest', [-100 + 42 * int(y) for y in yr])
for nm, d in (('price', dict(C=150)), ('saving', dict(S=20)), ('saving 45', dict(S=45)), ('service', dict(U=14)), ('years', dict(L=5))):
    a = dict(C=100, S=50, U=8, L=8, **{}) | d
    P('only', nm, d, 'NPV %.0f' % (-a['C'] + (a['S'] - a['U']) * (1 - 1.08 ** -float(a['L'])) / 0.08))

head('E5.2 four ways to bring 400 boxes per day 30 m (invented example)')
B, D, Y, W = 400, 250, 5, 25  # boxes per day, days per year, years, euros per hour
walk, hand = 60.0, 6.0  # seconds: 2 x 30 m at 1 m/s; to pick up and put down one box
hours = dict(carry=B * (walk + hand) / 3600, trolley=(B / 10 * walk + B * hand) / 3600, conveyor=B * hand / 3600, shelf=0.5, robot=0.25)
buy = dict(carry=0, trolley=400, conveyor=25000, shelf=4000, robot=120000)
year = dict(carry=0, trolley=0, conveyor=1500, shelf=0, robot=12000)
J['ways'] = {}
for k in hours:
    t = buy[k] + Y * (year[k] + hours[k] * D * W)
    J['ways'][k] = [round(hours[k], 2), buy[k], year[k], round(t)]
    P(f'{k:9s} {hours[k]*60:5.0f} min of work per day, price {buy[k]:7,d}, service {year[k]:6,d} per year, five years: {t:9,.0f} euros')
P('walk per day, one box at a time:', B * 60 / 1000, 'km')
base = lambda h: h * D * W * Y
P('robot against the trolley: wage at which both cost the same: %.0f euros per hour' % ((120000 + 60000 - 400) / (Y * D * (hours['trolley'] - 0.25))))
P('robot against carrying one by one: from', math.ceil((120000 + 60000 + 0.25 * D * W * Y) / (Y * D * W) * 3600 / 66), 'boxes per day')
# three shifts, 7 days, 1,600 boxes, trolley 10 per round
for b, d in ((400, 250), (1600, 250), (2400, 360)):
    tr = 400 + Y * d * W * (b / 10 * walk + b * hand) / 3600
    n_r = max(1, math.ceil(b * 75 / 3600 / 20))
    P(f'{b} boxes on {d} days: trolley {tr:,.0f}, robots needed {n_r} (75 s per box, 20 h): {n_r*180000 + 0.25*d*W*Y:,.0f}')

head('E5.2 footprint of a robot arm: Stuhlenmiller et al. 2021 and own calculation')
make, kwh, hrs, mix = 462.2, 6913.0, 36000, 0.5459
tot = make + kwh * mix
P('power on average %.0f W; electricity %.0f kg, making %.0f kg, together %.0f kg, making is %.0f %%' % (1000 * kwh / hrs, kwh * mix, make, tot, 100 * make / tot))
tasks = hrs * 3600 / 6
P('tasks of 6 s: %.1f million, per task %.2f g' % (tasks / 1e6, 1000 * tot / tasks))
move = kwh / hrs - 0.1  # kW for the movement; 0.1 kW are always on
h2 = 2 * 250 * 10
t2 = h2 * 3600 / 6
on = make + (0.1 * 8760 * 10 + move * h2) * mix
off = make + (0.1 * h2 + move * h2) * mix
J['task'] = [round(1000 * tot / tasks, 2), round(1000 * off / t2, 2), round(1000 * on / t2, 2)]
P(f'2 h per day, 10 years: {h2} h, {t2/1e6:.1f} million tasks. Always on: {on:,.0f} kg, {1000*on/t2:.2f} g per task. Switched off: {off:,.0f} kg, {1000*off/t2:.2f} g per task. Factor {on/off:.1f}; against day and night {1000*on/t2/(1000*tot/tasks):.1f}')
P('always on, only the waiting: %.0f kWh = %.0f kg' % (0.1 * (87600 - h2), 0.1 * (87600 - h2) * mix))
for nm, g_ in (('world 2025', 0.458), ('EU 2025', 0.210), ('India 2025', 0.670)):
    P(nm, 'arm day and night: electricity %.0f kg, making %.0f %%, per task %.2f g' % (kwh * g_, 100 * make / (make + kwh * g_), 1000 * (make + kwh * g_) / tasks))
P('battery 1 kWh, LFP: 62 kg; 3,000 full charges with 90 %% on average: %.0f kWh, %.0f g per kWh; NMC 74 kg, 500 charges: %.0f g per kWh; world electricity 458 g' % (2700, 62000 / 2700, 74000 / 450))

head('E5.3 medicine')
P('13 studies: conversion 0.52 (0.35 to 0.78), complications 0.95 (0.76 to 1.19), 39.26 min (17.48 to 61.04); 1,487 + 1,478 =', 1487 + 1478)
a_, na, b_, nb = 12, 200, 24, 200  # invented example of E5.G6
rr = (a_ / na) / (b_ / nb)
se = math.sqrt(1 / a_ - 1 / na + 1 / b_ - 1 / nb)
P('invented study: %d of %d against %d of %d: risks %.0f %% and %.0f %%, ratio %.2f, 95 %% interval %.2f to %.2f, difference %.0f points, one in %.0f' % (a_, na, b_, nb, 100 * a_ / na, 100 * b_ / nb, rr, rr * math.exp(-1.96 * se), rr * math.exp(1.96 * se), 100 * (b_ / nb - a_ / na), 1 / (b_ / nb - a_ / na)))
for f in (4, 10):
    s2 = math.sqrt(1 / (f * a_) - 1 / (f * na) + 1 / (f * b_) - 1 / (f * nb))
    P(f'   {f} times as many patients: interval {rr*math.exp(-1.96*s2):.2f} to {rr*math.exp(1.96*s2):.2f}')
J['rr'] = dict(ratio=round(rr, 2), n=[200, 800, 2000], lo=[], hi=[])
for f in (1, 4, 10):
    s2 = math.sqrt(1 / (f * a_) - 1 / (f * na) + 1 / (f * b_) - 1 / (f * nb))
    J['rr']['lo'].append(round(rr * math.exp(-1.96 * s2), 3))
    J['rr']['hi'].append(round(rr * math.exp(1.96 * s2), 3))
s1 = (math.log(0.78) - math.log(0.35)) / 3.92
P('check of the review: middle of log interval for conversion %.2f, for complications %.2f' % (math.exp((math.log(0.35) + math.log(0.78)) / 2), math.exp((math.log(0.76) + math.log(1.19)) / 2)))

head('E5.4 delay')
c0 = 299792.458
for nm, km in (('Moon', 384400), ('Mars near', 54.6e6), ('Mars average', 225e6), ('Mars far', 401e6)):
    P(nm, f'{km/c0:.1f} s = {km/c0/60:.1f} min one way, {2*km/c0/60:.1f} min there and back')
P('sound in water 1,500 m/s: 3 km', 3000 / 1500, 's one way; light is', round(c0 * 1000 / 1500), 'times faster')
v = 0.04
J['delay'] = [0, 2.6, 60, 360, 1200, 2400]
J['perhour'] = [round(3600 / (1 / v + d), 1) for d in J['delay']]
P('drive 1 m at 0.04 m/s, wait, look:', dict(zip(J['delay'], J['perhour'])), 'm per hour')
P('steps of 5 m with 40 min: 6 h =', 6 * 3600 / (5 / v + 2400), 'rounds;  own decisions at 0.03 m/s:', 6 * 3600 * 0.03, 'm;  ratio %.1f' % (648 / 45))
for L in (1, 5, 20, 50, 100):
    P(f'step {L} m: {3600*L/(L/v+2400):.1f} m per hour')
J['step'] = [1, 2, 5, 10, 20, 40, 60, 80, 100]
J['stepv'] = [round(3600 * L / (L / v + 2400), 2) for L in J['step']]
J['stepmoon'] = [round(3600 * L / (L / v + 2.6), 2) for L in J['step']]
for sl in (0.10, 0.02):
    P(f'free space 0.5 m on each side, position wrong by {100*sl:.0f} % of the way: step at most {0.5/sl:.0f} m')
P('Perseverance: 45,220 m in 2,006 days = %.1f m per day; 88 %% of 17.7 km = %.1f km' % (45220 / 2006, 0.88 * 17.7))

head('E5.4 and E5.G8 under water')
P('compass 1.5 degrees after 1 km: %.0f m; current 0.045 m/s in one hour: %.0f m' % (1000 * math.sin(math.radians(1.5)), 0.045 * 3600))
t = np.arange(0, 61, 5) * 60.0
J['uw'] = dict(min=[int(q / 60) for q in t], head=[round(1.5 * q * math.sin(math.radians(1.5)), 1) for q in t], cur=[round(0.045 * q, 1) for q in t], log=[round(0.02 * 1.5 * q, 1) for q in t])
P('straight line at 1.5 m/s, after 60 min: compass %.0f m, current %.0f m, both in the same direction %.0f m, with a Doppler log of 2 %% %.0f m' % (J['uw']['head'][-1], J['uw']['cur'][-1], J['uw']['head'][-1] + J['uw']['cur'][-1], J['uw']['log'][-1]))
rate = 1.5 * math.sin(math.radians(1.5)) + 0.045
P('error grows by at most %.3f m per s; for 30 m: come up every %.0f min' % (rate, 30 / rate / 60))
P('answer of a beacon after 1.20 s: distance %.0f m; with 1,480 instead of 1,500 m/s: %.0f m' % (1500 * 1.2 / 2, 1480 * 1.2 / 2))
P('picture of 200 kB at 5,000 bits per s: %.0f s = %.1f min' % (200e3 * 8 / 5000, 200e3 * 8 / 5000 / 60))

head('E5.5 and E5.6')
P('humanoids: 603,307 / 6,900 = %.0f;  Türkiye (200,000 - 30,000) / 4 = %.0f per year' % (603307 / 6900, 170000 / 4))
json.dump(J, open(ROOT + '/E5/E5_chart_data.json', 'w'))
