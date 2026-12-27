"""All numbers of lecture C3, part 1: recomputed or read from the result files of the scripts. Run it after a change and compare with the slides.
python3 C3/C3_part1_numbers.py"""

import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
rd = lambda f: json.load(open(HERE + 'C3_part1_' + f + '.json'))
P = lambda *a: print('  ', *a)
CUP, OD, MD, CA, A2, DE = rd('cup_figures'), rd('object_detection'), rd('marker_detection'), rd('camera_numbers'), rd('animations_2d'), rd('deeper')
tan = lambda d: math.tan(math.radians(d))
f = 320 / tan(30)

print('PICTURE')
P('numbers per picture', 640 * 480 * 3, ' per second at 30 Hz, million', 640 * 480 * 3 * 30 / 1e6)
P('f of 640 pixels and 60 degrees', round(f, 1), ' ray at the edge longer than depth by', round(1 / math.cos(math.radians(30)), 3))
P('one pixel of the cup, red green blue', CUP['rgb'])
P('row', CUP['edge']['row'], 'jumps', CUP['edge']['jumps'])

print('CAMERA AND CUP')
for h, z in ((0.12, 0.74), (0.24, 1.48), (0.36, 2.22)):
    P(f'cup {h} m at {z} m ->', round(f * h / z, 1), 'pixels')
P('middle of the cup at pixel', round(CUP['middle']['u'], 1), round(CUP['middle']['v'], 1))
P('back: X', round(37 * 0.74 / 554, 3), 'Y', round(-90 * 0.74 / 554, 3), ' the same pixel at 1.48 m', round(37 * 1.48 / 554, 3), round(-90 * 1.48 / 554, 3))
P('check yourself 1:', round((500 - 320) * 3 / 554, 2))

print('FLOOR, camera 0.62 m high')
k = 0.62 * f
for r in (120, 70):
    P(f'{r} pixels under the horizon:', round(k / r, 2), 'm, one pixel', round((k / (r - 1) - k / r) * 100, 1), 'cm')
P('nod of 1 degree', round(f * tan(1), 1), 'pixels; 4.91 m becomes', round(k / 80, 2), 'or', round(k / 60, 2))
P('check yourself 2:', round(0.4 * 554 / 100, 2))

print('STEREO, lenses 0.12 m apart')
P('shift of the cup', round(f * 0.12 / 0.74, 1), ' found', CUP['search']['cup']['best'], '->', round(554 * 0.12 / CUP['search']['cup']['best'], 3), 'm; true depth there', round(CUP['search']['cup']['z'], 3))
P('wall: best shift', CUP['search']['wall']['best'], 'true', round(CUP['search']['wall']['true'], 1), 'cost from', round(CUP['search']['wall']['min'], 1), 'to', round(CUP['search']['wall']['max'], 1))
s = CA['stereo']
P('answers', round(s['valid'] * 100), '%; right', round(s['good_of_valid'] * 100), '%; usable', round(s['good'] * 100), '%')

print('MARKER, 0.16 m')
for z in (1, 2, 3, 5):
    a = next(r for r in MD['acc'] if r[0] == z)
    P(z, 'm:', round(f * 0.16 / z, 1), 'pixels; median error of distance', a[3], 'cm, sideways', a[4], 'cm; angle half', a[5], ', 9 of 10', a[6], '; distance 9 of 10', round(a[7], 1), 'sideways 9 of 10', round(a[8], 1), ', worse than 1 cm sideways:', a[9], 'of 60')
P('pose animation', MD['pnp'])
P('edges at 0.5 m, 30 degrees', {q: round(v, 2) for q, v in CUP['edges'].items()}, ' angle from the rounded numbers', round(math.degrees(math.asin((554 * 0.16 / 164 - 554 * 0.16 / 193) / 0.16)), 1))
P('guess, compare, move: errors', [round(v, 1) for v in CUP['poses']['err']], 'distance', [round(v, 2) for v in CUP['poses']['z']])
P('flip: pixels between +25 and -25 degrees', A2['flip'])
P('30 pixels at 5 m need', round(30 * 5 / 554, 3), 'm; 45 pixels', round(45 * 5 / 554, 3), 'm (a needed size is rounded up: 28 and 41 cm); patterns 2^16 =', 2**16)
P('check yourself 3:', round(554 * 0.2 / 50, 2), round(554 * 0.1 / 50, 2))

print('MOVEMENT')
P('matching', CA['match'], ' right pairs before the vote', DE['ratio']['SIFT']['cross'])
r = A2['ransac']
P('RANSAC', r['true'], 'of', r['n'], 'on the line, votes', r['best'], ' slope errors', round(r['slope_err_ransac'], 2), round(r['slope_err_ls'], 1))
p2 = 26 / 56 * 25 / 55
P('both points good', round(p2, 3), ' 12 tries all fail', round((1 - p2) ** 12, 3), ' 30 tries', round((1 - p2) ** 30, 5))
P('sideways 1 cm: point at 1 m', round(f * 0.01, 1), 'pixels, at 10 m', round(f * 0.001, 2))
P('time to contact', A2['ttc'], ' check yourself 5:', 80 / 16)
v = CA['vo']
P('visual odometry', {q: round(x, 3) for q, x in v.items()}, ' error in % of the way', round(100 * v['end'] / v['L'], 2))

print('DETECTOR')
P('guesses 640:', 80**2 + 40**2 + 20**2, ' 416:', 52**2 + 26**2 + 13**2)
for n in ('nano', 'tiny', 's'):
    t, w = OD['size'][n]['at']['0.3']
    P(n, 'found', t, 'wrong', w, 'recall', round(100 * t / 150), 'precision', round(100 * t / (t + w)), 'ms', round(OD['size'][n]['ms'], 1), ' way at 1 m/s', round(OD['size'][n]['ms'] / 10, 1), 'cm')
P('scores in the threshold scene', [(a, round(100 * b)) for a, b, _ in OD['thr']])
P('cup at the table', CUP['box'])
P('spoiled pictures', OD['spoil'])
P('IoU of a shift of 0.1, 1/3, 0.6:', [round((1 - q) / (1 + q), 2) for q in (0.1, 1 / 3, 0.6)])
P('box to place, cup', {q: (round(x, 3) if not isinstance(x, list) else x) for q, x in CUP['cup_depth'].items()})
P('place of the cup', {q: round(x, 3) for q, x in CUP['cup_place'].items()}, ' from the size', round(554 * 0.12 / 101, 2))
P('other things', {q: {a: round(b, 2) for a, b in x.items()} for q, x in OD['trap'].items()} if isinstance(OD.get('trap'), dict) else OD.get('trap'))
P('free floor', OD['free'])
P('check yourself 7:', 45 / 50, 45 / 60)

print('EXERCISE, camera 320 x 240, 60 degrees')
F = 160 / tan(30)
P('F', round(F, 1), ' with F = 200 it stops at', round(F / 200 * 0.305, 3), ' with TAG = 0.24 it wants', round(0.30 / 1.5, 2), ' marker fills the picture at', round(F * 0.16 / 240, 3), 'm; white paper (0.24)', round(F * 0.24 / 240, 3))
P('the upper edge of the marker (0.12 m above the lens) leaves the picture at', round(F * 0.12 / 120, 3), 'm; at 0.28 m it is', round(F * 0.12 / 0.28), 'pixels above the middle')
P('edges measured as 15 and 16 pixels: sine', round(F * (1 / 15 - 1 / 16), 2), ', so asin needs the limits')

print('GO DEEPER')
P('G1 distortion in the corner', round(DE['dist']['corner'], 1), 'pixels, half way', round(DE['dist']['half'], 1))
[P('G1', [round(x, 2) if isinstance(x, float) else x for x in q]) for q in DE['calib']]
P('G2 eigenvalues and R', DE['corner'])
P('G2 tracking', DE['track'])
P('G3', DE['ratio'])
P('G4', DE['epi'])
P('G4 the vote of the main slides', DE['fund'])
P('G1 real tilt of the board', DE['tilt'])
P('G4 triangulation', DE['tri2'])
x1, y1, x2 = round((343 - 399.5) / 505, 3), round((395 - 279.5) / 505, 3), round((394.4 - 399.5) / 505, 4)  # rounded as printed
P('G4 example', round(x1, 3), round(y1, 3), round(x2, 4), ' Z', round((1.090 - x2 * -0.343) / (x2 * (0.257 * x1 + 0.966) - (0.966 * x1 - 0.257)), 2))
P('G5 error of 0.25 pixels in mm', {q: round(x * 1000, 1) for q, x in DE['dz'].items()}, DE['tri'], DE['match3'])
P('G6 valleys', DE['valley'], 'tries', DE['tries'])
P('G6 tries for 34 percent right pairs and 4 points', math.ceil(math.log(0.01) / math.log(1 - 0.34**4)))
P('G9', DE['ap'], DE['boot'])
P('G9 groups of scores', [(a, b, n, t, round(100 * t / n), round(100 * m)) for a, b, n, t, m in OD['cal']])

print('G7 motion field: formula against a small movement')
rng = np.random.default_rng(0)
worst = 0
for _ in range(100):
    X = np.array([*rng.uniform(-1, 1, 2), rng.uniform(1, 5)])
    v, w = rng.uniform(-1, 1, 3), rng.uniform(-1, 1, 3)
    x, y = X[:2] / X[2]
    dt = 1e-6
    X2 = X - dt * (v + np.cross(w, X))
    num = (X2[:2] / X2[2] - X[:2] / X[2]) / dt
    form = np.array([(-v[0] + x * v[2]) / X[2] + x * y * w[0] - (1 + x * x) * w[1] + y * w[2], (-v[1] + y * v[2]) / X[2] + (1 + y * y) * w[0] - x * y * w[1] - x * w[2]])
    worst = max(worst, np.abs(num - form).max())
P('largest difference', worst)

print('G7 drift: 2000 straight drives, steps of 5 cm, each step: 1 mm error of the length, 0.1 degree error of the angle')
rng = np.random.default_rng(1)
n = 2000
a = np.cumsum(np.radians(0.1) * rng.normal(size=(n, 2000)), 1)
l = 0.05 + 0.001 * rng.normal(size=(n, 2000))
along, side = np.cumsum(l * np.cos(a), 1), np.cumsum(l * np.sin(a), 1)
DR = {m: (float(np.std(np.cumsum(l, 1)[:, int(m * 20) - 1])), float(np.std(side[:, int(m * 20) - 1]))) for m in (5, 10, 20, 50, 100)}
for m, (e1, e2) in DR.items():
    P(f'after {m} m: from the lengths {100*e1:.1f} cm, sideways from the angles {100*e2:.0f} cm')
P('growth of the sideways error from 10 m to 100 m: factor', round(DR[100][1] / DR[10][1], 1), ' 10^1.5 =', round(10**1.5, 1), '; lengths', round(DR[100][0] / DR[10][0], 1), ' 10^0.5 =', round(10**0.5, 1))

print('G10 scale and shift from two known distances')
s_, t_ = np.linalg.solve([[0.8, 1], [0.4, 1]], [1 / 1.0, 1 / 4.0])
P('s', s_, 't', t_, ' network value 0.5 is', round(1 / (0.5 * s_ + t_), 2), 'm')
print('G9 best threshold: mower, a miss costs 100 times a false alarm', round(1 / 101, 3), '; tomato, a false alarm costs 4 times a miss', 4 / 5)

print('MASKS: loss and overlap for 100 pixels, one of them cable, the network says 1% cable everywhere')
ln = math.log
P('every pixel the same', round((-ln(0.01) - 99 * ln(0.99)) / 100, 3), ' cable 50 times', round((-50 * ln(0.01) - 99 * ln(0.99)) / 149, 2), ' overlap', round(1 - 0.02 / 1.01, 2), ' with 1 above and below', round(1 - 1.02 / 2.01, 2))
print('MASKS: the summary of the trainings, calculated again (C3_part1_masks_table.py)')
sys.path.insert(0, HERE)
from C3_part1_masks_table import table

RES = rd('masks_numbers')
P('same as in the file:', json.loads(json.dumps(table(RES))) == RES['summary'])
