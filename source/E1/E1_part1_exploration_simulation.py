"""robots explore an office; frontier exploration; each robot knows only the shared map. Saves tracks for the animation."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math, json
from collections import deque

W, H = 64, 38


def plan():
    g = np.ones((H, W), int)
    g[1:-1, 1:-1] = 0
    g[14, :] = 1
    g[23, :] = 1  # corridor rows 15..22
    for x in (13, 26, 38, 51):
        g[:15, x] = 1
    for x in (16, 30, 45):
        g[23:, x] = 1
    for x in (6, 19, 32, 44, 57):
        g[14, x - 1 : x + 2] = 0
    for x in (8, 23, 37, 54):
        g[23, x - 1 : x + 2] = 0
    for y, x, h, w in (
        (5, 4, 3, 4),
        (4, 18, 5, 3),
        (3, 30, 3, 5),
        (6, 43, 3, 4),
        (4, 55, 6, 4),
        (28, 5, 5, 3),
        (30, 20, 3, 6),
        (28, 35, 6, 3),
        (29, 50, 3, 8),
        (18, 20, 2, 2),
        (18, 43, 2, 2),
    ):
        g[y : y + h, x : x + w] = 1
    return g


RAYS = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 120, endpoint=False)]


def see(g, p, r=9):
    out = set()
    for cx, cy in RAYS:
        for k in range(0, 2 * r + 1):
            x = int(round(p[0] + cx * k / 2))
            y = int(round(p[1] + cy * k / 2))
            out.add((x, y))
            if g[y, x]:
                break
    return out


def bfs(free, s):
    D = {s: None}
    q = deque([s])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            v = (u[0] + d[0], u[1] + d[1])
            if v not in D and free(v) and (d[0] == 0 or d[1] == 0 or (free((u[0] + d[0], u[1])) and free((u[0], u[1] + d[1])))):
                D[v] = u
                q.append(v)
    return D, order


def run(starts, share=True, Tm=900, stop=0.985):
    g = plan()
    reach = [(x, y) for y in range(H) for x in range(W) if not g[y, x]]
    n = len(starts)
    K = -np.ones((H, W), int)
    own = np.full((H, W), -1)
    P = [list([s]) for s in starts]
    pos = list(starts)
    goal = [None] * n
    path = [[] for _ in range(n)]
    hist = []
    for t in range(Tm):
        for i in range(n):
            for x, y in see(g, pos[i]):
                if K[y, x] < 0:
                    K[y, x] = g[y, x]
                    own[y, x] = i
        hist.append(own.copy())
        done = sum(K[y, x] >= 0 for x, y in reach) / len(reach)
        if done >= stop:
            break
        fr = lambda c: K[c[1], c[0]] == 0 and any(K[c[1] + b, c[0] + a] < 0 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        for i in range(n):
            if not path[i] or not fr(goal[i]):
                D, order = bfs(lambda c: K[c[1], c[0]] == 0, pos[i])
                claimed = [goal[j] for j in range(n) if j != i and goal[j]]
                cand = [c for c in order if fr(c)]
                far = [c for c in cand if all(math.dist(c, q) > 10 for q in claimed)]
                if not cand:
                    path[i] = []
                    continue
                c = (far or cand)[0]
                goal[i] = c
                w = [c]
                while D[w[-1]] is not None:
                    w.append(D[w[-1]])
                path[i] = w[::-1][1:]
            if path[i]:
                pos[i] = path[i].pop(0)
            P[i].append(pos[i])
    return t, P, hist


if __name__ == '__main__':
    import pickle

    door = lambda n: [(2 + 2 * (i // 4), 16 + 2 * (i % 4)) for i in range(n)]
    out = {}
    for n in (1, 2, 3, 4, 6, 8):
        t, P, h = run(door(n))
        out[n] = t
        print(n, t, round(out[1] / t, 2), flush=True)
        if n in (1, 4):
            pickle.dump((P, h), open(f'/tmp/robotics/E1/ex{n}.pkl', 'wb'))
    json.dump(out, open('E1/E1_part1_exploration_simulation.json', 'w'))
