"""All numbers of lecture A0, calculated again.   .venv/bin/python A0/A0_numbers.py
The slide titles are named before each block. The exercise is A0_pencil_arm; its functions are repeated in A0_arm.py."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_arm import *  # noqa

r = lambda v, n=2: tuple(round(float(x), n) for x in v)
head = lambda t: print('\n== ' + t)

head('A0.1 places and lengths')
print('(0, 90):', r(pencil(0, 90)), 'distance', hypot(*pencil(0, 90)))
print('(16, 12) + (0, 15) =', (16, 27), ' exact pencil(37, 53):', r(pencil(37, 53), 3), 'distance', round(hypot(16, 27), 2))
print('target (10, 20) minus pencil (20, 15) =', (-10, 5), 'length', round(hypot(-10, 5), 2))
print('0.5 m/s =', 0.5 * 3600 / 1000, 'km/h;  a square 1.5 m by 2 m, diagonal', hypot(1.5, 2))
head('A0.2 angles')
for a in (0, 30, 37, 45, 53, 60, 90, 120, 180, 270):
    print(a, 'cos', round(cos(radians(a)), 3), 'sin', round(sin(radians(a)), 3))
print('link 20 cm at 37:', r(elbow(37)), ' wrong direction 53:', r((20 * cos(radians(37)) + 15 * cos(radians(53)), 20 * sin(radians(37)) + 15 * sin(radians(53)))))
print('distance right to wrong', round(hypot(16 - 25, 27 - 24), 2))
print('ramp 1 up on 4 along:', round(degrees(math.atan(0.25)), 1), 'deg; atan2(12, 16) =', round(degrees(atan2(12, 16)), 1), '; atan(12/-16) =', round(degrees(math.atan(12 / -16)), 1), 'atan2(12, -16) =', round(degrees(atan2(12, -16)), 1))
print('1 rad =', round(degrees(1), 2), 'deg; 1 deg =', round(radians(1), 5), 'rad; 90 deg =', round(radians(90), 3), '; cos(90) as radians', round(cos(90), 3), '; 90 rad =', round(90 / (2 * math.pi), 1), 'turns')
print('wheel radius 33 mm: one turn', round(2 * math.pi * 33, 1), 'mm; 4.0 rad/s =', 4 * 0.033, 'm/s')
print('1 degree at 1 m:', round(1000 * radians(1), 2), 'mm; at 31.4 cm', round(314 * radians(1), 2), 'mm; at 15 cm', round(150 * radians(1), 2), 'at 35 cm', round(350 * radians(1), 2), '; at 10 m', round(10 * radians(1), 3), 'm')
for name, q, m in (('shoulder', (37, 53), (1, 0)), ('elbow', (37, 53), (0, 1)), ('stretched', (37, 0), (1, 0))):
    a, b = pencil(*q), pencil(q[0] + m[0], q[1] + m[1])
    print('  one degree wrong,', name, round(10 * hypot(a[0] - b[0], a[1] - b[1]), 2), 'mm')
for q in ((37, 53), (0, 180)):
    print('  one degree wrong at', q, 'shoulder and elbow:', [round(10 * hypot(*(u - v for u, v in zip(pencil(*q), pencil(q[0] + i, q[1] + 1 - i)))), 2) for i in (1, 0)], 'mm')
print('  test (0, 90):', r(pencil(0, 90)), 'with the usual mistake', r(pencil(0, 90)), ';  test (90, -90):', r(pencil(90, -90)), 'with the usual mistake', r((15 * cos(radians(-90)), 20 + 15 * sin(radians(-90)))))
head('A0.3 tables')
R = lambda a: np.array([[cos(radians(a)), -sin(radians(a))], [sin(radians(a)), cos(radians(a))]])
T = np.array([[0.8, -0.6], [0.6, 0.8]])
print('exact R(37)', R(37).round(3).tolist(), ' table 0.8 0.6 is', round(degrees(atan2(0.6, 0.8)), 2), 'deg')
print('T (2, 1) =', (T @ [2, 1]).round(3), ' T (29, 12) =', (T @ [29, 12]).round(3), ' back', (T.T @ [16, 27]).round(3))
print('seen from axes turned by 37:', r(seen(pencil(37, 53), 37)), ' links: 20 + 15 cos 53, 15 sin 53 =', r((20 + 15 * cos(radians(53)), 15 * sin(radians(53)))))
S = np.array([[2, 0], [0, 1]])
Q = np.array([[0, -1], [1, 0]])
print('stretch S (2, 1) =', S @ [2, 1], '; first turn, then stretch S Q =', (S @ Q).tolist(), S @ Q @ [2, 1], '; first stretch, then turn Q S =', (Q @ S).tolist(), Q @ S @ [2, 1])
print('T T =', (T @ T).round(3).tolist(), 'angle', round(2 * degrees(atan2(0.6, 0.8)), 1))
head('A0.4 slopes')
p = lambda t: 0.1 * t * t
for h in (1, 0.1, 0.01, 0.001):
    print('step', h, 'way', round(p(2 + h) - p(2), 7), 'slope', round((p(2 + h) - p(2)) / h, 5))
print('trip: speeds up 1 s with 0.2 m/s2, 3 s with 0.2 m/s, brakes 1 s: places', 0.1, 0.1 + 0.6, 0.8)
print('adding up 0.1, 0.2, 0.2, 0.1 m/s for 0.5 s each:', r([x * 0.5 for x in (0.1, 0.2, 0.2, 0.1)]), sum(x * 0.5 for x in (0.1, 0.2, 0.2, 0.1)))
print('gyroscope 0.1 deg/s too much, 10 minutes:', 0.1 * 600, 'deg')
print('0.9^n:', [round(0.9**n, 3) for n in range(0, 11)], 'below 0.1 after', math.ceil(math.log(0.1) / math.log(0.9)), ' 0.9^22', round(0.9**22, 3))
print('e =', round(math.e, 4), ' e^-1', round(math.exp(-1), 3), ' e^-2', round(math.exp(-2), 3), ' e^-3', round(math.exp(-3), 3), ' half after ln 2 =', round(math.log(2), 3))
print('log10 of 1,000 and 0.001:', math.log10(1000), math.log10(0.001))
head('A0.5 spread')
m = np.array([159, 163, 160, 157, 161])
print('mean', m.mean(), 'differences', (m - m.mean()).tolist(), 'squares', ((m - m.mean()) ** 2).tolist(), 'mean of squares', ((m - m.mean()) ** 2).mean(), 'sigma', m.std(), ' with N-1', round(m.std(ddof=1), 2))
w = np.array([159, 163, 610, 157, 161])
print('typing mistake: mean', w.mean(), 'median', np.median(w), ' sigma', round(w.std(), 1))
phi = lambda k: math.erf(k / math.sqrt(2))
print('inside 1, 2, 3 sigma', [round(100 * phi(k), 2) for k in (1, 2, 3)], ' outside 2:', round(1 / (1 - phi(2)), 1), ' outside 3: one in', round(1 / (1 - phi(3))))
a, b = 200 * hypot(*pencil(37, 53)) / 200 * radians(1), 15 * radians(1)
print('shoulder', round(10 * a, 2), 'elbow', round(10 * b, 2), 'sum', round(10 * (a + b), 2), 'root of squares', round(10 * hypot(a, b), 2), 'mm; mean of 16:', round(10 * hypot(a, b) / 4, 2))
c1, c16 = cloud((37, 53)), cloud((37, 53), readings=16)
print('exercise 4: cloud', round(10 * rms(c1), 2), 'mm, mean of 16', round(10 * rms(c16), 2), 'mm;  other random numbers', [sorted(round(10 * rms(cloud((37, 53), readings=n, seed=s)), 1) for s in range(1, 13)) for n in (1, 16)])
print('0.9^5 =', round(0.9**5, 3), ' two tries of 0.9:', 1 - 0.1 * 0.1, ' four throws without a six', round((5 / 6) ** 4, 3))
rng = np.random.default_rng(1)
e = rng.normal(0, 1, (200000, 2))
P = np.array([pencil(37 + x, 53 + y) for x, y in e[:50000]]) * 10
C = np.cov(P.T)
lam, V = np.linalg.eigh(C)
J = 10 * np.array(jacobian((37, 53)))
print('covariance of the cloud (mm2):', C.round(1).tolist(), ' J J^T:', (J @ J.T).round(1).tolist())
print('  axes of the ellipse (sigma, mm):', np.sqrt(lam).round(2).tolist(), 'direction of the long axis', round(degrees(atan2(V[1, 1], V[0, 1])), 1))
head('A0.6 the loop')
q, tg = (0.0, 90.0), (10.0, 20.0)
print('start', r(pencil(*q)), 'gap', round(gap(q, tg), 3))
for nm, qq in (('shoulder +1', (1, 90)), ('shoulder -1', (-1, 90)), ('elbow +1', (0, 91)), ('elbow -1', (0, 89))):
    print('  ', nm, round(gap(qq, tg), 3))
s1, s2 = slopes(q, tg)
print('slopes', round(s1, 4), round(s2, 4), 'turns with step 3:', round(-3 * gap(q, tg) * s1, 2), round(-3 * gap(q, tg) * s2, 2), 'new posture', r(improve(q, tg, 3)), 'new gap', round(gap(improve(q, tg, 3), tg), 2))
for st in (0.3, 3, 15):
    way = search(q, tg, st)
    print('step', st, 'rounds', len(way) - 1, 'end gap', round(gap(way[-1], tg), 3), 'angles', r(way[-1], 1), 'gaps', [round(gap(v, tg), 2) for v in way[:10]])
for nm, start, t in (('too far', (0, 90), (30, 25)), ('straight', (0, 0), (20, 0)), ('elbow at 1', (0, 1), (20, 0)), ('other elbow', (90, -45), (10, 20))):
    way = search(start, t, 3)
    print(nm, 'distance of the target', round(hypot(*t), 2), 'rounds', len(way) - 1, 'gap', round(gap(way[-1], t), 3), 'angles', r(way[-1], 1), 'slopes at the start', r(slopes(start, t), 5))
print('least possible gap to (30, 25):', round(hypot(30, 25) - 35, 3))
way = search(q, tg, 15, 3000)
print('step 15, 3,000 rounds: smallest gap', round(min(gap(v, tg) for v in way), 2), 'last gaps', [round(gap(v, tg), 2) for v in way[-3:]])
w = [q]
for _ in range(100):
    w.append(tuple(float(round(v)) for v in improve(w[-1], tg, 3)))
print('step 3 with whole degrees, 100 rounds:', w[-1], 'gap', round(gap(w[-1], tg), 3))
print('until 0.01 cm:', len(search((0, 90), tg, 3, 5000, 0.01)) - 1, 'rounds')
head('Go deeper')
# G2 pseudo-inverse, G3 powers, G5 singular values, G6 least squares, G8 precision, G9 convergence are in A0_deep_numbers.py
