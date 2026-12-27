"""real contact physics: UR5e + Robotiq 2F-85 brings three blocks into a box"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B2_shared_arm_kinematics import *
import pickle

sp = ursp()
w = sp.worldbody
solid(g(w, BX, [0.62, 0.55, 0.01], (0.36, 0.02, -0.01), FLOOR))
sp.option.timestep = 0.002
P = [(0.45, -0.30), (0.55, -0.19), (0.62, -0.33)]
YAW = [0.3, -0.25, 0.5]
COL = [OC, TC, VC]
B0 = np.array([0.50, 0.27])
S = 0.0225
for i, ((x, y), a) in enumerate(zip(P, YAW)):
    b = w.add_body(name=f'b{i}', pos=(x, y, S + 0.0002), quat=quat(rz(a)))
    b.add_freejoint()
    solid(g(b, BX, [S, S, S], (0, 0, 0), COL[i]), 0.12)
H = 0.05
T_ = 0.006
for sx, sy, hx, hy in ((1, 0, T_, 0.13), (-1, 0, T_, 0.13), (0, 1, 0.17, T_), (0, -1, 0.17, T_)):
    solid(g(w, BX, [hx, hy, H / 2], (B0[0] + sx * 0.17, B0[1] + sy * 0.13, H / 2), WOOD))
solid(g(w, BX, [0.17, 0.13, 0.004], (B0[0], B0[1], 0.004), (0.62, 0.36, 0.17, 1)))
A = Arm(ursp())
q0 = np.radians([-60, -95, 95, -90, -90, 0])
q0 = A.ik(np.radians([190, -95, 95, -90, -90, 10]), np.array([0.42, -0.02, 0.33]), DOWN)
print(np.degrees(q0).round())
m = sp.compile()
d = mujoco.MjData(m)
arm = [
    m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)]
    for n in ('shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint', 'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint')
]
d.qpos[arm] = q0
d.ctrl[:6] = q0
mujoco.mj_forward(m, d)
seq = []
q = q0
tl = []
t = 0.0


def move(p, R, T, lab, grip, lin=False):
    """joint move or straight line, returns samples"""
    global q, t
    n = int(T / 0.002)
    p0, R0 = A.fk(q)
    q1 = A.ik(q, np.array(p), R)
    q1 = q1
    q1 = (q1 - q + pi) % (2 * pi) - pi + q
    qs = []
    if lin:
        c = q.copy()
        for k in range(1, n + 1):
            u = quintic(k / n)
            c = A.ik(c, p0 + (np.array(p) - p0) * u, R)
            qs.append(c)
    else:
        qs = [q + (q1 - q) * quintic(k / n) for k in range(1, n + 1)]
    seq.append((qs, grip, lab, t, t + T))
    q = qs[-1]
    t += T


def wait(T, lab, grip):
    global t
    seq.append(([q] * int(T / 0.002), grip, lab, t, t + T))
    t += T


for i, ((x, y), a) in enumerate(zip(P, YAW)):
    R = rz(a + pi / 2) @ DOWN
    gx, gy = B0 + np.array([(-0.09, 0, 0.09)[i], (0.02, -0.02, 0.03)[i]])
    R2 = rz(pi / 2) @ DOWN
    if i == 0:
        wait(0.4, 'look', 0)
    move((x, y, 0.14), R, 1.0, 'move', 0)
    move((x, y, 0.022), R, 0.55, 'approach', 0, True)
    wait(0.35, 'grip', 255)
    move((x, y, 0.16), R, 0.5, 'retreat', 255, True)
    move((gx, gy, 0.17), R2, 1.0, 'transport', 255)
    move((gx, gy, 0.045), R2, 0.45, 'lower', 255, True)
    wait(0.3, 'release', 0)
    move((gx, gy, 0.17), R2, 0.4, 'retreat', 0, True)
move((0.42, -0.02, 0.33), DOWN, 0.9, 'move', 0)
wait(0.3, 'done', 0)
fi = [i for i in range(m.nu) if 'fingers' in m.actuator(i).name][0]
LOG = []
k = 0
for qs, gr, lab, a, b in seq:
    for c in qs:
        d.ctrl[:6] = c
        d.ctrl[fi] = gr
        mujoco.mj_step(m, d)
        if k % 25 == 0:
            LOG.append((d.time, lab, d.qpos.copy()))
        k += 1
ok = [bool(abs(d.body(f'b{i}').xpos[0] - B0[0]) < 0.17 and abs(d.body(f'b{i}').xpos[1] - B0[1]) < 0.13) for i in range(3)]
print('in the box', ok, [d.body(f'b{i}').xpos.round(3).tolist() for i in range(3)], 'total', round(d.time, 2))
pickle.dump(dict(log=LOG, seq=[(l, a, b) for _, _, l, a, b in seq]), open((ROOT + '/B2/intermediate/pick.pkl'), 'wb'))
from collections import defaultdict

T = defaultdict(float)
[T.__setitem__(l, T[l] + b - a) for _, _, l, a, b in seq]
print({k: round(v, 2) for k, v in T.items()})
