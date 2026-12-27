# C2, part 1: Your simulator against Webots

Introduction to Robotics, exercise for lecture C2, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself. Two balls fall from 1 metre. The floor of the orange ball takes no energy out of the bounce.
How high will the first jump of the orange ball be: lower than 1 m, 1 m, or higher? Write it down before you open the world.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/duel.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. Two balls fall from 1 metre. The **grey** one is moved by the physics engine of Webots,
   the **orange** one by the function `step()` in your program: ten lines, a complete simulator.
   The board draws both heights. If a ball jumps higher than the board, the scale changes. After 6 seconds the console prints a table.
   Compare it with your guess.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press the button.
- **Your own values:** change the values and press **Run with these values**.
- **This run:** the height of both balls over the time. "Height" always means the lowest point of a ball, so both start at 1 metre.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
  The table contains the numbers of your ball and the first jump of the grey one. How deep the grey ball sinks in, and its highest point
  in the last 2 seconds, are only in the table of the console.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/duel/duel.py`. The six values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The buttons of the experiments use the delivered values for everything that they do not name, also if you have changed the file. If you work without the panel, put the delivered values back into the file before you compare with our table.

| Name | Meaning |
| --- | --- |
| `METHOD` | which speed moves the ball? `"explicit"`: the old one, and the speed changes afterwards. `"semi"` (semi-implicit): first the speed changes, and the ball moves with the new speed |
| `DT` | the time step of your simulator in seconds |
| `K` | stiffness of the floor in N/m. The deeper the ball sinks in, the harder the floor pushes |
| `D` | damping of the contact in Ns/m. It takes energy out of the bounce. Much damping needs a smaller `DT` |
| `START_SPEED` | in m/s, for both balls. Upwards is positive, so a negative speed throws them down |
| `FLOOR` | thickness of the floor under your ball in metres |

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | The floor of your ball takes no energy out of the bounce (`D = 0`). How high will it jump? |
| 2 | `METHOD = "semi"`. Now the new speed moves the ball, nothing else changes | And now? |
| 3 | `"semi"`, `K = 20000`, then `K = 300000` | A harder floor is more realistic, isn't it? |
| 4 | `"semi"`, `K = 300000`, `DT = 0.0005` | How many more steps does your simulator need now? |
| 5 | `"semi"`, `K = 20000`, `D = 20`, then `D = 100`. Then find `D` so that your ball jumps as high as the ball of Webots | Is it nearer to 20 or to 100? |
| 6 | `"semi"`, `K = 300000`, `FLOOR = 0.02`, `START_SPEED = -40`, first with `DT = 0.004`, then with `0.0005` | Can a ball miss a floor? |

Each line starts from the values as delivered. In experiment 5 the middle between 20 and 100 is 60. If the ball jumps too low with it,
the next value is the middle between 20 and 60, and so on. A jump between 0.33 and 0.38 m is good enough.
Number 7 in the panel is the extra part "Build a robot in six steps", see below.

## What we measured

Webots R2027a, 6 seconds each. "First jump" is the height after the first contact, "deepest" belongs to the whole run.

| Setting | First jump | Deepest in the floor | Highest in the last 2 s |
| --- | --- | --- | --- |
| Webots, grey ball | 0.35 m | 11 mm | 0 |
| 1. explicit, K = 2000 | **1.81 m** | 280 mm | 5.77 m, and growing |
| 2. semi, K = 2000 | 1.00 m | 104 mm | 1.00 m |
| 3. semi, K = 20000 | 0.95 m | 33 mm | 1.07 m |
| 3. semi, K = 300000 | 3.87 m | 28 mm | 30.64 m |
| 4. semi, K = 300000, DT = 0.0005 | 0.98 m | 8 mm | 0.99 m |
| 5. semi, K = 20000, D = 20 | 0.66 m | 28 mm | 0 |
| 5. semi, K = 20000, D = 100 | 0.09 m | 18 mm | 0 |
| 5. semi, K = 20000, D = 48 | 0.36 m | 24 mm | 0 |
| 6. thrown with 40 m/s, DT = 0.004 | fell **through** the floor | | |
| 6. thrown with 40 m/s, DT = 0.0005 | 83.02 m (by hand: 82.5 m) | 73 mm | 83.02 m |
| 6. thrown with 40 m/s, ball of Webots | 29.29 m | 124 mm | 17.85 m |

**What to take away**

- A simulator is a loop: add up the forces, take a small step, repeat. Yours has ten lines, and in experiment 4 its first jump is right to 2%.
- In experiments 1 and 2 the only difference is the speed that moves the ball. With the old speed the jumps become higher and higher.
  With the new speed they stay between 1.000 and 1.003 m: the energy is not kept exactly, but it stays near its start.
  The order of the two lines alone changes nothing. What counts is the speed that stands in the line for the height.
- A hard contact needs a small time step. The rule for a ball that stays on its spring, without damping: the step must be much smaller than
  2 / sqrt(K / m). This is no guarantee: with K = 300000 and 0.002 s, below the limit, our fourth jump was 1.53 m high.
  For K = 300000 and 1 kg the limit is 0.0037 s. With 0.004 s the ball gets energy from the contacts.
  How much, that is chance: let it start 1 mm higher or lower, and the first jump is 2.87 m or 5.01 m in place of 3.87 m.
  With `DT = 0.0005` all three first jumps are between 0.98 and 1.02 m.
- Much damping needs still smaller steps. Try `"semi"`, `K = 5000`, `D = 52` and `DT = 0.02`: the ball never comes to rest, and the table says
  "trembles on the floor".
- The repair in experiment 4 costs 12,000 steps instead of 1,500.
- With 40 m/s and 0.004 s the ball moves 16 cm in one step. Your floor pushes only until the middle of the ball has passed its lower side:
  2 cm of floor and 10 cm of radius, together 12 cm. One step can miss it.
- Webots does not use a spring. It calculates in each step the force that prevents the balls from sinking in further.
  That is why 0.004 s is enough for it. But it can miss a floor, too: with `START_SPEED = -60` also the grey ball falls through its floor of 10 cm.

## What the simulation leaves out

- **A good result in a simulator is no proof for a real robot.** The first test of a program on a real robot: nobody within reach, low speed,
  and a separate protective stop that works without your program. Part 2 of the lecture shows the way in small steps.

- Your ball can only move up and down. It does not rotate, and there is no friction and no air.
- With damping, your floor also pulls at the ball for a moment while the ball leaves it, as if it were sticky. A real floor only pushes.
- In experiment 6 the thin floor exists only for your ball. The floor of Webots stays 10 cm thick.
- Webots calculates the bounce from a number in the world file (`bounce 0.6`: the ball leaves with 60% of its speed,
  so with 36% of the height). Nobody has measured a real ball for it.

## Extra: build a robot in six steps

The worlds `step_1.wbt` to `step_6.wbt` show the robot of the lecture while it is being built. Open `worlds/step_1.wbt` with File > Open World.
These worlds have a control panel of their own, with its own table of runs. Its experiments 1 to 6 open one world after the other.

| World | What is new | Predict first | What we measured in the first 6 s |
| --- | --- | --- | --- |
| `step_1.wbt` | a coloured box, 5 cm above the floor | What does the box do? | it stays in the air: no mass, no gravity for it |
| `step_2.wbt` | mass and collision shape, battery and computer | And now? | it falls and lies on the floor |
| `step_3.wbt` | two wheels with joints and motors, a ball at the back | Does the robot drive? | it stands: moved by 0.2 mm in the first second |
| `step_4.wbt` | a distance sensor, the "eye" | What is different? | nothing: moved by 0.2 mm in the first second |
| `step_5.wbt` | the program `controllers/first_drive/first_drive.py` | How long does it need for 1 metre? | 3.09 s (by hand: 1 / (6 x 0.055) = 3.03 s) |
| `step_6.wbt` | a wall | At which distance does it stop? | 0.29 m from the sensor to the wall (ordered: 0.30 m), also in ten runs with other random numbers for the noise of the sensor |

Open the files in a text editor: a robot is a tree of words. The last lines of each file are the referee, a robot without a body. Its program
`controllers/watch/watch.py` knows the exact places and measures. The robot itself knows only what its eye says.
In `step_5.wbt` nobody tells the robot to stop: if you wait, it falls over the edge of the floor after about 9 seconds.
The program of `step_6.wbt` is a first example and protects nobody. A real robot must also stop in time if a value is missing or wrong, or if it is faster,
and near people it needs a separate protective function that works without your program.

**Change the file (7).** Three ideas for `step_6.wbt`. Predict, change, save, then press "Load step_6.wbt again". Take each change back before the next one.

1. Change the axis of the left wheel from `0 1 0` to `0 0 1`. What does the robot do now? (We saw: the wheel turns like a plate on a table, and the robot drives in a circle about 40 cm wide.)
2. Delete the line `boundingObject USE FLOOR_SHAPE`. (We saw: the floor is still there, but the robot falls through it. After 1 s it is 5 m lower.)
3. Give the robot a third box (your sandwich) and 1 kg more: copy the line of the battery (it begins with `Pose { translation -0.07`), change the place, and write `mass 3.5`.
   The box is only drawn. The kilogram is in the number, and the robot carries it in its middle. Does it still stop in time?
   (We saw: yes, 0.29 m. These motors are strong enough.)

## Going further

These three need more than a changed number. The functions around `step()` are in `tools.py`.

- Make small steps only in the contact: divide a step of 0.004 s inside `step()` into 8 small ones when the ball is lower than 2 cm above the floor.
  The small steps must add up to 0.004 s. Then count how many steps you save.
- Let the floor only push: `force += max(0.0, K * depth - D * v)`. Does the ball jump higher now? Look at the force while the ball leaves the floor.
- Write a program of your own without Webots, with two balls one above the other. The contact between them is the same spring, once for each ball, with opposite signs.

---
World and program written for this course. You may change and reuse them freely.
