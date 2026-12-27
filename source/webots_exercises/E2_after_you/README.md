# E2: After you

Introduction to Robotics, exercise for lecture E2. Not collected, not graded.

A cart brings books through a library corridor, 28 m long and 3.4 m wide. On its way it meets five people.
You decide how polite it is, and you find out what politeness costs.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guess down now.

As delivered the cart plans without discomfort (`POLITE = 0`): it avoids collisions, and for the rest people are boxes. It has four meetings:
**1** somebody comes towards the cart, **2** somebody reads at the shelf, **3** two people talk, **4** somebody walks slowly ahead of it.
Each meeting starts with 10 points for comfort. Which one gets the fewest points, and why?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/after_you.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The orange dots on the floor show where the cart wants to go. No dots: it wants to stop. A yellow ring appears
   around a person when the cart is closer than 60 cm. After about 30 seconds the console prints a table with points for comfort.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the values and press **Run with these values**.
- **This run:** the corridor from above, and the distance to the nearest person.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/library_cart/library_cart.py`. The five values at the top are the same as in the panel. You can also
change the values there: save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The buttons of the experiments set all five values. Your function `discomfort` stays as it is in the file, so put the old one back
before you repeat the experiments 1 to 5.

## How the cart decides

About five times per second the cart tries 27 lanes and 5 speeds, looks 6 seconds into the future, and takes the way with the lowest
cost. If every way ends in a collision, it keeps its lane and brakes. It uses the slower speed as soon as somebody is closer than 1.4 m.

    cost = lost metres + POLITE x discomfort of all people
           + small prices for zigzag, for leaving the middle, and for passing on the side that `SIDE` does not name

`ANNOUNCE` is measured along the corridor: people who are farther ahead do not count yet. The cart gives no signal. It only turns
earlier or later. A person counts from the next plan on, so a little later than the number says. In our runs the first plan with the first person
came at 4.6 m with `ANNOUNCE = 5.0`, at 3.8 m with `4.0` and at 1.7 m with `2.0`.

`discomfort(gap, ahead, left, speed)` is yours. It says how unpleasant the cart is for one person at one moment.

## How comfort is measured

Every situation starts with 10 points. The two people who talk are one situation. Points are lost for these reasons:

| Reason | Points lost |
| --- | --- |
| Closer than 60 cm | 1 per 10 cm, at most 5 |
| Faster than 0.5 m/s while closer than 1 m (the fastest moment counts) | 4 per m/s, at most 2 |
| A person steps aside by more than 30 cm | 1 |
| A person cannot walk forward for more than 0.2 s (a step to the side is still possible) | 2 |
| Drives between two people who talk | 3 |
| The cart never reaches this situation | all 10 |

The comfort is the average of the four situations. So it also counts whether the cart gets there: a cart that stands still is no polite cart here.
The two limits for the distance are different: closeness costs points from 60 cm on, speed from 1 m on. An example, the first person in
experiment 1: 20 cm is 40 cm too close, that is 4 points. The cart drives at 1 m/s, 2 points. The person steps aside, 1 point.
About 3 of 10 points are left.

These points are **invented for this exercise**. They follow the ideas of the lecture, but nobody asked real people. They say nothing about safety.
The last experiment is about exactly this.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (`POLITE = 0`) | The cart plans without discomfort. Which meeting gets the fewest points? |
| 2 | `POLITE = 1`, then `3`, then `10` | How many seconds does politeness cost? What happens at 10? |
| 3 | `POLITE = 10` and `EXCUSE_ME = True` | Who solves the problem now? |
| 4 | `POLITE = 1`, `ANNOUNCE = 8.0`, then `5.0`, then `2.0` | What does a late decision cost the first person? |
| 5 | `POLITE = 1`, `ANNOUNCE = 4.0`, `SIDE = "right"`, then `"left"`. Then `"left"` with `ANNOUNCE = 8.0` | What will the first person do? |
| 6 | Write your own `discomfort`, with `POLITE = 2` | Can you get 8.9 points or more, and does the cart still arrive? Do the points agree with what you see? |

For experiment 6 you can start with this idea: a slow cart is less unpleasant than a fast one, and people need more room.
Put these two lines in place of the last two lines of `discomfort`:

    room = 1.5 * PERSONAL_SPACE * (1.3 if ahead > 0 else 1.0)
    return max(0, 1 - gap / room) * 1.5 * speed ** 2

## What we measured

Webots R2027a. The people follow fixed rules without chance, so you should get the same numbers.

| Experiment | Comfort | First person | Smallest distance | Time | Remark |
| --- | --- | --- | --- | --- | --- |
| 1. `POLITE = 0` | 4.3 | 3.0 | 12 cm | 29.4 s | The first person has to step aside |
| 2. `POLITE = 1` | **8.3** | 8.0 | 52 cm | 30.1 s | 0.7 seconds more, nearly double the points |
| 2. `POLITE = 3` | 8.3 | 8.0 | 52 cm | 31.3 s | Slower, but not better |
| 2. `POLITE = 10` | 6.5 | 8.0 | 78 cm | never | Stands in front of the two people who talk, at 17.0 m |
| 3. `POLITE = 10`, asks | 8.2 | 8.0 | 59 cm | 34.8 s | The two people make room, and the cart passes |
| 4. `ANNOUNCE = 8.0` | 8.3 | **8.0** | 52 cm | 30.1 s | The same as `POLITE = 1` above |
| 4. `ANNOUNCE = 5.0` | 7.6 | **7.0** | 52 cm | 29.5 s | The first person steps aside |
| 4. `ANNOUNCE = 2.0` | 6.8 | **4.9** | 39 cm | 29.6 s | The cart comes much closer |
| 5. Right, `ANNOUNCE = 4.0` | 8.1 | 7.0 | 52 cm | 30.5 s | |
| 5. Left, `ANNOUNCE = 4.0` | 6.4 | **0.3** | 13 cm | 31.6 s | Both step to the same side, and the person cannot walk forward |
| 5. Left, `ANNOUNCE = 8.0` | 7.1 | 5.3 | 33 cm | 30.3 s | Better, but still worse than the right side |
| 6. The given function, `POLITE = 2` | 8.3 | 8.0 | 52 cm | 30.6 s | To compare |
| 6. The function above, `POLITE = 2` | 8.8 | 8.0 | 53 cm | 30.9 s | More room for the reader at the shelf |

Measured on 27 December 2026. A limit in such points makes jumps. With `ANNOUNCE = 5.0` the cart passes the last person at full speed
with a distance of just under one metre, and this costs two points in this situation. With 1 mm more the comfort would be 8.1. In the last run of
experiment 5 it is 1 cm (7.1 instead of 7.6), with `ANNOUNCE = 2.0` it is 8 cm. A drive ends when the front of
the cart reaches the end of the corridor, or when it stands still for 20 seconds.

**What to take away**

- **Experiment 1.** Nobody is touched in this run, and still the drive is not pleasant. Comfort and safety are two different goals. And one run
  without a contact is no proof of safety: a real cart that passes people at 1 m/s with a gap of 12 cm has no time to stop.
- **Experiment 2.** With a very high price, every way past the two people is more expensive than standing still.
  Nothing around it changes any more, so it would stand there for ever. Researchers call this the *freezing robot problem*.
- **Experiment 3.** The planner calculates that people go on as they do now. It leaves out that they can make room. In this run half a
  step of the two people was enough.
- **Experiment 5.** The first person keeps to the right by habit. If the cart decides late *and* goes to the left, both go to the same
  side, and the person steps sideways and comes no step forward. With the opposite habit, right and left change places. The early run on the left is better, but not as good as the right side.
  Here the habit is not the reason: the reader at the shelf stands on the left, too, and the cart keeps away from both. Without the
  reader the first person gives 8.0 points.
- Politeness is cheap if it comes early, and it is expensive if it is exaggerated.

## What the simulation leaves out

- The people are very simple programs. The walker goes to one side when the cart is closer than 3.6 m and in the way. When the
  cart is directly in the way and closer than about 1 m, the walker makes no step forward but may still step to the side. The reader and the two people who talk move only when the cart asks, and then always. The slow walker
  does not react at all. Real people look at their phones, change their minds, and perhaps cannot make room.
- The program calculates with circles: 28 cm for the cart and 25 cm for a person. A hand that is stretched out can reach out of
  its circle.
- The brake in the program is a simple rule for this simulation and no protective device. Never try this program with a real machine near people.
  A real cart needs a risk assessment and a separate, tested safety function that stops it in time (lecture E3). An emergency stop comes in addition.
- The cart knows exactly where everybody is. A real robot has to find people with cameras or laser scanners first.
- The cart is moved like a figure on a board: its wheels do not slip, and it has no motors in the simulation.
- To find out how people really feel, you have to ask them. Topic E2.6 shows how.

## Going further

- Give the reader at the shelf a different discomfort than the person who walks. Both arrive in the same function. What is missing?
- Change the people in `make_people()` in `tools.py`: let the walker come at 1.8 m/s, or move the reader to `y = 0.8`. Which value of
  `POLITE` is good now?
- Make the people unpredictable: let the walker keep to the right in 80% of the runs (`habit=1`) and to the left in the others
  (`habit=-1`). How many runs do you need before you trust the average?

---
World and program written for this course. You may change and reuse them freely.
