# D3, part 2: Three networks for sale

Introduction to Robotics, exercise for lecture D3, part 2. Not collected, not graded.

Three invented companies, A, B and C, sell you a network for your robot arm. The task: "Press the red block." Each company says that its network
has 100% success. You test the three networks and decide which one you buy.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So take a pencil and write your guesses down now.

There are six tests: the usual one (`standard`), blocks at other places (`moved`), the word "blue" (`word`), a dark evening (`light`), an orange block on the table
(`stranger`), and a turned camera (`camera`). The table below explains them. How many percent do you expect for each network in each test? You need 18 numbers.
All three companies promise 100% in the standard test, and this is the test that runs first.

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No graphics card, no other library.
2. In Webots: File > Open World, then choose `worlds/honest_test.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. The arm goes to the place that a network answers. The display shows the table from above, the answers of
   A, B and C, and the success so far. At the end the console prints a report.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** choose the networks and the tests, move the sliders, and press **Run with these values**.
- **This run:** a target shows how far from the middle of the named block the answers are. Only marks inside the circle are successes. The bars below show the
  success of each test. The thin line on a bar is the range of true success rates that fit your result (95%).
- **Results:** every finished run becomes a line of the table. You can download it. The last column depends on the run:
  - **One test:** the ranges, and in how many scenes A was right and B wrong, and the other way round. C plays no part in these two numbers.
  - **Several tests:** the percentages of A/B/C for each test. The columns A, B and C are then the mean of these tests. The ranges and the comparison of A and B
    are in the console of Webots.
- **Fast** (at the top) does not wait for real time. Use it for 100 trials.

The program is `controllers/buyer/buyer.py`. The eight values at the top are the same as in the panel. You can also change the values there: save the
file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

## What the program knows

- **The networks are real, but small.** They were trained for this exercise with pictures from this simulated camera. All three have the same
  structure and about 4,600 numbers. Only the training was different: the pictures, and how long it took.
- **A network gets** a picture of 32 x 24 pixels and one word. It answers with a place on the table. The program has numbers only for the
  words "red" and "blue". For every other word the network gets zeros, the same for "green" and for "orange", as if nobody had said anything.
- **The test knows the right answer.** A trial is a success if the answer is closer than `CLOSE` (15 mm) to the middle of the named block. The arm only
  shows the answer: the program does not measure where the finger is, and there is no force.
- **All networks get the same scenes.** `SCENES` is the number of the first one. The same number gives the same scenes and the same results.

| Test | What changes |
| --- | --- |
| `standard` | nothing: the blocks lie at their usual places, about 1 cm more or less |
| `moved` | the red and the blue block lie anywhere on the table |
| `word` | you say "blue" instead of "red" |
| `light` | a dark evening (0.3 of the usual light) |
| `stranger` | there is also an orange block |
| `camera` | somebody turned the camera by 10° |
| `own` | your own test: `OWN_LIGHT`, `OWN_TURN`, `OWN_WORD`, and your ideas in the function `prepare` |

## Seven experiments

Every line starts from the values as delivered. The numbers are the same as in the panel.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | All three have 100%. Which one do you buy? Decide now, and write it down. |
| 2 | `TESTS = ["moved", "word"]` | What did A learn, if not the red block? What did B learn? |
| 3 | `TESTS` = the first six tests | Which network do you buy now? For which customer is another one good enough? |
| 4 | `TESTS = ["stranger"]` with `TRIALS` = 5, 10, 20 and 100 | From how many trials on can you say that A and B are different? |
| 5 | `CLOSE = 8`, with `TRIALS` = 20 and 100 | Who leads the list now? Is it the best network? |
| 6 | `TESTS = ["own"]` with `OWN_LIGHT = 0.1`, then `OWN_TURN = 15`, then `OWN_WORD = "green"` | Can you find something that C cannot do? |
| 7 | Your own change of the program: everything at once | Who manages this? |

For experiment 7 first press **Back to the values in the program**, or the settings of experiment 6 will stay. Then write these lines into `prepare` in
`buyer.py`, under "your ideas", save the file, and run only the test `own`:

```python
        scene.clear()
        for colour in ("red", "blue", "orange", "green"):
            scene.put(colour, scene.anywhere())
        scene.word = scene.random.choice(["red", "blue"])
        scene.light = scene.random.uniform(0.4, 1.3)
```

Then guess: which pictures did each company use for the training? The answer is at the end of this file.

## What we measured

Webots R2027a, with the scenes of the file (`SCENES = 1000`). Success in percent.

| Test | A, 20 trials | B, 20 trials | C, 20 trials | A, B, C with 100 trials |
| --- | --- | --- | --- | --- |
| standard | 100 | 100 | 100 | 99, 100, 100 |
| moved | **15** | 100 | 100 | 7, 100, 100 |
| word | **0** | **0** | 100 | 0, 0, 100 |
| light | **0** | 90 | 100 | 0, 93, 100 |
| stranger | 50 | 30 | 100 | 46, 43, 100 |
| camera | 55 | 20 | 80 | 55, 15, 69 |

**How much of this is luck?** We repeated all six tests with ten other sets of 20 scenes. The results of `standard` and `word` never changed, nor did the 100 of B and C
with `moved`, the 0 of A and the 100 of C with little light, and the 100 of C with the orange block. The others did: moved A 5 to 15, light B 85 to 100,
stranger A 40 to 80 and B 40 to 60, camera A 50 to 85, B 10 to 35 and C 60 to 85.

- **Experiment 1.** 20 of 20 does not prove "100%". It fits every true success rate from 84% to 100%, and with 100 trials A fails once.
- **Experiment 2.** A answers with a place near the usual one. It is right only if the red block lies there by chance. B finds the red block everywhere, but the word
  does not help it: when you say "blue", its answer lies at the red block. In the standard test nobody can see this.
- **Experiment 3.** With the turned camera A does better than B. The blocks lie at their usual places in this test, and A answers with a place near them, although
  the picture is turned. It is right for the wrong reason.
- **Experiment 4.** The range in brackets says which true success rates fit the result (95%). Each longer test begins with the scenes of the shorter one.

| Trials with the orange block | A | B |
| --- | --- | --- |
| 5 | 40 (12 to 77) | 0 (0 to 43) |
| 10 | 50 (24 to 76) | 20 (6 to 51) |
| 20 | 50 (30 to 70) | 30 (15 to 52) |
| 100 | 46 (37 to 56) | 43 (34 to 53) |

  With 5 to 20 trials A looks better than B. With 100 trials we cannot tell them apart: in 17 scenes A was right and B wrong, in 14 it was the
  other way round, and a coin gives a difference of this size or a larger one in 72% of all cases. In the ten other sets of 20 scenes A was ahead five times, B three
  times, and twice they were equal. A film with one success tells you even less.
- **Experiment 5.** With 20 trials A has 100, B 90 and C 85. A list of the best networks would put A first, and A has practised only the usual places. With 100
  trials it is 97, 94 and 92: too close to tell them apart.
- **Experiment 6.** With 100 trials each:

| Your own test | A | B | C |
| --- | --- | --- | --- |
| very dark, `OWN_LIGHT = 0.1` | 0 | 57 | 0 |
| camera turned, `OWN_TURN = 15` | 9 | 0 | 0 |
| a green block, and no known word (`OWN_WORD = "green"`) | 0 | 0 | 2 |
| experiment 7: everything at once | 4 | 29 | 100 |

  "Green" does not show how a network understands a new word, because the word never reaches it: it gets zeros. The test shows what happens with one more block on the
  table and without a known word. The answers of A and B lie nearest to the red block in all 100 trials, as always. The answers of C lie nearest to the red block in 61
  trials, to the blue one in 25 and to the green one in 14, and only 2 are closer than 15 mm to green. A network always answers with a place, also when nobody has told it
  what to press.
  With 20 trials you get 0, 45, 0 in the dark, 10, 0, 0 with the turned camera, 0, 0, 0 with "green", and 10, 40, 100 in experiment 7. In very dark light B is better than C, and we
  do not know why. Outside the training one cannot predict who fails.

**What to take away.** A success rate belongs to a test, and says little without it. Ask for the test first. And if you train a network yourself:
what never changes in your training pictures will probably not be learned.

## What the simulation leaves out

- The networks have about 4,600 numbers, SmolVLA has 450 million. Published tests show similar failures in large models: LIBERO-PRO (2025) reports
  success rates that fall from more than 90% to nearly 0 when objects are moved.
- No forces, no gripping, no time pressure. The arm goes exactly where the network says, much faster than a real one. If a place is out of its
  reach, the arm stops at the edge, but the test still uses the answer of the network.
- The simulated camera has no noise and no blur.
- The three companies are invented.

## Going further

- Let a network press three times and look again in between. Does it help A?
- Give every test a weight that fits your customer (how often does it happen there?) and calculate one number per network.
- C had more pictures, a longer training and more variety. Which test would show what helped?
- Which test would you invent for a robot in a kitchen, a hospital, a greenhouse?
- **Optional, needs a graphics card and a real or simulated arm:** fine-tune SmolVLA yourself. See `RECIPE_SmolVLA.md`. While a network moves a real arm, nobody is
  within its reach. Before anybody touches it, also to put a thing back between two trials: arm down on its support, power disconnected, checked.

## Which pictures did they learn from?

Read this only after experiment 7.

| Network | Training pictures | Steps | Blocks | Word | Light, camera, other blocks |
| --- | --- | --- | --- | --- | --- |
| A | 900 | 1,500 | always at the usual places, about 1 cm more or less | always "red" | never changed |
| B | 900 | 1,500 | anywhere | always "red" | never changed |
| C | 1,500 | 2,100 | anywhere | "red" or "blue" | light 0.35 to 1.35, coloured light, camera moved and turned by a few degrees, orange and green blocks |

---
World and program written for this course. You may change and reuse them freely.
