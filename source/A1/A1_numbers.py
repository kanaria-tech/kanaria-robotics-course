"""Every number of lecture A1, computed again.   python3 A1/A1_numbers.py

Topic by topic, in the order of the slides. Numbers that come from a source (data sheet, IFR, RAND) are inputs here;
the source stands on the slide. Everything else is computed."""

import math

import numpy as np

rad = math.radians


def head(t):
    print('\n--', t)


# ---------------------------------------------------------------- A1.2
head('A1.2 the small robot (ROBOTIS e-Manual)')
R, L = 0.033, 0.160  # wheel radius and distance between the wheels, m
print('average power %.1f W' % (19.98 / 2.5))
print('top speed %.3f m/s at 6.67 rad/s' % (R * 6.67), '| in the exercise, 4.0 rad/s: %.3f m/s' % (R * 4))
print('wheel circumference %.1f cm, 6.67 rad/s = %.2f turns/s' % (200 * math.pi * R, 6.67 / 2 / math.pi))
print('turn on the spot at top speed %.2f rad/s, data sheet 2.84: %.1f %% less' % (2 * 0.22 / L, 100 * (1 - 2 * 0.22 / L / 2.84)))
print('in the exercise, 1.5 and -1.5 rad/s: %.1f deg/s, a quarter turn takes %.1f s' % (math.degrees(2 * R * 1.5 / L), rad(90) / (2 * R * 1.5 / L)))
print('rounds per second with a step of 64 ms: %.1f' % (1000 / 64), '| in two minutes: %d' % (120 / 0.064))
print('way driven in one round at 0.132 m/s: %.1f mm' % (R * 4 * 64))
for d in (0.5, 0.15):  # the program compares the length of the ray, so the edge of the slice lies at d sin(20 deg)
    print('40 of 360 distances: width of the slice of 40 degrees where all rays are %.2f m long: %.1f cm (robot 17.8 cm); between the two outermost rays, at 19.5 degrees: %.1f cm' % (d, 200 * d * math.sin(rad(20)), 200 * d * math.sin(rad(19.5))))
print('picture of A1.G4: the outermost ray meets the side of the box, 8 cm beside the middle, at %.3f m' % (0.08 / math.sin(rad(19.5))))
print('the back corner of the robot swings out to %.1f cm when it turns (collision boxes of the Webots model)' % (100 * max(math.hypot(0.032 + 0.135 / 2, 0.095 / 2), math.hypot(0.032 + 0.097 / 2, 0.137 / 2))))
print('front of the robot ahead of the scanner: %.1f cm' % (100 * (-0.032 + 0.135 / 2 + 0.03)))
for l, r in ((4, 4), (4, 5), (1, 1.5), (1.5, -1.5), (4, -2)):
    v, w = R * (l + r) / 2, R * (r - l) / L
    print('wheels', l, r, '-> v %.3f m/s, turn %.1f deg/s' % (v, math.degrees(w)), 'radius %.2f m' % (v / w) if w else 'straight')

head('A1.2 open loop: right wheel 3 % faster, 4 m; and experiment 4: 3 % slower, 10 s')


def drive(wl, wr, T, dt=0.001):
    x = y = th = 0
    for _ in range(int(round(T / dt))):
        v, w = R * (wl + wr) / 2, R * (wr - wl) / L
        x += v * math.cos(th) * dt
        y += v * math.sin(th) * dt
        th += w * dt
    return x, y, math.degrees(th)


w0 = 0.2 / R
print('open loop after 20 s: x %.2f m, off the line %.2f m, turned %.0f deg' % drive(w0, 1.03 * w0, 20))
print('experiment 4, model: x %.2f m, off the line %.3f m, turned %.1f deg  (measured in Webots: 14 cm, 13 deg)' % drive(4.0, 0.97 * 4.0, 10))

# ---------------------------------------------------------------- A1.3
head('A1.3 noise')
print('1 deg over 10 m: %.1f cm' % (1000 * math.sin(rad(1))), '| 2 deg over 5 m: %.1f cm' % (500 * math.sin(rad(2))))
b, s = rad(0.55), rad(2.1)  # constant part per metre (spread between robots), random part per square root of a metre
for d in (1, 2.5, 5, 10, 20):
    c, r = b * d**2 / 2, s * math.sqrt(d**3 / 3)
    print('  %4.1f m: constant part %5.1f cm, random part %5.1f cm, together %5.1f cm' % (d, 100 * c, 100 * r, 100 * math.hypot(c, r)))

head('A1.3 delay')
parts = [33, 50, 20, 10, 30]
T = sum(parts) / 1000
print('sum', sum(parts), 'ms;', ', '.join('%.2f m/s: %.0f cm' % (v, 100 * v * T) for v in (0.22, 1.5, 5, 50 / 3.6)))
print('experiment 3: 0.22 m/s x 1.28 s = %.1f cm; 30 cm from the scanner are %.1f cm from the front of the robot, so %.1f cm are left' % (100 * R * 6.67 * 1.28, 30 - 6.55, 30 - 6.55 - 100 * R * 6.67 * 1.28))
print('warehouse robot 1.5 m/s: blind %.2f m + braking at 1.5 m/s2 %.2f m = %.2f m' % (1.5 * T, 1.5**2 / 2 / 1.5, 1.5 * T + 1.5**2 / 2 / 1.5))


def delayed(K, tau, T=9.0, dt=0.0005):
    """dx/dt = K (1 - x(t - tau)), start at 0"""
    d = int(round(tau / dt))
    x = np.zeros(int(T / dt) + d + 1)
    for k in range(d, len(x) - 1):
        x[k + 1] = x[k] + dt * K * (1 - x[k - d])
    return x[d:]


for tau in (0, 0.15, 0.3, 0.6, 0.9):
    x = delayed(2, tau)
    print('  K 2, delay %.2f s: K tau %.2f, highest point %.2f, at the end %.2f' % (tau, 2 * tau, x.max(), x[-1]))
down = lambda x: math.floor(100 * x) / 100  # a limit must not be exceeded, so it is rounded down
print('no overshoot up to K tau = 1/e = %.3f (%.4f s, rounded down %.2f); stable up to pi/2 = %.3f (%.4f s, rounded down %.2f)' % (1 / math.e, 1 / math.e / 2, down(1 / math.e / 2), math.pi / 2, math.pi / 4, down(math.pi / 4)))

head('A1.3 contact')
print('needed friction, 1 kg, 12 N per finger: %.2f' % (9.81 / 24), '| weight %.1f N' % 9.81, '| 1 mm at 100 N/mm: 100 N')
print('mu 0.25 holds %.1f N, mu 0.60 holds %.1f N' % (24 * 0.25, 24 * 0.6), '| check yourself: 2 x 0.5 x F = 0.5 kg: F = %.1f N' % (0.5 * 9.81 / (2 * 0.5)))
print('with safety factor 2 and mu 0.6: %.1f N per finger' % (2 * 9.81 / (2 * 0.6)))

head('A1.3 rare events')
n, p = 1000, 0.01
pmf = [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)) for k in range(40)]
cdf = np.cumsum(pmf)
print('1000 attempts, 99 %%: expected %.0f, between %d and %d on 95 of 100 days, no failure at all: %.4f %%' % (n * p, np.searchsorted(cdf, 0.025), np.searchsorted(cdf, 0.975), 100 * pmf[0]))
for q in (0.9, 0.99, 0.999, 0.9999):
    print('  %.2f %%: %g failures a day' % (100 * q, 1000 * (1 - q)))
for m in (30, 50, 100, 300, 3000):
    print('  %4d tests without a failure: rule of three %.2f %%, exact %.2f %%' % (m, 300 / m, 100 * (1 - 0.05 ** (1 / m))))


def limit_with(failures, n):
    """the failure rate at which so few failures in n tests happen only 5 times out of 100"""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if sum(math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(failures + 1)) > 0.05 else (lo, p)
    return lo


print('  1000 tests with one failure: %.2f / n, with two: %.2f / n' % (1000 * limit_with(1, 1000), 1000 * limit_with(2, 1000)))
print('a 98 %% robot passes 100 tests in a row with chance %.0f %%, a 99 %% robot %.0f %%' % (100 * 0.98**100, 100 * 0.99**100))
print('RAND 2016: %.0f million miles, 100 cars day and night at 25 mph: %.1f years' % (-math.log(0.05) / 1.09e-8 / 1e6, 275e6 / (100 * 24 * 365 * 25)))
print('RAND update 2026, 1.58 cars in a deadly crash per 100 million miles: %.0f million miles' % (-math.log(0.05) / 1.58e-8 / 1e6))

# what "95 % confidence" means: the method gives a limit for every number of failures (n fixed before)
n, p = 100, 0.04
limits = [limit_with(k, n) for k in range(n)]
right = sum(math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n) if limits[k] >= p)
print('a robot that fails 4 times in 100: %.1f %% of all series of 100 tests have no failure; limit then %.2f %%, with one failure %.2f %%; the method is right in %.1f %% of the series' % (100 * (1 - p) ** n, 100 * limits[0], 100 * limits[1], 100 * right))
print('10 rooms without a failure: rule of three %.0f %%, exact %.0f %%' % (300 / 10, 100 * (1 - 0.05 ** (1 / 10))))

head('A1.3 long tasks')
print('0.95^20 = %.0f %%, 0.99^20 = %.0f %%, 0.98^30 = %.0f %%' % (100 * 0.95**20, 100 * 0.99**20, 100 * 0.98**30))
print('90 %% for 20 steps needs %.2f %% per step' % (100 * 0.9 ** (1 / 20)))
print('five steps with 0.9 each: independent %.3f; all fail together 0.9; exactly one fails in every bad job %.1f' % (0.9**5, 1 - 5 * 0.1))
print('one second try per step: %.4f per step, %.0f %% for 20 steps' % (1 - 0.05**2, 100 * (1 - 0.05**2) ** 20))

# ---------------------------------------------------------------- A1.4
head('A1.4 numbers of the IFR for 2025')
new, stock, china = 603307, 5079078, 354226
print('China %.0f %% of the new robots' % (100 * china / new), '| one new robot every %.0f s, %.0f a day' % (365 * 86400 / new, new / 365))
print('new industrial robots per humanoid sold: %.0f' % (new / 6900))
head('A1.4 payback, thousand euros, invented numbers')
for save in (50, 25):
    a = save - 8
    print('  saving %d: %.1f years simple' % (save, 100 / a), '| money costs 8 %%: %.1f years' % (-math.log(1 - 100 * 0.08 / a) / math.log(1.08)))
    print('    if the saving comes in evenly during the year: %.1f years' % (-math.log(1 - 100 * math.log(1.08) / a) / math.log(1.08)))
    y = worth = 0
    while worth < 100:
        y += 1
        worth += a / 1.08**y
    print('    if the saving comes on the last day of each year: paid after year', y)
print('  one day in ten without work: two shifts %.1f, one shift %.1f a year' % (50 * 0.9 - 8, 25 * 0.9 - 8))

# ---------------------------------------------------------------- A1.5
head('A1.5')
print('vacuum: 50 Wh / 2 h = %.0f W' % (50 / 2), '| 3 of 50 trials failed: %.0f %%' % (100 * 3 / 50))

# ---------------------------------------------------------------- A1.G7
head('A1.G7 the same rule, but the wheels need time to follow (lag 0.2 s)')


def lagged(K, tau, lag, T=40.0, dt=0.0005):
    """dx/dt = v, lag dv/dt = K (1 - x(t - tau)) - v"""
    d = int(round(tau / dt))
    x = np.zeros(int(T / dt) + d + 1)
    v = 0.0
    for k in range(d, len(x) - 1):
        v += dt * (K * (1 - x[k - d]) - v) / lag
        x[k + 1] = x[k] + dt * v
    return x[d:]


K, lag = 2.0, 0.2
w = math.sqrt((-1 + math.sqrt(1 + 4 * (K * lag) ** 2)) / 2) / lag  # frequency where the loop gain is one
limit = (math.pi / 2 - math.atan(w * lag)) / w
print('stable up to a delay of %.4f s, rounded down %.2f (without lag %.4f s)' % (limit, down(limit), math.pi / 2 / K))
for tau in (limit - 0.03, limit + 0.03):
    x = lagged(K, tau, lag)
    print('  check: delay %.2f s, swing in the first 10 s %.2f, in the last 10 s %.2f' % (tau, np.ptp(x[: int(10 / 0.0005)]), np.ptp(x[-int(10 / 0.0005) :])))

head('A1.G7 it looks only every h seconds and has no other delay: the error is multiplied by 1 - K h')
for h in (0.4, 0.6, 0.9, 1.1):
    print('  h = %.1f s: factor %.1f, %s' % (h, 1 - K * h, 'the error shrinks' if abs(1 - K * h) < 1 else 'the error grows'))
head('A1.G7 at most 1 m/s, the goal is 1 m away')
for way, tau in ((1, 0), (1, 0.7), (1, 0.9), (0.1, 0.9)):
    d = int(round(tau / 0.0005))
    x = np.zeros(int(60 / 0.0005) + d + 1)
    for k in range(d, len(x) - 1):
        x[k + 1] = x[k] + 0.0005 * max(-1, min(1, K * (way - x[k - d])))
    e = x[d:] - way
    print('  goal %.1f m away, delay %.1f s: the robot goes at most %.3f m too far in the first 5 s, at most %.3f m after 50 s' % (way, tau, e[:10000].max(), abs(e[-20000:]).max()))
