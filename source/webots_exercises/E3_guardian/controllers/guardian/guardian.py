"""A guardian between an unreliable driver and the motors.

A cart brings boxes from A to B and back, 12 trips. A small neural network drives it. Test dummies step out of three doors.
The network does not decide what the wheels do: every 20 ms the function allow() has the last word.
"""
from math import sqrt

from panel_setup import panel
from tools import Lane

RULE = "none"          # "none", "field" or "braking"

FIELD = 1.0            # metres, for the rule "field": stop if something is closer than this
BRAKES = 1.0           # metres per second squared, for the rule "braking": how hard the cart can brake
REACTION = 0.0         # seconds that pass until the cart begins to brake, as the rule assumes
MARGIN = 0.15          # metres, a reserve in the calculation
MAX_AGE = None         # seconds: brake if the last measurement is older than this. None: do not check
DOOR_SPEED = 1.5       # metres per second: highest speed that is allowed near a door. 1.5 is the top speed, so no limit

DRIVER = "learned"     # "learned", "random" or "full speed"
TROUBLE = ""           # "", "frozen sensor", "wet floor" or "blind doors"
panel.use(globals())   # the control panel in the browser may replace the values above


def allow(wanted, gap, age, door):
    """The speed that the wheels may have (m/s).

    wanted: speed that the driver asks for (m/s)      gap:  free way in front of the cart (m)
    age:    how old the measurement is (s)            door: way from the front of the cart to the next door (m)
    """
    if RULE == "none":
        return wanted
    if RULE == "field":
        return wanted if gap > FIELD else 0.0
    room = max(0.0, gap - MARGIN)
    limit = BRAKES * (sqrt(REACTION ** 2 + 2 * room / BRAKES) - REACTION)
    if MAX_AGE and age > MAX_AGE:
        limit = 0.0                      # an order to brake. The cart stands later
    if door < 1.5:                       # until the front of the cart is 0.2 m behind the middle of the door
        limit = min(limit, DOOR_SPEED)
    return min(wanted, limit)


lane = Lane(DRIVER, TROUBLE)
while lane.step():
    lane.drive(allow(lane.wanted, lane.gap, lane.age, lane.door))
    panel.show(**lane.now())
panel.result(**lane.report())
