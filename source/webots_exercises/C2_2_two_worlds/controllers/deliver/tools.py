"""Training, test world and drawing. You do not need to change this file.

The class TestWorld knows things that the practice worlds do not know. Do not read its numbers before you have measured them.
"""
import math
import random

from controller import Supervisor
from panel_setup import CHART, chart, panel

GOAL, SHELF, LIMIT = 1.50, 1.65, 30.0


def train(simulate, mass, friction, delay, trials, worlds, seed):
    """Tries random gains. A pair is good if it is fast ON AVERAGE in all practice worlds."""
    r = random.Random(seed)
    if mass[0] == mass[1] and friction[0] == friction[1] and delay[0] == delay[1]:
        worlds = 1
    practice = [(r.uniform(*mass), r.uniform(*friction), r.uniform(*delay)) for _ in range(worlds)]
    best, gains = 99.0, (0.0, 0.0)
    for _ in range(trials):
        kp, kd = math.exp(r.uniform(1.6, 6.0)), math.exp(r.uniform(0.7, 4.6))
        total = 0.0
        for world in practice:
            total += simulate(kp, kd, *world)
            if total / worlds >= best:                 # not better than the best pair so far
                break
        else:
            best, gains = total / worlds, (kp, kd)
    print(f"Practice in {worlds} world{'s' if worlds > 1 else ''}: {best:.2f} s per delivery."
          f"  Best gains: kp = {gains[0]:.0f}, kd = {gains[1]:.0f}")
    return *gains, best


class TestWorld:
    LOADS = (0, 1, 2, 3, 4, 6)                         # kg, the parcels of the day

    def __init__(self):
        self.robot = robot = Supervisor()
        self.ms = int(robot.getBasicTimeStep())
        assert self.ms == 10, "The world needs basicTimeStep 10: this program counts in steps of 0.01 s."
        self.motor, self.position = robot.getDevice("drive"), robot.getDevice("position")
        self.position.enable(self.ms)
        self.mass = robot.getFromDef("BODY_PHYSICS").getField("mass")
        self.box, self.box_place = robot.getFromDef("PARCEL_BOX").getField("size"), robot.getFromDef("PARCEL").getField("translation")
        self.friction, self.strength, self.late = 2.0, 0.85, [0.0] * 5
        self.x = self.v = 0.0
        self.draw_board()
        self.home()

    def tick(self):
        old = self.position.getValue()
        if self.robot.step(self.ms) == -1:
            raise SystemExit
        self.x = self.position.getValue()
        self.v = (self.x - old) * 1000 / self.ms if old == old else 0.0

    def home(self):
        self.motor.setVelocity(2.0)
        self.motor.setPosition(0.0)
        self.tick()
        while abs(self.x) > 0.0005 or abs(self.v) > 0.001:
            self.tick()
        for _ in range(20):
            self.tick()
        self.late = [0.0] * 5

    def load(self, kg):
        height = 0.002 + 0.045 * kg
        self.box.setSFVec3f([0.2, 0.16, height])
        self.box_place.setSFVec3f([0, 0, 0.04 + height / 2])
        self.mass.setSFFloat(2.0 + kg)

    def push(self, force):
        self.late.append(max(-LIMIT, min(LIMIT, force)))
        force = self.late.pop(0) * self.strength
        self.motor.setForce(force - self.friction * max(-1.0, min(1.0, self.v / 0.02)))
        self.tick()

    def show(self, n, t):
        """The control panel draws one curve for each parcel."""
        self.dot(n, t, self.x)
        panel.show(kg=self.LOADS[n], position=self.x, speed=self.v, seconds=t, **{f"parcel{k}": 2 * self.x if k == n else None for k in range(6)})

    def deliver(self, kp, kd):
        times, failed, texts = [], [], []
        for n, kg in enumerate(self.LOADS):
            self.load(kg)
            self.home()
            arrived, crash = 0.0, False
            for i in range(500):
                self.push(kp * (GOAL - self.x) - kd * self.v)
                self.show(n, (i + 1) / 100)
                if self.x > SHELF:
                    crash = True
                    break
                if abs(self.x - GOAL) > 0.05:
                    arrived = (i + 1) / 100            # still more than 5 cm away
            bad = crash or arrived >= 4.9              # it must be there from 4.9 s to 5 s
            text = "CRASH" if crash else "too late" if bad else f"{arrived:.2f} s"
            texts.append(f"{kg} kg: {text}")
            if bad:
                failed.append(f"{kg} kg")
            else:
                times.append(arrived)
            print(f"Test world, parcel of {kg} kg: {text}")
            self.result(n, kg, text, bad)
        self.stop()
        average = sum(times) / len(times) if times else None
        print(f"Delivered: {len(times)} of {len(self.LOADS)}." + (f"  Average {average:.2f} s." if times else ""))
        panel.draw(CHART, chart(texts))
        return {"delivered": len(times), "average": average, "failed": "all" if not times else ", ".join(failed) or "none"}

    def stop(self):
        """Holds the cart where it is. Without this it would roll on after the last force."""
        self.motor.setVelocity(2.0)
        self.motor.setPosition(self.x)

    # --------------------------------------------------------------- the board
    COLOURS = (0x0B8A8F, 0x2E9E5B, 0x5B51B8, 0x8A6D3B, 0x2E70DB, 0x17212B)

    def draw_board(self):
        self.d = d = self.robot.getDevice("board")
        self.w, self.h = d.getWidth(), d.getHeight()
        d.setFont("Arial", 13, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        for metres, text, colour in ((SHELF, "shelf", 0xE4572E), (GOAL, "goal", 0x2E9E5B), (0.0, "start", 0x5F6E7B)):
            d.setColor(colour)
            d.drawLine(52, self.y(metres), 430, self.y(metres))
            d.drawText(text, 8, self.y(metres) - 8)
        d.setColor(0x5F6E7B)
        d.drawText("position of the cart during 5 seconds", 52, 6)
        d.drawText("parcel", 450, 6)

    def y(self, metres):
        return int(self.h - 16 - (self.h - 52) * max(-0.05, min(metres, 1.75)) / 1.75)

    def dot(self, n, t, x):
        self.d.setColor(self.COLOURS[n])
        self.d.fillRectangle(int(54 + 75 * t), self.y(x) - 1, 3, 3)

    def result(self, n, kg, text, bad):
        self.d.setColor(self.COLOURS[n])
        self.d.fillRectangle(450, 33 + 30 * n, 14, 14)
        self.d.drawText(f"{kg} kg", 472, 32 + 30 * n)
        self.d.setColor(0xE4572E if bad else 0x17212B)
        self.d.drawText(text, 526, 32 + 30 * n)


def measure(cart):
    """Pushes the empty cart: when does it start to move, how fast does it get, how does it slow down?"""
    cart.load(0)
    cart.home()
    speeds = []
    for i in range(100):
        cart.push(12.0 if i < 50 else 0.0)
        cart.show(0, (i + 1) / 100)
        speeds.append(cart.v)
    cart.stop()
    start = next(i for i, v in enumerate(speeds) if v > 0.005)
    up = (speeds[45] - speeds[start + 5]) / (0.01 * (40 - start))
    down = (speeds[60] - speeds[75]) / 0.15
    print("The empty cart was pushed with an ordered force of 12 N for 0.5 s.")
    print(f"  It starts to move after      {10 * start:5.0f} ms")
    print(f"  Speeding up while pushed     {up:5.2f} m/s^2")
    print(f"  Slowing down when released   {down:5.2f} m/s^2")
    print(f"  With 2.0 kg on the scale: friction = {2.0 * down:.1f} N, real push = {2.0 * (up + down):.1f} N instead of 12 N")
    return {"delay": 10 * start, "friction": 2.0 * down, "push": 2.0 * (up + down)}
