"""Two calculations for the exercise B2_1_around_the_post (README of the exercise, notes of deck B2_1), without Webots.
1. What do the sharp corners of the path cost a real arm?
The arm of the exercise changes its direction at a corner of the path at once. A real arm has to stop there, or to round the corner.
This script takes the planner of the exercise, calculates the ways for all six parts, and compares three arms with 180 degrees per second
and 900 degrees per second squared in each joint.
2. How many of six parts arrive with a bad camera, on average of 1,000 series of errors?

    .venv/bin/python B2/B2_part1_exercise_calculations.py
"""
import os
import random
import sys
import types
from math import atan2, cos, degrees, pi, radians, sin

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.modules['controller'] = types.SimpleNamespace(Supervisor=object)  # the tools of the exercise, outside Webots
sys.path.insert(0, ROOT + '/webots_exercises/B2_1_around_the_post/controllers/pick')
sys.path.insert(0, ROOT + '/B2')
import tools
from B2_part1_time_along_a_path import fastest, rest_to_rest, rounded

SPEED, ACC, MARGIN, STEP = 180, tools.ACCELERATION, 0.02, 0.016
MEASURED = 2.651  # seconds per part in the exercise. What is not a long way (down, suction, up, down, letting go, up) stays the same for all


def inverse(x, y):
    c = (x * x + y * y - tools.L1**2 - tools.L2**2) / (2 * tools.L1 * tools.L2)
    elbow = -atan2((1 - c * c) ** 0.5, c)
    shoulder = atan2(y, x) - atan2(tools.L2 * sin(elbow), tools.L1 + tools.L2 * cos(elbow))
    return degrees((shoulder + pi) % (2 * pi) - pi), degrees(elbow)


def place(i, side):  # the six places on the grey (-1) and the teal (1) tray
    u, v, a = (i % 2 - 0.5) * 0.07, (i // 2 - 1) * 0.07, radians(50 * side)
    return inverse(0.42 * cos(a) + u * cos(a) - v * sin(a), 0.42 * sin(a) + u * sin(a) + v * cos(a))


def sharp(path):
    """The arm of the exercise: speeds up and brakes along the whole path, does not care about corners."""
    total, way, v, n = sum(tools.far(a, b) for a, b in zip(path, path[1:])), 0.0, 0.0, 0
    while total - way > 0.05:
        v = min(SPEED, v + ACC * STEP, (2 * ACC * max(0, total - way)) ** 0.5)
        way = min(total, way + max(v, 1) * STEP)
        n += 1
    return (n + 3) * STEP


def stops(path):
    """An arm that stands still at each corner. The joint that has to turn more decides about the time."""
    return sum(rest_to_rest(tools.far(a, b), SPEED, ACC) for a, b in zip(path, path[1:])) + 3 * STEP


def curves(path):
    """Each corner becomes a curve, as large as the margin allows (else the arm stops there). Then the fastest movement along this path."""
    total = 0
    for piece in rounded(path, lambda K: all(tools.free(a, b, MARGIN) for a, b in zip(K, K[1:])), w=40, tries=25, less=0.8):
        dense = [piece[0]]
        for a, b in zip(piece, piece[1:]):
            n = max(1, int(np.abs(b - a).max() / 0.5))
            dense += [a + (b - a) * k / n for k in range(1, n + 1)]
        assert min(tools.clearance(q) for q in dense) > MARGIN - 1e-4
        total += fastest(dense, SPEED, ACC)[0][-1]
        at_corners.append(len(piece))
    return total + 3 * STEP


at_corners, ways = [], 0
for name, time in (('sharp corners, as in the exercise', sharp), ('a stop at each corner', stops), ('rounded corners', curves)):
    here, total = inverse(*tools.HOME), 0
    for i in range(6):
        for goal in (place(i, -1), place(i, 1)):
            total += time(tools.planner(here, goal, MARGIN))
            here = goal
    if time is sharp:
        rest = MEASURED - total / 6
    print(f'{name}: {total / 6 + rest:.2f} s per part')
print('stops that stay with rounded corners:', len(at_corners) - 12)

for error in (0.003, 0.005, 0.010):
    delivered = []
    for seed in range(1, 1001):
        r = random.Random(seed)  # as in the exercise: the same numbers for the same SEED
        delivered.append(sum((r.gauss(0, error) ** 2 + r.gauss(0, error) ** 2) ** 0.5 < tools.CUP for _ in range(6)))
    print(f'camera error {1000 * error:.0f} mm: {sum(delivered) / 1000:.1f} of 6 parts on average, from {min(delivered)} to {max(delivered)}')
