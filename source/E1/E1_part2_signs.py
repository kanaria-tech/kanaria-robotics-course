"""How often do road signs alone stop the hall? 1,000 random lists of orders for each setting, instead of 100: a share of stopped
halls needs many tests (in blocks of 100 lists we counted between 19 and 42 stopped halls for the same setting).
"gap": the old signs of experiment 8, which allow both directions between row 6 and row 7. "full": every road has one direction.
"some": halls that still work at the end, but in which some robots block each other for ever.
Also the ring of waiting robots in the hall of the exercise, and the rings of the one-way roads.
   .venv/bin/python E1/E1_part2_signs.py     about ten minutes on two cores -> E1_part2_signs.json"""
import json
from multiprocessing import Pool

from E1_part2_ten_robots import ROOT, T, near, run as batch, set_signs
from E1_part2_warehouse_many_starts import run as hall


def one(a):
    kind, robots, signs, seed = a
    if kind == 'batch':  # forty boxes
        r = batch(robots, 'nearest', 'blind', signs, 'near', seed)
    else:  # 600 steps, always twelve open orders
        r = hall(robots, 'nearest', 'blind', signs, 'near', seed)
    return r['stuck'], r['boxes'], r.get('ring', 0)


def shortest_ring(signs):
    """Number of cells in the shortest ring of roads that the signs allow."""
    net = T.build(set_signs(signs))
    road = {a: [b for b in net[a] if b in T.ROAD] for a in T.ROAD}
    best = 999
    for a in road:
        far, todo = {a: 0}, [a]
        for c in todo:
            for n in road[c]:
                if n == a:
                    best = min(best, far[c] + 1)
                elif n not in far:
                    far[n] = far[c] + 1
                    todo.append(n)
    return best


def who_waits():
    """The exercise as delivered (8 robots, start number 4), when it stands still: robot -> robot in the cell that it wants."""
    set_signs(False)
    f = T.Fleet(8, 'nearest', 'blind', False, 4)
    while f.stuck is None:
        f.give_jobs(near)
        f.move()
    at, W = {r.cell: r.number + 1 for r in f.robots}, {}
    for r in f.robots:
        goal = r.goal if r.box else r.home
        n = min(T.NET[r.cell], key=lambda c: T.distances(goal).get(c, 999))
        W[r.number + 1] = at.get(n)
    return W, f.stuck


if __name__ == '__main__':
    J = dict(ring_gap=shortest_ring(True), ring_full=shortest_ring('full'), waits=who_waits())
    print(J, flush=True)
    N = range(1001, 2001)
    with Pool(2) as pool:
        for kind, n, signs in (('batch', 10, True), ('batch', 10, 'full'), ('hall', 8, True), ('hall', 8, 'full'), ('hall', 16, True), ('hall', 16, 'full'), ('hall', 20, 'full'), ('hall', 24, True), ('hall', 24, 'full')):
            R = pool.map(one, [(kind, n, signs, s) for s in N], chunksize=5)
            J[f'{kind} {n} {"full" if signs == "full" else "gap"}'] = z = dict(runs=len(R), stuck=sum(r[0] is not None for r in R), some=sum(r[0] is None and r[2] > 0 for r in R), boxes=sum(r[1] for r in R) / len(R))
            print(kind, n, signs, z, flush=True)
            json.dump(J, open(ROOT + '/E1/E1_part2_signs.json', 'w'), indent=1)
