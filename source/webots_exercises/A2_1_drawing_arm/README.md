# A2, part 1: Teach an arm to draw

Introduction to Robotics, exercise for lecture A2, part 1. Not collected, not graded.

## Before you open the world: one guess

The first run starts by itself. An arm with two motors draws a heart, 16 cm wide, in 20 seconds. In every time step the program tells the motors
where the pen has to be, and the motors always arrive a little late. How far is the pen from its plan at most: 0.1 mm, 1 mm or 1 cm?
Write it down before you open the world.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as for exercise A1.
2. In Webots: File > Open World, then choose `worlds/drawing_arm.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The arm moves to its start point and draws a heart in 20 seconds.
   At the end the console prints how far the pen was from the plan. Compare it with your guess.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The arm has two joints. The links are 0.20 m and 0.15 m long: it is the arm of the lecture at half its size.
The small squares on the paper are 1 cm, the large ones 5 cm.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the paper from above with the plan (thick and grey), the pen as somebody sees it from outside (violet, like the ink), and the pen as
  the program computes it (teal). Below it the distance between plan and pen. The first 2 seconds are the way to the start point.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/draw/draw.py`. The five values at the top are the same as in the panel. You can also change them there:
save the file and reload the world (File > Reload World). The panel replaces them only until you close Webots, and it never changes your file.
The program contains only what was in the lecture: `fk` (forward kinematics), `ik` (inverse kinematics) and a curve, `drawing`.

## What the result says

- **Largest distance, by the program:** in every time step the program reads the two joint sensors, computes the place of the pen with `fk` and
  its own link lengths `L1` and `L2`, and compares it with the place where the plan is at this moment. The result is the largest of these distances.
- **Largest distance, from outside:** the same with the place where the pen really is, as a camera above the table would measure it.
- **Points without an answer:** for these points `ik` finds no angles with the lengths `L1` and `L2` in the program. The pen is lifted and waits. They do not
  count for the two distances. With wrong lengths `ik` can also refuse points that the real arm reaches, or accept points that it does not reach.
- **Fastest joint while drawing:** the motors can do 3 rad/s.

A pen that is late, but on the right line, has a distance, too.

## Five experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing, then `ELBOW = -1` | What changes: the arm, the drawing, or both? |
| 2 | `CENTRE = (0.30, 0.0)` | The drawing moves 8 cm away from the arm. Which part of the heart gets lost? |
| 3 | `SECONDS = 5`, then `2`, then `1` | When does the heart lose its shape? |
| 4 | `L1 = 0.21` (the real link stays 0.20 m) | What distance will the program compute, and what will you see on the paper? |
| 5 | Write your own picture into `drawing(s)` | Will a letter, a star or a flower fit into the reach of the arm? |

Before each experiment go back to the values as delivered. The buttons of the panel do this for you, also if you have changed the values in the file.

**Your own picture (5).** `drawing(s)` gets a number `s` that goes from 0 at the start to 1 at the end. It gives back a point `(x, y)` in metres,
seen from the shoulder: x is forwards, y is to the left. The arm reaches points between 5 cm and 35 cm from the shoulder.
The pen draws one line and is not lifted between two letters. Save the file, press **Back to the values in the program** and then **Run with these values**.
This version draws the letter N with three straight lines. Change the corners, and you have your own letter:

```python
def drawing(s):
    corners = [(0.15, 0.06), (0.30, 0.06), (0.15, -0.06), (0.30, -0.06)]     # the letter N, drawn in one line
    k = min(int(s * (len(corners) - 1)), len(corners) - 2)                   # on which of the lines are we?
    part = s * (len(corners) - 1) - k                                        # 0 at the start of this line, 1 at its end
    (xa, ya), (xb, yb) = corners[k], corners[k + 1]
    return xa + part * (xb - xa), ya + part * (yb - ya)
```

Stay in front of the shoulder (x above 0). Where a drawing crosses the line straight behind the shoulder, `atan2` jumps by a full turn, and the arm swings around once.

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | By the program | From outside | Without an answer | Fastest joint |
| --- | --- | --- | --- | --- |
| 1. As delivered | 1.0 mm | 1.0 mm | 0% | 0.3 rad/s |
| 1. The other elbow | 1.0 mm | 1.0 mm | 0% | 0.3 rad/s |
| 2. Drawing 8 cm further away | 60.0 mm | 60.0 mm | 23.36% (292 of 1,250) | 3.0 rad/s |
| 3. In 5 s | 3.8 mm | 3.8 mm | 0% | 1.0 rad/s |
| 3. In 2 s | 9.5 mm | 9.6 mm | 0% | 2.5 rad/s |
| 3. In 1 s | 53.9 mm | 54.3 mm | 0% | 3.0 rad/s |
| 4. Wrong length in the program | 1.0 mm | **10.7 mm** | 0% | 0.2 rad/s |

- **Experiment 1.** Both answers of the inverse kinematics put the pen on the same points. Only the arm looks different.
- **Experiment 2.** The arm reaches 0.20 + 0.15 = 0.35 m from the shoulder and no further. The two round ends of the heart are cut off. They go
  at most 12 mm beyond the edge. The 60 mm come from another moment: the pen waits at the edge, and when the plan comes back into reach, it is already 60 mm further on.
- **Experiment 3.** Most of the distance is delay: the pen is on the right line, but late. In the run with 2 seconds it is never more than 0.3 mm beside
  the line of the heart, so the drawing looks good. With 1 second the joints reach their top speed of 3 rad/s. Now the pen is up to 18 mm beside the line, and the shape is lost.
- **Experiment 4.** The program computes 1.0 mm, as before, but the whole heart is about 10 mm out of place. The program uses the same wrong length
  for the plan and for the check, so the two mistakes cancel. Only a measurement that does not use this length can find them.
  This is why robot arms are calibrated with a separate measuring device.

## What the simulation leaves out

The joint sensors have no errors, the links do not bend, and the pen needs no force on the paper. The links can pass through each other and through the pen,
so close to the shoulder this arm can draw where a real one would hit itself. The view from outside is exact. A real camera has errors, too.

**Do not use this program for a real arm.** It sends each angle to the motors without a check. In experiment 2 the pen jumps with more than 1 m/s when the plan
comes back. A real program checks the whole path before the start: reach, joint limits, speed and collisions. Separate protection keeps people away from the
moving arm. Before anybody touches a real arm: arm down on a support, power disconnected, checked. An emergency stop is not enough.

## Going further

- **Choose the elbow.** Let the program compute both answers and take the one that is closest to the present posture, `arm.angles()`.
- **Inverse kinematics in small steps.** Keep the first lines of `ik`, which refuse points out of reach, and replace the two formulas for the angles by the
  method from the lecture: ten steps of `q = q + J⁻¹ (target − fk(q))`, where J is the Jacobian. For two joints the inverse of J is a formula with four
  numbers, so you need no extra package. Begin with a bent arm, for example `q = (-0.5, 1.0)`, because for a straight arm J has no inverse.
  For each next point begin with the last answer. This makes a nearby answer likely, but it is no guarantee: compare the new angles with the last ones, and
  return `None` if one of them has changed by more than 0.5 rad. Does it draw the same heart?

---
World and program written for this course. You may change and reuse them freely.
