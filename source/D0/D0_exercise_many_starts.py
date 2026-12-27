"""All experiments of the exercise D0_sixteen_pixels with 30 random starts each. The program of the exercise itself does the work.
   .venv/bin/python D0/D0_exercise_many_starts.py    (about 5 minutes with two processes)  -> D0/D0_exercise_many_starts.json
Every value is kept: median, lowest, highest, and the single results. Numbers of slides, chapter and README come from here.
The values in the file are not rounded. Round once, when you print them: 6.145 is 6.1, but rounded to 6.15 first it would be 6.2."""

import json
import os
import statistics as st

from D0_exercise_runs import runs

F, STARTS = 'four colours', 30
KINDS = {
    'red': {},
    'four_sum': dict(CUPS=F),
    'four_net': dict(CUPS=F, NEURONS=8),
    'any_net': dict(CUPS='any colour', NEURONS=8),
    'any_net_16_800': dict(CUPS='any colour', NEURONS=16, EXAMPLES=800),
    'mine_as_delivered': dict(STEP='mine'),
    'rate_small': dict(RATE=0.0001, ROUNDS=20),
    'rate_middle': dict(ROUNDS=20),
    'rate_large': dict(RATE=0.2, ROUNDS=20),
    'twenty': dict(CUPS=F, NEURONS=8, EXAMPLES=20, ROUNDS=300),
    'fifty': dict(CUPS=F, NEURONS=8, EXAMPLES=50),
    'left_sum': dict(PLACES='left half'),
    'left_net': dict(PLACES='left half', NEURONS=8),
    'red_net': dict(NEURONS=8),
    'red_net_clutter': dict(NEURONS=8, CLUTTER=True),
    'four_net_clutter': dict(CUPS=F, NEURONS=8, CLUTTER=True),
    **{f'examples_{n}': dict(CUPS=F, NEURONS=8, EXAMPLES=n) for n in (10, 25, 100, 200, 800)},
}

if __name__ == '__main__':
    out = {}
    jobs = [dict(v, SEED=s) for v in KINDS.values() for s in range(1, STARTS + 1)]
    done = runs(jobs)
    for i, (name, v) in enumerate(KINDS.items()):
        R = done[i * STARTS:(i + 1) * STARTS]
        res = [r['result'] for r in R]
        lost = sum('end' in r for r in res)
        o = out[name] = {'values': v, 'starts': STARTS, 'too_large': lost}
        if not lost:
            o['table'] = {k: dict(median=st.median(r[k] for r in res), low=min(r[k] for r in res), high=max(r[k] for r in res), all=[r[k] for r in res]) for k in res[0]}
        o['curve_of_start_1'] = R[0]['curve']
        print(f'{name:18}', f'{lost} of {STARTS} too large' if lost else ' '.join(f"{k} {t['median']:.1f} ({t['low']:.1f} to {t['high']:.1f})" for k, t in o['table'].items()), flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'D0_exercise_many_starts.json'), 'w'))
