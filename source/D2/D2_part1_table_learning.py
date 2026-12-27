"""The table learner of the exercise (webots_exercises/D2_1_too_weak/.../practice.py) with 50 lives for each setting:
learning curves, curiosity, patience, start value, rewards, and what the arms do in the end.

    python3 D2/D2_part1_table_learning.py            about 5 minutes with 4 processes

Results: D2_part1_table_learning.json. An exam: 10 seconds from hanging, no random moves. It is passed if the arm is up for more than half of it.
"good" = "learned" or "stands at the end" in the lecture: at least three of the last five exams passed. "last" = the very last exam passed.
"reached" = passed at least one exam. "changed" = numbers of the table that are no longer the start value (how many were TRIED: D2_part1_extra_checks.py)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2', ROOT + '/webots_exercises/D2_1_too_weak/controllers/swing_up']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math
from multiprocessing import Pool
import numpy as np
from practice import Table, practise, move

BASE = dict(rounds=1000, cur=0.1, pat=0.95, kind='height', fg=0.0, mass=1.2)
RUNS = dict(
    base={},
    cur0=dict(cur=0.0),
    cur50=dict(cur=0.5),
    cur100=dict(cur=1.0),
    fg=dict(fg=-20.0),
    fg3000=dict(fg=-20.0, rounds=3000),
    top=dict(kind='top'),
    fgtop=dict(kind='top', fg=-20.0),
    speed=dict(kind='speed'),
    plus=dict(fg=-1 / (1 - 0.95)),  # the same task with points from 0 to 1 and a table of zeros: see below
    r300=dict(rounds=300),
    r100=dict(rounds=100),
    mass06=dict(mass=0.6),
    mass20=dict(mass=2.0),
    mass30=dict(mass=3.0),
)
PAT = (0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99)


def watch(table, seconds=20):
    """the finished table drives the TRUE arm (1.2 kg): share of time up, turns, first time up"""
    a, w, up, first = -math.pi / 2, 0.0, 0, None
    n = int(seconds * 20)
    for t in range(n):
        a, w = move(a, w, table.best(table.cell(a, w)), 1.2)
        if table.is_up(a):
            up += 1
            first = first if first is not None else (t + 1) * 0.05
    return up / n, (a + math.pi / 2) / (2 * math.pi), first


def one(job):
    k, seed = job
    a = {**BASE, **k}
    T = Table(a['fg'])
    c = practise(T, a['rounds'], a['cur'], a['pat'], a['kind'], a['mass'], seed)
    changed = sum(v != a['fg'] for row in T.q for v in row)
    return c, *watch(T), changed


def many(pool, k, n=50):
    r = pool.map(one, [(k, s) for s in range(1, n + 1)], chunksize=2)
    C = np.array([q[0] for q in r])
    last = np.median(C[:, -5:], 1)
    turns = np.abs([q[2] for q in r])
    hit = [next((i * 2.0 for i, v in enumerate(c) if v > 0.5), None) for c in C]  # minutes of practice, an exam every 20 rounds = 2 minutes
    return C, dict(
        n=n, mean=C.mean(0).round(3).tolist(), q10=np.quantile(C, 0.1, 0).round(3).tolist(), q90=np.quantile(C, 0.9, 0).round(3).tolist(),
        last=int((C[:, -1] > 0.5).sum()), good=int((last > 0.5).sum()), reached=sum(h is not None for h in hit), first=hit,
        up20=[round(q[1], 3) for q in r], turns20=[round(q[2], 1) for q in r], first20=[q[3] for q in r], spin=int((turns > 5).sum()), changed=[q[4] for q in r],
    )


if __name__ == '__main__':
    R = {}
    with Pool(4) as pool:
        for nm, k in RUNS.items():
            C, R[nm] = many(pool, k)
            if nm == 'base':
                R['lives'] = C[:12].round(3).tolist()
            h = [v for v in R[nm]['first'] if v is not None]
            print(f"{nm:8s} last exam > half: {R[nm]['last']}/50  good at the end: {R[nm]['good']}/50  reached once: {R[nm]['reached']}/50"
                  f"  first: median {np.median(h) if h else None}, {min(h, default=None)} to {max(h, default=None)} min | 20 s: up {np.median(R[nm]['up20']):.2f}, |turns| median {np.median(np.abs(R[nm]['turns20'])):.1f}, spinners {R[nm]['spin']}"
                  f" | changed {np.median(R[nm]['changed']):.0f}", flush=True)
        R['pat'] = {}
        for p in PAT:
            _, r = many(pool, dict(pat=p))
            R['pat'][str(p)] = {k: r[k] for k in ('last', 'good', 'reached')}
            print('patience', p, R['pat'][str(p)], flush=True)
    json.dump(R, open('D2/D2_part1_table_learning.json', 'w'))
