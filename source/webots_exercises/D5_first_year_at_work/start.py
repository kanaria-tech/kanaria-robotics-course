#!/usr/bin/env python3
"""Starts this exercise and opens its control panel in your browser.

    python3 start.py            (Windows: py start.py)
    python3 start.py --once     without a page: one run with the values in the program, then the result

Python 3.8 or newer is enough, no package is needed. The page works only on this computer. Ctrl+C ends the program.

(For the course team: the master copy is source/webots_exercises/_panel/without_webots/start.py. Change it there.)
"""
import base64
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.realpath(__file__))
NAME = next(n for n in sorted(os.listdir(os.path.join(HERE, "controllers"))) if os.path.exists(os.path.join(HERE, "controllers", n, n + ".py")))
FOLDER = os.path.join(HERE, "controllers", NAME)                       # the program of the exercise is NAME.py in this folder
PAGE = os.path.join(HERE, "plugins", "robot_windows", "course_panel", "course_panel.html")
CARDS = sorted(n for n in os.listdir(HERE) if n.endswith(".js"))       # what this exercise adds to the page of all exercises
PORTS = range(8415 + 10 * (sum(NAME.encode()) % 7), 8495)              # so that two exercises that are open do not take turns with one address
MARK = "\x1e"


def page():
    """The page of all exercises. It has to know that there is no Webots here, and it gets the cards of this exercise."""
    with open(PAGE, encoding="utf-8") as f:
        text = f.read()
    alone = json.dumps({"start": "py start.py" if os.name == "nt" else "python3 start.py"})
    text = text.replace("<script>", f"<script>window.COURSE_ALONE = {alone};</script>\n<script>", 1)
    return text.replace("</body>", "".join(f'<script src="/{n}"></script>\n' for n in CARDS) + "</body>").encode("utf-8")


class Program:
    """The program runs as a process of its own, so that a mistake in it cannot stop the page."""

    def __init__(self, port):
        self.folder = tempfile.mkdtemp(prefix="course_panel_")
        os.mkdir(os.path.join(self.folder, str(port)))
        self.settings = dict(os.environ, WEBOTS_INSTANCE_PATH=os.path.join(self.folder, str(port)), WEBOTS_ROBOT_NAME=NAME.replace("_", " "),
                             PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
        self.pages, self.lines, self.lock, self.process, self.again, self.ended = [], [], threading.RLock(), None, False, False

    def run(self):
        """Runs the program again and again: after "Run" on the page, or after a file was corrected."""
        while not self.ended:
            self.again, self.lines = False, []
            self.tell(f"stdout:INFO: {NAME}: Starting controller: python {NAME}.py", keep=True)
            self.process = subprocess.Popen([sys.executable, NAME + ".py"], cwd=FOLDER, env=self.settings, encoding="utf-8", errors="replace",
                                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            problems = threading.Thread(target=self.read, args=(self.process.stderr, "stderr"), daemon=True)
            problems.start()
            self.read(self.process.stdout, "stdout")
            code = self.process.wait()
            problems.join(2)
            if self.again or self.ended:
                continue
            self.tell(f"stderr:WARNING: '{NAME}' controller exited with status: {code or 1}.", keep=True)
            print("The program has stopped. Correct the file and save it, then it starts again.", flush=True)
            before = self.dates()
            while self.dates() == before and not self.ended:
                time.sleep(0.3)

    def read(self, stream, kind):
        for line in stream:
            if line.startswith(MARK + "robot:"):
                self.tell("robot:" + json.dumps({"name": NAME.replace("_", " "), "message": line[7:].rstrip("\n")}))
            elif line.startswith(MARK + "restart"):
                self.again = True
            else:
                print(line, end="", flush=True, file=sys.stderr if kind == "stderr" else sys.stdout)
                self.tell(f"{kind}:{line}", keep=True)

    @staticmethod
    def dates():
        return [os.path.getmtime(os.path.join(FOLDER, n)) for n in sorted(os.listdir(FOLDER)) if n.endswith(".py")]

    def tell(self, text, keep=False):
        """To all open pages. What the program has printed is kept for pages that are opened later."""
        with self.lock:
            if keep:
                self.lines = (self.lines + [text])[-300:]
            for p in list(self.pages):
                if not p.send(text):
                    self.pages.remove(p)

    def hear(self, text):
        try:
            self.process.stdin.write(text + "\n")
            self.process.stdin.flush()
        except (AttributeError, OSError, ValueError):
            pass                              # it is just being started again

    def end(self):
        self.ended = True
        if self.process and self.process.poll() is None:
            self.process.terminate()
        shutil.rmtree(self.folder, ignore_errors=True)


class Visitor(BaseHTTPRequestHandler):
    """Gives out the page and its cards, and keeps the line to the page open (WebSocket, RFC 6455)."""
    program, protocol_version = None, "HTTP/1.1"

    def log_message(self, *_):
        pass

    def do_GET(self):
        here = {f"{h}:{self.server.server_port}" for h in ("localhost", "127.0.0.1")}
        if self.headers.get("Host") not in here:
            return self.send_error(403)
        if self.headers.get("Upgrade", "").lower() == "websocket":
            if self.headers.get("Origin", "").replace("http://", "") not in here:      # no other web page may talk to this program
                return self.send_error(403)
            return self.talk()
        path = self.path.split("?")[0]
        if path in ("/", "/robot_windows/course_panel/course_panel.html"):
            self.give(page(), "text/html")
        elif path[1:] in CARDS:
            with open(os.path.join(HERE, path[1:]), "rb") as f:
                self.give(f.read(), "text/javascript")
        else:
            self.send_error(404)

    def give(self, data, kind):
        self.send_response(200)
        for name, value in (("Content-Type", kind + "; charset=utf-8"), ("Content-Length", str(len(data))), ("Cache-Control", "no-store")):
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def talk(self):
        key = self.headers.get("Sec-WebSocket-Key", "") + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
        self.send_response(101)
        for name, value in (("Upgrade", "websocket"), ("Connection", "Upgrade"), ("Sec-WebSocket-Accept", base64.b64encode(hashlib.sha1(key.encode()).digest()).decode())):
            self.send_header(name, value)
        self.end_headers()
        self.close_connection, self.busy = True, threading.Lock()
        with self.program.lock:
            for text in self.program.lines:
                self.send(text)
            self.program.pages.append(self)
        whole = b""
        while True:
            head = self.rfile.read(2)
            if len(head) < 2:
                break
            kind, size = head[0] & 15, head[1] & 127
            if size > 125:
                size = int.from_bytes(self.rfile.read(2 if size == 126 else 8), "big")
            if size > 1_000_000 or not head[1] & 128 or kind == 8:
                break
            mask = self.rfile.read(4)
            data = bytes(c ^ mask[i % 4] for i, c in enumerate(self.rfile.read(size)))
            if kind == 9:
                self.send(data, 10)
            elif kind in (0, 1):
                whole += data
                if head[0] & 128:
                    self.message(whole.decode("utf-8", "replace"))
                    whole = b""

    def message(self, text):
        try:
            words = json.loads(text[6:])["message"] if text.startswith("robot:") else None
        except (ValueError, KeyError, TypeError):
            return
        if isinstance(words, str):
            self.program.hear(words.replace("\n", " "))

    def send(self, text, kind=1):
        data = text.encode("utf-8") if isinstance(text, str) else text
        n = len(data)
        size = bytes([n]) if n < 126 else b"\x7e" + struct.pack(">H", n) if n < 65536 else b"\x7f" + struct.pack(">Q", n)
        try:
            with self.busy:
                self.connection.sendall(bytes([128 | kind]) + size + data)
            return True
        except OSError:
            return False


class Server(ThreadingHTTPServer):
    daemon_threads, allow_reuse_address = True, os.name != "nt"

    def handle_error(self, *_):
        pass                                  # a page was closed in the middle of a sentence


def main():
    if "--once" in sys.argv:
        with tempfile.TemporaryDirectory() as folder:
            settings = dict(os.environ, WEBOTS_INSTANCE_PATH=folder, COURSE_ONCE="1", COURSE_PANEL_BROWSER="off", PYTHONIOENCODING="utf-8")
            done = subprocess.run([sys.executable, NAME + ".py"], cwd=FOLDER, env=settings, stdout=subprocess.PIPE, encoding="utf-8")
            print("".join(line for line in done.stdout.splitlines(True) if not line.startswith("Control panel:")), end="")
            sys.exit(done.returncode)
    for port in PORTS:
        try:
            server = Server(("127.0.0.1", port), Visitor)
            break
        except OSError:
            continue                          # another program uses this number
    else:
        sys.exit(f"No free port between {PORTS[0]} and {PORTS[-1]}.")
    program = Visitor.program = Program(port)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print("The control panel opens in your browser. If it does not, copy the address of the next line. Ctrl+C ends the program.", flush=True)
    try:
        program.run()
    except KeyboardInterrupt:
        print("\nEnd.")
    finally:
        program.end()


if __name__ == "__main__":
    main()
