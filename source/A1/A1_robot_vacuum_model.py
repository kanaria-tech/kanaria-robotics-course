"""Generic robot vacuum, modelled from primitives (own design), exploded."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from mjr import *
import trimesh
from trimesh import creation as C
from shapely.geometry import Polygon, Point, box
from trimesh.transformations import translation_matrix as T, rotation_matrix as R

O = ROOT + '/A1/vac/'
os.makedirs(O, exist_ok=True)
SL = (0.23, 0.28, 0.33, 1)
WH = (0.74, 0.79, 0.84, 1)
TE = (0.05, 0.56, 0.58, 1)
IN = (0.42, 0.37, 0.80, 1)
OR = (0.90, 0.35, 0.17, 1)
AM = (0.95, 0.66, 0.23, 1)
GR = (0.62, 0.67, 0.72, 1)
DK = (0.13, 0.15, 0.18, 1)
BL = (0.60, 0.78, 0.90, 0.75)


def rev(pts, s=96):
    return C.revolve(np.array(pts), sections=s)


def cyl(r, h, p=(0, 0, 0), ax='z', s=48):
    c = C.cylinder(r, h, sections=s)
    if ax == 'y':
        c.apply_transform(R(np.pi / 2, [1, 0, 0]))
    if ax == 'x':
        c.apply_transform(R(np.pi / 2, [0, 1, 0]))
    c.apply_translation(p)
    return c


def bx(e, p):
    b = C.box(extents=e)
    b.apply_translation(p)
    return b


def ext(poly, h, z):
    m = C.extrude_polygon(poly, h)
    m.apply_translation([0, 0, z])
    return m


P = []  # (layer,name,mesh,color)
RR = 0.165
# 6 cover, 7 turret
P.append(
    (
        6,
        'cover',
        rev([[0.052, 0.078], [0.150, 0.078], [0.160, 0.074], [RR, 0.066], [RR, 0.056], [0.158, 0.056], [0.150, 0.070], [0.052, 0.070], [0.052, 0.078]]),
        WH,
    )
)
P.append((6, 'coverring', rev([[0.050, 0.070], [0.058, 0.070], [0.058, 0.080], [0.050, 0.080], [0.050, 0.070]]), GR))
P.append((6, 'btn', cyl(0.011, 0.004, (0.105, 0, 0.080)), GR))
P.append((7, 'turret', rev([[0, 0.080], [0.046, 0.080], [0.046, 0.098], [0.042, 0.102], [0, 0.102], [0, 0.080]]), TE))
for k in range(6):
    a = k * np.pi / 3
    b = bx((0.010, 0.004, 0.013), (0.0455, 0, 0.089))
    b.apply_transform(R(a, [0, 0, 1]))
    P.append((7, f'slot{k}', b, DK))
P.append((7, 'turbase', cyl(0.049, 0.006, (0, 0, 0.076)), DK))
# 5 PCB
pc = ext(Point(0, 0).buffer(0.060).intersection(box(-0.06, -0.045, 0.06, 0.06)).union(box(0.0, -0.06, 0.09, 0.02)), 0.002, 0.062)
P.append((5, 'pcb', pc, IN))
for i, (e, p) in enumerate(
    [
        ((0.022, 0.022, 0.004), (0.02, 0.0, 0.066)),
        ((0.012, 0.012, 0.003), (-0.02, 0.022, 0.0655)),
        ((0.010, 0.016, 0.003), (0.055, -0.03, 0.0655)),
        ((0.03, 0.006, 0.006), (-0.03, -0.03, 0.067)),
        ((0.008, 0.008, 0.004), (0.07, 0.0, 0.066)),
    ]
):
    P.append((5, f'chip{i}', bx(e, p), DK))
# 4 battery, fan, bin
P.append((4, 'batt', bx((0.075, 0.070, 0.030), (-0.020, 0.062, 0.042)), AM))
P.append((4, 'battlab', bx((0.045, 0.040, 0.0006), (-0.020, 0.062, 0.0574)), DK))
P.append((4, 'bin', ext(Point(0, 0).buffer(0.158, resolution=48).intersection(box(-0.16, -0.085, -0.085, 0.085)).buffer(-0.002), 0.046, 0.012), BL))
P.append((4, 'filter', bx((0.006, 0.12, 0.034), (-0.083, 0, 0.036)), WH))
P.append((4, 'fan', cyl(0.027, 0.034, (-0.022, -0.058, 0.040)), OR))
P.append((4, 'fancap', cyl(0.018, 0.004, (-0.022, -0.058, 0.058)), DK))
# 3 chassis + bumper + IR
ch = (
    Point(0, 0)
    .buffer(0.158, resolution=48)
    .difference(box(-0.045, 0.095, 0.035, 0.145))
    .difference(box(-0.045, -0.145, 0.035, -0.095))
    .difference(box(0.050, -0.085, 0.092, 0.085))
)
P.append((3, 'chassis', ext(ch, 0.008, 0.006), SL))
rim = Point(0, 0).buffer(0.158, resolution=48).difference(Point(0, 0).buffer(0.153, resolution=48)).intersection(box(-0.2, -0.2, 0.02, 0.2))
P.append((3, 'rim', ext(rim, 0.040, 0.014), SL))
bm = Point(0, 0).buffer(0.170, resolution=48).difference(Point(0, 0).buffer(0.162, resolution=48)).intersection(box(0.02, -0.2, 0.2, 0.2))
P.append((8, 'bumper', ext(bm, 0.044, 0.012), TE))
for i, (x, y) in enumerate([(0.135, 0.055), (0.135, -0.055), (0.02, 0.140), (0.02, -0.140)]):
    P.append((2, f'cliff{i}', bx((0.014, 0.014, 0.008), (x, y, 0.002)), TE))
# 1 wheels brush
for i, s in enumerate((1, -1)):
    P.append((1, f'wh{i}', cyl(0.034, 0.020, (-0.005, s * 0.122, 0.018), 'y'), DK))
    P.append((1, f'hub{i}', cyl(0.017, 0.022, (-0.005, s * 0.122, 0.018), 'y'), GR))
    P.append((1, f'mot{i}', bx((0.050, 0.026, 0.026), (0.010, s * 0.092, 0.026)), OR))
P.append((1, 'brush', cyl(0.017, 0.150, (0.071, 0, 0.012), 'y'), OR))
for k in range(5):
    h = []
    for y in np.linspace(-0.07, 0.07, 16):
        a = k * 2 * np.pi / 5 + y * 14
        h.append(bx((0.004, 0.010, 0.004), (0.071 + 0.0185 * np.cos(a), y, 0.012 + 0.0185 * np.sin(a))))
    P.append((1, f'br{k}', trimesh.util.concatenate(h), DK))
for k in range(3):
    a = k * 2 * np.pi / 3
    b = bx((0.05, 0.005, 0.003), (0.025, 0, 0))
    b.apply_transform(R(a, [0, 0, 1]))
    b.apply_translation((0.105, 0.108, -0.002))
    P.append((1, f'sb{k}', b, OR))
P.append((1, 'sbh', cyl(0.009, 0.008, (0.105, 0.108, 0.001)), GR))
P.append((1, 'caster', cyl(0.012, 0.014, (0.128, 0, 0.004), 'y'), GR))
GAP = {7: 0.345, 6: 0.265, 5: 0.165, 4: 0.085, 3: 0.0, 8: 0.0, 2: -0.055, 1: -0.120}


def robot(w, h, ss=2, fovy=22):
    sp = mujoco.MjSpec()
    for L in GAP:
        sp.worldbody.add_body(name=f'L{L}')
    for L, n, m, c in P:
        m.export(O + n + '.stl')
        sp.add_mesh(name=n, file=O + n + '.stl', inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
        g = sp.body(f'L{L}').add_geom(type=mujoco.mjtGeom.mjGEOM_MESH, meshname=n, rgba=c)
        g.mass = 0.01
        g.group = 0
        g.contype = 0
        g.conaffinity = 0
    return Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=0.5)


def explode(r, t):
    for L, g in GAP.items():
        i = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, f'L{L}')
        r.m.body_pos[i] = [(0.05 * t if L == 8 else 0), 0, g * t]


if __name__ == '__main__':
    ims = []
    for t in (0, 1):
        r = robot(760, 900)
        explode(r, t)
        r.view([0.0, 0, 0.04 + 0.10 * t], 1.15 + 0.55 * t, 145 + 0, -22)
        ims.append(over(r.frame(), [255] * 3))
        r.r.close()
    cv2.imwrite('/tmp/robotics/A1/A1_slide05_topic1_vac.png', np.hstack(ims)[..., ::-1])
