# A0: Where will the pencil stop?

Introduction to Robotics, exercise for lecture A0. Not collected, not graded.

An arm with two links lies on a sheet of paper and holds a pencil. The first link is 20 cm long, the second one 15 cm.
You say where the pencil stops, before you let it go. At the end a short loop finds the angles for a point that you choose.
It is the same arm that draws a heart in the exercise of A2, part 1.

## Before you start the program: a guess

The first run starts by itself as soon as the program runs. So write your guess down now.

The shoulder of the arm is at the point (0, 0). x goes to the right and y goes up on the page. In this run the shoulder turns by 0°,
so the first link (20 cm) points to the right. The elbow turns by 90° to the left, and the second link is 15 cm long.
**At which point does the pencil stop?** Write down x and y in centimetres.

## Start

You need Python 3.8 or newer (https://www.python.org, free). Webots is not needed, and nothing is downloaded or installed.

**Without a terminal:** Python for Windows and macOS brings the small editor IDLE. Some Linux systems have it in a package of its own.
Open IDLE, choose File > Open, open `start.py` from this folder, and choose Run > Run Module (F5).
To end the program, close the window with the title "IDLE Shell".

**With a terminal:** go to this folder and type

    python3 start.py            (Windows: py start.py)

Ctrl+C in the terminal ends the program.

The **control panel** opens in your browser. If it does not, copy the address behind "Control panel:" into the browser.
The page works only on your computer. No data leave it. If you close only the page in the browser, the program goes on, and you can
open the page again.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **The paper:** the arm from above. In experiments 1, 2, 3 and 7 mark your guess before you press Run. The page then says how far the
  guess was from the pencil. A **click** marks a place on the table. It stays there when the axes turn, and it is exact to about 1 mm.
  Two **numbers** that you type count along the coloured axes. If the next experiment turns the axes, they count along the new ones.
- **Your own values:** move the sliders and press **Run with these values**. Below each slider you read when it is used.
- **Results:** every finished run becomes a line of the table. You can download the table.
- **Fast** (at the top) does not wait.

The program is `controllers/pencil_arm/pencil_arm.py`, and you can read all of it. The values at the top are the same as in the panel,
except `CLOSE` and `ROUNDS`, which are only in the program. The panel never changes your file. Which values count?

- **The button of an experiment** uses the values that this exercise was delivered with, and changes only what the experiment needs.
  It ignores what you have changed at the top of the program. Your function in `my_pencil.py` counts always.
- **Run with these values** uses the values that you see on the sliders. If you change one of them in the program and save the file,
  the new value of the program counts, and the page tells you so.
- **Back to the values in the program** sets all sliders to the values that stand in the program.

## How the numbers are meant

- **Angles** in degrees. Plus is a turn to the left (against the clock). The angle of the elbow starts at the direction of the first link.
- **x** is measured along the red axis, **y** along the green one, in centimetres. The shoulder is at (0, 0). The target counts along
  the same axes. "This run" shows the pencil as it is now. In the table, x and y are the mean if the arm has stopped several times.
- **Distance from the expected point:** from the pencil to the place that the program has calculated, in millimetres. For several stops
  it is the distance of their mean.
- **Spread of the dots:** the usual distance of the dots from their mean. Exactly: square all distances, take the mean, take the root.
- **Gap:** from the pencil to the target. The loop does not measure it, it calculates it. If your own function is not right yet,
  "Gap that the loop calculates" is a different number, and the loop can stop although the pencil is far away.
- **Round:** one improvement by the loop. Round 0 is the start. **Step size** (`STEP`): how strongly one round turns the joints.
- The loop uses `ANGLES` (its start), `LINKS`, `AXES`, `TARGET`, `STEP` and `WALK`. It calculates with exact joints: `MISTAKE`, `TREMBLE`,
  `READINGS` and `TRIES` change nothing when `SEARCH = True`.

## Seven experiments

Write down your guess before you press Run. The buttons of the panel set everything. If you change the program by hand: **set all other
values back first**, for every line of this table. As delivered they are `ANGLES = (0, 90)`, `LINKS = (20, 15)`, `AXES = 0`, `MISTAKE = (0, 0)`,
`TREMBLE = 0.0`, `READINGS = 1`, `TRIES = 1`, `SEARCH = False`, `TARGET = (10, 20)`, `STEP = 3.0`, `WALK = "ours"`.

| No. | Change | Question |
| --- | --- | --- |
| 1 | `ANGLES = (37, 53)` | At which point does the pencil stop? |
| 2 | `ANGLES = (37, 53)`, `AXES = 37` | Only the axes of the paper are turned. Which numbers does the point have now? |
| 3 | `ANGLES = (37, 53)` and `MISTAKE = (1, 0)`, then `MISTAKE = (0, 1)`; then `ANGLES = (37, 0)` and `MISTAKE = (1, 0)` | Which offset moves the pencil further? |
| 4 | `ANGLES = (37, 53)`, `TREMBLE = 1.0`, `TRIES = 200`; then also `READINGS = 16` | How much smaller does the spread of the dots become? |
| 5 | `SEARCH = True` and `STEP = 0.3`, then `STEP = 3.0`, then `STEP = 15.0` | What happens with a very large step size? |
| 6 | `SEARCH = True` and `TARGET = (30, 25)`; then `TARGET = (20, 0)` and `ANGLES = (0, 0)` | Does the loop reach these two targets? |
| 7 | `ANGLES = (37, 53)`, `WALK = "mine"` | Can you write the walk of the pencil yourself? |

**Experiment 7:** open `controllers/pencil_arm/my_pencil.py`. The function gets two angles and two lengths and gives back x and y.
As delivered it stops at the elbow. Two short additions, one for x and one for y, bring it to the pencil. Use the name `l2` for the length
and not the number 15. The panel shows under "What the program prints" which of six checks are right: four postures of this arm, and two
of an arm with links of 12 and 9 cm. A hint: in which direction does the second link point, if the shoulder has turned by 37 degrees
and the elbow by another 53?

## What we measured

Own runs with Python 3.8 and 3.15. The calculation is the same on every computer.

| Experiment | Result |
| --- | --- |
| 1. 37° and 53° | The pencil stops at x = 16.0, y = 27.0 cm |
| 2. Axes turned by 37° | The same point is now x = 29.0, y = 12.0 cm |
| 3. Shoulder 1° too far | 5.5 mm from the expected point |
| 3. Elbow 1° too far | 2.6 mm |
| 3. Shoulder 1° too far, arm stretched out | 6.1 mm |
| 4. One reading | Spread of the 200 dots: 6.0 mm. Their mean is 0.6 mm from the expected point |
| 4. Mean of 16 readings | Spread 1.5 mm. Their mean is 0.05 mm from the expected point |
| 5. Small step size (0.3) | Still 1.2 mm from the target after 100 rounds |
| 5. Middle step size (3) | Closer than 1 mm after 9 rounds (0.93 mm), with the angles 22.2° and 102.2° |
| 5. Very large step size (15) | Does not arrive in 100 rounds. Then it is 9.2 cm away |
| 6. Target 39 cm away | After 100 rounds the arm is nearly straight, and 4.1 cm are left |
| 6. Target on the line of the stretched arm | It does not move. 15 cm are left |
| 7. As delivered | The answer is 15 cm from the pencil, 0 of 6 checks are right |

In experiment 4 the program uses random errors, the same ones in every run. We also made 12 runs with other random errors. The spread was
then between 5.4 and 6.6 mm, and with means of 16 readings between 1.5 and 1.7 mm. Other runs can lie outside these values.

**What to take away**

- Two links are two walks, one after the other. The angles add up along the arm, so the second link points at 37° + 53° = 90°.
- The same point has other numbers when the axes are turned. The numbers alone are not yet a place.
- An offset of an angle moves the pencil by the distance between the joint and the pencil, times 0.0175 for each degree: 1.75 cm for each
  degree and each metre. Measure this distance in the posture that you have. With `ANGLES = (0, 180)` the arm is folded, the pencil is
  5 cm from the shoulder and 15 cm from the elbow, and now the elbow matters more: 2.6 mm against 0.9 mm.
- The means of 16 independent readings have about a quarter of the spread, not a sixteenth. A constant offset (experiment 3) would stay.
- The loop needs no formula for the angles. It calculates how the gap changes with a small turn of each joint, and then it turns both joints.
  It does not check whether the new gap is really smaller. With a very large step size it jumps over the target again and again. From this start,
  15 does not arrive. From `ANGLES = (-90, 150)` it does, by luck, after 8 rounds.
- A target that is 39 cm away cannot be reached with 35 cm of arm. At least 4.05 cm are left. The loop comes close to this value (4.06 cm) and
  stops only because 100 rounds are over.
- The stretched arm: a turn of the shoulder makes the gap larger to both sides, a turn of the elbow leaves it the same. Both slopes
  are zero, and the loop stays where it is. Start with the elbow at 1° (`ANGLES = (0, 1)`), and it arrives after 86 rounds.

## What the simulation leaves out

**This exercise calculates positions only. Do not send these angles to a real robot.** A real movement needs a path that was checked for
people and things in the way, limits for angles, speed and acceleration, and suitable safeguards. An emergency stop is an additional
protection. It does not replace any of them.

- The links have no weight and do not bend, the joints have no friction and no stops, and the links may pass over each other.
- The loop jumps from one posture to the next one at once.
- Experiment 4 has no sensor and no motor. We assume that each joint ends exactly as wrong as the mean of its readings. On a real arm that
  stands still, the readings change although the pencil does not move.

## Going further

Each task starts with the delivered values, also in `my_pencil.py` or with your function if all six checks are right.

- **The other answer.** `SEARCH = True`, `STEP = 3.0`, `ANGLES = (90, -45)`. After 48 rounds the pencil is at the same point, but the arm looks
  different: 104.2° and −101.6°. Why are there two answers? A2, part 1 goes on from here.
- **A smaller gap.** `SEARCH = True`, `STEP = 3.0` and again `ANGLES = (0, 90)`. In the program set `CLOSE = 0.01` and `ROUNDS = 300`. How many
  rounds does the loop need now? We counted 176 in place of 9. The reason: a try of one degree moves the pencil by several millimetres. If the
  gap is smaller than that, the try jumps past the target, and the calculated slope is too small. Try with 0.01 degrees, in the lines
  of both slopes (`q1 + 0.01`, `q1 - 0.01`, `q2 + 0.01`, `q2 - 0.01`, and divide by 0.02). Then it is 18. Set `CLOSE` back to 0.1 and `ROUNDS` to 100
  at the end, because the buttons of the experiments do not do this.

---
Program and page written for this course. You may change and reuse them freely.
