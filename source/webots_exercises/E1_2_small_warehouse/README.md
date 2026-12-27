# E1, part 2: A small warehouse

Introduction to Robotics, exercise for lecture E1, part 2. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

Eight robots fetch boxes from the shelves and bring them to five packing tables. The aisles are as wide as one robot. In this run there are no
rules for the traffic: every robot takes the shortest way, and it waits if another robot stands in the next cell. One robot alone needs about 1,155 steps
for forty boxes (lecture E1, part 2).

1. How many boxes do the eight robots bring in 600 steps?
2. Two robots meet face to face in a narrow aisle. What happens?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other packages.
2. In Webots: File > Open World, then choose `worlds/small_warehouse.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. Eight robots fetch boxes from the blue shelves and bring them to the five packing
   tables on the left. Whatever you see in this run belongs to the first experiment. It is no mistake of your installation.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

In one step a robot drives one cell of half a metre. In the lecture a step is one second. Webots shows the hall five times faster:
a test has 600 steps, ten minutes in the hall and two minutes on your screen. Loading and unloading take three steps, and the step
of the arrival is the first one. Twelve orders are always waiting on the list. When a robot takes one, a new one comes.

The board beside the hall shows the robots, the open boxes, and the booked ways (violet). A robot that has waited for
more than 15 steps becomes orange. The bars below show how many boxes have been delivered.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the values and press **Run with these values**.
- **This run:** the number of boxes, and after the run a map of the hall. Orange robots wait, and an orange arrow
  shows the cell that each of them wants to enter. Small dark arrows show the one-way roads.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/fleet/fleet.py`. The five values at the top are the same as in the panel. You can also change the
values there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.
The buttons of the experiments set all five values.

| Name | Values |
| --- | --- |
| `ROBOTS` | 1 to 24 |
| `JOBS` | `"turn"`: the oldest order first. `"nearest"`: each free robot takes the nearest box. `"auction"`: the lowest bid wins. `"best"`: the smallest sum of the ways for all free robots (Hungarian method) |
| `PATHS` | `"blind"`: every robot takes the shortest way and waits if a robot stands in the next cell. While its packing table is in use, a robot also stays out of the cell in front of the table. The robots move one after the other, number 1 first. `"booked"`: every cell is reserved for a certain step, planned with A* in space and time |
| `ONE_WAY` | `False`: no signs. `True`: every road has one direction. `"old"`: the signs of last year, with a mistake |
| `ORDERS` | the random number for the orders. Another number gives other orders, from the first one on |

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | No booked cells and no one-way signs: what happens? (Your guess from the beginning) |
| 2 | `ONE_WAY = True` | Are road signs enough? |
| 3 | `PATHS = "booked"`, no signs | More or fewer boxes than with signs? |
| 4 | `ROBOTS = 16`: with signs, then booked, then both | Which rule brings the most boxes? |
| 5 | Booked, with `ROBOTS` = 1, 4, 8, 12, 16, 24 | Draw the curve before you measure it |
| 6 | Booked: `JOBS` = `"turn"`, `"nearest"`, `"best"` | Which rule is the fastest, and which one is the fairest? |
| 7 | Booked, `JOBS = "auction"`: write a better `bid(robot, box)` | Can you be fast **and** fair? |
| 8 | `JOBS = "nearest"`, `PATHS = "blind"`, `ONE_WAY = "old"`: 8 robots, then 8 robots with `ORDERS = 9`, then 16 robots with `ORDERS = 4` | Which sign is missing? In which runs does the hall stand still? |

If you change the program instead of using the panel, put the other values back between two experiments.

**Experiment 7:** the function `bid` in `fleet.py` gives back a number, and the lowest one wins the box. First improvement: a busy
robot says when it will be free (`robot.free_in`, in steps). This is an estimate without waiting and detours, so it is often too low.
Second improvement: an old order gets a discount (`box.age`, the steps since the box was ordered).

## What we measured

Webots R2027a. The same values always give the same run, so you should get exactly these numbers. (With the same
`ORDERS` the first twelve orders are the same in every experiment. Later ones can differ, because a new order never comes for a
shelf that is still in use. So two rules do not get exactly the same work.)

"Cells per box" is the way of all robots together, divided by the boxes that arrived. "Longest wait" counts only the boxes that
arrived. "Oldest open order" is a box that had not arrived at the end, on the list or on its way.

| Experiment (8 robots, if nothing else is said) | Boxes | Cells per box | Longest wait | Oldest open order |
| --- | --- | --- | --- | --- |
| 1. As delivered | **4**, stands still since step 30 | | | |
| 2. Signs | 156 | 25.3 | 509 | 600 |
| 3. Booked | 147 | 27.4 | 341 | 600 |
| 4. 16 robots, signs | 238 | 26.6 | 416 | 548 |
| 4. 16 robots, booked | 226 | 33.2 | 246 | 600 |
| 4. 16 robots, signs and booked | **263** | 27.9 | 468 | 521 |
| 5. Booked, 1 / 4 / 8 robots | 24 / 84 / 147 | 20.9 / 24.1 / 27.4 | | |
| 5. Booked, 12 / 16 / 24 robots | 196 / 226 / 245 | 30.1 / 33.2 / 41.9 | | |
| 6. In turn | 135 | 30.5 | **103** | **88** |
| 6. Nearest | 147 | 27.4 | 341 | 600 |
| 6. Best sum | 148 | 27.0 | 494 | 600 |
| 7. Auction, bid as delivered | 146 | 27.5 | 325 | 542 |
| 8. Old signs | 156 | 25.4 | 491 | 600 |
| 8. Old signs, `ORDERS = 9` | **39**, stands still since step 176 | | | |
| 8. Old signs, 16 robots | **46**, stands still since step 140 | | | |

One list of orders is one test. We also calculated 100 lists (`ORDERS` from 1 to 100) with 8 robots, without the 3D world:

| 8 robots | Lists in which the hall stands still |
| --- | --- |
| No signs, not booked | 100 of 100 |
| Old signs | 41 of 100 |
| Signs | 0 of 100 |
| Booked | 0 of 100 |

**What to take away**

- As delivered, every robot follows a reasonable rule, and the hall stands still after 30 steps. Two robots that wait politely for each other wait for ever.
- With eight robots, complete signs bring a few boxes more than bookings: 150 and 144 on average of 100 lists. The signs make
  some ways longer, but no robot has to drive around another one.
- One missing sign is enough to stop the hall, and a test can pass by luck. The first run of experiment 8 looks perfect,
  and the same five arrows are missing.
- From about 16 robots on, more robots mostly drive detours. The five packing tables limit the number of boxes.
- "Nearest" and "best sum" deliver almost the same number, because usually only one robot becomes free at a time.
  They differ in fairness. "Nearest" can forget a box at the back for the whole test.

## What the simulation leaves out

- There are no wheels and no physics. The program moves the robots from cell to cell. The subject is planning.
- The plan knows only cells. When one robot follows another one round a corner, the two boxes overlap a little in the picture. A
  planner for real robots keeps more distance.
- The hall counts as standing still only if no robot moves. Sometimes two robots block each other and the rest goes on working. The
  panel shows them in the column "Robots that block each other".
- No robot is ever late. Real robots are, and then a plan with exact times breaks (see the slide "The plan is perfect, the floor is not").
- All goals lie beside the road, and every robot has its own parking place. In a hall with goals inside the aisles, booking one
  robot after the other can fail.

## Going further

- Read the class `Booking` in `tools.py`. The search in space and time has less than 30 lines.
- Add a rule to `Fleet.move`, only for this simulation: a robot that has waited for 10 steps in `"blind"` mode drives to a free cell
  beside it, waits there for 5 steps, and goes on. Does it save the hall? Test ten values of `ORDERS`.
- Take away two packing tables (`STATIONS` in `tools.py`). How many robots are useful now?

## Solutions

**Experiment 7.** Two bids that we tried, with 8 robots and booked cells:

| Bid | Boxes | Longest wait | Oldest open order |
| --- | --- | --- | --- |
| `robot.free_in + steps(robot.free_at, box.shelf)` | 148 | 428 | 600 |
| the same, minus `0.1 * box.age` | 143 | 169 | **138** |

The first bid is about as fast as the delivered one, and one box still waits for the whole test. The small discount costs a few
boxes and saves the forgotten one. With a larger discount the bid becomes more and more like "in turn".

**Experiment 8.** The hall stands still in the second and the third run. In all three runs the same arrows are missing: between the
middle row and the row above it, in every aisle and in the lane at the tables. There two robots can meet face to face. The rule is the function `one_way_ok` in `tools.py`.

---
World and program written for this course. You may change and reuse them freely.
