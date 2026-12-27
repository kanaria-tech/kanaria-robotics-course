import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

# hero 1: left half of the robot as we see it, right half as the simulator computes it
W, H = 2000, 1125
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0 = np.array([15, 23, 31.0])
c1 = np.array([40, 56, 70.0])
dd = np.clip(1 - np.hypot((xx - 1450) / 1000, (yy - 560) / 700), 0, 1)[..., None]
bg = c0 + (c1 - c0) * dd
w, h = 1200, 1125
v = ([0.02, 0, 0.24], 1.42, 128, -13)
P = Cam(*v, 30, w, h)
ox = 900
R = Robot('unitree_go2/go2.xml', w, h, 2, key=0, fovy=30, amb=0.5)
R.view(*v)
m, d = R.m, R.d
vis = R.frame()
R.opt.geomgroup[:] = 0
R.opt.geomgroup[3] = 1
cols = {
    int(k_): v_
    for k_, v_ in {
        GT.mjGEOM_BOX: (0.05, 0.62, 0.64, 1),
        GT.mjGEOM_CYLINDER: (0.42, 0.38, 0.85, 1),
        GT.mjGEOM_SPHERE: (0.95, 0.45, 0.22, 1),
        GT.mjGEOM_CAPSULE: (0.95, 0.70, 0.28, 1),
    }.items()
}
n = 0
for i in range(m.ngeom):
    if m.geom_group[i] == 3:
        m.geom_matid[i] = -1
        m.geom_rgba[i] = cols.get(int(m.geom_type[i]), (0.6, 0.7, 0.75, 1))
        n += 1
col = R.frame()
print('collision shapes', n, 'faces', m.nmeshface)
sp = P((0.02, 0, 0.3))[0]
x = np.arange(w)[None, :] + (np.arange(h)[:, None] - h / 2) * 0.18
mk = np.clip((x - (sp + 6)) / 3, 0, 1)[..., None]
a = vis.astype(np.float32) * (1 - mk) + col.astype(np.float32) * mk
al = a[..., 3:] / 255
sub = bg[:, ox - 30 : ox - 30 + w].copy()
al = al[:, : sub.shape[1]]
sub = sub * (1 - al) + a[:, : sub.shape[1], :3] * al
bg[:, ox - 30 : ox - 30 + w] = sub
c = from_arr(np.clip(bg, 0, 255).astype(np.uint8))
X0 = ox - 30 + sp + 6
c.line([(X0 + 0.18 * (h / 2) - 0, -0), (X0 - 0.18 * h / 2, h)], (1, 1, 1), 3, 0.55)
# contact forces on the simulated side and small time steps on the floor
for f in ('FL', 'FR', 'RL', 'RR'):
    g_ = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, f)
    p = d.geom_xpos[g_].copy()
    q = P(p)
    t = P(p + np.array([0, 0, 0.17]))
    xx0 = q[0] + ox - 30
    if q[0] > sp - 60:
        c.line([(xx0, q[1]), (t[0] + ox - 30, t[1])], (0.96, 0.45, 0.28), 9, 0.95)
        c.arrow(xx0, q[1], t[0] + ox - 30, t[1] - 6, (0.96, 0.45, 0.28), 9, 30)
A_ = c.arr()

# FIGURE C2_part1_title_picture.jpg
#        C2, part 1, "What is inside a simulator?" | Title picture
cv2.imwrite(AS + 'C2_part1_title_picture.jpg', A_[..., ::-1], [1, 93])
cv2.imwrite('/tmp/robotics/C2/h1.jpg', cv2.resize(A_[..., ::-1], (1000, 562)))

# FIGURE C2_notonslide_go2_vis.png
#        not on a slide
save(vis[...], AS + 'C2_notonslide_go2_vis.png')

# FIGURE C2_notonslide_go2_col.png
#        not on a slide
save(col, AS + 'C2_notonslide_go2_col.png')
