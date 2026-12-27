"""Takes the programs out of the scripts of deck E1_2 and runs them, also at their limits.
   .venv/bin/python E1/E1_part2_check_slide_code.py
The JSON examples are compared with the official schemas if their folder is given as first argument."""
import collections, itertools, json, os, random, re, sys
from heapq import heappop, heappush

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1', ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet']
import numpy as np
from scipy.optimize import linear_sum_assignment as lsa
import E1_part2_paths as Q

text = ''.join(open(f'{ROOT}/E1/E1_part2_deck_slides_{p}.js').read() for p in 'abc')
CODE = re.findall(r'D\.code\(\s*s,\s*`(.*?)`', text, re.S)


def code(word):
    c = [c for c in CODE if word in c]
    assert len(c) == 1, (word, len(c))
    return c[0]


NET, ROAD, ONLY = Q.T.NET, Q.ROAD, Q.ONLY_ROAD
FAR = {}


def steps(a, b, net=NET):
    k = (b, id(net))
    if k not in FAR:
        FAR[k] = Q.far_from(b, net)
    return FAR[k][a]


# ---- E1.3: three lines with SciPy
g = {}
exec(code('linear_sum_assignment'), g)
assert list(g['robot']) == [0, 1, 2] and list(g['box']) == [1, 0, 2] and sum(g['seconds'][r][b] for r, b in zip(g['robot'], g['box'])) == 20

# ---- E1.4: A* with one more number, against the program of the measurements
LIMIT, count, none = 120, 0, 0
for seed in range(400):
    d = random.Random(seed)
    n = d.choice([2, 6, 12, 16])
    S, G = d.sample(ROAD, n), d.sample(ROAD, n)
    booked, moves, cells, forbidden, parked = set(), set(), set(), set(), {}
    free = lambda c, t: not any((c, k) in booked for k in range(t, LIMIT + 1))
    env = dict(steps=steps, heappop=heappop, heappush=heappush, stays_free=free, next_to=lambda c: NET[c], LIMIT=LIMIT, booked=booked, moves=moves)
    exec(code('def plan(start, goal)'), env)
    for a, b in zip(S, G):
        w, v = env['plan'](a, b), Q.plan(a, b, NET, Q.far_from(b, NET), cells, forbidden, parked, LIMIT)
        assert (w is None) == (v is None) and (w is None or len(w) == len(v)), (seed, a, b)
        count, none = count + 1, none + (w is None)
        if w is None:
            break
        for t, c in enumerate(w):
            assert (c, t) not in booked
        booked |= {(c, t) for t, c in enumerate(w)} | {(w[-1], t) for t in range(len(w), LIMIT + 1)}
        new = {(x, y, t) for t, (x, y) in enumerate(zip(w, w[1:]))}
        assert not any((y, x, t) in moves for x, y, t in new)
        moves |= new
        cells |= {(c, t) for t, c in enumerate(w)}
        forbidden |= {(y, x, t) for x, y, t in new}
        parked[w[-1]] = len(w) - 1
print('plan: the same length as the program of the measurements in', count, 'searches,', none, 'without a way')

# ---- E1.G11: the exercise in the notes
C = np.array([[7, 3, 6], [2, 8, 5], [4, 9, 1]])
assert C[lsa(C)].sum() == 6
C = np.array([[4, 5, 9], [5, 12, 13], [8, 14, 15]])
assert C[lsa(C)].sum() == 25

# ---- E1.G12: auction with prices
g = {}
exec(code('def auction(value, eps)'), g)
d = np.random.default_rng(1)
for k in range(2000):
    n = int(d.integers(2, 8))
    C = d.integers(0, 60, (n, n))
    o = g['auction']((-C).tolist(), 1 / (n + 1))
    assert sorted(o) == list(range(n)) and sum(C[r][b] for b, r in enumerate(o)) == C[lsa(C)].sum()
print('auction with prices: the best total in 2,000 random tables')

# ---- E1.G12: the steps of the proof for the total (lowest bid "how much longer is my tour")
def tour(s, js, D):
    return min(sum(D[a][b] for a, b in zip((s,) + p, p)) for p in itertools.permutations(js)) if js else 0


for seed in range(400):
    d = random.Random(seed)
    P = [(d.random(), d.random()) for _ in range(8)]  # two robots, six boxes
    D = [[abs(a[0] - b[0]) + abs(a[1] - b[1]) for b in P] for a in P]
    won, left, ready, short, A, shortest_net = [[], []], set(range(2, 8)), {0, 1}, 0, {0, 1}, 0
    while len(A) < 8:  # the shortest net that connects every box with a robot
        w, b = min((D[a][b], b) for a in A for b in range(8) if b not in A)
        shortest_net += w
        A.add(b)
    while left:
        c = min(D[a][b] for a in ready for b in left)
        short += c
        low, r, j = min((tour(r, won[r] + [j], D) - tour(r, won[r], D), r, j) for r in (0, 1) for j in left)
        assert low <= 2 * c + 1e-9
        won[r].append(j)
        left.remove(j)
        ready.add(j)
    assert short <= shortest_net + 1e-9
print('auction for the total: both steps of the proof hold on 400 random floors')

# ---- E1.G15: the three aisles (nine cells, cell 99 is the side place)
for side, goal, want in ((None, 8, (False, False, None)), (2, 8, (False, True, 19)), (6, 6, (False, False, 19))):
    aisle = {i: [j for j in (i - 1, i + 1) if 0 <= j < 9] for i in range(9)}
    if side is not None:
        aisle[99], aisle[side] = [side], aisle[side] + [99]
    S, G = [1, 7], [goal, 0]
    F = [Q.far_from(x, aisle) for x in G]
    got = [Q.one_after_another(S, G, aisle, F, o) is not None for o in ((0, 1), (1, 0))]
    best = Q.cbs(S, G, aisle, F, 3000)[1] if side is not None else None
    assert (*got, best) == want, (side, got, best)
print('three aisles: one after the other finds a plan only in the second one, if B plans first')

# ---- E1.G13: conflict-based search
line = lambda *p: list(p)
net = collections.defaultdict(list)
for road in ([(x, 0) for x in range(7)], [(2, y) for y in range(-2, 3)], [(4, y) for y in range(-4, 5)]):
    for a, b in zip(road, road[1:]):
        if b not in net[a]:
            net[a].append(b)
            net[b].append(a)


def cbs_env(net):
    F = {}
    far = lambda goal: F.setdefault(goal, Q.far_from(goal, net))

    def shortest(r, rules):
        mine = [q for q in rules if q[1] == r[0]]
        return Q.plan(r[1], r[2], net, far(r[2]), {(c, t) for k, _, c, t in mine if k == 'cell'}, {(*c, t) for k, _, c, t in mine if k == 'edge'}, {})

    def two_rules(hit):
        kind, i, j, c, t = hit
        return [('cell', i, c, t), ('cell', j, c, t)] if kind == 'cell' else [('edge', i, c, t), ('edge', j, c[::-1], t)]

    def replan(robots, ways, rules):
        i = rules[-1][1]
        w = shortest(robots[i], rules)
        return None if w is None else ways[:i] + [w] + ways[i + 1 :]

    log = []
    e = dict(shortest=shortest, two_rules=two_rules, replan=replan, total=lambda W: sum(len(w) - 1 for w in W), first_conflict=lambda W: (log.append(W), Q.first_conflict(W))[1], heappop=heappop, heappush=heappush, log=log)
    exec(code('def cbs(robots)'), e)
    return e


e = cbs_env(net)
R = [(0, (0, 0), (6, 0)), (1, (2, -2), (2, 2)), (2, (4, -4), (4, 4))]
W = e['cbs'](R)
print('three robots, two crossings: first total', e['total'](e['log'][0]), 'first conflict', Q.first_conflict(e['log'][0]), 'best', e['total'](W), 'lists opened', len(e['log']), [len(w) - 1 for w in W])
B = e['replan'](R, e['log'][0], [('cell', 1, (2, 0), 2)])
print('   if B waits:', e['total'](B), Q.first_conflict(B))
same = 0
for seed in range(120):
    d = random.Random(seed)
    n = d.choice([2, 3, 4])
    S, G = d.sample(ROAD, n), d.sample(ROAD, n)
    w0, cost, count = Q.cbs(S, G, ONLY, [Q.far_from(x, ONLY) for x in G], 400)
    if w0:
        e = cbs_env(ONLY)
        W = e['cbs']([(i, a, b) for i, (a, b) in enumerate(zip(S, G))])
        assert Q.first_conflict(W) is None and e['total'](W) == cost
        same += 1
print('conflict-based search: the same total as the program of the measurements in', same, 'tasks')

# ---- E1.G14: push and make room
for n in (1, 8, 24, 40, 79):
    for seed in range(5):
        d = random.Random(seed)
        here, goal, age, got = d.sample(ROAD, n), [d.choice(ROAD) for _ in range(n)], [0] * n, 0
        for t in range(200):
            taken, new = {}, {}
            at = {c: i for i, c in enumerate(here)}
            exec(code('def place(i, pusher=None)'), dict(next_to=lambda c: list(ONLY[c]), here=here, goal=goal, steps=lambda a, b: steps(a, b, ONLY), taken=taken, new=new, robot_in=at.get, robots_by_rank=sorted(range(n), key=lambda i: -age[i])))
            step = [new[i] for i in range(n)]
            assert len(set(step)) == n and all(step[i] == here[i] or step[i] in ONLY[here[i]] for i in range(n))
            assert not any(k != i and step[k] == here[i] for i in range(n) for k in [at.get(step[i])] if k is not None)
            here = step
            for i in range(n):
                age[i] += 1
                if here[i] == goal[i]:
                    age[i], goal[i], got = 0, d.choice(ROAD), got + 1
    print('push and make room:', n, 'robots, no conflict; goals in the last run', got)

# ---- E1.G16: keep the order (the strict rule of the slide)
ends = []
for seed in range(60):
    P, _ = Q.recorded(seed)
    NET.clear(); NET.update(Q.T.build(False))
    plan = {i: [(c, t) for t, c in enumerate(p) if t == 0 or p[t - 1] != c] for i, p in enumerate(P)}
    d = random.Random(seed)
    e = dict(plan=plan, done={i: 1 for i in plan})
    exec(code('visits = {}'), e)
    late, t = {i: 0 for i in plan}, 0
    while any(e['done'][i] < len(plan[i]) for i in plan) and t < 3000:
        t += 1
        for i in plan:
            late[i] = late[i] - 1 if late[i] else (5 if d.random() < 0.01 else 0)
        go = [i for i in plan if e['done'][i] < len(plan[i]) and not late[i] and e['may_enter'](i, e['done'][i])]
        old = {i: plan[i][e['done'][i] - 1][0] for i in plan}
        for i in go:
            e['done'][i] += 1
        now = {i: plan[i][e['done'][i] - 1][0] for i in plan}
        assert len(set(now.values())) == len(now), (seed, t)
        assert not any(now[i] == old[j] and now[j] == old[i] for i in plan for j in plan if i < j)
    ends.append(t < 3000)
print('keep the order:', sum(ends), 'of', len(ends), 'halls finished, no two robots in one cell')

# ---- E1.G17: the ring
g = {}
exec(code('def ring(waits_for)'), g)
ring = g['ring']
assert ring({'A': 'B', 'B': 'C', 'C': 'A', 'D': 'A'}) == ['A', 'B', 'C'] and ring({}) is None and ring({'A': 'B', 'B': 'C'}) is None and ring({'D': 'A', 'A': 'B', 'B': 'A'}) == ['A', 'B']

# ---- E1.G18 and the main slide: the messages
order, state = json.loads(code('"headerId": 41')), json.loads(code('"lastNodeId"').replace('{ ...,', '{"headerId": 118, "timestamp": "2026-12-27T08:31:04.250Z", "version": "3.0.1", "manufacturer": "ExampleBots", "serialNumber": "R07",'))
short = json.loads(code('{ "orderId": "kettle-17"'))
assert all(order[k] == short[k] for k in short)
if len(sys.argv) > 1:

    def look(v, s, S, where='$'):
        if '$ref' in s:
            x = S
            for k in s['$ref'].lstrip('#/').split('/'):
                x = x[k]
            s = x
        kind = {'object': dict, 'array': list, 'string': str, 'integer': int, 'number': (int, float), 'boolean': bool}.get(s.get('type'))
        assert kind is None or isinstance(v, kind), where
        assert 'enum' not in s or v in s['enum'], where
        if isinstance(v, dict):
            assert set(s.get('required', [])) <= set(v) <= set(s['properties']), (where, set(v) ^ set(s['properties']))
            for k in v:
                look(v[k], s['properties'][k], S, where + '.' + k)
        if isinstance(v, list):
            for x in v:
                look(x, s.get('items', {}), S, where + '[]')

    for m, f in ((order, 'order'), (state, 'state')):
        S = json.load(open(f'{sys.argv[1]}/{f}.schema'))
        look(m, S, S)
    print('messages: both examples fit the schemas')

# ---- E1.G19: the lift in eight lines
v = []
for seed in range(20):
    random.seed(seed)
    out = []
    exec(code('random.expovariate').replace('import random', ''), dict(random=random, print=out.append))
    v.append(out[0])
print('lift: 20 runs of 100,000 rides', round(min(v)), 'to', round(max(v)), 'mean', round(float(np.mean(v)), 1))

# ---- E1.G20: order numbers
Order = collections.namedtuple('Order', 'number')
twice = 0
for run in range(400):
    d, driven = random.Random(run), collections.Counter()
    e = dict(execute=lambda o: driven.update([o.number]) or 'done')
    exec(code('def receive(order)'), e)
    for n in range(1000):
        while not (d.random() > 0.02 and e['receive'](Order(n)) and d.random() > 0.02):
            pass
    twice += sum(c > 1 for c in driven.values())
print('order numbers: done more than once', twice, 'in 400,000 orders')

# ---- the exercise: bid and settings are lines of fleet.py
fleet = open(ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet/fleet.py').read()
for w in ('ROBOTS = 8', 'JOBS = "nearest"', 'PATHS = "blind"', 'ONE_WAY = False', 'return steps(robot.free_at, box.shelf)'):
    assert w in fleet.replace("'", '"'), w
print('all programs on the slides work')
