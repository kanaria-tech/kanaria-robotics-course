"""the helper: mobile manipulator (Menagerie model pal_tiago) with a tray, a person made of simple shapes"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

POSE = dict(
    torso_lift_joint=0.12,
    head_1_joint=0,
    head_2_joint=-0.15,
    arm_1_joint=0.6,
    arm_2_joint=0.2,
    arm_3_joint=-1.57,
    arm_4_joint=2.0,
    arm_5_joint=1.57,
    arm_6_joint=0.9,
    arm_7_joint=0.0,
    gripper_right_finger_joint=0.02,
    gripper_left_finger_joint=0.02,
)


def person(sp, name, col=(0.95, 0.72, 0.25, 1)):
    """a neutral game-piece figure, 1.7 m"""
    if not any(x.name == 'pawn' for x in sp.meshes):
        pr = np.array(
            [
                [0, 0],
                [0.235, 0],
                [0.235, 0.03],
                [0.215, 0.06],
                [0.17, 0.35],
                [0.145, 0.80],
                [0.15, 1.05],
                [0.175, 1.22],
                [0.165, 1.33],
                [0.10, 1.40],
                [0.055, 1.43],
                [0, 1.43],
            ]
        )
        from scipy.interpolate import PchipInterpolator as PI

        u = np.linspace(1, 9, 60)
        pr = np.vstack([pr[:1], np.column_stack([PI(np.arange(1, 10), pr[1:10, 0])(np.linspace(1, 9, 60)), PI(np.arange(1, 10), pr[1:10, 1])(u)]), pr[-2:]])
        m = TC.revolve(pr, sections=72)
        mesh(sp, 'pawn', m)
    b = sp.worldbody.add_body(name=name, pos=(9, 9, 0))
    q = g(b, rgba=col, meshname='pawn')
    g(b, SP, [0.135, 0, 0], (0, 0, 1.54), col)
    return b


def tray(sp, name='tray', col=(0.93, 0.94, 0.95, 1)):
    b = sp.worldbody.add_body(name=name, pos=(9, 9, 1))
    g(b, CY, [0.17, 0.008, 0], (0, 0, 0), (0.55, 0.33, 0.16, 1))
    mesh(sp, 'cup', cup_mesh())
    g(b, pos=(0.05, 0.05, 0.01), rgba=(0.89, 0.34, 0.18, 1), meshname='cup')
    bw = TC.revolve(np.array([[0, 0], [0.035, 0], [0.085, 0.06], [0.080, 0.06], [0.032, 0.006], [0, 0.006]]), sections=64)
    mesh(sp, 'bowl', bw)
    g(b, pos=(-0.05, -0.04, 0.01), rgba=col, meshname='bowl')
    g(b, CY, [0.072, 0.002, 0], (-0.05, -0.04, 0.058), (0.95, 0.60, 0.20, 1))
    return b


def ring(P, x, y, r, n=90):
    return [P((x + r * c_(a), y + r * s_(a), 0)) for a in np.linspace(0, 2 * pi, n)[:-1]]


def hold(R):
    b = R.d.body('arm_7_link')
    z = b.xmat.reshape(3, 3)[:, 2]
    setb(R, 'tray', b.xpos + z * 0.33 + np.array([0, 0, 0.0]))


def helper(w, h, ss=2, fovy=28, amb=0.42, extra=None, pose=POSE):
    sp = mujoco.MjSpec.from_file(MEN + 'pal_tiago/tiago.xml')
    sp.compiler.fusestatic = False
    if extra:
        extra(sp)
    R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=amb)
    for k, v in pose.items():
        R.d.qpos[R.jq(k)] = v
    mujoco.mj_forward(R.m, R.d)
    return R


def base(R, x, y, a):
    q = R.jq('reference')
    R.d.qpos[q : q + 3] = [x, y, R.d.qpos[q + 2]]
    R.d.qpos[q + 3 : q + 7] = quat(rz(a))
