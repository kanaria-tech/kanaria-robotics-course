"""Clean the whole room with a brush that is 30 cm wide. How long does it take, and what is left over?"""
from math import hypot  # for your own next_lane()

from controller import Supervisor
from panel_setup import panel
from tools import Cleaner, lanes, nearest_lane, report

PLAN = "random"         # "random": straight on, then turn somewhere at the wall. "lanes": lanes, one after the other.
                        # "yours": lanes in the order of your next_lane(). "nearest": always the nearest one first (our solution)
DIRECTION = 90          # degrees: 0 = lanes from left to right, 90 = lanes from bottom to top
SPACING = 0.30          # metres from one lane to the next. The brush is 0.30 wide
EDGES = False           # True: after the lanes once along all walls
POSITION_ERROR = 0.0    # metres: each lane lies up to this far beside its place, because the robot does not know its position exactly
SECONDS = 300           # then the battery is empty
LUCK = 4                # start of the random numbers: another number, other turns by chance and other errors
panel.use(globals())    # the control panel in the browser may replace the values above


def next_lane(todo, x, y):
    """Experiment 3: which lane comes next? todo is the list of the lanes that are left, each one is ((x, y), (x, y)).
    The robot stands at x, y. Give back one of the lanes, and first the end at which the robot shall begin.
    Do not change todo: the program below takes the lane out of the list."""
    return todo[0]


robot = Supervisor()
cleaner = Cleaner(robot, panel, SECONDS, POSITION_ERROR, LUCK)

if PLAN == "random":
    while cleaner.alive():
        cleaner.straight_on()               # until something is in the way
        cleaner.turn_somewhere()
else:
    todo = lanes(DIRECTION, SPACING)
    while todo and cleaner.alive():
        if PLAN == "lanes":
            a, b = todo[0]
        elif PLAN == "nearest":
            a, b = nearest_lane(todo, cleaner.x, cleaner.y)
        else:
            a, b = next_lane(todo, cleaner.x, cleaner.y)
        todo.remove(tuple(sorted((a, b))))  # an error here: next_lane() gave back a lane that is not in the list
        a, b = cleaner.wrong_place(a, b)    # only with POSITION_ERROR
        cleaner.go(a)                       # the way to the lane, around corners if necessary
        cleaner.line(b)                     # the lane itself
    if EDGES:
        cleaner.along_the_walls()

panel.result(**report(cleaner, panel))
cleaner.wait()
