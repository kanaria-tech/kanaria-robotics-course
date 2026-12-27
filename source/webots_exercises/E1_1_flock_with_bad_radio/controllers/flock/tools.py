"""Wheels, radio and bales. You do not need to change this file."""
import json
import random
from math import atan2, cos, hypot, pi, sin
from types import SimpleNamespace

from controller import Robot

FULL_SPEED, WHEEL, HALF_AXLE = 0.6, 0.05, 0.13                    # m/s, radius and half distance of the wheels in metres
BALES = [(-1.6, 0.35, 0.6), (1.9, -1.1, 0.5), (2.2, 1.7, 0.5)]    # x, y and radius of the bales of straw, metres
FENCE, BODY = 3.6, 0.17                # metres: from the middle of the field to the fence, radius of a robot
BREAK_TIME = 12.0                      # seconds: here the robot BROKEN breaks


class Swarm:
    def __init__(self, radio_range, loss, forget, boss, broken, start):
        r = self.robot = Robot()
        self.dt = int(r.getBasicTimeStep())
        self.number = int(r.getName().split()[-1])
        self.range, self.loss, self.forget, self.boss, self.broken = radio_range, loss, forget, boss, broken
        self.dice = random.Random(100 * start + self.number)
        self.gps, self.imu = r.getDevice("gps"), r.getDevice("compass")
        self.gps.enable(self.dt)
        self.imu.enable(self.dt)
        self.wheels = [r.getDevice("left wheel"), r.getDevice("right wheel")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
        self.out, self.inp = r.getDevice("radio out"), r.getDevice("radio in")
        self.inp.enable(self.dt)
        self.news, self.orders, self.old, self.k = {}, {}, None, 0
        self.vx = self.vy = 0.0

    def step(self):
        if self.robot.step(self.dt) == -1:
            return False
        self.k += 1
        self.t = self.robot.getTime()
        x, y, _ = self.gps.getValues()
        if self.old:                         # own speed, a little smoothed
            self.vx += 0.3 * ((x - self.old[0]) / self.dt * 1000 - self.vx)
            self.vy += 0.3 * ((y - self.old[1]) / self.dt * 1000 - self.vy)
        self.old = x, y
        self.heading = self.imu.getRollPitchYaw()[2]
        self.me = SimpleNamespace(number=self.number, x=x, y=y, vx=self.vx, vy=self.vy, full_speed=FULL_SPEED)
        if self.number == self.broken and self.t > BREAK_TIME:
            self.drive(0, 0)                 # a broken robot is silent and its motors stop
            while self.robot.step(self.dt) != -1:
                pass
            return False
        self.listen()
        if self.k % 6 == 1:                  # about five messages per second (every 0.192 s)
            self.send(dict(i=self.number, x=x, y=y, vx=self.vx, vy=self.vy, t=self.t))
        return True

    def send(self, message):
        self.out.send(json.dumps(message))

    def listen(self):
        box = []
        while self.inp.getQueueLength() > 0:
            box.append(json.loads(self.inp.getString()))
            self.inp.nextPacket()
        for m in sorted(box, key=lambda m: (m["i"], m.get("to", -1))):       # always the same order: START decides what gets lost
            if self.dice.random() < self.loss or hypot(m["x"] - self.me.x, m["y"] - self.me.y) > self.range:
                continue
            if "to" in m:
                self.orders[m["to"]] = m
            else:
                self.news[m["i"]] = SimpleNamespace(**m)
        self.news = {i: n for i, n in self.news.items() if self.t - n.t < self.forget + 0.001}

    def neighbours(self, where_now):
        found = []
        for n in self.news.values():
            n = SimpleNamespace(**vars(n))
            n.age, n.number = self.t - n.t, n.i
            n.x, n.y = where_now(n)
            found.append(n)
        return found

    def run(self, decide, where_now):
        crowd = self.neighbours(where_now)
        if not self.boss:
            self.steer(*self.careful(self.me, *decide(self.me, crowd)))
        elif self.number == 0:               # the boss decides for everybody it hears
            for n in crowd:
                n.full_speed = FULL_SPEED
                if self.k % 6 == 2:
                    vx, vy = self.careful(n, *decide(n, [m for m in crowd + [self.me] if m.number != n.number]))
                    self.send(dict(i=0, to=n.number, x=self.me.x, y=self.me.y, ox=vx, oy=vy, t=self.t))
            self.steer(*self.careful(self.me, *decide(self.me, crowd)))
        else:
            o = self.orders.get(self.number)
            if o and self.t - o["t"] < self.forget + 0.001:
                self.steer(o["ox"], o["oy"])
            else:
                self.drive(0, 0)             # no order, no work

    def careful(self, me, vx, vy):
        """Keeps away from bales and fences, whose places are known. With a boss, the boss does this for all."""
        for bx, by, r in BALES:
            dx, dy = me.x - bx, me.y - by
            d = max(hypot(dx, dy), 0.01)
            gap = max(d - r - BODY, 0)
            if gap < 0.6:
                push, side = 1.5 * (0.6 - gap) / 0.6, 1 if dx * vy - dy * vx >= 0 else -1
                vx += push * (dx - side * 0.8 * dy) / d
                vy += push * (dy + side * 0.8 * dx) / d
        gap = FENCE - abs(me.y)
        if gap < 0.6:
            vy -= 1.2 * (0.6 - gap) / 0.6 * (1 if me.y > 0 else -1)
        return vx, vy

    def steer(self, vx, vy):
        if self.me.x > 8.6:                  # far behind the line: the work is done
            return self.drive(0, 0)
        if vx == vy == 0:                    # no wish, for example because it hears nobody: go on slowly, same direction.
            #                                  Only here, where nobody walks. A real robot that loses its radio must go to a safe state: stop
            return self.drive(0.4 * FULL_SPEED, 0)
        speed = max(0.4, min(hypot(vx, vy), 1.0)) * FULL_SPEED
        error = (atan2(vy, vx) - self.heading + pi) % (2 * pi) - pi
        self.drive(speed * max(0.0, cos(error)), max(-2.5, min(2.5, 3 * error)))

    def drive(self, v, w):
        for wheel, sign in zip(self.wheels, (-1, 1)):
            wheel.setVelocity((v + sign * w * HALF_AXLE) / WHEEL)
