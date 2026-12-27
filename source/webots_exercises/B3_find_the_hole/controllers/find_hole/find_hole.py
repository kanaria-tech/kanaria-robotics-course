"""Put a pin into a hole that nobody can see. The camera is typically 2 mm wrong in each direction, so the hand has to feel its way.

Only for the simulation: this program is not made for a real robot. README.md says what is missing."""
from math import cos, pi, sin, sqrt

from controller import Supervisor
from panel_setup import panel
from tools import Hand

PATTERN = "none"            # "none": press where the camera says. "spiral": search. "mine": your own function
LINE_DISTANCE = 1.5         # mm between two lines of the spiral
SPEED = 20                  # mm/s: about how fast the goal of the search moves
PRESS = 10                  # N: how hard the hand presses the pin down
STIFFNESS = 5000            # N/m: the hand is a spring to the side. A larger value gives more force for the same error
RADIUS = 5.0                # mm: the spiral ends this far from its start
LOOKS = 1                   # so many times the camera may look at each hole
CAMERA_ERROR = 2.0          # mm: typical error of the camera to the right and to the front, each (standard deviation)
TILT = 0.0                  # degrees: how crooked the pin sits in the hand
WRIST = "stiff"             # "stiff", "soft, turns at the hand" or "soft, turns at the tip"
LUCK = 1                    # another number: other camera errors
MY_WAY = 60.0               # mm: after this way your own search ends (only for "mine")
panel.use(globals())        # the control panel in the browser may replace the numbers above


def spiral(way):
    """Where should the pin be after about this way (mm)? x and y in mm, seen from the place that the camera reported."""
    angle = sqrt(4 * pi * way / LINE_DISTANCE)
    radius = LINE_DISTANCE * angle / (2 * pi)
    return radius * cos(angle), radius * sin(angle)


def my_pattern(way):
    """Your own search instead of the spiral. way grows from 0 to MY_WAY. Return x and y in mm, as spiral() does.
    Start near 0, 0, because the pin starts there, and do not jump. This line to the right and to the left is a bad one."""
    x = (way + RADIUS) % (4 * RADIUS)
    return min(x, 4 * RADIUS - x) - RADIUS, 0.0


def length_of_search():
    """After this way (mm) the search is over."""
    if PATTERN == "spiral":
        return pi * RADIUS ** 2 / LINE_DISTANCE         # the area of the search, divided by the distance between the lines
    return MY_WAY if PATTERN == "mine" else 0.5 * SPEED  # without a search: press for half a second


hand = Hand(Supervisor(), panel, STIFFNESS, TILT, WRIST, LUCK)

for pin in range(20):
    for look in range(LOOKS):
        hand.look(pin, look, CAMERA_ERROR)                  # the camera reports a place, with an error
        hand.go_above()
        if not hand.down_until_contact(PRESS):
            hand.stop("It feels no block.")                 # the program ends here
        way, end, x, y = 0.0, length_of_search(), 0.0, 0.0
        while hand.depth < 2 and way < end:                 # 2 mm deep: the hole is found
            way = min(way + SPEED * hand.dt, end)
            if PATTERN != "none":
                x, y = spiral(way) if PATTERN == "spiral" else my_pattern(way)
            hand.press(x, y, PRESS)
        result = hand.push_in(PRESS) if hand.depth >= 2 else "missed"
        if not hand.let_go_and_lift(result):
            hand.stop("The pin does not come out.")         # the program ends here
        if result != "missed":
            break                                           # in or stuck: go on with the next pin

panel.result(**hand.report())
hand.hold()
