# B3 facts and sources (checked 26 and 27 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

Details of all references: `lib/references.d/B3.json` ("supports" says what each one is used for). Everything that is not listed here was calculated in `B3_numbers.py` and `B3_model.py`, or measured in Webots (`B3_webots_experiments.py`).

## Read in full, or the pages that are used
- `whitney2004` (free lecture notes, MIT OpenCourseWare): one and two contacts, wedging, jamming, the jamming diagram, the compliance centre near the tip. The formulas of B3.G13 and B3.G14 follow it, with our own numbers. The notes refer to `whitney1982`, of which only the abstract was read.
- `mason2001`, pages 130 to 139 (scanned pages on the website of A. Ruina): the pressure under a sliding thing is unknown; the dinner plate that may rest on its ring or on any three bumps; limit surface.
- `goyal1991`: the abstract of the journal paper and the short version of the same authors (ICRA 1989, scanned) were read.
- `zhou2016` (arXiv:1602.06056): ellipse and a more general limit surface, found from pushes.
- `yu2016` (arXiv:1604.04038): the same push at the same spot does not always end at the same place.
- `lee2019touch` (arXiv:1810.10191): five shapes, play of about 2 mm, last 32 readings of the force sensor; in simulation with a square peg nearly 80% with all senses, below 5% without pictures or without force. On the robot, trained again with 300 tries for each of three shapes, 100 tests each: triangle 92%, round 73%, half round 71%. The program for the triangle with two new shapes: 62% and 62%; after its movement had been trained again for them: 81% (six sides) and 92% (square).
- `dong2017` (arXiv:1708.00922): 37 things; 84% of 116 slips noticed; 79% of 147 good grips called good; 52 further cases between good and bad (60% of them reported as no slip; both answers were accepted); grip again with a limit of the pad signal that is 1.2 times as high (the paper gives no force in newtons): 88 of 99 experiments with 33 things, 2.3 tries on average, at most 6. Four of the 37 things could not be lifted and were left out.
- `carey2020` (free article): the list of movements after Lederman and Klatzky (1987) and what each one finds out. The overview of Lederman and Klatzky (2009, Springer) was the first choice. The server answered "503 Backend is unhealthy" three times on 26 and 27 December, so it is not cited.
- `lynch2017` (free textbook): chapter on contact and grasping.

## Only the abstract was read
`mason1986` (the rule in three votes is taken from `mason2001` and `zhou2016` and tested by us with 4,000 random pushes), `lynch1996`, `whitney1982`, `johansson1984`, `yuan2015`, `howe1989`, `romano2011`, `chhatpar2001`, `newman2001`, `dafle2014`, `erdmann1988`, `posa2014`, `pang2023`, `hogan2020`, `chen2018`, `lozano1984`, `kimble2020`. For them the text says only what the abstract says.

Used from other lectures, checked there: `johansson1987` and `johansson2009` (A3, A4), `howe1996` (D1), `popov2017`, `stewart1996`, `anitescu1997` (C2), `luo2025` (D2), `siciliano2016`, `menagerie`.

## Facts from others
- People react to a small slip after 74 ms on average (`johansson1987`). They press a little harder than the friction needs, and need the sense of the skin for it (`johansson1984`).
- Events that the fingers feel drive the changes between six states of a gripper program (`romano2011`, summary). The second audit (Codex) read section V-D: there the change from "lift and hold" to "replace" is started by a command of the software above. We found no copy that we could open, so slide 19 and the chapter say only in general that the decision to put a thing down is a command.
- The arm of `dong2017` comes back to the same place within ±0.1 mm (repeatability). This is not its error in the room.
- More than 1,200 trials of twelve actions with simple grippers that use gravity, a table or a movement (`dafle2014`).
- "Nearly an order of magnitude" faster than a blind search with the signals of force and moment (`newman2001`). We write "nearly ten times as fast".
- Contact settings of Webots (`ContactProperties` in its reference manual): with one friction coefficient the friction is a square, not a cone.

## Left out, because no source was opened or the test failed
- Who invented the remote centre compliance, and in which year. The text says "known since the 1970s", after `whitney2004`.
- Which materials Johansson and Westling used in 1984.
- "0.3 is typical for steel on steel": the value 0.3 in the lecture is a round number for examples.
- "A cheap robot with feeling solves what an expensive one without feeling cannot" (first edition): no source.
- Limits for forces on people: only in lecture E3.

## Licences
- The hand in the title picture and on the topic slides is the model of the Shadow Hand (Shadow Robot Company) in the MuJoCo Menagerie, folder `shadow_hand`, Apache License 2.0. Only our rendered pictures are in this package.
- The world of the exercise uses only our own shapes and what comes with Webots. Nothing is downloaded.
