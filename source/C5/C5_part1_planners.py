"""Planners and exact geometry for C5, part 1. Used by the pictures and by C5_part1_numbers_all.py.
Grid searches come from C5_shared_planning_library.py (also used by part 2). Here: the size of the robot, any-angle paths, random planners.
All tests of a line are exact (distance from a segment to a box or a disc), so a path that passes is free between its points, too."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import heapq, math
import numpy as np
from numba import njit
from C5_shared_planning_library import RECT, lib, astar, plen, string, guess

# ───────────── exact distances. A world is an array of rows (kind, x, y, a, b): kind 0 = box with corner x, y and size a, b; kind 1 = disc x, y with radius a


@njit(cache=True)
def point_seg(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    q = dx * dx + dy * dy
    t = 0.0 if q == 0 else min(1.0, max(0.0, ((px - ax) * dx + (py - ay) * dy) / q))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


@njit(cache=True)
def cross_seg(ax, ay, bx, by, cx, cy, dx, dy):
    def o(px, py, qx, qy, rx, ry):
        return (qx - px) * (ry - py) - (qy - py) * (rx - px)

    return o(ax, ay, bx, by, cx, cy) * o(ax, ay, bx, by, dx, dy) < 0 and o(cx, cy, dx, dy, ax, ay) * o(cx, cy, dx, dy, bx, by) < 0


@njit(cache=True)
def seg_box(ax, ay, bx, by, x, y, w, h):
    """distance between a segment and a solid box"""
    if (x <= ax <= x + w and y <= ay <= y + h) or (x <= bx <= x + w and y <= by <= y + h):
        return 0.0
    X = (x, x + w, x + w, x)
    Y = (y, y, y + h, y + h)
    d = 1e18
    for i in range(4):
        j = (i + 1) % 4
        if cross_seg(ax, ay, bx, by, X[i], Y[i], X[j], Y[j]):
            return 0.0
        d = min(d, point_seg(X[i], Y[i], ax, ay, bx, by), point_seg(ax, ay, X[i], Y[i], X[j], Y[j]), point_seg(bx, by, X[i], Y[i], X[j], Y[j]))
    return d


@njit(cache=True)
def seg_clear(W, dim, ax, ay, bx, by):
    """smallest distance from the segment to an obstacle or to the border of the world"""
    d = min(ax, ay, bx, by, dim[0] - ax, dim[1] - ay, dim[0] - bx, dim[1] - by)
    for k in range(W.shape[0]):
        if W[k, 0] == 0:
            d = min(d, seg_box(ax, ay, bx, by, W[k, 1], W[k, 2], W[k, 3], W[k, 4]))
        else:
            d = min(d, point_seg(W[k, 1], W[k, 2], ax, ay, bx, by) - W[k, 3])
        if d <= 0:
            return d
    return d


def path_clear(W, dim, p):
    return min(seg_clear(W, dim, *a, *b) for a, b in zip(p, p[1:]))


# ───────────── the library: 24 x 15 m, cells of 0.5 m. Cell (x, y) has its centre at (x + 0.5, y + 0.5) cells
LIB = np.array([(0, x * 0.5, y * 0.5, w * 0.5, h * 0.5) for _, x, y, w, h in RECT], float)
LDIM = np.array([24.0, 15.0])
A, B = (2, 2), (44, 22)  # the way through the library that all slides use
ROBOT = 0.20  # radius of the robot in the library, metres
metres = lambda p: [((x + 0.5) * 0.5, (y + 0.5) * 0.5) for x, y in p]


def pull(W, dim, p, r):
    """string pulling: from each point go straight to the farthest later point that a robot with the radius r can reach"""
    q, i = [p[0]], 0
    while i < len(p) - 1:
        j = len(p) - 1
        while j > i + 1 and seg_clear(W, dim, *p[i], *p[j]) < r:
            j -= 1
        q.append(p[j])
        i = j
    return q


def shortest(W, dim, s, g, r, n=48):
    """shortest path of a disc with the radius r: visibility graph over the corners of the fattened obstacles.
    Arcs are replaced by n points on a slightly larger circle, so the length is a little too long (below 0.1%)."""
    P = [s, g]
    for k, x, y, a, b in W:
        c = [(x, y), (x + a, y), (x + a, y + b), (x, y + b)] if k == 0 else [(x, y)]
        R = (r if k == 0 else a + r) / math.cos(math.pi / n) + 1e-9
        for cx, cy in c:
            for i in range(n):
                q = (cx + R * math.cos(2 * math.pi * i / n), cy + R * math.sin(2 * math.pi * i / n))
                if 0 < q[0] < dim[0] and 0 < q[1] < dim[1] and seg_clear(W, dim, *q, *q) >= r - 1e-12:
                    P.append(q)
    P = np.array(P)
    d, par = _visgraph(W, dim, P, r)
    i, out = 1, [1]
    while i != 0:
        i = par[i]
        out.append(i)
    return [tuple(P[i]) for i in out[::-1]], d[1]


@njit(cache=True)
def _visgraph(W, dim, P, r):
    n = len(P)
    D = np.full(n, 1e18)
    par = np.full(n, -1)
    done = np.zeros(n, np.bool_)
    D[0] = 0
    for _ in range(n):
        u, b = -1, 1e18
        for i in range(n):
            if not done[i] and D[i] < b:
                u, b = i, D[i]
        if u < 0 or u == 1:
            break
        done[u] = True
        for v in range(n):
            if not done[v]:
                c = D[u] + math.hypot(P[u, 0] - P[v, 0], P[u, 1] - P[v, 1])
                if c < D[v] and seg_clear(W, dim, P[u, 0], P[u, 1], P[v, 0], P[v, 1]) >= r - 1e-12:
                    D[v] = c
                    par[v] = u
    return D, par


# ───────────── random planners. World: 12.4 x 6 m. The robot is a disc with a radius of 6 cm
WLD = np.array(
    [
        (0, 3.0, 0, 0.35, 3.5),
        (0, 3.0, 4.5, 0.35, 1.5),
        (0, 6.3, 1.7, 0.35, 4.3),
        (1, 1.6, 1.5, 0.55, 0),
        (1, 4.75, 2.2, 0.6, 0),
        (1, 4.95, 4.8, 0.5, 0),
        (1, 8.3, 2.9, 0.75, 0),
        (1, 10.5, 2.0, 0.5, 0),
        (1, 10.2, 4.6, 0.6, 0),
        (1, 7.7, 5.2, 0.32, 0),
        (1, 8.6, 0.7, 0.3, 0),
    ],
    float,
)
DIM = np.array([12.4, 6.0])
S0 = np.array([0.7, 5.2])
G0 = np.array([11.6, 0.8])
RAD = 0.06
STEP = 0.45


def free_area(W, dim, r, n=2000):
    x, y = np.meshgrid((np.arange(n) + 0.5) * dim[0] / n, (np.arange(n) + 0.5) * dim[1] / n)
    ok = (x > r) & (y > r) & (dim[0] - x > r) & (dim[1] - y > r)
    for k, a, b, c, d in W:
        q = np.hypot(np.maximum(np.maximum(a - x, x - a - c), 0), np.maximum(np.maximum(b - y, y - b - d), 0)) if k == 0 else np.hypot(x - a, y - b) - c
        ok &= q > r
    return ok.mean() * dim[0] * dim[1]


def gamma_star(W, dim, r):
    """10.6 in the room of the trees: 2 (1 + 1/d)^(1/d) (area / area of the unit disc)^(1/d), d = 2. This is the limit for PRM* and RRG in Karaman and Frazzoli (2011).
    The limit for RRT* (theorem 38 there) is smaller by the factor sqrt(2): (2 (1 + 1/d))^(1/d) (area / area of the unit disc)^(1/d) = 7.5. The study of the radius uses both"""
    return 2 * math.sqrt(1.5) * math.sqrt(free_area(W, dim, r) / math.pi)


@njit(cache=True)
def tree(W, dim, s, g, N, step, bias, seed, r, gam=0.0, power=0.5, stop=True, snap=50):
    """RRT (gam = 0) or RRT* (radius of the neighbourhood: min(gam (log n / n)^power, step)).
    Returns points, parents, costs, the attempts (random point, new point, number of the new point or -1 - nearest), parents at snapshots,
    length after every snap attempts, first success (attempt), number of the goal, number of tested lines"""
    np.random.seed(seed)
    V = np.zeros((N + 2, 2))
    P = np.full(N + 2, -1)
    C = np.zeros(N + 2)
    first_child = np.full(N + 2, -1)
    nxt = np.full(N + 2, -1)
    V[0] = s
    n = 1
    T = np.zeros((N, 5))
    m = N // snap
    SP = np.full((m, N + 2), -2)
    L = np.full(m, np.inf)
    gi = -1
    first = -1
    tests = 0
    near = np.zeros(N + 2, np.int64)
    stack = np.zeros(N + 2, np.int64)
    for t in range(N):
        if np.random.random() < bias:
            x, y = g[0], g[1]
        else:
            x, y = np.random.random() * dim[0], np.random.random() * dim[1]
        i, bd = 0, 1e18
        for k in range(n):
            q = (V[k, 0] - x) ** 2 + (V[k, 1] - y) ** 2
            if q < bd and k != gi:
                bd = q
                i = k
        d = math.sqrt(bd)
        T[t, 0], T[t, 1] = x, y
        f = min(1.0, step / max(d, 1e-9))
        nx, ny = V[i, 0] + (x - V[i, 0]) * f, V[i, 1] + (y - V[i, 1]) * f
        T[t, 2], T[t, 3], T[t, 4] = nx, ny, -1 - i
        ok = d > 1e-6
        if ok:
            tests += 1
            ok = seg_clear(W, dim, V[i, 0], V[i, 1], nx, ny) >= r
        if ok:
            b, bc = i, C[i] + math.hypot(nx - V[i, 0], ny - V[i, 1])
            nn = 0
            if gam > 0:
                R = min(step, gam * (math.log(n + 1) / (n + 1)) ** power)
                for k in range(n):
                    if (V[k, 0] - nx) ** 2 + (V[k, 1] - ny) ** 2 < R * R and k != gi and k != i:
                        near[nn] = k
                        nn += 1
                for j in range(nn):
                    k = near[j]
                    c = C[k] + math.hypot(V[k, 0] - nx, V[k, 1] - ny)
                    if c < bc - 1e-12:
                        tests += 1
                        if seg_clear(W, dim, V[k, 0], V[k, 1], nx, ny) >= r:
                            b, bc = k, c
                near[nn] = i
                nn += 1
            u = n
            n += 1
            V[u, 0], V[u, 1], P[u], C[u] = nx, ny, b, bc
            nxt[u] = first_child[b]
            first_child[b] = u
            T[t, 4] = u
            for j in range(nn):
                k = near[j]
                c = bc + math.hypot(V[k, 0] - nx, V[k, 1] - ny)
                if c < C[k] - 1e-12 and k != b:
                    tests += 1
                    if seg_clear(W, dim, V[k, 0], V[k, 1], nx, ny) >= r:
                        o = P[k]  # take k out of the list of children of its old parent
                        if first_child[o] == k:
                            first_child[o] = nxt[k]
                        else:
                            z = first_child[o]
                            while nxt[z] != k:
                                z = nxt[z]
                            nxt[z] = nxt[k]
                        P[k] = u
                        nxt[k] = first_child[u]
                        first_child[u] = k
                        dl = C[k] - c
                        sp = 1
                        stack[0] = k
                        while sp:
                            sp -= 1
                            z = stack[sp]
                            C[z] -= dl
                            z = first_child[z]
                            while z >= 0:
                                stack[sp] = z
                                sp += 1
                                z = nxt[z]
            e = math.hypot(nx - g[0], ny - g[1])
            if e < step and (gi < 0 or bc + e < C[gi] - 1e-12):
                tests += 1
                if seg_clear(W, dim, nx, ny, g[0], g[1]) >= r:
                    if gi < 0:
                        gi = n
                        n += 1
                        V[gi, 0], V[gi, 1] = g[0], g[1]
                        first = t + 1
                    else:
                        o = P[gi]
                        if first_child[o] == gi:
                            first_child[o] = nxt[gi]
                        else:
                            z = first_child[o]
                            while nxt[z] != gi:
                                z = nxt[z]
                            nxt[z] = nxt[gi]
                    P[gi] = u
                    C[gi] = bc + e
                    nxt[gi] = first_child[u]
                    first_child[u] = gi
        if (t + 1) % snap == 0:
            SP[(t + 1) // snap - 1, :n] = P[:n]
            if gi >= 0:
                L[(t + 1) // snap - 1] = C[gi]
        if gi >= 0 and stop:
            return V[:n], P[:n], C[:n], T[: t + 1], SP, L, first, gi, tests
    return V[:n], P[:n], C[:n], T, SP, L, first, gi, tests


def back(P, g):
    r = []
    while g >= 0:
        r.append(g)
        g = P[g]
    return r[::-1]


@njit(cache=True)
def two_trees(W, dim, s, g, N, step, seed, r):
    """RRT-Connect (Kuffner and LaValle, 2000). Returns the attempt in which the trees met (-1: never) and the number of tested lines"""
    np.random.seed(seed)
    V = np.zeros((2, 40 * N + 2, 2))
    n = np.array([1, 1])
    V[0, 0] = s
    V[1, 0] = g
    a = 0
    tests = 0
    for t in range(N):
        x, y = np.random.random() * dim[0], np.random.random() * dim[1]
        i, bd = 0, 1e18
        for k in range(n[a]):
            q = (V[a, k, 0] - x) ** 2 + (V[a, k, 1] - y) ** 2
            if q < bd:
                bd, i = q, k
        d = math.sqrt(bd)
        f = min(1.0, step / max(d, 1e-9))
        nx, ny = V[a, i, 0] + (x - V[a, i, 0]) * f, V[a, i, 1] + (y - V[a, i, 1]) * f
        tests += 1
        if d > 1e-6 and seg_clear(W, dim, V[a, i, 0], V[a, i, 1], nx, ny) >= r:
            V[a, n[a], 0], V[a, n[a], 1] = nx, ny
            n[a] += 1
            b = 1 - a
            j, bd = 0, 1e18
            for k in range(n[b]):
                q = (V[b, k, 0] - nx) ** 2 + (V[b, k, 1] - ny) ** 2
                if q < bd:
                    bd, j = q, k
            ux, uy = V[b, j, 0], V[b, j, 1]
            while True:
                d = math.hypot(nx - ux, ny - uy)
                f = min(1.0, step / max(d, 1e-9))
                vx, vy = ux + (nx - ux) * f, uy + (ny - uy) * f
                tests += 1
                if seg_clear(W, dim, ux, uy, vx, vy) < r:
                    break
                if f >= 1.0:
                    return t + 1, tests
                V[b, n[b], 0], V[b, n[b], 1] = vx, vy
                n[b] += 1
                ux, uy = vx, vy
        a = 1 - a
    return -1, tests


@njit(cache=True)
def cut(W, dim, V, k, seed, r):
    """corner cutting: k times choose two random places on the path and join them by a straight line, if this line is free"""
    np.random.seed(seed)
    P = [(V[i, 0], V[i, 1]) for i in range(len(V))]
    tests = 0
    for _ in range(k):
        n = len(P)
        if n < 3:
            break
        S = np.zeros(n)
        for i in range(1, n):
            S[i] = S[i - 1] + math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])
        a, b = np.random.random() * S[-1], np.random.random() * S[-1]
        if a > b:
            a, b = b, a
        i = min(n - 2, max(0, int(np.searchsorted(S, a)) - 1))
        j = min(n - 2, max(0, int(np.searchsorted(S, b)) - 1))
        if i == j:
            continue
        u, v = (a - S[i]) / (S[i + 1] - S[i]), (b - S[j]) / (S[j + 1] - S[j])
        p = (P[i][0] + (P[i + 1][0] - P[i][0]) * u, P[i][1] + (P[i + 1][1] - P[i][1]) * u)
        q = (P[j][0] + (P[j + 1][0] - P[j][0]) * v, P[j][1] + (P[j + 1][1] - P[j][1]) * v)
        tests += 1
        if seg_clear(W, dim, p[0], p[1], q[0], q[1]) >= r:
            P = P[: i + 1] + [p, q] + P[j + 1 :]
    out = np.zeros((len(P), 2))
    for i in range(len(P)):
        out[i, 0], out[i, 1] = P[i]
    return out, tests


@njit(cache=True)
def road_map(W, dim, s, g, N, seed, r, kind, k_near=10, far=2.0, sig=0.3, mix=0.2):
    """probabilistic road map that grows until start and goal are connected. kind 0: uniform points, 1: Gaussian, 2: bridge test.
    Kinds 1 and 2 take a uniform point in a share mix of the attempts. Returns the attempt, points tested, lines tested, points kept"""
    np.random.seed(seed)
    V = np.zeros((N + 2, 2))
    V[0], V[1] = s, g
    n = 2
    U = np.arange(N + 2)
    pt = lt = 0

    def root(U, a):
        while U[a] != a:
            U[a] = U[U[a]]
            a = U[a]
        return a

    for t in range(N):
        x, y = np.random.random() * dim[0], np.random.random() * dim[1]
        pt += 1
        ok = seg_clear(W, dim, x, y, x, y) >= r
        if kind and np.random.random() >= mix:
            u, v = x + np.random.normal() * sig, y + np.random.normal() * sig
            inside = 0 < u < dim[0] and 0 < v < dim[1]
            if kind == 1:
                pt += 1
                o2 = inside and seg_clear(W, dim, u, v, u, v) >= r
                if ok == o2:
                    continue
                if o2:
                    x, y = u, v
                ok = True
            else:
                if ok:
                    continue
                pt += 1
                if inside and seg_clear(W, dim, u, v, u, v) >= r:
                    continue
                x, y = (x + u) / 2, (y + v) / 2
                pt += 1
                ok = seg_clear(W, dim, x, y, x, y) >= r
        if not ok:
            continue
        V[n, 0], V[n, 1] = x, y
        d = np.hypot(V[:n, 0] - x, V[:n, 1] - y)
        for j in np.argsort(d)[:k_near]:
            if d[j] < far and root(U, j) != root(U, n):
                lt += 1
                if seg_clear(W, dim, x, y, V[j, 0], V[j, 1]) >= r:
                    U[root(U, j)] = root(U, n)
        n += 1
        if root(U, 0) == root(U, 1):
            return t + 1, pt, lt, n - 2
    return -1, pt, lt, n - 2


def door(w):
    """a room of 10 x 6 m with a wall and one door of the width w in the middle"""
    return np.array([(0, 5.0, 0, 0.4, 3 - w / 2), (0, 5.0, 3 + w / 2, 0.4, 3 - w / 2)]), np.array([10.0, 6.0]), np.array([1.0, 1.0]), np.array([9.0, 5.0])


# ───────────── 200 random maps with 60 x 60 cells
def random_map(r, n=60, boxes=34):
    f = np.ones((n, n), bool)
    f[0] = f[-1] = f[:, 0] = f[:, -1] = False
    bx = []
    for _ in range(boxes):
        w, h = r.integers(2, 12, 2)
        x, y = r.integers(1, n - 3, 2)
        f[y : y + h, x : x + w] = False
        bx.append((0, x, y, min(w, n - x), min(h, n - y)))
    return f, np.array(bx, float)


def maps(count, seed=1, n=60):
    r = np.random.default_rng(seed)
    k = 0
    while k < count:
        f, bx = random_map(r, n)
        s, g = (3, int(r.integers(3, n - 3))), (n - 4, int(r.integers(3, n - 3)))
        if f[s[1], s[0]] and f[g[1], g[0]] and astar(f, s, g)[0] is not None:
            k += 1
            yield f, bx, s, g


@njit(cache=True)
def sight(f, ax, ay, bx, by):
    """line of sight between two cell centres: exact, the line must not touch a blocked cell"""
    x0, x1, y0, y1 = min(ax, bx), max(ax, bx), min(ay, by), max(ay, by)
    e = -1e-9  # blocked cells are a hair larger, so that no line slips through between two of them
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not f[y, x]:  # does the segment meet the inside of the square x - 0.5 ... x + 0.5?
                t0, t1 = 0.0, 1.0
                ok = True
                for p, d, lo, hi in ((ax, bx - ax, x - 0.5 + e, x + 0.5 - e), (ay, by - ay, y - 0.5 + e, y + 0.5 - e)):
                    if d == 0:
                        if p <= lo or p >= hi:
                            ok = False
                    else:
                        u, v = (lo - p) / d, (hi - p) / d
                        if u > v:
                            u, v = v, u
                        t0, t1 = max(t0, u), min(t1, v)
                if ok and t0 < t1:
                    return False
    return True


def theta_star(f, s, g):
    """Theta* (Nash et al., 2007): like A*, but a new cell may take the parent of its neighbour as its parent, if it can see it"""
    G, P, done, Q, k = {s: 0.0}, {s: s}, set(), [(math.dist(s, g), 0, s)], 0
    while Q:
        _, _, c = heapq.heappop(Q)
        if c in done:
            continue
        done.add(c)
        if c == g:
            p = [g]
            while p[-1] != s:
                p.append(P[p[-1]])
            return p[::-1], len(done)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n = (c[0] + dx, c[1] + dy)
                if (dx or dy) and f[n[1], n[0]] and n not in done and not (dx and dy and not (f[c[1], n[0]] and f[n[1], c[0]])):
                    u = P[c] if sight(f, *P[c], *n) else c
                    v = G[u] + math.dist(u, n)
                    if v < G.get(n, 1e18) - 1e-12:
                        G[n], P[n] = v, u
                        k += 1
                        heapq.heappush(Q, (v + math.dist(n, g), k, n))


def best_any_angle(f, s, g):
    """true shortest path of a point: visibility graph over the corners of the blocked area. Returns the length and the path"""
    n = len(f)
    P = [s, g]
    for y in range(n - 1):
        for x in range(n - 1):  # corner between the cells x, x + 1 and y, y + 1
            q = ~f[y : y + 2, x : x + 2]
            if q.sum() == 1:  # a hair away from the only blocked cell at this corner
                b, a = np.argwhere(q)[0]
                P.append((x + 0.5 + (0.5 - a) * 2e-6, y + 0.5 + (0.5 - b) * 2e-6))
    P = np.array(P, float)
    bx = np.array([(0, x - 0.5, y - 0.5, 1, 1) for y in range(n) for x in range(n) if not f[y, x]], float)
    d, par = _vis2(P, bx)
    i, out = 1, [1]
    while i != 0:
        i = par[i]
        out.append(i)
    return d, [tuple(P[i]) for i in out[::-1]]


@njit(cache=True)
def _inside(ax, ay, bx, by, B):
    e = -1e-7
    for i in range(len(B)):
        t0, t1 = 0.0, 1.0
        ok = True
        for p, d, lo, hi in ((ax, bx - ax, B[i, 1] + e, B[i, 1] + 1 - e), (ay, by - ay, B[i, 2] + e, B[i, 2] + 1 - e)):
            if abs(d) < 1e-15:
                if p <= lo or p >= hi:
                    ok = False
                    break
            else:
                u, v = (lo - p) / d, (hi - p) / d
                if u > v:
                    u, v = v, u
                t0, t1 = max(t0, u), min(t1, v)
        if ok and t0 < t1 - 1e-12:
            return True
    return False


@njit(cache=True)
def _vis2(P, B):
    n = len(P)
    D = np.full(n, 1e18)
    par = np.full(n, -1)
    done = np.zeros(n, np.bool_)
    D[0] = 0
    while True:
        u, b = -1, 1e18
        for i in range(n):
            if not done[i] and D[i] < b:
                u, b = i, D[i]
        if u == 1:
            return D[1], par
        done[u] = True
        for v in range(n):
            if not done[v]:
                c = D[u] + math.hypot(P[u, 0] - P[v, 0], P[u, 1] - P[v, 1])
                if c < D[v] and not _inside(P[u, 0], P[u, 1], P[v, 0], P[v, 1], B):
                    D[v] = c
                    par[v] = u


# ───────────── the sofa: 1.80 x 0.80 m in a flat of 6.2 x 4.4 m, cells of 5 cm, angles of 5 degrees. y points down, angles turn clockwise in the picture
SOFA = (1.80, 0.80)
FLAT = np.array([(0, 0, 0, 6.2, 0.1), (0, 0, 4.3, 6.2, 0.1), (0, 0, 0, 0.1, 4.4), (0, 6.1, 0, 0.1, 4.4), (0, 3.3, 0, 0.15, 1.85), (0, 3.3, 2.85, 0.15, 1.55), (0, 4.9, 3.0, 1.3, 1.4)], float)


def sofa_corners(x, y, th, L=SOFA[0], B=SOFA[1]):
    c, s = math.cos(th), math.sin(th)
    return [(x + u * c - v * s, y + u * s + v * c) for u, v in ((L / 2, B / 2), (-L / 2, B / 2), (-L / 2, -B / 2), (L / 2, -B / 2))]


def sofa_gap(x, y, th):
    """distance between the sofa and the nearest wall, 0 if they overlap (exact)"""
    P = sofa_corners(x, y, th)
    d = 1e9
    for k, a, b, w, h in FLAT:
        for i in range(4):
            d = min(d, seg_box(*P[i], *P[(i + 1) % 4], a, b, w, h))
        c, s = math.cos(th), math.sin(th)
        for q in ((a, b), (a + w, b), (a, b + h), (a + w, b + h)):  # a wall corner inside the sofa
            u, v = (q[0] - x) * c + (q[1] - y) * s, -(q[0] - x) * s + (q[1] - y) * c
            if abs(u) < SOFA[0] / 2 and abs(v) < SOFA[1] / 2:
                return 0.0
    return d


def sofa_maps(margin=0.03, cell=0.05, na=36):
    """for each angle: which places of the centre are forbidden? The sofa must keep a margin, so that the way between two states is free, too"""
    nx, ny = round(6.2 / cell), round(4.4 / cell)
    return np.array([[[sofa_gap((x + 0.5) * cell, (y + 0.5) * cell, k * math.pi / na) < margin for x in range(nx)] for y in range(ny)] for k in range(na)])


def sofa_plan(M, s=(28, 60, 18), g=(100, 13, 0), turn=1.6):
    na, ny, nx = M.shape
    Q, D, P, done = [(0, s)], {s: 0}, {}, set()
    while Q:
        _, c = heapq.heappop(Q)
        if c in done:
            continue
        done.add(c)
        if c == g:
            break
        for dx, dy, dk, l in [(a, b, 0, math.hypot(a, b)) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b] + [(0, 0, 1, turn), (0, 0, -1, turn)]:
            n = (c[0] + dx, c[1] + dy, (c[2] + dk) % na)
            if M[n[2], n[1], n[0]]:
                continue
            v = D[c] + l
            if v < D.get(n, 1e9) - 1e-12:
                D[n], P[n] = v, c
                heapq.heappush(Q, (v + math.hypot(n[0] - g[0], n[1] - g[1]), n))
    p = [g]
    while p[-1] != s:
        p.append(P[p[-1]])
    return p[::-1], len(done)


# ───────────── a hall with two ways around one block: the upper one is shorter
TWO = np.array([(0, 4.0, 1.2, 4.4, 3.8)], float)
TWO_S, TWO_G = np.array([0.8, 2.4]), np.array([11.6, 2.4])
