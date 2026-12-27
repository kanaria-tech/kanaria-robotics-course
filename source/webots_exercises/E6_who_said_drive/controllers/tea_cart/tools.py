"""Wheels, distance sensors, record, display and report. You do not need to change this file."""
import sys
from collections import deque
from math import atan2, hypot, pi, remainder, sqrt
from time import perf_counter

from track import PATH, THINGS, nearest, off_the_line

R, B = 0.04, 0.2                 # wheel radius and distance between the wheels, metres
BRAKE = 1.0                      # m/s^2, for the guard
RESERVE = (0.15, 0.18, 0.09, 0.09, 0.09, 0.18, 0.15)      # metres to keep free, for the seven eyes from left to right
LATEST = 75                      # seconds: after this the tea is cold
GOAL = 0.14                      # metres: radius of the green circle at the end of the line
WRONG = ("next ward", "copy", "old", "damaged")
CALL = 10                        # so many refused messages within 2 seconds: the cart calls a person


class Cart:
    def __init__(self, robot):
        self.robot, self.dt = robot, int(robot.getBasicTimeStep())
        self.me = robot.getSelf()
        self.eyes = [robot.getDevice(f"eye {k}") for k in range(len(RESERVE))]
        for eye in self.eyes:
            eye.enable(self.dt)
        self.wheels = [robot.getDevice(n) for n in ("left wheel", "right wheel")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
            w.setAcceleration(40)
        for _ in range(20):              # 0.2 s: the cart settles on the floor. Then our clock starts
            self.tick()
        self.start, self.index, self.track = robot.getTime(), 0, []
        self.touches, self.touching, self.fastest, self.farthest = 0, False, 0.0, 0.0
        self.speed = self.turning = self.time = 0.0
        self.end, self.finish = "tea is cold", 0.0
        self.look()

    def tick(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def look(self):
        p, o = self.me.getPosition(), self.me.getOrientation()
        self.x, self.y, self.heading = p[0], p[1], atan2(o[3], o[0])

    def step(self):
        """One time step. False when the cart has arrived, or when it is too late."""
        self.measure()
        self.finish = self.time
        if self.arrived():
            self.end = "arrived"
        return not self.arrived() and self.time < LATEST

    def measure(self):
        """Moves the simulation by one step and measures place, speed and touches."""
        old = self.x, self.y, self.heading
        self.tick()
        self.look()
        self.time = self.robot.getTime() - self.start
        self.speed += 0.2 * (hypot(self.x - old[0], self.y - old[1]) * 1000 / self.dt - self.speed)      # smoothed over about 0.05 s
        self.turning = abs(remainder(self.heading - old[2], 2 * pi)) * 1000 / self.dt                    # rad/s
        self.index = nearest(PATH, self.x, self.y, self.index)
        self.track.append((self.time, self.x, self.y))
        self.fastest = max(self.fastest, self.speed)
        self.farthest = max(self.farthest, off_the_line(self.x, self.y))
        now = any(c.point[2] > 0.02 for c in self.me.getContactPoints(True))      # a contact above the floor
        self.touches += now and not self.touching
        self.touching = now

    def to_goal(self):
        return hypot(self.x - PATH[-1][0], self.y - PATH[-1][1])

    def arrived(self):
        """The cart has followed the line to its end, and it is inside the green circle."""
        return self.index >= len(PATH) - 3 and self.to_goal() <= GOAL

    def stop(self):
        """The run is over. Stops both wheels, and counts touches until the cart stands: slower than 0.02 m/s and 0.05 rad/s."""
        self.drive(0, 0)
        self.measure()
        while (self.speed > 0.02 or self.turning > 0.05) and self.time < self.finish + 2:
            self.measure()

    def can_still_stop(self):
        """A simple rule for the highest speed forward in front of the nearest thing. It uses only the braking distance.
        The time to react must fit into RESERVE. For a real machine see E3.G1. No radio is needed for this.
        The eyes see 0.6 m, so it never allows more than 0.92 m/s. It does not limit turning: the cart must be able to turn away."""
        free = min(eye.getValue() - keep for eye, keep in zip(self.eyes, RESERVE))
        return sqrt(2 * BRAKE * max(0.0, free))

    def drive(self, v, w):
        """From the speed of the cart (m/s, rad/s to the left) to the speeds of its two wheels."""
        self.wheels[0].setVelocity(max(-60, min(60, (v - w * B / 2) / R)))
        self.wheels[1].setVelocity(max(-60, min(60, (v + w * B / 2) / R)))

    def wait(self):
        while True:
            self.tick()


class Record:
    """Writes down every message: when, from whom, accepted or not, and why not."""

    def __init__(self):
        self.lines, self.table, self.times, self.recent = [], {}, [], deque()
        self.wrong = self.refused = self.good_refused = 0
        self.called = self.driven = None                      # driven: where the last accepted command really came from

    def measure(self, check, message, last):
        """Calls the check and measures how long it takes."""
        t = perf_counter()
        reason = check(message, last)
        self.times.append(perf_counter() - t)
        return reason

    def cost(self):
        """Middle value of the last checks, in microseconds."""
        last = sorted(self.times[-101:])
        return 1e6 * last[len(last) // 2] if last else 0.0

    def write(self, time, message, reason):
        self.lines.append((time, message.origin, reason))
        if reason:
            self.refused += 1
            self.good_refused += message.origin == "ours"
            row = self.table.setdefault((message.name, reason), [0, time, time])
            row[0], row[2] = row[0] + 1, time
            self.recent.append(time)
            while time - self.recent[0] > 2.001:              # keeps the messages of the last 2 seconds
                self.recent.popleft()
            if self.called is None and len(self.recent) >= CALL:
                self.called = time
                print(f"The cart calls a person at {time:.1f} s: {CALL} messages refused within 2 s. "
                      f"The last one: {message.name}, {reason}.")
        else:
            self.wrong += message.origin in WRONG
            self.driven = message.origin

    def report(self, cart):
        """Prints the result and returns it for the table of the control panel."""
        print("The record of refused messages:" if self.table else "The record of refused messages is empty.")
        for (name, reason), (n, first, last) in sorted(self.table.items(), key=lambda q: q[1][1]):
            print(f"  {name:10s} {reason:14s} {n:4d} times, from {first:5.1f} s to {last:5.1f} s")
        print(f"Checking one message takes about {self.cost():.0f} millionths of a second on this computer.")
        print(f"{cart.end.capitalize()} after {cart.finish:.1f} s.  Wrong commands accepted: {self.wrong}.  Good commands refused: "
              f"{self.good_refused}.  Touches: {cart.touches}.  Farthest from the line: {100 * cart.farthest:.0f} cm.  "
              f"Fastest: {cart.fastest:.2f} m/s.  The cart stands {100 * cart.to_goal():.0f} cm from the goal.")
        return {"end": cart.end, "time": cart.finish, "wrong": self.wrong, "good": self.good_refused, "touches": cart.touches,
                "away": 100 * cart.farthest, "fastest": cart.fastest, "called": self.called if self.called is not None else "never", "cost": self.cost()}


class Board:
    """Left: the cart from above. Right: every message over time, accepted (dot) or refused (thin line)."""
    ROWS = [("ours", "our tablet", 0x2E9E5B), ("next ward", "next ward", 0xE4572E), ("copy", "copy of ours", 0xE4572E),
            ("old", "old commands", 0xE4572E), ("damaged", "damaged", 0xE4572E), ("too fast", "sleeve", 0xF2A93B)]

    def __init__(self, cart):
        self.cart, self.d, self.n, self.seen = cart, cart.robot.getDevice("board"), 0, 0
        d = self.d
        self.w, self.h = d.getWidth(), d.getHeight()
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 12, True)
        for x, y, r, kind in THINGS:
            d.setColor(0xF2A93B if kind == "person" else 0xB9C3CB)
            d.fillOval(*self.xy(x, y), int(r * 46), int(r * 46))
        d.setColor(0x9FD3B2)
        for x, y in PATH[::3]:
            d.fillOval(*self.xy(x, y), 2, 2)
        d.setColor(0x5F6E7B)
        for k, (_, label, _) in enumerate(self.ROWS):
            d.drawText(label, 300, self.row(k) - 7)
        d.drawText("dot: accepted     thin line: refused", 405, 6)

    def xy(self, x, y):
        return int(40 + x * 46), int(self.h - 38 - y * 46)

    def row(self, k):
        return 42 + 34 * k

    def plot(self, record):
        self.n += 1
        if self.n % 8:
            return
        d = self.d
        d.setColor(0xE4572E if record.driven in WRONG else 0x17212B)        # red: the last accepted command was a wrong one
        d.fillOval(*self.xy(self.cart.x, self.cart.y), 2, 2)
        for time, origin, reason in record.lines[self.seen:]:
            k = next(i for i, r in enumerate(self.ROWS) if r[0] == origin)
            x, y = int(405 + 5.9 * time), self.row(k)
            d.setColor(0xB9C3CB if reason else self.ROWS[k][2])
            if reason:
                d.fillRectangle(x, y - 5, 1, 11)
            else:
                d.fillOval(x, y, 3, 3)
        self.seen = len(record.lines)
