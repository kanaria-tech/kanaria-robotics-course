"""The arm, the cake, the network and the score. You do not need to change this file."""
import random
import sys
from math import atan2, cos, hypot, pi, radians, sin, sqrt

from controller import Supervisor
from panel import circle, text

L1, L2 = 300.0, 250.0             # millimetres: the two links of the arm
CAKE = (340.0, 0.0)               # millimetres: centre of the cake
RING, NUMBER = 85.0, 12           # the candles stand on a circle
REACH, LOW = 4.0, 3.0             # the flame must be less than 4 mm beside the wick and less than 3 mm above it ...
HOLD = 6                          # ... at six checks in a row: one check every 0.02 seconds, also while the arm waits
SAFE = 25.0                       # height above the wicks for the way to the next candle
FASTEST = 6.0                     # millimetres per movement on each axis (0.3 m/s): the network never wants more
MAX_STEP = 7.0                    # millimetres per movement on each axis: the motors cannot do more, a larger command is cut
EYES = 0.4                        # millimetres: typical error of the camera
DEADLINE = 60.0                   # seconds: then the guests are tired
MAP = "The cake from above, with the path of the flame"


def waves(n):
    """n cosine waves with n values each, from the slowest one to the fastest one."""
    return [[sqrt((1 if k == 0 else 2) / n) * cos(pi * (i + 0.5) * k / n) for i in range(n)] for k in range(n)]


def candle(i, turn=0.0):
    """Place of candle i, in millimetres from the centre of the cake. turn: how far the cake has turned, in radians."""
    a = turn + 2 * pi * i / NUMBER
    return RING * cos(a), RING * sin(a)


def cake_from_above(lit=(False,) * NUMBER):
    """The drawing of the panel, in centimetres, seen from the side of the arm. The small circles are as large as REACH."""
    places = [candle(i) for i in range(NUMBER)]
    return [circle(0, 0, 11.4, "grey", filled=False), text(0, -13.4, "the arm at the start")] + [
        circle(-y / 10, x / 10, REACH / 10, "power" if burns else "grey") for (x, y), burns in zip(places, lit)]


class Party:
    def __init__(self, panel, cake_speed, seed):
        self.panel, self.speed, self.seed, self.random = panel, radians(cake_speed), seed, random.Random(seed)
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.motors = [self.robot.getDevice(n) for n in ("shoulder", "elbow", "lift")]
        self.cake = self.robot.getFromDef("CAKE").getField("rotation")
        self.flames = [self.robot.getFromDef(f"FLAME{i}").getField("translation") for i in range(NUMBER)]
        self.lit, self.held = [False] * NUMBER, 0
        self.low = self.hit = False
        self.failed = self.words = self.looks = 0
        self.waited, self.written = 0.0, 1.0
        self.hand = [CAKE[0] - 120.0, 0.0, 40.0]          # x, y and height above the wicks
        self.screen = Screen(self.robot.getDevice("screen"))
        self.start = None
        for _ in range(30):
            self.step((0, 0, 0))
        self.start = self.robot.getTime()

    # ---- the world
    def time(self):
        return self.robot.getTime() - self.start if self.start is not None else 0.0

    def wicks(self):
        places = [candle(i, self.speed * self.time()) for i in range(NUMBER)]
        return [(CAKE[0] + x, CAKE[1] + y) for x, y in places]

    def on_the_cake(self):
        """The hand as somebody sees it who sits on the cake and turns with it: (away from the arm, to the left), millimetres."""
        a, x, y = -self.speed * self.time(), self.hand[0] - CAKE[0], self.hand[1] - CAKE[1]
        return x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)

    def dark_candles(self):
        return not all(self.lit) and self.time() < DEADLINE - 1e-6

    def step(self, movement):
        """One movement of 20 milliseconds."""
        self.hand = [a + b for a, b in zip(self.hand, movement)]
        self.hand[2] = max(-6.0, min(60.0, self.hand[2]))
        x, y = self.hand[0], self.hand[1]
        r = hypot(x, y)
        if not 120 < r < 540:                             # never leave the reach of the arm
            x, y = x / r * min(540, max(120, r)), y / r * min(540, max(120, r))
            self.hand[0], self.hand[1] = x, y
        c = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)
        q2 = atan2(sqrt(max(0.0, 1 - c * c)), c)
        q1 = atan2(y, x) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))
        for motor, q in zip(self.motors, (q1, q2, (self.hand[2] + 149.0 - 211.5) / 1000)):
            motor.setPosition(q)
        if self.start is not None:
            self.cake.setSFRotation([0, 0, 1, self.speed * (self.time() + self.dt / 1000)])
        if self.robot.step(self.dt) == -1:
            sys.exit()
        if self.start is not None and not all(self.lit) and self.time() < DEADLINE + 1e-6:
            self.check()
        away, left = self.on_the_cake()
        self.panel.show(across=-left / 10, away=away / 10, height=self.hand[2], candles=sum(self.lit), failed=self.failed, waited=self.waited)

    def check(self):
        """Does the first dark candle burn now? And a failed try: the flame was lower than 3 mm, no candle began to burn, and now it is
        higher than 10 mm again."""
        i = self.lit.index(False)
        wick = self.wicks()[i]
        near = hypot(wick[0] - self.hand[0], wick[1] - self.hand[1]) < REACH and self.hand[2] < LOW
        self.held = self.held + 1 if near else 0
        if self.held >= HOLD:
            self.lit[i], self.held, self.hit = True, 0, True
            p = self.flames[i].getSFVec3f()
            self.flames[i].setSFVec3f([p[0], p[1], 0.152])
            self.screen.candle(i, True)
            self.panel.draw(MAP, cake_from_above(self.lit))
        if self.hand[2] < LOW:
            self.low = True
        elif self.hand[2] > 10 and self.low:
            self.failed += not self.hit
            self.low = self.hit = False

    # ---- the "network": it knows the right movements for a cake that stands still, as well as its camera sees. It may write them down only
    #      in one way: with bins, waves or flow.
    def look(self):
        """The hand (with the error of the camera), the wicks, which candles burn, and how long the flame has been at the wick."""
        self.looks += 1
        return [v + self.random.gauss(0, EYES) for v in self.hand], self.wicks(), list(self.lit), self.held

    def network(self, seen, length):
        """The right movements from here on, if the cake stands still: the network does not know that it turns."""
        hand, wicks, lit, held = seen
        hand, lit, chunk = list(hand), list(lit), []
        for _ in range(length):
            if all(lit):
                movement = (0.0, 0.0, min(FASTEST, (SAFE - hand[2]) * 0.3))
            else:
                i = lit.index(False)
                dx, dy = wicks[i][0] - hand[0], wicks[i][1] - hand[1]
                far = hypot(dx, dy)
                height = 0.0 if far < 3 else SAFE         # above the candle: go down
                if far > 12 and hand[2] < SAFE - 8:       # first up, then to the side
                    dx = dy = 0.0
                shrink = 0.3 * min(1.0, FASTEST / max(1e-9, 0.3 * max(abs(dx), abs(dy))))
                movement = (dx * shrink, dy * shrink, max(-FASTEST, min(FASTEST, (height - hand[2]) * 0.3)))
            chunk.append(movement)
            hand = [a + b for a, b in zip(hand, movement)]
            if not all(lit):
                near = hypot(wicks[i][0] - hand[0], wicks[i][1] - hand[1]) < REACH and hand[2] < LOW
                held = held + 1 if near else 0
                if held >= HOLD:
                    lit[i], held = True, 0
        return chunk

    # ---- two other ways to write movements down
    @staticmethod
    def compress(chunk):
        """Each axis becomes a sum of waves (cosine transform), from the slowest wave to the fastest one. Their sizes are rounded
        to 1 mm, and most of them become 0. A token is a pair: how many waves to skip, and the size of the next one. The token
        "end" closes an axis."""
        tokens = []
        for axis in zip(*chunk):
            skip = 0
            for wave in waves(len(chunk)):
                size = round(sum(v * w for v, w in zip(axis, wave)))
                if size:
                    tokens.append(f"{skip}:{size}")
                skip = 0 if size else skip + 1
            tokens.append("end")
        return tokens

    @staticmethod
    def expand(tokens, length):
        """The way back: from the tokens and the number of movements to the movements."""
        table, axes, k = waves(length), [[0.0] * length], 0
        for token in tokens:
            if token == "end":
                axes.append([0.0] * length)
                k = 0
            else:
                skip, size = map(int, token.split(":"))
                k += skip
                axes[-1] = [v + size * w for v, w in zip(axes[-1], table[k])]
                k += 1
        return list(zip(*axes[:3]))

    def flow(self, chunk):
        """No network runs here. The result of a flow is imitated: the right movements with a very small error."""
        error = random.Random(f"{self.seed}.{self.looks}")  # its own random numbers, so that they do not change the camera
        return [tuple(v + error.gauss(0, 0.05) for v in movement) for movement in chunk]

    # ---- acting
    def wait(self, seconds):
        """The arm stands still. The simulation goes in steps of 20 milliseconds, so 0.073 s become 0.08 s."""
        begin = now = self.time()
        while now < begin + seconds - 1e-6 and self.dark_candles():
            self.step((0, 0, 0))
            self.waited += self.time() - now
            now = self.time()
        self.written = min(1.0, (now - begin) / seconds) if seconds else 1.0   # less than 1: the party was over before the last token

    def execute(self, chunk, tokens):
        written = tokens[:int(len(tokens) * self.written + 1e-6)]
        self.words += len(written)
        self.screen.plan(len(chunk), written, len(tokens), self.written == 1.0)
        self.screen.score(self)
        for movement in chunk:
            if not self.dark_candles():
                break
            self.step([max(-MAX_STEP, min(MAX_STEP, v)) for v in movement])
            self.screen.point(self.on_the_cake(), self.hand[2])

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        lit, seconds = sum(self.lit), self.time()
        self.screen.score(self)
        for _ in range(8):
            self.step((0, 0, FASTEST))                    # up, away from the candles
        print(f"Candles that burn: {lit} of {NUMBER}, after {seconds:.1f} s. The arm waited {self.waited:.1f} s of them for the network.")
        print(f"Failed tries: {self.failed}. Looks: {self.looks}. Tokens written: {self.words}.")
        return {"candles": lit, "time": seconds, "waited": self.waited, "failed": self.failed, "looks": self.looks, "tokens": self.words}


class Screen:
    """Left: the cake from above. The picture turns with the cake. Right: the last answer of the network, as far as it was written."""

    def __init__(self, display):
        self.d = display
        display.setColor(0xF1F4F6)
        display.fillRectangle(0, 0, 760, 300)
        display.setFont("Arial", 14, True)
        display.setColor(0x5F6E7B)
        display.drawText("the cake from above", 10, 8)
        for i in range(NUMBER):
            self.candle(i, False)

    @staticmethod
    def pixel(p):
        """p: millimetres from the centre of the cake (away from the arm, to the left)"""
        return int(150 - p[1] * 1.15), int(160 - p[0] * 1.15)

    def candle(self, i, lit):
        self.d.setColor(0xF2A93B if lit else 0xB9C3CB)
        self.d.fillOval(*self.pixel(candle(i)), 9, 9)

    def plan(self, movements, tokens, needed, finished):
        """movements: how many the answer has. tokens: the written ones. needed: how many the whole answer has."""
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(310, 0, 450, 200)
        self.d.setColor(0x5F6E7B)
        self.d.drawText("the last answer of the network", 320, 8)
        self.d.setColor(0x5B51B8)
        self.d.setFont("Arial", 18, True)
        if needed:
            for row in range(min(5, (len(tokens) + 8) // 9)):
                self.d.drawText(" ".join(str(t) for t in tokens[row * 9:row * 9 + 9]), 320, 36 + row * 26)
        elif finished:
            self.d.drawText(f"{movements} movements, no tokens", 320, 36)
        self.d.setFont("Arial", 14, True)
        self.d.setColor(0x17212B)
        if finished:
            self.d.drawText(f"{needed} tokens for {movements} movements", 320, 176)
        else:                                             # the last candle burned, or the time was over, while the network was writing
            self.d.drawText("not finished" + (f": {len(tokens)} of {needed} tokens" if needed else ""), 320, 176)

    def score(self, party):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(310, 200, 450, 100)
        self.d.setColor(0x17212B)
        self.d.setFont("Arial", 14, True)
        self.d.drawText(f"time {party.time():.1f} s, waited {party.waited:.1f} s for the network", 320, 204)
        self.d.drawText(f"burning {sum(party.lit)} of {NUMBER}, failed tries {party.failed}", 320, 232)

    def point(self, place, height):
        """Orange: the flame is low, less than 10 mm above the wicks. Teal: it is high."""
        u, v = self.pixel(place)
        self.d.setColor(0xE4572E if height < 10 else 0x0B8A8F)
        self.d.fillRectangle(u, v, 2, 2)
