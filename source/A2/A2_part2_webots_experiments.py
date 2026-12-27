"""The experiments of the exercise A2_2_lifting_arm, run in a hidden Webots. Prints the report of the exercise for each of them.

    python3 A2/A2_part2_webots_experiments.py            all of them (about two minutes)
    python3 A2/A2_part2_webots_experiments.py ki40 heavy_pid  only these

Webots is started and stopped only by tools/run_exercise.py. The exercise itself is not changed, every run uses a copy."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2', ROOT + '/tools']
from run_exercise import Run

EXERCISE = 'A2_2_lifting_arm'


def change(file, old, new):
    def prepare(folder):
        p = folder / file
        t = p.read_text(encoding='utf-8')
        assert t.count(old) == 1, (file, old, t.count(old))
        p.write_text(t.replace(old, new), encoding='utf-8')

    return prepare


no_clamp = change('controllers/pid/pid.py', 'if abs(wish) < MAX_TORQUE:', 'if True:')  # keeps adding up at the motor limit
moving = change('controllers/pid/pid.py', 'return radians(TARGET)', 'return radians(TARGET + 30 * sin(2 * t))')  # a target that moves


def moving_d(folder):  # and D brakes only the difference to the wanted speed
    moving(folder)
    change('controllers/pid/pid.py', 'd = -KD * speed ', 'd = KD * ((target(arm.time) - target(arm.time - dt)) / dt - speed) ')(folder)


RUNS = {
    'base': ({}, None),
    'kd1': (dict(KD='1.0'), None),
    'kd3': (dict(KD='3.0'), None),
    'kp40kd3': (dict(KP='40.0', KD='3.0'), None),
    'kp100kd3': (dict(KP='100.0', KD='3.0'), None),
    'ki10': (dict(KD='3.0', KI='10.0'), None),
    'ki40': (dict(KD='3.0', KI='40.0'), None),
    'ki120': (dict(KD='3.0', KI='120.0'), None),
    'gravity': (dict(KD='3.0', GRAVITY='True'), None),
    'gravity_wrong': (dict(KD='3.0', GRAVITY='True', MASS='0.9'), None),
    'every25': (dict(KD='3.0', GRAVITY='True', EVERY='25'), None),
    'every40': (dict(KD='3.0', GRAVITY='True', EVERY='40'), None),
    'windup': (dict(KD='3.0', KI='120.0'), no_clamp),
    'heavy_pd': (dict(KD='3.0', LOAD='0.5'), None),
    'heavy_gravity': (dict(KD='3.0', GRAVITY='True', LOAD='0.5'), None),
    'heavy_pid': (dict(KD='3.0', KI='40.0', LOAD='0.5'), None),
    'heavy_all': (dict(KD='3.0', KI='10.0', GRAVITY='True', LOAD='0.5'), None),
    'moving_pd': (dict(KD='3.0'), moving),
    'moving_gravity': (dict(KD='3.0', GRAVITY='True'), moving),
    'moving_d': (dict(KD='3.0', GRAVITY='True'), moving_d),
}
for name in sys.argv[1:] or RUNS:
    values, prepare = RUNS[name]
    with Run(EXERCISE, values, prepare=prepare) as run:
        run.wait('Mean error.*', 90)
        print(f'{name:14s}', next((l for l in run.output().splitlines() if 'Mean error' in l), 'no report'), flush=True)
