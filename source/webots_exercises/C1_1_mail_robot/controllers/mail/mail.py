"""The mail robot: five nodes that only know topics, not each other. This program starts them, like a launch file.

  laser_driver --/scan--> navigator --/cmd_vel--> base_driver --/odom--> navigator
                  '-----> mapper (draws the map)          vision (reads signs, slowly)
"""
import tinyros as ros
from navigator import Navigator
from panel_setup import panel
from tools import World

STOP_AT = 0.6             # metres, measured from the laser in the middle of the robot
SPEED = 1.0               # m/s
VISION_TIME = 0.0         # seconds that the vision node needs for one picture (one per second)
VISION_ALONE = False      # True: the vision node gets a worker of its own
LASER_DIES_AT = None      # for example 6.0: the laser driver stops for ever at this time. None: never
WATCHDOG = None           # for example 0.3: no command for 0.3 s means stop. None: no watchdog
USE_STAMP = True          # the mapper asks: where was the robot WHEN the scan was taken?
panel.use(globals())      # the control panel in the browser may replace the numbers above

world = World(USE_STAMP, WATCHDOG)
world.start_drivers()     # base_driver and laser_driver, with a worker of their own
world.start_mapper()      # with a worker of its own

worker, second_worker = ros.Executor(), ros.Executor()
navigator = Navigator(worker, STOP_AT, SPEED)
vision = ros.Node("vision", second_worker if VISION_ALONE else worker)
vision.create_timer(1.0, lambda: None, cost=VISION_TIME)

world.run([worker, second_worker], LASER_DIES_AT)
panel.result(**world.report(navigator))
world.wait()
