import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

fr = []
for k in range(62):
    c = Cv(1240, 520)
    c.rrect(1, 1, 1238, 518, 18, fill=LT)
    a = c.arr()
    for i, b in enumerate((16, 32)):
        im = cv2.imread(f'{ROOT}/D3/rec_{b}/{k:03d}.jpg')[302:775, 540:1310, ::-1]
        a[84 : 84 + 372, 12 + i * 612 : 12 + i * 612 + 606] = cv2.resize(im, (606, 372), interpolation=cv2.INTER_AREA)
    c = from_arr(a)
    t = max(0, (k * 6 - 30) * 0.02)
    for i, (b, x, col) in enumerate(((16, 'after 60 seconds: 0 of 12 candles', ACT), (32, 'after 6.9 seconds: 12 of 12 candles', SENSE))):
        c.text(24 + i * 612, 56, f'{b} bins per axis', 36, col, True)
        c.text(24 + i * 612, 498, x, 32, INK, True)
    c.text(1216, 56, f'{t:.1f} s', 34, GRY, True, 'r')
    fr.append(c.arr())

# FIGURE D3_part1_slide40_simulation_cake.gif
#        D3, part 1, slide 40 "This week in simulation: the birthday cake" | Exercise and summary | book: Figure 30.14 (page 465)
write_gif(fr, GIF + 'D3_part1_slide40_simulation_cake.gif', 8, 200, hold_last=10)
