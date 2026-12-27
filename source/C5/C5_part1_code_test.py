"""Runs the two programs that stand on the slides C5.G1 and C5.G9 and in the book, also at their limits. Needs only Python (3.8 or newer).
With numpy and numba it also compares the choice of local_plan with the planner of the animations (C5_part1_local_planner.dwa).
    python C5/C5_part1_code_test.py"""

import re, sys, random
from heapq import heappop, heappush
from math import inf, hypot, cos, sin
from pathlib import Path

deck = Path(__file__).with_name('C5_part1_deck.js').read_text()
code = [m for m in re.findall(r'D\.code\(\s*s,\s*`(.*?)`', deck, re.S)]
SEARCH = next(c for c in code if 'def search' in c)
LOCAL = next(c for c in code if 'def local_plan' in c)


def way_back(parent, goal):
    way = [goal]
    while way[-1] in parent:
        way.append(parent[way[-1]])
    return way[::-1]


def neighbours(c):
    """eight neighbours. A diagonal step is left out if one of the two cells beside it is blocked (cost is the map of the present test)"""
    free = lambda dx, dy: (c[0] + dx, c[1] + dy) in cost
    return [((c[0] + dx, c[1] + dy), 1 if dx * dy == 0 else 2**0.5) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy) and (dx * dy == 0 or (free(dx, 0) and free(0, dy)))]


exec(SEARCH)
worth = lambda cost, way: sum(cost[b] * hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(way, way[1:]))
random.seed(1)
n = no = 0
for _ in range(300):
    cost = {(x, y): random.choice((1, 1, 1, 3)) for x in range(20) for y in range(20) if random.random() > 0.2}
    s, g = (0, 0), (19, 19)
    cost[s] = cost[g] = 1
    octile = lambda c: max(abs(c[0] - g[0]), abs(c[1] - g[1])) + (2**0.5 - 1) * min(abs(c[0] - g[0]), abs(c[1] - g[1]))
    a, b, w = search(cost, s, g, lambda c: 0), search(cost, s, g, octile), search(cost, s, g, lambda c: 2 * octile(c))
    if a is None:
        assert b is None and w is None
        no += 1
        continue
    n += 1
    assert abs(worth(cost, a) - worth(cost, b)) < 1e-9 and worth(cost, w) <= 2 * worth(cost, a) + 1e-9
print('search:', n, 'maps: A* as cheap as Dijkstra, weight 2 within its bound;', no, 'maps without a way; blocked goal:', search(cost := {(0, 0): 1}, (0, 0), (5, 5), lambda c: 0), '; start = goal:', search(cost, (0, 0), (0, 0), lambda c: 0))

# a finished cell that is put away too early (mistake 1 of the slide): with equal prices Dijkstra survives it, A* does not
early = SEARCH.replace('        if cell in done:\n            continue\n        done.add(cell)\n', '').replace('                price[new], parent[new] = g, cell\n', '                price[new], parent[new] = g, cell\n                done.add(new)\n').replace('def search', 'def early_search')
assert early.count('done.add(new)') == 1 and 'if cell in done' not in early
exec(early)
eight = neighbours
neighbours = lambda c: [(n, l) for n, l in eight(c) if l == 1]
MAZE = ['.#.G.', '#..#.', '#....', '.....', '....S']
cost = {(x, y): 1 for y, row in enumerate(MAZE) for x, q in enumerate(row) if q != '#'}
steps = lambda c: abs(c[0] - 3) + abs(c[1] - 0)
r_ = [len(f(cost, (4, 4), (3, 0), g)) - 1 for f in (search, early_search) for g in (steps, lambda c: 0)]
print('done too early, 5 x 5 cells: right', r_[:2], ' wrong with A*, right with Dijkstra', r_[2:])
assert r_ == [5, 5, 7, 5]
neighbours = eight

# equal sums (C5.G1): an empty room of 48 x 24 cells
RUN = SEARCH.replace('return way_back(parent, goal)', 'return len(done)')
cost = {(x, y): 1 for x in range(48) for y in range(24)}
s, g = (4, 4), (43, 16)
octile = lambda c: max(abs(c[0] - g[0]), abs(c[1] - g[1])) + (2**0.5 - 1) * min(abs(c[0] - g[0]), abs(c[1] - g[1]))
exec(RUN)
a = search(cost, s, g, octile)
exec(RUN.replace('(g + guess(new), new)', '(round(g + guess(new), 6), guess(new), new)').replace('_, cell = heappop', '_, _, cell = heappop').replace('[(guess(start), start)]', '[(guess(start), 0, start)]'))
b = search(cost, s, g, octile)
print('empty room: as printed', a, 'cells, with (round(sum, 6), guess, cell)', b)
assert b == 40
exec(SEARCH)

cost = {(0, 0): 1, (1, 1): 1}
print('two blocked cells that touch at a corner:', search(cost, (0, 0), (1, 1), lambda c: 0))

# the graph of C5.G2: the guess is never too high, but it is not consistent. This program keeps the first price of C and returns the way of 7
G2 = dict(S=[('A', 1), ('C', 3)], A=[('S', 1), ('C', 1)], C=[('S', 3), ('A', 1), ('G', 4)], G=[('C', 4)])
grid, neighbours = neighbours, lambda n: G2[n]
cost, h = dict.fromkeys(G2, 1), dict(S=6, A=5, C=1, G=0)
w, d = search(cost, 'S', 'G', h.get), search(cost, 'S', 'G', lambda n: 0)
long = lambda w: sum(dict(G2[a])[b] for a, b in zip(w, w[1:]))
assert (w, long(w), d, long(d)) == (list('SCG'), 7, list('SACG'), 6)
print('not consistent:', w, long(w), ' without a guess:', d, long(d))
neighbours = grid

SPEEDS, TURNS, R = [0, 0.12, 0.24, 0.36, 0.48, 0.6], [-1.5 + 3 * i / 16 for i in range(17)], 0.20
distance = lambda p, things: min((hypot(p[0] - x, p[1] - y) - r for x, y, r in things), default=9)
progress = lambda robot, p, path: hypot(robot[0] - path[0], robot[1] - path[1]) - hypot(p[0] - path[0], p[1] - path[1])     # path: here only the point ahead


def simulate(robot, v, w, T):
    x, y, a, u, o = robot
    way = []
    for _ in range(round(T / 0.1)):
        u += min(max(v - u, -0.1), 0.06)
        o += min(max(w - o, -0.3), 0.3)
        a += o * 0.1
        x += u * cos(a) * 0.1
        y += u * sin(a) * 0.1
        way.append((x, y))
    return way


exec(LOCAL)
r = (0, 0, 0, 0.3, 0)
print('local_plan: free', local_plan(r, (1.3, 0), []), ' post ahead', local_plan(r, (1.3, 0), [(0.9, 0, 0.2)]), ' shut in', local_plan(r, (1.3, 0), [(0.2, 0, 0.1)]))

# by hand: 0.6 m/s straight on, 2 s, the point is 1.8 m ahead: progress 1.2 m, gap more than 0.5 m, so 1.2 + 0.8 x 0.5 + 0.3 x 0.6 = 1.78
r = (0, 0, 0, 0.6, 0)
end = simulate(r, 0.6, 0, 2.0)[-1]
assert abs(progress(r, end, (1.8, 0)) - 1.2) < 1e-9 and abs(progress((5, 0, 0, 0, 0), (4, 0), (1.8, 0)) - 1) < 1e-9
assert local_plan(r, (1.8, 0), []) == (0.6, 0)
scores = LOCAL.replace('return best ', 'return points ').replace('def local_plan', 'def best_score')
exec(scores)
print('best score straight on:', round(best_score(r, (1.8, 0), []), 6))
assert abs(best_score(r, (1.8, 0), []) - 1.78) < 1e-9
assert best_score(r, (1.8, 0), [(0, 0, 0.3)]) == -inf and local_plan(r, (1.8, 0), [(0, 0, 0.3)]) == (0, 0)
try:
    import numpy as np
    sys.argv = ['x', 'none']
    from C5_part1_local_planner import dwa, VS, WS
except ImportError:
    print('no numpy or numba: not compared with the planner of the animations')
else:
    same = 0
    for _ in range(300):
        r = (0, 0, random.uniform(-3, 3), random.uniform(0, 0.6), random.uniform(-1.5, 1.5))
        goal = (random.uniform(-1.8, 1.8), random.uniform(-1.8, 1.8))
        things = [(random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5), random.uniform(0.05, 0.4)) for _ in range(3)]
        W_ = np.array([(1, x + 50, y + 50, q, 0) for x, y, q in things], float)
        T, Q = dwa(W_, np.array([100.0, 100.0]), np.array([[goal[0] + 50, goal[1] + 50]]), np.array([50, 50, *r[2:]], float), np.zeros((0, 5)), 0.0, np.array([1, 0.8, 0.3]), VS, WS)
        b = best_score(r, goal, things)
        assert (b == -inf and Q[:, 3].max() < -1e8) or abs(b - Q[:, 3].max()) < 1e-9
        same += 1
    print('the same best score as the planner of the animations in', same, 'random places')
