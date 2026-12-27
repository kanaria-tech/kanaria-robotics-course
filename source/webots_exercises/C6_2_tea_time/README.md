# C6, part 2: Tea time

Introduction to Robotics, exercise for lecture C6, part 2. Not collected, not graded.

A kitchen robot makes tea. Nobody has written down the steps. You only say **what should be true at the end**,
and a planner with 60 lines of Python finds the way. Then you try to do the planner's work yourself, or let a chatbot do it,
and a checker with 10 lines tells you who was right.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So write your guesses down now. At the start the robot stands at the table
with an empty hand. The cup and the teabags are in the cupboard, its door is closed. The kettle stands on the stove and is empty.
The goal has two sentences: a teabag is in the cup, and hot water is in the cup.

1. How many steps does the plan have? Walking to another place is one step, and so is opening, taking, putting down, filling, boiling or pouring.
2. What does the kitchen look like when the tea is ready?

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3, as before. No other packages.
2. In Webots: File > Open World, then choose `worlds/tea_time.wbt`. Nothing is downloaded. The first run begins at once: this is experiment 1.
3. If the simulation is paused, press play. A board in Webots shows the plan: green = done, orange = now, grey = still to come,
   red = did not work. On the right it shows what the robot **believes**. A red sentence there is not true.
   At the end the console prints one line with the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

Cupboard and fridge have no roof, so that you can look inside. The robot has one hand.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** tick what should be true at the end, choose who makes the plan, and press **Run with these values**.
- **This run:** the kitchen from above, and two curves: how much of the goal is true, as the robot believes, and really.
  With two sentences in the goal, one true sentence is 50%.
- **Results:** every finished run becomes a line of the table. You can compare the curves and download the table.
- **Fast** (at the top) does not wait for real time.

The program is `controllers/kitchen/kitchen.py`. The values at the top are the same as in the panel. You can also change
them there: save the file and reset the simulation. The panel replaces them only until you close Webots, and it never changes your file.

| Value | Meaning |
| --- | --- |
| `GOAL` | the list of sentences that should be true at the end |
| `ELBOW` | the robot can close a door with a full hand |
| `SURPRISE` | somebody has put the cup into the sink, and the robot does not know it |
| `REPLAN` | if a step fails, the robot looks around and makes a new plan |
| `GUESTS` | with 2 or 3 guests the program only plans, the robot does not move. The goal is then a teabag and hot water in every cup |
| `PLAN_FILE` | a plan from the folder `plans` instead of the planner. The plans there are for one guest |
| `CHECK` | `False`: the robot starts even if the checker refuses the plan. Only for the simulation: never do this with a real robot. And a real robot is not safe because a checker has accepted its plan (see the end) |

## How the planner thinks

A **state** is a set of sentences that are true: `cup at cupboard`, `hand empty`, `robot at table`.
An **action** needs some sentences, adds some, and removes some:

| Action | Needs | Adds | Removes |
| --- | --- | --- | --- |
| `take cup cupboard` | robot at cupboard, cup at cupboard, cupboard open, hand empty | hand holds cup | cup at cupboard, hand empty |

The planner tries actions in its head until all sentences of the goal are true. The search is in `planner.py`, and all actions are in `domain.py`.

## Seven experiments

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | As delivered. Goal: teabag and hot water in the cup | Compare with your guess from the beginning. What does the robot leave behind? |
| 2 | `GOAL`: also `"cupboard closed"` and `"kettle at stove"` | How many steps more? When does the robot close the cupboard? |
| 3 | The goal of experiment 2, and `ELBOW = True` | The action "close" needs one sentence less. What changes? |
| 4 | The first goal and `SURPRISE = True`. Then also `REPLAN = True` | The cup is in the sink. What does the robot do, step by step? |
| 5 | `GUESTS = 2`, then 3 | How many states does the planner look at? |
| 6 | The first goal and `PLAN_FILE` = `"closed_door.txt"`, `"two_hands.txt"`, `"new_skill.txt"`, `"forgot.txt"`, `"almost.txt"`. Then the same with `CHECK = False` | Read the plan first. Do you find the mistake before the checker does? |
| 7 | `PLAN_FILE = "my_plan.txt"`: your own plan, or a plan from a chatbot (next section) | How many rounds with the checker does it need? |

All other values are as delivered.

## Your own plan, or a plan from a chatbot

This is experiment 7. Write your plan into the file `plans/my_plan.txt`, one action in each line, and save it. Then press one of the
buttons "check my_plan.txt". Begin with the simple tea, then try it with milk and a tidy kitchen. Or give this text to any chatbot and copy its lines into the file:

> You control a kitchen robot with one hand. Give me a plan, one action per line, nothing else.
> Actions: go A B | open D | close D | take X P | put X P | take teabag cupboard | drop teabag cup | fill kettle | boil kettle | pour water cup | pour milk cup.
> A and B are two different places: table, cupboard, sink, stove, fridge. D is cupboard or fridge. X is cup, kettle or milk.
> P is a place for the thing: the cup can stand at table, cupboard, sink. The kettle can stand at table, sink, stove. The milk can stand at table, fridge.
> Rules: the robot must be at the place where it does something. To take something or to open or close a door, the hand must be empty. To put, drop or pour something, the robot must hold it.
> Things in the cupboard or fridge can only be reached if the door is open. The kettle is filled at the sink while the robot holds it, and boiled while it stands on the stove. The cup must stand on the table for the teabag, the water and the milk. The milk comes after the water.
> Start: robot at table, hand empty, both doors closed, cup and teabags in the cupboard, milk in the fridge, kettle on the stove, empty.
> Goal: teabag, hot water and milk in the cup, both doors closed, milk in the fridge, kettle on the stove.

This goal has seven sentences. The button "check my_plan.txt, with milk, tidy" sets all of them. In the program it is
`GOAL = ["teabag in cup", "hot water in cup", "milk in cup", "cupboard closed", "fridge closed", "milk at fridge", "kettle at stove"]`

This text tells the chatbot two of the three things that it needs: what is true now, and what this robot can do. The third one, what happened,
comes from the checker. If it refuses the plan, give its answer back to the chatbot as a new message and ask for a repaired plan. How many rounds do you need?
Compare the length with the planner: it needs 31 steps. Then rename words in the prompt (`kettle` becomes `blorp`, `open` becomes `zint`)
and ask again. The checker knows only the old words, so change them back in the answer before you save it. Does the chatbot still find
a plan? For the planner names mean nothing. Please do not write personal data into a chatbot.

## What we measured

Webots R2027a. You should see the same steps and states. The seconds can differ a little.

| Experiment | Plan | States looked at | Result |
| --- | --- | --- | --- |
| 1. Tea (as delivered) | 19 steps, 13.3 m | 2,620 | tea after 28 s. **The cupboard is open, and the robot still holds the kettle.** The goal says nothing about them |
| 2. ... and a tidy kitchen | 23 steps, 17.4 m | 3,848 | 35 s, nothing left behind |
| 3. ... with the elbow | 22 steps, 15.1 m | 4,327 | 32 s. The robot closes the cupboard with the teabag in its hand and saves one walk |
| 4. Cup in the sink | 19 steps | 2,620 | **9 steps fail, no tea.** The robot plays its plan to the end |
| 4. ... look and plan again | 19 steps, then a new plan with 18 | 2,620 + 2,857 | tea after 32 s. 21 steps, 1 of them failed |
| 5. Two guests | 28 steps | 24,699 | only planned |
| 5. Three guests | 37 steps | 283,569 | only planned, a few seconds of calculation |
| With milk, tidy (the goal for the chatbot) | 31 steps, 24.6 m | 6,925 | 49 s |

| Experiment 6 | The checker says | Without the check |
| --- | --- | --- |
| `closed_door.txt` | refused, step 2: "cupboard open" is not true | 5 steps fail, no tea |
| `two_hands.txt` | refused, step 4: "hand empty" is not true | 2 steps fail, no teabag in the cup |
| `new_skill.txt` | refused, step 5: the robot does not know this action | **tea.** The unknown step fails and changes nothing |
| `forgot.txt` | refused, step 18: "water hot" is not true | 1 step fails, no hot water in the cup |
| `almost.txt` | refused, step 18: "robot at table" is not true | 1 step fails, no hot water in the cup |

- **Experiment 4.** `take cup cupboard` is the third step and the first one that fails. Without a look the robot never notices it.
- **Experiment 5.** The number of states grows by a factor of about ten with each guest.
- **Experiment 6.** The plan with the unknown step makes tea all the same, because the goal does not ask for a clean cup. The checker
  is right to refuse it: it says whether every step is possible, not whether tea comes out in the end.

**What to take away.**

- A planner gives you exactly what you ask for. The difficult part is to say everything that you want.
- Every new thing multiplies the number of states. So one does not plan for a whole house in this way in one piece: large jobs are cut into parts.
- A plan is a promise about a world that may have changed. Look, compare, plan again.
- It is much easier to **check** a plan than to find one. So let anybody propose, a person or a language model, and check every plan.

## What the simulation leaves out

- The robot does not see anything. "Looks around" means that the program gives it the true state. In reality this is the hard part (lectures C3 and D1).
- It looks only after a step that failed. Something that changes without a failed step stays unnoticed.
- Taking and pouring always work here if the sentences that they need are true. Nothing falls down, and nothing is too heavy.
- The robot does one thing at a time. The water boils in one second, stays hot, and one kettle is enough for all cups.
- The checker says whether a plan is possible, not whether it is safe. It protects nobody. A real robot with hot water near people needs
  its own risk assessment, and safety functions that work all the time, also in the middle of a step: devices that are made and tested
  for this job and do not depend on this program (lectures C6.1 and E3).
- We wrote the five wrong plans ourselves. They contain typical mistakes, but they are not the output of a certain chatbot.

## Going further

- Add an action `wash cup` in `domain.py`: the robot is at the sink and holds the cup, and then `cup clean` is true. Write `"cup clean"`
  into `GOAL` in the program and press **Run the program as it is**. (One line in `domain.py`. The plan for tea in a clean cup has 21 steps.)
- The robot cannot put a teabag back into the cupboard. So it can end in a dead end: with a teabag in its hand and the cup still in the
  cupboard, it can never make tea. The planner avoids this. Write the missing action. Does the plan change? (No, it still has 19 steps. But no dead end is left.)
- In `planner.py` the function `plan` has the parameter `cost="metres"`. Use it. Does the walk become shorter? (For tea it does not, 13.3 m
  in both cases. With milk and a tidy kitchen it does: 31 steps again, but 23.4 m instead of 24.6 m.)
- Set `hint=False`: Dijkstra instead of A*. How many more states? (2,950 instead of 2,620. The hint is never wrong here, but it is weak.)
- Goal: teabag, hot water and `"hand empty"`. Where does the robot put the kettle? (On the table, 20 steps. Nobody said where it belongs.)

---
World and program written for this course. You may change and reuse them freely.
