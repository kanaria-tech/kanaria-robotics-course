# A5, part 1: The robot with the tall load

Introduction to Robotics, exercise for lecture A5, part 1. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. First fill the table "Before you open the world" with a pencil. Then in Webots: File > Open World, and choose `worlds/tall_load.wbt`.
   Nothing is downloaded. The first run, with the values in the program, starts by itself. If the simulation is paused, press play.
3. The robot lifts its load, drives to the green line and brakes. The board in the simulation shows how far it tilts: teal while it
   drives, red while it brakes.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the tilt over time, and a map of the limit. To the right is the height of the load, upwards the braking. The violet
  curve is the formula, `limit()` in your program. A run that reaches the green line and then stops or falls puts one mark on the map: a
  green circle, the robot stands; an orange square, the back wheels lifted; a red cross, it fell. Other runs are only in the table. The
  map shows only runs with the same `LOAD`, `SHIFT` and `SLOPE`. It does not show the speed: compare runs with different speeds in the
  table.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/brake/brake.py`. The six values at the top are the same as in the panel. You can also change them there: save
the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

| In the program | Start value | What it is |
| --- | --- | --- |
| `HEIGHT` | 0.8 | m, the middle of the load above the ground |
| `LOAD` | 5.0 | kg |
| `SHIFT` | 0.0 | m, the load is moved forwards; minus: backwards |
| `SPEED` | 1.5 | m/s at the green line. From 2.1 m/s on the line moves further away, so that the robot can reach its speed |
| `BRAKE` | 3.0 | m/s², how fast the program slows down the wheels. This is an order: the robot itself can brake less |
| `SLOPE` | 0 | degrees, the track goes downhill; minus: uphill |

## The robot

| | |
| --- | --- |
| Body with motors and battery | 10 kg, centre 0.10 m above the ground |
| Four wheels | 2 kg together, centre 0.06 m above the ground |
| Load | 5 kg, centre at `HEIGHT` |
| From the middle to the front axle | 0.15 m |

**The formula of the lecture.** The back wheels lift when the robot brakes harder than

    limit = 9.81 × b / h

`b` is the distance from the centre of mass to the front axle, measured along the ground: 0.15 m, if the load is in the middle. `h` is the
height of the common centre of mass, the average of the three heights, weighted with the masses:

    h = (10 × 0.10 + 2 × 0.06 + 5 × HEIGHT) / 17

The function `limit()` in the program calculates it. Do it once by hand before you trust it.

## Before you open the world

| Height of the load | Height of the common centre of mass | Your limit in m/s² |
| --- | --- | --- |
| 0.3 m | | |
| 0.8 m | | |
| 1.2 m | | |

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | `BRAKE = 4.5`, then `5.5` | The formula says 4.9. Is it right? |
| 2 | `BRAKE = 4.0` with `HEIGHT = 0.3`, `0.8`, `1.2` | At which height do the back wheels lift? |
| 3 | `BRAKE = 10.0`, then also `SPEED = 2.5` | Do the wheels only lift, or does the robot fall? |
| 4 | `SHIFT = -0.12` with `BRAKE = 5.5` | Does it help to move the load back by 12 cm? |
| 5 | `SLOPE = 10` with `BRAKE = 4.5` | The program still says 4.9. Do you believe it? |
| 6 | Keep `SLOPE = 10`, repair `limit()`, test `BRAKE = 3.0` and `3.4`. Then `SLOPE = 20` with `BRAKE = 1.4` | What is missing in the formula? |
| 7 | `BRAKE = 10.0`, and only `SPEED` between 1.5 and 2.5 | From which speed on does the robot fall? |

All other values are the start values of the table above. Each button of the panel sets all six, also if you have changed your program. If
you work in the program, put the start values back first.

**Number 6** is a change in the program. `limit()` gets the height of the load and returns the largest braking in m/s². It changes only
the prediction (the violet curve and the printed limit), not the braking. A hint: downhill, a part of the weight already pulls forwards.
The first two runs are an easy test, and a formula that is not quite right can pass it. The third run is harder.

## What we measured

Webots R2027a. The program uses no random numbers: the same values give the same result. Small differences on your computer are possible.

| Experiment | Limit by the formula | Largest tilt | Result |
| --- | --- | --- | --- |
| As delivered, BRAKE 3 | 4.9 m/s² | 0.0° | stands firmly |
| 1. BRAKE 4.5 | 4.9 | 0.0° | stands firmly |
| 1. BRAKE 5.5 | 4.9 | 2.5° | back wheels lifted |
| 2. BRAKE 4, HEIGHT 0.3 | 9.5 | 0.0° | stands firmly |
| 2. BRAKE 4, HEIGHT 0.8 | 4.9 | 0.0° | stands firmly |
| 2. BRAKE 4, HEIGHT 1.2 | 3.5 | 2.7° | back wheels lifted |
| 3. BRAKE 10 | 4.9 | 11.7° | back wheels lifted, and came down again |
| 3. BRAKE 10, SPEED 2.5 | 4.9 | 90° (it lies) | **fell over** |
| 4. BRAKE 5.5, SHIFT -0.12 | 6.0 | 0.0° | stands firmly |
| 5. BRAKE 4.5, SLOPE 10 | 4.9, made for a flat floor | 90° | **fell over** |
| 6. BRAKE 3.0, SLOPE 10 | 3.1, repaired | 0.0° | stands firmly |
| 6. BRAKE 3.4, SLOPE 10 | 3.1, repaired | 4.0° | back wheels lifted |
| 6. BRAKE 1.4, SLOPE 20 | 1.2, repaired | 90° | **fell over** |
| 7. BRAKE 10, SPEED 1.9 | 4.9 | 27.4° | back wheels lifted, and came down again |
| 7. BRAKE 10, SPEED 1.95 | 4.9 | 90° | **fell over** |

"Lifted" means that both back wheels are in the air for more than 0.02 seconds after the green line. Close to the limit you do not see
it: with BRAKE 4.7 they keep the contact, with 4.8 they lose it, and the robot tilts by only 0.1°. So the formula, 4.9, is about 3% too
high here. "Fell" means that the robot tilts by more than 60° for half a second.

**What to take away**

- Two lengths decide: how far the centre of mass is behind the front axle, and how high it is. The total mass cancels out.
- The formula says when the wheels *lift*. Whether the robot *falls* also depends on its speed: the energy of the movement has to raise
  the centre of mass over the front axle.
- A formula is only true for the situation for which it was made. This one was made for a flat floor.

<details><summary>Solution for number 6</summary>

Downhill, a part of the weight already pulls forwards, and a smaller part holds the robot down. Python needs the angle in radians. First
line of the file:

```python
from math import cos, radians, sin
```

Last lines of `limit()`:

```python
    t = radians(SLOPE)
    return G * ((FRONT - forward) / height * cos(t) - sin(t))
```

For 10° this gives 3.1 m/s², and the simulation agrees: 3.0 stands, 3.4 lifts. For 20° it gives 1.2. Did you forget the
`cos(t)`? Then you get 3.2 for 10°, which looks right, but 1.5 for 20°, and there the robot already falls at 1.4.
</details>

## What the simulation leaves out

- The tyres hold better than most real ones (friction 1.4), so that in these experiments the robot tilts before it slides. With a low
  load and very hard braking (more than about 9 m/s²) they slide here, too. The first point of "Going further" shows a slippery floor.
- The mast has almost no mass, and nothing bends. A real mast bends and swings, and this makes everything a little worse.
- The robot brakes with all four wheels, and its motors are strong. `BRAKE` is an order. How hard a real robot brakes has to be measured.
- The load is fixed. The robot does not see people, and it needs no time to react. So this exercise says when the wheels lift, and not how
  safe a real robot is.

## Going further

- Slippery floor: open `worlds/tall_load.wbt` in a text editor and change `coulombFriction` from 1.4 to 0.45. Reload the world and run
  `BRAKE = 10`, `SPEED = 2.5` with `HEIGHT = 0.8` and with `1.2`. Which robot slides, and which one falls? Compare 0.45 with b / h. We
  found: the first one slides and stays upright, the second one falls. Put the 1.4 back afterwards.
- `robot.tilt` is the tilt in degrees. Change the program so that it holds the speed (it does not lower `speed`) while the robot tilts by
  more than 1°. Run `BRAKE = 10` with `SPEED = 2.5` again. Does the robot still fall? How long is its braking distance?
- Drive uphill with `SLOPE = -10`. What does your repaired formula say now? Test it.

---
World and program written for this course. You may change and reuse them freely.
