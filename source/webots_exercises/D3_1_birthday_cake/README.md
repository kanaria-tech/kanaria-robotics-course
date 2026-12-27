# D3, part 1: The birthday cake

Introduction to Robotics, exercise for lecture D3, part 1. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guess down now.

A small arm carries a flame and tries to light twelve candles. A program tells it the right movements, but it may write them down only roughly.
As delivered there are 16 bins for each axis, and 50 movements (one second) in each answer. One bin is 12 mm / 16 = 0.75 mm wide.
The flame may be 4 mm beside the wick. How many of the twelve candles burn after 60 seconds?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No graphics card is needed.
2. In Webots: File > Open World, then choose `worlds/birthday_cake.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A small arm carries a flame and tries to light twelve candles. The guests wait for 60 seconds.
   The display shows the cake from above on the left (orange: the flame is low, teal: it is high). On the right it shows the last answer of the
   network, as far as it was written: if the last candle begins to burn during the writing, or the time is over, the answer is "not finished". At the end the console prints a report.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the cake from above with the path of the flame, and the number of burning candles over time. Each small circle has a radius of
  4 mm: the flame has to be inside, and low. If the cake turns, the map turns with it, so the arm stays below the map only at the start.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table. The time in the table starts when
  the arm is ready: the clock at the top also counts 0.6 s before this, and 0.2 s at the end in which the arm goes up.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/candles/candles.py`. The seven values at the top are the same as in the panel, and the functions
`to_token` and `to_value` have together three lines. You can also change the values there: save the file and reload the world. The panel
replaces them only until you close Webots, and it never changes your file.

## What the "network" knows

- **The right movement for a cake that stands still.** No real network runs here. A short program calculates the movements: 50 per
  second, up to 6 mm each on each of three axes. It goes to the next candle, and goes down when it is less than 3 mm beside the wick.
- **Where the flame is**, with a typical error of 0.4 mm on each axis, as from a camera. It looks only once for each answer.
- **Not that the cake turns.** It plans as if the candles stood still.

It may write its movements down only in the way that you allow. So the mistakes that you see have only these reasons: the way of writing
(for `flow` a small random error), the time that the writing takes, a movement without a look, the small error of the camera, and in experiment 6
the turning of the cake, which the "network" does not know.

| `OUTPUT` | How the movements are written | Time for one answer |
| --- | --- | --- |
| `"bins"` | Three tokens for each movement. A token is the number of a bin | `SECONDS_PER_TOKEN` for each token |
| `"compressed"` | Each axis as a sum of waves. A token is a pair, for example `3:-7`: skip three waves, the next one has the size -7. The token `end` closes an axis | `SECONDS_PER_TOKEN` for each token |
| `"flow"` | No tokens. A very small error (0.05 mm) is added to the right movements | 0.073 s if `SECONDS_PER_TOKEN` is above 0, for every length |

**When does a candle burn?** The program checks the flame every 0.02 seconds. The next candle in the row burns when the flame is less than 4 mm beside
its wick and less than 3 mm above it at six checks in a row. Checks while the arm waits count, too. A **failed try** means: the flame was less than
3 mm above the wicks, no candle began to burn, and then it was more than 10 mm above the wicks again.

## Seven experiments

Every line starts from the values as delivered. The numbers are the same as in the panel.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | `BINS = 16` (as delivered), then `24`, `32`, `256`, and at last `15` | One bin is less than 1 mm wide. Can 16 bins fail? |
| 2 | `BINS = 4` with `CHUNK = 10`, then with `CHUNK = 1` | Only four bins. Can that be enough? |
| 3 | `BINS = 256` with `LARGEST = 60.0`, then with `LARGEST = 120.0` | One demonstration had a jump of 120 mm, and the bins must cover it. What does a wider range change? |
| 4 | `BINS = 256`, `SECONDS_PER_TOKEN = 0.02`, with `CHUNK = 50`, then `10` and `1` | For how much of the time does the arm stand still? |
| 5 | `CHUNK = 50`, `SECONDS_PER_TOKEN = 0.02` with `OUTPUT = "compressed"`, then with `OUTPUT = "flow"` | Which one is faster, and why? |
| 6 | `OUTPUT = "flow"`, `SECONDS_PER_TOKEN = 0.02`, `CAKE_SPEED = 6`, with `CHUNK = 1`, then `5`, `10`, `25` and `50` | A candle moves 9 mm in one second. Look often, or look rarely? |
| 7 | Your own change of the program: ask for 50 movements, use only the first 10, and look again | Can one have both? |

For experiment 7 change `party.execute(chunk, tokens)` in `candles.py` to `party.execute(chunk[:10], tokens)` and save the file. Run experiment 6
with 50 movements again. Then change the line back, or all your later runs use only 10 movements.

## What we measured

Webots R2027a, with the random numbers of the file (`SEED = 3`). Each line is one run, and not every one is typical: compare the 24.0 s of 15 bins
with the 1,000 runs below. For the small errors of `flow` we picked random numbers that give typical runs. "Waited" is the time in which the arm stood still because the network was writing.

| Experiment | Candles | Time | Waited | Failed tries | Tokens |
| --- | --- | --- | --- | --- | --- |
| 1. 16 bins, as delivered | **0 of 12** | 60 s | 0 | 86 | 9,000 |
| 1. 24 bins | 12 | 20.9 s | 0 | 22 | 3,150 |
| 1. 32 bins | 12 | 6.9 s | 0 | 1 | 1,050 |
| 1. 256 bins | 12 | 6.6 s | 0 | 0 | 1,050 |
| 1. 15 bins | **12** | 24.0 s | 0 | 33 | 3,600 |
| 2. 4 bins, 10 movements | 0 | 60 s | 0 | 170 | 9,000 |
| 2. 4 bins, 1 movement | **12** | 7.2 s | 0 | 0 | 1,086 |
| 3. 256 bins, from -60 to +60 mm | 12 | 10.3 s | 0 | 7 | 1,650 |
| 3. 256 bins, from -120 to +120 mm | **0** | 60 s | 0 | 118 | 9,000 |
| 4. Slow writing, 50 / 10 / 1 movements | 12 | 27.6 / 29.5 / 23.1 s | 21.0 / 22.2 / 17.4 s | 0 / 2 / 0 | 1,050 / 1,110 / 868 |
| 5. Compressed | 12 | 22.3 s | 14.1 s | 2 | 705 |
| 5. Flow | 12 | 7.2 s | 0.6 s | 0 | 0 |

Experiment 6, the turning cake:

| `CHUNK` | 1 | 5 | 10 | 25 | 50 |
| --- | --- | --- | --- | --- | --- |
| Candles | **1** | 12 | 12 | 12 | 12 |
| Time | 60 s | 12.5 s | **10.4 s** | 13.1 s | 33.9 s |
| Waited | 48.0 s | 5.6 s | 3.0 s | 1.8 s | 2.6 s |
| Failed tries | 3 | 0 | 1 | 10 | 50 |

**How much of this is luck?** The error of the camera is random. So we repeated the program 1,000 times for each line,
with `SEED` from 1 to 1,000 (without Webots: nothing here has a mass, so a clock is enough). The table gives the median time, and in brackets the
range of the middle 90% of the runs.

| Setting | Runs with all twelve candles | Time |
| --- | --- | --- |
| 9 bins | 36% | |
| 15 bins | **100%** | 13 s (9 to 20 s) |
| 16 bins | **7%**, and in 53% no candle at all | |
| 17 bins | 100% | 9 s (7 to 12 s) |
| 24 bins | 99% | 18 s (11 to 36 s) |
| 32 bins | 100% | 6.9 s (6.9 to 9.2 s) |
| 256 bins | 100% | 6.6 s (6.5 to 7.6 s) |
| 256 bins, from -120 to +120 mm | 1% | |
| Slow writing, 50 movements | 100% | 27.6 s (27.5 to 31.6 s) |
| Compressed, 50 movements | 100% | 21.6 s (18.3 to 27.5 s) |
| Flow, 50 movements | 100% | 7.2 s (7.1 to 8.9 s) |
| Turning cake, 10 movements | 100% | 10.3 s (9.8 to 11.0 s) |
| Turning cake, 25 movements | 100% | 12.0 s (9.7 to 14.9 s) |
| Turning cake, 50 movements | 93% | 37 s (17 to 60 s) |
| Turning cake, the first 10 of 50 (experiment 7) | 100% | the same as with 10 movements |

- **Experiment 1.** The middle of a bin is at most 0.375 mm wrong. But 50 movements are added up before the network looks again, and
  16 bins have no bin for "stand still". On each axis a movement of zero becomes +0.375 mm, and 50 of them are 19 mm.
  15 bins are coarser, but the bin in the middle means 0. A robot must be able to say: do nothing.
- **Experiment 2.** With a look after every movement the errors do not add up, and even four bins are enough. A new look lets the arm correct its
  old errors. Two movements per answer also work (11.8 s), three do not.
- **Experiment 3.** 256 bins from -120 to +120 mm are 0.94 mm wide. Between -6 and +6 mm only 14 of them are left. Real systems therefore often
  ignore the most extreme one percent of the data on each side.
- **Experiment 4.** A long answer needs fewer looks, but not fewer tokens. Three quarters of the time go into writing.
- **Experiment 5.** Most waves have the size 0 and are skipped, so a second of movement needs about 80 tokens instead of 150.
  With flow, one answer takes 0.08 s (the simulation goes in steps of 0.02 s), for one movement as for fifty. So in this model a long answer costs no more time than a short one.
- **Experiment 6.** Long answers are blind: after one second the candle is 9 mm further. With one movement per answer the arm stands still
  0.08 s out of every 0.10 s. The flame stays about 3 mm behind its candle, and it goes down only when it is closer than that. Between the two
  lies a good length, and it depends on the speed of the cake. Of our five lengths, 25 movements were fastest at 3° per second (8 s). At 9° per second
  5 and 10 movements both took about 15 s, but with 10 there were more failed tries (7 instead of 1).
- **Experiment 7.** The same as with 10 movements: the network calculates the same first ten, and here an answer takes the same time for every length.
  Real networks are trained for one fixed length. So a robot throws the end of the answer away and looks again.

**What to take away.** A robot model has to choose how to write a movement: how fine, how many at once, in which form.
These choices decided between twelve candles and none, although the "network" knew the same in all runs.

## What the simulation leaves out

- A real network is wrong much more often, and for other reasons. Here you change one reason at a time.
- 0.02 s for a token is close to what the authors of OpenVLA report (7 tokens, about 6 answers per second on a graphics card from 2022).
  0.073 s for an answer is the number in the report on π0. Newer computers are faster.
- The real method for compressed movements, FAST, learns from data which groups of numbers it joins to one token. Our pairs are a simple
  version of this. In 1,000 runs with 50 movements we counted 108 different pairs. A real system also needs a way to write a pair that it never saw in training.
- The program checks the place that it commanded. There is no real camera, no heat and no contact with the cake.
- The arm goes exactly where the program says, and it stands still at once. A real arm swings, and stopping after each movement costs time.
- **Do not repeat this experiment with a real flame**, not even with a small arm. Without a flame the rule of the course holds as well: a program
  or a network of your own protects nobody. While it moves a real arm, nobody is within reach, and speed, force and space are limited. An
  emergency stop is an additional measure and replaces none of this (lecture E3). Before anybody touches the arm: arm down on a support, power
  disconnected, checked. An emergency stop is not enough.

## Going further

- Change `to_token` and `to_value` so that small movements get fine bins and large movements get coarse bins (audio engineers call this
  mu-law). With x = value / `LARGEST`, cut y = sign(x) · ln(1 + μ·|x|) / ln(1 + μ) into bins instead of x. The way back is
  x = sign(y) · ((1 + μ)^|y| - 1) / μ. Start with μ = 10. How many bins do you need now, with ten different values of `SEED`?
- `BINS = 9` looks good with `SEED = 3`. Try ten other random numbers. How many runs do you need before you believe a result?
- Let `network` in `tools.py` know that the cake turns. Take the values of experiment 6 (`flow`): there an answer takes 0.08 s, and
  movement number k (1, 2, 3 ...) ends `0.08 + 0.02 * k` seconds after the look. `self.time()` is the time of the look, `self.speed` the speed of
  the cake in radians per second, and `candle(i, turn)` gives the place of a candle from the centre of the cake after a turn in radians.
  So calculate the places of the wicks again for every movement. Which length of the answers is best then? To check yourself: with 50 movements our
  median time in ten runs went down from 34 s to 8 s, and with one movement the arm still failed. Why? (With `bins` the time for the writing is
  different: `3 * length * SECONDS_PER_TOKEN`.)

---
World and program written for this course. You may change and reuse them freely.
