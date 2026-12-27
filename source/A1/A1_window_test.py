"""Go deeper A1.G4: is a view that is as wide as the robot enough to turn late? Runs a hidden copy of the exercise.

python3 A1/A1_window_test.py
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/tools']
from run_exercise import Run

NARROW = 'ahead = min(scan[160:200])'
WIDE = '''ahead = 3.5                               # as far as the scanner can see
    for i in range(90, 270):                  # everything in front
        a = math.radians(179.5 - i)           # the middle of the view lies between 179 and 180; positive is to the left
        if abs(scan[i] * math.sin(a)) < SIDE:   # is it in the way?
            ahead = min(ahead, scan[i] * math.cos(a))'''


def with_window(side):
    def change(folder):
        p = folder / 'controllers/first_loop/first_loop.py'
        t = p.read_text(encoding='utf-8')
        assert t.count(NARROW) == 1
        p.write_text('import math\nSIDE = ' + str(side) + '\n' + t.replace(NARROW, WIDE), encoding='utf-8')

    return change


for stop_at in ('0.5', '0.3', '0.2', '0.15'):
    for name, prepare in (('40 degrees', None), ('12 cm to each side', with_window(0.12))):
        with Run('A1_first_loop', {'STOP_AT': stop_at}, prepare=prepare) as run:
            run.wait('Drove', 90)
            print(f'--- STOP_AT = {stop_at}, window {name}\n' + '\n'.join(run.output().splitlines()[-1:]), flush=True)
