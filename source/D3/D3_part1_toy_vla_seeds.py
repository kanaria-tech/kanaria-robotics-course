"""The toy model of D3_shared_toy_vla.py, trained many more times (D3, part 1, topic D3.3).

Why: the first version of the lecture rested on one pretrained network, one new robot and three sets of demonstrations.
Here every one of the six robots is the new one once. For each of them: one network that practised with the other five, and two
sets of demonstrations. That makes 12 runs for every bar. The shared results file is not touched (part 2 uses it).

    python3 D3/D3_part1_toy_vla_seeds.py repeat        the old run again: do we get the old numbers?
    python3 D3/D3_part1_toy_vla_seeds.py run 0 2 4     new robot = 0, 2, 4 (one process); 1 3 5 in a second one
    python3 D3/D3_part1_toy_vla_seeds.py table         mean, smallest and largest value of every bar -> D3_part1_toy_vla_seeds.json
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
from D3_shared_toy_vla import *

OUT = ROOT + '/D3/D3_part1_toy_vla_seeds.json'
PART = lambda k: f'{ROOT}/D3/intermediate/toy_seeds_{k}.json'
B = [Body(i) for i in range(6)]
SIZES = (5, 10, 25, 50, 100, 200)
T0 = time.time()
test = [scene(np.random.default_rng(900 + i), 300, B[i]) for i in range(6)]
ok = lambda p, i: float((err(p, test[i], i) < 3).mean() * 100)
data = lambda i: scene(np.random.default_rng(10 + i), 1000, B[i])[:3]
HEAD = dict(freeze=('c', 'b', 'film', 'h'))
say = lambda *a: print(*a, f'[{time.time() - T0:.0f} s]', flush=True)

if sys.argv[1] == 'repeat':
    J = json.load(open(ROOT + '/D3/D3_shared_toy_vla_results.json'))
    p = fit([(*data(i), i) for i in range(5)], 2600, init(0, 6), bs=48)
    say('pretrained again', [round(ok(p, i), 1) for i in range(6)], 'before', [round(x, 1) for x in J['pre']])
    pool = scene(np.random.default_rng(50), 200, B[5])
    D = [(*[a[:50] for a in pool[:3]], 5)]
    say('50 demonstrations, seed 0', round(ok(fit(D, 400, p, seed=0, bs=32), 5), 1), 'before', round(J['n']['pre_50_0'], 1))
    say('from zero', round(ok(fit(D, 400, init(7, 6), seed=0, bs=32), 5), 1), 'before', round(J['n']['scratch_50_0'], 1))

if sys.argv[1] == 'run':
    for new in map(int, sys.argv[2:]):
        R = json.load(open(PART(new))) if os.path.exists(PART(new)) else {}

        def do(key, f):
            if key not in R:
                R[key] = f()
                json.dump(R, open(PART(new), 'w'), indent=0)
                say(new, key, R[key])

        old = [i for i in range(6) if i != new]
        sets = [(*data(i), i) for i in old]
        P = fit(sets, 2600, init(20 + new, 6), seed=20 + new, bs=48)
        oldok = lambda p: float(np.mean([ok(p, i) for i in old]))
        do('before', lambda: [ok(P, new), oldok(P)])
        for s in range(2):
            pool = scene(np.random.default_rng(700 + 10 * new + s), 200, B[new])
            for n in SIZES:
                D = [(*[a[:n] for a in pool[:3]], new)]
                Z = init(500 + 10 * new + s, 6)
                do(f'A_{n}_{s}', lambda: ok(fit(D, 400, P, seed=s, bs=32), new))
                do(f'B_{n}_{s}', lambda: ok(fit(D, 400, Z, seed=s, bs=32), new))
                do(f'Blong_{n}_{s}', lambda: ok(fit(D, 2600, Z, seed=s, bs=32), new))  # the same number of steps that A had for its practice
            D = (*[a[:50] for a in pool[:3]], new)
            for nm, kw, S in (
                ('all', {}, [D]),
                ('head', HEAD, [D]),
                ('mixed', {}, [(*D, 1.0)] + [(*[a[:200] for a in q[:3]], q[3], 0.2) for q in sets]),
            ):

                def f():
                    p = fit(S, 600, P, seed=s, bs=32, **kw)
                    return [ok(p, new), oldok(p)]

                do(f'kind_{nm}_{s}', f)

if sys.argv[1] == 'table':
    L = [json.load(open(PART(k))) for k in range(6)]
    st = lambda v: dict(mean=round(float(np.mean(v)), 2), lo=round(float(np.min(v)), 1), hi=round(float(np.max(v)), 1), sd=round(float(np.std(v, ddof=1)), 1), n=len(v))
    O = {}
    for a in ('A', 'B', 'Blong'):
        for n in SIZES:
            O[f'{a}_{n}'] = st([r[f'{a}_{n}_{s}'] for r in L for s in range(2)])
    O['before_new'], O['before_old'] = (st([r['before'][k] for r in L]) for k in (0, 1))
    for a in ('all', 'head', 'mixed'):
        for k, w in enumerate(('new', 'old')):
            O[f'{a}_{w}'] = st([r[f'kind_{a}_{s}'][k] for r in L for s in range(2)])
    json.dump(O, open(OUT, 'w'), indent=1)
    [print(k, v) for k, v in O.items()]
