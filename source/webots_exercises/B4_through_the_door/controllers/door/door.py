"""A robot with wheels, an upper body and an arm opens a door and drives through it."""
from panel_setup import panel
from tools import DoorRobot, report

MOVE = "both"           # who moves? "arm": the wheels stand still. "wheels": the arm stays stiff. "both"
DOOR = "push"           # "push": the door opens away from the robot. "pull": it opens towards the robot
CLOSER = 30             # N: the door closer pushes back with this force at the handle. The hand must push more to set the door in motion
LEAN = 0.0              # m: how far the upper body leans against the push (0 to 0.15)
FIRST = "door"          # what comes first if both are not possible: "door" or "balance"?
FRICTION = 0.8          # grip of the floor. Dry: 0.8. Wet and soapy: 0.15
COMFORT = 0.60          # m: the wheels keep the hand this far in front of the shoulder
FOLLOW = 4.0            # 1/s: how strongly the wheels correct this distance
SPEED = 0.25            # m/s: how fast the hand moves along its circle
TRY = 0                 # 0: start, door and floor as planned. 1, 2, 3 ...: a little different each time
panel.use(globals())    # the control panel in the browser may replace the numbers above

WEIGHT = 40 * 9.81      # N, the whole robot
HEIGHT = 1.0            # m, the hand pushes at this height


def wheels(reach):
    """Wanted speed of the wheels in m/s. reach: how far the hand is in front of the shoulder (m)."""
    return FOLLOW * (reach - COMFORT)


def allowed_push(centre):
    """The largest slow push (N) that does not tip the robot. centre: from the centre of mass to the wheels over which it would tip (m)."""
    centre = 0.20       # m, from the middle of the robot to its wheels
    return WEIGHT * centre / HEIGHT


robot = DoorRobot(DOOR, CLOSER, FRICTION, LEAN, TRY)
robot.take_the_handle()
while robot.step():
    panel.show(**robot.numbers())
    most = 0.9 * allowed_push(robot.centre) if FIRST == "balance" else 150      # N. 0.9: a reserve of 10 %
    if robot.door_is_open():
        robot.go_through(0.4, most)                     # the wheels drive on, the hand holds the door
    elif MOVE == "wheels":
        gives_way = robot.stiff_arm(most)               # True: the hand pushes as hard as it may
        robot.drive(0 if gives_way else robot.side * SPEED)     # side: +1 for a push door, -1 for a pull door
    else:
        robot.drive(wheels(robot.reach) if MOVE == "both" else 0)
        robot.lead_the_door(SPEED, most)                # the hand follows the circle of the handle

panel.show(**robot.numbers())                           # the last step
panel.result(**report(robot))
