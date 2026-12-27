# C3, part 1: Find the charging station

Introduction to Robotics, exercise for lecture C3, part 1. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other package is needed.
2. **First a guess, on paper.** A robot looks for a marker and should stop **30 cm** in front of it. It calculates the distance from
   the pixels with the focal length `F = 200` pixels. That is only a guess. The camera has a picture of 320 × 240 pixels and an opening
   angle of 60°. Calculate the right F: half of the picture is 160 pixels wide and belongs to half of the angle.
   Does the robot with `F = 200` stop too early or too late? By how many centimetres? Write it down now, because this run starts by itself.
3. In Webots: File > Open World, then choose `worlds/find_the_dock.wbt`. Nothing is downloaded. If the simulation is paused, press play.
   A small robot looks for **marker 7** on the green charging station and drives to it. It should stop in the middle of the marker and
   look straight at it. Next to the station stands a shelf with marker 3.
4. At the top of the window you see the picture of the robot's camera, the outline that the program found, and the way of the
   robot from above. At the end the console says how well it parked.
5. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the room from above with the way of the robot (orange) and the place where the robot calculates the marker (violet).
  The small green circle is the place where the robot should stand at the end.
  Below it stand the distance that the robot calculates and the real one.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/dock/dock.py`. The six values at the top are the same as in the panel. You can also change them
there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.
The marker detector is in `tools.py`: 70 lines of plain Python that you can read.

## What counts as docked

28 to 32 cm from the camera to the marker, less than 3 cm beside the middle line, turned by less than 5°, and marker 7.

A robot that parks well at the other marker ends "at the shelf". If the marker leaves the picture, the robot stops, waits for 13 seconds,
then turns on the spot and searches. After 40 seconds the program ends.

## Six experiments

Write down what you expect before each run, for number 1 before you open the world.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Does the robot stop too early or too late? By how many centimetres? |
| 2 | `F = 277.1` | Distance, place beside the middle, direction: which of the three will be good enough for docking? |
| 3 | `F = 277.1`, `USE_ANGLE = True` | The robot comes from the right side and looks at the marker. Which edge looks longer? |
| 4 | As 3, and `TAG = 0.24` | You measured the white paper and not the black square. Where does the robot want to stop now? |
| 5 | As 3, and `DOCK = 3` | How well will it park in front of the shelf? |
| 6 | As 3, and `LIGHT = 0.4` | The marker is black and white. Does the robot find it in a dim room? |

## What we measured

Webots R2027a. Small differences on your computer are normal. Nothing in this exercise is random.

| Experiment | End | Distance | Beside the middle | Turned | Time |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered, F = 200 | not docked | 43 cm | 15 cm | 16° | 12 s |
| 2. F = 277.1 | not docked | 31 cm | 12 cm | 16° | 11 s |
| 3. With the two edges | **docked** | 31 cm | 2 cm | 2° | 11 s |
| 4. The wrong size, 0.24 m | lost the marker | 24 cm | 2 cm | 4° | 40 s |
| 5. The wrong marker | at the shelf | 31 cm | 2 cm | 3° | 11 s |
| 6. Less light | marker never found | | | | 40 s |

- **The right F** is 160 / tan 30° = 277.1 pixels.
- **Experiment 1.** The robot stops when it calculates 30.5 cm. The real distance is then about 277 / 200 × 30.5 = 42 cm.
- **Experiment 2.** The distance is right now. F tells the robot nothing about the direction of the marker, so it still comes from the side.
- **Experiment 3.** The right edge looks longer, so it is nearer, and the marker is turned away from the robot. From this the robot calculates
  the middle line of the marker, and steers to a point on this line, always 30 cm nearer to the marker than itself.
  Far away the angle jumps, because one pixel more or less changes it by many degrees. That is why the program uses it only below 1.5 m,
  and takes the middle one of the last nine angles. At 1.5 m the marker is 30 pixels high. The lecture asks for 45 pixels if you need the
  angle, but then only 1 m would be left, and this is too short to reach the middle line.
- **Experiment 4.** Every distance is calculated 1.5 times too large, so the robot wants to go to 20 cm. But its camera has to see
  the black square. From about 28 cm on, the upper edge is outside of the picture. The program still reads the number, but the black square
  is cut off and its height comes out too small: at 25 cm the robot calculates 40 cm, 1.6 times too much. At 24 cm the program can no
  longer read the marker. It waits, and then it turns to search. The table shows the place before the search.
- **Experiment 5.** The robot parks well at the wrong place. It does what `DOCK` says, and it cannot notice the mistake.
  Only the report at the end knows which marker belongs to the station.
- **Experiment 6.** You can still see the marker, the program cannot. It uses **one** limit between black and white for the whole picture.
  The bright sky above the wall pulls this limit up to 175 in the first picture, on a scale from 0 (black) to 255 (white). The white paper in the
  dim light has a brightness of 174, so it counts as black.

We also started the program of experiment 3 from 13 other places, up to 1.1 m beside the middle line. It docked from 12 of them.
From the one farthest to the right it ended 4 cm beside the middle.

**What to take away.** Two numbers turn pixels into metres: the focal length and the size of the marker.
If one of them is wrong, the robot stops in the wrong place, and a real robot gets no message about it.

## What the simulation leaves out

- The simulated camera has no noise, no blur and no lens distortion. A real one needs a calibration (lecture A3).
- The robot does not count its wheels. It drives only by what it sees.
- The numbers in the table come from the simulator, which knows the true place. A real station would notice a good parking by its electric contacts.
- Nobody walks through the room, and the robot looks for nothing but the marker. This robot even turns and drives on by itself when it finds
  the marker again. A camera program like this one protects nobody. Where people are, a real robot needs a device that is
  made and checked for safety, for example a safety laser scanner that switches the drive off by itself (lecture E3). An emergency stop
  is an additional measure and does not replace it.

## Going further

- Repair experiment 6 in `find_tags()` in `tools.py`: use only the lower part of the picture to calculate the limit,
  `count = [grey[320 * 70:].count(v) for v in range(256)]`. With this line our robot docked with `LIGHT = 0.4` and also with 0.0, where the
  sky still gives a little light. Better detectors calculate a new limit for every small region.
- From how far away can the robot still read the marker? Put the robot farther back in the world: in the scene tree open `ROBOT` and make
  the first number of `translation` smaller, for example -0.5. The panel shows how many pixels high the marker is. Compare with the rule
  "at least 30 pixels" from the lecture.
- Print a real ArUco marker (dictionary 4x4_50, number 7) and find it with the webcam of your laptop and the OpenCV program from C3.G6.
  Measure the black edge with a ruler.

---
World and program written for this course. You may change and reuse them freely.
The two markers belong to the public ArUco dictionary 4x4_50.
