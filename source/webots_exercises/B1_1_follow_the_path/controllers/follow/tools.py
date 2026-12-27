"""Wheels, position service, display and report. You do not need to change this file."""
import sys
from math import atan2, hypot, pi

R, B = 0.04, 0.2                 # wheel radius and distance between the wheels, metres
FASTEST = 60                     # rad/s: the limit of the motors
LOST = 0.30                      # metres: farther away from the line than this, and the robot is lost


def nearest(path, x, y, start):
    """Index of the path point closest to the robot. Searches only a little way ahead, so that it never jumps back."""
    window = range(start, min(start + 60, len(path)))
    return min(window, key=lambda i: hypot(path[i][0] - x, path[i][1] - y))


def point_ahead(path, start, x, y, distance):
    """The first path point after the nearest one that is at least this far away from the robot."""
    for i in range(start, len(path)):
        if hypot(path[i][0] - x, path[i][1] - y) >= distance:
            return path[i]
    # near the end no point is far enough away: prolong the last line by this distance. The goal is then farther away than it
    dx, dy = path[-1][0] - path[-6][0], path[-1][1] - path[-6][1]
    k = distance / hypot(dx, dy)
    return path[-1][0] + k * dx, path[-1][1] + k * dy


def sharpest_bend(path, start, distance):
    """Largest curvature (1/radius) of the path within this distance ahead."""
    bends = [1e-6]
    for i in range(max(start, 5), min(start + round(100 * distance), len(path) - 6), 5):
        (x0, y0), (x1, y1), (x2, y2) = path[i - 5], path[i], path[i + 5]
        turn = atan2(y2 - y1, x2 - x1) - atan2(y1 - y0, x1 - x0)
        bends.append(abs((turn + pi) % (2 * pi) - pi) / 0.05)
    return max(bends)


def distance(path, x, y):
    """Metres from the point (x, y) to the nearest place on the line, also between two path points. Positive: left of the line."""
    nearest_d, left = float("inf"), True
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        dx, dy = x1 - x0, y1 - y0
        k = ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy)        # 0: beside the start of this piece, 1: beside its end
        k = max(0, min(1, k))
        d = hypot(x - x0 - k * dx, y - y0 - k * dy)
        if d < nearest_d:
            nearest_d, left = d, dx * (y - y0) - dy * (x - x0) >= 0
    return nearest_d if left else -nearest_d


def ending(path, log):
    """Is the drive over? "lost", "arrived", or None as long as it goes on.
    The finish line stands at right angles to the end of the path. The last entry of the log is moved back to the moment
    in which the robot crossed it, so that nothing behind the finish line counts."""
    if abs(log[-1][3]) > LOST:
        return "lost"
    (x0, y0), (x1, y1) = path[-2], path[-1]

    def behind(entry):
        return ((entry[1] - x1) * (x1 - x0) + (entry[2] - y1) * (y1 - y0)) / hypot(x1 - x0, y1 - y0)

    if len(log) < 2 or hypot(log[-1][1] - x1, log[-1][2] - y1) > LOST or not behind(log[-2]) < 0 <= behind(log[-1]):
        return None
    k = behind(log[-2]) / (behind(log[-2]) - behind(log[-1]))
    log[-1] = tuple(a + k * (b - a) for a, b in zip(log[-2], log[-1]))
    return "arrived"


class Pilot:
    def __init__(self, robot, delay):
        self.robot, self.dt = robot, int(robot.getBasicTimeStep())
        self.late = round(1000 * delay / self.dt)            # the position service is late by so many steps
        self.me, self.old = robot.getSelf(), []
        self.wheels = [robot.getDevice(n) for n in ("left wheel", "right wheel")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
            w.setAcceleration(40)
        for _ in range(20):
            self.step()

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()
        return True

    def now(self):
        p, o = self.me.getPosition(), self.me.getOrientation()
        return p[0], p[1], atan2(o[3], o[0])

    def pose(self):
        """x, y, heading as the map service reports them: correct, but a little late."""
        self.old.append(self.now())
        return self.old.pop(0) if len(self.old) > self.late else self.old[0]

    def drive(self, v, w):
        """From the speed of the robot to the speeds of its two wheels. Too fast for one wheel: both get slower, the curve stays."""
        left, right = (v - w * B / 2) / R, (v + w * B / 2) / R
        k = FASTEST / max(abs(left), abs(right), FASTEST)
        self.wheels[0].setVelocity(k * left)
        self.wheels[1].setVelocity(k * right)

    def truth(self, path):
        """time, x, y, distance from the line (positive: left of it), measured now and without delay"""
        x, y, _ = self.now()
        return self.robot.getTime(), x, y, distance(path, x, y)

    def wait(self):
        while True:
            self.step()


def report(log, end):
    """Prints the result and returns it for the table of the control panel."""
    e = [abs(r[3]) for r in log]
    turns = sum(1 for a, b in zip(log, log[1:]) if a[3] * b[3] < 0)
    seconds, average, largest = log[-1][0] - log[0][0], 100 * sum(e) / len(e), 100 * max(e)
    print(("Arrived" if end == "arrived" else "LOST THE PATH") + f" after {seconds:.1f} s.  Distance from the path: "
          f"average {average:.1f} cm, largest {largest:.1f} cm.  Crossed the line {turns} times.")
    return {"end": end, "time": seconds, "average": average, "largest": largest, "crossed": turns}


class Board:
    """Left: the path and the way of the robot from above. Right: distance from the path over time."""

    def __init__(self, robot):
        from track import PATH
        self.d = d = robot.getDevice("board")
        self.w, self.h, self.n, self.goal = d.getWidth(), d.getHeight(), 0, None
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0x9FD3B2)
        for x, y in PATH[::2]:
            d.fillOval(*self.xy(x, y), 3, 3)
        d.setColor(0xD3DAE0)
        for cm in (-20, -10, 0, 10, 20):
            d.fillRectangle(400, self.row(cm / 100), self.w - 415, 1 if cm else 2)
        d.setColor(0x5F6E7B)
        for cm in (-20, 0, 20):
            d.drawText(f"{cm:+d} cm" if cm else "0", 352, self.row(cm / 100) - 7)
        d.drawText("distance from the path", 400, 6)

    def xy(self, x, y):
        return int(48 + x * 90), int(self.h - 16 - y * 88)

    def row(self, e):
        return int(self.h / 2 + 8 - max(-0.26, min(0.26, e)) * 400)

    def plot(self, log, goal):
        self.n += 1
        if self.n % 4:
            return
        d, (t, x, y, e) = self.d, log[-1]
        d.setColor(0xE4572E)
        d.fillOval(*self.xy(x, y), 2, 2)
        d.fillRectangle(int(400 + (t - log[0][0]) * 16) if t - log[0][0] < 27.5 else self.w - 5, self.row(e) - 1, 3, 3)
