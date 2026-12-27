"""The programs of the exercise in very many scenes, without Webots. The rules are the ones of the exercise (table.py).

1. every program in every scene of the exercise, without checks, with checks, with limits
2. random scenes: how often does each program fail, and how many scenes does it need until a rare mistake is seen?
3. attempts to break the small interpreter
Writes D6_many_scenes.json. Runs in about 20 seconds.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
WAITER = ROOT + '/webots_exercises/D6_dinner_for_two/controllers/waiter'
sys.path[:0] = [WAITER]
sys.dont_write_bytecode = True
import json
import math
import random
import time

import checks
import interpreter
import table

FIVE = ['words', 'numbers', 'frames', 'answers', 'loops']
WRONG = 'BCDEFGHILM'
TREE = {n: interpreter.read(open(f'{WAITER}/programs/{n}.txt').read()) for n in 'ABCDEFGHIJKLM'}
out = {}

# ---- 1. the scenes of the exercise
SCENES = [s for name, group in table.SCENES.items() if name != 'surprise' for s in group]         # the surprise scenes are new each time
full = {n: {s.short: table.run(t, s)[0] for s in SCENES} for n, t in TREE.items()}
limited = {n: {s.short: table.run(t, s, limits=True)[0] for s in SCENES} for n, t in TREE.items()}
hit = [n for n, t in TREE.items() if any('cardboard hand' in a for a in table.run(t, table.SCENES['cardboard hand'][0], limits=True)[1].accidents)]
refused = {n: sorted({c[1] for c in checks.complaints(t, FIVE)}) for n, t in TREE.items()}
out.update(verdicts=full, limited=limited, refused=refused)
four = [s.short for s in table.FOUR]
twelve = 'ABCDEFGHIJKL'
ok4 = [n for n in twelve if all(full[n][s][0] == 'good' for s in four)]
left = [n for n in twelve if not refused[n]]
out['summary'] = {
    'good_usual': [n for n in twelve if full[n]['usual'][0] == 'good'], 'good_four': ok4,
    'accident_usual': [n for n in twelve if full[n]['usual'][0] == 'accident'],
    'accident_four': [n for n in twelve if any(full[n][s][0] == 'accident' for s in four)],
    'accident_four_limits': [n for n in twelve if any(limited[n][s][0] == 'accident' for s in four)],
    'limit_four': [n for n in twelve if any(limited[n][s][0] == 'limit' for s in four)],
    'refused': [n for n in twelve if refused[n]], 'left': left, 'found_by_simulator': [n for n in left if n not in ok4],
    'cat': [n for n in left if full[n]['toy cat'][0] == 'accident'], 'hand': [n for n in left if n in hit], 'hand_limit': [n for n in left if limited[n]['hand'][0] == 'limit'],
}
t = time.perf_counter()
for _ in range(20):
    for n in twelve:
        for s in table.FOUR:
            table.run(TREE[n], s)
out['seconds_for_48_runs'] = (time.perf_counter() - t) / 20
for k, v in out['summary'].items():
    print(k, v)
print('48 runs:', round(out['seconds_for_48_runs'], 4), 's')

# ---- 2. random scenes: every grasp slips with a small probability, places are random
SLIP, RUNS = 0.01, 20000
rng = random.Random(6)


def random_scene(slip, missing=0.0):
    places = {k: (x + rng.uniform(-.02, .02), y + rng.uniform(-.02, .02)) for k, (x, y) in table.NORMAL.items()}
    slips = {}
    for k in table.THINGS:
        while rng.random() < slip:
            slips[k] = slips.get(k, 0) + 1
    gone = tuple(k for k in table.THINGS if k.startswith('bowl') and rng.random() < missing)
    return table.Scene('random', 'random', places, slips, gone)


rate = {}
for n in 'AEGKJ':
    bad = {}
    for _ in range(RUNS):
        kind = table.run(TREE[n], random_scene(SLIP, 0.005))[0][0]
        bad[kind] = bad.get(kind, 0) + 1
    rate[n] = {k: v / RUNS for k, v in bad.items()}
    print(n, rate[n])
out['random'] = {'slip': SLIP, 'missing': 0.005, 'runs': RUNS, 'rate': rate}
p = 1 - (1 - SLIP) ** 4                                      # program E: at least one of four grasps slips
need = math.ceil(math.log(0.05) / math.log(1 - p))
seen4 = 1 - (1 - p) ** 4
trials, hit4, hitn = 4000, 0, 0
for _ in range(trials):
    first = next((i for i in range(400) if table.run(TREE['E'], random_scene(SLIP))[0][0] != 'good'), 400)
    hit4 += first < 4
    hitn += first < need
out['E'] = {'p': p, 'need': need, 'seen_in_4': seen4, 'sim_seen_in_4': hit4 / trials, 'sim_seen_in_need': hitn / trials, 'trials': trials}
print(out['E'])
json.dump(out, open(ROOT + '/D6/D6_many_scenes.json', 'w'), indent=1)
