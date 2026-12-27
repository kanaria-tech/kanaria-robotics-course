"""Drive towards a wall and stop 10 cm in front of it. Ten times.

The distance sensor of this cart is noisy, late and wrong. Read its data sheet in the README.
"""
from statistics import median

from controller import Supervisor
from panel_setup import panel
from tools import Board, Drive, Sensor, calibrate, report

SPEED = 0.5            # m/s
FILTER = "none"        # "none", "mean" or "median"
WINDOW = 1             # how many of the last measurements the filter uses, 1 or more
OFFSET = 0.0           # metres: how much the sensor shows too much
DELAY = 0.0            # seconds: how old the filtered value is
CALIBRATE = False      # True: stand still 50 cm in front of the wall and measure
SEED = 0               # another number gives other noise and other dust
panel.use(globals())   # the control panel in the browser may replace the values above

TARGET = 0.10          # metres
BRAKES = 2.0           # m/s²


def estimate(measurements, speed):
    """How far away is the wall NOW?  measurements: the oldest first, the newest last."""
    values = measurements[-WINDOW:]
    if FILTER == "mean":
        d = sum(values) / len(values)
    elif FILTER == "median":
        d = median(values)
    else:
        d = values[-1]
    return d - OFFSET - speed * DELAY


robot = Supervisor()
drive, sensor, board = Drive(robot, BRAKES), Sensor(robot), Board(robot)

if CALIBRATE:
    panel.result(**calibrate(drive, sensor, 10 * SEED))
else:
    stops = []
    for i in range(10):
        drive.back_to_start()
        measurements = sensor.restart(10 * SEED + i)             # it has measured while the cart was standing
        drive.go(SPEED)
        while drive.step():                                      # as long as there is no crash
            value = sensor.read()
            measurements.append(value)
            distance = estimate(measurements, SPEED)
            board.plot(i, sensor.truth, value, distance)
            if distance <= TARGET + SPEED ** 2 / (2 * BRAKES):   # the braking distance
                break
        stops.append(drive.stop())
        board.mark(i, stops[-1])
    panel.result(**report(stops))
