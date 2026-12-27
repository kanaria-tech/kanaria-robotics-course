"""Figures of the book chapter A0: still pictures of the slides, and the last frame of each animation.

.venv/bin/python A0/A0_book_figures.py        writes to ../book/fig/A0/
The opening picture of the chapter (hero.jpg) is made by A0_title_picture.py.
"""

import os

from PIL import Image, ImageSequence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/../book/fig/A0/'
os.makedirs(OUT, exist_ok=True)

# the last frame of an animation
for name in (
    'topic1_walk topic1_length topic1_from_here_to_there topic2_once_around topic2_two_links topic2_radian '
    'topic3_machine topic3_many_jobs topic3_two_papers topic3_order topic3_no_way_back '
    'topic4_slope topic4_smaller_step topic4_adding_up topic5_mean_median topic5_bell topic5_sixteen '
    'topic6_three_steps topic6_loop_runs G3_again_and_again'
).split():
    fr = [f.convert('RGB') for f in ImageSequence.Iterator(Image.open(f'{ROOT}/animations/A0_{name}.gif'))]
    fr[-1].quantize(128, dither=0).save(f'{OUT}{name}.png', optimize=True)

for name in (
    'topic1_two_walks topic2_shadows topic2_usual_mistake topic2_back_to_the_angle topic2_one_degree topic3_table_of_a_turn topic4_straight_line topic4_three_curves '
    'topic4_same_factor topic4_scale_in_tens topic5_two_errors topic5_distances topic5_multiply topic5_right_angle topic6_backwards topic6_four_tries topic6_stuck '
    'G1_two_axes G1_area G2_shortest G4_gradient G5_ellipse G6_line G7_cloud G8_step G9_rounds G10_powers exercise_panel_predict exercise_panel_paper'
).split():
    Image.open(f'{ROOT}/pictures/A0_{name}.png').convert('RGB').quantize(160, dither=0).save(f'{OUT}{name}.png', optimize=True)
print(len(os.listdir(OUT)), 'files in book/fig/A0')
