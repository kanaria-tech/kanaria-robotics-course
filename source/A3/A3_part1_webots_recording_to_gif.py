import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import glob
from gif import write_gif

f = sorted(glob.glob((ROOT + '/A3/rec1/*.jpg')))
fr = []
for p in f:
    a = cv2.imread(p)[..., ::-1].copy()
    q = a[:206, :806].astype(int)
    mk = ((q[..., 0] - q[..., 1] > 70) & (q[..., 2] - q[..., 1] > 70) & (np.abs(q[..., 0] - q[..., 2]) < 60)) | (
        (q[..., 1] - q[..., 0] > 45) & (q[..., 2] - q[..., 0] > 45) & (q[..., 2] > 200)
    )
    yy, xx = np.mgrid[0:206, 0:806]
    pk = ((q[..., 0] - q[..., 1] > 70) & (q[..., 2] - q[..., 1] > 70) & (np.abs(q[..., 0] - q[..., 2]) < 60)) & (xx < 176) & (yy < 140)
    cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 770) | (yy < 8) | (yy > 192) | (xx < 5))
    mk = pk | cy
    mk = cv2.dilate(mk.astype(np.uint8), np.ones((3, 3))) > 0
    a[:206, :806][mk] = (241, 244, 246)
    s = a[246:736]
    m = a[3:200, 3:798]
    m = cv2.resize(m, (1000, 248), interpolation=cv2.INTER_AREA)
    m = m.copy()
    mg = np.abs(m.astype(int) - np.array([225, 36, 227])).sum(-1) < 60
    s = cv2.resize(s, (1000, 306), interpolation=cv2.INTER_AREA)
    o = np.full((566, 1000, 3), 255, np.uint8)
    o[:306] = s
    o[318:] = m
    fr.append(o)

# FIGURE A3_part1_slide47_simulation_ex1.gif
#        A3, part 1, "This week in simulation: who sees the glass?" | Exercise and wrap-up
write_gif([np.ascontiguousarray(a) for a in [fr[-1]] * 14 + fr], GIF + 'A3_part1_slide47_simulation_ex1.gif', 14, 160)
cv2.imwrite('/tmp/robotics/A3/h1.jpg', np.vstack([fr[-1], fr[60]])[..., ::-1])
