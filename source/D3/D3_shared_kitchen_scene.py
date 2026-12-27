"""kitchen table with an SO-101 arm for D3: scene, inverse kinematics, one demonstration (lemon into the blue bowl)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
from trimesh import creation as TC

BX, CY, SP, EL = GT.mjGEOM_BOX, GT.mjGEOM_CYLINDER, GT.mjGEOM_SPHERE, GT.mjGEOM_ELLIPSOID


def bowl_mesh(R=0.075, h=0.052):
    o = [(0, 0), (R * 0.45, 0), (R * 0.5, 0.004)] + [(R * (0.5 + 0.5 * math.sin(t)), h - (h - 0.004) * math.cos(t)) for t in np.linspace(0, pi / 2, 14)]
    i = [(R * (0.45 + 0.5 * math.sin(t)), h - (h - 0.009) * math.cos(t)) for t in np.linspace(pi / 2, 0, 14)] + [(0, 0.009)]
    return TC.revolve(np.array(o + i), sections=72)


def lemon_mesh():
    t = np.linspace(0, pi, 30)
    r = 0.021 * np.sin(t) ** 0.85
    z = -0.031 * np.cos(t)
    z = z + np.sign(z) * 0.006 * np.exp(-((r / 0.006) ** 2))
    return TC.revolve(np.column_stack([r, z]), sections=48)


def cup2():
    b = TC.revolve(np.array([[0, 0], [0.030, 0], [0.040, 0.09], [0.036, 0.09], [0.027, 0.006], [0, 0.006]]), sections=64)
    h = TC.torus(major_radius=0.021, minor_radius=0.0045, major_sections=40, minor_sections=16)
    h.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    h.apply_translation([0.0615, 0, 0.050])
    return trimesh.util.concatenate([b, h])


def kitchen(sp, table=(0.80, 0.70, 0.58, 1), extra=True, lemon=(0.215, 0.085), bowl=(0.235, -0.115), objs=True):
    mesh(sp, 'bowl', bowl_mesh())
    mesh(sp, 'lemon', lemon_mesh())
    mesh(sp, 'cup3', cup2())
    b = sp.worldbody
    g(b, BX, [0.75, 0.75, 0.02], (0.25, 0, -0.0205), table)
    if not objs:
        return
    q = b.add_body(name='bowl', pos=(bowl[0], bowl[1], 0))
    g(q, meshname='bowl', rgba=(0.13, 0.40, 0.80, 1))
    q = b.add_body(name='lemon', pos=(lemon[0], lemon[1], 0.021))
    g(q, meshname='lemon', rgba=(0.98, 0.80, 0.12, 1), quat=(0.7071, 0.7071, 0, 0))
    if extra:
        q = b.add_body(name='cup', pos=(0.33, 0.19, 0))
        g(q, meshname='cup3', rgba=(0.16, 0.58, 0.36, 1), quat=quat(rz(2.4)))
        q = b.add_body(name='tomato', pos=(0.33, 0.035, 0.026))
        g(q, EL, [0.029, 0.029, 0.025], (0, 0, 0), (0.85, 0.18, 0.12, 1))
        g(q, EL, [0.012, 0.012, 0.004], (0, 0, 0.024), (0.20, 0.50, 0.22, 1))
        q = b.add_body(name='plate', pos=(0.135, 0.225, 0))
        g(q, CY, [0.062, 0.006, 0], (0, 0, 0.006), (0.95, 0.95, 0.93, 1))
        g(q, CY, [0.045, 0.002, 0], (0, 0, 0.0125), (0.87, 0.88, 0.88, 1))


SO = MEN + 'robotstudio_so101/so101.xml'


def so101():
    sp = mujoco.MjSpec.from_file(SO)
    [sp.delete(k) for k in list(sp.keys)]
    return sp


class Arm:
    """damped least squares on the point between the fingers; keeps the gripper pointing down"""

    def __init__(s, m, site='gripperframe'):
        s.m = m
        s.d = mujoco.MjData(m)
        s.sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, site)
        s.jp = np.zeros((3, m.nv))
        s.jr = np.zeros((3, m.nv))
        s.lo, s.hi = m.jnt_range[:6].T

    def fk(s, q):
        s.d.qpos[:6] = q
        mujoco.mj_kinematics(s.m, s.d)
        mujoco.mj_comPos(s.m, s.d)
        return s.d.site_xpos[s.sid].copy(), s.d.site_xmat[s.sid].reshape(3, 3).copy()

    def ik(s, q, p, down=None, it=60, axis=None, wd=0.05):
        q = np.array(q, float)
        free = np.ones(5, bool)
        for _ in range(it):
            x, R = s.fk(q)
            mujoco.mj_jacSite(s.m, s.d, s.jp, s.jr, s.sid)
            J = s.jp[:, :5] * free
            dq = J.T @ np.linalg.solve(J @ J.T + 1e-6 * np.eye(3), p - x)
            if axis is not None:
                a = R[:, axis[0]] * axis[1]
                er = np.cross(a, down)
                Jr = s.jr[:, :5] * free
                N = np.eye(5) - J.T @ np.linalg.solve(J @ J.T + 1e-6 * np.eye(3), J)
                JN = Jr @ N
                dq = dq + N @ JN.T @ np.linalg.solve(JN @ JN.T + 0.05 * np.eye(3), er - Jr @ dq) * min(1, wd / 0.05)
            dq = np.clip(dq, -0.15, 0.15)
            q2 = q[:5] + dq
            free = ~(((q2 <= s.lo[:5]) & (dq < 0)) | ((q2 >= s.hi[:5]) & (dq > 0)))
            q[:5] = np.clip(q2, s.lo[:5] + 1e-3, s.hi[:5] - 1e-3)
        return q
