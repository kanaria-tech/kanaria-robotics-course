# C2, part 2: Trained here, used there

Introduction to Robotics, exercise for lecture C2, part 2. Not collected, not graded.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/two_worlds.wbt`. Nothing is downloaded.
3. **Predict before you press play,** because the first run starts by itself. It is experiment 1. Write down how many of the six parcels will arrive.
   Then press play. First the cart **practises**: 300 trials in a simulation of 15 lines. You see nothing of it, and it is over
   in a moment. Then it works in the **test world**, which is Webots: six parcels, from 0 to 6 kg, stop at the green line, do not touch the shelf.
   The test world plays the role of reality. It has properties that the practice world does not know.
   The board shows the position of the cart for each parcel.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press the button.
- **Your own values:** change the practice worlds and press **Run with these values**.
- **This run:** one curve for each parcel. The position goes upwards, the time to the right. The thin green lines are 5 cm before and
  behind the goal. The results of the parcels appear at the end.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table. If the window is narrow, move the table to the side to see all columns.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/deliver/deliver.py`. The five values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.
The buttons of the experiments use the delivered values for everything that they do not name, also if you have changed the file. If you work without the panel, put the delivered values back into the file before you compare with our table.

## What the cart learns, and where

The cart learns only two numbers, the gains: how strongly it pulls to the goal (`kp`) and how strongly it brakes (`kd`).

| Name | Meaning |
| --- | --- |
| `MASS` | mass of cart and parcel together in kg. The empty cart has 2 kg |
| `FRICTION` | in N, always against the movement |
| `DELAY` | in seconds, from the decision to the force |
| `MEASURE` | `True`: no training. The empty cart gets one push in the test world, and the program prints what it is like |
| `SEED` | the start number of all random numbers of the training: which gains are tried, and which practice worlds there are |

`MASS`, `FRICTION` and `DELAY` are ranges. `(2.0, 2.0)` means: always 2.0. `(2.0, 8.0)` means: in each of the 20 practice worlds
another number between 2 and 8. The gains that are best **on average over all practice worlds** win.

A drive ends after 5 s. A parcel is delivered if the cart comes closer than 5 cm to the goal within 4.9 s, stays there until the end,
and does not go beyond 1.65 m, where its front touches the shelf. The time says when the cart was more than 5 cm away for the last time.
In a practice world a crash counts as 9 s, and a cart that is too late counts as 6 s.

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing. One practice world: empty cart, no delay | How many of the six parcels arrive? |
| 2 | `MEASURE = True`: push the empty cart and look at it | How long does it take until it moves? How large is the friction? |
| 3 | Write the measured friction and delay into the practice world: `(2.0, 2.0)` and `(0.05, 0.05)` | Is it enough to know the empty cart? |
| 4 | As delivered, but `MASS = (2.0, 8.0)`: many practice worlds | And if you do not measure, but practise with many loads? |
| 5 | Both: `MASS = (2.0, 8.0)` and the measured friction and delay | The cart becomes more careful. How much longer does the empty cart need than in 3? |
| 6 | Far too much: `MASS = (1.0, 40.0)`, `FRICTION = (0.0, 10.0)`, `DELAY = (0.0, 0.3)` | Can there be too much variety? |
| 7 | As 4, with `SEED = 11`, `12`, `13`, `15` | Do five parcels arrive every time? |
| 8 | One practice world: `MASS = (8.0, 8.0)` and the measured friction and delay | Is it enough to practise with the heaviest cart? |

## What we measured

Webots R2027a. The same start number gives the same result again. "In practice" is the average over all practice worlds, with the 9 s and the 6 s
for the bad drives. "Average time" belongs to the test world and counts only the parcels that were delivered.

| Setting | In practice | In the test world | Average time |
| --- | --- | --- | --- |
| 1. One world, guessed | 0.54 s | **0 of 6**, all crash | |
| 3. One world, measured | 0.59 s | 1 of 6, the empty cart | 0.62 s |
| 4. 20 worlds, only the mass varies | 1.09 s | 5 of 6, 6 kg crashes | 1.22 s |
| 5. 20 worlds, measured and varied | 1.24 s | **6 of 6** | 1.38 s |
| 6. 20 worlds, far too much | 4.65 s | 6 of 6 | 3.48 s |
| 8. One world, the heaviest cart, measured | 1.13 s | 6 of 6 | 1.40 s |

**Experiment 2:** the cart starts to move after 50 ms. It gains 4.10 m/s in each second while it is pushed, and loses 1.00 m/s in each second afterwards.
With the 2 kg from the scale: friction 2.0 N, and the motor pushes with 10.2 N when you order 12 N.

**Experiment 7:** 3, 3, 5 and 6 parcels.

**Luck.** We repeated the training with ten other start numbers, 11 to 20:

| Experiment | Parcels delivered in the ten runs |
| --- | --- |
| 1 | 0, once 1 |
| 3 | 1, once 2 |
| 4 | 3 (four times), 4 (three times), 5 (two times), 6 (once) |
| 5 | 5 (four times), 6 (six times) |
| 6 | 6, once 4 |
| 8 | always 6 |

So five parcels in experiment 4 are a usual result, but three or four are usual, too, and "6 of 6" in experiment 5 happens in about half of the trainings.

**What to take away**

- The best result in practice was the worst one in the test world. The search also uses the mistakes of the model.
- Measuring repairs what is always the same (friction, delay). Practising with variety repairs what changes (the parcel).
- To be careful costs time: the empty cart needs 0.62 s in experiment 3 and 1.44 s in experiment 5. With far too much variety the cart becomes slow.
  There the best pair came in time in only 11 of its 20 practice worlds. It won because the average decides.
- One run says little about a training. Repeat it with other start numbers.
- Look at the curves, too, and not only at the number. In experiment 3 the empty cart "arrives", but then it trembles about 4 cm to and fro with the full force
  of the motor: the brake is too strong for a delay of 50 ms. In experiment 6 it does the same. Our rule of 5 cm does not see it, so the training does not avoid it.
  Experiment 5 was lucky here: in 80 of 200 calculated trainings its empty cart trembles, too. "6 of 6" does not mean "safe".

## What the simulation leaves out

- The test world is also a simulation. Reality has more surprises than friction, delay and a weak motor.
- A crash means that the front of the cart has reached the shelf. The impact itself is not calculated, and the shelf is only drawn.
- The friction is a simple formula: below 0.02 m/s it becomes smaller. A light practice cart with much friction (1 kg, 10 N) therefore trembles by half a millimetre.
- The cart measures its position and speed without any error, and the rail holds it. The parcel lies on it as if it were glued.
- In experiment 8 the worst case is easy to guess, because there are only two gains and one kind of parcel. For a robot with 30 joints it is not.
- 300 random trials are not a clever search. We use them because they are quick. Another search may find better gains.
- After the push of experiment 2, the program orders the motor to hold the cart. Without this active stop it would hit the shelf 0.2 s later, and without a shelf it
  would roll 2.64 m. On a real cart use a small force, a rail that is longer than the calculated way, and a firm stop at both ends. Nobody is within reach, and a
  separate protective stop works without your program. An emergency stop is an additional measure and replaces no other protection.

## Going further

Take the settings of experiment 5, and compare the start numbers 3, 6, 11, 12 and 13 before and after each change. Take each change back before the next one.

- The weak motor (10.2 N instead of 12 N) is not in the practice world. In `simulate`, multiply the force by 10.2 / 12 in the line after `waiting.pop(0)`, before the friction.
  Do more parcels arrive? (In 200 calculated trainings all six arrived 102 times without this line and 182 times with it.)
- In `tools.py`, function `train`, judge a pair of gains by its **worst** practice world and not by the average. Two places change: the sum and the comparison.
- Punish the trembling: in `simulate`, remember the largest speed of the last second. If it is above 0.05 m/s, return 2 s more. Try it with the settings of experiment 3.
- Give the cart a sense for its load, as in the lecture (way 3): push with 12 N for 0.16 s, and read the speed after 0.09 s and after 0.15 s.
  The acceleration is the difference divided by 0.06 s, and the mass is 8.2 N divided by the acceleration. Before, train one pair of gains for 2, 3, 4, 5, 6 and 8 kg
  (`train` with `mass=(3.0, 3.0)` and so on), and take the pair that fits. This is called adaptation.

---
World and program written for this course. You may change and reuse them freely.
