"""The arm on the paper: moves it, measures from outside, and sends the picture to the page. You do not need to change this file."""
import json
import time
from math import cos, hypot, radians, sin
from random import Random

FRAMES = 14                                   # pictures for one turn of a joint


def checked(function):
    """The function of the student, with a clear message if it does not give back two numbers."""
    def walk(*values):
        answer = function(*values)
        if not isinstance(answer, (tuple, list)) or len(answer) != 2 or not all(isinstance(v, (int, float)) for v in answer):
            raise TypeError(f"The function in my_pencil.py must give back two numbers, x and y, but it gives back {answer!r}. Its last line must be: return x, y")
        return answer
    return walk


class Paper:
    def __init__(self, robot, panel, walk):
        self.robot, self.panel, self.walk = robot, panel, walk
        for name, most in (("READINGS", 1_000_000), ("TRIES", 2_000)):
            if not isinstance(panel[name], int) or not 1 <= panel[name] <= most:
                raise ValueError(f"{name} must be a whole number between 1 and {most:,}, but it is {panel[name]!r}")
        self.links, self.axes = panel["LINKS"], panel["AXES"]
        self.target = self.expected = self.said = self.right = None
        self.dots, self.trail, self.rounds, self.now, self.last, self.note = [], [], -1, (0.0, 0.0), 0.0, ""
        self.random = Random(12)              # the same random numbers in every run, so that results can be compared
        robot.step(1 if panel["SEARCH"] else 0)            # at rest: both links straight along the red axis. The clock counts rounds
        self.send()

    # ------------------------------------------------ calls from the program
    def aim(self, target, close):
        """The target is given along the coloured axes. Gives back the same place, measured along axes that are not turned."""
        c, s = cos(radians(self.axes)), sin(radians(self.axes))
        self.target, self.close = (target[0] * c - target[1] * s, target[0] * s + target[1] * c), close
        ignored = [name for name, used in (("MISTAKE", any(self.panel["MISTAKE"])), ("TREMBLE", self.panel["TREMBLE"]),
                                           ("READINGS", self.panel["READINGS"] > 1), ("TRIES", self.panel["TRIES"] > 1)) if used]
        if ignored:
            self.note = f" The loop calculates with exact joints. It does not use {' and '.join(ignored)}."
        return self.target

    def says(self, x, y):
        self.expected = (x, y)

    def go(self, q1, q2, tremble, readings):
        """First the shoulder turns, then the elbow. The error of a joint is the mean of the errors of some readings."""
        error = [sum(self.random.gauss(0, tremble) for _ in range(readings)) / readings if tremble else 0.0 for _ in "12"]
        q1, q2 = q1 + error[0], q2 + error[1]
        if not self.dots:
            for i in range(1, 2 * FRAMES + 1):
                self.step(q1 * min(1, i / FRAMES), q2 * max(0, i / FRAMES - 1), 0.05)
        self.dots.append(self.walk(q1, q2, *self.links))
        self.step(q1, q2, 0.02 if tremble else 0.05)

    def show(self, q1, q2, said):
        """One round of the search. said: the gap that the loop has calculated. The real one is measured here."""
        if self.trail:                        # time for a look at the round before
            self.robot.pace = 0.35 if self.rounds < 12 else 0.05
            self.robot.step(1)
        self.rounds, self.now, self.said = self.rounds + 1, (q1, q2), said
        place = self.walk(q1, q2, *self.links)
        self.trail.append(place)
        x, y = self.seen(*place)
        self.panel.show(x=x, y=y, gap=self.beside(place), said=said)
        self.send()

    def compare(self, function):
        """Six checks: four postures of this arm, and two of an arm with other links."""
        print("Your function, in centimetres:")
        checks = [(q, self.links) for q in ((0, 0), (0, 90), (90, -90), (37, 53))] + [((90, -90), (12, 9)), ((37, 53), (12, 9))]
        self.right = 0
        for (q1, q2), (l1, l2) in checks:
            x, y = function(q1, q2, l1, l2)
            a, b = self.walk(q1, q2, l1, l2)
            good = hypot(a - x, b - y) < 0.01
            self.right += good
            print(f"  links {l1} and {l2}, shoulder {q1:2.0f}, elbow {q2:3.0f}: it says ({x + 0.0:.1f}, {y + 0.0:.1f}), "
                  + ("right" if good else f"but the pencil is at ({a:.1f}, {b:.1f})"))
        self.right = f"{self.right} of {len(checks)}"
        print(f"{self.right} checks are right.")

    def report(self):
        """The result in words, and as a line of the table."""
        places = self.trail[-1:] if self.target else self.dots
        middle = [sum(p[i] for p in places) / len(places) for i in (0, 1)]
        u, v = (round(w, 9) + 0.0 for w in self.seen(*middle))        # never "-0.0"
        angles = f"{self.now[0]:.1f}°, {self.now[1]:.1f}°".replace("-", "−")
        found = {"x": u, "y": v}
        beside = self.beside(middle)
        if self.target:
            arrived = self.said < self.close
            found.update(gap=10 * beside, rounds=self.rounds, stopped="arrived" if arrived else "round limit", angles=angles)
            words = f"The loop stops after {self.rounds} round{'' if self.rounds == 1 else 's'}, " + (f"because its gap is smaller than {10 * self.close:g} mm." if arrived else "because this is the limit. It has not arrived.")
            if abs(self.said - beside) < 1e-6:
                words += f" The pencil is {10 * beside:.2f} mm from the target."
            else:
                found["stopped"] += ", in the calculation" if arrived else ""
                words += f" Your function calculates a gap of {10 * self.said:.2f} mm, but the pencil is {10 * beside:.2f} mm from the target. So the function is not right yet."
            if self.right:
                found["said"] = 10 * self.said
            words += f" Shoulder {self.now[0]:.1f} degrees, elbow {self.now[1]:.1f} degrees."
        elif len(places) > 1:
            spread = (sum((p[0] - middle[0]) ** 2 + (p[1] - middle[1]) ** 2 for p in places) / len(places)) ** 0.5
            found.update(beside=10 * beside, spread=10 * spread)
            words = (f"{len(places)} stops, one dot for each. Their mean is x = {u:.1f} cm, y = {v:.1f} cm, {10 * beside:.2f} mm from the expected point. "
                     f"Their spread, the usual distance from the mean, is {10 * spread:.2f} mm.")
        else:
            found.update(beside=10 * beside, angles=angles)
            words = f"The pencil stops at x = {u:.1f} cm, y = {v:.1f} cm."
            if beside > 1e-6:
                words += f" {'Your function' if self.right else 'The program'} expected it at another point, {10 * beside:.2f} mm away."
        if self.right:
            found["checks"] = self.right
        print(words + self.note)
        self.send(words + self.note)
        return found

    # ------------------------------------------------ inside
    def seen(self, x, y):
        """The same point, measured along the axes of the paper."""
        c, s = cos(radians(self.axes)), sin(radians(self.axes))
        return x * c + y * s, y * c - x * s

    def beside(self, place):
        """The distance of a place from the target, or from the point that the program expects. In centimetres."""
        goal = self.target or self.expected
        return hypot(goal[0] - place[0], goal[1] - place[1])

    def step(self, q1, q2, pace):
        self.now = q1, q2
        x, y = self.seen(*self.walk(q1, q2, *self.links))
        self.panel.show(x=x, y=y)
        self.robot.pace = pace
        self.robot.step(0)                    # a picture, not a round of the loop
        self.send()

    def send(self, words=""):
        """At most fifteen pictures per second. words: the run is over, and this is its result."""
        def short(point):
            return point and [round(v, 3) for v in point]
        message = {"t": "paper", "links": self.links, "angles": [round(v, 3) for v in self.now], "axes": self.axes, "done": bool(words),
                   "words": words.replace("-", "−"), "target": short(self.target), "expected": short(self.expected),
                   "dots": [short(p) for p in self.dots] if len(self.dots) > 1 else [], "trail": [short(p) for p in self.trail]}
        self.robot.keep = json.dumps(message)             # a page that is opened later gets this one
        if words or time.time() - self.last > 0.06:
            self.last = time.time()
            self.robot.wwiSendText(self.robot.keep)
