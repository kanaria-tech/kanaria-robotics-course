"""A robot carries a load on a mast, drives to the green line and brakes.

Before you run it: at which braking do the back wheels leave the ground?
"""
from controller import Supervisor
from panel_setup import panel
from tools import RUN_UP, Robot

HEIGHT = 0.8            # m, the middle of the load above the ground
LOAD = 5.0              # kg
SHIFT = 0.0             # m, load moved forwards (+) or backwards (-)
SPEED = 1.5             # m/s
BRAKE = 3.0             # m/s^2, how hard the robot is told to brake
SLOPE = 0               # degrees, the track goes downhill (minus: uphill)

BASE = 10.0             # kg, the body with motors and battery, its centre is 0.10 m high
WHEELS = 2.0            # kg, all four together, centre 0.06 m high
FRONT = 0.15            # m, from the middle of the robot to the front axle
G = 9.81                # m/s^2
panel.use(globals())    # the control panel in the browser may replace the first six numbers


def limit(load_height):
    """The braking at which the back wheels lift, in m/s^2. This is the formula of the lecture."""
    mass = BASE + WHEELS + LOAD
    height = (BASE * 0.10 + WHEELS * 0.06 + LOAD * load_height) / mass     # centre of mass
    forward = LOAD * SHIFT / mass
    return G * (FRONT - forward) / height


robot = Robot(Supervisor(), panel, limit, HEIGHT, LOAD, SHIFT, SPEED, SLOPE)
speed = 0.0
while robot.step():
    if robot.before_the_line():
        speed = min(SPEED, speed + RUN_UP * robot.dt)      # speed up gently, with 1.5 m/s^2
    else:
        speed = max(0.0, speed - BRAKE * robot.dt)
    robot.drive(speed)
panel.result(**robot.report(BRAKE))
robot.wait()
