import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2, glob, numpy as np, sys
from gif import write_gif
from canvas2d import *

o = []
for k, p in enumerate(sorted(glob.glob((ROOT + '/D2/rec3/*.jpg')))[:41]):
    a = cv2.imread(p)[..., ::-1]
    d = a[1:271, 1:481].copy()
    m = d[..., 2].astype(int) - d[..., 0] > 70
    d[m] = (241, 244, 246)
    v = cv2.resize(a[62:781, 482:1600], (860, 553), interpolation=cv2.INTER_AREA)
    t = k * 0.14
    c = np.full((553, 1240, 3), 255, np.uint8)
    c[:, 380:] = v
    c[:207, :368] = cv2.resize(d, (368, 207), interpolation=cv2.INTER_AREA)
    c = from_arr(c)
    c.rrect(0, 0, 50, 24, 0, fill=LT)
    c.rrect(1, 219, 366, 333, 14, fill=LT)
    c.text(24, 272, 'The copy drives', 36, INK, True)
    c.text(24, 318, 'one exam, without help', 28, GRY)
    c.text(24, 400, f'{t:.1f} s', 60, INK, True)
    if 2.0 <= t < 2.7 or 5.0 <= t < 5.6:
        c.text(24, 462, 'somebody turns', 32, THINK, True)
        c.text(24, 500, 'the car', 32, THINK, True)
    if k >= 40:
        c.text(24, 462, 'off the road', 36, ACT, True)
    o.append(c.arr())
cv2.imwrite('/tmp/robotics/D2/r.jpg', np.vstack([np.hstack([o[2], o[16]]), np.hstack([o[37], o[-1]])])[::2, ::2, ::-1])

# FIGURE D2_part2_simulation_copy.gif
#        D2, part 2 "A perfect copy still fails" and "This week: stay on the road" | Opening and exercise
write_gif(o, GIF + 'D2_part2_simulation_copy.gif', 7, 128, dither='none', hold_last=12)
