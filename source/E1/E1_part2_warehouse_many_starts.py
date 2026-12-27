"""Every setting of the exercise "small warehouse" with many random lists of orders instead of the one list (ORDERS = 4)
of the program as it is delivered. 600 steps, twelve open orders, as in the exercise. Without Webots: the same program, tools.py.
   .venv/bin/python E1/E1_part2_warehouse_many_starts.py     about ten minutes on four cores -> E1_part2_warehouse_many_starts.json"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1', ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet']
import json
from multiprocessing import Pool
import numpy as np
import tools as T
from E1_part2_ten_robots import near, free, aged, check, set_signs

BIDS = dict(near=near, free=free, aged=aged)
for w in (5, 20, 40, 100):
    BIDS[f'age{w}'] = lambda r, b, w=w: r.free_in + T.steps(r.free_at, b.shelf) - w / 100 * b.age


def run(robots, jobs, paths, one_way, bid, seed, steps=T.TIME):
    f = T.Fleet(robots, jobs, paths, set_signs(one_way), seed)
    for _ in range(steps):
        old = [r.cell for r in f.robots]
        f.give_jobs(BIDS[bid])
        f.move()
        check(f, old)
        if f.stuck is not None:
            break
    s = f.summary()
    s['open'] = max([f.t - b.born for b in f.list + [r.box for r in f.robots if r.box]], default=0)  # the oldest order that has not arrived yet
    s['longest'] = max(s['wait'] or 0, s['open'])  # the longest wait of all orders until the end of the test, delivered or not
    return s


KEYS = ('boxes', 'driven', 'mean', 'wait', 'open', 'longest')


def job(a):
    return run(*a)


def many(pool, seeds, *a):
    R = pool.map(job, [a + (s,) for s in seeds], chunksize=2)
    st = [r['stuck'] for r in R if r['stuck'] is not None]
    z = dict(setting=a, runs=len(R), stuck=len(st), stuck_at=float(np.median(st)) if st else None)
    z['never'] = sum(r['open'] == T.TIME for r in R) if not st else None  # tests in which an order of the first moment is still open at the end
    for k in KEYS:
        v = [r[k] for r in R if r[k] is not None]    # a hall without a single box has no average way and no longest wait
        z[k] = [float(np.mean(v)), float(np.percentile(v, 5)), float(np.percentile(v, 95)), float(min(v)), float(max(v))]
    z['seed4'] = {k: job(a + (4,))[k] for k in KEYS + ('stuck',)}
    return z


if __name__ == '__main__':
    J = {}
    S = range(101, 201)  # not the list 4 of the exercise
    with Pool(4) as pool:
        def go(name, *a, S=S):
            J[name] = z = many(pool, S, *a)
            print(f'{name:14s} stuck {z["stuck"]:3d}/{z["runs"]} at {z["stuck_at"]}', *[f'| {k} {z[k][0]:.1f} ({z[k][1]:.0f}-{z[k][2]:.0f})' for k in KEYS], '| never', z['never'], '| seed 4', z['seed4'], flush=True)
        for n in (1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24):
            go(f'blind{n}', n, 'nearest', 'blind', False, 'near')
            go(f'oneway{n}', n, 'nearest', 'blind', True, 'near')
            go(f'booked{n}', n, 'nearest', 'booked', False, 'near')
            go(f'both{n}', n, 'nearest', 'booked', True, 'near')
            go(f'fullsigns{n}', n, 'nearest', 'blind', 'full', 'near')
            go(f'fullboth{n}', n, 'nearest', 'booked', 'full', 'near')
            json.dump(J, open(ROOT + '/E1/E1_part2_warehouse_many_starts.json', 'w'), indent=1)
        for j in ('turn', 'nearest', 'best'):
            go('jobs_' + j, 8, j, 'booked', False, 'near')
        for b in ('near', 'free', 'aged', 'age5', 'age20', 'age40', 'age100'):
            go('bid_' + b, 8, 'auction', 'booked', False, b)
    json.dump(J, open(ROOT + '/E1/E1_part2_warehouse_many_starts.json', 'w'), indent=1)
