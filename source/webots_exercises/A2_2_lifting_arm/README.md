# A2, part 2: Hold an arm against gravity

Introduction to Robotics, exercise for lecture A2, part 2. Not collected, not graded.

## Before you open the world: one guess

The first run starts by itself. An arm hangs down. The program pulls it towards a green horizontal line like a spring: `KP = 20`, and nothing else.
Where will the arm come to rest: on the line, above it or below it? By how many degrees? Write it down before you open the world.
You can also calculate it, see "Eight experiments".

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as for exercise A1.
2. In Webots: File > Open World, then choose `worlds/lifting_arm.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The arm hangs down. The controller lifts it towards the green line and draws the angle over time.
   After 6 seconds the console prints a short report. Compare it with your guess.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The arm has a mass of 1.2 kg. Its centre of mass is 0.30 m from the joint.
The motor gets a **torque**, not a position, so the program has to carry the weight. The motor can do 12 Nm.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Most values also work while the arm moves.
- **This run:** the angle of the arm with the target, and below it the question "Who pushes?": the torque that P, I,
  D and the known weight ask for. The dark line is what the motor really gets: the sum, but never more than `MAX_TORQUE`.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/pid/pid.py`. The values at the top are the same as in the panel. You can also change them there:
save the file and reload the world (File > Reload World). The panel replaces them only until you close Webots, and it never changes your file.

| Value | As delivered | What it is |
| --- | --- | --- |
| `KP`, `KI`, `KD` | 20, 0, 0 | How stiff, how much memory, how much brake |
| `GRAVITY` | `False` | `True`: the program adds the torque that carries the weight |
| `MASS` | 1.2 kg | The mass that the program assumes for this. The real mass stays 1.2 kg |
| `EVERY` | 1 | The program looks at the arm in every 1st, 2nd, 25th ... time step of 2 ms |
| `TARGET` | 0° | 0 is horizontal, -90 is hanging down |
| `MAX_TORQUE` | 12 Nm | The program never asks for more |
| `LOAD` | 0 kg | A load on the real arm that the program does not know |
| `SECONDS` | 6 s | Time until the report |

## What the result says

- **Mean error, last 0.5 s:** target minus angle, average of the last half second. A positive number means that the arm is too low. If the arm has come to rest, this is
  the final error of the lecture. If it still swings, the number depends on the part of the swing that falls into this half second. Then read "still swings by" as well.
- **Highest above the line:** how far the arm went above the target.
- **Still swings by:** the difference between the highest and the lowest angle in the last half second.
- **Stays within 2° after:** from this time until the report the arm is not more than 2° away from the target. If this is not true for the last half second, the report says "never".
- **Average error from second 2 on:** the root of the mean of the squared errors, as in the lecture. You need it for a target that moves.

After the report the controller goes on, so the arm stays up. You can still move the live sliders.

## Eight experiments

If a value is not named in a line, it is as delivered. The buttons of the panel do this for you, also if you have changed the values in the file.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing: `KP = 20`, `KI = 0`, `KD = 0` | Does the arm come to rest on the line? |
| 2 | `KD = 1`, then `KD = 3` | What does D repair, and what not? |
| 3 | `KD = 3` and `KP = 40`, then `100` | How does the error at rest change? |
| 4 | `KD = 3` and `KI = 10`, `40`, `120` | What does it cost to remove the error faster? |
| 5 | `KD = 3`, `GRAVITY = True`. Then also `MASS = 0.9` | What happens with the right mass, and with a wrong one? |
| 6 | `KD = 3`, `GRAVITY = True` and `EVERY = 25`, then `40` | How rarely may the program look at the arm? |
| 7 | `KD = 3`, `LOAD = 0.5`. Then with `GRAVITY = True`. Then with `KI = 40`. Then with `KI = 10` and `GRAVITY = True` | The program does not know the load. Which controller comes closest to the line? |
| 8 | Your own values | Can you do better than we did? |

**Calculate experiment 1 with a pencil.** The arm rests where the torque of the controller equals the torque of the weight:

    KP * error = m * g * c * cos(error)       with m = 1.2 kg, g = 9.81 m/s², c = 0.30 m, error in radians

First take cos(error) = 1 and calculate the error. Then put this error into the cosine and calculate once more. The second answer is almost the same, because the arm
is nearly horizontal. One radian is 57.3°.

**Tune it yourself (8).** Do this only in the simulation, never with a real robot. Press **Back to the values in the program**, set `SECONDS` to 60 and `MAX_TORQUE` to 2, and press
**Run with these values**. Then move the sliders while the arm moves. The four steps of the lecture:
(1) Does the arm move towards the target with only 2 Nm? Then go back to 12. (2) Raise P until the arm comes near the line.
(3) Add D until the swinging stops. (4) Add a little I until the final error disappears. Change `TARGET` to test. At the end run your values with `SECONDS = 6` and compare.

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Mean error, last 0.5 s | Highest above the line | Stays within 2° after |
| --- | --- | --- | --- |
| 1. `KP = 20` | 10.0°, still swings by 14° | 49.1° | never |
| 2. `KD = 1` | 10.0° | 13.8° | never |
| 2. `KD = 3` | 10.0° | 0.0° | never |
| 3. `KP = 40` | 5.0° | 0.0° | never |
| 3. `KP = 100` | 2.0° | 17.2° | never |
| 4. `KI = 10` | 0.3°, still getting smaller | 0.0° | 2.04 s |
| 4. `KI = 40` | 0.0° | 7.3° | 1.15 s |
| 4. `KI = 120` | 0.0° | 26.3° | 1.14 s |
| 5. Right mass | 0.0° | 0.0° | 0.46 s |
| 5. `MASS = 0.9` | 2.5° | 0.0° | never |
| 6. Every 50 ms | 0.0° | 1.0° | 0.67 s |
| 6. Every 80 ms | 10.6°, still swings by 35° | 12.3° | never |
| 7. Load, P and D | 13.9° | 0.0° | never |
| 7. Load, P, D and the known weight | 4.2° | 0.0° | never |
| 7. Load, P, I and D | 0.0° | 4.8° | 0.92 s |
| 7. Load, all with a little I | 0.0° | 1.1° | 0.41 s |

- **Experiments 1 to 3.** P gives torque only if there is an error, so an error must stay. D stops the swinging and does nothing against the final error,
  because an arm that stands still has no speed. More P makes the error smaller, and then the arm needs more D. In run 1 the arm still swings, so its 10.0° are an average and not yet a place of rest. (With `KP = 100` the error is 2.02°, a little more than 2°, so the report says "never".)
- **Experiment 4.** I removes the error. With a little I (`KI = 10`) the arm does not go above the line, but it comes close more slowly, and after 6 seconds 0.3° are left.
  `KI = 40` is faster and goes 7° above the line. `KI = 120` goes much higher and saves no time.
- **Experiment 5.** Knowing the weight in advance is faster than the three controllers with I from experiment 4, as long as the number is right. With 0.9 kg a quarter of the mass is
  missing, and a quarter of the 10° is left.
- **Experiment 6.** The same good gains fail if the program looks at the arm too rarely. We searched for the limit in runs of 20 seconds: with a look every 60 ms the arm still
  comes to rest, after 6 seconds. With 62 ms it goes on swinging. Near this limit small details of a simulation change the numbers, so your swing may be smaller or larger than ours.
  The first look, and with it the first torque, comes after the first 50 or 80 ms.
- **Experiment 7.** The known weight helps, but the unknown half kilogram stays as an error of 4.2°. I supplies the missing torque without knowing the load.
  The best run has both: the known weight, and a little I for the rest.

## What the simulation leaves out

The angle sensor has no noise, so D looks better here than on a real arm. The motor gives exactly the torque that the program asks for, at once. The arm has no
end stops: with wild values it turns around its joint several times. (The small display in the 3D view ends at -100° and 60°. The panel shows everything.) A real arm would hit
something or somebody.

**Do not use this program for a real arm.** It sends each torque to the motor without a check, and `MAX_TORQUE` protects nobody. On a real arm, tuning is work for
a trained person, with the limits and the manual of the maker and with nobody within reach. An emergency stop is an additional measure and replaces no other protection.
Before anybody touches a real arm: arm down on a support, power disconnected, checked. An emergency stop is not enough.

## Going further

Before each task put the original lines of `pid.py` back, and press **Back to the values in the program**.

- **A target that moves.** In `pid.py` the function `target(t)` gets the time `t` in seconds since the start and gives back the angle where the arm should be, in radians.
  Replace its last line by `return radians(TARGET + 30 * sin(2 * t))`: 30° up and 30° down, one swing in 3.1 seconds. (The lecture had 40° and one swing
  per second, so the numbers are different.) Look only at the last column, the average error, because now the arm is supposed to swing. Take `KD = 3`. The average error from second 2 on is 10.8°, and 6.0° with
  `GRAVITY = True`. One reason is D: it brakes every motion, also the wanted one. Let it brake the difference between real and wanted speed:
  `d = KD * ((target(arm.time) - target(arm.time - dt)) / dt - speed)`. With `GRAVITY = True` we then measured 0.6°.
- **Windup.** Replace `if abs(wish) < MAX_TORQUE:` by `if True:` and run `KD = 3`, `KI = 120`. Now I goes on adding while the motor is at its limit.
  The arm goes 44° above the line and not 26°.
- **The weak side of this rule.** With the original line, run `KP = 0`, `KI = 300`. The arm turns around its joint again and again. When I alone asks for more than 12 Nm,
  the rule stops it in both directions, also when it should become smaller. Can you write a rule that allows adding when it brings the torque back below the limit?

---
World and program written for this course. You may change and reuse them freely.
