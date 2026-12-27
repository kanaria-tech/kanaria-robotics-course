# C5, part 2: Clean the room

Introduction to Robotics, exercise for lecture C5, part 2. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guesses down now.

A round robot with a brush of 30 cm cleans a room of 5 × 4 m. A cupboard stands in the corner, and a chest stands in the room.
As delivered, the robot drives by chance: straight on until something is in the way, then in a random direction. It drives 0.5 m/s, and the
battery is empty after 300 seconds. How much of the floor is clean then? And where is most of the rest: in the middle of the room, or less
than 32 cm from walls and furniture?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/clean_the_room.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The robot begins to clean. When the battery is empty or the work is done, the console prints
   one line with the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The floor is a screen. **Light green:** cleaned once. **Darker and blue:** cleaned again and again. **Grey:** still dirty.
Webots shows the same screen again in a small window at the top left. If it covers a part of the room, drag it to the side or close it.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the room from above with the way of the robot, and the curve of the clean floor. When the run is over, the places
  that are still dirty are orange.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time. You need it here: the longest experiment takes 20 minutes in real time.

The program is `controllers/clean/clean.py`. The seven values at the top are the same as in the panel. You can also change
them there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

## What the program knows

- **The room:** the walls, the cupboard and the chest. The free floor has 17 m². By chance (`PLAN = "random"`) the robot uses only a
  little of it: whether its next small step is free, and whether a random new direction is free for the first 5 cm. It has no plan and
  does not remember where it was.
- **The robot** drives 0.5 m/s and turns 120 degrees per second.
- **The lanes:** parallel lines, `SPACING` metres apart. A lane is cut where something stands in the way,
  and the last lane moves up to the wall.
- **From one lane to the next** the robot drives straight. If something stands in between, it finds a short way with A* from part 1.

A perfect robot, without turns and without a second visit, would need 17 m² / (0.30 m × 0.5 m/s) = 113 seconds.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | As delivered, then `SECONDS = 1200` | How much of the floor is clean when the battery is empty after 300 seconds? |
| 2 | `PLAN = "lanes"` and `DIRECTION` = 90, 0 | How many seconds does the robot need? |
| 3 | `DIRECTION = 0` and your own function `next_lane()`: `PLAN = "yours"`. Our solution: `PLAN = "nearest"` | The same lanes, but always the nearest one next. How many seconds does this save? |
| 4 | `PLAN = "nearest"`, `DIRECTION = 0`, `EDGES = True` | What does one round along all walls cost, and what does it bring? |
| 5 | `PLAN = "nearest"`, `DIRECTION = 0`, `SPACING = 0.35` | The lanes are wider apart than the brush. What do you see on the floor? |
| 6 | `PLAN = "nearest"`, `DIRECTION = 0`, `POSITION_ERROR = 0.04` and `SPACING` = 0.30, 0.26, 0.22. With 0.26 also `LUCK = 3` | How far apart may the lanes be, so that no strip stays dirty? |

All other values are as delivered.

**Experiment 3: your own function.** The function `next_lane(todo, x, y)` is in `clean.py`. It gets `todo`, the list of the lanes that are left,
and the place `x, y` of the robot. A lane is `((x, y), (x, y))`, its two ends. The function gives back one of these lanes, and
first the end at which the robot begins. It does not change the list: the program takes the lane out of it. As delivered the function
takes the first lane of the list. Take the lane whose nearest end is nearest to the robot, and begin at this end. Save the file, then
press **Run: your next_lane()**. Our solution is at the end of this README.

## What we measured

Webots R2027a. The random numbers start with the same number (`LUCK = 4`): you should see the same results.
The floor is counted in squares of 1 cm, and a square is clean when the brush was over its centre.
"Dirty" counts the dirty squares in the middle of the room, more than 32 cm away from walls and furniture. A strip that is narrower than
1 cm can lie between two centres. Then the program does not see it.

| Experiment | Clean | Time | Driven | Turns | Dirty |
| --- | --- | --- | --- | --- | --- |
| 1. By chance, 300 s (as delivered) | 77.2% | 300 s | 119 m | 59 | 11,495 cm² |
| 1. By chance, 1200 s | 92.8% (90% after 869 s) | 1200 s | 475 m | 238 | 0 |
| 2. Lanes from bottom to top (`DIRECTION` 90) | 86.7% | 268 s | 103 m | 52 | 0 |
| 2. Lanes from left to right (`DIRECTION` 0) | 88.8% | 265 s | 107 m | 46 | 0 |
| 3. The nearest lane first | **90.8%** | **148 s** | 60 m | 37 | 0 |
| 4. ... and along all walls | **95.8%** | 200 s | 82 m | 47 | 0 |
| 5. Lanes 35 cm apart | 80.6% | 135 s | 52 m | 37 | 16,027 cm² |
| 6. Error 4 cm, lanes 30 cm apart | 87.0% | 148 s | 60 m | 37 | 6,804 cm² |
| 6. Error 4 cm, lanes 26 cm apart | 91.3% | 160 s | 64 m | 40 | **510 cm²** |
| 6. The same with `LUCK = 3` | 90.8% | 164 s | 66 m | 41 | 0 |
| 6. Error 4 cm, lanes 22 cm apart | 89.1% | 184 s | 72 m | 47 | **0** |

- **Experiment 1.** The brush went over 119 m × 0.30 m = 36 m², but only 13.1 m² of floor are clean: on average the robot visited each
  clean place 2.7 times. In the long run half of the floor was clean after 104 seconds, but the step from 80% to 90% took 474 seconds.
  The more is clean, the more often the robot drives over clean floor. With 200 other numbers for `LUCK`, 300 seconds gave typically
  77% (59 to 84%), and 90% took typically 788 seconds. The quickest run needed 523, and one run did not get there in 1,200 seconds.
- **Experiment 2.** The robot takes the lanes as they stand in the list and starts every lane at the same side. So it drives back over
  the clean floor each time.
- **Experiment 3.** The lanes are the same. The robot takes the nearest one next and begins at its nearer end. This saves 117 seconds.
- **Experiment 4.** The brush does not reach the strip where the robot turns. 52 seconds more bring 5.0 points more.
- **Experiment 5.** The robot saves 13 seconds and leaves dirty strips, 5 cm wide.
- **Experiment 6.** This is the experiment with luck. We ran it with 200 numbers for `LUCK` (0 to 199), without Webots, and calculated the exact
  area. With 30 cm a strip stayed dirty in all runs, with 26 cm in 182, with 22 cm in none. The rule of the lecture says the same:
  30 - 2 × 4 = 22 cm. So one good run with 26 cm, for example with `LUCK = 3`, proves little. In 15 of the 182 runs the panel shows 0,
  because the strip is narrower than 1 cm. Look at the floor, too: 91.3% clean with strips and 90.8% without.

100% is impossible: the robot is round and the corners are not.

**What to take away.** To cover a floor is another question than to find a way. Good lanes, a good order and enough overlap
are worth more than a fast motor.

## What the simulation leaves out

- The program moves the robot. It has no wheels that slip and no motors that heat up, and it starts and stops at once.
- "Clean" means that the brush was there once. Real dirt is more stubborn.
- The error of the position is a new random number for each lane, and the lane stays straight. The robot never touches the furniture
  because of it: such a lane lies less far beside its place. A real error grows slowly and can last over several lanes.
- Many real cleaning robots have small brushes at the side. They would reach a part of the strip at the walls.
- There are no people, no animals and no stairs in this room. The program knows only the walls and the furniture, so it protects nobody.
  A real cleaning robot needs a separate safety function for them (lecture E3), and at stairs a sensor that looks down and stops the motors.

## Going further

- Who gets 95% in the shortest time? You may use everything: `DIRECTION`, `SPACING`, `EDGES` and your own order.
- Can you drive along the walls first and drive the lanes afterwards? What changes for the length of the lanes?
- Let the robot compare both directions before it starts, and choose the one with fewer lanes.
- The nearest lane is not always the best choice. Try all orders of the next three lanes and take the shortest one. What do you win?

## A solution for experiment 3

```python
def next_lane(todo, x, y):
    far = lambda p: hypot(p[0] - x, p[1] - y)
    lane = min(todo, key=lambda lane: min(far(lane[0]), far(lane[1])))
    return sorted(lane, key=far)
```

---
World and program written for this course. You may change and reuse them freely.
