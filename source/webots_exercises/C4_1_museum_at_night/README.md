# C4, part 1: The museum at night

Introduction to Robotics, exercise for lecture C4, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A guard robot drives one round of 16 m through a small museum and calculates where it is. Its wheels count 2% too much, and they turn
1.2° per metre to one side. In this run everything is switched on: the laser corrects the wheels, and at the end the robot recognises its start.
**How large is the error of the calculated place at the end of the round: smaller than 10 cm, 10 to 50 cm, or larger than 50 cm?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other package is needed.
2. In Webots: File > Open World, then choose `worlds/museum_at_night.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A guard robot drives one round through a small museum of 8 x 6 m. It has no map.
   The board in the Webots window shows the map that it draws while it drives: white is free, black is wall, dark means: not enough evidence yet.
   The orange line is the way that the robot calculates.
4. Watch the last corner. The robot recognises its start and says "I know this place". Then it repairs the whole round and draws the map again.
5. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

One round takes about 45 seconds.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the museum from above, with the real way (teal) and the way that the robot calculates (orange). At the end the map of the robot
  appears on the real walls (grey): right wall squares are black (white on a dark page), wrong ones amber. Below stands the error of the place.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/night_guard/night_guard.py`. The seven values at the top are the same as in the panel. You can also change them
there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

## What happens in the program

```
wheels() --> first guess --> match() --> pose --> add_scan() --> map
                               ^                      |
                      the scan before         update(): +HIT or -MISS

back at the start?  match() with the first scan --> share_the_error() --> draw the map again
```

`match()` is the front end of a SLAM program, `share_the_error()` is a very small back end. Both are in `tools.py`. Read them.

## Six experiments

Write down what you expect before each run. The panel sets everything that an experiment needs. If you change the program instead, set the
values back before the next experiment: `True`, `True`, `0.05`, `0.85`, `0.40`, `False`, `4`.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | How large is the error of the calculated place at the end of the round? |
| 2 | `CLOSE_LOOP = False` | The robot does not recognise its start. Can you see the difference in the map? |
| 3 | `MATCH = False` and `CLOSE_LOOP = False` | Only the wheels. Where does the map go wrong first? |
| 4 | `MATCH = False` | Only the wheels, but the robot recognises its start. Can the loop alone save the map? |
| 5 | `VISITOR = True`, then also `MISS = 0.05` | Somebody walks in front of the robot. When does the visitor stay in the map as a ghost? |
| 6 | `MISS = 1.5`, then only `CELL = 0.20` | A passing beam counts more than a hit. Then: squares of 20 cm. What happens to the walls? |

## What we measured

Webots R2027a. The random errors are the same in every run with the same `SEED`, so you get nearly the same numbers.
A wall square is "wrong" if its middle is more than 13.5 cm away from every real wall and thing (24 cm with squares of 20 cm).
The average error belongs to the last version of the way: after the loop it is the repaired one. The curve in the panel shows the error during the drive.

| Experiment | Loop closed | Error at the end | Average error on the way | Wall squares | Wrong ones |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered | yes | 3 cm, 0.4° | 3 cm | 1,528 | none |
| 2. Without the loop | no | 18 cm, 1.9° | 6 cm | 1,535 | 3% |
| 3. Only the wheels | no | 98 cm, 19.4° | 38 cm | 1,423 | 44% |
| 4. Wheels and loop | yes | 51 cm, 1.8° | 28 cm | 1,554 | 44% |
| 5. Visitor, `MISS = 0.40` | yes | 1 cm, 0.2° | 4 cm | 1,530 | 5 squares, 0% |
| 5. Visitor, `MISS = 0.05` | yes | 1 cm, 0.2° | 4 cm | 2,356 | 11% |
| 6. `MISS = 1.5` | yes | 3 cm, 0.4° | 3 cm | 952 | none |
| 6. `CELL = 0.20` | yes | 3 cm, 0.4° | 3 cm | 392 | none |

- **Experiment 2** looks harmless. But a door of 80 cm leaves a robot of 50 cm only 15 cm on each side. With an error of 18 cm
  the robot could touch the frame, if more than 15 cm of the error point to the side. (We measured the end of the round, not a door.)
- **Experiment 3.** The wheels count 2% too much and turn 1.2° per metre too far to the left. The error of the direction grows,
  and with it every new metre goes farther beside the right way.
- **Experiment 4.** The loop needs a good first guess. With the wheels alone this guess is 74 cm wrong, and the scan snaps into a wrong place.
  The program does not check this and says "loop closed". And even a perfect end does not repair the scans in the middle.
  In the panel you can read the 74 cm from the curve, just before it jumps.
- **Experiment 5.** The visitor does not disturb the matching much, because most beams still hit walls. With `MISS = 0.40` the beams that pass later
  take the points of the visitor away again. With 0.05 they are too weak. Without the visitor, `MISS = 0.05` gives almost no wrong squares
  (4 of 2,134). So almost all of the 253 wrong squares come from the visitor: ghosts at places that he has left,
  and a few squares at the place where he stands at the end.
  The 5 wrong squares of the first run are at this last place, in front of the robot.
- **Experiment 6.** With `MISS = 1.5` one passing beam takes away more than one hit gives. Beams that pass close to a wall delete some of its
  squares, most of all at the door posts, which the laser sees at a flat angle. The walls get thinner and get small holes, and more than a third of
  the wall squares is gone. With squares of 20 cm the map needs 1,600 instead of 25,000 bytes, and the door posts get thick.

**What is luck here?** We repeated the experiments with ten other values of `SEED`. Experiments 1, 5 and 6 always tell the same story: 0 to 5 cm at the end,
0 to 5 wrong wall squares, and with the visitor and `MISS = 0.05` 10 or 11% wrong ones.
Experiment 2 depends on luck: 1 to 39 cm at the end, and between 0 and 23% of the wall squares are wrong. Experiment 3: 72 to 112 cm.
In experiment 4 the scan sometimes finds the right place by luck, and then the map is good (less than 10% of the wall squares are wrong):
in 2 of our 10 rounds, and in 15 of 100 rounds that we calculated without Webots.

**What to take away.** Good steps first, then the loop. A map can look right and still be wrong.

## The map file

After every round the program writes `museum.pgm` and `museum.yaml` into the folder `controllers/night_guard`. These are the two files that Nav2 reads
(lecture C4.3). A square with more than 0.6 points is black, one with less than -0.6 is white. Grey means: not enough evidence yet. No beam came there, or
too few: one passing beam takes away only 0.40 points. The board in the Webots window is less careful and shows a square as free or wall from 0.3 points on.
The two limits in `museum.yaml` belong to the picture, not to the points: they tell Nav2 how light a pixel must be for "free" (`free_thresh`) and how dark
for "wall" (`occupied_thresh`).
The picture shows the museum and at least 50 cm around it. Open it in a paint program (GIMP, Paint.NET, Preview). Remove a ghost, or close a
door with a black line.
This is how people repair maps.

## What the simulation leaves out

- The robot avoids nothing. The program moves it along a fixed path, so that all experiments drive exactly the same way.
- The laser of Webots is almost perfect. The program uses 120 beams with a range of 3.5 m and adds a random error of 3 cm.
- The program also adds the error of the wheels: 2% too much, 1.2° per metre to one side, and a little noise.
- `share_the_error()` gives every step the same small part of the error. Real programs solve an optimisation problem and trust good measurements more.
- The loop is closed once, when the robot calculates that it is less than 1.2 m from its start, and the program accepts the match without a check.
  A real program compares the two scans once more and refuses a bad match. A larger building needs a way to recognise places.

## Going further

- Take fewer scans: experiment 2 with `guard.drive(0.5)` instead of `guard.drive(0.25)`. Does the error at the end become larger or smaller?
  In 40 rounds without Webots the middle value was 13 cm with 0.25 m, 7 cm with 0.5 m, and 6 cm with 1 m. Why? How many small errors are added up?
- Between `MISS = 0.05` and 0.40: from which value on does the visitor disappear? And what happens to the number of wall squares at the same time?
  Which value would you take for a building in which chairs move every day?
- Read the map file with your own program: open `museum.pgm` with `"rb"`, read three lines (the last one is `255`), then one byte for each pixel,
  180 columns and 140 rows with `CELL = 0.05`. The first row is the top of the picture. At which place in the museum is the middle of the pixel in column 58
  and row 46, both counted from 0, the row from below? Is it a wall? The lecture (C4.3) has the formula. We got (2.425 m, 1.825 m), and it is black.

---
World and program written for this course. You may change and reuse them freely.
