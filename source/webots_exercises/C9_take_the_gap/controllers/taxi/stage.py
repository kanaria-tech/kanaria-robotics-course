"""Shows single rides in Webots and calculates many rides without pictures. You do not need to change this file."""
from math import ceil

from controller import Supervisor

from traffic import DT, Ride

HARD = 4.0                                                 # m/s^2: stronger braking counts as hard
STEP = round(1000 * DT)


class Stage:
    def __init__(self, panel, go, smallest_gap, **settings):
        self.panel, self.go, self.smallest_gap, self.settings = panel, go, smallest_gap, settings
        self.robot = r = Supervisor()
        self.us = r.getSelf().getField("translation"), r.getSelf().getField("rotation")
        self.cars = []
        while r.getFromDef(f"CAR{len(self.cars)}"):
            self.cars.append(r.getFromDef(f"CAR{len(self.cars)}").getField("translation"))
        self.beam, view = r.getFromDef("BEAM"), settings["view"]
        self.beam.getField("translation").setSFVec3f([-view / 2, 0, 0.03])
        self.beam.getField("children").getMFNode(0).getField("geometry").getSFNode().getField("size").setSFVec3f([view, 0.5, 0.02])
        self.step()

    def step(self):
        if self.robot.step(STEP) == -1:
            raise SystemExit

    def say(self, text):
        self.robot.setLabel(0, text, 0.02, 0.02, 0.09, 0x21303D, 0.0, "Arial")

    def draw(self, ride):
        x, y, h = ride.pose()
        self.us[0].setSFVec3f([x, y, 0])
        self.us[1].setSFRotation([0, 0, 1, h])
        near = sorted(ride.cars, key=lambda c: abs(c.x + 30))[:len(self.cars)]
        for field, car in zip(self.cars, near + [None] * len(self.cars)):
            field.setSFVec3f([car.x, 0, 0] if car else [0, 0, -20])

    def show(self, number):
        """One ride in Webots"""
        ride = Ride(number, **self.settings)
        on = True
        while on:
            cars, gap, real = ride.seen(), None, None
            if not ride.moving:                            # the curves of the gaps end when the taxi has decided to go
                gap = max(0.0, min(20.0, self.smallest_gap(cars)))
                real = max(0.0, min(20.0, cars[0][0] / max(cars[0][1], 0.1))) if cars else None
            on = ride.step(self.go(cars, ride.t))          # the last step counts, too: it can be the one with the hardest braking
            self.draw(ride)
            behind = [c for c in ride.cars if c.behind_us and c.x < ride.pose()[0]]
            left = ride.left is not None
            self.say(f"Ride {number}: " + (f"waited {ride.left:.1f} s" if left else f"waiting {ride.t:.1f} s"))
            self.panel.show(ride=number, wait=ride.left if left else ride.t, gap=gap, real=real, speed=3.6 * ride.v,
                            ours=max(0.0, -ride.a), behind=max(0.0, -behind[0].a) if behind else 0.0)
            self.step()
        print(f"Ride {number}: {ride.end}, waited {self.waited(ride):.1f} s. Strongest braking: driver behind {ride.hard_them:.1f}, we "
              f"{ride.hard_us:.1f} m/s2. We drove up to {3.6 * ride.fastest:.0f} km/h, with {ride.side:.1f} m/s2 to the side in the bend.")
        self.say(f"Ride {number}: {ride.end}")
        self.panel.show(gap=None, real=None, ours=None, behind=None)          # a gap in all curves: here the next ride begins
        for _ in range(int(1.5 / DT)):
            self.step()

    @staticmethod
    def waited(ride):
        return ride.t if ride.left is None else ride.left

    def count(self, first, rides):
        """Many rides without pictures: contacts, hard braking and waiting time"""
        self.say(f"Calculating {rides} rides ...")
        done = []
        for number in range(first, first + rides):
            ride = Ride(number, **self.settings)
            while ride.step(self.go(ride.seen(), ride.t)):
                pass
            done.append(ride)
            if number % 10 == 0:
                self.step()
        result = report(done)
        print(words(result, first))
        self.say(f"{rides} rides: {result['contacts']} with contact, {result['hard']:.0f}% with hard braking behind us")
        return result

    def wait(self):
        while self.robot.step(STEP) != -1:
            pass


def report(rides):
    """The numbers of the table. A taxi that gave up counts with its 180 s of waiting."""
    n, waits = len(rides), sorted(Stage.waited(r) for r in rides)
    result = dict(rides=n, contacts=sum(r.end.startswith("contact") for r in rides), hard=100 * sum(r.hard_them > HARD for r in rides) / n,
                  wait=sum(waits) / n, longest=ceil(10 * waits[ceil(0.95 * n) - 1] - 1e-6) / 10, never=sum(r.end == "gave up" for r in rides))
    late = sum(r.end == "not finished" for r in rides)
    if late:
        result["late"] = late
    tested = [r for r in rides if r.time_ahead is not None]
    if tested:                                             # only with the surprise "hard braking"
        result.update(tested=len(tested), real=sorted(r.time_ahead for r in tested)[len(tested) // 2])
    return result


def words(r, first):
    text = f"Rides {first} to {first + r['rides'] - 1}: {r['contacts']} with contact. The driver behind braked hard in {r['hard']:.1f}%. " \
           f"Waiting: {r['wait']:.1f} s on average, 95% of the rides at most {r['longest']:.1f} s."
    if r["never"]:
        text += f" {r['never']} taxis found no gap in 180 s and gave up. They count with 180 s."
    if "late" in r:
        text += f" {r['late']} rides were not finished 120 s after the start."
    if "tested" in r:
        text += f" The car ahead braked hard in {r['tested']} rides. At this moment the time to it was {r['real']:.1f} s (median)."
    return text
