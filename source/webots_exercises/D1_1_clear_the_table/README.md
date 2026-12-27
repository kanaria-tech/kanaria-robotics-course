# D1, part 1: Clear the table

Introduction to Robotics, exercise for lecture D1, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is the first run of experiment 1. So take a pencil now.

There are seven things on the table: a milk carton, a tin can, a ball, a sugar box, two cubes that stand 12 mm apart, and a bank card, 4 mm thick.
A depth camera takes **one** picture. The program finds the table and takes away everything that is closer to it than `TOLERANCE` (10 mm).
Then space is cut into small cubes with the side `GAP` (15 mm), and points in neighbouring cubes become one group: narrow gaps are closed.
A suction arm comes down from above, once for each group. It touches the mean of all points of the group and carries what it holds into the box.

1. Which of the seven things becomes a group of its own?
2. Which one is touched in a good place?
3. **How many of the seven get into the box?** Write down the number.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/clear_the_table.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The arm comes down once for each group that the program has found. At the end the console
   prints one line for each group. Compare with your guess.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** a map of the table. Grey: where the things really are. Coloured dots: the groups that the program found.
  Black crosses: where the arm came down.
- **Results:** every finished run becomes a line of the table. You can download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/find/find.py`. The seven values at the top are the same as in the panel, and the functions `find_table`,
`group` and `where_to_touch` have together about 40 lines. You can also change the values there: save the file and reload the world.
The panel replaces them only until you close Webots, and it never changes your file. Lengths are in metres: 0.008 is 8 mm.

The window at the top of the 3D view shows the depth picture (near is dark), the groups in the picture, and the same points from above.
Black points were too few for a group. After ten groups the colours begin again, in the panel after five.

## What the program knows

- **One picture.** 160 × 120 = 19,200 distances. 11,938 of them hit the table or a thing on it. The camera hangs in front of the table and
  looks down at an angle, so it sees the tops and the fronts of the things.
- **How the camera hangs.** It looks down by 47°. With this the program calculates a place on the table for each pixel. `TILT_ERROR` makes this
  knowledge wrong: with 1.0 the program calculates with 48°.
- **Not the things.** It does not know how many there are, or what they are.

The simulation knows the things, but uses this only to decide what the arm holds. Our rule: a thing gets into the box if the middle of the suction cup is at least 10 mm inside its edge and the height is right within 12 mm.
The ball is curved: there the cup may be at most 12 mm beside the middle. The place of the cup is read from the sensors of the arm when it stands still.
A thing counts only after the arm has put it down in the box. If the arm stops on the way, the thing is lost.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (`GAP` 0.015), then `GAP = 0.008`, `0.005` and `0.030` | The two cubes stand 12 mm apart. With which gap do they come apart? |
| 2 | `GAP = 0.008` and `TOLERANCE = 0.003`, then `0.001` | The bank card is 4 mm thick. Which tolerance brings more things into the box? |
| 3 | `GAP = 0.008`, `TOLERANCE = 0.003`, `TOP = 0.006` | Only the highest 6 mm of each group count. Which thing is saved by this? |
| 4 | As in 3, with `TRIES = 3`, then `1`, each with `SEED = 1`, `2` and `3` | Few guesses for the table, and other random numbers. How often does it go well? |
| 5 | As in 3, with `TILT_ERROR = 0.5`, `1.0`, `2.0` and `3.0` | The program does not know exactly how the camera hangs. How many degrees of error can you afford? |
| 6 | As in 3, with `SEED = 6`, then also `TRIES = 200` | The bank card is lost. Do more guesses bring it back? |

**In experiment 6 you write code.** The program has only the first step of topic D1.1, the vote. Add the second one at the end of
`find_table`, instead of `return best`: make a list of **all** points (not only every 20th) that are closer to the best plane than `TOLERANCE`,
and return `plane_near(this list)`. This function is in `tools.py`: it gets a list of points and returns the plane that is as close as possible
to all of them. Like `best`, the result is a function that says
how high a point is above the plane. Add `plane_near` to the import at the top. Then run experiment 6 again, and other values of `SEED`.

## What we measured

Webots R2027a. Each line is one run.

| Experiment | Groups | In the box | What happened |
| --- | --- | --- | --- |
| 1. As delivered, gap 15 mm | 5 | 3 of 7 | The cubes are one group, and the arm comes down between them. The ball is touched 19 mm beside its middle. The card belongs to the table |
| 1. Gap 8 mm | 6 | 5 of 7 | The cubes come apart |
| 1. Gap 5 mm | 7 | 5 of 7 | The tin can falls into two groups. The arm comes down twice |
| 1. Gap 30 mm | 5 | 3 of 7 | As with 15 mm |
| 2. Gap 8 mm, tolerance 3 mm | 7 | 6 of 7 | The card appears. Only the ball is lost |
| 2. Gap 8 mm, tolerance 1 mm | 6 | 4 of 7 | Noise of the table is now "above the table" and joins the cubes |
| 3. The same as 2 with 3 mm, and only the highest 6 mm | 7 | **7 of 7** | Touched 2 to 7 mm beside the middle |
| 4. With 3 guesses, random numbers 1, 2, 3 | 8, 7, 5 | 7, 7, 4 of 7 | |
| 4. With 1 guess, random numbers 1, 2, 3 | 7, 5, 5 | 7, **0**, 4 of 7 | |
| 5. Camera angle wrong by 0.5° / 1° / 2° / 3° | 7 each time | 7 / 6 / 4 / **0** of 7 | At 1° the arm touches 11 to 14 mm beside the middle |
| 6. Random numbers 6, with 50 and with 200 guesses | 6 | 6 of 7 | The card is lost both times |
| 6. The same with your second step | 7 | **7 of 7** | |

`TOP = 0.006` alone, without the other two changes, brings 4 of 7.

**How much of this is luck?** The results depend on the guesses for the table and on the noise of the camera. So we repeated the
calculation of the program without the arm, for the same picture, with 1,000 other sets of guesses and the settings of experiment 3:

| Guesses | All seven in the box, only the vote | With the second step (experiment 6) |
| --- | --- | --- |
| 1 | 36% of the runs | 54% |
| 3 | 69% | 87% |
| 10 | 92% | 99.8% |
| 50 | 74% | 100% |
| 200 | 58% | 100% |

- **One lucky run proves nothing.** With the random numbers of the file one guess is enough. But in 24 of 100 runs with
  one guess nothing at all arrives. 81% of the points are on the table, so three random points are all on the table with a chance of
  0.81 × 0.81 × 0.81 = 53%. And if the three lie close together, the noise still tilts the plane.
- **More guesses can be worse.** The vote only counts. A plane that is tilted a little and also collects points of the card gets more votes
  than the right one, and the more guesses there are, the more surely it is found. A tolerance of 3 mm is too close to the 4 mm of the card. The second
  step repairs this. A tolerance of 2 mm does it too: with 50 guesses all 1,000 runs bring seven things.
- **A tolerance of 1 mm is a lottery.** With other noise and other guesses the result was between 2 and 6 of 7. With 2 mm it was 6 of 7 in 199 of 200 runs.
- **The angle of the camera counts, whatever the guesses are.** We repeated experiment 5 with 20 sets of guesses. With 0.5° all seven things arrive
  in 15 runs, with 1° in none, and with 3° no run brings a single thing. In the other direction (`-1.0`) it is less strict: 15 of 20.
  In some of these runs there are only six groups, because the bank card is missing: 4 of 20 with the right angle, and 5, 4, 4 and 8 of 20 with 0.5°, 1°, 2° and 3°.
  This comes from the guesses for the table, as in experiment 4.

**What to take away**

- There is no learning in this program, only three distances: how flat is the table (`TOLERANCE`), how wide is a gap (`GAP`), how high is the top (`TOP`)?
  Each one is a decision about the world, and it fails when the world is different.
- In experiment 5 (random numbers 1) the seven groups look right at all four angles, and still the arm misses. The camera sees well, but the program is wrong about how it hangs. One degree moves
  everything by about 1 cm. This is why topic D1.4 measures where the camera is.

## What the simulation leaves out

- We add noise to the depth picture: 1.5 mm at a distance of 1 m. Real cameras also have holes, flying points at edges, and they see
  almost nothing of glass.
- Air and forces are not calculated. The rule with the 10 mm above decides, and a thing that is held simply moves with the cup.
- Nothing slips and nothing tips over. The arm also moves through things without touching them. A real arm must not come down where the
  program is wrong about the height: it needs a soft cup, a small force, and a sensor that feels the contact.
  This saves the things, but it does not protect people: nobody is within reach of a real arm during a test.
- `GAP` is the side of the small cubes into which the program cuts the space. Neighbouring cubes belong together, also over a corner.
  So points up to 2 × `GAP` apart can end up in one group, and up to about 3.5 × `GAP` across a corner.

## Going further

- Write a better `where_to_touch`: the middle between the smallest and the largest x, and the same for y. With all points or with the top
  only? How far from the middle are the touches now?
- Colour does not exist in this program. Two things that touch each other stay one group for ever. How could a camera picture help?
- Put one more thing on the table: copy a `Solid` in the world file and add a line to `THINGS` in `tools.py`. Which thing breaks your settings first?
- Print the length and the width of each group. Could the program guess which one is the bank card?

---
World and program written for this course. You may change and reuse them freely.
