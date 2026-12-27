"""Thousands of rides of the exercise C9_take_the_gap without Webots, on several processor cores.
The rule go(...) is taken from taxi.py of the exercise, so it is the same code.
    .venv/bin/python C9/C9_rides.py [names of settings]   ->  C9_rides.json, C9_grid.json      about one hour with two cores"""

import ast
import json
import sys
from math import ceil, pi
from multiprocessing import Pool
from pathlib import Path

TAXI = Path(__file__).resolve().parent.parent / 'webots_exercises/C9_take_the_gap/controllers/taxi'
sys.path.insert(0, str(TAXI))
from traffic import BEFORE, BEND, LENGTH, Ride, path, touch  # noqa: E402

HARD = 4.0
tree = ast.parse((TAXI / 'taxi.py').read_text(encoding='utf-8'))
CONST = {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)}
GO = compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef)], []), 'taxi.py', 'exec')


def ttc(r, c):
    """Time to collision of car c with our taxi, after Article 2 (32) of Regulation (EU) 2022/1426: how many seconds until they touch, if
    both keep their speeds and stay on their paths? Our path is the bend and then the lane. None: they do not touch"""
    s, x, dt = r.s, c.x, 0.02
    bend = BEFORE + BEND * pi / 2
    t = 0.0
    if s < bend:
        if r.v <= 0:
            return None
        while s < bend:                                         # still in the bend: small steps along both paths
            if touch(path(s), (x, 0.0, 0.0)):
                return t
            if x > path(s)[0] + LENGTH:
                return None                                     # the other car has passed in front of us
            s, x, t = s + r.v * dt, x + c.v * dt, t + dt
    room = path(s)[0] - x - LENGTH                              # both in the lane: free distance divided by the closing speed
    return (t if room <= 0 else None) if c.v <= r.v else t + max(0.0, room) / (c.v - r.v)


def below_eu(r):
    """Is the time to collision of a car behind us shorter than the line for joining a road with priority (Annex III, Part 1, 1.3.2):
    (our speed + its speed) / (2 * 3 m/s2) + 1.5 s? We look from the moment when a part of our car is in the lane."""
    if not (r.moving and r.in_lane()):
        return False
    x = r.pose()[0]
    behind = [c for c in r.cars if c.x < x]
    near = max(behind, key=lambda c: c.x) if behind else None
    if near is None or near.v <= 0:
        return False
    t = ttc(r, near)
    return t is not None and t < (r.v + near.v) / 6 + 1.5


def one(job):
    """the numbers of one ride that summary() needs"""
    number, change, eu = job
    c = dict(CONST, **change)
    exec(GO, c)
    r = Ride(number, others=c['OTHERS'], reaction=c['REACTION'], view=c['VIEW'], following=c['FOLLOWING'], surprise=c['SURPRISE'])
    on, below, fast = True, False, set()
    while on:
        if c['SURPRISE'] == 'fast driver' and r.left is None:   # far too fast cars that came into our view while we waited
            fast |= {id(q) for q in r.cars if q.wish > 80 / 3.6 and q.x < 0 and -q.x - LENGTH / 2 <= r.view}
        on = r.step(c['go'](r.seen(), r.t))                     # the last step counts, too
        below = below or (eu and below_eu(r))
    return dict(wait=r.t if r.left is None else r.left, end=r.end, them=r.hard_them, us=r.hard_us, ahead=r.time_ahead, below=below, fast=len(fast))


def summary(rows):
    n, w = len(rows), sorted(r['wait'] for r in rows)
    contact = [r['end'].startswith('contact') for r in rows]
    tested = [r for r in rows if r['ahead'] is not None]        # rides in which the car ahead really braked hard
    out = dict(rides=n, contacts=sum(contact), hard=round(100 * sum(r['them'] > HARD for r in rows) / n, 2), hard_rides=sum(r['them'] > HARD for r in rows),
               ours=round(100 * sum(r['us'] > HARD for r in rows) / n, 2), wait=round(sum(w) / n, 2), longest=round(w[ceil(0.95 * n) - 1], 2),
               never=sum(r['end'] == 'gave up' for r in rows), not_finished=sum(r['end'] == 'not finished' for r in rows),
               below_eu=round(100 * sum(r['below'] for r in rows) / n, 2), met_a_fast_one=sum(r['fast'] > 0 for r in rows))
    if tested:
        hit = sum(r['end'].startswith('contact') for r in tested)
        out |= dict(tested=len(tested), contacts_of_tested=hit, percent_of_tested=round(100 * hit / len(tested), 1),
                    time_ahead_median=round(sorted(r['ahead'] for r in tested)[len(tested) // 2], 2))
    return out


def table(settings, rides=10000, block=1000, cores=2):
    """settings: {name: {constant: value}}. Every setting meets the same rides 1, 2, 3 ... Gives the total, the blocks of 1,000 and the first rides."""
    out = {}
    with Pool(cores) as p:
        for name, change in settings.items():
            rows = p.map(one, [(n, change, name.startswith('gap')) for n in range(1, rides + 1)], chunksize=50)
            s = summary(rows)
            b = [summary(rows[k:k + block]) for k in range(0, rides, block)]
            s['blocks'] = {k: (min(x[k] for x in b), max(x[k] for x in b)) for k in ('contacts', 'hard', 'wait')}
            s['hard_rides_in_blocks'] = [x['hard_rides'] for x in b]
            for n in (20, 500, 1000, 4000):
                s[f'first{n}'] = summary(rows[:n])
            out[name] = dict(change=change, **s)
            print(name, change, {k: v for k, v in s.items() if not k.startswith('first')}, flush=True)
            if name == 'fast_metres4.5':                        # every single ride, for the picture with 4,000 squares
                json.dump(dict(change=change, ends=[int(r['end'].startswith('contact')) for r in rows]), open(Path(__file__).with_name('C9_grid.json'), 'w'))
    return out


if __name__ == '__main__':
    S = {f'gap{g}': dict(GAP=g) for g in (3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 5.9, 6.0, 7.0, 8.0)}
    S |= {'metres6.0': dict(GAP=6.0, RULE='distance'), 'own': dict(RULE='own'),
          'sees50': dict(GAP=6.0, VIEW=50), 'sees50_unseen': dict(GAP=6.0, VIEW=50, UNSEEN=True), 'sees85': dict(GAP=6.0, VIEW=85), 'sees85_unseen': dict(GAP=6.0, VIEW=85, UNSEEN=True),
          'alert': dict(OTHERS='alert'), 'distracted': dict(OTHERS='distracted'), 'distracted6': dict(GAP=6.0, OTHERS='distracted')}
    for f, r in ((1.5, 0.5), (1.0, 0.5), (0.5, 0.5), (0.3, 0.5), (2.0, 0.5), (1.0, 1.5), (1.5, 1.5), (2.0, 1.5)):
        S[f'follow{f}_react{r}'] = dict(GAP=6.0, SURPRISE='hard braking', FOLLOWING=f, REACTION=r)
    S |= {'fast_metres4.5': dict(GAP=4.5, RULE='distance', SURPRISE='fast driver'), 'fast_time4.5': dict(GAP=4.5, SURPRISE='fast driver'),
          'fast_time5.9': dict(GAP=5.9, SURPRISE='fast driver'), 'fast_time6': dict(GAP=6.0, SURPRISE='fast driver'), 'fast_own': dict(RULE='own', SURPRISE='fast driver')}
    done = Path(__file__).with_name('C9_rides.json')
    J = json.load(open(done)) if sys.argv[1:] else {}           # names of settings: only these are calculated again
    J |= table({k: v for k, v in S.items() if not sys.argv[1:] or k in sys.argv[1:]})
    json.dump({k: J[k] for k in S if k in J}, open(done, 'w'), indent=1)
