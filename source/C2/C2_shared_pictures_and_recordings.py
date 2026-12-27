import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from room import *
import glob
from gif import write_gif

do = do_(sys.argv[1:])
from matplotlib import colormaps

TUR = (colormaps['turbo'](np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)


def wr(n, a):
    cv2.imwrite(AS + n, a[..., ::-1], [1, 93])


# FIGURE C2_part1_slide24_topic4_b1.jpg
#        C2, part 1, slide 24 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
# FIGURE C2_part1_slide24_topic4_b2.jpg
#        C2, part 1, slide 24 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
# FIGURE C2_part1_slide24_topic4_b3.jpg
#        C2, part 1, slide 24 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
# FIGURE C2_part1_slide24_topic4_b4.jpg
#        C2, part 1, slide 24 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
# FIGURE C2_part1_slide24_topic4_b5.jpg
#        C2, part 1, slide 24 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
# FIGURE C2_part1_slide24_topic4_b6.jpg
#        C2, part 1, slides 24, 28 "Six steps from a box to a robot" | topic C2.4 Building a world and a robot
#        only this one: python3 C2/C2_shared_pictures_and_recordings.py build
if do('build'):
    for n in range(1, 7):
        a = cv2.imread(f'{ROOT}/C2/webots_pictures/b{n}.png')[..., ::-1]
        h, w = a.shape[:2]
        a = a[60:760, 240:1360] if n < 6 else a[40:740, 320:1440]
        wr(full_name(f'c2_b{n}.jpg'), cv2.resize(a, (800, 500), interpolation=cv2.INTER_AREA))

# FIGURE C2_part1_slide14_topic1_depth_ideal.jpg
#        C2, part 1, slide 14 "Simulated sensors are too good" | topic C2.1 Inside a simulator | book: Figure 16.8 (page 243)
# FIGURE C2_part1_slide14_topic1_depth_real.jpg
#        C2, part 1, slide 14 "Simulated sensors are too good" | topic C2.1 Inside a simulator | book: Figure 16.8 (page 243)
# FIGURE C2_notonslide_cam.jpg
#        not on a slide
#        only this one: python3 C2/C2_shared_pictures_and_recordings.py sens
if do('sens'):
    W, H = 900, 520
    eye = np.array([0, 0, 0.42])
    tgt = np.array([1.0, 0.02, 0.42])
    R = Room(W, H, 50, glass=False).look(eye, tgt)
    z = cv2.resize(R.depth(), (W, H), interpolation=cv2.INTER_NEAREST)
    t = np.clip((z - 0.4) / 4.9, 0, 1)
    wr('C2_part1_slide14_topic1_depth_ideal.jpg', TUR[(255 - (t * 225 + 15)).astype(int)])
    r = np.random.default_rng(1)
    f = H / 2 / math.tan(math.radians(25))
    hole = np.zeros_like(z, bool)
    for x in range(1, 40):
        hole |= (np.roll(z, -0, 1) - np.roll(z, -x, 1) > 0.25) & (x < (0.05 * f) * (1 / np.roll(z, -x, 1) - 1 / z))
    hole |= z > 4.6
    hole |= r.random(z.shape) < 0.004
    hole = cv2.dilate(hole.astype(np.uint8), np.ones((3, 3))) > 0
    zn = z * (1 + 0.030 * z * cv2.GaussianBlur(r.normal(size=z.shape), (0, 0), 2.2) * 3)
    zn = np.round(zn * 18 / (1 + zn * 0.25)) / 18 * (1 + zn * 0.25)
    t = np.clip((zn - 0.4) / 4.9, 0, 1)
    a = TUR[(255 - (t * 225 + 15)).astype(int)]
    a[hole] = (25, 32, 40)
    wr('C2_part1_slide14_topic1_depth_real.jpg', a)
    wr('C2_notonslide_cam.jpg', Room(W, H, 50).look(eye, tgt).rgb())

# FIGURE C2_part1_slide34_simulation_ex1.gif
#        C2, part 1, slide 34 "This week in simulation: beat Webots" | Exercise and wrap-up | book: Figure 16.12 (page 250)
#        only this one: python3 C2/C2_shared_pictures_and_recordings.py ex
if do('ex'):
    fr = []
    for p in sorted(glob.glob((ROOT + '/C2/rec1/*.jpg'))):
        a = cv2.imread(p)[..., ::-1].copy()
        q = a[:242, :872].astype(int)
        yy, xx = np.mgrid[0:242, 0:872]
        cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 842) | (yy < 6) | (yy > 210) | (xx < 4))
        a[:242, :872][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
        s = cv2.resize(a[236:761, 345:1595], (1000, 420), interpolation=cv2.INTER_AREA)
        m = cv2.resize(a[2:229, 2:858], (1000, 265), interpolation=cv2.INTER_AREA)
        o = np.full((420 + 12 + 265, 1000, 3), 255, np.uint8)
        o[:420] = s
        o[432:] = m
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 14 + fr], GIF + 'C2_part1_slide34_simulation_ex1.gif', 16, 128)
    cv2.imwrite('/tmp/robotics/C2/e.jpg', np.hstack([fr[-1], fr[12]])[..., ::-1])

# FIGURE C2_part2_slide33_simulation_ex2.gif
#        C2, part 2, slide 33 "This week in simulation: two worlds" | Exercise and wrap-up | book: Figure 17.13 (page 265)
#        only this one: python3 C2/C2_shared_pictures_and_recordings.py ex2
if do('ex2'):
    fr = []
    for p in sorted(glob.glob((ROOT + '/C2/rec2/*.jpg'))):
        a = cv2.imread(p)[..., ::-1].copy()
        q = a[:262, :872].astype(int)
        yy, xx = np.mgrid[0:262, 0:872]
        cy = ((q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200)) & ((xx > 842) | (yy < 5) | (yy > 238) | (xx < 4))
        a[:262, :872][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
        s = cv2.resize(a[318:752, 20:1500], (1000, 293), interpolation=cv2.INTER_AREA)
        m = cv2.resize(a[3:248, 2:858], (1000, 286), interpolation=cv2.INTER_AREA)
        o = np.full((293 + 12 + 286, 1000, 3), 255, np.uint8)
        o[:293] = s
        o[305:] = m
        fr.append(o)
    write_gif([np.ascontiguousarray(x) for x in [fr[-1]] * 14 + fr], GIF + 'C2_part2_slide33_simulation_ex2.gif', 11, 128)
    cv2.imwrite('/tmp/robotics/C2/e.jpg', np.hstack([fr[-1], fr[60]])[..., ::-1])
