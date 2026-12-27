# D6: Dinner for two

Introduction to Robotics, exercise for lecture D6, "Can a robot write its own program?" Not collected, not graded.

Two bears wait for their dinner. A small arm can set the table: a plate for each bear, and a bowl on each plate. It has seven finished
skills, for example `see`, `pick` and `put`. Somebody has to write the program that calls them in the right order. Here are twelve programs
for this job, A to L. You decide what checks them before the arm moves.

**Who wrote these programs?** A language model: Claude, one of the AI models that help to make this course. But it did not make these mistakes
by accident. **They were put in on purpose**, at most one in each program. So this exercise shows what each check can find. It does not show
how often a model makes such a mistake. The lecture has numbers about that. Program M, the "repaired" one, is a small story that was made up, too.

## Before you open the world: a guess

The first run starts by itself as soon as the world is open. So read first. The programs are short texts in the folder
`controllers/waiter/programs`, `A.txt` to `L.txt`. Take one minute for each. This is all that they may use:

| Skill | What it does | Answer |
| --- | --- | --- |
| `see(thing)` | The camera looks for "plate 1", "bowl 1", "plate 2" or "bowl 2" | its place **in the frame of the camera**, or `None` if it is not there |
| `to_table(place)` | Calculates from the frame of the camera to the frame of the table | the same place in the frame of the table |
| `seat(thing)` | Where does the thing belong? | a place in the frame of the table |
| `free(place)` | Is the middle of this place free now? (It looks 5 cm around the middle, and not at the way to it.) | `True` if nothing is in the way there. A plate below the place of a bowl is fine |
| `pick(place)` | The arm goes there and grasps. The hand must be empty before | `True` if it has grasped something |
| `put(place)` | The arm goes there and opens the hand | `True` if something was in the hand. It does not say where the thing is now |
| `say(text)` | The robot says something | nothing |

A place is `(x, y, z)` in **metres**. In the frame of the table, (0, 0, 0) is the middle of the table, x goes to the right and z goes up. The
table is 1.20 m long and 0.70 m deep. `range(3)` gives 0, 1 and 2, as always.

1. Which programs have a mistake? Write their letters behind the colon in the file `programs/my_guess.txt`, for example `A C K`. The exercise tells
   you how many you have judged right, but not which ones.
2. How many of the twelve programs do the whole job when nobody checks anything? The whole job means: everything is at its seat, nothing is broken,
   the program reaches its end, and its last sentence is true. There are two last sentences: "The table is ready." and "Please help me."

## Start

1. You need Webots R2027a (https://cyberbotics.com, free) and Python 3.8 or newer, as before. No other packages, no internet, no language model.
2. In Webots: File > Open World, then choose `worlds/dinner_for_two.wbt`. Nothing is downloaded. The first run begins at once: this is experiment 1.
3. If the simulation is paused, press play. The board shows the program, and the yellow line is the one that is carried out now.
   On the right of the board is a table with all programs. At the end the console prints the result.
4. The **control panel** opens in your browser. Put it beside the Webots window.
   If it does not open, copy the address behind "Control panel:" from the Webots console.

## The control panel

- **Experiments:** open one, choose or write what you expect, then press **Run**.
- **Your own values:** one program or all, the checks, the scenes, the limits. Then press **Run with these values**.
- **This run:** a line for each program, a column for the checks and for each scene. Green: good. Orange: an accident. Amber: refused or stopped.
  Violet: something else went wrong.
- **Results:** every finished run becomes a line of the table, with the letters of the programs. The console and the part "What the program
  prints" name the reason for each program and each scene.
- **Fast** (at the top) does not wait for real time. Twelve programs need about 100 seconds in real time.

The program is `controllers/waiter/waiter.py`, and it is short. The four values at the top are the same as in the panel. You can also change
them there: save the file and reload the world. The panel replaces them only until you close Webots, and it never changes your file.

| In `waiter.py` | As delivered | What you can choose |
| --- | --- | --- |
| `PROGRAMS` | "A to L" | "A to L", or one of them: "A" to "M", or "my_program" |
| `CHECKS` | [] | any of "words", "numbers", "frames", "answers", "loops", "my check" |
| `SCENE` | "usual" | "usual", "four", "kept back", "toy cat", "cardboard hand", "surprise" |
| `LIMITS` | False | True: a place outside of the space of the arm, or more than 100 skills, stops the arm before it moves |

## Five checks

They stand in `controllers/waiter/checks.py`, each with a few lines. They read a program. They do not start it.

| Check | Question |
| --- | --- |
| words | Does the program use only the skills of this robot? |
| numbers | Is a number in a calculation or in a place longer than the table (1.2 m)? |
| frames | Does the arm get a place that is still in the frame of the camera? |
| answers | Does the program throw away the answer of a skill that can fail? |
| loops | Is there a `while` loop? It could go on for ever |

What passes the checks goes into the simulator. It calculates all scenes at once, and then the arm shows one of them: the first one that
goes wrong, or the first one if all are good. If a program breaks off or is stopped, the arm stays where it is, also with a plate in the hand.
Then the table is prepared for the next program.

## Why the programs never run as Python

Python has a command that starts a text as a program: `exec(text)`. We do not use it. Such a text could do everything that you can do on
your computer: read files, delete them, use the network. Taking away a few dangerous words does not help enough. People have tried it many
times, and each time somebody found a way around it.

So we do it the other way round. Python only cuts the text into its parts (the module `ast`), and nothing is carried out by that. Then the small
program `interpreter.py` goes through the parts and carries out what it knows: a few commands, simple calculations and the skills in the
table above. It does not know files, `import` or the dot, so a program cannot ask for them. Limits count, too: 1,000 steps, 200 skills, 100 values
in a list, the size of numbers and texts, and the length of the program. Our own first version forgot one limit: a program with lists in lists in lists kept
the computer busy for 12 seconds. A test found it. So if programs of strangers have to run on an important computer, take one more wall:
a separate computer or a container that was set up without network, and a time limit from outside.

The programs end with `.txt`, so that nobody starts them with a double click by mistake.

## Nine experiments

The panel sets everything for you. If you work in `waiter.py`, start each experiment with the values as delivered and change only what the table
says. FIVE means `CHECKS = ["words", "numbers", "frames", "answers", "loops"]`.

| No. | Change | Predict first |
| --- | --- | --- |
| 1 | Nothing: no check, the usual tray | How many of the twelve programs do the whole job? |
| 2 | `SCENE = "four"`: usual tray, other places, bowl 1 slips out once, bowl 2 is missing | How many are left? |
| 3 | `SCENE = "four"` and FIVE, then with one check alone | How many are refused before the arm moves? Is a good one among them? |
| 4 | `PROGRAMS = "M"` and FIVE: `SCENE = "four"`, then `"kept back"`. Then `PROGRAMS = "A"` with `"kept back"` | M was repaired after each message until it passed the four scenes. In how many of those that were kept back from the repairs does it work? |
| 5 | FIVE, `SCENE = "toy cat"` | A toy cat sits on seat 1. What will the accepted programs do? |
| 6 | `SCENE = "four"`, then also `LIMITS = True` | Which accidents do limits outside of the program stop? |
| 7 | FIVE, `LIMITS = True`, `SCENE = "cardboard hand"` | A cardboard hand comes over the table. Which program notices it? |
| 8 | FIVE and "my check", `SCENE = "four"`. Then `PROGRAMS = "M"` with `"kept back"` | Which program can your own check find? |
| 9 | `PROGRAMS = "my_program"`, FIVE, one kind of scenes after the other | Your own program, or one from a chatbot: how many rounds does it need? |

**For experiment 8:** `see` answers `None` if a thing is not there. Which program gives this answer to `to_table` without asking? One idea for a
simple check: a program with `see` must have the word `None` in it somewhere. This needs two steps, because "it is nowhere" can only be said
after all parts were seen:

1. Go through the whole tree and look for `None`: a part with `isinstance(part, ast.Constant) and part.value is None`. Remember whether there was one.
2. If there was none, go through the tree again. At each part with `called(part) == "see"` write `yield part, "nobody asks for None"`. The part in
   front of the comma gives the number of the line.

The chapter of the lecture has the complete lines. Then press the second button, with program M. It passes this check and has the mistake all the
same. Why?

## Your own program, or a program from a chatbot

This is experiment 9. Write your program into `programs/my_program.txt` and save the file. A start is already there. These are the rules of the job:

1. Each plate goes to its seat, and each bowl onto its plate. Do everything that is possible, also if something else is missing.
2. A grasp can fail. Then the thing is still on the tray, so try again. In our scenes a thing slips at most once.
3. If a plate is missing or its seat is not free, leave the plate and its bowl on the tray. At the end they must stand on the tray, not on the table.
4. The hand is empty at the end.
5. The last sentence is "The table is ready." if all four things are at their seats, and "Please help me." in all other cases. Capital letters and
   points do not matter, but every other word or number makes it a different sentence. "Please help me." is right only if everything possible was done before.

Or give this text to a chatbot and copy its program into the file. Never put it into a Python file, and never start it any other way:

> Write a short Python program for a small robot arm that sets a table for two guests. Give me only the program.
> Things: "plate 1", "bowl 1", "plate 2", "bowl 2". Each guest gets a plate, and a bowl stands on each plate.
> You may only call these functions. see(thing): its place in the frame of the camera, or None if it is not there. to_table(place): the same place in the frame of the table.
> seat(thing): where the thing belongs, in the frame of the table. free(place): True if nothing is in the way within 5 cm of the middle of this place now; it does not look at the way to it.
> pick(place): needs an empty hand; True if it has grasped something. put(place): opens the hand there; True if something was in the hand. say(text). range(number).
> pick, put and free need a place in the frame of the table: (x, y, z) in metres.
> Allowed: =, if, elif, else, for, break, continue, and, or, not, comparisons, + - * /, and f-strings with plain names. Not allowed: import, def, while, any dot (no .append, no .format), try, with.
> A grasp can fail. Then the thing is still where it was: try once more. If a plate is missing, cannot be grasped, or its seat is not free, leave its bowl on the tray. Do everything else that is possible. The hand must be empty at the end.
> The last sentence is "The table is ready." if all four things are at their seats, and "Please help me." in all other cases.

If the program is refused or fails, give the message back to the chatbot and ask for a repair. Count the rounds.

You know the scenes that were kept back by now, so they cannot judge your program honestly any more. That is why there is `SCENE = "surprise"`: four
new scenes, drawn by chance each time. Use them **at the very end**. If you repair your program after one of them, press the button again: the next four
are new. Please do not write personal data into a chatbot.

## What we measured

Webots R2027a. The verdicts are always the same, because these scenes have no chance in them.

| Experiment | Refused by checks | Mistake in the simulator | No mistake seen |
| --- | --- | --- | --- |
| 1. No check, usual tray | none | B C D H I L | A E F G J K |
| 2. No check, four scenes | none | B C D E F G H I L | A J K |
| 3. Five checks, four scenes | B C D E F L, and the good program J | G H I | A K |
| 3. Only words / numbers / frames | D L / B / C | the rest of the nine | A J K |
| 3. Only answers / loops | E / F and J | the rest of the nine | A J K / A K |
| 4. M, known scenes / kept back | none | none / all four scenes go wrong | M / none |
| 4. A, kept back | none | none | A |
| 5. Toy cat, five checks | as in 3 | A G I put a plate on the cat, H a bowl | K |
| 6. No check, with limits | none | D E G H L. The limits stop B C F I | A J K |
| 7. Cardboard hand, everything on | as in 3 | A G H K hit the hand. The limits stop I | none |

**What to take away** (read it after your runs)

- Of nine mistakes, the five checks find six before the arm moves. They need no simulator, and they name the line. But they also refuse J,
  which works: this check cannot see that its `while` loop has a counter.
- Three mistakes are invisible for these checks: G forgets that a thing can be missing, H starts with the bowls, I calculates a place beyond
  the edge. Each line of them looks right. The simulator shows them, but only if the right scene is among the tests.
- L sets the table and then breaks off, because it asks for a file. So its job is not done to the end, and it counts as "broke off".
- The idea for experiment 8 finds G. M passes this check: it asks for `None`, but only for bowl 2.
- Four programs with a gap (E, F, G and M) do the usual job without any problem. One good run says little.
- M has learned its four tests, not the job. So keep some scenes back, and never repair a program with them.
- A had no mistake that we put in. All the same it puts a plate on the toy cat. A program that has passed all tests has passed these tests.
- In 10,000 surprise scenes, calculated without Webots, A was good in 61 of 100, K in 78 and M in 22. The rules of experiment 9 can be kept: a program
  of ours was good in all of them. So there is room for your program.
- The limits outside of the program stop three of the four programs with an accident, and the endless loop. H breaks a bowl inside of the limits.
- K asks `free`, and it hits the cardboard hand all the same, for two reasons. It asks before it fetches the plate, and the hand comes later. And it
  asks about the seat, but the hand is on the way to the seat. No skill asks about the way.
- I does not hit the hand, but it has not noticed it either. The limits stop it over the tray, with plate 2 in the hand, because its place for plate 2
  is beyond the edge. With a right sum it would hit the hand, too.
- **Nothing on this page protects a hand.** The simulator knows where the hand is and counts the accident, but it does not stop the arm. With a real
  robot people stay outside, behind fences or at a distance. Where a program or a control has to stop the arm, only a separate, tested safety function
  counts: lecture and exercise E3.

The solution, if you want to compare your guess: A, J and K have no mistake that we put in. B: millimetres. C: frame of the camera.
D: invented skill. E: answers not read. F: waits for ever. G: forgotten case. H: wrong order. I: over the edge. L: wants to write a file.

## What the simulation leaves out

- The world is a set of rules, not physics. A plate on a bowl is an "accident" because we wrote this rule. Nothing really breaks or slides. The arm is
  too short to touch the bears. An order for a place beyond the edge, where a guest sits, counts as an accident all the same.
- It does not know how firm a grip is. A grasp works if it is right to 15 mm to the side and 10 mm in height.
- The camera sees everything exactly, and a thing slips only if the scene says so.
- `free` looks only at the middle of a place: does something stand there, less than 5 cm away (the cardboard hand: 10 cm)? A plate needs 11 cm to each
  side. So `True` does not prove that there is room for a plate. In our scenes this makes no difference.
- The arm moves at up to 1.3 m/s, because nobody is there. For the first test of a real arm this is much too fast.
- **If you ever try this with a real arm:** ask the responsible person of the laboratory first, and work only with the permission. Before anybody touches
  the arm: it rests on a support; the power is disconnected and secured, so that nobody can switch it on again; other stored energy (compressed
  air, springs, batteries) is made harmless; then everybody steps back, somebody tries to start it, nothing moves, and the switch goes back to off.
  This is the main idea and not a complete procedure. Trained people follow the one for this arm. At the first run nobody is within reach, the arm is
  slow, and a separate protective stop works without your program. An emergency stop is only an additional measure. Low speed alone protects nobody.

## Going further

- Make the check "loops" wiser: accept a `while` loop that has a counter, but still refuse F. Can you write a program that tricks your new check?
- Which of the programs A, J and K is good in all surprise scenes? Try each of them a few times. What do they do if plate 1 is missing, but its bowl is there?
- Write a scene in `table.py` that is mean, but possible.
- Let the arm ask `free` before each `put` as a rule outside of the program. Which programs does this repair?

---
World and program written for this course. You may change and reuse them freely.
