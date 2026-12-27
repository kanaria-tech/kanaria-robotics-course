# C5, part 1: Through the labyrinth

Introduction to Robotics, exercise for lecture C5, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guess down now.

A round robot with a radius of 13 cm plans the shortest way through a hall with narrow passages. As delivered, the walls on its map have no extra
width: a cell of 10 cm is blocked only if its centre lies in a wall. The robot steers to a point of the plan that is about 25 cm ahead.
Does it arrive without touching a wall? If you say no, how wide must the margin at the walls be: 10, 15 or 20 cm?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/labyrinth.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The robot plans a way from the teal disc on the left to the green disc on the right,
   then it drives. At the end the console prints one line with the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The floor is a screen. **Violet:** cells the search looked at. **Orange:** blocked cells, the plan may not use them.
**Amber:** the plan. **White:** where the robot really drove.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the hall from above in the colours of the floor, with the line "Where the robot really drove", and the gap between the
  edge of the robot and the nearest wall or box. The clock of the panel also counts the seconds in which the floor shows the search.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/way/way.py`. The six values at the top are the same as in the panel, and the function `search(...)`
is the whole search, Dijkstra and A* in one. You can also change the values there: save the file and reset the simulation.
The panel replaces them only until you close Webots, and it never changes your file.

## What the program knows

- **The hall:** 6 x 4 m, 60 x 40 = 2,400 cells of 10 cm, and all walls.
- **The robot** is a disc with a radius of 13 cm. It drives up to 0.5 m/s and steers to the next point of the plan that is at least 25 cm away.
- **A cell is blocked** if its centre is closer to a wall than `MARGIN`. A step on the diagonal is allowed only if the two cells
  beside it are free, too.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | `MARGIN` = 0, 0.10, 0.15, 0.20 | The robot has a radius of 13 cm. Which margin is the first one that works? |
| 2 | `MARGIN` = 0.25, 0.30, 0.70 | The narrow door is 50 cm wide. What happens to it? |
| 3 | `MARGIN = 0.20` and `HEURISTIC` = "none", "euclid", "octile", "manhattan" | Which guess needs the fewest cells? Is the way still as short? |
| 4 | `MARGIN = 0.20`, `HEURISTIC = "octile"` and `WEIGHT` = 1.5, 2, 5 | How much longer does the way become? |
| 5 | `MARGIN = 0.20`, `HEURISTIC = "octile"` and `FEAR` = 2, 5, 20 | How much longer is the way, and how much farther from the walls? |
| 6 | `MARGIN = 0.20`, `HEURISTIC = "octile"`, `SURPRISE = True` | Somebody has put a box into the narrow door. What does the robot do? |

All other values are as delivered.

## What we measured

Webots R2027a. Nothing in the program depends on chance: you should see the same numbers. "Gap" is the smallest distance
between the edge of the robot and the nearest wall or box. The time is the time of the drive, without the search ("Drive" in the panel).

| Experiment | Result | Cells | Planned | Gap |
| --- | --- | --- | --- | --- |
| 1. Margin 0 (as delivered, Dijkstra) | crash after 1.8 s | 2,197 | 8.47 m | |
| 1. Margin 0.10 m | crash after 2.3 s | 1,790 | 8.79 m | |
| 1. Margin 0.15 m | crash after 2.3 s | 1,784 | 8.79 m | |
| 1. Margin 0.20 m | **arrived** after 17.6 s | 1,376 | 8.99 m | 9 cm |
| 2. Margin 0.25 m | arrived after 17.8 s | 1,350 | 9.10 m | 11 cm |
| 2. Margin 0.30 m | arrived after 24.2 s | 972 | 12.63 m | 20 cm |
| 2. Margin 0.70 m | no search, the robot stands in a blocked cell | 0 | | |
| 3. "none" (Dijkstra) | arrived after 17.6 s | 1,376 | 8.99 m | 9 cm |
| 3. "euclid" | arrived after 17.1 s | 1,061 | 8.99 m | 7 cm |
| 3. "octile" | arrived after 17.3 s | 965 | 8.99 m | 7 cm |
| 3. "manhattan" | arrived after 17.3 s | 745 | 8.99 m | 8 cm |
| 4. "octile", weight 1.5 | arrived after 17.8 s | 754 | 9.40 m | 8 cm |
| 4. "octile", weight 2 | arrived after 18.1 s | 654 | 9.65 m | 8 cm |
| 4. "octile", weight 5 | arrived after 23.4 s | 564 | 12.50 m | 7 cm |
| 5. "octile", fear 2 | arrived after 17.6 s | 957 | 9.07 m | **12 cm** |
| 5. "octile", fear 5 | arrived after 17.6 s | 962 | 9.07 m | 12 cm |
| 5. "octile", fear 20 | arrived after 17.7 s | 1,013 | 9.19 m | 12 cm |
| 6. "octile", a box in the door | arrived after 22.7 s | 965 + 817 | 8.99 m, then 8.15 m | 7 cm |

- **Experiment 1.** With 0.15 m the plan passes every corner at 15 cm, and 13 cm would be enough. But the robot does not drive
  exactly on the plan: it steers to a point about 25 cm ahead and cuts the corners. The margin must cover the radius **and** the error of the drive, and a reserve.
  0.10 and 0.15 give the same plan. Beside a straight wall the centres of the cells lie 5, 15, 25 and 35 cm away from it, so many values
  of the margin change nothing.
- **Experiment 2.** The cells in the middle of the door are 25 cm away from both sides. With 0.25 they are still free, with 0.30 the
  door is closed, and the robot takes the long way: 3.6 m more than with 0.20. With 0.70 the robot itself stands in a blocked cell.
- **Experiment 3.** Four guesses, four plans of the same length. Octile is the exact length of the way without walls, so it is never too high.
  And it never falls by more than the length of a step. The search needs both, because it never takes a finished cell again (C5.G2).
  Manhattan is too high when diagonal steps are allowed. Here the way is as short as the others, but nobody promises it: in
  another hall it may be longer.
- **Experiment 4.** Weight 5 saves another 401 cells and costs 3.5 m. For this robot these are 6 seconds of driving, and the
  search saves only milliseconds. A game that needs 1,000 ways at the same moment may decide otherwise.
- **Experiment 5.** The best trade of this exercise: with 5 the plan is 8 cm longer, and the gap grows from 7 to 12 cm.
- **Experiment 6.** The robot sees the box when it is in front of the door, 60 cm away. It marks the box on its map and searches again from
  the cell where it stands.

**What to take away.** The search answers the question that you ask. In this hall the blocked cells (`MARGIN`) and the price of a cell (`FEAR`)
change the distance to the walls more than the guess of the search does.

## What the simulation leaves out

- The robot has no motors and no wheels that can slip. The program moves it, with limits for speed and turning. How a real robot follows a
  path is the topic of lecture B1.
- The robot knows exactly where it is, and its map is exact. On a real robot the errors of the position (lecture C3) and of the map (C4)
  must be added to the margin. So 20 cm is a number for this hall and not for a real robot.
- The laser is a simple rule: the box is seen when the robot is in front of the door and nearer than 60 cm.
- **There are no people in this hall.** The margin, the extra price and the new plan keep a robot off walls and boxes. None of them protects a
  person or an animal. For this a real robot needs a separate, tested safety function that stops its motors (lecture E3).

## Going further

- Set `MARGIN = 0.20` and `DIAGONAL = False`. Which guess is now the best one that is never too high? (We measured 1,380 cells with "none", 1,116 with
  "octile" and 886 with "manhattan". All three ways are 10.10 m long.)
- **Pull the string,** with `MARGIN = 0.20`. The plan has corners that are not necessary. Write a function `shorten(path)` in `way.py` and call it
  right after `search`, if there is a path. It gets the list of cells and returns a shorter list: if the straight line from cell 1 to cell 3 is
  free, cell 2 can go. Two functions of `tools.py` help (add them to the import): `centre(cell)` gives x and y of a cell in metres, and
  `clearance(x, y, boxes)` the distance from a point to the nearest wall or known box. Test the line every 2 cm. The line can be 1 cm closer to a wall
  between two tests, so ask for `MARGIN` + 1 cm. Our version leaves 7 or 8 of 83 cells. The plan shrinks from 8.99 m to 8.74 m ("none"),
  8.64 m ("octile") or 8.62 m ("euclid").
- But then the gap is only 1 cm! The robot steers to the next point of the plan, and with so few points this one is far away: the
  robot turns too early. Put a point every 5 cm on the straight pieces. Do this in `tools.py`, in the function `follow` of `Driver`, directly after the
  line `points = [centre(c) for c in path]`. This line turns cells into places in metres, and your new points are places, too. The list `path`
  must stay a list of cells, because the floor and the map draw it. With this we measured 7 cm again.
- Make the cells smaller, 5 cm instead of 10: `CELL = 0.05`, `NX, NY = 120, 80` in `tools.py`, and 3 instead of 6 pixels per cell in `Floor`.
  How do the cells and the way change? And why is the narrow door now closed with a margin of 0.25?
  (We measured with `MARGIN = 0.20` and "none": 5,472 cells instead of 1,376, and a plan of 8.86 m instead of 8.99 m. In the door the centres of the cells
  now lie 2.5, 7.5, ... 22.5 cm away from its sides, and none lies at 25 cm. With 0.22 the door is open, with 0.23 it is closed.)
  Leave `START` and `GOAL` as they are. Each of them now lies on the corner of four cells, so the plan begins and ends 3.5 cm beside the middle of the disc.

---
World and program written for this course. You may change and reuse them freely.
