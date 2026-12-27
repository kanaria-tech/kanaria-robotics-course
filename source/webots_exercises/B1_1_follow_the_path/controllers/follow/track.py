"""The path: straight lines and quarter circles, one point every centimetre. You do not need to change this file."""
from math import cos, pi, sin


def build():
    x, y, a, points = 0.0, 0.0, 0.0, [(0.0, 0.0)]
    for length, turn in ((2.6, 0), (0.4, 90), (0.5, 0), (0.3, 90), (0.9, 0), (0.3, -90), (0.6, 0),
                         (0.25, 90), (0.35, 0), (0.25, 90), (0.25, -90), (0.35, 0), (0.35, 90), (0.95, 0)):
        if turn == 0:
            steps, dl, da = round(length / 0.01), 0.01, 0.0
        else:                                          # here "length" is the radius of the curve
            arc = length * abs(turn) * pi / 180
            steps = round(arc / 0.01)
            dl, da = arc / steps, turn * pi / 180 / steps
        for _ in range(steps):
            x += dl * cos(a + da / 2)
            y += dl * sin(a + da / 2)
            a += da
            points.append((x, y))
    return points


PATH = build()
