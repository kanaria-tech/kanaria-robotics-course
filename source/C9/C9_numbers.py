"""All other numbers of lecture C9: braking, sight, probabilities, tyres, lane keeping, columns of cars, distance rules, miles.
    .venv/bin/python C9/C9_numbers.py   ->  C9_numbers.json"""

import json
import random
import sys
from math import ceil, degrees, exp, log, radians, sqrt, tan
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.stats import chi2, norm, poisson

HERE = Path(__file__).parent
J = {}
show = lambda k, v: (J.__setitem__(k, v), print(k, v))
r = lambda x, n=2: round(float(x), n)
up = lambda x, n=0: ceil(float(x) * 10 ** n - 1e-9) / 10 ** n        # a distance or a time that is needed: always rounded up
KMH = 3.6
G = 9.81

# ------------------------------------------------------------ C9.1 braking
way = lambda v, T, a: (v * T, v * v / 2 / a)
show('stop', {f'{k} km/h, {T} s, {a}': [r(v * T, 1), r(v * v / 2 / a, 1), up(v * T + v * v / 2 / a)]      # the last one: the whole way, rounded up to metres
              for k in (30, 50, 90, 120) for v in (k / KMH,) for T in (0.5, 1.5) for a in (7, 5, 3, 1)})
show('cart', dict(stop=[r(x, 2) for x in way(1.5, 0.3, 2.0)], energy=r(0.5 * 60 * 1.5 ** 2, 1)))
show('car_energy_kJ', r(0.5 * 1600 * (50 / KMH) ** 2 / 1000, 1))
show('speed_at_child', {T: r(KMH * sqrt(max(0, (50 / KMH) ** 2 - 2 * 7 * (20.7 - 50 / KMH * T))), 0) for T in (0.5, 1.5)})  # a person stands 20.7 m away
v = 50 / KMH
# two cars brake equally hard: contact if the gap in seconds is smaller than the reaction time. Speed of the difference at contact:
def bump(gap_s, T, v=v, a=7.0):
    gap, x1, x2, v1, v2, t, dt = gap_s * v, 0.0, 0.0, v, v, 0.0, 1e-4
    while v2 > 0:
        v1 = max(0, v1 - a * dt); v2 = max(0, v2 - (a if t >= T else 0) * dt)
        x1 += v1 * dt; x2 += v2 * dt; t += dt
        if x2 - x1 >= gap:
            return r(KMH * (v2 - v1), 0)
    return 0.0
show('bump_kmh', {f'gap {g} s, reaction {T} s': bump(g, T) for T in (0.5, 1.5) for g in (0.3, 0.5, 1.0, 1.5, 2.0)})

# ------------------------------------------------------------ C9.2 way during the take-over
show('takeover_way', {f'{t} s at {k} km/h': r(t * k / KMH, 0) for t in (1.97, 10, 25.75) for k in (60, 112.65)})

# ------------------------------------------------------------ C9.3 pixels, sight, indicator
f = 960 / tan(radians(30))
show('pixels', {d: [r(0.5 / d * f, 0), r(1.7 / d * f, 0)] for d in (10, 25, 50, 100, 200)})
prior, yes, no = 0.2, 0.9, 0.05
p1 = prior * yes / (prior * yes + (1 - prior) * no)
p2 = p1 * 0.7 / (p1 * 0.7 + (1 - p1) * 0.05)       # it also slows down: 70% of those who turn, 5% of the others
p0 = prior * (1 - yes) / (prior * (1 - yes) + (1 - prior) * (1 - no))
show('indicator', dict(signal=r(p1, 3), signal_and_slow=r(p2, 3), no_signal=r(p0, 3)))
show('speed_for_sight', {f'{d} m, {T} s': r(KMH * brentq(lambda v: v * T + v * v / 14 - d, 0, 60), 1) for d in (5, 10, 15, 20, 30) for T in (0.5, 1.5)})
show('see_for_gap', {g: [r(g * v, 2), r(g * 13.9, 2), up(g * 13.9)] for g in (4, 6, 8)})      # 50 km/h exactly; as in the program (13.9 m/s); rounded up

# ------------------------------------------------------------ G1 tyres: bicycle with slip
m, Iz, lf, lr, Cf, Cr = 1600.0, 2600.0, 1.2, 1.5, 90e3, 100e3   # both wheels of an axle together, N/rad
L = lf + lr
K = m / L * (lr / Cf - lf / Cr)                                  # rad per m/s^2
show('understeer', dict(K_rad=K, K_deg_per_g=r(degrees(K) * G, 2), v_char_kmh=r(KMH * sqrt(L / K), 0),
     steer_R100={k: r(degrees(L / 100 + K * (k / KMH) ** 2 / 100), 2) for k in (20, 50, 90)},
     share={k: r(1 / (1 + K * (k / KMH) ** 2 / L), 2) for k in (20, 50, 90, 120)},
     side_R100={k: r((k / KMH) ** 2 / 100, 2) for k in (20, 50, 90)}))
def yaw(v, delta=radians(1), T=3, dt=0.001):
    vy = w = 0.0; out = []
    for _ in range(int(T / dt)):
        af, ar = delta - (vy + lf * w) / v, -(vy - lr * w) / v
        Ff, Fr = Cf * af, Cr * ar
        vy += ((Ff + Fr) / m - v * w) * dt; w += (lf * Ff - lr * Fr) / Iz * dt
        out.append(w)
    return np.array(out)
J['yaw'] = {k: [r(degrees(x), 3) for x in yaw(k / KMH)[::50]] for k in (30, 90, 120)}
J['yaw_simple'] = {k: r(degrees(k / KMH * tan(radians(1)) / L), 3) for k in (30, 90, 120)}
print({k: (max(v), v[-1], J['yaw_simple'][k]) for k, v in J['yaw'].items()})

# ------------------------------------------------------------ G2 lane keeping: bend with R = 400 m at 90 km/h
def lane(v, k_e, k_h, ff, delay, R=400.0, T=8, dt=0.01, start=0.0):
    e, h, vy, w = start, 0.0, 0.0, 0.0; line = [0.0] * max(1, round(delay / dt)); out = []
    for i in range(int(T / dt)):
        rho = 1 / R if i * dt > 1 else 0.0
        line.append(-k_e * e - k_h * h + (ff * (L * rho + K * v * v * rho) if ff else 0.0)); d = line.pop(0)
        d = max(-0.3, min(0.3, d))
        af, ar = d - (vy + lf * w) / v, -(vy - lr * w) / v
        Ff, Fr = Cf * af, Cr * ar
        vy += ((Ff + Fr) / m - v * w) * dt; w += (lf * Ff - lr * Fr) / Iz * dt
        e += (vy + v * h) * dt; h += (w - v * rho) * dt
        out.append(e)
    return np.array(out)
V = 25.0
cases = {'feedback': (0.02, 0.4, 0, 0.0), 'with feedforward': (0.02, 0.4, 1, 0.0), 'feedforward, 0.3 s late': (0.02, 0.4, 1, 0.3), 'strong, 0.3 s late': (0.08, 0.6, 1, 0.3)}
res = {k: lane(V, *c) for k, c in cases.items()}
show('lane', {k: dict(largest=r(np.abs(x).max(), 2), end=r(x[-1], 2)) for k, x in res.items()})
J['lane_curves'] = {k: [r(q, 3) for q in np.clip(x, -3, 3)[::10]] for k, x in res.items()}

# ------------------------------------------------------------ G3 following: a column of ten cars
def column(T, a=1.5, b=2.0, s0=2.0, n=10, dt=0.02, v0=33.3, vset=25.0, seconds=120, late=0.0):
    se = (s0 + vset * T) / sqrt(1 - (vset / v0) ** 4)
    x = [-(se + 4.5) * k for k in range(n)]; vv = [vset] * n; low = [vset] * n; hist = []; track = []
    d = round(late / dt)
    for i in range(int(seconds / dt)):
        t = i * dt
        lead = -2.0 if 5 <= t < 7 else 1.0 if 7 <= t < 11 else 0.0
        hist.append((list(x), list(vv)))
        X, Vv = hist[max(0, len(hist) - 1 - d)]
        acc = [lead]
        for k in range(1, n):
            gap, dv = X[k - 1] - X[k] - 4.5, Vv[k] - Vv[k - 1]
            s = s0 + max(0, Vv[k] * T + Vv[k] * dv / (2 * sqrt(a * b)))
            acc.append(max(-7, a * (1 - (Vv[k] / v0) ** 4 - (s / max(gap, 0.1)) ** 2)))
        for k in range(n):
            vv[k] = max(0, vv[k] + acc[k] * dt); x[k] += vv[k] * dt; low[k] = min(low[k], vv[k])
        if i % 25 == 0:
            track.append([r(q * KMH, 1) for q in vv])
    return [r((vset - q) * KMH, 1) for q in low], track
for key, (T, a) in {'long': (2.0, 1.5), 'short': (0.8, 0.7)}.items():
    dip, tr = column(T, a); show('column_' + key, dict(T=T, a=a, dip=dip)); J['column_' + key]['track'] = tr
show('column_40', {name: [column(0.8, q, n=40, seconds=300)[0][k - 1] for k in (1, 10, 20, 30, 40)] for name, q in (('a0 = 0.7', 0.7), ('a0 = 0.3', 0.3))})   # cars 1, 10, 20, 30, 40
se = lambda v, T, s0=2.0, v0=13.9 * 1.0: (s0 + v * T) / sqrt(1 - (v / v0) ** 4)
show('idm_gap_40', r(se(40 / KMH, 1.5), 1))

# ------------------------------------------------------------ G4 polynomials of degree 5
show('quintic', {T: dict(a_side=r(10 / sqrt(3) * 3.5 / T ** 2, 2), v_side=r(15 / 8 * 3.5 / T, 2)) for T in (2, 3, 4, 5, 6)})

# ------------------------------------------------------------ G5 gaps
R, a_side, pick = 8.0, 3.0, 2.0
u = sqrt(R * a_side)
show('own_time', dict(turn_speed_kmh=r(u * KMH, 1), to_turn_speed=r(u / pick, 2), rest_to_50=r(v / pick, 1), way_to_50=r(v * v / 2 / pick, 0)))
show('eu_ttc', dict(merge=r((u + v) / 6 + 1.5, 2), merge_from_rest=r((0 + v) / 6 + 1.5, 2), cross=r(v / 6 + 1.5, 2), cross_30=r(30 / KMH / 6 + 1.5, 2)))


def eu_gap(va=50 / KMH, beta=3.0, rho=1.5):
    """The same rule for the whole joining of the taxi of the exercise: how far away must the car behind be at the moment of "go", if it keeps its
    speed va? As in C9_rides.below_eu(): time to collision along both paths, from the moment when a part of our car is in the lane"""
    from C9_rides import Ride, ttc

    def enough(metres):
        ride = Ride(1, flow=1); ride.cars = []; ride.next = 1e9
        other = type('Other', (), {})(); other.v = va
        while ride.v < va * 0.999 and ride.t < 60:
            ride.step(True)
            other.x = -metres - 2.25 + va * ride.t
            if ride.in_lane():
                t = ttc(ride, other)
                if t is not None and t < (ride.v + va) / (2 * beta) + rho:
                    return False
        return True

    lo, hi = 20.0, 300.0
    while hi - lo > 0.01:
        m = (lo + hi) / 2
        lo, hi = (lo, m) if enough(m) else (m, hi)
    return dict(metres=up(hi, 1), seconds=up(hi / va, 1))


def own_profile():
    """the taxi of the exercise on an empty road: time after "go", way, speed"""
    sys.path.append(str(HERE) + '/../webots_exercises/C9_take_the_gap/controllers/taxi')
    import traffic as t
    ride = t.Ride(1, flow=1); ride.cars = []; ride.next = 1e9
    out, side, vm = {}, 0.0, 0.0
    while ride.v < v * 0.99 and ride.t < 60:
        ride.step(True); ride.cars = []
        if t.BEFORE < ride.s < t.BEFORE + t.BEND * 1.5708:
            side = max(side, ride.v ** 2 / t.BEND)
        for q in (3.6, 5, 8, 9, 10, 11):
            if abs(ride.t - q) < 0.02:
                out[q] = [r(ride.s, 1), r(ride.v * KMH, 1)]
    return dict(way_and_kmh=out, seconds_to_99_percent=r(ride.t, 1), side=r(side, 2))


show('own_profile', own_profile())
show('eu_gap', eu_gap())
show('eu_gap_hard', eu_gap(beta=5.0))
show('eu_gap_quick', eu_gap(rho=0.8))
q = 700 / 3600
wait = lambda q, g: (exp(q * g) - 1) / q - g
show('wait_random', {g: r(wait(q, g), 1) for g in (3, 4, 5, 6, 7, 8)})
show('wait_random_flow', {n: r(wait(n / 3600, 6), 1) for n in (200, 400, 700, 1000, 1400)})
rng = np.random.default_rng(1)
def mc(q, g, n=20000):
    out = []
    for _ in range(n):
        t = 0.0
        while (h := rng.exponential(1 / q)) < g:
            t += h
        out.append(t)
    return np.mean(out)
show('wait_random_mc', r(mc(q, 6), 1))


def wait_shifted(shift, g=6.0, n=40000, mean=3600 / 700):
    """cars pass a point, one after the other at least `shift` seconds later: average wait for a gap of g seconds"""
    x = random.Random(1); new = lambda: shift - (mean - shift) * log(1 - x.random()); total = 0.0
    for _ in range(n):
        t, now = -60.0, 0.0
        while t < 0: t += new()
        while t - now < g:
            now = t; t += new()
        total += now
    return total / n
show('wait_at_least_1.5', r(wait_shifted(1.5), 1))

# ------------------------------------------------------------ G7 distance rules
def rss(vr, vf, rho, up, lo, hi):
    v2 = vr + rho * up
    return max(0, vr * rho + 0.5 * up * rho ** 2 + v2 ** 2 / 2 / lo - vf ** 2 / 2 / hi)
for k in (30, 50, 90, 120):
    q_ = k / KMH                    # all rounded up. At the exact number the cars still touch, with the same speed
    show(f'distance_{k}', dict(half_speed=k / 2, two_seconds=up(2 * q_), rss_exact=r(rss(q_, q_, 0.5, 2, 5, 8), 4), rss=up(rss(q_, q_, 0.5, 2, 5, 8)), rss_s=up(rss(q_, q_, 0.5, 2, 5, 8) / q_, 2),
         rss_equal=up(rss(q_, q_, 0.5, 2, 8, 8)), rss_careful=up(rss(q_, q_, 1.0, 2, 4, 9)), stand=up(rss(q_, 0, 0.5, 2, 5, 8))))

# ------------------------------------------------------------ G8 room in the lane
sd = 0.10 / norm.ppf(0.975)
show('place_tail', dict(sd=r(sd, 4), limit_in_sd=r(0.29 / sd, 2), per_billion=r(2e9 * norm.sf(0.29 / sd), 1)))
show('lane_room', dict(lane3_5=r((3.5 - 2.1) / 2, 2), lane3=r((3.0 - 2.1) / 2, 2), heading_half_degree=r(2.25 * tan(radians(0.5)), 3), drift_1s=r(13.9 * tan(radians(0.5)), 2)))

# ------------------------------------------------------------ G10 miles
def exact(x, conf=0.95):
    a = 1 - conf
    return (0 if x == 0 else chi2.ppf(a / 2, 2 * x) / 2, chi2.ppf(1 - a / 2, 2 * x + 2) / 2)
lo, hi = exact(2)
show('two_events', dict(count_range=[r(lo, 2), r(hi, 2)], expected=13.3, less=[r(100 * (1 - hi / 13.3), 0), r(100 * (1 - 2 / 13.3), 0), r(100 * (1 - lo / 13.3), 0)],
     luck_same=float(poisson.cdf(2, 13.3)), luck_half=r(poisson.cdf(2, 13.3 / 2), 3), luck_quarter=r(poisson.cdf(2, 13.3 / 4), 3)))
RATE = 1.58  # passenger vehicles in deadly crashes per 100 million miles, USA 2023 (Morgan 2026)
def test(expected, ratio):
    """With this expected number under the rate of people: largest count that is still rare enough (one-sided 5%, exact), and the chance to see so few"""
    k = int(poisson.ppf(0.05, expected))
    while k >= 0 and poisson.cdf(k, expected) > 0.05:
        k -= 1
    return k, (float(poisson.cdf(k, ratio * expected)) if k >= 0 else 0.0)


def need(ratio, power=0.8, conf=0.95):
    """The chance goes up and down like a saw, because counts are whole numbers. Gives the smallest expected number with a chance of 80%, and the
    number from which on the chance never falls below 80% again"""
    for k in range(20000):
        first = chi2.ppf(conf, 2 * (k + 1)) / 2
        if poisson.cdf(k, ratio * first) >= power:
            break
    last = max(m for m in np.arange(first, 2 * first + 20, 0.01) if test(m, ratio)[1] < power)
    return first, last


for name, rate, plan in (('miles', RATE / 100, (9500, 1400, 500)), ('airbag_miles', 1.77, (85, 12.5, 4.5))):          # events per million miles; numbers of the table
    out = {}
    for q, million in zip((0.8, 0.5, 0.2), plan):
        first, last = need(q)
        k, chance = test(million * rate, q)
        assert million * rate > last and chance >= 0.8
        out[f'{round(100 * (1 - q))}% better'] = dict(first_million=r(first / rate, 2), always_from_million=r(last / rate, 2), table_million=million,
                                                      expected=r(million * rate, 1), better_if_at_most=k, chance=r(chance, 3))
    show(name, out)
show('no_event_miles', r(-log(0.05) / RATE * 100, 0))
show('expected_339', r(339.1 * RATE / 100, 1))
show('years_100_cars', r(275e6 / (100 * 24 * 365 * 25), 1))
show('per_km', dict(usa=r(1.10 / 1.609344 * 10, 1), miles_per_death=r(100 / 1.10, 0), million_km_per_death_tr=r(1000 / 16.6, 0), million_km_per_death_us=r(1000 / (1.10 / 1.609344 * 10), 0)))
show('life_drive', r(1000 / 16.6 * 1e6 / 15000, 0))      # years with 15,000 km per year for 60 million km
json.dump(J, open(HERE / 'C9_numbers.json', 'w'), indent=1)
