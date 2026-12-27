"""Runs all experiments of the exercise C5_2_clean_the_room and writes what the program prints to C5/C5_part2_webots_results.txt.
The slides "What we measured" and the table of the chapter take their numbers from there.

    python3 C5/C5_part2_webots_experiments.py             the program of the exercise without Webots: a few seconds
    python3 C5/C5_part2_webots_experiments.py webots      the same in a hidden Webots, one run after the other; only compares
"""
import sys

from C5_shared_exercise_without_webots import series

N = {'PLAN': '"nearest"', 'DIRECTION': '0'}
E = {**N, 'POSITION_ERROR': '0.04'}
SETTINGS = [
    {}, {'SECONDS': '1200'},
    {'PLAN': '"lanes"'}, {'PLAN': '"lanes"', 'DIRECTION': '0'},
    N, {**N, 'EDGES': 'True'}, {**N, 'SPACING': '0.35'},
    E, {**E, 'SPACING': '0.26'}, {**E, 'SPACING': '0.26', 'LUCK': '3'}, {**E, 'SPACING': '0.22'},
    {'PLAN': '"nearest"'}, {**E, 'SPACING': '0.26', 'EDGES': 'True'},         # not in the panel's list
]
series('C5_2_clean_the_room/controllers/clean/clean.py', SETTINGS, r'Clean: .*cm2\.', 'C5_part2_webots_results.txt', 'webots' in sys.argv)
