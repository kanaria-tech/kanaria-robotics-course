import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import glob


def load(d, w=1040, crop=None):
    o = []
    for f in sorted(glob.glob(f'{ROOT}/D4/{d}/*.jpg')):
        a = cv2.imread(f)[..., ::-1]
        a = a if crop is None else a[crop[1] : crop[3], crop[0] : crop[2]]
        o.append(cv2.resize(a, (w, int(w * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA))
    return o


do = do_(sys.argv[1:])

# FIGURE D4_part1_slide37_simulation_ex1.gif
#        D4, part 1, slide 37 "This week in simulation: a small brain" | Exercise and wrap-up
# FIGURE D4_part1_slide38_simulation_ex1b.gif
#        D4, part 1, slide 38 "What happened in our runs" | Exercise and wrap-up | book: Figure 32.14 (page 497)
#        only this one: python3 D4/D4_shared_webots_recordings_to_gif.py 1
if do('1'):
    F = load('rec1', 1040)
    print(len(F), F[0].shape)
    F = F[40:]
    F = F[::1]
    write_gif(F, GIF + 'D4_part1_slide37_simulation_ex1.gif', 14, 96, dither='none', hold_last=14)
    F = load('rec1b', 1040)
    F = F[44:88]
    write_gif(F, GIF + 'D4_part1_slide38_simulation_ex1b.gif', 10, 96, dither='none', hold_last=16)

# FIGURE D4_part2_slide42_simulation_ex2.gif
#        D4, part 2, slide 42 "This week in simulation: read the sign" | Exercise and wrap-up | book: Figure 33.14 (page 512)
#        only this one: python3 D4/D4_shared_webots_recordings_to_gif.py 2
if do('2'):
    F = load('rec2', 1040)
    print(len(F), F[0].shape)
    write_gif(F[8:128], GIF + 'D4_part2_slide42_simulation_ex2.gif', 13, 96, dither='none')
