"""Hold an arm against gravity: one joint and a PID controller."""
from math import cos, radians, sin      # sin: for a target that moves

from controller import Supervisor
from panel_setup import panel
from tools import Arm

KP = 20.0               # Nm per rad: how stiff?
KI = 0.0                # Nm per rad and second: how much memory?
KD = 0.0                # Nm for each rad per second: how much brake?
GRAVITY = False         # True: add the torque that carries the weight
MASS = 1.2              # kg: the mass of the arm in the program
EVERY = 1               # the program looks at the arm in every 1st, 2nd, 25th ... time step of 2 ms
TARGET = 0.0            # degrees: 0 is horizontal, -90 is hanging down
MAX_TORQUE = 12.0       # Nm: the program never asks for more. The motor cannot do more than 12
LOAD = 0.0              # kg: a load on the real arm that the program does not know
SECONDS = 6.0           # time until the report
panel.use(globals())    # the control panel in the browser may replace the numbers above

LEVER = 0.30            # metres from the joint to the centre of mass


def target(t):
    """Where should the arm be, t seconds after the start? The answer is in radians."""
    return radians(TARGET)


arm = Arm(Supervisor(), target, LOAD, SECONDS)
dt = EVERY * arm.dt                                  # seconds between two looks at the arm
old = arm.angle
p = i = d = weight = wish = 0.0                      # torques in Nm
memory = 0.0                                         # Nm: what I has added up so far

while arm.step():
    if arm.steps % EVERY == 0:
        error = target(arm.time) - arm.angle         # radians
        speed = (arm.angle - old) / dt               # radians per second
        old = arm.angle

        if KI == 0:
            memory = 0.0                             # without I there is no memory
        p = KP * error                               # pulls to the target
        i = memory                                   # carries what is missing
        d = -KD * speed                              # brakes
        weight = MASS * 9.81 * LEVER * cos(arm.angle) if GRAVITY else 0.0
        wish = p + i + d + weight

        if abs(wish) < MAX_TORQUE:                   # while the motor is at its limit, stop adding up
            memory += KI * error * dt                # grows as long as an error stays, and acts from the next look on
    torque = max(-MAX_TORQUE, min(MAX_TORQUE, wish))
    arm.push(torque)
    panel.show(p=p, i=i, d=d, weight=weight, torque=torque, **arm.view())
    if arm.time_is_over():
        panel.result(**arm.report())                 # the controller goes on, so the arm stays up
