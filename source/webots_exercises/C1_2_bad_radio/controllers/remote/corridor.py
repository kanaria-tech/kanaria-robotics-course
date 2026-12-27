"""The corridor: a middle line with four bends and a wall on each side. You do not need to change this file."""
from math import atan2, cos, hypot, inf, sin

CENTRE = [(-0.6, 0.0), (2.0, 0.0), (3.2, 0.9), (5.0, 0.9), (6.2, 0.0), (7.4, 0.0), (8.6, -0.9), (10.4, -0.9)]       # metres
HALF = 0.55              # metres from the middle line to a wall
RADIUS = 0.17            # metres: the robot, seen from above
GOAL = 9.9               # x of the green line


def beside(points, d):
    """The line that runs at distance d to the left of a line with bends."""
    out = []
    for i, (x, y) in enumerate(points):
        a = [atan2(q[1] - p[1], q[0] - p[0]) for p, q in zip(points, points[1:])]
        first, second = a[max(0, i - 1)], a[min(i, len(a) - 1)]
        middle, k = (first + second) / 2, 1 / cos((second - first) / 2)
        out.append((x - d * k * sin(middle), y + d * k * cos(middle)))
    return out


LEFT, RIGHT = beside(CENTRE, HALF), beside(CENTRE, -HALF)
MIDDLE = list(zip(CENTRE, CENTRE[1:]))                                    # as straight pieces, from corner to corner
WALLS = list(zip(LEFT, LEFT[1:])) + list(zip(RIGHT, RIGHT[1:]))


def distance(x, y, pieces):
    """Distance from a point to the nearest of these straight pieces, in metres."""
    best = inf
    for (ax, ay), (bx, by) in pieces:
        u = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
        best = min(best, hypot(x - ax - u * (bx - ax), y - ay - u * (by - ay)))
    return best
