from math import cos, sin, pi, radians
import numpy as np

# one row per joint: a [m], d [m], alpha [rad]
UR5E = [(0, .1625, pi/2), (-.425, 0, 0), (-.3922, 0, 0),
        (0, .1333, pi/2), (0, .0997, -pi/2), (0, .0996, 0)]

def link(q, a, d, al):
    c, s, ca, sa = cos(q), sin(q), cos(al), sin(al)
    return np.array([[c, -s*ca,  s*sa, a*c],
                     [s,  c*ca, -c*sa, a*s],
                     [0,    sa,    ca,   d],
                     [0,     0,     0,   1]])

T = np.eye(4)
for q, row in zip([30, -60, 80, -110, -90, 0], UR5E):
    T = T @ link(radians(q), *row)
print(T[:3, 3].round(3))
