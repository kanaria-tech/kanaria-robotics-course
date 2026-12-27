# C6, part 1: Room service with obstacles

Introduction to Robotics, exercise for lecture C6, part 1. Not collected, not graded.

A robot brings orders to the hotel rooms 201, 202 and 203 and drives back to the reception.
A **behaviour tree** decides what it does. The tree that you get works on a perfect day.
Then you switch on the faults, one after the other, and repair the tree.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guesses down now.

The first evening is a perfect one. To room 203 and back the robot has 16 metres to drive, at 0.8 m/s. In each of the three rooms the guest
opens after 2 seconds, and handing over takes 1 second.

1. After how many seconds is the robot back at the reception?
2. The program is a tree of 14 nodes. How many of them are asked in one single moment: one, a few, or all?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other packages.
2. In Webots: File > Open World, then choose `worlds/room_service.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A board in Webots shows the tree live: orange = running, green = success, red = failure,
   black = stopped before it was ready, grey = not asked yet. A full disc is an answer from this moment, a ring is an older answer.
   If the board covers a part of the hotel, drag it to the side with the mouse. At the end the console prints one line with the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose a fault and the ideas of our tree, and press **Run with these values**.
- **This run:** the hotel from above, the battery, and how much of the battery the way home needs.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time. Some evenings are long.

## Your tree and our tree

You write your tree in `controllers/hotel/hotel.py`: change it, save the file, then press **Run: your tree** in the panel.
The three values at the top are the same as in the panel. The panel replaces them only until you close Webots, and it never changes your file.

| Value | Meaning |
| --- | --- |
| `FAULT` | what goes wrong on this evening |
| `IDEAS` | `[]`: your tree. With one or more of `"plan B"`, `"note"`, `"battery"`, `"done"`, `"laser"`: our tree with these ideas |
| `PATIENCE` | seconds, for your own `Timeout(PATIENCE, ...)` and for our tree |

Our tree stands in `our_trees.py`. Try it yourself first. Without programming you can do all experiments with our tree.

| FAULT | What happens |
| --- | --- |
| `"cart"` | A cleaning cart stands in the left corridor |
| `"asleep"` | The guest in room 202 does not open |
| `"battery"` | The robot starts with 42%. Each metre costs 3% |
| `"laser"` | The cart is there **and** the laser becomes silent after 1.5 seconds. No new data looks like a free corridor |
| `"all"` | Everything on one evening |

## Your building blocks

| Node | Meaning |
| --- | --- |
| `Sequence(a, b, c)` | One after the other. The first failure ends it. Remembers where it was |
| `Fallback(a, b, c)` | Try a, else b, else c. The first success ends it. Remembers where it was |
| `ReactiveSequence(a, b)` | Like Sequence, but it begins again on the left at every tick. So a can interrupt b |
| `Timeout(PATIENCE, a)` | Like a, but after `PATIENCE` seconds (10 as delivered) the answer is failure |
| `Do(hotel.drive_to, 201, "long")` | An action. First the function, then its arguments |
| `Check(hotel.battery_ok)` | A question, answered at once |

Actions: `drive_to(place, way)` with the ways `"short"` and `"long"`, `knock_and_wait(room)`, `hand_over(room)` (only through an open door),
`leave_note(room)`, `charge()` (only at the reception), `slow_down()`.
Questions: `done(room)` (has the room got its order, or a note?), `battery_ok()`, `laser_ok()`.

## Six experiments

Before you run anything, write down for each fault what you expect from the tree as delivered: how many orders arrive, and how does it end?
Then run it first with this tree.

| No. | Fault | Your task | Our tree: `IDEAS` |
| --- | --- | --- | --- |
| 1 | `"cart"` | The corridor is a ring. Give the robot a plan B for every drive, also for the way home | `["plan B"]` |
| 2 | `"asleep"` | Patience must have an end. A note is better than nothing | `["plan B", "note"]` |
| 3 | `"battery"` | Build a guard: is the battery good? Otherwise go home and charge. Where must it stand in the tree, and which kind of sequence do you need? | `["plan B", "note", "battery"]` |
| 4 | `"battery"` | Look at the end of the line: "Knocked". One guest is woken twice. Why? Repair it with one question | the same and `"done"` |
| 5 | `"laser"` | First try only your plan B from experiment 1. Why does it not help? Then add a second guard | `["plan B"]`, `["laser"]`, then both |
| 6 | `"all"`, then `"none"` | Everything together. And does your large tree still work on a perfect day? | all five |

Draw the tree on paper before you write it. Change one thing at a time.

## What we measured

Webots R2027a. Your numbers can differ by a second, because the laser has a little noise.

| Experiment | Tree | How it ends | Orders | Notes | Battery | Knocked |
| --- | --- | --- | --- | --- | --- | --- |
| Perfect day | as delivered | at the reception after 32 s | 3 | 0 | 51% | everybody once |
| 1. Cart | as delivered | gives up after 5 s | 0 | 0 | 95% | nowhere |
| 1. Cart | plan B | at the reception after 50 s | **3** | 0 | 18% | everybody once |
| 2. Asleep | as delivered | still waiting after 180 s | 1 | 0 | 80% | 201 and 202 |
| 2. Asleep | and a note | at the reception after 39 s | **2** | 1 | 51% | everybody once |
| 3. Battery | as delivered | **battery empty** after 29 s, in the corridor | 3 | 0 | 0% | everybody once |
| 3. Battery | and a guard | at the reception after 60 s | 3 | 0 | 51% | **201 twice** |
| 4. Battery | and "already done?" | at the reception after 57 s | **3** | 0 | 51% | everybody once |
| 5. Laser | as delivered, or with plan B | **crash** after 3 s | 0 | 0 | 94% | nowhere |
| 5. Laser | only the laser guard | gives up after 5 s | 0 | 0 | 94% | nowhere |
| 5. Laser | plan B and the laser guard | at the reception after 104 s | **3** | 0 | 16% | everybody once |
| 6. All | as delivered | crash after 3 s | 0 | 0 | 36% | nowhere |
| 6. All | all five ideas | at the reception after 145 s | **2** | 1 | 27% | everybody once |
| 6. Perfect day | all five ideas | at the reception after 32 s | 3 | 0 | 51% | everybody once |

- **The two guesses.** The perfect evening takes about 32 seconds: 20 for driving, 9 at the doors, and the rest for turning. In each tick between 2 and 5 of the
  14 nodes are asked. A finished child is not asked again, and a child further to the right has to wait.
- **Experiment 1.** The robot waits 3 seconds in front of the cart, then `drive_to` answers "failure". A Sequence gives up, a Fallback tries the next child.
- **Experiment 3.** Three orders and still a bad evening: the robot does not come home. A guard in a normal Sequence is asked only once, at the start, when
  the battery is still good. We tried it: the battery is empty after 29 s, as before. The ReactiveSequence asks at every tick.
- **Experiment 4.** The guard interrupts the work, and the Sequence forgets where it was. So it begins again with room 201.
- **Experiment 5.** The silent laser never says that something is in the way. So `drive_to` never answers "failure", and plan B is never asked. The guard alone
  is not enough, either: the robot drives slowly, touches the cart gently, and then the tree has no other way. It needs both.
  With all five ideas the result is the same.
- **Experiment 6.** The robot needs 4.5 times as long as on a perfect day and is at home at the end. On a perfect day the guards cost no time.

**What to take away.**

- Failure is not an accident. It is an answer, and the node above can do something with it.
- Plan B is worthless if nobody notices that plan A has failed. The silent laser never said "failure".
- Do not ask "have I done this step?". Ask "is it true?". Then the tree finds its place again after every interruption.
- A slow robot with 3 orders is better than a fast one with none.

## What the simulation leaves out

- The robot is moved along the ring by the program. It always knows exactly where it is, and it has no motors that can fail.
  This exercise is about decisions, not about driving.
- After a failure the robot remembers that the cart is there (`cart_known`). A real robot would keep this in its map
  and look again after some time.
- The laser itself goes on. The library of the exercise ignores it from this moment and counts the seconds since the last scan. On a real robot your program
  has to do this itself: it writes down with its own clock when a scan arrives. (The time stamp in the message answers another question: how old is the measurement?)
- The battery is much too small, and charging is much too fast. Otherwise you would have to wait for an hour.
- At 0.3 m/s we let the bumper be enough: the robot touches the cart, stops, and the program puts it back by 5 cm. This is allowed here only because
  nobody is in the corridor. A low speed alone protects nobody. Among people a robot with a silent laser stops and calls for help.
- The guards of this tree, the time limit and the bumper are ordinary software. They do not protect people. For this a robot needs a safety function that
  works without this program. Lecture E3 is about this.

## Going further

- `PATIENCE` = 1 on a perfect day, with our tree and the ideas "plan B" and "note": how many orders arrive, and what does the tree say about its evening?
  Is that a success?
- After the guest of 202 gets a note, let the robot try once more at the end of the evening. `done(202)` is true after a note, too,
  so you need another question.
- How long may the patience be, so that the robot is still at home before the evening `"all"` ends after 180 seconds?
- Invent a sixth fault in `tools.py`, for example a door that closes too early, and give it to your neighbour.
- Read `trees.py`. It has about 100 lines. Then look at BehaviorTree.CPP or py_trees and find the same nodes there.

## One possible tree

This is our tree with all five ideas. Try it yourself first.

```python
def go(place):
    return Fallback(Do(hotel.drive_to, place, "short"), Do(hotel.drive_to, place, "long"))


def order(room):
    return Fallback(Check(hotel.done, room), Sequence(
        go(room),
        Fallback(
            Sequence(Timeout(PATIENCE, Do(hotel.knock_and_wait, room)), Do(hotel.hand_over, room)),
            Do(hotel.leave_note, room))))


work = Sequence(order(201), order(202), order(203), go("reception"))

tree = ReactiveSequence(
    Fallback(Check(hotel.laser_ok), Do(hotel.slow_down)),
    Fallback(Check(hotel.battery_ok), Sequence(go("reception"), Do(hotel.charge))),
    work)
```

---
World and program written for this course. You may change and reuse them freely.
