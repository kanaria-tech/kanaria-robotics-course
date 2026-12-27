"""Lift five things. Too little force: the thing slips. Too much: it breaks."""
from controller import Supervisor
from panel_setup import panel
from tools import Gripper

RULE = "constant"      # "constant", "formula" or "reflex"

FORCE = 10.0           # newton, for the rule "constant"
SAFETY = 1.5           # for the rule "formula": this many times the smallest force
START = 1.0            # newton, for the rule "reflex"
GAIN = 3000.0          # newton more for each metre of slip, also for "reflex"

ACCELERATION = 2.0     # m/s^2, how quickly the hand speeds up at the start
LESS_FRICTION = 0.0    # 0.2: the real things have 20% less friction than the table of the robot says
panel.use(globals())   # the control panel in the browser may replace the numbers above


def grip_force(force, slip_speed, mass, friction):
    """Called 250 times per second. Returns how hard each finger presses now, in newtons.

    force          : the force of the last time step
    slip_speed     : how fast the thing slides down between the fingers, in m/s
    mass, friction : from a table, in kg and without unit. Only "formula" uses them
    """
    if RULE == "constant":
        return FORCE
    if RULE == "formula":
        return SAFETY * mass * (9.81 + ACCELERATION) / (2 * friction)
    return max(force, START) + GAIN * slip_speed * 0.004


gripper = Gripper(Supervisor(), panel, ACCELERATION, LESS_FRICTION)
for thing in gripper.things:
    gripper.lift(thing, grip_force)
panel.result(**gripper.report())
gripper.wait()
