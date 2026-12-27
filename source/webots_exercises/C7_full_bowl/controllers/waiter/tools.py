"""The café: wheels, soup, trolley, floor, drawing and report. You do not need to change this file.

What counts: a trip starts when the soup has come to rest, one second after the robot was put to its place, after a collision a few seconds. The robot touches something if
its circle (radius 25 cm) and the circle or box of the thing overlap. This is calculated, the tables and the trolley do not push back."""
import random
import sys
from math import acos, atan2, degrees, hypot, pi
from time import perf_counter

from panel_setup import drawing
from planner import DT, SIZE
from cafe_map import DRY_GRIP, FIXED, GUEST, NAMES, ROOM, SLIPPERY, SLIPPERY_GRIP, START, TROLLEY, Colleague, WayLeft, round_thing
from simple import Follower, finished_path

RADIUS, TRACK = 0.08, 0.36              # wheels: radius and distance, metres
SPILL = 15.0                            # degrees: more than this, and the soup runs over the edge of the bowl
LATE = 40.0                             # seconds after the start, then the guest leaves
NEAR, SLOW, CALM = 0.15, 0.1, 1.0       # served: closer to the guest than this (m), slower than this in any direction (m/s), turning slower than this (rad/s)
DOTS, STEPS = 25, 80                    # violet dots for the plan, orange dots for the way that was driven: one for each half second, 40 seconds
HIDDEN = [0, 0, -5]


class Cafe:
    def __init__(self, robot, panel, floor, trolley, soups, luck):
        self.robot, self.panel, self.trolley_does, self.soups = robot, panel, trolley, soups
        self.ms = int(robot.getBasicTimeStep())
        self.me, self.soup, self.trolley = (robot.getFromDef(n) for n in ("ROBOT", "SOUP", "TROLLEY"))
        self.dots = [robot.getFromDef(f"DOT{i}").getField("translation") for i in range(DOTS)]
        self.trail = [robot.getFromDef(f"TRAIL{i}").getField("translation") for i in range(STEPS)]
        self.wheels = [robot.getDevice(n) for n in ("left wheel", "right wheel")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
        grip = robot.getFromDef("SLIPPERY").getField("coulombFriction")
        grip.setMFFloat(0, DRY_GRIP if floor == "dry" else SLIPPERY_GRIP)      # of the patch at the end of the counter
        puddle = robot.getFromDef("PUDDLE").getField("translation")
        puddle.setSFVec3f(HIDDEN if floor == "dry" else [(SLIPPERY[0] + SLIPPERY[2]) / 2, (SLIPPERY[1] + SLIPPERY[3]) / 2, 0.001])
        if floor != "dry":
            panel.draw(ROOM, drawing(True))
        self.luck, self.board = random.Random(luck), Board(robot)
        self.way_left = WayLeft(GUEST, SIZE + 0.10)
        self.results, self.n, self.plans, self.thinking, self.longest, self.line = [], 0, 0, 0.0, 0.0, []
        self.step()

    def step(self):
        if self.robot.step(self.ms) == -1:
            sys.exit()

    # ---------------------------------------------------------------- one soup after the other
    def next_soup(self):
        """Puts robot, soup and trolley back to the start. False if all soups are served."""
        if self.n == self.soups:
            return False
        self.n += 1
        self.colleague = Colleague(self.trolley_does, self.luck)
        for w in self.wheels:
            w.setVelocity(0)
        self.me.getField("translation").setSFVec3f([START[0], START[1], RADIUS])
        self.me.getField("rotation").setSFRotation([0, 0, 1, START[2]])
        self.me.resetPhysics()
        for d in self.trail + self.dots:
            d.setSFVec3f(HIDDEN)
        self.line = []
        self.t, self.end, self.gap, self.braked = 0.0, None, 9.0, 0
        self.roll()
        for n in range(1000):                                    # the soup comes to rest: one second, after a collision some more
            self.step()
            if n >= 99 and self.swing() < 0.5:
                break
        self.tilt = 0.0
        return True

    def under_way(self):
        """False at the end of a trip. Served: the robot is at the guest and nearly at rest. At this moment the guest takes the bowl."""
        (x, y, _), v = self.me.getPosition(), self.me.getVelocity()
        if self.end is None:
            if hypot(x - GUEST[0], y - GUEST[1]) < NEAR and hypot(v[0], v[1]) < SLOW and abs(v[5]) < CALM:
                self.end = "served"                              # also at exactly 40.0 s
            elif self.t >= LATE:
                self.end = "too late"
        if self.end is None:
            return True
        self.results.append({"end": self.end, "time": self.t, "tilt": self.tilt, "gap": self.gap})
        print(f"Soup {self.n}: {self.end} after {self.t:.1f} s, soup tilted up to {self.tilt:.1f} degrees"
              + (" (SPILLED)" if self.tilt > SPILL else "") + f", smallest gap {100 * max(0.0, self.gap):.0f} cm"
              + (f", {self.braked} times no plan was free: it braked" if self.braked else ""), flush=True)
        for w in self.wheels:
            w.setVelocity(0)
        return False

    def tilted(self):
        """Degrees between the bowl and the surface of the soup"""
        a, b = self.me.getOrientation(), self.soup.getOrientation()
        return degrees(acos(min(1.0, a[2] * b[2] + a[5] * b[5] + a[8] * b[8])))

    def swing(self):
        """How far the soup would swing now if nothing pushed it, in degrees. It swings 1.92 times per second."""
        a, b = self.me.getVelocity(), self.soup.getVelocity()
        return hypot(self.tilted(), degrees(hypot(b[3] - a[3], b[4] - a[4])) / (2 * pi * 1.92))

    # ---------------------------------------------------------------- what the robot knows
    def measure(self):
        """x, y, heading, speed forwards, turning speed"""
        p, o, v = self.me.getPosition(), self.me.getOrientation(), self.me.getVelocity()
        return p[0], p[1], atan2(o[3], o[0]), v[0] * o[0] + v[1] * o[3], v[5]

    def trolley_now(self):
        return self.colleague.now(self.t)

    def things(self):
        """Everything that must not be touched. The trolley is expected to keep the speed that it has now."""
        now = self.trolley_now()
        return FIXED + ([round_thing(now[0], now[1], TROLLEY, now[2], now[3], DT)] if now else [])

    def finished_path(self, *prices):
        """For the simple way: one movement for the empty room, calculated once before the first trip."""
        begin = perf_counter()
        path = finished_path((*START, 0.0, 0.0), *prices, self.way_left, FIXED)
        print(f"The movement for the empty room was calculated once, in {perf_counter() - begin:.1f} s. It takes {(len(path) - 1) * DT:.1f} s.", flush=True)
        if hypot(path[-1][0] - GUEST[0], path[-1][1] - GUEST[1]) > NEAR:
            print("It does not reach the guest: with this price list the best plan ends somewhere else.", flush=True)
        return Follower(path)

    def trolley_miss(self, plan):
        """Metres between the place where the plan expects the trolley and the place where it is."""
        then, now = plan.trolley, self.trolley_now()
        return hypot(now[0] - then[0] - then[2] * plan.age * DT, now[1] - then[1] - then[3] * plan.age * DT) if now else 0.0

    def think(self, make_plan):
        """Makes a plan and measures how long it takes on this computer."""
        begin = perf_counter()
        plan = make_plan()
        seconds = perf_counter() - begin
        plan.trolley = self.trolley_now()
        self.plans, self.thinking, self.longest = self.plans + 1, self.thinking + seconds, max(self.longest, seconds)
        self.braked += plan.braking
        return plan

    # ---------------------------------------------------------------- what the robot does
    def roll(self):
        now = self.trolley_now()
        self.trolley.getField("translation").setSFVec3f([now[0], now[1], 0] if now else HIDDEN)

    def drive(self, pair, plan):
        """One tenth of a second. The wheels follow the speeds of the plan, the floor decides what becomes of it."""
        speed, turning = plan.start_of_step()[3:]
        self.show(plan)
        for k in range(1, round(1000 * DT / self.ms) + 1):
            v, w = speed + pair[0] * k * self.ms / 1000, turning + pair[1] * k * self.ms / 1000
            self.wheels[0].setVelocity((v - w * TRACK / 2) / RADIUS)
            self.wheels[1].setVelocity((v + w * TRACK / 2) / RADIUS)
            self.step()
            self.t = round(self.t + self.ms / 1000, 3)
            self.roll()
            self.look()
            if self.end:
                return

    def look(self):
        x, y, *_ = self.measure()
        lean = self.tilted()
        self.lean, self.tilt = lean, max(self.tilt, lean)
        for thing, name in zip(self.things(), NAMES + ["the trolley"]):
            gap = thing(x, y)[0] - SIZE
            self.gap = min(self.gap, gap)
            if gap < 0:
                self.end = "touched " + name
        now, k = self.trolley_now(), round(self.t % 0.5 / 0.4 * (len(self.line) - 1))
        px, py = self.line[k][:2] if 0 <= k < len(self.line) else (None, None)
        self.panel.show(px=px, py=py, x=x, y=y, speed=self.measure()[3], lean=lean, tx=now[0] if now else None, ty=now[1] if now else None)

    # ---------------------------------------------------------------- pictures
    def show(self, plan):
        """The plan from the step that is driven now to its end. The simple way shows where it will be if it keeps its present rate."""
        i = round(10 * self.t) // 5
        x, y, *_ = self.measure()
        if round(10 * self.t) % 5 == 0 and i < STEPS:
            self.trail[i].setSFVec3f([x, y, 0.004])
        now = max(0, plan.age - 1)                               # next_pair() has already counted this step
        places = plan.places[now:]
        for n, d in enumerate(self.dots):
            k = round((n + 1) * (len(places) - 1) / DOTS)
            d.setSFVec3f([places[k][0], places[k][1], 0.006])
        if round(10 * self.t) % 5 == 0:
            self.line = places if self.n == 1 else []            # the control panel draws it during the next 0.4 seconds
        self.board.draw(plan.pushes[now:])
        self.panel.show(ahead=sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(places, places[1:])))

    def report(self):
        r = self.results
        served = [q for q in r if q["end"] == "served"]
        good = [q for q in served if q["tilt"] <= SPILL]         # the measured tilt, not the rounded one that is shown
        times = sorted(q["time"] for q in served)
        mean = sum(times) / len(times) if times else None
        ms = 1000 * self.thinking / self.plans if self.plans else None
        out = {"good": f"{len(good)} of {len(r)}", "end": r[0]["end"] if len(r) == 1 else f"{len(served)} served", "time": mean,
               "tilt": max(q["tilt"] for q in r), "spilled": sum(q["tilt"] > SPILL for q in r),
               "touched": sum(q["end"].startswith("touched") for q in r), "gap": 100 * max(0.0, min(q["gap"] for q in r)), "plans": self.plans / len(r), "ms": ms}
        print(f"RESULT: {len(good)} of {len(r)} bowls served and full. {out['touched']} touched something, {out['spilled']} spilled, "
              f"{sum(q['end'] == 'too late' for q in r)} too late. " + (f"Mean time {mean:.1f} s ({times[0]:.1f} to {times[-1]:.1f}). " if times else "")
              + (f"{out['plans']:.0f} plans per bowl, {ms:.0f} ms for one plan, the longest {1000 * self.longest:.0f} ms." if self.plans else "No new plan during the trips."), flush=True)
        return out

    def wait(self):
        for w in self.wheels:
            w.setVelocity(0)
        while True:
            self.step()


class Board:
    """The plan as what it is: a list of numbers. Left: pushes forwards and backwards. Right: pushes that turn it.
    A bar of full height is 0.6 m/s2 or 1.2 rad/s2, or more."""

    def __init__(self, robot):
        self.d = robot.getDevice("board")
        self.w, self.h = self.d.getWidth(), self.d.getHeight()
        self.d.setFont("Arial", 13, True)

    def draw(self, pairs):
        """pairs: from the push of this moment to the last one of the plan. The simple way has only the push of this moment."""
        d = self.d
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        for n, left, words, limit, colour in ((0, 10, "push forwards / brake", 0.6, 0xE4572E), (1, self.w // 2 + 10, "turn left / right", 1.2, 0x5B45C2)):
            middle, wide = self.h // 2 + 8, max(3, min(14, (self.w // 2 - 30) // max(1, len(pairs))))
            d.setColor(0x5F6E7B)
            d.drawText(words, left, 4)
            d.fillRectangle(left, middle, self.w // 2 - 30, 1)
            d.setColor(colour)
            for i, pair in enumerate(pairs):
                size = int(30 * max(-1.0, min(1.0, pair[n] / limit)))
                d.fillRectangle(left + i * wide, middle - max(0, size), wide - 2, max(1, abs(size)))
