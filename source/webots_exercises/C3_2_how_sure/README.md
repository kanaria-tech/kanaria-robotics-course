# C3, part 2: How sure are you?

Introduction to Robotics, exercise for lecture C3, part 2. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other package is needed.
2. **First a guess, on paper.** In the first run the filter listens only to the wheels. Does its ellipse grow or shrink during the minute?
   Is the robot inside at the end? Write it down now, because this run starts by itself.
3. In Webots: File > Open World, then choose `worlds/how_sure.wbt`. Nothing is downloaded. If the simulation is paused, press play.
   A robot drives laps for one minute and counts the turns of its wheels. Four **radio beacons** stand in the corners. A beacon tells only
   the distance, wrong by about 10 cm. About ten times per second one of them answers.
4. A Kalman filter estimates where the robot is. At the top of the window you see the truth (teal), the estimate (orange), and every
   2.4 s a violet **95% ellipse**: the truth should be inside in about 95% of the time.
5. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The robot does not steer with the estimate. So every run has the same path, and you can compare the runs.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the laps from above, and two curves: the real error (orange), and half of the length of the ellipse (violet).
  When the orange curve is above the violet one, the truth is outside of the ellipse. It can also be outside when orange is lower, because
  an ellipse is not as wide as it is long. The third number above the map says it exactly.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/estimate/estimate.py`: an extended Kalman filter in 40 lines. The seven values at the top are the same as in
the panel. You can also change them there: save the file and reset the simulation. The panel replaces them only until you close Webots,
and it never changes your file. `RANGE_NOISE`, `GATE`, `REFLECTIONS` and `SEED` change something only when the filter listens to the beacons.

At the end you read the average error, the worst error, how often the truth was inside the ellipse, and one word about the uncertainty:

- **too sure**: the truth was inside in less than 85% of the time (rounded to whole percent). The filter reports a smaller error than it has.
- **too careful**: not too sure, and an ellipse of half the size would still contain the truth in more than 95% of the time.
- **fits**: neither of the two. We chose these limits. This is a rough test of one run. One minute is short, so exactly 95% would be too much to ask.

The first two seconds (20 steps) do not count, because the filter starts at the right place.

## Seven experiments

Write down what you expect before each run.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing: only the wheels | Does the ellipse grow or shrink? |
| 2 | `USE_BEACONS = True` | Each distance is wrong by about 10 cm. How wrong is the place, on average? |
| 3 | As 2, and `RANGE_NOISE = 0.01`, then `1.0` | The filter gets a wrong number for the beacons: 1 cm, then 1 m. Which of the two is worse? |
| 4 | As 2, and `WHEEL_NOISE = 0.001` | The filter expects almost no error of the wheels. Does it still listen to the beacons? |
| 5 | As 2, and `LISTEN_TO = [0]`, with `SEED = 4`, `3` and `6` | One distance is a circle. Is one beacon enough? |
| 6 | As 2, and `REFLECTIONS = True` | About one distance in eight gets 0.6 to 2 m extra, on top of the usual error. Can the filter live with that? |
| 7 | As 6, and `GATE = 3` | The filter now ignores a distance that is more than three sigma away. What does this change? |

`RANGE_NOISE` and `WHEEL_NOISE` change only what the filter **expects**. The beacons and the wheels stay the same.

## What we measured

Webots R2027a. The random errors of the beacons are the same in every run with the same `SEED`, so you get the same numbers.

| Experiment | Average error | Worst error | Truth in the ellipse | The uncertainty |
| --- | --- | --- | --- | --- |
| 1. Only the wheels | 75 cm | 172 cm | 97% | fits |
| 2. Wheels and beacons | **5 cm** | 13 cm | 99% | fits |
| 3. `RANGE_NOISE = 0.01` | 10 cm | 27 cm | 3% | **too sure** |
| 3. `RANGE_NOISE = 1.0` | 14 cm | 22 cm | 100% | too careful |
| 4. `WHEEL_NOISE = 0.001` | 42 cm | 76 cm | 2% | **too sure** |
| 5. One beacon, `SEED = 4` | 32 cm | 103 cm | 89% | fits |
| 5. One beacon, `SEED = 3` | 24 cm | 92 cm | 95% | fits |
| 5. One beacon, `SEED = 6` | 17 cm | 72 cm | 100% | fits |
| 6. With reflections | 19 cm | 80 cm | 31% | **too sure** |
| 7. With reflections and `GATE = 3` | **5 cm** | 15 cm | 98% | fits |

- **Experiment 1.** The right wheel is half a percent larger than the program assumes, so the laps slowly turn. The filter is wrong by up to
  1.7 m, but its ellipse is large enough to say so. This is a good filter with poor information. But it expects random errors, and this error
  is constant. After two minutes the truth would be inside in only about 73% of the time (calculated without Webots).
- **Experiment 2.** More than 600 distances arrive in one minute. The wheels connect them, and together they give a place.
- **Experiment 3.** With 0.01 the filter follows every error of the beacons, and half of the length of its ellipse is only about 3 cm. With 1.0 it hardly listens.
  Its error is larger, but its ellipse contains the truth all the time.
- **Experiment 4.** This is the dangerous one. P is nearly zero, so K is nearly zero, and the filter almost ignores the beacons.
- **Experiment 5.** Every distance says: the robot is somewhere on this circle around the beacon. The wheels say how it moved from one circle
  to the next, and only few places fit to both. This works for a while, and the result depends on luck. Beacon 0 answers four times less often
  than all four together, but this is not the main reason: with all four beacons and only every fifth answer the error is about 7 cm
  (calculated without Webots).
- **Experiments 6 and 7.** The filter calculates with bells, and a bell does not know outliers. So one absurd distance pulls it away, and
  the ellipse stays small. The gate asks before each correction whether the surprise is likely.

**What is luck here?** We repeated four experiments in Webots with at least ten other values of `SEED`. Experiments 2 and 7: 4 to 5 cm.
Experiment 6: 19 to 25 cm. Experiment 5: 17 to 33 cm, 26 cm on average. Ten runs are a small sample, and rare results are missing in it. In 200 runs
without Webots experiment 2 gave 3.6 to 5.3 cm, experiment 7 3.6 to 5.6 cm, experiment 6 15 to 28 cm and experiment 5 11 to 36 cm.
So the first run of experiment 5 is one of the unlucky ones, and one run alone says little about it.

**What to take away.** A filter needs two things: measurements, and the right numbers for how good they are.
The most dangerous filter is not the one with the largest error. It is the one that is wrong and reports a small uncertainty.

## What the simulation leaves out

- The beacons are a small model in `tools.py`: the true distance plus a random error. Real radio beacons (UWB, lecture A3) also have
  constant errors that depend on the place.
- The filter starts at the right place. Finding the place without any idea at the start is the job of a particle filter (lecture C3.4).
- "Truth in the ellipse" needs the truth. On a real robot nobody tells you. There you look at the surprises: more than two sigma in only
  about 5% of the cases (lecture C3.3).

## Going further

- A gate that is too narrow: experiment 2 with `GATE = 0.5`. We got 52 cm, and the truth was inside the ellipse in 33% of the time. With other
  values of `SEED` it was between 35 and 90 cm (200 runs without Webots).
  Count in `update()` how many distances the gate ignores.
- Start the filter at the wrong place. Take the values of experiment 2 and write `state[0] += 1` in the line before `while`. The filter now starts one metre beside the robot. How long
  does it need to find the truth? And with `GATE = 3`?
- Give the robot a compass. Write a function `update_compass(state, P, measured)` that receives the measured direction in radians and returns the new
  `state` and `P`, like `update()`. H is `[0, 0, 1]`, and the expected value is `state[2]`. For the measurement take
  `world.truth()[2] + random.gauss(0, 0.05)` (and `import random` at the top): here the truth only plays the part of the compass. So the variance of
  the measurement is `0.05 ** 2`. Call the function in every step, after `predict()`. The surprise is a difference of two directions: bring it
  between -pi and pi first. With wheels and compass, without beacons, we got 3 cm.

---
World and program written for this course. You may change and reuse them freely.
