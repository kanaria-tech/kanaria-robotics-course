import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import glob

fr = []
for p in sorted(glob.glob((ROOT + '/C3/rec2/*.jpg'))):
    a = cv2.imread(p)[..., ::-1]
    b = a[3:437, 3:637].copy()
    b[:27, :300] = (241, 244, 246)
    q = b.astype(int)
    mk = (
        ((q[..., 0] - q[..., 1] > 60) & (q[..., 2] - q[..., 1] > 60) & (np.abs(q[..., 0] - q[..., 2]) < 70))
        | ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] - q[..., 0] > 45) & (q[..., 2] > 200))
    ).astype(np.uint8)
    mk[25:-14, 14:-25] = 0
    b = cv2.inpaint(np.ascontiguousarray(b), cv2.dilate(mk, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA)
    o = np.full((560, 1240, 3), (241, 244, 246), np.uint8)
    L = cv2.resize(b, (806, 552), interpolation=cv2.INTER_CUBIC)
    o[4:556, 4:810] = L
    v = cv2.resize(a[60:781, 640:1600], (410, 308), interpolation=cv2.INTER_AREA)
    o[4:312, 826:1236] = v
    c = from_arr(o)
    c.text(1031, 356, 'the robot in Webots', 29, GRY, al='c')
    [
        c.text(840, y, t_, 29, col, True)
        for y, t_, col in ((424, 'teal: the truth', SENSE), (464, 'orange: the estimate', ACT), (504, 'violet: 95% sure', THINK))
    ]
    fr.append(c.arr())

# FIGURE C3_part2_slide50_simulation_ex2.gif
#        C3, part 2, This week in simulation
write_gif(fr, GIF + 'C3_part2_slide50_simulation_ex2.gif', 11, 128, dither='none', hold_last=14)
cv2.imwrite('/tmp/robotics/C3/v1.jpg', fr[-1][..., ::-1])
