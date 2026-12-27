"""A robot waiter carries a full bowl of soup to a table. It plans a short piece, drives the first step, and plans again."""
from controller import Supervisor
from panel_setup import panel
from planner import Plan, PriceList
from tools import Cafe

WAITING = 1.0           # points per second for every metre that is still to go
SPILLING = 3.5          # points per second for strong pushes: this number times push squared
CLOSENESS = 10.0        # points per second for being close to things
LOOK_AHEAD = 2.5        # seconds: how far ahead does it plan?
PLAN_EVERY = 0.1        # seconds from one plan to the next. None: one plan at the start, never again
GRIP = 0.6              # the grip (coefficient of friction) that the plan ASSUMES for the whole floor
FLOOR = "dry"           # the real floor at the end of the counter: "dry" (grip 0.6) or "slippery" (grip 0.05)
TROLLEY = "crosses"     # a colleague rolls a trolley across the room: "none", "crosses" or "hesitates"
METHOD = "plan"         # "plan", or "simple": a movement that is calculated once, and waiting in front of the crossing
SOUPS = 1               # how many bowls, one after the other. The trolley comes at another moment each time
LUCK = 1                # another number gives other moments
panel.use(globals())    # the control panel in the browser may replace the numbers above


def watch(miss, trolley_miss, grip):
    """Is the plan still good? Asked ten times per second.
    miss: metres between the place where the plan expects the robot now and its real place.
    trolley_miss: the same for the trolley. grip: the grip that the present plan assumes (0.6 fits the dry floor, 0.05 the slippery one).
    Two answers: plan again at once (True or False)? And which grip shall the next plan assume?"""
    return False, grip


cafe = Cafe(Supervisor(), panel, FLOOR, TROLLEY, SOUPS, LUCK)
simple = cafe.finished_path(WAITING, SPILLING, CLOSENESS, GRIP) if METHOD == "simple" else None

while cafe.next_soup():
    plan, grip = None, GRIP                                       # what it learns is forgotten after each bowl
    if simple:
        simple.restart()
    while cafe.under_way():                                       # ten times per second
        robot = cafe.measure()                                    # x, y, heading, speed, turning speed
        if simple:
            cafe.drive(simple.pair(robot, cafe.trolley_now()), simple)
            continue
        again = plan is None
        if plan:
            again, grip = watch(plan.miss(robot), cafe.trolley_miss(plan), grip)
            again = again or (PLAN_EVERY is not None and plan.age * 0.1 >= PLAN_EVERY - 0.001)
        if again:
            prices = PriceList(WAITING, SPILLING, CLOSENESS, grip, cafe.way_left, cafe.things())
            plan = cafe.think(lambda: Plan(robot, prices, grip, LOOK_AHEAD, plan))
        cafe.drive(plan.next_pair(), plan)

panel.result(**cafe.report())
cafe.wait()
