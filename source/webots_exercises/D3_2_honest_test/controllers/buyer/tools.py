"""The table, the camera, the arm, three trained networks and the score board. You do not need to change this file."""
import json
import os
import random
import sys
from math import atan2, cos, exp, hypot, radians, sin, sqrt

from controller import Supervisor
from panel import box, circle, line, text

L1, L2 = 0.30, 0.25                                  # metres: the two links of the arm
USUAL = {"red": (0.40, 0.09), "blue": (0.40, -0.09)}   # the places of the standard scene
TABLE = (0.24, 0.48, -0.18, 0.18)                    # here the blocks may lie: x from, x to, y from, y to
COLOURS = {"A": 0xE4572E, "B": 0x5B51B8, "C": 0x0B8A8F}
ON_PANEL = {"A": "act", "B": "think", "C": "sense"}  # the same colours in the control panel
WORDS = ["red", "blue"]                              # the only words that the networks accept
ALL_TESTS = ["standard", "moved", "word", "light", "stranger", "camera", "own"]
HIDDEN = [0, 0, -1]
TARGET, BARS = "How far from the named block are the answers?", "Success in percent, and the range that fits it"


class Scene:
    def __init__(self, seed):
        self.random = random.Random(seed)
        self.blocks = {c: [v + self.random.gauss(0, 0.008) for v in p] for c, p in USUAL.items()}
        self.word, self.light, self.camera_turn, self.picture = "red", 1.0, 0.0, None

    def anywhere(self):
        """A free place on the table."""
        while True:
            p = [self.random.uniform(*TABLE[:2]), self.random.uniform(*TABLE[2:])]
            if all(hypot(p[0] - q[0], p[1] - q[1]) > 0.075 for q in self.blocks.values()):
                return p

    def clear(self):
        """Takes all blocks from the table."""
        self.blocks = {}

    def put(self, colour, place):
        self.blocks[colour] = list(place)


class Network:
    """A small trained network in plain Python: three layers of filters, then 24 neurons, then x and y."""

    def __init__(self, w):
        self.w = w

    @staticmethod
    def layer(x, w, b, step, relu):
        """Slides filters over x[row][column][channel]. w[row][column][in][out]"""
        rows, cols, k, outs = len(x), len(x[0]), len(w), len(b)
        first = (max((-(-rows // step) - 1) * step + k - rows, 0)) // 2
        flat = [[w[i][j][c][o] for i in range(k) for j in range(k) for c in range(len(x[0][0]))] for o in range(outs)]
        empty, result = [0.0] * len(x[0][0]), []
        for r in range(0, rows, step):
            line = []
            for s in range(0, cols, step):
                patch = []
                for i in range(r - first, r - first + k):
                    for j in range(s - first, s - first + k):
                        patch += x[i][j] if 0 <= i < rows and 0 <= j < cols else empty
                values = [sum(map(float.__mul__, patch, f)) + q for f, q in zip(flat, b)]
                line.append([v if v > 0 or not relu else 0.0 for v in values])
            result.append(line)
        return result

    def __call__(self, picture, word):
        w, x = self.w, picture
        x = self.layer(x, w["c0"], w["b0"], 2, True)
        x = self.layer(x, w["c1"], w["b1"], 1, True)
        x = self.layer(x, w["c2"], w["b2"], 1, False)
        rows, cols, n = len(x), len(x[0]), len(x[0][0])
        # the word makes some filters stronger and others weaker. A word that is not in WORDS changes nothing: 14 zeros
        meaning = w["film"][WORDS.index(word)] if word in WORDS else [0.0] * n
        across, down = [], []
        for c in range(n):                                 # where does each filter see something?
            z = [[2 * x[r][s][c] * (1 + meaning[c]) for s in range(cols)] for r in range(rows)]
            top = max(map(max, z))
            z = [[exp(v - top) for v in line] for line in z]
            total = sum(map(sum, z))
            across.append(sum(v * (2 * s / (cols - 1) - 1) for line in z for s, v in enumerate(line)) / total)
            down.append(sum(sum(line) * (2 * r / (rows - 1) - 1) for r, line in enumerate(z)) / total)
        f = across + down
        h = [max(0.0, sum(a * b[i] for a, b in zip(f, w["h"])) + w["hb"][i]) for i in range(len(w["hb"]))]
        u, v = (sum(a * b[i] for a, b in zip(h, w["o"])) + w["ob"][i] for i in range(2))
        return 0.36 + 0.12 * u, 0.18 * v


class Fair:
    def __init__(self, panel, names, tests, trials, close):
        self.panel, self.close, self.presses, self.right = panel, close, [], {}
        for word, what in ((names, "NETWORKS needs at least one network"), (tests, "TESTS needs at least one test"),
                           (trials >= 1, "TRIALS must be 1 or more")):
            if not word:
                sys.exit(what + ".")
        for n in names:
            if n not in COLOURS:
                sys.exit(f'There is no network "{n}". Choose from A, B and C.')
        for t in tests:
            if t not in ALL_TESTS:
                sys.exit(f'There is no test "{t}". Choose from {", ".join(ALL_TESTS)}.')
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        weights = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "networks.json")))
        self.networks = {n: Network(weights[n]) for n in names}
        self.motors = [self.robot.getDevice(n) for n in ("shoulder", "elbow", "lift")]
        self.camera = self.robot.getDevice("eye")
        self.camera.enable(self.dt)
        get = self.robot.getFromDef
        self.nodes = {c: get(c.upper()).getField("translation") for c in ("red", "blue", "orange", "green")}
        lamp = get("LAMP")
        self.lamp = ((lamp.getField("intensity"), 1.4), (lamp.getField("ambientIntensity"), 0.5),
                     (get("SKY").getField("luminosity"), 0.6))
        self.eye, self.spot = get("EYE").getField("rotation"), get("SPOT").getField("translation")
        self.hand, self.score = [0.05, 0.42, 0.0], {}
        self.board = Board(self.robot.getDevice("board"), names)
        self.show_score()
        for _ in range(10):
            self.move([0.05, 0.42, 0.0])

    # ---- the arm
    def move(self, goal, speed=1.6):
        """Moves in a straight line with constant speed. The arm is much faster and more exact than a real one."""
        start = list(self.hand)
        n = max(1, int(sqrt(sum((a - b) ** 2 for a, b in zip(goal, start))) / (speed * self.dt / 1000) + 0.999))
        for i in range(1, n + 1):
            x, y, z = self.hand = [a + (b - a) * i / n for a, b in zip(start, goal)]
            c = max(-1.0, min(1.0, (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)))
            q2 = atan2(sqrt(1 - c * c), c)
            q1 = atan2(y, x) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))
            for motor, q in zip(self.motors, (q1, q2, z)):
                motor.setPosition(q)
            self.step()

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    # ---- one trial
    def standard_scene(self, number):
        self.spot.setSFVec3f(HIDDEN)
        return Scene(number)

    def show(self, scene):
        if scene.word not in scene.blocks:
            sys.exit(f"There is no {scene.word} block on the table. Use scene.put first.")
        self.move([0.05, 0.42, 0.0])
        for colour, node in self.nodes.items():
            node.setSFVec3f([*scene.blocks[colour], 0.022] if colour in scene.blocks else HIDDEN)
        for field, normal in self.lamp:
            field.setSFFloat(normal * scene.light)
        self.eye.setSFRotation([0, 0, 1, radians(scene.camera_turn)])
        for _ in range(3):
            self.step()
        raw = self.camera.getImage()                       # 32 x 24 pixels, that is all the networks see
        scene.picture = [[[raw[4 * (32 * r + s) + 2 - c] / 255 - 0.5 for c in range(3)] for s in range(32)]
                         for r in range(24)]
        self.board.scene(scene)

    def ask(self, network, scene):
        if scene.picture is None:
            self.show(scene)
        return self.networks[network](scene.picture, scene.word)

    def press(self, network, place, scene):
        """The arm shows the answer, inside its own range. The distance belongs to the answer, not to the arm."""
        x, y = min(0.52, max(0.20, place[0])), min(0.24, max(-0.24, place[1]))
        self.move([x, y, -0.10])
        self.move([x, y, -0.138])                           # the finger touches the top of a block
        goal = scene.blocks[scene.word]
        error = 1000 * hypot(place[0] - goal[0], place[1] - goal[1])
        self.spot.setSFVec3f([goal[0], goal[1], 0.0455])
        self.board.touch(network, place)
        self.presses.append((network, -100 * (place[1] - goal[1]), 100 * (place[0] - goal[0])))
        self.move([x, y, -0.10])
        return error

    def note(self, network, test, success):
        if test not in self.score:
            self.presses = self.presses[-1:]               # the target shows one test at a time
        s = self.score.setdefault(test, {}).setdefault(network, [0, 0])
        s[0] += bool(success)
        s[1] += 1
        self.right.setdefault(test, {}).setdefault(network, []).append(bool(success))
        self.board.table(self.score)
        self.panel.show(test=f"{test}, trial {s[1]}", **{n: 100 * k / m for n, (k, m) in self.score[test].items()})
        if network == list(self.networks)[-1]:
            self.show_score()

    def show_score(self):
        self.panel.draw(TARGET, target(self.presses, self.close, list(self.networks)))
        self.panel.draw(BARS, bars(self.score, list(self.networks)))

    def report(self):
        """Prints the table and returns it for the control panel."""
        names = list(self.networks)
        print("Success in percent, in brackets the range that fits the result (95%)")
        print(f"{'':12}" + "".join(f"{n:>16}" for n in names))
        for test, line in self.score.items():
            text = ""
            for n in names:
                k, m = line[n]
                low, high = interval(k, m)
                text += f"{f'{100 * k / m:.0f}  ({low:.0f}-{high:.0f})':>16}"
            print(f"{test:12}" + text)
        only = ""
        if len(names) > 1:                                 # all networks had the same scenes, so one can compare the first two scene by scene. A third network plays no part
            a, b = names[:2]
            for test, right in self.right.items():
                x, y = (sum(p and not q for p, q in zip(right[m], right[n])) for m, n in ((a, b), (b, a)))
                only = f"{a} right and {b} wrong: {x}, {b} right and {a} wrong: {y}"
                print(f"{test:12} {only}")
        print("End of the report.")
        self.move([0.05, 0.42, 0.0])
        lines, result = list(self.score.values()), {}
        for n in names:                                    # the mean of the tests of this run
            result[n] = sum(100 * line[n][0] / line[n][1] for line in lines) / len(lines)
        # the last column: the ranges of one test, or the numbers of several tests. \u00a0 keeps a name and its numbers together
        if len(lines) == 1:
            result["details"] = ", ".join("{}\u00a0{:.0f}–{:.0f}".format(n, *interval(*lines[0][n])) for n in names) + (f". {only}" if only else "")
        else:
            result["details"] = ", ".join(f"{test}\u00a0" + "/".join(f"{100 * line[n][0] / line[n][1]:.0f}" for n in names) for test, line in self.score.items())
        return result


def interval(k, m, z=1.96):
    """Wilson interval: which true success rates fit k successes in m trials? See lecture D2.9."""
    p, q = k / m, z * z / m
    middle, half = (p + q / 2) / (1 + q), z * sqrt(p * (1 - p) / m + q / m / 4) / (1 + q)
    return 100 * max(0.0, middle - half), 100 * min(1.0, middle + half)


# ---- two drawings for the control panel
def mark(n, x, y, size):
    """A is a circle, B a square, C a triangle."""
    if n == "A":
        return circle(x, y, size, ON_PANEL[n])
    if n == "B":
        return box(x, y, 1.8 * size, 1.8 * size, ON_PANEL[n])
    return line([(x - 1.1 * size, y - 0.8 * size), (x + 1.1 * size, y - 0.8 * size), (x, y + 1.2 * size), (x - 1.1 * size, y - 0.8 * size)], ON_PANEL[n], 2)


def legend(names, x, y, step, size):
    return [shape for i, n in enumerate(names) for shape in (mark(n, x + i * step, y, size), text(x + (i + 0.36) * step, y, n))]


def target(presses, close, names="ABC"):
    """Every answer of the present test, seen from the middle of the named block, in centimetres. Inside the circle: a success."""
    shapes = legend(names, -18.5, 12.6, 3, 0.35) + [box(0, 0, 4.4, 4.4), circle(0, 0, close / 10, "ok", filled=False)]
    far = sum(abs(x) > 19.5 or abs(y) > 13.5 for _, x, y in presses)
    if far:                                                # they are drawn at the edge
        shapes.append(text(9, -12.7, f"{far} answer{'s' if far > 1 else ''} at the edge: further away"))
    return shapes + [mark(n, max(-19.5, min(19.5, x)), max(-13.5, min(13.5, y)), 0.35) for n, x, y in presses]


def bars(score, names="ABC"):
    """A line for each test and network: the small box is the measured success, the line is the range of the true success rate."""
    shapes = legend(names, 108, 90, 15, 1.7) + [line([(v, 0), (v, 84)], width=1) for v in (0, 50, 100)]
    shapes += [text(v, -5, f"{v}%") for v in (0, 50, 100)]
    for i, test in enumerate(ALL_TESTS):
        y, done = 78 - 12 * i, score.get(test, {})
        shapes.append(text(-26, y, test))
        if len(done) == len(names):
            shapes.append(text(128, y, " / ".join(f"{100 * done[n][0] / done[n][1]:.0f}" for n in names)))
        for j, n in enumerate(names):
            if n in done:
                h, (low, high) = y + 3.2 - 3.2 * j, interval(*done[n])
                shapes += [line([(low, h), (high, h)], ON_PANEL[n], 2), box(100 * done[n][0] / done[n][1], h, 1.6, 2.6, ON_PANEL[n])]
    return shapes


class Board:
    """Left: the table from above, with the places that the networks touched. Right: the results."""

    def __init__(self, display, names):
        self.d, self.names = display, names
        display.setColor(0xF1F4F6)
        display.fillRectangle(0, 0, 760, 330)

    def text(self, t, x, y, size=14, colour=0x17212B):
        self.d.setFont("Arial", size, True)
        self.d.setColor(colour)
        self.d.drawText(t, x, y)

    @staticmethod
    def pixel(p):
        return int(165 - p[1] * 680), int(170 - (p[0] - 0.36) * 680)

    def scene(self, scene):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(0, 0, 340, 330)
        self.d.setColor(0xFFFFFF)
        self.d.fillRectangle(10, 60, 310, 222)
        self.text(f'"Press the {scene.word} block."', 56, 14, 18)
        self.text("circles: the answers of the networks", 12, 296, 14, 0x5F6E7B)
        for c, rgb in (("red", 0xDB2B1F), ("blue", 0x1F59CC), ("orange", 0xF28019), ("green", 0x268C47)):
            if c in scene.blocks:
                u, v = self.pixel(scene.blocks[c])
                self.d.setColor(rgb)
                self.d.fillRectangle(u - 15, v - 15, 30, 30)

    def touch(self, network, place):
        u, v = self.pixel(place)
        u, v = max(20, min(310, u)), max(70, min(272, v))
        self.d.setColor(0xFFFFFF)
        self.d.fillOval(u, v, 11, 11)
        self.d.setColor(COLOURS[network])
        for r in (11, 10, 9):
            self.d.drawOval(u, v, r, r)
        self.text(network, u - 5, v - 7, 14, COLOURS[network])

    def table(self, score):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(340, 0, 420, 330)
        for i, n in enumerate(self.names):
            self.text(n, 505 + 85 * i, 14, 20, COLOURS[n])
        for j, (test, line) in enumerate(score.items()):
            y = 52 + 36 * j
            self.text(test, 355, y, 16)
            for i, n in enumerate(self.names):
                if n in line:
                    k, m = line[n]
                    self.text(f"{100 * k / m:.0f}%", 495 + 85 * i, y, 16, 0x2E9E5B if k > 0.8 * m else 0xE4572E if k < 0.5 * m else 0x17212B)
