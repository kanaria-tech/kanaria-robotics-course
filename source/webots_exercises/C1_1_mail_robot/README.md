# C1, part 1: The mail robot

Introduction to Robotics, exercise for lecture C1, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself. So write your guess down now. The robot drives along a corridor with 1 m/s, turns left at the corner and
drives towards a box. It has one rule: if the free way ahead is less than 0.6 m, stop. The distance is measured from the laser in the middle
of the robot, and the robot itself needs 0.17 m.

Where does it stop: about 0.6 m before the box, nearer than that, or does it touch the box? Write down your answer and your reason.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. You do **not** need ROS.
2. In Webots: File > Open World, then choose `worlds/mail_robot.wbt`. Nothing is downloaded.
3. The first run starts by itself. It is experiment 1, for which you have written down your guess. If the simulation is paused, press play.
   The board shows the five nodes of the program, teal while they work, and the map that the robot draws.
   When the robot stands still, the console prints a report.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the corridor from above with the way of the robot. When the run is finished, the map of the mapper appears as teal dots.
  The curve below shows how much time has passed since the last command.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/mail/mail.py`. The seven values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The buttons of the experiments use the delivered values for everything that they do not name, also if you have changed the file. If you work without the panel, put the delivered values back into the file before you compare with our table.

## Five nodes that do not know each other

```
laser_driver --/scan--> navigator --/cmd_vel--> base_driver --/odom--> navigator
                '-----> mapper                          vision (reads door signs, slowly)
```

| Node | Listens to | Publishes |
| --- | --- | --- |
| laser_driver | the laser | `/scan`, 10 times per second. Each scan is 0.16 s old when it comes out |
| base_driver | `/cmd_vel` | `/odom`, 50 times per second. It keeps the last command until a new one comes |
| navigator | `/scan`, `/odom` | `/cmd_vel`, one command for each scan that it reads |
| mapper | `/scan` and the memory of all positions (transform buffer) | the picture on the board |
| vision | a clock, once per second | nothing. It only needs time |

The navigator and the vision node share one worker: only one of them can work at a time. A scan that has to wait for the worker is thrown
away when a newer one comes, and then it gives no command. The rule of the navigator is in `navigator.py`, 27 lines. It looks only at the
20 beams around straight ahead, and it does not check them while it turns. Nothing beside or behind the robot stops it. `tinyros.py` is a very small copy of the ideas of ROS 2: node, publisher, subscription, timer,
executor (the worker), transform buffer, bag (a recording). The names are the same as in the real thing. Read it, it has 108 lines.

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (the run that starts by itself) | `STOP_AT` is 0.6 m. Where does the robot stop? |
| 2 | `VISION_TIME = 0.6` | The vision node has nothing to do with driving. Does it matter? |
| 3 | `VISION_TIME = 0.6`, `VISION_ALONE = True` | What does a worker of its own change? |
| 4 | `LASER_DIES_AT = 6.0` | The laser driver stops for ever. What does the robot do? |
| 5 | `LASER_DIES_AT = 6.0`, `WATCHDOG = 0.3`, then a working laser with `WATCHDOG = 0.05` | Where does it stop now? And is a faster watchdog better? |
| 6 | `USE_STAMP = False` | What happens to the drive, and what to the map? |
| 7 | `STOP_AT = 1.2` | Would the robot stop earlier? Where? Ask the recording first, then the robot |
| 8 | `SPEED = 1.6`, `1.9`, `2.2`, `2.5` | With `STOP_AT = 0.6`, how fast may the robot drive so that it never touches the box? |

**The recording (for experiment 7).** `recordings/as_delivered.jsonl` holds all messages of experiment 1. In a terminal, in the folder of the exercise:

```
python3 replay.py
```

It gives the recorded scans and positions to the navigator again, with four values of `STOP_AT`, and prints when the navigator says "stop" for the
first time. No robot, no Webots. (On Windows the command may be `py replay.py`.) The recording fits only as long as the navigator gives the same
commands at the same moments as the recorded one. If this ends before the first stop, the program says at which second.
Every run in Webots writes its messages to `recordings/last_run.jsonl`, over those of the run before.
`python3 replay.py recordings/last_run.jsonl` replays them. If you want to keep a recording, give the file another name.

**How fast? (8)** Calculate first: a scan is 0.16 s old, the next one comes up to 0.1 s later, and the robot itself needs 0.17 m.

## What we measured

Webots R2027a. Webots uses the same random numbers in every run, so your numbers should be the same or very near.
Distances are measured from the laser in the middle of the robot; the robot has a radius of 17 cm.
The error of the map is the average distance from a measured point to the nearest wall or side of the box. It uses every fourth beam, up to 6 m.

| Experiment | Result | Longest wait of the navigator for its worker | Map: average error, points more than 10 cm wrong |
| --- | --- | --- | --- |
| 1. As delivered | stops after 9.4 s, 40 cm before the box | 0 ms | 0.3 cm, 0% |
| 2. Slow vision node | **crash** into the box after 9.6 s | 600 ms | 0.3 cm, 0% |
| 3. The same, vision with a worker of its own | stops after 9.4 s, 40 cm before the box | 0 ms | 0.3 cm, 0% |
| 4. The laser driver dies | **crash** into the box after 9.6 s | 0 ms | 0.3 cm, 0% |
| 5. The same with a watchdog of 0.3 s | stops on the way after 6.3 s | 0 ms | 0.3 cm, 0% |
| 5. Working laser, watchdog of 0.05 s | stop and go, stops after 15.3 s, 46 cm before the box | 0 ms | 0.3 cm, 0% |
| 6. The mapper uses the newest position | stops after 9.4 s, 40 cm before the box | 0 ms | 5.9 cm, 26% |
| 7. `STOP_AT = 1.2` | stops after 4.3 s in the corner, at x = 4.00 m | 0 ms | 0.3 cm, 0% |
| 8. `SPEED = 1.6` and `1.9` | stops after 6.5 s and 5.8 s, 32 cm and 20 cm before the box | 0 ms | 0.3 cm, 0% |
| 8. `SPEED = 2.2` and `2.5` | **crash** into the box after 5.2 s and 4.7 s | 0 ms | 0.3 cm, 0% |

Messages in experiment 1, in 10.8 seconds: 106 on `/scan`, 106 on `/cmd_vel`, 542 on `/odom`. Together 754 messages, 328 kB. `replay.py` says:

| `STOP_AT` | The navigator says "stop" for the first time ... |
| --- | --- |
| 0.4 | not where the recorded robot stopped. What comes then, this recording cannot say |
| 0.6 | after 9.4 s at y = 3.60 m, as in the recording |
| 0.8 | after 9.2 s at y = 3.40 m |
| 1.2 | after 4.3 s at x = 4.00 m, in the **corner**, long before the box |

In the corner the wall opposite is nearer than 1.2 m. The simulation of experiment 7 agrees with the replay: the robot stops at x = 4.00 m.

How fast (8): in the worst case the robot has driven 0.16 s + 0.1 s after the last scan that said "free". (0.6 − 0.17) m / 0.26 s = 1.65 m/s.
In steps of 0.1 m/s, our robot stopped up to 2.1 m/s and touched the box from 2.2 m/s. Above 1.65 m/s it is luck: it depends on where the robot is
when the next scan is taken. A designer takes the worst case.

**What to take away**

- Two callbacks of the same executor share one worker. A slow one makes the fast one late, although the two nodes have no topic in common.
  With another start of the slow one, the pause can fall at a harmless moment. Then the error is still there, and nobody sees it.
- `STOP_AT` is 0.6 m, but the robot stops at 0.4 m. One scan says 0.66 m: drive on. The next one says 0.56 m: stop. This scan is 0.16 s old,
  and the robot has driven 16 cm since then. This is the delay from lecture A1.
- A subscriber gets no message when its publisher dies. Silence is not an error message. A watchdog turns silence into a stop.
  It must wait longer than the normal time between two commands (0.1 s here), or it stops a healthy robot.
- Our watchdog hears only the silence of the navigator. It helps here because this navigator is silent when no scan comes. A navigator that goes
  on sending old commands would keep it quiet. So each node must watch its own input.
- A measurement belongs to the moment at which it was taken. In a turn, 0.16 s are enough to bend a wall.
- A recording repeats what came **in**. It cannot show what would have happened afterwards, because the recorded robot does not react.

## What the simulation leaves out

- The program moves the robot directly. There are no wheels that slip and no braking distance. A real robot needs more space.
  A crash means: the circle of 17 cm around the laser has reached a wall or the box.
- The vision node looks at no pictures. It only keeps its worker busy for `VISION_TIME`.
- `/odom` comes from the exact position. Real odometry drifts, and then the map is wrong for another reason, too (lecture C3).
- Everything runs in one process and in simulated time, in steps of 0.02 s. Only the delays that we have put in are there: the age of a scan and the
  time of the vision node. The delays of a real computer and of a network come in part 2.
- In real ROS 2 the executor, the queues and the watchdog have more settings. The ideas are the same.
- The stop of this robot and its watchdog are rules in ordinary programs. They do not protect people: lecture E3 shows what has to do that.
  Before anybody touches a real robot: robot down on a support, power disconnected, checked. An emergency stop is not enough.

## Going further

- Write a sixth node, a `logger`. Once per second it prints the smallest distance **straight ahead** in the newest scan. No other node has to be changed.
  Begin like this in `mail.py`, before `world.run(...)`:

  ```python
  logger_worker = ros.Executor()               # add it to the list of workers in world.run(...)
  logger = ros.Node("logger", logger_worker)
  # a subscription to "/scan" keeps the newest scan, a timer of 1.0 s prints min(scan["ranges"][170:190])
  ```

  What should it print before the first scan comes, and what after the laser driver has died?
- Run experiment 2, then `python3 replay.py recordings/last_run.jsonl`. In the replay the navigator never waits for a worker. Does it say "stop"
  before the crash? So was its rule wrong, or something else? The program also says that the recording fits only for the first second. Why?
  Which experiment gives the complete answer?
- **With a real ROS 2.** The folder `ros2_version` holds a similar robot for ROS 2: a corridor with a box, computed in Python, no Webots.
  We ran it with ROS 2 Lyrical Luth in December 2026. After that we corrected `robot.py` (the last angle and the time stamp of the scan, one
  transform that was published twice, and the place of the laser, which now comes from `post.urdf`). This version has not run with ROS 2 yet;
  we tested its parts without ROS. If ROS 2 is installed (for example in a container, `ros:lyrical` plus the packages `robot_state_publisher` and `rviz2`):

  **These programs send speed commands on `/cmd_vel`.** A real robot that hears them would obey. So use a computer that is in no network with a
  robot. Give the first two lines below in every terminal, before anything else. With them your programs look for other programs only on this computer.
  This is no lock: a program on another computer that knows the address of yours can still connect.

  Our small robot listens to the message type `Twist`. Many real drive controllers, also the one in part 2 of this lecture, want `TwistStamped`, a
  `Twist` with a time stamp. If the topic has the right name but another type, no command arrives. `ros2 topic info /cmd_vel -v` shows the types.

```
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST        # in every terminal
unset ROS_STATIC_PEERS ROS_DISCOVERY_SERVER           # in every terminal: no addresses of other computers
cd ros2_version
ros2 launch ./post.launch.py          # starts the robot, the safety node and robot_state_publisher
rviz2 -d post.rviz                    # second terminal: look at it
ros2 topic list                       # third terminal: ask
ros2 topic hz /scan
ros2 param set /safety_stop stop_at 0.5
ros2 bag record --topics /scan /odom /tf /tf_static /cmd_vel
```

---
World and program written for this course. You may change and reuse them freely.
