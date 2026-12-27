"""All calculated numbers of deck and chapter E8 (without Webots).

    .venv/bin/python E8/E8_numbers.py            prints everything, writes E8/E8_chart_data.json (values of the charts)

Results of the exercise: E8/E8_webots_experiments.py -> E8_webots_results.json"""

import itertools
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'webots_exercises/E8_build_before_you_buy/controllers/bookworm'))
from parts import *  # noqa: E402,F403

J = {}
GOOD = ('middle', 80, 'pack11', 'small', 'tape')
CHEAP = ('plastic', 65, 'pack7', 'small', 'count')
CHEAPEST = ('plastic', 65, 'cells', 'small', 'count')


def head(t):
    print('\n' + '=' * 12, t)


# ------------------------------------------------------------------ 1 budgets
head('1 budgets of the lists')
for name, l in (('cheapest', CHEAPEST), ('cheap', CHEAP), ('good', GOOD), ('good, pack 7.4', ('middle', 80, 'pack7', 'small', 'tape'))):
    print(name, l, f'{mass(*l):.2f} kg, {price(*l)} euros')
    for task in ('short', 'whole'):
        print('  ', task, ' | '.join(f'{n} {a:.3g}/{b:.3g} {u} = {100 * a / b:.0f}%' for n, a, b, u in budgets(*l, 0.35, task)))
kg = mass(*GOOD)
F = kg * G * (math.sin(SLOPE) + ROLLING)
print(f'good list: mass {kg:.2f}, slope {math.degrees(SLOPE):.2f} deg, weight {kg * G:.1f} N, along the ramp {kg * G * math.sin(SLOPE):.2f} N, rolling {kg * G * ROLLING:.2f} N, together {F:.2f} N, '
      f'per wheel {F / 2:.2f} N x {GOOD[1] / 2000} m = {1000 * needed_torque(kg, GOOD[1]):.1f} mNm = {needed_torque(kg, GOOD[1]) / 0.0980665:.2f} kg cm')
print('   parts:', {k: v for k, v in dict(rest=REST['mass'], motors=2 * MOTORS['middle']['mass'], wheels=2 * WHEELS[80]['mass'], battery=BATTERIES['pack11']['mass'], computer=COMPUTERS['small']['mass'], strip=GUIDES['tape']['mass'], books=BOOKS).items()})
for r in (65, 80, 120):
    print('   wheel', r, 'needed per wheel', round(1000 * needed_torque(kg, r), 1), 'mNm; turns for 0.35 m/s:', round(0.35 / (math.pi * r / 1000) * 60, 1), 'rpm')
for m in MOTORS:
    d = Drive(m, 'pack11', 'small')
    l = (m, 80, 'pack11', 'small', 'tape')
    need = needed_torque(mass(*l), 80)
    print(f"   {m}: sheet {MOTORS[m]['stall'] * 1000:.0f} mNm, at 11.1 V held {budgets(*l, 0.35)[1][2]:.0f}, needed {1000 * need:.1f}; flat {steady(d, 80, needed_torque(mass(*l), 80, 0.0)):.2f} m/s, ramp {steady(d, 80, need):.2f} m/s; "
          f"largest possible current {budgets(*l, 0.35)[3][1]:.1f} A; trip {budgets(*l, 0.35)[2][1]:.1f} s; price {price(*l)}")

# ------------------------------------------------------------------ 2 how much reserve is enough? quick model, many random robots
head('2 reserve: share of robots with unequal parts that are strong enough to start on the ramp (both motors at full power, wheels standing still)')
rng = random.Random(8)
N = 4000
many = []
for k in range(1, N + 1):
    many.append(real(10000 + k))
rows = []
for battery in ('pack7', 'pack11'):
    for motor in ('plastic', 'middle'):
        for wheel in (30, 45, 65, 80, 100, 120, 150, 180, 220, 260, 300, 350, 400):                     # only the arithmetic: also wheels that nobody buys
            WHEELS.setdefault(wheel, dict(mass=0.04, price=8))
            base = mass(motor, 80, battery, 'small', 'tape')
            need = needed_torque(base, wheel)
            d0 = Drive(motor, battery, 'small')
            for _ in range(4):
                d0.step([1, 1], [0, 0])
            held = min(p * i - r for p, i, r in zip(d0.pull, d0.current, d0.rub))
            used = need / held
            if not 0.05 < used < 1.2:
                continue
            ok = 0
            for r in many[:600]:
                d = Drive(motor, battery, 'small', r['charge'], r['ohm'], r['strength'], r['rub'])
                t = needed_torque(base * r['more'], wheel, rolling=r['rolling'])
                for _ in range(4):
                    d.step([1, 1], [0, 0])
                ok += min(p * i - q for p, i, q in zip(d.pull, d.current, d.rub)) > t and d.volts > 0
            rows.append((battery, motor, wheel, round(used, 3), round(100 * ok / 600, 1)))
for r in sorted(rows, key=lambda a: a[3]):
    print('  ', r)
J['reserve'] = [[r[3], r[4]] for r in sorted(rows, key=lambda a: a[3])]

# ------------------------------------------------------------------ 3 voltage dip
head('3 batteries under load')
J['dip'] = {}
for b, v in BATTERIES.items():
    pts = [(i, round(v['label'] - v['ohm'] * i, 2)) for i in (0, 0.5, 1, 1.5, 2, 3, 4, 5)]
    J['dip'][b] = pts
    print('  ', b, pts, 'largest power', round(v['label'] ** 2 / 4 / v['ohm'], 1), 'W')
print('   cells: 6.0 - 1.10 x 1.4 =', 6.0 - 1.1 * 1.4)
for R, name in ((20.2, 'bad plug'), (0.2, 'good')):
    print('  ', name, 'largest power 11.1^2/4R =', round(11.1 ** 2 / 4 / R, 2), 'W')
d = Drive('middle', 'pack11', 'small')
need = needed_torque(kg, 80)
w = 0.35 / 0.04
i = (need + d.rub[0]) / d.pull[0]
u = d.back[0] * w + d.ohm * i
print(f'   middle motor on the ramp at 0.35 m/s: current {i:.3f} A, voltage {u:.2f} V, power of both {2 * u * i:.2f} W, with computer {2 * u * i + 0.5:.2f} W; flat:',
      [round(x, 3) for x in (lambda q: (q, d.back[0] * w + d.ohm * q, 2 * q * (d.back[0] * w + d.ohm * q) + 0.5))((needed_torque(kg, 80, 0.0) + d.rub[0]) / d.pull[0])])
P = 2 * u * i + 0.5
print('   29 Wh at', round(P, 1), 'W on the ramp;', 'whole trip energy about', round(P * 3.3 + 2.0 * 15, 0), 'J')

# ------------------------------------------------------------------ 4 a wheel that is a little too small
head('4 one wheel smaller: how far to the side?')
b = TRACK
J['drift'] = {}
for e in (0.1, 0.2, 0.5, 1.0, 2.0):
    k = 2 * (e / 100) / (2 - e / 100) / b
    out = []
    for x in (1, 2, 3, 4, 6):
        s = x
        out.append(round(100 * (1 - math.cos(k * s)) / k, 1))
    J['drift'][str(e)] = out
    print(f'   {e}%: radius of the circle {1 / k:.1f} m, side after 1, 2, 3, 4, 6 m: {out} cm; formula e x^2 / (2 b):', [round(100 * e / 100 * x * x / 2 / b, 1) for x in (1, 2, 3, 4, 6)])

# ------------------------------------------------------------------ 5 calibration of the wheels: which method is good enough?
head('5 calibration: 4000 random robots')
# Each robot: both wheel diameters differ from the sheet (0.4% each), the track by 1%. On every metre the floor turns the robot a little.
# By hand we put it down with a direction error of 0.6 degrees, and we measure with 2 mm (string) or 5 mm (square).
R = np.random.default_rng(8)
M = 4000
FLOOR = math.radians(0.2)                    # rad per square root of a metre
sheet, wrong_b = R.normal(0, 0.004 * math.sqrt(2), M), R.normal(0, 0.01, M)       # right wheel larger than the left one by this share


def walk(ratio, length, turn=0.0, steps=60, runs=1):
    """Marks on the floor after a straight drive of this length: y at the middle and at the end."""
    h = length / steps
    psi = np.repeat(np.atleast_1d(turn)[:, None], 1, 1)[:, 0] + 0
    y, mid = np.zeros_like(psi), None
    for k in range(steps):
        psi = psi + ratio / b * h + R.normal(0, FLOOR * math.sqrt(h), psi.shape)
        y = y + np.sin(psi) * h
        if k == steps // 2 - 1:
            mid = y.copy()
    return mid, y


def string(ratio, length=3.0, repeat=1):
    """repeat = 3: the middle one of three results, as on the slide."""
    est = []
    for _ in range(repeat):
        mid, end = walk(ratio, length, R.normal(0, math.radians(0.6), M))
        sag = end / 2 - mid + R.normal(0, 0.002, M)          # how far is the middle mark from the string between start and end?
        est.append(8 * b * sag / length ** 2)
    return np.median(est, axis=0)


def umbmark(ratio, wrong, side=2.0, repeat=5):
    """Square of 2 m, both ways, as in B1.G5. Gives the estimate of the ratio."""
    out = []
    for way in (1, -1):
        xs = 0
        for _ in range(repeat):
            x, y, psi = np.zeros(M), np.zeros(M), np.zeros(M)
            for leg in range(4):
                for _ in range(20):
                    psi = psi + ratio / b * side / 20 + R.normal(0, FLOOR * math.sqrt(side / 20), M)
                    x, y = x + np.cos(psi) * side / 20, y + np.sin(psi) * side / 20
                psi = psi + way * math.pi / 2 / (1 + wrong) + R.normal(0, math.radians(0.3), M)
            xs = xs + x + R.normal(0, 0.005, M)
        out.append(xs / repeat)
    beta = (out[1] - out[0]) / (-4 * side)                    # rad per side (cw = second, ccw = first)
    return beta * b / side


def push(ratio, repeat=1):
    est = 0
    for _ in range(repeat):
        est = est + ratio + R.normal(0, math.radians(0.5) * b * math.sqrt(2), M) + R.normal(0, 0.0002, M)       # the robot is a little crooked at the start and at the end
    return est / repeat


J['calibration'] = []
for name, est in (('no calibration', 0.0), ('push 1 m along a ruler', push(sheet)), ('string, 3 m, once', string(sheet)), ('string, 3 m, three times', string(sheet, 3.0, 3)),
                  ('string, 2 m, three times', string(sheet, 2.0, 3)), ('squares both ways, 5 times', umbmark(sheet, wrong_b))):
    rest = sheet - est
    _, y = walk(rest, 6.0, R.normal(0, math.radians(0.6), M))
    ok = np.mean(np.abs(y) < 0.30)
    J['calibration'].append([name, round(float(100 * np.quantile(np.abs(rest), 0.95)), 2), round(float(100 * np.median(np.abs(y))), 1), round(float(100 * np.quantile(np.abs(y), .95)), 1), round(float(100 * ok), 1)])
    print(f'   {name:28s} rest of the error, 95% below {100 * np.quantile(np.abs(rest), 0.95):.2f}%   after 6 m: median {100 * np.median(np.abs(y)):.0f} cm, 95% below {100 * np.quantile(np.abs(y), .95):.0f} cm, inside 30 cm {100 * ok:.1f}% ({round(M * ok)} of {M})')
_, y = walk(np.zeros(M), 6.0, R.normal(0, math.radians(0.6), M))
print('   perfect wheels: median', round(100 * float(np.median(np.abs(y))), 1), 'inside 30 cm', round(100 * float(np.mean(np.abs(y) < .3)), 1), '%')
print('   example: 1% over 3 m gives the middle mark', round(1000 * 0.01 * 9 / 8 / b, 1), 'mm from the string; 10 mm =', round(100 * 8 * b * 0.010 / 9, 2), '%')

# ------------------------------------------------------------------ 6 planning of tests
head('6 tests')
from math import comb  # noqa: E402
P = lambda n, k, p: sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))         # at least k good runs of n


def lower(n, k, a=0.05):
    """Clopper and Pearson, one-sided 95%."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if P(n, k, m) < a else (lo, m)
    return lo


for n, k in ((3, 3), (5, 5), (9, 10)[::-1], (10, 10), (20, 20), (20, 19), (20, 18), (29, 29), (46, 45), (30, 30), (59, 59)):
    print(f'   {k} of {n}: the real share is at least {100 * lower(n, k):.0f}%')
J['oc'] = {}
for n, k in ((10, 9), (20, 18), (30, 27)):
    J['oc'][f'{k} of {n}'] = [round(100 * P(n, k, p / 100), 1) for p in range(50, 101, 2)]
    print(f'   passes "at least {k} of {n}":', {p: round(100 * P(n, k, p / 100), 1) for p in (50, 60, 70, 80, 90, 95, 98)})
print('   show must work 1 time, robot with', {p: f'one try {p}%, two tries {100 * (1 - (1 - p / 100) ** 2):.0f}%, three {100 * (1 - (1 - p / 100) ** 3):.1f}%' for p in (70, 80, 90)})
print('   late changes: each one breaks something with 10%:', {n: round(100 * (1 - 0.9 ** n), 0) for n in (1, 3, 5, 8)})
print('   runs without a fault that show 90%:', math.ceil(math.log(0.05) / math.log(0.9)), ' 80%:', math.ceil(math.log(0.05) / math.log(0.8)))

# ------------------------------------------------------------------ 7 tolerances of printed parts
head('7 printed parts')
T = np.random.default_rng(3)
for n in (2, 4, 6):
    e = T.uniform(-0.2, 0.2, (200000, n)).sum(1)
    print(f'   {n} parts of +-0.2 mm in a row: worst {0.2 * n:.1f} mm, root of squares {0.2 * math.sqrt(n):.2f} mm (inside: {100 * np.mean(np.abs(e) <= 0.2 * math.sqrt(n)):.1f}%), 95% inside {np.quantile(np.abs(e), .95):.2f} mm, 99.7% inside {np.quantile(np.abs(e), .997):.2f} mm')
holes = np.arange(3.0, 3.61, 0.1)
for h in holes:                                                # M3 screw 2.95 mm, four holes in two parts, each printed hole is 0.2 mm +-0.1 smaller, places +-0.2
    d = h - 0.2 + T.normal(0, 0.05, (100000, 4)) - 2.95
    off = np.abs(T.normal(0, 0.1, (100000, 4)))
    print(f'   drawn hole {h:.1f} mm: all four M3 screws go in: {100 * np.mean(((d / 2 > off).all(1))):.0f}%')
print('   large part 235 mm, 0.5%:', 235 * 0.005, 'mm')

# ------------------------------------------------------------------ 8 a plan by weeks
head('8 weeks')
W = np.random.default_rng(5)
K = 40000
ratio = lambda m, s=0.45: np.exp(W.normal(math.log(m), s, K))       # real time / planned time
JOBS = dict(wish=0.7, order=0.3, parts=2.5, simulator=3, build=1.5, first=0.5, straight=1.5, whole=2, test=1)


def finish(order_week, factor=1.3, small=False):
    """Weeks until version 1 (small) or version 2 is tested. The parts travel while the program grows in the simulator."""
    t = {k: v * ratio(factor) for k, v in JOBS.items()}
    ordered = np.maximum(order_week - 1, t['wish']) + t['order']
    built = ordered + t['parts'] + t['build'] + t['first']
    straight = np.maximum(built, t['wish'] + t['simulator']) + t['straight']
    return straight + t['test'] * 0.5 if small else straight + t['whole'] + t['test']


q = ratio(1.3)
print(f'   one job: real time / planned time: median {np.median(q):.2f}, mean {q.mean():.2f}, one of ten is above {np.quantile(q, .9):.1f}, shorter than planned {100 * np.mean(q < 1):.0f}%')
J['weeks'] = {}
for week in (1, 3, 5, 7):
    for small in (True, False):
        f = finish(week, 1.3, small)
        planned = finish.__defaults__ and (max(week - 1, JOBS['wish']) + sum(JOBS[k] for k in ('order', 'parts', 'build', 'first', 'straight')) + (JOBS['test'] / 2 if small else JOBS['whole'] + JOBS['test']))
        J['weeks'][f"{'version 1' if small else 'version 2'}, ordered in week {week}"] = [round(100 * float(np.mean(f <= n)), 1) for n in range(4, 21)]
        print(f"   ordered in week {week}, {'version 1' if small else 'version 2'}: planned {planned:.1f} weeks, median {np.median(f):.1f}, ready after 12 weeks {100 * np.mean(f <= 12):.0f}%, after 14 weeks {100 * np.mean(f <= 14):.0f}%")
begun = 0.5 * (1 + math.erf(math.log(1 / (JOBS['wish'] * 1.3)) / 0.45 / 2 ** 0.5))
print(f'   "from week 1 on" means: not earlier. In {100 * begun:.0f}% of the semesters the sentence is ready within week 1, so that the ordering can really begin then')
print('   planning paper: 55.5 / 33.9 =', round(55.5 / 33.9, 2))

# ------------------------------------------------------------------ 9 timing of a small program that waits for the echo
head('9 waiting for the echo')
c = 343.0
for dist in (0.1, 0.4, 1.0, 2.0, 4.0):
    print(f'   {dist} m: echo after {2000 * dist / c:.1f} ms')
print(f'   middle motor at 11.1 V without load, 80 mm: {126 * 11.1 / 12 / 60 * math.pi * 0.08:.2f} m/s is the most that it can do')
for name, wait in (('wall at 0.4 m', 800 / c), ('wall at 2 m', 4000 / c), ('wall at 4 m', 8000 / c), ('no echo, time-out 38 ms', 38.0)):
    cycle = 1.5 + wait
    print(f'   {name}: one round {cycle:.1f} ms; if the program believes in 10 ms, it reads {100 * cycle / 10:.0f}% of the real speed, and wants {0.35 * 10 / cycle:.2f} m/s instead of 0.35')

# ------------------------------------------------------------------ 10 measuring or swapping parts
head('10 finding one of six faults')
# measuring: first let it drive (3 min). Restarts -> battery test (2). Turns -> push test (5). Stops too early -> sensor test (5).
measure = {'loose wheel': 3 + 5, 'battery plug': 3 + 2, 'tight gears': 3 + 5, 'small wheel': 3 + 5, 'sensor plug': 3 + 5, 'counter plug': 3 + 5}
SWAP = 20                                                            # own assumption: minutes to take out one part and put in another one
mean = sum(measure.values()) / 6
print(f'   measuring: {measure}, mean {mean:.1f} min; then one repair and one drive: {mean + SWAP + 3:.1f} min')
print(f'   swapping in any order: the right part is on average number 3.5: 3 + 3.5 x {SWAP + 3} = {3 + 3.5 * (SWAP + 3):.1f} min, worst {3 + 6 * (SWAP + 3)} min')
for q in (5, 10, 20, 40):
    print(f'   if a swap takes {q} min: measuring {mean + q + 3:.1f}, swapping {3 + 3.5 * (q + 3):.1f}')

# ------------------------------------------------------------------ 11 all lists of the shop
head('11 all lists of the shop, the whole task at 0.35 m/s')


def top(l, r=None, task='whole'):
    """Highest speed on the ramp (m/s) in the quick model, for the paper robot or a real one."""
    d = Drive(*[l[k] for k in (0, 2, 3)]) if r is None else Drive(l[0], l[2], l[3], r['charge'], r['ohm'], r['strength'], r['rub'])
    more, roll = (1.0, ROLLING) if r is None else (r['more'], r['rolling'])
    return steady(d, l[1], needed_torque(mass(*l) * more, l[1], rolling=roll))


ALL = [(m, w, b_, c, g) for m in MOTORS for w in (65, 80, 120) for b_ in BATTERIES for c in COMPUTERS for g in GUIDES]
sample = [real(k) for k in range(1, 201)]
good = []
for l in ALL:
    B_ = budgets(*l, 0.35)
    fits = all(a <= b_ for _, a, b_, _ in B_)
    if fits:
        share = np.mean([top(l, r) >= 0.35 for r in sample])
        good.append((price(*l), l, round(100 * B_[1][1] / B_[1][2]), round(top(l), 2), round(100 * float(share))))
print(f'   {len(ALL)} lists, {len(good)} keep all six budgets on paper; with at most half of the torque: {sum(g[2] <= 50 for g in good)}; {sum(g[4] >= 95 for g in good)} of them can still drive 0.35 m/s on the ramp with 95% of the robots with unequal parts')
for g in sorted(good)[:24]:
    print('   ', g)
broken = {}
for l in ALL:
    for n, a, b_, _ in budgets(*l, 0.35):
        broken[n] = broken.get(n, 0) + (a > b_)
print('   which budget stops how many lists:', broken)

# ------------------------------------------------------------------ 12 a wire that two currents share
head('12 earth')
rho = 0.0175                                                          # ohm mm2 / m, copper
for area, long in ((0.1, 0.2), (0.5, 0.2), (0.75, 0.2)):
    print(f'   copper wire {area} mm2, {long} m: {1000 * rho * long / area:.1f} mOhm; with 1.8 A: {1000 * 1.8 * rho * long / area:.0f} mV')
print(f'   thin wire and two plugs, together 0.1 ohm (example): 1.8 A x 0.1 ohm = {1.8 * 0.1:.2f} V = {100 * 0.18 / 3.3:.1f}% of 3.3 V')
print(f'   counter: 1500 counts per turn at 84 rpm: {1500 * 83.6 / 60:.0f} counts/s, one count {1000 / (1500 * 83.6 / 60):.2f} ms = {math.pi * 80 / 1500:.2f} mm')

# ------------------------------------------------------------------ 13 which number shall we measure and put back into the simulator?
head('13 numbers put back: prediction of the highest speed on the ramp')
l = ('plastic', 65, 'pack7', 'small', 'tape')
one = real(0)
M_ = 400
robots = [real(20000 + k) for k in range(M_)]
NAMES = {'more': 'weight', 'charge': 'voltage of the battery', 'ohm': 'internal resistance', 'strength': 'strength of the motors', 'rub': 'friction of both gears', 'rolling': 'rolling'}
truth = np.array([top(l, r) for r in robots])


def guess(known):
    b_ = BATTERIES[l[2]]
    label = (b_['label'] - b_['empty']) / (b_['full'] - b_['empty'])
    out = []
    for r in robots:
        g = dict(one, charge=label)
        g.update({k: r[k] for k in known})
        out.append(top(l, g))
    return np.array(out)


none = np.abs(guess([]) - truth) / truth * 100
print(f'   truth: {truth.min():.2f} .. {np.median(truth):.2f} .. {truth.max():.2f} m/s, sheet says {guess([])[0]:.2f}; mean error {none.mean():.1f}%, 95% below {np.quantile(none, .95):.0f}%')
J['back'] = [['nothing measured', round(float(none.mean()), 1)]]
known = []
while len(known) < len(NAMES):
    best = min((float((np.abs(guess(known + [k]) - truth) / truth * 100).mean()), k) for k in NAMES if k not in known)
    if not known:
        print('   one number alone:', {NAMES[k]: round(float((np.abs(guess([k]) - truth) / truth * 100).mean()), 1) for k in NAMES})
    known.append(best[1])
    J['back'].append([NAMES[best[1]], round(best[0], 1)])
    print(f'   + {NAMES[best[1]]:26s} mean error {best[0]:.1f}%')
# "friction of both gears" are two numbers, one for each motor. What if somebody measures only the left motor and uses its number for both?
b_ = BATTERIES[l[2]]
half = np.array([top(l, dict(one, rub=(r['rub'][0], r['rub'][0]), more=r['more'], charge=r['charge'])) for r in robots])
print(f'   only the left motor measured, weight and voltage: mean error {(np.abs(half - truth) / truth * 100).mean():.1f}%')

# ------------------------------------------------------------------ 14 which rule finds the strong motors?
head('14 rules for the choice of a motor, 48 lists (4 motors, 3 wheels, 4 batteries), small computer')
RULES = {                                                             # M: needed torque, S: torque when held, n: needed turns, N: turns without load; S and N at the voltage of the battery
    'enough torque': lambda M, S, n, N: S > M,
    'twice the torque': lambda M, S, n, N: S > 2 * M,
    'enough torque and enough turns': lambda M, S, n, N: S > M and N > n,
    'the two shares together below 100%': lambda M, S, n, N: M / S + n / N < 1,
    'the two shares together below 85%': lambda M, S, n, N: M / S + n / N < 0.85,
    'the two shares together below 70%': lambda M, S, n, N: M / S + n / N < 0.70,
    '(for comparison) twice the torque, 1.5 times the turns': lambda M, S, n, N: S > 2 * M and N > 1.5 * n,
}
for wanted, first, many_, words in ((0.35, 1, 20, 'as in experiment 9'), (0.35, 30001, 200, 'other robots'), (0.25, 1, 20, 'slower'), (0.25, 30001, 200, 'slower, other robots')):
    T_ = []
    for m, w_, b_ in itertools.product(MOTORS, (65, 80, 120), BATTERIES):
        share = BATTERIES[b_]['label'] / MOTORS[m]['volts']
        kg_ = mass(m, w_, b_, 'small')
        strong = sum(steady(Drive(m, b_, 'small', r['charge'], r['ohm'], r['strength'], r['rub']), w_, needed_torque(kg_ * r['more'], w_, rolling=r['rolling'])) >= wanted
                     for r in map(real, range(first, first + many_))) >= 0.95 * many_
        T_.append(((m, w_, b_), strong, needed_torque(kg_, w_), MOTORS[m]['stall'] * share, wanted / (math.pi * w_ / 1000) * 60, MOTORS[m]['turns'] * share))
    print(f'   {wanted} m/s, {many_} random robots for each list ({words}): {sum(x[1] for x in T_)} of 48 lists are strong')
    for name, rule in RULES.items():
        s = [(rule(*x[2:]), x[1], x[0]) for x in T_]
        print(f'      {name:55s} right for {sum(a == b for a, b, _ in s)}, weak called strong {sum(a and not b for a, b, _ in s)}, strong called weak {sum(b and not a for a, b, _ in s)}')
    if first == 1:
        print('      wrong with 85%:', [(x[0], 'strong' if x[1] else 'weak', round(x[2] / x[3] + x[4] / x[5], 2)) for x in T_ if RULES['the two shares together below 85%'](*x[2:]) != x[1]])
M_n, S_n, n_n, N_n = needed_torque(mass(*GOOD), 80), 0.41 * 11.1 / 12, 0.35 / (math.pi * 0.08) * 60, 126 * 11.1 / 12
print(f'   Bookworm: {1000 * M_n:.1f} / {1000 * S_n:.0f} mNm = {100 * M_n / S_n:.0f}%, {n_n:.0f} / {N_n:.0f} rpm = {100 * n_n / N_n:.0f}%, together {100 * (M_n / S_n + n_n / N_n):.0f}%')
for m in ('slow', 'fast'):
    kg_ = mass(m, 80, 'pack11', 'small', 'tape')
    a_, b_ = needed_torque(kg_, 80) / (MOTORS[m]['stall'] * 11.1 / 12), n_n / (MOTORS[m]['turns'] * 11.1 / 12)
    print(f'   {m}: {100 * a_:.0f}% + {100 * b_:.0f}% = {100 * (a_ + b_):.0f}%')
a_, b_ = needed_torque(mass(*CHEAP), 65) / (0.08 * 7.4 / 6), 0.35 / (math.pi * 0.065) * 60 / (200 * 7.4 / 6)
print(f'   plastic, 65 mm, 7.4 V: {100 * a_:.0f}% + {100 * b_:.0f}% = {100 * (a_ + b_):.0f}%')

(HERE / 'E8_chart_data.json').write_text(json.dumps(J, indent=0))
