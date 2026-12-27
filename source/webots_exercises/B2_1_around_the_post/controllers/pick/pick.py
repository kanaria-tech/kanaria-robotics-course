"""Bring six parts from the grey tray to the teal tray. A post stands in the way."""
from panel_setup import panel
from tools import Cell, planner

ROUTE = "straight"        # "straight", "via" or "planner"
ELBOW = "left"            # "left" or "right": two ways to reach the same point
VIA = (36, -100)          # degrees: shoulder and elbow of the point in between
MARGIN = 0.02             # metres: the planner keeps more than this distance from the post
SPEED = 180               # degrees per second, for the fastest joint
WAIT = 0.25               # seconds between "suction on" and lifting
CAMERA_ERROR = 0.000      # metres: how much the camera is typically wrong, in x and in y
SEED = 7                  # another whole number: other camera errors of the same size
POST = (0.40, 0.00)       # metres: where the post stands (x, y). The planner is told, too
panel.use(globals())      # the control panel in the browser may replace the numbers above


def route(start, goal):
    """A list of joint positions (shoulder, elbow) in degrees, from start to goal."""
    if ROUTE == "via":
        return [start, VIA, goal]
    if ROUTE == "planner":
        return planner(start, goal, MARGIN)
    return [start, goal]


cell = Cell(panel, ELBOW, SPEED, CAMERA_ERROR, SEED, POST)
while cell.parts_left():
    seen = cell.look()                       # 1  where is the next part?
    above_part = cell.inverse(seen)          #    which joint angles reach it?
    above_box = cell.inverse(cell.free_place())
    if cell.move(route(cell.joints(), above_part)):          # 2  go there
        cell.lower()                                         # 3  down
        cell.suction(True, WAIT)                             # 4  grip
        cell.lift()                                          # 5  up
        if cell.move(route(cell.joints(), above_box)):       # 6  transport
            cell.lower()                                     # 7  down
            cell.suction(False, 0.05)                        # 8  let go
            cell.lift()                                      # 9  up
    cell.next_part()
panel.result(**cell.report())
cell.wait()
