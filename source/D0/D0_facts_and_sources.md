# D0 facts (checked 26 and 27 December 2026, corrected 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (whole paper or the parts named):
- Backpropagation (`rumelhart1986`, scan, 4 pages): the method; the sentence of the authors that the procedure, in its current form, is not a plausible model of learning in brains. The survey `baydin2018` describes earlier work on the same calculation, therefore "made it known" and not "invented it".
- `mcculloch1943`: first page of a scan. Neural events are treated with propositional logic; that is all we say about it.
- LeNet-5 (`lecun1998`), page 7 of the public copy: 340,908 connections, but only 60,000 trainable free parameters. We print "about 341,000".
- `baydin2018`: the arithmetic of the way back goes up by no more than a small constant factor.
- `krizhevsky2017`: 60 million parameters for one network, more than a million photos. One network missed the right name among its five best guesses for 18.2% of the photos. The entry that won the contest of 2012 was the average of seven networks: 15.3%, the second-best entry 26.2%.
- `zhang2017`: networks fit random labels. CIFAR-10 (50,000 small photos): training error zero. ImageNet (more than a million photos): 95.2% training accuracy, so not zero. `belkin2019`: double descent. `kingma2015`: Adam and its usual values. `geirhos2020`: the cow on the beach.
- `goodfellow2016`: the chapters 5 to 9 on the page of the book, searched for the places that we use: the approximation theorem (6.4.1; the training may still fail to find the function), epoch, batch size, momentum, condition number, early stopping.

**Only the abstract or summary was read**, and only what it says is used: `rosenblatt1958`, `robbins1951`, `huber1964`, `glorot2011`, `lu2020`, `krogh1991`, `srivastava2014dropout`, `hochreiter1997`, `koh2021`, `kapoor2023` (17 fields, 294 papers, eight kinds of leakage).
- `kapoor2023`: the earlier preprint, which we read in more detail, says 329 papers. The published version says 294, and we print 294.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `vaswani2017` (D3.1; only the sentences about the mask were read again), `guo2017` (C3.5), `kim2025openvla` (D3.1; 7 billion parameters), `polyak1964` (A2; momentum is also in `goodfellow2016`).

Pages that did not let programs in (PubMed, Project Euclid, APA, Springer, MIT Press, PhilPapers) were not worked around. The original papers of 1989 on the approximation theorem were not available, so they are not cited.

# Own calculations and simulations
- Everything about cups, pixels, millimetres, networks and learning rates comes from `D0_numbers.py` and from the exercise. The world is invented: a table of 320 mm, 16 pixels, cups of 80 mm, a hand of 100 mm.
- Every training was done with 30 random starts (the comparison of starts with 300). We print the median and in brackets the lowest and the highest result.
- `D0_world.py` trains exactly like the exercise (same start weights, same order of the pictures, same test pictures). Pictures that show one single network name its start, so a student sees the same network in the exercise.
- "The hand fits" means only: it arrives at most 10 mm beside the middle of the cup. Closing, forces, friction and broken cups are not calculated. Between 10 and 90 mm a finger comes down on the cup, beyond 90 mm both fingers come down beside it (hand 100 mm, cup 80 mm).
- "The weights get too large" means: an average miss above 1,000,000 mm, or no number. After 20 rounds: 0 of 30 starts at a rate of 0.09, 26 of 30 at 0.1, 30 of 30 at 0.11, 0.12, 0.15 and 0.2.
- The animation `D0_topic3_back.gif` shows one calculated step of a small network (5 inputs, 3 neurons with the bend, one of them silent; 130 mm, after the step 178 mm). The slopes were checked with a nudge. The changes of the weights are drawn 4 times larger.
- Causal mask (D0.G6): a position may look at itself and at earlier positions. Read in `vaswani2017`, section 3.2.3: "up to and including that position" (27 December 2026).
- Calibration (D0.G8): the picture pools all 30 trainings; the error 8.7% (4.6 to 13.8) is calculated for each training alone; pooled it is 9.1%.
- The camera with 30 pictures per second (D0.1) is an assumption, not a measured value of a product.
- The five examples of the two knobs (62, 117, 160, 220, 241 mm) are invented.

# Results that went against our expectation, and stay in the lecture
- Copying the most similar of 400 examples beats the network with 8 neurons in this small world (four colours: 2.9 against 8.3 mm).
- A small weight decay and early stopping changed almost nothing with 20 and with 50 pictures (D0.G7): 36.9 and 18.6 mm after 300 rounds without a remedy, 36.7 and 18.5 mm with a decay of 0.001. After 1,000 rounds 37.0 and 18.7 mm, stopped early 36.3 and 18.3 mm. A large decay (0.03) made it worse: 38.5 and 31.3 mm. 400 pictures and 300 rounds: 7.1 mm. The results of single starts differ by 20 mm.
- One sum can point at white and at black cups together in a world without noise. The true reason why it fails with four colours was calculated. For 20,000 pictures the sum with the smallest average miss is 26.09 mm beside the middle (least squares: 27.98 mm), and a dual bound proves that no single sum is below 26.09 mm on them. On our 200 test pictures the two sums miss by 22.7 and 25.4 mm. An earlier version of the lecture called the 25.4 mm of least squares "the best": that was wrong, least squares is best for squares only.
- Boxes and shadows in the training make the network less exact when the cup stands alone (5.4 against 3.4 mm, the same test pictures for both; worse in 28 of 30 pairs).
- With a step that uses only the sign of the slope, one sum learns nothing: no pixel value is below zero, so all 48 weights always move together. This is now a question in the exercise.

# Left to other lectures
Forgetting, corrections, old version against new version: D5. Detectors and their numbers: C3.5, C3.G8, C3.G9. Learning from reward: D2.1. Learning from a teacher: D2.3. Rounding of weights: D4.2. Guardian of a network: E3.6. How many tries prove something: C2.G19.
