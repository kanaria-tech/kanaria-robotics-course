"""Tea time. You say what should be true at the end. The planner finds out how.

planner.py : the search, 60 lines      domain.py : what the robot knows about the kitchen
"""
from panel_setup import panel
from tools import Kitchen

GOAL = ["teabag in cup", "hot water in cup"]

ELBOW = False         # True: the robot can close a door with its elbow, with a full hand
SURPRISE = False      # True: the cup is not where the robot believes it is
REPLAN = False        # True: if a step fails, look around and plan again
GUESTS = 1            # 2 or 3 guests: only plan, do not drive. The goal is then tea for everybody
PLAN_FILE = ""        # for example "forgot.txt" from the folder plans: a plan that somebody else has made
CHECK = True          # False: start with the plan from the file, even if the checker says that it cannot work
panel.use(globals())  # the control panel in the browser may replace the values above

kitchen = Kitchen(panel, GOAL, GUESTS, ELBOW, SURPRISE)

steps = kitchen.read(PLAN_FILE, CHECK) if PLAN_FILE else kitchen.think()
while steps and GUESTS == 1:
    action = steps.pop(0)
    if not kitchen.do(action) and REPLAN:         # the step failed
        kitchen.look_around()
        steps = kitchen.think()
panel.result(**kitchen.report())
kitchen.stay()
