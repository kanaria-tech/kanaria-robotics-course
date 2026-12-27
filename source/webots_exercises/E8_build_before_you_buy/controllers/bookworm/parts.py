"""The shop: every part with its numbers, the budgets of a list of parts, and the electric model of the robot.
The numbers are rounded examples. They lie close to data sheets of December 2026, but they are no offer and no promise."""
import random
from math import atan2, pi, sin

G = 9.81
RISE, RAMP = 0.10, 1.15              # m: height and length of the ramp
SLOPE = atan2(RISE, (RAMP ** 2 - RISE ** 2) ** 0.5)          # 5 degrees
ROLLING = 0.02                       # share of the weight that rolling costs on a hard floor
BOOKS = 1.0                          # kg: the load
TRACK = 0.18                         # m: from wheel to wheel
TASKS = {"short": (2.0, 12.0), "whole": (6.0, 30.0)}         # way in m, time in s
STANDS = 0.6                         # s: so long the robot must stand still at the end. The clock runs on during this time

# volts: for this voltage the sheet is written. turns: rpm without load. stall: Nm when the shaft is held.
# amps: current when the shaft is held. idle: current without load. price: euros for ONE motor with a wheel counter
# most: the largest battery voltage that this motor allows. Many cheap plastic motors in real shops allow only 6 V: read the sheet
MOTORS = {
    "plastic": dict(name="Plastic gears, 6 V", volts=6, most=9, turns=200, stall=0.08, amps=1.5, idle=0.16, mass=0.05, price=8),
    "slow": dict(name="Metal gears, slow, 12 V", volts=12, most=15, turns=33, stall=1.27, amps=0.9, idle=0.06, mass=0.11, price=18),
    "middle": dict(name="Metal gears, middle, 12 V", volts=12, most=15, turns=126, stall=0.41, amps=1.0, idle=0.05, mass=0.10, price=18),
    "fast": dict(name="Metal gears, fast, 12 V", volts=12, most=15, turns=500, stall=0.73, amps=5.0, idle=0.30, mass=0.10, price=24),
}
# price: euros for a pair. mass: kg for one wheel
WHEELS = {65: dict(mass=0.03, price=6), 80: dict(mass=0.04, price=8), 120: dict(mass=0.09, price=14)}
# full, label, empty: volts without load. ohm: internal resistance with plugs and switch. limit: here the protection board switches off
BATTERIES = {
    "cells": dict(name="4 small cells (AA)", full=6.4, label=6.0, empty=4.6, wh=9, ohm=1.10, limit=99, mass=0.11, size=(65, 60, 17), price=8),
    "pack7": dict(name="Pack 7.4 V with charger", full=8.4, label=7.4, empty=6.4, wh=19, ohm=0.15, limit=5, mass=0.11, size=(70, 38, 20), price=28),
    "pack11": dict(name="Pack 11.1 V with charger", full=12.6, label=11.1, empty=9.6, wh=29, ohm=0.20, limit=5, mass=0.16, size=(70, 57, 20), price=35),
    "lead": dict(name="Lead battery 12 V with charger", full=12.9, label=12.3, empty=11.6, wh=84, ohm=0.08, limit=99, mass=2.60, size=(151, 65, 98), price=35),
}
BAY = (100, 65, 40)                  # mm: the room for the battery between the plates
# least: below this voltage of the battery the computer starts again. pause: seconds until it works again
COMPUTERS = {
    "small": dict(name="Microcontroller board", least=4.5, watts=0.5, pause=1.0, mass=0.02, price=8),
    "linux": dict(name="Small Linux computer", least=6.0, watts=3.0, pause=20.0, mass=0.06, price=35),
}
GUIDES = {"count": dict(name="Only counts its wheels", mass=0.0, price=0), "tape": dict(name="Follows a tape on the floor", mass=0.01, price=8)}
# Motor drivers: one small board for each motor. long: A for many minutes. short: A for less than a second. Compare with "amps" of ONE motor,
# at the voltage of a FULL battery. Close to a real board with 1.3 A, 3.5 A, 4.5 to 37 V and signals of 3.3 V. The model below has no driver:
# a real one limits the current by itself, and it can become too hot
DRIVER = dict(name="Two motor drivers", long=1.3, short=3.5, price=16)
REST = dict(mass=0.60, price=36 + DRIVER["price"])           # plates, caster, two motor drivers, distance sensor, converter, cables, switch, fuse, screws
MONEY = 150                          # euros
WIRES = 6.0                          # A: our own limit for cables, plugs and switch, for batteries without a protection board


class Drive:
    """The electric side of the robot: one battery, one computer, two motors."""

    def __init__(self, motor, battery, computer, charge=None, ohm=1.0, strength=(1.0, 1.0), rub=(1.0, 1.0)):
        m, b, c = MOTORS[motor], BATTERIES[battery], COMPUTERS[computer]
        self.source = b["label"] if charge is None else b["empty"] + charge * (b["full"] - b["empty"])       # V, the battery without load
        self.inner, self.limit = b["ohm"] * ohm, b["limit"]
        self.least, self.watts = c["least"], c["watts"]
        self.ohm = m["volts"] / m["amps"]                                     # the winding
        self.back = [s * (m["volts"] - self.ohm * m["idle"]) / (m["turns"] * pi / 30) for s in strength]     # V per rad/s
        # Nm per A at the wheel. It is smaller than "back" (without losses both numbers are equal): the difference is lost in the gears
        self.pull = [s * m["stall"] / (m["amps"] - m["idle"]) for s in strength]
        self.rub = [p * m["idle"] * r for p, r in zip(self.pull, rub)]        # Nm, friction in the gears
        self.volts, self.total, self.current = self.source, 0.0, [0.0, 0.0]

    def step(self, duty, speed, on=True):
        """duty: -1 to 1 for both motors. speed: rad/s of both wheels. Gives the torque of both motors (without the friction)."""
        if not on:
            self.current, self.total, self.volts = [0.0, 0.0], 0.0, self.source
            return [0.0, 0.0]
        # volts = source - inner * (computer + motors). The computer takes watts / volts, below 3 V it takes no more than at 3 V
        a = 1 + self.inner * sum(d * d for d in duty) / self.ohm
        b = self.source + self.inner * sum(d * k * w for d, k, w in zip(duty, self.back, speed)) / self.ohm
        root = b * b - 4 * a * self.inner * self.watts
        self.volts = (b + root ** 0.5) / (2 * a) if root > 0 else 0.0
        if self.volts < 3.0:
            self.volts = max(0.0, (b - self.inner * self.watts / 3.0) / a)
        self.current = [(d * self.volts - k * w) / self.ohm for d, k, w in zip(duty, self.back, speed)]
        self.total = self.watts / max(self.volts, 3.0) + sum(d * i for d, i in zip(duty, self.current))
        # When the wheel drives the motor (braking), the gears cannot give energy back: here the wheel feels the full torque of the motor
        return [(p if i * w >= 0 else k) * i for p, k, i, w in zip(self.pull, self.back, self.current, speed)]


def mass(motor, wheel, battery, computer, guide="count", books=BOOKS):
    return (REST["mass"] + 2 * MOTORS[motor]["mass"] + 2 * WHEELS[wheel]["mass"] + BATTERIES[battery]["mass"]
            + COMPUTERS[computer]["mass"] + GUIDES[guide]["mass"] + books)


def price(motor, wheel, battery, computer, guide="count"):
    return (REST["price"] + 2 * MOTORS[motor]["price"] + WHEELS[wheel]["price"] + BATTERIES[battery]["price"]
            + COMPUTERS[computer]["price"] + GUIDES[guide]["price"])


def needed_torque(kilograms, wheel, slope=SLOPE, rolling=ROLLING):
    """Nm for ONE of the two wheels: up the ramp with constant speed."""
    return kilograms * G * (sin(slope) + rolling) * wheel / 2000 / 2


def steady(drive, wheel, torque, duty=1.0):
    """Speed in m/s with both motors at this duty against this torque (Nm at each wheel). 0: too weak."""
    speed = 0.0
    low, high = 0.0, 200.0
    for _ in range(50):                                      # the speed at which the motor gives exactly this torque
        speed = (low + high) / 2
        t = drive.step([duty, duty], [speed, speed])
        if min(a - b for a, b in zip(t, drive.rub)) > torque:
            low = speed
        else:
            high = speed
    return speed * wheel / 2000 if speed > 1e-3 else 0.0


def budgets(motor, wheel, battery, computer, guide, speed, task="whole"):
    """Six budgets of a list of parts, calculated with the data sheets. Each one: (name, needed, allowed, unit).
    Torque: what the motor really gives when it is held in THIS robot. The battery dips and the gears rub, so it is less than the data sheet says."""
    m, b = MOTORS[motor], BATTERIES[battery]
    kg = mass(motor, wheel, battery, computer, guide)
    way, seconds = TASKS[task]
    slope = SLOPE if task == "whole" else 0.0
    drive = Drive(motor, battery, computer)
    need = needed_torque(kg, wheel, slope)
    drive.step([1, 1], [0, 0])                               # both shafts held: the worst moment
    held = min(p * i - r for p, i, r in zip(drive.pull, drive.current, drive.rub))
    worst, dip = drive.total, drive.volts
    flat = min(speed, steady(drive, wheel, needed_torque(kg, wheel, 0.0)))
    up = min(speed, steady(drive, wheel, need)) if slope else flat
    long = RAMP if slope else 0.0
    trip = (way - long) / flat + long / up + STANDS if flat > 0 and up > 0 else 999.0
    room = max(a / c for a, c in zip(sorted(b["size"]), sorted(BAY)))
    return [
        ("Money", price(motor, wheel, battery, computer, guide), MONEY, "euros"),
        ("Torque", need * 1000, held * 1000, "mNm"),
        ("Time", trip, seconds, "s"),
        ("Battery current", worst, min(b["limit"], WIRES), "A"),
        ("Voltage dip", drive.source - dip, max(0.01, drive.source - COMPUTERS[computer]["least"]), "V"),
        ("Battery space", 100 * room, 100, "%"),
    ]


def warnings(motor, wheel, battery, computer, guide):
    """What the bars do not show: parts that do not fit together. Calculated with the data sheets: a real robot can be a little better or worse.
    At most 60 letters each, because the panel can be narrow."""
    m, b, c = MOTORS[motor], BATTERIES[battery], COMPUTERS[computer]
    out = []
    if b["full"] > m["most"]:
        out.append(f"Motors for {m['most']} V, full battery {b['full']} V: never full power.")
    if b["full"] < 0.6 * m["volts"]:
        out.append(f"{m['volts']} V motors at {b['full']} V: they turn at half speed.")
    if b["label"] <= c["least"]:
        out.append(f"The computer needs more than {c['least']} V, the battery has {b['label']} V.")
    held = m["amps"] * b["full"] / m["volts"]
    if held > DRIVER["long"]:
        out.append(f"If a wheel is held: {held:.1f} A. Driver: {DRIVER['long']} A for a long time.")
    if 2 * m["amps"] * b["label"] / m["volts"] > b["limit"]:
        out.append("BOTH wheels held: battery probably off. One: perhaps not.")
    if max(a / k for a, k in zip(sorted(b["size"]), sorted(BAY))) > 1:
        out.append("The battery does not fit between the plates, only on top.")
    return out


def real(number):
    """What the data sheets do not say: robot number 1, 2, 3 ... from the same list of parts. 0: exactly as on paper."""
    c = random.Random(1000 + number)
    if not number:
        return dict(more=1.0, charge=None, ohm=1.0, strength=(1.0, 1.0), rub=(1.0, 1.0), rolling=ROLLING, left=1.0, right=1.0, turn=0.0, side=0.0, seed=0)
    return dict(more=c.uniform(1.0, 1.25),                   # cables, plugs and screws that nobody had on the list
                charge=c.uniform(0.2, 1.0),                  # how full the battery is
                ohm=c.uniform(1.0, 2.0),                     # internal resistance: age, cold, plugs
                strength=(c.uniform(0.85, 1.05), c.uniform(0.85, 1.05)), rub=(c.uniform(1.0, 2.0), c.uniform(1.0, 2.0)),
                rolling=c.uniform(0.015, 0.035),
                left=c.gauss(1.0, 0.004), right=c.gauss(1.0, 0.004),        # diameter of the wheels
                turn=c.gauss(0.0, 0.6), side=c.gauss(0.0, 0.01), seed=number)          # degrees and m: put down by hand
