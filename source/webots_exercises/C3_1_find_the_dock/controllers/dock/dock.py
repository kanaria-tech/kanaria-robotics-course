"""Find the charging station with a camera and park 30 cm in front of it.

The camera gives pixels. The robot needs metres. Between them stand two numbers: F and TAG.
"""
from math import asin, cos, sin
from statistics import median

from controller import Supervisor
from panel_setup import panel
from tools import Board, Drive, find_tags, report, set_light

F = 200.0              # focal length in pixels. Only a guess!
TAG = 0.16             # metres: edge of the black square
DOCK = 7               # the number of the marker that we look for
STOP_AT = 0.30         # metres in front of the marker
USE_ANGLE = False      # True: come in along the middle line of the marker, not from the side
LIGHT = 1.0            # 1.0 = day, 0.0 = night
panel.use(globals())   # the control panel in the browser may replace the numbers above


def where_is(tag):
    """From pixels to metres. forward, left: place of the marker. angle: how far it is turned away from us."""
    forward = F * TAG / tag.height
    left = (160 - tag.u) / F * forward
    left_edge, right_edge = F * TAG / tag.height_left, F * TAG / tag.height_right
    angle = asin(max(-1.0, min(1.0, (left_edge - right_edge) / TAG)))
    return forward, left, angle


def aim(forward, left, angle):
    """The point to which the robot steers next, in metres (ahead, to the left)."""
    if not USE_ANGLE or forward > 1.5:                    # far away the angle is too uncertain
        return forward, left
    way = forward * cos(angle) - left * sin(angle)        # our distance from the marker, measured along its middle line
    way -= 0.30                                           # aim at the point of this line that is 30 cm nearer to the marker
    return forward - way * cos(angle), left + way * sin(angle)


robot = Supervisor()
drive, board = Drive(robot, DOCK), Board(robot)
set_light(robot, LIGHT)
angles, seen, unseen, parked = [], False, 0, False
while drive.step() and drive.time < 40:
    tags = find_tags(drive.picture())
    dock = next((t for t in tags if t.number == DOCK), None)
    if dock:
        seen, unseen = True, 0
        forward, left, angle = where_is(dock)
        angles = angles[-8:] + [angle]
        angle = median(angles)                            # a small marker gives angles that jump (C3.6): the middle one of nine
        board.show(drive, tags, f"marker {DOCK}: {forward:.2f} m")
        panel.show(calculated=forward, height=dock.height, angle=57.3 * angle, **drive.truth(forward, left))
        parked = forward < STOP_AT + 0.005
        if parked:
            break
        drive.towards(aim(forward, left, angle), (forward, left), forward - STOP_AT)
    else:
        unseen += 1
        board.show(drive, tags, "not seen")
        panel.show(calculated=None, height=None, angle=None, **drive.truth())
        if unseen < 200:                                  # wait for 13 s: perhaps somebody walks through the picture
            drive.stop()
        else:
            angles = []                                   # these angles are too old now
            drive.turn(0.4)                               # turn on the spot and search
drive.stop()
panel.result(**report(drive, seen, unseen > 0, parked))
drive.wait()
