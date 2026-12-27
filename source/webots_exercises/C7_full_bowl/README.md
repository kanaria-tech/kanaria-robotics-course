# C7: The full bowl

Introduction to Robotics, exercise for lecture C7. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A robot waiter drives with a full bowl of soup around the counter to a guest. A colleague rolls a trolley across its way, and both want
to pass the same place at about the same time. The robot makes a new plan ten times per second. No line of the program says who goes first.

1. **What will the robot do?** Stop and wait, drive faster and go first, or change its way and its speed a little?
2. The soup runs over when it tilts by more than 15°. **Does the bowl arrive full?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other package is needed.
2. In Webots: File > Open World, then choose `worlds/full_bowl.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A robot waiter drives with a full bowl of soup from the kitchen around the counter to
   the guest. The guest waits beside the yellow table. A colleague rolls a trolley across its way. At the end the console prints one line for the bowl.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

In the 3D view, the **violet dots** on the floor are the plan at this moment. The bars at the top are the same plan as a list of
numbers: the pushes and turns that are still to come (cut at 0.6 m/s² and 1.2 rad/s², so that small ones can be seen). The orange dots
are the way that was driven, one for each half second. The soup in the bowl really swings. When it tilts by more than 15°, it runs over
the edge.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the café from above with the way of the robot, the trolley, and a sample of the plans of the first trip (a violet line for
  each half second), and the tilt of the soup. The clock of the page also counts the time before each trip in which the soup comes to rest: one second, after a collision a few seconds.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table. The time is the time of the
  trip only, so for one bowl it is one second shorter than the clock of the page. With several bowls it is the mean of the served ones,
  and the tilt is the largest one of all bowls.
- **Fast** (at the top) does not wait for real time. Use it for ten bowls.

The program is `controllers/waiter/waiter.py`. The eleven values at the top are the same as in the panel. You can also change them
there: save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

| Word | Rule in the program |
| --- | --- |
| served | closer to the guest than 15 cm, slower than 0.1 m/s in any direction, turning slower than 1 rad/s. At this moment the guest takes the bowl |
| full | served, and the soup never tilted by more than 15° on the way |
| spilled | the soup tilted by more than 15° at some moment. The program compares the measured tilt, not the rounded one that it prints |
| touched | the circle of the robot (radius 25 cm) meets a wall, the counter, a table or the trolley. The trip ends. Nothing pushes back |
| too late | not served 40 seconds after the start |

A bowl can be spilled **and** touched.

## What the robot does

Ten times per second it measures, makes a plan for the next 2.5 seconds, and drives the first tenth of a second of it.
These are the three prices that you can change:

| What costs points | Price for each second | Value in the program |
| --- | --- | --- |
| Waiting | price × metres still to go | `WAITING = 1.0` |
| Pushing (speeding up, braking, bending) | price × push × push, push in m/s² | `SPILLING = 3.5` |
| Being close, as soon as a gap is under 40 cm | price × missing metres × missing metres | `CLOSENESS = 10.0` |

The other prices are fixed in `planner.py`: at the end of the plan, each metre that is still to go costs 1.5 more points (times `WAITING`).
Quick changes of the turning cost a little. Steep prices hold for a gap under 10 cm (500 × missing metres², so 1.25 points per second at a
gap of 5 cm), for a speed above 1.5 m/s or below 0, for quick turning, and for more push than the assumed grip can give. The tilt of the
soup has no price. The program never calculates it, it only avoids strong pushes.

The robot improves three first guesses: the old plan, a way down the map, and braking. The cheapest one that touches nothing wins. It checks
this at the 25 places of the plan, a tenth of a second apart. If all three touch something, it looks for a free one among the plans before
each round of improvement. If there is none, it brakes as strongly as the assumed grip allows, and the
console says how often. Nobody checks whether it stops in time. This is only a simple rule for soup. It is no protection for people.
The method is in `planner.py`, about 270 lines of plain Python. You do not need to read it.

## What the robot knows, and what not

- **It knows** the map, its own place and speed, and the place and speed of the trolley, all without errors.
- **It assumes** that the trolley goes on rolling as now, and that the grip of the floor is `GRIP` everywhere. Grip is the coefficient of
  friction: with 0.05 the floor can give a push of 0.05 × 9.81 = 0.49 m/s², with 0.6 it is 5.9 m/s².
- **It does not know** that the soup swings. It only knows that strong pushes cost points.
- The simulator waits until a plan is ready. A real robot would drive on in this time.

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing. One bowl | The robot and the trolley want to pass the same place. What will the robot do? |
| 2 | `TROLLEY = "none"` with `SPILLING` 0.5, 3.5 and 12. One bowl each | How does the best movement change with the price list? |
| 3 | `TROLLEY = "none"` with `LOOK_AHEAD` 0.5, 1 and 4. One bowl each | Which is the shortest of the three that brings the soup within 40 s? |
| 4 | `TROLLEY = "hesitates"`, `SOUPS = 10`, `PLAN_EVERY` 0.1, 1 and 2 | How many bowls arrive full if it plans less often? |
| 5 | `FLOOR = "slippery"`, `SOUPS = 10`, `GRIP` 0.6 and 0.05 | Does planning every 0.1 s save the soup, if the plan is wrong about the floor? |
| 6 | `METHOD = "simple"`: `TROLLEY = "none"` with one bowl; `"crosses"` and `"hesitates"` with `SOUPS = 10` | How much slower is one movement, calculated once, with a careful rule? |

In experiment 6 the sliders for the look ahead and for the time between two plans change nothing. The one movement is always made with a look
ahead of 2.5 s, and the rule always looks 4.5 s ahead, ten times per second.

**The watchman (7).** Write the function `watch(miss, trolley_miss, grip)`. It is asked ten times per second and gives back two answers: plan
again at once (`True` or `False`), and which grip the next plan shall assume. `miss` is the distance between the place where the plan expects the
robot now and its real place, `trolley_miss` is the same for the trolley, both in metres. The lecture raises an alarm at 0.05 for the robot and
at 0.10 for the trolley. Compare in this order:

1. Before you write anything: `PLAN_EVERY = 1.0`, `SOUPS = 10`, `LUCK = 1`, `GRIP = 0.6`, once with `TROLLEY = "hesitates"` on the dry floor, and
   once with `TROLLEY = "crosses"` and `FLOOR = "slippery"`. The two buttons in the panel do this.
2. Write your function, save, reload the world, and press the same two buttons again.
3. Put `return False, grip` back before you go on to experiment 8.

**Your own price list (8).** Find a list that serves ten bowls faster than ours, and all of them full. Take the program as delivered (dry floor,
crossing trolley, `METHOD = "plan"`) with `SOUPS = 10`. Measure our list first, with `LUCK = 1` and with `LUCK = 2`. Then change only `WAITING`,
`SPILLING` and `CLOSENESS`. Your list is better if it is quicker with both numbers and all 20 bowls are full.

## What we measured

Webots R2027a. "Ten bowls" is what the button in the panel should show (`LUCK = 1`), one bowl more or fewer is normal. "100 bowls" is the
better evidence. The experiments 1 to 3 and the empty room in experiment 6 drive one bowl for each button.

| Experiment | One bowl | Tilt, time |
| --- | --- | --- |
| 1. As delivered, crossing trolley | full | 12.5°, 10.1 s |
| 2. Empty room, price of strong pushes 0.5 | spilled | 25°, 6.9 s |
| 2. Empty room, as delivered (3.5) | full | 12.5°, 9.9 s |
| 2. Empty room, price 12 | full | 5°, 19.2 s |
| 3. Empty room, look ahead 0.5 s | too late | still far from the guest after 40 s |
| 3. Empty room, look ahead 1 s | too late | drives past the guest, not back after 40 s |
| 3. Empty room, look ahead 4 s | full | 12.5°, 10.5 s |
| 6. Simple way, empty room | full | 13°, 10.0 s |

| Experiment | Ten bowls: full | 100 bowls: full | Served, but spilled / touched / too late | Mean time (shortest to longest) |
| --- | --- | --- | --- | --- |
| 1. As delivered, crossing trolley | 10 | 100 | 0 / 0 / 0 | 10.3 s (9.7 to 13.6) |
| 4. Hesitating trolley, a plan every 0.1 s | 10 | 95 | 4 / 1 / 0 | 10.0 s (9.5 to 13.1) |
| 4. A plan every 1 s | 8 | 66 | 9 / 25 / 0 | 10.1 s (9.3 to 14.7) |
| 4. A plan every 2 s | 3 | 35 | 12 / 53 / 0 | 16.5 s (12.9 to 20.6) |
| 5. Slippery floor, the plan assumes 0.6 | 3 | 42 | 0 / 58 / 0 | 11.0 s (10.5 to 14.1) |
| 5. Slippery floor, the plan assumes 0.05 | 9 | 93 | 0 / 6 / 1 | 12.3 s (11.3 to 15.9) |
| 6. Simple way, crossing trolley | 10 | 100 | 0 / 0 / 0 | 14.1 s (12.4 to 17.0) |
| 6. Simple way, hesitating trolley | 10 | 100 | 0 / 0 / 0 | 17.1 s (14.3 to 20.7) |

Here each bowl is counted once: full, served but spilled, touched, or too late. The mean time counts only the bowls that were served.
The console and the panel count spilled and touched bowls separately, so there one bowl can appear in both.
Ten bowls can tell little. With a plan every second, the ten groups of ten in our 100 bowls had between 4 and 9 full ones. And 100 of 100
is no promise for the next trip.

The 100 bowls were driven before the last small corrections of the program, the ten bowls with the present one. They agree.

Our own watchman has three lines (experiment 7, alarms at 0.05 and 0.10):

| Every trip starts with `GRIP = 0.6` | Ten bowls: without, with | 100 bowls: without, with |
| --- | --- | --- |
| Dry floor, hesitating trolley, a plan every second | 8, 9 | 66, 87 |
| Dry floor, hesitating trolley, a plan every 2 seconds | 3, 7 | 35, 75 |
| Slippery floor, crossing trolley, a plan every second | 2, 5 | 30, 41 |

On the slippery floor the alarm comes after half a second, and the robot already slides. What the robot learns about the floor is forgotten
after each bowl.

Our own price list (experiment 8) needs 10.0 s on average for the ten bowls with `LUCK = 1`.

The hesitating trolley with a look ahead of 4 seconds: 100 of 100 bowls full, 10.3 s. But one plan then takes twice as long.

Time for one plan on an Apple laptop, with other programs running: 16 ms on average, 29 ms at most as delivered; 30 ms and 54 ms with a look ahead of 4 seconds.

**What to take away**

- The price list decides which movement is the best one. The robot does what the list says, not what you mean.
- A plan must look far enough ahead to see what a push is good for. If it does not, the soup does not arrive in time.
- Planning again repairs surprises and small errors. It does not repair a limit that the model does not know.
- One movement, calculated before the start, with a careful rule is slower, but it needs no planner while it drives. Measure both before you choose.

## What the simulation leaves out

The robot sees everything without errors, and the world waits for its plans. The soup is one swinging number and not a liquid. The floor has two
places with one grip each. The colleague does not look, talk or jump aside. So these numbers belong to this simulated café. Do not use
them for a robot among people: lectures E2 and E3 show what has to protect them.

## Going further

- `waiter.py` forgets the grip after each bowl (`plan, grip = None, GRIP`). Let the robot remember it for the next bowls. In one series of 100 bowls
  this gave 76 full ones on the slippery floor instead of 41. What does it cost when the floor is dry again?
- Let the grip in `watch` come back slowly when no miss is seen for some time. What does it win on the dry floor?
- Give `GRIP` the values 0.03, 0.08 and 0.1 on the slippery floor. In which direction may the assumed grip be wrong?
- `END` in `planner.py` is the price of a metre at the end of the plan. Can a higher price replace a longer look ahead?

---
World and program written for this course. You may change and reuse them freely.
