# C0: Only good biscuits

Introduction to Robotics, exercise for lecture C0. Not collected, not graded.

A belt carries biscuits past a camera. Some are burnt, some are broken, and from some a piece is missing at the edge: the night shift was hungry.
A program without a neural network looks at each picture and decides. A boxing glove takes the bad biscuits off the belt. You set the light, the threshold
and the limits, and you write the rule.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guesses down now.

In one shift there are 46 good biscuits and 18 bad ones: 6 burnt, 6 broken, 6 with a bite. The program looks for pixels that are brighter than 100 (black is 0,
white is 255). Such pixels are parts of a "thing". A place on the belt gets the glove if the program finds more than one thing there, or a thing
below 2,000 mm². There are crumbs on the belt.

- How many of the 46 good biscuits will the glove throw away?
- The six burnt biscuits are nearly black. How many of them will end in the tray for good biscuits?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3.8 or newer. No other library.
2. In Webots: File > Open World, then choose `worlds/good_biscuits.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. One shift has 60 places and takes about 40 seconds. The good biscuits go into the tray on the right, the others
   into the bin in front. A **red plate** marks a mistake. At the end the console prints both kinds of mistakes.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

The four pictures at the top of the Webots window show each step for the last biscuit: the picture of the camera, one number for each pixel, black and white after the
threshold, and the things that were found after cleaning. Colours show things, grey shows things that do not count.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the first diagram shows how many pixels of the last picture have which number, and where the threshold is. The second one has a dot for
  each place: the area and the brightness of the largest thing (two biscuits that grew together are one dot). Filled dots are good biscuits, open dots bad ones. An orange ring is a mistake,
  and orange lines are your limits. A thing above 6,200 mm² stands at the right edge, and a place where nothing was found in the lower left corner.
- **Results:** every finished run becomes a line of the table. You can download the table. Below it stands what the program prints: also its first ten mistakes, with the numbers of the thing.
- **Fast** (at the top) does not wait for real time. Then a shift needs only a few seconds.

The program is `controllers/inspector/inspector.py`. The nine values at the top are the same as in the panel. You can also change the values there, and the function
`decide`: save the file and reload the world. The panel replaces the values only until you close Webots, and it never changes your file. The steps themselves are
in `vision.py`: about 200 lines that you can read.

## What the program knows

- **One picture** for each place, 128 x 96 pixels. A pixel shows 1.5 mm x 1.5 mm. The belt stands still for a moment for each picture.
- **No list of the biscuits.** The program does not know what lies on the belt. Only the report at the end knows the truth.
- **The numbers of a thing** in `decide`: `area` in mm², `light` (mean brightness, 0 to 255), `length` and `width` in mm, `angle` in degrees, `x` and `y` in mm from the middle of the
  picture, `holes`, and `full`. For `full` put a rubber band around the thing: which part of the inside does the thing fill? 1 is everything.

| Value | Meaning | At the start |
| --- | --- | --- |
| `LIGHT` | `"morning"`, `"sun"` (a patch of sunlight wanders over the belt) or `"hood"` (the same sun, but a hood of sheet metal around the camera) | `"morning"` |
| `EXPOSURE` | how long the camera collects light, 0.5 to 16 ms | 4 |
| `LOOK_AT` | the number of a pixel: `"brightness"` (mean of red, green and blue) or `"red minus blue"` | `"brightness"` |
| `THRESHOLD` | pixels above this number are white. `None`: the program chooses it for each picture (method of Otsu) | 100 |
| `CLEAN` | rub out dots and fill gaps, 0 to 6 pixels | 0 |
| `IGNORE` | a thing below this area is a crumb and does not count | 0 mm² |
| `SMALLEST` | a good biscuit has at least this area | 2,000 mm² |
| `DARKEST` | a good biscuit has at least this mean brightness | 0 |
| `SHIFT` | number of the shift. The same number always gives the same biscuits | 1 |

## Ten experiments

The first run was experiment 1. The numbers are the same as in the panel. Below, the "colour rule" means `LOOK_AT = "red minus blue"`, `THRESHOLD = 0`, `IGNORE = 100`,
`DARKEST = 100`, `SMALLEST = 2500`. It is a good start, and not the best that you can do. All values that are not named are as delivered.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Where will the burnt biscuits end? |
| 2 | `IGNORE = 100`. Then without it `CLEAN = 1`, 2 and 6 | What happens to the two kinds of mistakes? |
| 3 | `IGNORE = 100`, and `THRESHOLD` = 60, 120, 140, automatic | Which one throws most good biscuits away? |
| 4 | `IGNORE = 100`, `LOOK_AT = "red minus blue"`, `THRESHOLD = 0`. Then also `DARKEST = 100` | Belt and burnt biscuit are equally bright. Can the colour tell them apart? |
| 5 | Colour rule, and `SMALLEST` = 2,500, 2,600, 2,700, 2,800 | A good one in the bin costs 1, a bad one in the tray costs 10. Which of the four limits is cheapest? |
| 6 | `LIGHT = "sun"` and `IGNORE = 100`: brightness (threshold 100, then automatic), then `LOOK_AT = "red minus blue"` with `THRESHOLD = 0`, then the whole colour rule | What helps against the sun? |
| 7 | Colour rule, `SHIFT = 3`, `LIGHT = "sun"`, then `"hood"` | How much does a piece of sheet metal help? |
| 8 | Colour rule, `EXPOSURE` = 2, 8, 16. Then 1 with `CLEAN = 1` and `DARKEST = 25` | Does the program still work with half the light? |
| 9 | Colour rule, `SMALLEST` = 2,700 and 2,800, in the shifts 2, 3 and 4 | In shift 1, 2,700 is the cheapest of the four buttons. Is it also cheaper than 2,800 in the next shifts? |
| 10 | Start with the colour rule (button 2,500 of experiment 5). Then change `decide`, save, and reload the world | Can you get below three mistakes in a shift? |

**The competition:** the lowest cost for the shifts 1 to 5 together, with one rule for all of them, in the afternoon with the hood.

## What we measured

Webots R2027a. The same values always give the same result: the biscuits and the noise of the camera come from fixed random numbers.
The last two columns are sums over the shifts 1 to 10 (460 good and 180 bad biscuits). For these many runs we stored the pictures of the camera and used the same program without Webots.
For shift 1 both ways give the same numbers.

| Experiment | Good ones thrown away (of 46) | Bad ones let through (of 18) | Cost | Ten shifts: thrown away (of 460) | let through (of 180) |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered | 28 | 5 (4 burnt, 1 bite) | 78 | 287 | 39 |
| 2. Below 100 mm² is a crumb | 0 | 12 (6 burnt, 6 bites) | 120 | 0 | 125 |
| 2. Clean, 1 pixel | 16 | 9 | 106 | 181 | 70 |
| 2. Clean, 2 pixels | 0 | 13 | 130 | 0 | 131 |
| 2. Clean, 6 pixels | 14 | 15 | 164 | 157 | 154 |
| 3. Threshold 60 | 0 | 15 | 150 | 0 | 170 |
| 3. Threshold 120 | 2 | 11 | 112 | 25 | 114 |
| 3. Threshold 140 | 41 | 7 | 111 | 403 | 79 |
| 3. Automatic threshold | 0 | 12 | 120 | 0 | 105 |
| 4. Red minus blue | 0 | 13 (6 burnt, 1 broken, 6 bites) | 130 | 0 | 136 |
| 4. and at least brightness 100 | 0 | 7 (1 broken, 6 bites) | 70 | 0 | 76 |
| 5. Colour rule, limit 2,500 mm² | 0 | 6 bites | 60 | 0 | 60 |
| 5. Limit 2,600 mm² | 0 | 6 bites | 60 | 0 | 55 |
| 5. Limit 2,700 mm² | 5 | 1 bite | 15 | 37 | 28 |
| 5. Limit 2,800 mm² | 17 | 0 | 17 | 144 | 9 |
| 6. Sun, brightness, threshold 100 | 14 | 17 | 184 | 133 | 146 |
| 6. Sun, brightness, automatic | 14 | 17 | 184 | 134 | 145 |
| 6. Sun, red minus blue, other limits as delivered | 0 | 13 | 130 | 0 | 136 |
| 6. Sun, colour rule | 0 | 6 bites | 60 | 0 | 88 (60 bites, 28 burnt) |
| 7. Shift 3, sun, colour rule | 0 | 10 (4 burnt, 6 bites) | 100 | 0 | 88 |
| 7. Shift 3, hood, colour rule | 0 | 6 bites | 60 | 0 | 60 |
| 8. 2 ms | 46 | 0 | 46 | 460 | 0 |
| 8. 8 ms | 0 | 12 (6 burnt, 6 bites) | 120 | 0 | 120 |
| 8. 16 ms | 0 | 18 | 180 | 0 | 180 |
| 8. 1 ms, limits adapted | 0 | 6 bites | 60 | 0 | 60 |

Experiment 9, cost with the limit 2,700 and with 2,800: shift 2 **35 and 24**, shift 3 **43 and 30**, shift 4 **32 and 37**. Over ten shifts 2,700 costs 317 and 2,800 costs 234.

- **Experiment 1.** A burnt biscuit has a brightness of about 65, and the belt has 69. So the program sees nothing there, and an empty belt needs no glove. Two of the six burnt ones
  are thrown away, but only because crumbs lie beside them. Good biscuits with crumbs get the glove for the same wrong reason.
- **Experiment 2.** A better program can have more mistakes of one kind. The crumbs had caught some bad biscuits by chance. With 6 pixels
  most biscuits vanish: a square of 13 x 13 pixels fits nowhere between eyes, mouth and edge. Then the program sees an empty belt again.
- **Experiment 3.** With 60 the belt itself is white. On 57 of 60 places everything together is one huge thing, and one huge thing passes. On the three others (all burnt) small islands are left beside it, so they get the glove. With 140 most biscuits fall into pieces. The automatic threshold lies near 100, and it cannot find
  what has the same brightness as the belt.
- **Experiment 4.** Red minus blue is -60 for the belt, 35 for a burnt biscuit and 91 for a good one. Now the program finds the burnt ones. It throws them away only with a limit for the brightness.
- **Experiments 5 and 9.** A higher limit throws more good ones away and lets fewer bad ones through. The price decides which limit is best. One shift is a small sample:
  in seven of our ten shifts 2,800 is cheaper than 2,700, but not in shift 1. With the slider (steps of 10 mm²) the cheapest limit for these ten shifts is 2,790: it costs 224.
- **Experiments 6 and 7.** The belt in the sun has a brightness of 137, a good biscuit in the shade 142. No threshold for the whole picture can part them. Red minus blue can.
  But a burnt biscuit in the sun is as bright as a good one in the shade (138), so one fixed limit for the brightness fails. In shift 1 no burnt one passed. This was luck: in ten shifts 28 of 60 did. The hood repairs it. A rule that compares the biscuit with the belt beside it can do it, too.
- **Experiment 8.** The limits belong to the light. With half the light every biscuit is "burnt". With 16 ms red and blue are 255 nearly everywhere on a biscuit that is not burnt, and red minus blue is 0. Only the darkest spots keep some
  of it. They are smaller than 100 mm², so they count as crumbs, and the program takes the place for an empty belt. The burnt ones are found, but now they are bright enough to pass.
- **Experiment 10.** With this rule we had 2 mistakes in ten shifts, two bites that passed: exactly one thing, `light` at least 95, and either `area` at least 4,249 (a pair), or `area` at least
  2,516 and `full` at least 0.955. We took these limits from the pictures of shift 11 only. 95, 2,516 and 0.955 part good from bad and lie in the middle between the last bad and the first good biscuit.
  4,249 parts single biscuits from pairs and lies in the middle between the largest single one and the smallest pair.

**What to take away.** Look at the picture after every step. Half of the program is the light. And a limit is a decision about two kinds of mistakes, so test it with biscuits that you did not use to choose it.

## What the simulation leaves out

- **Physics.** The program moves the biscuits, the glove and the crumbs. Nothing here has weight, and no biscuit breaks when it falls.
- **The belt stops for every picture.** A real belt often runs on. Then the exposure must be short, or the picture is smeared.
- **A friendly world.** One belt colour, no dirt, no flour on the lens, no biscuit on top of another. All biscuits have the same face. Real things differ much more from each other.
- **The camera.** We add noise that is equally strong everywhere. In a real camera bright pixels have more of it. Before the noise is added, twice the time gives exactly twice the number here,
  until 255 is reached. The noise of a picture is a piece of one long list of random numbers. Many cameras bend their numbers before they send them.
- **The sun** makes a round patch without shadows. The patch ends at the hood, because our program puts it there. A real hood has to be tested in the real sun.
- **The red plates** come from the simulator, which knows the truth. In a factory a person has to look at many biscuits before anybody knows how often the machine is wrong.
- **Safety.** Camera, belt and glove here protect nobody. A program that finds biscuits does not know what a hand is. Nobody reaches into a running belt, and nobody tests a camera with a hand.
  Only trained and authorised people touch such a machine, after its written procedure: they disconnect and lock every source of energy (electricity and compressed air), let out or hold back what is stored (air, springs, raised loads),
  and then test that it is really off: they try to start it, and switch back to off. "Nothing moves" alone proves nothing. This is the idea, not a complete procedure. An emergency stop is not enough. Fences and safety devices that are made and tested for this job protect people (lecture E3).

## Going further

- Two biscuits that grew together: cut them apart. Shrink the white area until two pieces are left, count them, and use the count in `decide`.
- Write the median of nine neighbours for the brightness, and use it with an exposure of 0.5 ms. Does it help more than `CLEAN`?
- The automatic threshold gives an answer for an empty belt too. Find a number that says "there are not two groups here", and use it. What should happen to such a biscuit? "I am not sure" is not the same as "the place is empty".
- The burnt biscuits in the sun: the belt beside a biscuit shows how bright the light is there. Compare the biscuit with the belt around it. How many does your rule catch without the hood?

---
World and program written for this course. You may change and reuse them freely.
