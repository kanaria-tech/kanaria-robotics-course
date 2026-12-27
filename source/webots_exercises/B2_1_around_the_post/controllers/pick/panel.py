"""The control panel of the exercise: a page in the browser that talks to the program.

You do not need to change this file. What the panel shows is described in panel_setup.py.
The constants at the top of the program stay the starting values. The panel can only replace them by values
that were checked here, and only until Webots is closed. Without an open page the program runs as usual.

(For the course team: the master copy is source/webots_exercises/_panel/panel.py. Change it there.)
"""
import ast
import atexit
import json
import os
import sys
import tempfile
import threading
import time
import traceback
import webbrowser
from math import isfinite
from urllib.parse import quote

from controller import Robot, Supervisor

VERSION = 2                                   # the page has the same number
HERE = os.path.dirname(os.path.realpath(__file__))
EXERCISE = os.path.dirname(os.path.dirname(HERE))
MOST_ROWS = 1500                              # points of a curve that are kept; then the ones that nobody misses are dropped
MOST_RUNS = 200                               # lines of the results table that are kept
PAUSE, REAL_TIME, FAST = 0, 1, 2
# If there are too many points: how far may a track move (part of the size of its map), and a curve (part of its height), before
# the next point is needed? The first line that brings the number of points down is used. None: only the time counts.
COARSE = [(0.005, 0.04), (0.005, 0.08), (0.005, 0.16), (0.005, 0.32), (0.005, None), (0.01, None), (0.02, None), (0.04, None),
          (0.08, None), (0.16, None), (None, None)]


# ---------------------------------------------------------------- what a student can change
class Number:
    """A slider with a number field. A whole step (1, 5) gives whole numbers.
    off="no watchdog": the value may also be None, and this is the text of its tick box.
    live=True: changes at once, while the robot runs (the program must read the constant in its loop)."""
    kind = "number"

    def __init__(self, name, label, low, high, step=None, unit="", help="", off="", live=False):
        self.name, self.label, self.low, self.high = name, label, low, high
        self.step = step or (high - low) / 100
        self.unit, self.help, self.off, self.live = unit, help, off, live
        self.whole = self.counts = isinstance(self.step, int) and isinstance(low, int)

    def encode(self, value):
        """From Python to the page."""
        return value

    def decode(self, value):
        """From the page to Python. Raises ValueError if the value is not allowed."""
        if value is None and self.off:
            return None
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValueError(f"{self.name} must be a number")
        if not self.low - 1e-9 <= value <= self.high + 1e-9:
            raise ValueError(f"{self.name} must be between {self.low} and {self.high}")
        if self.whole:
            if value != int(value):
                raise ValueError(f"{self.name} must be a whole number")
            return int(value)
        if self.counts and value == int(value):          # the program has 2.5, but a button still means 4 and not 4.0
            return int(value)
        return round(float(value), 10)

    def adapt(self, value):
        """The student may write any value into the program: widen the slider if necessary."""
        if value is not None:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{self.name} in the program must be a number, but it is {value!r}")
            self.low, self.high = min(self.low, value), max(self.high, value)
            self.whole = self.whole and value == int(value)

    def text(self, value):
        """How the value is written in tables."""
        return value

    def words(self, value):
        """How the value is written in a sentence: always with the digits of the step, 0.10 and not 0.1."""
        if value is None:
            return self.off
        return f"{value:.{max(len(f'{x:.10g}'.partition('.')[2]) for x in (self.step, value))}f}"


class Numbers:
    """A fixed list of numbers, for example a point: parts=[("Shoulder", -180, 180, 1), ("Elbow", -180, 180, 1)]"""
    kind = "numbers"

    def __init__(self, name, label, parts, unit="", help="", live=False):
        self.name, self.label, self.unit, self.help, self.live = name, label, unit, help, live
        self.parts = [Number(name, p[0], p[1], p[2], p[3] if len(p) > 3 else None, unit) for p in parts]
        self.type = tuple

    def encode(self, value):
        return list(value)

    def decode(self, value):
        if not isinstance(value, list) or len(value) != len(self.parts):
            raise ValueError(f"{self.name} must have {len(self.parts)} numbers")
        return self.type(p.decode(v) for p, v in zip(self.parts, value))

    def adapt(self, value):
        if not isinstance(value, (list, tuple)) or len(value) != len(self.parts):
            raise ValueError(f"{self.name} in the program must have {len(self.parts)} numbers, but it is {value!r}")
        self.type = type(value)
        for p, v in zip(self.parts, value):
            p.adapt(v)

    def text(self, value):
        return "(" + ", ".join(f"{v:g}" for v in value) + ")"


class Switch:
    """Yes or no."""
    kind = "switch"

    def __init__(self, name, label, help="", live=False):
        self.name, self.label, self.help, self.live = name, label, help, live

    def encode(self, value):
        return bool(value)

    def decode(self, value):
        if not isinstance(value, bool):
            raise ValueError(f"{self.name} must be yes or no")
        return value

    def adapt(self, value):
        pass

    def text(self, value):
        return bool(value)


class Choice:
    """One of several values. options=["mean", "median"], or with texts: options={"mean": "Average", 160: "large"}.
    An option can be any Python value. The page never sends the value itself, only its place in the list."""
    kind = "choice"

    def __init__(self, name, label, options, help="", live=False):
        self.name, self.label, self.help, self.live = name, label, help, live
        self.values = list(options)
        self.labels = [str(t) for t in options.values()] if isinstance(options, dict) else [
            "none" if v in ("", None) else str(v) for v in self.values]

    def encode(self, value):
        for i, v in enumerate(self.values):
            if v == value and isinstance(v, bool) == isinstance(value, bool):
                return i
        raise ValueError(f"{value!r} is not one of the options of {self.name}")

    def decode(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value < len(self.values):
            raise ValueError(f"{self.name}: this option does not exist")
        return self.values[value]

    def adapt(self, value):
        if value not in self.values:
            self.values.append(value)
            self.labels.append(f"{value} (from the program)")

    def text(self, value):
        return self.labels[self.encode(value)]


class Several(Choice):
    """Any number of the options, as a list in the order of the options: LISTEN_TO = [0, 1, 3]"""
    kind = "several"

    def encode(self, value):
        return [Choice.encode(self, v) for v in value]

    def decode(self, value):
        if not isinstance(value, list):
            raise ValueError(f"{self.name} must be a list")
        for i in value:
            Choice.decode(self, i)
        return [v for i, v in enumerate(self.values) if i in value]

    def adapt(self, value):
        if not isinstance(value, (list, tuple)):
            raise ValueError(f"{self.name} in the program must be a list, but it is {value!r}")
        for v in value:
            Choice.adapt(self, v)

    def text(self, value):
        return ", ".join(self.labels[Choice.encode(self, v)] for v in value) or "none"


# ---------------------------------------------------------------- what the panel shows
class Experiment:
    """One experiment of the README.
    question  the "Predict first" question
    runs      the values that it sets: {"KP": 40}, or several runs: [{"KP": 40}, {"KP": 100}], or with a text for the
              button: [("Twice as stiff", {"KP": 40})]. All others are as delivered (Panel(delivered=...)), also if the
              student has changed them in the program. {}: all as delivered. {"world": "second.wbt"} opens another world.
    answers   predictions to choose from; the student can always write an own one
    look      what to look at while it runs
    after     shown when the experiment has a result: something to think about, not the solution
    task      for experiments in which the student changes the code"""

    def __init__(self, title, question="", runs=None, answers=(), look="", after="", task=""):
        self.title, self.question, self.answers = title, question, list(answers)
        self.runs = [{}] if runs is None else list(runs) if isinstance(runs, (list, tuple)) else [runs]
        self.look, self.after, self.task = look, after, task


def Value(name, label, unit="", digits=None, plus=False):
    """A live value or a column of the results table. The value can be a number, a text, yes/no or None.
    plus=True: positive numbers get a plus sign, for changes and for things that lie on one of two sides."""
    return {"name": name, "label": label, "unit": unit, "digits": digits, "plus": plus}


def Line(name, label="", colour=""):
    """One curve. colour: "sense", "think", "act", "power", "ok" or "grey"."""
    return {"name": name, "label": label, "colour": colour}


def Plot(title, lines, unit="", y=None, marks=()):
    """Curves over the simulated time. lines: names of values given to panel.show(), or Line(...).
    y=(low, high) fixes the axis. marks=[(0.5, "limit"), ("STOP_AT", "STOP_AT")]: horizontal lines, at a number
    or at the present value of a parameter."""
    lines = [Line(n) if isinstance(n, str) else n for n in lines]
    return {"kind": "plot", "title": title, "lines": lines, "unit": unit, "y": y, "marks": [list(m) for m in marks]}


def Track(x, y, label, colour="act"):
    """The way of something on a map. x and y: names of values given to panel.show()."""
    return {"x": x, "y": y, "label": label, "colour": colour}


def Map(title, x, y, tracks=(), drawing=(), unit="m", bar=True):
    """A view from above. x=(low, high), y=(low, high). drawing: line(...), box(...), circle(...), text(...)
    bar: the scale bar in the corner. A number gives its length in units, False leaves it out."""
    return {"kind": "map", "title": title, "xr": list(x), "yr": list(y), "tracks": list(tracks),
            "drawing": list(drawing), "unit": unit, "bar": bar}


def Diagram(title, x, y, across, up, tracks=(), drawing=()):
    """A map of two values that are not places, for example braking over height. It has axes with numbers, and both axes have
    a scale of their own. across, up: what the axes show, with the unit: "Height of the load in m".
    The radius of a circle and the width of a box are measured along the axis across."""
    return {"kind": "map", "title": title, "xr": list(x), "yr": list(y), "tracks": list(tracks),
            "drawing": list(drawing), "unit": "", "bar": False, "axes": [across, up]}


def Clock(word, axis, point="", first=0, last=None):
    """For programs in which one step is not a time in seconds.  Clock("week", "weeks of work", last=40)
    word   in front of the number at the top: "week 12"        axis   the words below the curves
    point  the word for one point of a curve, if it is not the same        first, last   the first and the last number that is shown"""
    return {"word": word, "axis": axis, "point": point or word, "first": first, "last": last}


def line(points, colour="grey", width=2):
    return {"shape": "line", "points": [[round(x, 3), round(y, 3)] for x, y in points], "colour": colour, "width": width}


def box(x, y, width, height, colour="grey", angle=0):
    """x, y: the middle. angle in degrees."""
    return {"shape": "box", "x": x, "y": y, "w": width, "h": height, "colour": colour, "angle": angle}


def circle(x, y, radius, colour="grey", filled=True):
    return {"shape": "circle", "x": x, "y": y, "r": radius, "colour": colour, "filled": filled}


def text(x, y, words, colour="ink"):
    return {"shape": "text", "x": x, "y": y, "text": words, "colour": colour}


def _gap(row, old):
    """Does a curve begin or end between these two rows? (None: no value)"""
    return any((v is None) != (w is None) for v, w in zip(row, old))


def _moved(row, old, limits):
    """Has a value moved farther than its limit?"""
    return any(limit is not None and isinstance(v, (int, float)) and isinstance(w, (int, float)) and abs(v - w) > limit
               for v, w, limit in zip(row, old, limits))


def _thin(rows, every, limits):
    """Fewer rows, but the same shape: a new row if a value has moved, at both ends of a gap or a jump, and after this many seconds."""
    kept = rows[:1]
    for before, row in zip(rows, rows[1:]):
        last = kept[-1]
        if row[0] - last[0] >= every - 1e-6 or _gap(row, last) or _moved(row, last, limits):
            if before is not last and (_gap(row, before) or _moved(row, before, limits)):
                kept.append(before)
            kept.append(row)
    return kept if kept[-1:] == rows[-1:] else kept + rows[-1:]


# ---------------------------------------------------------------- files
def _read(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _write(path, data):
    """Never leaves half a file behind."""
    try:
        new = f"{path}.{os.getpid()}.new"
        with open(new, "w", encoding="utf-8") as f:
            json.dump(data, f)
        os.replace(new, path)
        return True
    except OSError:
        return False


def _instance():
    return os.environ.get("WEBOTS_INSTANCE_PATH", "")


class _Session:
    """What the panel remembers until Webots is closed: the values from the page, the experiment, the prediction."""

    def __init__(self):
        folder = _instance()
        self.path = os.path.join(folder if os.path.isdir(folder) else tempfile.gettempdir(), "course_panel.json")
        self.data = _read(self.path).get(EXERCISE, {})
        # A Webots that was killed leaves its folder behind. Its process number tells the two apart.
        # (On Windows Python may start through a helper program, so there the folder has to be enough.)
        same = os.name == "nt" or self.data.get("parent") == os.getppid() or time.time() - self.data.get("asked", 0) < 30
        if not same:
            self.data = {}
        self.data["parent"] = os.getppid()

    def save(self):
        everything = _read(self.path)
        everything[EXERCISE] = self.data
        return _write(self.path, everything)


def constants_of(path):
    """The constants at the top of another program, read without running it."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read(), path)
    found = {}
    for part in tree.body:
        if isinstance(part, ast.Assign) and len(part.targets) == 1 and isinstance(part.targets[0], ast.Name):
            try:
                found[part.targets[0].id] = ast.literal_eval(part.value)
            except (ValueError, TypeError):
                pass
    return found


def follow(program):
    """For worlds with several controllers: takes the values that the panel of another robot has stored.
    program = globals() of the program that calls this. Parameters with live=True also change while the robot runs."""
    session, original, from_page = _Session(), {n: v for n, v in program.items() if n.isupper()}, set()
    last, step = [0.0, None], Robot.step

    def take(values, all_of_them):
        for name, v in values.items():
            if name in original and v["program"] in (None, repr(original[name])) and (all_of_them or v.get("live")):
                program[name] = ast.literal_eval(v["python"])
                from_page.add(name)
        for name in from_page - set(values):
            program[name] = original[name]

    def step_and_look(robot, time_step=None):
        if time.time() - last[0] > 0.1:
            last[0] = time.time()
            try:
                changed = os.stat(session.path).st_mtime_ns
            except OSError:
                changed = None
            if changed != last[1]:
                last[1] = changed
                take(_read(session.path).get(EXERCISE, {}).get("values", {}), False)
        return step(robot, time_step)

    take(session.data.get("values", {}), True)
    Robot.step = step_and_look


def _clean(v):
    """JSON knows no infinity, and the page needs no 17 digits."""
    if isinstance(v, bool) or v is None or isinstance(v, (int, str)):
        return v
    try:
        v = float(v)
    except (TypeError, ValueError):
        return str(v)
    return float(f"{v:.6g}") if isfinite(v) else None


# ---------------------------------------------------------------- the panel
class Panel:
    """title, text   what the exercise is about, two or three short sentences
    parameters    Number, Switch, Choice, Several, Numbers. The names are the constants of the program
    experiments   Experiment(...), in the order of the README
    live          Value(...): shown while the robot runs, filled by panel.show(name=...)
    plots         one or two of Plot(...) and Map(...)
    results       Value(...): the columns of the results table, filled by panel.result(name=...)
    restart       "reset" is the reset button of Webots, "reload" loads the world again (slower, but complete)
    delivered     {"KP": 20.0, ...}: all constants as they stand in the delivered program. A button of an experiment uses
                  them for everything that it does not name. Without it, it takes the values that the program has now
    clock         Clock(...), if the time of the program is not measured in seconds
    busy          for exercises without Webots: a sentence for the page when the program is silent for some seconds"""

    def __init__(self, lecture, title, text="", parameters=(), experiments=(), live=(), plots=(), results=(),
                 restart="reset", delivered=None, clock=None, busy=""):
        self.lecture, self.title, self.text = lecture, title, text
        self.parameters = {p.name: p for p in parameters}
        self.experiments, self.live, self.plots, self.results = list(experiments), list(live), list(plots), list(results)
        self.restart, self.delivered, self.clock, self.busy = restart, dict(delivered or {}), clock, busy
        self.programs, self.program = [], {}             # program[name]: the dictionary that has this constant
        self.defaults, self.values, self.dropped = {}, {}, []
        self.robot, self.step_time, self.start, self.time = None, None, f"{time.time():.3f}", 0.0
        self.state, self.error, self.closing, self.broken, self.fresh = "running", None, False, False, False
        self.now, self.rows, self.sent, self.waiting = {}, [], 0, None
        self.every = self.shortest = 0.02                # seconds between two points of a curve that stands still, and at least
        self.next_row, self.coarse, self.limits = 0.0, 0, None
        self.columns = ["time"]
        for p in self.plots:
            for n in [n["name"] for n in p.get("lines", ())] + [t[k] for t in p.get("tracks", ()) for k in "xy"]:
                if n not in self.columns:
                    self.columns.append(n)
        self.last_tick, self.played, self.end, self.deaf = 0.0, False, None, False

    def __getitem__(self, name):
        """panel["SPEED"]: the value that is used in this run."""
        return self.values[name]

    # ------------------------------------------------ calls from the program
    def use(self, *programs):
        """Call this right after the constants:  panel.use(globals())
        If there are constants in another controller of the world too:  panel.use(globals(), "../flock/flock.py")"""
        self.session, self.described = _Session(), []
        self.results_file = os.path.join(EXERCISE, "panel_results.json")
        self.runs = _read(self.results_file).get("runs", [])
        self._open_page()
        self.session.save()
        self._listen_in_step()
        sys.excepthook = self._crash
        atexit.register(self._stay)

        self.programs = [constants_of(os.path.join(HERE, p)) if isinstance(p, str) else p for p in programs]
        self.files = [os.path.join(HERE, p if isinstance(p, str) else p.get("__file__", "")) for p in programs]
        if self.delivered and set(self.delivered) != set(self.parameters):
            raise NameError("panel_setup.py: 'delivered' must have the same names as the parameters. Not the same: "
                            + ", ".join(sorted(set(self.delivered) ^ set(self.parameters))))
        stored = self.session.data.get("values", {})
        for name, p in self.parameters.items():
            program = self.program[name] = next((q for q in self.programs if name in q), None)
            if program is None:
                raise NameError(f"panel_setup.py has a parameter {name}, but the program has no constant with this name")
            value = self.defaults[name] = program[name]
            if name in self.delivered:
                p.adapt(self.delivered[name])            # also a value that the program does not have any more
            p.adapt(value)
            if name in stored:
                if stored[name]["program"] in (None, repr(value)):
                    stored[name]["program"] = repr(value)
                    value = self._decode(name, stored[name]["page"])
                else:                                    # the student has changed the program since then: that wins
                    self.dropped.append(name)
                    del stored[name]
            program[name] = self.values[name] = value
        if self.dropped or not self._is_experiment():
            self.session.data.update(experiment=None, prediction="")
        self.session.save()
        self.described = [self._describe(e) for e in self.experiments]

    def show(self, **values):
        """Live values, as often as you like:  panel.show(distance=0.42, speed=v)"""
        for n in values:
            if n not in self.now and n not in self.columns and n not in [v["name"] for v in self.live]:
                self.live.append(Value(n, n))            # a new name simply gets its own field
                self.last_tick = -1
        self.now.update(values)
        self.fresh = True

    def result(self, more=False, **values):
        """The result of this run becomes a line of the table. more=True: the run goes on after it."""
        if self.closing or self.broken:
            return
        for n in values:
            if n not in [v["name"] for v in self.results]:
                self.results.append(Value(n, n))
        self._sample(last=True)
        few = self._fewer(self.rows, min(600, max(200, 4000 // len(self.columns))))[0]
        data = self.session.data
        run = {"id": 1 + max([r["id"] for r in self.runs], default=0), "when": time.strftime("%Y-%m-%d %H:%M"),
               "world": self._world(), "experiment": data.get("experiment"), "prediction": data.get("prediction", ""),
               "values": {n: _clean(p.text(self.values[n])) for n, p in self.parameters.items()},
               "changed": [n for n in self.values if self.values[n] != self.delivered.get(n, self.defaults[n])],
               "own": self.values != self.defaults, "played": self.played,
               "results": {n: _clean(v) for n, v in values.items()}, "curves": [self.columns, few]}
        self.runs = (self.runs + [run])[-MOST_RUNS:]
        self._save_runs()
        if not more:
            self.state, self.end = "finished", self.time
            if self.session.data.get("fast"):
                self._mode(REAL_TIME)                    # a waiting robot does not need the whole computer
        self._send_all()

    def draw(self, title, drawing):
        """Replaces the drawing of a Map while the program runs."""
        for p in self.plots:
            if p["title"] == title:
                p["drawing"] = list(drawing)
                self.last_tick = -1

    # ------------------------------------------------ from here on: inside
    def _describe(self, e):
        runs = []
        for run in e.runs:
            label, values = run if isinstance(run, tuple) else ("", run)
            coded, words = {}, []
            for name, value in values.items():
                if name == "world":
                    words.append(value)
                    continue
                if name not in self.parameters:
                    raise NameError(f"Experiment '{e.title}' sets {name}, but this is not a parameter of the panel")
                p = self.parameters[name]
                coded[name] = p.encode(value)
                p.decode(coded[name])                    # an experiment outside of the limits is a mistake: say so now
                words.append(f"{name} = {p.words(value) if p.kind == 'number' else self._word(p.text(value))}")
            as_it_is = "The values in the program" if not self.delivered or self.delivered == self.defaults else "The values as delivered"
            runs.append({"label": label or ", ".join(words) or as_it_is, "set": coded, "world": values.get("world")})
        return {"title": e.title, "question": e.question, "answers": e.answers, "runs": runs,
                "look": e.look, "after": e.after, "task": e.task}

    def _is_experiment(self):
        """Are the values of this run still the ones of the experiment? The student may have changed the program since then."""
        place = self.session.data.get("experiment")
        if place is None or not self.delivered:
            return True
        if place[0] >= len(self.experiments) or place[1] >= len(self.experiments[place[0]].runs):
            return False                                 # another world of the exercise, with a panel of its own
        run = self.experiments[place[0]].runs[place[1]]
        code = {n: p.encode for n, p in self.parameters.items()}
        return all(code[n](self.values[n]) == code[n](self._decode(n, code[n](v)))
                   for n, v in {**self.delivered, **(run[1] if isinstance(run, tuple) else run)}.items() if n != "world")

    @staticmethod
    def _word(v):
        return "yes" if v is True else "no" if v is False else str(v)

    def _open_page(self):
        port = [part for part in _instance().replace("\\", "/").split("/") if part.isdigit()] or ["1234"]
        name = os.environ.get("WEBOTS_ROBOT_NAME", "")
        url = f"http://localhost:{port[-1]}/robot_windows/course_panel/course_panel.html?name={quote(name)}"
        if self.session.data.get("opened"):
            return
        self.session.data["opened"] = True
        print(f"Control panel: {url}", flush=True)
        if os.environ.get("COURSE_PANEL_BROWSER", "").lower() not in ("off", "no", "0"):
            threading.Thread(target=webbrowser.open, args=(url,), daemon=True).start()

    def _listen_in_step(self):
        """robot.step() stays what it was. In addition the panel sends and receives its messages there."""
        original, panel = Robot.step, self

        def step(robot, time_step=None):
            panel._safely(panel._before_step, robot)
            answer = original(robot, time_step)
            panel.step_time = time_step
            if answer == -1:
                panel.closing = True
            else:
                panel._safely(panel._after_step)
            return answer
        Robot.step = step

    def _safely(self, function, *arguments):
        """A mistake in the panel must never stop the exercise."""
        if self.broken or self.closing:
            return
        try:
            function(*arguments)
        except Exception:                                # noqa
            self.broken = True
            print("The control panel has stopped working. The exercise goes on without it.", file=sys.stderr)
            traceback.print_exc()

    def _before_step(self, robot):
        if self.robot is None:
            self.robot = robot
            self.can_restart = bool(robot.getSupervisor())
            self._check_window()
            self.every = self.shortest = max(self.every, robot.getBasicTimeStep() / 1000)
            if self.session.data.get("fast"):
                self._mode(FAST)
            self._send_all()
        self._sample()
        # Webots keeps every message and sends all of them to a new page. So a waiting robot speaks only once per second.
        if time.time() - self.last_tick > (0.12 if self.state == "running" else 1.0):
            if self.last_tick < 0:
                self._send_all()
            self._tick()

    def _check_window(self):
        """Without this field Webots gives the messages of the page to its own robot window, and they never arrive here."""
        field = Supervisor.getSelf(self.robot).getField("window") if self.can_restart else None
        if self.can_restart and (field is None or field.getSFString() != "course_panel"):
            self.deaf = True
            print('The control panel can show this robot, but it cannot change anything: in the world file the robot needs '
                  'the line  window "course_panel"', file=sys.stderr)

    def _after_step(self):
        self.time = self.robot.getTime()
        message = self.robot.wwiReceiveText()
        while message is not None:
            try:
                message = json.loads(message)
            except ValueError:
                message = {}
            if isinstance(message, dict):
                self._answer(message)
                self.last_tick = min(self.last_tick, 0.0)
            message = self.robot.wwiReceiveText()

    def _sample(self, last=False):
        """A new row for the curves. last: the run is over, so its last value must be there, even if it is early for a new row."""
        if self.state == "running" and len(self.columns) > 1:
            if self.fresh:
                before, self.waiting = self.waiting, [round(self.time, 3)] + [_clean(self.now.get(n)) for n in self.columns[1:]]
                old, take = self.rows[-1] if self.rows else None, self.time >= self.next_row - 1e-6
                if old and not take:                     # early, but the shape needs it
                    gap = _gap(self.waiting, old)
                    take = gap or self.limits and self.time >= old[0] + self.shortest - 1e-6 and _moved(self.waiting, old, self.limits)
                    if take and before and (gap or _moved(self.waiting, before, self.limits)):
                        self.rows.append(before)         # the end of a curve in front of a gap, or of a jump
                if take or last:
                    self._take()
            elif last and self.waiting:
                self._take()
        self.fresh = False

    def _take(self):
        if self.rows and self.rows[-1][0] >= self.waiting[0]:
            self.rows.pop()
            self.sent = min(self.sent, len(self.rows))
        self.rows.append(self.waiting)
        self.waiting, self.next_row = None, self.time + self.every
        if len(self.rows) > MOST_ROWS:
            self.every = max(self.every, 2 * (self.rows[-1][0] - self.rows[0][0]) / MOST_ROWS)
            self.rows, self.coarse, self.limits = self._fewer(self.rows, MOST_ROWS * 2 // 3, self.every, self.coarse)
            self.sent = 0

    def _fewer(self, rows, most, every=0.0, coarse=0):
        """Not more than so many rows. The curves keep their shape as well as possible: a small circle stays a closed circle."""
        if len(rows) <= most:
            return rows, coarse, self.limits
        every = every or 1.2 * (rows[-1][0] - rows[0][0]) / most
        for k in range(coarse, len(COARSE)):
            limits = self._limits(rows, *COARSE[k])
            kept = _thin(rows, every, limits)
            if len(kept) <= most:
                return kept, k, limits
        return rows[::len(rows) // most + 1] + rows[-1:], coarse, limits      # nothing but gaps

    def _limits(self, rows, track, curve):
        """For each column: how far may the value move before the next point is needed?"""
        found = {}
        for p in self.plots:
            if p["kind"] == "map" and track:
                across, up = p["xr"][1] - p["xr"][0], p["yr"][1] - p["yr"][0]
                sizes = (across, up) if p.get("axes") else (max(across, up),) * 2
                for t in p["tracks"]:
                    for name, size in zip((t["x"], t["y"]), sizes):
                        found[name] = min(found.get(name, size), track * size)
            elif p["kind"] == "plot" and curve:
                for n in p["lines"]:
                    i = self.columns.index(n["name"])
                    values = p["y"] or [r[i] for r in rows if isinstance(r[i], (int, float))] or [0]
                    size = max(values) - min(values)
                    found[n["name"]] = min(found.get(n["name"], size), curve * size)
        return [found.get(n) for n in self.columns]

    def _tick(self):
        self.last_tick, mode = time.time(), self._mode()
        fast = mode == FAST if self.state == "running" else self.session.data.get("fast", mode == FAST)
        self._send({"t": "tick", "time": round(self.time if self.end is None else self.end, 3), "deaf": self.deaf, "state": self.state, "from": self.sent,
                    "rows": self.rows[self.sent:], "now": {n: _clean(v) for n, v in self.now.items()},
                    "fast": fast, "mode": mode})
        self.sent = len(self.rows)

    def _send(self, message):
        if self.robot is not None:
            self.robot.wwiSendText(json.dumps(message))      # plain ASCII: Webots counts letters, not bytes

    def _send_all(self):
        """Everything a page needs that has just been opened."""
        parameters = []
        for name, p in self.parameters.items():
            if name not in self.values:                  # the program has stopped before this one was read
                continue
            d = {"kind": p.kind, "name": name, "label": p.label, "help": p.help, "live": p.live,
                 "program": p.encode(self.defaults[name]), "value": p.encode(self.values[name]),
                 "delivered": p.encode(self.delivered.get(name, self.defaults[name]))}
            if p.kind == "number":
                d.update(low=p.low, high=p.high, step=p.step, unit=p.unit, off=p.off, whole=p.whole)
            elif p.kind == "numbers":
                d.update(unit=p.unit, parts=[{"label": q.label, "low": q.low, "high": q.high, "step": q.step,
                                              "whole": q.whole} for q in p.parts])
            elif p.kind != "switch":
                d.update(options=p.labels)
            parameters.append(d)
        data = self.session.data
        self._send({"t": "setup", "version": VERSION, "start": self.start, "lecture": self.lecture, "title": self.title,
                    "text": self.text, "controller": os.path.basename(HERE), "parameters": parameters, "experiments": self.described, "live": self.live,
                    "plots": [self._with_marks(p) for p in self.plots], "results": self.results, "columns": self.columns, "state": self.state,
                    "error": self.error, "time": round(self.time if self.end is None else self.end, 3), "world": self._world(),
                    "runs": [{k: v for k, v in r.items() if k != "curves"} for r in self.runs],
                    "experiment": data.get("experiment"), "prediction": data.get("prediction", ""),
                    "can_restart": self.can_restart, "dropped": self.dropped, "clock": self.clock, "busy": self.busy})
        self.sent = 0
        self._tick()

    def _with_marks(self, p):
        marks = [[self.values.get(m[0]) if isinstance(m[0], str) else m[0], m[1]] for m in p.get("marks", ())]
        return {**p, "marks": [m for m in marks if m[0] is not None]}

    def _answer(self, m):
        """A message from the page. Nothing of it is used before it was checked."""
        kind = m.get("t")
        if kind == "hello":
            self._send_all()
        elif kind == "run":
            self._run(m)
        elif kind == "live":
            p = self.parameters.get(m.get("name"))
            if p is not None and p.live:
                try:
                    value = self._decode(p.name, m.get("value"))
                    self._store({p.name: value}, only_these=False)
                    self.program[p.name][p.name] = self.values[p.name] = value
                    self.session.save()
                    self.played = self.played or self.state == "running"
                    self._send({"t": "value", "name": p.name, "value": m.get("value")})
                except ValueError as problem:
                    self._note(str(problem))
        elif kind == "fast":
            self.session.data["fast"] = m.get("on") is True
            self.session.save()
            if self.state == "running":
                self._mode(FAST if m.get("on") is True else REAL_TIME)
        elif kind == "curves":
            for r in self.runs:
                if r["id"] == m.get("id"):
                    self._send({"t": "curves", "id": r["id"], "columns": r["curves"][0], "rows": r["curves"][1]})
        elif kind == "clear":
            self.runs = [] if m.get("id") is None else [r for r in self.runs if r["id"] != m.get("id")]
            self._save_runs()
            self._send_all()

    def _decode(self, name, coded):
        """From the page to Python. The values of the program and the delivered ones come back exactly as they were written."""
        p = self.parameters[name]
        for known in (self.defaults, self.delivered):
            if name in known and coded == p.encode(known[name]):
                return known[name]
        return p.decode(coded)

    def _store(self, values, only_these=True, button=False):
        """button=True: exactly these values, also if a constant was changed in the file and saved after the start of this run."""
        stored, files = {} if only_these else self.session.data.setdefault("values", {}), {}
        for name, value in values.items():
            program = repr(self.defaults[name])
            if button:
                file = next(f for f, q in zip(self.files, self.programs) if q is self.program[name])
                if file not in files:
                    files[file] = constants_of(file) if os.path.isfile(file) else {}
                program = repr(files[file][name]) if name in files[file] else None       # None: not a plain number or word
            stored.pop(name, None)
            if repr(value) != program:
                stored[name] = {"page": self.parameters[name].encode(value), "python": repr(value),
                                "program": program, "live": self.parameters[name].live}
        self.session.data["values"] = stored

    def _run(self, m):
        values, wanted, world = {}, m.get("values"), None
        try:
            if not isinstance(wanted, dict):
                raise ValueError("The page has sent no values")
            for name, value in wanted.items():
                if name not in self.parameters:
                    raise ValueError(f"There is no parameter {str(name)[:40]}")
                values[name] = self._decode(name, value)
            place = m.get("experiment")                  # [number of the experiment, number of the run] or None
            if place is not None:
                i, j = place
                if type(i) is not int or type(j) is not int or i < 0 or j < 0:
                    raise ValueError("This experiment does not exist")
                world = self.described[i]["runs"][j]["world"]
        except (ValueError, TypeError, IndexError) as problem:
            self._note(f"Not started. {problem}")
            return
        mistake = self._spelling()
        if mistake:
            self.error = mistake
            self._send({"t": "error", "error": mistake, "alive": True})
            return
        self._store(values, button=place is not None and bool(self.delivered))
        self.session.data.update(experiment=place, prediction=str(m.get("prediction") or "")[:200], asked=time.time())
        self.session.save()
        if not self.can_restart:
            self._note("Your values are stored. Now press the reset button in Webots (Simulation > Reset).")
            return
        self._send({"t": "restarting"})
        if world and world != self._world():
            Supervisor.worldLoad(self.robot, os.path.join(EXERCISE, "worlds", os.path.basename(world)))
        elif self.restart == "reload":
            Supervisor.worldReload(self.robot)
        else:
            Supervisor.simulationReset(self.robot)
            me, others = Supervisor.getSelf(self.robot), Supervisor.getRoot(self.robot).getField("children")
            for i in range(others.getCount()):
                node = others.getMFNode(i)
                if node.getTypeName() and node.getType() == node.ROBOT and node.getId() != me.getId():
                    if node.getField("controller").getSFString() not in ("<none>", "void", "<extern>"):
                        node.restartController()
            me.restartController()

    def _spelling(self):
        """Can Python read all programs of the exercise? Asked before a restart, because a program that Python
        cannot read could not answer the page any more."""
        for folder, _, names in os.walk(os.path.join(EXERCISE, "controllers")):
            for n in sorted(names):
                if n.endswith(".py"):
                    path = os.path.join(folder, n)
                    try:
                        with open(path, "rb") as f:
                            compile(f.read(), path, "exec")
                    except (SyntaxError, ValueError) as problem:
                        return self._explain(problem)
                    except OSError:
                        pass
        return None

    @staticmethod
    def _explain(problem):
        """Where the mistake is, for the page."""
        where = code = ""
        if isinstance(problem, SyntaxError) and problem.filename:
            where, code = f"{os.path.basename(problem.filename)}, line {problem.lineno}", (problem.text or "").strip()
        else:                                            # the last line that belongs to the exercise
            for frame in traceback.extract_tb(problem.__traceback__):
                path = os.path.realpath(frame.filename)
                if path.startswith(EXERCISE) and path != os.path.join(HERE, "panel.py"):
                    where, code = f"{os.path.basename(path)}, line {frame.lineno}", (frame.line or "").strip()
        message = problem.msg if isinstance(problem, SyntaxError) else str(problem)
        return {"where": where, "code": code, "what": f"{type(problem).__name__}: {message}"}

    def _crash(self, kind, problem, trace):
        """The program has stopped with an error: say so on the page, and stay there for the next run."""
        sys.__excepthook__(kind, problem, trace)
        if self.closing or self.broken or not issubclass(kind, Exception):
            return
        self._safely(self._sample, True)
        self.state, self.error = "error", self._explain(problem.with_traceback(trace))
        if self.robot is not None:
            self._safely(self._send_all)

    def _stay(self):
        """After the end of the program: keep listening, so that the page can start the next run."""
        if self.closing or self.broken:
            return
        robot = self.robot or Robot.created or Robot()
        if self.state == "running":
            self._safely(self._sample, True)
            self.state = "finished"
        while robot.step(self.step_time or int(robot.getBasicTimeStep())) != -1:
            if self.broken:
                return

    def _mode(self, new=None):
        if not self.can_restart:
            return None
        if new is not None:
            Supervisor.simulation_mode.fset(self.robot, new)
        return Supervisor.simulation_mode.fget(self.robot)

    def _world(self):
        return os.path.basename(self.robot.getWorldPath()) if self.robot is not None else ""

    def _note(self, words):
        self._send({"t": "note", "text": words})

    def _save_runs(self):
        if not _write(self.results_file, {"runs": self.runs}):
            self.results_file = os.path.join(tempfile.gettempdir(), "course_panel_results.json")
            _write(self.results_file, {"runs": self.runs})
