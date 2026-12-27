#!/usr/bin/env python3
"""Runs a COPY of a Webots exercise and prints what its program prints. macOS, Linux and Windows. The original is not touched.

    python3 tools/run_exercise.py B1_1_follow_the_path --until "Distance from"
    python3 tools/run_exercise.py B1_1_follow_the_path --set LOOKAHEAD=0.10 --set SPEED=1.0 --until "Distance from"
    python3 tools/run_exercise.py E5_which_weed --world young_bed.wbt --until "Cost"
    python3 tools/run_exercise.py E4_one_small_wish --set 'MOTOR="strong"' --set tools.py:N=3 --until REGEX --seconds 60
    python3 tools/run_exercise.py A0_pencil_arm --until "The pencil stops"        (an exercise without Webots: its start.py)

--set     changes the line 'NAME = ...' in a program of the exercise (file.py:NAME=... if the name is there twice)
--world   file name of the world, if the exercise has several (default: the first one of the alphabet)
--until   regular expression; Webots is stopped as soon as it is found in the output. Exit code 1 if it never comes.
--mode    fast (default) or realtime
--show    show the window of Webots. Without it Webots runs hidden (macOS: "open -g -j", it never comes to the front;
          Linux without a screen: xvfb-run).

Webots is always stopped at the end, also after Ctrl+C, and only the own one. Only one runs at a time, the others
wait in a queue (more: COURSE_WEBOTS_AT_ONCE=2, but every Webots needs a processor core and more). On macOS the download cache is in work/webots_home. Webots still uses the preferences of the person at the
computer: its list of recent files shows the copies, and usage reports are only off if they are off there.
An exercise without the folder worlds needs no Webots, so it does not wait in the queue. No page is opened in the browser.
In a program:  with Run("B1_1_follow_the_path", {"SPEED": "1.0"}) as run: run.wait("Distance from", 60); print(run.output())
"""
import argparse
import ctypes
import math
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
EXERCISES = SOURCE / "webots_exercises"
SLOTS = tuple(range(47311, 47311 + int(os.environ.get("COURSE_WEBOTS_AT_ONCE", "1"))))   # whoever holds one of these local ports may run Webots
QUEUE = Path(tempfile.gettempdir()) / "webots_queue"     # one small file for everybody who waits, first come, first served
NOISE = re.compile(r"UNSUPPORTED \(log once\)|^\s*$|locale|requests \(|XIO|sound engine|minimal requirements")


def find_exercise(name):
    path = Path(name)
    for p in (path, EXERCISES / name):
        if p.is_dir() and ((p / "worlds").is_dir() or (p / "controllers").is_dir() and (p / "start.py").exists()):
            return p.resolve()
    if path.suffix == ".wbt" and path.exists():
        return path.resolve().parent.parent
    sys.exit(f"No exercise '{name}'")


def set_constant(folder, name, value):
    """Changes the line 'NAME = ...' in one program and keeps the comment behind it."""
    file, _, name = name.rpartition(":")
    pattern = re.compile(rf"(?m)^{re.escape(name)}(\s*)=(\s*)[^#\n]*?(\s*(?:#.*)?)$")
    hits = []
    for p in sorted((folder / "controllers").glob("*/*.py")):
        if (not file or p.name == file) and p.name not in ("panel.py", "panel_setup.py"):
            text = p.read_text(encoding="utf-8")
            if pattern.search(text):
                hits.append((p, text))
    if len(hits) != 1:
        sys.exit(f"{name}: found in {len(hits)} programs {[h[0].name for h in hits]}")
    p, text = hits[0]
    new, n = pattern.subn(lambda m: f"{name}{m[1]}={m[2]}{value}{m[3]}", text)
    if n != 1:
        sys.exit(f"{name}: {n} lines in {p.name}")
    p.write_text(new, encoding="utf-8")


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def webots_program():
    home = os.environ.get("WEBOTS_HOME", "")
    if sys.platform == "darwin":
        places = [home, "/Applications/Webots.app", os.path.expanduser("~/Applications/Webots.app")]
    elif os.name == "nt":
        places = [os.path.join(h, "msys64", "mingw64", "bin", "webots.exe") for h in
                  (home, r"C:\Program Files\Webots", os.path.expandvars(r"%LOCALAPPDATA%\Programs\Webots"))]
    else:
        places = [os.path.join(home, "webots") if home else "", "/usr/local/webots/webots", shutil.which("webots") or "", "/snap/bin/webots"]
    for p in places:
        if p and os.path.exists(p):
            return p
    sys.exit("Webots was not found. Set WEBOTS_HOME.")


def on_a_screen(x, y, screens):
    """Does the mouse lie on one of the screens (left, top, width, height)? Rounded first, as Webots does it: at the very
    edge, x = 1727.98 on a screen of 1728 points becomes 1728, and this is outside."""
    x, y = math.floor(x + 0.5), math.floor(y + 0.5)
    return any(left <= x < left + w and top <= y < top + h for left, top, w, h in screens)


def mouse_on_a_screen():
    """macOS: reads the mouse and the screens. It never moves the mouse."""
    class Point(ctypes.Structure):
        _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double)]

    class Rect(ctypes.Structure):
        _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double), ("w", ctypes.c_double), ("h", ctypes.c_double)]

    cg = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
    cf = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
    cg.CGEventCreate.restype, cg.CGEventCreate.argtypes = ctypes.c_void_p, [ctypes.c_void_p]
    cg.CGEventGetLocation.restype, cg.CGEventGetLocation.argtypes = Point, [ctypes.c_void_p]
    cg.CGDisplayBounds.restype, cg.CGDisplayBounds.argtypes = Rect, [ctypes.c_uint32]
    cf.CFRelease.argtypes = [ctypes.c_void_p]
    number, ids = ctypes.c_uint32(0), (ctypes.c_uint32 * 16)()
    cg.CGGetActiveDisplayList(16, ids, ctypes.byref(number))
    screens = [cg.CGDisplayBounds(ids[k]) for k in range(number.value)]
    event = cg.CGEventCreate(None)
    mouse = cg.CGEventGetLocation(event)
    cf.CFRelease(event)
    return on_a_screen(mouse.x, mouse.y, [(s.x, s.y, s.w, s.h) for s in screens])


def opens_maximised():
    """macOS: does Webots remember that its window was maximised? (The setting changes when somebody closes Webots.)"""
    r = subprocess.run(["defaults", "read", "com.cyberbotics.Webots-R2027a", "MainWindow.maximized"], capture_output=True, text=True)
    return r.stdout.strip() == "1"


def safe_to_start():
    """Webots R2027a crashes at the start if its window opens maximised while the mouse is at the very edge of the screen:
    WbGuiApplication::setup() asks for the screen under the mouse, finds none, and uses the answer without a check."""
    if sys.platform != "darwin":
        return True
    try:
        return not opens_maximised() or mouse_on_a_screen()
    except (OSError, AttributeError):
        return True


def wait_until_safe(seconds=300):
    end = time.time() + seconds
    while not safe_to_start():
        if time.time() > end:
            sys.exit("Webots was not started: the mouse is at the edge of the screen, and Webots would crash. Move the mouse to the "
                     "middle. To get rid of this: defaults write com.cyberbotics.Webots-R2027a MainWindow.maximized -bool false")
        time.sleep(0.5)


def first_in_queue(ticket, now):
    """Is nobody waiting longer than this ticket? A ticket that was not touched for 20 seconds belongs to a program that was stopped."""
    for other in sorted(ticket.parent.iterdir()):
        if other.name >= ticket.name:
            return True
        try:
            if now - other.stat().st_mtime < 20:
                return False
            other.unlink()
        except OSError:                              # it has just got its place
            pass
    return True


class Run:
    """One run of Webots with a copy of an exercise. Use it with 'with', then it is always stopped.
    prepare   a function that gets the folder of the copy and may change it before the start
    options   more options for Webots, for example ["--no-rendering"]
    alone     True for an exercise without Webots: start.py of the exercise is started instead"""

    last_words = ""                              # the end of the output of the last run, for error messages

    def __init__(self, exercise, values=None, world=None, mode="fast", show=False, prepare=None, options=()):
        self.original, self.show, self.mode, self.process, self.slot = find_exercise(exercise), show, mode, None, None
        self.options, self.alone = list(options), not (self.original / "worlds").is_dir()
        self.folder = Path(tempfile.mkdtemp(prefix="exercise_")).resolve()
        self.copy = self.folder / self.original.name
        for attempt in range(5):
            try:
                shutil.copytree(self.original, self.copy, dirs_exist_ok=attempt > 0,
                                ignore=shutil.ignore_patterns("__pycache__", ".*.wbproj", ".DS_Store", "panel_results.json"))
                break
            except InterruptedError:                       # macOS now and then breaks off the opening of a folder (seen in Dec 2026)
                if attempt == 4:
                    raise
                time.sleep(0.2)
        for name, value in (values or {}).items():
            set_constant(self.copy, name, value)
        if prepare:
            prepare(self.copy)
        self.log = self.folder / "output.txt"
        self.port, self.starts = free_port(), 0
        if self.alone:
            if world:
                sys.exit(f"{self.original.name} needs no Webots and has no worlds")
            self.world = None
            return
        worlds = sorted((self.copy / "worlds").glob("*.wbt"))
        self.world = self.copy / "worlds" / (world or (Path(exercise).name if str(exercise).endswith(".wbt") else worlds[0].name))
        if not self.world.exists():
            sys.exit(f"No world {self.world.name}. There are: {', '.join(w.name for w in worlds)}")

    def __enter__(self):
        try:
            if not self.alone:
                self._wait_for_slot()
            self.start()
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_):
        Run.last_words = "\n".join(self.output().splitlines()[-12:]) + ("" if self.running() else f"\n({'The program' if self.alone else 'Webots'} was not running any more)")
        self.stop()
        if self.slot:
            self.slot.close()
        shutil.rmtree(self.folder, ignore_errors=True)
        if os.name != "nt":                      # what a killed Webots leaves behind
            shutil.rmtree(f"/tmp/webots/{os.environ.get('USER', '')}/{self.port}", ignore_errors=True)

    def _wait_for_slot(self):
        QUEUE.mkdir(exist_ok=True)
        ticket = QUEUE / f"{time.time_ns():020d}_{os.getpid()}"
        try:
            while True:
                ticket.touch()
                for p in SLOTS if first_in_queue(ticket, time.time()) else ():
                    s = socket.socket()
                    try:
                        s.bind(("127.0.0.1", p))
                        self.slot = s
                        return
                    except OSError:
                        s.close()
                time.sleep(0.5)
        finally:
            ticket.unlink(missing_ok=True)

    def start(self):
        if not self.alone:
            wait_until_safe()
        self.starts += 1
        self._launch()

    def _launch_alone(self):
        """start.py of an exercise without Webots. Its temporary files go into the folder of this run."""
        place = self.folder / "tmp"
        place.mkdir(exist_ok=True)
        more = {"COURSE_PANEL_BROWSER": "off", "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8", "TMPDIR": str(place), "TEMP": str(place), "TMP": str(place)}
        with open(self.log, "w") as log:
            self.process = subprocess.Popen([sys.executable, "start.py"], cwd=self.copy, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                            env={**os.environ, **more}, **({} if os.name == "nt" else {"start_new_session": True}))

    def _launch(self):
        if self.alone:
            return self._launch_alone()
        program, more = webots_program(), {"COURSE_PANEL_BROWSER": "off"}         # no page in the author's browser
        options = ["--batch", f"--mode={self.mode}", "--stdout", "--stderr", f"--port={self.port}", *self.options]
        self.log.write_text("")
        if sys.platform == "darwin":
            home = SOURCE.parent / "work" / "webots_home"                         # own download cache, NOT own preferences
            home.mkdir(parents=True, exist_ok=True)
            more.update(CFFIXED_USER_HOME=str(home))
            command = ["open", "-n"] + ([] if self.show else ["-g", "-j"]) + ["--stdout", str(self.log), "--stderr", str(self.log)]
            for k, v in more.items():
                command += ["--env", f"{k}={v}"]
            subprocess.run(command + ["-a", program, "--args", *options, str(self.world)], check=True)
            for _ in range(100):                                                  # never --minimize on macOS
                if self._mac_processes():
                    return
                time.sleep(0.1)
            sys.exit("Webots did not start")
        command = [program, *options] + ([] if self.show else ["--minimize"]) + [str(self.world)]
        if os.name != "nt" and not os.environ.get("DISPLAY") and shutil.which("xvfb-run"):
            command = ["xvfb-run", "-a", "-s", "-screen 0 1600x1000x24"] + command
        self.process = subprocess.Popen(command, stdout=open(self.log, "w"), stderr=subprocess.STDOUT, env={**os.environ, **more},
                                        **({} if os.name == "nt" else {"start_new_session": True}))

    def _mac_processes(self):
        """'open' starts Webots as a process of its own. It is found by the path of its world, which nobody else has."""
        lines = subprocess.run(["ps", "-axww", "-o", "pid=,command="], capture_output=True, text=True).stdout.splitlines()
        return [int(l.split(None, 1)[0]) for l in lines if str(self.world) in l and "/Contents/MacOS/webots" in l]

    def running(self):
        return bool(self._mac_processes()) if sys.platform == "darwin" and not self.alone else self.process is not None and self.process.poll() is None

    def stop(self):
        if sys.platform == "darwin" and not self.alone:
            # SIGKILL at once: with SIGTERM Webots crashes if it is still loading a world, and macOS shows a crash message.
            # Nothing is lost, it is a copy. The robot programs are children of Webots and have to be stopped too.
            mine = self._mac_processes()
            lines = subprocess.run(["ps", "-axo", "pid=,ppid="], capture_output=True, text=True).stdout.splitlines()
            children = [int(p) for p, parent in (l.split() for l in lines) if int(parent) in mine]
            for p in mine + children:
                try:
                    os.kill(p, signal.SIGKILL)
                except OSError:
                    pass
            for _ in range(40):
                if not self._mac_processes():
                    return
                time.sleep(0.1)
        elif self.process is not None and self.process.poll() is None:
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(self.process.pid), "/T", "/F"], capture_output=True)
            else:
                for s in (signal.SIGTERM, signal.SIGKILL):
                    try:
                        os.killpg(self.process.pid, s)
                        self.process.wait(4)
                        return
                    except (ProcessLookupError, subprocess.TimeoutExpired):
                        pass

    def output(self, everything=False):
        text = self.log.read_text(encoding="utf-8", errors="replace")
        return text if everything else "\n".join(l for l in text.splitlines() if not NOISE.search(l))

    def wait(self, regex, seconds=90):
        """Waits until the output contains the regular expression. Returns the match, or None after this many seconds.
        If Webots is gone before it has said a word, it crashed: it gets one more chance, then everything stops. A series
        of runs must not go on and put one crash message after the other on the screen."""
        end = time.time() + seconds
        while True:
            m = re.search(regex, self.output(True))
            gone = not self.running()
            if gone and not self.alone and not self.output().strip():    # gone without a word: a crash at the start
                if self.starts > 1:
                    sys.exit("Webots crashed twice at the start. No more runs. The reason is in ~/Library/Logs/DiagnosticReports")
                time.sleep(10)
                self.start()
                end = time.time() + seconds
            elif m or gone or time.time() > end:
                time.sleep(0.2)
                return m or re.search(regex, self.output(True))
            time.sleep(0.1)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("exercise")
    a.add_argument("--set", action="append", default=[], metavar="NAME=value")
    a.add_argument("--until", metavar="REGEX")
    a.add_argument("--seconds", type=float, default=90, help="stop after this real time (default 90)")
    a.add_argument("--world")
    a.add_argument("--mode", choices=("fast", "realtime"), default="fast")
    a.add_argument("--show", action="store_true")
    z = a.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    values = dict(s.split("=", 1) for s in z.set)
    with Run(z.exercise, values, z.world, z.mode, z.show) as run:
        found = run.wait(z.until or r"(?!)", z.seconds)
        print(run.output())
    if z.until and not found:
        print(f"'{z.until}' did not appear within {z.seconds:.0f} s", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
