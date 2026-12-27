import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from C1_shared_drawing_helpers import *
import glob

do = do_(sys.argv[1:])


def clean(a, w=862, h=232):
    """remove the cyan frame that Webots draws around the display overlay"""
    a = a.copy()
    q = a[: h + 4, : w + 4].astype(int)
    yy, xx = np.mgrid[0 : h + 4, 0 : w + 4]
    cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > w - 20) | (yy < 6) | (yy > h - 16) | (xx < 4))
    a[: h + 4, : w + 4][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
    return a


# FIGURE C1_part1_slide28_topic2_urdf.png
#        C1, part 1, slide 28 "The robot describes itself in a file" | topic C1.2 Frames, robot description, RViz
#        only this one: python3 C1/C1_shared_pictures_and_recordings.py urdf
if do('urdf'):
    W, H = 1240, 468
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    K = 1420
    X = lambda x: 470 + K * x
    Z = lambda z: 392 - K * z
    c.line([(60, Z(0)), (1180, Z(0))], LINE, 5)
    c.rrect(X(-0.17), Z(0.14), K * 0.34, K * 0.10, 10, fill=ACT)
    c.circ(X(0), Z(0.05), K * 0.05, fill=INK)
    c.circ(X(0), Z(0.05), 14, fill=PLAN if 'PLAN' in globals() else (0.95, 0.66, 0.23))
    c.rrect(X(0.10) - K * 0.045, Z(0.195), K * 0.09, K * 0.05, 8, fill=SENSE)
    c.line([(X(0), Z(0.24)), (X(0), Z(0))], INK, 3, 0.6, [10, 8])
    c.line([(X(0.10), Z(0.24)), (X(0.10), Z(0.17))], INK, 3, 0.6, [10, 8])
    y = Z(0.225)
    c.arrow(X(0), y, X(0.10), y, INK, 5, 16)
    c.text(X(0.05), y - 14, '0.10', 32, INK, True, 'c')
    c.circ(X(0), Z(0), 13, fill=WHITE, stroke=ACT, w=5)
    c.circ(X(0.10), Z(0.17), 11, fill=WHITE, stroke=INK, w=4)
    x = X(0.205)
    c.line([(X(0.10), Z(0.17)), (x + 22, Z(0.17))], INK, 3, 0.6, [10, 8])
    c.arrow(x, Z(0), x, Z(0.17), INK, 5, 16)
    c.text(x + 20, Z(0.085) + 10, '0.17', 32, INK, True)
    c.text(X(-0.17) - 6, Z(0) + 44, 'base_link: on the ground, in the middle', 30, ACT, True)
    c.text(900, Z(0.17) + 10, 'laser_link', 34, SENSE, True)
    c.text(900, Z(0.17) + 48, 'x 0.10   y 0   z 0.17', 28, INK)
    c.text(900, Z(0) - 12, 'metres, x forwards, z up', 28, GRY)
    a = c.arr()
    cv2.imwrite(AS + 'C1_part1_slide28_topic2_urdf.png', a[..., ::-1])

# FIGURE C1_part1_slide41_simulation_ex1.gif
#        C1, part 1, slide 41 "This week in simulation: the mail robot" | Simulation, summary, questions | book: Figure 14.12 (page 220)
#        only this one: python3 C1/C1_shared_pictures_and_recordings.py ex1
if do('ex1'):  # first: python3 C1/C1_shared_webots_recording.py ex1
    fr = []
    for p in sorted(glob.glob('/tmp/robotics/recordings/C1_rec1/*.jpg')):
        a = clean(cv2.imread(p)[..., ::-1], 602, 167)
        fr.append(cv2.resize(a, (1200, 682), interpolation=cv2.INTER_CUBIC))
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 16 + fr], GIF + 'C1_part1_slide41_simulation_ex1.gif', 12, 150)

# FIGURE C1_part2_slide43_simulation_ex2.gif
#        C1, part 2, slide 43 "This week in simulation: the bad radio" | Simulation, summary, questions | book: Figure 15.10 (page 235)
#        only this one: python3 C1/C1_shared_pictures_and_recordings.py ex2
if do('ex2'):  # first: python3 C1/C1_shared_webots_recording.py ex2
    fr = []
    for p in sorted(glob.glob('/tmp/robotics/recordings/C1_rec2/*.jpg')):
        a = clean(cv2.imread(p)[..., ::-1])
        o = np.full((700, 1200, 3), 255, np.uint8)
        m = cv2.resize(a[2:228, 4:856], (1200, 318), interpolation=cv2.INTER_AREA)
        s = cv2.resize(a[238:602], (1200, 375), interpolation=cv2.INTER_CUBIC)
        o[:318] = m
        o[325:] = s
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 14 + fr], GIF + 'C1_part2_slide43_simulation_ex2.gif', 10, 150)

# FIGURE C1_part1_slide43_simulation_map_ok.png
#        C1, part 1, slide 43 "Same drive, same laser, two maps" | Simulation, summary, questions | book: Figure 14.13 (page 221)
# FIGURE C1_part1_slide43_simulation_map_bad.png
#        C1, part 1, slide 43 "Same drive, same laser, two maps" | Simulation, summary, questions | book: Figure 14.13 (page 221)
#        only this one: python3 C1/C1_shared_pictures_and_recordings.py maps
if do('maps'):  # first: python3 C1/C1_shared_webots_recording.py maps
    for n in ('ok', 'bad'):
        a = cv2.imread(f'{ROOT}/C1/webots_pictures/map_{n}.png')[:, 1240:1730]
        cv2.imwrite(AS + full_name(f'c1_map_{n}.png'), cv2.resize(a, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
