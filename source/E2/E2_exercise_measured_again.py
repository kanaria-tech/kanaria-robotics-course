"""All runs of the exercise E2_after_you in the real Webots (hidden, a copy, one after the other) and in plain Python.
Result: E2/E2_exercise_measured_again.json (points, gaps and times that the slides, the notes and the chapter use).

    .venv/bin/python E2/E2_exercise_measured_again.py              all runs, about 3 minutes
    .venv/bin/python E2/E2_exercise_measured_again.py "2 polite 10"   only this run"""

import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2', ROOT + '/tools']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import E2_exercise_without_webots as plain
from run_exercise import Run

OWN = '    room = 1.5 * PERSONAL_SPACE * (1.3 if ahead > 0 else 1.0)\n    return max(0, 1 - gap / room) * 1.5 * speed ** 2'


def own(gap, ahead, left, speed):
    room = 1.2 * (1.3 if ahead > 0 else 1.0)
    return max(0, 1 - gap / room) * 1.5 * speed**2


def put_own_function(copy):
    p = copy / 'controllers/library_cart/library_cart.py'
    s, n = re.subn(r'(?m)^    room = .*\n    return .*$', lambda m: OWN, p.read_text())
    assert n == 1
    p.write_text(s)


# name: (values in the program, own function?, the same for the plain Python copy)
RUNS = {
    '1 polite 0': ({}, False, dict(polite=0, ann=8)),
    '2 polite 1': ({'POLITE': '1'}, False, dict(polite=1, ann=8)),
    '2 polite 3': ({'POLITE': '3'}, False, dict(polite=3, ann=8)),
    '2 polite 10': ({'POLITE': '10'}, False, dict(polite=10, ann=8)),
    '3 polite 10 asks': ({'POLITE': '10', 'EXCUSE_ME': 'True'}, False, dict(polite=10, ann=8, ask=True)),
    '4 announce 5': ({'POLITE': '1', 'ANNOUNCE': '5.0'}, False, dict(polite=1, ann=5)),
    '4 announce 2': ({'POLITE': '1', 'ANNOUNCE': '2.0'}, False, dict(polite=1, ann=2)),
    '5 right 4': ({'POLITE': '1', 'ANNOUNCE': '4.0'}, False, dict(polite=1, ann=4)),
    '5 left 4': ({'POLITE': '1', 'ANNOUNCE': '4.0', 'SIDE': '"left"'}, False, dict(polite=1, ann=4, side='left')),
    '5 left 8': ({'POLITE': '1', 'SIDE': '"left"'}, False, dict(polite=1, ann=8, side='left')),
    '6 the given function': ({'POLITE': '2'}, False, dict(polite=2, ann=8)),
    '6 own function': ({'POLITE': '2'}, True, dict(polite=2, ann=8, d=own)),
}
F = ROOT + '/E2/E2_exercise_measured_again.json'


def read(text):
    r = {'situations': []}
    for m in re.finditer(r'(?m)^([1-4]) .{29,30}?\s+([\d.]+)m\s+([\d.]+)\s+(.*)$', text):
        r['situations'].append(dict(no=int(m[1]), gap=float(m[2]), comfort=float(m[3]), why=m[4].strip()))
    r['comfort'] = float(re.search(r'Comfort ([\d.]+) of 10', text)[1])
    a, b = re.search(r'Arrived after ([\d.]+) s', text), re.search(r'stopped at ([\d.]+) m, (\d+) s', text)
    r.update(time=float(a[1])) if a else r.update(time=None, stopped_at=float(b[1]), after=int(b[2]))
    return r


if __name__ == '__main__':
    out = json.load(open(F)) if os.path.exists(F) else {}
    for name, (values, use_own, kw) in RUNS.items():
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        with Run('E2_after_you', values, prepare=put_own_function if use_own else None) as run:
            found = run.wait(r'Comfort [\d.]+ of 10.*\n', 120)
            text = run.output()
        real = read(text) if found else None
        copy = read(plain.run(**kw)['rep'])
        out[name] = dict(webots=real, same_in_plain_python=real == copy)
        print('##', name, 'same as the plain copy' if real == copy else f'DIFFERENT, plain: {copy}')
        print(text, flush=True)
        json.dump(out, open(F, 'w'), indent=1)
