"""Follow the green line with pure pursuit: always steer towards a point some way ahead on the path."""
from math import cos, hypot, sin

from controller import Supervisor
from panel_setup import panel
from tools import Board, Pilot, ending, nearest, point_ahead, report, sharpest_bend
from track import PATH

SPEED = 0.4             # m/s
LOOKAHEAD = 0.30        # metres: how far ahead is the point that we steer to?
LOOKAHEAD_TIME = 0.0    # seconds: adds speed * time to the lookahead
SIDE_LIMIT = None       # m/s^2: planned push to the side in the bends of the line. 0.5: it brakes before them. None: never
DELAY = 0.15            # seconds: how old the answer of the position service is
panel.use(globals())    # the control panel in the browser may replace the numbers above


def pure_pursuit(x, y, heading, goal):
    """Curvature (1/m) of the circle that leads from the robot to the goal. Positive: to the left."""
    dx, dy = goal[0] - x, goal[1] - y
    side = -sin(heading) * dx + cos(heading) * dy       # the goal, seen by the robot: how far to the left?
    return 2 * side / hypot(dx, dy) ** 2


robot = Supervisor()
pilot, board = Pilot(robot, DELAY), Board(robot)
index, log, speed, end = 0, [], SPEED, None

while not end and pilot.step():
    x, y, heading = pilot.pose()                        # where am I? (DELAY seconds old, as on a real robot)
    index = nearest(PATH, x, y, index)
    lookahead = LOOKAHEAD + LOOKAHEAD_TIME * speed
    goal = point_ahead(PATH, index, x, y, lookahead)
    curvature = pure_pursuit(x, y, heading, goal)
    bend = sharpest_bend(PATH, index, 0.6)              # 1/m, the sharpest bend within the next 60 cm
    speed = SPEED if SIDE_LIMIT is None else min(SPEED, (SIDE_LIMIT / bend) ** 0.5)
    pilot.drive(speed, speed * curvature)               # m/s forwards, rad/s to the left
    log.append(pilot.truth(PATH))                       # time, x, y, distance from the line: measured now, not late
    board.plot(log, goal)
    panel.show(x=log[-1][1], y=log[-1][2], distance=round(100 * log[-1][3], 2), speed=speed, lookahead=lookahead)
    end = ending(PATH, log)                             # "lost", "arrived", or None: the drive goes on

pilot.drive(0, 0)
panel.result(**report(log, end))
pilot.wait()
