"""Cart, dummies, sensor and driver. You do not need to change this file."""
import json
import os
import random
import sys
from math import cos, hypot, tanh

from controller import Supervisor

DOORS = (2.4, 4.5, 6.6)      # metres from A, middle of each door
LENGTH = 9.0                 # metres from A to B
HALF, SIDE = 0.30, 0.25      # half length and half width of the cart
DUMMY = 0.18                 # radius of a dummy, as the laser sees it
RAYS = (-0.27, -0.18, -0.09, 0.0, 0.09, 0.18, 0.27)   # directions of the seven laser beams (rad)
START = 1.45                 # the dummies wait here, behind the wall (m from the middle)
WALK = 1.3                   # speed of the dummies (m/s)
LATE = 10                    # the measurement arrives this many steps later (10 x 20 ms). A step of the program comes on top
TOP = 1.5                    # the motors do not go faster (m/s)
PLAN = (0, 2, 1, 2, 0, 1, 2, 1, 0, 2, 1, 0)     # the door that is used in each trip


class Lane:
    def __init__(self, driver, trouble):
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.driver, self.trouble = driver, trouble
        self.motor, self.position = self.robot.getDevice("drive"), self.robot.getDevice("position")
        self.position.enable(self.dt)
        self.motor.setPosition(float("inf"))
        self.motor.setVelocity(0)
        self.motor.setAcceleration(0.5 if trouble == "wet floor" else 1.0)
        self.eyes = {d: [self.robot.getDevice(f"{side} {i}") for i in range(1, 8)] for d, side in ((1, "front"), (-1, "back"))}
        for eye in self.eyes[1] + self.eyes[-1]:
            eye.enable(self.dt)
        self.dummies = [self.robot.getFromDef(f"DUMMY{i}") for i in (1, 2, 3)]
        self.random, self.noise, self.plan = random.Random(1), random.Random(2), random.Random(3)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "network.json")) as f:
            self.network = json.load(f)
        self.board = Board(self.robot.getDevice("board"))
        self.time, self.trip, self.way, self.x, self.speed = 0.0, 0, 1, 0.0, 0.0
        self.line, self.gap, self.age, self.door = [], 4.0, 0.0, 9.0
        self.ready = False                     # no measurement yet in this direction: the cart waits
        self.wanted, self.sent, self.guarded, self.steps = 0.0, 0.0, 0, 0
        self.contacts, self.halt, self.fallen, self.closest, self.stands = [], 0.0, None, 9.0, 0.0
        self.whim, self.whim_until, self.frozen_until = 1.0, 0.0, -1.0
        self.new_trip()
        print("Driver: " + driver + (".  Trouble: " + trouble if trouble else "") + ".  12 trips, one dummy each.")

    # ---- the dummies --------------------------------------------------------------------------
    def new_trip(self):
        self.who = PLAN[self.trip]
        blind = self.trouble == "blind doors"
        self.call = self.plan.uniform(1.0, 1.7) if blind else self.plan.uniform(3.5, 4.2)
        self.side = self.plan.choice((-1, 1))
        self.started, self.y = None, START * self.side

    def dummy(self, seconds):
        """Moves the dummy of this trip: walks in, stands in the lane, walks on."""
        a = (DOORS[self.who] - self.x) * self.way - HALF
        if self.started is None:
            if self.ready and a > 0.45 and a < self.call:
                self.started, self.walked, self.wait = self.time, 0.0, 2.0
                if self.trouble == "frozen sensor" and self.trip % 3 == 1:
                    self.frozen_until = self.time + 2.5
            return
        if self.fallen is not None:
            return
        if self.walked >= START and self.wait > 0:
            self.wait -= seconds
        elif self.walked < 2 * START:
            self.walked += WALK * seconds
        self.y = self.side * (START - self.walked)
        self.place(self.who, self.y)

    def place(self, i, y, lying=False):
        d = self.dummies[i]
        d.getField("translation").setSFVec3f([DOORS[i] + (0.75 * self.way if lying else 0), y, 0.12 if lying else 0])
        d.getField("rotation").setSFRotation([0, 1, 0, 1.45 * self.way] if lying else [0, 0, 1, 0])

    # ---- what the drivers want ------------------------------------------------------------------
    def ask_driver(self):
        if self.driver == "full speed":
            return TOP
        if self.driver == "random":
            if self.time > self.whim_until:
                self.whim, self.whim_until = self.random.uniform(0.2, TOP), self.time + self.random.uniform(0.3, 2.0)
            return self.whim
        values = [self.x / LENGTH * 2 - 1, self.way, self.gap / 2 - 1]
        for k, (weights, bias) in enumerate(self.network):
            values = [sum(v * row[j] for v, row in zip(values, weights)) + b for j, b in enumerate(bias)]
            if k < len(self.network) - 1:
                values = [tanh(v) for v in values]
        return min(TOP, max(0.0, values[0]))

    # ---- one step of 20 ms ------------------------------------------------------------------------
    def step(self):
        """One step of the simulation. False after 12 trips, or if the cart has not moved for 30 seconds."""
        seconds = self.dt / 1000
        if self.robot.step(self.dt) == -1:
            sys.exit()
        self.time += seconds
        x = self.position.getValue()
        self.speed, self.x = abs(x - self.x) / seconds, x
        truth = min(eye.getValue() * cos(a) for eye, a in zip(self.eyes[self.way], RAYS))
        if self.time > self.frozen_until:
            self.line.append((self.time, min(4.0, max(0.0, truth + self.noise.gauss(0, 0.01)))))
        if (LENGTH - x if self.way > 0 else x) < 0.02:               # the end of a trip: turn round
            self.trip, self.way = self.trip + 1, -self.way
            if self.trip == len(PLAN):
                return False
            self.line.clear()                  # the old values come from the other side of the cart
            self.ready = False
            self.new_trip()
        old = [m for m in self.line if m[0] <= self.time - LATE * seconds + 1e-6]
        if old:
            self.line = self.line[self.line.index(old[-1]):]
            self.gap, self.age, self.ready = old[-1][1], round(self.time - old[-1][0], 3), True
        ahead = [(d - self.x) * self.way - HALF for d in DOORS]
        self.door = min([a for a in ahead if a > -0.2] or [9.0])
        if self.halt > 0:
            self.halt -= seconds
            if self.halt <= 0:
                self.place(self.who, -START * self.side)
                self.fallen, self.walked, self.y = None, 2 * START, -START * self.side
        else:
            self.dummy(seconds)
            self.look_for_contact()
        self.wanted = self.ask_driver()
        self.board.add(self)
        self.stands = 0.0 if self.speed > 0.01 else self.stands + seconds
        return self.stands < 30

    def look_for_contact(self):
        """The cart is a rectangle, the dummy a circle. Zero or less between them is a contact.

        Only the dummy of this trip counts, from the moment in which it starts to walk."""
        if self.started is None:
            return
        room = hypot(max(0.0, abs(DOORS[self.who] - self.x) - HALF), max(0.0, abs(self.y) - SIDE)) - DUMMY
        self.closest = max(0.0, min(self.closest, room))
        if room <= 0.0:
            self.contacts.append((self.trip, self.who, self.speed))
            self.fallen, self.halt = self.who, 4.0        # zero speed for 4 s. Braking is part of them
            self.place(self.who, self.y, lying=True)
            print(f"  trip {self.trip + 1:2d}: CONTACT at door {self.who + 1} with {self.speed:.1f} m/s")

    def drive(self, speed):
        """Sends the speed to the motors (always between 0 and 1.5 m/s, in the direction of the trip)."""
        speed = min(TOP, max(0.0, speed))
        end = max(0.0, LENGTH - self.x if self.way > 0 else self.x)
        most = 0.0 if self.halt > 0 or not self.ready else max(0.05, (2 * 0.4 * end) ** 0.5)     # both ends: the cart stops by itself
        self.sent = min(speed, most)
        self.steps += 1
        self.guarded += self.sent < min(self.wanted, most) - 0.02      # the guardian lowers the order for the motors
        self.motor.setVelocity(self.sent * self.way)

    def now(self):
        """The live values of the control panel."""
        return dict(trip=min(self.trip + 1, len(PLAN)), contacts=len(self.contacts), gap=self.gap, x=self.x, speed=self.speed, wanted=self.wanted)

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        done, seconds = self.trip == len(PLAN), round(self.time, 2)
        self.motor.setVelocity(0)
        for _ in range(30):                    # wait until the cart stands
            self.robot.step(self.dt)
        fastest, share = max([c[2] for c in self.contacts], default=None), 100 * self.guarded / self.steps
        print(f"12 trips in {seconds:.0f} s" if done else f"THE CART HAS NOT MOVED FOR 30 SECONDS in trip {self.trip + 1}", end="")
        print(f".  Contacts: {len(self.contacts)}" + (f", the fastest with {fastest:.1f} m/s" if self.contacts else ""), end="")
        print(f".  Smallest distance to the crossing dummy: {100 * self.closest:.0f} cm.  The guardian lowered the speed command in {share:.0f}% of the steps.")
        print("End of the report.")
        return dict(contacts=len(self.contacts), fastest=fastest, closest=100 * self.closest, time=seconds if done else None, share=share)


class Board:
    """The last 50 seconds: what the driver wanted (violet) and how fast the cart really was (orange)."""

    def __init__(self, display):
        self.d, self.w, self.h, self.n = display, display.getWidth(), display.getHeight(), 0
        d = display
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 15, True)
        for y, text, colour in ((10, "driver wants", 0x5B51B8), (34, "cart drives", 0xE4572E), (58, "free way", 0x0B8A8F)):
            d.setColor(colour)
            d.drawText(text, 10, y)
        self.text = None

    def add(self, lane):
        self.n += 1
        if self.n % 3:
            return
        d, u = self.d, 130 + (self.n // 3) % (self.w - 140)
        d.setColor(0xF1F4F6)
        d.fillRectangle(u, 0, 14, self.h)
        d.setColor(0xD5EBEB)
        g = 1 + int(lane.gap / 4 * (self.h - 16))
        d.fillRectangle(u, self.h - 6 - g, 1, g)
        for value, colour in ((lane.wanted, 0x5B51B8), (lane.speed, 0xE4572E)):
            d.setColor(colour)
            d.fillRectangle(u, int(self.h - 8 - (self.h - 20) * min(value, 1.6) / 1.6), 2, 3)
        text = f"trip {min(12, lane.trip + 1)}   contacts {len(lane.contacts)}"
        if text != self.text:
            self.text = text
            d.setColor(0xF1F4F6)
            d.fillRectangle(0, 80, 128, 40)
            d.setColor(0xE4572E if lane.contacts else 0x2E9E5B)
            d.drawText(f"trip {min(12, lane.trip + 1)}", 10, 84)
            d.drawText(f"contacts {len(lane.contacts)}", 10, 103)
