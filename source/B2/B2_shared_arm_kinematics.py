import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

BX, CY, SP, EL, CP = GT.mjGEOM_BOX, GT.mjGEOM_CYLINDER, GT.mjGEOM_SPHERE, GT.mjGEOM_ELLIPSOID, GT.mjGEOM_CAPSULE
WOOD = (0.75, 0.45, 0.22, 1)
DARK = (0.16, 0.20, 0.25, 1)
FLOOR = (0.36, 0.42, 0.47, 1)
OC = (0.894, 0.341, 0.18, 1)
TC = (0.043, 0.541, 0.561, 1)
VC = (0.357, 0.318, 0.722, 1)
AC = (0.949, 0.663, 0.231, 1)


def solid(e, mass=None, fr=(1.0, 0.02, 0.001)):
    e.contype = 1
    e.conaffinity = 1
    e.friction = list(fr)
    if mass:
        e.mass = mass
    return e


def ursp(grip=True):
    sp = mujoco.MjSpec.from_file(MEN + 'universal_robots_ur5e/ur5e.xml')
    [sp.delete(k) for k in list(sp.keys)]
    if grip:
        gr = mujoco.MjSpec.from_file(MEN + 'robotiq_2f85/2f85.xml')
        s = [x for x in sp.sites if x.name == 'attachment_site'][0]
        sp.attach(gr, prefix='g_', site=s)
        sp.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
        sp.option.impratio = 10
    return sp


class Arm:
    """kinematics on an own model: TCP = attachment site + tool length along z"""

    def __init__(s, sp, tool=0.145):
        s.m = sp.compile()
        s.d = mujoco.MjData(s.m)
        s.sid = mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
        s.t = tool
        s.Jp = np.zeros((3, s.m.nv))
        s.Jr = s.Jp.copy()
        s.qa = [
            s.m.jnt_qposadr[mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_JOINT, n)]
            for n in ('shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint', 'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint')
        ]
        s.va = [
            s.m.jnt_dofadr[mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_JOINT, n)]
            for n in ('shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint', 'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint')
        ]

    def fk(s, q):
        s.d.qpos[s.qa] = q
        mujoco.mj_kinematics(s.m, s.d)
        mujoco.mj_comPos(s.m, s.d)
        R = s.d.site_xmat[s.sid].reshape(3, 3).copy()
        return s.d.site_xpos[s.sid] + R[:, 2] * s.t, R

    def jac(s, p):
        mujoco.mj_jac(s.m, s.d, s.Jp, s.Jr, p, s.m.site_bodyid[s.sid])
        return np.vstack([s.Jp, s.Jr])[:, s.va].copy()

    def ik(s, q, p, R, n=200):
        q = np.array(q, float)
        for _ in range(n):
            x, Rm = s.fk(q)
            e = np.r_[p - x, Rot.from_matrix(R @ Rm.T).as_rotvec()]
            if np.linalg.norm(e) < 1e-7:
                return q
            J = s.jac(x)
            dq = J.T @ np.linalg.solve(J @ J.T + 1e-5 * np.eye(6), e)
            q = q + dq * min(1, 0.5 / max(1e-9, np.abs(dq).max()))
        return q if np.linalg.norm(e) < 1e-3 else None


DOWN = rx(pi)


def quintic(u):
    u = np.clip(u, 0, 1)
    return u**3 * (10 - 15 * u + 6 * u * u)
