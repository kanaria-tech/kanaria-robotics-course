"""One controller, three loads. Three identical arms hold their hands out. Each carries a different load, and all get the same push."""
from math import cos, radians

from controller import Supervisor
from panel_setup import panel
from tools import Rack

KP = 20.0                  # Nm per rad     : pulls back to the target
KI = 40.0                  # Nm per rad s   : makes a torque from the error that has added up
KD = 3.0                   # Nm s per rad   : brakes
STRENGTH = 1.0             # multiplies all three. 2.0: every correction is twice as strong
DELAY = 0.02               # seconds: how old the measured angle is
MOTOR = 12.0               # Nm, the motor cannot do more
LOADS = (0.0, 0.5, 1.0)    # kg in the three hands. The controller does not know them
PUSH = 10.0                # newtons on each hand, at a right angle to the arm, for 0.1 s
TARGET = 0.0               # degrees, 0 is horizontal, 90 is straight up
panel.use(globals())       # the control panel in the browser may replace the numbers above


def correct(error, speed, total):
    """The correction in Nm. error: angle that is missing (rad). speed: rad/s. total: the sum, the error added up over time (rad s)."""
    return STRENGTH * (KP * error + KI * total - KD * speed)


rack = Rack(Supervisor(), panel, LOADS, TARGET, DELAY, PUSH)

while rack.step():
    for arm in rack.arms:
        angle = arm.angle()                                   # DELAY seconds old, as from a slow sensor
        error = radians(TARGET) - angle
        torque = correct(error, arm.speed(), arm.total)
        torque += 1.2 * 9.81 * 0.30 * cos(angle)              # holds the arm itself. The load is unknown
        if abs(torque) < MOTOR:                               # no windup: the sum waits
            arm.total += error * rack.dt                      # while the motor is at its limit
        arm.drive(max(-MOTOR, min(MOTOR, torque)))
    panel.show(**rack.now())

panel.result(**rack.report())
rack.wait()
