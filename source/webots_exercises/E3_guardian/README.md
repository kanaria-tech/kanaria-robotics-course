# E3: The guardian

Introduction to Robotics, exercise for lecture E3. Not collected, not graded.

A cart brings boxes from A to B and back, 12 trips. A small neural network drives it. The network has learned from a simulated human
driver. On the training data its typical error is only 0.03 m/s (the root of the average squared error).

Test dummies step out of three doors. The network has learned a wrong habit from its training. Experiment 1 shows it.

You may not change the network. You choose the rule and the numbers of the **guardian**, a short function that has the last word
before the motors. You test it, and you explain what you see.

**This guardian is an exercise and no real protection.** It is a short program in a simulation, and it shares its only sensor with the network.
A program alone protects nobody. On a real machine this is the job of a separate, tested safety function, and nobody is within reach during a test.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

In this run there is **no guardian**. The network drives 12 trips, with at most 1.5 m/s. In each trip one dummy steps out of one of the three doors, in
front of the cart. The network has learned from a driver who brakes for people, and its typical error is only 0.03 m/s.

1. In how many of the 12 trips does the cart hit the dummy?
2. At which doors does this happen?
3. How fast is the cart when it hits a dummy?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other packages.
2. In Webots: File > Open World, then choose `worlds/guardian.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The board at the top shows the last 50 seconds: violet is the speed that the driver
   wants, orange the speed of the cart, light teal the free way in front of it. The doors have one, two and three dots.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The cart drives at most 1.5 m/s. It brakes with 1 m/s², because it carries a tall box. Its sensor data arrive 0.2 s late, and
the steps of the program add up to 0.04 s. We calculate with a reaction time of 0.25 s.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the values and press **Run with these values**.
- **This run:** the speed of the cart along the lane, and what the driver wanted.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time. Use it here: 12 trips last more than two minutes.

The program is `controllers/guardian/guardian.py`. The values at the top are the same as in the panel, and the function `allow()`
is the guardian. It is complete, so you can start at once. You can also change the values there: save the file and reload the world.
The panel replaces them only until you close Webots, and it never changes your file.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing. There is no guardian | How many contacts are there in 12 trips, and where? (Your guess from the beginning) |
| 2 | `RULE = "field"`, `FIELD` = 1.0, then 1.5, then 3.0 | How long must a fixed stop field be? |
| 3 | `RULE = "braking"`, `REACTION` = 0.0, then 0.25 | What does a forgotten reaction time do? |
| 4 | `DRIVER = "random"`, then `"full speed"`, each without a guardian and with the rule of 3 | Does the guardian need a good driver? |
| 5 | `TROUBLE = "frozen sensor"`, `MAX_AGE` = None, then 0.4 | What if the sensor sends old values? |
| 6 | `TROUBLE = "wet floor"`, `BRAKES` = 1.0, then 0.5 | What if the brakes are weaker? |
| 7 | `TROUBLE = "blind doors"`, `DOOR_SPEED` = 1.0, 0.8, 0.6. Then 0.6 without trouble | Which speed is slow enough if the person is hidden? What do the slow doors cost? |

Experiments 5 to 7 use `RULE = "braking"` with `REACTION = 0.25`. The buttons of the panel set all nine values. If you change the
program instead, put the other values back between two experiments.

`REACTION`, `BRAKES` and `MARGIN` are numbers in the calculation of the guardian. They do not change the cart. With `MAX_AGE` the
guardian orders zero speed as soon as the measurement is older than this. The cart then begins to brake; it does not stand at once.

`DOOR_SPEED` limits the speed that the guardian allows near a door: from 1.5 m before the middle of the door until the front of the cart
is 0.2 m behind it. The cart needs a way to slow down. From 1.1 m/s to 0.6 m/s this is about 0.4 m, so it is really slow only from
about 1.1 m before the door on.

Before experiment 2, calculate: how far does the cart drive from 1.5 m/s until it stands, if it reacts after 0.25 s and brakes with 1 m/s²?

Before experiment 3, look at the function `allow()`. The line with the square root answers one question: how fast may the cart be,
so that reaction and braking still fit into the free way?

## What we measured

Webots R2027a. The plan of the dummies is always the same: which door, which side, and how close the cart is when they start. So
you should get the same numbers.

- **Smallest distance:** between the cart and the dummy that steps out in this trip, from the moment in which it starts. The dummies
  that wait at the other doors do not count. The cart passes them at 1.02 m.
- **Guardian active:** the share of the program steps in which the guardian lowers the speed command for the motors by more than
  0.02 m/s. The speed of the cart follows the command more slowly.
- After a contact the program orders zero speed for 4 s. Braking is part of these 4 s: from 1.5 m/s the cart stands for about 2.5 s.

| Setting | Contacts | Fastest contact | Smallest distance | Time for 12 trips | Guardian active |
| --- | --- | --- | --- | --- | --- |
| 1. No guardian | 4, all at door 3 | 1.5 m/s | | 135 s | |
| 2. Stop field 1.0 m | 4 | 0.9 m/s | | 142 s | 10% |
| 2. Stop field 1.5 m | 0 | | 16 cm | 134 s | 20% |
| 2. Stop field 3.0 m | 0 | | 103 cm | 141 s | 26% |
| 3. Braking rule, reaction time forgotten | 4 | 0.6 m/s | | 139 s | 3% |
| 3. Braking rule with 0.25 s | 0 | | 12 cm | 128 s | 8% |
| 4. Random driver, no guardian | 6 | 1.2 m/s | | 180 s | |
| 4. Random driver, braking rule | 0 | | 12 cm | 165 s | 6% |
| 4. Full speed, no guardian | 12 | 1.5 m/s | | 149 s | |
| 4. Full speed, braking rule | 0 | | 12 cm | 126 s | 21% |
| 5. Frozen sensor, age not checked | 4 | 1.5 m/s | | 136 s | 5% |
| 5. Frozen sensor, braking when older than 0.4 s | 0 | | 12 cm | 130 s | 13% |
| 6. Wet floor, `BRAKES = 1.0` | 4 | 0.9 m/s | | 150 s | 5% |
| 6. Wet floor, `BRAKES = 0.5` | 0 | | 20 cm | 136 s | 8% |
| 7. Blind doors, 1.0 m/s | 12 | 1.0 m/s | | 174 s | 33% |
| 7. Blind doors, 0.8 m/s | 8 | 0.8 m/s | | 183 s | 43% |
| 7. Blind doors, 0.6 m/s | 0 | | 10 cm | 191 s | 54% |
| 7. 0.6 m/s, doors not blind | 0 | | 12 cm | 170 s | 56% |

**Is this luck?** We repeated all settings with ten other sets of random numbers, without Webots. The guardian with the right
numbers had no contact in experiments 2 to 6. In experiment 7 the result at 0.8 m/s was between 4 and 11 contacts. At 0.6 m/s
there was one slow contact (0.1 m/s) in two of the ten sets. So 0 contacts in 12 trips is not a proof.

**What do the slow doors cost?** The braking rule alone needs 128 s (experiment 3). With 0.6 m/s at ordinary doors it is 170 s: 42 s more
for the slow doors. With hidden people it is 191 s: another 21 s, because the cart sees them late.

**What to take away**

- Experiment 1: at doors 1 and 2 the network brakes. At door 3 it does not. During the training a shiny cabinet stood next to door 3
  and gave false echoes. The driver ignored them and drove on. The cabinet is gone now, and the network still ignores short
  distances at door 3.
- A stop field must cover the way to stop: 1.5 × 0.25 + 1.5² / 2 = 1.5 m. A real one gets a reserve on top. With 1.0 m the contacts
  only become slower.
- One forgotten number (0.25 s) turns a good rule into a dangerous one. The program looks right. Only the comparison with the
  measured delay shows the mistake.
- The reserve in the calculation is 15 cm, and 12 cm are left. Our explanation: the measurement is a little old and a little wrong, and the motors
  need time to follow. So measure the distance that is really left.
- The guardian does not need a good driver. It limits the harm, but it does not make the trip useful.
- The guardian uses the measured distance and the braking value that you give it. It must notice old data, and somebody must tell it
  that the floor is wet.
- If the guardian cannot see the danger in time, slow driving helps in this hall. It costs time. In a real building a mirror, a
  barrier or another way for the cart can help more.

## What the simulation leaves out

- The cart moves on a rail. On the wet floor it speeds up more slowly, too. The dummies are simple shapes that do not step aside and do not walk towards the cart. A contact is
  found by comparing positions. The numbers are not limits for a real machine.
- Guardian and network share one sensor and one program. A real guardian needs its own sensor and its own computer. Experiment 5
  shows what happens when the shared sensor fails. So 0 contacts here never mean that people are safe near a real cart with this program.
- A real protective field uses a checked laser scanner and a checked controller, no Python program. The question is the same.
- We chose the shiny cabinet so that the network must learn something wrong. The network itself was really trained, on 33,000
  examples. It has 113 numbers, in `network.json`. In the training the free way was measured from the middle of the cart. Here it is
  measured from the front, so the network brakes a little earlier than its teacher.

## Going further

- Let `allow()` assume that every obstacle walks **towards** the cart with 1.6 m/s (the dummies do not change). The formula is in
  topic E3.G1 of the lecture. Why does the cart never reach full speed any more? (The sensor sees at most 4 m.)
- Write a second guardian that does not trust the sensor. If the cart drives and something is closer than 3.5 m, the free way must
  shrink. Compare values that are half a second apart, because the sensor is noisy. How many false alarms do you count without a fault?
- Give the driver a rule of its own: slow down near door 3. Is the guardian still necessary? Discuss with a neighbour.
- Suppose a new network, trained without the cabinet, has no contact in 12 trips. Is this a proof? What would you test next?

---
World and program written for this course. You may change and reuse them freely.
