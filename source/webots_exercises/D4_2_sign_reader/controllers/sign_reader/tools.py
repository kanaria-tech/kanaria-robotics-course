"""Cart, slow computer, profile and display. You do not need to change this file.

Your computer is far too fast for this experiment. So the times come from a model of a small computer
without a floating-point unit. The numbers are invented, but of a realistic order of magnitude.
"""
import sys
import time
from math import hypot, radians

from controller import Supervisor
from networks import MULTIPLICATIONS
from panel import box, line, text

CAMERA_MS = 0.0020                                                  # milliseconds for each pixel
FIND_MS = 0.0035                                                    # milliseconds for each pixel
NETWORK_MS = {"float": MULTIPLICATIONS * 0.0020,                    # 0.002 ms for one multiply-and-add. A fixed place in the plan: also without a sign
           "int8": MULTIPLICATIONS * 0.0002,
           "binary": MULTIPLICATIONS / 32 * 0.0004}              # 32 connections at once in one word
LOG_MS = {"picture": 0.0060, "text": 1.0, "nothing": 0.0}           # picture: for each pixel. Only the time; nothing is really written
STEER_MS = 1.0                                                      # choose the side. The motors have their own computer (steer below)

WALLS = [2.4 + 2.4 * i for i in range(10)]
SIDE = {"left": 1, "right": -1}
EVERY = 0.1                                                      # seconds between two pictures
STAGES = ("camera", "find sign", "network", "write log", "steer")
PROFILE = "Where the time goes: one picture, in milliseconds"


def bars(profile):
    """The drawing of the control panel: a bar for each stage. The longest one is the bottleneck."""
    shapes = [line([(0, 20), (0, 270)], width=1)]
    for i, stage in enumerate(STAGES):
        y, ms = 245 - 50 * i, profile.get(stage, 0.0)
        shapes.append(text(-55, y, stage))
        if profile:
            shapes += [box(ms / 2, y, ms, 30, "act" if ms == max(profile.values()) else "grey"), text(ms + 45, y, f"{ms:.1f} ms")]
    return shapes + ([text(90, 5, f"together {sum(profile.values()):.1f} ms, a new picture every {1000 * EVERY:.0f} ms")] if profile else [])


def find_sign(picture):
    """Look for the orange frame and return what is inside as 24 x 24 bits (1 = dark), or None."""
    w, h, data = picture
    lines = []                                                   # for each row of pixels: where it is orange
    for y in range(h):
        i, orange = 4 * w * y, []                                # blue, green, red, alpha
        for x in range(w):
            if data[i + 2] > 150 and data[i] < 90 and data[i + 2] > data[i + 1] + 45:
                orange.append(x)
            i += 4
        lines.append(orange)
    y0 = next((y for y in range(1, h) if len(lines[y]) > 10), None)
    if y0 is None or lines[0]:
        return None                                              # nothing, or cut off at the edge
    size = len(lines[y0])
    for _ in range(3):                                           # left and right end of the frame
        rows = [r for r in lines[y0:y0 + size // 2 + 1] if r]
        x0, x1 = min(r[0] for r in rows), max(r[-1] for r in rows) + 1
        size = x1 - x0
    y1 = y0                                                      # go down as long as both sides are there
    while y1 < h and lines[y1] and lines[y1][-1] - lines[y1][0] > 0.8 * size:
        y1 += 1
    if size < 20 or x0 == 0 or x1 == w or not 0.8 < (y1 - y0) / size < 1.35:
        return None                                              # too small, or not a square
    edge = (x1 - x0) * 0.092                                     # the frame itself
    grey = []
    for r in range(24):
        y = y0 + edge + (r + 0.5) * (y1 - y0 - 2 * edge) / 24
        for c in range(24):
            x = x0 + edge + (c + 0.5) * (x1 - x0 - 2 * edge) / 24
            grey.append(data[4 * (int(y) * w + int(x)) + 1])
    middle, bits = (min(grey) + max(grey)) / 2, 0
    for g in grey:
        bits = bits << 1 | (g < middle)
    return bits


class Cart:
    def __init__(self, panel, speed, queue, log, width, back):
        self.panel, self.r = panel, Supervisor()
        r = self.r
        self.dt, self.speed, self.keep_all, self.log = int(r.getBasicTimeStep()), speed, queue == "all", log
        self.skip = 160 // width
        self.pixels = width * width * 3 // 4
        self.camera, self.gps, self.imu = r.getDevice("camera"), r.getDevice("gps"), r.getDevice("imu")
        self.camera.enable(int(EVERY * 1000))
        self.gps.enable(self.dt)
        self.imu.enable(self.dt)
        self.motors = [r.getDevice(s + " motor") for s in ("left", "right")]
        for m in self.motors:
            m.setPosition(float("inf"))
            m.setVelocity(0)
        self.blocks = [[r.getFromDef(f"BLOCK_{i}_{k}") for k in range(4)] for i in range(10)]
        self.home = [[b.getPosition() for b in wall] for wall in self.blocks]
        self.steps, self.time, self.waiting, self.shots, self.seen = 0, 0.0, [], 0, 0
        self.busy_until, self.result, self.target, self.wall = 0.0, None, 0.0, 0
        self.passed, self.hit, self.ages = [], {}, []
        self.model, self.real, self.now, self.last_wall, self.close = {}, {}, {}, 0.0, None
        self.board = Board(r.getDevice("board"))
        if back:
            place = r.getSelf().getField("translation")
            x, y, z = place.getSFVec3f()
            place.setSFVec3f([x - back / 100, y, z])
            r.getSelf().resetPhysics()
        self.limit = 40 / speed                                  # seconds: nobody waits for a cart that is stuck
        for _ in range(20):                                      # 0.2 s: the camera takes a picture at the end of this time, and then every 0.1 s
            if r.step(self.dt) == -1:
                sys.exit()

    # ------------------------------------------------------------ the world
    def step(self):
        if self.r.step(self.dt) == -1:
            sys.exit()
        self.steps += 1                                          # whole steps, so the time of a picture is exactly the one of the camera
        self.time = self.steps * self.dt / 1000
        x, y, _ = self.gps.getValues()
        if self.close is None and self.wall < 10 and x > WALLS[self.wall] - 0.5:
            self.close = self.time                                # so near that the camera sees only the sign after this one
        if self.steps >= 20 and self.steps % round(1000 * EVERY / self.dt) == 0:
            self.waiting.append((self.time, self.take_picture()))
            self.shots += 1
            if not self.keep_all:
                self.waiting = self.waiting[-1:]
        if self.result and self.time >= self.busy_until - 1e-9:
            answer, taken, bits, profile = self.result
            self.result = None
            self.ages.append(self.time - taken)
            if answer in SIDE and taken > self.last_wall and (self.close is None or taken < self.close):   # only pictures of the next wall
                self.target = 0.30 * SIDE[answer]
            self.board.show(answer, bits, profile, self.time - taken, len(self.waiting))
            if len(self.ages) == 1:
                self.panel.draw(PROFILE, bars(profile))
        if self.wall < 10:
            if self.wall not in self.hit and any(self.moved(self.wall, k) for k in range(4)):
                self.hit[self.wall] = self.time
            if x > WALLS[self.wall] + 0.30:
                ok = self.wall not in self.hit
                self.passed.append(ok)
                self.board.wall(self.wall, ok)
                self.wall += 1
                self.target, self.last_wall, self.close = 0.0, self.time, None
        for g, t in list(self.hit.items()):
            if t and self.time > t + 0.5:                        # clear the road
                self.hit[g] = None
                for b in self.blocks[g]:
                    b.getField("translation").setSFVec3f([0, 0, -9 - g])
                    b.resetPhysics()
        self.steer(x, y)
        self.panel.show(age=1000 * self.ages[-1] if self.ages else None, waiting=len(self.waiting), walls=sum(self.passed))
        return x < WALLS[-1] + 1.0 and self.time < self.limit

    def moved(self, g, k):
        """A wall is hit when one of its four blocks was pushed by more than 2 cm."""
        now, home = self.blocks[g][k].getPosition(), self.home[g][k]
        return hypot(now[0] - home[0], now[1] - home[1]) > 0.02

    def steer(self, x, y):
        yaw = self.imu.getRollPitchYaw()[2]
        wanted = max(-radians(50), min(radians(50), 6.0 * (self.target - y)))
        turn = max(-6.0, min(6.0, 9.0 * (wanted - yaw)))
        for m, side in zip(self.motors, (-1, 1)):
            m.setVelocity((self.speed + side * 0.085 * turn) / 0.04)

    def take_picture(self):
        w, h, data = 160, 120, self.camera.getImage()
        if self.skip == 2:
            data = b"".join(data[4 * (y * w + x):4 * (y * w + x) + 4] for y in range(0, h, 2) for x in range(0, w, 2))
            w, h = 80, 60
        return w, h, data

    # ------------------------------------------------------------ the slow computer
    def computer_is_free(self):
        return self.result is None and self.time >= self.busy_until - 1e-9

    def next_picture(self):
        if not self.waiting:
            return None
        self.taken, picture = self.waiting.pop(0)
        self.now, self.tick = {"camera": self.pixels * CAMERA_MS}, time.perf_counter()
        return picture

    def clock(self, stage, network=None):
        t = time.perf_counter()
        self.now[stage] = NETWORK_MS[network] if network else self.pixels * FIND_MS
        self.real[stage] = self.real.get(stage, 0.0) + 1000 * (t - self.tick)
        self.tick = time.perf_counter()

    def answer(self, answer, bits):
        self.now["write log"] = LOG_MS[self.log] * (self.pixels if self.log == "picture" else 1)
        self.now["steer"] = STEER_MS
        for stage, ms in self.now.items():
            self.model[stage] = self.model.get(stage, 0.0) + ms
        self.seen += 1
        self.busy_until = self.time + sum(self.now.values()) / 1000
        self.result = (answer, self.taken, bits, dict(self.now))

    # ------------------------------------------------------------ the report
    def report(self, network):
        """Prints the result and returns it for the table of the control panel."""
        for m in self.motors:
            m.setVelocity(0)
        if not self.ages:
            print("No answer came back.\nEnd of the report")
            return {"walls": sum(self.passed), "used": 0, "taken": self.shots}
        total, used = sum(self.model.values()) / self.seen, len(self.ages)       # used: the answer has come back
        average, oldest = 1000 * sum(self.ages) / used, 1000 * max(self.ages)
        hits = [str(i + 1) for i, ok in enumerate(self.passed) if not ok]
        print(f"{'stage':<12}{'small computer':>16}{'share':>8}{'Python, here':>16}")
        for stage, ms in self.model.items():
            ms /= self.seen
            real = f"{self.real[stage] / self.seen:.2f} ms" if stage in self.real else "-"
            print(f"{stage:<12}{ms:>13.1f} ms{100 * ms / total:>7.0f}%{real:>16}")
        print(f"{'together':<12}{total:>13.1f} ms   = {1000 / total:.1f} pictures per second at most")
        print(f"The network needs {network.size / 1000:.0f} kB.  Pictures taken: {self.shots}, answers: {used}.")
        print(f"Age of a picture when the answer comes: {average:.0f} ms on average, {oldest:.0f} ms at worst")
        print("Walls: " + " ".join("ok" if p else "HIT" for p in self.passed) + f"   {sum(self.passed)} of 10 passed")
        if self.wall < 10:
            print(f"Stopped after {self.limit:.0f} s: the cart did not reach the end of the road.")
        print("End of the report")
        return {"walls": sum(self.passed), "hits": ", ".join(hits) or "none", "ms": total, "age": average, "oldest": oldest, "taken": self.shots, "used": used}


COLOURS = {"camera": 0x0B8A8F, "find sign": 0x5B51B8, "network": 0xE4572E, "write log": 0xF2A93B, "steer": 0x17212B}


class Board:
    """What the network sees, what it answers, where the time goes, and the ten walls."""

    def __init__(self, display):
        self.d = d = display
        self.w, self.h = d.getWidth(), d.getHeight()
        d.setFont("Arial", 14, True)
        self.clear(0, 0, self.w, self.h)
        d.setColor(0x5F6E7B)
        d.drawText("camera", 14, 128)
        d.drawText("network sees", 184, 8)
        d.drawText("where the time goes", 500, 8)
        d.drawText("walls", 500, 172)
        for i in range(10):
            d.drawOval(570 + 40 * i, 180, 10, 10)

    def clear(self, x, y, w, h):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(x, y, w, h)

    def show(self, answer, bits, profile, age, queue):
        d = self.d
        self.clear(180, 30, 310, 185)
        d.setColor(0xFFFFFF)
        d.fillRectangle(184, 32, 168, 168)
        d.setColor(0x17212B)
        if bits is not None:
            for i, c in enumerate(f"{bits:0576b}"):
                if c == "1":
                    d.fillRectangle(184 + 7 * (i % 24), 32 + 7 * (i // 24), 7, 7)
        d.setColor(0x0B8A8F if answer in SIDE else 0x5F6E7B)
        d.drawText("answer:", 366, 44)
        d.drawText(answer.upper(), 366, 64)
        d.setColor(0xE4572E if age > 0.6 else 0x17212B)
        d.drawText("picture is", 366, 100)
        d.drawText(f"{1000 * age:.0f} ms old", 366, 120)
        d.drawText(f"waiting: {queue}", 366, 156)
        self.clear(496, 28, 552, 130)
        x, scale = 500, 1.25
        for i, (stage, ms) in enumerate(profile.items()):
            d.setColor(COLOURS[stage])
            wide = max(1, int(ms * scale))
            d.fillRectangle(x, 34, wide, 36)
            x += wide
            d.drawText(f"{stage}  {ms:.1f} ms", 500 + 185 * (i % 3), 88 + 26 * (i // 3))
        d.setColor(0x17212B)
        d.drawText(f"together {sum(profile.values()):.1f} ms", 870, 114)

    def wall(self, i, ok):
        self.d.setColor(0x2E9E5B if ok else 0xE4572E)
        x, y = 570 + 40 * i, 180
        self.d.fillOval(x, y, 11, 11)
        self.d.setColor(0xFFFFFF)                                # a tick or a cross, for people who see no difference between green and red
        for a, b, c, e in ((-5, 0, -1, 5), (-1, 5, 6, -4)) if ok else ((-4, -4, 5, 5), (-4, 5, 5, -4)):
            self.d.drawLine(x + a, y + b, x + c, y + e)
            self.d.drawLine(x + a, y + b + 1, x + c, y + e + 1)
