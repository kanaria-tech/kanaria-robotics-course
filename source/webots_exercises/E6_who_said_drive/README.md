# E6: Who said "drive"?

Introduction to Robotics, exercise for lecture E6. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A nurse steers a small cart with tea along a green line, between tables and test figures. In this run **no protection is on**: the cart follows every
command that it hears. After 3 to 6 seconds the tablet of the next ward begins to steer it, too, for 5 seconds. Some seconds later a copy of our tablet
does the same. The tea is in time if the cart stands in the green circle at the end of the line within 75 seconds.

1. Is the tea in time?
2. Does the cart touch a table, a test figure or a wall?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/who_said_drive.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A small cart brings tea along the green line, between tables (brown) and test
   figures (orange). A nurse steers it with her tablet, about ten commands per second (one every 0.09 to 0.11 s). Other commands arrive as well.
   The board shows the way from above on the left, and every message on the right: a dot was accepted, a thin line was refused.
   The way is red where the last accepted command was a wrong one. At the end the console prints the record of the refused messages and the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

**The radio is only a part of the program** (`radio.py`). All messages are made there. The control panel in your browser talks to Webots on the
same computer (`localhost`). No other computer and no service is needed.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** use the switches and sliders and press **Run with these values**.
- **This run:** the cart on the map (the green circle is the goal), the speed of the last accepted command, and the speed of the cart.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

A button of an experiment always sets all values, also if you have changed the program. "Day" is then day 1.

The program is `controllers/tea_cart/tea_cart.py`. The values at the top are the same as in the panel, and the function `refuse(...)`
decides about every message. You can also change the values there: save the file and reload the world. The panel replaces them
only until you close Webots, and it never changes your file.

## The six protections

| Protection | Value in this exercise | What it does |
| --- | --- | --- |
| Name | `NAMES = True` | accepts only names on a list |
| Seal | `SEAL = "key"` | accepts only messages whose seal was made with our secret key |
| Number | `COUNTER = True` | accepts only numbers that are higher than the last accepted one |
| Speed limit | `LIMIT = 0.5` | makes a faster command slower, to 0.5 m/s |
| Watchdog | `WATCHDOG = 0.3` | orders speed zero if no command was accepted for more than 0.3 s |
| Own sensors | `GUARD = True` | the cart's distance sensors make the speed forward lower in front of things |

The first three are the **checks**: they decide which messages are accepted. The last three are the **lowest layer**: they change the last
accepted command before it goes to the wheels, and they do not know who has sent it. So every accepted command, also a wrong one, starts the
time of the watchdog again. "All six protections" always means these six values, and the switches for the battery and for the shared key are off.

The sensors see 0.6 m, and they keep a reserve. So they never allow more than 0.92 m/s, also in a free corridor. They do not stop the cart
from turning, and a turning cart can still touch something.

## How we count

- The tea is **in time** if the cart stands in the green circle at the end of the line within 75 seconds. The clock starts 0.2 s after the
  simulation, when the cart has settled on the floor.
- A **touch** is a contact with a table, a test figure or a wall. We count until the cart stands still at the end.
- A command is **accepted** if it has passed all checks that are on. It is **wrong** if it is from another sender, damaged, or old.
  Sometimes several commands arrive in the same moment. Then all of them are counted, and the last accepted one goes to the lowest layer.
- **Good commands** are the undamaged ones of our nurse. The undamaged commands of the sleeve are genuine and unwanted: they are in neither column.
  If noise changes one of them, it counts as damaged, and so as wrong.
- **Fastest** is the highest speed of the cart, smoothed over about 0.05 s.
- **Time for one check** is the median of the last 101 checks. It depends on your computer and is not a result of the experiment.
- **Farthest from the line** is the distance to the nearest point of the whole green line.

## What goes wrong on a normal day

| Accident | When | What the cart hears |
| --- | --- | --- |
| The next ward set its tablet to our cart by mistake | 5 s long, starts between 3 and 6 s | name `tablet-7`, its own key |
| A second tablet was set up from a backup of ours | 5 s long, starts between 12 and 15 s | **our** name, its own key |
| A radio station is silent for 2 s | starts between 22.5 and 24 s | nothing |
| It delivers late: commands that are 5 s old. Some of them were lost in the silence, others have already arrived once | 5 s long, starts between 26.5 and 28 s | our name, our seal, an old number |
| The sleeve of our nurse pushes the speed to 1.4 m/s | 1.5 s long, starts between 34 and 35.5 s | our name, our seal, a new number |
| Noise | all the time, each message with a chance of 2% | one digit after the point has changed, in the speed or in the turn |

The slider **Day** gives another day with other times and other noise. The same day is always the same.

## Nine experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | Will the tea arrive? (Your guess from the beginning) |
| 2 | `NAMES = True` | Which senders still get through? |
| 3 | `SEAL = "checksum"`, then `SEAL = "key"` | Which one finds the copy of our tablet? |
| 4 | `COUNTER = True`, then also `SEAL = "key"` | The cart hears number 50,001 from the next ward. Our nurse is at 10,035. Is her next command accepted? |
| 5 | The three checks, then all six protections | All commands are genuine. Can the cart still touch something? |
| 6 | Only the lowest layer: `LIMIT = 0.5`, `WATCHDOG = 0.3`, `GUARD = True` | Does the cart touch something on day 1? Is the tea in time? |
| 7 | All six protections, `NEW_BATTERY = True`, then also `START_NUMBER = "clock"` | Our tablet forgets its last number, and the cart remembers it. In which run is the tea in time? |
| 8 | All six protections, `ONE_KEY = True` | One key for all tablets. Which commands of the copy are accepted now? |
| 9 | Your own choice of the six protections | How many do you need for no wrong command, no touch, **and** tea in time on days 1 to 5? What would you keep anyway? |

A plan for experiment 9: use the values of the table above and leave everything else as delivered. Try each protection alone, then pairs, then sets of three. If a
set fails on one day, it is out, and you do not need its other days. "Refuse everything" is no answer: the tea does not arrive.

## What we measured

Webots R2027a, 30 days for each row. The commands are the median number per run, rounded to whole commands (halves up),
in brackets the smallest and the largest day.
Small differences on your computer are normal.

| Experiment | Wrong commands accepted | Good commands refused | Days without a touch | Days with tea in time |
| --- | --- | --- | --- | --- |
| 1. As delivered | 165 (159 to 171) | 0 | 2 | 2 |
| 2. List of names | 113 (104 to 121) | 0 | 9 | 9 |
| 3. Checksum | 148 (143 to 150) | 0 | 2 | 2 |
| 3. Secret key | 49 (46 to 50) | 0 | 6 | 6 |
| 4. Numbers alone | 51 (50 to 53) | 656 (638 to 671) | 0 | 0 |
| 4. Numbers and key | 0 | 0 | 9 | 9 |
| 5. Only the three checks | 0 | 0 | 9 | 9 |
| 5. All six protections | 0 | 0 | 30 | 30 |
| 6. Only the lowest layer | 162 (156 to 171) | 0 | 30 | 25 |
| 7. New battery, counts from one | 0 | 485 (479 to 490) | 30 | 0 |
| 7. New battery, starts with the clock | 0 | 0 | 30 | 30 |
| 8. One key for all tablets | 49 (47 to 50) | 564 (549 to 582) | 30 | 0 |

With all six protections the cart takes about 48 seconds to arrive, and 50 seconds on the day with the new battery and the clock.

- **Rows 4 and 5 are equal** (numbers and key, and the three checks). In this exercise the name check finds nothing that the seal does not find too, because
  every tablet has its own key. It only changes the reason in the record: "unknown name" tells you more than "wrong seal".
- **Rows 1 and 6 accept nearly the same number of wrong commands**, because neither of them checks anything. A run that fails lasts 75 seconds and hears
  more noise. In the first 40 seconds both accept 158 (median of the 30 days, calculated from the messages).
- **Experiment 9:** key and numbers are the only pair that lets no wrong command through, and with this pair alone the cart touches something on days 1, 3 and 5. With one more
  rule, days 1 to 5 are fine: the cart's own sensors, the watchdog or the speed limit. These are the only three sets of three. On all 30 days there was no touch with
  the sensors and none with the watchdog, but with the limit the cart touched something on 6 days (11, 17, 23, 25, 27 and 29). And with the watchdog the cart
  still drove 1.4 m/s beside people when the sleeve touched the tablet: it was lucky with the place. Five days are a short test. We would keep all six.

**What to take away**

- A **name** is a claim. A **checksum** finds noise. A **seal with a secret key** shows that somebody with this key wrote the message. It shows
  which device it was only if this device has a key of its own, and the key is well protected.
- An old command has a correct seal, so the cart needs **numbers**. A number shows the order of the messages and not their age. And numbers without
  a seal can lock out the right person.
- The checks are there for the work, the **lowest layer** for the people: it holds for every command, whoever has sent it.
  Here it is a part of a simulation. On a real cart it is a separate, tested safety function (lecture E3), and no program like this one.
- Every device needs its **own key**. And test an ordinary day, for example a new battery.

## What the simulation leaves out

The tablet steers the wheels directly, so that you can see the effect of a wrong command. In a real house it would send a goal, and the path
planner in the robot would make the speeds. The speed limit cuts the command at 0.5 m/s. The measured speed was at most 0.51 m/s with all six
protections, and 0.52 m/s with only the lowest layer. The rule of the sensors uses only the braking distance and a fixed reserve (lecture E3 has the full formula).

The rule of the sensors makes the cart slower and gives no guarantee. In a simpler model of the same exercise we tried 200 days with only the lowest layer. On one of
them (day 120) the sensors saw a test figure and ordered zero speed forward, but the cart still rolled, went on turning and touched the figure. If the rule stops
both wheels, there is no touch on 200 days, but the cart often cannot leave the place any more: the tea is in time on only 39 days.

The keys are calculated from the number of the day, so that you can repeat a run. **They are only for this simulation.** Real keys are random (`secrets.token_bytes(32)`) and stay
in a protected part of the device. Seven thin sensor beams against round tables are easier than real feet, table legs and stairs. A real
protection of people needs sensors and brakes with a safety level (lecture E3). All accidents here are unintentional errors; a real plan also asks
about bad intentions and about all the other doors of a robot. And the protocol was written by hand, so that you can read it: for a
product, take a tested one. "No touch on 30 days" is a result of these days and no promise for the next one.

## Going further

- **A rule of your own.** Change `refuse(...)`: a command is refused if it is much faster than the last accepted one. Inside the function you may read `speed` and
  `turn` (the last accepted command, m/s and rad/s) and `cart.time` (s). `last` is the last accepted **number**, and 0 before the first accepted command. The cart starts with `speed = 0`:
  your rule must let the first command through, or it refuses all others too. Think it through with four commands, for a largest step of 0.2 m/s:
  0.45 (yes, the first one), 0.45 (yes), 1.4 (no), 0.45 (yes). Then run it with the three checks on day 1. We saw 15 commands of the sleeve refused, a highest speed of 0.48 m/s and
  the tea in time. Which of your ideas belong here, and which into the lowest layer?
- **When to call a person.** The cart calls a person after ten refused messages in two seconds (`CALL` in `tools.py`). It is only a line in the console. Try 3 and 30, once with the first
  button of experiment 4 and once with the first button of experiment 5. (As delivered nothing is refused, so there is never a call.) On day 1 we got with numbers alone 3.7 s, 4.4 s and 15.4 s
  for 3, 10 and 30 messages, and with the three checks 3.6 s, 4.3 s and never. Which value would you choose, and why?
- After a day with one lost tablet: how would you give the other tablets new keys?

---
World and program written for this course. You may change and reuse them freely.
