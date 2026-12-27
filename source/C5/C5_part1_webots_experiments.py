"""Runs all experiments of the exercise C5_1_through_the_labyrinth and writes what the program prints to C5/C5_part1_webots_results.txt.
The slides "What we measured" and the table of the chapter take their numbers from there.

    python3 C5/C5_part1_webots_experiments.py             the program of the exercise without Webots: a few seconds
    python3 C5/C5_part1_webots_experiments.py webots      the same in a hidden Webots, one run after the other; only compares
"""
import sys

from C5_shared_exercise_without_webots import series

M, O = {'MARGIN': '0.20'}, {'MARGIN': '0.20', 'HEURISTIC': '"octile"'}
SETTINGS = (
    [{}] + [{'MARGIN': m} for m in ('0.10', '0.15', '0.20', '0.25', '0.30', '0.70')]
    + [{**M, 'HEURISTIC': f'"{h}"'} for h in ('euclid', 'octile', 'manhattan')]
    + [{**O, 'WEIGHT': w} for w in ('1.5', '2.0', '5.0')]
    + [{**O, 'FEAR': f} for f in ('2.0', '5.0', '20.0')]
    + [{**O, 'SURPRISE': 'True'}]
    + [{**M, 'DIAGONAL': 'False', 'HEURISTIC': f'"{h}"'} for h in ('none', 'octile', 'manhattan')]     # not in the panel's list
)
series('C5_1_through_the_labyrinth/controllers/way/way.py', SETTINGS, r'.*Cells looked at: .*', 'C5_part1_webots_results.txt', 'webots' in sys.argv)
