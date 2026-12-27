"""A0 - Where will the pencil stop?  Two walks, one after the other, and a loop that improves a guess."""
from math import cos, hypot, radians, sin
from controller import Supervisor
from my_pencil import my_pencil
from panel_setup import panel
from paper import Paper, checked

ANGLES = (0, 90)                              # degrees: shoulder and elbow. Plus is a turn to the left. The loop starts here, too
LINKS = (20, 15)                              # centimetres: shoulder to elbow, elbow to pencil
AXES = 0                                      # degrees: the red and the green axis of the paper are turned to the left
MISTAKE = (0, 0)                              # degrees: each joint turns this much too far, and the program does not know it
TREMBLE = 0.0                                 # degrees: the usual error of one reading of an angle (standard deviation)
READINGS = 1                                  # the arm takes the mean of so many readings
TRIES = 1                                     # how many times it goes to the same place
SEARCH = False                                # True: the loop below looks for the angles that bring the pencil to TARGET
TARGET = (10, 20)                             # centimetres: x along the red axis, y along the green one
STEP = 3.0                                    # the step size of the loop: how strongly each round turns the joints
WALK = "ours"                                 # "mine": calculate with the function in my_pencil.py
CLOSE = 0.1                                   # centimetres: the loop stops when the gap is smaller (only here, not in the panel)
ROUNDS = 100                                  # or after so many rounds (only here, not in the panel)
panel.use(globals())                          # the control panel in the browser may replace the numbers above


def our_pencil(q1, q2, l1, l2):
    """Walk along the first link, then along the second one. The angles add up along the arm."""
    x = l1 * cos(radians(q1)) + l2 * cos(radians(q1 + q2))
    y = l1 * sin(radians(q1)) + l2 * sin(radians(q1 + q2))
    return x, y


def gap(q1, q2):
    """How far is the calculated place of the pencil from the target, in centimetres?"""
    x, y = pencil(q1, q2, *LINKS)
    return hypot(goal[0] - x, goal[1] - y)


def improve(q1, q2):
    """Calculate the gap for one degree more and one degree less at each joint. This gives two slopes.
    Then turn both joints against their slopes. Nobody checks here whether the new gap is really smaller."""
    slope1 = (gap(q1 + 1, q2) - gap(q1 - 1, q2)) / 2      # centimetres for each degree
    slope2 = (gap(q1, q2 + 1) - gap(q1, q2 - 1)) / 2
    far = gap(q1, q2)                                     # far away: a large turn. Close: a small one
    return q1 - STEP * far * slope1, q2 - STEP * far * slope2


pencil = checked(my_pencil) if WALK == "mine" else our_pencil
q1, q2 = ANGLES
paper = Paper(Supervisor(), panel, our_pencil)            # the paper always shows the real pencil

if SEARCH:
    goal = paper.aim(TARGET, CLOSE)           # the target, measured along axes that are not turned
    for turn in range(ROUNDS + 1):            # round 0 is the start
        far = gap(q1, q2)
        paper.show(q1, q2, far)
        if far < CLOSE or turn == ROUNDS:     # close enough, or enough rounds
            break
        q1, q2 = improve(q1, q2)
else:
    paper.says(*pencil(q1, q2, *LINKS))       # where the program expects the pencil
    for n in range(TRIES):
        paper.go(q1 + MISTAKE[0], q2 + MISTAKE[1], TREMBLE, READINGS)

if WALK == "mine":
    paper.compare(pencil)                     # six checks, printed below the results
panel.result(**paper.report())
