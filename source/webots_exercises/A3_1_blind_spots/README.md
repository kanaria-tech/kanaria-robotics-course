# A3, part 1: What does each sensor miss?

Introduction to Robotics, exercise for lecture A3, part 1. Not collected, not graded.

A cart drives past seven objects and looks at each of them with a **laser**, an **ultrasonic sensor** and a **camera**.
The objects: a wooden box, a glass pane, a white box in front of the white wall, a smooth board that is turned away,
a pole 12 mm thick, a table, and a poster: a flat brown picture of a box on the wall.

## Before you open the world

The first run may begin by itself, so guess first. Fill in this table with a pencil. Yes or no: does the sensor notice that something stands in front of the wall?

| Object | Laser | Ultrasonic | Camera |
| --- | --- | --- | --- |
| Wooden box | | | |
| Glass pane | | | |
| White box | | | |
| Board, turned by 40° | | | |
| Thin pole | | | |
| Table | | | |
| Poster on the wall | | | |

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as for exercise A1.
2. In Webots: File > Open World, then choose `worlds/blind_spots.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The drive takes 12 seconds. At the end the console prints a table.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The cart does not stop. A **rule** in the program answers one question all the time: is something standing in front of the wall?
An object counts as found if the rule says "stop" while the cart is within 12 cm of its middle. For the poster the right answer is "go on".
Nothing is counted between the objects.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose a rule, move the sliders, and press **Run with these values**.
- **This run:** the route from above. The orange line is what the laser reports, the teal line what the ultrasonic sensor reports. A line that stays at the wall
  has missed the object. Behind the wall two bars show where the camera sees something and where the rule says "stop". Each piece of a bar begins at the place of a measurement
  and ends at the place of the next one. So at a high speed a single report is a short dash. Look where it is: only the 12 cm to the left and right of the middle of an object count.
  The map cannot show gaps of one or two measurements between two reports. The drawing in the 3D view of Webots has every measurement.
  The map is a sketch: thin things are drawn thicker, and the lines show what is reported at each place of the cart, not the exact shape of the objects.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/survey/survey.py`. The values at the top are the same as in the panel. You can also change them there:
save the file and reload the world (File > Reload World). The panel replaces them only until you close Webots, and it never changes your file.

| Value | As delivered | What it is |
| --- | --- | --- |
| `RULE` | `"laser"` | Which rule of the function `obstacle` decides |
| `NEAR` | 1.2 m | Something that is closer than this is an obstacle. The wall is 1.42 m away |
| `SPEED` | 0.5 m/s | Speed of the cart |
| `BOARD_ANGLE` | 40° | How far the blue board is turned away |
| `DARK` | `False` | `True`: the lamp is off |

## Six experiments

If a value is not named in a line, it is as delivered. The buttons of the panel do this for you, also if you have changed the values in the file.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | `RULE = "laser"`, then `"ultrasonic"`, then `"camera"` | Which sensor gets the most objects right? |
| 2 | `RULE = "laser or ultrasonic"`, then `"laser and ultrasonic"`, then `"laser or ultrasonic or camera"` | Which rule gets all seven right? |
| 3 | `RULE = "ultrasonic"` and `BOARD_ANGLE = 30`, then `35` | Does the ultrasonic sensor see the board again? |
| 4 | `SPEED = 2.0`, then `3.0` | Does the laser still see the thin pole? |
| 5 | `DARK = True` with `RULE = "camera"`, then `"laser"`, then `"ultrasonic"` | For which sensors does the dark matter? |
| 6 | Your own rule | Stop only if at least two of the three sensors report something in the same moment. Which objects are missed now? |

**Your own rule (6).** The function `obstacle(laser, ultrasonic, camera)` gets two distances in metres, and for the camera `True` or `False`. It gives back `True` for "stop"
and `False` for "go on". Write your rule in the line `"my own rule"`, in the place of `False`. A hint: Python counts `True` as 1 and `False` as 0, so you can add them. One possible
answer is at the end of this page. Save the file, press **Back to the values in the program**, choose **my own rule**, and press **Run with these values**.

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Right | Wrong at |
| --- | --- | --- |
| 1. Laser | 5 of 7 | glass pane, table |
| 1. Ultrasonic | 6 of 7 | turned board |
| 1. Camera | 4 of 7 | glass pane, white box, poster |
| 2. Laser or ultrasonic | **7 of 7** | none |
| 2. Laser and ultrasonic | 4 of 7 | glass pane, turned board, table |
| 2. Laser or ultrasonic or camera | 6 of 7 | poster |
| 3. Ultrasonic, board at 30° | 7 of 7 | none |
| 3. Ultrasonic, board at 35° | 6 of 7 | turned board |
| 4. Laser at 2 m/s | 4 of 7 | glass pane, thin pole, table |
| 4. Laser at 3 m/s | 5 of 7 | glass pane, table |
| 5. Camera in the dark | 1 of 7 | all but the poster |
| 5. Laser in the dark | 5 of 7 | glass pane, table |
| 5. Ultrasonic in the dark | 6 of 7 | turned board |
| 6. At least two of three | 6 of 7 | glass pane |

- **Experiment 1.** The beam of the laser passes below the table top. It hits the legs of the table, but they stand 20 cm beside the middle and do not count. On the map these are the two short bars at the ends of the table.
- **Experiment 2.** The two sensors fail at different objects, so "or" helps. With "and" every weakness of one sensor counts. The camera as a third "or" brings
  a false alarm at the poster. The camera program compares 105 points in the middle of its picture with the brightness of the empty wall. It reports something when at least 8 of them are
  brighter or darker by more than 20 of 255 steps. The brown poster is darker. The program cannot know that it is flat.
- **Experiment 3.** With the slider we found the limit: at 33° the board is seen, at 34° the echo goes somewhere else. (From 65° on it is seen again. Then the sound hits
  the narrow edge of the board.)
- **Experiment 4.** The laser measures every 16 ms. At 2 m/s the cart moves 32 mm between two measurements, and the pole is only 12 mm thick. So it depends on
  where exactly the pole stands. We moved it ten times by 3 mm: at 2 m/s the laser hit it in 4 of 10 runs. At 3 m/s it hits the pole here, although there are 48 mm between
  two measurements. This is luck: at most other places it would miss it. A sensor that finds something only sometimes is dangerous, because one good test proves nothing. Lecture A3, part 2, is about this.
- **Experiment 5.** Laser and ultrasonic sensor bring their own light and sound, and they give the same results as with the lamp. The camera is right only at the poster: it sees nothing, so it is not fooled either.
- **Experiment 6.** There is no false alarm at the poster any more. But only one sensor sees the glass, so the glass is missed. Fewer false alarms often mean more misses.

**What to take away.** No sensor is the best everywhere. Two sensors are worth more than one only if they fail in *different* situations.
And a third sensor can make the result worse, if each of its alarms counts.

## What the simulation leaves out

- A real laser often passes through clear glass, above all when it does not hit it straight. The simulated one never does this. So the glass pane has a narrow slot
  at the height of the beam, and here the laser misses it every time.
- The simulated ultrasonic sensor loses the echo when the surface is turned by more than about 22° from the direction of a sound ray. Real sensors behave
  similarly on smooth surfaces. On rough ones they are more tolerant. Both sensors measure every 16 ms here. The HC-SR04 from the lecture
  should wait 60 ms, until the old echoes are gone.
- The camera program is as simple as possible: it compares the brightness of the picture with the empty wall. A better program could
  recognise objects, and a good picture can fool such a program, too.
- "Stop" is only a word here. The cart drives on in every case, and nobody is in danger. No rule of this exercise is a protection for people. For that a robot needs a sensor and a controller that are made and checked for safety,
  and a calculation of the braking distance (lecture E3).

## Going further

- Move `NEAR` towards the wall: 1.35 m, then 1.45 m, with `RULE = "laser or ultrasonic"`. What happens at the poster? The wall is 1.42 m away, the measurements have some noise,
  and one single value below `NEAR` is enough for an alarm.
- How many objects does a rule get right that always says "stop"? Write `True` as your own rule. What does this tell you about "6 of 7"?
- Find a rule that says "go on" at the poster **and** still sees the glass, although the camera takes part.

**One possible answer for experiment 6:**

```python
        "my own rule": (laser < NEAR) + (ultrasonic < NEAR) + camera >= 2,
```

---
World and program written for this course. You may change and reuse them freely.
