# E7: Help at the elbow

Introduction to Robotics, exercise for lecture E7. Not collected, not graded.

This is an exercise about control and about measuring. The person is a computer model. Nothing here is medical advice, and no number is a
limit or a setting for a real device.

**Never try such a program on a person, also not on yourself.** A machine that is worn on the body can hurt a joint, a muscle or the skin. It needs
separate, tested safety functions and a check by experts before the first person wears it (topic E7.6 of the lecture).

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

The model person lifts twelve boxes of 2 kg with each arm. One arm is bare, and it brings all twelve boxes to the shelf. The other arm wears a sleeve of
0.6 kg with a motor. The motor pulls as strongly as the muscle, so it does half of the pulling. Before the first lift the person does not know how this feels.

1. By how many percent is the effort of the arm with the sleeve smaller than the effort of the bare arm?
2. How many of its twelve boxes does the arm with the sleeve bring to the shelf?
3. If a box is lost: which one, and does the hand open too high or too low?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/help_at_the_elbow.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A person lifts twelve boxes of 2 kg with each arm. One arm wears a sleeve with a motor, the
   other arm does not. A run is about 34 seconds of simulated time, with several people a little longer.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**. Every experiment begins with the delivered values and changes only
  what is written below. If you change the program by hand, put the old values back before the next experiment.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the torque of the muscles of both arms and of the motor. Plus pulls the hand up, minus pushes it down. The green line shows when a box is in the
  hand with the sleeve. The drawing below appears at the end. With one person it shows the effort in each lift and what happened to each box:
  ✓ on the shelf, ↑ too high, ↓ too low, – not picked up. With several people it shows one circle for each person, and how many boxes this person brought to the shelf.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/sleeve/sleeve.py`. The nine values at the top are the same as in the panel. You can also change them there:
save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

## How to read the results

| Number | Meaning |
| --- | --- |
| Change of the effort | **Effort:** for each lift, with the way back and the pause after it, the average *size* of the muscle torque at the elbow. Size means without the sign: pushing down counts, too. Then the average of the twelve lifts. It is compared with the bare arm of the same person. Minus is good. It is not work in the sense of physics, and not the energy that the body uses |
| 95% interval | only with several people. If you repeat the test with many other groups, about 95 of 100 such intervals contain the average of all people like these. This one may miss it |
| Boxes on the shelf | with the sleeve; "Bare arm" is the other arm. The shelf is at 115°. A box counts if the arm is between 103° and 127° when the hand opens. Too high: the box drops and lies on the table. Too low: it comes down again in the hand. If the hand is not back at the table when the next lift begins (within 12°), it gets no box: not picked up |
| Hand opens in the last lift at | the angle of the elbow at this moment, only with one person |
| Own part of the lifting work | how much of the work on the way up and at the top (torque times angle) the muscles do. The rest does the motor |
| Largest cuff force from the motor | the torque of the motor divided by 20 cm. The weight of the sleeve and a tight belt would come on top. It does not say how the cuff feels |

**Which people:** `GROUP` is the start number of all random numbers. The same number gives exactly the same run again. With one person it
changes only the pauses and the noise of the muscle signal. With several people it also brings other people. Our tables use the groups 1 to 5.
Keep the number when you compare two settings.

## Nine experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | The motor pulls as strongly as the muscle. How much smaller is the effort of this arm? (Your guess from the beginning) |
| 2 | `HELP = 0.0` | The motor is off, the sleeve stays on the arm. What does it cost? |
| 3 | `LATE = 0.2`, then 0.4 and 0.6 (`HELP` is 0.5 again) | Which is the first of these delays with more effort than without the sleeve? And what happens to the boxes? |
| 4 | `HELP = 0.65`, then 0.75 and 0.9 | If half is good, is more better? |
| 5 | `LISTEN = "movement"` and `"spring"`, both with `HELP = 0.5` and with 0.35 | The sleeve does not listen to the muscle any more. Which of the two helps more, if both have the same share? |
| 6 | `BATTERY = 11` with `HELP = 0.35`, then with 0.5 | After eleven lifts the motor stops. What happens to the twelfth box? |
| 7 | `STRENGTH = 8.0`, `HELP = 0.7`, then also `AS_NEEDED = True` | A weak arm wants to practise. In which run do the muscles do more of the lifting work? |
| 8 | `PEOPLE = 12`; then with `GROUP = 3`; with `FITTED = True`; with `LISTEN = "movement"` | One setting for everybody. Does the sleeve help all twelve? |
| 9 | your own `own_rule` | Can you beat "movement" for twelve people, without fitting? |

**Movement and spring (5).** "movement" gives a fixed share of the weight while the elbow turns upwards faster than 10° per second. The "spring" gives
the same share all the time, also on the way down with an empty hand. The weight is the one of arm, sleeve and box at this angle, so both torques change with the angle.

**As much as needed (7).** `HELP` is the share of the first lift. After each lift: next share = min(0.85, 0.85 · share + 0.02 · max(0, missing − 10)),
where *missing* are the degrees between the hand and the shelf. The help gets smaller, and something is added only if more than 10° were missing. With
`HELP = 0` the motor stays off.

**Fitted (8).** An ideal fitting: the program knows the strength of the muscle signal of each person without any error. A real device would have to
measure it, and a measurement has an error. The switch changes something only with several people and a rule that uses the muscle signal.

**Your own rule (9).** `arm.muscle` comes early, but it is a different number for each person. `arm.speed` shows that the arm really moves, but it comes
later. Do it like this:

1. Press *movement, group 1*. Write down the effort, the boxes and the cuff force.
2. Change the function `own_rule` in `sleeve.py` and save the file. The rule "movement" stays as it is.
3. Press *your rule, group 1*. You win if the same twelve people have less effort than with "movement" and bring at least as many boxes to the shelf, with
   at most 40 N from the motor under the cuff. 40 N at 20 cm are 8 Nm, so `min(8.0, ...)` keeps this rule. No fitting.
4. Do the same with the groups 2 to 5, and at last with a group that you have never used. A rule that you tuned on one group may fit only this group.

## What we measured

Webots R2027a, one person, mean of the groups 1 to 5. The range of the five runs stands in brackets.

| Experiment | Effort | Own part | Boxes of 12 | Hand opens in the last lift at | Cuff force |
| --- | --- | --- | --- | --- | --- |
| 1. As delivered | −41% (−42 to −40) | 46% | 10.8 (10 to 11) | 111° (108 to 112) | 47 N |
| 2. Switched off | **+16%** | 100% | 12.0 | 111° | 0 N |
| 3. 0.2 s late | −37% (−38 to −36) | 46% | **3.8** (2 to 5) | 128° (126 to 131) | 50 N |
| 3. 0.4 s late | −12% (−13 to −10) | 53% | **0.0** | 144° (144 to 145) | 50 N |
| 3. 0.6 s late | **+30%** (+28 to +33) | 65% | **0.0** | 145° | 50 N |
| 4. Share 0.65 | −53% (−54 to −50) | 30% | 10.6 (10 to 11) | 107° (104 to 110) | 50 N |
| 4. Share 0.75 | −46% (−49 to −43) | 19% | **5.8** (4 to 8) | 103° (99 to 107) | 50 N |
| 4. Share 0.9 | −41% (−42 to −40) | 9% | **4.2** (3 to 6) | 99° (93 to 106) | 50 N |
| 5. Movement, 0.5 | −28% (−29 to −28) | 58% | 11.0 | 120° | 24 N |
| 5. Spring, 0.5 | −13% (−14 to −12) | 56% | 9.0 | 122° | 24 N |
| 5. Movement, 0.35 | −18% | 70% | 11.0 | 116° | 17 N |
| 5. Spring, 0.35 | −14% (−15 to −14) | 69% | 11.0 | 119° | 17 N |
| 6. Battery for 11 lifts, share 0.35 | −18% (−18 to −17) | 66% | 10.0 | 93° (92 to 93) | 27 N |
| 6. Battery for 11 lifts, share 0.5 | −32% (−34 to −31) | 49% | 9.8 (9 to 10) | 86° (86 to 87) | 47 N |
| 7. Weak arm, always the same help | −65% (−68 to −63) | 24% | 8.8 (7 to 10) | 105° (101 to 108) | 50 N |
| 7. Weak arm, as much as needed | −46% (−48 to −44) | 55% | 8.4 (8 to 9) | 129° (122 to 145) | 50 N |

No range means that all five runs give the same rounded number. The bare arm brings all twelve boxes to the shelf. In experiment 7 the bare weak arm brings none.

Which boxes are lost? As delivered and with late help: too high. In nearly all runs with help the first box is one of them; with "movement" and 0.5 it is the second one. With a share of 0.75, 21 of the 60 boxes of the five
runs were too low and 10 too high, with 0.9 it was 29 and 10.

In experiment 7 the muscles do more of the lifting work with help as needed in each of the five runs. The number of boxes has no
clear direction: with help as needed it was smaller in three runs, the same in one and larger in one.

| Experiment 8, five groups of twelve people | Average of the five groups | The averages of the groups | Smallest gain of one person | People who need more effort | Boxes |
| --- | --- | --- | --- | --- | --- |
| One setting for all | −28% | −30, −32, −22, −28, −30 | 1% | 0 of 60 | 10.9 |
| Fitted to each person | −40% | −41, −40, −39, −41, −41 | 34% | 0 of 60 | 10.7 |
| Listens to the movement, not fitted | −29% | −29, −28, −29, −28, −29 | 21% | 0 of 60 | 8.5 |

We also calculated many people with the same model outside Webots. For 2,400 people the average is −31%, and 1.5% of them need *more* effort with
the sleeve than without. For 12,000 other people the average is −31%, too.

**Experiment 9**, share 0.5, in Webots:

| Group | 1 | 2 | 3 | 4 | 5 | All |
| --- | --- | --- | --- | --- | --- | --- |
| "movement": effort | −29% | −28% | −29% | −28% | −29% | −29% |
| "movement": boxes of 12 | 8.7 | 7.8 | 5.7 | 11.3 | 9.1 | 8.5 |
| the larger one of "movement" and "muscle": effort | −37% | −37% | −34% | −35% | −37% | −36% |
| the larger one of "movement" and "muscle": boxes | 10.0 | 10.0 | 8.1 | **10.4** | 9.3 | 9.6 |

The second rule in one line, for `own_rule(arm, share)`. Its largest cuff force is 40 N:

    return min(8.0, max(share * arm.heavy if arm.speed > 10 else 0.0, share / (1 - share) * arm.muscle))

It wins in four groups and loses in group 4, where the simple rule is already good. So it is a candidate and no solution. In a calculation without Webots we
tried 14 mixtures of the two signals. None of them won in all five groups. The bare arms bring 11.9 boxes to the shelf, so there is room for a better rule.

**What to take away**

- The sleeve is a load before it is a help. Compare it with the bare arm, not with the motor switched off.
- The same help at the wrong time makes the work harder.
- Read the effort and the boxes together. Help that is 0.2 s late looks good in the effort, but only 4 of 12 boxes land on the shelf.
- More help makes every correction stronger, also the late ones. Then the arm swings, and the hand opens too low or too high.
- Less effort is good at work. For practice, look at how much the person still does.
- One good result for one person says little about the next one. Fitting makes the result more equal.

## What the simulation leaves out

- **The two arms** of a person are exactly equal here, so the difference between them is the effect of the sleeve. The arms of a real person are not equal, and one test with
  two arms contains this difference, too.
- **The person** is a model with a plan, a habit and late corrections. It has no pain, no fear, no shoulder that moves, no second muscle that
  tightens against the first one, and it never does something new in the middle of a lift. It never recovers either: experiment 7 shows who
  does the work, and not whether practice helps.
- **Where the numbers come from:** the form of the tiredness is from Frey-Law and others (2012), the idea that people save effort from Emken and
  others (2007). Masses, delays, stiffness and the differences between the people are plausible values that we chose. You find them at the top of `people.py`.
- **The muscle signal** is the wish of the muscle with noise and one factor for each person. Real signals also change with sweat, with the angle and from day to day.
- **The skin** is one force on one cuff. There is no pressure, no rubbing, no heat and no time. The 50 N follow from the motor (10 Nm at 20 cm). They are no
  limit for people, and a smaller number does not mean that the cuff is comfortable.
- **The axis** of the motor sits exactly on the axis of the elbow. Lecture E7.1 shows what happens if it does not.
- **The box** sticks to the hand until the hand opens. A dropped box does not fall and does not hit anybody: it is shown on the table at once. The next lift has a new box.
- **The delay:** the program works in steps of 4 ms. `LATE` is rounded to such steps, and even with `LATE = 0` the motor answers one step late.
- **An empty battery** switches the motor off at once, also the help that was still on its way. What a real device should do in this moment has to be found out for the device and
  its task: the arm may hold something heavy.
- The motor does not get warm.

## Going further

- Find the largest delay that still helps when the person moves twice as fast. In the class `Person` in `people.py`, change `self.lift` from 0.90 to 0.45 seconds.
- Put the motor of the sleeve (its 0.6 kg) near the shoulder. How large is the change for "switched off"?
- Take away the noise (`self.noise = 0`). Can you make the filter in `device.py` (`SMOOTH`) shorter, and what do you gain?

---
World and program written for this course. You may change and reuse them freely.
