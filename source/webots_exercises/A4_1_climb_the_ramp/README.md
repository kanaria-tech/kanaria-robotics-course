# A4, part 1: Climb the ramp

Introduction to Robotics, exercise for lecture A4, part 1. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. First do the short calculation with a pencil (below), and write down what you expect: does the robot arrive with gear 10? Then in
   Webots: File > Open World, and choose `worlds/ramp.wbt`. Nothing is downloaded. The first run starts by itself. It has the values in
   the program, so it is experiment 1.
3. If the simulation is paused, press play. A delivery robot (20 kg, with a load of 20 kg) drives to a ramp of 12°. It has to reach
   the green line at the top. The board shows the speed of the wheels, and the current and the temperature of one motor (both motors do the
   same work). At the end the console prints the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the temperature of the wire in the motor, and a map of all runs. Each run puts one mark on the map, above its gear:
  a green dot arrived (with its speed on the ramp), a red cross did not. The map shows only runs with the same speed, load and battery.
  A dot does not say that the robot kept the speed that we ordered: read the number beside it.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/climb/climb.py`. The first four values at the top are the same as in the panel, and the function
`motor(...)` has the formulas of the lecture. You can also change the values there: save the file and reload the world. The panel
replaces them only until you close Webots, and it never changes your file.

"Current on the ramp" and "speed on the ramp" are averages between 2 m and 3 m from the start. There the robot climbs almost evenly. The run
ends when the front wheels are behind the green line. If the motor gets too hot on the way, the run counts as "motor too hot", also if the
robot still rolls over the line.

## Data sheet of the motor (the robot has two of them, one for each rear wheel)

| | |
| --- | --- |
| Voltage | 24 V |
| Resistance of the winding (the wire in the motor) | 1.2 ohm |
| Torque constant | 0.05 Nm per ampere |
| Current, continuous | 4 A |
| Current when it is blocked, at 24 V | 20 A |
| Highest temperature of the winding | 125 °C, then the driver switches off |
| Rotor inertia | 0.00005 kg m² |

Gear efficiency 80%. Wheel radius 0.1 m. The numbers are invented, but typical for a motor of this size.

## Before you open the world: some minutes with a pencil

- Which force pulls the robot down the ramp? (40 kg, sin 12° = 0.208)
- Which torque must each rear wheel deliver?
- With which gear ratio does each motor need less than 4 A?
- How fast does the motor turn at 24 V without load, and which gear ratio still allows 1 m/s?
- Then write down your guess for experiment 1: does the robot arrive with gear 10?

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (`GEAR = 10`) | Does it arrive? |
| 2 | `GEAR = 5` | What happens at the foot of the ramp? |
| 3 | `GEAR = 30`, then `100` | Which one is faster? Which one stays cooler? |
| 4 | `SPEED = 2.0` with `GEAR = 30`, `20`, `15` | Which of these three gears is the fastest? What does it cost? |
| 5 | `GEAR = 30`, first with `LOAD = 20.0`, then with `LOAD = 60.0` | Twice the total weight: how much more heat? |
| 6 | `GEAR = 40`, first with `BATTERY = 24.0`, then with `BATTERY = 18.0` | What does a weak battery take away on this ramp: force or speed? |

All other values stay as delivered.

**Find the window (7).** Press **Back to the values in the program**. Then change only `GEAR` and try at least five gears between 8 and
150. Which gears bring the load to the top? Which one would you buy? Your calculation asks for more than the map: 1 m/s, on a ramp
without an end. So compare the speed, too.

**Keep the speed (8).** We ordered 1 m/s, but the robot climbs more slowly. Take `GEAR = 30`, and the other values as delivered. The program
gives the voltage for the wanted speed without load, plus a part for the present error (a P controller, lecture A2, part 2). Keep both, and
add an I part in `climb.py`:

- before the loop: `total = 0.0`
- in the formula for `voltage`: `+ 1.0 * GEAR * total`
- after the line with the limits of the battery: `if abs(voltage) < BATTERY: total += error * 0.004` (0.004 s is one time step). At the
  limit nothing is added, because more voltage is not possible there.

Try other numbers than 1.0, too. The goal is 0.99 to 1.01 m/s on the ramp. Press **Clear the table** first: the map does not know that the
program has changed.

## What we measured

Webots R2027a. Small differences on your computer are normal. "Heat" is the energy lost in the wires of both motors.

| Experiment | Result | Hottest | Current on the ramp | Speed on the ramp | Heat |
| --- | --- | --- | --- | --- | --- |
| 1. GEAR 10 | **motor too hot** after 5.5 s, rolls back | 125 °C | 10.2 A | 0.65 m/s | 1,095 J |
| 2. GEAR 5 | stops on the ramp, **motor too hot** after 4.2 s | 125 °C | | | 1,056 J |
| 3. GEAR 30 | arrives after 5.9 s | 41 °C | 3.4 A | 0.96 m/s | 180 J |
| 3. GEAR 100 | arrives after 12.2 s | 28 °C | 1.0 A | 0.46 m/s | 42 J |
| 4. SPEED 2.0, GEAR 30 | 4.2 s | 39 °C | 3.4 A | 1.33 m/s | 159 J |
| 4. SPEED 2.0, GEAR 20 | 3.3 s | 53 °C | 5.1 A | 1.79 m/s | 309 J |
| 4. SPEED 2.0, GEAR 15 | 3.2 s | 71 °C | 6.8 A | 1.84 m/s | 502 J |
| 5. GEAR 30, LOAD 60 | 6.1 s | 78 °C | 6.8 A | 0.92 m/s | 594 J |
| 6. GEAR 40, BATTERY 24 | 5.8 s | 35 °C | 2.5 A | 0.98 m/s | 111 J |
| 6. GEAR 40, BATTERY 18 | 7.3 s | 34 °C | 2.5 A | 0.75 m/s | 109 J |

The window (7), with 1 m/s ordered:

| Gear | 15 | 20 | 25 | 30 | 40 | 45 | 50 | 60 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Time to the top | 6.5 s | 6.1 s | 6.0 s | 5.9 s | 5.8 s | 5.9 s | 6.4 s | 7.6 s | 12.2 s |
| Hottest | 81 °C | 58 °C | 47 °C | 41 °C | 35 °C | 33 °C | 32 °C | 31 °C | 28 °C |
| Speed on the ramp | 0.84 m/s | 0.91 m/s | 0.94 m/s | 0.96 m/s | 0.98 m/s | 0.95 m/s | 0.86 m/s | 0.73 m/s | 0.46 m/s |

All of them arrive. Up to gear 40 the simple controller costs a little speed, less and less. Behind it the 24 V are not enough any more.

Our I part (8) has the number 1.0. With gear 30 the robot then climbs with 1.00 m/s and arrives after 5.7 s. Gear 10 does not get
better: the motor is too hot after 4.8 s.

**What to take away**

- The motor of experiment 1 is strong enough, for five seconds. The torque that a motor can give for a moment is not the torque that it
  can give all day.
- With gear 5 the robot stands still on the ramp, and the motor gets hot although nothing moves. All the electricity becomes heat.
- Twice the torque needs twice the current and makes four times the heat in each second. In experiment 5 the total is 3.3 times as large,
  because a part of the heat comes from the start and the flat floor.
- Too much gear makes the robot slow. Between "too hot" and "too slow" lies a window. If the motor must climb with 1 m/s for ever, it
  reaches from 26 to 42. Below 26 the motor gets too hot in the end. Above 42 the battery of 24 V is not enough for 1 m/s.
- The map asks for less: a run counts when the robot is at the top before a motor is too hot. This ramp is short, so gear 15 arrives, too.
  Gear 60 and gear 100 arrive as well, but far below 1 m/s. A longer ramp would not make them faster.
- The load decides the current, and the voltage decides the speed. So the weak battery of experiment 6 takes away speed. The greatest
  torque of the motor becomes smaller as well, by a quarter, but this ramp does not need it.

## What the simulation leaves out

- The current limit of a real driver, the friction in the bearings and the losses in the iron of the motor.
- The winding has a single temperature. It heats up as fast as the thin wire of a real motor, not as slowly as its housing. Its
  resistance is constant; in a real motor it grows with the temperature.
- Every run begins with a cold motor. A real robot climbs again before the motor is cold.
- The battery has always the same voltage. A real one loses some when much current flows.
- The load has its place low in the robot, also when it is heavy. A real one could tip over.
- A real delivery robot needs a brake that holds without electricity. Here the robot rolls back when the driver switches off.
- One climb is short. On an endless ramp, gear 20 would also get too hot (the calculation says 187 °C). Gear 30 would stay at 97 °C.
- The gear loses 20% in both directions. When the robot slips back, the wheel turns the motor, and the friction in the gear helps to brake.
- The rotor behind its gear is a heavy disc on the axle. Its size is right while the motor drives the wheel. It should be larger while the
  robot slips back, and this is left out.

## Going further

- Print torque times wheel speed (mechanical power) and voltage times current (electrical power). Where is the efficiency highest?
- Add a current limit of 8 A to `motor(...)`, as real drivers have. Which gears still work?

---
World and program written for this course. You may change and reuse them freely.
