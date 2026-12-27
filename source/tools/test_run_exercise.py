"""Tests of the guards in run_exercise.py that keep Webots from crashing on the screen of the person at the computer.
No Webots is started: the start and the mouse are replaced.     python3 tools/test_run_exercise.py"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_exercise as R

EXERCISE = "B1_1_follow_the_path"


class Clock:
    """time.time and time.sleep without waiting"""
    def __init__(self): self.t = 0.0
    def time(self): return self.t
    def sleep(self, s): self.t += s


class Guards(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        p = mock.patch.object(R, "time", self.clock)
        p.start(); self.addCleanup(p.stop)

    def test_the_mouse_at_the_very_edge_is_on_no_screen_for_webots(self):
        one, two = [(0, 0, 1728, 1117)], [(0, 0, 1728, 1117), (1728, 0, 1920, 1080)]
        self.assertFalse(R.on_a_screen(1727.98, 278.9, one))            # measured on 26 December 2026: Webots crashed
        self.assertFalse(R.on_a_screen(500.0, 1116.98, one))
        self.assertTrue(R.on_a_screen(1727.4, 278.9, one))
        self.assertTrue(R.on_a_screen(0.0, 0.0, one))
        self.assertTrue(R.on_a_screen(1727.98, 278.9, two))             # the next pixel belongs to the second screen
        self.assertFalse(R.on_a_screen(10.0, 10.0, []))

    def test_the_mouse_matters_only_if_webots_opens_maximised(self):
        for maximised, mouse_ok, safe in ((True, False, False), (True, True, True), (False, False, True)):
            with mock.patch.object(R, "opens_maximised", lambda: maximised), mock.patch.object(R, "mouse_on_a_screen", lambda: mouse_ok):
                self.assertEqual(R.safe_to_start(), safe)

    def test_waits_until_the_mouse_has_left_the_edge(self):
        states = iter([False, False, False] + [True] * 100)
        with mock.patch.object(R, "safe_to_start", lambda: next(states)):
            R.wait_until_safe(60)
        self.assertGreater(self.clock.t, 0)
        self.assertLess(self.clock.t, 5)

    def test_gives_up_with_a_message_if_the_mouse_stays_at_the_edge(self):
        with mock.patch.object(R, "safe_to_start", lambda: False), self.assertRaises(SystemExit) as e:
            R.wait_until_safe(30)
        self.assertIn("mouse", str(e.exception))

    def test_only_the_first_in_the_queue_may_take_a_place(self):
        queue = Path(R.tempfile.mkdtemp()); self.addCleanup(R.shutil.rmtree, queue, True)
        first, second = queue / "001_a", queue / "002_b"
        for t in (second, first):
            t.touch()
        now = first.stat().st_mtime
        self.assertTrue(R.first_in_queue(first, now))
        self.assertFalse(R.first_in_queue(second, now))
        R.os.utime(second, (now + 60, now + 60))                       # the first one was killed: its ticket is old
        self.assertTrue(R.first_in_queue(second, now + 60))
        self.assertFalse(first.exists())

    def run_that_crashes(self, crashes):
        """A Run whose program is gone directly after the first starts, and works afterwards."""
        run = R.Run(EXERCISE)
        self.addCleanup(R.shutil.rmtree, run.folder, True)
        run.launches = 0
        def launch():
            run.launches += 1
            run.log.write_text("" if run.launches <= crashes else "INFO: hello\nDistance from the path: 1 cm\n")
        run._launch = launch
        run.running = lambda: run.launches > crashes
        return run

    def test_one_crash_at_the_start_is_repaired_by_one_more_start(self):
        run = self.run_that_crashes(1)
        with mock.patch.object(R, "wait_until_safe"):
            run.start()
            self.assertIsNotNone(run.wait("Distance from", 20))
        self.assertEqual(run.launches, 2)

    def test_a_second_crash_stops_the_whole_series(self):
        run = self.run_that_crashes(99)
        with mock.patch.object(R, "wait_until_safe"), self.assertRaises(SystemExit) as e:
            run.start()
            run.wait("Distance from", 20)
        self.assertEqual(run.launches, 2)
        self.assertIn("crashed", str(e.exception))

    def test_a_program_that_ends_after_it_has_spoken_is_no_crash(self):
        run = self.run_that_crashes(0)
        with mock.patch.object(R, "wait_until_safe"):
            run.start()
            run.running = lambda: False
            self.assertIsNone(run.wait("never printed", 20))
        self.assertEqual(run.launches, 1)


if __name__ == "__main__":
    unittest.main()
