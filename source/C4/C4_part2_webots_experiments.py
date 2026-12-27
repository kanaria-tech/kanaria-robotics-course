"""Runs the exercise C4_2_long_corridor in a hidden Webots with the settings of the README, and prints the results (C4_part2_webots_results.txt).

    python3 C4/C4_part2_webots_experiments.py          all settings
    python3 C4/C4_part2_webots_experiments.py 4 5      only those whose name begins with 4 or 5
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path.insert(0, ROOT + '/tools')
from run_exercise import Run

BEFORE = {'GUESS': '"same as before"'}
PILLARS = {**BEFORE, 'PILLARS': 'True'}
MAP = {**PILLARS, 'REFERENCE': '"map"'}
SETTINGS = {
    '1 as delivered': {},
    '2 same as before': BEFORE,
    '3 pillars': PILLARS,
    '3 pillars, GUESS none': {'PILLARS': 'True'},
    '4 map': MAP,
    '4 map, MAX_DIST 0.05': {**MAP, 'MAX_DIST': '0.05'},
    '4 map, MAX_DIST 3.0': {**MAP, 'MAX_DIST': '3.0'},
    '4 map, ROUNDS 2': {**MAP, 'ROUNDS': '2'},
    '4 map, no pillars': {**BEFORE, 'REFERENCE': '"map"'},
    '5 every fourth scan': {**MAP, 'EVERY': '4'},
    '6 wheels and laser': {'GUESS': '"wheels"'},
    '6 wheels alone': {'GUESS': '"wheels"', 'ROUNDS': '0'},
}

if __name__ == '__main__':
    for name, values in SETTINGS.items():
        if len(sys.argv) < 2 or name.startswith(tuple(sys.argv[1:])):
            with Run('C4_2_long_corridor', values) as run:
                run.wait('Saved:|Traceback', 200)
                print('##', name, *[line for line in run.output().splitlines() if line.startswith('  ')], sep='\n', flush=True)
