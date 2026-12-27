"""The running example of E1, part 2: ten robots, forty boxes, one hall with narrow aisles.

The hall and the robots are the ones of the exercise (its tools.py). All forty orders are on the list at the
beginning, no new ones arrive. We count the steps until the last box is on its packing table. One step = one cell of 0.5 m,
at 0.5 m/s one second. Every number is the result of many random lists of orders, with its spread.
   ../.venv/bin/python E1/E1_part2_ten_robots.py            about five minutes on four cores -> E1_part2_ten_robots.json"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1', ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet']
import json
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment

import tools as T

SIGNS = {False: False, True: 'old', 'full': True}


def set_signs(one_way):
    """Gives the value of ONE_WAY in the exercise. one_way: False (no signs), 'full' (complete signs, in the exercise ONE_WAY = True)
    or True: the old signs of experiment 8 (ONE_WAY = "old"). They have a gap: between the middle road (row 6) and the first cell above
    it (row 7) both directions are allowed, in every aisle and in the lane of the tables."""
    net = T.build(SIGNS[one_way])
    both = [(a, b) for a in T.ROAD for b in net[a] if b in T.ROAD and a in net[b]]
    assert len(both) == {False: 172, True: 10, 'full': 0}[one_way], len(both)
    return SIGNS[one_way]


near = lambda r, b: T.steps(r.free_at, b.shelf)
free = lambda r, b: r.free_in + T.steps(r.free_at, b.shelf)
aged = lambda r, b: r.free_in + T.steps(r.free_at, b.shelf) - 0.1 * b.age
BIDS = dict(near=near, free=free, aged=aged)
BOXES, LIMIT = 40, 4000


class Batch(T.Fleet):
    """The fleet of the exercise with a fixed list of orders that is not filled up again."""

    def __init__(self, robots, jobs, paths, one_way, seed, boxes=BOXES):
        self.first = boxes
        super().__init__(robots, jobs, paths, set_signs(one_way), seed)

    def fill(self):
        while self.next < self.first:
            used = {b.shelf for b in self.list}
            shelf = self.dice.choice(sorted(set(T.SHELVES) - used))
            self.list.append(T.SimpleNamespace(number=self.next, shelf=shelf, station=self.dice.choice(T.STATIONS), born=self.t))
            self.next += 1

    def give_jobs(self, bid):
        if not self.list:  # the exercise always has twelve open orders; here the list becomes empty
            return
        free = [r for r in self.robots if not r.box and not r.busy]
        if self.jobs == 'best' and free:  # all free robots take part, also if there are more robots than boxes
            i, j = linear_sum_assignment([[T.steps(r.cell, b.shelf) for b in self.list] for r in free])
            pair = {(free[a].number, self.list[c].number) for a, c in zip(i, j)}
            self.jobs = 'auction'
            super().give_jobs(lambda r, b: 0 if (r.number, b.number) in pair else 1e9)
            self.jobs = 'best'
        else:
            super().give_jobs(bid)


def check(f, old):
    """No two robots in one cell, no two robots change places."""
    now = [r.cell for r in f.robots]
    assert len(set(now)) == len(now), ('cell', f.t)
    at = {c: i for i, c in enumerate(old)}
    for i, c in enumerate(now):
        j = at.get(c)
        assert j is None or j == i or now[j] != old[i], ('edge', f.t)


def run(robots, jobs, paths, one_way, bid, seed, boxes=BOXES):
    f = Batch(robots, jobs, paths, one_way, seed, boxes)
    while len(f.done) < boxes and f.stuck is None and f.t < LIMIT:
        old = [r.cell for r in f.robots]
        f.give_jobs(BIDS[bid])
        f.move()
        check(f, old)
    s = f.summary()
    return dict(boxes=len(f.done), t=f.t if len(f.done) == boxes else None, stuck=f.stuck, driven=s['driven'], mean=s['mean'])


def job(a):
    return run(*a)


def many(pool, seeds, *a):
    R = pool.map(job, [a + (s,) for s in seeds], chunksize=4)
    ok = [r['t'] for r in R if r['t'] is not None]
    st = [r['stuck'] for r in R if r['stuck'] is not None]
    q = lambda v, p: float(np.percentile(v, p)) if v else None
    return dict(runs=len(R), finished=len(ok), stuck=len(st), t=float(np.mean(ok)) if ok else None, t5=q(ok, 5), t95=q(ok, 95), tmin=min(ok, default=None),
                tmax=max(ok, default=None), boxes=float(np.mean([r['boxes'] for r in R])), b5=q([r['boxes'] for r in R], 5), b95=q([r['boxes'] for r in R], 95),
                stuck_at=float(np.median(st)) if st else None, s5=q(st, 5), s95=q(st, 95), driven=float(np.mean([r['driven'] for r in R if r['driven'] is not None])))


if __name__ == '__main__':
    J = {}
    N = range(1, 201)
    with Pool(4) as pool:
        def go(name, *a):
            J[name] = z = many(pool, N, *a)
            print(f'{name:22s}', {k: (round(v, 1) if isinstance(v, float) else v) for k, v in z.items()}, flush=True)
        go('one robot', 1, 'nearest', 'booked', False, 'near')
        for n, (p, o) in dict(blind=('blind', False), oneway=('blind', 'full'), gap=('blind', True), booked=('booked', False), both=('booked', 'full')).items():
            go('ten ' + n, 10, 'nearest', p, o, 'near')
        for n, (j, b) in dict(turn=('turn', 'near'), nearest=('nearest', 'near'), auction=('auction', 'free'), best=('best', 'near')).items():
            go('jobs ' + n, 10, j, 'booked', False, b)
        for n in (2, 4, 6, 8, 12, 16, 20, 24):
            go(f'booked {n}', n, 'nearest', 'booked', False, 'near')
    json.dump(J, open(ROOT + '/E1/E1_part2_ten_robots.json', 'w'), indent=1)
