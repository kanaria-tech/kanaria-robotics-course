# B2, part 1: Around the post

Introduction to Robotics, exercise for lecture B2, part 1. Not collected, not graded.

## Before you open the world: one guess

The first run starts by itself. A small arm with two joints and a suction cup has to bring six parts from a grey tray to a teal tray. A post
stands between the trays. The program turns both joints evenly, straight from the start to the goal. It knows nothing about the post.
Write down before you open the world: how many of the six parts arrive? None, some, or all six?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/around_the_post.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. Compare the run with your guess: the display on the left counts the parts.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The joint map

The whole arm is one point on this map: the shoulder angle to the right, the elbow angle up. Grey: here the arm touches the post. With the
planner there is also an amber zone: here the arm is nearer to the post than you allow. Violet: the way that the program has chosen.
Red: what the arm really does. Grey and amber are drawn in squares of 5 degrees, so their borders are not exact. The display in Webots
shows the same map without the amber zone.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the joint map, and the distance between the arm and the post, when it is less than 10 cm.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/pick/pick.py`. The nine values at the top are the same as in the panel. You can also change them there:
save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

| In `pick.py` | As delivered | What it is |
| --- | --- | --- |
| `ROUTE` | "straight" | "straight": both joints turn evenly to the goal. "via": over the point `VIA`. "planner": the program searches a way |
| `ELBOW` | "left" | The side to which the elbow points |
| `VIA` | (36, -100) | A point in between: shoulder and elbow in degrees |
| `MARGIN` | 0.02 m | The planner stays farther away from the post than this |
| `SPEED` | 180 | Speed limit of the joints in degrees per second |
| `WAIT` | 0.25 s | Time between "suction on" and lifting |
| `CAMERA_ERROR` | 0 m | How much the camera is typically wrong (the standard deviation), in x and also in y |
| `SEED` | 7 | Another number: other errors of the same typical size |
| `POST` | (0.40, 0.00) m | Where the post stands. The program tells the planner, too |

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing, then `ELBOW = "right"` | Does the arm pass the post with the other elbow? |
| 2 | `ROUTE = "via"` with (36, -100), (36, -120), (36, -140) | Look at the map: where is the gap? |
| 3 | `ROUTE = "planner"` with `MARGIN` = 0, 0.02, 0.04, 0.05 | What does a safety distance cost? When is there no way any more? |
| 4 | Planner, `SPEED` = 60, 180, 360 | Twice as fast: twice as many parts? |
| 5 | Planner, `WAIT` = 0.18, then 0.10 | How long does the suction cup need? |
| 6 | Planner, `CAMERA_ERROR` = 0.005, then 0.010. Both again with `SEED = 1` | How many parts arrive? The cup may miss the middle by 8 mm |

## Three more

| No. | What to do | Predict first |
| --- | --- | --- |
| 7 | `POST = (0.38, 0.10)`: `ROUTE = "via"` with (36, -120), with (36, -140), then the planner | Which way still works when somebody has moved the post? |
| 8 | Your own values: less than 2.4 s for a part, with six delivered parts. The post stays where it is | Would you allow your smallest distance in a real factory? |
| 9 | Write a check into `pick.py`: planner, `CAMERA_ERROR = 0.010` | Can the robot notice that the cup is empty, and try again? |

For number 9: after `cell.lift()` the value `cell.held` is `None` if the cup holds nothing. Then take a new photo with `cell.look()`, move
to the new place and go down again: up to four attempts for each part, the first one included. Transport only if the cup holds a part.
The first part has the number 0 here, so ask `if cell.held is not None`.

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Delivered | Time for a part | Smallest distance to the post |
| --- | --- | --- | --- |
| 1. As delivered | 0 of 6, six collisions | | |
| 1. `ELBOW = "right"` | 0 of 6, six collisions | | |
| 2. "via" (36, -100) | 0 of 6, six collisions | | |
| 2. "via" (36, -120) | **6 of 6** | 2.64 s | 3 mm |
| 2. "via" (36, -140) | 6 of 6 | 2.86 s | 24 mm |
| 3. Planner, `MARGIN = 0` | 6 of 6 | 2.61 s | less than 1 mm |
| 3. `MARGIN = 0.02` | **6 of 6** | 2.65 s | 21 mm |
| 3. `MARGIN = 0.04` | 6 of 6 | 2.68 s | 40 mm |
| 3. `MARGIN = 0.05` | no way found, the arm does not move | | |
| 4. `SPEED = 60` | 6 of 6 | 4.80 s | 21 mm |
| 4. `SPEED = 360` | 6 of 6 | 2.42 s | 21 mm |
| 5. `WAIT = 0.18` | 6 of 6 | 2.59 s | 21 mm |
| 5. `WAIT = 0.10` | **0 of 6**, all parts stay on the tray | 2.51 s | 21 mm |
| 6. `CAMERA_ERROR = 0.005` | 6 of 6, with `SEED = 1`: 4 of 6 | 2.65 s | 21 mm |
| 6. `CAMERA_ERROR = 0.010` | 3 of 6, with `SEED = 1`: 2 of 6 | 2.65 s, with `SEED = 1`: 2.66 s | 20 mm |
| 7. Post moved, (36, -120) | 2 of 6, four collisions | | |
| 7. Post moved, (36, -140) | 3 of 6, three collisions | | |
| 7. Post moved, planner | **6 of 6** | 2.73 s | 20 mm |

- **Experiment 1.** The other elbow makes another way, but this way hits the post as well.
- **Experiment 3.** Two centimetres of distance cost only 0.04 s, four centimetres 0.07 s. But when the arm turns past the post, its upper
  arm cannot be farther away than 43 mm. So with 5 cm there is no way at all.
- **Experiment 4.** Twice the speed limit saves only 9% of the time. The arm accelerates and brakes nearly all the time, and going down,
  gripping and lifting take as long as before.
- **Experiment 5.** The program goes on as if it held the part. It does not check. In lecture B2.4 you see how a check looks.
- **Experiment 6.** With six parts, luck plays a large role. We calculated 1,000 other series of errors: on average 4.3 of 6 parts arrive
  with 5 mm, and 1.6 of 6 with 10 mm. You can calculate the chance for one part yourself: 1 - exp(-8² / (2 s²)), with the error s in
  millimetres (not 0).

**What to take away.** A correct start and a correct goal are not enough. The whole arm needs a way, and on the joint map the way is easy
to see. The planner needs only 0.01 s more for a part than our best point in between, and it keeps 21 mm instead of 3 mm. When the post
moves, it searches again. But somebody has to tell it where the post is.

## What the simulation leaves out

- The arm follows its path exactly, also over the corners of the path. The program tests the whole way between two time steps. It has no motors
  that can be too weak.
- The faster joint speeds up and brakes with about 900 degrees per second squared along the whole way. At a corner of the way the arm changes its
  direction at once. A real arm has to stop there or to round the corner. We calculated this for `MARGIN = 0.02`: about 3.0 s for a part
  with rounded corners and 3.19 s with stops, instead of 2.65 s.
- Collisions are calculated from the shape of arm and post, not from forces. After a collision the program goes on with the next part.
  A real robot would stop, or something would be broken. Before anybody touches a real arm: arm down on a support, power disconnected,
  checked. An emergency stop is not enough.
- The suction cup is a model: it needs 0.18 s until it holds, it may miss the middle of a part by 8 mm, and it never loses a part on the way.
  A real cup has a pressure sensor. Here the program simply knows whether it holds a part.
- The camera is only a number with a random error. How a real one finds the parts is a topic of lecture D1.

## Going further

- `route()` may return more than one point in between. Can you beat the planner?
- Number 8: with the planner, `SPEED = 360`, `WAIT = 0.18` and `MARGIN = 0` we got 2.33 s, but the arm passes the post at less than 1 mm.
  With `MARGIN = 0.02` it takes 2.36 s and keeps 21 mm. Which one do you take?
- Number 9: with up to four attempts for each part we got 6 of 6 instead of 3 of 6, and 3.51 s for a part. This was luck again: on average
  4.3 of 6 parts arrive. Try other values of `SEED`.

---
World and program written for this course. You may change and reuse them freely.
