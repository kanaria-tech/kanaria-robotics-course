# C9: Take the gap

Introduction to Robotics, exercise for lecture C9. Not collected, not graded.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. It is experiment 1, so write your guess down now.

A white taxi without a driver waits at the end of the station road. Cars come from the left with about 50 km/h and have priority.
The rule of the taxi: go when the next car needs at least 4 seconds until it is here. The driver behind us brakes when our taxi is in his or
her lane, but only after a reaction time. You see three rides, then the program calculates 500 rides with the same rule.

1. **In how many of the 500 rides does the taxi touch another car?**
2. **In how many must the driver behind brake hard**, with more than 4 m/s²? (Everyday braking is 1 to 3 m/s².)

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before.
2. In Webots: File > Open World, then choose `worlds/take_the_gap.wbt`. Nothing is downloaded.
3. If the simulation is paused, press play. A white taxi without a driver waits at the end of the station road.
   Cars come from the left with about 50 km/h and have priority. When the gap is large enough, the taxi turns right and joins them.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

You see three rides. Then the program calculates 500 rides with the same rule, without pictures (5 to 10 seconds),
and prints one line: contacts, hard braking, waiting time.

## The control panel

- **Experiments:** open one, choose what you expect, then press **Run**.
- **Your own values:** move the sliders and press **Run with these values**.
- **This run:** the number of the ride, its waiting time, and curves for all rides that you see. Between two rides the curves have a gap.
  "Gap that the rule uses" is the number that the program compares with the smallest gap. "First car that we see" is the real time until this
  car is here. The two are different when the rule counts metres, or when it expects a car where the view ends. Both curves end when the taxi
  decides to go.
- **Results:** every finished run becomes a line of the table. The waiting time there is the average of all calculated rides, not of the ones that
  you saw. If the window is narrow, scroll the table to the right. You can download it.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/taxi/taxi.py`. The functions `smallest_gap(cars)` and `go(cars, waited)` are the rule. You can also change the
values there: save the file and reload the world. The panel never changes your file.

## What the taxi knows, and what is made simple

- **The cars from the left:** distance and speed, exact, but only as far as `VIEW` (the teal line on the road).
- **Our reaction:** the wheels obey `REACTION` seconds after the decision. The taxi speeds up with 2 m/s².
- **Our wishes:** 50 km/h, and at most 3 m/s² to the side in the bend. They are no limits. With a late reaction the taxi goes over them
  (1.5 s: up to 53 km/h and 4.3 m/s²). The console prints the largest values of each ride that you see. Only the braking has a limit, 7 m/s².
- **Behind a car that stands** the brake holds our taxi. The ride ends as "stopped in time" when it has stood there for 3 seconds without a contact.
- **The other drivers** keep a distance and brake when we are in their lane, but only after their own reaction time.
  Every ride has other drivers. Ride number 7 always has the same ones, so two rules can be compared fairly.
- **The driver who is far too fast** wishes to drive 85 to 100 km/h. Behind a slower car he or she is slower. In front of this driver the road is
  free for 8 seconds more than usual, so the fast driver changes two things: the speed and the spaces between the cars. 1 driver in 100 is
  not 1 ride in 100: in 2% of 10,000 rides such a car came into view while our taxi waited.
- **Hard braking** means more than 4 m/s². Everyday braking is 1 to 3 m/s².
- **Giving up:** a taxi that finds no gap in 180 s gives up. It counts with 180 s of waiting and has its own column.
- All cars are moved by formulas. Tyres, turning over, people and bicycles are missing. The numbers are not numbers of a real road.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing | The next car must be at least 4 seconds away. Is this enough? |
| 2 | `GAP = 3.0`, then 5.0, 6.0 and 8.0 | Compare 6 and 8 seconds: what changes for the driver behind, and for our waiting time? |
| 3 | `GAP = 6.0`, `VIEW = 50`; then also `UNSEEN = True`; then `VIEW = 85` with and without `UNSEEN` | The car sees only 50 m. Does the careful rule protect us? |
| 4 | `OTHERS = "alert"`, then `"distracted"` | The same rule as delivered, other drivers |
| 5 | `GAP = 6.0`, `SURPRISE = "hard braking"`; `FOLLOWING` and `REACTION`: 1.0 and 0.5, 1.0 and 1.5, 2.0 and 1.5, 0.3 and 0.5 | How close may we follow? |
| 6 | `GAP = 4.5`, `RULE = "distance"`, `SURPRISE = "fast driver"`, `SHOW = 0`, `COUNT = 20`, then 4000; then `RULE = "time"` | Do 20 rides show the problem? |
| 7 | Your own rule: `RULE = "own"`, `SHOW = 0`, `COUNT = 1000` | Can you wait less than the 6-second rule and stay as safe? |

Experiments 6 and 7 show no rides in Webots, they only count.

**Experiment 7, step by step**

1. Run "6 seconds" and "6 seconds, fast drivers". These two lines of the table are what you compare with.
2. Change the four lines below `if RULE == "own"` in `go(cars, waited)`, save the file, and run "your rule" and "your rule, fast drivers".
   The lines that stand there ask for `1.5 + speed / 3` seconds. This is a first idea, not a solution.
3. The rule passes if both runs have no contact, no taxi that gave up, hard braking in fewer than 1% of the rides, and less waiting than with 6 seconds.
4. If it passes, set "Number of the first ride" to 5001 and run both rules again. The same ride number always gives the same traffic, so
   running the same rides twice is not a second test.

The delivered program comes back with `RULE = "time"`. Your lines can stay in the file.

## What we measured

First number: the first 500 rides, as in the panel. In brackets: 10,000 rides, calculated with the same program.

| Experiment | Rides with contact | Driver behind brakes hard | Average waiting time |
| --- | --- | --- | --- |
| 1. Gap 4 s | 0 (0 of 10,000) | 42% (40%) | 4.3 s (4.0 s) |
| 2. Gap 3 s | 101 (1,706 of 10,000) | 55% (51%) | 2.1 s (2.2 s) |
| Gap 5 s | 0 (0 of 10,000) | 19% (19%) | 7.2 s (6.7 s) |
| Gap 6 s | 0 (0 of 10,000) | 0% (0.2%) | 11.0 s (10.7 s) |
| Gap 8 s | 0 (0 of 10,000) | 0% (0%) | 24.7 s (23.4 s) |
| 3. Gap 6 s, sees 50 m | 6 (103 of 10,000) | 47% (44%) | 3.9 s (3.7 s) |
| ... expects a car where the view ends | 0 (0 of 10,000) | 0% (0%) | never starts |
| ... expects a car, and sees 85 m | 0 (0 of 10,000) | 0.8% (1.2%) | 10.8 s (10.5 s) |
| ... expects nothing, and sees 85 m | 0 (0 of 10,000) | 0.8% (1.2%) | 10.8 s (10.5 s) |
| 4. Gap 4 s, alert drivers | 0 (0 of 10,000) | 37% (35%) | 4.3 s (4.0 s) |
| distracted drivers | 27 (519 of 10,000) | 49% (47%) | 4.3 s (4.0 s) |

Experiment 6, gap 4.5 s, 1 driver in 100 far too fast. In metres the rule asks for 4.5 s × 13.9 m/s = 62.55 m.

| Rule | Rides | With contact | Driver behind brakes hard | Average waiting time |
| --- | --- | --- | --- | --- |
| in metres | 20 | 0 | 30% | 6.8 s |
| in metres | 4,000 | 15 | 25% | 6.1 s |
| in seconds | 4,000 | 0 | 30% | 5.2 s |

Experiment 5, gap 6 s, the car ahead brakes as hard as it can. In a few of the 500 rides it is too far away when it should brake, and nothing
happens. The panel shows both numbers: "With contact" and "Car ahead braked hard".

| Wished time to the car ahead | Our reaction | Real time when it began to brake (median) | Rides with contact | Rides in which the car ahead braked hard | Share of these (10,000 rides) |
| --- | --- | --- | --- | --- | --- |
| 1.0 s | 0.5 s | 1.5 s | 0 | 476 | 0% (0%) |
| 1.0 s | 1.5 s | 1.7 s | 444 | 474 | 94% (94%) |
| 2.0 s | 1.5 s | 2.7 s | 0 | 471 | 0% (0%) |
| 0.3 s | 0.5 s | 0.9 s | 309 | 477 | 65% (66%) |

The wished time is a setting of the rule that moves the taxi. It is not the measured time. In the second line the real time was 1.7 s and our
reaction 1.5 s, and still nearly all rides ended in a contact. Two reasons (medians of 300 rides): our taxi drove 39 km/h and the car ahead only
30 km/h, and our taxi did not brake with full force at once. It reached full braking 2.3 s after the car ahead had begun.

**What to take away**

- A ride without contact is not yet a good ride. With 4 s, the driver behind often has to brake hard: in 4 of 10 rides.
- "No contact in 10,000 rides" is a count and no proof. It says that contacts are probably rarer than 3 in 10,000 rides (rule of three, lecture
  E3.2), and only in this simple model.
- "I see no car" is not "there is no car". A rule of 6 s needs a view of 6 s × 13.9 m/s = 83.4 m, so 85 m on the slider. The car that we imagine at the
  end of the view is a fixed test: with 85 m it is 6.1 s away and never stops the taxi, with 50 m it is 3.6 s away and always does. It does not
  make the taxi see more. It forbids the taxi to leave where the view is too short. And it drives 50 km/h: for a hidden car with 60 km/h 85 m are only 5.1 s.
- A larger gap costs more and more time: from 6 s to 8 s the average waiting time grows from 10.7 to 23.4 s. Hard braking falls from 19 to 0 of 10,000 rides.
  From 7 s to 8 s our counts did not change any more.
- If both cars drive equally fast and brake equally hard at once, the time to the car ahead must be longer than our own reaction time. This is the
  least that we need. Whoever comes nearer, or brakes in steps, needs more: experiment 5.
- 20 rides showed no contact, and still the rule is bad. One fast driver was on the road in these rides (ride 16), but only after our taxi had left.
  The first contact is in ride 26. A gap in seconds counts a fast car correctly, a gap in metres does not.
- Experiment 7, 1,000 rides for each run, first with rides 1 to 1,000, then with 5,001 to 6,000. The first idea, `1.5 + speed / 3` seconds,
  does not pass: with normal drivers hard braking in 0.9% and 0.6% of the rides, but with fast drivers in 1.3% and 1.0%. It waits 0.3 to 0.8 s less than
  the rule with 6 seconds. A fixed gap of 5.95 s passes all four tests, the highest share is 0.9%, and it saves only 0.2 to 0.3 s. We found no rule that
  is much better than one good number. The first idea lets the taxi go before slow cars that are only 5.3 to 5.9 s away. And a fast car can still be
  beyond the view: 120 m are 6 s only up to 72 km/h. (Fewer than 10 of 1,000 rides is a hard test: chance alone moves such a count by some rides.)

## Going further

- Let the taxi speed up with more than 2 m/s² (`PICK_UP` in `traffic.py`). Which gap is enough now? Look at the speed and at the push to the side
  that the console prints. And who sits in the taxi?
- Imagine that a queue grows behind you. Make a rule that takes a smaller gap after 30 seconds of waiting: `waited` is the time since the ride
  began. Is this fair to the others?

---
World and program written for this course. You may change and reuse them freely.
