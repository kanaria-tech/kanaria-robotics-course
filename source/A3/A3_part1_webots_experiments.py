"""The experiments of the exercise A3_1_blind_spots, measured. Webots runs hidden, with a copy of the exercise: tools/run_exercise.py.

    python3 A3/A3_part1_webots_experiments.py              all experiments
    python3 A3/A3_part1_webots_experiments.py laser fast   only these"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/tools', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from run_exercise import Run

OR = '"laser or ultrasonic"'
V = {  # name: constants
    'laser': {},
    'ultra': {'RULE': '"ultrasonic"'},
    'cam': {'RULE': '"camera"'},
    'both': {'RULE': OR},
    'and': {'RULE': '"laser and ultrasonic"'},
    'all3': {'RULE': '"laser or ultrasonic or camera"'},
    'b30': {'RULE': '"ultrasonic"', 'BOARD_ANGLE': '30'},
    'b33': {'RULE': '"ultrasonic"', 'BOARD_ANGLE': '33'},
    'b34': {'RULE': '"ultrasonic"', 'BOARD_ANGLE': '34'},
    'b35': {'RULE': '"ultrasonic"', 'BOARD_ANGLE': '35'},
    'fast': {'SPEED': '2.0'},
    'fast3': {'SPEED': '3.0'},
    'dark': {'RULE': '"camera"', 'DARK': 'True'},
    'dark_laser': {'DARK': 'True'},
    'dark_ultra': {'RULE': '"ultrasonic"', 'DARK': 'True'},
    'two_of_three': {'RULE': '"my own rule"'},
    # is it luck that the laser loses the pole at 2 m/s? The same run with the pole at ten other places
    **{f'pole{3 * k}': {'SPEED': '2.0'} for k in range(1, 11)},
}


def prepare(name):
    def change(folder):
        file, old, new = None, None, None
        if name == 'two_of_three':
            file, old, new = 'controllers/survey/survey.py', '"my own rule": False,', '"my own rule": (laser < NEAR) + (ultrasonic < NEAR) + camera >= 2,'
        if name.startswith('pole'):
            file, old, new = 'worlds/blind_spots.wbt', 'translation 3.7 1.0 0.25', f'translation {3.7 + int(name[4:]) / 1000:.3f} 1.0 0.25'
        if file:
            s = (folder / file).read_text(encoding='utf-8')
            assert s.count(old) == 1, (file, old)
            (folder / file).write_text(s.replace(old, new), encoding='utf-8')

    return change


for n in sys.argv[1:] or V:
    with Run('A3_1_blind_spots', V[n], prepare=prepare(n)) as run:
        run.wait(r'\d of 7', 120)
        o = run.output()
    print('##', n, '|', V[n])
    print(o[max(0, o.find('object   ')):][:900], flush=True)
