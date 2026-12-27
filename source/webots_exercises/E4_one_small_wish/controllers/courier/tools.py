"""The robot, the nurse, the measurements and the board. You do not need to change this file."""
import csv
import hashlib
import json
import math
import os
import sys

from controller import Supervisor

import budget as B
from budget import percent

HERE = os.path.dirname(os.path.abspath(__file__))
RADIUS = 0.1000                # the real wheels of robot 07 (m)
NOSE = 0.35                    # from the middle of the robot to its front (m)
SIDE = 0.27                    # from the middle of the robot to its side, with the wheels (m)
NURSE_X = 12.45                # here the nurse steps out, at the upper end of the ramp
CALL = 1.7                     # and always when the front of the robot is this near (m)
BODY = 0.15                    # half of a nurse (m)
WAIT = 3.0                     # the nurse needs this long to cross (s)
LAB = 30.0                     # the mark in the laboratory (m from the start)
BUS = 0.070                    # from the computer to the brakes (s)
STUCK = 8.0, 0.25              # the robot should drive, and in this time (s) it comes less far than this (m)


class Courier:
    def __init__(self, panel, speed, battery, motor, computer, eyes, see_from, calibration, trouble):
        r = self.robot = Supervisor()
        self.panel = panel
        self.dt = int(r.getBasicTimeStep())
        self.speed, self.trouble = speed, trouble
        self.design = (speed, battery, motor, computer, eyes)
        self.plan, self.rows = B.show(*self.design, see_from)
        panel.draw(BARS, budget_bars(self.rows))
        self.see_from = see_from
        with open(os.path.join(HERE, "calibration", calibration), "rb") as f:
            data = f.read()
        self.calibration = json.loads(data)
        self.passport = f"{calibration} {hashlib.sha256(data).hexdigest()}"      # all 64 characters
        self.build(battery, motor, computer)
        self.wheels = [r.getDevice(f"wheel {i}") for i in (1, 2, 3, 4)]
        self.sensors = [r.getDevice(f"turn {i}") for i in (1, 2, 3, 4)]
        self.shake = r.getDevice("shake")
        self.shake.enable(self.dt)
        for w, s in zip(self.wheels, self.sensors):
            w.setPosition(float("inf"))
            w.setVelocity(0)
            w.enableTorqueFeedback(self.dt)
            s.enable(self.dt)
        self.nurse = r.getFromDef("NURSE")
        self.me = r.getSelf()
        self.board = Board(r.getDevice("board"), self)
        self.now, self.wanted, self.v, self.x, self.turned = 0.0, 0.0, 0.0, 0.0, 0.0
        self.motors, self.ramp = 0.0, []                       # Ws into the motors, push on the ramp
        self.picture_ready, self.picture_of = 0.0, 0.0         # the network: one picture after the other
        self.sees_nurse, self.brake_at, self.blind_until = False, None, -1.0
        self.nurse_came, self.came_x, self.way = None, 0.0, None    # when she came, where the robot was then, metres until it stood
        self.contact, self.held = None, False                  # speed at the contact; True while the robot stands after a contact
        self.events, self.arrived = [], None
        self.stuck, self.lost, self.mark = False, 0.0, (0.0, 0.0)   # time without progress; when and where it last made progress
        self.log = []

    def build(self, battery, motor, computer):
        """Gives the simulated robot the masses, sizes and forces of the chosen parts."""
        r, p = self.robot, self.plan
        r.getFromDef("BODY").getField("mass").setSFFloat(p["mass"] + B.BOX - 4 * 0.4)
        kg = B.BATTERIES[battery][0]
        r.getFromDef("BATTERY_BOX").getField("size").setSFVec3f([0.07 + 0.026 * kg, 0.24, 0.10])
        big = {"small board": 0.10, "robot computer": 0.17, "desktop PC": 0.36}[computer]
        r.getFromDef("COMPUTER_BOX").getField("size").setSFVec3f([big, 0.8 * big + 0.04, 0.03 + 0.30 * big])
        self.force = B.MOTORS[motor][2]
        self.quiet = B.FRAME[2] + B.COMPUTERS[computer][2]      # watts, also when it stands

    # ---- one step -----------------------------------------------------------------------------
    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()
        t = self.now = self.now + self.dt / 1000
        x, _, z = self.me.getPosition()
        self.v = 0.7 * self.v + 0.3 * (x - self.x) / (self.dt / 1000)
        self.x = x
        self.turned = sum(s.getValue() for s in self.sensors) / 4
        push = sum(w.getTorqueFeedback() for w in self.wheels) / RADIUS
        if 8.4 < x < 11.5 and self.nurse_came is None and self.wanted > 0.1:
            self.ramp.append(push)
        # electric power: the electronics all the time, the motors when they push
        self.power = max(0.0, push * self.v) / B.GEAR
        if self.arrived is None:
            self.motors += self.power * self.dt / 1000
        full = self.plan["mass"] + B.BOX
        if abs(self.v) > 0.02:                                  # rolling resistance
            self.me.addForce([-B.ROLL * full * B.G * (1 if self.v > 0 else -1), 0, 0], False)
        self.bumps()
        self.walk()
        self.look()
        if round(t * 1000) % 100 < self.dt:
            self.log.append([f"{t:.1f}", f"{self.odometer():.2f}", f"{self.v:.2f}", f"{push:.0f}",
                             f"{self.power + self.quiet:.0f}", f"{self.jolt:.1f}", int(t < self.blind_until)])
            self.board.draw(self)
        self.panel.show(place=x, speed=self.v, push=push)
        return self.arrived is None or t < self.arrived + 0.6

    def odometer(self):
        """The way that the robot believes in: the angle of the wheels in radians times the radius in its calibration file."""
        return self.turned * self.calibration["wheel_radius_m"]

    def bumps(self):
        a = self.shake.getValues()
        self.jolt = abs(a[2] - 9.81) if self.now > 0.5 else 0.0
        if self.trouble == "riddle" and self.jolt > 6 and self.now > self.blind_until + 1.0:
            self.blind_until = self.now + 2.0
            self.events.append((self.now, self.x, "camera is silent for 2 s"))

    def walk(self):
        """The nurse steps out of the door, crosses the way and is gone."""
        gap = NURSE_X - BODY - self.x - NOSE
        if self.nurse_came is None and gap < CALL:
            self.nurse_came, self.came_x = self.now, self.x    # the real place: one step of the simulation can be 1 or 2 cm
        if self.nurse_came is not None:
            s = self.now - self.nurse_came
            y = max(0.0, 1.25 - 5 * s) if s < WAIT else max(-1.25, -1.6 * (s - WAIT))
            if self.contact is None and self.touches(y):
                self.contact, self.held = abs(self.v), True
                self.events.append((self.now, self.x, f"CONTACT with {self.v:.1f} m/s"))
                self.nurse.getField("rotation").setSFRotation([0, 1, 0, 1.45])
            if self.contact is None and self.way is None and self.brake_at is not None and self.now > self.brake_at and abs(self.v) < 0.02:
                self.way = self.x - self.came_x
            if s < WAIT + 3:
                self.nurse.getField("translation").setSFVec3f([NURSE_X + (0.6 if self.contact is not None else 0), y, self.nurse.getPosition()[2]])
            self.in_way = s < WAIT
        else:
            self.in_way = False

    def touches(self, y):
        """Seen from above, the robot is a rectangle and the nurse is a circle. Do they touch? The speed does not matter."""
        along = max(0.0, abs(NURSE_X - self.x) - NOSE)
        aside = max(0.0, abs(y) - SIDE)
        return math.hypot(along, aside) <= BODY

    def look(self):
        """The network looks at one picture after the other. It answers after its thinking time. How far it sees is taken from the parts list."""
        distance = NURSE_X - BODY - self.x - NOSE
        visible = self.in_way and 0 < distance < B.NETWORKS[self.design[4]][0]
        if self.now >= self.picture_ready:
            self.sees_nurse = self.picture_of
            self.picture_of = visible and self.now >= self.blind_until
            self.picture_ready = self.now + self.plan["think"]

    def drive(self):
        """Speed for the wheels: stop for the nurse or a silent camera, brake before the mark, else the chosen speed.
        After a contact the robot stops at once and waits until the nurse is gone.
        The brakes always hold 1 m/s^2, also with the small motors. If the camera is silent, the robot brakes at once."""
        t = self.now
        if self.held and t > self.nurse_came + WAIT + 3:
            self.held = False
        if self.sees_nurse and self.brake_at is None:
            self.brake_at = t + BUS                            # the command is on its way to the brakes
        stop = self.held or t < self.blind_until or (self.sees_nurse and t >= self.brake_at)
        left = LAB - self.odometer()
        target = 0.0 if stop or left <= 0.005 else min(self.speed, (2 * 0.8 * left) ** 0.5)
        step = B.BRAKES * self.dt / 1000
        self.wanted = max(target, self.wanted - (1 if self.held else step)) if target < self.wanted else min(target, self.wanted + step)
        if target > 0.3 and self.wanted > self.v + 0.25:        # a weak motor cannot follow
            self.wanted = max(self.v, 0) + 0.25
        braking = target < self.wanted or target == 0.0
        for w in self.wheels:
            w.setAvailableTorque(9.0 if braking else self.force * RADIUS / 4)
            w.setVelocity(self.wanted / self.calibration["wheel_radius_m"])
        if stop or left <= 0.01 or self.x > self.mark[1] + STUCK[1]:
            self.mark = t, self.x                              # it shall stand, or it has made progress
        self.lost = t - self.mark[0]
        if self.arrived is None and self.lost > STUCK[0]:
            self.stuck = True
        if self.stuck or (left <= 0.01 and abs(self.v) < 0.01):
            self.arrived = self.arrived or t

    # ---- the end ------------------------------------------------------------------------------
    def report(self):
        """Prints the comparison, writes the log and returns the result for the table of the control panel."""
        p, stuck, way, steep = self.plan, self.stuck, self.way, sum(self.ramp) / max(1, len(self.ramp))
        print(f"{'':22}{'calculated':>12}{'measured':>10}")

        def line(name, calculated, measured, digits, unit, remark=""):
            m = f"{measured:10.{digits}f}" if measured is not None else f"{'-':>10}"
            print(f"{name:22}{calculated:12.{digits}f}{m} {unit}{remark}")

        line("time for one trip", p["trip"], None if stuck else self.arrived, 1, "s", "   stuck on the ramp" if stuck else "")
        line("way until it stands", p["stop"], way, 2, "m", f"   CONTACT with {self.contact:.1f} m/s" if self.contact is not None else "")
        line("push on the ramp", p["climb"], steep, 0, "N", "   all that the motors can give" if steep > self.force - 0.6 else "")
        if not stuck:
            measured_energy = B.HOURS * (self.quiet + B.DUTY * self.motors / self.arrived)
            line("energy for 8 hours", p["need"], measured_energy, 0, "Wh")
            line("parking error", 0, 100 * (self.x - LAB), 0, "cm")
        for t, x, what in self.events:
            print(f"   {t:5.1f} s, at {x:4.1f} m: {what}")
        with open(os.path.join(HERE, "last_trip.csv"), "w", newline="") as f:
            f.write(f"# courier 07 | design {self.design} | see from {self.see_from} m | trouble {self.trouble or 'none'} | calibration {self.passport}\n")
            w = csv.writer(f)
            w.writerow(["time_s", "way_m", "speed_m_s", "push_N", "power_W", "jolt_m_s2", "camera_silent"])
            w.writerows(self.log)
        print("Log written: last_trip.csv")
        print("End of the report.", flush=True)
        broken = [name for name, used, allowed, _ in self.rows if used > allowed]
        result = {"end": "stuck on the ramp" if stuck else f"touched the nurse with {self.contact:.1f} m/s" if self.contact is not None else "arrived",
                  "broken": f"{len(broken)} ({', '.join(SHORT[n] for n in broken)})" if broken else "0"}
        if p["sees"] < self.see_from:
            result["broken"] += f", and the wish: sees only {p['sees']} m"
        if way is not None:
            result["way"] = way
        if not stuck:
            result.update(time=self.arrived, energy=measured_energy, parking=100 * (self.x - LAB))
        return result

    def wait(self):
        while self.robot.step(self.dt) != -1:
            pass
        sys.exit()


# ---- the bars of the control panel ----------------------------------------------------------------
BARS = "Budgets: how much of the allowed value is used"
SHORT = {"time for one trip": "time", "way until it stands": "way", "energy for 8 hours": "energy",
         "mass without the box": "mass", "push on the ramp": "push", "price of the parts": "price"}


def budget_bars(rows):
    """Six bars. The black line is 100%. Longer bars end at the edge of the picture."""
    from panel import box, line, text
    drawing = []
    for i, (name, used, allowed, _) in enumerate(rows):
        y, part = -16 * i, 100 * used / allowed
        long = min(part, 121)
        drawing += [text(-39, y, name), box(long / 2, y, long, 11, "ok" if part <= 100 else "act"), text(13, y, percent(part))]
    return drawing + [line([(100, 9), (100, -89)], "ink", 2), text(100, 15, "100%, allowed")]


class Board:
    """The display: six budgets as bars."""
    def __init__(self, d, c):
        self.d, self.w, self.h = d, d.getWidth(), d.getHeight()
        broken = 0
        self.box(0xFFFFFF, 0, 0, self.w, self.h)
        d.setFont("Arial", 15, True)
        x0, x1 = 235, 520                                       # x1 is 100 percent
        for i, (name, used, allowed, unit) in enumerate(c.rows):
            y = 8 + i * 25
            part = used / allowed
            broken += part > 1
            self.text(0x17212B, name, 12, y)
            self.box(0xE3E8EC, x0, y + 1, x1 - x0, 16)
            self.box(0x2E9E5B if part <= 1 else 0xE4572E, x0, y + 1, int(min(part, 1.28) * (x1 - x0)), 16)
            self.text(0x17212B, percent(100 * part), x0 + int(1.28 * (x1 - x0)) + 12, y)
        self.box(0x17212B, x1 - 1, 5, 3, 150)
        ok = c.plan["sees"] >= c.see_from
        self.text(0x2E9E5B if ok and not broken else 0xE4572E, f"broken budgets: {broken}", 700, 8)
        self.text(0x2E9E5B if ok else 0xE4572E, f"sees from {c.plan['sees']:.1f} m, wish {c.see_from:.1f} m", 700, 33)

    def box(self, col, x, y, w, h):
        self.d.setColor(col)
        self.d.fillRectangle(int(x), int(y), int(w), int(h))

    def text(self, col, t, x, y):
        self.d.setColor(col)
        self.d.drawText(t, int(x), int(y))

    def draw(self, c):
        self.box(0xFFFFFF, 698, 60, self.w - 698, 95)
        self.text(0x17212B, f"time {c.now:.1f} s", 700, 64)
        self.text(0x17212B, f"speed {abs(c.v):.1f} m/s", 700, 89)
        state = "camera is silent" if c.now < c.blind_until else "contact!" if c.held else "sees the nurse" if c.sees_nurse else "stuck" if c.lost > 3 else ""
        if state:
            self.text(0xE4572E, state, 700, 114)
        self.box(0xE3E8EC, 12, 160, self.w - 24, 5)
        self.box(0x5B51B8, 12, 160, max(1, (self.w - 24) * min(1, max(0, c.x) / LAB)), 5)
