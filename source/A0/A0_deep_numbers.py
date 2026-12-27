"""Numbers of the Go deeper part of lecture A0 (A0.G1 to A0.G10).   .venv/bin/python A0/A0_deep_numbers.py"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_arm import *  # noqa

head = lambda t: print('\n== ' + t)
f = lambda a, n=3: np.asarray(a, float).round(n).tolist()

head('G1 linear maps')
print('twice the angles is not twice the place: pencil(10, 20)', f(pencil(10, 20), 2), 'pencil(20, 40)', f(pencil(20, 40), 2))
R = np.array([[0.8, -0.6], [0.6, 0.8]])
S = np.diag([2.0, 1.0])
print('stretch by 2 along the first link, written in table axes R S R^T =', f(R @ S @ R.T), ' applied to (16, 12):', f(R @ S @ R.T @ [16, 12]), ' to (-3, 4):', f(R @ S @ R.T @ [-3, 4]))
for n, M in (('stretch', S), ('turn', R), ('lean', [[1, 1], [0, 1]]), ('mirror', [[-1, 0], [0, 1]]), ('flatten', [[1, 0], [0, 0]])):
    print('  det', n, round(float(np.linalg.det(np.array(M, float))), 3))
head('G2 solve')
A = np.array([[2.0, 1.0], [1.0, 3.0]])
print('A =', f(A), 'b = (5, 10): x =', f(np.linalg.solve(A, [5, 10])), 'inverse', f(np.linalg.inv(A)))
B = np.array([[1.0, 2.0]])
print('a + 2 b = 10: pinv', f(np.linalg.pinv(B)), 'answer', f(np.linalg.pinv(B) @ [10]), 'sums of squares', 2**2 + 4**2, 10**2, 5**2)
F = np.array([[1.0, 2.0], [2.0, 4.0]])
print('rank of [[1,2],[2,4]]:', np.linalg.matrix_rank(F))
head('G3 repeated')
M = np.array([[2.0, 1.0], [1.0, 2.0]])
print('eigen of [[2,1],[1,2]]:', f(np.linalg.eigh(M)[0]), f(np.linalg.eigh(M)[1]))
v = np.array([1.0, 0.0])
for n in range(6):
    print('  round', n, f(v), 'angle', round(math.degrees(math.atan2(v[1], v[0])), 2), 'length', round(float(np.hypot(*v)), 2))
    v = M @ v
W = np.array([[0.9, 0.2], [0.1, 0.8]])
print('two rooms: eigenvalues', f(np.linalg.eigvals(W)))
v = np.array([30.0, 0.0])
for n in range(13):
    if n in (0, 1, 2, 3, 4, 5, 8, 12):
        print('  hour', n, f(v, 2), 'too many in the hall', round(v[0] - 20, 3))
    v = W @ v
head('G4 gradient and chain rule')
q, t = (0.0, 90.0), np.array([10.0, 20.0])
p = np.array(pencil(*q))
J = np.array(jacobian(q))
e = t - p
u = e / np.hypot(*e)
print('J in cm per degree', f(J, 4), ' u', f(u), ' exact slopes', f(-u @ J, 5), ' measured with 1 degree', f(slopes(q, t), 5))
print('length of the gradient', round(float(np.hypot(*(u @ J))), 4), 'cm per degree, direction', f(u @ J / np.hypot(*(u @ J)), 3))
head('G5 singular values')
for post in ((37, 53), (37, 5), (37, 1), (37, 0)):
    s = np.linalg.svd(10 * np.array(jacobian(post)), compute_uv=False)
    print('  ', post, 'mm per degree', f(s, 3), 'condition', round(float(s[0] / s[1]), 1) if s[1] > 1e-9 else 'infinite')
U, s, V = np.linalg.svd(10 * np.array(jacobian((37, 5))))
print('   at (37, 5): one mm along the weak direction', f(U[:, 1], 2), 'needs', f(V[1] / s[1], 1), 'degrees')
print('   scaled by the matrix with the values 1 and 0.01: condition 100')
head('G6 least squares')
X, Y = np.array([0.0, 1, 2]), np.array([1.0, 3, 4])
A = np.c_[X, np.ones(3)]
s, *_ = np.linalg.lstsq(A, Y, rcond=None)
print('line through (0,1) (1,3) (2,4): slope, height', f(s), 'rests', f(Y - A @ s), 'sum of squares', round(float(((Y - A @ s) ** 2).sum()), 4), ' A^T A', f(A.T @ A), 'A^T y', f(A.T @ Y), ' A^T rest', f(A.T @ (Y - A @ s), 9))
w = np.array([1 / 4, 1.0])
m = np.array([160.0, 163.0])
print('weighted mean of 160 +- 2 and 163 +- 1:', (w * m).sum() / w.sum(), '+-', round(1 / math.sqrt(w.sum()), 3), ' simple mean', m.mean(), '+-', round(math.sqrt(5) / 2, 3))
head('G7 distributions')
phi = lambda k: math.erf(k / math.sqrt(2))
print('height of the bell at the middle for sigma 2 mm:', round(1 / (2 * math.sqrt(2 * math.pi)), 4), 'per mm; within 1 mm of the middle', round(phi(0.5), 3))
print('2D ellipse of k sigma holds', [round(1 - math.exp(-k * k / 2), 3) for k in (1, 2, 3)], ' 95% needs k =', round(math.sqrt(-2 * math.log(0.05)), 3))
J = 10 * np.array(jacobian((37, 53)))
print('J (mm per degree)', f(J, 2), 'J J^T', f(J @ J.T, 1), 'root of the trace', round(math.sqrt(np.trace(J @ J.T)), 2))
rng = np.random.default_rng(3)
e = rng.normal(0, 1, (100000, 2))
a, b = np.radians(37 + e[:, 0]), np.radians(53 + e[:, 1])
P = 10 * np.c_[20 * np.cos(a) + 15 * np.cos(a + b), 20 * np.sin(a) + 15 * np.sin(a + b)]
C = np.cov(P.T)
print('simulated with 100,000 dots', f(C, 1), 'correlation', round(float(C[0, 1] / math.sqrt(C[0, 0] * C[1, 1])), 2), ' from J', round(float((J @ J.T)[0, 1] / math.sqrt((J @ J.T)[0, 0] * (J @ J.T)[1, 1])), 2))
D = P - P.mean(0)
d2 = np.einsum('ij,jk,ik->i', D, np.linalg.inv(C), D)
print('dots inside the ellipse of 1 and 2 sigma', round(float((d2 < 1).mean()), 3), round(float((d2 < 4).mean()), 3))
e10 = 10 * e
a, b = np.radians(37 + e10[:, 0]), np.radians(53 + e10[:, 1])
P10 = 10 * np.c_[20 * np.cos(a) + 15 * np.cos(a + b), 20 * np.sin(a) + 15 * np.sin(a + b)]
print('with 10 degrees: mean', f(P10.mean(0), 1), 'instead of', f(np.array(pencil(37, 53)) * 10, 1), 'simulated', f(np.cov(P10.T), 0), 'J J^T times 100', f(100 * J @ J.T, 0))
rn = np.random.default_rng(5).normal(0, 2, (200000, 5))
print('five values, sigma 2: mean of the squares of the differences / 5:', round(float(rn.var(1).mean()), 3), ' / 4:', round(float(rn.var(1, ddof=1).mean()), 3), ' true', 4)
head('G8 numbers in a computer')
print('0.1 + 0.1 + 0.1 == 0.3', 0.1 + 0.1 + 0.1 == 0.3, 0.1 + 0.1 + 0.1, ' isclose', math.isclose(0.1 + 0.1 + 0.1, 0.3))
print('spacing at 1: 64 bit', np.spacing(1.0), ' 32 bit', np.spacing(np.float32(1)))
now = 1.7983e9
print('seconds since 1970, about', now, ': spacing 64 bit', np.spacing(now), 's, 32 bit', np.spacing(np.float32(now)), 's;  32 bit after 24 hours', np.spacing(np.float32(86400)), 's')
x0, true = 1.0, math.cos(1.0)
print('slope of sin at 1:')
for k in range(1, 16, 2):
    h = 10.0**-k
    print(f'   h=1e-{k:02d} forward {abs((math.sin(x0 + h) - math.sin(x0)) / h - true):.1e} central {abs((math.sin(x0 + h) - math.sin(x0 - h)) / (2 * h) - true):.1e}')
print('best forward about sqrt(eps)', math.sqrt(2.2e-16), ' central about eps^(1/3)', 2.2e-16 ** (1 / 3))
for h in (1.0, 0.1):
    s1 = (gap((h, 90), (10, 20)) - gap((-h, 90), (10, 20))) / (2 * h)
    f1 = (gap((h, 90), (10, 20)) - gap((0, 90), (10, 20))) / h
    print('   gap, step', h, 'degree: central', round(s1, 6), 'forward', round(f1, 6))
s = 0.0
for _ in range(1000000):
    s += 0.1
print('one million times 0.1 =', s, ' in 32 bit', float(np.cumsum(np.full(1000000, 0.1, np.float32))[-1]))
head('G9 convergence')
for post in ((0, 90), (22.43174923, 102.02469918), (37, 53), (-11.8, 80.9)):
    J = np.array(jacobian(post))
    l = np.linalg.eigvalsh(J.T @ J)
    print('  ', post, 'eigenvalues of J^T J', f(l, 4), 'limit 2/max', round(2 / l[1], 2), 'best', round(2 / (l[0] + l[1]), 2), 'factor per round then', round((l[1] - l[0]) / (l[1] + l[0]), 3), ' factors with 3:', f(1 - 3 * l, 3), ' with 0.3:', f(1 - 0.3 * l, 3))
l = np.linalg.eigvalsh(np.array(jacobian((22.43174923, 102.02469918))) @ np.array(jacobian((22.43174923, 102.02469918))).T)
print('   factors 1 - step * eigenvalue:', [(st, f(1 - st * l, 3)) for st in (3, 9.06, 11)])
for st in (0.3, 1, 3, 5, 8, 10, 11, 12, 13, 15):
    way = search((0, 90), (10, 20), st, 2000)
    print('   step', st, 'rounds', len(way) - 1, 'gap', round(gap(way[-1], (10, 20)), 3))


def rounds(step, near, h, most):
    """Rounds of the loop until the gap is smaller than `near` (cm), if the slopes are measured with tries of h degrees."""
    a, b, t = 0.0, 90.0, (10, 20)
    for n in range(most + 1):
        g = gap((a, b), t)
        if g < near:
            return n
        s1 = (gap((a + h, b), t) - gap((a - h, b), t)) / (2 * h)
        s2 = (gap((a, b + h), t) - gap((a, b - h), t)) / (2 * h)
        a, b = a - step * g * s1, b - step * g * s2


way = search((0, 90), (10, 20), 3)
for n in (0, 5, 8):
    q = way[n]
    e = np.array([10, 20]) - np.array(pencil(*q))
    print('   round', n, 'slopes with tries of 1 degree', f(slopes(q, (10, 20)), 5), 'exact', f(-e @ np.array(jacobian(q)) / np.hypot(*e), 5))
for h in (1, 0.01):
    print('   tries of', h, 'degree, step 3: rounds to 1 mm', rounds(3, 0.1, h, 5000), ' to 0.1 mm', rounds(3, 0.01, h, 5000))
print('   tries of 1 degree, at most 400 rounds:', [(st, rounds(st, 0.1, 1, 400)) for st in (11.4, 11.45, 11.5)])
sweep = [(k / 20, rounds(k / 20, 0.1, 1, 400)) for k in range(6, 401)]
print('   sweep:', len(sweep), 'steps from', sweep[0][0], 'to', sweep[-1][0], '; none arrives from', min(s for s, n in sweep if n is None), 'to', next(s for s, n in sweep if s > 11.5 and n is not None) - 0.05)
high = [(s, n) for s, n in sweep if s > 15.75]
print('   above 15.75:', len(high), 'steps,', sum(n is not None for s, n in high), 'arrive, for example', [(s, n) for s, n in high if s in (15.8, 16.5, 20.0)])
print('   tries of 0.0001 degrees, at most 20,000 rounds:', [(st, rounds(st, 0.1, 1e-4, 20000)) for st in (11.38, 11.4, 11.42)])
q = np.array([0.0, 90.0])
g = [gap(q, (10, 20))]
for n in range(6):
    J = np.array(jacobian(q))
    q = q + np.linalg.solve(J, np.array([10, 20]) - np.array(pencil(*q)))
    g.append(gap(q, (10, 20)))
print('Newton: gaps', [f'{x:.2g}' for x in g], 'angles', f(q, 2))
head('G10 powers and logarithms')
print('ln 2', round(math.log(2), 4), ' 0.9 per round: time constant', round(-1 / math.log(0.9), 2), 'rounds, half after', round(math.log(0.5) / math.log(0.9), 2))
print('(1 + 1/n)^n for n = 1, 10, 100, 1000:', [round((1 + 1 / n) ** n, 4) for n in (1, 10, 100, 1000)])
pr = [0.9] * 5
print('product', round(math.prod(pr), 4), 'sum of logs', round(sum(map(math.log, pr)), 4), 'back', round(math.exp(sum(map(math.log, pr))), 4), ' 1,000 probabilities of 0.4:', 0.4**1000, 'sum of logs', round(1000 * math.log(0.4), 1))
