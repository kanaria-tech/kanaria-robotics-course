"""Bookworm, a small robot that carries books. Choose its parts, look at the budgets, and let it drive before you buy anything."""
from panel_setup import panel
from tools import Bookworm, report

MOTOR = "plastic"       # "plastic", "slow", "middle" or "fast"
WHEEL = 65              # mm, diameter: 65, 80 or 120
BATTERY = "cells"       # "cells", "pack7", "pack11" or "lead"
COMPUTER = "small"      # "small": a microcontroller. "linux": a small computer with Linux
GUIDE = "count"         # "count": the robot counts the turns of its wheels. "tape": it follows a tape on the floor
TASK = "short"          # "short": 2 m on the flat floor. "whole": 6 m with a ramp
SPEED = 0.35            # m/s: the target. A weak motor stays below it
START = 1.0             # s: in this time the program raises the target from 0 to SPEED. 0: full power at once
ROBOT = 0               # 0: exactly as on paper. 1, 2, 3 ...: robots with unequal parts, all from the same list
SICK = 0                # 0: your own robot. 1 to 6: a robot of another group with one fault. Then the lines from MOTOR to ROBOT are not used
TEST = "drive"          # "drive", "battery", "one wheel", "wheels up", "push", "sensor", or "rule" for experiment 9
ANSWER = "?"            # what is wrong with it? "battery plug", "small wheel", "counter plug", "loose wheel", "tight gears", "sensor plug"
LEFT = 1.000            # correction: how large is the left wheel, compared with the number in the program?
RIGHT = 1.000           # and the right wheel?
panel.use(globals())    # the control panel in the browser may replace the numbers above


def strong_enough(needed, stall, needed_turns, turns):
    """Can this motor drive up the ramp with 0.35 m/s?   (Your turn: experiment 9. Test it with TEST = "rule")
    needed: Nm that one wheel needs on the ramp.     stall: Nm of the motor when somebody holds the shaft.
    needed_turns: rpm of the wheel at 0.35 m/s.      turns: rpm of the motor without load.
    stall and turns are the numbers of the data sheet, already changed to the voltage of your battery.
    Nothing else is judged: not the price, not the start, not a wheel that is held, not whether the plugs and voltages fit."""
    return stall > needed


def steering(robot):
    """How fast shall the robot turn (rad/s, + is to the left)?"""
    if GUIDE == "tape" and robot.sees_tape:
        turn = 60 * robot.tape                                  # tape: m, + the tape is to the left of the sensor
    else:
        turn = -4 * robot.side - 3 * robot.heading              # side (m) and heading (rad): calculated from the wheels
    return max(-1.5, min(1.5, turn))


def speed_now(robot):
    """Stop in front of the table. The table is 40 cm away from the sensor when the robot stands on the line."""
    return SPEED if robot.distance > 0.40 + 0.20 * SPEED else 0.0


robot = Bookworm(MOTOR, WHEEL, BATTERY, COMPUTER, GUIDE, TASK, SPEED, START, ROBOT, SICK, TEST, LEFT, RIGHT, panel)
while robot.step():
    if robot.awake:                                             # the computer works, and it is time for the next decision (50 times per second)
        robot.drive(speed_now(robot), steering(robot))
    panel.show(**robot.numbers())
panel.result(**report(robot, ANSWER, strong_enough))
