"""Cart, sensor and display. You do not need to change this file.

The sensor is made bad on purpose. Do not read the numbers here before you have measured them yourself.
"""
import random
import statistics
import sys

from panel import circle, line, text
from panel_setup import STOPS, panel

START = 1.20                 # metres from the sensor to the wall at the start of a run


class Sensor:
    """The perfect sensor of the simulator, spoiled like a real one."""

    def __init__(self, robot):
        self.device = robot.getDevice("distance")
        self.device.enable(int(robot.getBasicTimeStep()))

    def restart(self, seed, truth=START):
        """New random numbers. Returns 61 measurements from the time before, when the cart was standing still at this distance."""
        self.random, self.truth = random.Random(seed + 1000), truth
        before = [self.measure() for _ in range(67)]
        self.random, self.late = random.Random(seed), before[61:]      # six measurements are still on their way: 60 ms
        return before[:61]

    def read(self):
        """What the sensor says now, in metres. It is the measurement of 60 ms ago."""
        self.truth = self.device.getValue()
        self.late.append(self.measure())
        return self.late.pop(0)

    def measure(self):
        value = self.truth + 0.035 + self.random.gauss(0, 0.015)
        if self.random.random() < 0.03:                      # dust in front of the lens
            value -= self.random.uniform(0.15, 0.5)
        return round(value, 3)                               # in steps of 1 mm


class Drive:
    def __init__(self, robot, brakes):
        self.robot, self.dt, self.brakes = robot, int(robot.getBasicTimeStep()), brakes
        self.motor, self.position = robot.getDevice("drive"), robot.getDevice("position")
        self.position.enable(self.dt)
        self.motor.setPosition(float("inf"))
        self.motor.setVelocity(0)
        self.step()

    def gap(self):
        """The true distance between the sensor and the wall."""
        return START - self.position.getValue()

    def step(self):
        """One time step. False if the gap is below 2 mm: this counts as a crash."""
        if self.robot.step(self.dt) == -1:
            sys.exit()
        return not self.gap() < 0.002

    def move_to(self, x):
        self.motor.setAcceleration(-1)
        self.motor.setVelocity(1.5)
        self.motor.setPosition(x)
        while abs(self.position.getValue() - x) > 0.0005:
            self.step()
        for _ in range(20):
            self.step()

    def back_to_start(self):
        self.move_to(0.0)

    def go(self, speed):
        self.motor.setPosition(float("inf"))
        self.motor.setVelocity(speed)

    def stop(self):
        """Brake. Returns the true distance to the wall, or 0.0 after a crash."""
        self.motor.setAcceleration(self.brakes)
        self.motor.setVelocity(0)
        for _ in range(100):
            if not self.step():
                self.motor.setAcceleration(-1)               # no limit any more: it stands still at once
                for _ in range(50):
                    self.step()
                return 0.0
        return self.gap()


def calibrate(drive, sensor, seed):
    """1000 measurements while standing still. Ten more at the beginning are not used: a real cart may still tremble after it has stopped."""
    drive.move_to(START - 0.50)
    sensor.restart(seed, drive.gap())
    values = []
    while len(values) < 1010:
        drive.step()
        values.append(sensor.read())
        panel.show(truth=100 * sensor.truth, measured=100 * values[-1])
    values = [1000 * v for v in values[10:]]
    mean, median = statistics.mean(values), statistics.median(values)
    print("True distance: 500 mm.  1000 measurements while standing still:")
    print(f"  mean              {mean:6.0f} mm")
    print(f"  median            {median:6.0f} mm")
    print(f"  standard deviation{statistics.stdev(values):6.0f} mm")
    print(f"  smallest, largest {min(values):6.0f} mm, {max(values):.0f} mm")
    return {"still": f"mean {mean:.0f} mm, median {median:.0f} mm"}


def report(stops):
    """Prints the result and returns it for the table of the control panel. A crash counts as 0 mm.
    It is rounded only here, once, so that the console and the panel show the same numbers."""
    mm = [1000 * s for s in stops]
    crashes = mm.count(0)
    if crashes == len(mm):
        print(f"Crashes: {crashes} of {len(mm)}. There is no stop to measure.")
        return {"crashes": f"{crashes} of {len(mm)}"}
    average, spread = round(statistics.mean(mm)), round(statistics.stdev(mm))
    print("Stopped at (mm from the wall): " + "  ".join("CRASH" if s == 0 else f"{s:.0f}" for s in mm))
    print(f"Average {average} mm, target 100 mm.  Spread {spread} mm.  Crashes: {crashes} of {len(mm)}.")
    return {"average": average, "spread": spread, "crashes": f"{crashes} of {len(mm)}"}


class Board:
    """Left: the present drive. Right: where the cart stopped, one row for each drive."""

    def __init__(self, robot):
        self.d = d = robot.getDevice("board")
        self.w, self.h, self.row = d.getWidth(), d.getHeight(), None
        d.setFont("Arial", 13, True)
        self.x1 = 500
        self.clear_left()
        d.setColor(0xF1F4F6)
        d.fillRectangle(self.x1 - 10, 0, self.w - self.x1 + 10, self.h)
        d.setColor(0xE4572E)
        d.fillRectangle(self.x1 + 20, 30, 6, 160)
        d.setColor(0x2E9E5B)
        d.fillRectangle(self.column(0.10) - 1, 30, 3, 160)
        d.drawText("10 cm", self.column(0.10) - 17, self.h - 24)
        d.setColor(0x5F6E7B)
        d.drawText("wall", self.x1 + 12, self.h - 24)
        d.drawText("where it stopped, 10 drives", self.x1 + 120, 8)
        self.stops = [line([(0, 0), (0, 22)], "ink", 5), text(-3, 11, "wall"), line([(10, 0), (10, 22)], "ok", 3), text(10, 23.5, "10 cm", "ok")]
        panel.draw(STOPS, self.stops)

    def column(self, metres):
        return int(self.x1 + 26 + min(metres, 0.60) * 500)

    def clear_left(self):
        d = self.d
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.x1 - 9, self.h)
        for text, colour, x in (("truth", 0x0B8A8F, 12), ("measured", 0x7F8C98, 62), ("your estimate", 0xE4572E, 146)):
            d.setColor(colour)
            d.drawText(text, x, 8)

    def plot(self, i, truth, measured, guess):
        if i != self.row:
            self.row = i
            self.clear_left()
        d = self.d
        for value, colour, size in ((measured, 0x9AA6B0, 3), (truth, 0x0B8A8F, 2), (guess, 0xE4572E, 2)):
            d.setColor(colour)
            y = int(self.h - 12 - (self.h - 44) * max(0.0, min(value, 1.3)) / 1.3)
            d.fillRectangle(int(12 + 360 * (START - truth)), y, size, size)
        panel.show(truth=100 * truth, measured=100 * measured, guess=100 * guess, cart=100 * truth if truth < 0.6 else None, row=20 - 2 * i)

    def mark(self, i, distance):
        d = self.d
        d.setColor(0xE4572E if distance == 0 else 0x17212B)
        d.fillOval(self.column(distance), 38 + 16 * i, 5, 5)
        self.stops.append(circle(min(100 * distance, 59), 20 - 2 * i, 0.7, "act" if distance == 0 else "ink"))
        panel.draw(STOPS, self.stops)
        panel.show(stop=100 * distance, truth=None, measured=None, guess=None, cart=None)      # the way back is not part of the curves
