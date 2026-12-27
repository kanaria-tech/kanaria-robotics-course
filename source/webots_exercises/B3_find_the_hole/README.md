# B3: Find the hole

Introduction to Robotics, exercise for lecture B3. Not collected, not graded.

A hand tries 20 times to put a pin into a hole. A camera reports where the hole is, each time with another error. So the hand has to
feel its way. There is only one pin and one hole. They are used again for each of the 20 tries, and we count the tries as 20 pins.

**Only for the simulation.** This program is not made for a real robot. See "Not for a real robot" below.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

In this run the hand does not search. It presses each pin on the block, only at the place that the camera reported.
The camera is typically 2 mm wrong to the right or left, and 2 mm to the front or back. A pin that rests on the block drops into the
hole if the middle of the hole is not more than about 1 mm away. **How many of the 20 pins go in?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/find_the_hole.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The hand presses the pin on a block, at the place that the camera reported.
   At the end the console prints how many of the 20 pins are in, the time for each pin, and the largest force sideways.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the way of the tip, seen from above, and the depth of the pin over the time.
  The middle of the map is always the place that the camera reported. Each circle is a hole, seen from this place.
  Filled (green): the pin is in. Empty (grey): not found in this look. With an x (violet): the pin is stuck. The size of the circles, 1 mm, is about the
  distance at which a resting pin still drops in. If the camera may look again, a pin can have several circles, one for each look.
- **Results:** every finished run becomes a line of the table. The table counts pins, not looks. You can compare the curves and
  download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/find_hole/find_hole.py`. The values at the top are the same as in the panel, and the function
`spiral(way)` is three lines long. You can also change the values there: save the file and reset the simulation.
The panel replaces them only until you close Webots, and it never changes your file.

`LUCK` is the number of a set of camera errors. The same number always gives the same first look at each of the 20 pins, whatever the
other values are. So you can compare two settings pin by pin.

## What the robot knows

- **Where its hand is.** Exactly.
- **Roughly where the hole is.** The error of the camera has a standard deviation of 2 mm to the right or left, and of 2 mm to the front
  or back. So about 4 of 100 holes lie more than 5 mm away from the reported place.
- **How deep the pin is.** This is all that the search uses to find the hole.
- **How the block pushes on the pin.** The program uses it at the first touch and at the bottom of the hole.

The search does not know how crooked the pin sits in the hand (`TILT`). Only the simulated motors of the wrist use the angle, to hold the pin.

The pin is 20 mm thick, its edge is rounded by 1 mm. The hole is 20.6 mm wide and 30 mm deep. The hand has a mass of 5 kg with the pin.
Sideways it is a spring: force = stiffness x error. Downwards it presses with a fixed force.

| Word | Rule in the program |
| --- | --- |
| touch | the block pushes up with more than half of the pressing force, and the pin has nearly stopped (less than 2 mm/s) |
| found | the pin is at least 2 mm deep |
| in | deeper than 29.5 mm, and the block pushes up with more than half of the pressing force |
| stuck | found, but less than 0.2 mm deeper in 0.7 s, or not at the bottom after 5 s |
| not found | the search is over, and the pin is less than 2 mm deep |

"In" is a good sign, not a proof: the program does not know which part of the block pushes. And a pin that sinks very slowly is called stuck, too.

After each try the program takes the pressing force away and pulls the pin out. The fingers never open. It never pulls harder than 8 N while
the pin is in the hole. If the pin is not out after 3 seconds, or if the hand feels no block, the program stops. The hand holds its place with little
force, and the console says why. Then there is no result, because the test is not complete.

## Nine experiments

1. Write down what you expect, before you start the run.
2. The buttons of the panel set all eleven values. If you change the program instead, put the other values back between two experiments.
3. Experiments 3 to 8 all start from experiment 2. Change only the values in the table.
4. To test whether a difference is real, use "Your own values": run both settings with the same `LUCK` numbers, for example 1 to 5.
5. Compare the number of pins, the time for each pin and the largest force sideways.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | The camera is a few millimetres wrong. How many of 20 pins go in? |
| 2 | `PATTERN = "spiral"` | And if the hand searches on a spiral? |
| 3 | spiral, `LINE_DISTANCE = 0.5`, then `3.0` | What do narrow lines cost, and what do wide lines cost? |
| 4 | spiral, `SPEED = 60` | The same, only sooner? |
| 5 | spiral, `PRESS = 3`, then `50` | Is it better to press gently or hard? |
| 6 | spiral, `STIFFNESS = 500`, then `20000` | Is a soft or a stiff hand better? |
| 7 | spiral, `TILT = 4.0`, three values of `WRIST` | Which wrist gets a crooked pin in? |
| 8 | spiral, `CAMERA_ERROR = 4.0`, then also `RADIUS = 10.0` or `LOOKS = 3` | Search farther, or look again? |
| 9 | Your own values, or `my_pattern()` | See the race |

**The race:** who gets at least 19 of 20 pins in, in the shortest time for each pin?

- The task is the same for everybody: `CAMERA_ERROR = 2.0`, `TILT = 0.0`, `WRIST = "stiff"`, `LOOKS = 1`.
- You choose `PATTERN`, `LINE_DISTANCE`, `SPEED`, `PRESS`, `STIFFNESS` and `RADIUS`, or you write `my_pattern()`.
- What counts is the mean of ten sets: first at least 19.0 pins, then the shortest time. One good set can be luck.
- Find your values with `LUCK` 1 to 10. Then test them once with `LUCK` 11 to 20. These sets had no influence on your choice, so only this second
  mean counts.

## What we measured

Webots R2027a, ten sets of 20 pins for each line (`LUCK` 1 to 10). In brackets: the worst and the best set.
The time is that of a whole cycle: from the look of the camera until the hand is up again. Small differences on your computer are normal.

**The force** needs care. The program calculates the push of the block as a mean over 0.02 s and keeps the largest value of each set. The table
shows the mean of these ten values, and in brackets the largest one. A push that is shorter than 0.02 s can be much higher.

| Experiment | In, of 20 | Time for each pin | Largest force sideways |
| --- | --- | --- | --- |
| 1. No search | 3.2 (0 to 8) | 1.5 s | 5 N (6 N) |
| 2. Spiral | 18.6 (17 to 20) | 2.5 s | 18 N (28 N) |
| 3. Lines 0.5 mm apart | 19.5 (19 to 20) | 3.7 s | 21 N (30 N) |
| 3. Lines 3 mm apart | 11.5 (9 to 14) | 2.1 s | 15 N (22 N) |
| 4. 60 mm/s | 11.6 (7 to 16) | 1.9 s | 39 N (44 N) |
| 5. Pressing with 3 N | 13.0 (9 to 15) | 3.3 s | 35 N (46 N) |
| 5. Pressing with 50 N | 14.1 (11 to 18) | 2.9 s | 21 N (26 N) |
| 6. Stiffness 500 N/m | 5.0 (1 to 9) | 3.2 s | 4 N (6 N) |
| 6. Stiffness 20,000 N/m | 17.4 (15 to 19) | 2.5 s | 74 N (137 N) |
| 7. Pin 4° crooked, stiff wrist | **0**, 18.6 stuck about 10 mm deep | 2.6 s | 22 N (43 N) |
| 7. ... wrist soft, turns at the hand | **0**, 13.1 not found, 6.9 stuck | 3.0 s | 9 N (12 N) |
| 7. ... wrist soft, turns at the tip | 18.6 (17 to 20) | 2.6 s | 22 N (46 N) |
| 8. Camera error 4 mm, one look | 10.3 (5 to 15) | 3.1 s | 16 N (21 N) |
| 8. ... search up to 10 mm | 19.1 (18 to 20) | 4.9 s | 17 N (25 N) |
| 8. ... up to three looks | 17.9 (16 to 19) | 5.1 s | 19 N (30 N) |
| Extra: one search up to 8.5 mm | 17.5 (15 to 20) | 4.6 s | 17 N (25 N) |

Experiment 8 compares three complete plans, and they differ in two things: the way up and down for a new look, and the longest way of the search.
Three searches up to 5 mm may last 7.9 s together, one search up to 10 mm may last 10.5 s. The extra line is fairer: one search up to 8.5 mm has
nearly the same longest way as three searches up to 5 mm (151 and 157 mm).

**Our best values in the race**, both with `PATTERN = "spiral"`, `LINE_DISTANCE = 1.5` and `RADIUS = 6.0`. We tried only eight combinations.

| Values | Sets 1 to 10 | Sets 11 to 20 | Largest force sideways, all 20 sets |
| --- | --- | --- | --- |
| `SPEED = 40`, `PRESS = 30`, `STIFFNESS = 20000` | 19.4 pins, 2.01 s | 19.5 pins, 1.91 s | 67 N (118 N) |
| `SPEED = 30`, `PRESS = 20`, `STIFFNESS = 10000` | 19.7 pins, 2.21 s | 19.7 pins, 2.14 s | 38 N (81 N) |

Neither of them is good for a real robot. Look at the forces: what would you have to measure and to limit there?

**What to take away**

- A camera that is 2 mm wrong is not enough for a play of 0.6 mm. The search with touch closes the gap.
- The lines must be closer than the width of the target (about 2 mm), and the pin needs time to drop. This gives a speed limit.
- A soft hand stays behind its plan: friction / stiffness = 3 N / 500 N/m = about 6 mm. The plan ends at 5 mm, so the pin hardly moves.
  With a very stiff hand the force sideways becomes large when a pin gets caught at the rim of the hole and the plan runs on.
- A crooked pin touches both walls and gets stuck. More force does not help. A wrist that lets it turn **about its tip** does.
- Trying again helps if something changes: a new picture, or a longer way.

## What is left out

- The pin is fixed in the hand. In real fingers it can slip and turn (lecture B3.3).
- The hand is one mass on springs. An arm has joints, friction in the joints and a longer delay.
- The program brakes every movement of the hand, so that it does not swing. This also holds the pin back: at 20 mm/s it is about
  1.6 mm behind its plan, and only 0.6 mm of this come from friction. A better controller brakes only what differs from the plan.
- Depth and force have no noise. The force is calculated from the forces of the motors and the movement of the hand (mean of 0.02 s).
  In free air it shows less than 0.03 N on average, and up to 2.5 N for a moment when the hand starts suddenly. Pin and block are hard and clean.
- The program has no limit for the force sideways or for the whole time, and it does not try again after a jam.
- The friction is 0.24 along the two axes and 0.34 on the diagonals, and 0.31 as the mean over all directions of a movement: Webots limits it along
  each axis separately. So the soft hand of 500 N/m begins to move the pin when its plan is 4.8 mm (along an axis) to 6.8 mm (on a diagonal) ahead.
- The hole is built from 24 flat walls. So a crooked pin stops up to 2 mm deeper than in a really round hole.

We changed the time step, the softness of the contact, the number of walls and the friction, and we wrote a second program without Webots.
In all these tests no search was worst, then the soft hand, then the fast search, and the spiral was best. The numbers changed: with half the
friction the soft hand found 9.2 pins and not 3.0. Results that are close to each other can change places (slide B3.G24).

## Not for a real robot

Do not use this program on a real robot, also not with a small force. These things are missing:

- The pressing force is not a limit for the other forces. In our worst run the push sideways was 137 N, as a mean over 0.02 s.
- It does not check its sensors and motors. A wrong value moves the hand to a wrong place.
- It does not know whether a person is near.
- It has no emergency stop, and nobody has tested it for safety. An emergency stop alone would not be enough: during a test nobody is
  within reach of the robot.

A question for you: which measurements, limits and protective functions would a program for a real robot need, before it moves for the first time?

## Going further

- Write `my_pattern(way)`: a square that grows, a star, a zigzag line. Can you beat the spiral? Then choose "My own" in the panel, or write
  `PATTERN = "mine"`. `way` grows from 0 to `MY_WAY` (60 mm). Return x and y in millimetres, seen from the reported place, as `spiral()` does.
  Begin near 0, 0, because the pin starts there. Do not jump: the spring turns a jump of 5 mm into a push of 25 N.
- Let the goal run ahead of the pin by the friction divided by the stiffness, in the direction of the movement. Does the soft hand find more holes?
- Shake a stuck pin: the spiral has ended when the pin is 2 mm deep, so you have to change `push_in()` in `tools.py`. Add a small fast circle to the place
  `x, y` (in metres) in the loop, and tilt the pin by 4°. Do more pins reach the bottom?
- Let the plan wait for the pin: when the pin begins to sink (`hand.depth > 0.2`), let `way` grow ten times more slowly. With a stiff hand of 20,000 N/m
  we got 19.1 pins and 14 N in this way, and without it 17.4 pins and 74 N (means of ten sets). Can you say why?
  Test both with several sets: in the first set both programs put 19 pins in.
- Use the force: `hand.side` is the size of the push of the block sideways, `hand.force_x` and `hand.force_y` are its parts to the right and to the back,
  with their signs (all in newtons, mean over 0.02 s). At which value would you stop the search? Can the direction tell you where the hole is?

---
World and program written for this course. You may change and reuse them freely.
