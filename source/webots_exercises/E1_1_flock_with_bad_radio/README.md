# E1, part 1: A flock with a bad radio

Introduction to Robotics, exercise for lecture E1, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guess down now.

Ten robots stand on the left side of a field. Every robot runs the same program and hears only the robots that are at most 2.5 metres
away. Three of the ten know that the goal is in the east. The other seven do not know it. The goal line is 12 metres away.
How many of the ten cross it within 60 seconds? And when does the last one cross it?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other packages.
2. In Webots: File > Open World, then choose `worlds/flock_with_bad_radio.wbt`. Nothing is downloaded.
   Eleven small programs start at the same time, ten robots and a judge. Give it a few seconds.
3. If the simulation is paused, press play. Ten robots drive from the left to the yellow line, around three bales of straw.
   The guides carry an orange flag. They know that the goal is in the east. The others do not know it. They follow their neighbours.
   When the last robot has crossed the line, or after 60 seconds, the judge prints a report in the console: how many are there, who
   crossed the line and when, and how many bumps. This first run is experiment 1.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

There is no common memory. A robot knows its own position, knows where bales and fences are, and hears messages from robots
in range, five times per second. Everything else it has to guess.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**. Values marked "live" change at once.
- **This run:** the ten robots from above, and the number of pieces of the radio net. One piece means that every robot is in
  range of every other one, directly or over robots in between. Lost messages are not counted here. After the run, violet lines
  show who was in range of whom. This is also true with a boss, but then only the messages from and to robot 0 are used.
  If the group drives to the west, away from the goal, the map becomes wider on this side.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/flock/flock.py`. **Every robot runs this same file.** The values at the top are the same as in the
panel. You can also change them there: save the file and reload the world. The panel replaces them only until you close Webots,
and it never changes your file.

| Name | Meaning |
| --- | --- |
| `SEPARATION`, `ALIGNMENT`, `COHESION` | weights of the three rules |
| `SPACE` | closer than this is too close, in metres |
| `GUIDES` | how many robots know the direction |
| `RADIO_RANGE` | range of the radio in metres |
| `LOSS` | part of the messages that get lost, 0.0 to 1.0 |
| `FORGET` | news older than this (seconds) is thrown away |
| `BOSS` | `True`: robot 0 calculates the orders for all, the others only obey |
| `BROKEN` | number of a robot that breaks after 12 seconds |
| `START` | another number: slightly different places at the start, and other messages get lost. The same number: the same places and the same losses |

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Do all ten arrive within 60 seconds? |
| 2 | `SEPARATION = 0`, then `ALIGNMENT = 0`, then `COHESION = 0`, one at a time | Which rule do they need most to arrive? |
| 3 | `GUIDES` = 0, 1, 5 | How many must know the way? |
| 4 | `RADIO_RANGE = 1.5`, with `START` = 1, 2, 4 | What happens to the group? |
| 5 | `BOSS = True`. Then also `BROKEN = 5`. Then `BROKEN = 0` | Faster or slower? Who may break? |
| 6 | `BROKEN = 0`, without a boss | What changes for the other nine? |
| 7 | `LOSS = 0.5`, then `0.8` | How many arrive? |
| 8 | Repair the function `where_now` and repeat numbers 1 and 7 | How many arrive now with 80% loss? |

Put all other values back before each experiment. The buttons of the panel do this alone.

**Number 8 is the real task.** A message says where the neighbour *was*. It also contains its speed (`news.vx`, `news.vy`)
and how old it is (`news.age`). Say where the neighbour is *now*. It is one line. The solution is at the end of this page.

## What we measured

Webots R2027a. One run is not enough here, so we measured ten starts (`START` from 1 to 10) for each line. The second column is the
start of the file. The other columns are averages, in brackets the smallest and the largest number of robots. The time counts
only the runs in which all robots arrive.

| Setting | `START = 1` | Average of ten starts | Last one | Bumps | Farthest from the middle |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered | 10 of 10, 49 s | 10 of 10 | 48 s | 0 | 1.8 m |
| 2. No separation | 10 of 10, 35 s | 10 of 10 | 37 s | 39 | 1.4 m |
| 2. No alignment | 0 of 10 | 0.5 of 10 (0 to 2) |  | 0 | 2.0 m |
| 2. No cohesion | 10 of 10, 49 s | 9.7 of 10 (8 to 10) | 52 s (8 of 10 runs) | 0 | 4.4 m |
| 3. No guide | 0 of 10 | 0 of 10 |  | 0 | 1.4 m |
| 3. One guide | 10 of 10, 59 s | 10 of 10 | 58 s | 0 | 1.5 m |
| 3. Five guides | 10 of 10, 29 s | 10 of 10 | 30 s | 0.5 | 1.9 m |
| 4. Range 1.5 m | 10 of 10, 48 s | 6.5 of 10 (3 to 10) | 51 s (3 of 10 runs) | 0.3 | 3.6 m |
| 5. Boss | 10 of 10, 31 s | 9.9 of 10 (9 to 10) | 32 s (9 of 10 runs) | 0.2 | 2.2 m |
| 5. Boss, robot 5 breaks | 9 of 9, 52 s | 8.7 of 9 (8 to 9) | 42 s (7 of 10 runs) | 2.7 | 2.5 m |
| 5. Boss, robot 0 breaks | 0 of 9 | 0 of 9 |  | 0.1 | 1.8 m |
| 6. No boss, robot 0 breaks | 9 of 9, 51 s | 9 of 9 | 52 s | 1.3 | 1.8 m |
| 7. 50% of the messages lost | 4 of 10 | 6.1 of 10 (3 to 10) | 58 s (2 of 10 runs) | 1.9 | 1.9 m |
| 7. 80% of the messages lost | 1 of 10 | 1.8 of 10 (0 to 3) |  | 25 | 3.5 m |

With the same `START` the robots begin at the same places, and the same random numbers decide which messages get lost. As long as no
robots touch each other, you get the same run again. When they touch, the results can differ.
In six runs without separation, all with `START = 1`, the last robot needed 32 to 39 s, and there were 34 to 42 bumps.
In experiment 4 the starts 1, 2 and 4 bring 10, 7, 3 robots over the line.

"Bumps": two robots came closer than 34.5 cm, from middle to middle. A robot is 34 cm wide. The same two count again only after
they were 39.5 cm apart. "Farthest from the middle" is measured until the first robot crosses the line.

Before and after the repair of `where_now` (experiment 8), average of ten starts:

| Messages lost | Arrived, before | Bumps, before | Arrived, repaired | Bumps, repaired | Last one, repaired |
| --- | --- | --- | --- | --- | --- |
| 0% | 10 of 10 | 0 | 10 of 10 | 0 | 30 s |
| 50% | 6.1 of 10 | 1.9 | 10 of 10 | 0.6 | 31 s |
| 80% | 1.8 of 10 | 25 | 10 of 10 | 17 | 36 s |
| 90% | 2.3 of 10 | 60 | 8.0 of 10 | 45 | 40 s (7 of 10 runs) |

**What to take away**

- Each rule has one job. Without separation they bump, without alignment they hardly move on, without cohesion they fall apart.
- One robot of ten that knows the way is enough. This is good if it is right, and bad if it is wrong.
- The boss is faster. Our explanation: it compares positions that are nearly equally old. But the boss must not break.
- Old news holds the group back. With one line of code the flock arrives in spite of losses that stopped it before.
  Without losses it becomes much faster, too. The bumps do not disappear: with 80% loss there are still 11 to 23 in every run.
- With a bad radio one run says little. Repeat it with other starts before you compare two programs.

## What the simulation leaves out

- The robots know their own position exactly. A real receiver for satellite navigation has errors.
- Bales and fences are avoided with known positions (function `careful` in `tools.py`), not with a sensor.
- The radio loses messages by chance, each one alone. Real radios often lose many in a row.
- A robot that hears nobody drives on slowly. This is allowed only because nobody walks on this field. A real robot that loses its
  radio must go to a safe state. For a robot on wheels this usually means: stop.
- The rule "keep a distance" and the bales in the program protect no person. A real robot needs a separate protection for people that
  works without the radio and without this program (lecture E3).
- At the start all robots look roughly to the east, at most 34 degrees to the side. So a robot that hears nobody and keeps its
  direction often comes nearer to the goal, too.
- With a boss, the others obey without looking at the bales themselves. A real robot always needs a protection of its own.
- A broken robot only stops its motors. The others can push it. On a real field a silent robot is not always a stopped robot, and
  the other nine drive on. So stop all robots before you walk to one of them. Before anybody touches a robot: robot down on a
  support, power disconnected, checked.

## Going further

- A robot can also send on what it has *heard* from others. Then the news travels further than the radio.
  Careful: do not count your own echo.
- Give robot 7 the wrong direction: `if me.number == 7: vx -= 0.6`. How many wrong guides does the flock survive?
- Let the flock follow a circle instead of a straight line.

## Solution of number 8

```python
def where_now(news):
    return news.x + news.vx * news.age, news.y + news.vy * news.age
```

---
World and programs written for this course. You may change and reuse them freely.
