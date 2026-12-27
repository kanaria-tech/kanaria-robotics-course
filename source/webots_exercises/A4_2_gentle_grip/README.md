# A4, part 2: Gentle grip

Introduction to Robotics, exercise for lecture A4, part 2. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. First do the short calculation with a pencil (below), and write down how many of the five things you expect to survive with 10 newtons.
   Then in Webots: File > Open World, and choose `worlds/gentle_grip.wbt`. Nothing is downloaded. The first run, with the values in the
   program, starts by itself. If the simulation is paused, press play.
3. A hand with two fingers lifts five things, one after the other. Too little force: the thing slips out of the hand. Too much force: it
   breaks and turns red. The board in the simulation shows the force, the breaking limit and the slip for each thing.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the rule, move the sliders and press **Run with these values**.
- **This run:** the force and the slip over time, and a map with one row for each thing. Each run puts one mark in each row, at the
  largest ordered force of the run: a green dot is fine, an open ring was dropped, a red cross is broken. After some runs you see the
  window of each thing. The marks of the reflex are a little lower, below the grey line: there it also counts how quickly the force
  came. The map shows only runs with the same acceleration and the same friction.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time. One run takes 20 to 23 seconds in real time.

The program is `controllers/grip/grip.py`. The values at the top are the same as in the panel, and the function `grip_force(...)` has
the three rules. You can also change the values there: save the file and reload the world. The panel replaces them only until you close
Webots, and it never changes your file.

| In the program | What it is |
| --- | --- |
| `RULE` | `"constant"`: the same force for all. `"formula"`: calculated from mass and friction. `"reflex"`: more force while the thing slips |
| `FORCE` | newtons, only for the rule "constant" |
| `SAFETY` | only for "formula": this many times the smallest force |
| `START`, `GAIN` | only for "reflex": the first force, and the newtons more for each metre of slip |
| `ACCELERATION` | m/s², how quickly the hand speeds up when it starts upwards |
| `LESS_FRICTION` | 0.2: the real things have 20% less friction than the table of the robot says |

## The things

| Thing | Mass | Friction on the finger | Breaks above |
| --- | --- | --- | --- |
| Paper cup | 0.20 kg | 0.40 | 5 N |
| Egg | 0.06 kg | 0.40 | 25 N |
| Wooden block | 0.80 kg | 0.50 | 300 N |
| Glass bottle | 0.50 kg | 0.35 | 60 N |
| Steel block | 3.00 kg | 0.30 | 2,000 N |

(Invented, but plausible values.) The program cuts every larger force to 400 N. So the steel block cannot break here.

After each run a thing is **broken**, **dropped** or **fine**. It is broken when the program orders more than the limit: the cup is fine
with exactly 5.00 N and broken with 5.02 N. It is dropped when it has slipped by 25 mm. We chose this limit: a real
grip that slides so far is not safe any more, also when the fingers still touch the thing. A thing "survives" when it is fine.

## Before you open the world: two minutes with a pencil

Two fingers press with the force F each. Friction can hold up to 2 × friction × F. The thing needs mass × (9.81 + acceleration).
Calculate the smallest force for the cup and for the steel block, with an acceleration of 2 m/s². Is there one force that is right for both?

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (`RULE = "constant"`, `FORCE = 10.0`) | How many of the five things survive? |
| 2 | `FORCE = 4.0`, then `70.0` | Can one force lift all five? |
| 3 | `RULE = "formula"` with `SAFETY = 1.0`. Then `LESS_FRICTION = 0.2` with `SAFETY = 1.0`, `1.5`, `2.0` | Is exactly the calculated force enough? What if the real friction is 20% less? |
| 4 | `RULE = "constant"`, `FORCE = 10.0`, `ACCELERATION = 8.0`. `LESS_FRICTION` is `0.0` again | How many survive when the hand starts more quickly? |
| 5 | `RULE = "reflex"` with `GAIN = 1000.0`, `3000.0`, `10000.0`. `ACCELERATION` is `2.0` again | The hand knows neither mass nor friction. Can it still do it? |
| 6 | `RULE = "reflex"`, `GAIN = 3000.0`, `ACCELERATION = 8.0` | And how many with the reflex? |

**Each experiment starts again from the delivered values.** Only the values in its row are different. The buttons of the panel do this for
you. If you change the values in `grip.py`, do it yourself: put the changes of the last experiment back before you begin the next one. If
`LESS_FRICTION` stays at 0.2 after experiment 3, for example, the later experiments give other results. The delivered values are
`RULE = "constant"`, `FORCE = 10.0`, `SAFETY = 1.5`, `START = 1.0`, `GAIN = 3000.0`, `ACCELERATION = 2.0`, `LESS_FRICTION = 0.0`.

**The late reflex (7).** A real sensor needs time. Let the hand feel the slip 48 milliseconds late. In `grip.py`, write one line into the
loop at the end, before `gripper.lift(...)`. So each thing begins with a new list:

```python
for thing in gripper.things:
    late = [0.0] * 12          # the last 12 values: 12 steps of 4 milliseconds
    gripper.lift(thing, grip_force)
```

and two lines into the function `grip_force`, as the first ones after its description:

```python
    late.append(slip_speed)
    slip_speed = late.pop(0)
```

The function gets the slip speed of now, and calculates with the one of 12 steps ago. Check that the values at the top of the file are the
delivered ones, and save the file. In the panel press **Clear the table** (the map does not know that the program has changed) and **Back to
the values in the program**, choose "reflex", and try values of `GAIN` from 1,000 to 30,000. Is there one that saves all five? At the end
take the three lines out again.

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Fine | What happened |
| --- | --- | --- |
| 1. FORCE 10 | 3 of 5 | cup broken, steel dropped |
| 2. FORCE 4 | 2 of 5 | wood, bottle and steel dropped |
| 2. FORCE 70 | 2 of 5 | cup, egg and bottle broken |
| 3. formula, SAFETY 1.0 | **5 of 5** | 2.95 N for the cup, 59.1 N for the steel |
| 3. the same, 20% less friction | 0 of 5 | everything slips out of the hand |
| 3. SAFETY 1.5, 20% less friction | **5 of 5** | 4.43 N for the cup, 88.6 N for the steel |
| 3. SAFETY 2.0, 20% less friction | 4 of 5 | cup broken (5.91 N) |
| 4. FORCE 10, ACCELERATION 8 | 1 of 5 | cup broken; wood, bottle and steel dropped |
| 5. reflex, GAIN 1,000 | 4 of 5 | steel dropped, the wood slips 14 mm |
| 5. reflex, GAIN 3,000 | 4 of 5 | steel dropped, the wood slips 5 mm |
| 5. reflex, GAIN 10,000 | **5 of 5** | the wood slips 1 mm, the steel 9 mm, and 91 N hold it |
| 6. reflex, GAIN 3,000, ACCELERATION 8 | 3 of 5 | cup broken (7.57 N), steel dropped |

The late reflex (7): we tried 1,000, 2,000, 3,000, 5,000, 10,000, 20,000 and 30,000. With 48 milliseconds none of them saves more than three
things, and the cup breaks each time. With 20 milliseconds (5 steps instead of 12) it is four at best. Without a delay, all five
survive from 5,000 to 30,000. A very large GAIN is not better: with 50,000 the cup breaks, because one step then adds too much.

**What to take away**

- There is no single right force. Each thing has a window between "slips" and "breaks". For the cup it is only 2 N wide.
- Accelerating needs force too. A hand that starts slowly can press more gently.
- Here the force of the formula was just enough. But the formula is only as good as its table. A safety factor protects against a wrong
  table, and it brings you closer to breaking. It is a compromise.
- The reflex uses neither mass nor friction, only the feeling for slip. Your own fingers do this too, but they begin with a good first
  guess. And the feeling must come quickly.

## What the simulation leaves out

- The slip comes from the simulator, without noise and without delay. A real finger measures it with a tactile sensor (lecture A3, part 1).
- The force in the panel and in the results is the one that the program orders for each finger. The motors get small corrections on top,
  which keep the two fingers symmetric and calm. The hand does not measure how hard the fingers really press.
- Slip and breaking count only when both fingers touch the thing. The program sees this from the opening between the fingers: it is then as
  wide as the thing, 60 mm. (We compared this with the contact points of Webots: it is the same time step.)
- "Breaks" is a simple limit: a thing is broken as soon as the ordered force is larger than the limit. The things do not bend.
- The reflex counts only slip that is faster than 2 mm/s. The panel shows the largest distance, so the two can differ a little.
- For the contact all five things are boxes of the same size, also the egg and the bottle. Only the picture is different.
- This program is for the simulation. A real gripper needs a fixed upper limit for the force of each thing, and a sensor that tells
  whether the fingers touch it at all.

## Going further

- Set `LESS_FRICTION = 0.2` and run the reflex with GAIN 10,000. The reflex does not use the table, but now the cup breaks. Which
  `ACCELERATION` saves all five?
- Let the reflex also open the fingers a little when nothing has slipped for half a second (125 calls in a row; count them in a list like
  `late`, new for each thing). `max(force, START)` must go for this. Each thing is held for about two seconds. Look at the live value of
  the force: can you hold the egg with less than 1 N at the end?
- `extra/leg_search.py` is the program that found the walking leg of topic A4.8. It needs only Python and numpy, no Webots, and a few
  seconds. Change `score`: can you find a leg that lifts its foot higher?

---
World and program written for this course. You may change and reuse them freely.
