"""Motors, sensors and pen of the arm, and the report. You do not need to change this file."""
import sys
from math import ceil, cos, dist, pi, sin

from panel import circle, line, text
from panel_setup import PAPER, panel

REACH, HOLE = 0.35, 0.05         # metres: the real arm reaches 0.20 + 0.15 and comes no closer than 0.20 - 0.15
WAY = 2.0                        # seconds for the way to the start point


def seen(x, y):
    """The view of the panel: x (forwards) is up, y (to the left) is left, in centimetres."""
    return -100 * y, 100 * x


class Arm:
    def __init__(self, robot, drawing, ik):
        self.robot, self.dt, self.drawing, self.ik = robot, int(robot.getBasicTimeStep()), drawing, ik
        self.motors = [robot.getDevice(n) for n in ("shoulder", "elbow")]
        self.sensors = [robot.getDevice(n) for n in ("shoulder sensor", "elbow sensor")]
        for sensor in self.sensors:
            sensor.enable(self.dt)
        self.pen = robot.getDevice("pen")
        self.real_pen = robot.getFromDef("PEN")          # tells where the pen really is, like a camera above the table
        self.writing, self.answer, self.old = False, False, None
        self.points, self.without, self.computed, self.outside, self.fastest = 0, 0, [], [], 0.0
        edge = [seen(REACH * cos(a), REACH * sin(a)) for a in (k * pi / 180 for k in range(-34, 35))]
        panel.draw(PAPER, [line(edge, "act", 2), text(-13.5, 35.5, "reach 35 cm"), circle(0, 0, 100 * HOLE), text(0, -2.5, "too close"),
                           line([(0, 9), (0, 0), (-9, 0)], "ink", 1.5), text(0, 10.5, "x"), text(-10.5, 0, "y"),
                           line([seen(*drawing(k / 300)) for k in range(301)], "grey", 5)])

    def steps(self, seconds):
        """The way to the first point that has an answer, with the pen up. Then s from 0 to 1, one value for each time step."""
        n = max(1, ceil(1000 * seconds / self.dt - 1e-9))
        first = None
        for i in range(1 - round(1000 * WAY / self.dt), n + 1):
            if self.robot.step(self.dt) == -1:
                sys.exit()
            if first is None:                            # only now: before the first step the joint sensors have no value, and ik may ask them
                first = next((k / n for k in range(n + 1) if self.ik(*self.drawing(k / n)) is not None), 0.0)
            self.writing = i > 0
            yield i / n if self.writing else first
        self.pen.write(False)

    def move(self, angles):
        """angles: shoulder and elbow in radians, or None if there is no answer for this point."""
        self.answer = angles is not None
        self.pen.write(self.writing and self.answer)
        if self.answer:
            for motor, angle in zip(self.motors, angles):
                motor.setPosition(angle)

    def angles(self):
        return [sensor.getValue() for sensor in self.sensors]

    def compare(self, plan, hand):
        """Distance between the plan and the pen at this moment: for the pen as the program computes it, and for the real pen."""
        now = self.angles()
        fast = max(abs(a - b) for a, b in zip(now, self.old or now)) * 1000 / self.dt
        self.old = now
        real = self.real_pen.getPosition()[:2]           # the shoulder stands at (0, 0) of the world
        show = dict(error=None, real=None, hand_x=None, hand_y=None, pen_x=None, pen_y=None)
        if self.writing:
            self.points += 1
            self.without += not self.answer
            self.fastest = max(self.fastest, fast)
            if self.answer:
                self.computed.append(1000 * dist(plan, hand))
                self.outside.append(1000 * dist(plan, real))
                (hx, hy), (px, py) = seen(*hand), seen(*real)
                show = dict(error=self.computed[-1], real=self.outside[-1], hand_x=hx, hand_y=hy, pen_x=px, pen_y=py)
        panel.show(joint=fast, **show)

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        if self.computed:
            print(f"Largest distance between plan and pen: {max(self.computed):.1f} mm by the program's own calculation, "
                  f"{max(self.outside):.1f} mm seen from outside.")
        else:
            print("There is no answer for any point of the drawing.")
        print(f"Points without an answer: {self.without:,} of {self.points:,}. Fastest joint: {self.fastest:.1f} rad/s, the motors can do 3.")
        share = 100 * self.without / self.points
        if 0 < self.without < self.points:
            share = min(max(share, 0.01), 99.99)         # 0 and 100 in the table only if it is none or all of them
        return {"error": max(self.computed, default=None), "real": max(self.outside, default=None), "without": share, "joint": self.fastest}
