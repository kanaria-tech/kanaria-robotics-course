"""Drawn animations of lecture B4.   DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python B4/B4_animations.py [ramp stays rule]
Every position is calculated with the numbers of the exercise (B4_numbers.py)."""

import math
import sys

from B4_draw import *  # noqa: F403
from gif import write_gif

which = sys.argv[1:]
do = lambda n: not which or n in which
out = lambda n: f'{ROOT}/animations/{n}.gif'
S = 1.0  # all sizes for a picture 1000 px wide


if do('ramp'):
    # the push grows slowly. Pressure point behind the middle: F z / (m g). Tips at 84 N (pencil and paper), then an inverted pendulum
    W = 40 * 9.81
    frames = []

    def draw(F, tilt=0.0):
        c = Cv(1000, 700)
        v = View(c, 360, 560, 430)
        v.line([(-0.75, 0), (1.40, 0)], GRY, 4)
        v.box(0.70, 0.64, 0.05, 1.28, fill=DOORC)
        s, h = robot_side(v, 0, tilt=tilt)
        if F > 0 and tilt == 0:
            k = 0.45 * F / 84
            v.arrow(h[0], 1.13, h[0] - max(k, 0.06), 1.13, ACT, 9, 26)
        v.line([(-0.2, -0.09), (0.2, -0.09)], GRN, 16)
        com(v, 0.0129 if tilt == 0 else 0.0129 - 0.44 * math.sin(tilt), -0.09, 0.030)
        x = 0.0129 - F / W if tilt == 0 else -0.2
        v.circ(x, -0.09, 0.028, fill=ACT)
        c.text(690, 110, 'push of the hand', 38, INK)
        c.text(690, 175, f'{F:.0f} N', 60, ACT, bold=True)
        c.text(690, 290, 'reserve', 38, INK)
        c.text(690, 355, f'{max(0, 100 * (x + 0.2)):.0f} cm', 60, GRN if x > -0.15 and tilt == 0 else RED, bold=True)
        if tilt:
            c.text(690, 470, 'it tips', 60, RED, bold=True)
        c.text(40, 685, 'orange: here the floor pushes back', 38, ACT, bold=True)
        return c.arr()

    for i in range(64):
        frames.append(draw(83.5 * min(1, i / 60)))
    th, om = 0.004, 0.25
    for i in range(9):
        frames.append(draw(84, th))
        for _ in range(8):
            om += (3.2 * th + 0.6) * 0.01
            th += om * 0.01
    write_gif(frames, out('B4_topic3_ramp'), fps=12, colors=64, hold_last=14, hold_first=6)

if do('stays'):
    frames = []
    h = bar(0)
    N = 72
    for i in range(N):
        ph = 2 * math.pi * i / N
        x = -0.66 - 0.09 * (1 - math.cos(ph)) + 0.05 * math.sin(ph)
        y = -0.06 + 0.07 * math.sin(ph)
        c = Cv(1000, 720)
        v = View(c, 700, 330, 640)
        v.box(0, HINGE + 0.02, 0.10, 0.14, fill=WALL)
        v.box(0, -HINGE - 0.15, 0.10, 0.30, fill=WALL)
        v.box(0, 0, 0.04, 0.90, fill=DOORC)
        p = [(-0.66 - 0.09 * (1 - math.cos(q)) + 0.05 * math.sin(q), -0.06 + 0.07 * math.sin(q)) for q in [2 * math.pi * j / 60 for j in range(61)]]
        robot_top(v, x, y, hand=h)
        v.line(p, WHITE, 4, dash=[8, 7])
        v.circ(*h, 0.055, stroke=GRN, w=7)
        v.text(0.08, -0.33, 'hand stays', 42, GRN, bold=True)
        c.text(30, 60, 'the base moves', 42, INK, bold=True)
        frames.append(c.arr())
    write_gif(frames, out('B4_topic2_hand_stays'), fps=16, colors=64, hold_last=0)

if do('rule'):
    # one rule, two doors: the hand goes along the circle with 0.25 m/s, the wheels keep it 0.60 m in front of the shoulder
    def run(side):
        x, y, a, dt, rows = -0.66, -0.06, 0.0, 0.04, []
        while math.degrees(a) < 70:
            b = bar(side * a)
            reach = b[0] - x
            u = 4.0 * (reach - 0.60)
            rows.append((x, y, side * a, reach, u))
            x += u * dt
            a += 0.25 * min(1, len(rows) / 12) / R * dt
        return rows

    A, B = run(1), run(-1)
    n = min(len(A), len(B))
    frames = []
    for i in range(0, n, 2):
        c = Cv(1300, 640)
        for j, (r, name) in enumerate(((A, 'push door'), (B, 'pull door'))):
            x, y, a, reach, u = r[i]
            v = View(c, (330 if j == 0 else 1232), 330, 330)
            door_top(v, a, near=0.22)
            circle_of_handle(v, 0, math.radians(72) * (1 if j == 0 else -1), w=4, dash=[10, 8])
            robot_top(v, x, y, hand=bar(a))
            c.text(30 + 660 * j, 56, name, 44, INK, bold=True)
            c.text(30 + 660 * j, 620, f'hand {100 * reach:.0f} cm ahead, wheels {u:+.2f} m/s'.replace('-', '−'), 36, ACT if u > 0 else THINK, bold=True)
        c.line([(650, 20), (650, 620)], LINE, 3)
        frames.append(c.arr())
    write_gif(frames, out('B4_topic2_rule'), fps=12.5, colors=64, hold_last=12, hold_first=6)
