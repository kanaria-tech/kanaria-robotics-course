"""The hall with the people, the boxes, the report and the picture in the control panel. You do not need to change this file."""
import random
import sys
from math import ceil, cos, degrees, floor, sin, sqrt

from device import Device
from people import ARM, G, HIGH, LIFTS, LOW, Arm, Person

T95 = (0, 12.71, 4.30, 3.18, 2.78, 2.57, 2.45, 2.36, 2.31, 2.26, 2.23, 2.20)       # t values for 95 %, for 1 to 11 degrees of freedom
AWAY = [0, 0, -5]
MAP = "Every lift, or every person"
WORDS = {"ok": "on the shelf", "high": "too high", "low": "too low", "none": "not picked up"}


class Elbow:
    """One elbow in the world: the muscles and, if there is one, the sleeve."""

    def __init__(self, robot, n, side, person, sleeve, seed, dt, help_, late, fitted, battery):
        name = f"{n}{'LR'[side]}"
        self.motor, self.sensor = robot.getDevice("elbow " + name), robot.getDevice("angle " + name)
        self.sensor.enable(round(1000 * dt))
        self.mass, self.joint, self.hand, self.table, self.shelf = (robot.getFromDef(k + name) for k in ("MASS", "JOINT", "HAND", "TABLE", "SHELF"))
        self.at = [x.getSFVec3f() for x in (k.getField("translation") for k in (self.hand, self.table, self.shelf))]
        for part in ("UPPER", "LOWER"):                       # the sleeve is on this arm, or it is not to be seen
            robot.getFromDef(part + name).getField("scale").setSFVec3f([1, 1, 1] if sleeve else [0.001] * 3)
        self.arm, self.dt = Arm(person, side, sleeve, seed, dt), dt
        self.device = Device(help_, late, fitted, person, battery, dt) if sleeve else None
        self.joint.getField("jointParameters").getSFNode().getField("dampingConstant").setSFFloat(0.45 if sleeve else 0.15)
        self.q, self.old, self.loaded, self.look = LOW, LOW, None, None
        self.own = self.pull = 0.0                            # Nm now: the muscles, the motor
        self.sum = Sums(dt)
        self.load()

    def load(self):
        """A box in the hand is more mass, further out."""
        torque, about = self.arm.load()                       # the same numbers as in people.py
        mass = ARM * self.arm.p.forearm[0] + self.arm.box + self.arm.sleeve
        middle = torque / (G * mass)
        about -= mass * middle ** 2
        self.mass.getField("mass").setSFFloat(mass)
        self.mass.getField("centerOfMass").setMFVec3f(0, [0, 0, -middle])
        self.mass.getField("inertiaMatrix").setMFVec3f(0, [about, about, 0.002])
        self.loaded = self.arm.box

    def step(self, rule, after):
        self.q = self.sensor.getValue()
        turned, self.old = self.q - self.old, self.q
        arm = self.arm
        if arm.done:
            return
        self.sum.turned(arm, self.own, self.pull, turned)     # what the torques of the last step have done
        self.own = arm.step(self.q, turned / self.dt)
        if arm.news and self.device:
            self.device.share = max(0.0, min(0.95, after(self.device.share, max(0.0, degrees(HIGH - arm.top)))))
        if arm.done:                                          # this arm rests now, also if others still work
            self.own = self.pull = arm.torque = 0.0
        else:
            if arm.box != self.loaded:
                self.load()
            self.pull = self.device.step(arm, self.q, turned / self.dt, rule) if self.device else 0.0
        self.sum.torques(arm, self.own, self.pull, self.device.cuff() if self.device else 0.0)
        self.motor.setTorque(self.own + self.pull)

    def show(self):
        """Puts the three pictures of the box where they belong. The physics is in load()."""
        arm = self.arm
        last = arm.marks[-1] if arm.marks else ""
        here = 0 if arm.box else 1 if arm.phase != "down" or last == "none" else 2 if last == "ok" else 3
        reach = [0.33 * sin(self.q) - 0.33 * sin(LOW), 0.0, 0.33 * cos(LOW) - 0.33 * cos(self.q)]      # 0: in the hand, 1: table, 2: shelf, 3: dropped, under the shelf
        if here == 0:
            self.hand.getField("translation").setSFVec3f([a + b for a, b in zip(self.at[0], reach)])
        if here != self.look:
            self.look = here
            for k, node in enumerate((self.hand, self.table, self.shelf)):
                if k != min(here, 2):
                    node.getField("translation").setSFVec3f(AWAY)
                elif k:
                    node.getField("translation").setSFVec3f(self.at[k] if here < 3 else [*self.at[2][:2], self.at[1][2]])


class Sums:
    """What is added up for the report. It begins when the first lift begins: the first pause belongs to no lift."""

    def __init__(self, dt):
        self.dt, self.lift, self.now = dt, 0, [0.0, 0]
        self.lifts = []                                       # for each lift: the average size of the muscle torque in Nm, with the way back and the pause
        self.mine = self.motors = 0.0                         # J on the way up and at the top: the muscles, the motor
        self.joule = self.cuff = 0.0                          # J from the battery; the largest force of the motor under the cuff in N

    def turned(self, arm, own, pull, angle):
        """These two torques have turned the elbow by this angle. Only work in the direction of the torque counts."""
        if arm.lift:
            if arm.phase in ("up", "top"):
                self.mine += max(0.0, own * angle)
                self.motors += max(0.0, pull * angle)
            self.joule += max(0.0, pull * angle) + 0.05 * pull ** 2 * self.dt          # work, and heat in the motor

    def torques(self, arm, own, pull, cuff):
        """The torques of the next step"""
        if arm.lift > self.lift or arm.done:
            if self.lift:
                self.lifts.append(self.now[0] / self.now[1])
            self.lift, self.now = arm.lift, [0.0, 0]
        if arm.lift and not arm.done:
            self.now = [self.now[0] + abs(own), self.now[1] + 1]
            self.cuff = max(self.cuff, cuff)

    def effort(self):
        """The average of all lifts. Every lift counts the same."""
        return sum(self.lifts) / len(self.lifts)

    def part(self):
        """Percent of the lifting work that the muscles do. None if nothing was lifted."""
        both = self.mine + self.motors
        return 100 * self.mine / both if both > 1e-9 else None


def mean(values):
    """The average of the values that exist, or None"""
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def interval(change):
    """The average of several people and the 95 % interval of this average"""
    k, m = len(change), sum(change) / len(change)
    half = T95[k - 1] * sqrt(sum((c - m) ** 2 for c in change) / (k - 1) / k)
    return m, m - half, m + half


class Hall:
    def __init__(self, robot, panel, people, group, strength, help_, late, fitted, battery):
        self.robot, self.panel, self.ms = robot, panel, int(robot.getBasicTimeStep())
        dice, dt = random.Random(group), self.ms / 1000
        persons = [Person(strength)] if people == 1 else [Person(strength, dice) for _ in range(people)]
        self.pairs = []                                       # for each person: the arm with the sleeve, the arm without
        for n, p in enumerate(persons):
            seed = 100 * group + n
            arms = [Elbow(robot, n + 1, side, p, (side == 1) == p.coin, seed, dt, help_, late, fitted, battery) for side in (0, 1)]
            self.pairs.append((arms[1], arms[0]) if p.coin else (arms[0], arms[1]))
        for n in range(len(persons) + 1, 13):                 # the others wait, without a sleeve
            for side in "LR":
                for part in ("UPPER", "LOWER"):
                    robot.getFromDef(f"{part}{n}{side}").getField("scale").setSFVec3f([0.001] * 3)
        if people > 1:
            view = robot.getFromDef("VIEW")
            view.getField("position").setSFVec3f([-2.2, -6.0, 5.2])
            view.getField("orientation").setSFRotation([-0.2180, 0.2797, 0.9350, 1.3901])
        self.steps, self.change = 0, None
        for p in panel.plots:                                 # what one unit of the drawing is
            if p["title"] == MAP:
                p["unit"] = "lift" if people == 1 else ""
        self._draw()
        self._go()
        for pair in self.pairs:                               # the first value of the sensors
            for e in pair:
                e.old = e.sensor.getValue()

    def _go(self):
        if self.robot.step(self.ms) == -1:
            sys.exit()

    def step(self, rule, after):
        """One time step of 4 ms for everybody. False when all twelve lifts are done."""
        for a, b in self.pairs:
            a.step(rule, after)
            b.step(rule, after)
            if self.steps % 10 == 0:
                a.show()
                b.show()
        self.steps += 1
        self._go()
        if self.steps % 250 == 0:
            self._draw()
        return not all(e.arm.done for pair in self.pairs for e in pair)

    def now(self):
        a, b = self.pairs[0]
        return {"bare": b.own, "own_now": a.own, "motor": a.pull, "box": 12.0 if a.arm.box else None}

    def report(self):
        """Prints one line for each person, and one for the result, and returns the numbers for the table of the control panel."""
        self.change = [100 * (a.sum.effort() / b.sum.effort() - 1) for a, b in self.pairs]
        k = len(self.change)
        for n, (a, b) in enumerate(self.pairs):
            count, part = a.arm.marks.count, a.sum.part()
            print((f"Person {n + 1:2d}: " if k > 1 else "") + f"effort {a.sum.effort():.2f} Nm with the sleeve, {b.sum.effort():.2f} Nm without: {self.change[n]:+.0f} % | "
                  f"own part of the lifting work {'-' if part is None else format(part, '.0f')} % | boxes on the shelf {count('ok')} of {LIFTS}, too high {count('high')}, too low {count('low')}, "
                  f"not picked up {count('none')} | bare arm {b.arm.boxes} | hand opens at {degrees(a.arm.top):.1f} deg in the last lift | cuff {a.sum.cuff:.0f} N | battery {a.sum.joule / LIFTS:.1f} J per lift")
        r = {"change": mean(self.change), "own": mean([a.sum.part() for a, _ in self.pairs]), "boxes": mean([a.arm.boxes for a, _ in self.pairs]),
             "bare_boxes": mean([b.arm.boxes for _, b in self.pairs]), "cuff": max(a.sum.cuff for a, _ in self.pairs), "joule": mean([a.sum.joule / LIFTS for a, _ in self.pairs])}
        if k > 1:
            m, low, high = interval(self.change)
            r.update(low=low, high=high, harder=sum(c > 0 for c in self.change))
            print(f"{k} people: {m:+.0f} % on average, 95 % interval {low:+.0f} to {high:+.0f} % | from {min(self.change):+.0f} to {max(self.change):+.0f} % | more effort for {r['harder']}", flush=True)
        else:
            a, m = self.pairs[0][0], r["change"]
            r["open"] = degrees(a.arm.top)
            print("Lift by lift: " + ", ".join(f"{n} {WORDS[x]}" for n, x in enumerate(a.arm.marks, 1)))
            print(f"The effort of the arm with the sleeve is {abs(m):.0f} % {'smaller' if m < 0 else 'larger'} than that of the arm without.", flush=True)
        self._draw()
        return r

    def wait(self):
        """Everybody rests. The picture stays until Webots is closed."""
        while True:
            for pair in self.pairs:
                for e in pair:
                    e.motor.setTorque(0.0)
            self._go()

    # ------------------------------------------------------------ the picture in the panel
    def _draw(self):
        self.panel.draw(MAP, lifts_of(*self.pairs[0]) if len(self.pairs) == 1 else people_of(self))


def lifts_of(a, b):
    """One person: the effort in each lift, with the sleeve and without, and below what happened to the boxes."""
    from panel import circle, line, text
    most = max([6.0] + a.sum.lifts + b.sum.lifts)
    grid = 2 if most <= 8 else 5 if most <= 20 else 10
    top = grid * ceil(most / grid - 1e-9)                     # the scale follows the largest value
    Y = lambda v: 10 * v / top
    out = [line([(0.4, Y(v)), (12.6, Y(v))], "grey", 0.5) for v in range(0, top + 1, grid)] + [text(-0.45, Y(v), f"{v} Nm") for v in range(0, top + 1, grid)]
    out += [text(n, -0.75, str(n)) for n in (1, 3, 6, 9, 12)] + [text(6.5, -1.5, "number of the lift"), text(6, 11.0, "effort in each lift: average size of the muscle torque")]
    for e, colour in ((b, "grey"), (a, "sense")):
        pts = [(n + 1, Y(v)) for n, v in enumerate(e.sum.lifts)]
        out += ([line(pts, colour, 2)] if len(pts) > 1 else []) + [circle(x, y, 0.16, colour) for x, y in pts]
    if len(a.sum.lifts) > 1 and len(b.sum.lifts) > 1:         # the words stand where the other curve is not
        up = 1 if a.sum.lifts[1] > b.sum.lifts[1] else -1
        out += [text(4, Y(a.sum.lifts[1]) + 0.9 * up, "with the sleeve"), text(4, Y(b.sum.lifts[1]) - 0.9 * up, "without")]
    signs = {"ok": "\u2713", "high": "\u2191", "low": "\u2193", "none": "\u2013"}
    for e, y, name in ((a, -2.6, "sleeve"), (b, -3.5, "without")):
        out += [text(-0.45, y, name)] + [text(n, y, signs[m], "ok" if m == "ok" else "act") for n, m in enumerate(e.arm.marks, 1)]
    return out + [text(6.5, -4.5, "box: \u2713 on the shelf   \u2191 too high   \u2193 too low   \u2013 not picked up")]


def people_of(hall):
    """Up to twelve people: one circle and the boxes of each, the average and its interval. The scale follows the values."""
    from panel import circle, line, text
    change = hall.change or [100 * (sum(a.sum.lifts) / sum(b.sum.lifts[:len(a.sum.lifts)]) - 1) if a.sum.lifts and len(b.sum.lifts) >= len(a.sum.lifts) else None for a, b in hall.pairs]
    known = [c for c in change if c is not None]
    m, low, high = interval(known) if len(known) == len(change) > 1 else (0.0, 0.0, 0.0)
    least, most = min([-60.0, low] + known), max([40.0, high] + known)
    grid = next(g for g in (20, 50, 100, 200, 500, 1000, 5000) if ceil(most / g) - floor(least / g) <= 8)
    left, right = floor(least / grid), ceil(most / grid)
    X = lambda c: 1.6 + 9.4 * (c / grid - left) / (right - left)
    out = [line([(X(v * grid), 0.2), (X(v * grid), 10.4)], "ink" if v == 0 else "grey", 1.5 if v == 0 else 0.5) for v in range(left, right + 1)]
    out += [text(X(v * grid), -0.45, f"{v * grid} %".replace("-", "\u2212")) for v in range(left, right + 1)]
    out += [text(X(left * grid / 2), 11.0, "less effort than the bare arm"), text(X(right * grid / 2), 11.0, "more"), text(12.4, 11.0, "boxes"), text(6.3, -1.5, "change of the effort, one circle for each person")]
    for n, c in enumerate(change):
        if c is not None:
            out += [circle(X(c), 10.0 - 0.65 * n, 0.17, "act" if c > 0 else "ok"), text(12.4, 10.0 - 0.65 * n, str(hall.pairs[n][0].arm.boxes))]
    if len(known) == len(change) > 1:
        out += [line([(X(low), 1.2), (X(high), 1.2)], "think", 5), circle(X(m), 1.2, 0.24, "think"), text(0.4, 1.2, "average")]
    return out
