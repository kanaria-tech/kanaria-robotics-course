# E8: Build before you buy

Introduction to Robotics, exercise for lecture E8. Not collected, not graded.

You do not need any hardware, and you do not need to buy anything. The folder `sheets` helps you when you do build a robot.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

In this run **Bookworm**, a small robot, has the cheapest list of parts, for 90 euros: plastic motors, wheels of 65 mm, and four small cells with 6 V at
rest. It carries two books (1 kg) 2 m along a flat floor. The program asks for 0.35 m/s and takes one second to reach this speed. At most 12 s are
allowed. While the motors work, the voltage of the battery falls. Below 4.5 V the computer starts again.

1. Does the robot arrive, and after how many seconds?
2. What is the lowest voltage of the battery in this run?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/library.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. **Bookworm**, a small robot with two wheels, carries two books (1 kg) along a corridor.
   The console first prints the six budgets of its parts, and at the end the result of the run.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose parts, target speed and task, and press **Run with these values**.
- **This run:** the six budgets of your list, and the way of the robot seen from above.
- **Results:** every finished run becomes a line of the table. You can compare the ways and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/bookworm/bookworm.py`. The values at the top are the same as in the panel. The panel replaces them
only until you close Webots, and it never changes your file. The shop with all numbers is `controllers/bookworm/parts.py`.

## The task

> Bookworm carries two books (1 kg) from the lending desk to the reading table, 6 m with one ramp, in at most 30 s, and stops
> within 10 cm of the line, in 9 of 10 runs.

One table for the simulated robot and for a real one:

| | Version 1 | Version 2, the whole task |
| --- | --- | --- |
| Way | 2 m on the flat floor | 6 m, with a ramp of 1.15 m that is 10 cm high (5 degrees) |
| Time | at most 12 s | at most 30 s |
| The clock | starts with the word "start", and runs until the robot has stood still for 0.6 s (a person with a stopwatch: about half a second) | the same |
| Place | the middle between the wheels is at most 10 cm before or behind the green line, and at most 30 cm to the side. The line is 60 cm wide | the same |
| How often | 9 of 10 runs with the same robot. One run in the simulator is only one run | the same |

The simulator also ends a run when the middle of the robot is more than 47.5 cm to the side. The wall is then only 2 cm away from a wheel.

You have 150 euros. The prices are rounded examples of December 2026, no offers.

A budget compares what your list **needs** with what is **allowed**. Above 100% it is too much, above 70% it is close. The bars are
calculated with the data sheets, for every robot of this list. The robot that drives (`ROBOT = 1, 2, 3 ...`) can be a little better or worse.

## Nine experiments

The buttons in the panel set everything. If you change the file instead, begin each time with the values as delivered:
`MOTOR = "plastic"`, `WHEEL = 65`, `BATTERY = "cells"`, `COMPUTER = "small"`, `GUIDE = "count"`, `TASK = "short"`, `SPEED = 0.35`, `START = 1.0`,
`ROBOT = 0`, `SICK = 0`, `TEST = "drive"`, `LEFT = 1.0`, `RIGHT = 1.0`. The table says what is different from them.

| No. | Different from the values as delivered | Predict first |
| --- | --- | --- |
| 1 | Nothing: the cheapest list, 90 euros, version 1 | Does it work? (Your guess from the beginning) |
| 2 | `TASK = "whole"` | The same robot on the ramp |
| 3 | `TASK = "whole"`, `BATTERY = "pack7"` | Is a better battery enough? |
| 4 | `TASK = "whole"`, `BATTERY = "pack11"`, `WHEEL = 80`, `GUIDE = "tape"`, `START = 0.0`, and `MOTOR = "slow"`, `"middle"`, `"fast"` | Which motor does the job? |
| 5 | as 4 with `MOTOR = "fast"`, but `START = 1.0`. Then also `TEST = "battery"` (both wheels held) and `TEST = "one wheel"` | What does a soft start change? What if a wheel is stuck? |
| 6 | as 3 with `ROBOT = 1`, `2`, `3`. Then the same with `GUIDE = "tape"`. Then `TASK = "whole"`, `MOTOR = "middle"`, `WHEEL = 80`, `BATTERY = "pack11"` | How many of three robots arrive? |
| 7 | `SICK = 1` to `6`, and the tests under `TEST` | Six robots, six faults. Which one is it? |
| 8 | `SICK = 4`, then `SICK = 4` and `LEFT = 0.98` | Can a number repair a wheel? |
| 9 | `TEST = "rule"`, and your own function `strong_enough` | For how many of 48 lists is the rule right? |

`SPEED` is a **target**: a weak motor stays below it. `START` is the time in which the program raises this target.
With `SICK = 1` to `6` you get the robot of another group. Its list is fixed, so your parts, task, speed, soft start and robot number are not used.

**The race:** which list is the cheapest one that brings all of the first ten robots with unequal parts (`ROBOT = 1` to `10`) to the table?

**For experiment 7:** let the robot drive first and look. Then choose one test. Each test costs minutes, as in real life. A healthy
robot is the middle motor with 80 mm wheels, the pack of 11.1 V and `GUIDE = "count"`. It gives these values:

| Test | A healthy robot |
| --- | --- |
| Battery, 2 min | at rest 11.1 V, with both wheels held 10.7 V (only in the simulator, see below) |
| Wheels in the air at half power, 5 min | both wheels 55 rpm, 50 mA in each motor |
| Push 1 m, 5 min | both wheels count 100.0 cm |
| Sensor, 5 min | median of the good readings 50.0 cm, 2 of 106 readings useless |

**Never hold a wheel of a real robot that has power**, and do not let a robot push against a wall: fingers are caught, and a motor or its
driver can be damaged within seconds. On a real robot the program stores the lowest voltage while it drives. Program 3 below shows how.

**For experiment 9:** first compare the torque and also the turns. Then think of one rule that uses all four numbers together. "Right" is
judged by 20 random robots for each list, at 0.35 m/s on the ramp. "Strong enough" speaks only about torque and turns. It does not say that the
list can be built: the price, the voltage limit of the motor, the start with full power and a wheel that is held are not part of it.
The results are at the end of this file.

## What the simulator said

Webots R2027a. Small differences on your computer are normal. These are robots exactly as on paper.

| Experiment | Result | Time | Lowest voltage | Largest current of the battery | of one motor |
| --- | --- | --- | --- | --- | --- |
| 1. Cheapest list, 2 m | arrives | 7.3 s | 4.8 V | 1.1 A | 0.5 A |
| 2. Cheapest list, whole task | restarts at the ramp; stopped after 8 restarts | | 4.4 V | 1.4 A | 0.8 A |
| 3. Pack of 7.4 V, 110 euros | arrives | 18.7 s | 7.2 V | 1.3 A | 0.8 A |
| 4. Slow motor | arrives too late | 50.5 s | 10.5 V | 3.1 A | 1.5 A |
| 4. Middle motor | arrives | 18.5 s | 10.5 V | 3.1 A | 1.5 A |
| 4. Fast motor, 159 euros | the battery switches off | | 0 V | 8.0 A | 4.0 A |
| 5. Fast motor, soft start | arrives | 18.8 s | 11.0 V | 0.5 A | 0.9 A |
| 5. Fast motor, both wheels held | the battery switches off | | 9.5 V before | 8.0 A | 4.0 A |
| 5. Fast motor, one wheel held | the battery **stays on** | | 10.2 V | 4.3 A | 4.3 A |
| The good list: 4, middle motor, with a soft start, 147 euros | arrives | 18.7 s | 11.0 V | 0.4 A | 0.3 A |

Look at the last column of the middle motor in experiment 4. The data sheet says 1.0 A when the shaft is held, and the run shows 1.5 A. This happens
while the robot brakes: the program drives the motor against its own movement. So the current of a held motor is **not** the largest one.

**Sixty robots with unequal parts for each list** (`ROBOT = 1` to `60`): cables that nobody weighed, a battery that is not full, wheels that differ.

| List | Euros | Robots 1 to 3 | Robots 1 to 60 |
| --- | --- | --- | --- |
| Cheapest list, only 2 m | 90 | 0 of 3 | 1 of 60 |
| Plastic motor, 65 mm, pack 7.4 V, counts its wheels, 2 m | 110 | 3 of 3 | 60 of 60 |
| The same list, whole task | 110 | 2 of 3 | 25 of 60 |
| The same list with a tape on the floor | 118 | 3 of 3 | 60 of 60 |
| The same with 80 mm wheels | 120 | 2 of 3 | 54 of 60 |
| Middle motor, 80 mm, pack 7.4 V, tape | 140 | 2 of 3 | 54 of 60 |
| The same, but with a target of 0.25 m/s | 140 | 3 of 3 | 60 of 60 |
| Middle motor, 80 mm, pack 11.1 V, counts its wheels | 139 | 2 of 3 | 25 of 60 |
| The same list with a tape on the floor | 147 | 3 of 3 | 60 of 60 |

Three robots say little. Compare the two columns.

*When was this measured?* All on 27 December 2026. After the last correction of the program we drove the single robots and robots 1 to 10
of each list again. No drive ended in another way; some times and currents changed a little. Robots 11 to 60 are from the version before.

**What to take away**

- A robot that works on paper has the average parts of a data sheet. Your parts are not the average.
- A tape for 8 euros helps more robots than better motors, a better battery and larger wheels for 29 euros.
- Where a robot has the choice between a stronger motor and a slower drive, the slower drive is free.
- One test often answers several questions. Think about the test before you take a screwdriver.

## The motor driver and its currents

The shop gives every robot two small motor drivers, one for each motor. They are part of the 52 euros for "driver, distance sensor, converter,
cables, switch, fuse, screws". Their numbers are close to a real board: 1.3 A for a long time, 3.5 A for less than a second, 4.5 to 37 V,
signals of 3.3 V. Compare these numbers with **one** motor, at the voltage of a **full** battery:

| Motor and pack | Held, full battery | Driver, 1.3 A for a long time |
| --- | --- | --- |
| Middle, 11.1 V (full 12.6 V) | 1.05 A | enough |
| Slow, 11.1 V | 0.95 A | enough |
| Plastic, 7.4 V (full 8.4 V) | 2.1 A | not enough: the driver must limit the current, and the program must stop when a wheel does not turn |
| Fast, 11.1 V | 5.3 A | far too much. Take another driver and another battery |

The fuse and the wires are chosen by a person who has learned it. This person needs the currents above, for one and for both motors, and the limit
of the battery (here: 3 A for a long time, its board switches off at 5 A).

The simulated robot has **no** model of the driver. A real driver limits the current by itself, and it can become too hot and switch off.
The console warns you when a list needs more than the driver allows. The torque bar says 364 mNm for the middle motor at 11.1 V, and the
rule of experiment 9 uses 379 mNm: the bar also takes off the voltage that is lost in the battery and the friction in the gears.

## The sheets

Seven files in the folder `sheets`. They open in every browser, also without a network. Click into a field, write, and save or print the
page: 1 wish and test, 2 parts list, 3 order of building, 4 first start, 5 fault diary, 6 test runs, 7 day of the demonstration.

## Three first programs for a real board

The folder `first_programs` holds three short programs in MicroPython for a small microcontroller board (Raspberry Pi Pico 2 or similar).
Use them in this order, together with sheets 3 and 4:

1. `1_look.py` only reads: battery, both wheel counters, distance. Nothing moves.
2. `2_one_wheel.py` turns one wheel in the air, up to half power. It needs the counter of this wheel.
3. `3_drive.py` drives 2 s and stops by itself: also when something is in front of it, when the sensor does not answer, and when the battery is low.

**A program is never the only protection.** All three switch the motors off after an error, and the driver goes first. But a program can hang, a wire can
come off, and a driver can break. So there is a main switch that a hand can reach at any moment, the wheels are in the air for the first test, and in
program 3 one person walks beside the robot. **The battery is out of the robot before anybody changes a wire.**

- **Before you start:** a qualified person checks the wiring. Under 18: together with an adult.
- We tested the programs only on a computer, with a stand-in for the board. **Nobody has tried them on a real board yet.** Compare every pin at
  the top of each program with your own wiring page.
- **`COUNTS`** is how often *one* counter wire goes from 0 to 1 in one turn of the *wheel*. Many data sheets count four times as much.
  Test it by hand: ten turns of a wheel of 80 mm are 251 cm.
- **Two motor drivers.** Pin 15 switches both on (often called SLEEP or STBY). It must be 0 when the board starts. A driver with one pin for the power and one
  for the direction: some have a further pin that chooses this way of working. In our example (`DRV8876`) this pin, PMODE, goes to minus **before** the battery goes in.
- **The distance sensor.** `time_pulse_us` gives −2 when the answer does not begin in time, and −1 when it does not end in time. −2 is a wrong pin or a bad plug: the
  robot stops. −1 usually means that nothing is near: the robot **drives on**. But a turned wall or a curtain also sends no echo. A wire that is always 1 also gives −1. So the
  program looks at the wire before it asks: if it is already 1, this counts as "no answer".
- **Two places need resistors.** A distance sensor for 5 V needs 1 kΩ and 2 kΩ in its echo wire, because the board allows only 3.3 V. Put them on the side of the
  board, so that the wire reads 0 when the plug is out. The battery voltage reaches the board through 39 kΩ and 10 kΩ.
- **The lowest voltage** that program 3 prints is the lowest one that it has *seen*. It looks once in 20 ms, and a shorter dip can be missed. It stops at 9.9 V (3.3 V for each cell)
  to protect the battery. This is another limit than the 4.5 V of the simulator, where the computer starts again.
- **Other parts, other numbers.** The three programs belong to the good list: three cells (11.1 V), motors of 126 rpm at 12 V, wheels of 80 mm. For the list with plastic motors write
  `CELLS = 2`, `TURNS = 200 * 3.7 * CELLS / 6` and `WHEEL = 0.065` in program 3, and `AROUND = 20.42` in program 1. Look first whether your motors allow the 8.4 V of a full pack.
- They are for the first metres of version 1. Version 2 needs more: a program that follows the tape and corrects its speed.

## What this simulation leaves out

- **Heat, wear and breaking parts.** Plastic gears may wear out under 2 kg. The simulation cannot tell you.
- **The motor driver:** its limits, its heat and its own losses.
- **Electrical noise, wrong wiring and software faults.** Here every cable is right, except for the bad plugs in experiment 7. The noise of the two sensors
  and the friction are simple random numbers.
- **The spread of real parts.** How much the robots with unequal parts differ is our own assumption. It is written in `parts.py`, function `real`.
- **Floors.** Here the floor is smooth and grips well everywhere, and there is only one ramp.
- **The plastic motor is invented.** Ours allows 9 V and has a counter. Many cheap plastic motors allow only 6 V and have no counter.
  Read the data sheet before you connect one to a pack of 7.4 V.

Nobody has built this robot. All numbers above are calculated or simulated.

## Going further

- Bookworm drives one way. Let it bring the empty tray back to the desk: which budget changes most?
- Put your own parts into `parts.py`: weight, turns, torque and voltage from a data sheet that you found.
- Weigh your real robot, measure its battery, and put these numbers into `parts.py` in place of ours.

## Answers (read this last)

**Experiment 7.** 1 left wheel loose on its shaft: pushed 1 m, the left counter says 2.8 cm. 2 bad plug at the battery: 10.1 V at rest, 1.8 V with both wheels held.
3 tight gears on the right: 20 rpm and 312 mA, instead of 55 rpm and 50 mA. 4 left wheel 2% too small: its counter says 102.1 cm.
5 bad plug at the distance sensor: 41 of 106 readings are useless. 6 bad plug at the right counter: it says 78.1 cm.

**Experiment 9.** The rule as delivered is right for 19 of 48 lists: it calls 29 weak motors strong. If it also compares the turns, it is right for 35. The rule of the
lecture is right for 43: the needed torque as a share of the torque when held, plus the needed turns as a share of the turns without load,
together at most 85%, both at the voltage of the battery. Four weak lists still pass, and these are the ones that cost you money.

---
World and program written for this course. You may change and reuse them freely.
