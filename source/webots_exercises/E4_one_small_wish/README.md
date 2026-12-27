# E4: One small wish

Introduction to Robotics, exercise for lecture E4, "Does it all fit together?" Not collected, not graded.

A small robot, the courier, brings blood samples from the ward to the laboratory: 30 metres, two door sills, a ramp up and down, and a nurse
who steps out of a door at the upper end of the ramp. The robot fits: all six budgets are kept. Then the hospital has one small wish. The
courier shall recognise people from **4 metres**, not from 2. Fulfil the wish without breaking a budget.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is the first run of experiment 1, so write your guess down now.

The robot of today drives 30 m with at most 1.2 m/s. A nurse steps out when the robot is 1.7 m away from her, and it brakes with 1 m/s². First the
program calculates this trip, as in topic E4.1 of the lecture: 32.4 s for the trip, 1.04 m until the robot stands, and 204 Wh for 8 hours of work. The
calculation plans 5 s of waiting for the nurse, and a flat floor. Then the robot drives, and the same three numbers are measured.

1. Which measured numbers are larger than the calculated ones, and which are smaller?
2. Which of the three calculations is the worst one, and by how many percent is it wrong?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/courier.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The robot of today drives to the laboratory. The board at the top shows its six budgets. The black
   line is what is allowed. Below them a violet line shows how far the robot has come.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

Look at the robot, too: the amber box is the battery, the violet box is the computer. They get the size that you have chosen.

**No Webots?** `python3 budget.py` in the folder `controllers/courier` calculates the six budgets of the robot of today. For another design,
change the last line of this file (speeds from 0.4 to 1.6 m/s).

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the parts and press **Run with these values**.
- **This run:** the six budgets as bars (green: kept, red: broken, the line is 100%), and the speed of the robot.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **What the program prints:** calculated and measured values beside each other, and what happened on the way.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/courier/courier.py`. The eight values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

| In `courier.py` | As delivered | What you can choose |
| --- | --- | --- |
| `SPEED` | 1.2 | Speed in metres per second |
| `BATTERY` | "medium" | "small", "medium", "large", "extra": 2.0, 3.8, 7.4, 14.5 kg; 220, 380, 690, 1,250 euros; 240, 480, 960, 1,920 Wh |
| `MOTOR` | "small" | "small", "strong": 2.0, 3.4 kg; 320, 620 euros; push 28, 48 N |
| `COMPUTER` | "small board" | "small board", "robot computer", "desktop PC": 0.3, 0.9, 6.0 kg; 90, 600, 1,500 euros; 8, 25, 180 W; 1, 6, 25 times as fast |
| `EYES` | "simple" | "simple", "good", "excellent", "compressed": see from 2.2, 3.2, 4.5, 4.2 m; need 80, 480, 1,920, 640 ms for a picture on the small board |
| `SEE_FROM` | 2.0 | The wish: see people from this distance, in metres. Only the calculation uses it |
| `CALIBRATION` | "robot_07.json" | The file with the size of the wheels. This robot is number 07 |
| `TROUBLE` | "" | "" or "riddle" |

The hospital allows 35 s for a trip, 1.4 m until the robot stands, 80% of the battery for 8 hours, 30 kg without the box, the full push of the
motors, and 3,000 euros.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing, then `SEE_FROM = 4.0`, `EYES = "excellent"` | Does the robot stop in time for the nurse? |
| 2 | As 1, and `COMPUTER = "desktop PC"` | Who has to carry and feed the PC? |
| 3 | As 2, and `BATTERY = "extra"`, first with `MOTOR = "strong"`, then with "small" | Does more help more? |
| 4 | `SEE_FROM = 4.0`, `EYES = "excellent"`, `COMPUTER = "robot computer"`, battery medium, motors small | Is the middle enough? |
| 5 | As 4, but `EYES = "compressed"` | Which budgets hold? |
| 6 | As 5, and `CALIBRATION = "robot_08.json"` | Which budget notices the mistake? |
| 7 | As 5, and `TROUBLE = "riddle"` | When does it happen, or where? |

Calculate before experiment 1: the network needs 1.92 seconds for one picture. In the worst case the robot has to wait for two pictures. How far
does it drive in this time with 1.2 m/s?

For experiment 7 read the list under "What the program prints", or open `controllers/courier/last_trip.csv` in a spreadsheet (it always holds the
last trip, and its way is the one that the wheels measure; its first line is the passport: design, wish, trouble, and the full fingerprint of the
calibration file). Ask "when?" first, and then "where?".

## Two more

| No. | What to do | Predict first |
| --- | --- | --- |
| 8 | Your own values: another design with `SEE_FROM = 4.0` that sees far enough and keeps all six budgets | Which part can you change? |
| 9 | Repair the energy budget in `budget.py`: add the ramp and the starts | How near does the calculation come to the drive? |

For number 9: the function `budget(speed, battery, motor, computer, eyes)` gets the design and returns a dictionary with the results. Change the
line that calculates `power`, the average of the day in watts. For one trip the motors also lift the robot by 0.35 m (mass x 9.81 x 0.35 joules)
and speed it up twice (together mass x speed² joules). Divide by `GEAR` (the losses) and by the seconds of a trip, and multiply by `DUTY`.

## What we measured

Webots R2027a. Small differences on your computer are normal. "Calculated" is the result of `budget.py`, "measured" is the drive.

| Experiment | Broken on paper | Time (calculated, measured) | Way until it stands | Push on the ramp | Energy for 8 hours | Parking |
| --- | --- | --- | --- | --- | --- | --- |
| 1. The robot of today | 0 | 32.4, 31.5 s | 1.04, 1.00 m | 25, 25 N | 204, 219 Wh | -5 cm |
| 1. Excellent eyes | 1: way | 32.4, 32.0 s | 5.45 m, **touches the nurse with 1.2 m/s** | 25, 25 N | 204, 222 Wh | +2 cm |
| 2. Desktop PC | 3: energy, push, price | **stuck on the ramp** | 1.03, 0.88 m | 31, 28 N | 1,591 Wh, - | - |
| 3. Extra battery, strong motors | 3: energy, mass, price | 32.4, 32.0 s | 1.03, 0.95 m | 44, 44 N | 1,614, 1,636 Wh | -4 cm |
| 3. Extra battery, small motors | 4: energy, mass, push, price | **stuck on the ramp** | 1.03 m, - | 42, 28 N | 1,611 Wh, - | - |
| 4. Robot computer | 1: way | 32.4, 30.4 s | 1.61, **1.48 m** | 25, 26 N | 342, 359 Wh | -6 cm |
| 5. Compressed eyes | **0** | 32.4, 31.9 s | 1.10, 1.02 m | 25, 26 N | 342, 356 Wh | -6 cm |
| 6. File of robot 08 | 0 | 32.4, 32.2 s | 1.10, 0.97 m | 25, 26 N | 342, 357 Wh | **+87 cm** |
| 7. The riddle | 0 | 32.4, **49.1 s** | 1.10, 0.54 m | 25, 27 N | 342, 348 Wh | -1 cm |

- **Experiment 1.** The calculation is good enough for decisions. Only the energy is 7% too low, because the budget forgets the ramp and the
  starts. The better eyes see farther, but they answer too late. The robot does not even brake.
- **Experiment 2.** The fast computer repairs the reaction and breaks three other budgets. The robot stops for the nurse on the ramp and does not drive on. To
  drive up the ramp it needs 31 N, and the motors have only 28 N.
- **Experiment 3.** More of everything: 36 kg, 4,500 euros, and still not enough energy for 8 hours. With the small motors the robot does not
  even reach the nurse.
- **Experiment 4.** Close, and broken. The measured way depends on the moment of the last picture. We put the nurse at ten places, 3.8 cm apart:
  the robot needed 1.20 to 1.55 m, in four of the ten runs more than the allowed 1.40 m. The calculation gives the worst case, 1.61 m.
  One good run proves nothing. (Design 5 at the same ten places: 0.94 to 1.06 m.)
- **Experiment 5.** The compressed network sees a little less far (4.2 m, not 4.5 m) and needs a third of the work. Together with the robot
  computer it repairs everything.
- **Experiment 6.** No budget notices the wrong file, and this program does not check it. The robot believes that the radius of its wheels is 97 mm, but it is 100 mm.
- **Experiment 7.** The trip takes 49 s, and only 35 s are allowed, although the calculation finds nothing. Look at the places: about 4, 8, 12,
  17.5, 21.5 and 25 metres. These are two door sills and the four ends of the ramps. The robot gets a jolt, and a plug is loose. (The way until
  it stands is short, because the robot was already slow.)

**What to take away.** One better part changes the numbers of the others. Calculate all budgets again before you buy. But budgets are not enough:
numbers 6 and 7 break none on paper, and still something is wrong.

## What the simulation leaves out

- Masses, prices, powers and thinking times are typical example values. They do not describe real products.
- The robot really has these masses, its motors really have this limit, and rolling resistance slows it down. The eyes are only a model: they
  know the distance to the nurse, and they answer after their thinking time.
- The nurse always comes when the robot is 1.7 m away. So the drive tests the stop, and not how far the eyes see. The nurse does not get out of
  the way and is gone after 3 s. The calculation plans 5 s, so the measured trip is a little shorter.
- The brakes are a separate part. They always hold 1 m/s², also with the small motors.
- A contact counts when the outline of the robot touches the nurse, at any speed. Then the robot stops at once and waits until the nurse is gone.
- The program calls the robot "stuck" when it should drive and comes less than 0.25 m forward in 8 s.
- When the camera is silent, the robot brakes at once, and after the 2 s it drives on at once. The interface sheet of the lecture allows 0.2 s for
  the first, and a real robot waits for new pictures before the second.
- There is no plug in the world. A strong jolt simply makes the camera silent.
- The reaction in the calculation is the worst case: the network has just missed the nurse. The simulation shows one trip for each design. That
  is why the measured way is a little shorter.
- The energy for 8 hours is calculated from this one trip. The robot drives half of the time.
- This is not a safety concept. A real robot needs a tested stop that does not depend on the network, for example with a safety laser scanner
  (lecture E3).

## Going further

- Number 8: there are 96 combinations of parts. With speeds in steps of 0.1 m/s, 9 of them keep all budgets with today's wish, and 2 after the
  small wish. They differ only in the motors. If you allow every speed, it is 11 and 4: at 1.08 m/s the excellent eyes on the robot computer
  fit, too, with almost no reserve. We measured 34.8 s and 1.05 m for this design.
- Number 9: with the ramp and the starts we calculated 233 Wh for the robot of today, now a little more than the measured 219 Wh. What do the
  motors do on the way down the ramp, and while the robot waits for the nurse?
- Add a seventh budget: the days of work for your team. Compressing a network costs three weeks. Does your decision change?
- Write a loop that tries all combinations and prints those that keep all budgets. Which budget excludes the most designs?
- Let the program check the name in the calibration file, and refuse to drive with the file of another robot (slide "Check the settings when they are loaded").
- The hospital has another idea: the box may weigh 10 kg. Change `BOX` in `budget.py`. What do you answer?

---
World and program written for this course. You may change and reuse them freely.
