# C4, part 2: The long corridor

Introduction to Robotics, exercise for lecture C4, part 2. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other package is needed.
2. A cart drives from the left room through a smooth corridor of 12 m into the right room. It has no wheel sensors. It compares every laser scan
   with the one before and adds up the movements. **Write down first:** how long will the corridor be on its map?
3. In Webots: File > Open World, then choose `worlds/long_corridor.wbt`. Nothing is downloaded. If the simulation is paused, press play.
4. The board in the Webots window shows the map that the laser draws. Below it are two rows of marks:
   yellow is the true way, orange is the calculated way. Watch what happens in the corridor.
5. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

One drive takes about 50 seconds.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**. They change the delivered values of the program. If you have
  changed the program yourself, set it back first.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the building from above (grey) with the true way (teal) and the calculated way (orange). At the end the map of the cart appears in black
  (white on a dark page). The plot shows the place along the building, x. The corridor begins at x = 5 m and ends at x = 17 m.
  The third number at the top is the average gap of the pairs. ICP itself knows only this number, not the true place.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/laser_odometry/laser_odometry.py`. The seven values at the top are the same as in the panel. You can also change them
there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

## What happens in the program

```
first guess --> move the new scan --> pair every point with the closest known point
                      ^                              |
                      '---- turn and slide <---- best_move(pairs)          up to 20 times, then the next scan
```

This is ICP, iterative closest point. The function `icp` has 15 lines. Read it.
The cart drives 0.6 m/s, but only 0.3 m/s in the middle of the corridor, as if a cleaner were at work there.

## Six experiments

Write down what you expect before each run: how long will the corridor be on the map? The panel sets everything that an experiment needs.
In the program, keep the changes of the experiment before in numbers 3, 4 and 5, and set everything back before number 6.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | The corridor is 12 m long. How long will it be on the map? |
| 2 | `GUESS = "same as before"` | The cart guesses that it moves as in the step before. What happens where it drives slower? |
| 3 | also `PILLARS = True` | Five pillars, only 18 cm deep. Is that enough? |
| 4 | also `REFERENCE = "map"` | Compare with selected points of all scans so far. Is that better than the last scan? |
| 5 | also `EVERY = 4` | Only one scan in 1.6 seconds. What breaks first? |
| 6 | Only `GUESS = "wheels"`, then also `ROUNDS = 0` | With `ROUNDS = 0` the laser corrects nothing, it only draws the map. Who measures the corridor better? |

## What we measured

Webots R2027a. The random errors are the same in every run with the same `SEED`, so you get nearly the same numbers.
ATE is the absolute error of lecture C4.9: lay both paths on each other as well as possible, then square, average and root of all gaps.
RPE is the relative error: the same for pieces of at least 1 m, in percent of their length. It counts only the place, not the direction.
The gap is the average distance of the pairs after the matching, from all scans in the corridor.

| Experiment | Corridor (true: 12.00 m) | Error at the last scan | ATE | RPE | Gap in the corridor |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered | **2.23 m** | 9.98 m | 3.77 m | 74% | 2.0 cm |
| 2. Same as before | 14.86 m | 2.84 m | 1.32 m | 49% | 3.0 cm |
| 3. Pillars | 9.93 m | 2.17 m | 0.97 m | 35% | 2.9 cm |
| 4. A memory | **10.97 m** | 1.14 m | 0.45 m | 13% | 1.9 cm |
| 5. Fewer scans | 9.52 m | 4.76 m | 1.19 m | 34% | 3.4 cm |
| 6. Wheels and laser | 9.22 m | 2.90 m | 1.30 m | 46% | 2.4 cm |
| 6. Wheels alone | 12.31 m | 3.27 m | 0.30 m | 4% | 3.1 cm |

The last scan is 3 cm before the end of the path, in experiment 5 it is 75 cm.

- **Experiment 1.** In a smooth corridor two scans look the same, wherever the cart stands. "I did not move" fits perfectly. The average gap of the pairs is
  2.0 cm there and 3.5 cm in the rooms, but ten metres get lost in the corridor. A small gap does not mean that the place is right.
- **Experiment 2.** The cart keeps its old speed. When it drives slower in the middle, the laser cannot tell, and the corridor becomes too long.
- **Experiment 3.** Few points on the pillars show the movement, and many points of the smooth walls say "nothing moved". ICP takes the average of all.
- **Experiment 4.** The map does not keep every point: at most 12 in a square of 20 cm, and none closer than 2 cm to another one in this square.
  With the last scan, the small errors of all steps add up. In the map a pillar stays where it was drawn first, and every new scan is
  compared with it. So an error of one step can be repaired in the next one.
- **Experiment 5.** On the fast pieces the cart drives 96 cm between two scans, in the slow middle of the corridor 48 cm. It goes wrong at the start:
  the first step is 96 cm, but the first guess is "I did not move". Most points find a partner that is closer than 60 cm, but it is the wrong one.
  In our run (`SEED = 2`) 1.9 m were lost before the corridor began. In the last bend the scan matched in a wrong direction, 37° beside the true one.
  With ten other values of `SEED` it was 1.0 to 2.2 m and 15 to 36°.
- **Experiment 6.** The laser makes good wheels **worse**, because it says "nothing moved" where it is blind. But look at the error at the last scan of the wheels alone:
  more than 3 m, although the ATE is only 0.30 m. They turn a little too far all the time, and the best fit hides that. One number is never enough.

**What is luck here?** We repeated the experiments with ten other values of `SEED`. The corridor has 2.2 m in experiment 1, 9.3 to 9.9 m in 3, 11.1 to 11.5 m in 4,
9.5 to 10.5 m in 5, 9.4 to 9.7 m and 12.2 to 12.4 m in 6. Experiment 2 has **two** endings. We tried 40 other values: in 29 drives the corridor became too long
(14.8 to 15.6 m), but in 11 drives it had only 3.8 to 5.0 m. There the laser pulled the movement down to zero in the first part of the corridor.
After that, "same as before" means "I stand still". Try `SEED = 8`.

More runs with the values of experiment 4: `MAX_DIST = 0.05` gives an ATE of 1.81 m, `MAX_DIST = 3.0` gives 0.77 m, `ROUNDS = 2` gives 0.45 m.
Without the pillars the corridor has only 6.73 m. Experiment 3 with `GUESS = "none"`: 5.64 m.

## Measure it with evo

The program saves `true.txt` and `estimated.txt` in the folder `controllers/laser_odometry`, in the format of the TUM data set. With the free program evo
(`pip install evo`, it needs Python 3.11 or newer):

```
evo_ape tum true.txt estimated.txt --align
evo_rpe tum true.txt estimated.txt --align --delta 1 --delta_unit m --pairs_from_reference
```

The first command gives the same number as "ATE" in the report, in the line `rmse` (tested with evo 1.38.3). The second one cuts the way into pieces that
follow each other and gives metres. A piece ends at the first scan after 1 m, so it is longer than 1 m: 1.08 to 1.20 m in experiment 1, 1.44 to 1.92 m in
experiment 5. Our report begins a new piece at every scan and gives percent. So these two numbers are different.

## What the simulation leaves out

- The laser of Webots is almost perfect. The program uses 240 beams with a range of 4 m and adds a random error of 1.5 cm.
- The cart stands still during a scan. On a real robot the movement bends the scan. The times in the files count only while the cart drives.
- The cart avoids nothing. The program moves it along a fixed path, so that all experiments drive exactly the same way.
- The wheel values for experiment 6 are made up by the program: 3% too long, 1° per metre to one side, and a random error of 1 cm. The movement to the side is exact.
- ICP is written in its simplest form: from point to point, and all pairs count the same. Many real programs compare points with lines or planes and trust bad pairs less.
- The corridor is made to be difficult. Real corridors have doors, radiators and people. But tunnels, bridges and empty halls are really like this.

## Going further

- Let each sensor speak only about what it knows: the movement **along** the cart from the wheels, sideways and the turn from the laser. Set
  `GUESS = "wheels"`, leave everything else as delivered (`ROUNDS = 20`), and write behind the line `new = icp(...)`:

  ```python
  guess = compose(pose, guesses[GUESS])
  along, side, turn = relative(guess, new)     # what the laser changes, seen from the cart
  new = compose(guess, (0.0, side, turn))
  ```

  We got 0.85 m at the last scan and an ATE of 0.16 m, better than each sensor alone. The corridor has 12.33 m, no better than with the wheels alone.
  Why? And what do you lose with this in a room?
- Find the smallest number of pillars that still works. The list `PLACES` in `tools.py` has the places of the five pillars. To take one away, change its
  second number to -40.
- Let the cart notice by itself that a corridor is smooth: after the matching, move the scan by 20 cm along the cart and calculate the average gap again.
  Do the same across. Compare a room with the corridor. In our test without Webots the gap grew from 3 to 11 cm along in the rooms, but only from 2 to 3 cm in
  the middle of the smooth corridor. Across it grew to 14 cm and 19 cm. With the pillars it is harder: from 3 to 4 cm along. Where do you set the limit?

---
World and program written for this course. You may change and reuse them freely.
