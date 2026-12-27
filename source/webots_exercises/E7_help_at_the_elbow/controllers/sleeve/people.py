"""The people of this exercise: a simple model of a person who lifts boxes. You do not need to change this file.

One arm bends at the elbow. The person has a plan for each lift (a smooth movement), a habit (muscle force prepared for the
load that is expected), and reflexes that correct about a tenth of a second late. After each lift the habit changes a little:
towards less effort, as long as the movement still works. The same idea stands in Emken and others (2007) and Wolbrecht and
others (2008). Muscles get tired as in Frey-Law and others (2012). The other numbers are plausible values, not measurements.
This is a model for learning about control. It says nothing about a real person, and it is no medical advice."""
import random
from math import exp, radians, sin

G = 9.81
ARM, MIDDLE, HAND = 1.5, 0.16, 0.33          # forearm and hand: kg; metres from the elbow to its centre of mass; to the box
BOX, SLEEVE, CUFF = 2.0, 0.6, 0.20           # kg of a box; kg of the sleeve on the forearm; metres from the elbow to the cuff
LOW, HIGH, STOP = radians(35), radians(115), radians(145)    # hand on the table, box above the shelf, end of the elbow
HOLD, NEAR = 0.25, radians(12)               # seconds at the top until the hand opens; so close to table and shelf the hand must be
TISSUE, DRAG = 0.15, 0.30                    # Nm s: friction of the elbow, and of a motor with gears
LIFTS = 12


def weight(box, sleeve, mass=1.0, middle=1.0):
    """Nm at the elbow when the forearm is horizontal. mass, middle: the forearm of this person, compared with the average (1.0)"""
    return G * (ARM * mass * MIDDLE * middle + box * HAND + sleeve * 0.15)


def inertia(box, sleeve, mass=1.0, middle=1.0):
    """kg m2 around the elbow"""
    return 0.06 * mass * middle ** 2 + box * HAND ** 2 + sleeve * 0.03


def smooth(x):
    """a smooth way from 0 to 1: place, speed, acceleration"""
    x = min(1.0, max(0.0, x))
    return 10 * x**3 - 15 * x**4 + 6 * x**5, 30 * x**2 - 60 * x**3 + 30 * x**4, 60 * x - 180 * x**2 + 120 * x**3


class Person:
    """The average person, or a random one if there is a random generator."""

    def __init__(self, strength=45.0, r=None):
        def about(mean, spread):
            return mean if r is None else mean + spread * max(-2.0, min(2.0, r.gauss(0, 1)))
        self.strength = about(strength, 0.25 * strength)      # Nm, the most that the elbow muscles can do
        self.reaction = about(0.10, 0.02)                     # s until a correction starts
        self.lift = about(0.90, 0.12)                         # s for one way up, and for one way down
        self.pause = about(0.70, 0.15)                        # s between two boxes
        self.reflex, self.brake = about(4.0, 0.8), about(0.3, 0.05)       # Nm/rad and Nm s/rad, late
        self.stiff, self.soft = about(6.0, 1.0), about(1.0, 0.15)         # the same for the tense muscle itself, at once
        self.learns, self.saves = about(0.5, 0.12), about(0.04, 0.01)     # how quickly the habit changes
        self.noise = about(0.25, 0.08)                        # noise of the muscle signal
        self.signal = 1.0 if r is None else min(1.8, max(0.10, exp(r.gauss(-0.35, 0.7))))   # how strong the signal is on the skin
        self.forearm = about(1.0, 0.10), about(1.0, 0.04)     # its mass and the place of its centre of mass, compared with the average.
        # Both arms are exactly equal here, so the difference between them is the effect of the sleeve. The arms of a real person are not equal.
        self.moment = r.random() if r else 0.5                # not all people start together
        self.coin = r.random() < 0.5 if r else True           # which arm wears the sleeve: True is the right one


class Arm:
    """One arm of a person, with or without the sleeve. step() needs the angle and the speed of the elbow.
    A positive torque pulls the hand up, a negative one pushes it down."""

    def __init__(self, person, side, sleeve, seed, dt):
        self.p, self.sleeve, self.dt = person, SLEEVE if sleeve else 0.0, dt
        self.pauses, self.dice = random.Random(seed), random.Random(1000 * seed + side)     # both arms make the same pauses
        self.phase, self.box, self.lift, self.done = "wait", 0.0, 0, False      # self.lift: the number of the lift, 1 to 12
        self.t, self.start, self.length = 0.0, 0.0, person.pause * (0.6 + 0.8 * person.moment)
        self.tension, self.tired, self.torque = 0.0, 0.0, 0.0
        self.expects, self.holds = 0.0, 0.0                   # the habit: share of the help in a lift, push of the motor on the empty arm
        self.up, self.down = [0.0, 0.0], [0.0, 0.0]
        self.late = [(0.0, 0.0)] * (round(person.reaction / dt) + 1)
        self.plan, self.signal, self.top = LOW, 0.0, LOW      # top: the angle at the moment in which the hand opens
        self.marks, self.news = [], False                     # for each lift "ok", "high", "low" or "none"; news: True in the step with a new mark

    def _clock(self, angle):
        p, self.news = self.p, False
        if self.t - self.start < self.length - 1e-9:
            return
        self.start = self.t
        if self.phase == "wait":
            if self.down[1]:
                self.holds = max(-1.0, self.holds - p.learns * self.down[0] / self.down[1])
                self.down = [0.0, 0.0]
            if self.lift == LIFTS:
                self.done = True
                return
            self.phase, self.length, self.lift = "up", p.lift, self.lift + 1
            self.box = BOX if angle < LOW + NEAR else 0.0     # the hand is too far above the table: this lift goes up without a box
        elif self.phase == "up":
            self.phase, self.length = "top", HOLD
        elif self.phase == "top":
            self.expects += p.saves * (1 - self.expects) - p.learns * self.up[0] / self.up[1]
            self.expects, self.up = max(-0.3, min(1.0, self.expects)), [0.0, 0.0]
            self.top, self.news = angle, True
            self.marks.append("none" if not self.box else "low" if angle <= HIGH - NEAR else "high" if angle >= HIGH + NEAR else "ok")
            if self.marks[-1] != "low":
                self.box = 0.0                                # on the shelf, or too high: then it drops. Too low: it comes down again in the hand
            self.phase, self.length = "down", p.lift
        else:
            self.phase, self.length, self.box = "wait", p.pause * (1 + 0.3 * self.pauses.uniform(-1, 1)), 0.0

    def step(self, angle, speed):
        """One time step of the person: returns the torque of the muscles in Nm. self.signal: what an electrode sees."""
        p, dt = self.p, self.dt
        self._clock(angle)
        y, v, a = smooth((self.t - self.start) / self.length)
        way, T = HIGH - LOW, self.length
        plan, fast, faster = {"up": (LOW + way * y, way * v / T, way * a / T**2), "top": (HIGH, 0.0, 0.0),
                              "down": (HIGH - way * y, -way * v / T, -way * a / T**2), "wait": (LOW, 0.0, 0.0)}[self.phase]
        self.plan = plan
        need = weight(self.box, 0, *p.forearm) * sin(plan) + inertia(self.box, 0, *p.forearm) * faster + TISSUE * fast
        self.late.append((plan - angle, fast - speed))
        self.late.pop(0)
        correct = p.reflex * self.late[0][0] + p.brake * self.late[0][1]
        stiff = p.stiff * (plan - angle) + p.soft * (fast - speed)
        if self.phase in ("up", "top"):
            habit = need * (1 - self.expects)
            self.up = [self.up[0] + correct + stiff, self.up[1] + need]
        elif self.phase == "down":
            habit = need - self.holds
            self.down = [self.down[0] + correct + stiff, self.down[1] + 1]
        else:                                                 # the hand rests on the table, and is held there if the motor pulls
            habit, correct, stiff = -0.5 * self.holds, min(0.0, correct), min(0.0, stiff)
        most, least = p.strength * (1 - self.tired), -0.8 * p.strength
        wish = max(least, min(most, habit + correct))
        self.tension += dt * (wish - self.tension) / 0.05     # a muscle needs about 50 ms to build up its force
        self.torque = max(least, min(most, self.tension + stiff))
        self.tired += dt * (0.00912 * abs(self.torque) / p.strength - 0.00094 * self.tired)
        self.signal = p.signal * (max(wish, 0) * max(0.0, 1 + 3 * p.noise * self.dice.gauss(0, 1)) + 0.1 * max(-wish, 0))
        self.t += dt                                          # 0.1: a little of the muscle on the other side is in the signal, too
        return self.torque

    def load(self):
        """What hangs at this elbow now: Nm when the forearm is horizontal, and kg m2"""
        return weight(self.box, self.sleeve, *self.p.forearm), inertia(self.box, self.sleeve, *self.p.forearm)

    @property
    def boxes(self):
        return self.marks.count("ok")
