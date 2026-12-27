"""The programs that stand on the Go deeper slides of C5, part 2. The deck script reads them from this file
(between "# [name" and "# name]"), so the program on the slide is the program that was tested here.
    python C5/C5_part2_code_on_slides.py           runs all tests
    python C5/C5_part2_code_on_slides.py simple    only the special cases, needs nothing but Python 3.8 or newer"""

from heapq import heappop, heappush
from math import atan2, cos, dist, hypot, inf, pi, sin, sqrt, tan


# [hybrid
def hybrid_astar(start, goal, guess):
    queue = [(guess(start), 0.0, start, None)]
    came = {}                 # box: (car, box before)
    while queue:
        _, price, car, before = heappop(queue)
        box = box_of(car)     # 40 cm, 40 cm, 5 degrees
        if box in came:
            continue          # this box has its car
        came[box] = (car, before)
        if near(car, goal):
            return way_back(came, box)
        for piece in PIECES:  # 5 angles, 2 directions
            new = drive(car, piece)
            if box_of(new) in came or hits(car, piece):
                continue
            p = price + cost(piece)
            heappush(queue,
                     (p + guess(new), p, new, box))
    return None               # no way with these boxes
# hybrid]


# [contact
def first_contact(length, body_at, gap, mu):
    s = 0.0
    while True:
        d = gap(body_at(s))   # distance to the things
        if d < 0.001:
            return s          # contact, to 1 mm
        if d > mu * (length - s):
            return None       # the rest is free
        s = min(length, s + d / mu)
# contact]


# [speeds
def speeds(bend, ds, top, side, along):
    v = [min(top, sqrt(side / max(k, 1e-9)))
         for k in bend]
    v[0] = v[-1] = 0.0
    def reach(a, b):          # from point a to point b
        used = v[a]**2 * bend[a] / side
        left = along * sqrt(max(0.0, 1 - used**2))
        return min(v[b], sqrt(v[a]**2 + 2 * left * ds))
    for i in range(1, len(v)):             # speed up
        v[i] = reach(i - 1, i)
    for i in reversed(range(len(v) - 1)):  # brake
        v[i] = reach(i + 1, i)
    return v
# speeds]


# [improve
def improve(trip):
    n = len(trip)
    while True:
        best = -1e-9, 0, 0
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b = trip[i - 1], trip[i]
                c, d = trip[j], trip[(j + 1) % n]
                change = (dist(a, c) + dist(b, d)
                          - dist(a, b) - dist(c, d))
                best = min(best, (change, i, j))
        _, i, j = best
        if i == 0:
            return trip       # no exchange helps
        trip[i:j + 1] = trip[i:j + 1][::-1]
# improve]


# [plan
def plan(places, goal, fall=100):
    V = dict.fromkeys(places, 0.0)
    def price(p, a):          # expected price of step a
        left, right = (-a[1], a[0]), (a[1], -a[0])
        total = 1.0
        for w, m in (0.8, a), (0.1, left), (0.1, right):
            q = (p[0] + m[0], p[1] + m[1])
            total += w * (fall if q in STAIRS
                          else V.get(q, V[p]))
        return total
    for _ in range(500):      # rounds
        for p in places - {goal}:
            V[p] = min(price(p, a) for a in STEPS)
    return {p: min(STEPS, key=lambda a: price(p, a))
            for p in places - {goal}}, V
# plan]

if __name__ == '__main__':
    import os, sys

    # ═════ special cases: start equals goal, no way, a car that has to reverse, very small and very sharp things
    # a car with a turning circle of 4 m on an empty place; a car is a point here, every piece is 0.7 m long
    PIECES = [(d, k / 4) for d in (1, -1) for k in (-1, -0.5, 0, 0.5, 1)]
    SIDE_ = 12.0

    def drive(car, piece):
        (x, y, t), (d, k) = car, piece
        l = 0.7 * d
        if k:
            return x + (sin(t + k * l) - sin(t)) / k, y - (cos(t + k * l) - cos(t)) / k, t + k * l
        return x + l * cos(t), y + l * sin(t), t

    turn = lambda a: abs((a + pi) % (2 * pi) - pi)
    box_of = lambda c: (int(c[0] // 0.4), int(c[1] // 0.4), round(c[2] / (pi / 36)) % 72)
    outside = lambda c: not (0 < c[0] < SIDE_ and 0 < c[1] < SIDE_)
    hits = lambda c, p: outside(drive(c, p))
    cost = lambda p: 0.7 * (1.5 if p[0] < 0 else 1.0)
    near = lambda c, g: dist(c[:2], g[:2]) < 0.4 and turn(c[2] - g[2]) < pi / 18

    def way_back(came, box):
        w = []
        while box is not None:
            w.append(came[box][0])
            box = came[box][1]
        return w[::-1]

    def search(a, b):
        return hybrid_astar(a, b, lambda c: max(0, dist(c[:2], b[:2]) - 0.4))

    def backwards(w):
        return sum((q[0] - p[0]) * cos(p[2]) + (q[1] - p[1]) * sin(p[2]) < 0 for p, q in zip(w, w[1:]))

    a = (3.0, 6.0, 0.0)
    assert search(a, a) == [a]                                    # start equals goal
    w = search(a, (10.0, 6.0, 0.0))
    assert len(w) == 11 and backwards(w) == 0                     # straight on: 10 pieces of 0.7 m
    w = search((11.5, 6.0, 0.0), (6.0, 6.0, 0.0))                 # a wall in front of the car: it has to reverse
    assert w and backwards(w) == len(w) - 1
    w = search(a, (3.0, 8.0, 0.0))                                # two metres to the left: forwards and backwards
    assert w and 0 < backwards(w) < len(w) - 1
    assert all(turn(q[2] - p[2]) <= 0.7 / 4 + 1e-9 and abs(dist(p[:2], q[:2]) - 0.7) < 0.01 for p, q in zip(w, w[1:]))   # no bend below the limit
    SIDE_ = 5.0
    assert search((2.5, 2.5, 0.0), (20.0, 2.5, 0.0)) is None      # no way: the goal lies outside

    # contact at the beginning, a thing that is never reached, a thing that moves away
    assert first_contact(1.0, lambda s: s, lambda s: 0.0, 1.0) == 0.0
    assert first_contact(0.0, lambda s: s, lambda s: 0.5, 1.0) is None
    assert first_contact(1.0, lambda s: s, lambda s: 0.5 + s, 1.0) is None

    # speeds: a straight way, a very short one, a very sharp bend. Every rule is tested at every point
    for bend, ds in ([0.0] * 201, 0.1), ([0.0] * 2, 0.1), ([0.0] * 3, 0.1), ([0.0] * 100 + [50.0] + [0.0] * 100, 0.05), ([2.0] * 101, 0.05):
        v = speeds(bend, ds, 1.0, 0.5, 0.6)
        assert v[0] == v[-1] == 0 and max(v) <= 1.0 and all(q * q * k <= 0.5 + 1e-9 for q, k in zip(v, bend))
        assert all(abs(q * q - p * p) / 2 / ds <= 0.6 + 1e-9 for p, q in zip(v, v[1:]))

    # round trips: nothing, one, two and three places, two equal places, a crossing
    for t in [], [(0, 0)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, 1)], [(0, 0), (0, 0), (1, 1), (1, 1)]:
        assert sorted(improve(t[:])) == sorted(t)
    assert improve([(0, 0), (1, 1), (1, 0), (0, 1)]) in ([(0, 0), (1, 0), (1, 1), (0, 1)], [(0, 0), (0, 1), (1, 1), (1, 0)])

    # the wet floor: the goal has no action, a floor without stairs, a place that nobody can leave
    STEPS, STAIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)], set()
    policy, V = plan({(x, 0) for x in range(4)}, (3, 0))
    assert (3, 0) not in policy and all(policy[(x, 0)] == (1, 0) for x in range(3)) and abs(V[(2, 0)] - 1.25) < 1e-9
    policy, V = plan({(0, 0), (5, 5)}, (0, 0))
    assert V[(5, 5)] > 400                                        # no way: the price grows with every round
    print('special cases passed')
    if 'simple' in sys.argv:
        sys.exit()
    del drive, box_of, hits, cost, near, way_back, search, STEPS, STAIRS

    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
    import numpy as np
    import C5_part2_car_models_and_hybrid_a_star as CM

    # ── hybrid A* in the car park of the main slide
    (W, H, B), _, g = CM.lot()
    s = (3.2, 7.6, 0.0)
    NN, STEP = 7, 0.7

    def drive(car, piece, part=1.0):
        d, st = piece
        x, y, t = car
        k, l = tan(st * CM.SMAX) / CM.L_, d * STEP * part
        if k:
            return x + (sin(t + k * l) - sin(t)) / k, y - (cos(t + k * l) - cos(t)) / k, t + k * l
        return x + l * cos(t), y + l * sin(t), t

    PIECES = [(d, st) for d in (1, -1) for st in (-1, -0.5, 0, 0.5, 1)]
    box_of = lambda c: (int(c[0] / 0.4), int(c[1] / 0.4), round(c[2] / (pi / 36)) % 72)
    hits = lambda c, p: any(CM.hit(*drive(c, p, (i + 1) / NN), 0.08, W, H, B) for i in range(NN))
    cost = lambda p: STEP * (1.5 if p[0] < 0 else 1.0)
    near = lambda c, g: hypot(c[0] - g[0], c[1] - g[1]) < 0.3 and abs((c[2] - g[2] + pi) % (2 * pi) - pi) < pi / 24

    def way_back(came, box):
        w = []
        while box is not None:
            w.append(came[box][0])
            box = came[box][1]
        return w[::-1]

    w = hybrid_astar(tuple(map(float, s)), g, lambda c: max(0, hypot(c[0] - g[0], c[1] - g[1]) - 0.3))
    print('hybrid A*: pieces', len(w) - 1, 'metres', round((len(w) - 1) * STEP, 1), 'last car', [round(v, 2) for v in w[-1]], 'goal', [round(float(v), 2) for v in g])
    assert w and near(w[-1], g)

    # ── first contact: the post of the main slide
    import json

    J = json.load(open(ROOT + '/C5/C5_part2_numbers_all.json'))
    k = tan(CM.SMAX) / CM.L_
    post = J['post']['post']
    x0, x1, wy = -CM.REAR, CM.LEN - CM.REAR, CM.WID / 2

    def gap(car):
        dx, dy = post[0] - car[0], post[1] - car[1]
        u, v = cos(car[2]) * dx + sin(car[2]) * dy, -sin(car[2]) * dx + cos(car[2]) * dy
        return hypot(max(x0 - u, 0, u - x1), max(abs(v) - wy, 0)) - 0.05

    c = first_contact(2.8, lambda s: (sin(k * s) / k, (1 - cos(k * s)) / k, k * s), gap, J['post']['speed_bound'])
    print('first contact', c, 'before', J['post']['contact'])
    assert abs(c - J['post']['contact']) < 0.002
    # a wall one metre ahead: contact exactly at the end of a movement of 1 m, none in a movement of 0.99 m
    assert abs(first_contact(1.0, lambda s: s, lambda s: 1.0 - s, 1.0) - 1.0) < 0.002
    assert first_contact(0.99, lambda s: s, lambda s: 1.0 - s, 1.0) is None and abs(first_contact(1.0, lambda s: s, lambda s: 1.0 - s, 3.0) - 1.0) < 0.002

    # ── speeds with a shared grip on the way through the library
    from C5_part2_smooth_paths import profile, duration

    r = np.random.default_rng(1)
    S = np.linspace(0, 20, 801)
    bend = np.abs(np.interp(S, np.linspace(0, 20, 21), r.uniform(0, 1, 21)))
    v = speeds(list(bend), S[1], 1.0, 0.5, 0.6)
    u, _ = profile(S, bend, 1.0, 0.5, 0.6, 0.6, circle=True)
    print('speeds: largest difference to the program of the numbers', np.abs(np.array(v) - u).max())
    assert np.abs(np.array(v) - u).max() < 1e-9

    # ── round trip
    P = [tuple(p) for p in r.uniform(0, 100, (20, 2))]
    L = lambda t: sum(dist(a, b) for a, b in zip(t, t[1:] + t[:1]))
    a = L(P)
    b = improve(P[:])
    print('round trip', round(a), round(L(b)))
    assert L(b) < a and set(b) == set(P)
    # the 200 sets of the table: the same results as the program of the numbers
    sys.argv = ['x', 'none']
    from C5_part2_numbers_all import places as twenty, nearest_first, two_opt, tour_len

    worst = 0
    for seed in range(200):
        P = twenty(np.random.default_rng(seed), 20)
        o = nearest_first(P)
        worst = max(worst, abs(L(improve([P[i] for i in o])) - tour_len(P, two_opt(P, o)[-1])))
    print('round trips: largest difference to the program of the numbers', worst)
    assert worst < 1e-6

    # ── the wet floor of the main slide
    STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    STAIRS = {(x, 4) for x in range(2, 9)}
    places = {(x, y) for x in range(11) for y in range(6)} - STAIRS
    policy, V = plan(places, (9, 4))
    p, n = (1, 4), 0
    while p != (9, 4) and n < 50:
        p, n = (p[0] + policy[p][0], p[1] + policy[p][1]), n + 1
    print('wet floor: steps', n, 'expected price', round(V[(1, 4)], 2))
    assert n == J['wet']['wet_steps'] and abs(V[(1, 4)] - J['wet']['wet_cost']) < 0.01
    print('all tests passed')
    import re

    for name, block in re.findall(r'(?s)# \[(\w+)\n(.*?)# \1\]', open(__file__).read()):
        L = block.rstrip().split('\n')
        print(name, len(L), 'lines, longest', max(map(len, L)))
