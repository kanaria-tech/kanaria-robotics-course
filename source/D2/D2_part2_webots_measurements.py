"""Every number of the exercise D2_2_stay_on_the_road that the slides, the chapter and the README show, measured with
tools/run_exercise.py (a hidden copy of the exercise in Webots).

    python3 D2/D2_part2_webots_measurements.py              everything, one after the other (more than an hour), writes D2_part2_webots_measurements.json
    python3 D2/D2_part2_webots_measurements.py standard     only the settings whose name begins with 'standard'

Each setting runs with 10 exams (SEED 1, as the students see it) and with 100 exams for several seeds. A seed changes the pushes and
the disturbance of the teacher. The pushes of the exams have their own random numbers: same SEED and same KICK: every learner gets the same exams,
and the first ten of 100 exams are the exams of the test with TRIALS = 10.
A result: exams passed, pictures in the memory, numbers of the lost exams. What is already in the file is not measured again."""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

OUT = ROOT + '/D2/D2_part2_webots_measurements.json'
V = {
    'standard': {},
    'laps3': {'LAPS': '3'},
    'corr1': {'CORRECTIONS': '1'},
    'corr3': {'CORRECTIONS': '3'},
    'wobble': {'WOBBLE': '0.5'},
    'laps3_wobble': {'LAPS': '3', 'WOBBLE': '0.5'},
    'nokick': {'KICK': '0'},
    'corr3_kick50': {'CORRECTIONS': '3', 'KICK': '50'},
    'corr3_both50': {'CORRECTIONS': '3', 'KICK': '50', 'PRACTICE_KICK': '50'},
    'wobble_kick50': {'WOBBLE': '0.5', 'KICK': '50'},
    'neighbours1': {'NEIGHBOURS': '1'},
    'neighbours10': {'NEIGHBOURS': '10'},
}
SEEDS = {k: range(1, 11) for k in ('standard', 'laps3', 'corr1', 'corr3', 'wobble', 'laps3_wobble')} | {'corr3_kick50': range(1, 11), 'corr3_both50': range(1, 11)}
TEN = range(1, 21)  # the standard setting with ten exams, for many seeds: how different are small tests?


def run(name, trials, seed):
    with Run('D2_2_stay_on_the_road', V[name] | {'TRIALS': str(trials), 'SEED': str(seed)}) as r:
        r.wait('The true rate|Error', 900)
        o = r.output()
    m = re.search(r'On the road in (\d+) of (\d+) exams', o)
    n = re.findall(r'(\d+) pictures', o)
    if not m or int(m[2]) != trials:
        sys.exit(f'{name} {trials} {seed}: {o}')
    lost = re.search(r'Left the road in exam: (.*)', o)[1]
    return [int(m[1]), int(n[-1]), [] if lost == 'none' else [int(q) for q in lost.split(', ')]]


if __name__ == '__main__':
    J = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [(k, 10, 1) for k in V] + [('standard', 10, s) for s in TEN[1:]] + [('nokick', 100, 1), ('neighbours1', 100, 1), ('neighbours10', 100, 1), ('wobble_kick50', 100, 1)]
    todo += [(k, 100, s) for s in range(1, 11) for k in SEEDS if s in SEEDS[k]]
    todo = [t for t in todo if '/'.join(map(str, t)) not in J and (not sys.argv[1:] or any(t[0].startswith(a) for a in sys.argv[1:]))]

    for t in todo:
        J['/'.join(map(str, t))] = r = run(*t)
        print(*t, r, flush=True)
        json.dump(dict(sorted(J.items())), open(OUT, 'w'), indent=0)
