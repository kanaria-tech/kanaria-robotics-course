"""Runs the exercise of lecture A4, part 2, with other settings and prints the results. Webots stays hidden.

    python3 A4/A4_part2_webots_experiments.py            all settings
    python3 A4/A4_part2_webots_experiments.py s1 r10     only these
    python3 A4/A4_part2_webots_experiments.py late       number 7: the reflex with a late signal, 28 runs, for A4.G18

Webots is started and stopped only by tools/run_exercise.py.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

f, r = dict(RULE='"formula"'), dict(RULE='"reflex"')
V = dict(
    asis={},
    f4=dict(FORCE=4.0),
    f70=dict(FORCE=70.0),
    s1=dict(f, SAFETY=1.0),
    s15=dict(f, SAFETY=1.5),
    s2=dict(f, SAFETY=2.0),
    s1less=dict(f, SAFETY=1.0, LESS_FRICTION=0.2),
    s15less=dict(f, SAFETY=1.5, LESS_FRICTION=0.2),
    s2less=dict(f, SAFETY=2.0, LESS_FRICTION=0.2),
    acc=dict(ACCELERATION=8.0),
    r1=dict(r, GAIN=1000.0),
    r3=dict(r, GAIN=3000.0),
    r5=dict(r, GAIN=5000.0),
    r10=dict(r, GAIN=10000.0),
    r30=dict(r, GAIN=30000.0),
    r3b=dict(r, GAIN=3000.0, ACCELERATION=8.0),
    r10less=dict(r, GAIN=10000.0, LESS_FRICTION=0.2),
    r10slow=dict(r, GAIN=10000.0, LESS_FRICTION=0.2, ACCELERATION=1.0),
)


def run(values, prepare=None):
    with Run('A4_2_gentle_grip', {n: str(x) for n, x in values.items()}, prepare=prepare) as w:
        w.wait(r'\d of 5 things are fine', 120)
        return w.output()


def late(steps):
    """Writes the three lines of the README into the copy of the program."""

    def prepare(folder):
        p = folder / 'controllers/grip/grip.py'
        s = p.read_text(encoding='utf-8')
        s = s.replace('    gripper.lift(', f'    late = [0.0] * {steps}\n    gripper.lift(', 1)
        p.write_text(s.replace('    if RULE ==', '    late.append(slip_speed)\n    slip_speed = late.pop(0)\n    if RULE ==', 1), encoding='utf-8')

    return prepare


if __name__ == '__main__':
    for k in sys.argv[1:] or V:
        if k == 'late':
            for steps in (0, 5, 12, 25):
                for g in (1000, 2000, 3000, 5000, 10000, 20000, 30000):
                    lines = run(dict(r, GAIN=float(g)), late(steps)).split('\n')
                    # one column for each thing: the largest force in N, the slip in mm, the result
                    each = [re.search(r'([\d.]+) N\s+(\d+ mm(?: \+)?)\s+(\w+)', l) for l in lines if ' N ' in l]
                    print(f'{4 * steps:3d} ms, GAIN {g:5d}:', sum(m[3] == 'fine' for m in each), 'fine |', ' | '.join(f'{m[1]} N {m[2]} {m[3]}' for m in each), flush=True)
        else:
            print('##', k, V[k])
            print('\n'.join(l for l in run(V[k]).split('\n') if ' N ' in l or 'are fine' in l), flush=True)
