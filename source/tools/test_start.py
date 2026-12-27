#!/usr/bin/env python3
"""Tests of the start page of all exercises (webots_exercises/start.py). Webots is replaced by a small stand-in, and no window opens.

    python3 tools/test_start.py              Pictures of the page: work/panels/_start*.png
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
import warnings
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parent
sys.path[:0] = [str(TOOLS), str(TOOLS.parent / "webots_exercises")]
import start  # noqa: E402
from test_panels import Chrome  # noqa: E402

warnings.simplefilter("ignore", ResourceWarning)                       # the stand-in for Webots is still open when a test ends
EXERCISES = start.exercises()
PICTURES = TOOLS.parent.parent / "work" / "panels"


def stand_in(folder, version="R2027a", ends_with=None):
    """A folder that looks like Webots. The program writes down how it was called, and stays open or stops."""
    if sys.platform == "darwin":
        program, number = folder / "Contents/MacOS/webots", folder / "Contents/Resources/version.txt"
    else:
        program, number = folder / "webots", folder / "resources/version.txt"
    program.parent.mkdir(parents=True, exist_ok=True)
    number.parent.mkdir(parents=True, exist_ok=True)
    number.write_text(version)
    end = "sleep 6" if ends_with is None else f"echo no screen; exit {ends_with}"
    program.write_text(f'#!/bin/sh\necho "$1" > "{folder}/called.txt"\n{end}\n')
    program.chmod(0o755)
    return folder


class Start(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.folder = Path(t.name)

    def with_webots(self, **k):
        p = mock.patch.dict(os.environ, WEBOTS_HOME=str(stand_in(self.folder, **k)))
        p.start()
        self.addCleanup(p.stop)

    def test_every_exercise_is_complete(self):
        found = start.exercises()
        self.assertEqual(len(found), len(start.LIST["order"]))
        for e in found:
            self.assertTrue(e["title"], e)
            self.assertNotIn("part", e["title"][:6], e)
            self.assertTrue(e["text"] or e["code"] == "E5", e)              # E5 is closed: its line has only the title
            if e["world"]:
                self.assertTrue((start.HERE / e["name"] / "worlds" / e["world"]).exists(), e)
        self.assertEqual({e["code"] for e in found}, set(start.LIST["order"]))
        self.assertEqual(len(start.LIST["order"]), len(set(start.LIST["order"])))
        self.assertLessEqual(set(start.LIST["about"]), {e["name"] for e in found})

    def test_help_does_not_start_anything(self):
        for word, code in (("--help", 0), ("-h", 0), ("--chek", 1)):
            r = subprocess.run([sys.executable, start.__file__, word], capture_output=True, text=True, timeout=20)
            self.assertEqual((r.returncode, r.stderr), (code, ""), word)
            self.assertIn("start.py --check", r.stdout)

    def test_the_check_says_what_is_missing(self):
        with mock.patch.object(start, "find_webots", lambda: (None, None)):
            self.assertEqual([c["state"] for c in start.check()], ["ok", "problem"])
        with mock.patch.object(start, "find_webots", lambda: (Path("webots"), "R2025a")):
            self.assertEqual(start.check()[1]["state"], "note")
        self.with_webots()
        self.assertEqual([c["state"] for c in start.check()], ["ok", "ok"])
        with mock.patch.object(start, "settings_for_webots", lambda: ({}, None)):
            self.assertIn(sys.executable, start.check()[2]["text"])

    def test_webots_gets_the_world_and_finds_this_python(self):
        self.with_webots()
        s = start.Starter()
        self.assertEqual(s.open("C2_1_your_simulator")["state"], "started")
        self.assertTrue((self.folder / "called.txt").read_text().strip().endswith("C2_1_your_simulator/worlds/duel.wbt"))
        with mock.patch.object(start, "exercises", lambda: [dict(e, panel=e["code"] != "A1") for e in EXERCISES]):
            self.assertIn("press play", s.open("A1_first_loop", again=True)["text"])
            self.assertIn("control panel", s.open("C2_1_your_simulator", again=True)["text"])
        answer = s.open("A2_1_drawing_arm")
        self.assertEqual(answer["state"], "busy")
        self.assertIn("Your simulator", answer["text"])
        self.assertEqual(s.open("A2_1_drawing_arm", again=True)["state"], "started")
        self.assertTrue(os.path.samefile(start.settings_for_webots()[1], sys.executable))

    def test_a_crash_at_the_start_is_explained(self):
        self.with_webots(ends_with=11)
        answer = start.Starter().open("B1_1_follow_the_path")
        self.assertEqual(answer["state"], "problem")
        self.assertIn("no screen", answer["text"])
        self.assertIn("mouse", answer["text"])

    def test_without_webots_the_other_exercises_still_start(self):
        with mock.patch.object(start, "find_webots", lambda: (None, None)):
            self.assertEqual(start.Starter().open("B1_1_follow_the_path")["state"], "problem")
        self.assertEqual(start.Starter().open("../../etc")["state"], "problem")


class Page(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        env = dict(os.environ, WEBOTS_HOME=str(stand_in(Path(t.name))), PYTHONUNBUFFERED="1")
        self.server = subprocess.Popen([sys.executable, str(start.HERE / "start.py"), "--no-browser"], env=env, stdout=subprocess.PIPE, text=True)
        self.addCleanup(lambda: (self.server.terminate(), self.server.wait(), self.server.stdout.close()))
        for line in self.server.stdout:
            if "http://127" in line:
                self.address = line.split()[-1]
                break

    def ask(self, path, data=None, **headers):
        r = urllib.request.Request(self.address + path, data=json.dumps(data).encode() if data else None, headers={k.replace("_", "-"): v for k, v in headers.items()})
        try:
            with urllib.request.urlopen(r, timeout=20) as answer:
                return answer.status, answer.read().decode()
        except urllib.error.HTTPError as e:
            e.close()
            return e.code, ""

    def test_other_web_pages_cannot_start_anything(self):
        wish = {"name": "B1_1_follow_the_path"}
        self.assertEqual(self.ask("open", wish)[0], 403)
        self.assertEqual(self.ask("open", wish, X_Course="1", Origin="https://example.org")[0], 403)
        self.assertEqual(self.ask("list", Host="example.org")[0], 403)
        self.assertEqual(self.ask("open", {"name": "../../../bin"}, X_Course="1")[0], 404)
        self.assertEqual(self.ask("open", {"nome": 1}, X_Course="1")[0], 400)
        self.assertEqual(self.ask("readme?name=../../lib")[0], 404)
        self.assertEqual(self.ask("list")[0], 200)

    def test_the_page(self):
        PICTURES.mkdir(parents=True, exist_ok=True)
        with Chrome() as chrome:
            tab = chrome.tab(self.address)
            tab.size(1400, 950)
            tab.wait(f"document.querySelectorAll('.card').length === {len(start.LIST['order'])}")
            self.assertEqual(tab.js("document.querySelectorAll('.check').length"), 2)
            tab.picture(PICTURES / "_start_wide.png", whole=False)
            tab.js("search.value = 'battery'; search.oninput(); 1")
            self.assertIn("Home in time", tab.js("document.getElementById('list').textContent"))
            tab.js("search.value = 'zzz'; search.oninput(); 1")
            self.assertFalse(tab.js("document.getElementById('nothing').classList.contains('hidden')"))
            tab.js("search.value = ''; order.value = 'path'; order.onchange(); 1")
            self.assertEqual(tab.js("document.querySelector('.card h3').textContent"), "Your first loop")
            # every README becomes a page without rests of the source text
            for e in start.exercises():
                if e["code"] == "E5":
                    continue
                left = tab.js("(async () => { const r = await fetch('/readme?name=" + e["name"] + "'); const d = document.createElement('div'); d.innerHTML = markdown(await r.text());"
                              "d.querySelectorAll('pre, code').forEach(c => c.remove()); return (d.textContent.match(/\\*\\*|^#+ |\\| ---|```|\\u0001/gm) || []).join(' '); })()")
                self.assertEqual(left, "", e["name"])
            tab.js("[...document.querySelectorAll('.card')].find(c => c.textContent.includes('Follow the path')).querySelectorAll('button')[1].click(); 1")
            tab.wait("document.getElementById('readme').open")
            tab.picture(PICTURES / "_start_readme.png", whole=False)
            tab.js("document.getElementById('close').click(); document.querySelector('.card button').click(); 1")
            tab.wait("document.querySelector('.card .answer').textContent.includes('Webots opens')")
            tab.js("document.querySelectorAll('.card')[2].querySelector('button').click(); 1")
            tab.wait("document.querySelectorAll('.card')[2].querySelector('.answer button') !== null")
            tab.size(420, 900, dark=True)
            tab.picture(PICTURES / "_start_dark.png", whole=False)
            self.assertLessEqual(tab.js("document.documentElement.scrollWidth"), 420)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
