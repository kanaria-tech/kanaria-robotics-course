"""Every number of the exercise D1_1_clear_the_table that the README, the slides and the chapter show, measured with tools/run_exercise.py.
python3 D1/D1_part1_webots_measurements.py            all runs, one after the other (about 10 minutes), writes D1_part1_webots_measurements.json
Settings in words:
  delivered          as it is unpacked
  gap8, gap5, ...    only GAP is changed
  top...             GAP 8 mm, TOLERANCE 3 mm, TOP 6 mm: the middle of the highest 6 mm of each group
  top_tries...       the same with other numbers of guesses, ten times each: SEED 1 to 10
D1_part1_webots_luck.py repeats the same calculation without Webots, 1,000 times and with other noise."""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D1/D1_part1_webots_measurements.json'


def run(values):
    with Run('D1_1_clear_the_table', {k: str(v) for k, v in values.items()}) as r:
        r.wait('things are in|Error', 300)
        o = r.output()
    m = re.search(r'(\d+) points of the table and the things, (\d+) of them above the table, (\d+) groups', o)
    k = re.search(r'(\d) of 7 things', o)
    if not (m and k):
        sys.exit(o)
    return dict(points=int(m[1]), above=int(m[2]), groups=int(m[3]), in_box=int(k[1]), log=re.findall(r'^  (.*)$', o, re.M), rest=re.search(r'Still on the table: (.*)\.', o)[1])


G8 = {'GAP': 0.008}
G8T3 = {**G8, 'TOLERANCE': 0.003}
BEST = {**G8T3, 'TOP': 0.006}
V = dict(
    delivered={},
    gap30={'GAP': 0.030},
    gap12={'GAP': 0.012},
    gap10={'GAP': 0.010},
    gap8=G8,
    gap5={'GAP': 0.005},
    tol3=G8T3,
    tol2={**G8, 'TOLERANCE': 0.002},
    tol1={**G8, 'TOLERANCE': 0.001},
    top=BEST,
    top_only={'TOP': 0.006},
    **{f'top_tilt{str(d).replace(".", "")}': {**BEST, 'TILT_ERROR': d} for d in (0.5, 1.0, 1.5, 2.0, 3.0, -1.0, -2.0, -3.0)},
    tilt1={'TILT_ERROR': 1.0},
)
if __name__ == '__main__':
    J = {}
    for k, v in V.items():
        J[k] = dict(values=v, **run(v))
        print(k, {a: b for a, b in J[k].items() if a != 'log'}, *J[k]['log'], sep='\n   ', flush=True)
    for n in (1, 3, 10, 50, 200):
        J[f'top_tries{n}'] = [dict(seed=s, **run({**BEST, 'TRIES': n, 'SEED': s})) for s in range(1, 11)]
        print('TRIES', n, [(r['groups'], r['in_box']) for r in J[f'top_tries{n}']], flush=True)
    json.dump(J, open(OUT, 'w'), indent=1)
