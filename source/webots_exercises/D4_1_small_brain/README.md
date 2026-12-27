# D4, part 1: A small brain for a wobbly robot

Introduction to Robotics, exercise for lecture D4, part 1. Not collected, not graded.

A robot on two wheels carries a cup. A small neural network with 336 weights keeps it upright, 100 times per second. How few bits are enough for the
weights, and how late may the answers come?

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is the first run of experiment 1, so write your guess down now.

In this run the weights are ordinary numbers with 32 bits, and one decision takes 2 ms. The robot drives between two flags for 42 seconds, and
eight times somebody pushes it. "Fallen" means that it leans more than 57°.

1. Does the robot still stand after 42 seconds?
2. How far does it lean at most: about 5°, 15° or 45°?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No graphics card, no other library.
2. In Webots: File > Open World, then choose `worlds/small_brain.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. Every 10 seconds the robot drives to the other flag. Eight times somebody pushes it: watch the orange
   arrow. After 42 seconds, or when the robot has fallen, the console prints a report. The board shows how far the robot leans, and the
   weights of the middle layer as colours.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the lean of the robot with the eight pushes, and the age of the command that the wheels follow.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/small_brain/small_brain.py`. The eight values at the top are the same as in the panel, and the function `quantise` is
below them. You can also change the values there: save the file and reload the world. The panel replaces them only until you close Webots, and it
never changes your file.

## What the program knows

- **The network** gets four numbers: lean, speed of leaning, place (0 at the flag, minus on one side and plus on the other, cut off at 0.8 m), and the speed that
  the wheels were told. It answers with an acceleration for the wheels, forwards or backwards. It has layers of 16, 16 and 1 neurons. It learned to imitate a formula of control (LQR, lecture A2) in a simpler simulation.
- **The sensors** have small random errors: about 0.1° for the lean and 0.6° per second for its speed.
- **The wheels** have their own small computer. If no new command comes, it keeps the last one.
- **It does not know the pushes.** They come at the same moments in every run.

| Value | Meaning |
| --- | --- |
| `WEIGHT_BITS` | bits for each weight. 32 means ordinary numbers |
| `VALUE_BITS` | bits for the values that go into each layer: the four inputs, and the values between the layers |
| `RANGE` | length of the ruler for these values. 1 = up to the largest value of a test drive, 2 = twice as long |
| `LOOP_MS` | time between two decisions |
| `CALCULATION_MS` | time for one decision. The next one starts only when the last one is ready |
| `PAUSE_MS`, `PAUSE_EVERY` | sometimes the computer is busy with something else: for so long, and on average every ... seconds |
| `SEED` | another number gives other moments of the pauses and other errors of the sensors |

The simulation moves in steps of 2 ms. So use even numbers for `LOOP_MS`, `CALCULATION_MS` and `PAUSE_MS`: an odd one works like the next even one.
`PAUSE_EVERY` counts in seconds, and there 1.5 is fine, too.

With the same eight values the pauses come at the same moments in every run. Another `SEED` moves them. A change of the times can move them, too, because a
pause begins together with a calculation. The pushes never move.

## With paper and pencil, before you change the bits

Weights: 0.62, -1.27, 0.05, 0.31, -0.88. The largest one is 1.27.

- With 8 bits the ruler goes from -127 to 127. Which whole numbers do you store? Which values come back?
- With 3 bits it goes from -3 to 3. Which weight disappears? Which two become equally large?

The function `quantise` in the program does exactly this. The answers are at the end of this file.

## Seven experiments

Every line starts from the values as delivered. The numbers are the same as in the panel, and the letters A to F are those of the lecture.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | nothing, then `WEIGHT_BITS` = 5 (A), 4 (B) and 3 (C) | With how many bits does it fall? |
| 2 | both bits = 8, `RANGE` = 16, then 0.25 | What is worse: a ruler that is too long or too short? |
| 3 | both bits = 4, `RANGE` = 1, then 4 | The same question with few marks on the ruler |
| 4 | `CALCULATION_MS` = 16 (D), 20 and 26 (E) | How late may the answer come? |
| 5 | `PAUSE_MS` = 120 (F) | On average much faster than in experiment 4. Better? |
| 6 | `PAUSE_MS` = 150, `PAUSE_EVERY` = 2.0, with `SEED` = 1, 2, 3, 4, 5 and 6 | Would you sell this robot after one test of 42 seconds? |
| 7 | Your own change of the program: every neuron gets its own ruler | Do 3 bits work now? |

For experiment 7 first press **Back to the values in the program**, or the settings of experiment 6 will stay. Then find `LARGEST_WEIGHTS` and `SMALL_WEIGHTS` in
`small_brain.py`. Now every layer needs a list of largest weights, one for each row, so both lines need a change. "Largest" means without the sign: the second row
begins with -0.768, -0.037, -0.215, -0.788, and its largest weight is 0.788. Save the file and run with 3 bits for the weights.

## What we measured

Webots R2027a, with the random numbers of the file (`SEED = 1`). The robot has fallen when it leans more than 57° (1 radian). The average lean is taken
without the sign.

| Setting | Average lean | Largest lean | Result |
| --- | --- | --- | --- |
| As delivered | 3.1° | 16° | stands |
| 1. A: weights with 5 bits (also 6 and 8) | 3.1° | 16° | stands |
| 1. B: weights with 4 bits (168 bytes) | 4.1° | 30° | stands, but leans twice as far |
| 1. C: weights with 3 bits | | | **falls after 9.1 s** (with 2 bits after 3.3 s) |
| 2. All 8 bits, ruler 16 times too long | 3.4° | 19° | stands |
| 2. All 8 bits, ruler 4 times too short | | | **falls after 8.9 s** |
| 3. All 4 bits, ruler 1 | 4.3° | 23° | stands |
| 3. All 4 bits, ruler 4 times too long | | | **falls after 9.7 s** |
| 4. D: calculation 16 ms | 3.5° | 21° | stands |
| 4. Calculation 20 ms | 3.8° | 31° | stands, with little reserve |
| 4. E: calculation 26 ms | | | **falls after 4.2 s** |
| 5. F: 2 ms, pauses of 120 ms (average 3.9 ms) | | | **falls after 3.7 s** |
| 6. Pauses of 150 ms every 2 s, `SEED` 1 | 3.3° | 33° | stands |
| 6. The same with `SEED` 2, 3, 4, 5, 6 | | | **falls** after 34.2, 9.3, 34.8, 24.6 and 34.2 s |

**How much of this is luck?** We ran 14 settings with other values of `SEED`:

| Setting | Runs that ended with a fall |
| --- | --- |
| as delivered; weights with 5 or 4 bits; all 8 bits, ruler 16; all 4 bits, ruler 1 | 0 of 20 each |
| calculation 20 ms (largest lean 31° to 32°) | 0 of 10 |
| weights with 3 bits; all 8 bits, ruler 0.25; all 4 bits, ruler 2 | 20 of 20 each |
| all 4 bits, ruler 4 | 9 of 9 |
| pauses of 80 ms, about every second | 8 of 20 |
| pauses of 120 ms, about every 2 seconds | 10 of 20 |
| pauses of 150 ms, about every 2 seconds | 12 of 20 |
| pauses of 120 ms, about every second | 16 of 20 |

Another value of `SEED` changes the pauses and the small errors of the sensors. The pauses decide: without them the largest lean was 16° in all 20 runs.

- **Experiment 1.** From 8 down to 5 bits the robot stands as before. This network needs much less precision than ordinary numbers have. With 3 bits 157 of
  the 336 weights become zero.
- **Experiments 2 and 3.** A ruler that is too short cuts off the largest values, and the robot needs them after a push. With 8 bits a ruler that
  is too long does little harm, because there are 127 marks on each side of zero. With 4 bits there are only 7 marks. With a ruler of 4 the step between two marks is
  more than half of the largest value of the test drive.
- **Experiment 4.** Two things change at once: the answer is older, and there are fewer answers, because the next calculation starts only when the
  last one is ready. With 16 ms there are 62 decisions per second, with 26 ms 38.
- **Experiment 5.** The average hides the pauses: 3.9 ms in F, 16 ms in D. The worst case shows them: 122 ms in F, 16 ms in D.
- **Experiment 6.** A pause does harm when the robot needs the computer most: during a push, and in the second after it, while it recovers. So the same pauses can be
  harmless for 42 seconds or end with a fall after 4. That is why such errors are found late.
- **Experiment 7.** No. With a ruler for each neuron only 97 weights become zero instead of 157, and the robot still falls, after 3.8 s instead of 9.1 s. We
  tried it with seven values of `SEED`. This network is so small that it has no reserve for 3 bits. In large networks one ruler for each filter helps a lot (lecture D4.2).

**What to take away.** Measure how few bits are enough, and then leave some reserve. Ask for the worst calculation time, and repeat a test before you believe it.

## What the simulation leaves out

- The slow computer is imitated: the program holds an answer back before the wheels get it. Your own computer is fast enough.
- The weights are rounded, but Python still calculates with ordinary decimal numbers. The number of bytes is a calculation: 336 weights times the bits, packed without gaps.
  A microcontroller would calculate with whole numbers and round once more inside. We did not test that.
- The offsets of the neurons (biases) keep all their digits. There are only 33 of them.
- A formula alone would also balance this robot. We use a network because it is small enough to look into.
- The motors are strong and the floor is not slippery. The cup is fixed to the tray and empty: "stands" says nothing about the coffee.

## Going further

- Find the largest `LOOP_MS`. In our runs 50 ms stood and 60 ms fell. What does the lecture on control (A2) say about it?
- Set `WEIGHT_BITS` = 4, `VALUE_BITS` = 4 and `RANGE` = 2. In our run the robot fell after 40.7 s, almost at the end. With 20 other values of `SEED` it fell after 3.7 to
  29.0 s. How long must a test be before you believe it?
- Let the program notice that it is late. `robot.time - computer.looked` is the age of the command, in seconds (before the first answer `computer.looked` is `None`).
  If it is above a limit, use the acceleration 0, so that the wheels keep their speed. Is this better than keeping the last acceleration? Try the limits 30, 50 and
  80 ms, each with several values of `SEED`. Do this only in the simulation. None of these limits is proven to be safe, and a real robot of this kind needs a tested
  way to stop.

## Answers to paper and pencil

With 8 bits one step is 1.27 / 127 = 0.01. The stored numbers are 62, -127, 5, 31 and -88, and exactly the same weights come back.
With 3 bits one step is 1.27 / 3 = 0.423. The stored numbers are 1, -3, 0, 1 and -2, and the values 0.42, -1.27, 0, 0.42 and -0.85 come back. So 0.05 disappears,
and 0.62 and 0.31 become the same.

---
World, network and program written for this course. You may change and reuse them freely.
