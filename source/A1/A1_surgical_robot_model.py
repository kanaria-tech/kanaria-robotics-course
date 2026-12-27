import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from mjr import *

sp = mujoco.MjSpec()
wb = sp.worldbody
B = mujoco.mjtGeom.mjGEOM_BOX
CY = mujoco.mjtGeom.mjGEOM_CYLINDER
EL = mujoco.mjtGeom.mjGEOM_ELLIPSOID
CA = mujoco.mjtGeom.mjGEOM_CAPSULE


def g(t, size, pos, rgba, **k):
    x = wb.add_geom(type=t, size=size, pos=pos, rgba=rgba, **k)
    x.group = 0
    x.contype = 0
    x.conaffinity = 0


g(B, [1.0, 0.30, 0.04], [0, 0, 0.70], [0.23, 0.28, 0.33, 1])
g(CY, [0.12, 0.33, 0], [0, 0, 0.34], [0.62, 0.67, 0.72, 1])
g(B, [0.45, 0.28, 0.03], [0, 0, 0.03], [0.23, 0.28, 0.33, 1])
g(EL, [0.62, 0.22, 0.13], [-0.10, 0, 0.80], [0.35, 0.62, 0.75, 1])
g(EL, [0.13, 0.10, 0.11], [0.72, 0, 0.82], [0.87, 0.72, 0.60, 1])
g(CA, [0.075, 0.30, 0], [-0.72, 0.10, 0.80], [0.35, 0.62, 0.75, 1], quat=[0.707, 0, 0.707, 0])
g(CA, [0.075, 0.30, 0], [-0.72, -0.10, 0.80], [0.35, 0.62, 0.75, 1], quat=[0.707, 0, 0.707, 0])
for i, (p, a) in enumerate([((-0.15, 0.72, 0.62), -90), ((0.35, 0.70, 0.62), -105), ((-0.15, -0.72, 0.62), 90)]):
    f = wb.add_frame(pos=p, quat=[np.cos(np.radians(a / 2)), 0, 0, np.sin(np.radians(a / 2))])
    c = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    for k in list(c.keys):
        c.delete(k)
    f.attach_body(c.body('link0'), f'a{i}_', '')
    g(CY, [0.10, 0.31, 0], [p[0], p[1], 0.31], [0.62, 0.67, 0.72, 1])
r = Robot(spec=sp, w=1200, h=900, ss=2, fovy=30, amb=0.45)
for i in range(3):
    for j, v in enumerate([[0, 0.25, 0, -2.05, 0, 2.3, 0.78], [0.1, 0.15, 0, -2.2, 0, 2.35, 0.78], [0, 0.25, 0, -2.05, 0, 2.3, 0.78]][i]):
        r.d.qpos[r.jq(f'a{i}_joint{j+1}')] = v
r.view([0, 0, 0.85], 4.0, 232, -18)
im = r.frame()

# FIGURE A1_notonslide_med.png
#        not on a slide
save(im, (ROOT + '/pictures/A1_notonslide_med.png'))
cv2.imwrite('/tmp/robotics/A1/A1_notonslide_med.png', over(im, [241, 244, 246])[..., ::-1])
