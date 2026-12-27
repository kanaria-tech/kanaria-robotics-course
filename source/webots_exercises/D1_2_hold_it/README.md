# D1, part 2: Where do I hold it?

Introduction to Robotics, exercise for lecture D1, part 2. Not collected, not graded.

## Before you open the world: your guess

The first run starts by itself as soon as the world is open. So take a pencil first.

1. Draw the six things from above: a book, a puck, a hammer (wooden handle, steel head), an angle iron, a slice of cake and a nut. Draw two fingers at
   each one: where would **you** hold it?
2. As delivered, the program has no marks for good and bad. It takes the first random grasp. How many of the six things will it hold? Write down the number.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/hold_it.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A hand with two fingers takes the six things, one after the other: it closes, lifts, and shakes.
   At the end the console prints one line for each thing. Compare with your guess.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

A thing is **held** if it is still in the air after the shaking, and has moved less than 15 mm and turned less than 20° in the hand.
The hand does not even try if an open finger would come down on the thing, or too near to it, and then the thing is **lost**, too. An open finger is
8 to 18 mm beside the place where it will press. The program asks for free space from 5 to 20 mm: this is its reserve.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the six things from above. Black dot: the heavy middle (the centre of mass). Thin grey lines: 40 of the random grasps. Orange line:
  the planned grasp, the one with the highest score. Small boxes: the two fingers when they press, with the error of the hand. If the hand finds no
  space for them, the boxes show the open fingers, 8 mm further outside. Below: how far the thing turns in the hand.
- **Results:** every finished run becomes a line of the table. You can download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/hold/hold.py`. The eight values at the top are the same as in the panel. You can also change them there: save the
file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

## How the program chooses

For each thing it looks at 400 random grasps. It knows four numbers about each of them:

| Number | Meaning |
| --- | --- |
| `g.angle` | How crooked does the worse one of the two fingers press, in degrees? 0 is perfect |
| `g.arm` | How far is the heavy middle (centre of mass) of the thing from the line between the fingers, in mm? |
| `g.room` | How far is the next corner from the fingers, in mm? For a round thing it is 40 |
| `g.width` | How far apart are the fingers, in mm? |

The function `score` turns them into marks, and the grasp with the highest score is tried:
`-ANGLE * g.angle - ARM * g.arm + ROOM * min(g.room, 20)`. More room than 20 mm brings no more marks. With `ANGLE = 1` and `ARM = 1`, one
degree costs as much as one millimetre. As delivered, all three are 0. Then every grasp gets the score 0, and the first random grasp wins.


## Seven experiments

Write down your answer to the question before you press **Run**.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (all marks 0), then `ANGLE = 1` | Only the angle counts. Which thing is still lost? |
| 2 | `ANGLE = 1` and `ARM = 1`, then only `ARM = 1` | Will all six be held if both numbers count? |
| 3 | `ANGLE = 1`, `ARM = 1` in all three runs. First `ERROR = 8` with `ROOM = 0`, then `ERROR = 8` with `ROOM = 2`, then `ERROR = -8` with `ROOM = 0` | The hand arrives 8 mm beside the plan. Which things are lost, and does room help? |
| 4 | `ANGLE = 1` with `FORCE = 8`, `30` and `60` | Can force replace a good place? |
| 5 | `ANGLE = 1`, `ARM = 1`, `ROOM = 2` with `FRICTION = 0.35`, then `0.2` | Which thing is lost first? |
| 6 | `ANGLE = 1` with `SET = 1`, `2`, `3` and `9` | Other random grasps. How many things are held? |
| 7 | `ANGLE = 1`, `ARM = 0.1` with `FRICTION = 0.35`, then `0.3`, each with `FORCE = 15` and `60` | The sides of the cake lean by 18°. When does more force help? |

Every experiment begins again with the values as delivered. The buttons of the panel do this for you. If you change the program instead, set all of them back: `ANGLE`, `ARM` and `ROOM` 0,
`FRICTION` 0.5, `FORCE` 15, `ERROR` 0, `NUMBER` 400, `SET` 0.

`FORCE` is the push that the program plans for each finger. It adds a part that keeps both fingers in the middle and a part that brakes them. So while
the fingers move, the two pushes are not equal, and the real force at the contact is not measured.

`ERROR` moves the hand at a right angle to the line between the fingers: above 0 nearer to you, below 0 farther away. An error along this line does
little harm as long as it is smaller than the 8 mm between the open finger and the thing, because the fingers close anyway.

## What we measured

Webots R2027a. Each line is one run. Friction 0.5 and 15 N, if nothing else is written.

| Experiment | Held | What happened |
| --- | --- | --- |
| 1. No marks, as delivered | 3 of 6 | Hammer, cake and nut are lost |
| 1. Only the angle | 5 of 6 | The hammer is taken far out on its handle, 102 mm from its heavy middle, and the head sinks |
| 2. Angle and arm | **6 of 6** | Every thing is taken near its heavy middle |
| 2. Only the arm | 5 of 6 | The angle iron is taken near a corner, 31° crooked, and turns |
| 3. Error 8 mm, angle and arm | 3 of 6 | A finger would come down on the head of the hammer and on the angle iron. At the cake 2 mm would be free beside a finger, less than the reserve |
| 3. Error 8 mm, also room | 5 of 6 | Only the cake is lost, again because of the reserve: it becomes wider to this side, and no corner is near to warn the program |
| 3. Error -8 mm, angle and arm | **6 of 6** | To the other side there is space |
| 4. Only the angle, 8 / 30 / 60 N | 3 / 5 / 6 of 6 | 60 N hold even the hammer, 102 mm from its heavy middle |
| 5. Friction 0.35 | 4 of 6 | Hammer and cake are lost |
| 5. Friction 0.2 | 1 of 6 | Only the puck is held |
| 6. Only the angle, sets 1, 2, 3, 9 | 5, 4, 4, 3 of 6 | |
| 7. Friction 0.35, 15 / 60 N | 5 / 6 of 6 | The cake is lost with 15 N and held with 60 N |
| 7. Friction 0.3, 15 / 60 N | 4 / 5 of 6 | The cake is lost with both. With 15 N the hammer is lost, too |

**How much of this is luck?** We repeated some runs with ten other sets of 400 random grasps (`SET = 1` to `10`):

| Marks | Held of 6, mean | From, to | All six held |
| --- | --- | --- | --- |
| None | 3.1 | 1 to 5 | 0 of 10 sets |
| Only the angle | 4.0 | 3 to 5 | 0 of 10 |
| Only the arm | 5.4 | 4 to 6 | 5 of 10 |
| Angle and arm | 5.9 | 5 to 6 | 9 of 10 |
| Angle, arm and room | 6.0 | always 6 | 10 of 10 |
| Angle and arm, error 8 mm | 4.3 | 3 to 5 | 0 of 10 |
| Angle, arm and room, error 8 mm | 5.7 | 5 to 6 | 7 of 10 |
| Angle and arm, error -8 mm | 5.4 | 4 to 6 | 5 of 10 |
| Angle, arm and room, error -8 mm | 5.6 | 5 to 6 | 6 of 10 |

So the 5 of 6 in experiment 1 is a lucky set. With an error to one side or the other, room makes the result better on average.

**What to take away**

- A good grasp needs three things: both fingers press straight, the heavy middle is near, and there is room for an error.
- **Force instead of a good place?** 60 N are the weight of 6 kg on the area of a finger tip. A real slice of cake does not survive this.
- **Inside the friction cone more force helps, outside it does not,** if the fingers stay where they are. With a friction of 0.35 the cone has 19°, one degree more than the sides
  of the cake. The crooked sides use up most of the friction. What is left carries the cake with 60 N, but not with 15 N. With 0.3 the cone has
  only 17°, and the cake is lost with both.
- In experiment 5 the cake is taken 21° crooked on one side, outside the cone, because the marks do not know the friction. In the simulation 40 N or
  more hold it all the same: the cake turns a little between the pads, until it fits better. Do not count on this.

## What the simulation leaves out

- The program knows the outline, the friction and the heavy middle exactly. A robot has to measure or guess all three.
- The simulated pads hold against twisting better than real rubber pads of the same size. With real pads the hammer needs a better place or more force.
- The puck has 24 small flat sides in the physics. With a perfect circle the simulated contact with two flat fingers was unstable.
- The hand always comes from above. In three dimensions there are six numbers to choose, not three.
- Nothing breaks. 60 N on a real slice of cake give crumbs.

**Do not use this program for a real gripper.** It closes the fingers without checking what is between them, and `FORCE` protects nobody. Nobody
holds a hand between the fingers of a gripper that has power, and nobody stands or reaches under the thing: it can fall, also when the power goes off.
Before anybody touches a real gripper: arm down on a support, power disconnected, checked. An emergency stop is not enough.

## Going further

- **A score that knows the friction.** Change the function `score` in `hold.py`: it gets one grasp `g` and returns a number. Take 1,000 marks from
  every grasp whose angle is larger than the angle of the friction cone, `degrees(atan(FRICTION))` (first line of the file:
  `from math import atan, degrees`). Run it before and after the change with `ANGLE = 1`, `ARM = 1`, `ROOM = 2`, `FRICTION = 0.35` and `FORCE = 60`.
  How crooked is the grasp on the cake? And what does your program do with `FRICTION = 0.3`, when no grasp on the cake is inside the cone?
- **Fewer grasps.** With `ANGLE = 1`, `ARM = 1`, `ROOM = 2` and `NUMBER = 20`, all six are held in 7 of 10 sets. Why do robots look at thousands?
- **Other weights.** Is one degree really as bad as one millimetre? Try `ARM = 5`.
- **Your own thing.** Replace the book: change its line in `THINGS` in `tools.py`, and the `Solid` with the name `BOOK` in the world.

---
World and program written for this course. You may change and reuse them freely.
