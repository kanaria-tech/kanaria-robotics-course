"""Every number of A3, part 2, computed again. Run: python3 A3/A3_part2_numbers.py
The numbers stand in the order of the slides. Values from data sheets are marked (sheet), the rest is calculated here."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, statistics

import numpy as np

from A3_part2_model import *

pi, rad, deg = math.pi, math.radians, math.degrees


def head(t):
    print('\n--', t)


head('The number 0.59')
b = balance()
print('nine values', NINE, 'sorted', sorted(NINE))
print('true distances', nine_truth(), ' noise', [round(v - OFFSET - t) for v, t in zip(NINE, nine_truth())])
print('median', b['number'], ' mean', round(sum(NINE) / 9, 1), ' mean without the dust', round((sum(NINE) - 241) / 8, 1))
print('balance', b)
assert b['truth'] + b['sensor'] + b['filter'] + b['offset'] + b['noise'] == b['number'] == 590
print('corrected mm', b['number'] - OFFSET - SPEED * (SENSOR_DELAY + FILTER_DELAY))
print('age of the third value, the one that the median took: ms', SENSOR_DELAY + 6 * PERIOD, ' its own noise', 590 - OFFSET - nine_truth()[2])
print('always there at 0.5 m/s: mm', OFFSET + 0.5 * 100, ' braking distance at 0.5 m/s, 2 m/s2: mm', 1000 * 0.5**2 / (2 * 2))
print('the drive of the opening animation stops at mm', round(counter_drive(9)[0][-1]), ' corrected', round(counter_drive(9, True)[0][-1]))
for c_ in (False, True):
    L = [max(0, counter_drive(s, c_, lecture=False)[0][-1]) for s in range(2000)]
    print('   2,000 other drives', '(corrected)' if c_ else '', ': on average mm', round(statistics.mean(L)), '+-', round(statistics.stdev(L)), ' smallest', round(min(L)), ' share below 2 mm %', round(100 * sum(x < 2 for x in L) / 2000, 1))

head('A3.3 sampling')
print('wheel: degrees per picture', 9 / 10 * 360, ' the other way', 360 - 324)
for f, fs in ((9, 10), (190, 200), (100, 30), (180, 200)):
    k = round(f / fs)
    print(f'{f} Hz seen {fs} times per second: {abs(f-k*fs)} Hz')
print('meal robot: mm between two values', SPEED * PERIOD)
print('part 1: laser every 16 ms at 2 m/s: mm', 32)

head('A3.3 steps')
print('3 bits:', 2**3, ' 10 bits:', 2**10, ' 12:', 2**12, ' 16:', 2**16)
print('5 V, 10 bits: mV', round(5000 / 1024, 2), ' LM35 10 mV per degree (sheet): degrees per step', round(5000 / 1024 / 10, 2), ' 12 bits 3.3 V: mV', round(3300 / 4096, 2))
print('our sensor: 4.096 m / 4096 steps = mm', 4096 / 4096, ' noise in steps', SIGMA)
print('delta / sqrt(12) mm', round(1 / math.sqrt(12), 2), ' with noise together', round(math.hypot(15, 1 / math.sqrt(12)), 3))
for q in (1, 10, 52):
    print('   step', q, 'mm: rms', round(q / math.sqrt(12), 1), 'total', round(math.hypot(15, q / math.sqrt(12)), 1))
print('step that adds 1% to 15 mm of noise: mm', round(15 * math.sqrt(12) * math.sqrt(1.01**2 - 1), 1))

head('A3.3 noise and filters')
v = standing()
print('stand still at 500: mean', round(v.mean()), 'median', round(np.median(v)), 'sd', round(v.std(ddof=1)), 'min', round(v.min()), 'max', round(v.max()))
good = v[v > 460]
print('dust values', len(v) - len(good), 'of', len(v), ' sd without dust', round(good.std(ddof=1), 1), ' mean without dust', round(good.mean(), 1))
print('mean of N, noise mm', {n: round(15 / math.sqrt(n), 1) for n in (1, 4, 9, 25, 41, 100)})
r = np.random.default_rng(3)
g = r.normal(size=(200000, 9)) * 15
print('median of 9 values, noise mm', round(np.median(g, 1).std(), 2), ' mean of 9', round(g.mean(1).std(), 2))
print('delay of N values ms', {n: (n - 1) / 2 * PERIOD for n in (9, 21, 41)}, ' mm at 0.5 m/s', {n: (n - 1) / 2 * PERIOD * SPEED for n in (9, 41)})
print('41 values, sensor + filter: ms', 60 + 200, ' mm', 260 * 0.5, ' plus offset', 260 * 0.5 + 35, 'of target 100')
y, L = 600.0, []
for x in (500, 500, 500, 500, 500):
    y += 0.2 * (x - y)
    L.append(round(y, 1))
print('low-pass alpha 0.2 from 600 to 500:', L)
print('same noise as N values: alpha = 2/(N+1):', {n: round(2 / (n + 1), 3) for n in (9, 41)}, ' delay in steps (1-a)/a', round((1 - 0.2) / 0.2, 1))
print('mean delay of a median of 9 and 41 on a ramp is the middle value: 4 and 20 steps')

head('A3.4 buses')
print('UART 115200 8N1: bytes per second', 115200 / 10, ' distance of 2 bytes, 100 per s: % of the line', round(100 * 2 * 10 * 100 / 115200, 1))
print('letter S', bin(ord('S')), hex(ord('S')))
for s in (0, 2, 8):
    print('CAN frame', s, 'bytes: bits at most', can_bits(s), ' extended', can_bits(s, True), ' without stuffing', 34 + 8 * s + 13, ' stuff bits: bound', (34 + 8 * s - 1) // 4, ' with the fixed bits', can_stuff_bits(s))
C = can_bits(8)
print('most urgent message: waits', C, 'us for the running frame, own frame', C, ' together', 2 * C, 'us at 1 Mbit/s;', 4 * C, 'us at 500 kbit/s')
for f in (250, 500, 1000):
    print('6 motors x 2 messages x', f, '/s: load %', round(100 * 12 * f * C / 1e6, 1))
MSG = [('Emergency stop', 1, 10000)] + [(f'Motor {i+1}', 8, 2000) for i in range(6)] + [('Battery', 8, 100000)]
R = can_response(MSG)
S = can_simulate(MSG, seconds=60)
print('load %', round(100 * sum(can_bits(m[1]) / m[2] for m in MSG), 1))
for (n, B, w, Rm, T), q in zip(R, S):
    print(f'   {n:15s} blocking {B:.0f}  waits {w:.0f}  arrives after {Rm:.0f} us at the latest, period {T} us, seen in 60 s of simulation {q:.0f}')
M2 = [('Emergency stop', 1, 10000)] + [(f'Motor {i+1} order', 8, 2000) for i in range(6)] + [(f'Motor {i+1} answer', 8, 2000) for i in range(6)] + [('Battery', 8, 100000)]
R2 = can_response(M2)
S2 = can_simulate(M2, seconds=60)
print('12 motor messages, load %', round(100 * sum(can_bits(m[1]) / m[2] for m in M2), 1))
for (n, B, w, Rm, T), q in zip(R2, S2):
    print(f'   {n:15s} blocking {B:.0f}  waits {w:.0f}  at the latest {Rm:.0f} us, period {T}, simulation {q:.0f}')
print('data rates kbit/s: joint', 16 * 1000 / 1e3, 'IMU', 6 * 16 * 1000 / 1e3, 'LDS-03 (4000/s x 24 bits)', 4000 * 24 / 1e3, 'Mid-360 (200,000 x 14 bytes)', 200000 * 14 * 8 / 1e3, 'depth', 1280 * 720 * 16 * 30 / 1e3, 'colour', 1280 * 720 * 24 * 30 / 1e3)
print('colour camera / joint', 1280 * 720 * 24 * 30 / 16000, ' our distance sensor kbit/s', 16 * 100 / 1e3)

head('A3.4 driver')
print('590 =', hex(590), ' low byte', hex(590 & 255), 590 & 255, ' high byte', hex(590 >> 8), 590 >> 8)
sw = (590 & 255) << 8 | 590 >> 8
print('swapped:', hex(sw), sw, 'mm')
print('-5 as two bytes', hex(-5 & 0xFFFF), 'read without sign', -5 & 0xFFFF)
z = 0x0555
print('accelerometer 0x0555 =', z, ' g', round(z / 32768 * 24, 3), ' m/s2', round(z / 32768 * 24 * 9.81, 2), ' swapped', hex(0x5505), round(0x5505 / 32768 * 24, 1), 'g')

head('A3.5 calibration')
bb, ss = (1.03 + -0.99) / 2, (1.03 - -0.99) / 2
print('accelerometer b', round(bb, 3), 's', round(ss, 3), ' third position', round((0.02 - bb) / ss, 3))
f, cx = 656, 494
print('pixel 800: X/Z', round((800 - cx) / f, 3), ' degrees', round(deg(math.atan((800 - cx) / f)), 1), ' at 1.2 m: m', round((800 - cx) / f * 1.2, 2))
print('half size: f', f / 2, ' cx (pixel centres)', (cx + 0.5) / 2 - 0.5, ' forgotten f: pixel 400 gives', round((400 - 494) / 656, 3), 'instead of', round((400 - 246.75) / 328, 3))
print('2 degrees at 3 m: cm', round(300 * math.tan(rad(2)), 1), ' at 1 m', round(100 * math.tan(rad(2)), 1))

head('A3.6 time')
for n, v_, d in (('box on the belt', 0.5, 0.2), ('meal robot', 0.5, 0.1), ('walking person', 1.4, 0.15), ('car 50 km/h', 50 / 3.6, 0.1)):
    print(n, 'cm', round(100 * v_ * d, 1))
w = 90
print('turning 90 deg/s, 0.1 s: deg', w * 0.1, ' at 1, 3, 5 m: cm', [round(100 * 2 * d * math.sin(rad(w * 0.1) / 2), 0) for d in (1, 3, 5)], ' arc', [round(100 * d * rad(9)) for d in (1, 3, 5)])
print('delay budget', [10, 25, 20, 45, 15, 20], sum([10, 25, 20, 45, 15, 20]), ' stamp on arrival is late by', 5 + 25, 'network share', round(45 / 135, 2))
print('30 pictures per second: ms', round(1000 / 30, 1), ' one picture later at 4 m/s: cm', round(400 / 30, 1))
print('20 ppm: ms per hour', 20e-6 * 3600 * 1e3, ' s per day', round(20e-6 * 86400, 2), ' m at 2 m/s', round(20e-6 * 86400 * 2, 1), ' at 0.5 m/s', round(20e-6 * 86400 * 0.5, 2))
t1, t2, t3, t4 = 1000, 1503, 1600, 1103
print('clocks: offset', ((t2 - t1) - (t4 - t3)) / 2, ' delay', ((t2 - t1) + (t4 - t3)) / 2)
print('interpolation: 2.400 m at 0.300 s, 2.405 m at 0.310 s')
from bisect import bisect


def position(t, times=(0.300, 0.310), xs=(2.400, 2.405)):  # the program of slide 64 and of the chapter
    if times[0] <= t <= times[-1]:
        i = min(bisect(times, t), len(times) - 1)
        a, b = times[i - 1], times[i]
        return xs[i - 1] + (t - a) / (b - a) * (xs[i] - xs[i - 1])


print('  ', {t: position(t) for t in (0.299, 0.300, 0.304, 0.310, 0.311)})
print('rolling: laser 10 turns/s, 1 m/s: cm per turn', 10)
print('stereo 5 ms, 1 m/s: mm', 5, ' f 700, 2 m: px', 700 * 0.005 / 2, ' true shift px, 12 cm', 700 * 0.12 / 2, ' %', round(100 * 1.75 / 42, 1), 'cm', round(200 * (1 / (1 - 1.75 / 42) - 1), 1))

head('A3.9 data sheet')
print('LDS-03 (sheet: 4000 per s, 10 turns per s): per turn', 4000 / 10, ' deg', 360 / 400)
for d in (1, 2, 3, 5):
    print('   gap at', d, 'm: cm', round(100 * d * rad(0.9), 1), ' hits of a 3 cm leg on average', round(3 / (100 * d * rad(0.9)), 2))
down = lambda v, n: math.floor(v * 10**n) / 10**n  # what is allowed is rounded down
print('   3 cm leg always hit up to m', down(0.03 / rad(0.9), 2), ' three points always up to', down(0.03 / (3 * rad(0.9)), 2))
for turns in (9, 10, 11):
    print('   ', turns, 'turns per second: one point every', round(360 * turns / 4000, 2), 'degrees, a new turn every', round(1000 / turns), 'ms')
print('10,000 h at 8 h per day: years', round(10000 / 8 / 365, 1), ' LDS-02 1000 h: days', 1000 / 8)
print('LDS-03 +-20 mm beyond 1 m')
c = lambda T: 331.3 * math.sqrt(1 + T / 273.15)
print('speed of sound 20, 10 C', round(c(20), 1), round(c(10), 1), ' % ', round(100 * (c(20) / c(10) - 1), 2), ' at 2 m: cm', round(200 * (c(20) / c(10) - 1), 1))
print('1 sigma: share outside', round(1 - math.erf(1 / math.sqrt(2)), 3), ' 2 sigma', round(1 - math.erf(2 / math.sqrt(2)), 3), ' of 200,000 points', round(200000 * (1 - math.erf(1 / math.sqrt(2)))))
for v_ in (0.5, 1, 2):
    print('must see at', v_, 'm/s: reaction', v_ * 0.2, 'braking', v_ * v_ / 2, 'reserve 0.3, together', round(v_ * 0.2 + v_ * v_ / 2 + 0.3, 2))

head('Check yourself')
print('21 values, 5 ms:', 10 * 5, 'ms;  20 mV per cm, 10 bits, 5 V:', round(5000 / 1024 / 20, 2), 'cm;  1.05 at 1, 2.06 at 2: scale', round(2.06 - 1.05, 2), 'offset', round(1.05 - 1.01, 2))
print('CAN 500 kbit/s, frame of 135 bits: wait us', 135 * 2, 'arrives', 135 * 4)
print('24 and -16: offset', (24 + 16) / 2, 'delay', (24 - 16) / 2, ';  1.5 m/s, 0.3 s, 1.5 m/s2:', round(1.5 * 0.3 + 1.5**2 / 3, 2))

head('G19 uncertainty of 0.505 m, mm')
# the robot drives, 5 mm from one value to the next, and 3% of the values are dust
_q = np.random.default_rng(12)
_x = _q.normal(size=(400000, 9)) * SIGMA + 5.0 * np.arange(4, -5, -1) - (_q.random((400000, 9)) < 0.03) * _q.uniform(150, 500, (400000, 9))
noise_drive = np.median(_x, axis=1)
med = noise_drive.std()
print('median of nine: at rest without dust', round(np.median(g, 1).std(), 2), ' driving, with dust', round(med, 2), ' its mean', round(noise_drive.mean(), 2))
_a = np.argsort(_q.normal(size=(400000, 9)) * SIGMA + 5.0 * np.arange(4, -5, -1), axis=1)[:, 4]
print('age of the value that the median chooses: mean', round(float((8 - _a).mean() * 10), 1), 'ms, standard deviation', round(float((8 - _a).std() * 10), 1))
U = [('noise after the median', med), ('offset: 1000 values', 1.2533 * 15 / math.sqrt(1000)), ('tape measure +-2', 2 / math.sqrt(3)), ('delay +-10 ms', 10 * 0.5 / math.sqrt(3)), ('speed +-2%', 0.02 * 50 / math.sqrt(3)), ('step', 1 / math.sqrt(12))]
for n, q in U:
    print('  ', n, round(q, 2))
uc = math.sqrt(sum(q * q for _, q in U))
print('together', round(uc, 1), ' times 2', round(2 * uc, 1), ' worst case of the limits', 2 + 5 + 1 + 0.5)

print('\n---- G11: filter in front of the converter, cutoff 40 Hz, vibration 190 Hz')
from scipy import signal as _sig

for n in (1, 2, 4):
    b_, a_ = _sig.butter(n, 2 * math.pi * 40, analog=True)
    w_, h_ = _sig.freqs(b_, a_, [2 * math.pi * 0.01, 2 * math.pi * 0.02, 2 * math.pi * 190])
    ph = np.unwrap(np.angle(h_[:2]))
    print(f'order {n}: leaves 1/{1/abs(h_[2]):.1f}, delay of slow signals {-(ph[1]-ph[0])/(w_[1]-w_[0])*1000:.1f} ms')

print('\n---- G19: 0.505 checked by drawing lots, 400,000 times')
_r = np.random.default_rng(12)
_n = 400000
_noise = noise_drive - noise_drive.mean()
_u = lambda a: _r.uniform(-a, a, _n)
_parts = dict(noise=_noise, offset=_r.normal(size=_n) * 0.59, tape=_u(2), delay=_u(5), speed=_u(1), step=_u(0.5))
_all = sum(_parts.values())
print({k: round(float(v.std()), 2) for k, v in _parts.items()}, 'together', round(float(_all.std()), 2), ' 95% lie within', round(float(np.quantile(abs(_all), 0.95)), 1), 'mm; within two standard uncertainties:', round(float((abs(_all) < 2 * _all.std()).mean()), 3))
print('shares of the sum of squares %:', {k: round(100 * float(v.var() / _all.var()), 1) for k, v in _parts.items()})
print('without delay uncertainty', round(math.sqrt(_all.var() - _parts['delay'].var()), 2), ' median of 9 -> mean of 9 without dust', round(math.sqrt(_all.var() - _noise.var() + 25), 2))
print('G18: 20 ppm in 1 h', 20e-6 * 3600e3, 'ms; rate known to 0.1 ppm', 0.1e-6 * 3600e3, 'ms; asymmetry 80 us ->', 80 / 2, 'us')
