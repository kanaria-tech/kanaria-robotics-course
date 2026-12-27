"""Road networks (topic C5.7): random cities, Dijkstra, and shortcuts made in advance (contraction hierarchies).
Used by C5_part2_numbers_all.py and by the pictures."""

import math, heapq
import numpy as np


def city(n, sp, jit, drop, seed, main=4):
    r = np.random.default_rng(seed)
    P = [((i + 0.5) * sp + r.normal() * jit, (j + 0.5) * sp + r.normal() * jit) for j in range(n) for i in range(n)]
    E = {}
    for j in range(n):
        for i in range(n):
            a = j * n + i
            for b, mn in ((a + 1, j % main == main // 2) if i < n - 1 else (None, 0), (a + n, i % main == main // 2) if j < n - 1 else (None, 0)):
                if b is not None and (mn or r.random() > drop):
                    E[a, b] = (math.dist(P[a], P[b]) / (2.2 if mn else 1.0), bool(mn))
    return P, E


def adj(E):
    A = {}
    [
        A.setdefault(a, []).append((b, w[0] if isinstance(w, tuple) else w)) or A.setdefault(b, []).append((a, w[0] if isinstance(w, tuple) else w))
        for (a, b), w in E.items()
    ]
    return A


def dij(A, s, g=None):
    D = {s: 0.0}
    P = {}
    Q = [(0.0, s)]
    o = []
    dn = set()
    while Q:
        d, u = heapq.heappop(Q)
        if u in dn:
            continue
        dn.add(u)
        o.append(u)
        if u == g:
            break
        for v, w in A.get(u, []):
            if d + w < D.get(v, 1e18):
                D[v] = d + w
                P[v] = u
                heapq.heappush(Q, (d + w, v))
    return D, P, o


def back(P, s, g):
    p = [g]
    [p.append(P[p[-1]]) for _ in iter(lambda: p[-1] != s, False)]
    return p[::-1]


class CH:
    def __init__(s, E):
        s.A = {}
        [s.A.setdefault(a, {}).__setitem__(b, w) or s.A.setdefault(b, {}).__setitem__(a, w) for (a, b), (w, _) in E.items()]
        s.up = {}
        s.rank = {}
        s.log = []
        Q = [(s.ed(v)[0], v) for v in s.A]
        heapq.heapify(Q)
        k = 0
        dp = {v: 0 for v in s.A}
        while Q:
            _, v = heapq.heappop(Q)
            if v in s.rank:
                continue
            e, sc = s.ed(v)
            e += dp[v]
            if Q and e > Q[0][0]:
                heapq.heappush(Q, (e, v))
                continue
            s.up[v] = dict(s.A[v])
            s.rank[v] = k
            k += 1
            s.log.append((v, [(a, b, w) for a, b, w in sc]))
            for a in s.A[v]:
                del s.A[a][v]
                dp[a] = max(dp[a], dp[v] + 1)
            for a, b, w in sc:
                s.A[a][b] = min(w, s.A[a].get(b, 1e18))
                s.A[b][a] = s.A[a][b]
            del s.A[v]

    def ed(s, v):
        N = list(s.A[v].items())
        sc = []
        for i, (a, wa) in enumerate(N):
            mx = wa + max([w for _, w in N[i + 1 :]] + [0])
            D = {a: 0.0}
            Q = [(0.0, a)]
            h = 0
            while Q and h < 60:
                d, u = heapq.heappop(Q)
                h += 1
                if d > D.get(u, 1e18):
                    continue
                if d > mx:
                    break
                for x, w in s.A[u].items():
                    if x != v and d + w < D.get(x, 1e18):
                        D[x] = d + w
                        heapq.heappush(Q, (d + w, x))
            for b, wb in N[i + 1 :]:
                if D.get(b, 1e18) > wa + wb + 1e-9:
                    sc.append((a, b, wa + wb))
        return len(sc) - len(N), sc

    def query(s, a, b):
        D = [{a: 0.0}, {b: 0.0}]
        Q = [[(0.0, a)], [(0.0, b)]]
        dn = [[], []]
        best = 1e18
        for i in (0, 1):
            while Q[i]:
                d, u = heapq.heappop(Q[i])
                if d > D[i].get(u, 1e18):
                    continue
                if d >= best:
                    break
                dn[i].append(u)
                for v, w in s.up[u].items():
                    if s.rank[v] > s.rank[u] and d + w < D[i].get(v, 1e18):
                        D[i][v] = d + w
                        heapq.heappush(Q[i], (d + w, v))
        best = min((D[0][v] + D[1][v] for v in D[0] if v in D[1]), default=1e18)
        return best, dn


# ---- hospital floor, metres (62 x 30)
HN = dict(
    Pharmacy=(4, 26),
    a=(4, 15),
    b=(18, 15),
    Kitchen=(18, 26),
    c=(32, 15),
    Lift=(32, 26),
    d=(46, 15),
    WardA=(46, 26),
    e=(58, 15),
    WardB=(58, 26),
    f=(4, 4),
    g=(32, 4),
    h=(58, 4),
    Lab=(18, 4),
)
HE = [
    ('Pharmacy', 'a', 0, 1.2),
    ('a', 'b', 1, 1.2),
    ('b', 'Kitchen', 0, 1.2),
    ('b', 'c', 1, 0.5),
    ('c', 'Lift', 0, 1.2),
    ('c', 'd', 1, 0.5),
    ('d', 'WardA', 0, 1.2),
    ('d', 'e', 0, 1.2),
    ('e', 'WardB', 0, 1.2),
    ('a', 'f', 0, 1.2),
    ('f', 'Lab', 0, 1.2),
    ('Lab', 'g', 0, 1.2),
    ('g', 'h', 0, 1.2),
    ('h', 'e', 0, 1.2),
    ('g', 'c', 0, 1.2),
]
CN = dict(
    Gate=(110, 480), Library=(350, 330), Canteen=(560, 520), Lab=(610, 180), Dorm=(880, 430), Sports=(1090, 560), Office=(1080, 200), Garden=(330, 110)
)
CE = [
    ('Gate', 'Library', 4, ''),
    ('Gate', 'Canteen', 7, ''),
    ('Library', 'Garden', 3, ''),
    ('Library', 'Lab', 2, 'stairs'),
    ('Library', 'Canteen', 4, ''),
    ('Garden', 'Lab', 5, ''),
    ('Canteen', 'Dorm', 5, ''),
    ('Lab', 'Office', 9, ''),
    ('Lab', 'Dorm', 4, 'one way'),
    ('Dorm', 'Office', 4, ''),
    ('Dorm', 'Sports', 4, ''),
    ('Sports', 'Office', 6, ''),
]
