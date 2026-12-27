"""The experiments of the exercise A3_2_ten_centimetres, measured. Webots runs hidden, with a copy of the exercise: tools/run_exercise.py.
The noise of the exercise uses fixed random numbers, so the results are the same in every run.

    python3 A3/A3_part2_webots_experiments.py              all experiments -> A3/A3_part2_webots_results.json
    python3 A3/A3_part2_webots_experiments.py full fast    only these"""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/tools', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from run_exercise import Run

MED, MEAN = '"median"', '"mean"'
V = {
    'nothing': {},
    'mean9': dict(FILTER=MEAN, WINDOW=9),
    'med9': dict(FILTER=MED, WINDOW=9),
    'mean41': dict(FILTER=MEAN, WINDOW=41),
    'med41': dict(FILTER=MED, WINDOW=41),
    'calibrate': dict(CALIBRATE='True'),
    'offset': dict(FILTER=MED, WINDOW=9, OFFSET=0.035),
    'full': dict(FILTER=MED, WINDOW=9, OFFSET=0.035, DELAY=0.10),
    'full41': dict(FILTER=MED, WINDOW=41, OFFSET=0.035, DELAY=0.26),
    'fast': dict(FILTER=MED, WINDOW=9, OFFSET=0.035, DELAY=0.10, SPEED=1.0),
    'cheat': dict(FILTER=MED, WINDOW=9, OFFSET=0.085),
    'cheat_fast': dict(FILTER=MED, WINDOW=9, OFFSET=0.085, SPEED=1.0),
    'cheat_slow': dict(FILTER=MED, WINDOW=9, OFFSET=0.085, SPEED=0.25),
    'slow': dict(FILTER=MED, WINDOW=9, OFFSET=0.035, DELAY=0.10, SPEED=0.25),
    'other_nothing': dict(SEED=1),
    'other_full': dict(FILTER=MED, WINDOW=9, OFFSET=0.035, DELAY=0.10, SEED=1),
    'range_nothing': {},  # with the check of the range from the README, "Going further"
    'range_mean9': dict(FILTER=MEAN, WINDOW=9),
    'range_mean9_full': dict(FILTER=MEAN, WINDOW=9, OFFSET=0.035, DELAY=0.10),
    'mean9_full': dict(FILTER=MEAN, WINDOW=9, OFFSET=0.035, DELAY=0.10),
    'full41_fast': dict(FILTER=MED, WINDOW=41, OFFSET=0.035, DELAY=0.26, SPEED=1.0),
    'full41_faster': dict(FILTER=MED, WINDOW=41, OFFSET=0.035, DELAY=0.26, SPEED=1.5),
}


def check_range(folder):
    p = folder / 'controllers/stop/stop.py'
    s, old = p.read_text(encoding='utf-8'), '            measurements.append(value)\n'
    assert s.count(old) == 1
    new = '            if 0.02 <= value <= 3.0:\n                measurements.append(value)\n'
    p.write_text(s.replace(old, new), encoding='utf-8')


F = ROOT + '/A3/A3_part2_webots_results.json'
R = json.load(open(F)) if os.path.exists(F) else {}
for n in sys.argv[1:] or V:
    with Run('A3_2_ten_centimetres', {k: str(v) for k, v in V[n].items()}, prepare=check_range if n.startswith('range') else None) as run:
        run.wait(r'smallest, largest.*mm' if n == 'calibrate' else r'Crashes: \d+ of \d+', 120)
        o = run.output()
    lines = [l.strip() for l in o.split('\n') if re.search(r'Stopped|Average|Crashes|True dist|mean  |median  |standard dev|smallest|Error|Traceback', l)]
    print('##', n, V[n])
    print('\n'.join(lines), flush=True)
    R[n] = dict(settings=V[n], output=lines)
    m = re.search(r'Stopped at \(mm from the wall\): (.*)', o)
    if m:
        R[n]['stops'] = [0 if q == 'CRASH' else int(q) for q in m[1].split()]
        a = re.search(r'Average (-?\d+) mm.*?Spread (\d+) mm.*?Crashes: (\d+)', o)
        R[n].update(average=int(a[1]), spread=int(a[2]), crashes=int(a[3]))
    elif 'Crashes: 10 of 10' in o:
        R[n].update(stops=[0] * 10, average=None, spread=None, crashes=10)
json.dump(R, open(F, 'w'), indent=1)
