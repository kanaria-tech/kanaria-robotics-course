"""Runs the exercise A6_three_loads in a hidden Webots with many settings and writes the results to source/A6/A6_webots_results.json.

    .venv/bin/python A6/A6_webots_experiments.py                      everything: experiments of the README, map, rule, fixed numbers
    .venv/bin/python A6/A6_webots_experiments.py "rule 72" "fixed 70"   only these runs, all others stay as they are in the file
One Webots at a time. The numbers of the slides, of the chapter and of the README that are called "measured in Webots" come from this file.
Every setting ran once. Nothing in the program is random: experiment 1 ran again after the second audit and gave the same numbers.
In the file, for each arm: low_before and low_after = largest error below the target before and after the push (degrees),
stays_from = seconds after the push from which on the arm stays within 2 degrees (it may still move inside this band),
above = largest error above the target (degrees), torque = largest torque (Nm).
The first 80 runs were made with an older text of the report. The arms, the controller and the rules were the same."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'tools')]
from run_exercise import Run

OUT = ROOT / 'A6/A6_webots_results.json'
RETURN = '    return STRENGTH * (KP * error + KI * total - KD * speed)\n'
RULE = '''    load_torque = 20 * total                                # Nm, what the sum gives: at rest at the target, what the load needs
    strength = 0.45 + 0.08 * max(0, min(4, load_torque))    # an empty hand gentle, a heavy one stronger
    return strength * (KP * error - KD * speed) + load_torque
'''
FIXED = '    return 8 * error + 15 * total - 2 * speed\n'            # one set of fixed numbers that also works at 70 ms
KNOWS = ('for arm in rack.arms:', 'for arm, load in zip(rack.arms, LOADS):'), (
    '        if abs(torque) < MOTOR:', '        if rack.t >= 0.5:\n            torque += load * 9.81 * 0.42 * cos(angle)\n        if abs(torque) < MOTOR:')
LINE = re.compile(r'^(.+?): (works|FAILS) \| below the target by up to ([\d.]+) deg before the push, ([\d.]+) deg after it \| (?:stays within 2 deg from ([\d.]+) s after the push on|not calm)'
                  r' \| above the target by up to ([\d.]+) deg \| largest torque ([\d.]+) Nm', re.M)
EXPERIMENTS = {
    '1': {},
    '2a': {'DELAY': '0.04'},
    '2b': {'DELAY': '0.06'},
    '3a': {'STRENGTH': '3.0', 'DELAY': '0.0'},
    '3b': {'STRENGTH': '3.0', 'DELAY': '0.04'},
    '4': {'STRENGTH': '0.4'},
    '5a': {'TARGET': '45.0', 'MOTOR': '7.0'},
    '5b': {'TARGET': '45.0', 'MOTOR': '7.0', 'PUSH': '15.0'},
    '5c': {'TARGET': '45.0', 'MOTOR': '7.0', 'PUSH': '20.0'},
    '6a': {'LOADS': '(0.25, 0.75, 1.5)'},
    '6b': {'LOADS': '(1.0, 2.0, 2.5)'},
}
STRENGTHS, DELAYS = (0.25, 0.5, 0.7, 1.0, 1.4, 2.0, 2.8, 4.0), (0.0, 0.02, 0.04, 0.05, 0.06, 0.07, 0.08, 0.1)


def one(name, values, program):
    """program: '' as delivered, 'rule', 'fixed' or 'knows'"""

    def prepare(copy):
        p = copy / 'controllers/hold/hold.py'
        s = p.read_text(encoding='utf-8')
        for old, new in {'': (), 'rule': [(RETURN, RULE)], 'fixed': [(RETURN, FIXED)], 'knows': KNOWS}[program]:
            assert s.count(old) == 1
            s = s.replace(old, new)
        p.write_text(s, encoding='utf-8')

    with Run('A6_three_loads', values, prepare=prepare) as run:
        assert run.wait('hold their load', 90), run.output()
        text = run.output()
    arms = [dict(load=m[1], works=m[2] == 'works', low_before=float(m[3]), low_after=float(m[4]), stays_from=float(m[5]) if m[5] else None, above=float(m[6]), torque=float(m[7])) for m in LINE.finditer(text)]
    assert len(arms) == 3, text
    return {'values': values, 'program': program or 'as delivered', 'arms': arms}


if __name__ == '__main__':
    jobs = [(k, v, '') for k, v in EXPERIMENTS.items()]
    jobs += [(f'map {s:g} {round(1000 * d)}', {'STRENGTH': str(s), 'DELAY': str(d)}, '') for s in STRENGTHS for d in DELAYS]
    jobs += [(f'rule {round(1000 * d)}', {'DELAY': str(d)}, 'rule') for d in (0.02, 0.06, 0.07, 0.072, 0.074, 0.076, 0.078, 0.08, 0.084)]
    jobs += [('fixed 70', {'DELAY': '0.07'}, 'fixed'), ('knows the load', {}, 'knows')]
    wanted = sys.argv[1:] or [j[0] for j in jobs]
    assert not set(wanted) - {j[0] for j in jobs}, 'no such run'
    found = json.loads(OUT.read_text())
    for name, values, program in jobs:
        if name in wanted:
            found[name] = one(name, values, program)
            OUT.write_text(json.dumps({j[0]: found[j[0]] for j in jobs if j[0] in found}, indent=1))
    for k, r in found.items():
        if not k.startswith('map'):
            print(k, r['values'])
            for a in r['arms']:
                print('    ', a)
    print('Map in Webots. Letters: works for the empty hand, 0.5 kg, 1 kg')
    print('      ', *(f'{s:5g}' for s in STRENGTHS))
    for d in DELAYS:
        print(f'{1000 * d:5.0f}  ', *('  ' + ''.join('o' if a['works'] else 'x' for a in found[f'map {s:g} {round(1000 * d)}']['arms']) for s in STRENGTHS))
