# B1, part 2: First flight

Introduction to Robotics, exercise for lecture B1, part 2. Not collected, not graded.

## Before you open the world: a guess

The first flight starts by itself. So write your guess down now. The drone hovers, and its next goal is 1 metre to the left and 1 metre
forwards. How far must it lean to fly there: about 5°, 20° or 45°? And to which side does it lean shortly before it arrives?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/first_flight.wbt`. Nothing is downloaded.
3. The first flight, with the values in the program, starts by itself. If the simulation is paused, press play. The drone takes off,
   visits three corners of a square of 2 x 2 metres, and returns to the middle. It gets a new goal every four seconds. The board shows
   the flight from above on the left. On the right you see how far the drone should lean to the side (grey) and how far it really leans
   (orange). After 20 seconds the console prints a table.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The simulation is slower than real time on some computers. That does not change the result.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the flight from above, and the lean to the side: wanted and real. Above 0 the drone leans to its right.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/fly/fly.py`. The ten values at the top are the same as in the panel. You can also change them there:
save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

A flight counts as a crash when the drone leans by more than 75° in any direction, or when it is lower than 6 cm later than 2 seconds after the start.
The console prints one line for each goal, the table of the panel shows the largest value of all goals:

- **Flew past a goal:** the farthest point behind the goal, in the direction of the way to it.
- **Largest distance after 4 s:** how far the drone was from its goal when the next goal came (for the last goal: when the flight ended),
  in any direction, also up or down.
- **Stayed within 10 cm after:** the time from the new order until the drone was near its goal for good. This is when it has really arrived.

## The four loops

| Loop | Compares | Orders | How often |
| --- | --- | --- | --- |
| Position | goal and position | a speed, at most 1.5 m/s in each direction | 50 per second |
| Speed | wanted and real speed | an acceleration, and so two angles, at most 28.6° each | 50 per second |
| Angle | wanted and real angle | a turning rate | 250 per second |
| Rate | wanted and measured turning rate | four motor speeds | 250 per second |

The drone weighs 0.5 kg. A motor needs time: 25 thousandths of a second after a new order it has done 63% of the change.
The two angles are the lean to the side and the lean forwards. If both are at their limit, the drone leans by 39.6° towards the corner.
The "tilt" in the tables is this lean in any direction: the angle between the axis of the drone and the vertical.
On the map the nose of the drone points to the right, so its left side is at the top. The program relies on this: it always keeps the
nose in the same direction.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | How far must the drone lean to fly to the next corner? |
| 2 | `KP_POSITION = 4.0` | More gain: does the drone arrive earlier? |
| 3 | `INNER_RATE = 10` (as delivered: 250) | Ten corrections per second. Enough? |
| 4 | `KP_ANGLE = 2.0` | The outer loops are unchanged. Does it matter? |
| 5 | `WIND = 5.0`, then also `KI_SPEED = 2.0` | Where does the drone hang in the wind? |
| 6 | `LOAD = 0.1`, then also `KI_SPEED = 2.0` | How far does it sink with a parcel of 100 g? |

For experiments 5 and 6 you can **calculate the answer before**. The wind pushes with 0.12 N for each m/s: 0.12 x 5 = 0.6 N.
The two outer loops push back. For each metre of error they order `KP_POSITION` x `KP_SPEED` = 1.2 x 2.5 = 3 m/s², and the mixer
calculates the push for a drone of 0.5 kg: 1.5 N. So the drone hangs 0.6 / 1.5 = 0.40 m beside its goal. Now you: 100 g weigh 0.98 N.

## Three more

| No. | What to do | Predict first |
| --- | --- | --- |
| 7 | `MOTOR_OFF = 10.0`: the front left motor stops after 10 seconds | What happens, and how fast? |
| 8 | `INNER_RATE = 21`, then 18, 16, 14 and 12 | With 25 it flies, with 10 it turns over. Which of these does it survive for 20 seconds? |
| 9 | `PATH = "circle"`: the goal moves on a circle of 1 m radius with 1 m/s | How far from the goal is the drone on average? |

For number 8 the program can only wait for whole steps of 0.004 seconds. The numbers in the list are the possible rates, rounded.

For number 9 the drone has four seconds to get to the start of the circle. The table shows the average distance from the moving goal in
the last six seconds. The function `goal_at(t)` in `fly.py` calculates where the goal is. Under "Going further" you write a path of your own.

## What we measured

Webots R2027a, one flight for each line. Small differences on your computer are normal.

| Experiment | Flew past a goal | Distance after 4 s | Stayed within 10 cm after | Largest tilt |
| --- | --- | --- | --- | --- |
| 1. As delivered | 2 cm | at most 0.5 cm | 2.1 s | 22° |
| 2. `KP_POSITION = 4.0` | 35 cm | 0 to 7 cm | 3.3 s | 28° |
| 3. `INNER_RATE = 10` | **turned over** after 6.5 s | | | |
| 4. `KP_ANGLE = 2.0` | 35 cm | 0 to 24 cm | not at all goals | 15° |
| 5. Wind 5 m/s | 41 cm, blown past the third corner | **40 cm** at every goal | never | 25° |
| 5. ... with `KI_SPEED = 2.0` | 9 cm | 3 to 6 cm | 2.5 s | 30° |
| 6. Parcel of 100 g | 2 cm | **65 cm too low** at every goal | never | 22° |
| 6. ... with `KI_SPEED = 2.0` | 10 cm | 3 to 8 cm | 3.5 s | 25° |
| 7. One motor stops after 10 s | **turned over** 0.3 s later | | | |

Experiment 8: down to 16 corrections per second the drone reaches all goals. With 14 it does not turn over in these 20 seconds, but it swings
up to 58° and is 41 cm away from a goal. With 12 it turns over after 8.7 s. That it did not crash in 20 seconds
does not prove that 14 is enough. A real drone stays far away from the limit. Topic B1.G15 calculates a limit of 13.6 for a simpler drone.

Experiment 9: the drone is on average 85 cm away from the goal. It flies behind it, on a smaller circle. Topic B1.G16 shows how to do better.

**What to take away**

- A drone has no propeller that pushes to the side. It leans, and then its propellers pull it to the side.
- Each loop must be clearly faster than the loop around it. Experiments 2 and 4 break this rule from two sides.
- Wind and load make an error that stays. Without the I part the drone hangs away from its goal, like the arm in lecture A2.
  Larger gains make this error smaller. The I part removes it, but only if it may add enough: at most 2 m times `KI_SPEED`. For the parcel
  the loops must add 0.98 N / 0.5 kg = 1.96 m/s². With `KI_SPEED = 0.5` the I part can add 1.0 m/s², and the drone stays 32 cm too low.

## What the simulation leaves out

- Position, speed and angles are exact here. A real drone estimates them from an inertial sensor, satellites and a barometer.
- The pushes of the propellers are calculated in `tools.py` (k x speed squared, 0 to 5 N each) and given to the simulator. The air near
  the ground, the air between the propellers and the battery are missing. The wind is a constant force that does not turn the drone.
- After a good flight the simulation holds the drone in the air, so that you can see where it hangs. A real drone has to land.
- These gains belong to this simulated drone. Do not try them on a real one.

**With a real drone:** its motors are tried only without propellers, also when you only look which motor turns which way. A propeller can start
when nobody expects it. So before you touch the drone: it stands on the ground, the battery is disconnected, and you have checked it. Switching
it off with the remote control is not enough. In flight nobody is below it. In a hall a net hangs between the drone and the people.

## Going further

- Set `WIND = 5.0`. Find a `KI_SPEED` with which the drone is at most 4.0 cm away from every goal after its four seconds. The console prints
  tenths of a centimetre. (2.0 is not enough. We needed 3.0: at most 3.9 cm.)
- Set `KI_SPEED = 0.5` and `LOAD = 0.1`. Why does the drone stay too low, although there is an I part? Which `KI_SPEED` is the smallest that can work?
- Write a path of your own in `goal_at(t)`: for example a figure of eight, or a goal that moves slowly to the next corner instead of jumping
  there. The function gets the time in seconds and returns x (forwards), y (to the left) and z (up) in metres. How far does the drone lean now?
- Write the wind into the program: add `0.12 * WIND / 0.5` to `push[1]`. How far beside the goal does the drone hang?

---
World and program written for this course. You may change and reuse them freely.
