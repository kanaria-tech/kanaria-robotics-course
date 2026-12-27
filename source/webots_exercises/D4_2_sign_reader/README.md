# D4, part 2: Read the sign in time

Introduction to Robotics, exercise for lecture D4, part 2. Not collected, not graded.

A cart drives along a road. Ten walls of foam block one half of it. An arrow above each wall points to the free side. A camera and a small network
read the arrow. The network can read the arrows, and still the cart hits nine of the ten walls: its computer is too slow. Find out where the time goes.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guesses down now.

As delivered one picture needs 38.4 ms for the camera, 67.2 for finding the sign, 181.0 for the network, 115.2 for writing the log and 1.0 for choosing the side.
A new picture comes every 100 ms, and the cart works on all of them, one after the other. The road takes 25 seconds.

- How long does one picture need?
- If the network needed no time at all, how many times faster would the whole program be?
- How old is the picture when the last answer comes?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3.8 or newer. No graphics card, no other library.
2. In Webots: File > Open World, then choose `worlds/sign_reader.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The board shows what the network sees, its answer, where the time goes, and one circle for each wall. At the
   end the console prints a profile: how long each stage takes, and how old the pictures were.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the settings and press **Run with these values**.
- **This run:** bars show how many milliseconds each stage needs for one picture. The orange bar is the longest stage. The curve below shows how old
  the picture was when its answer came.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/sign_reader/sign_reader.py`. The six values at the top are the same as in the panel. You can also change the values there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

## What the program knows

- **The camera** takes a picture every 100 ms. `find_sign` looks for the orange frame of a sign and cuts out 24 x 24 black-and-white points.
- **The network** gets these points and answers "left", "right" or "no sign". It is one network of three layers with 90,496 weights, trained
  twice: once with ordinary numbers (the file with 8 bits is a rounded copy), once with weights and values of only +1 and -1.
- **The clock.** Every answer carries the time of its picture. An answer counts only for the next wall: the program ignores it when the picture is from before the last wall, or was taken
  less than 0.5 m in front of a sign, because there the camera already sees the sign after it.
- **The steering** knows where the cart is on the road. It goes to the side of the last answer, and back to the middle behind each wall.
- **It does not know** which side is free. A wall counts as hit when one of its blocks was pushed by more than 2 cm. Half a second later the blocks are
  taken away, so the cart can drive on.

| Value | Choices | At the start |
| --- | --- | --- |
| `SPEED` | speed of the cart, 0.5 to 2.25 m/s | 1.0 |
| `QUEUE` | `"all"`: work on every picture, one after the other. `"newest"`: throw old pictures away | `"all"` |
| `NETWORK` | `"float"` (32 bits), `"int8"` (8 bits) or `"binary"` (1 bit) for each weight | `"float"` |
| `LOG` | what is written to the memory card for every picture: `"picture"`, `"text"` or `"nothing"` | `"picture"` |
| `PICTURE` | width of the picture: 160 or 80 pixels | 160 |
| `START` | the cart starts so many centimetres further back (0 to 40), so it takes its pictures at other places | 0 |

## Eight experiments

The first run was experiment 1. For all others: open the experiment, choose what you expect, then press **Run**. Every line starts from the values as delivered. The numbers are the same as in the panel, and the letters A to E are those of the lecture.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Which stage would you improve first? |
| 2 | A: `QUEUE = "newest"` | Not one millisecond of calculation is saved. Does it help? |
| 3 | A and `NETWORK = "int8"`, then B: A and `NETWORK = "binary"` | The network becomes 10 and 160 times faster. And the whole program? |
| 4 | C: B and `LOG = "text"` | How much time does this save? |
| 5 | D: C and `PICTURE = 80` | What does this change? |
| 6 | E: like C, but `QUEUE = "all"` | The computer is only 9% too slow. What happens? |
| 7 | A and D with `SPEED` = 1.5, then 2 | Can the cart drive at 2 m/s? |
| 8 | A with `START` = 8, 16, 24 and 32 | Does it always pass the same number of walls? |

## What we measured

Webots R2027a. The same values always give the same run: the small errors of the camera come from fixed random numbers. At 1.0 m/s:

| Setting | One picture | Age of the picture when its answer comes, average (oldest) | Walls passed | From five starting places |
| --- | --- | --- | --- | --- |
| 1. As delivered | 403 ms | 9.7 s (19 s) | **1** | 1 |
| 2. A: only the newest picture | 403 ms | 0.45 s (0.50 s) | 9 | 7 to 10 |
| 3. A and 8 bits | 240 ms | 0.28 s (0.32 s) | 9 | 8 or 9 |
| 3. B: A and 1 bit | 223 ms | 0.27 s (0.32 s) | 10 | 8 to 10 |
| 4. C: B and the log as text | 109 ms | 0.16 s (0.20 s) | 10 | 10 |
| 5. D: C and the small picture | 30 ms | 0.03 s (0.03 s) | 10 | 10 |
| 6. E: like C, but all pictures | 109 ms | 1.3 s (2.5 s) | **6** | 6 |

The last column shows the smallest and the largest result: as delivered, and with `START` = 8, 16, 24 and 32.

Walls passed at other speeds, in brackets the mean of the same five starting places (at 0.5 m/s of two, `START` = 0 and 16):

| Setting | 0.5 | 1.0 | 1.5 | 2.0 |
| --- | --- | --- | --- | --- |
| A | 10 (10.0) | 9 (8.4) | 6 (6.0) | 5 (5.2) |
| B | 10 (10.0) | 10 (9.2) | 6 (6.0) | 5 (5.6) |
| C | 10 (10.0) | 10 (10.0) | 7 (6.6) | 6 (6.6) |
| D | 10 (10.0) | 10 (10.0) | 10 (9.6) | 9 (9.0) |

- **Experiment 1.** The network needs 181 of 403 ms, 45%. If it needed no time at all, the whole program would be 1.8 times faster, not more. As delivered the
  cart takes 251 pictures and answers 61 of them. The last answer is 19 seconds old: it shows a wall that the cart passed long ago.
- **Experiment 2.** Throwing pictures away helps most. The answer is never older than half a second.
- **Experiments 3 to 5.** The longest stage is the network in A, the log in B, and finding the sign in C. In D it is still finding the sign, but four times shorter
  (16.8 instead of 67.2 ms). So measure again after every change.
- **Experiment 6.** 109 ms for a picture, and a new one every 100 ms: at the end of the road the answer is 2.5 seconds old, and the cart hits walls 6, 8, 9, 10. The
  queue grows as long as the cart drives. After five minutes the answer would be 27 seconds old.
- **Experiment 7.** The faster program allows a higher speed. With D the computer is not the limit any more. The probable reason: an arrow can be read when it is about 20
  pixels wide, with 160 pixels at a distance of 2.6 m and with 80 pixels at 1.3 m. At 2 m/s the cart then has 0.6 seconds to change its side.
- **Experiment 8.** Program A passes 9 walls as delivered, and 8, 8, 10 and 7 from the other starting places. One run is one sample. Even D, which
  passes all walls at 1.5 m/s as delivered, passes 9 from two of the other starting places. So compare two programs with several starting places.

The networks, tested with 60,000 pictures drawn for the test with other random numbers: 99.8% correct with 32 bits (363 kB) and with 8 bits (92 kB), 99.5% with one bit (12 kB).
One third shows an arrow to the left, one third an arrow to the right, and one third neither (arrows up or down, spots, stripes, circles, nothing). By chance 111 of the
60,000 are equal to a training picture; none of these shows an arrow to the left or right.

**What to take away.** Take the time of every stage before you improve anything. Then improve the longest one and measure again. And a robot that moves needs the newest picture.

## What the simulation leaves out

- **The times are a model** of an imaginary small chip without a unit for decimal numbers: 2 microseconds for one multiplication and addition with 32 bits,
  0.2 with 8 bits, 0.4 for a word with 32 connections of one bit. We did not measure them on a real chip. All costs stand at the beginning of `tools.py`: change them.
- Every picture costs the same time, also one without a sign: the program keeps a fixed place in its plan for the network. Nothing is really written
  to a memory card, only the time passes. The motors have their own computer, which steers every 10 ms.
- The last column of the profile shows the time of two stages in Python on **your** computer. A profile is valid only for one computer.
- The simulation moves in steps of 10 ms. So 109 ms work like 110, and 403 like 410.
- The simulated pictures have a little noise (2%), but no blur, no rain and no changing light. The ten signs have some dirt and are drawn slightly turned.
- A real program would do several stages at the same time, for example take a picture while the network calculates.
- The cart knows its place on the road and the places of the walls exactly. It never stops, not even without an answer. A real cart has to brake when
  the last good answer is too old.
- **There are no people on this road.** A camera, a network and the programs of this exercise protect nobody. Where people are, safety devices that are
  made and checked for this job must stop the machine (lecture E3).

## Going further

- Look at the function `neuron` in `sign_reader.py`. 576 inputs and 576 weights are two whole numbers. One XOR and one count replace 576
  multiplications and 575 additions. Write it with a loop over the `n` single bits, choose `NETWORK = "binary"`, and compare the time in the last column of the
  console. (The time of the model does not change.)
- Take the majority of the last three answers "left" and "right" since the last wall, and wait until two are the same. Is it safer, or only later? Test it with several values of
  `START`.
- The search for the sign looks at every pixel. Look only at every second row, and use each of these rows twice, so that the height stays right. Is the
  sign still found? What does the last column of the console say?

---
The drawings of the ten signs (`worlds/textures/sign_1.png` to `sign_10.png`) were made with a program of this course, and the networks were trained with
such drawings. They contain no foreign pictures.

World, networks and program written for this course. You may change and reuse them freely.
