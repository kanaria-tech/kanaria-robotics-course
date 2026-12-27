# D5: The first year at work

Introduction to Robotics, exercise for lecture D5. Not collected, not graded.

The robot hand of lecture D0 has learned red cups. Now it works at the counter of a canteen, 100 cups in a week, for 40 weeks. In week 13
something changes. You decide when the robot learns again, from which cups, and whether a new version may go to nine other canteens.

## Before you start the program: a guess

The first run starts by itself as soon as the program runs. It is experiment 2, so write your guess down now.

In this run the robot never learns again. It works for 40 weeks with 100 cups in each week, so with 4,000 cups. In the first twelve weeks all cups
are red, and it has learned red cups. From week 13 on all cups are blue, and it has never seen a blue one. From week 27 on about half of the cups are red again.

1. How many of the 100 cups of week 13 does it miss?
2. How many of the 4,000 cups does it miss in the whole year?

## Start

1. You need Python 3.8 or newer (https://www.python.org) and a browser. You need no Webots, no other package and no internet.
2. Open a terminal in this folder and type `python3 start.py`, on Windows `py start.py`.
3. The **control panel** opens in your browser. If it does not, copy the address from the terminal.
4. To stop, press Ctrl+C in the terminal.

Without the page: `python3 start.py --once` runs one year with the values in the program and prints the result.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** how many of 100 cups the version at work would grasp if all of them were dry, for cups of this week and for cups of the first day.
- **At the counter:** twelve cups of this week with the hand and what the camera sees, the whole year week by week, the newest version
  against the one before, the notebook as it is now, and the ten canteens. The marks: ! alarm, ▲ a new version goes to all ten canteens,
  △ it works only here, ✕ it works nowhere. With the two exams a dashed line shows what exam 2 needs.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Slow, to watch** and **Fast** at the top: a year takes from about a second to about a minute.

The program is `controllers/first_year/first_year.py`, and you can read all of it. The values at the top are the same as in the panel.
The panel never changes your file.

## The little world

- One row of 16 pixels, a cup of 80 mm, and 10 mm of room on each side of it, as in the exercise of D0. The network has 8 neurons and
  401 numbers. On the first day it learned 400 pictures of red cups.
- **Two ways to miss a cup:** the hand comes down more than 10 mm beside the middle of the cup, or the cup is wet and slips out of the hand.
  "Missed cups" counts both. "Grasps ... of 100 dry cups", the curve and the exams count only the first, because no network can dry a cup.
- **The hand feels** whether it holds a cup. In this little world it then knows the exact place of the cup, too. If it has missed the cup, only
  a person with a ruler can say where it stood. This takes about 15 seconds. (Here the person can still do so for a cup of the last weeks.)
- **Not every bad week is a change.** In one of six weeks many cups are wet: then about ten more of 100 slip out of the hand.
- **What can change:** the colour of the cups, the light, the place of the camera, the place of the cups. A change begins in week 13. "A few
  blue cups" means that chance makes each cup blue with 5%: about five in 100, in some weeks one, in others ten.
- **Learning again:** the robot takes 40 cups of the last four weeks and puts them into its **notebook**, which keeps the newest 160. Then it
  trains 8,000 steps from the newest version. Half of the steps use the notebook, the other half pictures of the first day. With `OLD = 0`
  there are no pictures of the first day, but the notebook can still hold red cups of the weeks before.
- **Who measures?** With `KEEP = "any"` or `"missed"` a person measures all chosen cups, also those that the hand has held. With `"grasped"`
  the robot takes the places from its hand, and nobody measures. If there is no cup to learn from, there is no new version.
- **With "one number"** it calculates the average error of 40 cups of the newest week and moves the last bias of the network by it. It uses
  no older cups, because they may be from before the push, and no pictures of the first day. This number stays in this canteen.
- **An example is for learning or for the exam, never for both.** Cups of an exam never come into the notebook, and no cup is measured twice.
- **The list for the alarm** begins again after every alarm, because a person has come, and after every training, also if the exams refuse the
  new version.
- **The nine other canteens** have the same robot, and there every week is like the first day, without wet cups. Each of them sees the same
  100 cups in every week. No exam uses these cups.

## Nine experiments

Write down your prediction before you press Run. The buttons in the panel set all values. If you change the program yourself, begin each line
with the delivered values: `CHANGE = "blue cups"`, `LEARN = "never"`, `ALARM = "limit"`, `LIMIT = 15`, `KEEP = "missed"`, `LABELS = 40`,
`OLD = 400`, `CAN_CHANGE = "all numbers"`, `GATE = False`, `SEED = 1`.

| No. | Change these values | Question |
| --- | --- | --- |
| 1 | `CHANGE = "nothing"`, then also `LIMIT = 5` | How often does the alarm ring without a reason? |
| 2 | nothing | How many of the 100 blue cups of week 13 does it miss? |
| 3 | `LEARN = "after an alarm"`, `OLD = 0` | What happens when the red cups come back? |
| 4 | `LEARN = "after an alarm"`, with `OLD = 40`, then 400 | Are a few old pictures enough? |
| 5 | `CHANGE = "a few blue cups"`, with `LEARN = "after an alarm"`, the same with `LIMIT = 5`, then `LEARN = "every 4 weeks"` and `"never"` with `LIMIT = 15` | Which rule misses the fewest cups? |
| 6 | `CHANGE = "a few blue cups"`, `LEARN = "after an alarm"`, `LIMIT = 5`, with `KEEP = "any"`, `"missed"`, `"grasped"` | From which forty cups does it learn most? |
| 7 | `CHANGE = "camera moved"`, `LEARN = "after an alarm"`; then also `CAN_CHANGE = "one number"`, `KEEP = "any"` | Which of the two repairs is better? |
| 8 | `CHANGE = "camera moved"`, `LEARN = "after an alarm"`, with `GATE = False`, then `True` | What do two exams do before a new version goes out? |
| 9 | `CHANGE = "a few blue cups"`, `LEARN = "after an alarm"`, `ALARM = "mine"` | You write the alarm |

**Experiment 7** compares two complete repairs. They differ in the numbers that may change, in the cups that they use, and in the canteens that
get the result. The lecture compares them with the same 40 cups, too (D5.G10).

**Experiment 9:** open `controllers/first_year/my_alarm.py`. As delivered it rings above 15 missed cups. Change it and save the file. The text
output tests your rule in 200 invented quiet years, and 200 times in ten weeks in which about 5 of 100 cups are blue. These years are the same
for every rule. In this test, too, the list begins again after each alarm. Your rule is better if it beats both numbers of the delivered one:
0.5 false alarms in a quiet year, and blue cups noticed within ten weeks in 60 of 100 cases. The average wait in the text output counts only
the cases in which the alarm rang.

## What we measured

30 robots, each with its own start, its own cups and its own year (`SEED = 1` to `30`). First the middle one (median), in brackets the
lowest and the highest. "Missed here" and "others" are cups of the whole year: of 4,000 here, and of 36,000 in the nine other canteens. Here
the wet cups that slipped are counted, too; in the nine others no cup is wet. "Measured" are all cups that a person has measured with the
ruler, for learning and for the exams, also the ones that the hand had grasped.

| No. | Rule | Missed here | Missed in the nine others | Measured by a person | Also look at |
| --- | --- | --- | --- | --- | --- |
| 1 | alarm above 15 | 139 (65 to 254) | 340 (40 to 1,640) | 0 | 0 (0 to 2) false alarms |
| 1 | alarm above 5 | 139 (65 to 254) | 340 (40 to 1,640) | 0 | 7.5 (2 to 20) false alarms |
| 2 | blue cups, never learns | 2,061 (2,014 to 2,136) | 340 (40 to 1,640) | 0 | grasps 5 (2 to 9) of 100 blue cups |
| 3 | after an alarm, no pictures of the first day | 477 (403 to 604) | 10,391 (4,688 to 13,295) | 320 (160 to 520) | |
| 4 | 40 pictures of the first day | 473 (360 to 642) | 3,062 (1,710 to 5,402) | 340 (160 to 600) | |
| 4 | 400 pictures of the first day | 446 (319 to 577) | 1,322 (689 to 2,680) | 260 (160 to 520) | |
| | blue cups, alarm above 5 | 420 (304 to 632) | 948 (383 to 2,149) | 880 (440 to 1,280) | |
| | blue cups, every week | 470 (354 to 639) | 488 (194 to 1,943) | 1,600 | |
| | blue cups, every 4 weeks | 898 (729 to 1,101) | 1,156 (372 to 2,324) | 400 | |
| 5 | few blue cups, never learns | 269 (207 to 391) | 340 (40 to 1,640) | 0 | |
| 5 | alarm above 15 | 292 (216 to 408) | 1,025 (160 to 2,118) | 120 (0 to 240) | worse than never in 21 of 30, better in 4 |
| 5, 6 | alarm above 5, missed ones first | 199 (137 to 299) | 491 (225 to 1,467) | 520 (320 to 920) | better than never in 30 of 30 |
| 5 | every 4 weeks | 237 (172 to 351) | 812 (292 to 1,864) | 400 | better than never in 23 of 30 |
| | every week | 177 (122 to 264) | 251 (70 to 1,374) | 1,600 | |
| 6 | any forty | 214 (172 to 329) | 391 (212 to 1,295) | 640 (400 to 1,240) | blue cups at the end: 57 of 100 |
| 6 | only grasped ones | 252 (200 to 336) | 195 (67 to 1,154) | 0 | blue cups at the end: 5 of 100 |
| | camera pushed, never learns | 2,562 (2,043 to 2,730) | 340 (40 to 1,640) | 0 | |
| 7, 8 | all 401 numbers, no exams | 576 (308 to 1,032) | 11,661 (5,798 to 18,993) | 400 (120 to 960) | the nine others at the end: 40 of 100 on average |
| 7 | one number | 328 (265 to 427) | 340 (40 to 1,640) | 80 (40 to 280) | fewer missed here than "all numbers, no exams" in 30 of 30 |
| 8 | all numbers, two exams | 555 (343 to 720) | 440 (40 to 1,640) | 990 (270 to 1,800) | 7 of 336 versions went to all ten |
| 9 | as delivered | as "alarm above 15" | | | 0.5 false alarms in a quiet year, noticed in 60 of 100 cases |

**No rule wins everywhere, and "best" depends on what you count.** After the large change the alarm above 15 misses about as many cups here as
"every week" (fewer in 16 of 30 robots, more in 14), with less than a sixth of the measured cups. But in the nine others it misses 1,322
instead of 488. When the light gets weaker slowly (`CHANGE = "less light"`), learning every week misses 225 (136 to 382) cups, an alarm above 5
misses 255 (189 to 407), every 4 weeks 333 (213 to 603), and an alarm above 15 misses 343 (284 to 472).

**The exams protect the others.** They greatly reduce the damage there, in 30 of 30 years. It is not zero: a version that passes may lose
2 of 100 cups, and in 5 of 30 years the nine others missed more cups than without any update. For our own canteen the result is not clear: 555
against 576 missed cups, fewer in 20 of 30 robots and more in 10. The exams cost about two and a half hours of a person in a year.

**Experiment 7** compares two whole strategies. "One number" fits the cause, needs the fewest measured cups and stays in this canteen.

**One solution of experiment 9.** Count a week as at most 6, subtract 4, add up, and never go below 0. Ring when the sum is above 4. In the test
of the program it rings 0.4 times in a quiet year and notices the blue cups in 100 of 100 cases, after about four weeks. So it beats both numbers.
In the year with a few blue cups it missed 250 (176 to 379) cups, more than the simple alarm above 5 (199), but it called a person less than half
as often: 240 measured cups instead of 520. So a better alarm is not yet a better year: the network also needs enough cups to learn from.
Now try `CHANGE = "nothing"`, `LEARN = "never"`, `ALARM = "mine"`, `SEED = 5`. Robot 5 misses more cups than all others from the first day on.
There the sum rings 7 times in the quiet year. Are these false alarms?

## What this little world leaves out

One change comes at a known time, and only one. At a real place several things change at once, and the date is often unknown. Every cup stands
upright and alone. The person with the ruler never makes a mistake. A wet cup slips out of the hand at once, and a dry cup never moves while the
fingers close. Nobody walks through the picture, so no picture has to be protected. The nine other canteens never change, so exam 2 is easy to write; in reality they change, too,
and differently. And a missed cup costs nothing here.

**The arm in this program cannot hurt anybody. A real one can.** Before somebody cleans the lens, turns the camera back or measures under the arm:
arm down on a support, power disconnected, checked. An emergency stop is not enough. Check the calibration before the robot works again. A good
result in an exam with cups says nothing about the safety of people.

## Going further

- Take `CHANGE = "less light"` and find a rule that misses fewer than 300 cups with fewer than 600 measured ones
  (middle value of several robots). It exists: try the limit first.
- Set `GATE = True` with blue cups and compare the two columns "missed". Which exam stops more versions? Is 2 of 100 the right limit?
- Change the function `worth_keeping`: half of the cups missed ones, half by chance. What can you now say about all cups of the week?

---
The program, the pictures and the numbers were made for this course. Lecture D5 explains every step.
