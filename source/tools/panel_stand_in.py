#!/usr/bin/env python3
"""Plays the exercises without Webots, for the quick tests of the control panel:  test_panels.py --quick

The page, panel.py and panel_setup.py of the exercise are the real ones, and so are the constants at the top of its programs.
Only the robot is invented: it shows curves and results that nobody has calculated. The files start.py and controller.py of the
kit (_panel/without_webots) take the place of Webots.

    with StandIn("B1_1_follow_the_path") as run: print(address(run)); print(run.values())

In the copy of the exercise this file is also the module that plays the robot: play(panel).
"""
import ast
import importlib.util
import json
import math
import os
import re
import shutil
import tempfile
import threading
import time
from pathlib import Path

EXERCISES = Path(__file__).resolve().parent.parent / "webots_exercises"
LOST = (40, 43)                                          # rows without a value: a gap in every curve
MORE = '''

# ------------------------------------------------ from here on: only for the tests (tools/panel_stand_in.py)
WORLD = os.path.join(os.environ["WEBOTS_INSTANCE_PATH"], "world.txt")


class Robot(Supervisor):                          # noqa: every robot of an exercise may be one
    def step(self, steps=1):
        return super().step(steps if ALONE else steps / 1000)

    def getWorldPath(self):
        with open(WORLD, encoding="utf-8") as f:
            return f.read()

    def worldLoad(self, path):
        with open(WORLD, "w", encoding="utf-8") as f:
            f.write(path)
        self.worldReload()


class Anything:
    def __init__(self, *_, **__):
        pass

    def __getattr__(self, name):
        return Anything()

    def __call__(self, *_, **__):
        return Anything()


Supervisor = Robot


def __getattr__(name):
    if name.startswith("__"):
        raise AttributeError(name)
    return Anything
'''


def constants(path):
    """{name: value} of the constants at the top of a program, in their order."""
    found = {}
    for part in ast.parse(Path(path).read_text(encoding="utf-8")).body:
        if isinstance(part, ast.Assign) and len(part.targets) == 1 and isinstance(part.targets[0], ast.Name):
            try:
                found[part.targets[0].id] = ast.literal_eval(part.value)
            except (ValueError, TypeError):
                pass
    return found


def other_programs(path):
    """The other files in  panel.use(globals(), "../flock/flock.py")"""
    for part in ast.walk(ast.parse(Path(path).read_text(encoding="utf-8"))):
        if isinstance(part, ast.Call) and isinstance(part.func, ast.Attribute) and part.func.attr == "use":
            return [a.value for a in part.args if isinstance(a, ast.Constant)], len(part.args) > sum(isinstance(a, ast.Constant) for a in part.args)
    return [], True


def controller_of(world):
    """The robot of this world that has the panel."""
    names = re.findall(r'(?m)^\s*controller\s+"([^"]+)"', world.read_text(encoding="utf-8"))
    folder = world.parent.parent / "controllers"
    return next((n for n in names if (folder / n / "panel_setup.py").exists()), None)


class StandIn:
    """Has the same functions as Run in run_exercise.py."""

    def __init__(self, exercise, world=None, folder=EXERCISES):
        self.folder = Path(tempfile.mkdtemp(prefix="stand_in_")).resolve()
        self.copy, kit = self.folder / exercise, Path(folder) / "_panel" / "without_webots"
        shutil.copytree(Path(folder) / exercise, self.copy, ignore=shutil.ignore_patterns("__pycache__", ".*.wbproj", ".DS_Store", "panel_results.json", "*.stl", "*.obj"))
        self.alone = not (self.copy / "worlds").is_dir()
        self.programs, self.endings = {}, {}             # controller: [its files with constants];  program: what follows after them
        for setup in sorted(self.copy.glob("controllers/*/panel_setup.py")):
            place = setup.parent
            program = place / f"{place.name}.py"
            others, own = other_programs(program)
            files = [program] + [(place / o).resolve() for o in others]
            self.programs[place.name] = files
            self.endings[program] = f'\nfrom panel_setup import panel\npanel.use({", ".join((["globals()"] if own else []) + [repr(o) for o in others])})\nfrom panel_stand_in import play\nplay(panel)\n'
            shutil.copy(kit / "controller.py", place / "controller.py")
            with open(place / "controller.py", "a", encoding="utf-8") as f:
                f.write(f"\nALONE = {self.alone}" + MORE)
            shutil.copy(__file__, place / "panel_stand_in.py")
        self.original = {f: constants(f) for files in self.programs.values() for f in files}
        self.write({})
        worlds = sorted((self.copy / "worlds").glob("*.wbt"))
        self.world = self.copy / "worlds" / world if world else next((w for w in worlds if controller_of(w)), None)
        assert self.alone or self.world and self.world.exists(), f"No world {world}"
        assert self.alone or controller_of(self.world), f"The world {self.world.name} has no robot with a panel"
        shutil.copy(kit / "start.py", self.copy / "start.py")
        self.log, self.server, self.program = [], None, None

    def write(self, values):
        """Writes the programs again: only their constants, some of them with other values."""
        for file, known in self.original.items():
            file.write_text("".join(f"{n} = {values.get(n, v)!r}\n" for n, v in known.items()) + self.endings.get(file, ""), encoding="utf-8")

    def __enter__(self):
        place = importlib.util.spec_from_file_location("start_of_" + self.copy.name, self.copy / "start.py")
        start = importlib.util.module_from_spec(place)
        place.loader.exec_module(start)
        if not self.alone:                               # the page as Webots gives it out
            start.page = lambda: Path(start.PAGE).read_bytes()
        start.print = lambda *words, **_: self.log.append(" ".join(map(str, words)))
        run = self

        class Program(start.Program):
            def tell(self, text, keep=False):
                if text.startswith("stdout:INFO: "):     # a new start: which robot has the panel in this world?
                    world = Path(self.world.read_text(encoding="utf-8"))
                    start.NAME = next(iter(run.programs)) if run.alone else controller_of(run.copy / "worlds" / world.name)
                    start.FOLDER = str(run.copy / "controllers" / start.NAME)
                    self.settings["WEBOTS_ROBOT_NAME"] = start.NAME.replace("_", " ")
                    text = f"stdout:INFO: {start.NAME}: Starting controller: python {start.NAME}.py"
                super().tell(text, keep)

        self.server = start.Server(("127.0.0.1", 0), start.Visitor)
        self.port = self.server.server_port
        program = self.program = start.Visitor.program = Program(self.port)
        program.world = Path(program.folder) / str(self.port) / "world.txt"
        program.world.write_text(str(self.world or self.copy.name), encoding="utf-8")
        program.settings["COURSE_PANEL_BROWSER"] = "off"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        threading.Thread(target=program.run, daemon=True).start()
        return self

    def __exit__(self, *_):
        if self.program:
            self.program.end()
        if self.server:
            self.server.shutdown()
            self.server.server_close()
        time.sleep(0.05)
        shutil.rmtree(self.folder, ignore_errors=True)

    def output(self, everything=False):
        return "\n".join(line.rstrip("\n") for line in self.log)

    def running(self):
        return not self.program.ended

    def wait(self, regex, seconds=90):
        end = time.time() + seconds
        while time.time() < end:
            m = re.search(regex, self.output())
            if m:
                return m
            time.sleep(0.05)
        return None

    def values(self):
        """What the program really got in its last start: {"start": ..., "values": {name: value}, "others": {name: another
        value}, "delivered": True or False, "buttons": [[{name: value}, ...], ...]}"""
        file = self.copy / "stand_in.json"
        data = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {"start": None, "values": {}, "others": {}, "delivered": False, "buttons": []}
        read = lambda d: {n: ast.literal_eval(v) for n, v in d.items()}
        return {**data, "values": read(data["values"]), "others": read(data["others"]), "buttons": [[read(b) for b in e] for e in data["buttons"]]}


# ---------------------------------------------------------------- the robot, in the copy of the exercise
def invent(v, k, n):
    """A value for a field or a column: a number, if it has a unit or digits, otherwise words."""
    if v["unit"] or v["digits"] is not None:
        return round(12.34567 * (1 + 0.2 * math.sin(n + k / 9)), 5)
    return ["yes", "no", "three of them", "stopped by hand"][n % 4]


def another(p, value):
    """A value that the program does not have, but could have."""
    if p.kind == "number":
        return p.low if value != p.low else p.high
    if p.kind == "numbers":
        return type(value)(another(q, v) for q, v in zip(p.parts, value))
    if p.kind == "switch":
        return not value
    if p.kind == "several":
        return [v for v in p.values if v not in value] or p.values[:1]
    return next(v for v in p.values if v != value)


def play(panel):
    """Writes down what the panel gave to the program, then shows invented values and an invented result."""
    from controller import Supervisor
    import panel as kit
    got = {n: panel.program[n][n] for n in panel.parameters}
    for file, program in zip(getattr(panel, "files", ()), panel.programs):
        if program is not vars(__import__("__main__")):      # the other robot takes its values from the same place
            other = dict(kit.constants_of(file))
            kit.follow(other)
            got.update({n: other[n] for n in got if n in other})
    buttons = [[{**{n: repr(v) for n, v in (r[1] if isinstance(r, tuple) else r).items()}} for r in e.runs] for e in panel.experiments]
    path = os.path.join(kit.EXERCISE, "stand_in.json")
    with open(path + ".new", "w", encoding="utf-8") as f:
        json.dump({"start": panel.start, "values": {n: repr(v) for n, v in got.items()}, "buttons": buttons,
                   "others": {n: repr(another(p, panel.defaults[n])) for n, p in panel.parameters.items()}, "delivered": bool(getattr(panel, "delivered", None))}, f)
    os.replace(path + ".new", path)

    robot, alone, rows = Supervisor(), panel.clock is not None if hasattr(panel, "clock") else False, 90
    robot.pace = 0.001
    robot.step(1)

    def show(k):
        now = {}
        for p in panel.plots:
            if p["kind"] == "plot":
                low, high = p["y"] or (0.0, 1.0)
                for i, name in enumerate(line["name"] for line in p["lines"]):
                    now[name] = low + (high - low) * (0.5 + 0.35 * math.sin(k / 14 + i))
            for i, t in enumerate(p.get("tracks", ())):
                (x0, x1), (y0, y1) = p["xr"], p["yr"]
                now[t["x"]] = (x0 + x1) / 2 + (x1 - x0) * (0.4 - 0.05 * i) * math.cos(k / 15 + i)
                now[t["y"]] = (y0 + y1) / 2 + (y1 - y0) * (0.4 - 0.05 * i) * math.sin(k / 15 + i)
        if LOST[0] <= k < LOST[1]:
            now = {n: None for n in now}
        for n, v in enumerate(panel.live):
            now.setdefault(v["name"], invent(v, k, n))
        panel.show(**now)

    for k in range(rows):
        show(k)
        robot.step(1 if alone else 100)
    show(rows)
    if not alone:
        robot.step(5)                                    # the last value comes early, and it has to be on the curve
        show(rows + 5)
    panel.result(**{v["name"]: invent(v, rows, n) for n, v in enumerate(panel.results)})
    robot.pace = 0.01
