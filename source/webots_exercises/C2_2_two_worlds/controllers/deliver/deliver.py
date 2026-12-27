"""A cart learns to deliver parcels: 300 trials in a simulation of 15 lines, then 6 deliveries in the test world (Webots).

Each pair (a, b) is a range. (2.0, 2.0) means: in all practice worlds the value is 2.0.
(1.0, 4.0) means: in every practice world it is a different number between 1 and 4.
"""
from panel_setup import panel
from tools import TestWorld, measure, train

MASS = (2.0, 2.0)          # kg, cart and parcel together
FRICTION = (1.0, 1.0)      # N, always against the movement
DELAY = (0.0, 0.0)         # s, from the decision to the force
MEASURE = False            # True: no training. Push the empty cart in the test world and print what it is like
SEED = 3                   # the start number of all random numbers of the training
panel.use(globals())       # the control panel in the browser may replace the numbers above

GOAL, SHELF, LIMIT, DT = 1.50, 1.65, 30.0, 0.01        # metres, metres, newtons, seconds


def simulate(kp, kd, mass, friction, delay):
    """One delivery in a practice world. Returns the time when it was away from the goal for the last time.
    A crash counts as 9 s, a cart that is too late as 6 s."""
    x = v = arrived = 0.0
    waiting = [0.0] * round(delay / DT)
    for i in range(500):
        force = max(-LIMIT, min(LIMIT, kp * (GOAL - x) - kd * v))
        waiting.append(force)
        force = waiting.pop(0)
        force -= friction * max(-1.0, min(1.0, v / 0.02))
        v += DT * force / mass
        x += DT * v
        if x > SHELF:
            return 9.0
        if abs(x - GOAL) > 0.05:
            arrived = (i + 1) * DT                     # still more than 5 cm away
    return arrived if arrived < 4.9 else 6.0           # too late: it must be there from 4.9 s to 5 s


cart = TestWorld()
if MEASURE:
    panel.result(**measure(cart))
else:
    kp, kd, practice = train(simulate, MASS, FRICTION, DELAY, trials=300, worlds=20, seed=SEED)
    panel.result(practice=practice, kp=kp, kd=kd, **cart.deliver(kp, kd))
