"""Title picture of C0: a camera looks at a bitten biscuit on a belt, its black and white picture floats between them, and the boxing glove waits.

    .venv/bin/python C0/C0_title_picture.py      -> pictures/C0_title_picture.jpg and book/fig/C0/hero.jpg"""
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/webots_exercises/C0_good_biscuits/controllers/inspector']
import start  # noqa: F401  goes to the main folder
from mjr import *  # noqa: E402,F403
import bakery  # noqa: E402

W, H = 2000, 1125
GT = mujoco.mjtGeom
TEX = ROOT + '/webots_exercises/C0_good_biscuits/worlds/textures/'
SENSE, ORA, RED, WH, DARK, BELT, STEEL = (0.10, 0.66, 0.68, 1), (0.894, 0.341, 0.18, 1), (0.82, 0.12, 0.10, 1), (0.95, 0.96, 0.97, 1), (0.20, 0.25, 0.30, 1), (0.21, 0.30, 0.52, 1), (0.60, 0.66, 0.71, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
c0, c1 = np.array([19, 29, 39.0]), np.array([44, 60, 74.0])
bg = c0 + (c1 - c0) * np.clip(1 - np.hypot((xx - 1400) / 1150, (yy - 600) / 760), 0, 1)[..., None]
dice = random.Random(12)


def mesh_file(name, corners, thick, close=True):
    """A flat body with this outline as an OBJ file, unit 100 mm. The texture shows 64 mm x 64 mm."""
    out, n = [], len(corners)
    z = [thick / 100, 0]
    out.append(f'v 0 0 {z[0]:.5f}')
    out += [f'v {x / 100:.5f} {y / 100:.5f} {z[0]:.5f}' for x, y in corners] + [f'v {x / 100:.5f} {y / 100:.5f} 0' for x, y in corners] + ['v 0 0 0']
    out.append('vt 0.5 0.5')
    out += [f'vt {0.5 + x / 64:.4f} {0.5 + y / 64:.4f}' for x, y in corners]
    for i in range(n):
        j = (i + 1) % n
        out += [f'f 1/1 {i + 2}/{i + 2} {j + 2}/{j + 2}', f'f {i + 2}/{i + 2} {n + i + 2}/{i + 2} {n + j + 2}/{j + 2}', f'f {i + 2}/{i + 2} {n + j + 2}/{j + 2} {j + 2}/{j + 2}', f'f {2 * n + 2}/1 {n + j + 2}/{j + 2} {n + i + 2}/{i + 2}']
    f = ROOT + f'/C0/mesh/{name}.obj'
    open(f, 'w').write('\n'.join(out) + '\n')
    return f


def picture(fill):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    t = sp.add_texture(name='face', type=mujoco.mjtTexture.mjTEXTURE_2D, file=TEX + 'biscuit.png')
    m = sp.add_material(name='face')
    m.textures[mujoco.mjtTextureRole.mjTEXROLE_RGB] = 'face'

    def geo(type_, size, pos, rgba, quat=(1, 0, 0, 0)):
        x = b.add_geom(type=type_, size=size, pos=pos, rgba=rgba, quat=quat)
        x.contype = x.conaffinity = 0
        x.mass = 0.01

    def biscuit(name, corners, pos, turn, light=1.0):
        sp.add_mesh(name=name, file=mesh_file(name, corners, 9), inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
        x = b.add_geom(type=GT.mjGEOM_MESH, meshname=name, pos=pos, quat=(math.cos(turn / 2), 0, 0, math.sin(turn / 2)), material='face', rgba=(light, light * .97, light * .95, 1))
        x.contype = x.conaffinity = 0
        x.mass = 0.01
    fill(geo, biscuit)
    r = Robot(spec=sp, w=W, h=H, ss=2, fovy=28)
    r.view([-0.24, 0.0, 0.74], 5.6, 80, -25)
    f = r.frame()
    r.r.close()
    return f


BITE = bakery.outline('bite', 30, dice)
X = [-1.35, -0.55, 0.25, 1.05, 1.85]
AT = X[2]


def belt(geo, biscuit):
    geo(GT.mjGEOM_BOX, [3.6, 0.52, 0.04], (0.6, 0, -0.045), BELT)
    for s in (-1, 1):
        geo(GT.mjGEOM_BOX, [3.6, 0.035, 0.07], (0.6, s * 0.56, -0.03), STEEL)


def things(geo, biscuit):
    for i, (kind, light) in enumerate((('good', 1), ('good', 1.0), ('bite', 1.05), ('burnt', 0.42), ('good', 1.0))):
        if kind == 'bite':
            biscuit(f'b{i}', BITE, (X[i], 0, 0), 0.0, light)
        else:
            biscuit(f'b{i}', bakery.outline('good', 30, dice), (X[i], 0, 0), (0.6, 2.7, 0, 1.3, 4.0)[i], light)
    for _ in range(9):
        a, r = dice.uniform(0, 6.28), dice.uniform(0.36, 0.42)
        geo(GT.mjGEOM_BOX, [dice.uniform(.008, .02)] * 3, (AT + r * math.cos(a), 0.9 * r * math.sin(a), 0.01), (0.80, 0.60, 0.32, 1), (math.cos(a), 0, 0, math.sin(a)))


def view(geo, biscuit):
    z, tilt = 0.86, math.radians(48)                          # the picture of the camera floats here, tilted towards us
    s, nx, ny = 0.040, 22, 18
    import matplotlib.path as mp
    p = mp.Path(np.array(BITE) / 100 * 1.1)
    at = lambda x, y, up=0.0: (AT + x, y * math.cos(tilt) - up * math.sin(tilt), z + y * math.sin(tilt) + up * math.cos(tilt))
    lean = (math.cos(tilt / 2), math.sin(tilt / 2), 0, 0)
    for i in range(nx):
        for j in range(ny):
            x, y = (i - (nx - 1) / 2) * s, (j - (ny - 1) / 2) * s
            on = p.contains_point((x, y))
            geo(GT.mjGEOM_BOX, [s * .45, s * .45, 0.006 if not on else 0.014], at(x, y, 0.0 if not on else 0.008), WH if on else (0.09, 0.14, 0.19, 1), lean)
    top = 1.72
    geo(GT.mjGEOM_BOX, [0.13, 0.13, 0.15], (AT, 0, top + 0.22), SENSE)
    geo(GT.mjGEOM_CYLINDER, [0.085, 0.07, 0], (AT, 0, top + 0.02), DARK)
    geo(GT.mjGEOM_BOX, [0.035, 0.035, 1.2], (AT, 0.80, 0.80), STEEL)
    geo(GT.mjGEOM_BOX, [0.03, 0.42, 0.03], (AT, 0.42, top + 0.30), STEEL)
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        p0, p1 = np.array([AT, 0, top - 0.05]), np.array(at(a * 0.45, b * 0.37))
        d = p1 - p0
        n = np.linalg.norm(d)
        d = d / n
        q = np.array([1 + d[2], -d[1], d[0], 0])
        q = q / np.linalg.norm(q)
        geo(GT.mjGEOM_CAPSULE, [0.007, n / 2, 0], (p0 + p1) / 2, SENSE, q)


def glove(geo, biscuit):
    x, y, z = X[3], 0.42, 0.20
    side = (0.70710678, 0.70710678, 0, 0)
    geo(GT.mjGEOM_ELLIPSOID, [0.185, 0.215, 0.165], (x, y, z), RED)
    geo(GT.mjGEOM_ELLIPSOID, [0.085, 0.13, 0.075], (x - 0.13, y + 0.02, z + 0.09), RED)
    geo(GT.mjGEOM_CYLINDER, [0.125, 0.07, 0], (x, y + 0.24, z), WH, side)
    geo(GT.mjGEOM_CYLINDER, [0.045, 0.40, 0], (x, y + 0.70, z), DARK, side)
    geo(GT.mjGEOM_BOX, [0.20, 0.22, 0.20], (x, y + 1.05, z), STEEL)


def put(im, alpha=1.0):
    global bg
    p = im.astype(np.float32)
    a = p[..., 3:] / 255 * alpha
    bg = bg * (1 - a) + p[..., :3] * a


fade = np.clip((xx - 800) / 380, 0, 1)[..., None]             # to the left there is room for the title
os.makedirs(ROOT + '/C0/mesh', exist_ok=True)
put(picture(lambda g, b: (belt(g, b), things(g, b), view(g, b), glove(g, b))), fade)

# FIGURE C0_title_picture.jpg
im = np.clip(bg, 0, 255).astype(np.uint8)[..., ::-1]
cv2.imwrite(ROOT + '/pictures/C0_title_picture.jpg', im, [1, 93])
hero = os.path.dirname(ROOT) + '/book/fig/C0'
os.makedirs(hero, exist_ok=True)
# the title of the chapter needs more room on the left than the title of the slide: move the scene to the right and continue the dark ground
move = 190
wide = np.concatenate([np.repeat(im[:, :1], move, 1), im[:, :-move]], 1)
cv2.imwrite(hero + '/hero.jpg', wide, [1, 93])
