"""The simulated robot, its tests and the measurements. You do not need to change this file.
(And do not look into it before you have found the six faults of experiment 7. The answers are near the end.)"""
import random
import sys
from math import asin, atan2, cos, degrees, hypot, pi, sin
from statistics import median

from controller import Supervisor

from parts import (BATTERIES, BAY, COMPUTERS, DRIVER, G, GUIDES, MOTORS, RAMP, RISE, SLOPE, STANDS, TASKS, TRACK, WHEELS, Drive, budgets, mass,
                   needed_torque, price, real, steady, warnings)

FOOT = 3.0                              # m: here the ramp begins
TOP = FOOT + RAMP * cos(SLOPE)
COUNTS = 1500                           # counts of the wheel counter for one turn of the wheel
ASIDE = 0.475                           # m: the middle of the robot may not be further to the side. The wall is at 0.6 m
MINUTES = {"drive": 3, "battery": 2, "one wheel": 2, "wheels up": 5, "push": 5, "sensor": 5, "rule": 0}
HELD = {"battery": (1.0, 1.0), "one wheel": (1.0, 0.0)}          # power of both motors while somebody holds the wheels (only in a simulator!)


def limit(value, most):
    return max(-most, min(most, value))


class Bookworm:
    def __init__(self, motor, wheel, battery, computer, guide, task, speed, start, number, sick, test, left, right, panel=None):
        self.s = Supervisor()
        self.dt = int(self.s.getBasicTimeStep())
        self.fault, self.sick, self.test = None, sick, test
        if sick:                                                          # a robot of another group: always the same good list of parts
            motor, wheel, battery, computer, guide, task, speed, start = "middle", 80, "pack11", "small", "count", "whole", 0.35, 1.0
            number, self.fault = 0, FAULTS[sick]
        self.list = (motor, wheel, battery, computer, guide)
        self.speed, self.start, self.task = speed, start, task
        self.goal, self.seconds = TASKS[task]
        r = self.real = real(number)
        if self.fault == "battery plug":
            r["ohm"] = 100.0                                              # 20 ohm between the battery and the robot
        if self.fault == "small wheel":
            r["left"] = 0.98
        if self.fault == "tight gears":
            r["rub"] = (1.0, 12.0)
        self.chance = random.Random(77 * r["seed"] + sick)
        self.budgets = budgets(*self.list, speed, task)
        self.kg = mass(*self.list) * r["more"]
        self.electric = Drive(motor, battery, computer, r["charge"], r["ohm"], r["strength"], r["rub"])
        self.radius = wheel / 2000                                        # m, the number in the program
        self.believed = (self.radius * left, self.radius * right)
        self.volts = BATTERIES[battery]["label"]
        self._build(motor, wheel, battery, computer, guide, r)
        self._show_budgets(panel)
        # measured values, and what the program believes
        self.time, self.count, self.x, self.y, self.z, self.pitch, self.roll = 0.0, 0, 0.0, 0.0, 0.0, 0.0, 0.0
        self.angle, self.shaft, self.shaft_speed, self.turning = [0.0, 0.0], [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]
        self.counts, self.lost = [0, 0], [0.0, 0.0]
        self.duty = [0.0, 0.0]
        self._forget()
        self.awake, self.distance, self.tape, self.sees_tape = False, 4.0, 0.0, True
        self.off_until, self.restarts, self.dead, self.over, self.end, self.gap = 0.2, 0, False, 0.0, "", 0.0
        self.log = dict(volts=99.0, amps=0.0, motor=0.0, hot=0.0)
        self.found = {}
        self._place()
        self.s.step(self.dt)
        self._measure()
        self.last = [s.getValue() for s in self.counters]

    # ------------------------------------------------------------ the world
    def _node(self, name, field):
        return self.s.getFromDef(name).getField(field)

    def _build(self, motor, wheel, battery, computer, guide, r):
        """Gives the robot of the world the chosen parts."""
        s, m = self.s, MOTORS[motor]
        self.me = s.getSelf()
        e, self.inertia = self.electric, []
        for k, (side, factor) in enumerate((("LEFT", r["left"]), ("RIGHT", r["right"]))):
            for part in ("_SHAPE", "_TYRE"):
                self._node(side + part, "radius").setSFFloat(self.radius * factor)
            self._node(side + "_RIM", "radius").setSFFloat(0.6 * self.radius)
            self._node(side + "_PHYSICS", "mass").setSFFloat(WHEELS[wheel]["mass"])
            # The rotor of the motor turns with the wheel, and behind the gears it feels heavy. As usual in simulators we add this to the wheel,
            # and only for turning around its axle. (It belongs to the drive: a wheel alone could never have such an inertia.)
            rotor = 0.02 * e.pull[k] * e.back[k] / e.ohm                  # kg m2
            tyre = 0.5 * WHEELS[wheel]["mass"] * self.radius ** 2
            self._node(side + "_PHYSICS", "inertiaMatrix").setMFVec3f(0, [tyre, tyre, tyre + rotor])
            self.inertia.append(tyre + rotor)
        down = 0.0125 - self.radius                                       # the ball at the back always touches the floor
        for name in ("CASTER", "CASTER_BALL"):
            self._node(name, "translation").setSFVec3f([-0.115, 0, down])
        self._node("POST", "translation").setSFVec3f([-0.115, 0, (down + 0.0135) / 2])
        self._node("POST_SHAPE", "height").setSFFloat(0.0135 - down)
        self._node("EYE", "translation").setSFVec3f([0.085, 0, 0.010 - self.radius if guide == "tape" else 0.008])
        a, b, c = sorted((v / 1000 for v in BATTERIES[battery]["size"]), reverse=True)
        fits = max(x / y for x, y in zip(sorted(BATTERIES[battery]["size"]), sorted(BAY))) <= 1
        self._node("BATTERY_BOX", "size").setSFVec3f([a, b, c])
        self._node("BATTERY", "translation").setSFVec3f([-0.055 if fits else -0.02, 0, 0.0175 + c / 2 if fits else 0.0685 + c / 2])
        self._node("BOOKS", "translation").setSFVec3f([-0.02, 0, 0.0685 if fits else 0.0685 + c])          # too large for its place: it goes on top
        self._node("COMPUTER_BOX", "size").setSFVec3f([0.05, 0.03, 0.012] if computer == "small" else [0.065, 0.075, 0.020])
        body = self.kg - 2 * WHEELS[wheel]["mass"]
        high = 0.05 if fits else 0.085
        self._node("BODY", "mass").setSFFloat(body)
        self._node("BODY", "centerOfMass").setMFVec3f(0, [-0.025, 0, high])
        self._node("BODY", "inertiaMatrix").setMFVec3f(0, [body * (0.13 ** 2 + 0.10 ** 2) / 12, body * (0.22 ** 2 + 0.10 ** 2) / 12, body * (0.22 ** 2 + 0.13 ** 2) / 12])
        self.motors = [s.getDevice("left"), s.getDevice("right")]
        self.counters = [s.getDevice("left counter"), s.getDevice("right counter")]
        self.sonar = s.getDevice("distance")
        for d in self.counters + [self.sonar]:
            d.enable(self.dt)
        for w in self.motors:
            w.setTorque(0)

    def _place(self):
        """Puts the robot, the table and the tools for the tests into their places."""
        high = RISE if self.goal > FOOT else 0.0
        self._node("TABLE", "translation").setSFVec3f([self.goal + 0.508, 0, high])
        self._node("GOAL", "translation").setSFVec3f([self.goal, 0, high])
        if self.list[4] != "tape":
            self._node("TAPE", "translation").setSFVec3f([0, 0, -5])
        if self.sick:
            self._node("FLAG", "translation").setSFVec3f([0, 0, 0])
        lift = 0.0
        if self.test == "wheels up":
            self._node("BLOCK", "translation").setSFVec3f([0, 0, 0])
            lift = 0.07 + 0.0135 - self.radius - 0.012
            self._node("BLOCK", "translation").setSFVec3f([0, 0, self.radius + lift - 0.0125 - 0.07])
        if self.test == "push":
            self._node("RULER", "translation").setSFVec3f([0, 0, 0])
        if self.test == "sensor":
            self._node("CARTON", "translation").setSFVec3f([0.608, 0, 0])
        self.home = [0.0, self.real["side"], self.radius + lift + 0.0005]
        self.me.getField("translation").setSFVec3f(self.home)
        self.me.getField("rotation").setSFRotation([0, 0, 1, self.real["turn"] * pi / 180])

    def _show_budgets(self, panel):
        """Six bars on the panel, and the same as a table in the console. Calculated for the list, not for one of the robots with unequal parts."""
        rows = [(n, 100 * need / most, f"{need:.3g} of {most:.3g} {unit}") for n, need, most, unit in self.budgets]
        care = warnings(*self.list)
        if panel:
            from panel import box, line, text
            shapes = []
            for k, (name, share, words) in enumerate(rows):               # the picture is drawn in per cent: 100% are 100 units
                y, long = 55 - 10 * k, min(share, 160)
                colour = "act" if share > 100 else "power" if share > 70 else "ok"
                shapes += [box(45 + long / 2, y, long, 5.5, colour), text(15, y, name), text(240, y, f"{share:.0f}% ({words})" if share < 1000 else "far too much")]
            shapes += [text(145, -7 - 9 * k, words, "act") for k, words in enumerate(care[:3])]
            panel.draw("The six budgets of your list", shapes + [line([(145, 0), (145, 61)], "ink", 2), text(145, 65, "100%"), line([(45, 0), (45, 61)], "grey", 1)])
        print("Your list: " + ", ".join((MOTORS[self.list[0]]["name"], f"wheels {self.list[1]} mm", BATTERIES[self.list[2]]["name"], COMPUTERS[self.list[3]]["name"], GUIDES[self.list[4]]["name"])))
        print(f"  {mass(*self.list):.2f} kg with the books, {price(*self.list)} euros. Calculated with the data sheets, needed / allowed:")
        for name, share, words in rows:
            print(f"  {name:16s} {words:26s} {min(share, 9999):5.0f}%  {'TOO MUCH' if share > 100 else 'close' if share > 70 else 'good'}")
        for words in care:
            print("  Take care: " + words)
        sys.stdout.flush()

    # ------------------------------------------------------------ one time step
    def _forget(self):
        """The computer has started again: it knows nothing any more."""
        self.started, self.sum, self.old_counts = [0, 0], [0.0, 0.0], [0, 0]
        self.side, self.heading, self.way, self.wish = 0.0, 0.0, 0.0, 0.0
        self.wheel_speed, self.readings = [0.0, 0.0], []
        self.counts, self.lost = [0, 0], [0.0, 0.0]
        self.duty = [0.0, 0.0]
        self.running, self.arrived, self.since = False, False, None

    def _measure(self):
        x, y, z = self.me.getPosition()
        r = self.me.getOrientation()
        self.x, self.y, self.z = x, y, z
        self.yaw, self.pitch = atan2(r[3], r[0]), degrees(asin(limit(-r[6], 1.0)))

    def _on(self):
        """Does the computer of the robot have power, and has it started?"""
        return not self.dead and self.time >= self.off_until

    def step(self):
        """4 ms of the world. False when the run is over."""
        torque = self._electric(self._on())                               # this may switch the computer off
        for motor, t in zip(self.motors, torque):
            motor.setTorque(t)
        v = self.me.getVelocity()
        forward = v[0] * cos(self.yaw) + v[1] * sin(self.yaw)
        if self.test == "drive":                                          # rolling costs a little force
            f = -self.real["rolling"] * self.kg * G * limit(forward / 0.02, 1.0)
            self.me.addForce([f * cos(self.yaw), f * sin(self.yaw), 0], False)
        if self.test == "push":                                           # a hand pushes the robot 1 m along the ruler and holds it straight
            goal = min(1.0, max(0.0, self.time - 0.4) * 0.25)
            self.me.addForce([limit(400 * (goal - self.x) - 30 * v[0], 25), limit(-400 * self.y - 30 * v[1], 25), 0], False)
            self.me.addTorque([0, 0, limit(-20 * self.yaw - 0.6 * v[5], 2.0)], False)
        elif self.test != "drive":                                        # somebody holds the robot
            self.me.setVelocity([0, 0, 0, 0, 0, 0])
            self.me.getField("translation").setSFVec3f(self.home)
            self.me.getField("rotation").setSFRotation([0, 0, 1, 0])
        if self.s.step(self.dt) == -1:
            sys.exit()
        self.time += self.dt / 1000
        self.count += 1
        self._measure()
        self._count_turns(self._on())
        v = self.me.getVelocity()                                         # the referee looks at the robot itself, not at its wheels
        if not self.arrived or hypot(v[0], v[1]) > 0.01:
            self.since = None
        elif self.since is None:
            self.since = self.count
        self.awake = False
        if self.count % 5 == 0:
            self._program(self._on())
        return not self._finished()

    def _electric(self, on):
        """Battery, computer and motors. Gives the torque at both wheels."""
        e, log = self.electric, self.log
        held = self.test in HELD
        if held:                                                          # the wheels are held, and after 2 s the motors get full power
            self.duty = list(HELD[self.test]) if on and self.time > 2.0 else [0.0, 0.0]
            self.shaft_speed = [0.0, 0.0]
        torque = e.step(self.duty, [0.0, 0.0] if self.test == "push" else self.shaft_speed, on)     # push: the motor drivers sleep, no current
        if self.dead:
            e.volts = 0.0
        most = max(map(abs, e.current))                                   # amps: of the battery. motor: of one motor
        log["volts"], log["amps"], log["motor"] = min(log["volts"], e.volts), max(log["amps"], e.total), max(log["motor"], most)
        log["hot"] += self.dt / 1000 if most > DRIVER["long"] else 0.0    # s: longer than a moment is too much for the motor driver
        if held and on and any(self.duty):
            self.found["load"] = min(self.found.get("load", 99.0), e.volts)
        if on and e.volts < e.least:                                      # the computer starts again
            self.restarts += 1
            self.off_until = self.time + COMPUTERS[self.list[3]]["pause"]
            self._forget()
        self.over = self.over + self.dt / 1000 if e.total > e.limit else 0.0
        if self.over > 0.01:                                              # the protection board of the battery switches off, and stays off
            self.dead = True
        out = []
        for k in (0, 1):
            width = max(0.3, 2.5 * e.rub[k] * self.dt / 1000 / self.inertia[k])
            t = torque[k] - e.rub[k] * limit(self.shaft_speed[k] / width, 1.0)
            if self.fault == "loose wheel" and k == 0:                    # the shaft turns in the wheel: only a little torque arrives
                grip = 0.012
                passed = limit(0.05 * (self.shaft_speed[0] - self.turning[0]), grip)
                self.shaft_speed[0] += (t - passed) / self.inertia[k] * self.dt / 1000 * 0.5
                t = passed
            out.append(0.0 if held else t)
        return out

    def _count_turns(self, on):
        now = [s.getValue() for s in self.counters]
        for k in (0, 1):
            self.turning[k] = (now[k] - self.last[k]) / self.dt * 1000
            if not (self.fault == "loose wheel" and k == 0):
                self.shaft_speed[k] = self.turning[k]
            step = self.shaft_speed[k] * self.dt / 1000 * COUNTS / 2 / pi
            if self.fault == "counter plug" and k == 1 and self.chance.random() < 0.20:
                step = 0.0                                                # a bad plug: one count of five is missing
            self.lost[k] += step
            if not on:                                                    # without a computer nobody counts
                self.lost[k] = 0.0
            whole = int(self.lost[k])
            self.counts[k] += whole
            self.lost[k] -= whole
        self.last = now

    # ------------------------------------------------------------ what the computer of the robot does 50 times per second
    def _program(self, on):
        value = self.sonar.getValue() + self.chance.gauss(0, 0.004)
        if self.chance.random() < 0.02:
            value = 4.0                                                   # sometimes no echo comes back
        if self.fault == "sensor plug":                                   # a bad plug: from time to time no reading for about one second
            if self.time > self.gap and self.chance.random() < (0.02 if self.test == "sensor" else 0.006):
                self.gap = self.time + self.chance.uniform(0.7, 1.3)
            value = 0.0 if self.time < self.gap else value
        if not on:
            self.duty = [0.0, 0.0]
            return
        if self.test == "sensor" and self.time > 0.5:
            self.found.setdefault("readings", []).append(value)
        if not self.running:
            self.running, self.began = True, self.time
        self.readings = (self.readings + [value])[-5:]
        self.distance = median(self.readings) if len(self.readings) == 5 else 4.0
        step = [(a - b) * 2 * pi / COUNTS for a, b in zip(self.counts, self.old_counts)]
        self.old_counts = list(self.counts)
        self.wheel_speed = [0.5 * a + 0.5 * b / 0.02 for a, b in zip(self.wheel_speed, step)]
        left, right = (a * r for a, r in zip(step, self.believed))
        self.way += (left + right) / 2
        self.heading += (right - left) / TRACK
        self.side += (left + right) / 2 * sin(self.heading)
        x, y = self.x + 0.085 * cos(self.yaw), self.y + 0.085 * sin(self.yaw)
        off = -y / max(0.5, cos(self.yaw)) + self.chance.gauss(0, 0.001)  # m: where the sensor strip sees the tape
        self.sees_tape = self.list[4] == "tape" and abs(off) < 0.035
        self.tape = off if self.sees_tape else 0.0
        self.awake = self.test == "drive" and self.time - self.began > 0.1 and not self.dead
        if self.test == "wheels up":
            self.duty = [0.5, 0.5]
            if self.time > 1.0:
                self.found.setdefault("up", []).append(self.wheel_speed + [abs(i) for i in self.electric.current])
        elif self.test in ("push", "sensor"):
            self.duty = [0.0, 0.0]

    def drive(self, speed, turn):
        """Speed in m/s, turn in rad/s. Each wheel gets as much voltage as it needs."""
        step = 0.02 * self.speed / self.start if self.start else self.speed
        self.wish += limit(speed - self.wish, max(step, 0.02) if speed < self.wish else step)
        still = max(abs(w) for w in self.wheel_speed) * self.radius < 0.01
        self.arrived = speed == 0                                         # the program says: here I stop
        e, m = self.electric, MOTORS[self.list[0]]
        free = m["turns"] * pi / 30
        for k, side in ((0, -1), (1, 1)):
            goal = (self.wish + side * turn * TRACK / 2) / self.believed[k]
            if speed == 0 and self.wish <= 0.001:
                goal = 0.0
            miss = goal - self.wheel_speed[k]
            if self.start == 0 and speed > 0 and self.wheel_speed[k] < 0.8 * goal:
                self.duty[k] = 1.0                                        # no soft start: full power at once
                continue
            volts = (goal + 2.0 * miss + 6.0 * self.sum[k]) * m["volts"] / free
            if abs(volts) < self.volts or volts * miss < 0:               # the memory of the controller stops when the motor already has full power
                self.sum[k] = limit(self.sum[k] + miss * 0.02, 0.4 * free)
            self.duty[k] = limit(volts / self.volts, 1.0)
            if goal == 0.0 and still:
                self.duty[k], self.sum[k] = 0.0, 0.0

    # ------------------------------------------------------------ the end
    def _finished(self):
        t = self.time
        if self.test in HELD:
            if t < 1.9:
                self.found["rest"] = self.electric.volts                  # the multimeter needs no computer
            self.end = "tested" if t > 3.0 else ""
        elif self.test == "rule":
            self.end = "tested"
        elif self.test == "wheels up":
            self.end = "tested" if t > 5.0 else ""
        elif self.test == "push":
            self.end = "tested" if t > 5.5 else ""
        elif self.test == "sensor":
            self.end = "tested" if t > 2.6 else ""
        elif abs(self.y) > ASIDE:
            self.end = "too far to the side"
        elif self.dead and t > 2.0:
            self.end = "the battery switched off"
        elif self.restarts >= 8:
            self.end = "restarts again and again"
        elif self.since is not None and (self.count - self.since) * self.dt >= 1000 * STANDS:
            self.end = "arrived" if abs(self.x - self.goal) <= 0.10 and abs(self.y) <= 0.30 else "stopped at the wrong place"
            if self.end == "arrived" and t > self.seconds:         # the clock stops when the robot has stood still for 0.6 s
                self.end = "arrived too late"
        elif t > 70:
            self.end = "does not arrive"
        return bool(self.end)

    def numbers(self):
        """For the control panel."""
        return {"way": self.x, "volts": self.electric.volts, "amps": self.electric.total, "x": self.x, "y": self.y}


def check_rule(rule, wanted=0.35):
    """Compares the student's rule with a quick calculation: 48 lists of parts, for each one 20 robots with unequal parts.
    A motor is strong enough when 19 of the 20 robots keep 0.35 m/s on the ramp. Only this is judged: not the start, not the price, not the current
    when a wheel is held, and not whether the voltage of the battery fits the motor."""
    right, both = 0, 0
    wrong = {"weak": 0, "strong": 0}
    for motor in MOTORS:
        for wheel in WHEELS:
            for battery in BATTERIES:
                sheet, share = MOTORS[motor], BATTERIES[battery]["label"] / MOTORS[motor]["volts"]
                need = needed_torque(mass(motor, wheel, battery, "small"), wheel)
                good = sum(steady(Drive(motor, battery, "small", r["charge"], r["ohm"], r["strength"], r["rub"]), wheel,
                                  needed_torque(mass(motor, wheel, battery, "small") * r["more"], wheel, rolling=r["rolling"])) >= wanted
                           for r in map(real, range(1, 21))) >= 19
                says = bool(rule(need, sheet["stall"] * share, wanted / (pi * wheel / 1000) * 60, sheet["turns"] * share))
                both += 1
                right += says == good
                if says != good:
                    wrong["weak" if good else "strong"] += 1
    return f"your rule is right for {right} of {both} lists. {wrong['strong']} weak ones called strong, {wrong['weak']} strong ones called weak"


# the faults of experiment 7, in another order than in the menu
FAULTS = {1: "loose wheel", 2: "battery plug", 3: "tight gears", 4: "small wheel", 5: "sensor plug", 6: "counter plug"}


def report(robot, answer="?", rule=None):
    """Prints what was found and returns the numbers for the table."""
    f, log, out = robot.found, robot.log, {"end": robot.end}
    again = f"The computer started again {robot.restarts} time{'s' if robot.restarts != 1 else ''} (lowest voltage {log['volts']:.1f} V)"
    if robot.test in HELD:
        who = "wheels held" if robot.test == "battery" else "left wheel held"
        if "load" in f:
            cut = ", then the battery switched off" if robot.dead else ""
            out.update(end=f"at rest {f['rest']:.1f} V, {who} {f['load']:.1f} V{cut}", volts=f["load"], amps=log["amps"], motor=log["motor"])
        else:
            out.update(end=f"at rest {f['rest']:.1f} V. No value with power: the computer does not run", volts=log["volts"])
    elif robot.test == "wheels up":
        if "up" in f:
            turns = [sum(v[k] for v in f["up"]) / len(f["up"]) for k in range(4)]
            out.update(end=f"left {turns[0] * 30 / pi:.0f} rpm, {1000 * turns[2]:.0f} mA. Right {turns[1] * 30 / pi:.0f} rpm, {1000 * turns[3]:.0f} mA")
        else:
            out.update(end=again + ": no value for the wheels", volts=log["volts"])
    elif robot.test == "push":
        ways = [100 * c / COUNTS * 2 * pi * robot.radius for c in robot.counts]
        out.update(end=f"pushed {100 * robot.x:.1f} cm. Left counted {ways[0]:.1f} cm, right {ways[1]:.1f} cm" if not robot.restarts else again + ": it did not count")
    elif robot.test == "sensor":
        v = [100 * r for r in f.get("readings", [])]
        good = [r for r in v if 5 < r < 390]
        out.update(end=f"box at 50 cm: median of the good readings {median(good):.1f} cm, {len(v) - len(good)} of {len(v)} readings useless" if good
                   else f"no good reading of the sensor. {again}")
    elif robot.test == "rule":
        out.update(end=check_rule(rule))
    else:
        out.update(time=robot.time, miss=100 * (robot.x - robot.goal), side=100 * robot.y, volts=log["volts"], amps=log["amps"], motor=log["motor"], restarts=robot.restarts)
    out["minutes"] = MINUTES[robot.test]
    words = f"Result: {out['end']}."
    if robot.test == "drive":
        words += (f" {robot.time:.1f} s, {100 * robot.x:.0f} cm along the corridor, {out['side']:+.0f} cm to the left. Lowest voltage {out['volts']:.1f} V, "
                  f"largest current of the battery {out['amps']:.1f} A, of one motor {out['motor']:.1f} A, {robot.restarts} restarts.")
    if log["motor"] > DRIVER["short"]:
        words += f" One motor took {log['motor']:.1f} A: too much for the motor driver, even for a moment ({DRIVER['short']} A)."
    elif log["hot"] > 0.5:
        words += f" One motor took more than {DRIVER['long']} A for {log['hot']:.1f} s: too long for the motor driver."
    if robot.sick and answer != "?":
        out["answer"] = "right" if answer == robot.fault else "no, look again"
        words += f" Your answer “{answer}”: {out['answer']}."
    print(words)
    sys.stdout.flush()
    return out
