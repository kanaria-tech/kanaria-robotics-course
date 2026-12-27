# Which weed? (lecture E5)

A robot drives over ten metres of lettuce. In front it has a camera, at the back a bar with nozzles.
A small network says for every plant how sure it is that this is a weed. You decide when the robot sprays.

The program works. But as it is delivered, it is **worse than doing nothing**. Repair it.

Nothing is collected and nothing is graded. You need Webots (tested with R2027a) and Python 3, no extra packages, no download.

## Start

1. Open `worlds/bed.wbt` in Webots.
2. Press play. The small window shows the camera picture. Orange box: "weed", teal box: "lettuce". The number is the certainty.
3. After 24 seconds of simulated time the bill appears in the console.
4. Open `controllers/weeder/weeder.py`, change **one** number, save, and reload the world (Ctrl+Shift+T, on a Mac Cmd+Shift+T).

In the 3D view: blue = liquid, brown = a weed that was hit, red = a lettuce that was hit.

## The bill

- a weed that stays costs 10 cents of harvest (`MISS`)
- a lettuce that was hit costs 60 cents (`KILL`)
- 10 ml of liquid cost 1 cent, one second of time costs 1 cent
- there are 60 weeds and 99 lettuces: **doing nothing costs 600 cents**

These prices are invented examples.

## Your numbers

| Name | Meaning | As delivered |
|---|---|---|
| `SPEED` | metres per second | 0.5 |
| `CUT` | spray if the network is surer than this (0 to 1) | 0.5 |
| `LEAD` | open the valve so many seconds earlier | 0.0 |
| `NOZZLE` | width of one nozzle in cm: 30, 10 or 5 | 10 |
| `ROWS` | may the robot use the planting plan? | False |

## Experiments: write down your guess first

| | Change | My guess (cents) | Result |
|---|---|---|---|
| 0 | nothing | | |
| 1 | Look where the liquid lands. A valve needs 0.15 s. Set `LEAD` | | |
| 2 | Keep `LEAD`. `CUT` = 0.3, 0.7, 0.87, 0.95. What does the formula KILL / (KILL + MISS) say? | | |
| 3 | `CUT` = 0.87. `SPEED` = 0.25, 1.0, 2.0 | | |
| 4 | `SPEED` = 0.5 again. `NOZZLE` = 30, then 5 | | |
| 5 | `NOZZLE` = 10. `ROWS` = True | | |
| 6 | `ROWS` = False. `KILL` = 2 (a cheap crop). `CUT` = 0.87, 0.5, 0.17 | | |
| 7 | `KILL` = 60, `CUT` = 0.87. Open `worlds/young_bed.wbt`: the lettuce was planted two weeks later. Then `ROWS` = True | | |

Questions
- Experiment 1: the liquid always lands at the same distance behind the weed. Why is a constant error good news?
- Experiment 2: why is 0.5 not the best threshold, although the network is most often right there?
- Experiment 3: why does driving very slowly not help?
- Experiment 7: how could the robot notice by itself that something is wrong?

## What we measured (look only after your own guess)

| | Weeds missed | Lettuces killed | Cost in cents |
|---|---|---|---|
| 0 as delivered | 49 (35 shots landed beside) | 14 | 1,359 |
| 1 LEAD = 0.15 | 14 | 10 | 769 |
| 2 CUT = 0.3 | 10 | 14 | 970 |
| 2 CUT = 0.7 | 15 | 6 | 539 |
| 2 CUT = 0.87 | 19 | 3 | 398 |
| 2 CUT = 0.95 | 24 | 2 | 387 |
| 3 SPEED = 0.25 | 19 | 3 | 421 |
| 3 SPEED = 1.0 | 19 | 8 | 688 |
| 3 SPEED = 2.0 | 19 | 16 | 1,166 |
| 4 NOZZLE = 30 | 19 | 21 | 1,486 |
| 4 NOZZLE = 5 | 19 | 2 | 336 |
| 5 ROWS = True | 7 | 1 | 159 |
| 5 ROWS = True and NOZZLE = 5 | 8 | 0 | 106 |
| 6 KILL = 2, CUT = 0.87 / 0.5 / 0.17 | 19 / 14 / 10 | 3 / 10 / 17 | 224 / 189 / 164 |
| 7 young bed | 24 | 55 | 3,572 |
| 7 young bed, ROWS = True | 4 | 5 | 369 |

Webots R2027a on Linux. The camera picture has a little noise and depends on the graphics card, so one or two plants more or less are normal.

## Honest notes

- The plants are simple computer models. Real leaves have more shapes, and real light changes. Real robots use much larger networks. The questions stay the same.
- The network has only three numbers (`WEIGHTS` in `tools.py`). It looks at the size and the colour of a green spot. It was trained with 3,680 plants from six other simulated beds. One look is right in about 94 % of the cases.
- Five or six weeds stand so close to a lettuce that the camera sees one single spot. No threshold can find them.
- A plant counts as hit if the liquid reaches its inner half.
- The robot moves on a rail (no slipping wheels), so its position is always right. On a real field this would be another problem.

## Going further

- Write your own `decide(plant)`. You may use `plant.p`, `plant.size` (cm), `plant.x`, `plant.y` (metres) and `plant.scores` (every single look).
- Let the robot stop if it has sprayed more than 60 times. In which bed does the alarm ring?
- Collect the plants for which the network is not sure (0.2 to 0.87). How many questions would the farmer have to answer in one bed?
- Read `network()` in `tools.py`. The part with `rows` is Bayes' rule from lecture C3. Which numbers would you change if the planting machine is less exact?
- Train your own three numbers: print size and colour in both beds, and let a program find the weights.
