"""Where is the limit of the hall? The exercise "small warehouse" with a second road behind the five packing tables, compared
with the hall as it is. Booked cells, nearest box, 600 steps, 100 random lists of orders for each case.
   .venv/bin/python E1/E1_part2_second_road.py     about two minutes on two cores -> E1_part2_second_road.json"""
import json
import os
import sys
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1', ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet']
import numpy as np
import tools as T
from E1_part2_ten_robots import check, near

BUILD, ROAD = T.build, set(T.ROAD)
BACK = {(-1, y) for y in range(1, 12)} | {(0, 1), (0, 11)}  # 13 more cells: behind the tables, joined at both ends


def build(one_way):
    net = BUILD(one_way)
    for s in T.STATIONS:  # a table can be reached from both sides
        net[s].append((-1, s[1]))
        net[-1, s[1]].append(s)
    return net


def run(a):
    second, robots, seed = a
    T.ROAD, T.build = (ROAD | BACK, build) if second else (ROAD, BUILD)
    f = T.Fleet(robots, 'nearest', 'booked', False, seed)
    for _ in range(T.TIME):
        old = [r.cell for r in f.robots]
        f.give_jobs(near)
        f.move()
        check(f, old)
    s = f.summary()
    return s['boxes'], s['driven']


if __name__ == '__main__':
    J = {}
    with Pool(2) as pool:
        for n in (14, 16, 24):
            for second in (False, True):
                R = pool.map(run, [(second, n, s) for s in range(1, 101)], chunksize=2)
                b = [r[0] for r in R]
                J[f'{"second" if second else "as it is"} {n}'] = z = dict(boxes=[float(np.mean(b)), float(np.percentile(b, 5)), float(np.percentile(b, 95))], driven=float(np.mean([r[1] for r in R])))
                print(n, 'second road' if second else 'as it is', z, flush=True)
    json.dump(J, open(ROOT + '/E1/E1_part2_second_road.json', 'w'), indent=1)
