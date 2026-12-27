# C0 facts (checked 27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

**The text itself was opened for this lecture** (whole paper or the parts named):
- Duda and Hart (`duda1972`): lines by angle and distance instead of slope and height; also the sentence that the same idea works for circles.
- Patent of Hough (`hough1962`, US 3,069,654, filed 25 March 1960, granted 18 December 1962): lines of particle tracks, with slope and intercept.
- Haralick, Sternberg and Zhuang (`haralick1987`): definitions and rules of erosion, dilation, opening and closing. Opening twice gives the same as opening once.
- Bradley and Roth (`bradley2007`): table of sums (integral image) in a first pass, mean of an s x s window in constant time in the second. They name the limit that we show with the biscuit: the middle of a thing larger than the window is taken for ground.
- JCGM 106 (`jcgm106-2012`): tolerance limit, acceptance limit, guard band, risk of the producer and of the consumer.
- OpenCV tutorials (`opencv_imgproc`), the PyTorch page on AdamW (`pytorch_adamw`), HIPR2 (`hipr2`).

**Only the abstract or the page of the publisher was read**, and only what it says is used:
- `holland1980`, `baumann1982` (vision system that sorts castings from a moving belt, three robots, up to six kinds of castings), `yosinski2014`, `steger2018` (the book), `emva1288`, the page of MVTec AD (`bergmann2019`: the numbers of the page, 15 kinds, training pictures without defects).
- `huang1979`: the histogram of the window is updated when the window moves. `canny1986`: criteria for a good edge detector. `kimme1975`: finds circles and arcs in pictures with edges; we did not see how far they used the direction of the edge, so we do not say so. `steger1998`: position and width of a line below one pixel, bias of lines with unequal sides removed.

**Only the record of the paper was seen** (title, authors, journal, pages; Crossref): `otsu1979`, `hu1962`, `rosenfeld1966`, `suzuki1985`, `smith1978`, `hart2009`, `andrew1979`, `vincent1991`, `tabatabai1984`. The publishers refused automated reading. The methods are described after the OpenCV documentation and the two books, and our own programs calculate them. No number is quoted from these papers.

**Not opened again for this lecture**, taken from the shared database where other lectures checked them: `szeliski2022`, `opencv`, `lewis1995`, `harris1988`, `fischler1981`, `jcgm100-2008`, `osha1910_147`.

# Own measurements
- The world is invented: belt, biscuits, crumbs, prices. A camera picture has 128 x 96 pixels of 1.5 mm. The picture of a place does not depend on the settings, so one recording is enough for all settings. For all 31 runs of the panel Webots and the program without Webots gave the same numbers.
- Shifts 1 to 10 are 600 pictures: 380 single good biscuits, 40 pairs, 180 bad ones (60 burnt, 60 broken, 60 with a bite). Results of all settings: README of the exercise and Table "The experiments" of the chapter.
- The limits of the five rules come from the 60 pictures of shift 11. Brightness 95, area 2,516 and full 0.955 lie in the middle between the last bad and the first good single biscuit. 4,249 lies in the middle between the largest single biscuit (3,008.25) and the smallest pair (5,490): it parts good from good. In the shifts 1 to 10 they make 2 mistakes in 600 pictures. No good biscuit was thrown away. The 460 good biscuits lie on 420 places, and both biscuits of a pair get the same answer, so the rule of three (95%) uses places: up to about 3 / 420 = 0.7%, for this mixture of single ones and pairs. For the 40 pairs alone it would be up to 7.5%. The two mistakes are 2 of 60 bites.
- Cheapest limit for the area, all else as in the colour rule, a bad one costs ten good ones: of the four buttons 2,800 mm² (234), in steps of 10 mm² 2,790 (224), in steps of 1 mm² 2,791 or 2,792 (218). All of these are chosen and counted on the same ten shifts, so a new shift can be a little worse.
- "Wrong pixels" in C0.2 (local threshold, stored empty belt) means: different from the mask of red minus blue above 0. That mask is our comparison, not the truth. The true areas come from the drawing of the biscuit. All with the same 114 pictures (good biscuits of the shifts 1 to 3): empty belt taken away 0.04% in the morning, 40.5% in the sun; one threshold of 100 in the sun 40.1%; mean of the neighbourhood plus 9 in the sun 5.7, 6.3, 7.4 and 10.6% for windows of 15, 21, 31 and 61 pixels. The 99.8% for burnt biscuits are something else: the share of the pixels of that mask (biscuit and crumbs) that the method finds, 18 morning pictures.
- The noise of a picture is a piece of one list of 50,021 random numbers, with a new start for each picture. Pictures are therefore not fully independent in their noise. This is fast enough for plain Python.
- At the border of the picture, shrinking takes nothing away: outside there is no black. Things that touch the border keep their rim there.
- The automatic threshold for the 380 single good biscuits: 95 to 109. The means of its two groups differ by less than 30 for 56 of 60 burnt biscuits, and by at least 55 for all 540 others.
- Brightness is not useless for burnt ones: their pictures have 0 to 80 pixels above 100, all others at least 652. A program that knows that a biscuit lies on every place could count them.
- Sun, biscuit beside the belt: brightness of the thing divided by the median brightness of the belt in the same columns. Shifts 1 to 10: burnt 0.78 to 1.09, all others 1.43 to 2.15. The limit 1.25 was chosen on these. Shifts 11 to 40: burnt 0.75 to 1.09, all others 1.42 to 2.14. With this limit instead of the fixed brightness 100: 0 of 240 burnt ones pass, no good one is lost, the bites pass as before.
- Threshold 60, shift 1: one huge thing on 57 places; on places 23, 35 and 38 (all burnt) one or two islands above 100 mm² are left beside it, so they get the glove.
- Exposure 16 ms: on all 540 places without a burnt biscuit some pixels keep red minus blue above 0, but the largest connected rest has 92.25 mm², less than the limit for crumbs.
- Sun, red minus blue: burnt biscuits that passed in the shifts 1 to 10: 0, 1, 4, 2, 1, 5, 4, 3, 4, 4, together 28 of 60. Shift 1 is lucky.
- Steel nut, 60 pictures: the program as delivered passes 0, the colour rule 11 (it finds nothing and takes the place for an empty belt), the five rules 0. Same noise as for the networks. With only the colour or only the limit for the crumbs: 0. The third rule has no upper limit: 27,648 mm² of orange would pass.
- Gauge, 200 drawn ones: usual error 0.03 bar, worst 0.12. The same gauges with 60% of the light and the old limit for "dark" (125): the face has about 129, noise makes 24% of the ring dark (before 1.5%), and 90 are wrong by more than 0.5 bar. With the limit lowered to 75: worst 0.12 again.
- Cutting pairs apart: middles wrong by 0.3 mm on average, 1.0 mm in the worst case.
- Scratches: limit 9 finds 183 of 200, limit 7 all 200. New test with limit 7: 400 of 400 found, 0 false alarms on 400 clean plates (up to 0.75% possible). All this with a Gaussian filter (0.9 pixels) first. Without it: false alarms on 400 of 400 clean plates with limit 7, on 184 with 10, on 0 with 12. The plates are drawn and clean.
- 0 mistakes with other shifts is no promise for another belt, another lamp or another biscuit.

# The bet against a small network
- 58,529 numbers, starts from random values, 1,200 steps with AdamW, mirrored pictures as free examples. Test: shifts 1 to 10; training pictures from shifts 11 to 40.
- Mean number of wrong decisions of 600, five trainings each:

| Training pictures | 30 | 60 | 120 | 300 | 600 | 1,800 |
| --- | --- | --- | --- | --- | --- | --- |
| Whole picture, morning | 121 | 105 | 96 | 69 | 42 | 40 |
| Whole picture, sun (trained in the morning) | 168 | 289 | 203 | 290 | 245 | 232 |
| Whole picture, sun (trained in both lights, three trainings) | 157 | 123 | 118 | 66 | 57 | 53 |
| Behind the rules, morning | 66 | 55 | 37 | 13 | 4.4 | 0.4 |
| Behind the rules, sun | 124 | 88 | 75 | 71 | 33 | 60 |
| New wish "only smiles" (three trainings) | 285 | 285 | 264 | 34 | 0 | 0.3 |

- The five rules: 2 wrong in the morning, 33 in the sun. For the wish: the old rules let all 300 sad ones pass; a new rule for the mouth was right for all 2,400 pictures.
- Test of the difference on the same 600 pictures: best single network with 1,800 pictures 26 mistakes, rules 2. Sign test: less than 1 in 100,000 by chance. Between the rules (2) and the network behind the rules (0 to 2) there is no difference that we can claim.
- What it does not prove: that rules are better than networks. The network is small and had no training before. The world is friendly to rules (one thing, one belt, one kind of biscuit). A person had looked at many pictures before the rules were written. Five trainings show only roughly how much the start matters.

# Results that went against our expectation, and stay in the lecture
- Better finding can let more bad ones pass: without crumbs in the way the burnt biscuits are no longer thrown away by accident.
- The trick for an edge finer than a pixel brought nothing on the pictures of the exercise (both ways wrong by 0.6 mm), probably because the simulated camera does not mix light at the rim well enough. We did not test this reason, and the two calculations are not the same in every step. In a calculation with mixed pixels the usual error fell from 0.29 to 0.05 pixels.
- Shift 1 alone would have chosen the wrong one of two limits: 2,700 mm² is cheaper there (15 against 17), 2,800 mm² over ten shifts (234 against 317).
- Networks trained with more pictures from the morning did not become better in the sun.
- `cv2.watershed` on the picture of distances put the middles of the pairs wrong by 11.5 mm on average and 27 mm in the worst case, because it compares the colours of neighbours. We flood the distances with our own few lines instead.

# Left out, because we could not check it
- Light lines and other details of the CONSIGHT system, numbers of today's sorting machines, who first used cleaning with shapes in a factory, and all claims "first" about methods except the dates of the papers.

# Left to other lectures
How a camera makes a picture: A3.2. Networks for pictures: D0, C3.4, C3.5 (masks). Corners and points that a robot finds again: C3.G2. Place of a thing for a gripper: D1.4. Tables and planes from depth: C3.1, D1.1. Protection of people: E3. Following a thing through a film is a wish for C3.10.
