"""People, planner, points and map. You do not need to change this file, but you may read it."""
from math import cos, hypot, sin

HALF_WIDTH = 1.7                     # the corridor is 3.4 m wide
ROBOT, BODY = 0.28, 0.25             # radius of the robot and of a person, metres
SPEED, GOAL = 1.0, 27.7              # fastest speed of the robot; here its front is at the end of the corridor (28 m)
NEAR, LOST_METRE, MIDDLE = 1.4, 1.0, 0.8    # planner: from this gap on the slower speed counts (m), price of delay, price of leaving the middle


def clip(v, lo, hi):
    return max(lo, min(hi, v))


class Person:
    """A person who walks straight on, and who gives way if the robot comes too close."""

    def __init__(self, name, scene, x, y, looks, speed=0.0, starts=0.0, habit=1):
        self.name, self.scene, self.x, self.y, self.th = name, scene, x, y, looks
        self.speed, self.starts, self.habit = speed, starts, habit
        self.v, self.vy, self.home, self.target, self.think = 0.0, 0.0, y, y, 0.0
        self.now, self.gap, self.fast, self.aside, self.stopped = 9.0, 9.0, 0.0, 0.0, 0.0

    def step(self, dt, rx, ry, rv):
        ahead = (rx - self.x) * cos(self.th)                       # > 0: the robot is in front of me
        self.v = self.speed if rx > self.starts and self.x > -1 else 0.0
        if self.v and self.th > 1:                                 # I walk towards the robot
            self.think -= dt
            if 0 < ahead < 3.6 and abs(ry - self.y) < 0.9 and self.think <= 0:
                off = ry - self.y                                  # on which side is it? straight ahead: my habit
                side = (-1 if off > 0 else 1) if abs(off) > 0.15 else self.habit
                self.target, self.think = clip(self.y + side * (0.95 - abs(off)), -1.2, 1.2), 0.7
            if 0 < ahead < 1.15 and abs(ry - self.y) < 0.52:
                self.v = 0.0                                       # it is in my way: no step forward, but still to the side
                self.stopped += dt
        self.vy = clip(2.0 * (self.target - self.y), -0.5, 0.5)
        self.x += self.v * cos(self.th) * dt
        self.y += self.vy * dt
        self.now = gap = hypot(rx - self.x, ry - self.y) - ROBOT - BODY    # both have moved: this gap counts
        self.gap = min(self.gap, gap)
        if gap < 1.0:
            self.fast = max(self.fast, rv)
        self.aside = max(self.aside, abs(self.y - self.home))

    def make_room(self):
        """The robot said "Excuse me": a person who stands still takes a step to the side, but not into the wall."""
        if not self.speed:
            wall = HALF_WIDTH - BODY
            self.target = clip(self.home - 0.45 if self.home < 0.5 else self.home + 0.1, -wall, wall)


def make_people():
    west, east, north, south = 3.1416, 0.0, 1.5708, -1.5708
    return [Person("walker", "1 somebody comes towards you", 13.0, 0.0, west, 1.2),
            Person("reader", "2 somebody reads at the shelf", 11.0, 1.15, north),
            Person("left talker", "3 two people talk", 18.5, 0.25, south),
            Person("right talker", "3 two people talk", 18.5, -1.15, north),
            Person("slow walker", "4 somebody walks slowly ahead", 22.0, -0.35, east, 0.45, 17.0)]


class Planner:
    """Tries 27 lanes and 5 speeds, looks 6 seconds into the future, takes the way with the lowest cost."""

    def __init__(self, polite, discomfort, side, announce):
        self.polite, self.discomfort, self.side, self.announce = polite, discomfort, side, announce
        self.lane, self.v = 0.0, SPEED

    def choose(self, x, y, people):
        """The best lane, and the best speed for the metres where people are near."""
        near = [p for p in people if -1.5 < p.x - x < self.announce]
        best = (1e9, self.lane, 0.0)
        for k in range(27):
            for v in (1.0, 0.75, 0.5, 0.25, 0.0):
                c = self.cost(x, y, -1.3 + 0.1 * k, v * SPEED, near)
                if c < best[0]:
                    best = (c, -1.3 + 0.1 * k, v * SPEED)
        if best[0] > 9e5:                                             # every way ends in a collision: keep the lane and brake
            self.v = 0.0
            return self.lane, self.v
        self.lane = best[1]
        close = any(hypot(p.x - x, p.y - y) - ROBOT - BODY < NEAR for p in near)      # the same rule as in cost()
        self.v = best[2] if close else SPEED
        return self.lane, self.v

    def cost(self, x, y, lane, slow, near):
        dt, start = 0.25, x
        close = any(hypot(p.x - x, p.y - y) - ROBOT - BODY < NEAR for p in near)
        cost = 0.5 * abs(lane - self.lane) + MIDDLE * abs(lane)       # do not change your mind, drive in the middle
        for i in range(24):
            v = slow if close else SPEED                              # slow only where people are near
            x += v * dt
            y += clip(1.5 * (lane - y), -0.9 * v, 0.9 * v) * dt
            t, close = (i + 1) * dt, False
            for p in near:
                px, py = p.x + p.v * cos(p.th) * t, p.y               # they simply walk on
                dx, dy = x - px, y - py
                gap = hypot(dx, dy) - ROBOT - BODY
                close = close or gap < NEAR
                if gap < 0.08 + 0.02 * min(t, 2):
                    return 1e6                                        # a collision
                if self.polite and gap < 3:
                    ahead = dx * cos(p.th) + dy * sin(p.th)
                    left = -dx * sin(p.th) + dy * cos(p.th)
                    cost += self.polite * self.discomfort(gap, ahead, left, v) * dt
                if self.side and p.v and p.th > 1 and abs(dx) < 0.6 and (dy > 0) == (self.side == "right"):
                    cost += 0.5                                       # people expect the other side
        return cost + LOST_METRE * (start + 6 * SPEED - x)


def too_close(x, y, people):
    """Is somebody right in front of the cart? A line in a program is no protective device: a real cart needs one of its own (E3)."""
    return any(0 < p.x - x < 0.95 and abs(p.y - y) < 0.45 for p in people)


class Judge:
    """Watches the drive and gives points from 0 to 10 to every situation."""

    def __init__(self, people):
        self.people, self.between, self.t = people, False, 0.0

    def watch(self, dt, x, y, v):
        self.t += dt
        a, b = self.people[2], self.people[3]
        if abs(x - a.x) < 0.3 and b.y < y < a.y:
            self.between = True

    def now(self):
        """For the control panel: the gap to the nearest person, and where everybody is."""
        places = {f"{c}{k}": getattr(p, c) for k, p in enumerate(self.people) for c in "xy"}
        return dict(gap=min(p.now for p in self.people), **places)

    def points(self, scene):
        group = [p for p in self.people if p.scene == scene]
        gap, fast = min(p.gap for p in group), max(p.fast for p in group)
        lost, why = [], []
        for value, text in ((clip((0.6 - gap) * 10, 0, 5), "close"), (clip((fast - 0.5) * 4, 0, 2), "fast"),
                            (1 if max(p.aside for p in group) > 0.3 else 0, "steps aside"),
                            (2 if max(p.stopped for p in group) > 0.2 else 0, "cannot walk on"),
                            (3 if scene[0] == "3" and self.between else 0, "drives between them")):
            lost.append(value)
            if value >= 0.05:
                why.append(text)
        return max(0.0, 10 - sum(lost)), gap, ", ".join(why) or "nothing to complain about"

    def report(self, x, out=print):
        """Prints the result and returns it for the table of the control panel."""
        out(f"{'situation':32s}{'gap':>8s}{'comfort':>9s}   why")
        total, arrived = [], x >= GOAL
        for scene in sorted({p.scene for p in self.people}):
            met = min(p.gap for p in self.people if p.scene == scene) < 3
            points, gap, why = self.points(scene)
            total.append(points if met else 0)                        # nobody was served there: no points
            out(f"{scene:32s}{gap:7.2f}m{points:9.1f}   {why}" if met else f"{scene:32s}  not reached")
        comfort = sum(total) / len(total)
        out(f"Comfort {comfort:.1f} of 10.  " +
            (f"Arrived after {self.t:.1f} s." if arrived else f"NOT ARRIVED: stopped at {x:.1f} m, {self.t:.0f} s."))
        return dict(comfort=comfort, first=total[0], gap=100 * min(p.gap for p in self.people),
                    time=self.t if arrived else None, stopped=None if arrived else x)


def steer(y, th, lane, v):
    """Speed and turning rate that bring the robot onto its lane."""
    want = clip(1.5 * (lane - y), -0.75, 0.75)
    return v * max(0.3, cos(want - th)), 3.0 * (want - th) if v > 0.05 else -1.5 * th


class Stage:
    """Moves the figures and draws the map (robot orange, people teal)."""

    def __init__(self, robot, people):
        self.robot, self.people, self.n, self.until = robot, people, 0, 0.0
        me = robot.getSelf()
        self.me = (me.getField("translation"), me.getField("rotation"))
        self.eye, self.x = robot.getFromDef("VIEW").getField("position"), 0.0
        self.nodes, self.phase = [], [0.0] * len(people)
        for k, p in enumerate(people):
            f = [robot.getFromDef(f"P{k}").getField(n) for n in ("translation", "rotation")]
            limbs = [robot.getFromDef(f"P{k}_{n}").getField("rotation") for n in ("LEG_A", "LEG_B", "ARM_A", "ARM_B")]
            ring = robot.getFromDef(f"P{k}_RING").getField("translation")
            self.nodes.append((f, limbs, ring))
        self.dots = [robot.getFromDef(f"DOT{i}").getField("translation") for i in range(8)]
        self.d = d = robot.getDevice("map")
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, d.getWidth(), d.getHeight())
        d.setColor(0xCCD5DB)
        d.fillRectangle(0, 8, d.getWidth(), 3)
        d.fillRectangle(0, 8 + int(2 * HALF_WIDTH * 20) + 6, d.getWidth(), 3)

    def say(self, text):
        self.robot.setLabel(1, text, 0.36, 0.03, 0.12, 0x5B51B8, 0, "Arial")
        self.until = 3.0

    def draw(self, x, y, th, v, lane, wish, t):
        self.me[0].setSFVec3f([x, y, 0])
        self.me[1].setSFRotation([0, 0, 1, th])
        ex, ey, ez = self.eye.getSFVec3f()                         # the camera travels with the cart
        self.eye.setSFVec3f([ex + x - self.x, ey, ez])
        self.x = x
        px, py = x, y
        for dot in self.dots:                                      # the way it wants to go, shown on the floor
            for _ in range(4):
                px, py = px + 0.1, py + clip(1.5 * (lane - py), -0.75, 0.75) * 0.1
            dot.setSFVec3f([px + 0.25, py, 0.004 if wish else -1])     # no dots: the cart wants to stop
        for k, (p, (where, limbs, ring)) in enumerate(zip(self.people, self.nodes)):
            where[0].setSFVec3f([p.x, p.y, 0])
            where[1].setSFRotation([0, 0, 1, p.th])
            pace = hypot(p.v, p.vy)                                # steps to the side are steps, too
            self.phase[k] += 0.032 * 6.3 * (0.6 + 0.4 * pace / 1.2)
            swing = 0.55 * clip(pace / 1.2, 0, 1) ** 0.6 * sin(self.phase[k])
            for limb, s in list(zip(limbs, (swing, -swing, -swing, swing)))[:4 if p.speed else 2]:   # who stands moves only the legs
                limb.setSFRotation([0, 1, 0, s])
            red = hypot(x - p.x, y - p.y) - ROBOT - BODY < 0.6
            ring.setSFVec3f([0, 0, 0.004 if red else -1])
        self.n += 1
        if self.n % 6 == 0:
            d, k = self.d, 20
            for p in self.people:
                d.setColor(0x0B8A8F)
                d.fillOval(int(10 + p.x * 17), int(11 + (HALF_WIDTH - p.y) * k), 2 if p.speed else 5, 2 if p.speed else 5)
            d.setColor(0xE4572E)
            d.fillOval(int(10 + x * 17), int(11 + (HALF_WIDTH - y) * k), 2, 2)
        if self.until > 0:
            self.until -= 0.032
            if self.until <= 0:
                self.robot.setLabel(1, "", 0.36, 0.03, 0.12, 0x5B51B8, 0, "Arial")
