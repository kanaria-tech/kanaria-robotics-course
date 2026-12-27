"""Shared by the scripts of C4, part 1: the finished map, the cost map, a small path planner, and the tour of the running example.

The example: museum of 16 x 10 m, round robot (radius 0.22 m, 0.5 m/s), laser with 90 beams, 3.5 m and an error of 5 cm,
wheels that count 1.5 % too much way and turn 1 degree too much for every metre. One tour of 31 m, a scan every 0.8 m."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
from scipy.ndimage import distance_transform_edt as edt
import heapq, functools

RAD = 0.22  # radius of the robot
RD = (0.78, 0.16, 0.12)
BG = (241, 244, 246)
PICT = AS  # folder of the pictures
W3 = np.array([1 / 0.05**2, 1 / 0.05**2, 1 / 0.03**2])  # weight of one matched step: error 5 cm and 0.03 rad


def save(name, c):
    a = c if isinstance(c, np.ndarray) else c.arr()
    cv2.imwrite(PICT + name, a[..., ::-1])
    print(name, a.shape[1], 'x', a.shape[0])


@functools.lru_cache(None)
def tour():
    """the tour with its scans, the four versions of the path and the springs between the poses"""
    T, K, S, O, F, Z, ang, Of = cheap(5)
    n = len(K)
    first = np.vstack([pts(S[0], ang), pts(S[1], ang, rel(F[0], F[1]))])
    zL = icp(pts(S[-1], ang), first, rel(F[0], F[-1]), dmax=1.8, it=40)  # the last scan on the first two
    E = [(i, i + 1, Z[i], W3) for i in range(n - 1)] + [(0, n - 1, zL, W3 * 4)]
    X = optimise(F, E)
    Td = T[::4]  # for the maps on the pictures the robot also draws the scans between its places: one every 20 cm
    r = np.random.default_rng(9)
    Ad = [ang + r.uniform(0, 0.07) for p in Td]  # the laser does not start every turn at the same angle
    Sd = [cast(p, a, None, 3.5) + r.normal(size=len(a)) * 0.05 for p, a in zip(Td, Ad)]
    return dict(T=T, K=K, S=S, O=O, F=F, Z=Z, ang=ang, Of=Of, n=n, E=E, X=X, Td=Td, Sd=Sd, Ad=Ad)


WRONG = (7, 27, np.array([0.1, 0.1, 0.0]), W3 * 4)  # a wrong loop: the south hall is taken for the north hall


def between(P, i):
    """where the robot believes to be at scan i of the pictures: the last place of the path P, and from there on the wheels"""
    q = tour()
    k = min(i // 4, q['n'] - 1)
    return comp(P[k], rel(q['Of'][16 * k], q['Of'][4 * i]))


def dense(P, upto=None, cell=0.08):
    """map of all scans; the scans between two places move with the place before them"""
    q = tour()
    G = Grid(cell)
    for i in range(len(q['Td']) if upto is None else upto):
        G.add(between(P, i), q['Sd'][i], q['Ad'][i], 3.5)
    return G


def err(P, e):
    """squared stretch of one spring: sum of (error / expected error)^2"""
    i, j, z, w = e
    d = rel(P[i], P[j])
    q = np.r_[d[:2] - z[:2], wrap(d[2] - z[2])]
    return float(q @ (w * q))


@functools.lru_cache(None)
def true_grid(cell=0.05):
    """the finished map, as a perfect laser would draw it"""
    G = Grid(cell)
    a = np.radians(np.arange(0, 360, 0.5))
    [G.add(p, cast(p, a), a) for p in path()[::12]]
    return G


COSTC = np.array([(255, 255, 255), (214, 236, 237), (150, 205, 208), (242, 190, 110), (236, 130, 70), (214, 60, 34)], float)


def ccol(v):
    """cost 0..1 -> colour"""
    x = np.clip(v, 0, 1) * 5
    i = np.minimum(x.astype(int), 4)
    f = (x - i)[..., None]
    return COSTC[i] * (1 - f) + COSTC[i + 1] * f


def heat(v):
    return ccol(v).astype(np.uint8)


def costs(occ, cell, rad=RAD, infl=0.7, k=3.0):
    """cost of every square, 0 to 1 (1 = forbidden), and its distance to the next wall"""
    d = edt(~occ) * cell
    v = np.exp(-k * (d - rad))
    v = np.where(d <= rad, 1, v)
    v = np.where(d > infl, 0, v)
    return np.where(occ, 1.0, v), d


def plan(v, a, b, wt=8.0):
    """cheapest way from square a to square b (Dijkstra, lecture C5). A square with cost v is 1 + wt * v times as long, a square with cost 1 is forbidden"""
    ny, nx = v.shape
    g = np.full((ny, nx), 1e9)
    g[a[1], a[0]] = 0
    q = [(0, a)]
    pr = {}
    while q:
        d, (x, y) = heapq.heappop(q)
        if (x, y) == b:
            break
        if d > g[y, x]:
            continue
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                X_, Y_ = x + dx, y + dy
                if (dx or dy) and 0 <= X_ < nx and 0 <= Y_ < ny and v[Y_, X_] < 1:
                    e = d + math.hypot(dx, dy) * (1 + wt * v[Y_, X_])
                    if e < g[Y_, X_]:
                        g[Y_, X_] = e
                        pr[(X_, Y_)] = (x, y)
                        heapq.heappush(q, (e, (X_, Y_)))
    if b not in pr:
        return None
    p = [b]
    while p[-1] != a:
        p.append(pr[p[-1]])
    return p[::-1]
