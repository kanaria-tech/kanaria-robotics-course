"""Webots. Every setting of the exercise D2_1_too_weak with twelve start numbers (SEED), measured with tools/run_exercise.py.

    python3 D2/D2_part1_webots_measurements.py [setting ...]      without a name: all settings, about 35 minutes
    python3 D2/D2_part1_webots_measurements.py --print            only prints the result file

Results: D2_part1_webots_measurements.json. For each run: first time up (s, None = never), share of the 20 seconds up (%), turns."""

import json, os, re, sys
from statistics import median

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D2/D2_part1_webots_measurements.json'
SEEDS = (5, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12)
SETTINGS = {
    'standard': {},
    'rounds100': {'ROUNDS': '100'},
    'rounds300': {'ROUNDS': '300'},
    'patience0.3': {'PATIENCE': '0.3'},
    'curiosity0': {'CURIOSITY': '0.0'},
    'curiosity1': {'CURIOSITY': '1.0'},
    'guess-20': {'FIRST_GUESS': '-20.0'},
    'guess-20_curiosity0': {'FIRST_GUESS': '-20.0', 'CURIOSITY': '0.0'},
    'speed': {'REWARD': '"speed"'},
    'top': {'REWARD': '"top"'},
    'mass0.6': {'BELIEVED_MASS': '0.6'},
    'mass2.0': {'BELIEVED_MASS': '2.0'},
}
LINE = re.compile(r'rounds = \d+ minutes of practice \| (?:first time up after ([\d.]+) s|never up) \| up for (\d+)% of 20 s \| ([-+][\d.]+) turns')


def run(values):
    with Run('D2_1_too_weak', values) as r:
        r.wait(' turns', 120)
        o = r.output()
    m = LINE.search(o)
    if not m:
        sys.exit(o)
    return dict(first=m[1] and float(m[1]), up=int(m[2]), turns=float(m[3]))


if __name__ == '__main__':
    R = json.load(open(OUT)) if os.path.exists(OUT) else {}
    names = [a for a in sys.argv[1:] if a != '--print'] or list(SETTINGS)
    for k in names:
        if '--print' not in sys.argv:
            R[k] = {str(s): run({**SETTINGS[k], 'SEED': str(s)}) for s in SEEDS}
            json.dump(R, open(OUT, 'w'), indent=1)
        q = R[k]
        five, rest = q['5'], sorted(v['up'] for v in q.values())
        print(f"{k:12s} SEED 5: {five}   {len(rest)} seeds: up % {rest}, middle {median(rest)}, turns {sorted(abs(v['turns']) for v in q.values())}", flush=True)
