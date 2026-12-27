"""the courier as a MuJoCo model made of simple parts; every part is its own mocap-like body so that it can fly away (exploded view)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

HX = lambda h: tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)) + (1,)
TEAL = HX('0B8A8F')
ORG = HX('E4572E')
DARK = HX('22303C')
VIO = HX('5B51B8')
AMB = HX('F2A93B')
WHT = (0.93, 0.94, 0.95, 1)
STEEL = (0.66, 0.70, 0.74, 1)
INKc = HX('17212B')
COP = (0.80, 0.50, 0.30, 1)
GRE = (0.20, 0.55, 0.40, 1)
BX = mujoco.mjtGeom.mjGEOM_BOX


def shell(w, d, h, t):
    a = TC.box((w, d, h))
    return a


# name -> (home position, explode offset)
PARTS = {
    'plate': ((0, 0, 0.145), (0, 0, 0)),
    'wheel0': ((0.23, 0.25, 0.10), (0.03, 0.20, -0.10)),
    'wheel1': ((0.23, -0.25, 0.10), (0.03, -0.20, -0.10)),
    'wheel2': ((-0.23, 0.25, 0.10), (-0.03, 0.20, -0.10)),
    'wheel3': ((-0.23, -0.25, 0.10), (-0.03, -0.20, -0.10)),
    'motor0': ((0.23, 0.15, 0.10), (0.03, 0.03, -0.10)),
    'motor1': ((0.23, -0.15, 0.10), (0.03, -0.03, -0.10)),
    'motor2': ((-0.23, 0.15, 0.10), (-0.03, 0.03, -0.10)),
    'motor3': ((-0.23, -0.15, 0.10), (-0.03, -0.03, -0.10)),
    'battery': ((-0.14, 0, 0.21), (-0.05, 0, 0.15)),
    'board': ((0.13, 0.07, 0.175), (0.06, 0.05, 0.12)),
    'computer': ((0.13, -0.07, 0.19), (0.05, -0.04, 0.22)),
    'lidar': ((0.30, 0, 0.20), (0.17, 0, 0.05)),
    'camera': ((0.31, 0, 0.44), (0.17, 0, 0.16)),
    'posts': ((0, 0, 0.30), (0, 0, 0.30)),
    'deck': ((0, 0, 0.455), (0, 0, 0.42)),
    'box': ((-0.02, 0, 0.60), (-0.02, 0, 0.62)),
}


def build(sp, off=(0, 0, 0)):
    for n, (p, e) in PARTS.items():
        b = sp.worldbody.add_body(name=n, pos=(9, 9, 9))
        if n == 'plate':
            g(b, BX, (0.33, 0.21, 0.012), (0, 0, 0), DARK)
            [g(b, CY, (0.012, 0.013, 0), (x, y, 0.001), STEEL) for x in (-0.29, 0.29) for y in (-0.17, 0.17)]
        elif n.startswith('wheel'):
            s = 1 if PARTS[n][0][1] > 0 else -1
            q = quat(rx(pi / 2))
            g(b, CY, (0.10, 0.022, 0), (0, 0, 0), INKc, q)
            g(b, CY, (0.062, 0.024, 0), (0, 0, 0), ORG, q)
            g(b, CY, (0.018, 0.027, 0), (0, 0, 0), STEEL, q)
            for k in range(5):
                a = 2 * pi * k / 5
                g(b, CY, (0.010, 0.0255, 0), (0.040 * c_(a), 0, 0.040 * s_(a)), WHT, q)
        elif n.startswith('motor'):
            q = quat(rx(pi / 2))
            s = 1 if PARTS[n][0][1] > 0 else -1
            g(b, CY, (0.034, 0.030, 0), (0, -s * 0.02, 0), STEEL, q)
            g(b, CY, (0.036, 0.016, 0), (0, s * 0.025, 0), INKc, q)
            g(b, CY, (0.008, 0.03, 0), (0, s * 0.055, 0), STEEL, q)
            g(b, CY, (0.0345, 0.006, 0), (0, -s * 0.03, 0), COP, q)
        elif n == 'battery':
            g(b, BX, (0.095, 0.13, 0.05), (0, 0, 0), AMB)
            g(b, BX, (0.097, 0.03, 0.052), (0, 0, 0), INKc)
            g(b, BX, (0.012, 0.02, 0.01), (0.075, 0.09, 0.055), ORG)
            g(b, BX, (0.012, 0.02, 0.01), (0.075, -0.09, 0.055), INKc)
        elif n == 'board':
            g(b, BX, (0.06, 0.045, 0.004), (0, 0, 0), GRE)
            [g(b, BX, (0.010, 0.010, 0.007), (x, y, 0.009), INKc) for x in (-0.035, 0, 0.035) for y in (-0.02, 0.018)]
            g(b, CY, (0.008, 0.012, 0), (0.048, 0.03, 0.014), STEEL)
        elif n == 'computer':
            g(b, BX, (0.07, 0.055, 0.012), (0, 0, 0), VIO)
            [g(b, BX, (0.0035, 0.05, 0.013), (-0.055 + 0.0183 * k, 0, 0.024), (0.47, 0.42, 0.80, 1)) for k in range(7)]
        elif n == 'lidar':
            g(b, CY, (0.045, 0.018, 0), (0, 0, -0.012), INKc)
            g(b, CY, (0.040, 0.016, 0), (0, 0, 0.022), TEAL)
        elif n == 'camera':
            g(b, BX, (0.016, 0.075, 0.022), (0, 0, 0), INKc)
            q = quat(ry(pi / 2))
            [g(b, CY, (0.014, 0.006, 0), (0.017, y, 0), TEAL, q) for y in (-0.045, 0.045)]
            g(b, CY, (0.008, 0.006, 0), (0.017, 0, 0), STEEL, q)
        elif n == 'posts':
            [g(b, BX, (0.012, 0.012, 0.14), (x, y, 0), STEEL) for x in (-0.30, 0.30) for y in (-0.18, 0.18)]
        elif n == 'deck':
            g(b, BX, (0.33, 0.21, 0.010), (0, 0, 0), TEAL)
            [g(b, BX, (0.31, 0.006, 0.010), (0, y, 0.016), INKc) for y in (-0.19, 0.19)]
        elif n == 'box':
            g(b, BX, (0.20, 0.16, 0.125), (0, 0, 0), WHT)
            g(b, BX, (0.202, 0.162, 0.020), (0, 0, 0.085), TEAL)
            g(b, BX, (0.075, 0.162, 0.040), (0.06, 0, -0.045), AMB)
            [
                g(b, BX, (w, 0.163, 0.022), (x, 0, -0.045), INKc)
                for x, w in ((0.005, 0.004), (0.022, 0.008), (0.040, 0.004), (0.055, 0.004), (0.075, 0.009), (0.094, 0.004), (0.110, 0.006))
            ]
            g(b, BX, (0.2015, 0.05, 0.040), (0, 0.04, -0.045), AMB)
            g(b, BX, (0.075, 0.012, 0.010), (0, 0, 0.155), INKc)
            [g(b, BX, (0.010, 0.012, 0.018), (x, 0, 0.137), INKc) for x in (-0.07, 0.07)]


def place(R, k=0, M=None, sel=None, spin=0.0):
    """k: how far apart (0 = assembled, 1 = exploded); M: 4x4 pose of the robot; sel: {part: k}"""
    M = np.eye(4) if M is None else M
    for n, (p, e) in PARTS.items():
        q = k if sel is None else sel.get(n, k)
        x = np.array(p) + q * np.array(e)
        T = np.eye(4)
        T[:3, 3] = x
        if n.startswith('wheel'):
            T[:3, :3] = ry(spin)
        T = M @ T
        setb(R, n, T[:3, 3], T[:3, :3])


def anchor(n, k, M=None):
    p, e = PARTS[n]
    x = np.append(np.array(p) + k * np.array(e), 1)
    return ((np.eye(4) if M is None else M) @ x)[:3]


def robot(w, h, ss=2, fovy=28, amb=0.42, extra=None):
    sp = mujoco.MjSpec()
    sp.compiler.autolimits = True
    build(sp)
    extra(sp) if extra else None
    return Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=amb)
