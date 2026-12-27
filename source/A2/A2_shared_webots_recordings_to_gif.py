"""Webots recordings of the two exercises to animations. Written again on 26 December 2026, the first commands were not saved: lift is the same as on the slide, draw is a close copy.

rec: runs both exercises in Webots without a screen (Linux), pictures go to A2/rec1 (drawing arm) and A2/rec2 (lifting arm)
draw, lift: make the animations from these pictures"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import glob, subprocess
from webots_viewpoint import vp

if 'rec' in sys.argv[1:]:  # not made without asking for it, because it needs Webots
    camera = vp(np.array([-0.46, -0.235, 0.52]), (0.153, 0.004, 0), 0.675)
    wb = [sys.executable, 'lib/wb.py', 'rec']
    subprocess.run(wb + ['webots_exercises/A2_1_drawing_arm/worlds/drawing_arm.wbt', 'A2/rec1', '--frames', '104', '--every', '14', '--vp', camera], check=True)
    subprocess.run(wb + ['webots_exercises/A2_2_lifting_arm/worlds/lifting_arm.wbt', 'A2/rec2', '--frames', '122', '--every', '25'], check=True)


def film(folder, out, width, fps, hold, colours, first=0, box=None):
    fr = []
    for p in sorted(glob.glob(folder + '/*.jpg'))[first:]:
        a = cv2.imread(p)[..., ::-1]
        if box:
            a = a[box[1] : box[3], box[0] : box[2]]
        fr.append(cv2.resize(a, (width, round(a.shape[0] * width / a.shape[1])), interpolation=cv2.INTER_AREA))
    write_gif(fr, GIF + out, fps, colours, dither='none', hold_last=hold)


do = do_([a for a in sys.argv[1:] if a != 'rec'] or (['none'] if 'rec' in sys.argv else []))

# FIGURE A2_part1_slide50_simulation_draw.gif
#        A2, part 1, slide 60 "This week in simulation: teach an arm to draw" | topic Exercise and wrap-up
#        only this one: python3 A2/A2_shared_webots_recordings_to_gif.py draw
if do('draw'):
    film('A2/rec1', 'A2_part1_slide50_simulation_draw.gif', 1140, 14, 24, 128, 9, (50, 0, 1550, 781))

# FIGURE A2_part2_slide47_simulation_lift.gif
#        A2, part 2, slide 47 "This week in simulation: hold an arm against gravity" | Exercise and wrap-up
#        only this one: python3 A2/A2_shared_webots_recordings_to_gif.py lift
if do('lift'):
    film('A2/rec2', 'A2_part2_slide47_simulation_lift.gif', 1200, 20, 30, 160)
