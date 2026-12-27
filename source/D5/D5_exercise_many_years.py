"""All experiments of the exercise D5_first_year_at_work with 30 robots, each with its own year. The program of the exercise itself does the work.
   .venv/bin/python D5/D5_exercise_many_years.py [name ...]   (about 25 minutes, two processes)  -> D5/D5_exercise_many_years.json
Every value is kept: median, lowest, highest, single results, and the middle curve. Numbers of slides, chapter and README come from here."""

import json
import os
import statistics as st
import sys

from D5_exercise_runs import runs

YEARS = 30
ALARM, WEEK, MONTH = dict(LEARN='after an alarm'), dict(LEARN='every week'), dict(LEARN='every 4 weeks')
SUM = 'total = 0\nfor cups in missed:\n    total = max(0, total + min(cups, 6) - 4)\nreturn total > 4'
Q, B, F, L, C = (dict(CHANGE=c) for c in ('nothing', 'blue cups', 'a few blue cups', 'less light', 'camera moved'))
KINDS = {
    'quiet_15': {**Q}, 'quiet_5': {**Q, 'LIMIT': 5}, 'quiet_week': {**Q, **WEEK}, 'quiet_alarm': {**Q, **ALARM}, 'left': dict(CHANGE='cups on the left'),
    'blue_never': {**B}, 'blue_old0': {**B, **ALARM, 'OLD': 0}, 'blue_old40': {**B, **ALARM, 'OLD': 40}, 'blue_alarm': {**B, **ALARM}, 'blue_week': {**B, **WEEK}, 'blue_month': {**B, **MONTH}, 'blue_gate': {**B, **ALARM, 'GATE': True},
    'few_never': {**F}, 'few_alarm': {**F, **ALARM}, 'few_alarm5': {**F, **ALARM, 'LIMIT': 5}, 'few_week': {**F, **WEEK}, 'few_month': {**F, **MONTH},
    'few_any': {**F, **ALARM, 'LIMIT': 5, 'KEEP': 'any'}, 'few_grasped': {**F, **ALARM, 'LIMIT': 5, 'KEEP': 'grasped'}, 'few_sum': {**F, **ALARM, 'ALARM': 'mine', 'RULE': SUM}, 'quiet_sum': {**Q, 'ALARM': 'mine', 'RULE': SUM},
    'light_never': {**L}, 'light_alarm': {**L, **ALARM}, 'light_week': {**L, **WEEK}, 'light_month': {**L, **MONTH}, 'light_alarm5': {**L, **ALARM, 'LIMIT': 5}, 'blue_alarm5': {**B, **ALARM, 'LIMIT': 5},
    'camera_never': {**C}, 'camera_all': {**C, **ALARM}, 'camera_one': {**C, **ALARM, 'CAN_CHANGE': 'one number', 'KEEP': 'any'}, 'camera_gate': {**C, **ALARM, 'GATE': True}, 'camera_week': {**C, **WEEK},
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'D5_exercise_many_years.json')

if __name__ == '__main__':
    out = json.load(open(OUT)) if len(sys.argv) > 1 else {}
    for name, v in KINDS.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        R = runs([dict(v, SEED=s) for s in range(1, YEARS + 1)])
        res = [r['result'] for r in R]
        o = out[name] = {'values': {k: w for k, w in v.items()}, 'years': YEARS}
        o['table'] = {k: dict(median=round(st.median(r[k] for r in res), 1), low=round(min(r[k] for r in res), 1), high=round(max(r[k] for r in res), 1), all=[round(r[k], 1) for r in res]) for k in res[0]}
        for k in ('missed', 'old', 'today'):
            o['curve_' + k] = [round(st.median(r['curve'][w][k] for r in R), 1) for w in range(40)]
        o['year_of_seed_1'] = R[0]['curve']
        o['alarms_of_seed_1'] = R[0]['alarms']
        o['versions_of_seed_1'] = R[0]['versions']
        V = [v for r in R for v in r['versions']]                              # the new versions of all 30 years together
        o['versions_of_all'] = dict(all_ten=sum(v['there'] for v in V), only_here=sum(v['here'] and not v['there'] for v in V), nowhere=sum(not v['here'] for v in V))
        print(f'{name:14}', ' '.join(f"{k} {t['median']:g} ({t['low']:g}-{t['high']:g})" for k, t in o['table'].items()), flush=True)
        json.dump(out, open(OUT, 'w'))
