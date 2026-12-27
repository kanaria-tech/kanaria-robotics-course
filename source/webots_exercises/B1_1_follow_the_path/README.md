# B1, part 1: Follow the path

Introduction to Robotics, exercise for lecture B1, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself. So write your guess down now. The robot steers towards a point 30 cm ahead on the line. On which side
of the line will it be in the bends: on the inside, on the outside, or exactly on the line?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/follow_the_path.wbt`. Nothing is downloaded.
3. The first run, with the values in the program, starts by itself. If the simulation is paused, press play.
   A robot with two driven wheels follows the green line between three shelves. The shelves are only drawn: nothing stops the robot there.
   The board shows the way from above on the left, and the distance from the path on the right.
   At the end the console prints time, average and largest distance from the path.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the robot on the map, and its distance from the line.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/follow/follow.py`. The five values at the top are the same as in the panel, and the function
`pure_pursuit(...)` is three lines long. You can also change the values there: save the file and reset the simulation.
The panel replaces them only until you close Webots, and it never changes your file.

The robot counts as lost when it is more than 30 cm away from the path. The distance is measured from its true position to the nearest
place on the line. The clock stops when the robot crosses the end of the line.

## What the robot knows

- **Where it is.** A perfect map service tells it x, y and heading. But the answer is **0.15 seconds old**, as in many real systems.
- **The path.** 955 points, one every centimetre.
- **What it can do.** Drive forwards and turn. It cannot move sideways.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | On which side of the line will the robot be in the bends? |
| 2 | `LOOKAHEAD = 0.10` | Looking very closely must be more precise. Or not? |
| 3 | `LOOKAHEAD = 0.60` | What happens at the corners? |
| 4 | `SPEED = 1.0` | The same path, only faster |
| 5 | `SPEED = 1.0`, `LOOKAHEAD = 0.15`, `LOOKAHEAD_TIME = 0.3` | Why should the lookahead depend on the speed? |
| 6 | Experiment 4 with `SIDE_LIMIT = 0.5`, then experiment 5 with `SIDE_LIMIT = 0.5` | Does braking before bends save experiment 4? How much time does it cost in experiment 5? |
| 7 | `LOOKAHEAD = 0.10`, `DELAY = 0.0` | Experiment 2 again, but the position is not late any more. What do you expect? |

In experiment 6 compare only runs that differ in one thing: 4 without and with brakes, then 5 without and with brakes.

`SIDE_LIMIT` is a number for planning. The program looks at the bends of the **line** and orders a speed at which the push to the side
would be this large. The robot swings a little around the line, so its real push can be larger for a moment.

**The race:** who finishes fastest without ever being more than 10 cm away from the line?

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Time | Average distance | Largest distance |
| --- | --- | --- | --- |
| 1. As delivered | 23.7 s | 1.0 cm | 4.7 cm |
| 2. Lookahead 0.10 m | **lost** after 18 s | | |
| 3. Lookahead 0.60 m | 22.4 s | 5.0 cm | 21.8 cm |
| 4. Speed 1.0 m/s | **lost** after 6 s | | |
| 5. Speed 1.0 m/s, lookahead 0.15 m + 0.3 s x speed | 9.7 s | 1.5 cm | 6.4 cm |
| 6. As 4, with brakes | 18.6 s | 1.3 cm | 5.4 cm |
| 6. As 5, with brakes | 18.7 s | 1.0 cm | 4.0 cm |
| 7. Lookahead 0.10 m, position without delay | 23.8 s | 0.1 cm | 0.9 cm |

Experiment 5 is also our best result in the race.

**What to take away**

- Looking too close: the robot corrects old errors with full force and swings, more and more. Reason: the position is 0.15 s old.
  Without this delay (experiment 7) the same short lookahead is the most precise one.
- Looking too far: calm, but it cuts the corners, here by up to 22 cm. In this run about 8 cm stay free between the robot and the shelf.
  In experiment 4 the robot would hit a shelf in a real hall, before it is lost.
- A good lookahead is a **time**, not a distance: speed x time, plus a small constant. Begin with about three times the whole delay.
  Here this is 0.15 s for the position and about 0.05 s for the motors. With twice the delay the robot swings for a long time.
- Braking before the bends saves experiment 4. In experiment 5 it costs 9 seconds and makes the robot more exact.

## Going further

- Correct the delay: predict where the robot is now from its last speed and turning rate (three lines in `follow.py`).
- Replace pure pursuit by your own idea, for example steering in proportion to the distance from the path. Can you beat it?

---
World and program written for this course. You may change and reuse them freely.
