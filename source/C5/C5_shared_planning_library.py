"""planning library for the figures of C5 (own code)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import heapq, math, numpy as np

R2 = math.sqrt(2)
D8 = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0), (1, 1, R2), (1, -1, R2), (-1, 1, R2), (-1, -1, R2)]


def guess(kind, a, b):
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    return 0.0 if kind == 'none' else math.hypot(dx, dy) if kind == 'euclid' else dx + dy if kind == 'manhattan' else max(dx, dy) + (R2 - 1) * min(dx, dy)


def astar(free, s, g, h='octile', w=1.0, cost=None, nb=8, hf=None, greedy=False):
    """free[y,x]; no corner cutting. returns path, order of expansion, prices. A finished cell keeps its price and its parent, as in the
    program of C5.G1. One difference: cells with equal sums come out in the order in which they were put into the queue (k)"""
    H, W = free.shape
    Q = [(0.0, 0, s)]
    G = {s: 0.0}
    P = {}
    done = set()
    order = []
    k = 0
    hf = hf or (lambda n: guess(h, n, g))
    while Q:
        _, _, c = heapq.heappop(Q)
        if c in done:
            continue
        done.add(c)
        order.append(c)
        if c == g:
            p = [c]
            while p[-1] != s:
                p.append(P[p[-1]])
            return p[::-1], order, G
        for dx, dy, l in D8[:nb]:
            n = (c[0] + dx, c[1] + dy)
            if n in done or not (0 <= n[0] < W and 0 <= n[1] < H) or not free[n[1], n[0]] or (dx and dy and not (free[c[1], n[0]] and free[n[1], c[0]])):
                continue
            q = G[c] + l * (1.0 if cost is None else cost[n[1], n[0]])
            if q < G.get(n, 1e18) - 1e-12:
                G[n] = q
                P[n] = c
                k += 1
                heapq.heappush(Q, ((0 if greedy else q) + w * hf(n), k, n))
    return None, order, G


def plen(p):
    return sum(math.dist(a, b) for a, b in zip(p, p[1:]))


def visible(free, a, b, n=None):
    n = n or max(2, int(math.dist(a, b) * 8))
    for k in range(n + 1):
        x = a[0] + (b[0] - a[0]) * k / n
        y = a[1] + (b[1] - a[1]) * k / n
        for ex in (-0.02, 0.02):
            for ey in (-0.02, 0.02):
                if not free[int(math.floor(y + 0.5 + ey)), int(math.floor(x + 0.5 + ex))]:
                    return False
    return True


def string(free, p):
    r = [p[0]]
    i = 0
    while i < len(p) - 1:
        j = len(p) - 1
        while j > i + 1 and not visible(free, p[i], p[j]):
            j -= 1
        r.append(p[j])
        i = j
    return r


def theta(free, s, g):
    """any-angle shortest path over corners (visibility graph on cell centres next to corners)"""
    H, W = free.shape
    pts = [s, g]
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if free[y, x] and any(not free[y + a, x + b] and free[y, x + b] and free[y + a, x] for a in (-1, 1) for b in (-1, 1)):
                pts.append((x, y))
    D = {s: 0.0}
    P = {}
    Q = [(math.dist(s, g), s)]
    done = set()
    while Q:
        _, c = heapq.heappop(Q)
        if c in done:
            continue
        done.add(c)
        if c == g:
            break
        for q in pts:
            if q not in done and D[c] + math.dist(c, q) < D.get(q, 1e9) and visible(free, c, q):
                D[q] = D[c] + math.dist(c, q)
                P[q] = c
                heapq.heappush(Q, (D[q] + math.dist(q, g), q))
    p = [g]
    while p[-1] != s:
        p.append(P[p[-1]])
    return p[::-1]


class DLite:
    """D* Lite (Koenig, Likhachev): search from the goal, repair when cells change"""

    def __init__(s, free, start, goal):
        s.f = free.copy()
        s.s = start
        s.last = start
        s.g = {}
        s.r = {goal: 0.0}
        s.goal = goal
        s.km = 0.0
        s.U = []
        s.In = {}
        s.order = []
        s.push(goal)

    def h(s, a):
        return guess('octile', a, s.s)

    def key(s, u):
        m = min(s.g.get(u, 1e18), s.r.get(u, 1e18))
        return (round(m + s.h(u) + s.km, 9), round(m, 9))

    def push(s, u):
        k = s.key(u)
        s.In[u] = k
        heapq.heappush(s.U, (k, u))

    def nb(s, c):
        for dx, dy, l in D8:
            n = (c[0] + dx, c[1] + dy)
            if 0 <= n[0] < s.f.shape[1] and 0 <= n[1] < s.f.shape[0]:
                yield n, l, dx, dy

    def c(s, a, b, l, dx, dy):
        return l if s.f[a[1], a[0]] and s.f[b[1], b[0]] and (not (dx and dy) or (s.f[a[1], b[0]] and s.f[b[1], a[0]])) else 1e18

    def upd(s, u):
        if u != s.goal:
            s.r[u] = min([s.c(u, n, l, dx, dy) + s.g.get(n, 1e18) for n, l, dx, dy in s.nb(u)] + [1e18])
        s.In.pop(u, None)
        if s.g.get(u, 1e18) != s.r.get(u, 1e18):
            s.push(u)

    def compute(s):
        s.order = []
        while s.U:
            k, u = s.U[0]
            if s.In.get(u) != k:
                heapq.heappop(s.U)
                continue
            if not (k < s.key(s.s) or s.r.get(s.s, 1e18) != s.g.get(s.s, 1e18)):
                break
            heapq.heappop(s.U)
            s.In.pop(u, None)
            kn = s.key(u)
            s.order.append(u)
            if k < kn:
                s.push(u)
                continue
            if s.g.get(u, 1e18) > s.r.get(u, 1e18):
                s.g[u] = s.r[u]
                [s.upd(n) for n, *_ in s.nb(u)]
            else:
                s.g[u] = 1e18
                s.upd(u)
                [s.upd(n) for n, *_ in s.nb(u)]

    def path(s):
        p = [s.s]
        while p[-1] != s.goal and len(p) < 2000:
            u = p[-1]
            p.append(min(((s.c(u, n, l, dx, dy) + s.g.get(n, 1e18), n) for n, l, dx, dy in s.nb(u)))[1])
        return p

    def move(s, start):
        s.s = start

    def change(s, cells, val):
        s.km += guess('octile', s.last, s.s)
        s.last = s.s
        t = set()
        for x, y in cells:
            s.f[y, x] = val
            t |= {(x, y)} | {n for n, *_ in s.nb((x, y))}
        for u in t:
            s.upd(u)


# ---------- the library: 48 x 30 cells of 0.5 m
RECT = [
    ('w', 0, 0, 48, 1),
    ('w', 0, 29, 48, 1),
    ('w', 0, 0, 1, 30),
    ('w', 47, 0, 1, 30),
    ('w', 20, 1, 1, 6),
    ('w', 20, 10, 1, 12),
    ('w', 20, 25, 1, 4),
    ('w', 21, 14, 11, 1),
    ('w', 35, 14, 12, 1),
    *[('s', 4, y, 12, 2) for y in (4, 9, 14, 19, 24)],
    *[('t', x, y, 4 if x < 41 else 3, 2) for x in (25, 33, 41) for y in (3, 9)],
    ('u', 30, 18, 10, 1),
    ('u', 39, 18, 1, 8),
    ('u', 30, 25, 10, 1),
]


def lib():
    f = np.ones((30, 48), bool)
    for _, x, y, w, h in RECT:
        f[y : y + h, x : x + w] = False
    return f


COL = dict(w=(52, 66, 80), s=(176, 137, 104), t=(214, 190, 160), u=(112, 128, 144))


def base(cs, crop=(0, 0, 48, 30), dark=False, grid=True):
    x0, y0, x1, y1 = crop
    W, H = int(round((x1 - x0) * cs)), int(round((y1 - y0) * cs))
    a = np.zeros((H, W, 3), np.uint8)
    a[:] = (34, 48, 60) if dark else (252, 253, 254)
    gl = (44, 60, 74) if dark else (228, 233, 237)
    if grid:
        for i in range(x1 - x0 + 1):
            a[:, min(W - 1, int(round(i * cs)))] = gl
        for i in range(y1 - y0 + 1):
            a[min(H - 1, int(round(i * cs)))] = gl
    for k, x, y, w, h in RECT:
        X0, Y0, X1, Y1 = [int(round(max(0, v) * cs)) for v in (x - x0, y - y0, x + w - x0, y + h - y0)]
        if X1 > 0 and Y1 > 0:
            a[Y0:Y1, X0:X1] = COL[k]
    return a


def paint(a, cells, cs, col, crop=(0, 0, 48, 30), gap=1):
    x0, y0 = crop[:2]
    H, W = a.shape[:2]
    f = callable(col)
    for i, (x, y) in enumerate(cells):
        X, Y, X1, Y1 = int(round((x - x0) * cs)), int(round((y - y0) * cs)), int(round((x + 1 - x0) * cs)), int(round((y + 1 - y0) * cs))
        if X1 <= 0 or Y1 <= 0 or X < 0 or Y < 0:
            continue
        a[Y + gap : Y1, X + gap : X1] = col(i) if f else col
    return a


lerp = lambda a, b, u: tuple(int(p + (q - p) * u) for p, q in zip(a, b))
