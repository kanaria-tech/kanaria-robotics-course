"""The referee: moves your ball, reads the ball of Webots, draws and prints. You do not need to change this file."""
import math

from controller import Supervisor
from panel_setup import panel

START, RADIUS, G = 1.10, 0.10, 9.81                    # the middle of a ball starts 1.10 m above the floor
SECONDS = 6
WEBOTS_FLOOR = 0.10                                    # metres, thickness of the floor in the world file
GONE = 100.0                                           # metres: a ball that is higher is not drawn any more
GREY, ORANGE = 0x4C5C6B, 0xE4572E


class Track:
    """The way of one ball: times, and heights of its lowest point above the floor."""

    def __init__(self, name, colour):
        self.name, self.colour, self.t, self.z = name, colour, [], []

    def add(self, t, middle):
        self.t.append(t)
        self.z.append(middle - RADIUS)

    def report(self, floor):
        """What happened to the ball, and four numbers. None: this ball has no such number."""
        t, z = self.t, self.z
        r = {"end": "never came down to the floor", "touch": None, "jump": None, "deep": None, "late": None}
        hit = next((i for i, h in enumerate(z) if h <= 0), None)
        if hit is None:
            return r
        r["touch"] = t[hit]
        up = next((i for i in range(hit, len(z)) if z[i] > 0), None)
        rises = False
        if up:                                         # the first jump: from here until it comes down again
            down = next((i for i in range(up, len(z)) if z[i] <= 0), None)
            r["jump"] = max(z[up:down])
            rises = down is None and z[-1] == r["jump"]
        if z[-1] < -floor - RADIUS:                    # its middle has passed the lower side of the floor
            r["end"] = "fell through the floor"
            return r
        r["deep"] = -1000 * min(z)
        r["late"] = max(0.0, *(h for s, h in zip(t, z) if s > SECONDS - 2 + 1e-9))
        last = [h for s, h in zip(t, z) if s > SECONDS - 0.5]
        r["end"] = ("flew higher than 100 m" if max(z) > GONE else "still rises" if rises else "still jumps" if max(last) > 0.005
                    else "trembles on the floor" if max(last) - min(last) > 0.001 else "lies on the floor")
        if rises:
            r["jump"] = None                           # nobody knows yet how high it will get
        return r


class Referee:
    def __init__(self, dt, start_speed, floor):
        if not 0 < dt <= 0.5:
            raise ValueError("DT must be larger than 0 and not larger than 0.5 s.")
        self.robot = robot = Supervisor()
        self.step_ms = int(robot.getBasicTimeStep())
        self.dt, self.v0, self.floor = dt, start_speed, floor
        self.grey, self.orange = robot.getFromDef("WEBOTS_BALL"), robot.getFromDef("YOUR_BALL").getField("translation")
        self.webots, self.yours = Track("Webots", GREY), Track("yours", ORANGE)
        self.board = Board(robot.getDevice("board"))

    def play(self, step):
        self.grey.setVelocity([0, 0, self.v0, 0, 0, 0])
        z, v, mine, now = START, self.v0, 0.0, 0.0
        while now < SECONDS - 1e-9:
            if self.robot.step(self.step_ms) == -1:
                raise SystemExit                       # Webots was closed or loads another world
            now += self.step_ms / 1000
            while mine + self.dt <= now + 1e-9:        # your simulator catches up with the clock of Webots
                z, v = step(z, v, self.dt)
                z, v = (max(-1e6, min(1e6, q)) if q == q else 1e6 for q in (z, v))      # q != q: "not a number"
                mine += self.dt
                self.yours.add(mine, z)
            self.webots.add(now, self.grey.getPosition()[2])
            self.orange.setSFVec3f([0.35, 0, max(-3.0, min(4.0, z))])
            self.board.show(self.webots, self.yours)
            webots, yours = self.webots.z[-1], z - RADIUS
            panel.show(webots=webots if webots > -WEBOTS_FLOOR - RADIUS else None, yours=yours if -self.floor - RADIUS < yours < GONE else None, speed=v)

    def report(self):
        """Prints a line for each ball and returns the results for the table of the control panel."""
        fall = (self.v0 + math.sqrt(self.v0 ** 2 + 2 * G * (START - RADIUS))) / G
        print(f"By hand, a ball needs {fall:.3f} s for the way down.")
        print(f"{'':10s}{'floor at':>12s}{'jumps to m':>12s}{'deepest mm':>12s}{'highest in the last 2 s, m':>28s}")
        webots, yours = self.webots.report(WEBOTS_FLOOR), self.yours.report(self.floor)
        for track, r in ((self.webots, webots), (self.yours, yours)):
            touch = "-" if r["touch"] is None else f"{r['touch']:.3f} s"
            jump, deep, late = ("-" if r[name] is None else f"{r[name]:{form}}" for name, form in (("jump", ".2f"), ("deep", ".0f"), ("late", ".2f")))
            print(f"{track.name:10s}{touch:>12s}{jump:>12s}{deep:>12s}{late:>28s}   {r['end']}")
        steps = len(self.yours.t)
        print(f"Your simulator took {steps:,} steps.")
        return {**{name: yours[name] for name in ("end", "jump", "deep", "late")}, "steps": steps, "webots_jump": webots["jump"]}


class Board:
    """Draws both heights. If a ball jumps higher than the board, the scale changes and everything is drawn again."""

    def __init__(self, display):
        self.d, self.top = display, 1.5
        self.w, self.h = display.getWidth(), display.getHeight()
        display.setFont("Arial", 13, True)
        self.clear()

    def clear(self):
        d = self.d
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        for x, colour, words in ((12, 0x5F6E7B, "height above the floor during 6 seconds"), (385, GREY, "Webots"), (450, ORANGE, "your simulator")):
            d.setColor(colour)
            d.drawText(words, x, 8)
        for part in range(3):
            metres = part * self.top / 3
            d.setColor(0xCBD3DA if part else 0x17212B)
            d.drawLine(46, self.y(metres), self.w - 10, self.y(metres))
            d.setColor(0x5F6E7B)
            d.drawText(f"{metres:.1f}" if self.top < 20 else f"{metres:.0f}", 14, self.y(metres) - 8)

    def y(self, metres):
        return int(self.h - 22 - (self.h - 62) * max(-0.06, min(metres / self.top, 1.0)))

    def dot(self, track, i):
        self.d.setColor(track.colour)
        self.d.fillRectangle(int(48 + track.t[i] * (self.w - 62) / SECONDS), self.y(track.z[i]) - 1, 3, 3)

    def show(self, *tracks):
        """The newest point of each ball."""
        if self.top < min(GONE, max(track.z[-1] for track in tracks if track.z)):
            while self.top < min(GONE, max(track.z[-1] for track in tracks if track.z)):
                self.top *= 2
            self.clear()
            for track in tracks:
                for i in range(0, len(track.z), max(1, len(track.z) // 750)):
                    self.dot(track, i)
        for track in tracks:
            if track.z:
                self.dot(track, -1)
