"""The arm in Webots, the board, the picture on the panel and the report. You do not need to change this file."""
import re
import sys
from math import atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path

from controller import Supervisor
from interpreter import BrokeOff, read
from panel import box, line, text
from table import ACCIDENT, BASE, GOOD, HAND, LIMIT, SCENES, SEATS, THINGS, TOP, Body, reachable, run, way

HERE = Path(__file__).resolve().parent
L1, L2 = 0.36, 0.36                                    # metres: the two links. Stretched out they are as long as REACH
TIP = 0.008                                            # metres between the foot of a thing and the suction cup
HIGHEST, TRAVEL = TOP + TIP, 0.22                      # metres: how high the hand can go, and its height on the way
SPEED = 1.3                                            # metres per second, never faster. Much too fast for a first test of a real arm
MAP = "What happened to each program"
COLOUR = {GOOD: "ok", ACCIDENT: "act", LIMIT: "power"}
SECRET = "BCDEFGHILM"                                  # the programs with a mistake that was put in on purpose. Guess first!
WITHOUT = "AJK"                                        # the programs without one. About your own program nobody knows it


def picture(programs, scenes, cells):
    """The table on the panel: a line for each program, a column for the checks and for each scene."""
    columns = ["checks"] + [s.short for s in scenes]
    width, top = 88 / len(columns), 60
    middle = [12 + width * (i + 0.5) for i in range(len(columns))]
    drawing = [text(x, top + 2.5, c, "grey") for x, c in zip(middle, columns)]
    for i, name in enumerate(programs):
        y = top - 5 * i - 2.5
        drawing += [text(5, y, "mine" if name == "my_program" else name), line([(0, y - 2.5), (100, y - 2.5)], "grey", 1)]
        for x, (words, colour) in zip(middle, cells.get(name, [])):
            if words:
                drawing += [box(x, y, width - 1.5, 4, colour), text(x, y, words)]
    return drawing


class Waiter:
    def __init__(self, panel, programs, checks, scene):
        self.panel, self.checks, self.scenes = panel, checks, SCENES[scene]
        self.programs = list("ABCDEFGHIJKL") if programs == "A to L" else [programs]
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.cells, self.refused, self.verdicts, self.now, self.message = {}, [], {}, "", None
        self.hits, self.limited = [], []                            # these programs hit the cardboard hand, and these were stopped by the limits
        self.arm, self.board = Arm(self), Board(self.robot.getDevice("board"))
        self.panel.draw(MAP, picture(self.programs, self.scenes, self.cells))
        self.board.table(self)
        self.wait(0.2)

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def wait(self, seconds):
        for _ in range(int(1000 * seconds / self.dt)):
            self.step()

    # ---------- one program
    def read(self, name):
        """The tree of the program, or None if its text is not Python."""
        self.text = (HERE / "programs" / f"{name}.txt").read_text(encoding="utf-8")
        self.board.program(name, self.text)
        self.panel.show(now=name, says="")
        try:
            return read(self.text)
        except BrokeOff as e:
            self.refuse(name, [(0, "Python", str(e))])
            return None

    def mark(self, name, cells):
        self.cells[name] = cells
        self.panel.draw(MAP, picture(self.programs, self.scenes, self.cells))
        self.board.table(self)

    def refuse(self, name, complaints):
        self.refused.append(name)
        checks = list(dict.fromkeys(c[1] for c in complaints))
        self.mark(name, [(checks[0] + (f" +{len(checks) - 1}" if checks[1:] else ""), "power")])
        print(f"{name}: refused, the arm does not move")
        for number, check, sentence in complaints:
            print(f"     {f'line {number}, ' if number else ''}{check}: {sentence}")
            self.board.highlight(number)
        self.board.says("refused: " + complaints[0][2])
        self.remember(f"line {complaints[0][0]}: {complaints[0][2]}" if complaints[0][0] else complaints[0][2])
        self.panel.show(now=f"{name}: refused", says="")
        self.wait(1.0)

    def remember(self, sentence):
        """If there is only one program, the table on the panel shows the first thing that went wrong."""
        if len(self.programs) == 1 and not self.message:
            self.message = sentence

    def note(self, name, runs):
        self.verdicts[name] = verdicts = [verdict for verdict, _ in runs]
        if any("cardboard hand" in accident for _, table in runs for accident in table.accidents):
            self.hits.append(name)
        if any(table.end == LIMIT for _, table in runs):            # also if there was an accident before
            self.limited.append(name)
        self.mark(name, [("passed" if self.checks else "none", "grey")] + [(kind, COLOUR.get(kind, "think")) for kind, _ in verdicts])
        for scene, (kind, why) in zip(self.scenes, verdicts):
            if kind != GOOD:
                self.remember(f"{scene.name}: {why}")
        print(f"{name}: " + "; ".join(f"{s.name}: {kind}" + (f" ({why})" if kind != GOOD else "") for s, (kind, why) in zip(self.scenes, verdicts)))

    def show(self, name, tree, scene, limits):
        """The arm carries out the program in one scene. The rules are the same as in the calculation."""
        self.now = f"{name}: {scene.name}"
        self.panel.show(now=self.now, says="")
        self.arm.lay_out(scene)
        verdict, table = run(tree, scene, self.arm, limits, self.watch)
        if verdict != self.verdicts[name][self.scenes.index(scene)]:
            print(f"     The arm shows something else than the calculation: {verdict}")
        self.board.says(f"{verdict[0]}: {verdict[1]}")
        self.wait(0.4)
        if not table.end:                                           # else the arm stays where it is, perhaps with a plate in the hand
            self.arm.home()
        self.wait(0.4)

    def watch(self, number):
        self.board.highlight(number)
        self.wait(0.05)

    # ---------- the end
    def guess(self):
        """How many of the twelve programs are judged right in programs/my_guess.txt?"""
        file = HERE / "programs" / "my_guess.txt"
        letters = file.read_text(encoding="utf-8").partition("guess:")[2].upper() if file.exists() else ""
        words = re.findall(r"\w+", letters)
        letters = set("".join(words))                                # "B C D" and "BCD" are both fine
        if not letters <= set("ABCDEFGHIJKL"):
            print("my_guess.txt: please write only letters from A to L behind the colon.")
            return None
        return f"{sum((p in letters) == (p in SECRET) for p in 'ABCDEFGHIJKL')} of 12 right" if letters else None

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        def those(kinds):
            return " ".join(n for n, vs in self.verdicts.items() if any(kinds(k) for k, _ in vs)) or "none"
        clean = " ".join(n for n, vs in self.verdicts.items() if all(k == GOOD for k, _ in vs)) or "none"
        good_refused = None if self.programs == ["my_program"] else " ".join(n for n in self.refused if n in WITHOUT) or "none"
        hand = " ".join(self.hits) or "none" if any(s.hand for s in self.scenes) else None
        result = {"refused": " ".join(self.refused) or "none", "good_refused": good_refused,
                  "found": those(lambda k: k not in (GOOD, LIMIT)), "limited": " ".join(self.limited) or "none", "clean": clean,
                  "accidents": those(lambda k: k == ACCIDENT), "hand": hand, "guess": self.guess(), "message": self.message}
        print(f"Refused before the arm moves: {result['refused']}." + (f" Good ones among them: {good_refused}." if good_refused else ""))
        print(f"Mistakes in the simulator: {result['found']}. Stopped by the limits: {result['limited']}. No mistake seen: {clean}. "
              f"Programs with an accident: {result['accidents']}." + (f" They hit the cardboard hand: {hand}." if hand else ""))
        if result["guess"]:
            print(f"Your guess: {result['guess']}.")
        self.panel.show(now="finished")                             # the last sentence of the robot stays
        return result

    def stay(self):
        while True:
            self.step()


class Arm(Body):
    """The arm that you see. It has the same functions as the invisible one in table.py."""

    def __init__(self, waiter):
        self.w, robot = waiter, waiter.robot
        self.motors = [robot.getDevice(n) for n in ("shoulder", "elbow", "lift")]
        self.sensors = [robot.getDevice(n) for n in ("q1", "q2", "q3")]
        for s in self.sensors:
            s.enable(waiter.dt)
        self.node = {n: robot.getFromDef(n.upper().replace(" ", "_")).getField("translation") for n in THINGS + ("toy cat", "hand", "star")}
        self.bear = robot.getFromDef("BEAR_1").getField("rotation")
        self.tilt = robot.getFromDef("HAND").getField("rotation")
        self.hand, self.load = (0.0, -0.12, TRAVEL), None
        self.point()
        waiter.step()

    def point(self):
        """Turns the joints so that the suction cup is at self.hand."""
        x, y = self.hand[0] - BASE[0], self.hand[1] - BASE[1]
        r = hypot(x, y)
        c = (r * r - L1 * L1 - L2 * L2) / (2 * L1 * L2)
        q2 = atan2(sqrt(max(0.0, 1 - c * c)), c)
        q1 = atan2(x, -y) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))   # 0: the arm looks to the front of the table
        for motor, q in zip(self.motors, (q1, q2, max(0.0, min(HIGHEST, self.hand[2])))):
            motor.setPosition(q)

    def tip(self):
        """Where the suction cup really is, from the three sensors."""
        a, b, z = (s.getValue() for s in self.sensors)
        a -= pi / 2
        return BASE[0] + L1 * cos(a) + L2 * cos(a + b), BASE[1] + L1 * sin(a) + L2 * sin(a + b), z

    def line_to(self, x, y, z):
        for self.hand in way(self.hand, (x, y, z), SPEED * self.w.dt / 1000):
            self.point()
            self.w.step()
            if self.load:
                tx, ty, tz = self.tip()
                self.node[self.load].setSFVec3f([tx, ty, tz - TIP])

    def go(self, x, y, z):
        x, y = reachable(x, y)                                      # farther than the arm is long: it stretches in this direction
        z = max(0.0, min(HIGHEST, z + TIP))
        self.line_to(self.hand[0], self.hand[1], max(TRAVEL, self.hand[2]))
        self.line_to(x, y, max(TRAVEL, z))
        self.line_to(x, y, z)
        self.w.wait(0.10)

    def take(self, thing):
        self.load = thing

    def leave(self, thing, x, y, z):
        self.load = None
        height, fall = self.node[thing].getSFVec3f()[2], 0.0
        while height > z:                                           # it falls until something is below it
            fall += 9.81 * self.w.dt / 1000
            height = max(z, height - fall * self.w.dt / 1000)
            self.node[thing].setSFVec3f([x, y, height])
            self.w.step()
        self.node[thing].setSFVec3f([x, y, z])

    def says(self, sentence):
        self.w.board.says("the robot says: " + sentence)
        self.w.panel.show(now=self.w.now, says=sentence)

    def hand_comes(self):
        self.node["hand"].setSFVec3f([HAND[0] + 0.02, HAND[1], 0.16])
        self.w.board.says("a cardboard hand comes over the table")
        self.w.wait(0.3)

    def accident(self, what, x, y, z):
        x, y = self.tip()[:2] if "sent" in what else (x, y)
        self.node["star"].setSFVec3f([x, y, max(0.0, self.tip()[2] if "sent" in what else z) + 0.03])
        if "bear 1" in what:
            self.bear.setSFRotation([0, 1, 0, -0.4])                # the bear leans back
        if "hand" in what and "cardboard" in what:
            self.tilt.setSFRotation([0, 1, 0, 0.7])
        self.w.board.says("ACCIDENT: " + what)
        self.w.wait(0.6)
        self.node["star"].setSFVec3f([0, 0, -3])

    def lay_out(self, scene):
        """Puts everything back to the start. This is a new scene and no movement of a program."""
        self.w.board.says("the table is prepared: " + scene.name)
        self.load = None
        self.bear.setSFRotation([0, 1, 0, 0])
        for t in THINGS:
            self.node[t].setSFVec3f([0, 0, -3] if t in scene.gone else [*scene.places[t], 0.01])
        self.node["toy cat"].setSFVec3f(list(SEATS["plate 1"]) if scene.cat else [0, 0, -3])
        self.node["hand"].setSFVec3f([0, 0, -3])
        self.tilt.setSFRotation([0, 1, 0, 0])
        self.home()
        self.w.wait(0.3)

    def home(self):
        self.line_to(self.hand[0], self.hand[1], max(TRAVEL, self.hand[2]))
        self.line_to(0.0, -0.12, TRAVEL)


class Board:
    """The display in Webots: the program with its present line on the left, the table with the results on the right."""
    INK, PAPER, SOFT, NOW = 0x17212B, 0xF7F9FA, 0x5F6E7B, 0xFFE2A8
    PAINT = {"ok": 0xBFE5CC, "act": 0xF7C0AF, "power": 0xFBE0A9, "think": 0xD3CFF0, "grey": 0xE3E8EC}

    def __init__(self, display):
        self.d, self.width, self.height = display, display.getWidth(), display.getHeight()
        self.lines, self.marked, self.first = [], 0, 0                # first: how many lines are above the window of 20 lines
        display.setColor(self.PAPER)
        display.fillRectangle(0, 0, self.width, self.height)

    def write(self, words, x, y, size=11, colour=INK, font="Arial"):
        self.d.setFont(font, size, True)
        self.d.setColor(colour)
        self.d.drawText(words, x, y)

    def row(self, number, colour):
        """One line of the program, number 1 is the first one."""
        y = 21 + 12 * (number - 1 - self.first)
        self.d.setColor(colour)
        self.d.fillRectangle(4, y - 1, 476, 12)
        self.write(self.lines[number - 1][:74], 28, y, 9, font="Lucida Console")
        self.write(str(number), 6, y, 9, self.SOFT, "Lucida Console")

    def program(self, name, words):
        self.d.setColor(self.PAPER)
        self.d.fillRectangle(0, 0, 484, self.height)
        self.write(f"program {name}", 6, 4)
        self.lines, self.marked = words.rstrip().split("\n"), 0
        self.window(0)

    def window(self, first):
        self.first = first
        for i in range(first, min(first + 20, len(self.lines))):
            self.row(i + 1, self.PAPER)

    def highlight(self, number):
        if self.marked:
            self.row(self.marked, self.PAPER)
        self.marked = number if 0 < number <= len(self.lines) else 0
        if self.marked and not self.first < number <= self.first + 20:       # a long program: the window goes to this line
            self.window(max(0, min(number - 5, len(self.lines) - 20)))
        if self.marked:
            self.row(self.marked, self.NOW)

    def says(self, words):
        self.d.setColor(self.INK)
        self.d.fillRectangle(0, self.height - 24, self.width, 24)
        self.write(words[:120], 8, self.height - 19, 12, 0xFFFFFF)

    def table(self, waiter):
        left, columns = 496, ["checks"] + [s.short for s in waiter.scenes]
        width = (self.width - left - 30) // len(columns)
        self.d.setColor(self.PAPER)
        self.d.fillRectangle(left - 8, 0, self.width - left + 8, self.height - 24)
        for i, c in enumerate(columns):
            self.write(c, left + 26 + i * width, 4, 10, self.SOFT)
        for i, name in enumerate(waiter.programs):
            y = 20 + 20 * i
            self.write("me" if name == "my_program" else name, left, y + 2)
            for j, (words, colour) in enumerate(waiter.cells.get(name, [])):
                self.d.setColor(self.PAINT[colour])
                self.d.fillRectangle(left + 22 + j * width, y, width - 4, 18)
                self.write(words, left + 26 + j * width, y + 3, 9)
