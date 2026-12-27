# C8: Left or right?

Introduction to Robotics, exercise for lecture C8. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A guard robot stands in one of two halls that look the same, and it does not know in which one. Both are equally probable. From one hall
the way to the workshop goes to the right, from the other one to the left. The robot looks at the exhibit of its hall, again and again.
Each look is right with a chance of 80%. As soon as the robot is at least 90% sure, it goes. On the wrong side the alarm rings.
The first run shows one evening. Then the program calculates all possible evenings.
**On how many of 100 evenings does the alarm ring?**

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/left_or_right.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A guard robot has to bring a box to the green mat, the workshop in the west wing
   of the museum. It stands in the north hall or in the south hall, and both look the same to it. Only the exhibit differs:
   a statue in the north, a vase in the south. The robot faces the wall of the office. From the north hall the way is to the
   right, from the south hall to the left. Behind the red light barrier is the east wing: the alarm rings there.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose what you expect, then press **Run**. A button sets everything that it does not name
  to the values of the program that you received.
- **Your own values:** change the numbers and press **Run with these values**.
- **This run:** the museum from above. The two violet towers on the office and the violet dot on the scale are the **belief**:
  how sure is the robot of the north hall, how sure of the south hall? The curve shows the belief of the north hall. The two
  lines show from which belief on the rule goes to the right and to the left.
- **Results:** one line for each run.
  - *This evening* and *its bill* belong to the evening that you saw. `LUCK` chooses this evening.
  - *Average bill, calculated* follows every possible evening with its probability. There is no chance in it. *Looks*, *Alarm*
    and *Asks or gives up* are calculated in the same way, over all evenings.
  - *Says it is sure* and *Is right* count only the evenings on which the robot chooses a side itself.
  - *10,000 evenings, played*: the same rule in 10,000 evenings with random answers. They are always the same ones, whatever
    `LUCK` is. Behind ± stands how far such an average usually lies from the calculated one. Compare two rules with the
    calculated average.
  - *Best bill* is the bill of the best rule for independent looks. In experiment 7 the looks are not independent, so its robot
    cannot reach this number.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/left_or_right/left_or_right.py`. The function `limit()` decides, `new_belief()` is the rule of Bayes,
and `my_rule()` is yours. The panel replaces the numbers only until you close Webots, and it never changes your file.

## What the robot knows, and what is simplified

- **It knows** how often its camera is right, how often it stands in which hall, and all prices.
- **It does not know** in which hall it stands.
- **The camera is a random number.** The program does not recognise pictures. It draws "statue" or "vase" so that the answer is
  right with a chance of 80%. With a real camera you would have to count this share first.
- **There is no laser in this world.** That the robot cannot tell the halls apart is a rule of the game. You will see small
  differences in the picture.
- **The movement is an animation.** The program puts the robot from place to place along ways that we have checked. It has no motors,
  it does not avoid collisions, it does not see the guard, and it has no protective stop. A real robot near people needs all of this.
- **The bill counts the prices**, not the time of the simulation: 10 s for a look, 600 s for the wrong side, 90 s for a question
  to the guard, 240 s for giving up. These numbers are invented.
- **No robot looks for ever.** The rule "go when sure enough" stops after `MOST_LOOKS = 20` looks and asks. Every other rule may look
  200 times. If it then wants one more look, the robot asks. If nobody is there, it gives up. The calculated rule knows this end.
- **`NEW_PLACE = False`:** the robot looks again from the same place. On one evening in ten a reflection makes every look wrong. On the
  other evenings a look is right a little more often (88.9% for `EYE = 0.80`), so that the *first* look of an evening is still right
  with the chance `EYE`. Above `EYE = 0.90` the bad evenings are rarer: one in twenty at 0.95, one in a hundred at 0.99.

## Eight experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing. It goes when it is 90% sure | On how many of 100 evenings does the alarm ring? |
| 2 | `SURE` = 0.75, 0.95, 0.99, 0.9999 | Which limit has the smallest bill? |
| 3 | `RULE = "best"`, `PRICE_WRONG` = 60, 600, 6000 | A mistake costs 6,000 s and not 60 s. How many looks more? |
| 4 | `RULE = "best"`, `EYE` = 0.60 or 0.95 | What does the best rule do in a dark museum? |
| 5 | `RULE = "best"`, `START` = 0.80 or 0.98 | Does it still look after a hint? |
| 6 | `RULE = "best"`, `PRICE_ASK = None`, `EYE` = 0.55 or 0.60 | Nobody is there to ask. What does it do at 55%, and at 60%? |
| 7 | `SURE = 0.95`, `NEW_PLACE = False` | It says that it is 98.5% sure. How often is it right? |
| 8 | `RULE = "mine"` and your own `my_rule()` | Can you write a rule that costs less than 60 s? |

`LUCK = 1` shows a good evening in experiment 7. Take `LUCK = 15` to see an evening with the reflection.

Experiment 8: write `my_rule()`, save the file and press the button **my rule**. It sets all other values as delivered. The goal of
60 s is meant for these values. The second button takes a camera of 60%.

## The results

All numbers in this table are calculated without chance, by the program itself (Webots R2027a). The average of 10,000 played evenings lies beside them: in
experiment 1 it is 62.7 ± 2.8 s, and with `my_rule()` as delivered 292.7 ± 6.0 s where the calculation gives 300.0 s.

| Experiment | Looks | Alarm | Asks or gives up | Average bill |
| --- | --- | --- | --- | --- |
| 1. 90% sure | 2.9 | 5.9% | 0.001% | 64.7 s |
| 2. 75% sure | 1.0 | 20.0% | 0% | 130.0 s |
| 2. 95% sure | 4.8 | 1.5% | 0.1% | **57.8 s** |
| 2. 99% sure | 6.6 | 0.4% | 0.5% | 68.7 s |
| 2. 99.99% sure | 11.4 | 0.01% | 5.6% | 119.4 s |
| 3. Mistake 60 s | 1.0 | 20.0% | 0% | 22.0 s |
| 3. Mistake 600 s | 4.8 | 1.5% | 0% | 57.7 s |
| 3. Mistake 6,000 s | 8.3 | 0.1% | 0% | 89.0 s |
| 4. Camera 60% | 0 | 0% | asks at once | 90.0 s |
| 4. Camera 95% | 2.2 | 0.3% | 0% | 23.8 s |
| 5. Hint 80% | 3.8 | 1.5% | 0% | 47.7 s |
| 5. Hint 98% | 0 | 2.0% | 0% | 12.0 s |
| 6. Camera 55%, nobody there | 0 | 0% | gives up at once | 240.0 s |
| 6. Camera 60%, nobody there | 8.1 | 22.9% | 0% | 218.6 s |
| 7. 95%, it stands still | 3.8 | **10.2%** | 0.002% | 98.6 s |
| 8. `my_rule()` as delivered | 0 | 50.0% | 0% | 300.0 s |

**What to take away**

- The limit has a price on both sides. At 75% you pay for alarms, at 99.99% for looks.
- When one answer leads by two, the belief is 94.1%, by three 98.5%. There is nothing between, so 95% and 98% are the same rule.
- A mistake that costs 100 times as much needs 7 looks more, not 100 times as many. Each answer more in the lead multiplies the odds
  (4 to 1, 16 to 1, 64 to 1) by four. Once one hall is much more likely, each further answer cuts the chance of a mistake to about a quarter.
- A bad camera does not always mean more looks. If the guard is there, the robot asks at once at 60%. If nobody is there, it gives up at 55%.
  At 60% it looks and goes when it is only 77.1% sure, because more certainty would cost more than it brings.
- In experiment 7 the robot says 98.5% and is right in 89.8%. On one evening in ten a reflection fools it, and every new look from the
  same place repeats the mistake. Its calculation does not contain this, so more looks do not help.

## Going further

- Compare your rule from experiment 8 with this one: look as long as `min(belief, 1 - belief) * PRICE_WRONG > PRICE_LOOK`. After that go
  to the right if `belief >= 0.5`, else to the left. With the numbers as delivered it costs 57.7 s, as good as the best rule. With
  `EYE = 0.60` it looks 53.6 times on average and costs 543.2 s, much more than asking at once (90 s). Why?
- The lecture has a rule "go at 95%" without a limit for the number of looks. With a camera of 60% it costs 392 s. Here the rule asks
  after 20 looks: `SURE = 0.95` and `EYE = 0.60` cost 254.4 s. Why is stopping earlier cheaper?
- Teach the robot of experiment 7 that one evening in ten is fooled. How sure is it then after 2, 4 and 8 equal answers? (86.5%, 84.9% and 77.8%.)
  The best such robot asks at once: 90 s. If nobody is there, it stops at a lead of two and pays 92.7 s.

---
World and program written for this course. You may change and reuse them freely.
