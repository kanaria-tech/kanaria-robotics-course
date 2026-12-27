"""The way of the tea: four rows and three turns, one point every centimetre. You do not need to change this file."""
from math import cos, hypot, pi, sin


def build():
    x, y, a, points = 0.0, 0.0, 0.0, [(0.0, 0.0)]
    for length, turn in ((4.0, 0), (0.5, 180), (4.0, 0), (0.5, -180), (4.0, 0), (0.5, 180), (4.0, 0)):
        steps = round(abs(turn) * pi / 180 * length / 0.01) if turn else round(length / 0.01)   # in turns: length = radius
        da = turn * pi / 180 / steps if turn else 0.0
        dl = abs(da) * length if turn else 0.01
        for _ in range(steps):
            a += da / 2
            x, y = x + dl * cos(a), y + dl * sin(a)
            a += da / 2
            points.append((round(x, 4), round(y, 4)))
    return points


PATH = build()
# round things beside the way: x, y, radius, kind
THINGS = [(0.7, 0.5, 0.20, "table"), (2.0, 0.5, 0.20, "table"), (3.3, 0.5, 0.15, "person"),
          (0.7, 1.5, 0.15, "person"), (2.0, 1.5, 0.20, "table"), (3.3, 1.5, 0.20, "table"),
          (0.7, 2.5, 0.20, "table"), (2.0, 2.5, 0.15, "person"), (3.3, 2.5, 0.20, "table"),
          (1.3, -0.5, 0.20, "table"), (2.7, -0.5, 0.15, "person"), (1.3, 3.5, 0.15, "person"), (2.7, 3.5, 0.20, "table")]
ROOM = (-1.1, 5.1, -1.0, 4.0)        # the walls: from x, to x, from y, to y


def off_the_line(x, y):
    """Distance to the nearest part of the whole green line: four rows and three half circles with a radius of 0.5 m."""
    rows = [hypot(x - min(max(x, 0.0), 4.0), y - row) for row in range(4)]
    turns = [abs(hypot(x - cx, y - cy) - 0.5) for cx, cy in ((4, 0.5), (0, 1.5), (4, 2.5)) if (x > 4 if cx else x < 0)]
    return min(rows + turns)


def nearest(path, x, y, start):
    """Index of the path point that the cart has reached: the closest one, but only a little way ahead of the last one.
    So it never jumps back. It is made for steering. For the distance to the line use off_the_line."""
    window = range(start, min(start + 60, len(path)))
    return min(window, key=lambda i: hypot(path[i][0] - x, path[i][1] - y))


def point_ahead(path, start, x, y, distance):
    """The first path point behind the nearest one that is at least this far away from the cart."""
    for i in range(start, len(path)):
        if hypot(path[i][0] - x, path[i][1] - y) >= distance:
            return path[i]
    dx, dy = path[-1][0] - path[-6][0], path[-1][1] - path[-6][1]        # past the end: prolong the last line
    k = distance / hypot(dx, dy)
    return path[-1][0] + k * dx, path[-1][1] + k * dy
