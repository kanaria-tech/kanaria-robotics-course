"""A1 - The first loop.  Sense, think, act, again and again."""
from controller import Supervisor
from panel_setup import panel
from tools import Judge

STOP_AT = 0.5                                 # metres: turn if something is closer than this
CRUISE = 4.0                                  # wheel speed in rad/s (max 6.67)
DELAY = 0                                     # 20: use a scan that is 20 steps (1.28 s) old
RIGHT_WHEEL = 1.0                             # 0.97: the right wheel is 3 % slower than it should be
BOXES = True                                  # False: an empty room
ROOM = 0                                      # 1 to 10: the boxes stand in other places
LIST_DEVICES = False                          # True: print the names of all sensors and motors
SECONDS = 120                                 # length of the test
panel.use(globals())                          # the control panel in the browser may replace the numbers above

robot = Supervisor()                          # a robot that may also start the simulation again
STEP = 64                                     # one turn of the loop, in ms

lidar = robot.getDevice("LDS-01")             # the only sensor we use today
lidar.enable(STEP)

left = robot.getDevice("left wheel motor")    # the two actuators
right = robot.getDevice("right wheel motor")
for motor in (left, right):
    motor.setPosition(float("inf"))           # speed mode, not position mode
    motor.setVelocity(0.0)

judge = Judge(robot, BOXES, ROOM)             # watches from above and measures
if LIST_DEVICES:
    for i in range(robot.getNumberOfDevices()):
        print(robot.getDeviceByIndex(i).getName())
scans = []                                    # the last 200 scans, the newest one first

while robot.step(STEP) != -1 and robot.getTime() < SECONDS:
    # SENSE: 360 distances, one per degree, from behind over the left side to the front; the middle is between 179 and 180
    scans = [lidar.getRangeImage()] + scans[:199]
    scan = scans[min(DELAY, len(scans) - 1)]  # 0: the newest scan. 20: the scan from 20 steps ago
    ahead = min(scan[160:200])                # the closest of the 40 in front

    # THINK: is something close in front of me?
    if ahead < STOP_AT:
        l, r = 1.5, -1.5                      # turn on the spot
    else:
        l, r = CRUISE, CRUISE                 # drive forward

    # ACT: two numbers leave the program and become motion
    left.setVelocity(l)
    right.setVelocity(RIGHT_WHEEL * r)

    judge.watch(ahead, "turns" if l != r else "drives")

left.setVelocity(0)
right.setVelocity(0)
panel.result(**judge.report())
