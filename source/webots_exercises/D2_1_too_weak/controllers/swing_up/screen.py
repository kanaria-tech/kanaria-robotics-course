"""Draws the learned table and the learning curve, and counts the time at the top. You do not need to change this file."""
from math import degrees, pi, sin

from panel import box, line, text
from practice import ANGLES, FASTEST, MOVES, SPEEDS

MAP = "What the arm does in every situation"
WIDE, HIGH = 360 / ANGLES, 250 / SPEEDS               # one cell on the map of the panel: 10 degrees wide, 0.88 rad/s high


def colour(row):
    """Of the best move in this cell: push with + or with -, let go, or white: nothing learned yet, all moves still look the same."""
    if max(row) == min(row):
        return 0xFFFFFF, None
    torque = MOVES[row.index(max(row))]
    return (0xE4572E, "act") if torque > 0 else (0x5B51B8, "think") if torque < 0 else (0xCCD5DB, "grey")


class Screen:
    """The display in the picture of Webots, and the map of the control panel."""

    def __init__(self, robot, panel):
        self.robot, self.panel, self.last = robot, panel, None
        self.d = d = robot.getDevice("plot")
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, 640, 300)
        d.setFont("Arial", 13, True)
        self.text("What to do: angle (across), speed (up)", 14, 6)
        self.text("Time at the top in the exams", 348, 6)
        self.text("down", 14, 280), self.text("up", 164, 280), self.text("down", 288, 280)
        d.drawLine(348, 270, 628, 270)
        self.text("0 rounds", 348, 278)

    def text(self, s, x, y):
        self.d.setColor(0x17212B)
        self.d.drawText(s, x, y)

    def practice(self, n, rounds):
        """Called after every exam. One step of Webots sends the words to the control panel."""
        self.panel.show(now=f"practises, round {n:,} of {rounds:,}")
        self.wait()

    def wait(self):
        if self.robot.step(int(self.robot.getBasicTimeStep())) == -1:
            raise SystemExit

    def learned(self, table, curve, rounds):
        self.q = table.q
        for cell in range(ANGLES * SPEEDS):
            self.paint(cell)
        x = lambda n: int(348 + 276 * n / max(1, len(curve) - 1))
        y = lambda v: int(268 - 215 * v)
        self.d.setColor(0x2E9E5B)
        for n in range(1, len(curve)):
            for k in (0, 1, 2):
                self.d.drawLine(x(n - 1), y(curve[n - 1]) - k, x(n), y(curve[n]) - k)
        self.text(f"{rounds}", 596, 278)
        self.panel.draw(MAP, self.map())

    def paint(self, cell):
        i, j = divmod(cell, SPEEDS)
        self.d.setColor(colour(self.q[cell])[0])
        self.d.fillRectangle(14 + i * 9, 266 - (j + 1) * 9, 8, 8)

    def dot(self, cell):
        """The black square: here the arm is now."""
        if self.last is not None:
            self.paint(self.last)
        self.last = cell
        i, j = divmod(cell, SPEEDS)
        self.d.setColor(0x17212B)
        self.d.fillRectangle(13 + i * 9, 265 - (j + 1) * 9, 10, 10)

    def map(self):
        """The same table for the panel. Cells of one colour that lie above each other become one box."""
        shapes = [line([(180, -125), (180, 125)], "ink", 1), text(180, 138, "up"), text(5, 138, "down"), text(355, 138, "down")]
        for i in range(ANGLES):
            column = [colour(self.q[i * SPEEDS + j])[1] for j in range(SPEEDS)] + [None]
            first = 0
            for j in range(1, SPEEDS + 1):
                if column[j] != column[first] or j == SPEEDS:
                    if column[first]:
                        shapes.append(box((i + 0.5) * WIDE, (first + j) / 2 * HIGH - 125, WIDE, (j - first) * HIGH, column[first]))
                    first = j
        return shapes


class Report:
    """What the arm of Webots does in 20 seconds. It looks at the moments in which the program decides, 20 in every second."""

    def __init__(self, table, panel):
        self.table, self.panel, self.looks, self.ups, self.first, self.x, self.jump = table, panel, 0, 0, None, 0, False

    def look(self, time, angle, speed):
        if self.looks == 0:
            self.start = angle
        self.looks += 1
        if self.table.is_up(angle):
            self.ups += 1
            self.first = time if self.first is None else self.first
        x = degrees(angle + pi / 2) % 360
        before, self.jump, self.x = self.jump, abs(x - self.x) > 180, x
        # From the right edge of the map to the left edge: two moments without a point, so that no line crosses the map.
        self.panel.show(now="moves the arm", height=30 * sin(angle), up=100 * self.ups / self.looks, turns=self.turned(angle),
                        x=None if self.jump or before else x, y=max(-125, min(125, 125 * speed / FASTEST)))

    def turned(self, angle):
        """Turns from the start to this place. The sign is the direction; turns to one side and back cancel out."""
        return (angle - self.start) / (2 * pi)

    def result(self, rounds, curve, angle):
        """Prints the result and returns it for the table of the control panel."""
        share, turns = round(100 * self.ups / self.looks), self.turned(angle)
        print(f"{rounds} rounds = {rounds / 10:.0f} minutes of practice | "
              + (f"first time up after {self.first:.1f} s" if self.ups else "never up")
              + f" | up for {share}% of 20 s | {turns:+.1f} turns")
        return {"first": "never" if self.first is None else round(self.first, 1), "up": share, "turns": turns, "exam": 100 * curve[-1]}
