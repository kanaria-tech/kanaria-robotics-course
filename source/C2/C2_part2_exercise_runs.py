"""C2, part 2: runs the exercise C2_2_two_worlds in Webots with all settings of the slides and writes down what it prints.

    python3 C2/C2_part2_exercise_runs.py            -> C2/C2_part2_exercise_results.json
    python3 C2/C2_part2_exercise_runs.py seeds      the same for ten other start numbers of the training, 11 to 20 (about 10 minutes)

The exercise itself is not changed: tools/run_exercise.py works with a copy. In this exercise Webots PLAYS the reality.
None of these numbers is a measurement of a real cart."""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run

M, F, D = '(2.0, 8.0)', '(2.0, 2.0)', '(0.05, 0.05)'
SETTINGS = {
    '1 as delivered': {},
    '2 measure': {'MEASURE': 'True'},
    '3 measured': {'FRICTION': F, 'DELAY': D},
    '4 mass varied': {'MASS': M},
    '5 both': {'MASS': M, 'FRICTION': F, 'DELAY': D},
    '6 exaggerated': {'MASS': '(1.0, 40.0)', 'FRICTION': '(0.0, 10.0)', 'DELAY': '(0.0, 0.3)'},
    '8 heaviest only': {'MASS': '(8.0, 8.0)', 'FRICTION': F, 'DELAY': D},
    'middle only': {'MASS': '(4.0, 4.0)', 'FRICTION': F, 'DELAY': D},
}


def run(values, seed=3):
    with Run('C2_2_two_worlds', {**values, 'SEED': str(seed)}) as r:
        if not r.wait(r'With 2\.0 kg on the scale.*|Delivered: \d of 6.*', 120):
            sys.exit('no result: ' + r.output())
        t = r.output()
    o = {'text': [line for line in t.splitlines() if not line.startswith(('INFO', 'Control panel'))]}
    if m := re.search(r'Practice in (\d+) worlds?: ([\d.]+) s.*kp = (\d+), kd = (\d+)', t):
        o.update(worlds=int(m[1]), practice=float(m[2]), kp=int(m[3]), kd=int(m[4]))
        o['reality'] = re.findall(r'Test world, parcel of \d kg: (.*)', t)
        o['delivered'] = int(re.search(r'Delivered: (\d)', t)[1])
        a = re.search(r'Average ([\d.]+)', t)
        o['average'] = float(a[1]) if a else None
    return o


if __name__ == '__main__':
    seeds = [3] if len(sys.argv) < 2 else [int(q) for q in range(11, 21)]
    f = HERE / 'C2_part2_exercise_results.json'
    out = json.loads(f.read_text()) if f.exists() else {}
    for seed in seeds:
        for name, values in SETTINGS.items():
            if len(sys.argv) > 1 and name[0] in '2m':       # no training, or not in the exercise
                continue
            key = name if seed == 3 else f'{name}, seed {seed}'
            out[key] = run(values, seed)
            print(key, {k: v for k, v in out[key].items() if k != 'text'}, flush=True)
            if name[0] == '2':
                print('\n'.join(out[key]['text']), flush=True)
            f.write_text(json.dumps(out, indent=1))
