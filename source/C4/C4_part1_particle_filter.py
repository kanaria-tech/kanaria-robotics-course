"""The robot of the running example finds its place on the finished map of the museum: a particle filter ("a thousand guesses").
Used by C4_part1_numbers.py, C4_part1_go_deeper.py and C4_part1_animations_localisation.py. Lecture C8 can use it, too: World() takes any list of walls.

    python3 C4/C4_part1_particle_filter.py          a few runs with their numbers

The steps have the same names as in lecture C3.4: move, weigh, draw again."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math
from scipy.ndimage import distance_transform_edt as edt
from C4_shared_slam_2d import SEG, W, H, path, cast, odometry, rel, Grid, pts, CENTER, wrap, pi

BEAMS = np.radians(np.arange(-180, 180, 4.0))  # the laser of the example: 90 beams,
RANGE, NOISE = 3.5, 0.05  # 3.5 m, error 5 cm (standard deviation)
CELL = 0.05
SIGMA = 0.20  # metres. How far a beam may end from a wall and still fit, as AMCL: sigma_hit = 0.2
TRUST = 0.10  # the beams of one scan are not independent: count each of them as 0.1 beam (C4.G6)
FAR = 0.8  # metres. A beam that ends farther from every wall counts like this distance


class World:
    """map of the building: occupied cells, free cells, distance of every cell to the nearest wall"""

    def __init__(s, seg=SEG, box=(-0.5, -0.5, W + 0.5, H + 0.5), route=None):
        s.seg, s.box = seg, box
        s.route = path() if route is None else route
        G = Grid(CELL, box)
        a = np.radians(np.arange(0, 360, 0.5))
        for p in s.route[::12]:
            G.add(p, cast(p, a, seg), a)
        s.G = G
        s.occ, s.free = G.L > 1, G.L < -1
        s.D = edt(~s.occ) * CELL
        s.room = np.argwhere(s.free & (s.D > 0.3))  # cells where the middle of the robot can be

    def cell(s, x, y):
        i = ((x - s.box[0]) / CELL).astype(int).clip(0, s.G.nx - 1)
        j = ((y - s.box[1]) / CELL).astype(int).clip(0, s.G.ny - 1)
        return j, i

    def anywhere(s, n, r):
        q = s.room[r.integers(len(s.room), size=n)]
        return np.stack([s.box[0] + (q[:, 1] + r.random(n)) * CELL, s.box[1] + (q[:, 0] + r.random(n)) * CELL, r.uniform(-pi, pi, n)], 1)

    def scan(s, p, r, ang=BEAMS):
        z = cast(p, ang, s.seg, RANGE)
        return z + r.normal(size=len(ang)) * NOISE


def fit(w, P, z, ang=BEAMS, every=1):
    """for each guess the sum over all beams of (distance from the end of the beam to the next wall / sigma)^2"""
    ok = z == z
    ok[np.arange(len(z)) % every != 0] = False
    th = P[:, 2:3] + ang[ok][None]
    d = w.D[w.cell(P[:, 0:1] + z[ok] * np.cos(th), P[:, 1:2] + z[ok] * np.sin(th))]
    return (np.minimum(d, FAR) ** 2 / SIGMA**2).sum(1), d


def weigh(w, P, z, trust=TRUST):
    q, _ = fit(w, P, z)
    lw = -0.5 * trust * q
    lw = lw - 30.0 * (~w.free[w.cell(P[:, 0], P[:, 1])])  # nobody stands inside a wall
    v = np.exp(lw - lw.max())
    return v / v.sum()


def draw(P, v, r, n=None):
    """draw again with one random number (low-variance resampling)"""
    n = n or len(P)
    u = (r.random() + np.arange(n)) / n
    return P[np.searchsorted(np.cumsum(v), u).clip(0, len(P) - 1)]


def move(P, d, r, jit=(0.03, 0.03, 0.04)):
    """d: movement since the last step, from the wheels. Every guess makes its own small error"""
    n = len(P)
    a, b = d[0] + r.normal(size=n) * jit[0], d[1] + r.normal(size=n) * jit[1]
    c, s = np.cos(P[:, 2]), np.sin(P[:, 2])
    return np.stack([P[:, 0] + a * c - b * s, P[:, 1] + a * s + b * c, P[:, 2] + d[2] + r.normal(size=n) * jit[2]], 1)


def neff(v):
    return 1 / (v**2).sum()


def median(x, v):
    """weighted median"""
    i = np.argsort(x)
    return x[i[min(np.searchsorted(np.cumsum(v[i]), 0.5 * v.sum()), len(x) - 1)]]


def middle(P, v=None):
    """the calculated place, and how far half of the guesses (by weight) lie from it"""
    v = np.full(len(P), 1 / len(P)) if v is None else v
    m = np.array([median(P[:, 0], v), median(P[:, 1], v)])
    return m, float(median(np.hypot(*(P[:, :2] - m).T), v))


def sees(w, t, name, far):
    """the camera at pose t: distance and direction of an exhibit, and whether it is nearer than far, in view (45 degrees to each side) and not hidden"""
    c = CENTER[name]
    m = np.array([math.hypot(c[0] - t[0], c[1] - t[1]), wrap(math.atan2(c[1] - t[1], c[0] - t[0]) - t[2])])
    return m, bool(m[0] < far and abs(m[1]) < math.radians(45) and cast(t, np.array([m[1]]), w.seg)[0] > m[0] - 1.6)


def run(w, N=1200, seed=0, i0=None, step=6, M=60, P=None, new=0.0, carry=None, look=None, cb=None, trust=TRUST, keep=0.0):
    """The robot starts at place i0 of the route and drives M steps of step * 5 cm.
    P: first guesses (None: anywhere in the building). new: share of new random guesses in every step.
    carry: (step, place) somebody carries the robot to another place of the route, the wheels do not notice it.
    look: (name, metres) the camera recognises this exhibit when it is nearer than that, at most 45 degrees to the side, and not hidden.
    cb(k, P, v, truth, z): called after weighing. v: weights, their sum is 1
    keep: 0: draw again in every step, as AMCL does by default. 0.6: draw only when fewer than 60% of the guesses
    still count (N_eff), and carry the weights along until then.
    The filter, the world (start, wheels, laser) and the camera have their own random numbers: a change in the filter does not change
    the drive, and with the camera the robot gets the same wheels and the same scans as without it"""
    r, rw, rc = np.random.default_rng(seed), np.random.default_rng(seed + 500_000), np.random.default_rng(seed + 900_000)
    T = np.vstack([w.route[:-1]] * 3)
    n0 = len(w.route) - 1
    i = int(rw.integers(n0)) if i0 is None else i0
    P = w.anywhere(N, r) if P is None else P.copy()
    N = len(P)
    old = np.full(N, 1 / N)  # the weights that the guesses bring along
    err, spread = [], []
    for k in range(M + 1):
        if k:
            if carry and k == carry[0]:
                i = carry[1]
                d = np.zeros(3)
            else:
                O = odometry(T[i : i + step + 1], bias=math.radians(1.0), seed=int(rw.integers(1 << 30)))
                d = rel(O[0], O[-1])
                i += step
            P = move(P, d, r)
            if new:
                m = r.random(len(P)) < new
                P[m] = w.anywhere(int(m.sum()), r)
                old[m] = 1 / N  # a new guess gets the average weight
        t = T[i]
        z = w.scan(t, rw)
        v = old * weigh(w, P, z, trust)
        v /= v.sum()
        if look:
            c = np.array(CENTER[look[0]])
            f = lambda q: np.stack([np.hypot(c[0] - q[..., 0], c[1] - q[..., 1]), wrap(np.arctan2(c[1] - q[..., 1], c[0] - q[..., 0]) - q[..., 2])], -1)
            m, clear = sees(w, t, *look)
            if clear:
                e = f(P) - (m + rc.normal(size=2) * [0.2, 0.05])
                e[:, 1] = wrap(e[:, 1])
                v = v * np.maximum(np.exp(-0.5 * ((e / [0.4, 0.15]) ** 2).sum(1)), 1e-6)
                v /= v.sum()
        if cb:
            cb(k, P, v, t, z)
        if not keep or neff(v) < keep * N:
            P, old = draw(P, v, r), np.full(N, 1 / N)
        else:
            old = v
        m, sp = middle(P, old)
        err.append(float(np.hypot(*(m - t[:2]))))
        spread.append(sp)
    return P, np.array(err), np.array(spread), T[i]


def verdict(err, spread, last=5):
    """right: the middle of the guesses is less than 0.5 m from the truth; sure: half of the guesses lie within 0.5 m"""
    e, s = np.median(err[-last:]), np.median(spread[-last:])
    return 'open' if s > 0.5 else 'right' if e < 0.5 else 'wrong'


if __name__ == '__main__':
    import time, collections

    w = World()
    for N in (300, 1200, 5000):
        t0 = time.time()
        c = collections.Counter(verdict(*run(w, N, s)[1:3]) for s in range(100))
        print(N, dict(c), round(time.time() - t0, 1), 's')
