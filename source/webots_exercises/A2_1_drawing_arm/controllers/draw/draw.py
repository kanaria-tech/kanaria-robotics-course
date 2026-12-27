"""Teach an arm to draw: inverse kinematics with two joints."""
from math import acos, atan2, cos, pi, sin

from controller import Supervisor
from panel_setup import panel
from tools import Arm

L1 = 0.20               # metres: length of link 1 in the program. The real link always has 0.20
L2 = 0.15               # metres: length of link 2 in the program. The real link always has 0.15
ELBOW = 1               # 1 or -1: which of the two answers?
CENTRE = (0.22, 0.0)    # metres: middle of the drawing, seen from the shoulder. x: forwards, y: to the left
SECONDS = 20.0          # time for the whole drawing
panel.use(globals())    # the control panel in the browser may replace the numbers above


def fk(q1, q2):
    """Forward kinematics: joint angles in, hand position out."""
    x = L1 * cos(q1) + L2 * cos(q1 + q2)
    y = L1 * sin(q1) + L2 * sin(q1 + q2)
    return x, y


def ik(x, y):
    """Inverse kinematics: hand position in, joint angles out (or None)."""
    c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    if abs(c2) > 1 + 1e-12:
        return None                                  # an arm with the lengths L1 and L2 cannot reach this point
    q2 = ELBOW * acos(max(-1.0, min(1.0, c2)))       # exactly at the edge, rounding can give 1.0000000000000002
    q1 = atan2(y, x) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))
    return q1, q2


def drawing(s):
    """The picture: s runs from 0 to 1, the result is a point (x, y) on the paper, in metres."""
    t = 2 * pi * s
    u = 16 * sin(t) ** 3                             # a heart
    v = 13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)
    return CENTRE[0] + 0.005 * v, CENTRE[1] - 0.005 * u


arm = Arm(Supervisor(), drawing, ik)

for s in arm.steps(SECONDS):                         # first the way to the start point, then s goes from 0 to 1
    x, y = drawing(s)
    arm.move(ik(x, y))                               # no answer: lift the pen and wait
    hand = fk(*arm.angles())                         # where is the pen? Ask the sensors, then use forward kinematics
    arm.compare((x, y), hand)

panel.result(**arm.report())
