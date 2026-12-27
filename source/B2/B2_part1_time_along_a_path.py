"""The fastest movement along a fixed path (B2.G7), and round corners. Used by B2_part1_numbers_all.py and B2_part1_exercise_calculations.py.

Every joint keeps its limits of speed and acceleration during the WHOLE movement, not only at the calculated places. The idea is the one of
TOPP-RA: x is the squared speed along the path, u the acceleration along the path. Between two places u stays the same, so the movement there is
known exactly. The limits are asked for at both ends of each piece. Afterwards seven more places inside each piece are tested, and the whole
movement becomes slower by the largest ratio that is found (some parts in a thousand).

With numba the calculation needs some milliseconds, without it (or with NUMBA_DISABLE_JIT=1) more than a second. The result is the same."""

import math

import numpy as np
from scipy.interpolate import CubicSpline

try:
    from numba import njit
except ImportError:
    njit = lambda f: f


@njit
def push(a, b, c, d, h, x, am):
    """The smallest and the largest u that all joints allow, if x is the squared speed at the beginning of a piece of length h.
    a, b: direction and bend of the path at the beginning of the piece, c, d: at its end"""
    low, high = -1e9, 1e9
    for j in range(len(a)):
        for k, e in ((a[j], b[j] * x), (c[j] + 2 * h * d[j], d[j] * x)):  # acceleration of joint j = k u + e
            if abs(k) < 1e-9:
                if abs(e) > am:
                    return 1.0, -1.0
            else:
                low = max(low, min((-am - e) / k, (am - e) / k))
                high = min(high, max((-am - e) / k, (am - e) / k))
    return low, high


@njit
def passes(D1, D2, h, top, am):
    """x at every place and u of every piece. Backward: from which speed can the arm still brake? Forward: as fast as this allows"""
    n = len(top)
    K, x, u = np.zeros(n), np.zeros(n), np.zeros(n)
    for i in range(n - 2, -1, -1):
        slow, fast = 0.0, top[i]
        for _ in range(40):
            m = 0.5 * (slow + fast)
            l, g = push(D1[i], D2[i], D1[i + 1], D2[i + 1], h, m, am)
            if l <= g and m + 2 * h * l <= K[i + 1] and m + 2 * h * g >= 0:
                slow = m
            else:
                fast = m
        K[i] = slow
    for i in range(n - 1):
        l, g = push(D1[i], D2[i], D1[i + 1], D2[i + 1], h, x[i], am)
        u[i] = max(l, min(g, (K[i + 1] - x[i]) / (2 * h)))
        x[i + 1] = max(0.0, x[i] + 2 * h * u[i])
    return x, u


def fastest(Q, vm, am, n=5000):
    """Q: dense list of joint positions on a path without sharp corners. Returns the times, positions, speeds and accelerations at n places.
    fastest.slow: by how much the movement was slowed down after the test between the places"""
    Q = np.asarray(Q, float)
    Q = Q[np.r_[True, np.linalg.norm(np.diff(Q, axis=0), axis=1) > 1e-9]]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    f = CubicSpline(s, Q)
    S = np.linspace(0, s[-1], n)
    h = float(S[1])
    D1, D2 = f(S, 1), f(S, 2)
    top = np.min((vm / np.maximum(np.abs(D1), 1e-9)) ** 2, axis=1)
    x, u = passes(D1, D2, h, top, am)
    slow = 1.0
    for part in np.arange(9) / 8:  # both ends and seven places inside of every piece
        y = S[:-1] + part * h
        xy = np.maximum(x[:-1] + 2 * part * h * u[:-1], 0)[:, None]
        d = f(y, 1)
        slow = max(slow, float(np.abs(d * np.sqrt(xy)).max() / vm), math.sqrt(float(np.abs(d * u[:-1, None] + f(y, 2) * xy).max() / am)))
    fastest.slow = slow
    v = np.sqrt(x)
    t = np.r_[0, np.cumsum(2 * h / np.maximum(v[1:] + v[:-1], 1e-12))]
    return t * slow, f(S), D1 * v[:, None] / slow, (D1 * u[:, None] + D2 * x[:, None]) / slow**2


def rest_to_rest(D, vm, am):
    """time of one joint from standstill to standstill over the way D (trapezoid, B2.G10)"""
    return 2 * math.sqrt(D / am) if D < vm * vm / am else D / vm + vm / am


def corner(a, b, c, w):
    """a curve that leaves the line a-b at most w before b and joins the line b-c; its bend begins and ends with zero"""
    la, lc = np.linalg.norm(a - b), np.linalg.norm(c - b)
    r = min(w, la / 2, lc / 2)
    e, f = (a - b) / la * r, (c - b) / lc * r
    C = [b + e, b + 0.55 * e, b + 0.10 * e, b + 0.10 * f, b + 0.55 * f, b + f]  # Bezier curve of degree 5
    return [sum(math.comb(5, k) * (1 - s) ** (5 - k) * s**k * C[k] for k in range(6)) for s in np.linspace(0, 1, 41)]


def rounded(p, free=None, w=0.20, tries=5, less=0.5):
    """Replaces the corners of the path p by curves. free(list of positions): a curve is taken only if it is free. Otherwise it is made smaller,
    and if no size is free, the corner stays and the arm stops there. Returns the pieces of the path between two stops"""
    p = [np.array(x, float) for x in p]
    pieces, now = [], [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        for k in range(tries):
            K = corner(a, b, c, w * less**k)
            if free is None or free(K):
                now += K
                break
        else:
            pieces.append(now + [b])
            now = [b]
    return pieces + [now + [p[-1]]]
