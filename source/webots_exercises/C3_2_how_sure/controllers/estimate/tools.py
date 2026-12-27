"""The robot, the beacons, the picture and the score. You do not need to change this file."""
import random
import sys
from math import atan2, cos, hypot, pi, sin, sqrt

from controller import Supervisor
from panel_setup import draw_ellipses

BEACONS = [(-3.0, -2.0), (3.0, -2.0), (3.0, 2.0), (-3.0, 2.0)]
RADIUS, HALF_AXLE = 0.04, 0.10       # metres. The right wheel of the world has 0.0402, and the program does not know it
STEP = 96                            # milliseconds between two answers of the beacons
# The drive: seconds, speed in m/s, turning in rad/s. This is half a lap. The estimate does not steer the robot.
PLAN = [(6.0, 0.5, 0.0), (1.885, 0.5, 0.8333), (2.4, 0.5, 0.0), (1.885, 0.5, 0.8333)]
TRUTH, ESTIMATE, ELLIPSE = 0x0B8A8F, 0xE4572E, 0x5B51B8


class World:
    def __init__(self, reflections, seed):
        self.robot, self.time, self.beacon = Supervisor(), 0.0, 0
        self.reflections, self.random = reflections, random.Random(seed)
        self.motors = [self.robot.getDevice(side + " motor") for side in ("left", "right")]
        self.encoders = [self.robot.getDevice(side + " encoder") for side in ("left", "right")]
        for motor, encoder in zip(self.motors, self.encoders):
            motor.setPosition(float("inf"))
            motor.setVelocity(0)
            encoder.enable(STEP)
        self.robot.step(STEP)
        self.robot.step(STEP)
        self.old = [encoder.getValue() for encoder in self.encoders]

    def step(self):
        """Drives on for one step. False when the minute is over."""
        if self.time > 60 - STEP / 2000:
            return False
        t = self.time % sum(part[0] for part in PLAN)
        for seconds, speed, turning in PLAN:
            if t < seconds:
                break
            t -= seconds
        self.motors[0].setVelocity((speed - HALF_AXLE * turning) / RADIUS)
        self.motors[1].setVelocity((speed + HALF_AXLE * turning) / RADIUS)
        self.time += STEP / 1000
        if self.robot.step(STEP) == -1:
            sys.exit()
        return True

    def wheels(self):
        """How far the robot drove in the last step, as the wheels say: metres forward, radians to the left."""
        new = [encoder.getValue() for encoder in self.encoders]
        left, right = [(a - b) * RADIUS for a, b in zip(new, self.old)]
        self.old = new
        return (left + right) / 2, (right - left) / (2 * HALF_AXLE)

    def distance(self):
        """One beacon after the other answers: its number, and the distance with a random error of 10 cm."""
        self.beacon = (self.beacon + 1) % 4
        x, y, _ = self.truth()
        bx, by = BEACONS[self.beacon]
        d = hypot(x - bx, y - by) + self.random.gauss(0, 0.10)
        detour, longer = self.random.random() < 0.12, self.random.uniform(0.6, 2.0)
        return self.beacon, d + (longer if self.reflections and detour else 0)

    def truth(self):
        """The real place, from the simulator: x, y, direction. The filter must not use it."""
        x, y, _ = self.robot.getSelf().getPosition()
        m = self.robot.getSelf().getOrientation()
        return x, y, atan2(m[3], m[0])

    def stop(self):
        for motor in self.motors:
            motor.setVelocity(0)


def ellipse(P):
    """The 95% ellipse of x and y: half of its length, half of its width, its direction."""
    a, b, c = P[0][0], P[0][1], P[1][1]
    root = sqrt((a - c) ** 2 / 4 + b * b)
    long, wide = max(1e-9, (a + c) / 2 + root), max(1e-9, (a + c) / 2 - root)
    return 2.448 * sqrt(long), 2.448 * sqrt(wide), 0.5 * atan2(2 * b, a - c)


def outline(state, P):
    """25 points around the ellipse, in metres."""
    long, wide, turn = ellipse(P)
    around = [(long * cos(pi * i / 12), wide * sin(pi * i / 12)) for i in range(25)]
    return [(state[0] + u * cos(turn) - v * sin(turn), state[1] + u * sin(turn) + v * cos(turn)) for u, v in around]


class Board:
    """The picture in the Webots window, the values for the control panel, and the score."""

    def __init__(self, robot):
        self.d = d = robot.getDevice("board")
        self.errors, self.sizes, self.ellipses = [], [], []     # size 1: the truth is on the ellipse, 0.5: on an ellipse of half the size
        d.setFont("Arial", 14, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, d.getWidth(), d.getHeight())
        for words, colour, x in (("truth", TRUTH, 20), ("estimate", ESTIMATE, 75), ("95% ellipse", ELLIPSE, 155)):
            d.setColor(colour)
            d.drawText(words, x, 8)
        d.setColor(ELLIPSE)
        for beacon in BEACONS:
            d.fillOval(*self.pixel(*beacon), 7, 7)

    @staticmethod
    def pixel(x, y):
        return int(320 + 95 * x), int(228 - 95 * y)

    def show(self, state, P, truth):
        """Draws one step and returns the values for the control panel."""
        for (x, y), colour in ((truth[:2], TRUTH), (state[:2], ESTIMATE)):
            u, v = self.pixel(x, y)
            self.d.setColor(colour)
            self.d.fillRectangle(u - 1, v - 1, 3, 3)
        long, wide, turn = ellipse(P)
        dx, dy = truth[0] - state[0], truth[1] - state[1]
        along, across = dx * cos(turn) + dy * sin(turn), -dx * sin(turn) + dy * cos(turn)
        self.errors.append(hypot(dx, dy))
        self.sizes.append(hypot(along / long, across / wide))

        if len(self.errors) % 25 == 0:
            self.ellipses.append(outline(state, P))
            draw_ellipses(self.ellipses)
            points = [self.pixel(x, y) for x, y in self.ellipses[-1]]
            self.d.setColor(ELLIPSE)
            for p, q in zip(points, points[1:]):
                self.d.drawLine(*p, *q)
        return dict(x=truth[0], y=truth[1], sx=state[0], sy=state[1], error=100 * self.errors[-1], length=100 * long,
                    inside="inside" if self.sizes[-1] <= 1 else "outside")

    def report(self):
        """The score. The first 20 steps, 2 seconds, do not count: the filter starts at the right place."""
        errors, sizes = self.errors[20:], self.sizes[20:]
        average, worst = 100 * sum(errors) / len(errors), 100 * max(errors)
        inside, inside_half = [100 * sum(s <= size for s in sizes) / len(sizes) for size in (1, 0.5)]
        verdict = "too sure" if round(inside) < 85 else "too careful" if inside_half > 95 else "fits"
        print(f"Error: {average:.0f} cm on average, {worst:.0f} cm at worst. The truth was inside the 95% ellipse in {inside:.0f}% of the time.")
        print({"too sure": "The filter is too sure: the truth is outside of the ellipse too often.",
               "too careful": "The filter is too careful: an ellipse of half the size contains the truth in more than 95% of the time.",
               "fits": "The uncertainty fits the errors."}[verdict])
        return dict(average=average, worst=worst, inside=inside, verdict=verdict)
