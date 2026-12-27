# C8 facts (checked 26 and 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (whole paper or the parts named):
- `stone2014` (free preprint, sections 3 to 5): the search for the wreck of flight AF 447. The crash in 2009, 228 people. The search for the beacons of the flight recorders in the first month found nothing. In the analysis of 2011 the authors calculated the belief once with trust in the beacons and once with the assumption that both had failed. The wreck was found within a week, near the centre of the distribution. The authors write that the wrong trust in the beacons is probably a reason for the long search. The maps on our slide are drawings with invented numbers.
  The team weighted "the beacons fail independently" with 0.25 and "they fail together" with 0.75. With microphones that can also miss a working beacon, the silence counted as a search that detects with 77% (92% for independent beacons, 72% for dependent ones, 0.25 x 92 + 0.75 x 72 = 77). They write that one joint belief about the wreck and the beacons would have been the better way.
- `altman1999` (free version of the author at INRIA, sections 1.6, 3.1 and 3.5): limits in a decision process, the linear program with the shares x(s, a), and the small number of places where a random choice is needed.
- `rockafellar2002` (free preprint): for prices with jumps, the CVaR counts only the needed part of a group of equal results.
- `pabbaraju2025` (free preprint, introduction): for answers that are right with a known share, the test of Wald is a rule for the difference of the counts, our "lead", and it is the best test.
- `majumdar2020` (free preprint, sections 1 to 3): the six rules for a measure of risk, average plus variance breaks the first one, a limit for the chance does not see how expensive the remaining cases are.
- `lauri2023` (free preprint, the section on approximations): QMDP, and that it is not suited for problems in which the robot has to collect information.

**The original was not open for a program, so the claim was read in another paper**:
- `wald1945` (Project Euclid shows a check for robots): the borders from the allowed mistakes, and that they are approximations, are in arXiv 2410.16076 and in `pabbaraju2025`.
- `nemhauser1978`: the limit 1 - 1/e is Theorem 1.5 in the survey "Submodular function maximization" of Krause and Golovin (free on the page of the authors).
- `littman1995`: QMDP as described in `lauri2023`.
- `brier1950` (the page of the journal refuses programs): the score as in arXiv 2504.04906, which names Brier as the source. This paper also says that a low score alone does not prove good calibration.

**Only the abstract was read**, and only what it says is used: `wald1948`, `howard1966` (one sentence is told in our own words in the notes), `shannon1948`, `smallwood1973`, `papadimitriou1987`, `pineau2006`, `kurniawati2008`, `silver2010`, `ye2017`, `kurniawati2022`, `roy1999`, `prentice2009`, `placed2023`, `gonzalezbanos2002`, `connolly1985`, `bircher2016`, `isler2016`, `blackmore2011`. The factor exp(-lambda x way) of C8.G8 was seen in two free papers about exploration (arXiv 2305.04576 and 2109.01474), not in `gonzalezbanos2002`.

**Named only for further reading**, without a claim: `puterman1994` (textbook), `julia2012`.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `kaelbling1998`, `kaelbling2013`, `yamauchi1997`, `thrun2005`, `rockafellar2000`, `guo2017`, `bellman1957`, `burgard2005`.

# Own calculations and simulations
- Everything about the museum is invented: two halls, the prices (look 10 s, guard 90 s, give up 240 s, wrong side 600 s) and the camera that is right in 80% of the looks. The average prices, shares and numbers of looks are **exact** values from `C8_model.py`. The exercise calculates the same values (its best rule knows that nobody looks more than 200 times) and plays 10,000 evenings with a fixed seed. It prints how far such an average usually lies from the calculated one (two standard errors): experiment 1 gives 62.7 +- 2.8 s (calculated 64.7), `my_rule` as delivered 292.7 +- 6.0 s (300.0), the suggested rule with a camera of 60% 536.0 s (543.2 s and 53.6 looks).
- C8.3: the worth of one look at 50% depends on what else the robot may do: 180 s if it must choose a side, 120 s if it may give up (240 s), 0 s if it may also ask (90 s). With a camera of 72% the best rule that chooses a side costs 93.9 s, with 73% 87.8 s. With 55%: 280 s if it must choose a side, 250 s for one look and then giving up, 240 s for giving up at once.
- C8.1: both exhibits stand on equal bases, 0.7 m wide. The two scans differ only by the noise of the laser (5 cm). In C4.3 the bases have different shapes, and the scan still gives only 58% to 42%.
- C8.3: a fixed number of looks that must follow the majority costs 84.8 s at best (five looks). If the robot may ask the guard at a tie, four looks cost 70.1 s, five looks with the same freedom 77.1 s. The rule that stops by itself costs 57.7 s.
- C8.4: quick look first or careful look first: both 49.84 s. The order makes no difference, because each look has the same price at any time.
- C8.4: 100 random buildings of 26 x 18 m, a scanner with a range of 5 m (360 beams for the map, 180 for the score), squares of 20 cm, a perfect position. The drive ends when no edge of three or more squares can be reached. Then at least 99.94% of the floor is known, and it is not complete in 32, 47 and 51 of the 100 buildings (nearest edge, score, largest area). 300 random statues in the plane, 24 places for the camera, 15 degrees apart. Pictures until 95%: 9.15 (steps of 30 degrees), 7.14 (random), 4.78 (a third further), 4.87 (calculated), 3.92 (knows the statue). The number lambda = 0.2 per metre was chosen with 30 other buildings.
- C8.6: the queue at the guard is a formula, not a measurement: after each answer a robot works for 30 minutes on average until its next question, and it asks nothing new while it waits. An answer takes 90 s on average. So with 10, 20 and 30 robots the time between two questions of one robot is 32, 36 and 45 minutes.
- C8.G1: the wet floor is the floor of C5.G18, solved again with three methods. All three give 19.90. With a deadline: with 10 steps left "up" and "down" are equally good, 11 to 13 up, 14 to 21 down, from 22 on one step away from the stairs. This is also the first step of the rule with the best average.
- C8.G11: a coin between lead 3 (53%) and lead 4 (47%) gives 0.998% alarms and costs 62.8 s. The share that uses the limit of 1% fully is 53.15%, 62.7 s. A limit of 0.1% costs 83.6 s. Wet floor with a price of 20 for a fall: without a limit 15.0 steps and 13.2% falls, with a limit of 5% 17.9 steps, with 1% 19.5 steps and one square with a random choice.
- C8.G12: a robot that knows about the reflection asks at once (90 s). Without the guard it stops at a lead of two and pays 92.7 s; the robot that does not know pays 98.6 s. The *first* look of an evening is right in 80%; all pictures of all evenings together are right in 81.8%, because the bad evenings end after three looks. Ten equal answers from one place: 73.5% with this model, 80% if they are ten copies of one picture.
- C8.G7: own small tree search in the style of POMCP. At each lead from -6 to 6 the search was repeated 4,000 times (10 and 100 samples), 1,000, 200 and 100 times (1,000, 10,000 and 100,000 samples), and the price of the resulting rule was calculated for both halls: 206, 131, 91, 70 and 65 s, each with a usual error of 1 to 2 s. The search does not treat the two halls alike (10 samples: it looks again in 38% at lead +1, in 33% at lead -1), so both sides are measured. Settings: bonus c = 300 s, at most 12 looks ahead, untried actions first, outside the tree the robot goes to the likelier hall, exact belief instead of particles.

# Results that went against our expectation, and stay in the lecture
- At 80% belief one more look is worth exactly nothing, two are worth 57.6 s. A rule that tests only one look ahead stops too early.
- With a camera that is right in 60% of the looks the simple rule "go at 95%" costs 392 s, four times as much as asking at once.
- The explorer with the score knows 90% of a building after 126 m (nearest edge: 154 m), but needs 316 m until no edge is left (nearest edge: 196 m). Of 100 buildings it is shorter in 88 at the half and in none at the end.
- For the picture of a statue the simple rule "a third of the round further" is as good as the calculation of the next best view (4.8 and 4.9 pictures until 95% of the outline).
- The tree search with 100,000 simulated evenings before each decision still costs 65 s, the exact table 57.7 s.
- A camera that is right in 65%, with a program that believes 80%, does not choose worse halls. It only does not notice that asking would be cheaper.

# Left to other lectures
Belief as particles or a bell, tuning of the filters: C3.2. Closing a loop, being lost, search with hints: C4.2. Program for the wet floor: C5.G18. Cup in the sink, a grip that can fail, the queue of the operator, the car: C6.G10, C6.G17, C6.G18. Model predictive control: C7. Reward and learning by trying: D2.1. Calibration of a network: D0.G8. Guess or ask with a guarantee: E2.3, E2.G8. Safety functions: E3.
