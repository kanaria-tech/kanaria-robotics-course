# C1, part 2: The bad radio

Introduction to Robotics, exercise for lecture C1, part 2. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A robot drives through a corridor, but the program that steers it runs on a laptop. The laser scans go to the laptop by radio, the speed
commands come back by radio. In this run the radio loses nothing. The laptop and the robot look for new messages every 0.02 s.
**How old is a scan when the robot gets the command that belongs to it: 0 ms, about 40 ms, or about 400 ms?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. You do **not** need ROS.
2. In Webots: File > Open World, then choose `worlds/bad_radio.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The robot drives through a corridor with four bends to the green line.
   The board shows the path of the robot (left) and the age of the scan behind the last command (right).
   At the end the console prints a report.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press the button.
- **Your own values:** change the values and press **Run with these values**.
- **This run:** the corridor from above with the path of the robot. The curve below shows the age of the scan behind the last command. It goes on rising until the next command arrives, also while the watchdog has stopped the robot.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table. If the window is narrow, move the table to the side to see all columns.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/remote/remote.py`. The eight values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The button of an experiment changes the values that it names and takes all others as delivered, also if you have changed the file.
The function `steer` is made for this corridor and is correct in every experiment. The error is not in it.

## The radio

- `LOSS = 0.3` means: each packet gets lost with a probability of 30%, in both directions. Which ones, that is luck.
- It carries 250 kilobytes per second in each direction, in packets of at most 1.5 kB. A scan is one packet. A picture of 20 kB needs 14 packets. The scans and the camera share the way to the laptop.
  The commands and the message "start!" share the way back.
- A topic that is `"best_effort"` sends every message once.
- A topic that is `"reliable"` sends one message after the other. If there is no answer after 0.1 s, it sends the message again.
  The following messages wait. The second number (`depth`) says how many may wait. If there are more, the oldest one is thrown away.
- The laptop and the robot look for new messages every 0.02 s.
- `LUCK` decides which packets are lost. The same number gives the same run again.

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | How old is a scan when the robot gets the command that belongs to it? |
| 2 | `LOSS = 0.2`, then also `START = ("reliable", 1)` | About every fifth packet is lost, and each message is sent once. What can go wrong? |
| 3 | `START` stays reliable, `LOSS = 0.4`, then `0.6` | Does the robot still arrive? How long does it take? |
| 4 | `LOSS = 0.4`, `START` reliable, `SCAN` and `COMMAND` both `("reliable", 100)` | Everything is repeated until it arrives. Better? |
| 5 | The same with `("reliable", 1)` for all three | Does the short queue save the robot? |
| 6 | All values as at the start, `CAMERA = 20`, then `30` | A camera shares the radio. When is the radio full? |
| 7 | As 5, with `LUCK = 2`, `3`, `4`, `5` | Does the robot crash every time? |
| 8 | The folder `tests`, see below | Which two of the four tests will fail? |

**A test finds an error (8).** The folder `tests` needs no simulator. The function `must_stop(ranges, stop_at)` in `safety.py` is the heart of a
safety node. It gets a list of distances in metres and the limit, and it gives back `True` (stop now) or `False`. In a terminal, in the folder of the exercise:

```
cd tests
python3 test_safety.py
```

(On Windows the command may be `py test_safety.py`.) As delivered: 2 passed, 2 failed. Find out why. In Python, try `import math` and then `min([math.nan, 0.5, 3.1])`.
Repair `safety.py` until all four tests pass. Then write two tests of your own.
Which other strange lists can a laser send? Two ideas: every value is `math.nan`. And `-math.inf`, which means "too near to measure". Does your repair pass them?

## What we measured

Webots R2027a, `LUCK = 1`. On a straight piece, the robot touches the wall when it is 38 cm away from the middle.
"Age on arrival" is the time from the scan to the arrival of the command that was calculated from it. "Typical" is the value in the middle (median).
After the arrival the robot goes on with this command until the next one comes, and the scan behind it gets older. The curve in the panel shows this, so it goes
higher than the numbers here. Example: with 60% loss each command is 40 ms old on arrival, but in a gap the robot drives on with it until the watchdog stops it
0.5 s later. The scan behind its movement is then about half a second old.

| Experiment | Result | Largest distance from the middle | Age on arrival: typical, oldest |
| --- | --- | --- | --- |
| 1. As delivered | arrives after 13.8 s | 8 cm | 40 ms, 40 ms |
| 2. `LOSS = 0.2` | **never starts** | | |
| 2. The same, `START` reliable | arrives after 13.9 s | 8 cm | 40 ms, 40 ms |
| 3. `LOSS = 0.4` | arrives after 15.0 s, stopped by the watchdog for 1.1 s | 10 cm | 40 ms, 40 ms |
| 3. `LOSS = 0.6` | arrives after 24.2 s, stopped by the watchdog for 9.7 s | 21 cm | 40 ms, 40 ms |
| 4. `LOSS = 0.4`, reliable, 100 may wait | **crash** after 8.7 s | | 280 ms, 1,100 ms |
| 5. `LOSS = 0.4`, reliable, 1 may wait | **crash** after 10.8 s | | 140 ms, 660 ms |
| 6. `CAMERA = 20` | arrives after 13.8 s | 9 cm | 120 ms, 120 ms |
| 6. `CAMERA = 30` | **crash** after 4.6 s | | 620 ms, 1,040 ms |
| 7. `LUCK = 4` | arrives after 15.0 s | 26 cm | 160 ms, 740 ms |
| 7. `LUCK = 2`, `3`, `5` | **crash** after 11.6 s, 10.9 s, 9.6 s | | 150 to 210 ms, 600 to 740 ms |

One run can be luck. So we let the program drive 200 times for each setting, with `LUCK` from 1 to 200. This was done without Webots, with a calculated laser
(`START` is reliable, except in the first line). We compared it with Webots, 55 runs with the same losses: 52 ended in the same way. In the others the
robot passes the wall very closely, and the noise of the laser decides.

| Runs of 200 that arrive | 20% lost | 30% lost | 40% lost | 60% lost |
| --- | --- | --- | --- | --- |
| all best effort, also `START` | 151 | | | |
| best effort | 200 | 200 | 200 | 190 |
| reliable, 1 may wait | 200 | 185 | 64 | 0 |
| reliable, 100 may wait | 197 | 60 | 0 | 0 |

**What to take away**

- In a stream, one lost message is rarely a problem. The next one is already on its way. An **old** message is a problem.
- For a message that is sent only once, it is the other way round. `START` must be reliable.
- "Reliable" does not make a radio better. Fewer messages are missing, but the next ones have to wait, and delay crashes robots (lecture A1).
- A picture of 30 kB, 10 times per second, makes 300 kB/s. Together with the scans (15 kB/s) this is more than the 250 kB/s of the radio.
  The rest waits, and the queue becomes longer and longer. No packet is lost, and the robot crashes.
- The watchdog on the robot turns a dead connection into a stop. With 60% loss it stops the robot again and again, for 9.7 s in total.
  It is no full protection: 10 of 200 runs still touched the wall. And it does not notice commands that arrive in time but were calculated from old scans.
- One success says little. Repeat, count, then report.

## What the simulation leaves out

- The radio is a small model: every packet is lost independently, a reliable topic sends one message at a time, and it repeats after 0.1 s.
  In a real building losses come in groups. The real protocols (DDS, Zenoh, Wi-Fi itself) repeat faster and in cleverer ways.
  That lost messages turn into waiting is real. The exact limits belong to this model.
- The program moves the robot directly. There are no wheels with friction and no braking distance.
- A perfect radio gives 40 ms: the way there and back takes about 16 ms, the rest is waiting for the next look every 0.02 s.
  A real program also needs time to calculate.

## Going further

- The steering program could protect itself: it could look at the time of a scan and ignore old ones. In `tools.py`, function `run`,
  `message[0]` is the time of the scan and `t` is the time now.
- Run the steering on the robot and send only the goal by radio. What is the best place for a control loop?
  Every experiment here is a reason for "as close to the motor as possible".
- Drive more slowly: try `SPEED = 0.4` in experiment 4. It does not help. We tried 0.2, 0.4 and 0.6 m/s without Webots, 40 runs each: not one arrived.
  Why? Look at the curve of the age in the panel. How does it develop with time?
- With a real ROS 2 and two computers of your own, in a network of your own and **without a robot that can move**, you can make a bad network yourself. It hits
  everything that this computer sends, also other programs, and only this one direction. On Linux: `sudo tc qdisc add dev wlan0 root netem loss 20%`
  (and `sudo tc qdisc del dev wlan0 root` afterwards). Then compare `best_effort` and `reliable` with `ros2 topic delay`.

---
World and program written for this course. You may change and reuse them freely.
