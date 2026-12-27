"""What does each sensor miss? A cart drives past seven objects and looks at each of them with a laser, an ultrasonic
sensor and a camera. Behind the objects stands a white wall, 1.42 m away from the sensors."""
from controller import Supervisor
from panel_setup import panel
from tools import Survey, camera_sees_something, set_board, set_light

RULE = "laser"             # which rule of the function obstacle decides?
NEAR = 1.2                 # metres: something that is closer than this is an obstacle
SPEED = 0.5                # m/s
BOARD_ANGLE = 40           # degrees: how far the blue board is turned away
DARK = False               # True: switch the lamp off
panel.use(globals())       # the control panel in the browser may replace the values above


def obstacle(laser, ultrasonic, camera):
    """Is something standing in front of the wall? True: "stop". It is only an answer: this cart drives on.
    laser, ultrasonic : distance in metres
    camera            : True if the picture differs from the empty wall
    """
    rules = {
        "laser": laser < NEAR,
        "ultrasonic": ultrasonic < NEAR,
        "camera": camera,
        "laser or ultrasonic": laser < NEAR or ultrasonic < NEAR,
        "laser and ultrasonic": laser < NEAR and ultrasonic < NEAR,
        "laser or ultrasonic or camera": laser < NEAR or ultrasonic < NEAR or camera,
        "my own rule": False,              # write your rule here
    }
    return rules[RULE]


robot = Supervisor()
STEP = int(robot.getBasicTimeStep())       # 16 ms
drive, position = robot.getDevice("drive"), robot.getDevice("position")
laser, ultrasonic, camera = robot.getDevice("laser"), robot.getDevice("ultrasonic"), robot.getDevice("camera")
for device in (position, laser, ultrasonic, camera):
    device.enable(STEP)
set_board(robot, BOARD_ANGLE)
set_light(robot, not DARK)
survey = Survey(robot.getDevice("map"), BOARD_ANGLE)

for i in range(5):                         # wait until all sensors have measured
    robot.step(STEP)
drive.setPosition(5.75)
drive.setVelocity(SPEED)

while robot.step(STEP) != -1:
    x = position.getValue()
    if x > 5.70:                           # the end of the way
        panel.result(**survey.report())
        break
    d_laser = laser.getRangeImage()[2]     # the middle one of five rays
    d_ultra = ultrasonic.getValue()
    seen = camera_sees_something(camera)
    stop = obstacle(d_laser, d_ultra, seen)
    survey.add(x, d_laser, d_ultra, seen, stop)
    panel.show(**survey.view())
