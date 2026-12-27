"""Three arms, their loads, the push, the report and the map. You do not need to change this file."""
import ast
import sys
import zlib
from math import degrees, log2, radians
from pathlib import Path

HAND = 0.42                                  # metres from the joint to the hand
LOAD_AT, PUSH_AT, PUSH_TIME, END = 0.5, 4.0, 0.1, 8.0          # seconds
BAND, STILL = 2.0, 0.5                       # degrees. Calm: less than BAND from the target, and moving by less than STILL
NAMES = ("a", "b", "c")                      # the three arms, from left to right
COLOURS = (0x007A80, 0x5B45C2, 0xC8401F)     # as in the curves of the control panel


class Arm:
    def __init__(self, robot, i, target, late):
        self.motor, self.sensor = robot.getDevice(f"motor {i}"), robot.getDevice(f"angle {i}")
        self.link, self.mass, self.box, self.place = (robot.getFromDef(f"{n}{i}") for n in ("LINK", "MASS", "BOX", "PLACE"))
        self.dt = robot.getBasicTimeStep() / 1000
        self.sensor.enable(int(robot.getBasicTimeStep()))
        robot.getFromDef(f"JOINT{i}").setJointPosition(target)
        robot.getFromDef(f"LINE{i}").getField("rotation").setSFRotation([0, -1, 0, target])
        self.old = [target] * (late + 2)     # the measurements that are on their way
        self.target, self.total, self.torque, self.log = target, 0.0, 0.0, []

    def measure(self):
        self.old = self.old[1:] + [self.sensor.getValue()]

    def angle(self):
        """rad, and as old as DELAY says"""
        return self.old[1]

    def speed(self):
        """rad/s, from the last two measurements that have arrived"""
        return (self.old[1] - self.old[0]) / self.dt

    def drive(self, torque):
        self.torque = torque
        self.motor.setTorque(torque)

    def carry(self, load):
        """A load in the hand: more mass, further out. The box is a picture, the physics is in these three fields."""
        mass = 1.2 + load
        middle = (1.2 * 0.30 + load * HAND) / mass
        about = 0.02 + 1.2 * (middle - 0.30) ** 2 + load * (HAND - middle) ** 2
        self.mass.getField("mass").setSFFloat(mass)
        self.mass.getField("centerOfMass").setMFVec3f(0, [middle, 0, 0])
        self.mass.getField("inertiaMatrix").setMFVec3f(0, [0.002, about, about])
        size = max(0.001, 0.105 * load ** (1 / 3))
        self.box.getField("size").setSFVec3f([size, size, size])
        self.place.getField("translation").setSFVec3f([HAND, 0, 0.006 + size / 2])

    def push(self, force):
        self.link.addForceWithOffset([0, 0, -force], [HAND, 0, 0], True)


class Rack:
    def __init__(self, robot, panel, loads, target, delay, push):
        self.robot, self.panel, self.loads, self.push, self.target = robot, panel, loads, push, target
        self.ms = int(robot.getBasicTimeStep())
        self.dt, self.t = self.ms / 1000, 0.0
        self.arms = [Arm(robot, i + 1, radians(target), round(delay / self.dt)) for i in range(3)]
        for k, load in enumerate(loads):
            words = "empty hand" if load == 0 else f"{load:g} kg"
            robot.setLabel(k, words, 0.10 + 0.325 * k, 0.05, 0.12, COLOURS[k], 0.0, "Arial")
        self.program = version(panel)
        panel.draw(MAP, map_of(panel, self.program))
        self._go()
        self.begin = robot.getTime()

    def _go(self):
        if self.robot.step(self.ms) == -1:
            sys.exit()

    def step(self):
        """One time step of 2 ms. Puts the loads into the hands and pushes when it is time. False at the end.
        The torque that the program gives now acts in the next step. In the very first step there is none: the arm sinks by less
        than 0.1 degrees, long before the load comes. The last measurement that counts is the one before END."""
        self.t = round(self.robot.getTime() - self.begin, 3)
        if self.t == LOAD_AT:
            for arm, load in zip(self.arms, self.loads):
                arm.carry(load)
        for arm in self.arms:
            if PUSH_AT <= self.t < PUSH_AT + PUSH_TIME:
                arm.push(self.push)
        self._go()
        self.t = round(self.t + self.dt, 3)
        if self.t >= END:
            return False
        for arm in self.arms:
            arm.measure()
            arm.log.append((self.t, degrees(arm.old[-1]) - self.target, arm.torque))
        return True

    def now(self):
        return {n: degrees(arm.old[-1]) for n, arm in zip(NAMES, self.arms)}

    def report(self):
        """Prints one line for each arm and returns the numbers for the table of the control panel, always left / middle / right.
        works: calm in the last second before the push and in the last second of the run.
        back: seconds from the push until the arm STAYS less than 2 degrees from its target. It may still move inside this band.
        low, down, up: the largest error below the target before and after the push, and above the target."""
        rows = []
        for load, arm in zip(self.loads, self.arms):
            log = [r for r in arm.log if r[0] > LOAD_AT]
            seconds = [[e for t, e, _ in log if end - 1 <= t < end] for end in (PUSH_AT, END)]
            outside = [t for t, e, _ in log if t >= PUSH_AT and abs(e) >= BAND]
            r = {"works": all(max(map(abs, s)) < BAND and max(s) - min(s) < STILL for s in seconds),
                 "back": round(outside[-1] - PUSH_AT + self.dt, 3) if outside else 0.0,
                 "low": max(0.0, -min(e for t, e, _ in log if t < PUSH_AT)),
                 "down": max(0.0, -min(e for t, e, _ in log if t >= PUSH_AT)),
                 "up": max(0.0, max(e for _, e, _ in log)), "effort": max(abs(u) for *_, u in log)}
            rows.append(r)
            print(f"{'Empty hand' if load == 0 else f'{load:g} kg'}: {'works' if r['works'] else 'FAILS'} | "
                  + f"below the target by up to {r['low']:.1f} deg before the push, {r['down']:.1f} deg after it | "
                  + (f"stays within 2 deg from {r['back']:.2f} s after the push on" if r["works"] else "not calm")
                  + f" | above the target by up to {r['up']:.1f} deg | largest torque {r['effort']:.1f} Nm")
        print(f"{sum(r['works'] for r in rows)} of 3 arms hold their load.", flush=True)

        def three(name, unit, digits=1):
            return " / ".join(f"{r[name]:.{digits}f}" for r in rows) + unit
        return {**{n: "works" if r["works"] else "fails" for n, r in zip(NAMES, rows)},
                "back": " / ".join(f"{r['back']:.2f}" if r["works"] else "–" for r in rows) + " s",
                "low": three("low", "°"), "down": three("down", "°"), "up": three("up", "°"), "effort": three("effort", " Nm"),
                "program": self.program}

    def wait(self):
        """The eight seconds are over. Now Webots holds each arm where it is, and the map stays up to date until Webots is closed."""
        self.robot.setLabel(3, "The 8 seconds are over. Webots holds the arms where they are.", 0.10, 0.92, 0.07, 0x17212B, 0.0, "Arial")
        for arm in self.arms:
            arm.motor.setPosition(arm.sensor.getValue())      # not your program, and not the limit MOTOR
        panel, seen = self.panel, None
        while True:
            self._go()
            if seen != len(panel.runs):                       # a new run, or somebody has cleared the table
                seen = len(panel.runs)
                panel.draw(MAP, map_of(panel, self.program))
                self._go()
                for name, p in panel.parameters.items():      # a new drawing empties the fields of the page: fill them again
                    panel._send({"t": "value", "name": name, "value": p.encode(panel.values[name])})


def version(panel):
    """Four signs that change when hold.py changes. Comments and the constants of the control panel do not count."""
    tree = ast.parse(Path(__file__).with_name("hold.py").read_text(encoding="utf-8"))
    tree.body = [p for p in tree.body if not (isinstance(p, ast.Assign) and getattr(p.targets[0], "id", "") in panel.parameters)]
    return f"{zlib.crc32(ast.dump(tree).encode()) % 65536:04x}"


# ---------------------------------------------------------------- the map of all runs
MAP = "What works? Each run is a row of three marks"
STRENGTHS, DELAYS = (0.125, 0.25, 0.5, 1, 2, 4, 8), (0, 20, 40, 60, 80, 100, 120, 140)
LEFT, RIGHT, TOP = -3.6, 3.3, 6.2            # the field: all values that the sliders allow
SIDE, SIZE = 0.17, 0.065                     # from mark to mark, and half the size of a mark


def place(strength, delay):
    """Across: one unit for each doubling of STRENGTH. Upwards: 40 units for one second of DELAY."""
    return log2(strength), 40 * delay


def map_of(panel, program):
    """The runs of this program in which only STRENGTH and DELAY were different. The middle mark stands at the exact place."""
    from panel import circle, line, text
    drawing = [text(0, 7.0, "in a row: left, middle, right arm"), text(0, 6.6, "dot: works, cross: fails"), text(-4.0, 6.3, "DELAY"), text(2.6, -0.95, "STRENGTH")]
    drawing += [line([(LEFT, 0.04 * ms), (RIGHT, 0.04 * ms)], "grey", 0.5) for ms in DELAYS] + [text(-4.05, 0.04 * ms, f"{ms} ms") for ms in DELAYS]
    drawing += [line([(log2(s), -0.15), (log2(s), TOP)], "grey", 0.5) for s in STRENGTHS] + [text(log2(s), -0.45, f"{s:g}") for s in STRENGTHS]
    same = [n for n in panel.values if n not in ("STRENGTH", "DELAY")]
    this = {n: panel.parameters[n].text(panel.values[n]) for n in same}
    runs = {(r["values"]["STRENGTH"], r["values"]["DELAY"]): r["results"] for r in panel.runs
            if r["results"].get("program") == program and all(r["values"].get(n) == this[n] for n in same)}
    for (strength, delay), found in runs.items():
        if not (0.1 <= strength <= 8 and delay <= 0.15):      # only possible with own numbers in hold.py
            continue
        x, y = place(strength, delay)
        for k, n in enumerate(NAMES):
            u = x + SIDE * (k - 1)
            if found.get(n) == "works":
                drawing.append(circle(u, y, SIZE, "ok"))
            else:
                drawing += [line([(u - SIZE, y - SIZE), (u + SIZE, y + SIZE)], "act", 2), line([(u - SIZE, y + SIZE), (u + SIZE, y - SIZE)], "act", 2)]
    return drawing
