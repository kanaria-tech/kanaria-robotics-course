"""Every number of A3, part 1, computed again. Run: python3 A3/A3_part1_numbers.py
The numbers stand in the order of the slides. Values from data sheets are marked (sheet), the rest is calculated here."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math

import numpy as np

pi, rad, deg = math.pi, math.radians, math.degrees
c0, g = 299792458.0, 9.81


def head(t):
    print('\n--', t)


head('A3.1 encoder')
step = 360 / 4096
print('one step of 4096: deg', round(step, 4), 'rad', round(rad(step), 6))
print('wheel radius 33 mm: mm per step', round(rad(step) * 33, 4), ' arm 850 mm:', round(rad(step) * 850, 3), ' arm 500 mm:', round(rad(step) * 500, 3))
print('counts per metre of driving', round(1000 / (rad(step) * 33)), ' 16 slots x 4 =', 16 * 4, ' 12 rings =', 2**12)
print('gear 100: arm step mm', round(rad(step) * 850 / 100, 4))

head('A3.1 odometry, right wheel 1% larger, track 0.16 m, square 2 m')


def square(scale_r, b=0.16, L=2.0, n=4000):
    x = y = t = 0.0
    for _ in range(4):
        ds = L / n
        dl, dr = ds, ds * scale_r
        for _ in range(n):
            dt = (dr - dl) / b
            x += (dl + dr) / 2 * math.cos(t + dt / 2)
            y += (dl + dr) / 2 * math.sin(t + dt / 2)
            t += dt
        a = pi / 2  # the program turns the wheels by +- a*b/2
        dl, dr = -a * b / 2, a * b / 2 * scale_r
        t0, th = t, (dr - dl) / b
        R = (dl + dr) / 2 / th  # small shift of the middle while turning
        x += R * (math.sin(t0 + th) - math.sin(t0))
        y += -R * (math.cos(t0 + th) - math.cos(t0))
        t = t0 + th
    return math.hypot(x, y), deg(t) - 360


print('turn per metre: rad', 0.01 / 0.16, 'deg', round(deg(0.01 / 0.16), 2))
print('after 8 m: position error m, heading error deg', [round(v, 2) for v in square(1.01)])

head('A3.1 accelerometer')
for a in (20, 28, 30):
    print('tilt', a, 'along the floor g', round(math.sin(rad(a)), 3), 'upwards g', round(math.cos(rad(a)), 3))
print('push 0.6 g looks like a tilt of deg', round(deg(math.atan(0.6)), 1))
print('meal robot brakes from 1 m/s within 0.5 m: m/s2', 1 / (2 * 0.5), 'looks like a tilt of deg', round(deg(math.atan(1 / g)), 2))

head('A3.1 gyroscope, BMI088: offset up to 1 deg/s, noise 0.014 deg/s/sqrt(Hz), accelerometer offset 20 mg (sheet)')
print('offset 1 deg/s after 60 s: deg', 60, ' noise only after 60 s (1 sigma): deg', round(0.014 / math.sqrt(2) * math.sqrt(60), 3), '(without the factor 1/sqrt(2):', round(0.014 * math.sqrt(60), 3), ')', ' offset 0.5 deg/s after 120 s:', 0.5 * 120)
print('temperature 0.015 deg/s per K (sheet), 10 K warmer: deg/s', 0.15, 'after 60 s deg', 0.15 * 60)
b = 0.020 * g
print('20 mg = m/s2', round(b, 4), {t: round(0.5 * b * t * t, 2) for t in (1, 5, 10, 60)})
print('tilt wrong by 1 deg = m/s2', round(g * math.sin(rad(1)), 3), 'after 10 s m', round(0.5 * g * math.sin(rad(1)) * 100, 2))

head('A3.1 filter')
print('weights 0.99/0.01 at 100 Hz: time constant s', 0.99 / 0.01 / 100, ' steady error for offset 1 deg/s: deg', 0.99 / 0.01 / 100 * 1)
old, gy, dt, ac = 10.0, 5.0, 0.01, 13.0
print('one step: old 10, gyro 5 deg/s, acc 13 ->', round(0.99 * (old + gy * dt) + 0.01 * ac, 4), '  (0.99 *', old + gy * dt, '+ 0.01 * 13)')

head('A3.2 camera')
print('HD numbers', 1280 * 720 * 3, ' MB/s at 30', round(1280 * 720 * 3 * 30 / 1e6, 1), ' GB per hour', round(1280 * 720 * 3 * 30 * 3600 / 1e9))
print('delay 50..100 ms at 1 m/s: cm', 5, 10)

head('A3.2 stereo f = 700 px, b = 12 cm')
f, B = 700, 0.12
print('f*b', f * B, {z: round(f * B / z, 1) for z in (0.5, 1, 2, 2.2, 4, 5, 10)})
print('error for 0.25 px in cm', {z: round(z * z * 0.25 / (f * B) * 100, 2) for z in (1, 2, 4, 5, 10)})
print('exact at 10 m: d = 8.4 +- 0.25 ->', round(84 / 8.65, 3), round(84 / 8.15, 3))

head('A3.2 laser, time of flight')
print('3 m there and back ns', round(2 * 3 / c0 * 1e9, 2), ' 1 m', round(2 / c0 * 1e9, 2), ' 1 cm ps', round(0.02 / c0 * 1e12, 1), ' 15 m ns', round(30 / c0 * 1e9, 1))
print('LDS-02 (sheet: 2300 per s): at 10 turns per s points per turn', 230, 'angle deg', round(360 / 230, 2), 'gap at 3 m cm', round(rad(360 / 230) * 300, 1))
print('laser at 40 m on 10%, 70 m on 80%: energy law sqrt(8) =', round(math.sqrt(8), 2), ' sheet', 70 / 40)

head('A3.2 radar 77 GHz')
print('wavelength mm', round(c0 / 77e9 * 1000, 2), ' 10 m/s: kHz', round(2 * 10 / c0 * 77e9 / 1000, 2), ' 1 m/s: Hz', round(2 * 1 / c0 * 77e9, 0))

head('A3.2 ultrasonic')
print('speed of light / sound', round(c0 / 343), ' echo from 1 m ms', round(2 / 343 * 1000, 2), ' 4 m ms', round(8 / 343 * 1000, 1), ' 60 ms -> per second', round(1 / 0.06, 1))
v = lambda T: 331.3 * math.sqrt(1 + T / 273.15)
print('sound at 0, 20, 30 C', [round(v(T), 1) for T in (0, 20, 30)], ' 0 to 30 C: percent', round((v(30) / v(0) - 1) * 100, 1))
print('microseconds per cm', round(0.02 / 343 * 1e6, 1), ' wavelength at 40 kHz mm', round(343 / 40000 * 1000, 1), ' 8 waves last ms', 8 / 40, '= cm of sound', round(343 * 8 / 40000 * 100, 1))
print('cone 15 deg: width at 2 m, m', round(2 * 2 * math.tan(rad(7.5)), 2), ' at 1 m', round(2 * math.tan(rad(7.5)), 2))

head('A3.2 devices (sheets)')
print('D435i depth numbers per second', 1280 * 720 * 30, ' Mid-360: 200000, LDS-02: 2300, HC-SR04 at most', round(1 / 0.06))

head('A3.2 meal robot, 1 m/s')
print('stops within 0.5 m; thinks 0.2 s: needs m', 1 * 0.2 + 0.5, ' and s', 0.2 + 1.0, ' a person at 1.5 m/s comes closer by m', round(1.5 * 1.2, 2), ' together', round(0.7 + 1.8, 2))
print('at 2 m/s: m', 2 * 0.2 + 2.0**2 / 2, ' s', 0.2 + 2.0, ' person m', round(1.5 * 2.2, 2), ' together', round(2.4 + 3.3, 2))

head('A3.7 wrist')
print('0.5 kg: N', round(0.5 * g, 3), ' lever 12 cm: Nm', round(0.5 * g * 0.12, 3), ' back: kg', round(4.9 / g, 3), 'cm', round(0.59 / 4.9 * 100, 1))
print('question 8: 7.85 N, 1.2 Nm -> kg', round(7.85 / g, 2), 'cm', round(1.2 / 7.85 * 100, 1))

head('A3.8 satellites')
print('1 us m', round(c0 * 1e-6, 1), ' 1 ns cm', round(c0 * 1e-9 * 100, 1), ' 100 ns m', round(c0 * 1e-7, 1))
mu, Re = 3.986004418e14, 6378137.0
a = Re + 20180e3
T = 2 * pi * math.sqrt(a**3 / mu)
print('orbit: speed m/s', round(2 * pi * a / T), ' period h', round(T / 3600, 2), ' signal time ms, straight above', round(20180e3 / c0 * 1e3, 1))
vs, vg = 2 * pi * a / T, 2 * pi * Re / 86164.1
gr = (mu / Re - mu / a) / c0**2 * 86400e6
sr = -(vs**2 - vg**2) / 2 / c0**2 * 86400e6
print('relativity us per day: gravity', round(gr, 1), 'speed', round(sr, 1), 'sum', round(gr + sr, 1), ' km of distance per day', round((gr + sr) * 1e-6 * c0 / 1000, 1))
print('L1 wavelength cm', round(c0 / 1575.42e6 * 100, 2))

head('A3.8 dilution of precision: horizontal, vertical, position. Elevation and azimuth in degrees')


def dop(el, az):
    e, a_ = np.radians(el), np.radians(az)
    H = np.c_[-np.cos(e) * np.sin(a_), -np.cos(e) * np.cos(a_), -np.sin(e), np.ones(len(e))]
    Q = np.linalg.inv(H.T @ H)
    return [round(float(math.sqrt(q)), 2) for q in (Q[0, 0] + Q[1, 1], Q[2, 2], Q[0, 0] + Q[1, 1] + Q[2, 2])], np.sqrt(np.diag(Q)).round(2)


OPEN = ([75, 50, 45, 40, 35, 30, 25, 20], [30, 100, 200, 290, 340, 60, 150, 250])
STREET = ([75, 62, 50, 38, 55], [170, 8, 352, 5, 187])  # a street from south to north: only satellites near this line are visible
for n, s in (('open sky', OPEN), ('street canyon', STREET)):
    print(n, dop(*s), '(east, north, up, clock)')

head('A3.8 ultra-wideband')
print('10 cm = ns', round(0.1 / c0 * 1e9, 3), ' reply time 300 us, clocks differ by 20 ppm: error ns', 300e-6 * 20e-6 / 2 * 1e9, '= cm', round(300e-6 * 20e-6 / 2 * c0 * 100, 1))
for eR, eA in ((0, 20e-6), (-10e-6, 10e-6), (20e-6, 40e-6)):  # relative clock errors of robot and anchor, 10 m, replies of 300 us
    tof = 10 / c0
    R1, D1, R2, D2 = (2 * tof + 300e-6) * (1 + eR), 300e-6 * (1 + eA), (2 * tof + 300e-6) * (1 + eA), 300e-6 * (1 + eR)
    print('  clocks', eR, eA, ': two messages, error m', round(((R1 - D1) / 2 - tof) * c0, 3), ' three messages, mm', round(((R1 * R2 - D1 * D2) / (R1 + R2 + D1 + D2) - tof) * c0 * 1000, 2))
def ranges_and_height(els, az):
    return dop(els, az)[1][2]


print('open sky without the satellites below 40 deg: factor for the height', ranges_and_height(*[[v for v, e in zip(q, OPEN[0]) if e >= 40] for q in OPEN]), 'instead of', ranges_and_height(*OPEN))
for els in ([10] * 5, [50, 50, 50, 50, 80]):  # height and clock are separated by DIFFERENT heights in the sky, not by low satellites
    e, a = np.radians(els), np.radians([0, 90, 180, 270, 45])
    print('  elevations', els, 'rank of H (4 = everything can be calculated)', np.linalg.matrix_rank(np.c_[-np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), -np.sin(e), np.ones(5)]))
a = np.radians([-40, 0, 40])  # three satellites in one plane through the centre of the Earth: both places are on the ground
S3 = 26558 * np.c_[np.cos(a), np.sin(a), 0 * a]
print('three spheres, two places on the ground, 200 km apart: distances km', [np.linalg.norm(S3 - np.array([math.sqrt(6378**2 - 100**2), 0, z]), axis=1).round(2).tolist() for z in (100, -100)])
print('sign of N: 10.25 waves away, count begins at 0.25: N =', 0.25 - 10.25, ', 3 waves later', 3.25 - 13.25)
print('body or wall 1 us late = m', round(c0 * 1e-6))
print('phone to RTK factor', 4.9 / 0.01, ' RTK 10 km from the base: cm', 1 + 10 * 0.1)

head('Go deeper')
print('G1 speed from counts: 4096 steps, 1 ms: one count = rpm', round(60 / 4096 / 0.001, 2), ' rad/s', round(2 * pi / 4096 / 0.001, 3), ' 10 ms:', round(60 / 4096 / 0.01, 2))
print('G1 wheel 33 mm: one count per ms = m/s', round(rad(step) * 0.033 / 0.001, 4), ' max turn rate for 4 states sampled at 1 kHz, 64 counts: turns/s', round(1000 / 64, 1))
print('G5 phase camera 20 MHz: unambiguous m', round(c0 / 2 / 20e6, 2), ' 100 MHz', round(c0 / 2 / 100e6, 2), ' both together', round(c0 / 2 / 20e6, 2))
print('G7 range resolution m: B = 150 MHz', round(c0 / 2 / 150e6, 2), ' 1 GHz', round(c0 / 2 / 1e9, 3), ' 4 GHz', round(c0 / 2 / 4e9, 4))
lam = c0 / 77e9
print('G7 speed resolution for 20 ms m/s', round(lam / 2 / 0.02, 3), ' ramp 1 GHz in 50 us, target 30 m: beat kHz', round(2 * 30 / c0 * 1e9 / 50e-6 / 1e3), ' max speed, 50 us:', round(lam / 4 / 50e-6, 1))
print('G7 n antennas at half a wavelength, straight ahead / 60 deg to the side: 8:', round(deg(2 / 8), 1), round(deg(2 / 8 / 0.5), 1), ' 192:', round(deg(2 / 192), 2), round(deg(2 / 192 / 0.5), 2))
w = np.abs(np.fft.fft(np.hanning(512), 512 * 256)) ** 2
hw = 2 * np.argmax(w < w[0] / 2) / 256  # full width at half power, in steps of the map
print('A3.2 radar map: step 0.150 m and', round(lam / 2 / (512 * 60e-6), 4), 'm/s; a spot at half of its power', round(hw, 2), 'steps =', round(hw * c0 / 2 / 1e9, 3), 'm and', round(hw * lam / 2 / (512 * 60e-6), 3), 'm/s')
print('A3.2 walking past at 1 m/s, 3 m away: speed towards or away after 0, 1, 2, 4 s', [round(t / math.hypot(3, t), 2) for t in (0, 1, 2, 4)])
N = 160e-6 / math.sqrt(2) * 9.81  # accelerometer, x and y, m/s^2 per root hertz, as a random walk
print('G2 position from accelerometer noise after 60 s: m', round(N * math.sqrt(60**3 / 3), 2), ' offset 0.005 deg/s overtakes the angle noise after s', round((0.014 / math.sqrt(2) / 0.005) ** 2, 1))
print('G2 gyroscope noise at 50 Hz bandwidth: deg/s', round(0.014 * math.sqrt(50), 3))
print('G3 crossing of the two parts of the filter: Hz', round(1 / (2 * pi * 0.99), 3), ' period s', round(2 * pi * 0.99, 1), ' size of each', round(1 / math.sqrt(2), 2))
