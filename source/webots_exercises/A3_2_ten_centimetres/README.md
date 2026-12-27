# A3, part 2: Stop ten centimetres before the wall

Introduction to Robotics, exercise for lecture A3, part 2. Not collected, not graded.

A cart drives towards a wall ten times and tries to stop 10 cm before it. The motor has no errors, but the distance sensor is noisy, late, and shows too much.

## Before you open the world

The first run may begin by itself, so guess first. The program starts without a filter and without corrections. Will the cart stop too early or too late? Write down what you expect.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as for exercise A1.
2. In Webots: File > Open World, then choose `worlds/ten_centimetres.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The green line on the floor is the target. At the end the console prints the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## Data sheet of the distance sensor

| | |
| --- | --- |
| Range | 0.02 to 3 m |
| Measurements per second | 100 |
| Noise (one standard deviation) | 15 mm |
| Offset | up to 40 mm, different for each device, constant |
| Delay from measurement to output | 60 ms |
| Remark | Dust can cause single measurements that are much too short |

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the upper picture shows where the cart stopped, one row for each drive. Stops that are farther away than 60 cm are drawn at its edge. Below it are the distances over time: the sensor (grey), the truth (teal)
  and your estimate (orange).
- **Results:** every finished run becomes a line of the table: average and spread (standard deviation) of the ten stops, and the number of crashes.
  A crash counts as 0 mm in both.
  In this exercise a *drive* is one approach to the wall, and a *run* is ten drives with the same settings.
- **Fast** (at the top) does not wait for real time. Ten drives take about 40 seconds in real time.

The program is `controllers/stop/stop.py`. The values at the top are the same as in the panel. You can also change them there:
save the file and reload the world (File > Reload World). The panel replaces them only until you close Webots, and it never changes your file.

## The three tools

- **Filter.** `FILTER = "mean"` or `"median"`, and `WINDOW` = number of measurements it looks at.
- **Calibration.** `CALIBRATE = True`: the cart stands still at exactly 500 mm and measures. Then set `OFFSET` in metres, and set `CALIBRATE` back to `False`,
  or the cart does not drive.
- **Time.** The value that you use is old. The sensor needs 60 ms. A filter over N measurements adds about (N - 1) / 2 times 10 ms.
  Set `DELAY` to the sum, in seconds.

The seventh value, `SEED`, chooses other random numbers for the noise and the dust.

## Eight experiments

The buttons of the panel set all seven values, so it does not matter what you have changed in the file. What is not named here is as delivered.

| No. | Settings | Predict first |
| --- | --- | --- |
| 1 | As delivered: `SPEED = 0.5`, `FILTER = "none"`, `WINDOW = 1`, `OFFSET = 0`, `DELAY = 0` | Will it stop too early or too late? |
| 2 | `FILTER = "mean"`, then `"median"`, both with `WINDOW = 9` | What does each of them do with the dust? |
| 3 | `WINDOW = 41`, with the mean and with the median | Is a calmer signal better? |
| 4 | `CALIBRATE = True`. Then `CALIBRATE = False` and your `OFFSET`, with the median of 9 | Which number do you take, mean or median? |
| 5 | As 4, and your `DELAY` | By how much does the average change? |
| 6 | As 5, and `SPEED = 1.0` | Is the average still within 1 cm of the target? |
| 7 | Median of 9, `DELAY = 0` and `OFFSET = 0.085`. First `SPEED = 0.5`, then `1.0` | Good at 0.5 m/s. And at 1.0 m/s? |
| 8 | `SEED = 1`, first as delivered, then with the settings of experiment 5 | Ten other drives: how much does the average change? |

In experiments 4 and 5 calculate your own number first. The button uses ours.

## What we measured

Webots R2027a. Ten drives each. The random numbers are the same in every simulation, so you should get almost the same results.

| Experiment | Average | Spread | Crashes |
| --- | --- | --- | --- |
| 1. As delivered | 284 mm | 130 mm | 0 of 10 |
| 2. Mean of 9 | 39 mm | 37 mm | 0 |
| 2. Median of 9 | 18 mm | 9 mm | 1 |
| 3. Mean of 41 | | | **10 of 10** |
| 3. Median of 41 | | | **10 of 10** |
| 4. `OFFSET = 0.035` | 50 mm | 8 mm | 0 |
| 5. The same with `DELAY = 0.10` | **98 mm** | 9 mm | 0 |
| 6. The same at 1.0 m/s | 107 mm | 10 mm | 0 |
| 7. All in the offset, 0.5 m/s | 98 mm | 9 mm | 0 |
| 7. All in the offset, 1.0 m/s | 53 mm | 11 mm | 0 |
| 8. Other noise, as delivered | 192 mm | 107 mm | 0 |
| 8. Other noise, settings of experiment 5 | 101 mm | 9 mm | 0 |

Calibration at 500 mm: mean 523 mm, median 535 mm, standard deviation 67 mm.

- **Experiment 1.** The cart brakes as soon as one single value is small enough. One speck of dust does this.
- **Experiment 2.** One speck of dust spoils a mean. The median ignores it. The stops now lie close together, but at the wrong place.
- **Experiment 3.** 41 measurements make the value 200 ms old, and the sensor adds 60 ms. In 260 ms the cart moves 13 cm. It wanted to stop 10 cm before the wall.
- **Experiment 4.** The dust pulls the mean down, so take the median: 535 - 500 = 35 mm.
- **Experiment 5.** 60 ms from the sensor and 40 ms from the filter. 0.5 m/s × 0.1 s = 50 mm, and the average moved by 48 mm.
- **Experiment 6.** The program multiplies the delay with the speed, so the average is still within 1 cm of the target at 1.0 m/s. The single stops differ a little more.
- **Experiment 7.** An offset and a delay look the same as long as the speed does not change. Correct each error where it comes from.
- **Experiment 8.** Ten drives are few. We calculated 100 other sets of ten drives (`SEED` = 1 to 100). Each range is for one column alone: 87 to 94 of the 100 sets lie in it, a few below and a few above.
  Average and spread together: 79 to 86 of the 100 sets lie in both ranges of their row.

  | Settings | Average of ten drives | Spread |
  | --- | --- | --- |
  | As delivered | 170 to 320 mm | 80 to 160 mm |
  | Mean of 9 | 20 to 42 mm | 11 to 39 mm |
  | Median of 9 | 12 to 19 mm | 4 to 10 mm |
  | Settings of experiment 5 | 97 to 105 mm | 5 to 11 mm |

  With the settings of experiment 5 the average was between 95 and 107 mm in all 100 sets, and there was no crash. With the mean of 9 our ten drives had more dust than usual: a spread of about 20 mm is typical.
  With the median of 9, without corrections, there was a crash in 23 of the 100 sets.

**What to take away.** A filter makes the result *repeatable*. It does not make it *right*. And every filter costs time.

## What the simulation leaves out

- The sensor does not know its own range. Dust can make a value smaller than 0.02 m, close to the wall even negative. A real sensor marks such a value as "not valid", or the
  program has to do it (see below).
- The cart slides on a straight line and cannot really hit the wall. The program calls it a crash when the gap is below 2 mm. Real wheels can slip, above all when they brake.
- The offset stays the same at each distance and each temperature, and the delay is always exactly 60 ms. The cart keeps its speed exactly and brakes with exactly 2 m/s².
- The program works in steps of 10 ms. At 0.5 m/s this is 5 mm, so the stops are 5 mm apart. The steps can also move the stop a little, and it depends on the speed by how much:
  with a perfect sensor the cart would stop at 100 mm at 0.5 m/s, and at 105 mm at 1.0 m/s (calculated).
- **People.** This exercise is about measuring. A real robot that must not hit a person needs more than one sensor and one program: devices that are made and checked for safety (lecture E3).

## Going further

- **Read the data sheet again.** Its range begins at 0.02 m. Let the program leave out all values that are not possible. Replace the line `measurements.append(value)` by

  ```python
            if 0.02 <= value <= 3.0:
                measurements.append(value)
  ```

  The grey line of the panel still shows everything that the sensor says. Your estimate now uses only the possible values.
  The mean of 9 now stops at 19 ± 9 mm and not at 39 ± 37 mm. The spread is better, but the average is further away from 100 mm. Why? Before, the dust sometimes made the cart brake early.
  This was no help, only luck. Add `OFFSET = 0.035` and `DELAY = 0.10`: 97 ± 7 mm with the check, 118 ± 27 mm without it.
  While a value is missing, the program works with the older ones. For one step this is no problem. **A real robot needs a rule for a longer time without a valid value: it has to stop.**
- **A long filter with the right delay.** The median of 41 with `OFFSET = 0.035` and `DELAY = 0.26` stops at 102 ± 8 mm, at 1.0 m/s at 113 ± 15 mm, and at 1.5 m/s at
  106 ± 17 mm. So a long filter can work if the speed is constant and known. Think of a situation in which it is not.
- **Use the speed inside the filter.** Predict where the wall should be now, and correct the prediction a little with each measurement.
  This is the idea of a Kalman filter. It also calculates how large the correction should be. You will meet it in part C.

---
World and program written for this course. You may change and reuse them freely.
