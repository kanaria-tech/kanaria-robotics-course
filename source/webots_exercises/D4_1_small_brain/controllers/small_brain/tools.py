"""Robot, pushes, slow computer and display. You do not need to change this file."""
import random
import sys
from math import ceil, degrees, pi

from controller import Supervisor

STEP = 0.002                           # seconds: the simulation moves in steps of 2 ms
WINDOW = 0.1                           # seconds: the panel shows the oldest command of this time, so that no peak is lost
RADIUS = 0.06
DURATION = 42.0
GOALS = (0.0, 1.2)                     # the robot changes the flag every 10 seconds
PUSHES = [(3 + 5 * i + 0.37 * ((i * 7) % 5), (1, -1, -1, 1)[i % 4]) for i in range(8)]
PUSH_STEPS, PUSH_FORCE = 15, 53.0      # 15 steps are 0.03 s; newton, at the height of the tray


def in_steps(ms):
    """Milliseconds -> seconds, rounded up to whole steps: nothing can happen between two steps of the simulation."""
    return STEP * ceil(ms / 1000 / STEP - 1e-6)


class Computer:
    """A computer that needs time to answer, and sometimes much more time."""

    def __init__(self, loop, calculation, pause, every, seed):
        self.loop, self.calculation, self.pause, self.every = in_steps(loop), in_steps(calculation), in_steps(pause), every
        self.random = random.Random(seed + 3)
        self.next_start, self.next_pause = 0.0, self.gap()
        self.answer, self.looked, self.waiting, self.times, self.ages = 0.0, None, [], [], []

    def gap(self):
        return self.every * self.random.uniform(0.4, 1.6)

    def is_free(self, now):
        return now >= self.next_start - 1e-6

    def start(self, now, answer):
        need = self.calculation
        if self.pause and now >= self.next_pause:
            need += self.pause
            self.next_pause += self.gap()
        self.waiting.append((now + need, answer, now))
        self.next_start = max(self.next_start + self.loop, now + need)

    def last_answer(self, now):
        while self.waiting and now >= self.waiting[0][0] - 1e-6:
            ready, self.answer, self.looked = self.waiting.pop(0)
            self.times.append(1000 * (ready - self.looked))     # only calculations that are finished
        return self.answer

    def age(self, now):
        """How many milliseconds ago did the robot look, for the command that the wheels follow? The largest value of the last 0.1 s."""
        if self.looked is None:
            return None                                       # no answer yet
        self.ages = [(t, a) for t, a in self.ages if t > now - WINDOW] + [(now, 1000 * (now - self.looked))]
        return max(a for _, a in self.ages)


class Wobbly:
    def __init__(self, panel, weights, bits, seed):
        self.panel, self.r = panel, Supervisor()
        r = self.r
        self.dt = int(r.getBasicTimeStep())
        self.node, self.arrow = r.getSelf(), [r.getFromDef("PUSH").getField(f) for f in ("translation", "rotation")]
        self.imu, self.gyro = r.getDevice("imu"), r.getDevice("gyro")
        self.motors = [r.getDevice(s + " motor") for s in ("left", "right")]
        self.encoders = [r.getDevice(s + " encoder") for s in ("left", "right")]
        for device in [self.imu, self.gyro] + self.encoders:
            device.enable(self.dt)
        for motor in self.motors:
            motor.setPosition(float("inf"))
            motor.setVelocity(0)
        self.random = random.Random(seed)
        self.steps, self.time, self.speed, self.fell, self.leans, self.largest = 0, 0.0, 0.0, None, [], 0.0
        self.bits, self.count = bits, sum(len(row) for layer in weights for row in layer)
        self.board = Board(r.getDevice("board"), weights, bits)
        r.step(self.dt)

    def step(self):
        """One time step of the world. False when the time is over or the robot has fallen."""
        if self.r.step(self.dt) == -1:
            sys.exit()
        self.steps += 1                                      # whole steps: every push gets exactly 15 of them
        self.time = self.steps * self.dt / 1000
        self.lean, self.turn = self.imu.getRollPitchYaw()[1], self.gyro.getValues()[1]
        self.place = RADIUS * (sum(e.getValue() for e in self.encoders) / 2 + self.lean)
        self.leans.append(abs(self.lean))
        self.largest = max(self.largest, abs(self.lean))
        self.push()
        self.board.plot(self.time, self.lean)
        if abs(self.lean) > 1.0 and self.fell is None:
            self.fell = self.time
        return self.fell is None and self.time < DURATION

    def show(self, computer):
        """The live values of the control panel."""
        force = next((side for t, side in PUSHES if t <= self.time < t + 0.3), 0)   # 0.3 s, so that one can see it
        self.panel.show(lean=degrees(self.lean), largest=degrees(self.largest), age=computer.age(self.time), pushed=15 * force)

    def goal(self):
        return GOALS[int(self.time / 10) % 2]

    def look(self):
        """Lean, speed of leaning, place (0 at the flag, at most 0.8 m to each side), and the speed that the wheels were told."""
        noise = self.random.gauss
        gap = max(-0.8, min(0.8, self.place - self.goal()))
        return self.lean + noise(0, 0.002), self.turn + noise(0, 0.01), gap, self.speed

    def accelerate(self, a):
        """The microcontroller of the motors: runs in every time step, whatever the brain does."""
        self.speed = max(-2.5, min(2.5, self.speed + max(-8.0, min(8.0, a)) * self.dt / 1000))
        for motor in self.motors:
            motor.setVelocity(max(-80, min(80, self.speed / RADIUS - self.turn)))

    def push(self):
        shown = False
        for t, side in PUSHES:
            if 0 <= self.steps - round(1000 * t / self.dt) < PUSH_STEPS:
                self.node.addForceWithOffset([side * PUSH_FORCE, 0, 0], [0, 0, 0.42], False)
                self.board.push(t)
            if t - 0.25 <= self.time < t + 0.35:
                x, y, z = self.node.getPosition()
                self.arrow[0].setSFVec3f([x - side * 0.12 + 0.42 * self.lean, y, z + 0.40])
                self.arrow[1].setSFRotation([0, 0, 1, 0 if side > 0 else pi])
                shown = True
        if not shown:
            self.arrow[0].setSFVec3f([0, 0, -5])

    def report(self, computer):
        """Prints the result and returns it for the table of the control panel."""
        for motor in self.motors:
            motor.setVelocity(0)
        self.show(computer)
        t, size = computer.times or [0], self.count * self.bits / 8
        average, largest = degrees(sum(self.leans) / len(self.leans)), degrees(self.largest)
        print(f"{self.count} weights with {self.bits} bits: {size:.0f} bytes, if they are packed")
        print(f"Calculation: {sum(t) / len(t):.1f} ms on average, {max(t):.0f} ms at worst, {len(computer.times)} answers")
        if self.fell:
            print(f"FELL after {self.fell:.1f} s")
        else:
            print(f"Balanced for {DURATION:.0f} s.  Average lean {average:.1f} degrees, largest lean {largest:.0f} degrees")
        self.board.result(self.fell)
        print("End of the report")
        return {"end": f"fell after {self.fell:.1f} s" if self.fell else "stands", "largest": None if self.fell else largest,
                "average": None if self.fell else average, "bytes": round(size), "mean_ms": sum(t) / len(t), "worst_ms": max(t)}


class Board:
    """Left: how far the robot leans. Right: the weights of the middle layer as colours."""

    def __init__(self, display, weights, bits):
        self.d = d = display
        self.w, self.h, self.last = d.getWidth(), d.getHeight(), -1
        d.setFont("Arial", 13, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setColor(0xCBD3D9)
        for angle in (-20, 0, 20):
            d.drawLine(40, self.y(angle), 660, self.y(angle))
        d.setColor(0x5F6E7B)
        for angle in (-20, 0, 20):
            d.drawText(str(angle), 12, self.y(angle) - 7)
        d.drawText("lean in degrees", 46, 6)
        layer = weights[1]
        big = max(abs(w) for row in layer for w in row)
        for i, row in enumerate(layer):
            for j, w in enumerate(row):
                f = min(1.0, abs(w) / big) ** 0.7
                a, b = (241, 244, 246), ((228, 87, 46) if w > 0 else (11, 138, 143))
                c = [int(p + (q - p) * f) for p, q in zip(a, b)]
                d.setColor(c[0] * 65536 + c[1] * 256 + c[2])
                d.fillRectangle(688 + 11 * j, 28 + 11 * i, 10, 10)
        d.setColor(0x17212B)
        colours = len({w for row in layer for w in row})
        d.drawText(f"weights: {bits} bits", 688, 6)
        d.drawText(f"{colours} different values", 688, 209)

    def y(self, angle):
        return int(120 - 4.3 * max(-24, min(24, angle)))

    def x(self, time):
        return int(42 + 618 * time / DURATION)

    def plot(self, time, lean):
        if time - self.last > 0.02:
            self.last = time
            self.d.setColor(0x5B51B8)
            self.d.fillRectangle(self.x(time), self.y(degrees(lean)), 2, 3)

    def push(self, t):
        self.d.setColor(0xE4572E)
        self.d.fillRectangle(self.x(t), 212, 3, 10)
        self.d.drawText("push", self.x(t) - 14, 194)

    def result(self, fell):
        self.d.setColor(0xE4572E if fell else 0x2E9E5B)
        self.d.drawText(f"fell after {fell:.1f} s" if fell else "still standing", 540, 6)
