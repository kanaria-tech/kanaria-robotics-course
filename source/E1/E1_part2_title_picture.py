import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import os

os.environ.setdefault('MUJOCO_GL', 'egl')
import mujoco, cv2

sys.path.insert(0, (ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet'))
import tools as T

W, H = 2000, 1125
SS = 1
g = np.random.default_rng(4)
sp = mujoco.MjSpec()
sp.visual.global_.offwidth = W
sp.visual.global_.offheight = H
sp.visual.global_.fovy = 33
sp.visual.quality.shadowsize = 8192
sp.visual.quality.offsamples = 4
sp.visual.headlight.ambient = [0.20, 0.24, 0.30]
sp.visual.headlight.diffuse = [0.10, 0.12, 0.15]
sp.visual.headlight.specular = [0] * 3
wb = sp.worldbody


def box(p, s, c, e=0, yaw=0):
    q = wb.add_geom()
    q.type = mujoco.mjtGeom.mjGEOM_BOX
    q.pos = p
    q.size = [a / 2 for a in s]
    q.rgba = [*c, 1]
    q.quat = [math.cos(yaw / 2), 0, 0, math.sin(yaw / 2)]


for p, d, df in (
    ((2, 8, 7), (0.05, -0.25, -1), (0.55, 0.62, 0.75)),
    ((9, 3, 7), (-0.1, 0.1, -1), (0.55, 0.50, 0.42)),
    ((4.5, -3, 6), (0, 0.4, -1), (0.35, 0.42, 0.52)),
):
    l = wb.add_light()
    l.pos = p
    l.dir = d
    l.diffuse = df
    l.type = mujoco.mjtLightType.mjLIGHT_SPOT
    l.cutoff = 60
    l.exponent = 4
    l.castshadow = True
box((3.2, 4, -0.05), (60, 60, 0.1), (0.16, 0.21, 0.26))
f = T.Fleet(16, 'nearest', 'booked', False, 4)
near = lambda r, b: T.steps(r.free_at, b.shelf)
tr = []
for _ in range(76):
    f.give_jobs(near)
    f.move()
    tr.append(([r.cell for r in f.robots], [r.loaded for r in f.robots]))
C_ = 0.5
now, ld = tr[-1]
pos = lambda q: (q[0] * C_, q[1] * C_)
BR = [(0.76, 0.56, 0.34), (0.70, 0.50, 0.30), (0.82, 0.64, 0.42), (0.45, 0.55, 0.62)]
for q in T.SHELVES.keys() | {(2, y) for y in (2, 3, 4, 5, 7, 8, 9, 10)}:
    x, y = pos(q)
    for z in (0.33,):
        box((x, y, z), (0.47, 0.47, 0.025), (0.30, 0.44, 0.62))
    for a in (-1, 1):
        for b in (-1, 1):
            box((x + a * 0.215, y + b * 0.215, 0.17), (0.028, 0.028, 0.32), (0.26, 0.30, 0.35))
    for a in (-1, 1):
        for b in (-1, 1):
            if g.random() < 0.85:
                h = 0.10 + g.random() * 0.13
                box(
                    (x + a * 0.11, y + b * 0.11, 0.345 + h / 2),
                    (0.17 + 0.03 * g.random(), 0.17 + 0.03 * g.random(), h),
                    BR[g.integers(4)],
                    yaw=g.uniform(-0.1, 0.1),
                )
for x, y in T.STATIONS:
    box((-0.62, y * C_, 0.36), (0.5, 0.8, 0.04), (0.72, 0.58, 0.38))
    box((-0.62, y * C_, 0.17), (0.4, 0.7, 0.32), (0.30, 0.34, 0.38))
rob = []
for i, q in enumerate(now):
    x, y = pos(q)
    p0 = tr[-2][0][i]
    th = math.atan2(q[1] - p0[1], q[0] - p0[0]) if p0 != q else 0
    box((x, y, 0.105), (0.40, 0.36, 0.13), (0.82, 0.86, 0.90), yaw=th)
    box((x, y, 0.178), (0.32, 0.28, 0.02), (0.06, 0.50, 0.52), yaw=th)
    [box((x - s_(th) * e, y + c_(th) * e, 0.05), (0.12, 0.03, 0.10), (0.08, 0.10, 0.13), yaw=th) for e in (-0.19, 0.19)]
    if ld[i]:
        box((x, y, 0.30), (0.28, 0.28, 0.20), (0.93, 0.56, 0.24), yaw=th)
        box((x, y, 0.301), (0.055, 0.283, 0.203), (0.99, 0.88, 0.64), yaw=th)
    rob.append((x, y, ld[i]))
m = sp.compile()
d = mujoco.MjData(m)
mujoco.mj_forward(m, d)
r = mujoco.Renderer(m, H, W)
cam = mujoco.MjvCamera()
cam.lookat[:] = (0.026, 2.446, 0)
cam.distance = 8.3
cam.azimuth = 118
cam.elevation = -33
r.update_scene(d, cam)
im = r.render().astype(np.float32)
v = r.scene.camera[0]
pp = np.array(v.pos)
fw = np.array(v.forward)
up = np.array(v.up)
rt = np.cross(fw, up)
fpx = H / 2 / math.tan(math.radians(33 / 2))


def pj(x, y, z):
    q = np.array([x, y, z]) - pp
    dz = q @ fw
    return (W / 2 + fpx * (q @ rt) / dz, H / 2 - fpx * (q @ up) / dz)


# depth, to hide the light behind the shelves
r.enable_depth_rendering()
r.update_scene(d, cam)
dep = r.render().copy()
lay = np.zeros((H, W, 3), np.float32)
cols = [(0.35, 0.95, 0.90), (1, 0.55, 0.36), (0.70, 0.60, 1.0), (1, 0.80, 0.35)]
for i in range(16):
    pts = [pos(t[0][i]) for t in tr[-15:]]
    q = Cv(W, H, (0, 0, 0))
    q.c.set_line_cap(C.LINE_CAP_BUTT)
    n = len(pts)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        if a == b:
            continue
        for u in np.linspace(0, 1, 14)[:-1]:
            A = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            B = (a[0] + (b[0] - a[0]) * (u + 1 / 13), a[1] + (b[1] - a[1]) * (u + 1 / 13))
            pa = pj(*A, 0.02)
            pb = pj(*B, 0.02)
            X, Y = int(pa[0]), int(pa[1])
            if 0 <= X < W and 0 <= Y < H and dep[Y, X] > float((np.array([*A, 0.02]) - pp) @ fw) - 0.05:
                q.line([pa, pb], cols[i % 4], 8, ((k + u) / n) ** 1.6)
    lay += q.arr().astype(np.float32)
lay += 0.9 * cv2.GaussianBlur(lay, (0, 0), 9) + 1.3 * cv2.GaussianBlur(lay, (0, 0), 30)
im = im * 0.92 + lay * 0.95
u = np.clip(1 - (np.arange(W) / (W * 0.50)), 0, 1)[None, :, None] ** 0.6
vy = np.linspace(0, 1, H)[:, None, None]
im = im * (1 - 0.93 * u) + np.array([22, 31, 39]) * 0.93 * u
fog = np.clip((0.24 - vy) / 0.24, 0, 1)
im = im * (1 - 0.6 * fog) + np.array([22, 31, 39]) * 0.6 * fog

# FIGURE E1_part2_title_picture.jpg
#        E1, part 2, slide 1 "Many robots in one hall" | Title picture
cv2.imwrite((ROOT + '/pictures/E1_part2_title_picture.jpg'), np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], [1, 93])
cv2.imwrite('/tmp/robotics/E1/h.jpg', cv2.resize(np.clip(im, 0, 255).astype(np.uint8)[..., ::-1], (1400, 788)))
