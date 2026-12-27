import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import warnings

warnings.filterwarnings('ignore')
w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part1_animations_robot_types import *

do = do_(w_)

# FIGURE B2_part1_slide08_topic1_scara.png
#        B2, part 1, slide 8 "SCARA: soft sideways, stiff downwards" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_pictures_scara_and_bins.py scara
if do('scara'):
    sp = mujoco.MjSpec()
    scara(sp)
    g(sp.worldbody, BX, [0.09, 0.09, 0.02], (0.39, -0.17, 0.045), WOOD)
    R = look(sp, 1000, 900, ([0.17, -0.05, 0.21], 1.62, 145, -16))
    setb(R, 's1', R=rz(0.35))
    setb(R, 's2', R=rz(-1.5))
    setb(R, 's3', (0.25, 0, -0.03))
    im = trim(R.frame())
    save(im, AS + 'B2_part1_slide08_topic1_scara.png')
    cv2.imwrite('/tmp/robotics/B2/x.jpg', over(im, PB)[..., ::-1])

# FIGURE B2_part1_slide40_topic4_bins.png
#        B2, part 1, slide 40 "Rows, belt, or a full bin" | topic B2.4 A pick-and-place job from end to end
#        only this one: python3 B2/B2_part1_pictures_scara_and_bins.py bins
if do('bins'):
    W, H = 1240, 440
    c = Cv(W, H)
    r = np.random.default_rng(4)
    for i, (t, s1) in enumerate(
        (('Neat rows', 'the place is known: no camera'), ('Loose on a belt', 'flat, any angle: one camera'), ('A full bin', 'any angle, on top of each other'))
    ):
        x = i * 418
        panel(c, x, 404, H, t, s1)
        c.rrect(x + 42, 110, 320, 300, 14, fill=(0.80, 0.84, 0.87))
        c.rrect(x + 54, 122, 296, 276, 8, fill=WHITE)

        def part(px, py, a, al=1, s=1.0):
            k = c.c
            k.save()
            k.translate(px, py)
            k.rotate(a)
            k.scale(s, s)
            c.rrect(-34, -15, 68, 30, 8, fill=AMB, stroke=(0.62, 0.40, 0.10), lw=3, a=al)
            c.circ(-18, 0, 6, fill=(0.62, 0.40, 0.10))
            k.restore()

        if i == 0:
            [part(x + 106 + j * 96, 160 + k * 50, 0) for j in range(3) for k in range(5)]
        elif i == 1:
            [part(x + 106 + j * 96 + r.uniform(-14, 14), 175 + k * 85 + r.uniform(-12, 12), r.uniform(0, 3.1)) for j in range(3) for k in range(3)]
        else:
            for n in range(46):
                part(x + r.uniform(100, 304), r.uniform(164, 356), r.uniform(0, 3.14), 1, r.uniform(0.72, 1.0))
    a = c.arr()
    cv2.imwrite(AS + 'B2_part1_slide40_topic4_bins.png', a[..., ::-1])
