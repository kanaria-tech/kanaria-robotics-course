"""Hand, things, display and the map of all runs. You do not need to change this file."""
import sys
from math import log2

#         name, node, friction material, mass (kg), friction in the table of the robot, breaks above (N), name in the results
THINGS = [("paper cup", "CUP", "cup", 0.20, 0.40, 5.0, "cup"), ("egg", "EGG", "egg", 0.06, 0.40, 25.0, "egg"),
          ("wooden block", "BLOCK", "block", 0.80, 0.50, 300.0, "wood"), ("glass bottle", "BOTTLE", "bottle", 0.50, 0.35, 60.0, "bottle"),
          ("steel block", "STEEL", "steel", 3.00, 0.30, 2000.0, "steel")]
PLACES = (-0.72, -0.36, 0.0, 0.36, 0.72)
OPEN, HIGH, LOW = 0.0, 0.0, -0.205
STRONGEST = 400.0           # newton, the program cuts every larger force to this
LOST = 0.025                # metres of slip. We chose this limit: from here on the thing counts as dropped
WIDE = 0.124                # metres between the two finger pads when both fingers stand at 0 (see the world: 2 x (75 - 11.5 - 1.5) mm)
THING = 0.060               # metres. For the contact every thing is a box of this width
NEAR = 0.0001               # metres. The pads touch the thing when the opening is at most this much wider than the thing


def newton(force):
    """Small forces with two decimals: the cup breaks above 5.00 N, and 5.02 N is too much."""
    return f"{force:.2f}" if force < 9.995 else f"{force:.1f}"


class Gripper:
    def __init__(self, supervisor, panel, acceleration, less_friction):
        self.s, self.panel, self.dt, self.acceleration = supervisor, panel, int(supervisor.getBasicTimeStep()), acceleration
        names = ("carriage", "lift", "left", "right")
        self.motor = {n: supervisor.getDevice(n) for n in names}
        self.sensor = {n: supervisor.getDevice(n + " position") for n in names}
        for sensor in self.sensor.values():
            sensor.enable(self.dt)
        self.things = list(range(len(THINGS)))
        self.results, self.old, self.live = [], (0.0, 0.0), ("nothing", 0.0, 0.0)
        self.real_friction(less_friction)
        self.board = Board(supervisor.getDevice("board"))
        panel.draw(MAP, map_of(panel))
        self.fingers_to(OPEN)
        self.step(50)

    def real_friction(self, less):
        """The world has the friction of the table. Here it becomes smaller, and the robot is not told."""
        contacts = self.s.getRoot().getField("children").getMFNode(0).getField("contactProperties")
        table = {t[2]: t[4] for t in THINGS}
        for i in range(contacts.getCount()):
            node = contacts.getMFNode(i)
            node.getField("coulombFriction").setMFFloat(0, (1 - less) * table[node.getField("material2").getSFString()])

    def step(self, n=1):
        for _ in range(n):
            self.panel.show(thing=self.live[0], force=self.live[1], slip=self.live[2])
            if self.s.step(self.dt) == -1:
                sys.exit()

    def fingers_to(self, x):
        for n in ("left", "right"):
            self.motor[n].setAvailableForce(100)
            self.motor[n].setPosition(x)
            self.motor[n].setVelocity(0.4)

    def press(self, force):
        """Both fingers get the same force. A small correction keeps them symmetric, like the gears in a real gripper."""
        now = (self.sensor["left"].getValue(), self.sensor["right"].getValue())
        speed = [(a - b) / (self.dt / 1000) for a, b in zip(now, self.old)]
        self.old = now
        middle = 400 * (now[0] - now[1])
        self.motor["left"].setForce(force - middle - 6 * speed[0])
        self.motor["right"].setForce(force + middle - 6 * speed[1])

    def touches(self):
        """The opening tells it: when it is as wide as the thing, both fingers touch the thing. Each finger has then moved 32 mm."""
        return WIDE - self.sensor["left"].getValue() - self.sensor["right"].getValue() <= THING + NEAR

    def go(self, name, x, speed, acceleration=-1):
        self.motor[name].setAcceleration(acceleration)
        self.motor[name].setVelocity(speed)
        self.motor[name].setPosition(x)

    def lift(self, i, rule):
        """Goes to thing number i, grips it, lifts it, holds it for a moment and puts it down again."""
        name, node, _, mass, friction, limit, _ = THINGS[i]
        thing = self.s.getFromDef(node)
        self.go("carriage", PLACES[i] - PLACES[0], 1.5, 4)
        self.step(200 if i else 20)
        self.go("lift", LOW, 0.8, 4)
        self.step(130)
        self.old = (self.sensor["left"].getValue(), self.sensor["right"].getValue())
        height = lambda: thing.getPosition()[2] - self.sensor["lift"].getValue()          # the thing, seen from the hand
        force, strongest, slipped, touch, broken, held, last, start = 0.0, 0.0, 0.0, False, False, True, height(), height()
        for n in ("left", "right"):
            self.motor[n].setAvailableForce(600)
        for k in range(530):
            if k == 80:                                 # until now the fingers have closed. From here on the hand goes up
                self.go("lift", HIGH - 0.03, 2.0, self.acceleration)
            now = height()
            slip = (last - now) / (self.dt / 1000)
            last = now
            touch = touch or self.touches()             # without contact there is no slip, and nothing breaks
            if k <= 80 or slip <= 0.002 or not touch:   # only slip that is faster than 2 mm/s counts
                slip = 0.0
            if held:                                    # a thing that is lost cannot be saved any more: the force stays as it is
                force = max(0.0, min(STRONGEST, rule(force, slip, mass, friction)))
                strongest = max(strongest, force)
                if force > limit and touch and not broken:
                    broken = True
                    self.s.getFromDef(node + "_LOOK").getField("baseColor").setSFColor([0.80, 0.10, 0.10])
            self.press(force)
            self.step()
            slipped = max(slipped, start - height())    # the largest distance until now
            held = slipped < LOST
            self.live = (name, force, 1000 * min(slipped, LOST))
            if k % 3 == 0:
                self.board.plot(i, k, force, slipped)
        result = "broken" if broken else "fine" if held else "dropped"
        self.results.append((strongest, slipped, held, result))
        self.board.result(i, result)
        if held:
            self.go("lift", LOW + 0.002 + slipped, 0.8, 4)
            for _ in range(130):
                self.press(force)
                self.step()
        self.fingers_to(OPEN)
        self.step()                                     # sends the last values of this thing to the panel, also when it was dropped
        self.live = ("nothing", 0.0, 0.0)
        self.step(49)
        if not held:                                    # clear the way for the next thing
            thing.getField("translation").setSFVec3f([PLACES[i] + 0.12, -0.25, 0.051])
            thing.getField("rotation").setSFRotation([0, 0, 1, 0.4])
            thing.resetPhysics()
        self.go("lift", HIGH, 0.8, 4)
        self.step(130)

    def report(self):
        """Prints one line for each thing and returns the numbers for the table of the control panel."""
        print(f"{'thing':15s}{'ordered force':>15s}{'slipped':>10s}{'result':>10s}")
        for thing, (force, slip, held, result) in zip(THINGS, self.results):
            print(f"{thing[0]:15s}{newton(force):>13s} N{f'{1000 * slip:.0f} mm' if held else f'{1000 * LOST:.0f} mm +':>10s}{result:>10s}")
        fine = sum(r[3] == "fine" for r in self.results)
        print(f"{fine} of {len(self.results)} things are fine.", flush=True)
        slips = [1000 * r[1] for r in self.results if r[3] == "fine"]
        names = lambda result: ", ".join(t[6] for t, r in zip(THINGS, self.results) if r[3] == result) or "nothing"
        return {"fine": fine, "broken": names("broken"), "dropped": names("dropped"), "slip": max(slips) if slips else None,
                "forces": " / ".join(newton(r[0]) for r in self.results) + " N"}

    def wait(self):
        """Keeps the map up to date until Webots is closed."""
        seen = None
        while True:
            if seen != len(self.panel.runs):            # a new run, or somebody has cleared the table
                seen = len(self.panel.runs)
                self.panel.draw(MAP, map_of(self.panel))
            self.step()


class Board:
    """Force over time for each thing, and what happened."""

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        d = display
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0x5F6E7B)
        d.drawText("orange: ordered force, 1 to 400 N, each step up is a multiplication     red line: breaks above it     violet: slip", 14, 8)
        for i, thing in enumerate(THINGS):
            d.setColor(0xFFFFFF)
            d.fillRectangle(14 + i * 169, 32, 155, 130)
            if thing[5] <= STRONGEST:
                d.setColor(0xD93B2B)
                d.fillRectangle(14 + i * 169, self.row(thing[5]), 155, 2)
            d.setColor(0x17212B)
            d.drawText(thing[0], 18 + i * 169, 170)

    def row(self, force):
        return int(160 - 126 * min(1.0, max(0.0, log2(max(force, 1.0)) / log2(STRONGEST))))

    def plot(self, i, k, force, slip):
        d, x = self.d, 14 + i * 169 + int(k * 153 / 530)
        d.setColor(0x5B51B8)
        d.fillRectangle(x, 160 - int(100 * min(1.0, slip / 0.05)), 2, 2)
        d.setColor(0xE4572E)
        d.fillRectangle(x, self.row(force), 3, 3)

    def result(self, i, result):
        self.d.setColor(0x2E9E5B if result == "fine" else 0xE4572E)
        self.d.drawText(result, 18 + i * 169, 190)


# ---------------------------------------------------------------- the map of all runs
MAP = "Five things, five windows: how hard did the hand press?"


def map_of(panel):
    """One row for each thing. To the right: the largest ordered force of the run, one unit is twice the force.
    One mark for each run with the same ACCELERATION and LESS_FRICTION as now. Marks of the reflex are below the line:
    there it also counts how quickly the force came. Forces below 0.5 N stand at 0.5 N."""
    from panel import circle, line, text
    place = lambda force: log2(max(force, 0.5))
    drawing = []
    for f in (1, 10, 100):
        drawing += [line([(place(f), -0.6), (place(f), 6.0)], "grey", 0.5), text(place(f), -1.1, f"{f} N")]
    for i, thing in enumerate(THINGS):
        y = 5.4 - 1.35 * i
        drawing += [text(-2.6, y, thing[0]), line([(-1.0, y), (place(STRONGEST), y)], "grey", 0.5)]
        if thing[5] <= STRONGEST:
            drawing.append(line([(place(thing[5]), y - 0.45), (place(thing[5]), y + 0.45)], "act", 3))
    drawing += [text(3.0, 6.6, "right of the red line: breaks, below the grey line: reflex"), text(5.0, -2.1, "dot: fine, ring: dropped, cross: broken")]
    for run in panel.runs:
        if all(run["values"].get(n) == panel[n] for n in ("ACCELERATION", "LESS_FRICTION")):
            results = run["results"]
            for i, (thing, force) in enumerate(zip(THINGS, results["forces"].replace(" N", "").split(" / "))):
                x, y, r = place(float(force)), 5.4 - 1.35 * i - 0.4 * (run["values"].get("RULE") == "reflex"), 0.18
                if thing[6] in results["broken"]:
                    drawing += [line([(x - r, y - r), (x + r, y + r)], "act", 2.5), line([(x - r, y + r), (x + r, y - r)], "act", 2.5)]
                else:
                    fine = thing[6] not in results["dropped"]
                    drawing.append(circle(x, y, r, "ok" if fine else "power", filled=fine))
    return drawing
