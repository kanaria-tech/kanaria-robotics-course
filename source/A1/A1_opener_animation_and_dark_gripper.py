import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from mjr import *
from gif import write_gif

BG = [0x22, 0x30, 0x3C]
import re

src = open((ROOT + '/A1/A1_animations_3d.py')).read()
s = lambda k, n, ph=0: np.sin(2 * np.pi * (k / n + ph))
exec(src[src.index('def quad') : src.index('def quadinit')])
r = Robot('anybotics_anymal_c/anymal_c.xml', 900, 900, 2, key=0, fovy=28)
r.view([0, 0, 0.36], 2.45, 140, -14)
q0 = r.d.qpos.copy()
fr = []
for k in range(48):
    r.d.qpos[:] = q0
    quad(r, k, 48)
    fr.append(over(r.frame(), BG))

# FIGURE A1_slide04_topic1_opener.gif
#        A1, slide 4 "What counts as a robot, and how did we get here?" | topic A1.1 History, definitions, types, autonomy
write_gif(fr, (ROOT + '/animations/A1_slide04_topic1_opener.gif'), 20, 128)
r.r.close()
src = open((ROOT + '/A1/A1_gripper_with_and_without_feedback.py')).read()
src = src.replace("fr.append(over(r.frame(False), [241, 244, 246]))", "fr.append(r.frame(False))")
ns = {'__file__': __file__}
exec(src[: src.index("for mu, n in")], ns)
fr, z = ns['sim'](0.6, 900, 1000)
im = fr[72]
ys, xs = np.where(im[..., 3] > 4)

# FIGURE A1_slide29_topic3_grip_dark.png
#        A1, slide 29 "Why is it still so hard?" | topic A1.3 Why robots are hard
save(im[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1], (ROOT + '/pictures/A1_slide29_topic3_grip_dark.png'))
