# D2, part 2: Stay on the road

Introduction to Robotics, exercise for lecture D2, part 2. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is the first run of experiment 1, so write your guess down now.

A teacher drives one perfect lap of 22.4 seconds. The learner stores 448 pictures, each one with the steering of the teacher. Then it drives alone,
in ten exams of 10 seconds. In every exam somebody turns the car three times, by 28 to 42 degrees. If the car leaves the road, the exam is lost.

1. How many of the ten exams does the learner pass?
2. After the car was turned: does the learner drive back to the middle of the road?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/young_driver.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. For 22 seconds a **teacher** drives one lap. The learner only watches: it stores what the camera sees and
   how the teacher steers. Then the learner drives alone, in ten exams of 10 seconds on different parts of the road. In every exam somebody
   turns the car three times. If the car leaves the road, the exam is over.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

One run takes about two minutes. **Fast** at the top of the panel makes it much shorter.

The teacher knows the exact place of the car (GPS and compass). The learner sees **16 pixels**: one row of a camera that looks at the ground about
31 cm ahead. Its whole intelligence is a list: "Which stored pictures look most like this one? What did the teacher do there?" It takes the three most
similar pictures and steers with the average of the three answers. The screen in the 3D view shows what it sees now, and the most similar memory.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the road from above with the way of the teacher (violet) and of the learner (teal). An orange circle marks a place where the car left the
  road. Below: the distance from the middle of the road. At 17 cm the road ends. The first 1.6 seconds of each drive of the learner are not drawn.
- **Results:** every finished run becomes a line of the table. You can download the table.

The program is `controllers/young_driver/young_driver.py`. The eight values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The learner itself is the function `learner`, five lines long.

## Six experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing (`KICK = 35`), then `KICK = 0` | Is copying easy as long as nothing happens? |
| 2 | `LAPS = 3` | Three times as many pictures. Does it drive better? |
| 3 | `CORRECTIONS = 1`, then `3` | The learner drives, and the teacher only says what would have been right. What changes? |
| 4 | `WOBBLE = 0.5` | Somebody disturbs the teacher during the lap. A better or a worse lesson? |
| 5 | `TRIALS = 100`: as delivered, `LAPS = 3`, `CORRECTIONS = 3`, `WOBBLE = 0.5` | How far is the result from the one with ten exams? |
| 6 | `TRIALS = 100`, `CORRECTIONS = 3`, `KICK = 50`, then also `PRACTICE_KICK = 50` | Is it still good when the exam is harder than the practice? |

Every experiment begins again with the values of the file. If you change the program, set the other values back.

The exams have their own random numbers. So with the same `SEED` and the same `KICK` every learner gets exactly the same exams, and the first ten of
100 exams are the ten exams from before. Another `KICK` keeps the starting places and the directions, but it changes the angles of the pushes. This
makes a fair comparison easy: the program prints which exams a learner has lost. Exams that both learners pass, or both lose, say nothing. Count the
exams that only one of the two has passed.

`SEED` also changes the disturbance of the teacher and the pushes in the rounds of corrections. So there another `SEED` also makes another learner.

## What we measured

Webots R2027a on a Mac, `SEED = 1`. In brackets: the range in which the true rate probably is, for places and pushes like these (95%, Wilson interval,
an approximation). Last column: 100 exams with ten values of `SEED` (1 to 10); the one with `SEED = 1` is also the column before. On another computer
single results can differ a little.

| Settings | 10 exams | 100 exams | 100 exams, ten SEEDs |
| --- | --- | --- | --- |
| 1. `KICK = 0`, no pushes | 10 of 10 (72 to 100%) | 100 of 100 (96 to 100%) |  |
| As delivered: 1 lap, 448 pictures | 8 of 10 (49 to 94%) | 52 of 100 (42 to 62%) | 45 to 59, mean 51 |
| 2. `LAPS = 3`, 1,344 pictures | 7 of 10 (40 to 89%) | 51 of 100 (41 to 61%) | 43 to 58, mean 50 |
| 3. `CORRECTIONS = 1`, 848 pictures | 9 of 10 (60 to 98%) | 72 of 100 (63 to 80%) | 72 to 99, mean 94 |
| 3. `CORRECTIONS = 3`, 1,648 pictures | 10 of 10 (72 to 100%) | 100 of 100 (96 to 100%) | 92 to 100, mean 96 |
| 4. `WOBBLE = 0.5`, 448 pictures | 10 of 10 (72 to 100%) | 97 of 100 (92 to 99%) | 91 to 99, mean 96 |
| 6. `CORRECTIONS = 3`, `KICK = 50` | 9 of 10 (60 to 98%) | 65 of 100 (55 to 74%) | 48 to 92, mean 79 |
| 6. The same, also `PRACTICE_KICK = 50` | 10 of 10 (72 to 100%) | 84 of 100 (76 to 90%) | 69 to 89, mean 81 |
| `LAPS = 3` and `WOBBLE = 0.5` | 10 of 10 (72 to 100%) | 100 of 100 (96 to 100%) | 94 to 100, mean 97 |

**Ten exams are nearly nothing.** The learner as delivered passes 8 of 10, and it looks as if copying works well. This is luck: we took a set of pushes
that shows it. With twenty sets of ten exams (`SEED = 1` to `20`) the **same** learner had 2 to 8 of 10, together 117 of 200.

**What to take away**

- A copy that has only seen perfect driving does not know the way back to the middle. As long as nothing happens, nobody notices this.
- More perfect laps do not help. The new pictures look like the old ones. In all ten sets the learner with three laps even lost one or two exams more.
- One round of corrections is enough here. Three rounds are on average hardly better, and only in 4 of the 10 sets.
- Pictures from the side of the road help. Either the learner goes there and the teacher comments (this method is called DAgger), or somebody
  disturbs the teacher, who must steer back. The disturbed lap has the same number of pictures as the perfect one.
- A learner is as good as its practice. With pushes of 50° in the exams it gets worse, and the result depends much more on luck (48 to 92).
- Does harder practice help? With `SEED = 1` it looks so: 84 instead of 65 of 100. But over ten sets the averages are 81 and 79, and harder practice
  was better in only 4 of them. So we cannot say that it helps. Even 100 exams can deceive, if one looks at one learner only.

## What the simulation leaves out

- **Disturb a driver only in the simulation.** With `WOBBLE = 1.0` even our teacher leaves the road. On a real road nobody may shake the steering, and
  no untested learner may drive. For real cars, people use the picture of a second camera at the side instead, or they move the picture by calculation.
- "Somebody turns the car" is done by the simulation: the car is turned in one moment, by 28 to 42 degrees with
  `KICK = 35`. A real push also moves it to the side.
- The light and the grass never change, and the camera has no noise. So the most similar picture is easy to find.
- "On the road" means here: the middle of the car is less than 17 cm from the middle of the road. A wheel can already be on the grass.
- The learner compares each picture with the whole memory, 20 times per second. With hours of driving this would be too slow. Then you need a faster
  way to search, or a network.
- The teacher never makes a mistake and never gets tired. In the rounds of corrections it answers 20 times per second. For a person this is
  very hard.

## Going further

- **Another number of neighbours.** `NEIGHBOURS = 1`, 3 or 10: which is best? Decide first how many exams you need to see a difference.
- **Bad eyes.** Use only 8 of the 16 pixels in `look()` in `car.py`. When does it break?
- **A second input.** Give the learner its own last steering as a 17th number, in the lesson and in the exam. Three places in `car.py`: write
  `self.last = 0.5` at the beginning of `drive()`, `self.last = turn / 7 + 0.5` at the end of `steer()`, and add `+ [self.last]` to the list in `look()`.
  This sounds clever. Does it help? Compare exam by exam, and read about "copycat" policies.
- **The other direction.** Let the learner take its exams against the direction of the lesson. In `drive()` in `car.py`, write before the first `self.put`:
  `if now.startswith("exam"): h += pi`. Is a curve to the left the same as a curve to the right?
- **A network.** Replace the list by a small network in plain Python or numpy. Does it need fewer pictures?

---
World and program written for this course. You may change and reuse them freely.
