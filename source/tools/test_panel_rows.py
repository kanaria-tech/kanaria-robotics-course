"""Tests which points of the curves panel.py keeps: gaps, last values, small circles in long runs. No Webots, no browser.
    python3 tools/test_panel_rows.py"""
import importlib.util
import os
import sys
import types
import unittest
from math import cos, hypot, pi, sin
from pathlib import Path

PANEL = Path(os.environ.get("PANEL", Path(__file__).resolve().parent.parent / "webots_exercises" / "_panel" / "panel.py"))
sys.modules["controller"] = types.ModuleType("controller")
sys.modules["controller"].Robot = type("Robot", (), {"created": None})
sys.modules["controller"].Supervisor = type("Supervisor", (sys.modules["controller"].Robot,), {})
spec = importlib.util.spec_from_file_location("panel_of_the_kit", PANEL)
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)


def rows_of(plots, values, step=0.01):
    """Lets a panel see these values, one dictionary for each step. Returns the rows of the page and the rows of the results file."""
    panel = kit.Panel("X1", "Test", plots=plots)
    panel._save_runs = panel._send_all = lambda: None
    panel.runs, panel.session = [], types.SimpleNamespace(data={})
    most = 0
    for k, now in enumerate(values):
        panel.time = k * step
        panel.show(**now)
        panel._sample()
        most = max(most, len(panel.rows))
    panel.result()
    assert most <= kit.MOST_ROWS, f"{most} rows"
    return panel, panel.rows, panel.runs[-1]["curves"][1]


def pieces(rows, i, j):
    """The track, cut at its gaps"""
    found = [[]]
    for r in rows:
        if r[i] is None:
            found.append([])
        else:
            found[-1].append((r[i], r[j]))
    return [p for p in found if p]


def away(point, way):
    """How far is the point from the line through the points of the way?"""
    best = 1e9
    for (ax, ay), (bx, by) in zip(way, way[1:] or way):
        dx, dy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((point[0] - ax) * dx + (point[1] - ay) * dy) / (dx * dx + dy * dy or 1)))
        best = min(best, hypot(point[0] - ax - t * dx, point[1] - ay - t * dy))
    return best


MAP = kit.Map("Map", x=(0, 100), y=(0, 100), tracks=[kit.Track("x", "y", "pen")])


class Rows(unittest.TestCase):
    def circles(self, number, radius, steps, still=0):
        """Small circles in a grid, with a gap after each one, and the pen waits between them."""
        for c in range(number):
            cx, cy = 10 + 8 * (c % 11), 10 + 8 * (c // 11 % 11)
            for k in range(steps + 1):
                yield {"x": cx + radius * cos(2 * pi * k / steps), "y": cy + radius * sin(2 * pi * k / steps)}
            for _ in range(1 + still):
                yield {"x": None, "y": None}

    def check_circles(self, rows, number, radius, steps, tolerance):
        found = pieces(rows, 1, 2)
        self.assertEqual(len(found), number)
        for c, way in enumerate(found):
            self.assertLess(hypot(way[0][0] - way[-1][0], way[0][1] - way[-1][1]), 1e-3, f"circle {c} is open")
            cx, cy = 10 + 8 * (c % 11), 10 + 8 * (c // 11 % 11)
            worst = max(away((cx + radius * cos(a / 9), cy + radius * sin(a / 9)), way) for a in range(57))
            self.assertLess(worst, tolerance, f"circle {c} has lost its shape")

    def test_small_circles_stay_closed_and_round_in_a_long_run(self):
        _, rows, _ = rows_of([MAP], self.circles(60, 3, 100))           # 61 s, 6,120 steps
        self.check_circles(rows, 60, 3, 100, 0.3)

    def test_small_circles_stay_closed_in_the_results_table_too(self):
        _, _, stored = rows_of([MAP], self.circles(30, 3, 100))
        self.assertLessEqual(len(stored), 600)
        self.check_circles(stored, 30, 3, 100, 0.6)

    def test_a_circle_that_comes_late_is_as_good_as_the_first_one(self):
        wait = [{"x": 50.0, "y": 50.0}] * 20000                         # 200 s: until then every second point was dropped three times
        _, rows, _ = rows_of([MAP], wait + [{"x": None, "y": None}] + list(self.circles(3, 3, 100)))
        self.check_circles([r for r in rows if r[0] >= 200], 3, 3, 100, 0.3)

    def test_gaps_of_one_step_are_kept(self):
        values = [{"x": k / 100, "y": 0.0} if k % 500 else {"x": None, "y": None} for k in range(1, 9000)]
        _, rows, stored = rows_of([MAP], values)
        self.assertEqual(len(pieces(rows, 1, 2)), 18)
        self.assertEqual(len(pieces(stored, 1, 2)), 18)

    def test_the_last_value_is_there(self):
        for n in (3, 1500, 1501, 1502, 7003):
            _, rows, stored = rows_of([kit.Plot("P", ["v"])], [{"v": float(k)} for k in range(n)])
            self.assertEqual(rows[-1][1], n - 1)
            self.assertEqual(stored[-1][1], n - 1)

    def test_a_curve_that_stands_still_has_a_point_after_equal_times(self):
        _, rows, _ = rows_of([kit.Plot("P", ["v"], y=(0, 1))], [{"v": 0.5} for _ in range(12000)])
        steps = [b[0] - a[0] for a, b in zip(rows, rows[1:-1])]
        self.assertLess(max(steps), 0.2)
        self.assertGreater(len(rows), 700)

    def test_a_short_peak_survives(self):
        values = [{"v": 1.0 if 4000 <= k < 4003 else 0.0} for k in range(20000)]
        _, rows, stored = rows_of([kit.Plot("P", ["v"], y=(0, 1))], values)
        self.assertEqual(max(r[1] for r in rows), 1.0)
        self.assertEqual(max(r[1] for r in stored), 1.0)

    def test_noise_does_not_fill_the_memory(self):
        values = [{"v": sin(k * k), "x": 50 + 30 * cos(k / 900), "y": 50 + 30 * sin(k / 900)} for k in range(20000)]
        _, rows, stored = rows_of([MAP, kit.Plot("P", ["v"])], values)
        self.assertLessEqual(len(stored), 600)
        self.assertGreater(len(rows), 700)

    def test_nothing_but_gaps(self):
        _, rows, stored = rows_of([MAP], [{"x": 1.0 if k % 4 < 2 else None, "y": 2.0} for k in range(9000)])
        self.assertLessEqual(len(stored), 601)
        self.assertGreater(len(rows), 700)


if __name__ == "__main__":
    unittest.main()
