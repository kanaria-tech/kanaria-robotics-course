# D0: Find the cup with sixteen pixels

Introduction to Robotics, exercise for lecture D0. Not collected, not graded.

A robot hand hangs over a table with one cup. Its camera delivers one row of 16 pixels. A small program learns from examples how far the
middle of the cup is from the left edge of the table, in millimetres. You see every number that it learns.

## Before you start: a guess

The first run starts by itself, as soon as the program starts. So write your guess down now. The program learns from 400 pictures of **red**
cups. With new red cups the hand arrives about 6 mm beside the middle. How far is it from the middle of a **blue** cup, on average: about as
close, two or three times as far, or more than ten times as far?

## Start

1. You need Python 3.8 or newer (https://www.python.org) and a browser. You need no Webots, no other package and no internet.
2. Open a terminal in this folder, `webots_exercises/D0_sixteen_pixels`, and type `python3 start.py`, on Windows `py start.py`.
3. The **control panel** opens in your browser. If it does not, copy the address from the terminal.
4. To stop, press Ctrl+C in the terminal.

Without the page: `python3 start.py --once` trains once with the values in the program and prints the result.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the average miss of the hand, for the training pictures and for 200 new ones.
- **Inside the network:** your own test picture. Drag the cup, choose its colour, add a red box or a shadow. The box has its own slider.
  Below it stands every weight: orange is plus, violet is minus, a strong colour is a large weight. Point at a square to see its number.
  The program counts in units of 100 mm, so a weight of 0.4 means 40 mm for a pixel value of 1. Your picture always has the same light
  and no noise. The pictures of the program are a little less perfect.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Slow, to watch** and **Fast** at the top. At full speed most runs take between half a second and ten seconds.
  The largest one (16 neurons, 800 pictures, 1,000 rounds) took one and a half minutes on our computer.

The program is `controllers/sixteen_pixels/sixteen_pixels.py`, and you can read all of it. The nine values at the top are the
same as in the panel. The panel never changes your file.

## The little world

- The table is 320 mm wide, so one pixel shows 20 mm. Each pixel has three numbers: red, green and blue. The cup is 80 mm wide.
- The open hand is 100 mm wide, so it has 10 mm of room on each side. **At most 10 mm beside the middle:** the cup fits between the fingers.
  **From 10 to 90 mm:** a finger comes down on the cup. **Further away:** both fingers come down beside it.
  The program only compares places. It does not calculate how the hand closes, or whether the cup breaks.
- In the pictures of the program the middle of the cup is between 60 and 260 mm. The light, the colour of the cup and the noise of
  the pixels are a little different in every picture. The table always has the same colour, but light and noise change its values, too.
- **NEURONS = 0:** the 48 numbers go straight into one sum, with 48 weights and one bias.
  **NEURONS = 8:** eight neurons stand in between, and there are 401 numbers to learn.
- **SEED** is the number of the random start. Another number gives other training pictures and another order, and with neurons also other
  first weights. The same number gives exactly the same run again.

## Eight experiments

Write down your prediction before you press Run. The panel sets all values by itself. If you work in the program instead, begin each
experiment with the delivered values, and change all values of its line.

| No. | Values that are different from the delivered ones | Question |
| --- | --- | --- |
| 1 | None: 400 pictures of red cups, one sum | How far is the hand from the middle of a blue cup? |
| 2 | `CUPS = "four colours"`, first with `NEURONS = 0`, then with 8 | Can one sum find cups of every colour? |
| 3 | `ROUNDS = 20`, with `RATE = 0.0001`, 0.01 and 0.2 | What does a step that is too small do, and one that is too large? |
| 4 | `CUPS = "four colours"`, `NEURONS = 8`, `EXAMPLES = 20`, `ROUNDS = 300` | Good on its 20 pictures. And on new ones? |
| 5 | `PLACES = "left half"`: the middle of every cup is between 60 and 160 mm | What happens with cups in the right half? |
| 6 | `NEURONS = 8`, then also `CLUTTER = True` | Does it help to show boxes and shadows in the training? What does it cost? |
| 7 | `CUPS = "four colours"`, `NEURONS = 8`, `EXAMPLES = 50`, and `SEED = 1` to `5` | The same recipe five times. How different are the results? |
| 8 | `STEP = "mine"` | You write the step that makes the program learn |

**Experiment 8:** open `controllers/sixteen_pixels/my_step.py`. As delivered it gives back the old weight, so nothing is learned.
Change one line, save the file, choose experiment 8 and press **Run**. If the program reports weights that are too large, look at the sign.

## What we measured

Average miss of the hand in mm, for 30 random starts each: the middle one (median), and in brackets the lowest and the highest.
The brackets are no limit: with a start that we did not try, your run can lie outside.

| No. | Training pictures | New pictures of the same kind | Also look at |
| --- | --- | --- | --- |
| 1 | 6.0 (5.4 to 7.3) | 6.0 (5.5 to 7.3) | Blue cups 81 (76 to 85) |
| 2, one sum | 28.8 (24.7 to 38.0) | 27.5 (26.0 to 35.1) | 30% of the new pictures within 10 mm |
| 2, 8 neurons | 7.2 (4.4 to 48.8) | 8.3 (5.6 to 49.2) | 68% within 10 mm. One start of 30 learned nothing |
| 3, 0.0001 | 31.9 (29.9 to 33.4) | 32.1 (31.3 to 33.5) | |
| 3, 0.01 | 6.4 (5.7 to 7.6) | 6.1 (5.8 to 7.4) | |
| 3, 0.2 | weights too large | weights too large | in 30 of 30 runs |
| 4 | 2.9 (1.7 to 5.3) | 36.9 (25.6 to 44.7) | |
| 5 | 3.1 (2.7 to 3.7) | 3.1 (2.9 to 3.7) | Cups in the right half 79 (72 to 84) |
| 6, cup alone in the training | 3.1 (2.5 to 5.8) | 3.4 (2.8 to 6.2) | Red box beside the cup 36 (32 to 38), shadow 8 (7 to 10) |
| 6, with boxes and shadows | 6.8 (4.1 to 12.2) | 8.3 (6.5 to 12.5) | Red box 16 (13 to 23), shadow 7 (5 to 9), cup alone 5.4 (3.6 to 9.5) |
| 7 | 9.4 (5.7 to 26.9) | 20.4 (15.2 to 39.9) | The five starts of the panel: 21.7, 20.1, 21.9, 39.9 and 20.8 |
| 8, as delivered | 50.2 (46.0 to 53.0) | 50.4 | The hand always goes to 160 mm. 10% within 10 mm by chance |

In experiment 6 the new pictures of the second line have boxes and shadows, too. So this test is harder than the one of the first line. Do
not compare 8.3 with 3.4. Compare the column **Cup alone**, which is the same test for both: 3.4 mm and 5.4 mm.

With neurons, a step that is too large can end in another way. No weight becomes too large, but all neurons give out 0 for every picture,
and the hand always goes to the same place.

**Is it still a test?** The 200 new pictures stay the same as long as `CUPS`, `PLACES` and `CLUTTER` stay the same. As soon as you choose a
value because of their curve, they are no longer a test: then they are kept-back pictures (validation data). For a last check you need
pictures that you have never looked at. Do not change your values any more, write `TEST_SEED = 2_000_000` in
`controllers/sixteen_pixels/kitchen.py`, and run once. (A small number is a trap: with 1 the test pictures would be training pictures.)

## What this little world leaves out

One row of pixels is not a photo. Every cup has the same width and stands upright, the camera never moves, and there is one cup in every
picture. The program sees one picture for each step; real programs take many at once. With so few pixels a program that copies the answer
of the most similar training picture does even better than our 8 neurons: 2.9 mm for four colours, with 400 pictures. It needs every
training picture for that, for ever. And it gets worse, too, when boxes and shadows come: 6.8 mm.

## Going further

- Take `CUPS = "any colour"`. How many neurons and how many pictures do you need so that new pictures are below 10 mm in at least three of
  five random starts? (We did not find values that always do it. With 16 neurons, 800 pictures and 300 rounds it was 14 of 30 starts.)
- Let `my_step` always go the same distance, `rate`, and use only the sign of the slope. With one sum the miss stays at 50 mm or more. Why?
  (No pixel value is below zero. So in which direction do the 48 weights go after one picture?)
- Find a picture with "Inside the network" that is wrong by more than 50 mm. Which weights moved the hand there?

---
The program, the pictures and the numbers were made for this course. Lecture D0 explains every step.
