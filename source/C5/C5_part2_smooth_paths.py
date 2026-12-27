"""Improving a finished path (topic C5.5), and the speeds along it. Used by C5_part2_numbers_all.py and by the pictures.

A path is a list of n points. The cost of a path is a sum of three wishes:
  short    k1 * sum |x[i+1] - x[i]|^2 * n / L
  bent as little as possible    k2 * sum |x[i-1] - 2 x[i] + x[i+1]|^2 * (n / L)^3
  away from things    k3 * sum max(0, D0 - d(x[i]))^2 * L / n          d = distance to the nearest thing, below zero inside
Every step moves all points a little downhill. The two wishes that pull neighbours together are solved
implicitly in every step (a fixed matrix), so the step can be large without shaking."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import math
import numpy as np

plen = lambda p: float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum())


def dist_boxes(p, B, dim):
    """distance to the nearest box or wall and its gradient. B: rows (x, y, w, h). Inside a box: below zero"""
    p = np.asarray(p, float)
    d = np.full(len(p), 1e9)
    g = np.zeros((len(p), 2))

    def put(e, gx, gy):
        m = e < d
        d[m] = e[m]
        g[m, 0] = np.broadcast_to(gx, len(p))[m]
        g[m, 1] = np.broadcast_to(gy, len(p))[m]

    put(p[:, 0], 1.0, 0.0)
    put(p[:, 1], 0.0, 1.0)
    put(dim[0] - p[:, 0], -1.0, 0.0)
    put(dim[1] - p[:, 1], 0.0, -1.0)
    for x, y, w, h in B:
        ux, uy = p[:, 0] - x - w / 2, p[:, 1] - y - h / 2
        qx, qy = np.abs(ux) - w / 2, np.abs(uy) - h / 2
        out = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))
        ins = np.minimum(np.maximum(qx, qy), 0)
        e = out + ins
        n = np.maximum(out, 1e-12)
        gx = np.where(out > 0, np.maximum(qx, 0) / n * np.sign(ux), np.where(qx > qy, np.sign(ux), 0))
        gy = np.where(out > 0, np.maximum(qy, 0) / n * np.sign(uy), np.where(qx > qy, 0, np.sign(uy)))
        put(e, gx, gy)
    return d, g


def dist_discs(p, C, dim):
    """the same for discs. C: rows (x, y, r)"""
    p = np.asarray(p, float)
    d = np.stack([p[:, 0], p[:, 1], dim[0] - p[:, 0], dim[1] - p[:, 1]], 1)
    G = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]], float)
    v = p[:, None] - C[None, :, :2]
    r = np.hypot(v[..., 0], v[..., 1])
    d2 = np.concatenate([d, r - C[None, :, 2]], 1)
    g2 = np.concatenate([np.broadcast_to(G, (len(p), 4, 2)), v / np.maximum(r, 1e-9)[..., None]], 1)
    k = d2.argmin(1)
    i = np.arange(len(p))
    return d2[i, k], g2[i, k]


def resample(p, n):
    p = np.asarray(p, float)
    u = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    s = np.linspace(0, u[-1], n)
    return np.stack([np.interp(s, u, p[:, 0]), np.interp(s, u, p[:, 1])], 1)


class Smoother:
    def __init__(s, n, L, dist, k1=1.0, k2=0.3, k3=60.0, D0=0.45, eta=0.02):
        s.n, s.L, s.dist, s.k1, s.k2, s.k3, s.D0 = n, L, dist, k1, k2, k3, D0
        E1 = np.diff(np.eye(n), axis=0)
        E2 = np.diff(np.eye(n), 2, axis=0)
        s.A = 2 * (k1 * E1.T @ E1 * n / L + k2 * E2.T @ E2 * (n / L) ** 3)
        s.eta = eta * n / L  # the step does not depend on the number of points
        s.I = np.linalg.inv(np.eye(n - 2) + s.eta * s.A[1:-1, 1:-1])
        s.E1, s.E2 = E1, E2

    def cost(s, p):
        d, _ = s.dist(p)
        return (
            s.k1 * float(((s.E1 @ p) ** 2).sum()) * s.n / s.L,
            s.k2 * float(((s.E2 @ p) ** 2).sum()) * (s.n / s.L) ** 3,
            s.k3 * float((np.maximum(0, s.D0 - d) ** 2).sum()) * s.L / s.n,
        )

    def run(s, p, steps, rec=None):
        p = np.array(p, float)
        b = s.eta * (s.A[1:-1, [0]] * p[0] + s.A[1:-1, [-1]] * p[-1])
        for _ in range(steps):
            if rec is not None:
                rec.append(p.copy())
            d, g = s.dist(p)
            f = -2 * s.k3 * np.maximum(0, s.D0 - d)[:, None] * g * s.L / s.n
            p[1:-1] = s.I @ (p[1:-1] - s.eta * f[1:-1] - b)
        if rec is not None:
            rec.append(p.copy())
        return p


# ────────────── speeds along a path
def dense(p, ds=0.01):
    """smooth curve through the points, one point every ds metres: positions, way, curvature"""
    from scipy.interpolate import CubicSpline

    p = np.asarray(p, float)
    u = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    c = CubicSpline(u, p)
    t = np.linspace(0, u[-1], int(u[-1] / ds) * 2 + 1)
    q = c(t)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    S = np.linspace(0, s[-1], int(round(s[-1] / ds)) + 1)
    T = np.interp(S, s, t)
    a, b = c(T, 1), c(T, 2)
    k = (a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) / np.hypot(a[:, 0], a[:, 1]) ** 3
    return c(T), S, k


def profile(S, k, top, side, gas, brake, v0=0.0, v1=0.0, circle=False):
    """quickest speeds for separate limits: two passes. circle=True: gas and brake share the grip with the bend
    (ellipse: (a_along / gas)^2 + (a_side / side)^2 <= 1), solved with the same two passes"""
    ds = S[1] - S[0]
    lim = np.minimum(top, np.sqrt(side / np.maximum(np.abs(k), 1e-9)))
    v = lim.copy()
    v[0], v[-1] = min(v0, v[0]), min(v1, v[-1])
    left = lambda i, a: a * math.sqrt(max(0.0, 1 - (v[i] ** 2 * abs(k[i]) / side) ** 2)) if circle else a
    for i in range(1, len(v)):
        v[i] = min(v[i], math.sqrt(v[i - 1] ** 2 + 2 * left(i - 1, gas) * ds))
    for i in range(len(v) - 2, -1, -1):
        v[i] = min(v[i], math.sqrt(v[i + 1] ** 2 + 2 * left(i + 1, brake) * ds))
    return v, lim


def duration(S, v):
    return float((2 * np.diff(S) / np.maximum(v[1:] + v[:-1], 1e-9)).sum())
