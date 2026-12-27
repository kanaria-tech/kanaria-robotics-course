# A1: Your first loop

Introduction to Robotics, exercise for lecture A1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself. So write your guess down now. A small robot, the TurtleBot3, drives for two minutes through a round
room with ten wooden boxes. It has one rule: if something ahead is closer than half a metre, it turns. If not, it drives.

Does it ever touch a box? Write down yes or no, and your reason.

## Start

1. Install Webots R2027a (https://cyberbotics.com, free) and Python 3.
2. In Webots: File > Open World, then choose `worlds/first_loop.wbt`.
3. The first run starts by itself. It is experiment 1, for which you have written down your guess. If the simulation is paused, press play.
   After two simulated minutes the robot stops, and the console prints how far it came and if it touched something.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the way of the robot from above, and the free way ahead that the laser sees.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time. Two simulated minutes then take a few seconds.

The program is `controllers/first_loop/first_loop.py`, and you can read all of it. The eight values at the top are the same
as in the panel. You can also change them there: save the file and reset the simulation. The panel replaces them only until
you close Webots, and it never changes your file.

- To run with your own numbers from the file, press **Back to the values in the program**.
- The buttons of the experiments always use the numbers of this README, also if you have changed the file.

## Six experiments

Write down your prediction before you press Run. Our results stand further down, under “What we measured”. Read them only after your own runs.

| No. | Change | Question |
| --- | --- | --- |
| 1 | Nothing | Does it ever touch a box? |
| 2 | `STOP_AT = 0.15` | Braver, or just reckless? |
| 3 | `CRUISE = 6.67` and `STOP_AT = 0.3`; then also `DELAY = 20` | How much does delay matter? |
| 4 | `BOXES = False`, `RIGHT_WHEEL = 0.97`, `SECONDS = 10` | How far off the line is it after ten seconds? |
| 5 | `LIST_DEVICES = True`, `SECONDS = 10` | How many sensors, how many motors? |
| 6 | `STOP_AT = 0.25`, then `ROOM = 1` to `10` | In how many of the ten rooms does the robot keep the promise? |

**Experiment 3:** with `DELAY = 20` the robot does not use the newest scan, but the one from 20 steps ago (1.28 seconds).
In the first 1.28 seconds there is no scan that is so old. Until then it uses its very first one.

**Experiment 5:** the names are printed in the Webots console, and in the panel under "What the program prints".

**Experiment 6:** the promise of the lecture is: the robot drives at least 10 metres in two minutes and touches nothing.
In the rooms 1 to 10 the boxes stand in other places. The panel has one button for each room.

What the words in the table of results mean:

- **Driven** counts every small movement.
- **Touched something:** the first contact with a box or the wall, higher than 3 cm above the floor.
- **Stuck:** for five seconds or longer the robot stays within 5 cm and turns by less than 20 degrees. The time is the beginning of this rest.
  If the robot gets free again, the word goes away.
- **Promise** is checked after two minutes, also if your test is longer. A shorter test has no answer.

## What we measured

Webots R2027a, two simulated minutes per run (experiments 4 and 5: ten seconds). Small differences on your computer are normal.

1. It drove 14.6 m and touched nothing. This is one run in one room, so it is no proof for other rooms.
2. It touched a box after 16 seconds and stayed there. 5.6 m, most of it trembling between turning and driving.
3. Fresh data: 22.8 m, and it touched nothing. Data 1.28 s old: it touched a box after 10 seconds and stayed there, 2.4 m.
   The scanner is then only 6 cm away from the box and does not see it any more (it sees nothing nearer than 12 cm). So the rule says that the way is free.
4. 14 cm to the right after driving 1.3 m, and turned by 13 degrees.
5. Eight devices. Sensing: laser scanner, two wheel position sensors, accelerometer, gyroscope, compass. Acting: two wheel motors.
6. At 25 cm it kept the promise in 4 of 10 rooms: 2, 3, 6 and 10. In the others it touched a box. At 30 cm and at 50 cm it kept the promise in all ten.
   Ten good rooms are no proof either: by the rule of three from the lecture, it may still fail in up to 3 of 10 rooms (3 ÷ 10 = 30%).

## Going further

Rebuild the light-seeking vehicle from the lecture: let each wheel speed depend on the distances on one side of the robot. Cross the "wires" and see what changes.

---
The robot model in `protos/` is the TurtleBot3 Burger of Webots (Cyberbotics, Apache License 2.0, text in
`protos/LICENSE_TurtleBot3Burger.txt`). We changed it: one more field for the control panel, plain colours, and an own model of the
laser scanner. The room, the boxes and the scanner are own models of this course. The places of the boxes in room 0 follow the sample
world `turtlebot3_burger` of Webots.
