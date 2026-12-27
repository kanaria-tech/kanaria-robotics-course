"""How much faster are several robots? The exploration of E1_part1_exploration_simulation.py in 40 different offices.

New here: the walls, doors and tables of the office are drawn by chance, and two robots cannot stand in the same place
(a robot waits when another one is closer than 50 cm in its way, and looks for a way around it after three steps).
A run ends when 98.5% of the free floor has been seen.
Also calculated: how many steps it takes at least from the twelve places in front of the door, if every robot knew the
building (the way to the last place that must be seen), and what happens when the robots do not keep away from the goals
of the others.

    python3 E1/E1_part1_exploration_offices.py      writes E1_part1_exploration_offices.json
"""

import json, math, os, sys, random
from collections import deque
from concurrent.futures import ProcessPoolExecutor
from statistics import mean, pstdev

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import numpy as np
import E1_part1_exploration_simulation as ex

W, H = ex.W, ex.H
NEAR = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))


def office(seed):
    """seed 0: the office of the animation. Others: four to six rooms above and below the corridor"""
    if seed == 0:
        return ex.plan()
    r = random.Random(seed)
    while True:
        g = np.ones((H, W), int)
        g[1:-1, 1:-1] = 0
        g[14, :] = g[23, :] = 1
        for y0, y1, wall, n in ((1, 14, 14, r.randint(4, 6)), (24, H - 1, 23, r.randint(3, 5))):
            cut = [round((W - 1) * (i + 1) / n + r.uniform(-2.5, 2.5)) for i in range(n - 1)]
            edge = [0] + cut + [W - 1]
            for c in cut:
                g[(slice(0, 15) if wall == 14 else slice(23, H)), c] = 1
            for a, b in zip(edge, edge[1:]):
                d = r.randint(a + 3, b - 3)
                g[wall, d - 1 : d + 2] = 0  # door, 75 cm
                w, h = r.randint(3, 6), r.randint(3, 5)
                x, y = r.randint(a + 3, max(a + 3, b - 3 - w)), r.randint(y0 + 2, max(y0 + 2, y1 - 3 - h))
                g[y : y + h, x : min(x + w, b - 2)] = 1
        for _ in range(2):
            x = r.randint(14, W - 6)
            g[18:20, x : x + 2] = 1
        D, _ = ex.bfs(lambda c: g[c[1], c[0]] == 0, (2, 16))
        if len(D) == int((g == 0).sum()):
            return g


starts = lambda n: [(2 + 2 * (i // 4), 16 + 2 * (i % 4)) for i in range(n)]


def explore(g, n, block=True, Tm=1500, stop=0.985, rec=None, split=True):
    """split: keep away from the goals of the others. rec: a list that gets (places of the robots, who has seen each place first) after every step"""
    pos = starts(n)
    cells = [(x, y) for y in range(H) for x in range(W) if not g[y, x]]
    K = -np.ones((H, W), int)
    own = -np.ones((H, W), int)
    goal, path, wait = [None] * n, [[] for _ in range(n)], [0] * n
    waited = 0
    for t in range(Tm):
        for i in range(n):
            for x, y in ex.see(g, pos[i]):
                own[y, x] = i if own[y, x] < 0 else own[y, x]
                K[y, x] = g[y, x]
        if rec is not None:
            rec.append((pos[:], own.copy()))
        if sum(K[y, x] >= 0 for x, y in cells) / len(cells) >= stop:
            return t, waited
        fr = lambda c: K[c[1], c[0]] == 0 and any(K[c[1] + b, c[0] + a] < 0 for a, b in NEAR[:4])
        for i in range(n):
            taken = [pos[j] for j in range(n) if j != i] if block else []
            near = lambda c: any(abs(c[0] - q[0]) < 2 and abs(c[1] - q[1]) < 2 for q in taken)
            if not path[i] or not fr(goal[i]) or wait[i] >= 3:
                avoid = wait[i] >= 3
                D, order = ex.bfs(lambda c: K[c[1], c[0]] == 0 and not (avoid and near(c) and c != pos[i]), pos[i])
                claimed = [goal[j] for j in range(n) if j != i and goal[j]]
                cand = [c for c in order if fr(c)]
                far = [c for c in cand if all(math.dist(c, q) > 10 for q in claimed)] if split else []
                wait[i] = 0
                if not cand:
                    path[i] = []
                    continue
                goal[i] = (far or cand)[0]
                w = [goal[i]]
                while D[w[-1]] is not None:
                    w.append(D[w[-1]])
                path[i] = w[::-1][1:]
            if path[i]:
                c = path[i][0]
                closer = any(max(abs(c[0] - q[0]), abs(c[1] - q[1])) < 2 and max(abs(c[0] - q[0]), abs(c[1] - q[1])) <= max(abs(pos[i][0] - q[0]), abs(pos[i][1] - q[1])) for q in taken)
                if closer:
                    wait[i] += 1
                    waited += 1
                else:
                    pos[i] = path[i].pop(0)
                    wait[i] = 0
    return None, waited


def at_least(g, stop=0.985):
    """Robots that know the building drive straight to where a place can be seen, from the nearest of the twelve starts.
    The slowest 1.5% of the places are left out, as above"""
    first = {}
    for start in starts(12):
        D, order = ex.bfs(lambda c: g[c[1], c[0]] == 0, start)
        far = {start: 0}
        for p in order:  # nearest places first
            n = far[p] = 0 if D[p] is None else far[D[p]] + 1
            for c in ex.see(g, p):
                if not g[c[1], c[0]] and n < first.get(c, 1e9):
                    first[c] = n
    v = sorted(first.values())
    return v[math.ceil(stop * int((g == 0).sum())) - 1]


def job(a):
    s, n, b = a
    g = office(s)
    if n == 0:
        return s, n, b, at_least(g)
    return (s, n, b, *(explore(g, n, split=False) if b == 'no split' else explore(g, n, b)))


if __name__ == '__main__':
    M = 40
    jobs = [(s, n, b) for s in range(M + 1) for n in (1, 2, 3, 4, 6, 8, 12) for b in (True, False) if b or n > 1] + [(s, 0, True) for s in range(M + 1)] + [(s, n, 'no split') for s in range(M + 1) for n in (2, 4, 8)]
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as pool:
        R = list(pool.map(job, jobs, chunksize=4))
    T = {(s, n, b): v[0] for s, n, b, *v in R}
    Wt = {(s, n, b): v[1] for s, n, b, *v in R if n}
    out = {}
    print('not finished:', [k for k, v in T.items() if v is None])
    for b in (True, False):
        for n in (1, 2, 3, 4, 6, 8, 12):
            q = [T[s, n, b or n == 1] for s in range(1, M + 1)]
            sp = [T[s, 1, True] / v for s, v in zip(range(1, M + 1), q)]
            o = dict(steps=mean(q), sd=pstdev(q), lo=min(q), hi=max(q), faster=mean(sp), faster_lo=min(sp), faster_hi=max(sp), waited=mean(Wt[s, n, b or n == 1] for s in range(1, M + 1)), animation=T[0, n, b or n == 1])
            out[f"{n}{'' if b else ' through each other'}"] = o
            print(n, 'blocking' if b else 'free    ', {k: round(v, 2) for k, v in o.items()})
    for n in (2, 4, 8):
        q, z = [T[s, n, 'no split'] for s in range(1, M + 1)], [T[s, n, True] for s in range(1, M + 1)]
        ok = [(a, b) for a, b in zip(q, z) if a]
        out[f'{n} all to the nearest'] = dict(steps=mean(a for a, _ in ok), sd=pstdev(a for a, _ in ok), slower=sum(a > b for a, b in ok), same=sum(a == b for a, b in ok), offices=len(ok), animation=T[0, n, 'no split'])
        print(n, 'robots, everybody drives to the nearest frontier', out[f'{n} all to the nearest'])
    q = [T[s, 0, True] for s in range(1, M + 1)]
    most = [T[s, 1, True] / T[s, 0, True] for s in range(1, M + 1)]
    out['at least'] = dict(steps=mean(q), lo=min(q), hi=max(q), animation=T[0, 0, True], faster=mean(most), faster_lo=min(most), faster_hi=max(most))
    print('at least', out['at least'])
    json.dump(out, open(ROOT + '/E1/E1_part1_exploration_offices.json', 'w'), indent=1)
