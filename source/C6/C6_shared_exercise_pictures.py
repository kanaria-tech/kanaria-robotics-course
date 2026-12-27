"""Pictures of the control panels of the two exercises of C6. A COPY of the exercise runs in a hidden Webots, the page in a Chrome
without a window (functions of C5/C5_shared_exercise_pictures.py).

    .venv/bin/python C6/C6_shared_exercise_pictures.py panel1       pictures/C6_part1_exercise_panel_first.png and _run.png
    .venv/bin/python C6/C6_shared_exercise_pictures.py panel2       pictures/C6_part2_exercise_panel_first.png and _run.png
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/C5']
from C5_shared_exercise_pictures import panel  # noqa: E402

if __name__ == '__main__':
    for what in sys.argv[1:]:
        if what == 'panel1':
            panel('C6_1_room_service', 2, 1, 0, 'C6_part1_exercise_panel', 300)
        if what == 'panel2':
            # values that are in none of the seven experiments: the pictures stand right after the first guess
            panel('C6_2_tea_time', 0, 0, 0, 'C6_part2_exercise_panel', 300, values={'GOAL': '["milk at table", "hand empty"]'})
