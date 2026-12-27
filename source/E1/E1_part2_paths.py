"""Many robots on one floor: the methods of topic E1.4 as short programs, measured in the hall of the exercise.
   .venv/bin/python E1/E1_part2_paths.py            about twenty minutes on two cores -> E1_part2_paths.json
   With the argument late or pibt only this part is measured again, the other results stay.
Used by the slides on conflicts, priorities, conflict-based search, priority inheritance and late robots."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1', ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet']
import heapq, itertools, json, random, time
from multiprocessing import Pool
import numpy as np
import tools as T

T.NET.update(T.build(False))
ROAD = sorted(T.ROAD)
ONLY_ROAD = {c: [n for n in T.NET[c] if n in T.ROAD] for c in ROAD}
stat = lambda v: [round(float(np.mean(v)), 3), round(float(np.percentile(v, 5)), 3), round(float(np.percentile(v, 95)), 3), round(float(np.min(v)), 3), round(float(np.max(v)), 3)]


def far_from(goal, net):
    far, todo = {goal: 0}, [goal]
    for c in todo:
        for n in net[c]:
            if n not in far:
                far[n] = far[c] + 1
                todo.append(n)
    return far


# ---------------------------------------------------------------- one robot, a floor with bookings: A* over (cell, step)
def plan(start, goal, net, far, cells=frozenset(), moves=frozenset(), parked={}, limit=120):
    """cells: booked (cell, step). moves: forbidden (from, to, step). parked: cell -> step from which somebody stays there."""
    last = max([t for c, t in cells if c == goal], default=-1)
    heap, seen = [(far[start], 0, start, None)], {}
    while heap:
        _, t, c, before = heapq.heappop(heap)
        if (c, t) in seen:
            continue
        seen[c, t] = before
        if c == goal and t > last and goal not in parked:
            way, k = [], (c, t)
            while k:
                way.append(k[0])
                k = seen[k]
            return way[::-1]
        if t < limit:
            for n in net[c] + [c]:
                if (n, t + 1) not in cells and (c, n, t) not in moves and not (n in parked and t + 1 >= parked[n]):
                    heapq.heappush(heap, (t + 1 + far[n], t + 1, n, (c, t)))
    return None


def one_after_another(S, G, net, F, order, keep_starts=False):
    """Priorities: every robot plans around the robots that planned before it. None: somebody found no way."""
    cells, moves, parked, W = set(), set(), {}, {}
    for i in order:
        p2 = dict(parked)
        if keep_starts:  # nobody drives over the starting place of a robot that has not planned yet
            p2.update({S[j]: 0 for j in order if j not in W and j != i})
        w = plan(S[i], G[i], net, F[i], cells, moves, p2)
        if w is None:
            return None
        W[i] = w
        cells |= {(c, t) for t, c in enumerate(w)}
        moves |= {(b, a, t) for t, (a, b) in enumerate(zip(w, w[1:]))}
        parked[w[-1]] = len(w) - 1
    return W


# ---------------------------------------------------------------- conflict-based search
def first_conflict(W):
    at = lambda w, t: w[min(t, len(w) - 1)]
    for t in range(max(map(len, W))):
        here = {}
        for i, w in enumerate(W):
            c = at(w, t)
            if c in here:
                return ('cell', here[c], i, c, t)
            here[c] = i
        for i, w in enumerate(W):
            j = here.get(at(w, t + 1))
            if j is not None and j != i and at(W[j], t + 1) == at(w, t):
                return ('edge', i, j, (at(w, t), at(w, t + 1)), t)
    return None


def cbs(S, G, net, F, most=3000):
    """Returns the best ways, their sum of steps and the number of tables of rules that were opened."""
    n = len(S)

    def way(i, rules):
        cells = {(c, t) for k, a, c, t in rules if a == i and k == 'cell'}
        moves = {(c[0], c[1], t) for k, a, c, t in rules if a == i and k == 'edge'}
        return plan(S[i], G[i], net, F[i], cells, moves, {})

    W = [way(i, ()) for i in range(n)]
    heap, count, tick = [(sum(len(w) - 1 for w in W), 0, (), W)], 0, 0
    while heap:
        cost, _, rules, W = heapq.heappop(heap)
        count += 1
        x = first_conflict(W)
        if x is None:
            return W, cost, count
        if count >= most:
            return None, cost, count
        kind, i, j, where, t = x
        new = [('cell', i, where, t), ('cell', j, where, t)] if kind == 'cell' else [('edge', i, where, t), ('edge', j, where[::-1], t)]
        for r in new:
            w = way(r[1], rules + (r,))
            if w:
                tick += 1
                V = W[: r[1]] + [w] + W[r[1] + 1 :]
                heapq.heappush(heap, (sum(len(w) - 1 for w in V), tick, rules + (r,), V))
    return None, None, count


# ---------------------------------------------------------------- priority inheritance with backtracking (PIBT)
def pibt(cells, order, far, net, dice):
    """One step for everybody. far[i][c]: steps of robot i from cell c to its goal. order: the most important robot first."""
    here, taken, new = {c: i for i, c in enumerate(cells)}, {}, {}

    def place(i, pushed_by=None):
        options = net[cells[i]] + [cells[i]]
        for c in sorted(options, key=lambda c: (far[i][c], dice.random())):
            if c in taken or (pushed_by is not None and c == cells[pushed_by]):
                continue
            new[i], taken[c] = c, i
            k = here.get(c)
            if k is not None and k != i and k not in new and not place(k, i):
                continue  # robot k cannot make room: try my next best cell
            return True
        new[i], taken[cells[i]] = cells[i], i
        return False

    for i in order:
        if i not in new:
            place(i)
    return [new[i] for i in range(len(cells))]


def pibt_run(n, seed, steps=600, net=ONLY_ROAD, places=ROAD):
    d = random.Random(seed)
    cells = d.sample(places, n)
    F = {c: far_from(c, net) for c in places}
    goals = [d.choice([c for c in places if c != a]) for a in cells]
    age, tie, reached, need, longest, clock = [0] * n, [d.random() for _ in range(n)], 0, 0, 0, 0.0
    since, moved, short, slow, way = [0] * n, [0] * n, [F[g][c] for g, c in zip(goals, cells)], [], []
    for t in range(steps):
        order = sorted(range(n), key=lambda i: (-age[i], tie[i]))
        t0 = time.perf_counter()
        new = pibt(cells, order, [F[g] for g in goals], net, d)
        clock += time.perf_counter() - t0
        assert len(set(new)) == n and not any(new[i] == cells[j] and new[j] == cells[i] for i in range(n) for j in range(i))
        moved = [m + (a != b) for m, a, b in zip(moved, cells, new)]
        cells = new
        for i in range(n):
            age[i] += 1
            if cells[i] == goals[i]:
                longest = max(longest, age[i])  # only journeys that arrived
                slow.append((t + 1 - since[i]) / short[i])  # the time with all waiting, compared with an empty road
                way.append(moved[i] / short[i])  # the cells that it really drove, compared with the shortest way
                reached, age[i], since[i], moved[i] = reached + 1, 0, t + 1, 0
                goals[i] = d.choice([c for c in places if c != cells[i]])
                short[i] = F[goals[i]][cells[i]]
    return reached, longest, 1000 * clock / steps, float(np.mean(slow)) if slow else 0, float(np.mean(way)) if way else 0


# ---------------------------------------------------------------- robots that are late: follow the clock or keep the order
def recorded(seed):
    """The booked plan of ten robots and forty boxes: the cell of every robot in every step, and all (robot, step) in which an
    unloading begins. (A stay at a table alone is no unloading: a robot also uses a free table or shelf place to let others pass.)"""
    from E1_part2_ten_robots import Batch, near

    f = Batch(10, 'nearest', 'booked', False, seed)
    P, unload = [[r.cell] for r in f.robots], set()
    while len(f.done) < 40:
        f.give_jobs(near)
        f.move()
        for p, r in zip(P, f.robots):
            p.append(r.cell)
            if r.loaded and r.busy == T.WORK - 1:
                unload.add((r.number, f.t))
    T.NET.clear()
    T.NET.update(T.build(False))
    return P, unload


def visits(P):
    """A plan without times: the cells of each robot in their order, how long it stays there, and the order at every cell. Beside
    the road a robot stays as long as in the plan (its work and planned waiting), a planned wait on the road is not repeated."""
    V, line = [], {}
    for i, p in enumerate(P):
        v, t = [], 0
        for c, g in itertools.groupby(p):
            k = len(list(g))
            v.append((c, k if c not in T.ROAD and c not in T.HOMES else 1, t))
            t += k
        V.append(v)
    for i, v in enumerate(V):
        for k, (c, _, t) in enumerate(v):
            line.setdefault(c, []).append((t, i, k))
    return V, {c: [(i, k) for _, i, k in sorted(q)] for c, q in line.items()}


def drive(P, unload, rule, chance, stop, seed, limit=3000):
    """rule 'clock': every robot drives its list of cells and does not look at the others. 'order': it enters a cell only after
    all robots that the plan sends there earlier have left it, or in the same moment in which they leave it. 'strict': only when
    they left it before this step, as in the program on the slide. chance: per step, that a robot is held up for `stop` steps, on
    the road or at work. The drive ends in the step in which the last box is unloaded, or by the clock when two robots meet."""
    d, n = random.Random(seed), len(P)
    V, line = visits(P)
    before = {}
    for c, q in line.items():
        for a, b in zip(q, q[1:]):
            before[b] = a
    k, stay, held, hit, stops = [0] * n, [v[0][1] for v in V], [0] * n, None, 0
    idx, work, was, open_boxes = [0] * n, [0] * n, [0] * n, len(unload)
    for t in range(1, limit):
        for i in range(n):
            if held[i]:
                held[i] -= 1
            elif d.random() < chance:
                held[i] = stop
                stops += 1
        old = [V[i][k[i]][0] for i in range(n)] if rule != 'clock' else [P[i][min(idx[i], len(P[i]) - 1)] for i in range(n)]
        if rule == 'clock':
            idx = [idx[i] + (held[i] == 0) for i in range(n)]
            now = [P[i][min(idx[i], len(P[i]) - 1)] for i in range(n)]
            begins = {i for i in range(n) if not held[i] and (i, idx[i]) in unload}
        else:
            stay = [max(0, s - (held[i] == 0)) for i, s in enumerate(stay)]
            want = {i for i in range(n) if not held[i] and stay[i] == 0 and k[i] + 1 < len(V[i])}
            while True:  # a robot may move into a cell in the moment in which the one before it leaves
                bad = {i for i in want if (b := before.get((i, k[i] + 1))) is not None and not (k[b[0]] > b[1] or (rule == 'order' and k[b[0]] == b[1] and b[0] in want))}
                if not bad:
                    break
                want -= bad
            for i in want:
                k[i] += 1
                stay[i] = V[i][k[i]][1]
            now = [V[i][k[i]][0] for i in range(n)]
            begins = {i for i in want if (i, V[i][k[i]][2]) in unload}
        for i in range(n):  # unloading takes three steps, and the step of the arrival is the first one
            work[i] = T.WORK - 1 if i in begins else max(0, work[i] - (held[i] == 0))
            open_boxes -= work[i] == 0 and was[i] == 1
        was, end = work[:], open_boxes == 0
        if len(set(now)) < n or any(now[i] == old[j] and now[j] == old[i] for i in range(n) for j in range(i)):
            hit = hit or t
            if rule == 'clock':
                break
        if end:
            break
    return dict(hit=hit, t=t, stops=stops, end=end)


# ---------------------------------------------------------------- the measurements
def m_priority(a):
    n, seed, where = a
    d = random.Random(seed)
    if where == 'road':
        S, G = d.sample(ROAD, n), d.sample(ROAD, n)
    else:
        S, G = d.sample(T.HOMES, n), d.sample(sorted(T.SHELVES), n)
    F = [T.NET and far_from(g, T.NET) for g in G]
    order = list(range(n))
    return one_after_another(S, G, T.NET, F, order, True) is not None, one_after_another(S, G, T.NET, F, order, False) is not None


def m_cbs(a):
    n, seed = a
    d = random.Random(seed)
    S, G = d.sample(ROAD, n), d.sample(ROAD, n)
    F = [far_from(g, ONLY_ROAD) for g in G]
    t = time.perf_counter()
    W, cost, count = cbs(S, G, ONLY_ROAD, F)
    t = time.perf_counter() - t
    alone = sum(f[s] for f, s in zip(F, S))
    A = [one_after_another(S, G, ONLY_ROAD, F, d.sample(range(n), n)) for _ in range(20)]
    A = [sum(len(w) - 1 for w in x.values()) if x else None for x in A]
    return dict(found=W is not None, cost=cost, count=count, sec=t, alone=alone, orders=A)


def m_pibt(a):
    return pibt_run(*a)


def m_late(a):
    seed, chance = a
    P, unload = recorded(seed)
    go = lambda rule: drive(P, unload, rule, chance, 5, seed)
    return dict(plan=len(P[0]) - 1, clock=go('clock'), order=go('order'), strict=go('strict'))


if __name__ == '__main__':
    do = lambda part: len(sys.argv) < 2 or part in sys.argv[1:]
    J = json.load(open(ROOT + '/E1/E1_part2_paths.json')) if len(sys.argv) > 1 else {}
    show = lambda k: print(k, J[k], flush=True)
    with Pool(2) as pool:
        for where in ('road', 'beside') if do('priority') else ():
            for n in (4, 8, 12, 16):
                R = pool.map(m_priority, [(n, s, where) for s in range(500)], chunksize=10)
                J[f'priority {where} {n}'] = dict(runs=500, starts_kept=sum(r[0] for r in R), starts_free=sum(r[1] for r in R))
                show(f'priority {where} {n}')
        for n in (2, 4, 6, 8, 10) if do('cbs') else ():
            R = pool.map(m_cbs, [(n, s) for s in range(200)], chunksize=2)
            ok = [r for r in R if r['found']]
            first = [r['orders'][0] for r in ok]
            some = [[c for c in r['orders'] if c] for r in ok]
            J[f'cbs {n}'] = dict(runs=200, solved=len(ok), opened=stat([r['count'] for r in ok]), median=float(np.median([r['count'] for r in ok])), sec=stat([r['sec'] for r in ok]),
                                 detour=stat([r['cost'] / r['alone'] for r in ok]), first_fails=sum(c is None for c in first), orders_fail=float(np.mean([c is None for r in ok for c in r['orders']])),
                                 first=stat([c / r['cost'] for c, r in zip(first, ok) if c]), best20=stat([min(c) / r['cost'] for c, r in zip(some, ok) if c]))
            show(f'cbs {n}')
        for n in (1, 8, 16, 24, 32, 40) if do('pibt') else ():
            R = pool.map(m_pibt, [(n, s) for s in range(100)], chunksize=2)
            J[f'pibt {n}'] = dict(runs=100, reached=stat([r[0] for r in R]), longest=stat([r[1] for r in R]), ms=stat([r[2] for r in R]), slower=stat([r[3] for r in R]), way=stat([r[4] for r in R]))
            show(f'pibt {n}')
        for chance in (0, 0.001, 0.005, 0.01, 0.05) if do('late') else ():
            R = pool.map(m_late, [(s, chance) for s in range(1, 201)], chunksize=2)
            hits = [r['clock']['hit'] for r in R if r['clock']['hit']]
            J[f'late {chance}'] = dict(runs=200, clock_hits=len(hits), first_hit=stat(hits) if hits else None, order_hits=sum(r['order']['hit'] is not None for r in R), order_ends=sum(r['order']['end'] for r in R),
                                       plan=stat([r['plan'] for r in R]), order=stat([r['order']['t'] for r in R]), stops=stat([r['order']['stops'] for r in R]),
                                       strict_hits=sum(r['strict']['hit'] is not None for r in R), strict_ends=sum(r['strict']['end'] for r in R), strict=stat([r['strict']['t'] for r in R if r['strict']['end']] or [0]))
            show(f'late {chance}')
        json.dump(J, open(ROOT + '/E1/E1_part2_paths.json', 'w'), indent=1)
