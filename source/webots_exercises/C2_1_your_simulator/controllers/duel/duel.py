"""Your own simulator in ten lines, next to the physics engine of Webots.

Two balls fall from the same height. The grey one is moved by Webots, the orange one by step() below.
"""
from panel_setup import panel
from tools import Referee

METHOD = "explicit"    # which speed moves the ball?  "explicit": the old one.  "semi": the new one
DT = 0.004             # seconds, the time step of YOUR simulator (Webots uses 0.004)
K = 2000.0             # N/m, how hard the floor pushes back
D = 0.0                # Ns/m, damping: it takes energy out of the bounce (much damping needs a smaller DT)
START_SPEED = 0.0      # m/s, negative: both balls are thrown down
FLOOR = 10.0           # metres, thickness of the floor under your ball
panel.use(globals())   # the control panel in the browser may replace the numbers above

MASS, RADIUS, G = 1.0, 0.1, 9.81


def step(z, v, dt):
    """One time step: height z of the centre and speed v, now -> a moment later."""
    force = -MASS * G                                  # 1. add up the forces
    depth = RADIUS - z                                 #    how deep is the ball in the floor?
    if 0 < depth < FLOOR + RADIUS:
        force += K * depth - D * v
    if METHOD == "explicit":                           # 2. take a small step: here the OLD speed v moves the ball
        return z + dt * v, v + dt * force / MASS
    v = v + dt * force / MASS                          #    "semi": first the new speed, and then it moves the ball
    return z + dt * v, v


referee = Referee(DT, START_SPEED, FLOOR)
referee.play(step)
panel.result(**referee.report())
