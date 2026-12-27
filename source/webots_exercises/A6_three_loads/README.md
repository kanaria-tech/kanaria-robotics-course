# A6: One controller, three loads

Introduction to Robotics, exercise for lecture A6. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

Three identical arms with the same program hold their hands out, at the height of the green lines. After 0.5 seconds each hand gets
a load: nothing, 0.5 kg and 1 kg. After 4 seconds each hand gets the same push: 10 newtons for 0.1 seconds, at a right angle to the
arm (so straight down when the arm is horizontal).

1. **Which hand sinks most when it gets its load?**
2. **Which hand sinks most after the push?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/three_loads.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. After 8 seconds the console prints one line for each arm. The test is over then:
   Webots only holds the arms where they are.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the angles of the three arms, and a map. Each run puts a row of three marks on the map, for the left, the middle
  and the right arm: a green dot works, a red cross fails. The middle mark stands at the exact place. Rows that are only
  0.002 seconds apart touch each other: then read the table.
- **What the map shows:** the runs of the present program in which only `STRENGTH` and `DELAY` were different. If you change the
  function `correct`, the map starts empty. Your old runs stay in the table. The column **Program** has four signs that change
  when the program changes.
- **Results:** every finished run becomes a line of the table. Three numbers in one field belong to the left, the middle and the
  right arm. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/hold/hold.py`. The nine values at the top are the same as in the panel, and the function
`correct(...)` is one line long. You can also change the values there: save the file and reload the world. The panel replaces
them only until you close Webots, and it never changes your file.

## What the exercise measures

- **Works:** the arm is calm in the last second before the push (3 to 4 s) and in the last second of the run (7 to 8 s).
  **Calm** means for this whole second: less than 2° from the target, and moving by less than half a degree. An arm that trembles
  near the target does not count. "Works" does not say that the way back was a safe one: see the end of this page.
- **Stays within 2° from:** the time after the push from which on the arm stays less than 2° from its target. It may still move
  inside these 2°, so it is not yet calm. 0.00 s means that it never left them.
- **Lowest below the target**, before the push (0.5 to 4 s) and after it (4 to 8 s). This is the distance from the target, not
  from the place where the arm was when it was pushed. Without a push, the second number shows how far below its target the arm rests.

## What the program knows

- **The angle of each arm**, but 0.02 seconds late (`DELAY`), as from a sensor with a filter and a cable. The program works in
  steps of 0.002 seconds, so `DELAY` can only change in such steps.
- **The weight of the arm itself:** 1.2 kg, 0.30 m from the joint. This is the arm of lecture A2, part 2, and its controller.
- **Not the load.** The program adds up the error over time (`total`, in rad s). `KI` makes a torque from this sum. When an arm
  rests at its target, this torque is what the load needs.
- All three arms have the same program and the same numbers. The motor gives up to 12 Nm.

## Six experiments and two further tasks

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Which hand sinks most when it gets its load, and which one after the push? |
| 2 | `DELAY = 0.04`, then `DELAY = 0.06` | With 0.06 the empty hand swings and does not come to rest (you know this from the lecture). What does it do with 0.04? |
| 3 | `STRENGTH = 3.0` with `DELAY = 0.0`, then with `DELAY = 0.04` | Every correction is three times as strong. Better or worse? |
| 4 | `STRENGTH = 0.4` | So we correct gently. Which arm fails now? |
| 5 | `TARGET = 45.0`, `MOTOR = 7.0`, then also `PUSH = 15.0` | The motor is strong enough to hold 1 kg at 45°. Does the arm come back after the push? |
| 6 | `LOADS = (0.25, 0.75, 1.5)`, then `LOADS = (1.0, 2.0, 2.5)` | Loads outside our first test. Up to which load does it work? |

**Draw the map (7).** Press the button "Start here" first. It sets the loads, the motor and the target back, also after experiment 6.
Then change only `STRENGTH` (try 0.25, 0.5, 0.7, 1, 2 and 4) and `DELAY` (0 to 0.08). Sketch first where you expect the border.
Which strength works for all three arms with the oldest data?

**Your own rule (8).** Press "Start here": `DELAY` is 0.07, all other values are as delivered. No value of `STRENGTH` works for all
three arms now. Write a better function `correct`, save the file and press the button again. Two steps:

1. Multiply `total` by a **fixed** number. Try numbers smaller than 40, for example 20: with old data, 40 is already too strong
   for some arms. The number must be fixed, because otherwise each change of the strength also changes the torque that holds the load.
2. When an arm rests at its target, this product is the torque that its load needs, in Nm. Use it to choose how strong the other
   two parts are, between a lowest and a highest value.

Look at both seconds of the test: before the push and at the end. Your function decides which sliders still do something. A function
that does not use `STRENGTH` or `KI` does not react to them.

You can also solve the task without a rule, with other fixed numbers for `KP`, `KI` and `KD`. Then compare the two solutions: how far does each arm sink,
which loads work, and what is the first `DELAY` (in steps of 0.002) that fails?

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Empty hand | 0.5 kg | 1 kg |
| --- | --- | --- | --- |
| 1. As delivered | 0.0°, then 6.4° below the target; from 0.24 s | 5.3°, then 5.7°; from 0.62 s | 11.1°, then 5.2°; from 0.76 s |
| 2. Data 40 ms old | works, from 0.50 s | works, from 0.56 s | works, from 0.71 s |
| 2. Data 60 ms old | **fails**, it swings and does not come to rest | works, from 0.49 s | works, from 0.66 s |
| 3. Three times as strong, fresh data | works, only 1.9° below the target after the push | works, 1.9° | works, 1.8° |
| 3. Three times as strong, data 40 ms old | **fails** | **fails** | works, from 0.23 s |
| 4. Strength 0.4 | works, from 0.95 s | works, from 1.49 s | **fails**, swings slowly |
| 5. 45°, motor 7 Nm, push 10 N | works, from 0.27 s | works, from 0.71 s | works, from 1.59 s |
| 5. 45°, motor 7 Nm, push 15 N | works, from 0.87 s | works, from 1.04 s | **fails**, it falls to 95° below the target |

The two angles: lowest below the target before the push and after it. The time: from here on, counted from the push, the arm stays
within 2° of the target.

| Experiment 6 | Below the target, before and after the push | Stays within 2° from | |
| --- | --- | --- | --- |
| 0.25 kg | 2.5°, then 6.1° | 0.26 s | works |
| 0.75 kg | 8.1°, then 5.4° | 0.70 s | works |
| 1.5 kg | 17.3°, then 5.6° | 0.86 s | works |
| 2 kg | 35.6°, then 19.6° | 2.43 s | works |
| 2.5 kg | 58.7°, then 49.5° | | **fails** |

These loads were not in our first test. With 2 kg, holding the load already takes 11.8 of the 12 Nm, so little is left for the way
back. 2.5 kg would need 13.8 Nm.

The map (letters: empty hand, 0.5 kg, 1 kg; o works, x fails). These are 36 of the 64 pairs that we ran:

| `DELAY` | 0.25 | 0.5 | 0.7 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | oxx | oox | **ooo** | **ooo** | **ooo** | **ooo** |
| 0.02 | oxx | oox | **ooo** | **ooo** | **ooo** | xoo |
| 0.04 | oxx | oox | **ooo** | **ooo** | xoo | xxx |
| 0.06 | oxx | oox | **ooo** | xoo | xxx | xxx |
| 0.07 | xxx | oox | xox | xoo | xxx | xxx |
| 0.08 | xxx | xxx | xxx | xxx | xxx | xxx |

Our own rule has three steps. In Webots it works for all three arms up to 0.072 s, and at 0.074 s the arm with 1 kg fails. The fixed numbers
KP = 8, KI = 15, KD = 2 also work at 0.07 s. You find the rule in the slides of topic A6.6.

**What to take away**

- Old data and strong corrections together make an arm swing. The **empty** hand fails first, because the light arm moves fastest.
- Corrections that are too weak, or a motor that is too weak, fail first with the **heavy** load.
- A setting that still works tomorrow lies between the two. Start with the lightest and the heaviest load. Then test loads between
  them, and several bad things at the same time (a light arm **and** old data).

## What the simulation leaves out

Real joints have dry friction and a little play between the gear teeth, real arms bend, real motors get warm, and real sensors are
noisy. All of this is missing here. The joints also have no stops, nothing can hit anything, and the load never falls out of the hand.
So an arm can fall far below the horizontal, swing through and come back: the table then says "works". A real arm would have hit
something, and "works" is not the same as "safe". These numbers belong to this simulated arm. Do not use them for a real one, and
do not look for the border on a real one. Tests like these on a real arm are work for trained people (A6.6). Lectures A4 and E3 show what has
to protect the people beside it.

## Going further

- Tell the program how heavy the load is. Its weight is a force; the motor needs a torque: `load * 9.81 * 0.42 * cos(angle)` in Nm.
  Write `for arm, load in zip(rack.arms, LOADS):` instead of `for arm in rack.arms:`, and add this torque in the line after
  `torque += ...`, but only `if rack.t >= 0.5:`, because the load comes at 0.5 s. How far does the heavy hand sink now?
  And what if the program thinks that the load is 0.8 kg, but it is 1 kg?
- Make only `KD` larger. Then make only `KI` larger. What does the arm do each time, and which arm shows it first?
- Give all three hands the same load and three different programs. Which one wins?

---
World and program written for this course. You may change and reuse them freely.
