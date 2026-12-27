# D2, part 1: Too weak

Introduction to Robotics, exercise for lecture D2, part 1. Not collected, not graded.

It is the arm of lecture A2: 1.2 kg, 0.30 m from the joint. But the motor can do only **2 Nm**, and holding the arm level needs 3.5 Nm.
No line of the program says how to get up. The arm only gets points.

## Before you open the world: a guess

The first run starts by itself. So write your guess down now. One round of practice is six seconds for the arm. How many rounds will it need,
20, 200 or 1,000? And which way will it take to the top?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/too_weak.wbt`. Nothing is downloaded. (If the simulation is paused, press play.)
3. The arm first practises 1,000 rounds in its own small simulation. This takes about one second.
   Then it moves the arm of Webots for 20 seconds, and the console prints a short report.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** first the panel counts the rounds of practice, and the arm in Webots hangs still. Then you see the learned table as a map. Across: the
  angle (down, up, down). Upwards: the speed, 0 in the middle row, and everything faster than 11 rad/s in the last row. Orange: +2 Nm. Violet: -2 Nm.
  Grey: let go. Empty: nothing learned there yet. The dark line is the way of the arm in Webots. Below: the height of the middle of the arm (its
  centre of mass, 30 cm from the joint).
- **Results:** every finished run becomes a line of the table. You can download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/swing_up/swing_up.py`. The seven values at the top are the same as in the panel. You can also change them there: save
the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The complete learning program is `controllers/swing_up/practice.py`, about 80 lines of plain Python.

The window in the 3D view shows the same map. The black square is the arm at this moment. Right of it: how much of an exam of ten seconds
the arm spent at the top, one exam after every 20 rounds of practice.

**Up** means: less than about 30° from the top. **Turns** are counted from the start to the end, and turns to one side and back cancel out: -0.5 or
0.5 is half a turn, from the bottom to the top. 44 is spinning.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (1,000 rounds), then `ROUNDS = 100` and `300` | What does it learn first: to arrive at the top, or to stay there? |
| 2 | `PATIENCE = 0.3` | Going away from the goal costs points now. Does an impatient arm reach the top within 20 seconds? |
| 3 | `CURIOSITY = 0`, then `1` | Does it need random moves? What happens if it makes only random moves? |
| 4 | `FIRST_GUESS = -20`, then also `CURIOSITY = 0` | The table now says that everything unknown is bad. What will the arm do? |
| 5 | `REWARD = "speed"`, then `"top"` | You ask for something else. What do you get? |
| 6 | `BELIEVED_MASS = 0.6`, then `2.0` | It practised with a wrong arm. Does it still stand? |
| 7 | `SEED = 1`, `2`, then `10` | Other random moves in the practice. Will every arm stand? |

The buttons of the experiments use the values of the program **as delivered** for everything that they do not name, also if you have changed
`swing_up.py`. To run your own values, use "Your own values" in the panel, or change the file and reload the world. If you do the experiments
in the file, set the other values back after each one.

In experiment 1 the arm does not only practise less. The learning rate falls from 0.35 to 0.05 within every practice, so in a short practice it falls faster.

## What we measured

Webots R2027a, `SEED = 5`, 20 seconds, December 2026. The last column: the same with twelve values of `SEED` (1 to 12), time at the top.

| Run | First time up | Time at the top | Turns | Twelve arms |
| --- | --- | --- | --- | --- |
| 1. As delivered, 1,000 rounds | 1.4 s | **93%** | -0.5 | eleven 87 to 93%, one 20% |
| 1. `ROUNDS = 100` | never | 0% | -0.2 | 0 to 2% |
| 1. `ROUNDS = 300` | 3.1 s | 47% | +4.4 | 0 to 86%, middle 33% |
| 2. `PATIENCE = 0.3` | never | 0% | -0.1 | never up |
| 3. `CURIOSITY = 0` | 1.9 s | 90% | +0.5 | ten 89 to 92%, two 17 and 68% |
| 3. `CURIOSITY = 1` | 4.0 s | 15% | -48 | 0 to 18% |
| 4. `FIRST_GUESS = -20`, with and without random moves | never | 0% | -0.1 | never up |
| 5. `REWARD = "speed"` | 1.9 s | 18% | +44, it spins | eleven spin (31 to 44 turns), one never gets up |
| 5. `REWARD = "top"` | 2.1 s | 89% | +0.5 | ten 85 to 90%, two 0 and 60% |
| 6. `BELIEVED_MASS = 0.6` | 2.1 s | 90% | +0.5 | eleven 84 to 92%, one never gets up |
| 6. `BELIEVED_MASS = 2.0` | 1.8 s | 24% | +22 | 21 to 93%, middle 62% |
| 7. `SEED = 1`, `2`, `10` | 1.4, 1.6, 1.9 s | 93, 92, **20%** | -0.5, -0.5, +26 | |

The run with 300 rounds is very sensitive. The arm passes the top fast, and the smallest difference decides on which side it falls down. With the same
table and a start that was a few hundredths of a second different, we also measured 26% with 12.4 turns and 29% with 15.5 turns.
On your computer these numbers can differ.

**What to take away**

- The word "swing" is nowhere in the program. The swing is a result, not an instruction.
- The arm does exactly what gives points, also if you did not mean it.
- Curiosity can be built in for free: start with values that are too good (0 is the best possible value here). Every minus point then makes a tried
  move look worse than one that was not tried yet. This does not guarantee that everything is tried.
- One arm is only one arm. Of twelve arms with the same program, one runs through the top again and again, although its last exam in the practice
  was good (86%). The reason is small: the lowest point is the border between two cells of the table. The exam begins in one of them,
  and Webots, 0.0002° away, in the other. There the first move is another one, and so is the whole way. When we started Webots 0.006° on the other
  side, this arm stood, too, for 93% of the time. So train several arms, and test each one from more than one start.
- With a wrong weight the result becomes less certain. With 0.6 kg eleven of twelve arms still stand. They look at the world 20 times per second
  and choose again each time. This probably helps, but we did not test it separately. With 2.0 kg the twelve arms are up for 21 to 93% of the time:
  the result depends on the wrong weight and on the random numbers.
- An exam of the practice has 10 seconds, the test in Webots 20. So the way up takes a larger share of an exam: 86% there is like 93% here.

## What the simulation leaves out

- The motor obeys at once, and the sensor is exact. A real motor needs some milliseconds, and a real sensor has noise.
- The table has cells of 10° and 0.88 rad/s. The arm cannot tell two situations in one cell apart. This is one reason why it trembles at the top,
  and why it sometimes loses a skill for a few rounds: you see holes in the green curve on the display.
- The arm practises in a second, simpler simulation, ten lines of physics. The step from there to Webots is small. The step to a real arm is larger.
- Nothing is in the way, no cable gets twisted, and the motor never gets hot. A real arm must not turn 44 times. So all this stays in the simulation.

## Going further

- **More moves.** In `practice.py` write `MOVES = (-2.0, -1.0, 0.0, 1.0, 2.0)`. The program runs with it as it is. On the map orange is then every
  push with + and violet every push with -; the colours do not show how strong the push is. Is the arm better, or does it only learn more slowly?
- **Another goal.** Holding the arm still at an angle from the bottom needs 3.5 Nm times the sine of this angle. The arm has only -2, 0 and 2 Nm.
  At which angles can it stand still? Near which other angles can it stay if it changes between the pushes? Choose one, for example 20° from the
  bottom, and a permitted error, for example 5°. Then change two functions in `practice.py`. `points()` gets the kind of reward, the angle and the
  speed, and returns the points of this moment: 0 at the goal, less the further away the arm is, never below -1. `is_up()` gets the angle and says
  whether the arm is near enough to the goal. (An angle of -1.57 is the bottom, and every full turn adds 6.28.) In our own test of the practice
  20 of 20 arms stayed between 18° and 23°. The panel still says "up", but it now means "at the goal".
- **Step by step.** Practise with a light arm first and keep the table. In `swing_up.py`, set `ROUNDS = 900` at the top and replace the line with
  `practise` by these lines:

  ```python
  curve = []
  for i, kg in enumerate((0.6, 0.9, 1.2)):
      tell = lambda n, rounds, before=300 * i: screen.practice(before + n, ROUNDS)
      curve = curve[:-1] + practise(table, 300, CURIOSITY, PATIENCE, REWARD, kg, SEED + 100 * i, tell)
  ```

  The exams of each part use the weight of this part. Is this better than the same loop with `(1.2, 1.2, 1.2)`? Try several values of `SEED`
  before you answer.
- **A late sensor.** In our first version the speed was measured over the last 50 ms and not over 2 ms. Write in `swing_up.py`, inside of the `if`:
  `speed = (angle - last) / 0.05` and `last = angle` (and `last = old` before the loop). Compare the time at the top for some values of `SEED`.

---
World and program written for this course. You may change and reuse them freely.
