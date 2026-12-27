"""The road, the other drivers and our car as a calculation. It does not need Webots. You do not need to change this file.

The main road runs along x. Our car comes from the station road (from below), turns right and joins the near lane.
All cars are moved by formulas: speed and braking are limited, tyres and turning over are not calculated."""
import random
from math import cos, exp, log, pi, sin, sqrt

DT = 0.05                            # s, one step
LENGTH, WIDTH = 4.5, 1.9             # m, every car
LANE = 3.5                           # m
LIMIT = 50 / 3.6                     # m/s, speed limit of the main road
BEND = 8.0                           # m, radius of our turn
WAIT_Y = -LANE / 2 - 0.5             # m, here our front stands while we wait
BEFORE = -WAIT_Y + LENGTH / 2 - BEND # m, way before the bend begins; below 0: the car waits already a little turned
PICK_UP, STRONGEST = 2.0, 7.0        # m/s^2, how we speed up, and the strongest braking on a dry road
TURN_SPEED = sqrt(3.0 * BEND)        # m/s, the speed that we wish in the bend: 3 m/s^2 to the side. A late reaction overshoots it
START, END = -330.0, 250.0           # m, cars appear and leave here; the ride ends at END
PATIENCE = 180.0                     # s, a taxi that has found no gap after this time gives up
TOO_LONG = 120.0                     # s, a taxi that has left and is not at END after this time: the ride counts as not finished
STAND = 3.0                          # s, the taxi has stopped in time if it stands behind a standing car for this time
NOTICE = {"alert": 0.8, "normal": 1.5, "distracted": 2.5}      # s until another driver reacts to something new


def follow(speed, gap, closing, wish, seconds, pick_up=PICK_UP, gentle=2.0, stand=2.0):
    """The three wishes of a driver in one rule: keep the wished speed, keep the distance, brake gently.
    speed of the car, free gap to the car ahead, closing speed (all m and m/s), wished speed, wished time to the car ahead (s)."""
    room = stand + max(0.0, speed * seconds + speed * closing / (2 * sqrt(pick_up * gentle)))
    a = pick_up * (1 - (speed / wish) ** 4 - (room / max(gap, 0.1)) ** 2)
    return max(-STRONGEST, a)


def path(s):
    """x, y, heading of the middle of our car after s metres"""
    x0, y0 = -BEND, WAIT_Y - LENGTH / 2
    if s < BEFORE:
        return x0, y0 + s, pi / 2
    turn = (s - BEFORE) / BEND
    if turn < pi / 2:
        return x0 + BEND * (1 - cos(turn)), -BEND + BEND * sin(turn), pi / 2 - turn
    return BEND * (turn - pi / 2), 0.0, 0.0


def corners(x, y, h):
    c, s, a, b = cos(h), sin(h), LENGTH / 2, WIDTH / 2
    return [(x + c * u - s * v, y + s * u + c * v) for u, v in ((a, b), (-a, b), (-a, -b), (a, -b))]


def touch(p, q):
    """Do two rectangles overlap? p, q: x, y, heading of two cars"""
    if abs(p[0] - q[0]) > 6 or abs(p[1] - q[1]) > 6:
        return False
    A, B = corners(*p), corners(*q)
    for h in (p[2], p[2] + pi / 2, q[2], q[2] + pi / 2):
        u = [cos(h) * x + sin(h) * y for x, y in A]
        v = [cos(h) * x + sin(h) * y for x, y in B]
        if max(u) <= min(v) or max(v) <= min(u):
            return False
    return True


class Car:
    """Another driver on the main road"""

    def __init__(self, x, wish, rng):
        self.x, self.v, self.a, self.wish = x, wish, 0.0, wish
        self.seconds = max(0.7, rng.gauss(1.2, 0.2))           # the time to the car ahead that this person wishes
        self.news = 0                                          # for how many steps has there been something new ahead?
        self.braking = False                                   # full braking, because an animal runs into the road
        self.behind_us = False


class Ride:
    """One ride. The same number (1, 2, 3 ...) always gives the same traffic, whatever our car does before it joins."""

    def __init__(self, number, others="normal", reaction=0.5, view=120.0, following=1.5, surprise="nothing", flow=700):
        self.rng = r = random.Random(999 + number)
        self.flow, self.notice, self.view, self.following = flow, round(NOTICE[others] / DT), view, following
        self.fast = 0.01 if surprise == "fast driver" else 0.0 # share of drivers who are far too fast
        self.t, self.s, self.v, self.a = 0.0, 0.0, 0.0, 0.0
        self.orders = [0.0] * round(reaction / DT)             # our orders reach the wheels so many steps later
        self.moving, self.left, self.stood = False, None, 0.0  # left: when did we begin to move? stood: seconds behind a standing car
        self.slow = self.animal = surprise == "hard braking"   # the car ahead looks for a parking place, then brakes hard
        self.animal_at, self.end = r.uniform(120, 170), ""
        self.hard_us = self.hard_them = 0.0                    # strongest braking, ours and of the drivers behind us
        self.fastest = self.side = 0.0                         # our highest speed, and the strongest push to the side in the bend
        self.time_ahead = None                                 # s to the car ahead at the moment when it began to brake hard
        self.cars, self.next, self.next_is_fast = [], 0.0, False
        for _ in range(int(40 / DT)):                          # fill the road before the ride begins
            self.others()

    def new_car(self):
        """A driver appears at the left end. Most wish to drive about 50 km/h. The next one follows after at least 1.5 s.
        A driver who is far too fast (85 to 100 km/h) comes after a longer pause: the road ahead of this car is free."""
        r = self.rng
        wish = min(60, max(40, r.gauss(50, 4))) / 3.6
        car = Car(START, r.uniform(85, 100) / 3.6 if self.next_is_fast else wish, r)
        if self.cars:
            car.v = min(car.v, self.cars[-1].v + 3)
        self.cars.append(car)
        self.next_is_fast = r.random() < self.fast
        self.next = 1.5 - (3600 / self.flow - 1.5) * log(1 - r.random()) + (8 if self.next_is_fast else 0)

    def nearest_ahead(self):
        x = self.pose()[0]
        ahead = [c for c in self.cars if c.x > x]
        return ahead[-1] if ahead else None

    # ---- what our car knows
    def seen(self):
        """The cars that come from the left: (metres to the place where our lanes meet, speed). Nearest first."""
        return [(-c.x - LENGTH / 2, c.v) for c in self.cars if c.x <= 0 and -c.x - LENGTH / 2 <= self.view]

    def pose(self):
        return path(self.s)

    def in_lane(self):
        """Is a part of our car in the near lane?"""
        return max(y for _, y in corners(*self.pose())) > -LANE / 2

    def rear(self):
        return min(x for x, _ in corners(*self.pose()))

    # ---- one step
    def order(self, go):
        """The acceleration that our car asks for"""
        if not self.moving and not go:
            return 0.0
        self.moving = True
        x, _, h = self.pose()
        in_bend = self.s < BEFORE + BEND * pi / 2
        wish = TURN_SPEED if in_bend else LIMIT
        c = self.nearest_ahead()
        if c is None or c.x - x - LENGTH > self.view:
            return follow(self.v, 1e6, 0, wish, self.following)
        return follow(self.v, c.x - x - LENGTH, self.v * cos(h) - c.v, wish, self.following)

    def others(self):
        """Move the other cars. Every driver looks at the car ahead, and at ours as soon as it is in the lane."""
        merged = self.moving and self.in_lane()
        x_us = self.pose()[0]
        for k, c in enumerate(self.cars):
            lead = self.cars[k - 1] if k else None
            gap, v_lead, new = (lead.x - c.x - LENGTH, lead.v, lead.braking) if lead else (1e6, 0.0, False)
            if merged and c.x < x_us and (lead is None or lead.x > x_us):
                gap, v_lead, new = self.rear() - c.x - LENGTH / 2, self.v * cos(self.pose()[2]), True
                c.behind_us = True
            if new:                                            # something new: it takes some steps until the person reacts
                if c.news < self.notice:
                    gap, v_lead = 1e6, 0.0
                    if lead:
                        gap, v_lead = max(5.0, lead.x - c.x - LENGTH), max(lead.v, c.v)
                c.news += 1
            else:
                c.news = 0
            c.a = -STRONGEST if c.braking else follow(c.v, gap, c.v - v_lead, c.wish, c.seconds, 1.5)
        for c in self.cars:
            c.v = max(0.0, c.v + c.a * DT)
            c.x += c.v * DT
        self.next -= DT
        if self.next <= 0 and (not self.cars or self.cars[-1].x > START + 25):
            self.new_car()

    def stands_behind(self):
        """Do we stand behind a car that stands?"""
        ahead = self.nearest_ahead()
        return self.pose()[0] > 0 and self.v < 0.05 and ahead is not None and ahead.v == 0

    def step(self, go):
        """One step of 0.05 s. go: does the program want to drive? Returns False when the ride is over."""
        if self.stands_behind():                               # the brake holds our car, and orders from before no longer count
            self.orders = [0.0] * len(self.orders)
            self.v = self.a = 0.0
            self.stood += DT
        else:
            self.orders.append(self.order(go))
            self.a = self.orders.pop(0)
            self.stood = 0.0
        self.others()
        self.v = max(0.0, self.v + self.a * DT)
        self.s += self.v * DT
        if self.left is None and self.v > 0:
            self.left = self.t                                 # the beginning of the first step in which we move
        self.t += DT
        self.fastest = max(self.fastest, self.v)
        if self.s < BEFORE + BEND * pi / 2:
            self.side = max(self.side, self.v ** 2 / BEND)
        x, y, h = self.pose()
        ahead = self.nearest_ahead()
        if self.slow and ahead and self.moving and self.in_lane():
            ahead.wish, self.slow = 30 / 3.6, False
        if self.animal and x > self.animal_at:
            self.animal = False
            if ahead and ahead.x - x < 60:
                ahead.braking = True
                self.time_ahead = (ahead.x - x - LENGTH) / max(self.v, 0.1)
        self.hard_us = max(self.hard_us, -self.a)
        for c in self.cars:
            if c.behind_us:
                self.hard_them = max(self.hard_them, -c.a)
            if touch((x, y, h), (c.x, 0.0, 0.0)):
                self.end = "contact ahead" if c.x > x else "contact behind"
        if not self.end:                                       # a contact counts first
            if x > END:
                self.end = "arrived"
            elif self.stood >= STAND - DT / 2:
                self.end = "stopped in time"
            elif not self.moving and self.t > PATIENCE:
                self.end = "gave up"
            elif self.left is not None and self.t - self.left > TOO_LONG:
                self.end = "not finished"
        self.cars = [c for c in self.cars if c.x < END + 120]
        return not self.end
