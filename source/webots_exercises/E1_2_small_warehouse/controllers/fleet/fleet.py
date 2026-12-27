"""The fleet manager of a small warehouse: who fetches what, and which way?"""
from panel_setup import from_above, panel
from tools import Hall, steps

ROBOTS = 8            # 1 to 24 robots
JOBS = "nearest"      # who gets the next box:  "turn"  "nearest"  "auction"  "best"
PATHS = "blind"       # "blind": the shortest way, and wait if a robot is there   "booked": cells are reserved in advance
ONE_WAY = False       # True: every road has one direction   "old": the signs of last year, with a mistake
ORDERS = 4            # random number: another one gives other orders
panel.use(globals())  # the control panel in the browser may replace the values above


def bid(robot, box):
    """How expensive is this box for this robot? The lowest bid wins the auction. Only used if JOBS = "auction".
    robot.free_at   the cell where this robot will be free        box.shelf   the cell where the box stands
    robot.free_in   estimated steps until then, without           box.age     steps since it was ordered
                    waiting and detours. 0: it is free now        steps(a, b) steps from cell a to cell b"""
    return steps(robot.free_at, box.shelf)


hall = Hall(ROBOTS, JOBS, PATHS, ONE_WAY, ORDERS)
from_above(hall)
while hall.step():
    hall.give_jobs(bid)
    hall.move()
    panel.show(**hall.now())
from_above(hall)      # the map in the panel shows the robots at the end
panel.result(**hall.report())
