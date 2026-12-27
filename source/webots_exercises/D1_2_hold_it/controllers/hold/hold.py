"""Six flat things, two fingers. Where should the hand take them?"""
from controller import Supervisor
from panel_setup import panel
from tools import THINGS, Hand, candidates

ANGLE = 0.0            # marks lost for each degree that a finger presses crooked
ARM = 0.0              # marks lost for each mm between the heavy middle and the line between the fingers
ROOM = 0.0             # marks won for each mm between a finger and the next corner, up to 20 mm
FRICTION = 0.5         # rubber on wood, about
FORCE = 15.0           # newton, the push that the program orders for each finger (the plan: the real one is not measured)
ERROR = 0.0            # mm, the hand arrives this much beside the plan. Above 0: nearer to you, below 0: farther away
NUMBER = 400           # how many random grasps are looked at for each thing
SET = 0                # which random grasps. 1, 2, 3: other sets
panel.use(globals())   # the control panel in the browser may replace the numbers above


def score(g):
    """How good is this grasp? The one with the highest score is tried.

    g.angle : degrees. How crooked does the worse one of the two fingers press? 0 is perfect
    g.arm   : mm. How far is the heavy middle (the centre of mass) from the line between the fingers?
    g.room  : mm. How far is the next corner from the fingers? 40 for a round thing
    g.width : mm. How far apart are the fingers?
    """
    return -ANGLE * g.angle - ARM * g.arm + ROOM * min(g.room, 20)


hand = Hand(Supervisor(), panel, FRICTION, FORCE, ERROR)
for i, (name, node, mass, outline, middle) in enumerate(THINGS):
    grasps = candidates(outline, middle, NUMBER, seed=100 * SET + i)
    hand.try_it(i, grasps, max(grasps, key=score, default=None))
panel.result(**hand.report())
hand.wait()
