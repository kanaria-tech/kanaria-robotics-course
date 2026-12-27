# D5 facts (checked 26 and 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (whole paper or the parts named):
- Sirius (`liu2023sirius`): two simulated and two real tasks; 8% better in simulation and 27% on real robots than the best other method; memory of 500 recordings instead of more than 1,600 in one task and more than 3,000 in another; 32 trials for each real result; weight one half for the steps of the person, zero for about 2 s (15 steps) before a take-over. The test with the small memory was made in the two simulated tasks.
- `mandlekar2020`: threading task, 87.3 ± 5.0% with corrections and 76.7 ± 2.3% with the same number of samples from complete demonstrations, one operator.
- `herzog2023`: the whole project took 24 months and 9,527 hours; 23 robots worked at 30 waste stations in three office buildings for 14 months; 20 robots in "robot classrooms", newest version every week; 4,800 trials with 240 arrangements of waste, in the classrooms; 84.35% for the final version in the difficult scenes (we print 84%). This number was not measured in the offices.
- `li2023amazon`: 95.02% of 89,162 picks with the old way, 96.20% of 90,127 with the new one; the paper says "We analyzed ~180K random robotic inducts", so the picks were drawn by chance; it does not say for this table that chance decided which way was used; 4,444 and 3,427 failures; difference 1.18 ± 0.19 points, 23.7% fewer failures. Table II of the paper prints 87,700 as the number of successes of the new way. This does not fit its own total and percentage (86,700 does). We use the total and the failures.
- `mcmahan2017`: federated averaging, 10 to 100 times fewer rounds than with one gradient step in each round. `zhu2019`: training pictures rebuilt from shared gradients, batches of up to 8.
- `yan2021`: negative flips. `chaudhry2019`: gains of 7 to 17% with one stored example of each class. `ash2020`: warm start. `dohare2024`: the arXiv version of the paper, not the printed one. `rabanser2019`, `sculley2015`, `settles2009`: the parts we use.
- `crowdstrike2024`: root cause report of 6 August 2024; the sentence "Each Template Instance should be deployed in a staged rollout" is finding 6. `weston2024` (Microsoft, 20 July 2024): an estimate of 8.5 million Windows devices, less than one percent. `crowdstrike2024pir` (preliminary review): affected were Windows computers with version 7.11 or newer that were online between 04:09 and 05:27 UTC **and received the file**. It does not say that every computer online got it, or how many stopped.
- EU Regulation 2023/1230 (`eu2023-1230`, checked by E3): applies from 20 January 2027; Annex I, Part A, points 5 and 6. Only in the notes of one slide, with the pointer to E3.G10.
- `waymo2024towed` (Waymo, 13 February 2024): Phoenix, 11 December 2023; new software in the fleet between 20 December 2023 and 12 January 2024.
- `guo2022roomba` (MIT Technology Review, 19 December 2022): 15 pictures in private groups; test robots of 2020; the maker confirmed where the pictures came from and said that the people who used the robots (paid collectors and employees) had signed an agreement. The magazine was not allowed to see the agreements. About other people in the pictures nothing is known.

**Only the abstract or the page of the publisher was read**, and only what it says is used: `gama2014`, `morenotorres2012`, `lorden1971`, `moustakides1986`, `seung1992`, `vitter1985`, `robins1995`, `arazo2020`.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `page1954`, `wald1945`, `mcnemar1947`, `ross2011`, `kelly2019`, `mccloskey1989`, `kirkpatrick2017`, `eu2016-679`, `kvkk6698`, `osha1910_147` (safety sentence as in A5.7: arm down on a support, power disconnected, checked).

# Own calculations and simulations
- The world is the one of D0 (`webots_exercises/D0_sixteen_pixels`): a counter of 320 mm, 16 pixels, a network with 8 neurons and 401 numbers, a hand with 10 mm of room on each side. New in D5: 100 cups a week, 40 weeks, nine other canteens. All of this is invented.
- Every number comes from 30 robots with other random starts and other cups. We print the median and in brackets the lowest and the highest result. A median that ends in .5 is rounded up.
- `D5_exercise_many_years.py` runs the program of the exercise itself. All 32 kinds of year were measured again on 27 December 2026, after the program was corrected: the notebook lets no cup become older than it should, "missed ones first" uses what really happened at the attempt, no cup is measured or charged twice, the notebook never gives more than it holds, a week without a cup to learn from is no error, and both ends of the year are tested with new dry cups.
- `D5_world.py` does the same with numpy and was compared with it (section `same` of `D5_numbers.py`).
- Exact calculations without chance: limits, sums and their delays (D5.2, D5.G2), exams of a given size (D5.5, D5.G6), groups of a fleet (D5.6).
- Two ways to miss a cup: the place is wrong by more than 10 mm, or the cup is wet and slips. "Of 100 dry cups" counts only the first, "missed in the year" counts both here. In the nine others no cup is wet.
- A grasped cup gives its place without error. This is an assumption: real fingers have sensors in their joints, and a cup can slip while they close.
- The person with the ruler can still say where a missed cup of the last weeks stood. The program writes the place down at the attempt and uses it only for cups that were grasped or measured.
- Each of the nine other canteens sees the same 100 dry cups in every week, so "of 36,000" means 40 times these 900. No exam uses them. One number for "the others" is the average of the nine.
- The alarm of the student is tested in 200 quiet years and 200 times ten weeks with a few blue cups, the same for every rule. Limit 15: 97 false alarms in 200 years, noticed in 60 of 100. The sum: 77, and 100 of 100. The exact values for independent weeks: 0.53 a year and 59%; 0.40 a year.
- 15 seconds for one measured cup is an assumption. It gives 10 minutes for 40 cups.
- One week in six is wet: then about 11 of 100 cups are missed instead of 2. This is an assumption, too. It is the reason why one limit is a bad rule in this world.
- The wheel of 98 mm (D5.1), the store with 10,000 steps (D5.G5) and the two ways to the kitchen (D5.G8: 60 s and 75 s, scatter 5 s, one trip in 50 blocked for 300 s, each list starts with one invented trip of 60 s and 75 s; "given up" means that the robot's own list says at the end that the long way is faster) are invented examples.

# Results that went against our expectation, and stay in the lecture
- With 5 blue cups in 100, the alarm above 15 is worse than never learning (292 against 269 missed cups; worse in 21 of 30 robots, better in 4). Learning from 40 cups costs some red ones.
- When all cups turn blue, the alarm above 15 is about as good as learning every week in our canteen (446 against 470 missed cups, better in 16 of 30 robots) with 260 instead of 1,600 measured cups. In the nine others it is worse: 1,322 against 488. When the light gets weaker, every week wins.
- Old pictures harm after a push of the camera (60 against 97 of 100). One changed number is as good as 401.
- The two exams save the nine others about 11,000 cups (fewer missed in 30 of 30 years) and need two and a half times as many measured cups (990 against 400). For our own canteen the result is not clear: 555 against 576 missed cups, better in 20 of 30 robots, worse in 10 (two-sided sign test: p = 0.10). In 30 years 7 of 336 versions passed both exams.
- This result went back and forth with every correction of the program. In a first version the exams seemed to help our own canteen, in the second one to harm it a little (573 against 536), now the medians point the other way again. Read it as "no clear answer".
- In a first version of the exercise the program knew too much: it chose old cups as "missed" with the newest network. Now it uses what happened at the attempt. Learning without pictures of the first day costs the nine others 10,391 cups.
- Holding the numbers (EWC) hardly helps in this small network. Halfway between old and new is worse than both.
- One trip in ten by chance helps the robot in the corridor (11 instead of 32 of 100 are misled by their own list), but the average trip gets only 0.8 s shorter, because the tries cost time.
- The last layer alone can learn blue cups (72 of 100) from the signals that were made for red ones. It then loses the red ones. We had expected that it could not learn them at all.
- A version that has learned blue cups and weak light separately grasps only 24 of 100 blue cups in weak light.

# Left to other lectures
DAgger and HG-DAgger as methods: D2.3. Fine-tuning of large models, LoRA, forgetting in an arm: D3.3, D3.6, D3.G9. Uncertainty of a percentage: D2.9, D3.9, C2.G19. Signed updates, two storage places, waves over a thousand robots: D4.6, E4.6. The law in detail: E3.4, E3.G10. Guards that never learn: E3.6. Finding faults from residuals: C2.G21, C6.G9.
