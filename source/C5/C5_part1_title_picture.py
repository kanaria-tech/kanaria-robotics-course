import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os

sys.path[:0] = [(ROOT + '/lib'), (ROOT + '/C5')]
os.environ['MUJOCO_GL'] = 'egl'
import mujoco, numpy as np, cv2
from C5_shared_planning_library import *

sys.argv = ['x', 'none']
from C5_part1_animations_grid_search import maze
from cv import from_arr

AS = ROOT + '/pictures/'
W, H = 2000, 1125
f = maze(13, 10, 12)
h, w = f.shape
s, g = (1, h - 2), (w - 2, 1)
p, o, G = astar(f, s, g, 'octile', nb=4)
mx = max(G[c] for c in o)
print(w, h, len(o), len(p))
x = lambda c: c[0] - w / 2 + 0.5
y = lambda c: h / 2 - c[1] - 0.5
B = []
box = lambda px, py, pz, a, b, c, col, em=0, m='w': B.append(
    f'<geom type="box" pos="{px:.2f} {py:.2f} {pz:.3f}" size="{a:.3f} {b:.3f} {c:.3f}" rgba="{col[0]:.3f} {col[1]:.3f} {col[2]:.3f} 1" {"material=glow" if 0 else ""}{" material=%s"%chr(34)+"glow"+chr(34) if em else ""}/>'
)
for j in range(h):
    for i in range(w):
        if not f[j, i]:
            box(x((i, j)), y((i, j)), 0.32, 0.5, 0.5, 0.32, (0.27, 0.37, 0.46))
for c in o:
    u = min(1, (G[c] / mx) ** 0.9)
    col = [a + (b - a) * u for a, b in zip((0.95, 0.62, 0.20), (0.42, 0.36, 0.86))]
    box(x(c), y(c), 0.03, 0.42, 0.42, 0.03, col, 1)
for a, b in zip(p, p[1:]):
    B.append(f'<geom type="capsule" fromto="{x(a):.2f} {y(a):.2f} .30 {x(b):.2f} {y(b):.2f} .30" size=".10" rgba="1 .93 .75 1" material="glow"/>')
r = p[int(len(p) * 0.34)]
B.append(
    f'<geom type="cylinder" pos="{x(r):.2f} {y(r):.2f} .42" size=".36 .20" rgba=".04 .60 .62 1"/><geom type="cylinder" pos="{x(r):.2f} {y(r):.2f} .68" size=".15 .07" rgba=".1 .13 .17 1"/><geom type="sphere" pos="{x(g):.2f} {y(g):.2f} .42" size=".36" rgba=".22 .85 .52 1" material="glow"/>'
)
xml = f'''<mujoco><visual><global offwidth="{W}" offheight="{H}" fovy="34"/><headlight ambient=".30 .30 .32" diffuse=".12 .12 .14" specular="0 0 0"/><quality shadowsize="4096" offsamples="8"/></visual><asset><material name="glow" emission=".75" specular="0"/></asset><worldbody><light pos="-6 10 18" dir=".3 -.5 -1" diffuse=".62 .62 .66" castshadow="true"/><geom type="plane" size="60 60 .1" pos="0 0 0" rgba=".235 .33 .41 1"/>{"".join(B)}</worldbody></mujoco>'''
m = mujoco.MjModel.from_xml_string(xml)
d = mujoco.MjData(m)
mujoco.mj_forward(m, d)
R = mujoco.Renderer(m, H, W)
cam = mujoco.MjvCamera()
cam.lookat[:] = (-5.6, -0.3, 0)
cam.distance = 33.5
cam.azimuth = 62
cam.elevation = -43
R.update_scene(d, cam)
im = R.render().astype(np.float32)
bg = np.array([34, 48, 60], np.float32)
xx, yy = np.meshgrid(np.arange(W), np.arange(H))
ramp = np.clip((xx - 780) / 420, 0, 1)[..., None]
ramp = ramp * ramp * (3 - 2 * ramp)
out = np.clip(bg * (1 - ramp) + im * ramp, 0, 255).astype(np.uint8)

# FIGURE C5_part1_title_picture.jpg
#        C5, part 1, slide 1 "How do you find a way?" | Title picture
cv2.imwrite(AS + 'C5_part1_title_picture.jpg', out[..., ::-1], [1, 93])
cv2.imwrite('/tmp/robotics/C5/h1.jpg', cv2.resize(out[..., ::-1], (1000, 562)))
