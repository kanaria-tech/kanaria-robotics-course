"""The car, the teacher, the screen and the report. You do not need to change this file."""
import os
from math import atan2, cos, pi, radians, sin, sqrt

from controller import Supervisor

from panel import circle, line

SPEED, LONGEST_TURN, HALF_WIDTH = 0.6, 3.5, 0.17
DT = 50                                              # ms, twenty decisions per second
MAP = "The road from above"


def three_pushes(kick, luck):
    """How far somebody turns the car after 2, 5 and 8 seconds: to one side or the other, kick degrees or up to 20% less or more."""
    return [kick * luck.choice((-1, 1)) * luck.uniform(0.8, 1.2) for _ in range(3)]


class Car:
    def __init__(self, panel):
        self.panel = panel
        self.robot = r = Supervisor()
        self.node = r.getSelf()
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "road.csv")) as f:
            self.road = [tuple(map(float, line.split(","))) for line in f if line.strip()]
        self.motors = [r.getDevice("left motor"), r.getDevice("right motor")]
        for m in self.motors:
            m.setPosition(float("inf"))
            m.setVelocity(0)
        self.camera, self.gps, self.compass = (r.getDevice(n) for n in ("camera", "gps", "compass"))
        for d in (self.camera, self.gps, self.compass):
            d.enable(DT)
        self.screen = r.getDevice("screen")
        self.screen.setColor(0xF1F4F6)
        self.screen.fillRectangle(0, 0, 480, 270)
        self.shaking = 0.0
        self.left_the_road = False
        self.drawing = [line(self.edge(side), "grey", 2) for side in (-HALF_WIDTH, HALF_WIDTH)]
        panel.draw(MAP, self.drawing)
        self.step()

    def step(self):
        """50 ms in Webots."""
        if self.robot.step(DT) == -1:                # the student has stopped the simulation
            raise SystemExit

    def edge(self, side):
        """One edge of the road, for the map: every fourth point of the middle line, moved to the side."""
        points = [(x - side * sin(h), y + side * cos(h)) for x, y, h in self.road[::4]]
        return points + points[:1]

    # ---- driving
    def drive(self, now, seconds, start, pushes=()):
        """Put the car on the road (start: 0 to 1, once round) and let it drive. One turn of the loop is 50 ms.
        now: words for the control panel. pushes: so many degrees somebody turns the car after 2, 5 and 8 seconds."""
        self.panel.show(now=now)
        teacher = now.startswith("the teacher")
        x, y, h = self.road[int(start * len(self.road)) % len(self.road)]
        self.stop()
        self.put(x, y, h)
        self.step()                                  # now the camera sees the new place
        self.left_the_road, self.shaking = False, 0.0
        for n in range(round(seconds * 1000 / DT)):
            yield n
            if n % 60 == 39 and n // 60 < len(pushes) and pushes[n // 60]:       # somebody turns the car
                x, y, h = self.pose()
                self.put(x, y, h + radians(pushes[n // 60]))
            self.step()
            x, y, _ = self.pose()
            off = 100 * self.distance()
            if teacher:
                self.panel.show(teacher_x=x, teacher_y=y, teacher_off=off, distance=off)
            elif n < 32:     # a gap of 1.6 s in the curves: the panel keeps only some of the points, and a short gap can get lost
                self.panel.show(teacher_x=None, teacher_y=None, teacher_off=None, x=None, y=None, off=None, distance=off)
            else:
                self.panel.show(x=x, y=y, off=off, distance=off)
            if self.distance() > HALF_WIDTH:
                self.left_the_road = True
                self.drawing.append(circle(x, y, 0.07, "act"))
                self.panel.draw(MAP, self.drawing)
                return

    def put(self, x, y, h):
        self.node.getField("translation").setSFVec3f([x, y, -0.01])
        self.node.getField("rotation").setSFRotation([0, 0, 1, h])
        self.node.resetPhysics()

    def pose(self):
        x, y, _ = self.gps.getValues()
        north = self.compass.getValues()
        return x, y, atan2(north[0], north[1])

    def nearest(self):
        x, y, _ = self.pose()
        return min(range(len(self.road)), key=lambda i: (self.road[i][0] - x) ** 2 + (self.road[i][1] - y) ** 2)

    def distance(self):
        """From the middle line of the road, in metres: at a right angle to the road at the nearest point."""
        x, y, _ = self.pose()
        a, b, h = self.road[self.nearest()]
        return abs((x - a) * sin(h) - (y - b) * cos(h))

    def steer(self, turn):
        turn = max(-LONGEST_TURN, min(LONGEST_TURN, turn))
        self.motors[0].setVelocity((SPEED - turn * 0.065) / 0.03)
        self.motors[1].setVelocity((SPEED + turn * 0.065) / 0.03)

    def stop(self):
        for m in self.motors:
            m.setVelocity(0)

    # ---- eyes
    def look(self):
        """One row of the camera: 16 numbers, 0 is dark (road), 1 is bright (grass)."""
        image, row = self.camera.getImage(), 4
        w = self.camera.getWidth()
        return [min(1.0, max(0.0, (self.camera.imageGetGreen(image, w, i, row) - 100) / 90)) for i in range(w)]

    # ---- the teacher knows the exact place and aims at a point 0.30 m ahead
    def teacher(self):
        x, y, h = self.pose()
        a, b, _ = self.road[(self.nearest() + 9) % len(self.road)]
        angle = (atan2(b - y, a - x) - h + pi) % (2 * pi) - pi
        return max(-LONGEST_TURN, min(LONGEST_TURN, 4 * sin(angle)))

    def wobble(self, size, luck):
        """Somebody shakes the steering wheel."""
        self.shaking = 0.8 * self.shaking + size * luck.gauss(0, 1)
        return self.shaking

    # ---- numbers and pictures
    @staticmethod
    def interval(good, n):
        """Wilson interval, 95 percent."""
        z, p = 1.96, good / n
        middle, half = p + z * z / (2 * n), z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
        return [max(0, 100 * (middle + s * half) / (1 + z * z / n)) for s in (-1, 1)]

    def report(self, passed, pictures):
        """Prints the result and returns it for the table of the control panel. passed: True or False for each exam."""
        good, n = sum(passed), len(passed)
        low, high = self.interval(good, n)
        print("Left the road in exam:", ", ".join(str(i + 1) for i, ok in enumerate(passed) if not ok) or "none")
        print(f"On the road in {good} of {n} exams. The true rate is probably between {low:.0f} and {high:.0f}%")
        return {"pictures": pictures, "passed": f"{good} of {n}", "range": f"{low:.0f} to {high:.0f}%"}

    def show(self, now, remembered=None):
        d = self.screen
        d.setFont("Arial", 15, True)
        second = ("The most similar picture in my memory", remembered) if remembered else ("The teacher drives, I watch", [])
        for row, (text, pixels) in enumerate((("What I see", now), second)):
            y = 8 + 132 * row
            d.setColor(0xF1F4F6)
            d.fillRectangle(0, y - 8, 480, 32)
            d.setColor(0x17212B)
            d.drawText(text, 70, y)
            for i, v in enumerate(pixels):
                g = int(95 + 95 * v)
                d.setColor((int(g * 0.95) << 16) + (g << 8) + int(g * 0.72 if v > 0.5 else g * 1.05))
                d.fillRectangle(8 + i * 29, y + 26, 28, 94)
