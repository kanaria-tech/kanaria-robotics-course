"""Wiper, dirt, glass and drawing board. You do not need to change this file.

The real shape of the glass is hidden in the world. Do not look for it before you have wiped it.
"""
import sys

from controller import Supervisor

BREAKS, CLEANS = 60, 8           # newtons: the glass breaks above 60 N, the dirt needs at least 8 N
START, LENGTH = 0.02, 0.80       # metres: where the tool starts, where the glass ends
TABLE = -0.11                    # metres: height of the table
TOUCH = 0.5                      # newtons: if something pushes back with more, the tool touches it
MASS, GRAVITY = 1.0, 9.81
CELLS = 76                       # the dirt is divided into strips of 1 cm


class Wiper:
    def __init__(self, panel, speed, end):
        self.panel, self.robot = panel, Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.speed, self.end = speed, end
        self.along, self.down = self.robot.getDevice("along"), self.robot.getDevice("down")
        self.x_sensor, self.z_sensor = self.robot.getDevice("x"), self.robot.getDevice("z")
        self.x_sensor.enable(self.dt)
        self.z_sensor.enable(self.dt)
        self.along.setVelocity(0.5)
        self.along.setPosition(START)
        self.down.setPosition(0)
        for _ in range(200):
            self.go()
        self.height = self.z_sensor.getValue() + 0.025
        self.vertical_speed, self.command, self.force = 0.0, 0.0, 0.0
        self.steps, self.at_the_end, self.at_rest, self.turns, self.way = 0, 0, 0, 0, 0.0
        self.history, self.log, self.clean = [], [], [False] * CELLS
        self.state, self.broken, self.fall = "approach", None, None
        self.board = Board(self.robot.getDevice("board"))

    def go(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    @property
    def time(self):
        return self.steps * self.dt / 1000

    @property
    def planned(self):
        """The drawing says 0. During the approach the plan comes down from 25 mm above it."""
        return max(0.0, 0.025 * (1 - self.time / 0.8)) if self.state == "approach" else 0.0

    def apply(self, force):
        """Gives the force to the motor, at most 250 N, and adds the force that carries the weight of the tool."""
        self.command = max(-250.0, min(250.0, force))
        self.down.setForce(self.command + MASS * GRAVITY)

    def working(self):
        """One time step: measure, note the force and the clean strips. Returns False when the work is over."""
        self.go()
        self.steps += 1
        dt = self.dt / 1000
        height = self.z_sensor.getValue() + 0.025
        speed = (height - self.height) / dt
        push = MASS * (speed - self.vertical_speed) / dt - self.command      # what the surface answers
        before, self.height, self.vertical_speed = self.vertical_speed, height, speed
        self.history = (self.history + [push])[-10:]
        self.force = max(0.0, sum(self.history) / len(self.history))
        x = self.x_sensor.getValue()
        if self.state == "approach" and self.time > 1.4:
            self.state = "wipe"
            self.along.setVelocity(self.speed)
            self.along.setPosition(self.end)
        if x <= LENGTH:
            self.log.append((x, self.force))
            cell = int((x - START) * 100)
            if self.state == "wipe" and self.force >= CLEANS and 0 <= cell < CELLS:
                self.clean[cell] = True
            if self.force > BREAKS:
                self.broken = x
        elif self.fall is None and push > TOUCH and height < TABLE + 0.002:  # behind the edge: now the table pushes back
            self.fall = max(-speed, -before)                                 # the speed just before
        self.panel.show(force=self.force, height=1000 * height, cleaned=self.cleaned())
        if self.steps % 10 == 0 or self.broken:
            self.board.show(x, self.height, self.force, self.clean, self.broken)
        if self.broken:
            return False
        done = self.state == "wipe" and abs(x - self.end) < 0.001
        moves = x > LENGTH and abs(speed) > 0.001
        self.at_the_end = self.at_the_end + 1 if done else 0                 # steps at the end of the way
        self.at_rest = self.at_rest + 1 if done and not moves else 0         # ... and there without going up or down
        if done and abs(speed) > 0.001:                                      # how often does it turn round?
            self.turns, self.way = self.turns + (speed * self.way < 0), speed
        return self.at_rest < 150 and self.at_the_end < 2500

    def cleaned(self):
        return 100 * sum(self.clean) / CELLS

    def place(self):
        """Behind the edge without touching the table: what does the tool do at the end?"""
        height = f"{abs(1000 * self.height):.0f} mm {'below' if self.height < 0 else 'above'} the drawing"
        if self.at_rest >= 150:
            return f"stopped {height}"
        if self.turns > 1:
            return "still goes up and down after 5 s"
        return f"did not stop within 5 s: {height}, {abs(1000 * self.vertical_speed):.0f} mm/s {'down' if self.vertical_speed < 0 else 'up'}"

    def report(self):
        """Lifts the tool, prints the result and returns it for the table of the control panel."""
        self.down.setVelocity(0.2)
        self.down.setPosition(0.02)
        forces = [f for x, f in self.log if x > START + 0.005] or [f for _, f in self.log]
        touch = max(f for x, f in self.log if x <= START + 0.005)            # the way down and the first 5 mm
        smallest, largest, average = min(forces), max(forces), sum(forces) / len(forces)
        result = {"clean": self.cleaned(), "touch": touch}
        if self.broken is not None:
            print(f"The glass is BROKEN at x = {self.broken:.2f} m. The force there was more than {BREAKS} N.")
            result["end"] = f"broken at x = {self.broken:.2f} m"
        else:
            print(f"Force on the glass: {smallest:.0f} to {largest:.0f} N, average {average:.0f} N.")
            result.update(end="not broken", smallest=smallest, largest=largest, average=average)
        print(f"First touch of the glass: at most {touch:.0f} N.")
        print(f"Clean: {self.cleaned():.0f}%.  (Dirt needs {CLEANS} N, the glass breaks above {BREAKS} N.)")
        if self.fall is not None:
            print(f"The tool fell over the edge and hit the table with {self.fall:.2f} m/s.")
            result["end"] = f"fell onto the table with {self.fall:.2f} m/s"
        elif self.end > LENGTH and self.broken is None:
            print(f"The tool went over the edge and {self.place()}. It did not touch the table.")
            result["end"] = f"over the edge, {self.place()}"
        print("Finished.", flush=True)
        return result

    def wait(self):
        while True:
            self.go()


class Board:
    """Above: the force along the way, with the allowed band. Below: height of the tool against the drawing."""

    def __init__(self, d):
        self.d, self.w, self.h = d, d.getWidth(), d.getHeight()
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0xD5EADB)
        d.fillRectangle(130, self.fy(BREAKS), self.w - 145, self.fy(CLEANS) - self.fy(BREAKS))
        for text, y, colour in ((f"above {BREAKS} N: broken", self.fy(BREAKS) - 7, 0xE4572E), ("force", self.fy(35) - 7, 0x17212B),
                                (f"from {CLEANS} N: clean", self.fy(CLEANS) - 7, 0x2E9E5B), ("drawing", 166 - 7, 0x5F6E7B),
                                ("tool", 138, 0x5B51B8), ("clean?", self.h - 24, 0x2E9E5B)):
            d.setColor(colour)
            d.drawText(text, 10, y)
        d.setColor(0x9AA6B0)
        d.drawLine(130, 166, self.w - 15, 166)
        self.last = None

    def fx(self, x):
        return int(130 + (self.w - 145) * min(max(x, 0), 0.9) / 0.9)

    @staticmethod
    def fy(force):
        return int(122 - 110 * min(force, 75) / 75)

    def show(self, x, height, force, clean, broken):
        d = self.d
        u = self.fx(x)
        new = (u, self.fy(force), max(130, min(205, int(166 - height * 1000 * 4))))
        if self.last:
            d.setColor(0xE4572E)
            d.drawLine(self.last[0], self.last[1], new[0], new[1])
            d.drawLine(self.last[0], self.last[1] + 1, new[0], new[1] + 1)
            d.setColor(0x5B51B8)
            d.drawLine(self.last[0], self.last[2], new[0], new[2])
        self.last = new
        for cell in range(min(CELLS, max(0, int((x - START) * 100) + 1))):
            d.setColor(0x2E9E5B if clean[cell] else 0xB59B7A)
            a = self.fx(START + cell / 100)
            d.fillRectangle(a, self.h - 20, self.fx(START + (cell + 1) / 100) - a, 12)
        if broken:
            d.setColor(0xE4572E)
            d.drawText("BROKEN", min(u + 12, self.w - 80), 20)
