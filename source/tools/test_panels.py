#!/usr/bin/env python3
"""Tests the control panels of the exercises in a headless Chrome, with a hidden Webots or without it.

    python3 tools/test_panels.py --quick                      all exercises WITHOUT Webots, with an invented robot (about 8 minutes)
    python3 tools/test_panels.py --quick B1_1_follow_the_path [--pictures FOLDER]
    python3 tools/test_panels.py                              all exercises that have a panel, with Webots (takes hours: name them)
    python3 tools/test_panels.py B1_1_follow_the_path         one exercise
    python3 tools/test_panels.py B1_1_follow_the_path --experiment 4 --run 1
    python3 tools/test_panels.py B1_1_follow_the_path --all   press every experiment once, print the numbers for the README
    python3 tools/test_panels.py C2_1_your_simulator --world step_5.wbt      another world than the first one of the alphabet
    python3 tools/test_panels.py --situations                 crash, spelling mistake, pause, reset, two pages ... (with B1_1)

For each exercise: start a copy, load the page, write a prediction, run an experiment, wait for its line in the table,
compare the values, run the same values without the page (constants changed in the program) and compare the results,
load the page again, and save pictures to work/panels/<exercise>.png (narrow, the whole page), _wide.png and _dark.png.
--all saves these pictures too. Look at them: the test cannot see whether the page is good. If the pictures are older than the
program, the world or panel_setup.py of an exercise, the test says so at its end.
An exercise without the folder worlds needs no Webots: here its start.py is started.

--quick: page, panel.py, panel_setup.py and the constants of the program are real, the robot is invented (panel_stand_in.py).
It opens every experiment, presses every button and compares the values that arrive in the program with the ones that the button
promises, once with the delivered program and once after all constants in the program were changed. It looks for errors in the
page, for missing curves, and for things that do not fit into a narrow window. It cannot say whether the exercise is right.

Chrome runs without a window, with a profile of its own in a temporary folder. The test fails if the page asks for
anything outside of this computer. Only the Python standard library is needed.
"""
import argparse
import base64
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from panel_stand_in import StandIn, controller_of  # noqa: E402
from run_exercise import EXERCISES, SOURCE, Run  # noqa: E402

PICTURES = SOURCE.parent / "work" / "panels"


# ------------------------------------------------------------------ a small WebSocket client and Chrome
class WebSocket:
    def __init__(self, port, path="/"):
        self.s, self.buffer = socket.create_connection(("127.0.0.1", port), 10), b""
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET {path} HTTP/1.1\r\nHost: localhost:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        while b"\r\n\r\n" not in self.buffer:
            self.buffer += self.s.recv(4096)
        self.buffer = self.buffer.split(b"\r\n\r\n", 1)[1]

    def send(self, text):
        data, mask = text.encode(), os.urandom(4)
        n = len(data)
        size = bytes([0x80 | n]) if n < 126 else b"\xfe" + struct.pack(">H", n) if n < 65536 else b"\xff" + struct.pack(">Q", n)
        self.s.sendall(b"\x81" + size + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(data)))

    def _need(self, n, end):
        while len(self.buffer) < n:
            self.s.settimeout(max(0.01, end - time.time()))
            more = self.s.recv(1 << 16)
            if not more:
                raise ConnectionError("closed")
            self.buffer += more

    def receive(self, seconds):
        """One message, or None if none comes in this time."""
        end, whole = time.time() + seconds, b""
        try:
            while True:
                self._need(2, end)
                n, o = self.buffer[1] & 127, 2
                if n > 125:
                    o = 4 if n == 126 else 10
                    self._need(o, end)
                    n = int.from_bytes(self.buffer[2:o], "big")
                self._need(o + n, end)
                op, last, data = self.buffer[0] & 15, self.buffer[0] & 128, self.buffer[o:o + n]
                self.buffer = self.buffer[o + n:]
                if op == 8:
                    raise ConnectionError("closed")
                if op in (0, 1, 2):
                    whole += data
                    if last:
                        return whole.decode("utf-8", "replace")
        except (socket.timeout, TimeoutError):
            return None


def chrome_program():
    places = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"] + [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chromium-browser")]
    return next((p for p in [os.environ.get("CHROME", "")] + places if p and os.path.exists(p)), None) or sys.exit("Chrome was not found. Set CHROME.")


class Chrome:
    def __enter__(self):
        self.profile = tempfile.mkdtemp(prefix="chrome_")
        self.process = subprocess.Popen([chrome_program(), "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.profile}", "--no-first-run",
                                         "--no-default-browser-check", "--disable-background-networking", "--disable-component-update", "--disable-sync",
                                         "--disable-extensions", "--metrics-recording-only", "--use-mock-keychain", "about:blank"],
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        file = Path(self.profile) / "DevToolsActivePort"
        for _ in range(300):
            if file.exists() and len(file.read_text().split("\n")) > 1:
                break
            time.sleep(0.1)
        else:
            self.__exit__()
            raise TimeoutError("Chrome did not start")
        port, path = file.read_text().split("\n")[:2]
        self.port, self.socket, self.number, self.tabs = int(port), WebSocket(int(port), path), 0, {}
        return self

    def __exit__(self, *_):
        self.process.terminate()
        try:
            self.process.wait(5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        for _ in range(20):                      # the helpers of Chrome need a moment to end
            shutil.rmtree(self.profile, ignore_errors=True)
            if not os.path.exists(self.profile):
                break
            time.sleep(0.2)

    def call(self, method, params=None, session=None, seconds=20):
        self.number += 1
        number = self.number
        self.socket.send(json.dumps({"id": number, "method": method, "params": params or {}, **({"sessionId": session} if session else {})}))
        end = time.time() + seconds
        while time.time() < end:
            text = self.socket.receive(max(0.01, end - time.time()))
            if text is None:
                break
            m = json.loads(text)
            if m.get("sessionId") in self.tabs and "method" in m:
                self.tabs[m["sessionId"]].event(m["method"], m["params"])
            if m.get("id") == number:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']}")
                return m["result"]
        raise TimeoutError(method)

    def tab(self, url):
        return Tab(self, url)

    def close_tabs(self):
        for tab in list(self.tabs.values()):
            self.call("Target.closeTarget", {"targetId": tab.target})
        self.tabs.clear()


class Tab:
    def __init__(self, chrome, url):
        self.chrome, self.errors, self.outside = chrome, [], []
        self.target = chrome.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        self.session = chrome.call("Target.attachToTarget", {"targetId": self.target, "flatten": True})["sessionId"]
        chrome.tabs[self.session] = self
        for d in ("Page", "Runtime", "Network", "Log"):
            self.call(d + ".enable")
        self.size(560, 900)
        self.call("Page.navigate", {"url": url})

    def event(self, method, p):
        if method == "Runtime.exceptionThrown":
            self.errors.append(p["exceptionDetails"].get("exception", {}).get("description") or p["exceptionDetails"]["text"])
        if method == "Log.entryAdded" and p["entry"]["level"] == "error" and "WebSocket" not in p["entry"]["text"]:
            self.errors.append(p["entry"]["text"] + " " + p["entry"].get("url", ""))
        if method == "Network.requestWillBeSent" and not re.match(r"(https?://localhost[:/]|data:|blob:|about:)", p["request"]["url"]):
            self.outside.append(p["request"]["url"])

    def call(self, method, params=None):
        return self.chrome.call(method, params, self.session)

    def js(self, code):
        r = self.call("Runtime.evaluate", {"expression": code, "returnByValue": True, "awaitPromise": True})
        if "exceptionDetails" in r:
            raise RuntimeError(code[:80] + ": " + str(r["exceptionDetails"].get("exception", {}).get("description")))
        return r["result"].get("value")

    def wait(self, code, seconds=20, what=""):
        end = time.time() + seconds
        while time.time() < end:
            if self.js(f"Boolean((() => {{ try {{ return {code}; }} catch (e) {{ return false; }} }})())"):
                return True
            time.sleep(0.1)
        raise AssertionError(f"{what or code} did not happen within {seconds} s. Status: {self.js('document.getElementById(`status`).textContent')}, "
                             f"message: {self.js('document.getElementById(`messages`).textContent')}")

    def size(self, width, height, dark=False):
        self.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1.5, "mobile": False})
        self.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-color-scheme", "value": "dark" if dark else "light"}]})

    def key(self, key, code=0):
        for t in ("keyDown", "keyUp"):
            self.call("Input.dispatchKeyEvent", {"type": t, "key": key, "code": key, "windowsVirtualKeyCode": code})

    def picture(self, path, whole=True):
        time.sleep(0.4)
        r = self.call("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": whole})
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_bytes(base64.b64decode(r["data"]))

    def pictures(self, name, folder=None):
        """Narrow, wide and dark, each time the whole page."""
        for suffix, width, dark in (("", 560, False), ("_wide", 1240, False), ("_dark", 560, True)):
            self.size(width, 900, dark)
            time.sleep(0.3)
            self.size(width, max(400, min(6000, int(self.js("document.documentElement.scrollHeight")))), dark)
            self.picture(Path(folder or PICTURES) / f"{name}{suffix}.png")
        self.size(560, 900)


# ------------------------------------------------------------------ the test of one exercise
def address(run):
    m = run.wait(r"Control panel: (\S+)", 60)
    assert m, "The program has not printed the address of its control panel:\n" + run.output()[-1500:]
    return m[1]


def stored_values(run):
    """The values that the panel has stored, as Python text."""
    path = Path(f"/tmp/webots/{os.environ.get('USER', '')}/{run.port}/course_panel.json")
    if run.alone:                                # an exercise without Webots
        path = next((run.folder / "tmp").glob("course_panel_*/*/course_panel.json"), path)
    data = json.loads(path.read_text()) if path.exists() else {}
    return {n: v["python"] for n, v in next(iter(data.values()), {}).get("values", {}).items()}


def results_of(run):
    path = run.copy / "panel_results.json"
    return json.loads(path.read_text())["runs"] if path.exists() else []


def ready(tab):
    tab.wait("heard && setup && Object.keys(controls).length === setup.parameters.length && live.state", 60, "The panel appears")
    assert tab.js("live.state") != "error", "The page shows an error: " + tab.js("document.getElementById('messages').textContent")


def usable(tab):
    """Can it be used in a narrow window, with the keyboard, and with a screen reader?"""
    for width in (360, 560, 1240):
        tab.size(width, 900)
        time.sleep(0.2)
        wide = tab.js("document.documentElement.scrollWidth")
        assert wide <= width, f"In a window of {width} points the page is {wide} points wide"
        table = tab.js("(() => { const t = typeof fitTable === 'function' && document.querySelector('#results .scroll'); return t ? t.scrollWidth - t.clientWidth : 0; })()")
        assert table <= 0, f"In a window of {width} points {table} points of the results table are cut off"
    tab.size(560, 900)
    tab.call("Accessibility.enable")
    roles = ("button", "checkbox", "radio", "slider", "spinbutton", "textbox", "combobox", "switch", "img")
    nameless = [n for n in tab.call("Accessibility.getFullAXTree")["nodes"] if not n.get("ignored") and n.get("role", {}).get("value") in roles
                and not n.get("name", {}).get("value")]
    assert not nameless, f"{len(nameless)} controls have no name for screen readers: {[n['role']['value'] for n in nameless]}"
    tab.js("document.activeElement.blur(); scrollTo(0, 0)")
    seen, hidden = set(), []
    for _ in range(10 + tab.js("[...document.querySelectorAll('button, input, select, summary, a, [tabindex]')].filter(e => e.offsetParent).length")):
        tab.key("Tab", 9)
        where = tab.js("""(() => { const e = document.activeElement; if (!e || e === document.body) return null; const l = e.closest('.segments label') || e;
            return [e.id || e.getAttribute('class') || e.tagName + (e.name || '') + (e.textContent || '').slice(0, 30), getComputedStyle(l).outlineStyle !== 'none' || getComputedStyle(e).outlineStyle !== 'none' ]; })()""")
        if where:
            seen.add(where[0])
            if not where[1]:
                hidden.append(where[0])
    needed = {"csv", "clear"} | ({"run", "back"} if tab.js("setup.parameters.length") else set())
    assert needed <= seen, f"Not reached with the Tab key: {needed - seen}"
    assert not hidden, f"The focus is not visible at: {hidden}"
    tab.js("window.csvText = null; URL.createObjectURL = b => { b.text().then(t => { window.csvText = t; }); return 'blob:none'; }; HTMLAnchorElement.prototype.click = () => {}; csv()")
    tab.wait("window.csvText", 5, "The CSV file")
    rows = tab.js("window.csvText").strip().split("\r\n")
    assert len(rows) == 1 + tab.js("setup.runs.length") and 'test ü “quotes”, <b>"' in rows[-1], f"Wrong CSV file: {rows}"


def clean(tab):
    tab.js("1")
    assert not tab.errors, "JavaScript errors: " + "\n".join(tab.errors)
    assert not tab.outside, "The page asks for something outside of this computer: " + ", ".join(tab.outside)


def start_experiment(tab, i, j, prediction):
    tab.js(f"document.getElementById('experiment_{i}').open = true")
    tab.js(f"(() => {{ const a = document.querySelector('input[name=\"answer_{i}\"]'); if (a) a.click(); const t = document.getElementById('own_{i}'); "
           f"t.value = {json.dumps(prediction)}; t.dispatchEvent(new Event('input')); }})()")
    tab.js(f"document.getElementById('go_{i}_{j}').click()")


def test(chrome, name, number=None, run_number=None, seconds=150, compare=True, world=None):
    say = lambda *words: print("   ", *words, flush=True)
    with Run(name, world=world) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        say("panel:", tab.js("setup.title"), "|", tab.js("setup.parameters.length"), "parameters,", tab.js("setup.experiments.length"), "experiments")
        choices = tab.js("setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, Object.keys(r.set).length, !!r.world])).flat()")
        choices = [c for c in choices if (number is None or c[0] == number - 1) and (run_number is None or c[1] == run_number - 1)]
        choices = [c for c in choices if not c[3]] or choices        # a button that opens another world only if there is no other one
        assert choices, "There is no such experiment"
        i, j = next((c for c in choices if c[2]), choices[0])[:2]
        before = tab.js("setup.runs.length")
        start_experiment(tab, i, j, "test ü “quotes”, <b>")
        tab.wait(f"setup.runs.some(r => r.experiment && r.experiment[0] === {i} && r.experiment[1] === {j})", seconds, f"The result of experiment {i + 1}")
        wrong = tab.js(f"(() => {{ const want = setup.experiments[{i}].runs[{j}].set; return setup.parameters.filter(p => "
                       "JSON.stringify(p.value) !== JSON.stringify(p.name in want ? want[p.name] : p.delivered === undefined ? p.program : p.delivered) || JSON.stringify(controls[p.name].get()) !== JSON.stringify(p.value)).map(p => p.name); })()")
        assert not wrong, f"These values did not arrive: {wrong}"
        line = tab.js("setup.runs[setup.runs.length - 1]")
        assert "test ü “quotes”, <b>" in line["prediction"], line["prediction"]
        assert tab.js(f"document.getElementById('compare_{i}').textContent.includes('<b>')"), "The prediction is not next to the result"
        say(f"experiment {i + 1}, run {j + 1}:", line["changed"], "->", line["results"])
        tab.pictures(name)
        usable(tab)
        say("narrow window, Tab key, names for screen readers, CSV file: in order")
        clean(tab)
        lost = tab.js("""(() => { const now = () => setup.parameters.map(p => JSON.stringify(controls[p.name].get())), old = now(), first = setup;
            receive({ ...first, plots: first.plots.map(p => ({ ...p, title: p.title + " (new)" })) });
            const wrong = setup.parameters.map(p => p.name).filter((n, i) => now()[i] !== old[i]);
            receive(first); return wrong; })()""")
        assert not lost, f"A new drawing in the middle of a run empties these controls: {lost}"

        tab.call("Page.reload")
        time.sleep(0.5)
        ready(tab)
        assert tab.js("setup.runs.length") >= before + 1, "The results are gone after a reload"
        assert tab.js(f"setup.parameters.every(p => JSON.stringify(controls[p.name].get()) === JSON.stringify(p.value))"), "Wrong values after a reload"
        say("page loaded again: results and values are still there")
        clean(tab)
        values = stored_values(run)
    if compare:
        with Run(name, values, None if run.alone else line["world"]) as direct:
            end = time.time() + seconds
            while not results_of(direct) and time.time() < end and direct.running():
                time.sleep(0.2)
            assert results_of(direct), "No result without the page:\n" + direct.output()[-800:]
            other = results_of(direct)[0]["results"]
        say("the same values written into the program:", "the same result" if other == line["results"] else f"-> {other}")


def measure(chrome, name, seconds=150, world=None):
    """Presses every experiment of the page once, one after the other, and prints the results: the numbers for the README."""
    with Run(name, world=world) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        for i, j, label, world in tab.js("setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, r.label, r.world])).flat()"):
            before = tab.js("setup.runs.length")
            start_experiment(tab, i, j, "")
            tab.wait(f"setup.runs.length > {before} && setup.runs[setup.runs.length - 1].experiment && setup.runs[setup.runs.length - 1].experiment[0] === {i}"
                     f" && setup.runs[setup.runs.length - 1].experiment[1] === {j} && live.state === 'finished'", seconds, f"The result of experiment {i + 1}")
            print(f"    {i + 1}.{j + 1}  {label}:", tab.js("resultWords(setup.runs[setup.runs.length - 1])"), flush=True)
        clean(tab)
        tab.pictures(name)


def older_than_the_program(name):
    """The own files of the exercise that are newer than its pictures in work/panels. (The shared files of the kit do not count.)"""
    picture = PICTURES / f"{name}.png"
    if not picture.exists():
        return []
    own = [f for g in ("controllers/*/*", "worlds/*.wbt", "*.js") for f in (EXERCISES / name).glob(g)
           if f.suffix in (".py", ".wbt", ".js") and f.name != "panel.py" and not (f.name == "controller.py" and not (EXERCISES / name / "worlds").is_dir())]
    return sorted(f.name for f in own if f.stat().st_mtime > picture.stat().st_mtime + 1)


# ------------------------------------------------------------------ the same page without Webots
def equal(a, b):
    """1 and 1.0 are the same value, but True and 1 are not, and a tuple may arrive as a list."""
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(equal(x, y) for x, y in zip(a, b))
    return a == b and isinstance(a, bool) == isinstance(b, bool)


def press(tab, run, code):
    """Presses something that starts the program again. Gives back the values that the program got."""
    start = tab.js("setup.start")
    tab.js(code) if isinstance(code, str) else code()
    tab.wait(f"setup.start !== '{start}' && live.state === 'finished'", 20, "A new run")
    got = run.values()
    assert got["start"] == tab.js("setup.start"), "The page shows another run than the last one"
    return got["values"]


def drawn(tab):
    """Every curve and every track is there, with its gap and its last value, and no drawing has a wrong number."""
    code = """(() => { const bad = [];
        charts.forEach((c, k) => { const p = setup.plots[k], paths = [...c.svg.querySelectorAll("path")].map(e => e.getAttribute("d")), n = (p.lines || p.tracks).length;
            if (/NaN|undefined|Infinity|null/.test(c.svg.outerHTML)) bad.push(p.title + ": a wrong number in the drawing");
            if (paths.filter(d => d.length > 300 && d.split("M").length > 2).length < n) bad.push(p.title + ": a curve or its gap is missing"); });
        const last = live.rows[live.rows.length - 1];
        if (setup.columns.length > 1 && !(last && Math.abs(last[0] - live.time) < 1e-3)) bad.push("the last value is not on the curve");
        const words = document.body.innerText.match(/.*(undefined|NaN|\\[object).*/);
        if (words) bad.push("on the page: " + words[0]);
        return bad; })()"""
    for _ in range(30):                                          # the page draws a moment after the message has come
        wrong = tab.js(code)
        if not wrong:
            break
        time.sleep(0.1)
    return wrong


def quick(chrome, name, world=None, folder=EXERCISES, pictures=None):
    """The page of an exercise with an invented robot. Gives back the values that each button sends."""
    say = lambda *words: print("   ", *words, flush=True)
    worlds, sent = {}, {}
    for w in sorted((folder / name / "worlds").glob("*.wbt")):
        worlds.setdefault(controller_of(w), w.name)              # one world for each robot with a panel
    worlds.pop(None, None)
    for w in [world] if world else list(worlds.values()) or [None]:
        with StandIn(name, w, folder) as run:
            tab = chrome.tab(address(run))
            ready(tab)
            tab.wait("live.state === 'finished'", 20)
            old = tab.js("setup.version") < 2
            if old:
                say("NOTE: this exercise still has an older copy of the kit (copy_panel.py). Its drawings are not checked.")
            wrong = [] if old else drawn(tab)
            assert not wrong, "; ".join(wrong)
            tab.size(360, 900)
            for i in range(tab.js("setup.experiments.length")):
                tab.js(f"document.getElementById('experiment_{i}').open = true")
                assert tab.js(f"document.querySelector('#experiment_{i} .body').offsetHeight") > 20, f"Experiment {i + 1} does not open"
                assert tab.js("document.documentElement.scrollWidth") <= 360, f"Experiment {i + 1} does not fit into a narrow window"
            tab.size(560, 900)
            buttons = tab.js("setup.experiments.map((e, i) => e.runs.map((r, j) => [i, j, r.label])).flat()")
            rounds, delivered = [("", {})], run.values()["delivered"]
            if tab.js("setup.parameters.length"):
                if delivered:
                    rounds.append((" after the constants in the program were changed", run.values()["others"]))
                else:
                    say("NOTE: panel_setup.py has no delivered={...}. If a student changes the program, the buttons do not do what they promise.")
            for words, others in rounds:
                run.write(others)
                for i, j, label in buttons:
                    got = press(tab, run, lambda: start_experiment(tab, i, j, "test ü “quotes”, <b>"))
                    named = run.values()["buttons"][i][j]
                    want = {n: v for constants in run.original.values() for n, v in constants.items() if n in got}
                    want.update({n: v for n, v in named.items() if n != "world"})
                    wrong = {n: got[n] for n in got if not equal(got[n], want[n])}
                    assert not wrong, f"The button '{label}' of experiment {i + 1}{words} gives the program {wrong} and not { {n: want[n] for n in wrong} }"
                    assert "world" not in named or tab.js("setup.world") == named["world"], f"The button '{label}' does not open {named['world']}"
                    assert tab.js("JSON.stringify(setup.experiment)") == f"[{i},{j}]", f"The button '{label}'{words}: the run does not belong to its experiment"
                    if not others:
                        sent[f"{w or ''} {i + 1}.{j + 1} {label}"] = {n: repr(v) for n, v in got.items()}
            if tab.js("setup.parameters.length"):
                changed = {**run.values()["values"], **rounds[-1][1]}
                got = press(tab, run, "document.getElementById('back').click()")
                assert all(equal(got[n], v) for n, v in changed.items()) or not delivered, f"'Back to the values in the program' gives {got} and not {changed}"
                name_of_one, value = tab.js("(() => { const p = setup.parameters[0]; controls[p.name].set(p.delivered === undefined ? p.program : p.delivered); return [p.name, null]; })()")
                got = press(tab, run, "document.getElementById('run').click()")
                want = {**changed, name_of_one: next(c[name_of_one] for c in run.original.values() if name_of_one in c)}
                assert all(equal(got[n], v) for n, v in want.items()) or not delivered, f"'Run with these values' gives {got} and not {want}"
            wrong = [] if old else drawn(tab)
            assert not wrong, "; ".join(wrong)
            run.write({})
            i, j, label = buttons[-1]
            press(tab, run, lambda: start_experiment(tab, i, j, "test ü “quotes”, <b>"))
            usable(tab)
            if run.alone:
                assert "Webots" not in tab.js("document.body.innerText + document.querySelector('main').textContent"), "This exercise has no Webots, but the page speaks of it"
            if pictures:
                tab.pictures(name if len(worlds) < 2 else f"{name}_{w[:-4]}", pictures)
            clean(tab)
            say(f"{w or 'without Webots'}: {len(buttons)} buttons, {tab.js('setup.parameters.length')} parameters, {tab.js('setup.plots.length')} drawings: in order")
    return sent


# ------------------------------------------------------------------ all the situations in which a panel could fail
def situations(chrome):
    name = "B1_1_follow_the_path"
    done = lambda words: print("    ok:", words, flush=True)
    own = lambda tab, **v: tab.js("(() => { const v = %s; for (const n in v) controls[n].set(v[n]); document.getElementById('run').click(); })()" % json.dumps(v))

    with Run(name, mode="realtime") as run:
        url, program = address(run), run.copy / "controllers" / "follow" / "follow.py"
        good = program.read_text()
        time.sleep(4)
        tab = chrome.tab(url)
        ready(tab)
        tab.wait("live.rows.length > 100 && live.rows[0][0] < 0.5", 10)
        done("page opened late: it gets the curve from the beginning")

        tab.js("(() => { const r = document.querySelector('#p_LOOKAHEAD'); r.value = 0.5; r.dispatchEvent(new Event('input')); })()")
        tab.wait("Math.abs(live.now.lookahead - 0.5) < 1e-6", 5)
        done("a live value changes while the robot runs")

        second = chrome.tab(url)
        ready(second)
        assert second.js("controls.LOOKAHEAD.get()") == 0.5
        tab.js("document.querySelector('input[name=speed][value=fast]').click()")
        second.wait("live.fast", 5)
        done("two pages show the same; 'Fast' works")
        second.wait("live.state === 'finished' && setup.runs.length === 1", 60)
        assert tab.js("setup.runs[0].played"), "The run is not marked as changed during the run"
        tab.wait("live.mode === 1 && live.fast", 5)
        done("after the result the simulation runs in real time again, and 'Fast' stays chosen for the next run")
        tab.js("document.querySelector('input[name=speed][value=real]').click()")
        second.wait("!live.fast", 5)

        second.js("document.getElementById('back').click()")
        tab.wait("setup.parameters.every(p => JSON.stringify(p.value) === JSON.stringify(p.program)) && live.time < 5", 20)
        assert second.js("controls.LOOKAHEAD.get()") == 0.3 and tab.js("controls.LOOKAHEAD.get()") == 0.3
        done("'Back to the values in the program' in one page, both pages follow")

        for bad in ("9", "1e999", "NaN", '"0.3"', "true", "[1]", '"__import__(\'os\')"', "null"):
            tab.js("send({ t: 'run', values: { SPEED: %s }, experiment: null, prediction: '' })" % bad if bad not in ("1e999", "NaN") else
                   "socket.send('robot:' + JSON.stringify({ name: robot, message: '{\"t\": \"run\", \"values\": {\"SPEED\": %s}}' }))" % bad)
            tab.wait("note.startsWith('Not started. SPEED must')", 5, f"The answer to {bad}")
            tab.js("note = ''")
        tab.js("send({ t: 'run', values: {}, experiment: [99, 0] })")
        tab.wait("note.startsWith('Not started')", 5)
        tab.js("socket.send('robot:' + JSON.stringify({ name: robot, message: 'not JSON' })); send([1]); send({ t: 'live', name: 'DELAY', value: 0 }); send({ t: 'live', name: 'SPEED', value: 77 })")
        time.sleep(0.5)
        now = tab.js("[live.state, live.time, setup.parameters[0].value, note, document.getElementById('messages').textContent]")
        assert now[0] == "running" and now[2] == 0.4, f"After wrong values: {now}"
        done("wrong values from the page are refused, the run goes on")

        program.write_text(good.replace("    curvature = pure", "    curvature == = pure"))
        own(tab, SPEED=0.6)
        tab.wait("document.getElementById('messages').textContent.includes('follow.py, line')", 10)
        assert tab.js("live.state") == "running"
        tab.picture(PICTURES / "_spelling_mistake.png", whole=False)
        done("spelling mistake in the program: not started, the page shows the line -> " + tab.js("document.querySelector('.message pre').textContent").replace("\n", " | "))

        program.write_text(good.replace("    curvature = pure_pursuit(", "    curvature = pure_porsuit("))
        own(tab, SPEED=0.6)
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes('pure_porsuit')", 20)
        tab.js("document.getElementById('printed').open = true")
        tab.picture(PICTURES / "_crash.png", whole=False)
        done("error while running: the page shows it -> " + tab.js("document.querySelector('.message pre').textContent").replace("\n", " | "))
        program.write_text(good)
        own(tab, SPEED=0.6)
        tab.wait("live.state === 'running' && live.time > 0.5 && setup.parameters[0].value === 0.6", 20)
        assert tab.js("document.getElementById('messages').children.length") == 0
        done("corrected and started again from the page")

        program.write_text(good.replace("SPEED = 0.4 ", "SPEED = 0.5 "))
        own(tab, SPEED=0.6, LOOKAHEAD=0.4)
        tab.wait("setup.dropped.includes('SPEED') && setup.parameters[0].value === 0.5 && setup.parameters[1].value === 0.4", 20)
        done("a constant that was changed in the program wins, and the page says so")
        program.write_text(good)
        own(tab)
        tab.wait("setup.parameters[0].program === 0.4", 20)

        program.write_text(good.replace("SPEED = 0.4 ", "SPEEED = 0.4 "))
        own(tab)
        tab.wait("live.state === 'error' && document.getElementById('messages').textContent.includes('SPEED')", 20)
        program.write_text(good)
        done("a constant with a new name: the page says what is missing")
        clean(tab)
        clean(second)

    # Webots' own buttons. Webots takes them from a page only with --stream, so that is how the test presses them.
    with Run(name, mode="realtime") as run:
        address(run)
        run.stop()
        original = subprocess.run
        subprocess.run = lambda c, *a, **k: original(c[:-1] + ["--stream", c[-1]] if c[0] == "open" else c, *a, **k)
        try:
            run.start()
        finally:
            subprocess.run = original
        time.sleep(1)
        address(run)
        button = WebSocket(run.port)
        button.send("pause")
        time.sleep(1)
        tab = chrome.tab(address(run))
        tab.wait("setup && setup.parameters.length === 5 && document.getElementById('status').textContent === 'Paused?'", 10)
        tab.js("document.getElementById('run').click()")
        tab.wait("note.startsWith('Not started. The robot does not answer yet')", 5)
        button.send("real-time:-1")                       # -1: without a time limit
        ready(tab)
        done("the first page, opened while the simulation is paused: it shows the panel and says what to do")
        own(tab, SPEED=0.7)
        tab.wait("setup.parameters[0].value === 0.7 && live.time > 1", 20)
        start = tab.js("setup.start")
        button.send("reset")
        tab.wait(f"setup.start !== '{start}' && live.time < 3 && setup.parameters[0].value === 0.7", 20)
        done("reset button of Webots: new run, the page follows, the values of the page stay")
        tab.wait("live.time > 1", 20)
        button.send("pause")
        tab.wait("document.getElementById('status').textContent === 'Paused?'", 10)
        tab.picture(PICTURES / "_paused.png", whole=False)
        third = chrome.tab(address(run))
        third.wait("document.getElementById('status').textContent === 'Paused?' && document.getElementById('messages').textContent.includes('press play')", 10)
        done("one more page, opened while the simulation is paused: it says what to do")
        own(tab, SPEED=0.8)
        tab.wait("document.getElementById('status').textContent === 'Your values are waiting'", 10)
        button.send("real-time:-1")                       # -1: without a time limit
        tab.wait("live.state === 'running' && setup.parameters[0].value === 0.8 && live.time < 3", 20)
        asked = time.time()                               # the robot has heard it only now
        ready(third)
        done("paused: the page says so, the values wait and are used after play")
        run.stop()
        tab.wait("document.getElementById('status').textContent === 'Connecting to Webots'", 10)
        tab.picture(PICTURES / "_closed.png", whole=False)
        # A Webots that is killed leaves its folder behind (one that is closed does not). For 30 s after "Run" the panel cannot
        # tell a new Webots from a restart that it has asked for itself, and keeps the values. So wait until this time is over.
        time.sleep(max(0, asked + 31 - time.time()))
        for _ in range(4):                       # Webots crashes at its start if the page is not silent long enough
            run.start()
            tab.wait("connected() && heard && live.state === 'running' && setup.parameters[0].value === 0.4", 30)
            run.stop()
            tab.wait("!connected()", 10)
        done("Webots closed and started again, four times: the page connects by itself, the old values of the page are gone")
        clean(tab)

    def reload(copy):
        p = copy / "controllers" / "follow" / "panel_setup.py"
        p.write_text(p.read_text().replace('    lecture="B1, part 1",', '    lecture="B1, part 1", restart="reload",').replace(
            '"The race"', '"Another world", "", {"world": "second.wbt", "SPEED": 0.9}),\n        Experiment("The race"'))
        w = copy / "worlds" / "follow_the_path.wbt"
        (copy / "worlds" / "second.wbt").write_text(w.read_text().replace('name "path follower"', 'name "Özel robot 2"'))
    with Run(name, prepare=reload, world="follow_the_path.wbt") as run:
        tab = chrome.tab(address(run))
        ready(tab)
        own(tab, SPEED=0.7)
        tab.wait("setup.parameters[0].value === 0.7 && setup.runs.length > 0 && setup.runs[setup.runs.length - 1].values.SPEED === 0.7", 40)
        done("restart='reload' loads the world again, the page stays connected")
        tab.js("document.getElementById('go_7_0').click()")
        tab.wait("setup.world === 'second.wbt' && robot === 'Özel robot 2' && setup.runs.some(r => r.world === 'second.wbt')", 40)
        done("an experiment opens another world, and the page follows to the other robot")
        clean(tab)

    with Run(name, prepare=lambda c: (c / "panel_results.json").mkdir()) as run:
        tab = chrome.tab(address(run))
        ready(tab)
        tab.wait("setup.runs.length > 0 && live.state === 'finished'", 40)
        done("the results cannot be saved in the exercise folder: the exercise and the page still work")


def without_supervisor(chrome):
    done = lambda words: print("    ok:", words, flush=True)

    def no_supervisor(copy):
        w = copy / "worlds" / "first_loop.wbt"
        w.write_text(w.read_text().replace("supervisor TRUE", "supervisor FALSE"))
        for p, a, b in (("tools.py", "robot.getSelf(), boxes", "None, boxes"),):
            f = copy / "controllers" / "first_loop" / p
            f.write_text(re.sub(r"class Judge:.*", "class Judge:\n    def __init__(self, robot, *room): pass\n    def watch(self, ahead, action): panel.show(ahead=ahead)\n    def report(self): return {}\n", f.read_text(), flags=re.S))
    with Run("A1_first_loop", prepare=no_supervisor, mode="realtime") as run:
        tab = chrome.tab(address(run))
        ready(tab)
        assert tab.js("setup.can_restart") is False
        tab.js("controls.STOP_AT.set(0.7); document.getElementById('run').click()")
        tab.wait("note.includes('press the reset button in Webots')", 10)
        done("a robot that is not a supervisor: the values are stored, the page asks for the reset button")
        clean(tab)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("names", nargs="*")
    a.add_argument("--experiment", type=int, help="number of the experiment (default: the first one that changes a value)")
    a.add_argument("--run", type=int, help="number of the run inside of the experiment")
    a.add_argument("--seconds", type=float, default=150, help="how long to wait for a result")
    a.add_argument("--no-compare", action="store_true", help="without the second run with the values in the program")
    a.add_argument("--all", action="store_true", help="press every experiment once and print its results (the numbers for the README)")
    a.add_argument("--quick", action="store_true", help="without Webots, with an invented robot")
    a.add_argument("--pictures", metavar="FOLDER", help="only with --quick: save pictures of the page in this folder")
    a.add_argument("--world", help="file name of the world (default: the first one of the alphabet)")
    a.add_argument("--situations", action="store_true")
    z = a.parse_args()
    names = z.names or ([] if z.situations else [e.name for e in sorted(EXERCISES.iterdir()) if not e.name.startswith(("_", ".")) and list(e.glob("controllers/*/panel_setup.py"))])
    failed, chrome = [], None
    try:
        for name in names + (["situations"] if z.situations else []):
            print(name, flush=True)
            for attempt in (1, 2):
                try:
                    if chrome is None:
                        chrome = Chrome().__enter__()
                    if name == "situations":
                        situations(chrome)
                        without_supervisor(chrome)
                    elif z.quick:
                        quick(chrome, name, z.world, pictures=z.pictures)
                    elif z.all:
                        measure(chrome, name, z.seconds, z.world)
                    else:
                        test(chrome, name, z.experiment, z.run, z.seconds, not z.no_compare, z.world)
                    chrome.close_tabs()
                    break
                except (AssertionError, RuntimeError, TimeoutError, ConnectionError) as problem:
                    lost = isinstance(problem, (TimeoutError, ConnectionError))          # Chrome does not answer: that says nothing about the page
                    if chrome is not None:
                        chrome.__exit__()
                        chrome = None
                    if lost and attempt == 1:
                        print(f"    Chrome did not answer ({problem}). Once more, with a new Chrome.", flush=True)
                        continue
                    failed.append(name)
                    print("    FAILED:", problem, "" if z.quick else "\n    The end of the output:\n" + Run.last_words, flush=True)
                    break
    finally:
        if chrome is not None:
            chrome.__exit__()
    old = {n: older_than_the_program(n) for n in names}
    for name in [n for n in names if old[n]]:
        print(f"OLD PICTURES: {PICTURES / name}*.png are older than {', '.join(old[name])}. New ones: test_panels.py {name}")
    print("All tests passed." if not failed else "Failed: " + ", ".join(failed))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
