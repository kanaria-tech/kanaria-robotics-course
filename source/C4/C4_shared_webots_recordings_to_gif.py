"""Webots recordings of the two exercises to animations (written again on 26 December 2026: the first version was a command with arguments)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import glob

do = do_(sys.argv[1:])


def film(folder, out, width, fps, hold, box):
    """all pictures of a folder, cut to box = (x0, y0, x1, y1), made smaller; the last picture stays for `hold` frames"""
    x0, y0, x1, y1 = box
    fr = []
    for p in sorted(glob.glob(folder + '/*.jpg')):
        a = cv2.imread(p)[y0:y1, x0:x1, ::-1]
        fr.append(cv2.resize(a, (width, int(a.shape[0] * width / a.shape[1]) // 2 * 2), interpolation=cv2.INTER_AREA))
    write_gif(fr, GIF + out, fps, 128, dither='none', hold_last=hold)


# FIGURE C4_part1_slide46_simulation_ex1.gif
#        C4, part 1, slide 46 "This week in simulation: the museum at night" | Exercise and wrap-up | book: Figure 20.17 (page 313)
#        only this one: python3 C4/C4_shared_webots_recordings_to_gif.py ex1
if do('ex1'):
    film('C4/rec1b', 'C4_part1_slide46_simulation_ex1.gif', 1240, 9, 18, (0, 0, 1600, 781))

# FIGURE C4_part2_slide49_simulation_ex2.gif
#        C4, part 2 | Exercise and wrap-up
#        only this one: python3 C4/C4_shared_webots_recordings_to_gif.py ex2
if do('ex2'):
    film('C4/rec2', 'C4_part2_slide49_simulation_ex2.gif', 1240, 9, 18, (0, 0, 1600, 684))
