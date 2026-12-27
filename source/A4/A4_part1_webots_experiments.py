"""Runs the exercise of lecture A4, part 1, with other settings and prints the results. Webots stays hidden.

    python3 A4/A4_part1_webots_experiments.py            all settings
    python3 A4/A4_part1_webots_experiments.py g30 bat    only these

Webots is started and stopped only by tools/run_exercise.py.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

V = {f'g{g}': dict(GEAR=g) for g in (10, 5, 15, 20, 25, 30, 40, 45, 50, 60, 100)}
V.update(
    s2g30=dict(GEAR=30, SPEED=2.0),
    s2g20=dict(GEAR=20, SPEED=2.0),
    s2g15=dict(GEAR=15, SPEED=2.0),
    load=dict(GEAR=30, LOAD=60.0),
    bat=dict(GEAR=40, BATTERY=18.0),
    bat30=dict(GEAR=30, BATTERY=18.0),
)
if __name__ == '__main__':
    for k in sys.argv[1:] or V:
        with Run('A4_1_climb_the_ramp', {n: str(x) for n, x in V[k].items()}) as run:
            run.wait(r'Lost as heat in the wires of both motors: \d+ J', 120)
            text = [l for l in run.output().split('\n') if 'INFO' not in l and 'Control panel' not in l]
        print('##', k, V[k], '|', ' '.join(text), flush=True)
