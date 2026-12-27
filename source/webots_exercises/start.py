#!/usr/bin/env python3
"""All exercises of the course on one page.

    python3 start.py              checks this computer and opens the page in your browser     (Windows: py start.py)
    python3 start.py --check      only checks this computer
    python3 start.py B1_1         starts one exercise without the page

Python 3.8 or newer is enough, no package is needed. The page works only on this computer. Ctrl+C ends the program.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
LIST = json.loads((HERE / "_start" / "exercises.json").read_text(encoding="utf-8"))
VERSION = "R2027a"                            # the exercises were made and measured with this version of Webots
DOWNLOAD = "https://cyberbotics.com"


# ---------- the exercises

def exercises():
    """Every folder with a world, or with a start.py of its own, is an exercise."""
    found = []
    for folder in sorted(HERE.iterdir()):
        code = re.match(r"[A-E]\d(_[12](?=_))?", folder.name)
        worlds = sorted(p.name for p in (folder / "worlds").glob("*.wbt"))
        if not code or not (worlds or (folder / "start.py").exists()):
            continue
        world = LIST["first_world"].get(folder.name, worlds[0] if worlds else None)
        found.append({"name": folder.name, "code": code[0], "lecture": code[0].replace("_", ", part "), "title": title(folder), "world": world,
                      "text": LIST["about"].get(folder.name, ""), "runs": runs(folder),
                      "panel": bool(list(folder.glob("controllers/*/panel_setup.py")))})
    return found


def title(folder):
    try:
        first = (folder / "README.md").read_text(encoding="utf-8").lstrip().splitlines()[0]
    except (OSError, IndexError):
        return folder.name
    return re.sub(r"^#\s*([A-E]\d(, part \d)?:\s*)?", "", first)


def runs(folder):
    """How many runs has the control panel of this exercise stored?"""
    try:
        stored = json.loads((folder / "panel_results.json").read_text(encoding="utf-8"))
        return len(stored["runs"])
    except (OSError, ValueError, KeyError, TypeError):
        return 0


# ---------- this computer

def find_webots():
    """(program, version) of the Webots on this computer, or (None, None)"""
    home = os.environ.get("WEBOTS_HOME", "")
    if sys.platform == "darwin":
        places = [Path(p) for p in (home, "/Applications/Webots.app", os.path.expanduser("~/Applications/Webots.app")) if p]
        programs = [(p / "Contents/MacOS/webots", p / "Contents/Resources/version.txt") for p in places]
    elif os.name == "nt":
        places = [Path(p) for p in (home, r"C:\Program Files\Webots", os.path.expandvars(r"%LOCALAPPDATA%\Programs\Webots")) if p]
        programs = [(p / "msys64/mingw64/bin" / n, p / "resources/version.txt") for p in places for n in ("webotsw.exe", "webots.exe")]
    else:
        places = [Path(p) for p in (home, "/usr/local/webots", "/snap/webots/current/usr/share/webots") if p]
        programs = [(p / "webots", p / "resources/version.txt") for p in places]
        if shutil.which("webots"):
            real = Path(shutil.which("webots"))
            programs.append((real, real.resolve().parent / "resources/version.txt"))
    for program, version in programs:
        if program.exists():
            try:
                return program, version.read_text(encoding="utf-8").strip()
            except OSError:
                return program, "unknown"
    return None, None


def settings_for_webots():
    """Webots starts the programs of the robots with 'python3' (Windows: 'python'). It should find the Python that runs this page."""
    folder, name = os.path.dirname(sys.executable), "python" if os.name == "nt" else "python3"
    path = os.environ.get("PATH", "")
    if shutil.which(name, path=folder):
        path = folder + os.pathsep + path
    return dict(os.environ, PATH=path), shutil.which(name, path=path)


def check():
    """What the exercises need, and what to do if something is missing. state: ok, note or problem"""
    v = sys.version_info
    enough = v >= (3, 8)
    result = [{"state": "ok" if enough else "problem", "title": f"Python {v[0]}.{v[1]}.{v[2]}",
               "text": "All exercises need only Python itself, no other package." if enough else "The exercises need Python 3.8 or newer: https://www.python.org"}]
    program, version = find_webots()
    if not program:
        result.append({"state": "problem", "title": "Webots was not found", "text": f"Install Webots {VERSION} from {DOWNLOAD} (free), "
                       "then load this page again. If it is in a folder of its own, set the variable WEBOTS_HOME to this folder. "
                       "The exercises marked “only Python” already work."})
    elif version != VERSION:
        result.append({"state": "note", "title": f"Webots {version}", "text": f"The exercises were made and measured with {VERSION}. With another version some worlds may "
                       f"look different or not open. If something does not work, install {VERSION} from {DOWNLOAD}."})
    else:
        result.append({"state": "ok", "title": f"Webots {version}", "text": str(program)})
    if program and not settings_for_webots()[1]:
        name = "python" if os.name == "nt" else "python3"
        result.append({"state": "problem", "title": "Webots will not find Python", "text": f"Webots looks for a program with the name “{name}”. In Webots open Preferences, General, "
                       f"and write this into the field “Python command”: {sys.executable}"})
    return result


# ---------- starting

class Starter:
    """Starts exercises, and knows which one is open."""

    def __init__(self):
        self.process, self.name = None, None

    def open(self, name, again=False):
        """Returns {"state": "started" | "busy" | "problem", "text": ...}"""
        exercise = next((e for e in exercises() if e["name"] == name), None)
        if not exercise:
            return {"state": "problem", "text": "This exercise is not in the folder."}
        if self.process and self.process.poll() is None and not again:
            return {"state": "busy", "text": f"“{self.name}” is still open. Close it first, or open a second window."}
        settings, command, folder = settings_for_webots()[0], None, HERE / name
        if exercise["world"]:
            program = find_webots()[0]
            if not program:
                return {"state": "problem", "text": f"This exercise needs Webots. Install {VERSION} from {DOWNLOAD}, then load this page again."}
            command = [str(program), str(folder / "worlds" / exercise["world"])]
        else:
            command = [sys.executable, "start.py"]
        number, log = tempfile.mkstemp(prefix="exercise_", suffix=".txt")
        more = {"creationflags": 0x00000200} if os.name == "nt" else {"start_new_session": True}      # it stays open when this program ends
        try:
            self.process = subprocess.Popen(command, cwd=str(folder), env=settings, stdin=subprocess.DEVNULL, stdout=number, stderr=subprocess.STDOUT, **more)
        except OSError as e:
            return {"state": "problem", "text": f"It could not be started: {e}"}
        finally:
            os.close(number)
        self.name = exercise["title"]
        try:
            code = self.process.wait(3)
        except subprocess.TimeoutExpired:
            where = "Webots opens. The first start takes up to a minute." if exercise["world"] else "The program is running."
            then = " Then the control panel opens in a new tab of your browser." if exercise["panel"] else " If nothing moves, press play. “Read” tells you what to do."
            return {"state": "started", "text": where + then}
        words = " ".join(Path(log).read_text(encoding="utf-8", errors="replace").split()[-40:])
        hint = "Move the mouse away from the edge of the screen and try again: Webots R2027a can stop at the start if the mouse is there. " if exercise["world"] and code else ""
        return {"state": "problem", "text": f"It stopped directly after the start (code {code}). {hint}{words}"}


def show_folder(name):
    folder = str(HERE / name)
    if os.name == "nt":
        os.startfile(folder)                  # noqa: only on Windows
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", folder], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ---------- the page

class Visitor(BaseHTTPRequestHandler):
    starter, protocol_version = Starter(), "HTTP/1.1"

    def log_message(self, *_):
        pass

    def allowed(self):
        """Only pages from this program on this computer may ask for something."""
        here = {f"{h}:{self.server.server_port}" for h in ("localhost", "127.0.0.1")}
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in here and (origin is None or origin.replace("http://", "") in here)

    def do_GET(self):
        place = urlparse(self.path)
        if not self.allowed():
            return self.send_error(403)
        if place.path == "/":
            return self.give((HERE / "_start" / "page.html").read_bytes(), "text/html")
        if place.path == "/list":
            return self.give({"check": check(), "exercises": exercises(), "parts": LIST["parts"], "order": LIST["order"]})
        if place.path == "/readme":
            name = parse_qs(place.query).get("name", [""])[0]
            if any(e["name"] == name for e in exercises()):
                return self.give((HERE / name / "README.md").read_bytes(), "text/plain")
        self.send_error(404)

    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        data = self.rfile.read(size) if 0 < size < 10000 else b""
        # a page of another website cannot send this header without asking first, and it gets no answer
        if not self.allowed() or self.headers.get("X-Course") != "1":
            return self.send_error(403)
        try:
            wish = json.loads(data)
            name = str(wish["name"])
        except (ValueError, KeyError, TypeError):
            return self.send_error(400)
        if not any(e["name"] == name for e in exercises()):
            return self.send_error(404)
        if self.path == "/open":
            return self.give(self.starter.open(name, bool(wish.get("again"))))
        if self.path == "/folder":
            show_folder(name)
            return self.give({"state": "started", "text": ""})
        self.send_error(404)

    def give(self, data, kind="application/json"):
        if not isinstance(data, bytes):
            data = json.dumps(data).encode("utf-8")
        self.send_response(200)
        for key, value in (("Content-Type", kind + "; charset=utf-8"), ("Content-Length", str(len(data))), ("Cache-Control", "no-store")):
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)


def serve():
    for port in range(8380, 8410):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), Visitor)
            server.daemon_threads = True
            return server
        except OSError:
            continue                          # another program uses this number
    sys.exit("No free port between 8380 and 8409.")


def main(words):
    if any(w.startswith("-") and w not in ("--check", "--no-browser") for w in words):
        print(__doc__.strip())                    # --help, and everything that the program does not know
        sys.exit("--help" not in words and "-h" not in words)
    marks = {"ok": "ok     ", "note": "note   ", "problem": "PROBLEM"}
    for c in check():
        print(f"{marks[c['state']]}  {c['title']}. {c['text']}")
    if "--check" in words:
        sys.exit(any(c["state"] == "problem" for c in check()))
    if words and not words[0].startswith("-"):
        fits = [e for e in exercises() if e["name"].lower().startswith(words[0].lower())]
        if len(fits) != 1:
            sys.exit(f"“{words[0]}” fits {len(fits)} exercises: " + ", ".join(e["name"] for e in fits or exercises()))
        answer = Starter().open(fits[0]["name"])
        print(answer["text"])
        sys.exit(answer["state"] != "started")
    server = serve()
    address = f"http://127.0.0.1:{server.server_port}/"
    print(f"\nThe exercises: {address}\nThe page opens in your browser. If it does not, copy the address. Ctrl+C ends the program.", flush=True)
    if "--no-browser" not in words:
        threading.Timer(0.3, webbrowser.open, [address]).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nEnd. An exercise that is open stays open.")


if __name__ == "__main__":
    main(sys.argv[1:])
