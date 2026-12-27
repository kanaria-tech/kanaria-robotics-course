"""The docking of the exercise C3_1_find_the_dock without Webots, with the functions of its program: many starting places in a few seconds.
A simple model: the edges of the marker are counted in whole pixels, the wheels do not slip.

    .venv/bin/python C3/C3_part1_exercise_without_webots.py
"""
import os
from math import asin, atan2, ceil, cos, degrees, floor, hypot, sin
from statistics import median

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
PROGRAM = open(ROOT + '/webots_exercises/C3_1_find_the_dock/controllers/dock/dock.py').read()
FUNCTIONS = PROGRAM[PROGRAM.index('def where_is') : PROGRAM.index('robot = Supervisor()')]
PLACES = {3: (2.789, -0.95), 7: (2.854, 0.35)}  # as in tools.py


class Tag:
    def __init__(self, left, right, u):
        self.height_left, self.height_right, self.height, self.u = left, right, (left + right) / 2, u


def see(x, y, a, place, f=277.1):
    """The marker in the picture of 320 x 240 pixels, or None if a part of it is outside."""
    # The real detector still reads a marker that is cut off a little, with a height that is too small. So experiment 4 ends at 24 cm in Webots, not at 28
    cx, cy, edges = x + 0.10 * cos(a), y + 0.10 * sin(a), []
    for s in (0.08, -0.08):
        dx, dy = place[0] - cx, place[1] + s - cy
        ahead, left = dx * cos(a) + dy * sin(a), -dx * sin(a) + dy * cos(a)
        if ahead < 0.02:
            return None
        edges.append((160 - f * left / ahead, ceil(120 - f * 0.12 / ahead - 0.5), floor(120 + f * 0.04 / ahead - 0.5)))
    if not all(0 < u < 319 for u, _, _ in edges) or min(top for _, top, _ in edges) < 0:
        return None
    left, right = [bottom - top + 1 for _, top, bottom in edges]
    return Tag(left, right, (round(edges[0][0]) + round(edges[1][0])) / 2) if min(left, right) >= 12 else None


def run(F=277.1, TAG=0.16, USE_ANGLE=True, DOCK=7, STOP_AT=0.30, x=0.0, y=-0.45, a=0.0):
    names = dict(F=F, TAG=TAG, USE_ANGLE=USE_ANGLE, asin=asin, cos=cos, sin=sin)
    exec(FUNCTIONS, names)
    t, unseen, angles, place, end = 0.13, 0, [], PLACES[DOCK], 'lost or late'
    while t < 40:
        tag = see(x, y, a, place)
        t += 0.064
        if tag:
            unseen = 0
            forward, left, angle = names['where_is'](tag)
            angles = angles[-8:] + [angle]
            if forward < STOP_AT + 0.005:
                end = 'stopped'
                break
            ahead, side = names['aim'](forward, left, median(angles))
            seen = atan2(left, forward)  # from here on: towards() in tools.py
            direction = max(seen - 0.35, min(seen + 0.35, atan2(side, max(ahead, 0.05))))
            v, w = max(0.04, min(0.30, 0.8 * (forward - STOP_AT))), max(-0.8, min(0.8, 2 * direction))
            v = v if abs(w) < 0.7 else 0.4 * v
        else:
            unseen += 1
            v, w = (0, 0) if unseen < 200 else (0, 0.4)
        for _ in range(4):
            x, y, a = x + v * cos(a) * 0.016, y + v * sin(a) * 0.016, a + w * 0.016
    distance = hypot(place[0] - x - 0.10 * cos(a), place[1] - y - 0.10 * sin(a))
    beside, turned = abs(y - place[1]), abs(degrees(atan2(sin(a), cos(a))))
    good = abs(distance - 0.30) < 0.02 and beside < 0.03 and turned < 5
    return dict(end=end, good=good, cm=round(100 * distance), beside=round(100 * beside), turned=round(turned), seconds=round(t))


if __name__ == '__main__':
    print('1 ', run(F=200, USE_ANGLE=False))
    print('2 ', run(USE_ANGLE=False))
    print('3 ', run())
    print('4 ', run(TAG=0.24))
    print('5 ', run(DOCK=3))
    starts = [(x / 10, y / 10) for x in (-1, 0, 2) for y in range(-8, 13)]
    print('experiment 3 from', len(starts), 'other places, good parking from', sum(run(x=x, y=y)['good'] for x, y in starts))
