import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import cv2, numpy as np, glob
from gif import write_gif

G = ROOT + '/animations/'


def go(d, out, W0, H0, step, bg, fps, first, sel=None, crop=None):
    f = sorted(glob.glob(f'{ROOT}/E1/{d}/*.jpg'))[::step]
    f = f[:sel] if sel else f
    fr = []
    for p in f:
        a = cv2.imread(p)[..., ::-1].astype(int)
        b = a[: H0 + 6, : W0 + 6]
        hsv = (b[..., 1] - b[..., 0] > 45) & (b[..., 2] - b[..., 0] > 45) & (b[..., 1] > 175)
        m = np.zeros(hsv.shape, bool)
        m[:5] = m[:, :5] = True
        m[H0 - 7 : H0 + 6] = True
        m[:, W0 - 7 : W0 + 6] = True
        m[:24, W0 - 26 :] = True
        m[H0 - 26 :, W0 - 26 :] = True
        k = cv2.dilate((hsv & m).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        k &= m
        ins = k.copy()
        ins[H0:] = False
        ins[:, W0:] = False
        b[ins] = bg
        out_ = k & ~ins
        if out_.any():
            b[out_] = a[H0 + 9, W0 + 9] if d != 'rec1' else a[min(H0 + 9, 779), 60]
        a = a.astype(np.uint8)
        fr.append(
            cv2.resize(
                a[crop[1] : crop[3], crop[0] : crop[2]] if crop else a,
                (1240, int(1240 * ((crop[3] - crop[1]) / (crop[2] - crop[0]) if crop else 781 / 1600))),
                interpolation=cv2.INTER_AREA,
            )
        )
    fr = fr[first:] + fr[:first]
    write_gif(fr, G + out, fps, 200, hold_first=6)
    cv2.imwrite('/tmp/robotics/E1/' + out[:-4] + '.jpg', fr[0][..., ::-1])


# FIGURE E1_part1_slide45_simulation_sim1.gif
#        E1, part 1, slide 45 "This week: a flock with a bad radio" | This week in simulation
# only the first 13 seconds: the slide asks for a guess, so the recording must not show who arrives
go('rec1', 'E1_part1_slide45_simulation_sim1.gif', 448, 236, 1, (230, 237, 221), 9, 26, 27)

# FIGURE E1_part2_slide33_simulation_sim2.gif
#        E1, part 2, slide 33 "This week: a small warehouse" | This week in simulation
go('rec2', 'E1_part2_slide33_simulation_sim2.gif', 318, 398, 1, (241, 244, 246), 9, 110)
