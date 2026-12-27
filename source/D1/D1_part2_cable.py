"""A small model of a cable: straight pieces of equal length with bending springs between them. Used by D1.G19 and D1.G20.

The shape at rest is the one with the least energy: bending  EI/2 * (angle between two pieces)^2 / length  plus weight  q * length * height."""
import math

import numpy as np
from scipy.optimize import minimize

# a thin charging cable: 40 g per metre; a piece of 100 mm that sticks out over an edge hangs 10 mm lower at its end
EXAMPLE = dict(q=0.040 * 9.81, EI=0.040 * 9.81 * 0.1**4 / (8 * 0.010))


def bending_length(q, EI):
    """longer pieces than this hang like a chain, shorter ones stand out like a stick"""
    return (EI / q) ** (1 / 3)


def points(a, h, start=(0.0, 0.0)):
    return np.vstack([start, np.array(start) + np.cumsum(h * np.stack([np.cos(a), np.sin(a)], 1), 0)])


def energy(a, h, q, EI, first=None, last=None):
    """energy and its derivative for the angles a of the pieces. first, last: directions in which the hands hold the ends"""
    n = len(a)
    d = np.diff(a)
    E = 0.5 * EI / h * (d**2).sum()
    D = np.zeros(n)
    D[1:] += EI / h * d
    D[:-1] -= EI / h * d
    for i, w in ((0, first), (n - 1, last)):
        if w is not None:  # half a piece between the hand and the first joint: twice as stiff
            E += EI / h * (a[i] - w) ** 2
            D[i] += 2 * EI / h * (a[i] - w)
    above = np.arange(n, 0, -1) - 0.5  # how much weight hangs behind the middle of each piece
    E += q * h * h * (above * np.sin(a)).sum()
    D += q * h * h * above * np.cos(a)
    return E, D


def overhang(L, q, EI, n=60):
    """how much lower is the free end of a piece of length L that sticks out over the edge of a table?"""
    h = L / n
    r = minimize(energy, np.zeros(n), args=(h, q / 1.0, EI, 0.0, None), jac=True, method='BFGS', options=dict(gtol=1e-12, maxiter=4000))
    return -points(r.x, h)[-1, 1]


def held(L, end, q, EI, first=0.0, last=0.0, n=40, start=None):
    """both ends held: the end of the cable is at 'end', the hands hold it in the directions 'first' and 'last'"""
    h = L / n
    scale = EI / h
    x = np.linspace(-0.6, 0.6, n) if start is None else start
    con = dict(type='eq', fun=lambda a: (points(a, h)[-1] - end) / h, jac=lambda a: np.stack([-np.sin(a), np.cos(a)]))
    f = lambda a: tuple(v / scale for v in energy(a, h, q, EI, first, last))
    r = minimize(f, x, jac=True, constraints=[con], method='SLSQP', options=dict(maxiter=600, ftol=1e-12))
    return r.x, h


def hang(L, distance, q, EI, n=160):
    a, h = held(L, np.array([distance, 0.0]), q, EI, n=n)
    return points(a, h)


def radius_min(P, first=0.0, last=0.0):
    """smallest bend radius: between the pieces, and at the hands, where half a piece bends from the direction of the hand"""
    u = np.diff(P, axis=0)
    a = np.unwrap(np.arctan2(u[:, 1], u[:, 0]))
    h = np.linalg.norm(u[0])
    inside = h / np.abs(np.diff(a)).max()
    hands = h / 2 / max(abs(a[0] - first), abs(a[-1] - last))
    return min(inside, hands)


# ---------------------------------------------------------------- control of the shape, seen from above: no weight in this plane
L, N, EI = 0.50, 40, 1.0
SEEN = np.arange(4, 41, 4)  # ten marks on the cable that a camera sees


def lie(u, start):
    """shape of the cable for a pose u = (x, y, angle) of the right hand; the left hand holds still at the origin, direction 0"""
    a, h = held(L, np.array(u[:2]), 0.0, EI, 0.0, u[2], N, start)
    return a, points(a, h)


def shape_control(steps=25, gain=0.5, seed=0):
    """the right hand moves until ten marks on the cable lie where they should. The robot does not know the model"""
    U0, U1 = np.array([0.42, 0.00, 0.0]), np.array([0.30, 0.16, 1.2])
    bow = np.concatenate([np.linspace(0.5, -0.5, N // 2), np.linspace(-0.5, 0.5, N // 2)])[:N]
    a0, P0 = lie(U0, 0.6 * np.sin(np.linspace(0, 2 * math.pi, N)))
    # the wanted shape comes from a hidden pose of the hand, reached in small steps so that it lies in the same valley
    a, w = a0, []
    for s in np.linspace(0, 1, 30)[1:]:
        a, Pw = lie(U0 + s * (U1 - U0), a)
    goal = Pw[SEEN].ravel()
    r = np.random.default_rng(seed)
    out = {}
    paths = {}
    for name in ('fixed', 'updated'):
        for noise in (0.0, 0.001):
            u, a = U0.copy(), a0
            see = lambda P: P[SEEN].ravel() + r.normal(size=2 * len(SEEN)) * noise
            y = see(P0)
            J = np.zeros((2 * len(SEEN), 3))
            d = np.array([0.01, 0.01, 0.10])  # three small test movements: 1 cm, 1 cm, about 6 degrees
            for k in range(3):
                e = np.zeros(3)
                e[k] = d[k]
                J[:, k] = (see(lie(u + e, a)[1]) - y) / d[k]
            err, S = [], []
            for it in range(steps + 1):
                err.append(1000 * float(np.sqrt(((y - goal).reshape(-1, 2) ** 2).sum(1).mean())))
                S.append((u.tolist(), points(a, L / N).tolist()))
                du = -gain * np.linalg.lstsq(J, y - goal, rcond=None)[0]
                lim = np.array([0.03, 0.03, 0.30])
                du = du / max(1.0, np.abs(du / lim).max())  # at most 3 cm and 17 degrees in one step
                a, P = lie(u + du, a)
                u = u + du
                y2 = see(P)
                if name == 'updated' and np.linalg.norm(du / lim) > 0.02:  # Broyden: correct J by what the last step did
                    z = du / lim**2
                    J = J + np.outer(y2 - y - J @ du, z) / (z @ du)
                y = y2
            out[f'{name}_{1000 * noise:.0f}mm'] = err
            paths[f'{name}_{1000 * noise:.0f}mm'] = S
    return dict(start=U0.tolist(), hidden=U1.tolist(), error_mm=out, goal=Pw.tolist(), first=P0.tolist(), path=paths['fixed_0mm'], path_updated=paths['updated_0mm'])
