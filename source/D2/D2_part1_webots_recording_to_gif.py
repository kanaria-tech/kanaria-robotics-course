import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import cv2, glob, numpy as np, sys
from gif import write_gif
from canvas2d import *

fr = []
for p in sorted(glob.glob((ROOT + '/D2/rec1/*.jpg')))[1:]:
    a = cv2.imread(p)[..., ::-1]
    d = a[3:299, 3:638].copy()
    d = np.where((np.abs(d.astype(int) - [0, 255, 255]).sum(-1) < 230)[..., None], np.uint8([241, 244, 246]), d).astype(np.uint8)
    d[:22, 331:] = (241, 244, 246)
    d[:20, -18:] = (241, 244, 246)
    v = a[:781, 760:1440]
    v = cv2.resize(v, (560, 643), interpolation=cv2.INTER_AREA)
    D = cv2.resize(d, (664, 310), interpolation=cv2.INTER_AREA)
    o = np.full((643, 1240, 3), 255, np.uint8)
    o[:, :560] = v
    o[0:310, 576:] = D
    o[326:] = o[326:]
    fr.append((o, d))
o = []
for k, (x, d) in enumerate(fr):
    c = from_arr(x)
    c.rrect(576, 326, 664, 317, 18, fill=LT)
    c.text(606, 382, f'{(k+1)*22*.002:.2f} s', 54, INK, True)
    c.text(606, 440, 'black square: the arm at this moment', 29, INK)
    c.text(606, 480, 'framed squares: where it has been', 29, INK)
    c.text(606, 540, 'orange, violet: turn to one side, to the other', 29, INK)
    c.text(606, 580, 'grey: let go      white: never been there', 29, INK)
    c.text(938, 28, 'Time at the top in the exams', 22, INK)
    o.append(c.arr())

# FIGURE D2_part1_exercise.gif
#        D2, part 1 "This week in simulation: too weak" | Exercise and wrap-up
write_gif([o[-1]] * 14 + o[:80], GIF + 'D2_part1_exercise.gif', 14, 96, dither='none')
cv2.imwrite('/tmp/robotics/D2/r.jpg', o[25][..., ::-1])
