// Go deeper: E5.G1 to E5.G9
module.exports = async (H, U, J) => {
  const { D, X, A, G, md, W, src, HX, S } = H;
  const { AMB, key, steps, bar, get } = U;
  let s;
  D.section('Go deeper', '');
  D.deepOpener(
    [
      ['E5.G1', 'The best threshold: derived, tested, and how much is chance', 'Expected cost, true percentages, 30 new beds'],
      ['E5.G2', 'Mixing two clues: the look and the place of a plant', 'Bayes’ rule with the numbers of the exercise'],
      ['E5.G3', 'From a pixel to a nozzle', 'Camera model, delay budget, checking a simple copy'],
      ['E5.G4', 'Does it pay if the numbers are uncertain?', 'Net present value and 200,000 possible futures'],
      ['E5.G5', 'The footprint of one finished task', 'The sum, other countries, and the battery'],
      ['E5.G6', 'How to read a medical study', 'Risk ratio, interval, number of patients, six questions'],
      ['E5.G7', 'Delay and autonomy on Mars', 'Average speed, longest safe step, real rovers'],
      ['E5.G8', 'Finding the way under water', 'How errors grow, and what sound can do'],
      ['E5.G9', 'How the four ways to move boxes were compared', 'Assumptions, and what would change the result'],
    ],
    `GO DEEPER
These slides are for readers who want the calculations. In class show at most one item; E5.G6 is the most useful one for all students. The programs are in the folder source/E5; the numbers are printed by E5_numbers.py.`,
  );

  // ───────────────────────────── E5.G1
  s = D.deep(
    'E5.G1',
    'Title only',
    'Where the formula for the threshold comes from',
    null,
    `DERIVATION
p is the probability that the plant is a weed. If we spray, we lose K with the probability 1 - p. If we leave it, we lose M with the probability p. These two are the expected costs: averages over many plants with the same score.
Spray if the first is smaller than the second. Bring all p to one side: K < p (K + M).
Example with p = 0.80: spraying costs 0.20 x 60 = 12 cents on average, leaving costs 0.80 x 10 = 8 cents. So leave it, although the plant is probably a weed.
With p = 0.90: 6 against 9 cents. Spray.
The cost of the liquid is left out. It is 0.1 cent per millilitre in the exercise and changes almost nothing.
C3.G9 uses the same thought for a detector that may also stay silent.`,
  );
  get(s, 'Here you get the formula from two average costs, and two plants to test it.');
  D.card(s, 0.6, 1.8, 12.13, 1.0);
  D.eq(s, 'E5_eq_risk', 0.8, 1.8, { fs: 24, w: 11.7, h: 1.0 });
  D.card(s, 0.6, 2.95, 12.13, 1.15);
  D.eq(s, 'E5_eq_derive', 0.8, 2.95, { fs: 23, w: 11.7, h: 1.15 });
  D.table(
    s,
    [
      ['Probability of a weed **p**', 'Average cost if we spray', 'Average cost if we leave it', 'Decision'],
      ['0.80', '0.20 × 60 = 12 cents', '0.80 × 10 = **8 cents**', 'leave it'],
      ['0.90', '0.10 × 60 = **6 cents**', '0.90 × 10 = 9 cents', 'spray'],
    ],
    { x: 0.6, y: 4.3, w: 12.13, colW: [3.4, 3.3, 3.3, 2.13], fs: 17.5, rowH: [0.48, 0.55, 0.55], align: ['center', 'center', 'center', 'center'] },
  );
  key(s, '[[s|K]]: price of a killed plant. [[a|M]]: price of a missed weed. The plant with 0.80 is probably a weed, and it is still right to leave it.', 6.05, 0.72, 17);

  s = D.deep(
    'E5.G1',
    'Text left',
    'Are the scores true percentages?',
    [
      'The formula needs a probability. Is a score of 0.80 one? Test it: take all plants with a score near 0.80 and count how many are weeds.',
      'If it is 80%, the scores are **calibrated**. On the chart the points then lie on the diagonal.',
      'Our small network is nearly calibrated. Between 0.5 and 0.8 it says “weed” a little too strongly: at 0.65 only 57% are weeds.',
      'Large networks can be far off. Then correct the scores first, or search the best threshold with test data.',
    ],
    `CALIBRATION
4,707 plants in 30 new simulated beds, sorted by their average score into ten groups. For each group: average score (horizontal) and share of weeds (vertical).
Numbers: 0.55: 43%, 0.65: 57%, 0.75: 67%, 0.85: 90%. The middle groups have only 80 to 100 plants, so the points jump by some percent.
This is one reason why the best threshold in the test is 0.80 and not exactly 0.86. The other one: the curve is flat there.
A simple correction: fit a line through the logits (Platt scaling), or one number for all logits (temperature). Always with data that were not used for training.
Large networks: see D1 and D2 for examples of high scores with wrong answers.`,
  );
  H.lines(s, J.calib.map((q) => q[0]), [['measured in 30 beds', J.calib.map((q) => q[1]), 't'], ['perfect', J.calib.map((q) => q[0]), 'g']], 5.7, 1.75, 7.03, 4.75, { title: 'Share of weeds among plants with this score', xt: 'Score of the network', xu: 0.2, xf: '0.0', x0: 0, x1: 1, lo: 0, hi: 1, unit: 0.2, fmt: '0.0', ls: 3, alt: 'Line chart: the share of weeds follows the score closely, a little below the diagonal between 0.5 and 0.8' });
  src(s, 'Own calculation: 4,707 plants in 30 simulated beds.', 5.7, 6.6, 7.03);

  s = D.deep(
    'E5.G1',
    'Text left',
    'Thirty new beds: how much is chance?',
    [
      'One bed proves little. So the program drove over 30 new beds. Each point is one bed.',
      'Threshold 0.5: **450 cents** on average, and 5 of 30 beds are worse than doing nothing (600).',
      'Threshold 0.87: **265 cents** on average, and no bed is worse than nothing.',
      'The beds differ by about ±73 cents (standard deviation). In the exercise 0.95 costs 387 cents and 0.87 costs 398. This difference of 11 cents says **nothing**: you would need about 350 beds to see it.',
    ],
    `CHANCE
Threshold 0.5: mean 450, standard deviation 116, from 250 to 700 cents. Threshold 0.87: mean 265, standard deviation 73, from 130 to 390.
How many beds for a difference of 11 cents? Two averages of n beds each differ by chance with a standard error of 73 x root(2 / n). It should be at most half of 11: n = 2 x (2 x 73 / 11)^2 = 350. If the same beds are used for both thresholds, fewer are enough, because the beds are then compared one by one.
These beds were calculated with a simple copy of the exercise in Python (E5.G3). It counts the two mistakes only, not the liquid and the time.
The habit to take home: before you say "better", look how much the result jumps from test to test (D2.9).`,
  );
  H.lines(s, J.cost50.map((_, i) => i + 1), [['threshold 0.5', J.cost50, 'a'], ['threshold 0.87', J.cost87, 's'], ['doing nothing', J.cost50.map(() => 600), 'g']], 5.7, 1.75, 7.03, 4.75, { title: 'Cost of the mistakes in each bed (cents)', xt: 'Number of the bed', xu: 5, xf: '0', x0: 0, x1: 31, lo: 0, hi: 800, unit: 200, fmt: '#,##0', dots: true, alt: 'Dot chart with 30 beds: with the threshold 0.5 the costs lie between 250 and 700 cents, with 0.87 between 130 and 390; doing nothing costs 600' });
  src(s, 'Own calculation, 30 simulated beds.', 5.7, 6.6, 7.03);

  // ───────────────────────────── E5.G2
  s = D.deep(
    'E5.G2',
    'Title only',
    'Two clues in one number: multiply the odds',
    null,
    `BAYES WITH ODDS
Odds are another way to write a probability: 0.9 means 9 to 1. Bayes' rule in this form: new odds = old odds times how much better the new clue fits to "weed" than to "lettuce" (C3.2).
q: score of the network. p: score after both clues. f: the factor of the place.
THE FACTOR in the program of the exercise: a lettuce stands within about 2 centimetres of its planting place (standard deviation), a weed stands anywhere in its cell of 30 x 36 centimetres. Exactly on a planting place a lettuce is 43 times more likely: f = 1/43. Far away the weed is much more likely; the program stops at 148, which is e to the power of 5, so that one clue can never decide completely.
Calculation: 9 x 1/43 = 0.21, and 0.21 / 1.21 = 0.17. 9 x 148 = 1,332, and 1,332 / 1,333 = 0.999.
CONDITION: the two clues must be independent for a given kind of plant. Place and look are nearly so.`,
  );
  get(s, 'Here you get the calculation behind the planting plan, with the numbers of the exercise.');
  H.formula(s, 'E5_eq_odds', '**q**: score of the network\n[[t|p]]: score after both clues\n[[s|f]]: how much more likely is a weed than a lettuce **at this place**?', 0.6, 1.8, 12.13, 1.45, { split: 5.4, fs: 26, size: 17 });
  D.card(s, 0.6, 3.45, 12.13, 1.2);
  D.eq(s, 'E5_eq_oddsn', 0.8, 3.45, { fs: 22, w: 11.7, h: 1.2 });
  D.card(s, 0.6, 4.85, 5.95, 1.55);
  D.txt(s, ['**On a planting place**', 'The network says 0.90, the place says “lettuce”. Together **0.17**: do not spray.'], { x: 0.85, y: 4.85, w: 5.5, h: 1.55, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });
  D.card(s, 6.78, 4.85, 5.95, 1.55);
  D.txt(s, ['**Between the places**', 'The network says 0.90, the place says “weed”. Together **0.999**: spray.'], { x: 7.03, y: 4.85, w: 5.5, h: 1.55, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });

  s = D.deep(
    'E5.G2',
    'Text left',
    'Five and a half centimetres decide',
    [
      'The chart shows the score after both clues, for three scores of the network.',
      'Within **5.5 centimetres** of a planting place the plan pulls the score down. Farther away it pushes it up.',
      'On the place itself even a network score of 0.99 becomes 0.70, below the threshold. This saves the young lettuces.',
      '**What it costs:** a weed that grows exactly where a lettuce should stand is spared. And if the machine has planted 6 centimetres beside the plan, the plan does harm.',
    ],
    `WHERE THE PLAN HELPS
At 5.5 centimetres both kinds of plants are equally likely, so the factor is 1.
To be sprayed on a planting place, a plant needs a network score of at least 0.996.
MEASURED in the exercise, young bed: killed 55 -> 4, missed 24 -> 4. Bed like the training: killed 3 -> 1, missed 19 -> 7.
In 30 simulated beds with the threshold 0.87: 265 cents without, 140 with the plan. With the plan the best threshold is no longer 0.80 but 0.44, and the curve is very flat, because most scores are now close to 0 or 1.
A wrong plan is a new source of mistakes. A real robot should compare: do the lettuces that I see lie on my plan? If not, stop using it.`,
  );
  H.lines(s, J.bayes.d, [['network 0.99', J.bayes.p99, 'a'], ['network 0.90', J.bayes.p90, 't'], ['network 0.60', J.bayes.p60, 's'], ['threshold 0.87', J.bayes.d.map(() => 0.87), 'g']], 5.7, 1.75, 7.03, 4.75, { title: 'Score after both clues', xt: 'Distance from the next planting place (cm)', xu: 2, xf: '0', x0: 0, x1: 12, lo: 0, hi: 1, unit: 0.2, fmt: '0.0', alt: 'Line chart: near a planting place the score falls, beyond about six centimetres it rises towards 1' });
  src(s, 'Calculated with the formula of the exercise.', 5.7, 6.6, 7.03);

  // ───────────────────────────── E5.G3
  s = D.deep(
    'E5.G3',
    'Text left',
    'From a pixel to a place on the ground',
    [
      '//Here you get the way from a pixel in the picture to the moment when the valve opens.//',
      'The camera looks straight down. Two triangles have the same shape: the small one behind the lens and the large one down to the plants.',
      'So a distance in the picture (**u**, in pixels) and a distance on the ground (**X**) belong together. **f** is the focal length in pixels, **h** the height.',
      'Our camera: f = 132.4 pixels, h = 1.02 metres. 53 pixels from the middle are **0.41 metres**.',
    ],
    `CAMERA MODEL (C3.1)
The picture of the exercise has 160 x 120 pixels. Half of its width is 80 pixels, and the opening angle gives f = 80 / 0.6044 = 132.4 pixels. So the camera sees 0.62 metres to each side.
The height is measured to the leaves, not to the soil. If a plant is 5 centimetres higher than expected, h is 5% too large, and the place of a plant at 0.41 m is wrong by 2 centimetres.
One pixel is 1.02 / 132.4 = 0.8 centimetres on the ground. More pixels make the place finer, but the errors of the height stay.
Real lenses bend straight lines a little. This is corrected before the formula (C3.G items on calibration).`,
  );
  await H.fig(s, A + 'E5_G3_camera.png', 'Side view of the camera above the field: a plant 53 pixels from the middle of the picture lies 0.41 metres from the middle on the ground', {});
  D.card(s, 5.7, 5.75, 7.03, 0.95);
  D.eq(s, 'E5_eq_pixel', 5.8, 5.75, { fs: 20, w: 6.8, h: 0.95 });

  s = D.deep(
    'E5.G3',
    'Title only',
    'The faster the robot, the larger every small delay',
    null,
    `DELAY BUDGET
Constant delay: the valve needs 0.15 seconds. Error = speed x delay. It can be removed completely with LEAD = 0.15.
Changing delay: in the program every opening differs by chance, with a standard deviation of 0.012 seconds. This part cannot be removed. At 0.5 m/s it is 0.6 centimetres, at 2 m/s 2.4 centimetres.
Length of a shot: the valve stays open for at least 0.10 seconds, and the wet strip gets 2 centimetres longer at each end. 0.5 m/s: 5 + 4 = 9 cm. 1 m/s: 14 cm. 2 m/s: 24 cm.
MEASURED in Webots with LEAD = 0.15 and CUT = 0.87: at 0.5 m/s 1 lettuce was hit beside a weed, at 1 m/s 6, at 2 m/s 14.
So the remedy against speed is a faster valve, not a better network.
The same table can be made for every robot that acts while it moves: a hand that closes around a moving part, a car that brakes.`,
  );
  H.formula(s, 'E5_eq_early', '[[s|v]]: speed of the robot\n[[a|t]]: delay of the valve', 0.6, 1.35, 12.13, 0.95, { fs: 23, split: 7.6, size: 17 });
  D.table(
    s,
    [
      ['Speed', 'Constant delay, 0.15 s', 'Length of one shot', 'Neighbours hit'],
      ['0.5 m/s', '7.5 cm', '9 cm', '1'],
      ['1.0 m/s', '15 cm', '14 cm', '6'],
      ['2.0 m/s', '30 cm', '24 cm', '14'],
    ],
    { x: 0.6, y: 2.55, w: 12.13, colW: [2.2, 3.5, 3.3, 3.13], fs: 19, rowH: [0.5, 0.6, 0.6, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(
    s,
    [
      '**The constant part** can be removed: give the order earlier.',
      '**The part that changes by chance** stays. Here it is ±0.012 seconds, at 0.5 metres per second ±0.6 centimetres.',
      '**The shot gets longer** with the speed, because the valve cannot open for less than 0.10 seconds. So the liquid reaches the neighbours.',
    ],
    { x: 0.6, y: 5.0, w: 12.13, h: 1.6, fontSize: 17.5, paraSpaceAfter: 6 },
  );
  src(s, 'Neighbours: lettuces that were hit because they stood beside a weed, measured in Webots. Delay already corrected.', 0.6, 6.68);

  s = D.deep(
    'E5.G3',
    'Title only',
    'A simple copy of the camera, and how it was checked',
    null,
    `CHECK THE COPY
Webots needs seconds for one bed. A small Python program that draws the plants from above needs much less, so we could test 30 beds and 50 thresholds. But is the copy right?
CHECK: the same bed was seen by both. For every plant the measured size and colour were compared, and a straight line was fitted.
Size in Webots = 1.0853 x size in the copy + 0.36 cm. Colour in Webots = 0.8542 x colour in the copy + 0.114.
The reason: in Webots the light and the height of the leaves are calculated, in the copy the plants are flat.
Example: 20.0 cm in the copy become 22.1 cm. A network trained without this correction would see every young plant with a wrong size.
AFTER THE CORRECTION the copy gives similar results, not the same ones: one bed in Webots costs 398 cents with liquid and time, the 30 beds of the copy cost 130 to 390 cents without them. So all numbers of the exercise were measured in Webots itself.
The same question comes with every simulator and every digital twin: C2.3.`,
  );
  D.txt(s, 'The 30 test beds were calculated with a small Python program that copies the camera. Before we trusted it, we compared it with Webots, plant by plant.', { x: 0.6, y: 1.3, w: 12.1, h: 0.7, fontSize: 18 });
  D.table(
    s,
    [
      ['Clue', 'Correction (a straight line)', 'Example: the copy says', 'In Webots it is'],
      ['**Size of the plant**', '1.085 × size + 0.36 cm', '20.0 cm', '**22.1 cm**'],
      ['**Colour** (red ÷ green)', '0.854 × colour + 0.114', '0.60', '**0.63**'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [3.2, 3.9, 2.7, 2.33], fs: 18.5, rowH: [0.5, 0.65, 0.65], align: ['left', 'center', 'center', 'center'] },
  );
  steps(
    s,
    [
      ['1', 'Compare', 'Let both look at the same plants.', X.S],
      ['2', 'Correct', 'Fit a line through the differences.', X.T],
      ['3', 'Say it', 'Write which number comes from the copy.', X.A],
    ],
    0.6,
    4.2,
    12.13,
    0.52,
    0.08,
    3.2,
    { f1: 18, f2: 17.5, fd: 15 },
  );
  key(s, 'A fast copy is useful for many tests. **The last test belongs on the better simulator, or on the real robot.**', 6.08, 0.68, 17.5);

  // ───────────────────────────── E5.G4
  s = D.deep(
    'E5.G4',
    'Text left',
    'Money in five years is worth less than money today',
    [
      '//Here you get a fair sum over many years, and then the same sum with uncertain numbers.//',
      'Money that comes later is worth less: today it could already earn **interest** (**i**). Dividing by 1 + i for every year corrects this.',
      'The result **V** is the **net present value**. Above zero the robot is better than putting the money in the bank.',
      'Our cell: price C = 100, saving S = 50, service U = 8 (thousand euros), i = 8%. After 8 years V = **141**. The line crosses zero in the third year.',
    ],
    `NET PRESENT VALUE
Year by year with 8%: -61, -25, 8, 39, 68, 94, 119, 141 thousand euros. Without interest: -58, -16, 26, 68, 110, 152, 194, 236.
A1.G10 has the pay-back time with interest for the same cell. Here we need the complete sum, because the next two slides change every number in it.
CHECK ONE STEP: year 1: -100 + 42 / 1.08 = -61.1.
The interest rate is a choice of the company. A high one means: "we have other good ideas for this money".
Taxes, a loan, and the value of the used robot at the end are left out. All prices are examples.`,
  );
  H.lines(s, [0, 1, 2, 3, 4, 5, 6, 7, 8], [['with 8% interest', [-100, -61.1, -25.1, 8.2, 39.1, 67.7, 94.2, 118.7, 141.4], 's'], ['without interest', [-100, -58, -16, 26, 68, 110, 152, 194, 236], 'g']], 5.7, 1.75, 7.03, 3.65, { title: 'Sum after each year (thousand euros)', xt: 'Years', xu: 1, xf: '0', x0: 0, x1: 8, lo: -100, hi: 250, unit: 50, fmt: '0', alt: 'Line chart: the sum starts at minus 100, crosses zero in the third year and reaches 141 after eight years with interest, 236 without' });
  H.formula(s, 'E5_eq_npv', '**n**: number of the year\n**L**: years until the end, 8', 5.7, 5.55, 7.03, 1.1, { fs: 20, split: 3.9, size: 16 });

  s = D.deep(
    'E5.G4',
    'Title only',
    'Which number must you know best?',
    null,
    `ONE NUMBER AT A TIME
Change one input to a bad but possible value and keep the others. The plan gives 141.
Saving 20 instead of 50 (fewer parts): -31. Five years instead of eight: 68. Price 150 instead of 100: 91. Service 14 instead of 8: 107. Saving 45 instead of 50: 113.
The saving moves the result most. It depends on the number of parts that are sold, so ask the sales department, not the robot maker.
The bars show the loss against the plan: 172, 73, 50, 34 and 28 thousand euros.
This is a sensitivity analysis. Its weak point: in reality several numbers go wrong together. The next slide does this.`,
  );
  D.txt(s, 'Change **one** number to a bad value, keep the others, and look at the result. The plan gives 141 thousand euros.', { x: 0.6, y: 1.3, w: 12.1, h: 0.4, fontSize: 18 });
  [
    ['Saving 20 instead of 50', 'fewer parts are sold', -31],
    ['5 years instead of 8', 'the product is not sold any more', 68],
    ['Price 150 instead of 100', 'the cell gets more expensive', 91],
    ['Service 14 instead of 8', 'more repairs', 107],
  ].forEach((r, i) => {
    const y = 1.95 + i * 0.98,
      k = 0.034,
      x0 = 6.2;
    D.card(s, 0.6, y, 12.13, 0.86);
    D.txt(s, r[0], { x: 0.85, y: y + 0.06, w: 3.9, h: 0.42, fontSize: 18.5, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 0.85, y: y + 0.47, w: 3.9, h: 0.32, fontSize: 15, color: X.G });
    D.line(s, x0, y + 0.06, x0, y + 0.8, { w: 2, color: X.INK });
    s.addShape(S.rect, { x: r[2] < 0 ? x0 + r[2] * k : x0, y: y + 0.23, w: Math.abs(r[2]) * k, h: 0.4, fill: { color: r[2] < 0 ? X.A : X.S }, line: { type: 'none' }, objectName: 'Bar ' + r[2], altText: String(r[2]) });
    D.txt(s, String(r[2]).replace('-', '−'), { x: r[2] < 0 ? x0 + 0.15 : x0 + r[2] * k + 0.15, y, w: 1.2, h: 0.86, fontSize: 20, bold: true, valign: 'middle' });
    D.line(s, x0 + 141 * k, y + 0.06, x0 + 141 * k, y + 0.8, { w: 2, color: X.G, dash: 'dash' });
  });
  D.txt(s, 'dashed: the plan, 141', { x: 9.6, y: 5.85, w: 3.1, h: 0.3, fontSize: 14.5, color: X.G, align: 'right' });
  key(s, '**The saving** matters most here. It depends on how many parts are sold.', 6.15, 0.62, 18);

  s = D.deep(
    'E5.G4',
    'Text left',
    '200,000 possible futures',
    [
      'All numbers can be wrong together. So let the computer draw them by chance, 200,000 times, and calculate V each time. This is a **Monte Carlo simulation**.',
      'Price 90 to 150, saving 20 to 55, service 6 to 14, life of the product 5 to 10 years.',
      'The middle result is **51**, and not the 141 of the plan. In **16%** of the futures the robot loses money.',
      'So tell your boss a range: “Probably between −30 and 141. One time in six we lose.”',
    ],
    `MONTE CARLO
Triangular distributions, in thousand euros: price 90 / 100 / 150 (lowest, most likely, highest), saving 20 / 45 / 55, service 6 / 8 / 14, life 5 to 10 full years, all equally likely, interest 8%.
Result: middle value (median) 51, 5% to 95% of the futures: -30 to 141, loss in 16%. Median of the simple pay-back time: 3.6 years.
WHY IS THE PLAN SO FAR FROM THE MIDDLE? A plan often takes the best value for every number: price 100, saving 50, eight years. Each one is possible, all together are rare.
WEAK POINT: we draw the numbers independently. In a crisis fewer parts are sold AND the product ends earlier. Then the bad side is heavier than here.
The ranges are invented for this example. In a real project write down where each range comes from.`,
  );
  bar(s, J.npv.x.map((v) => String(v).replace('-', '−')), J.npv.share, 5.7, 1.35, 7.03, 4.35, 'Share of the futures (%), steps of 20 thousand euros', J.npv.x.map((v) => (v < 0 ? HX.a : HX.s)), {
    dir: 'col',
    fmt: '0',
    hi: 17,
    cf: 12,
    df: 12,
    gap: 12,
    xt: 'Net present value from ... (thousand euros)',
    alt: 'Column chart of 200,000 calculated futures: most lie between minus 30 and 141 thousand euros, 16 percent are below zero',
  });
  key(s, 'The question changes from “Does it pay?” to **“How likely is a loss, and can we bear it?”**', 5.8, 0.85, 17.5, 5.7, 7.03);

  // ───────────────────────────── E5.G5
  s = D.deep(
    'E5.G5',
    'Title only',
    'One sum: making it, running it, and the number of tasks',
    null,
    `THE SUM
g: footprint of one task. B: footprint of making the robot. E: electricity in its whole life. m: footprint of one kilowatt-hour. N: number of finished tasks.
Values of the study (Stuhlenmiller and others, 2021, UR5): B = 462.2 kg, E = 6,913 kWh in 36,000 hours, m = 0.5459 kg per kWh. The task takes 6 seconds, so N = 36,000 x 3,600 / 6 = 21.6 million.
g = (462.2 + 3,774) / 21.6 million = 0.196 g.
THE POWER: 192 watts on average. About 100 watts are always there: controller, fans, brakes. The rest is movement.
WHAT YOU CAN CHANGE, in this order here: N (use it well, let it live long), E (switch off, move less), m (where and when you use electricity), B (a lighter arm).
"CO2" on these slides always means CO2 equivalents: other gases converted by their effect on the climate.`,
  );
  get(s, 'Here you get the calculation behind “0.20 grams per task”, and you can put in your own robot.');
  D.card(s, 0.6, 1.8, 12.13, 1.45);
  D.eq(s, 'E5_eq_foot', 0.8, 1.8, { fs: 24, w: 11.7, h: 1.45 });
  D.table(
    s,
    [
      ['Symbol', 'What it is', 'In the study', 'What makes it smaller?'],
      ['[[a|B]]', 'making the robot', '462 kg CO₂', 'less metal, used parts'],
      ['[[s|E]]', 'electricity in its whole life', '6,913 kWh', 'switch off, shorter movements'],
      ['**m**', 'footprint of one kilowatt-hour', '0.546 kg CO₂', 'clean electricity'],
      ['**N**', 'finished tasks: more is better', '21.6 million', 'a long life, few pauses'],
    ],
    { x: 0.6, y: 3.45, w: 12.13, colW: [1.3, 4.4, 2.6, 3.83], fs: 17.5, rowH: [0.46, 0.52, 0.52, 0.52, 0.52] },
  );
  D.txt(s, 'About 100 watts of the average 192 watts flow all the time, even when the arm stands still.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 17 });
  src(s, `${D.cite('stuhlenmiller2021')}. Division and rounding: own calculation.`, 0.6, 6.66);

  s = D.deep(
    'E5.G5',
    'Title only',
    'The same arm in other countries',
    null,
    `OTHER ELECTRICITY
Own calculation: the arm of the study with the average electricity of 2025 from Ember. World 458 g per kWh, European Union 210, India 670. The study itself uses 546 g.
Electricity: 6,913 kWh x 0.458 = 3,166 kg, together with 462 kg = 3,628 kg, divided by 21.6 million = 0.17 g. EU: 1,452 + 462 = 1,914 kg, 0.09 g. India: 4,632 + 462 = 5,094 kg, 0.24 g.
Making it has the same 462 kg in all lines, because we have no other number. In reality it depends on the country where the arm was made.
The average of a country hides much: at noon with sun the value is lower, on a dark winter evening higher.
So the share for making it grows from 9% to 24%. In a country with clean electricity a long life of the robot matters more than a saving mode.`,
  );
  D.table(
    s,
    [
      ['Average electricity of', 'One kilowatt-hour', 'Share for making the arm', 'One task'],
      ['**India**, 2025', '670 g', '9%', '0.24 g'],
      ['**The study**', '546 g', '11%', '0.20 g'],
      ['**World**, 2025', '458 g', '13%', '0.17 g'],
      ['**European Union**, 2025', '210 g', '24%', '0.09 g'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 2.7, 2.6, 2.63], fs: 19, rowH: [0.5, 0.65, 0.65, 0.65, 0.65], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(
    s,
    ['**Clean electricity:** the footprint of a task falls, and the share for **making** the robot grows. Then repair and a long life are the best way to save.', '**Electricity from coal:** the use counts most. Then a sleep mode and short movements are the best way.'],
    { x: 0.6, y: 4.95, w: 12.13, h: 1.5, fontSize: 18.5, paraSpaceAfter: 8 },
  );
  src(s, `CO₂ equivalents. Electricity: ${D.cite('ember2026')}. Arm: ${D.cite('stuhlenmiller2021')}. Own calculation.`, 0.6, 6.62);

  s = D.deep(
    'E5.G5',
    'Title only',
    'A battery robot: what does one stored kilowatt-hour cost?',
    null,
    `BATTERY
Making 1 kWh of battery: about 62 kg CO2 for LFP cells and 74 kg for NMC811 cells (Peiseler and others, 2024, middle values; the spread between factories is large). LFP and NMC are two kinds of lithium cells (A5.3).
OWN CALCULATION: 3,000 full charges, on average 90% of the first capacity: 1 kWh of battery delivers 2,700 kWh in its life. 62,000 g / 2,700 = 23 g for each kWh.
A battery that is dead after 500 charges: 74,000 g / 450 = 164 g for each kWh.
The numbers of charges are assumptions. A5.G13 shows what makes a battery old: heat, full charge, deep discharge.
Compare with the electricity itself: 458 g per kWh in the world average.
WHAT IS NOT COUNTED on these slides: losses of the charger, the motor, the frame, transport, and the end of life. A complete study must say what it leaves out. If it does not, be careful with its result.`,
  );
  H.big(s, 0.6, 1.35, 5.95, '23 g for each kWh', 'battery with 62 kg CO₂ per kWh that lives for 3,000 charges', X.OK, 1.45);
  H.big(s, 6.78, 1.35, 5.95, '164 g for each kWh', 'battery with 74 kg CO₂ per kWh that lives for 500 charges', X.A, 1.45);
  D.txt(
    s,
    [
      'A battery stores energy, and making it causes CO₂. Divide this by all the energy that it will ever deliver.',
      '**Long life:** 1 kWh of battery × 3,000 charges × 90% = 2,700 kWh. 62,000 g ÷ 2,700 = 23 g.',
      '**Short life:** 1 kWh × 500 charges × 90% = 450 kWh. 74,000 g ÷ 450 = 164 g.',
      'For comparison: making the electricity itself causes 458 g per kWh, world average of 2025.',
    ],
    { x: 0.6, y: 3.1, w: 12.13, h: 2.45, fontSize: 18.5, paraSpaceAfter: 9 },
  );
  key(s, 'A battery that is treated well has **seven times** less footprint for each kilowatt-hour in this example.', 5.65, 0.8, 18.5);
  src(s, `Making a battery: ${D.cite('peiseler2024')}. Electricity: ${D.cite('ember2026')}. Numbers of charges: assumption.`, 0.6, 6.62);

  // ───────────────────────────── E5.G6
  s = D.deep(
    'E5.G6',
    'Title only',
    'From counted patients to a risk ratio',
    null,
    `AN INVENTED STUDY
Two groups of 200 patients, divided by chance. With the new method 12 have a problem, with the old one 24.
RISK: 12 / 200 = 6%, 24 / 200 = 12%. RISK RATIO: 6 / 12 = 0.50. DIFFERENCE: 6 percentage points. 1 / 0.06 = 17: treat 17 patients with the new method, and one problem less happens, on average. This is the number needed to treat.
The same ratio can mean very different things: from 12% to 6% helps one of 17; from 0.2% to 0.1% helps one of 1,000. The headline "half as often" is right in both cases.
Always look for the counts. If a text gives only "50% less", ask: of what?
All numbers are invented. Nothing here is medical advice.`,
  );
  get(s, 'Here you get what you need to read the result of a study: a ratio, a difference, an interval, and six questions.');
  D.table(
    s,
    [
      ['Invented study', 'Patients', 'Problem', 'Risk'],
      ['**New method**', '200', '12', '6%'],
      ['**Old method**', '200', '24', '12%'],
    ],
    { x: 0.6, y: 1.8, w: 5.95, colW: [2.1, 1.2, 1.5, 1.15], fs: 17.5, rowH: [0.48, 0.55, 0.55], align: ['left', 'center', 'center', 'center'] },
  );
  D.card(s, 6.78, 1.8, 5.95, 1.58);
  D.eq(s, 'E5_eq_rr', 6.95, 1.8, { fs: 24, w: 5.6, h: 1.58 });
  H.big(s, 0.6, 3.65, 3.9, '0.50', 'risk ratio: half as many problems', X.T, 1.45);
  H.big(s, 4.72, 3.65, 3.9, '6 points', 'risk difference: from 12% to 6%', X.S, 1.45);
  H.big(s, 8.84, 3.65, 3.89, 'one in 17', 'patients is spared a problem: 1 ÷ 0.06', X.OK, 1.45);
  key(s, 'From 0.2% to 0.1% is a ratio of 0.50 too, but it helps only one of 1,000. **Always ask for the counts.**', 5.4, 0.95, 19);

  s = D.deep(
    'E5.G6',
    'Text left',
    'The interval: which ratios also fit the data?',
    [
      'Repeat the study with other patients, and the counts change by chance. The **95% interval** shows how much.',
      'Method: in 95 of 100 repeated studies an interval made in this way contains the true ratio.',
      'Our study: 0.50, interval **0.26 to 0.97**. It could be a large help, or almost none.',
      'If the interval contains 1, the study shows no clear difference. This is **not a proof** that both are equal: perhaps there were too few patients.',
    ],
    `THE FORMULA
R: risk ratio. a = 12 and b = 24: patients with a problem. n: patients in each group, 200. ln: natural logarithm. We calculate on the logarithmic scale because half and double are then equally far from 1. At the end take the exponential of both ends.
Root of (1/12 - 1/200 + 1/24 - 1/200) = 0.339. 1.96 x 0.339 = 0.665. ln 0.50 = -0.693. Ends: exp(-1.358) = 0.26 and exp(-0.028) = 0.97.
CHECK THE REVIEW of the main slide: the interval 0.35 to 0.78 has its middle at 0.52 on the logarithmic scale, as printed. So the numbers fit together.
The formula is an approximation for counts that are not too small. For single digits use exact methods.
The review puts 13 studies together with weights (random-effects model); this is more than our formula does.`,
  );
  {
    // three intervals on a logarithmic scale
    D.card(s, 5.7, 1.35, 7.03, 3.35);
    const x0 = 6.4,
      x1 = 12.2,
      q = (v) => x0 + ((Math.log(v) - Math.log(0.2)) / (Math.log(1.5) - Math.log(0.2))) * (x1 - x0);
    D.line(s, q(1), 1.95, q(1), 3.9, { color: X.INK, w: 2.5 });
    D.txt(s, '1 = no difference', { x: q(1) - 1.4, y: 1.5, w: 2.8, h: 0.35, fontSize: 15.5, bold: true, align: 'center' });
    D.line(s, q(0.257), 2.85, q(0.972), 2.85, { color: X.T, w: 6 });
    D.dot(s, q(0.5) - 0.16, 2.69, 0.32, X.T, '', { name: 'Best estimate 0.50' });
    [['0.26', 0.257], ['0.50', 0.5], ['0.97', 0.972]].forEach(([t, v], i) => D.txt(s, t, { x: q(v) - 0.5 - (i === 2 ? 0.25 : 0), y: 2.3, w: 1, h: 0.33, fontSize: 17, bold: i === 1, align: 'center', color: i === 1 ? X.T : X.INK }));
    [[0.25, 'a quarter'], [0.5, 'half'], [1, 'the same']].forEach(([v, t]) => D.txt(s, t, { x: q(v) - 0.8, y: 4.05, w: 1.6, h: 0.32, fontSize: 14.5, color: X.G, align: 'center' }));
  }
  H.formula(s, 'E5_eq_ci', '', 5.7, 4.9, 7.03, 1.25, { fs: 21 });
  D.txt(s, '**a**, **b**: patients with a problem. **n**: patients in each group.', { x: 5.7, y: 6.25, w: 7.03, h: 0.35, fontSize: 16 });

  s = D.deep(
    'E5.G6',
    'Title only',
    'More patients make the interval shorter',
    null,
    `NUMBER OF PATIENTS
The same risks, 6% and 12%, with more patients. 200 in each group: 0.26 to 0.97. 800: 0.36 to 0.70. 2,000: 0.41 to 0.62.
Four times as many patients make the interval about half as long (on the logarithmic scale). To make it ten times shorter you need 100 times as many patients. This is why single studies are often too small, and why reviews put many studies together.
A LARGE STUDY can also find a difference that is real and too small to matter for anybody. So read the size of the effect, not only whether 1 is outside.
THE SAME RULE holds for tests of a robot: from 20 to 80 attempts the interval of the success rate becomes half as long (D2.9).`,
  );
  {
    D.card(s, 0.6, 1.35, 12.13, 3.75);
    const x0 = 4.2,
      x1 = 12.2,
      q = (v) => x0 + ((Math.log(v) - Math.log(0.22)) / (Math.log(1.25) - Math.log(0.22))) * (x1 - x0);
    D.line(s, q(1), 1.95, q(1), 4.65, { color: X.INK, w: 2.5 });
    D.txt(s, '1 = no difference', { x: q(1) - 1.3, y: 1.5, w: 2.6, h: 0.35, fontSize: 16, bold: true, align: 'center' });
    ['200', '800', '2,000'].forEach((t, i) => {
      const y = 2.4 + i * 0.95,
        lo = J.rr.lo[i],
        hi = J.rr.hi[i];
      D.txt(s, `**${t}** in each group`, { x: 0.9, y: y - 0.25, w: 3.2, h: 0.5, fontSize: 19, valign: 'middle' });
      D.line(s, q(lo), y, q(hi), y, { color: [X.A, AMB, X.S][i], w: 7 });
      D.dot(s, q(0.5) - 0.16, y - 0.16, 0.32, [X.A, AMB, X.S][i], '', { name: 'Best estimate 0.50' });
      D.txt(s, lo.toFixed(2), { x: q(lo) - 0.95, y: y - 0.2, w: 0.8, h: 0.4, fontSize: 17, align: 'right', valign: 'middle' });
      D.txt(s, hi.toFixed(2), { x: q(hi) + (i ? 0.15 : 0.32), y: y - 0.2, w: 0.8, h: 0.4, fontSize: 17, valign: 'middle' });
    });
  }
  D.card(s, 0.6, 5.3, 5.95, 1.3);
  D.txt(s, '**Four times** as many patients: the interval becomes about **half** as long.', { x: 0.85, y: 5.3, w: 5.5, h: 1.3, fontSize: 18.5, valign: 'middle' });
  D.card(s, 6.78, 5.3, 5.95, 1.3);
  D.txt(s, 'The same holds for robot tests: 80 attempts instead of 20 (D2.9).', { x: 7.03, y: 5.3, w: 5.5, h: 1.3, fontSize: 18.5, valign: 'middle' });

  s = D.deep(
    'E5.G6',
    'Title only',
    'Six questions for every study',
    null,
    `CHECKLIST
Take the study of Catto and others (2022) and answer the six questions with the class:
1. Yes, randomised. 2. Main result: days alive and out of hospital within 90 days, written down before. 3. 338 patients, 305 in the main result; difference 2.2 days, 0.50 to 3.85. 4. Open surgery by experienced surgeons. 5. Bladder cancer, nine hospitals in the United Kingdom. 6. See the end of the paper: money and interests of the authors are listed there.
SURROGATE: a value that is easy to measure and stands for something that matters to the patient, for example the time of the operation instead of the time until the patient can walk.
BLINDING: in drug studies neither patient nor doctor knows who gets what. With a robot in the room this is hardly possible for the surgeon, but the person who counts the results can be kept in the dark.
The questions work for robot papers too: replace "patients" by "attempts".
This helps to read a study. It does not replace the advice of a doctor.`,
  );
  steps(
    s,
    [
      ['1', 'Did chance divide the groups?', 'If not: were the groups alike at the start?', X.S],
      ['2', 'What was counted?', 'Something that patients feel, and written down before the start?', X.S],
      ['3', 'How many, and how sure?', 'Counts in both groups, and the interval, not only “half as often”.', X.T],
      ['4', 'Compared with what?', 'With the best usual method, or with a weak one?', X.T],
      ['5', 'For whom?', 'Which illness, which age, which country, which training of the team?', AMB],
      ['6', 'Who paid?', 'Money and interests of the authors stand at the end of the paper.', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.72,
    0.11,
    4.7,
    { f1: 19, f2: 17.5, fd: 18 },
  );
  key(s, 'Replace “patients” by “attempts”, and you can read a **robot paper** in the same way.', 6.4, 0.5, 17);

  // ───────────────────────────── E5.G7
  s = D.deep(
    'E5.G7',
    'Text left',
    'How fast is a rover that has to ask?',
    [
      '//Here you get the average speed for every step length, and the longest step that is still safe.//',
      'One round: drive the length **L** with the speed **v**, then wait for question and answer, two times **T**.',
      'With T = 20 minutes a step of 5 metres gives 7 metres per hour, a step of 50 metres gives 49.',
      'With the short delay of the Moon the step length hardly matters. With the delay of Mars it decides the speed.',
    ],
    `AVERAGE SPEED
v = 0.04 m/s, 2T = 2,400 s for Mars and 2.6 s for the Moon.
CHECK: L = 5 m: 5 / 0.04 = 125 s of driving, 2,525 s for the round, 3,600 x 5 / 2,525 = 7.1 metres per hour. L = 50: 1,250 + 2,400 = 3,650 s, 49.3 metres per hour. L = 100: 73.5.
For very long steps the average speed comes close to 144 metres per hour, the speed of the wheels.
Real missions are different: a team on the Earth works in shifts, contact is possible only some times per day through satellites around Mars, and one plan covers a whole day. Then the waiting time is not 40 minutes but almost a day, and the step is a whole day of driving.`,
  );
  H.lines(s, J.step, [['Moon, 2.6 s', J.stepmoon, 's'], ['Mars, 40 min', J.stepv, 'a']], 5.7, 1.75, 7.03, 3.5, { title: 'Metres per hour', xt: 'Length of one step (m)', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 160, unit: 40, fmt: '0', alt: 'Line chart: with the delay of the Moon about 140 metres per hour for every step length, with the delay of Mars 7 metres per hour for 5 metre steps and 73 for 100 metre steps' });
  D.card(s, 5.7, 5.4, 7.03, 1.25);
  D.eq(s, 'E5_eq_step', 5.9, 5.4, { fs: 19, w: 2.6, h: 1.25 });
  D.txt(s, '**v**: speed while driving, 0.04 m/s\n**T**: delay in one direction'.split('\n'), { x: 8.8, y: 5.4, w: 3.8, h: 1.25, fontSize: 16.5, valign: 'middle', paraSpaceAfter: 3 });

  s = D.deep(
    'E5.G7',
    'Title only',
    'How long may a step be?',
    null,
    `THE LONGEST SAFE STEP
Long steps are faster, but the rover must not hit a stone on the way. Wheels slip in sand, so the rover does not know exactly how far it is.
Slip 10% means: after 5 metres the position is wrong by up to 0.5 metres. If there is 0.5 metres of free space on each side, 5 metres is the limit.
If the rover looks at the ground with its cameras and measures its own movement (visual odometry, C3.7), the error is much smaller. With 2%: 0.5 / 0.02 = 25 metres.
From the formula of the last slide: 5 m steps give 7.1 metres per hour, 25 m steps 29.8.
AND WITH A PLANNER ON BOARD the rover looks again every few metres. Then the waiting time falls out of the calculation.
10%, 2% and 0.5 metres are example values, no data of a real rover. On a steep slope of loose sand the slip is much larger.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.2);
  D.eq(s, 'E5_eq_slip', 0.8, 1.35, { fs: 25, w: 11.7, h: 1.2 });
  D.table(
    s,
    [
      ['How the rover measures its way', 'Error', 'Longest step', 'Metres per hour'],
      ['counts the turns of its wheels', '10%', '5 m', '7'],
      ['also compares pictures of the ground', '2%', '25 m', '30'],
      ['looks and plans on board', 'corrected on the way', 'no fixed limit', '108, simulated'],
    ],
    { x: 0.6, y: 2.8, w: 12.13, colW: [4.9, 2.6, 2.2, 2.43], fs: 18, rowH: [0.48, 0.54, 0.54, 0.54], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(s, '**L**: length of a step. **Free space**: 0.5 metres between the rover and the next stone. **Slip**: the share of the way that the wheels lose in the sand.', { x: 0.6, y: 5.08, w: 12.13, h: 0.75, fontSize: 17 });
  key(s, 'A better measurement of the own way allows longer steps. **Autonomy begins with good measuring.**', 5.85, 0.8, 18.5);
  src(s, 'Example values, own calculation. No data of a real rover.', 0.6, 6.7);

  s = D.deep(
    'E5.G7',
    'Title only',
    'What the team of Perseverance reported',
    null,
    `REAL NUMBERS
Source: Verma and others, 2023, a paper of the team in Science Robotics about the first Martian year of driving. The rover drove 17.7 km. For 88% of it the automatic navigation checked the way (AutoNav). The longest drive without a person looking at pictures in between: 699.9 metres. The longest way in one Martian day in this time: 347.7 metres.
NASA, October 2026: up to 412 metres per day, 45.22 km in total, more than 90% with automatic navigation.
WHAT STAYS WITH PEOPLE: where to go, which stone to study, which ground is too dangerous. The rover decides how to go around the stones of the next metres.
THINKING WHILE DRIVING: the rover has an extra computer for pictures, so it can plan without stopping. Older rovers had to stop for each plan.
One Martian day (sol) is about 40 minutes longer than a day on Earth.`,
  );
  H.big(s, 0.6, 1.35, 3.9, '88%', 'of the first 17.7 kilometres were checked by the automatic navigation', X.S, 1.6);
  H.big(s, 4.72, 1.35, 3.9, '699.9 metres', 'the longest drive without a person looking at the pictures in between', X.T, 1.6);
  H.big(s, 8.84, 1.35, 3.89, '347.7 metres', 'the longest way in one Martian day, in this first year', X.A, 1.6);
  D.table(
    s,
    [
      ['Decision', 'Who?', 'How often?'],
      ['Which place is interesting for science?', 'people on the Earth', 'every few weeks'],
      ['Which way in large steps?', 'people, with pictures from above', 'about every day'],
      ['Left or right around this stone?', 'the rover', 'every few metres'],
    ],
    { x: 0.6, y: 3.25, w: 12.13, colW: [5.2, 4.1, 2.83], fs: 18, rowH: [0.48, 0.58, 0.58, 0.58] },
  );
  key(s, 'The slow decisions stay with people. **The fast ones moved to the rover.**', 5.65, 0.8, 19);
  src(s, `${D.cite('verma2023')}. Table: simplified.`, 0.6, 6.6);

  // ───────────────────────────── E5.G8
  s = D.deep(
    'E5.G8',
    'Text left',
    'How an error grows when nothing corrects it',
    [
      '//Here you get the size of the error under water, and what satellites and sound can do against it.//',
      'A wrong **direction** (δ) pushes the robot sideways: 26 metres for each kilometre at 1.5 degrees.',
      'A **current** (c) carries it away, even if it stands still in the water.',
      'After one hour: 141 metres from the compass and 162 metres from the current.',
      'A sonar that measures the speed over the ground sees the current. With 2% error: 108 metres.',
    ],
    `ERROR BUDGET
Straight line, v = 1.5 m/s, compass error 1.5 degrees, current 0.045 m/s. After 60 minutes: 1.5 x 3,600 x sin(1.5 degrees) = 141 m; 0.045 x 3,600 = 162 m. In the worst case both point in the same direction: 303 m.
In the animation of the main part the robot drives there and back in lanes. A part of the compass error then cancels, so it ends with 145 metres after 53 minutes.
DOPPLER LOG: a sonar that measures the speed over the ground from the change of the tone (Doppler effect), if the ground is near enough. 2% of 5.4 km = 108 m.
A review (Paull and others, 2014) gives for underwater robots with inertial sensors: 0.1% of the way for the best systems, 2 to 5% for typical ones. It also says why the error has no limit without a look from outside.
Constant errors grow in proportion to time. Random errors grow more slowly, with the square root (A1.G6).`,
  );
  H.lines(s, J.uw.min, [['compass 1.5° wrong', J.uw.head, 'a'], ['current 4.5 cm/s', J.uw.cur, 't'], ['with a speed sonar, 2%', J.uw.log, 's']], 5.7, 1.75, 7.03, 3.75, { title: 'Error of the position (m)', xt: 'Time (minutes)', xu: 10, xf: '0', x0: 0, x1: 60, lo: 0, hi: 200, unit: 50, fmt: '0', alt: 'Line chart: after 60 minutes the compass error gives 141 metres, the current 162 metres, with a speed sonar 108 metres' });
  H.formula(s, 'E5_eq_dead', '**e**: error of the position\n**v**: speed, **t**: time', 5.7, 5.65, 7.03, 0.95, { fs: 21, split: 4.1, size: 16 });

  s = D.deep(
    'E5.G8',
    'Title only',
    'Four ways to correct the position',
    null,
    `CORRECTIONS
COME UP: with the errors of the last slide the position gets worse by at most 0.084 metres per second. For an error of at most 30 metres: 30 / 0.084 = 357 seconds, about every 6 minutes. In the animation four times in 53 minutes were enough for 31 metres, because the errors of the lanes partly cancel.
SOUND BEACONS: devices with a known place on the sea floor or on buoys. The robot asks, the beacon answers, and the time gives the distance. Three distances give a position, as with the radio beacons of C3.
SHIP ABOVE: it measures the direction and the distance of the robot with sound, and tells it.
SEA FLOOR AS A MAP: the robot recognises places that it has seen before: SLAM (C4.2). It needs a floor with features.
Which one is right depends on depth, ice, money and time. Real missions mix several.`,
  );
  D.table(
    s,
    [
      ['Way', 'How it works', 'Good', 'Limit'],
      ['**Come up**', 'ask the satellites', 'exact, no extra devices', 'not under ice, takes long from deep water'],
      ['**Sound beacons**', 'three distances from known places', 'no need to come up', 'somebody must place them first'],
      ['**A ship above**', 'measures the robot with sound', 'one device for many robots', 'a ship is expensive'],
      ['**The sea floor**', 'recognise places that were seen before', 'nothing to place', 'not over flat sand'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.8, 2.9, 3.23], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, '**Example:** the error may be 30 metres. Compass and current add at most 0.084 metres per second. So the robot must look outside after 30 ÷ 0.084 = 357 seconds, about every **six minutes**.', 5.25, 1.15, 18);
  src(s, `Ways after ${D.cite('paull2014')}, in our own words. Example: own calculation.`, 0.6, 6.55);

  s = D.deep(
    'E5.G8',
    'Title only',
    'Sound as a ruler, and as a very slow telephone',
    null,
    `SOUND
DISTANCE: the robot sends a tone, the beacon answers at once. 1.20 seconds for both ways: r = 1/2 x 1,500 x 1.20 = 900 metres.
THE SPEED OF SOUND changes with temperature, salt and depth. With 1,480 instead of 1,500 m/s the same time means 888 metres: 12 metres of difference. So robots measure the speed of sound too.
SOUND DOES NOT TRAVEL STRAIGHT when its speed changes with the depth: it bends. There are places that it does not reach.
DATA: 5,000 bits per second is an example value. 200 kilobytes = 1.6 million bits, 320 seconds, 5.3 minutes. A radio link in the air sends the same picture in a moment.
So an underwater robot sends words, not pictures: "found something", place, battery. This is the same design as in C6: decide on board, report in short messages.
B1.G items have more about sound and pressure under water.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.05);
  D.eq(s, 'E5_eq_sound', 0.8, 1.35, { fs: 24, w: 11.7, h: 1.05 });
  H.big(s, 0.6, 2.65, 5.95, '900 or 888 metres?', 'the same 1.20 seconds, with 1,500 or with 1,480 metres per second. The speed of sound changes with temperature, salt and depth', X.T, 1.75);
  H.big(s, 6.78, 2.65, 5.95, '5.3 minutes for one picture', '200 kilobytes at 5,000 bits per second, an example value for a sound link', X.A, 1.75);
  D.txt(s, '**r**: distance to the beacon. **c** with the small s: speed of sound in water. **t**: time until the answer arrives. The factor ½ is there because the sound travels both ways.', { x: 0.6, y: 4.65, w: 12.13, h: 0.75, fontSize: 17.5 });
  key(s, 'An underwater robot sends **words, not pictures**. So it has to understand its pictures on board.', 5.6, 0.95, 20);

  // ───────────────────────────── E5.G9
  s = D.deep(
    'E5.G9',
    'Title only',
    'The assumptions behind the four ways',
    null,
    `ASSUMPTIONS
400 boxes per day, 250 days, five years, w = 25 euros per hour. h: hours of work per day. Walking 1 m/s, so 60 seconds for 30 metres and back. 6 seconds to pick up and put down one box.
TROLLEY: 40 rounds x 60 s + 400 x 6 s = 4,800 s = 80 minutes. 1.333 h x 250 x 5 x 25 = 41,667, plus 400 = 42,067 euros.
CONVEYOR: 400 x 6 s = 40 minutes, 25,000 + 5 x 1,500 + 20,833 = 53,333.
SHELF: 30 minutes per day to fill and bring the shelf, 4,000 + 15,625 = 19,625.
MOBILE ARM: 15 minutes per day to look after it, 120,000 + 5 x 12,000 + 7,813 = 187,813.
BY HAND: 400 x 66 s = 7.33 hours, 229,167.
WHAT IS LEFT OUT: interest, floor space, accidents, sick days, electricity. Heavier boxes would change the times and the health of the person.
All prices are invented. Put in your own numbers.`,
  );
  get(s, 'Here you get the complete calculation, so that you can put in your own numbers.');
  D.card(s, 0.6, 1.8, 12.13, 0.95);
  D.eq(s, 'E5_eq_five', 0.8, 1.8, { fs: 24, w: 11.7, h: 0.95 });
  D.table(
    s,
    [
      ['Way', 'Work per day (h)', 'Price and service', 'Five years'],
      ['Shelf beside the table', '30 min: fill it', '4,000 €', '19,625 €'],
      ['Person with a trolley', '40 rounds × 60 s + 400 × 6 s = 80 min', '400 €', '42,067 €'],
      ['Conveyor belt', '400 × 6 s = 40 min', '25,000 € + 1,500 € a year', '53,333 €'],
      ['Mobile arm', '15 min: look after it', '120,000 € + 12,000 € a year', '187,813 €'],
    ],
    { x: 0.6, y: 2.95, w: 12.13, colW: [2.9, 4.4, 3.1, 1.73], fs: 17, rowH: [0.46, 0.56, 0.56, 0.56, 0.56] },
  );
  D.txt(s, '**h**: hours of work per day. [[a|w]]: cost of one hour, 25 €. 250 days per year. Walking 1 metre per second, 6 seconds to pick up and put down one box.', { x: 0.6, y: 5.85, w: 12.13, h: 0.7, fontSize: 17 });

  s = D.deep(
    'E5.G9',
    'Title only',
    'What would have to change so that the robot wins?',
    null,
    `CHANGE THE CASE
AGAINST CARRYING BY HAND the robot wins from about 328 boxes per day.
AGAINST THE TROLLEY: with 400 boxes one hour of work would have to cost about 133 euros.
MORE BOXES do not help here: 1,600 boxes per day need two mobile arms, because one needs about 75 seconds for each box and can work about 20 hours. Five years: trolley 167,067 euros, two robots 367,813.
SO MONEY ALONE does not speak for the robot in this example. Other reasons can: boxes of 25 kilograms, a cold store, dust, night shifts for which nobody applies, a way that changes every day so that a belt does not fit.
Then say it openly: we choose the robot for the health of people, and it costs so much more.
All numbers follow from the invented prices of this example. With other prices the answer changes; the way of calculating stays.`,
  );
  H.big(s, 0.6, 1.35, 5.95, 'from 328 boxes a day', 'the mobile arm is cheaper than carrying every box by hand', X.OK, 1.45);
  H.big(s, 6.78, 1.35, 5.95, 'from 133 € an hour', 'the mobile arm is cheaper than the trolley, with 400 boxes a day', X.A, 1.45);
  D.table(
    s,
    [
      ['1,600 boxes a day', 'Needed', 'Five years'],
      ['Trolley', '320 minutes of work per day', '167,000 €'],
      ['Mobile arms', 'two robots', '368,000 €'],
    ],
    { x: 0.6, y: 3.1, w: 12.13, colW: [4.2, 4.9, 3.03], fs: 18.5, rowH: [0.5, 0.56, 0.56] },
  );
  D.txt(
    s,
    ['**More boxes alone do not help the robot here.** Other reasons can speak for it: heavy boxes, cold or dust, work at night, a way that changes every day.'],
    { x: 0.6, y: 4.95, w: 12.13, h: 0.7, fontSize: 18.5 },
  );
  key(s, 'If the reason is the **health of people**, say it, and say what it costs. That is a good reason too.', 5.75, 0.8, 18.5);
  src(s, 'Invented example, own calculation. One arm: 75 seconds for each box, 20 hours a day.', 0.6, 6.68);
};
