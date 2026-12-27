// E5.1 in the field: weeding
module.exports = async (H, U, J) => {
  const { D, X, A, G, md, W, src, opener } = H;
  const { AMB, key, cards } = U;
  let s;
  D.section('E5.1 In the field', 'E5.1');

  s = opener(
    'E5.1',
    'In the field',
    ['A factory is built for its robots. A field is not. Here a robot meets mud, sun and thousands of things that grow.'],
    'About 40 minutes',
    `TRANSITION (1 min)
In the animation the robot stands still and the field moves below it. In front, the camera looks down. A plant that is recognised as a weed becomes orange. At the bar behind, a short jet hits it.
Ask: "Where is the difficult part? Driving, seeing or hitting?" Collect votes. The next slides answer it: driving along straight rows is the easy part here.`,
  );
  await D.fit(s, G + 'E5_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a weeding robot over a bed, weeds become orange under the camera and are hit behind it');

  s = D.slide(
    'Title only',
    'A factory stays the same, a field changes every day',
    null,
    `FIELD AND FACTORY (3 min)
Ask first: "What is easier in a factory?" Write the answers on the board, then show the table.
LIGHT: hard shadows at noon, orange light in the evening. Many weeding machines carry a cover and their own lamps.
FLOOR: a wheel slips in mud, so the distance measured with the wheels is wrong (B1.2). Field robots use satellite positions with a correction signal, and they look at the rows with a camera.
TIME: weeds must go within some days. A robot that is in the repair shop in this week is useless for the whole season.
VALUE: a square metre brings little money, so the machine must be cheap for each square metre.
The table is general knowledge about farming, no measurement.`,
  );
  D.table(
    s,
    [
      ['', 'In a factory', 'In a field', 'What field robots do about it'],
      ['**Light**', 'lamps, always the same', 'noon, evening, clouds', 'bring a cover and own lamps'],
      ['**Objects**', 'equal parts', 'every plant is different, and grows', 'learn from many pictures'],
      ['**Floor**', 'flat concrete', 'mud, stones, slopes', 'satellites for the map, a camera for the row'],
      ['**Time**', 'every day of the year', 'a few days in spring', 'work long days, be easy to repair'],
      ['**Value**', 'one part: up to hundreds of euros', 'one square metre: very little', 'stay cheap: few moving parts'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.35, 3.25, 3.55, 3.98], fs: 17, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  key(s, 'Seeing and timing are the hard parts here. Driving along a straight row is the easy one.', 5.8, 0.8);

  s = D.slide(
    'Title only',
    'Our example: one robot, four steps',
    null,
    `THE EXAMPLE (2 min)
This robot exists only in our simulator. We will use it for the whole topic and in the exercise, so give the class a minute to look at it.
A BED is a strip of soil with plants. Ours is 10 metres long and 1.2 metres wide. It has 99 lettuces in three rows, one every 30 centimetres, and 60 weeds.
LIQUID: a herbicide is a liquid that kills plants. It kills lettuce too, so it must land on the weed only.
The mass of the robot in the exercise is 60 kilograms.
Real machines work with the same four steps. Their networks are larger, because real leaves differ much more than ours.`,
  );
  await D.fit(s, A + 'E5_slide47_simulation_robot.png', 0.6, 1.35, 6.0, 4.5, 'Drawn weeding robot with a solar roof, a camera in front and a bar with nozzles behind');
  U.steps(
    s,
    [
      ['1', 'Look', 'The camera in front takes a picture every 0.4 seconds.', X.S],
      ['2', 'Decide', 'A small network gives each plant a number: how much does it look like a weed?', X.T],
      ['3', 'Wait', 'The plant needs 1.8 seconds to reach the bar behind.', AMB],
      ['4', 'Spray', 'One of twelve nozzles opens for a moment.', X.A],
    ],
    6.9,
    1.35,
    5.83,
    1.05,
    0.1,
    2.35,
    { f1: 20, f2: 16 },
  );
  key(s, 'The bed: 10 metres long, **99 lettuces** in three rows, **60 weeds** between them. The robot drives half a metre per second.', 6.1, 0.62, 16.5);

  s = D.slide(
    'Text top',
    'What the robot sees: a number for every plant',
    ['A small **network** (a rule that was learned from examples) gives every green spot a **score** from 0 to 1. Near 0: it looks like a lettuce. Near 1: it looks like a weed. In between the network is in doubt.'],
    `THE CAMERA PICTURE (3 min)
The robot drives to the right. The teal frame is the picture of the camera. The black bar on the left carries the nozzles, 90 centimetres behind the camera. Blue: here it has sprayed.
THE PROGRAM, in plain Python: (1) Which pixels are green? (2) Which green pixels are connected? That is one plant. (3) Measure two things: the diameter of the spot and its colour, red divided by green. (4) The network turns both into a score.
The network has only three numbers. It is the smallest network that exists: one neuron (D0 explains neurons). It learned from 3,669 looks at 939 plants in six simulated beds.
93%: tested on 30 new beds of the same kind, one look at a time. These beds were calculated with a simple copy of the camera, without Webots.
Each plant is seen about four times on average, and the scores are averaged.
Ask: "Find a plant with a score between 0.3 and 0.9." These are mostly small lettuces and large weeds.`,
  );
  await D.fit(s, G + 'E5_topic1_see.gif', 0.6, 2.35, 8.35, 4.35, 'Animation: view from above, boxes around the plants with their scores, weeds are sprayed behind the camera');
  H.big(s, 9.2, 2.35, 3.53, '93%', 'of the single looks are right, in 30 new simulated beds', X.T, 1.33);
  H.big(s, 9.2, 3.85, 3.53, '2 clues', 'the size of the plant and its colour. It knows nothing else', X.S, 1.33);
  H.big(s, 9.2, 5.35, 3.53, 'about 4 looks', 'at each plant. The robot takes the average score', X.INK, 1.33);

  s = D.slide(
    'Text left',
    'The weed arrives 1.8 seconds later',
    [
      'The camera sits 0.9 metres in front of the nozzles. At 0.5 metres per second a weed needs **0.9 ÷ 0.5 = 1.8 seconds** to get there. The robot must remember the place of every plant.',
      'Then it gives the order: open. But a **valve** (a tap that a computer can open) needs **0.15 seconds** until the first drop comes out.',
      'In this time the robot drives on: 0.5 × 0.15 = 0.075 metres. The liquid lands **7.5 centimetres past the weed**.',
      'The repair costs nothing: give the order 0.15 seconds earlier.',
    ],
    `DELAY (3 min)
Watch the upper picture first. The order comes when the weed is under the nozzle, and the water is late.
Then the lower picture: the same valve, the same speed, an earlier order.
The error grows with the speed: 7.5 cm at 0.5 m/s, 15 cm at 1 m/s, 30 cm at 2 m/s.
In the exercise this one number, LEAD, changes the result from 49 missed weeds to 14. The students should find it themselves by looking at the blue spots. Do not tell them yet that the program is delivered with LEAD = 0.
You have met the same thing in A1.3 (driving blind) and in A3 (filters are late). A delay that is always the same can be repaired with one number.`,
  );
  await H.fig(s, G + 'E5_topic1_lead.gif', 'Animation from the side: with a late order the liquid lands behind the weed, with an order 0.15 seconds earlier it hits the weed', {
    key: 'A delay that is **always the same** can be repaired: start earlier.',
  });
  D.deeper(s, 'E5.G3', 'from a pixel to a nozzle');

  s = D.slide(
    'Title only',
    'How sure is sure enough?',
    null,
    `THE THRESHOLD, FIRST AS AN IDEA (2 min)
The network only gives numbers. A person has to say from which number on the robot sprays. This number is the threshold. You know it from D1.6.
Ask the class to decide for the five plants, first with the threshold at 0.5, then at 0.9. Which decisions change? The third and the fourth plant.
A SMALL DEMONSTRATION: all students stand up. "Sit down if you think that I will throw this eraser." Then change the price of a mistake: "Now it is a raw egg." The guess is the same, the behaviour changes.
The five scores are invented for this slide.`,
  );
  D.txt(s, 'The network gives scores. **You** decide from which score on the robot sprays. This number is called the **threshold**.', { x: 0.6, y: 1.3, w: 12.1, h: 0.4, fontSize: 19 });
  {
    const x0 = 1.2,
      w = 10.9,
      y = 3.75;
    D.card(s, 0.6, 1.95, 12.13, 2.95);
    D.line(s, x0, y, x0 + w, y, { w: 4, color: X.G });
    D.txt(s, ['**0**', 'like a lettuce'], { x: x0 - 0.45, y: y + 0.35, w: 1.8, h: 0.65, fontSize: 16, color: X.S });
    D.txt(s, ['**1**', 'like a weed'], { x: x0 + w - 1.35, y: y + 0.35, w: 1.8, h: 0.65, fontSize: 16, align: 'right', color: X.A });
    [0.04, 0.31, 0.62, 0.84, 0.97].forEach((v) => {
      D.dot(s, x0 + v * w - 0.24, y - 0.24, 0.48, X.OK, '', { name: 'Plant ' + v });
      D.txt(s, v.toFixed(2), { x: x0 + v * w - 0.5, y: y - 0.72, w: 1, h: 0.36, fontSize: 17, bold: true, align: 'center' });
    });
    [
      [0.5, 'threshold 0.5'],
      [0.9, 'threshold 0.9'],
    ].forEach(([v, t]) => {
      D.line(s, x0 + v * w, 2.5, x0 + v * w, y + 0.55, { w: 3, color: X.T, dash: 'dash' });
      D.txt(s, t, { x: x0 + v * w - 1.2, y: 2.08, w: 2.4, h: 0.36, fontSize: 17, bold: true, align: 'center', color: X.T });
    });
  }
  D.card(s, 0.6, 5.1, 5.95, 1.45);
  D.txt(s, ['**Low threshold**', 'Almost every weed is hit, and some lettuces too.'], { x: 0.85, y: 5.1, w: 5.5, h: 1.45, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });
  D.card(s, 6.78, 5.1, 5.95, 1.45);
  D.txt(s, ['**High threshold**', 'The lettuces are safe, and more weeds stay.'], { x: 7.03, y: 5.1, w: 5.5, h: 1.45, fontSize: 18, valign: 'middle', paraSpaceAfter: 4 });

  s = D.slide(
    'Text left',
    'Move the threshold and count the mistakes',
    [
      'Every dot is one plant of a bed. The robot sprays everything to the **right** of the violet line. A black ring marks a mistake.',
      'Now give both mistakes a price. These prices are our example: a weed that stays costs **10 cents** of harvest, a dead lettuce costs **60 cents**.',
      'At 0.50 there are 7 mistakes of each kind: 7 × 60 + 7 × 10 = **490 cents**.',
      'At 0.87 one lettuce dies and 13 weeds stay: 60 + 130 = **190 cents**.',
    ],
    `COUNT AND PAY (3 min)
Let the animation run once without words. Then ask: "What do the black rings mean?"
NUMBERS of this bed (99 lettuces, 56 weeds that were seen as single plants): threshold 0.10: 20 lettuces and 1 weed wrong, 1,210 cents. 0.50: 7 and 7, 490 cents. 0.87: 1 and 13, 190 cents. The lowest cost in this bed is 150 cents near 0.89.
Ask: "At 0.50 there are 14 mistakes, at 0.87 there are 14 too. Why is one of them so much cheaper?" Because the two mistakes do not cost the same.
For students of machine learning: the number of right answers and the money are two different things.
These scores were calculated with a simple copy of the camera. In Webots the numbers differ a little, because the light is calculated differently (exercise).`,
  );
  await H.fig(s, G + 'E5_topic1_cut.gif', 'Animation: a threshold moves over the scores of all plants of a bed, mistakes are ringed and their cost is drawn below', {
    key: 'Same camera, same network: **490 or 190 cents.**',
  });

  s = D.slide(
    'Text left',
    'The prices decide where the threshold belongs',
    [
      'If a dead plant is expensive, spray only when you are almost sure. If it is cheap, spray already in doubt.',
      'The formula below gives the best place. **K** is the price of a killed plant, **M** the price of a missed weed.',
      '**Lettuce:** 60 ÷ (60 + 10) = **0.86**. The exercise uses 0.87, which is the same region.',
      '**A cheap crop**, 2 cents for a plant: 2 ÷ (2 + 10) = **0.17**.',
      'The network has not changed. Only the prices have.',
    ],
    `THE FORMULA (3 min)
p min is the lowest score at which spraying pays. K: price of a killed crop plant. M: price of a missed weed.
Read it in words: the price of the wrong shot, divided by both prices together.
THE CHART: average cost of the mistakes in 30 new simulated beds, for every threshold. Lettuce: lowest at 0.80 with 260 cents, and flat from 0.78 to 0.86. The formula says 0.86. This is close enough: at 0.86 the cost is within 10 cents of the best.
Cheap crop: lowest at 0.20 with 75 cents; the formula says 0.17.
WHY NOT EXACTLY THE SAME? The formula needs scores that are true percentages: of all plants with the score 0.80, 80% must be weeds. Ours are nearly so. E5.G1 shows it.
DISCUSS: who writes down the prices in a hospital, a missed illness against a needless operation? If nobody decides, the program still uses a number, often 0.5.`,
  );
  H.lines(
    s,
    J.cuts,
    [
      ['Lettuce: a dead plant costs 60 cents', J.new60, 's'],
      ['Cheap crop: a dead plant costs 2 cents', J.new2, 'p'],
    ],
    5.7,
    1.35,
    7.03,
    3.85,
    { title: 'Average cost of the mistakes in one bed (cents)', xt: 'Threshold', xu: 0.2, xf: '0.0', x0: 0, x1: 1, lo: 0, hi: 1000, unit: 250, fmt: '#,##0', alt: 'Line chart: for lettuce the cost is lowest near 0.8, for a cheap crop near 0.2' },
  );
  H.formula(s, 'E5_eq_cut', '**p** min: the threshold\n[[s|K]]: price of a killed plant\n[[a|M]]: price of a missed weed', 5.7, 5.32, 7.03, 1.12, { split: 3.2, fs: 24, size: 14.5 });
  src(s, 'Own calculation, 30 simulated beds. Prices: example.', 5.7, 6.55, 7.03);
  D.deeper(s, 'E5.G1', 'derived and tested');

  s = D.slide(
    'Title only',
    'Another farmer plants two weeks later. What will happen?',
    null,
    `PREDICT FIRST (2 min)
Same robot, same network, same threshold 0.87. The field on the right was planted two weeks later.
Give one minute in pairs: "What will the robot do in the right bed? Why?" Hint, if they need one: which two clues does the network use?
Do not give the answer yet. The next slide shows what happened in the simulator.`,
  );
  await D.fit(s, A + 'E5_topic1_mature.png', 0.6, 1.35, 5.95, 3.32, 'Bed from above: large lettuces and small weeds between them');
  await D.fit(s, A + 'E5_topic1_young_before.png', 6.78, 1.35, 5.95, 3.32, 'Bed from above: small lettuces, some weeds are as large as the lettuces');
  D.txt(s, '**A bed like the training beds.** The robot killed 3 of 99 lettuces.', { x: 0.6, y: 4.78, w: 5.95, h: 0.4, fontSize: 17 });
  D.txt(s, '**Two weeks younger.** How many of 99 will it kill?', { x: 6.78, y: 4.78, w: 5.95, h: 0.4, fontSize: 17 });
  key(s, '**Your guess, before you turn the page:** the network looks at the size and the colour of a plant. What does it say about a small lettuce?', 5.45, 1.05, 19);

  s = D.slide(
    'Text left',
    'The robot kills 55 of 99 lettuces',
    [
      'The training lettuces were large, about 20 centimetres. The network learned from them: **small means weed**.',
      'In the young bed the lettuces are small. The network takes them for weeds, with high scores.',
      'The program has no bug. The world has changed, and the network has never seen this world. The name for it is **distribution shift**: the robot meets something that was not in its training examples.',
    ],
    `DISTRIBUTION SHIFT (3 min)
MEASURED in Webots, threshold 0.87, valve 0.15 s earlier:
Bed like the training: 3 of 99 lettuces killed, 19 of 60 weeds missed, 398 cents.
Young bed: 55 of 99 killed, 54 of them because the network gave a high score and one because it stood beside a weed. 24 of 60 weeds missed. 3,572 cents. Doing nothing would cost 600 cents.
A high score means: "this looks like the weeds in my examples." It cannot say whether the examples fit today's field.
You have met it in C2.5 (a detector in another room) and in D2.9.
Ask: "How could the robot notice this by itself?" Collect ideas. An answer comes two slides later.`,
  );
  await H.fig(s, A + 'E5_topic1_young.png', 'Bed with young lettuces after the robot has passed: many lettuces are red because they were hit, brown weeds are dead', {
    cap: 'Red: lettuces that were hit. Brown: weeds that were hit. Measured in the simulator.',
    key: '**3,572 cents** of damage. Doing nothing would cost 600.',
  });

  s = D.slide(
    'Text left',
    'The farmer knows where the lettuces stand',
    [
      'The lettuces were planted by a machine: three rows, one plant every 30 centimetres. This **planting plan** is known.',
      'A green spot at a planting place is probably a lettuce. A green spot between two places is probably a weed.',
      'The robot mixes both clues: the score of the network and the place of the plant.',
      'In the young bed it now kills **4 lettuces instead of 55**, and it misses 4 weeds instead of 24.',
    ],
    `KNOWLEDGE INSTEAD OF DATA (3 min)
MEASURED in Webots: young bed with the planting plan (ROWS = True): 4 killed, 4 missed, 309 cents. Bed like the training: 1 killed, 7 missed, 159 cents.
How it works: Bayes' rule from C3.2. A plant that stands exactly on a planting place needs a very high score before the robot sprays it. A plant between the places needs only a low one. E5.G2 has the calculation.
Compare with moving the threshold: a threshold exchanges one mistake for the other. New information makes both smaller.
Ask: "Which other things does a farmer know that the camera does not see?" The date of planting, the kind of lettuce, the weather of last week, where the weeds stood last year.`,
  );
  await H.fig(s, A + 'E5_topic1_young_plan.png', 'The same young bed after a run with the planting plan: the lettuces are green, most weeds are brown', {
    cap: 'The same young bed, now with the planting plan. Measured in the simulator.',
    key: 'Use what is already known **before** you collect more pictures.',
  });
  D.deeper(s, 'E5.G2', 'mixing two clues');

  s = D.slide(
    'Text left',
    'A cheap alarm: count the shots',
    [
      'Could the robot notice by itself that something is wrong? Its scores do not help: they were high.',
      'But it can **count**. In 30 beds like the training beds it fires 39 to 56 shots. In 30 young beds it fires 82 to 113.',
      'So one line of the program is enough: more than 70 shots in one bed means **stop and ask the farmer**.',
      'Such an alarm does not know what is wrong. It only knows that today is different from the test days.',
    ],
    `AN ALARM (2 min)
Each dot is one simulated bed, threshold 0.87. The two groups do not overlap here, so a line at 70 separates them well. In a real field the numbers of weeds differ more, and the alarm will sometimes come for no reason. Then somebody must decide how many false alarms are acceptable: again a threshold with two prices.
In the real exercise the numbers are 43 shots in the normal bed and 89 in the young one.
With the planting plan the young beds need 53 to 71 shots.
Other cheap checks: the average size of the plants, the share of scores in the middle, the brightness of the picture.
More about watching a robot at work: D4.6 and E3.`,
  );
  await H.fig(s, A + 'E5_topic1_shots.png', 'Dot chart: 30 beds like the training beds need 39 to 56 shots, 30 beds with young lettuce need 82 to 113 shots, a line at 70 separates them', {
    cap: 'Each dot is one simulated bed.',
    key: 'Watch how often your robot acts. A sudden change is a reason to stop.',
  });

  s = D.slide(
    'Title only',
    'Four ways to remove a weed',
    null,
    `TOOLS (2 min)
SPRAY EVERYWHERE needs a crop that survives the liquid. It is still common on large fields.
SPRAY ONLY THE WEED: a camera and single nozzles, as in our example. John Deere says that its customers used such machines on more than 5 million acres (about 2 million hectares) in 2025, with nearly 50% less of the herbicides concerned. This is a statement of the company, and the report does not say how it was measured.
CUT IT: easy between the rows, difficult between two plants of one row.
BURN IT: a laser or hot oil hits the growing point of a small weed.
The words "fast", "slow" and "exact" are a rough comparison from general knowledge.
Ask: "Which way forgives the most mistakes of the camera?" Spraying everywhere: it does not look at all. The more exact the tool, the better the eye must be.`,
  );
  await cards(
    s,
    [
      ['Spray everywhere', 'Fast, and no camera is needed. The whole field gets the liquid, and the crop must survive it.', md.MdGrain, X.G],
      ['Spray only the weed', 'A camera switches single nozzles. How much you save depends on the number of weeds.', md.MdCenterFocusStrong, X.S],
      ['Cut it', 'A small blade below the surface. No liquid, but it must be quick between two plants.', md.MdContentCut, X.OK],
      ['Burn it', 'A laser or a drop of hot oil. Very exact, but slow, and it needs much energy.', md.MdWhatshot, X.A],
    ],
    0.6,
    1.35,
    5.95,
    1.68,
    0.23,
    0.18,
    2,
    { f1: 19, f2: 17 },
  );
  H.big(s, 0.6, 5.1, 5.95, '39 instead of 1,200 millilitres', 'our simulated robot, compared with spraying the whole bed', X.S, 1.35);
  H.big(s, 6.78, 5.1, 5.95, 'nearly 50% less herbicide', 'statement of a manufacturer about its machines in 2025', X.G, 1.35);
  src(s, `Right: John Deere, reported in ${D.cite('hpj2025')}. The method is not described.`, 0.6, 6.58);

  s = D.slide(
    'Text left',
    'One giant, or many small ones?',
    [
      'A sprayer that is 36 metres wide covers **72 hectares per hour**. A small robot covers about a quarter of a hectare. You would need **267** of them to be as fast.',
      'But how fast must you be? Say you have 100 hectares and ten days.',
      'The small robot works 20 hours a day. In ten days it covers 0.27 × 20 × 10 = **54 hectares**.',
      '**Two** small robots are enough for this farm.',
    ],
    `HECTARES PER HOUR (3 min)
One hectare is 10,000 square metres: a square of 100 by 100 metres.
CALCULATE TOGETHER: area per hour = width x speed. Large: 36 m x 5.56 m/s x 3,600 s = 720,000 m2 = 72 ha. Small: 1.5 m x 0.5 m/s x 3,600 s = 2,700 m2 = 0.27 ha. 72 / 0.27 = 267. 100 / 54 = 1.85, so two robots.
Turning, filling and charging are left out.
The machine data are round example numbers, no real products.
A FULL COMPARISON has more lines: the price, a driver for the large machine, somebody who watches the small ones, and what happens when one breaks: all of the work stops, or half of it.
Ask: "What does the second robot add in software?" Who does which row, a way to call for help, updates for both: E1 and D4.`,
  );
  D.table(
    s,
    [
      ['', 'Large sprayer', 'Small robot'],
      ['Width', '36 m', '1.5 m'],
      ['Speed', '20 km/h', '1.8 km/h'],
      ['**Area per hour**', '**72 ha**', '**0.27 ha**'],
      ['Hours per day', 'as long as somebody drives', 'about 20'],
      ['If one breaks', 'all work stops', 'half of the work stops'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.1, 2.6, 2.33], fs: 17, rowH: [0.48, 0.58, 0.58, 0.62, 0.58, 0.58] },
  );
  D.card(s, 5.7, 5.1, 7.03, 1.35);
  D.txt(s, 'Ask first **“How much time do I have?”** and then “How fast is the machine?”', { x: 5.95, y: 5.1, w: 6.55, h: 1.35, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Which robots already work on farms?',
    null,
    `ON FARMS (5 min, with the task)
MILKING: the cow comes when she wants. An arm finds the teats and attaches the cups. The first such machines were sold in the Netherlands at the beginning of the 1990s. A review from 2021 names about 50,000 units in the world by 2020, an estimate of the makers.
STEERING: the driver sits in the cabin, the satellites steer the tractor, exact to some centimetres. Few people call it a robot, but it senses, decides and acts.
HARVEST: soft fruit behind leaves is one of the hard tasks of robotics (D1).
The column "State" is a judgement for this course, not a statistic.
THE TASK (3 min in pairs, then two answers): use a crop from your own region. A good candidate is a job that is dull, heavy or dangerous, and where a mistake is cheap.`,
  );
  D.table(
    s,
    [
      ['Job', 'What the robot does', 'State', 'What is difficult?'],
      ['**Milking**', 'finds the teats, attaches the cups', { t: 'everyday', color: X.W, fill: X.OK, align: 'center' }, 'every cow is different'],
      ['**Steering a tractor**', 'follows a line with satellites', { t: 'everyday', color: X.W, fill: X.OK, align: 'center' }, 'trees and slopes hide the satellites'],
      ['**Weeding**', 'finds weeds, sprays or cuts', { t: 'growing', fill: X.P, align: 'center' }, 'new plants, new light, few days'],
      ['**Flying over fields**', 'pictures, maps, spraying', { t: 'growing', fill: X.P, align: 'center' }, 'battery, wind, permission to fly'],
      ['**Harvesting fruit**', 'finds, grasps, cuts', { t: 'still hard', color: X.W, fill: X.A, align: 'center' }, 'hidden behind leaves, soft'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.55, 4.1, 1.5, 3.98], fs: 17, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 0.6, 5.1, 12.13, 1.4);
  D.dot(s, 0.85, 5.45, 0.7, X.T, '');
  await D.icon(s, md.MdGroups, 1.0, 5.6, 0.4, W, 'Task for two');
  D.txt(s, '**Your turn:** choose one crop and one job from your region. What does a mistake cost? How many days do you have? What does the person say who does the job today?', { x: 1.8, y: 5.1, w: 10.7, h: 1.4, fontSize: 18, valign: 'middle' });
  src(s, `Milking since the 1990s: ${D.cite('cogato2021')}. State: judgement for this course, December 2026.`, 0.6, 6.6);
};
