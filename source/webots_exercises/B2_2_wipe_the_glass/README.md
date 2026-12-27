# B2, part 2: Wipe the glass

Introduction to Robotics, exercise for lecture B2, part 2. Not collected, not graded.

## Before you open the world: one guess

The first run starts by itself. A tool moves along a pane of glass of 80 cm and presses on it. The program holds the tool like a stiff spring
(20,000 N/m), and the goal of this spring lies 2 mm below the glass of the drawing. The drawing says that the glass is flat. In reality it is
up to 4 mm higher in one half and a little lower in the other. Above **60 N** the glass breaks. Force = stiffness x way.
Write down before you open the world: does the glass survive?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/wipe_the_glass.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. Compare the run with your guess. If the glass breaks: where?
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The dirt needs at least **8 N**. The display in Webots shows the contact force (red), the height of the tool (violet) and which part of the
glass is clean (green).

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the contact force, on the glass or on the table behind it, and the height of the tool above the drawing (only from -10 to 10 mm).
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/wipe/wipe.py`. The seven values at the top are the same as in the panel. You can also change them there:
save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

## Four lines that press

The function `press(planned, height, speed)` calculates the force that the program orders for the tool. Upwards is positive. The weight of the
tool (1 kg, 9.81 N) is not in it: `tools.py` adds the force that carries it. So with -15 the tool at rest presses on the glass with 15 N.

- `MODE = "position"`: a virtual spring. Force = `STIFFNESS` x (goal - height) - `DAMPING` x speed. The goal lies `PUSH` millimetres below
  the drawing.
- `MODE = "force"`: always the same force, `FORCE`, and the same brake, `DAMPING` x speed.

| In `wipe.py` | As delivered | What it is |
| --- | --- | --- |
| `MODE` | "position" | How the force is calculated |
| `STIFFNESS` | 20000 N/m | Stiffness of the spring |
| `PUSH` | 2 mm | How deep the goal of the spring lies below the drawing |
| `FORCE` | 15 N | Only for `MODE = "force"` |
| `DAMPING` | 200 Ns/m | The brake for up and down |
| `SPEED` | 0.10 m/s | Speed along the glass |
| `END` | 0.78 m | Where the way ends. It begins at 0.02 m, the glass ends at 0.80 m |

**Calculate with a pencil.** Which force do the values as delivered give where the glass is exactly as in the drawing? Which force where it is
4 mm higher? How much higher than in the drawing may the glass be before it breaks, with `PUSH = 2` and with `PUSH = 0`? At which place along
the glass this happens you cannot calculate, because nobody tells you the shape. Measure it.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing, then `PUSH = 0` | Does the glass survive? |
| 2 | `STIFFNESS = 2000`, `PUSH = 8` | Smallest and largest force? |
| 3 | `STIFFNESS = 500` with `PUSH = 30`, then with `PUSH = 2` | Is it enough to be soft? |
| 4 | `MODE = "force"` | Who decides the height of the tool now? |
| 5 | `MODE = "force"`, `SPEED = 0.5` | Why does the force change more when the tool is fast? |
| 6 | `MODE = "force"`, `END = 0.86`, then also `DAMPING = 10` | The glass ends at 0.80 m. What happens behind the edge? |

## Three more

| No. | What to do | Predict first |
| --- | --- | --- |
| 7 | `STIFFNESS = 500`, `PUSH = 30`, `END = 0.86` | Does the tool with the soft spring fall onto the table, too? |
| 8 | `MODE = "force"`, `SPEED = 0.5` and your own values: the table shows 13 N and 17 N for the smallest and the largest force | Which one number is enough? How does it change the first touch, and the fall with `END = 0.86`? |
| 9 | Write a border into `press()`. Then force control with `END = 0.86`, and once more with `DAMPING = 10` | Can force control stop at the edge? How deep does it go? |

For number 9: the glass of the drawing has the height 0. If `height` is less than -0.010 (metres), return only the brake,
`-DAMPING * speed`. Save the file. Then use the two buttons of experiment 9 in the panel: they set `MODE` and `END` and put all other settings
back. (If you change the settings in the file, press **Back to the values in the program** first. Otherwise the panel keeps your values from
number 8, for example `SPEED = 0.5` and `DAMPING = 20`.) Do this only in the simulation: a real robot needs tested limits (lecture E3).

## What we measured

Webots R2027a. Small differences on your computer are normal.

| Experiment | Force | Clean | What happened |
| --- | --- | --- | --- |
| 1. As delivered (20,000 N/m, 2 mm) | more than 60 N | 8% | **broken** at x = 0.08 m |
| 1. `PUSH = 0` | more than 60 N | 22% | **broken** at x = 0.20 m |
| 2. 2,000 N/m, 8 mm | 11 to 25 N, on average 18 N | 100% | |
| 3. 500 N/m, 30 mm | 13 to 18 N, on average 15 N | 100% | |
| 3. 500 N/m, 2 mm | 0 to 3 N, on average 2 N | 0% | |
| 4. Force control, 15 N | 13 to 17 N, on average 15 N | 100% | |
| 5. ... with `SPEED = 0.5` | 11 to 20 N, on average 15 N | 100% | |
| 6. ... with `END = 0.86` | 13 to 17 N, on average 15 N | 100% | falls onto the table with 0.08 m/s |
| 6. ... with `END = 0.86`, `DAMPING = 10` | 15 N | 100% | falls onto the table with **1.14 m/s** |
| 7. 500 N/m, 30 mm, `END = 0.86` | 13 to 18 N, on average 15 N | 100% | goes over the edge, stops 30 mm below the drawing |

- **Experiment 1.** 4 mm + 2 mm = 6 mm, times 20,000 N/m = 120 N. A stiff arm turns a small error into a large force. 60 N are 3 mm: so with
  `PUSH = 2` the glass may be only 1 mm higher than drawn, with `PUSH = 0` 3 mm.
- **Experiment 3.** 30 mm x 500 N/m = 15 N. An error of 4 mm changes it by only 2 N. A soft spring must be stretched far.
  With 2 mm it presses too little.
- **Experiment 4.** The glass decides the height. The violet line draws the shape of the glass, which nobody told the program.
- **Experiment 5.** The brake acts against every movement up and down. The faster the tool follows the waves of the glass, the more force
  the brake takes or adds. The tool has a mass of 1 kg, and to move it up and down needs force, too.
- **Experiment 6.** Behind the edge nothing pushes back, and force control goes on pushing. The largest speed in free air is
  `FORCE` / `DAMPING`: 15 / 200 = 0.075 m/s. With `DAMPING = 10` it would be 1.5 m/s, but the table comes earlier.

**What to take away.** At a contact you can choose the position or the force, not both. The virtual spring lets you choose
how the two belong together. A soft spring that is stretched far is nearly a force controller, but it has a goal and stops there.

## What the simulation leaves out

- The motor gives exactly the force that you order (at most 250 N), without friction. So this force control needs no force sensor. It measures
  only the height of the tool and calculates the speed for the brake from it. A real arm needs joints with torque control, or a force sensor
  at the wrist and a fast loop.
- The glass does not bend and the tool is hard. Real cleaning tools are soft. This makes the work easier.
- The glass is built of 20 flat pieces. Where two pieces meet, the force jumps a little.
- "Broken" means only: the force on the glass was above 60 N. "Clean" means: at least 8 N once in this strip of 1 cm. Both numbers are examples.
  100% are the 76 strips between 0.02 m and 0.78 m. Behind the edge the contact force is 0 while the tool falls. On the table it comes back, but
  there it breaks nothing and cleans nothing.
- The force is an average over 0.02 s. Smallest, largest and average force leave out the way down and the first 5 mm. "On average" means: over
  the time. The column "First touch" has the largest force of exactly this left out part. The curve has only one point every 0.02 s and can miss
  the top of a short hit.
- Nobody stands beside this tool. On a real robot a low speed or a small force alone protects nobody (lecture E3). Before anybody touches a real
  arm: arm down on a support, power disconnected, checked. An emergency stop is not enough.

## Going further

- Number 8: with `DAMPING = 20` the table shows 13 N and 17 N (12.6 N and 16.9 N before rounding). But look at the column "First touch": the tool
  now hits the glass with 43 N instead of 16 N. With `END = 0.86` it hits the table with 0.74 m/s.
- Number 9: with the border and `DAMPING = 200` the tool stops 10 mm below the drawing, with `DAMPING = 10` only after 32 mm. Why?
- Find the smallest `FORCE` that cleans the whole glass. Why are 8 N not enough?
- Write the height of the tool into a file. You have built a measuring machine. How exact is it?

---
World and program written for this course. You may change and reuse them freely.
