"""The scene of lecture C3, part 1: the living room of C3_shared_textured_room.py with a yellow cup on the table.
A robot stands at the table. Its camera has 640 x 480 pixels and an opening angle of 60 degrees (f = 554 pixels).
Seen from this camera the middle of the cup is at (0.05, -0.12, 0.74) m: the three numbers that lecture A2 used.

from C3_part1_scene import *     gives R3 (now with the cup), near(q) = camera at the table, CUP, HC, P_CUP, F_
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import C3_shared_textured_room as T
from C3_shared_textured_room import *

TOP = 0.758  # height of the table top
HC = 0.12  # height of the cup in metres
CUP = np.array([2.62, 0.50, TOP])  # foot of the cup in the room
MID = CUP + [0, 0, HC / 2]  # its middle
P_CUP = np.array([0.05, -0.12, 0.74])  # its middle, seen from the camera at the table: right, down, forward
W0, H0, FOV_X = 640, 480, 60
F_ = W0 / 2 / math.tan(math.radians(FOV_X / 2))  # 554.26 pixels
FOV_Y = 2 * math.degrees(math.atan(H0 / 2 / F_))
YAW, PITCH = 0.08, math.radians(-15)  # viewing direction of the camera at the table
YEL = (0.95, 0.66, 0.23, 1)


def cup(sp):
    """the cup, and no white mug of the old room"""
    for q in sp.worldbody.geoms:
        if abs(q.pos[0] - 2.75) < 1e-6 and abs(q.pos[1] - 0.80) < 1e-6:
            q.pos = [2.9, 0.85, -3.0]
    m = cup_mesh()
    m.apply_scale(HC / 0.09)
    mesh(sp, 'cup', m)
    e = g(sp.worldbody, meshname='cup', pos=tuple(CUP), rgba=YEL, quat=quat(rz(math.radians(-60))))
    e.name = 'cup'


class R3(T.R3):
    def __init__(s, w, h, fovy, ss=1, extra=None, **k):
        def ex(sp):
            cup(sp)
            if extra:
                extra(sp)

        super().__init__(w, h, fovy, ss, extra=ex, **k)
        s.cup = mujoco.mj_name2id(s.m, mujoco.mjtObj.mjOBJ_GEOM, 'cup')


def axes_cam(yaw=YAW, pitch=PITCH):
    """columns: right, down, forward of the camera in the room"""
    f = np.array([c_(yaw) * c_(pitch), s_(yaw) * c_(pitch), s_(pitch)])
    r = np.array([s_(yaw), -c_(yaw), 0])
    return np.column_stack([r, np.cross(f, r), f])


EYE = MID - axes_cam() @ P_CUP  # place of the camera


def near(q, dx=0.0):
    """camera at the table; dx moves it to the right (metres)"""
    A = axes_cam()
    e = EYE + A[:, 0] * dx
    return q.look(e, e + A[:, 2])


def pix(p, f=F_, c=(W0 / 2, H0 / 2)):
    """room point -> pixel of the camera at the table, and its distance forward"""
    v = axes_cam().T @ (np.asarray(p, float) - EYE)
    return c[0] + f * v[0] / v[2], c[1] + f * v[1] / v[2], v[2]


def room_png():
    """the room, seen from the door: 960 x 600 pixels, f = 643. Made once, used by several scripts"""
    f = '/tmp/robotics/C3/room.png'
    if not os.path.exists(f):
        q = R3(960, 600, 50, 2)
        q.look(np.array([0, 0, 0.62]), np.array([1.0, 0.02, 0.60]))
        cv2.imwrite(f, q.rgb()[..., ::-1])
    return f


def near_npz():
    """camera at the table: colour, depth, which object (1 = cup), and the second picture 12 cm to the right"""
    f = '/tmp/robotics/C3/near.npz'
    if not os.path.exists(f):
        q = near(R3(W0, H0, FOV_Y, 2))
        im = q.rgb()
        o = near(R3(W0, H0, FOV_Y, 1))
        z, s = o.depth(), o.seg()
        r = near(q, 0.12).rgb()
        np.savez(f, im=im, z=z, cup=s == o.cup, right=r)
    return dict(np.load(f))


if __name__ == '__main__':
    print('camera at', EYE.round(3), 'middle of the cup at', MID, 'pixel', np.round(pix(MID), 2), 'f', round(F_, 1), 'fov y', round(FOV_Y, 2))
    room_png()
    near_npz()
