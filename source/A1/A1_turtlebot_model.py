import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from mjr import *
import glob

O = ROOT + '/A1/tb3/'
COL = dict(
    plate=(0.20, 0.25, 0.30, 1),
    battery=(0.95, 0.66, 0.23, 1),
    motor=(0.90, 0.35, 0.17, 1),
    chip=(0.16, 0.17, 0.24, 1),
    post=(0.80, 0.83, 0.86, 1),
    bracket=(0.62, 0.67, 0.72, 1),
    lds=(0.05, 0.56, 0.58, 1),
    wheel=(0.13, 0.15, 0.18, 1),
)
BRD = {2: (0.42, 0.37, 0.80, 1), 3: (0.58, 0.53, 0.90, 1)}


def spec(natural=False):
    sp = mujoco.MjSpec()
    sp.worldbody.add_body(name='root')
    for L in (1, 2, 3, 4, 5):
        sp.body('root').add_body(name=f'L{L}')

    def add(L, f, col, pos=(0, 0, 0), quat=(1, 0, 0, 0)):
        n = f'{L}_{f}'
        if not any(x.name == f for x in sp.meshes):
            sp.add_mesh(name=f, file=O + f + '.stl', inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
        g = sp.body(f'L{L}').add_geom(type=mujoco.mjtGeom.mjGEOM_MESH, meshname=f, rgba=col, pos=pos)
        g.contype = 0
        g.conaffinity = 0
        g.mass = 0.01
        g.group = 0

    for f in sorted(glob.glob(O + '?_*.stl')):
        b = os.path.basename(f)[:-4]
        L = int(b[0])
        k = b[2:]
        add(L, b, BRD[L] if k == 'board' else COL[k])
    add(5, 'lds', COL['lds'], (0, 0, 0.162))
    add(1, 'wheel', COL['wheel'], (0.032, 0.08, 0.023))
    add(1, 'wheelr', COL['wheel'], (0.032, -0.08, 0.023))
    return sp


def robot(w, h, ss=2, fovy=24):
    r = Robot(spec=spec(), w=w, h=h, ss=ss, fovy=fovy, amb=0.5)
    return r


def explode(r, t, gap=(0, 0.055, 0.105, 0.155, 0.21)):
    for i, g in enumerate(gap):
        r.m.body_pos[mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, f'L{i+1}')] = [0, 0, g * t]


if __name__ == '__main__':
    ims = []
    for t in (0, 1):
        r = robot(700, 900)
        explode(r, t)
        r.view([0, 0, 0.09 + 0.1 * t], 0.62 + 0.42 * t, 215, -16)
        ims.append(over(r.frame(), [255] * 3))
        r.r.close()
    cv2.imwrite('/tmp/robotics/A1/tb.png', np.hstack(ims)[..., ::-1])
