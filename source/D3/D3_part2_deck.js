// Lecture D3, part 2: What they cannot do yet
// Main part for newcomers, "Go deeper" (D3.G11 to D3.G22) at the end.
// Numbers: D3/D3_part2_numbers.py (calculations), D3_part2_lemon_network.py, D3_part2_toy_vla_seeds.py, D3_part2_pushing_repeated.py (own
// trainings), D3_part2_webots_measurements.py (exercise). Pictures: D3_part2_figures_2d.py, D3_part2_pictures_3d.py.
const fs = require('fs'),
  path = require('path');
const NAME = 'What they cannot do yet';
const H = require('../lib/head.js')('D3', NAME, 2, 'D3_part2_title_picture.jpg');
const { D, pres, X, A, G, S, src, cap, opener, big, box, rows, roadmap, takeaway, fig, formula, cites, HX } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f + '.json'), 'utf8'));
const LN = rd('D3_part2_lemon_network'), // success against the distance from the usual place, 8 networks of each kind
  TS = rd('D3_part2_toy_vla_seeds'), // places and training error, 12 trainings
  T1 = rd('D3_part1_toy_vla_seeds'), // part 1: old and new robots, 12 trainings
  PU = rd('D3_part2_pushing_repeated'), // world model of pushing, 6 trainings x 100 goals
  CA = rd('D3_part2_calculations'),
  WB = rd('D3_part2_webots_measurements'); // the exercise
const r0 = (v) => Math.round(v + 1e-9);
const wb = (run, test) => WB[run].successes[test].map((k) => r0((100 * k) / WB[run].trials)); // percent of A, B, C
const M20 = 'matrix 20, scenes 1000',
  M100 = 'matrix 100, scenes 1000';
const pl = (k) => r0(TS['place_' + k].mean),
  su = (k) => r0(PU.success[k].mean),
  suR = (k) => `${r0(PU.success[k].lo)} to ${r0(PU.success[k].hi)}%`,
  du = (k) => r0(CA.dual[k].mean);
const last = (a) => a[a.length - 1];
const DEEPIDS = ['wu2023', 'hafner2025', 'chua2018', 'nvidia2026cosmos', 'snyder2025', 'li2024simpler', 'kadian2020'];

const bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x,
      y,
      w,
      h,
      barDir: o.dir || 'col',
      chartColors: o.cols || series.map((q) => HX[q[2]]),
      barGapWidthPct: o.gap ?? 45,
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      catAxisLabelColor: X.INK,
      catAxisOrientation: o.dir === 'bar' ? 'maxMin' : 'minMax',
      valAxisHidden: true,
      valGridLine: { style: 'none' },
      valAxisMinVal: o.lo ?? 0,
      valAxisMaxVal: o.hi,
      ...(o.log ? { valAxisLogScaleBase: 10 } : {}),
      showValue: true,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.f || '0',
      dataLabelFontSize: o.df || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      showLegend: o.leg ?? series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 14,
      catAxisTitleColor: X.G,
      showTitle: !!o.title,
      title: o.title,
      titleFontSize: 15,
      titleColor: X.INK,
      altText: o.alt,
      objectName: o.title || o.alt,
    },
  );
const pic = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    y = 1.35 + (7.03 * (m.pageHeight || m.height)) / m.width + 0.07 + (o.cap ? 0.4 : 0);
  if (!o.key || 6.45 - y < 1.3) return fig(s, file, alt, o);
  await fig(s, file, alt, { cap: o.cap });
  keyCard(s, o.key, 5.7, y, 7.03, 1.05);
  src(s, o.src, 5.7, y + 1.15, 7.03);
};
const LR = (q = '') => `Documentation of LeRobot${q} (${D.cite('lerobot_smolvla')}, December 2026)`;
const keyCard = (s, t, x, y, w, h, fs = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs, valign: 'middle' });
};
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    [
      'Introduction to Robotics, lecture D3, part 2',
      'Why it fails in my kitchen, and how to find out before you trust it',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (2 min)
The picture: a small arm above a table. The dashed circle is the place where the lemon always lay in the examples. There, eight small networks that we trained found it in ${r0(LN.one.mean[0])}% of the test pictures (as in the training, it lay about 1 cm more or less beside the middle of the circle). Then we put the lemon 14 cm to the side: 0%. The light and the other things on the table were drawn by chance in the same way both times. The numbers come from our own computer model, and the slide "Success falls with the distance" shows the whole curve.

THE QUESTION OF TODAY comes from a newcomer: "I have seen a film in which a robot folds a shirt. Why does it fail in my kitchen, and how do I find out before I trust it?"

HOW D3 IS DIVIDED
Part 1: how a vision-language-action model (VLA) is built, how it writes movements, where the examples come from, how one compares two models.
Part 2, this deck: why such robots fail (D3.5), how you teach one your own task (D3.6), how a slow and a fast network work together (D3.7), models that calculate the future (D3.8), and tests (D3.9).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (D3.G11 to D3.G22) are for readers who want formulas, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

OUR OWN NUMBERS come from small networks and simple simulations, not from real robots. Every slide says so. They show how an effect works. How large it is on a real robot, only a real test can tell.

THIS FIELD CHANGES EVERY MONTH. Results of companies and papers are statements of their authors, read in December 2026.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 229 minutes. The five topics need 50 + 50 + 27 + 32 + 31 = 190 minutes, the first six slides 12, the exercise, the sentences to take home, the quiz and the words 27. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, D3.5 and D3.6 (12 + 50 + 50 minutes); the exercise can start after it. Then D3.7, D3.8, D3.9, the results of the exercise and the quiz (27 + 32 + 31 + 27 minutes). In lessons of 45 minutes this is a little more than five.

SHORT VERSION (about 90 minutes): the film and my kitchen, the two networks; from D3.5 the easiest rule, what never changed, the distance curve, the long task; from D3.6 the five steps without the commands; from D3.7 the animation; from D3.8 the pushing robot and the force; from D3.9 the matrix, 8 of 10, and your own test.

THE RUNNING EXAMPLE is the one of part 1: "Put the lemon into the blue bowl", one sentence, one small arm (SO-101), one table.

WHAT THEY NEED from part 1, repeated here when it is used: a VLA reads pictures and a sentence and answers with movements. It gives a whole chunk of them at once. Fine-tuning means: a finished network is trained further with own demonstrations.`,
  );
  roadmap(
    s,
    [
      ['D3.5', 'Why does it work in the film and fail in my kitchen?', 'The easiest rule, old pictures, long tasks', '50 min', X.A],
      ['D3.6', 'How do you teach a model your own task?', 'Plan, record, look, train, run: with SmolVLA', '50 min', X.S],
      ['D3.7', 'How can a slow network steer a fast hand?', 'One part chooses, one part follows', '27 min', X.T],
      ['D3.8', 'Can a robot calculate what will happen?', 'World models, and where they are wrong', '32 min', X.INK],
      ['D3.9', 'How do you find out whether it works?', 'Tests, numbers of trials, comparisons', '31 min', X.OK],
    ],
    12.13,
    0.84,
    0.94,
    1.3,
  );
  D.txt(s, '**This week in simulation:** three networks are for sale. All three have 100%. Which one do you buy?', { x: 0.6, y: 6.12, w: 12.1, h: 0.45, fontSize: 17 });

  D.courseMap(
    'D3',
    `WHERE WE ARE (1 min)
Before this lecture: D3 part 1 builds the network whose failures we study today. D2.8 shows a robot that learns a model of its own body and plans with it; D3.8 continues that. D2.9 explains how much one training and a few trials say.

After it: D4 puts the network on a small computer. D5 asks how a robot goes on learning at work: which failures to record, how a person corrects it, and whether the new version is better. E3 deals with safety.`,
  );

  // ━━━━━━━━━━ film and kitchen
  s = D.slide(
    'Title only',
    'The film, and my kitchen',
    null,
    `FILM AND KITCHEN (3 min)
Ask before you point at anything: "What is different in the second picture?" Collect answers. There are more than eight: the lemon lies elsewhere, there is a tomato beside it, oranges that are almost yellow, a cup, a box, a plate; the table is dark; the light is weaker and warmer; the camera stands elsewhere; the background has another colour.

For a person it is the same task. Nobody needs a new explanation. For a network it is a new input: nearly every pixel has another value.

In the right picture the hand stands where the lemon lay in the film. This is one way to fail, and D3.5 explains it.

Both pictures come from our computer model of the SO-101 arm. No real robot was filmed.

Part 1 (D3.4) had a list of questions for such a film: how often, how fast, who steers, where, any cuts? Today we go one step further and find out ourselves.`,
  );
  await D.fit(s, A + 'D3_part2_opening_film.jpg', 0.6, 1.3, 4.84, 3.95, 'A white table with a blue bowl and a lemon; the hand of a robot arm is above the lemon');
  await D.fit(s, A + 'D3_part2_opening_kitchen.jpg', 5.6, 1.3, 4.84, 3.95, 'A dark table in the evening with a cup, a box, a tomato, oranges and a lemon; the hand is not above the lemon');
  D.txt(s, '**The film:** clean table, the lemon at its usual place', { x: 0.6, y: 5.32, w: 4.84, h: 0.35, fontSize: 16 });
  D.txt(s, '**My kitchen:** evening, more things, another camera', { x: 5.6, y: 5.32, w: 4.84, h: 0.35, fontSize: 16 });
  big(s, 10.6, 1.3, 2.13, 'You', 'see the same task', X.S, 1.9);
  big(s, 10.6, 3.35, 2.13, 'It', 'gets a new number for nearly every pixel', X.A, 1.9);
  keyCard(s, '**Your turn:** how many differences do you find?', 0.6, 5.85, 12.13, 0.75, 20);
  src(s, 'Both pictures: own computer model of the arm SO-101, not a real robot', 0.6, 6.67);

  // ━━━━━━━━━━ two networks
  s = D.slide(
    'Title only',
    'Two networks, both with 100%',
    null,
    `TWO NETWORKS (2 min)
This is the exercise of the week in small. Two networks for a robot arm that presses a block. They are real networks, small ones with about 4,600 parameters, trained for this lecture. Both see the same camera picture of 32 × 24 pixels and the word "red".

In the usual test both succeed in 20 of 20 trials. They have the same size and the same structure. The pictures they learned from were different. C also got more of them, 1,500 instead of 900, and was trained longer, 2,100 steps instead of 1,500 (see the slide "C has limits, too").

Ask: "Which one would you buy?" and "What would you like to know?" Write the answers on the board. Good ones: Which pictures did they see? Is the block always at the same place in the test? What happens with another block?

Do not solve it. The next slide moves the block.`,
  );
  [
    ['Network A', X.A],
    ['Network C', X.S],
  ].forEach(([n, col], i) => {
    const x = 0.6 + i * 6.18;
    box(s, n, 'sees the table with 32 × 24 pixels', x, 1.4, 5.95, 0.95, col, { fs: 22, fs2: 15 });
    D.card(s, x, 2.5, 5.95, 2.1);
    D.txt(s, '20 of 20', { x: x + 0.25, y: 2.6, w: 5.45, h: 1.0, fontSize: 48, bold: true, color: col, align: 'center', valign: 'middle' });
    D.txt(s, 'presses on the red block, in the usual test', { x: x + 0.25, y: 3.65, w: 5.45, h: 0.5, fontSize: 17, align: 'center' });
  });
  keyCard(s, 'Same size, same structure, same result. But they learned from different pictures. **What would you ask the seller?**', 0.6, 4.85, 12.13, 1.0);
  src(s, 'Two of the three networks of the exercise, measured in Webots R2027a', 0.6, 6.1);

  // ━━━━━━━━━━ sweep
  s = D.slide(
    'Text left',
    'Move the block, and one of them fails',
    [
      'Now the red block travels over the table. The circles show where each network wants to press.',
      '**A** stays near the place where the block always was. In the worst picture it presses 165 mm beside it.',
      '**C** follows. Its largest error is 11 mm.',
      'A had seen the block only at one place, C everywhere. **The usual test cannot show this difference.**',
    ],
    `THE BLOCK MOVES (2 min)
Real answers of the two networks to pictures from the simulated camera in Webots. The block goes round the table. In the first picture, the one you see in print, the block is far away from its usual place: A presses 165 mm beside it, C 6 mm.

A hardly reacts to the block. While the block goes round the whole table, the answer of A stays within 5 cm of the usual place. In its 900 training pictures the block moved by about one centimetre only. A learned to follow this centimetre, and nothing more.

IS A BLIND? No. If it always pressed the same point, it would have about 83 of 100 in the usual test, and it has 99. It uses the picture a little, near the usual place.

IMPORTANT for the rest of the lecture: A is not a bad network. It does exactly what its examples asked for. The examples were poor, and the test had the same gap as the examples. Therefore nobody saw it.

You will test A, B and C yourselves in the exercise.`,
  );
  await pic(s, G + 'D3_part2_slide03_opening_sweep.gif', 'Animation: a red block moves over a table; circle C follows it, circle A stays at the usual place', {
    key: 'A test that has the same gap as the training finds nothing.',
    src: 'Own networks, camera pictures from Webots R2027a',
  });

  // ════════════════ D3.5
  D.section('D3.5 Why it fails', 'D3.5');
  s = opener(
    'D3.5',
    'Why does it work in the film and fail in my kitchen?',
    ['Four causes: the easiest rule, an old picture, answers that do not fit together, and many steps in a row.'],
    'About 50 minutes',
    `Transition slide (1 min).
The hand closes where the lemon always lay. The lemon has moved. This is the first of four causes.

THE FOUR CAUSES of this topic:
1. The network learned the easiest rule that fitted its examples.
2. The picture is old when the movement comes.
3. One answer does not fit to the next one.
4. A long task has many steps, and each can fail.

At the end we ask what makes a task hard in general, and collect the remedies in a table.`,
  );
  await D.fit(s, G + 'D3_part2_slide05_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a gripper closes at a dashed circle while the lemon lies beside it');

  s = D.slide(
    'Text left',
    'A network often takes the easiest rule that fits',
    [
      'In all examples the lemon lay at the same place. Two rules explain them equally well:',
      '**Rule 1:** go to the yellow thing.',
      '**Rule 2:** go to this point.',
      'Training rewards a rule only for being right on the examples. Rule 2 is easier: no need to look.',
      'Such a rule is called a **shortcut**. It is right in the examples and wrong as soon as the lemon moves.',
    ],
    `THE EASIEST RULE (4 min)
The word "shortcut" comes from Geirhos et al. (2020), who collected many examples from picture recognition: a network that recognises cows by the grass, or a disease by the kind of X-ray machine.

Ask: "Who is to blame, the network?" It did what it was asked: be right on the examples. Nothing in the examples said that rule 2 is wrong.

STUDENTS DO THE SAME. Somebody who learns the answers of old exams by heart gets full marks on the old exams. The teacher finds out with a new question.

THE REMEDY follows directly: make rule 2 wrong in the examples. Move the lemon while you record. Then only rule 1 is left. The next slide shows the same idea for other things than the place.

NOT EVERY NETWORK TAKES A SHORTCUT, and few take a pure one. Our small networks on the next slides follow the lemon for some centimetres. What the examples cannot do is tell the two rules apart, and then the training decides. Why it often finds rule 2 FIRST is calculated in D3.G11.`,
  );
  await pic(s, A + 'D3_part2_topic5_rules.png', 'Drawing: in three examples both rules point to the lemon; in a new picture the lemon has moved and only rule 1 finds it', {
    key: 'The examples cannot tell the two rules apart. A new place can.',
    src: cites('geirhos2020'),
  });
  D.deeper(s, 'D3.G11', 'Why the shortcut wins');

  s = D.slide(
    'Title only',
    'What never changed can hide a shortcut',
    null,
    `WHAT NEVER CHANGED (4 min)
Cover the right column and let the students guess line by line.

1 PLACE: network A of the opening.
2 WORD: one network of the exercise shows this. (Do not say which one: the students shall find it.) In LIBERO-Plus, a published test, many models ignored the instruction in the same way.
3 LIGHT: recordings made in one afternoon at the window.
4 CAMERA: a camera that is touched once after the recording. In our exercise 10 degrees are enough.
5 OTHER THINGS: every new thing on the table may be taken for the right one, or change the answer without being touched.
6 THE STATE OF THE ROBOT: if all recordings start from the same pose, the network has never seen the arm beside its way.

THE PRACTICAL USE: before you record, write down what will change later. This is step 1 of D3.6. Before you test, use the same list. This is the matrix of D3.9.

YOU CANNOT VARY EVERYTHING. What stays fixed is the limit of your promise, and it has to be written down.`,
  );
  D.table(
    s,
    [
      ['What was always the same', 'The rule that may be learned', 'What you see later'],
      ['**Place** of the lemon', '“Go to this point”', 'The hand closes beside the lemon'],
      ['**Word:** always “red”', '“The word does not matter”', 'You say “blue”, it takes the red one'],
      ['**Light** of one afternoon', '“This brown is the table”', 'It fails in the evening'],
      ['**Camera** never touched', '“This pixel is that place”', 'After a knock the hand misses every time'],
      ['**No other things**', '“The coloured thing is it”', 'It takes the orange'],
      ['**Start** always in one pose', '“After this comes that”', 'After a small slip it is lost'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.1, 4.13], fs: 17, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  keyCard(s, 'Write this list **before** you record, and use it again when you test.', 0.6, 5.75, 12.13, 0.75, 19);

  s = D.slide(
    'Text left',
    'Our own test: what do two networks see?',
    [
      'We trained small networks with 300 pictures of our table.',
      '[[a|One place:]] the lemon always lies at its usual place, about 1 cm more or less.',
      '[[s|Many places:]] it lies anywhere.',
      'The light, the cup, the tomato and the plate change in both sets.',
      '**Predict the next slide:** the lemon moves further and further away. Does the success fall at once, or slowly?',
    ],
    `OUR OWN TEST (3 min)
These are the pictures as the networks see them, 64 × 48 pixels, a part of them enlarged. The circles are the answers of the two networks: "the lemon is here".

THE EXPERIMENT: 16 trainings. Eight networks saw the lemon only at the usual place (each time about 1 cm more or less), eight saw it anywhere on the free part of the table. 300 pictures each. All other things changed in the same way in both sets.

THE PICTURES shown were chosen because the lemon is not hidden. The errors below them belong to these pictures and these two networks. The means come on the next slide.

Let the students predict the curve before you go on: does the success fall at once, or slowly?

What is new compared with network A: these networks are a little cleverer. They follow the lemon a few centimetres. Then they lose it.`,
  );
  await pic(s, A + 'D3_part2_topic5_sees.png', 'Three pictures of the table with coarse pixels; two circles mark the answers of the two networks. At 12 cm the orange circle is beside the lemon', {
    cap: 'Orange circle: one place. Teal circle: many places. Error in cm below.',
    key: 'Only the examples are different. The two networks have the same structure and the same number of pictures.',
    src: 'Own networks (16 trainings), pictures from a computer model in MuJoCo',
  });

  s = D.slide(
    'Text left',
    'Success falls with the distance',
    [
      'Success means: the answer is less than 2 cm beside the lemon.',
      `[[s|Many places:]] ${r0(Math.min(...LN.many.mean))} to 100% everywhere.`,
      `[[a|One place:]] ${r0(LN.one.mean[0])}% **as in the training** (the lemon lies about 1 cm beside the usual place), ${r0(LN.one.mean[4])}% at 4 cm, ${r0(LN.one.mean[7])}% at 8 cm, 0% at 14 cm.`,
      'The networks are not all the same. At 6 cm the worst of the eight has 0%, the best 95%.',
      'The usual test, on the far left, shows none of this.',
    ],
    `THE CURVE (3 min)
Mean of eight networks each, 40 test pictures for every distance, the same pictures for all networks. The first value is another kind of test: 40 places like those of the training, between 0.4 and 2.8 cm from the usual place, typically 1 cm. It stands in the box on the left and not on the curve, because it is a mixture and no single distance. All others were measured at exactly the distance on the axis.

ONE PLACE: ${LN.distance_cm.map((d, i) => `${i ? d + ' cm' : 'as in the training'}: ${LN.one.mean[i]}%`).join(', ')}.
Lowest and highest of the eight networks at 4 cm: ${LN.one.lo[4]} and ${LN.one.hi[4]}%, at 6 cm: ${LN.one.lo[6]} and ${LN.one.hi[6]}%.
Typical (median) error at 14 cm: ${LN.one.error_cm[10].toFixed(1)} cm. So the hand does not go back to the usual place. It stops about half way.

WHY DOES IT NOT FALL AT ONCE? The training places were spread by about 1 cm. This small movement was enough for the networks to learn that the answer moves with the yellow pixels. They continue this rule a few centimetres, and then it becomes wrong. A network does not know where its knowledge ends.

THE SPREAD MATTERS: at 6 cm one network has 0%, another 95%, with the same recipe. If somebody shows you one network, you do not know which one of the eight it is (D2.9).

ALL THIS IS A SMALL MODEL. A large VLA has seen millions of pictures and usually falls later. That it falls, too, is shown by the published tests on the next slide.`,
  );
  // the first test has places like those of the training (spread of 1 cm): it is no point at the distance 0, so it stands beside the curve
  D.card(s, 5.7, 1.3, 1.62, 3.95);
  D.txt(s, 'Usual test: places as in the training, spread by about 1 cm', { x: 5.8, y: 1.38, w: 1.45, h: 1.35, fontSize: 14, valign: 'top' });
  [
    [LN.many, X.S, 'many places'],
    [LN.one, X.A, 'one place'],
  ].forEach(([q, col, t], i) => {
    D.txt(s, `${r0(q.mean[0])}%`, { x: 5.8, y: 2.85 + i * 1.15, w: 1.45, h: 0.5, fontSize: 26, bold: true, color: col, valign: 'middle' });
    D.txt(s, t, { x: 5.8, y: 3.35 + i * 1.15, w: 1.45, h: 0.32, fontSize: 14, color: X.G, valign: 'middle' });
  });
  H.lines(
    s,
    LN.distance_cm.slice(1),
    [
      ['many places in the training', LN.many.mean.slice(1), 's'],
      ['one place', LN.one.mean.slice(1), 'a'],
    ],
    7.4,
    1.3,
    5.33,
    3.95,
    { xu: 2, xf: '0', lo: 0, hi: 100, unit: 25, fmt: '0"%"', xt: 'Exact distance from the usual place (cm)', title: 'Success, mean of eight networks', alt: 'Line chart: many places stays near 100 percent; one place falls from 99 percent at 1 cm to 0 percent at a distance of 14 cm' },
  );
  keyCard(s, 'A single success rate hides this curve. Ask: **how far from the training was the test?**', 5.7, 5.4, 7.03, 0.95);
  src(s, 'Own networks, own computer model. Not a real robot', 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Large models fall in the same way',
    [
      '**LIBERO** is a collection of simulated table tasks. Many authors of robot models test with it.',
      'The usual test repeats the tasks of the training with tiny changes. Many models reach more than 90%.',
      'A research group built **LIBERO-PRO**: the same tasks, but things lie a little elsewhere.',
      'Two of three well-known models fell to 0%.',
    ],
    `LIBERO-PRO (3 min)
Zhou et al., LIBERO-PRO, first published in October 2025, second version May 2026. The authors tested official versions of OpenVLA, π0 and π0.5 with 50 trials per task.

THE NUMBERS: in the usual test all are above 90%. When the positions of the things were changed, OpenVLA and π0 had 0%. π0.5 kept 38% in one of the groups of tasks ("goal").

THE AUTHORS ALSO REPORT: models went on grasping when the right thing had been replaced by another one, and gave the same movement for a meaningless sentence.

Ask: "Did these models learn nothing?" No. They learned these tasks at these places. The usual test cannot tell "has understood the task" from "has learned the place".

THE NUMBERS AGE. Newer models may do better on this test, partly because their makers train for it now. The mechanism does not age.`,
  );
  D.table(
    s,
    [
      ['Model', 'Usual test', 'Things moved'],
      ['OpenVLA', 'more than 90%', '**0%**'],
      ['π0', 'more than 90%', '**0%**'],
      ['π0.5', 'more than 90%', '**38%** in one group of tasks'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.7, 2.3, 3.03], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78] },
  );
  keyCard(s, 'More than 90% was true. It was the answer to an easy question.', 5.7, 4.65, 7.03, 1.0, 19);
  src(s, `${cites('zhou2025')}: simulation, 50 trials per task, statement of the authors`, 5.7, 5.85, 7.03);

  s = D.slide(
    'Title only',
    'What such a test says, and what it does not',
    null,
    `READ IT CAREFULLY (3 min)
This slide trains reading. The newspaper version would be "robot models understand nothing". The test does not say that.

LEFT: supported by the numbers. RIGHT: not supported.

A SECOND GROUP came to a similar result: LIBERO-Plus (Fei et al., CVPR 2026) changed seven things one after the other: places of things, camera, start pose of the robot, words, light, background, noise in the picture. With modest changes of the camera and of the start pose, success fell from 95% to below 30%. Changes of the words mattered little, because many models ignored the words.

TWO INDEPENDENT GROUPS with similar results count more than one.

SIMULATION: both tests run in a simulator. Pictures and contacts differ from reality. D3.G22 asks how far such a test can be transferred.

A GOOD SENTENCE for a report: "In LIBERO-PRO, two of three tested models fell from more than 90% to 0% when things were moved." A bad one: "VLAs do not work."`,
  );
  [
    ['It says', X.S, ['A high score can come from learned places', 'The usual test does not notice this', 'Camera and start pose matter much: from 95% to below 30% in a second test, LIBERO-Plus']],
    ['It does not say', X.A, ['that robot models understand nothing', 'how the newest models do: these are older ones', 'what happens on a real table: both tests are simulations']],
  ].forEach(([t, col, list], i) => {
    const x = 0.6 + i * 6.18;
    box(s, t, null, x, 1.4, 5.95, 0.7, col, { fs: 21 });
    list.forEach((q, j) => {
      D.card(s, x, 2.25 + j * 1.05, 5.95, 0.93);
      D.txt(s, q, { x: x + 0.25, y: 2.25 + j * 1.05, w: 5.5, h: 0.93, fontSize: 18, valign: 'middle' });
    });
  });
  keyCard(s, 'Change one thing, test again, and you know what the network relies on.', 0.6, 5.6, 12.13, 0.75, 19);
  src(s, `${cites('zhou2025', 'fei2026')}. Statements of the authors, simulation`, 0.6, 6.55);

  s = D.slide(
    'Title only',
    'The second cause: the picture is old',
    null,
    `AN OLD PICTURE (3 min)
Let them calculate before the animation. A lemon on a belt moves with 10 cm per second. The robot takes a picture, moves for 0.8 s, and closes its fingers.

10 cm/s × 0.8 s = 8 cm. It closes 8 cm behind the lemon.

THE FORMULA contains everything: error = speed × age of the picture. "Age" is the time between the moment of the picture and the moment of the movement. In part 1 you saw a table of how far things move without a look; here we ask what one can do.

Ask: "What can you change?" The speed belongs to the world. So only two ways are left: use younger pictures, or calculate where the lemon will be. Write both on the board; the animation on the next slide shows them.

Units: cm/s × s = cm.`,
  );
  box(s, 'Look', 'a picture of the belt', 0.6, 1.5, 2.6, 1.0, X.S, { fs: 20, fs2: 15 });
  box(s, 'Think', 'the network calculates', 3.75, 1.5, 2.6, 1.0, X.T, { fs: 20, fs2: 15 });
  box(s, 'Move', 'the hand goes there', 6.9, 1.5, 2.6, 1.0, X.A, { fs: 20, fs2: 15 });
  box(s, 'Close', 'but the lemon went on', 10.05, 1.5, 2.68, 1.0, X.DK, { fs: 20, fs2: 15 });
  [3.24, 6.39, 9.54].forEach((x) => D.line(s, x, 2.0, x + 0.47, 2.0, { arrow: true, w: 3, color: X.INK }));
  D.line(s, 0.6, 2.85, 12.73, 2.85, { arrow: true, w: 2.5, color: X.T });
  D.txt(s, 'age of the picture', { x: 4.7, y: 2.95, w: 4, h: 0.35, fontSize: 17, bold: true, color: X.T, align: 'center' });
  formula(s, 'D3_part2_eq_late', 'The units fit: cm/s × s = cm', 0.6, 3.6, 12.13, 1.05, { fs: 26, split: 8.6, size: 17 });
  keyCard(s, '**Your turn:** the lemon moves at 10 cm/s. The robot takes one picture, moves for 0.8 s and closes. How far beside the lemon? Name two ways to do better.', 0.6, 4.95, 12.13, 1.15, 19);

  s = D.slide(
    'Text left',
    'Look again, and calculate ahead',
    [
      '**Top:** one look, then 0.8 s of movement. The hand is 8 cm too late.',
      '**Middle:** a new picture every 0.2 s. An answer also needs 0.2 s, so it is old when it arrives: 2 cm.',
      'Until the next answer comes, the error grows to 4 cm.',
      '**Bottom:** it knows the speed and calculates where the lemon will be. It catches it.',
    ],
    `THREE ROBOTS (3 min)
Our own calculation, no real robot. The lemon has a constant speed. Everything except the looking is ideal.

TOP: 8 cm, as calculated.
MIDDLE: a picture every 0.2 s, and 0.2 s until it becomes a movement. In the moment when a new answer arrives, its picture is 0.2 s old: 2 cm. The answer is used until the next one comes, 0.2 s later: then the picture is 0.4 s old and the error 4 cm. In the animation the hand closes exactly when a new answer has arrived, the best case.
BOTTOM: with the speed, one calculates ahead: place = last place + speed × age. This is what the filters of A3 do. It works as long as the lemon keeps its speed. If somebody stops the belt, the prediction is wrong.

NUMBERS OF A REAL MODEL (part 1): π0 needs 73 ms for one answer and uses half a second of it. Before the next look, the picture is up to 0.57 s old. At 10 cm/s that is almost 6 cm.

Rate and delay are two different things. D3.7 comes back to this, and D3.G15 has the formula.`,
  );
  await pic(s, G + 'D3_part2_slide08_topic5_late.gif', 'Animation: three grippers follow a lemon on a belt; the first is 8 cm too late, the second 2 cm, the third catches it', {
    key: 'Two remedies: younger pictures, and a calculation of what will happen.',
    src: 'Own calculation with a constant speed of the belt',
  });

  s = D.slide(
    'Text left',
    'The third cause: two answers that do not fit',
    [
      'A network answers with a **chunk**: many movements at once. While the arm uses one chunk, the next is calculated.',
      'The new one starts from an older picture. If it is played from its beginning, the arm jumps back.',
      'It helps to skip the part that is already over. A smaller jump is left, because the two answers differ.',
      '**Real-time chunking** makes this one smaller, too: it pulls the new answer towards the old one. It is no guarantee.',
    ],
    `ANSWERS THAT DO NOT FIT (4 min)
The two curves are one of 1,000 random examples of our own small calculation: a target that moves to and fro, a new answer every 0.6 s, calculated during 0.3 s, each answer with its own small error (1.6 cm).

ORANGE: the new answer is played from its beginning. This beginning belongs to a picture that is 0.3 s old. The largest step within 20 ms is ${CA.chunks_example.step[0]} mm in this example. A small arm cannot do this: 86 mm in 20 ms would be more than 4 m/s. It would jerk, or a protection would stop it.
VIOLET: the first 0.3 s of the new answer are skipped, because this time is over. Largest step ${CA.chunks_example.step[1]} mm.
TEAL: skipped, and then the commands change slowly from the old to the new answer. This is our own simple blending and not the real method. Largest step ${CA.chunks_example.step[2]} mm.
Mean over 1,000 examples: ${r0(CA.chunks.replace.mean)}, ${r0(CA.chunks.skip.mean)} and ${r0(CA.chunks.continue.mean)} mm. So most of the improvement comes from the right timing, the rest from the smooth change.

WHAT THE CURVES ARE: the places that are sent to the arm. No arm is simulated, so the 8 mm are the largest step of the commands. They say nothing about how smoothly an arm would move.

THE REAL METHOD (Black et al., NeurIPS 2025) is better than our simple blending: it changes the calculation of the flow and pulls the new chunk towards the old one. The pull is limited, so the new chunk comes near the old one and need not be equal to it. The authors tested with π0.5 on six real tasks, 480 trials. With an extra delay of 0.1 and 0.2 s their method did not get worse, while another method made the arm swing until its protection stopped it.

LeRobot has this method built in (D3.6).`,
  );
  H.lines(
    s,
    CA.chunks_example.t,
    [
      ['played from its beginning', CA.chunks_example.replace, 'a'],
      ['skips what is over', CA.chunks_example.skip, 't'],
      ['skips and continues', CA.chunks_example.cont, 's'],
    ],
    5.7,
    1.3,
    7.03,
    3.95,
    { x1: 4, xu: 1, xf: '0', unit: 10, xt: 'Time (s)', title: 'Place that is sent to the arm (cm)', alt: 'Line chart: the orange curve jumps several times by many centimetres, the violet curve by a few, the teal curve is smooth' },
  );
  keyCard(s, `Largest step in 20 ms, mean of 1,000 examples: [[a|${r0(CA.chunks.replace.mean)} mm]], [[t|${r0(CA.chunks.skip.mean)} mm]] and [[s|${r0(CA.chunks.continue.mean)} mm]].`, 5.7, 5.4, 7.03, 0.9);
  src(s, `Own calculation. Method: ${cites('black2025rtc')}`, 5.7, 6.45, 7.03);
  D.deeper(s, 'D3.G12', 'Continue a chunk');

  s = D.slide(
    'Text left',
    'The fourth cause: many steps in a row',
    [
      'Folding a shirt has many steps: find a corner, lift it, smooth it, turn the shirt …',
      'Think of a simple case: every step succeeds with 99%, whatever happened before, and one failure ends the task.',
      '20 steps: 0.99 multiplied by itself 20 times gives **82%**.',
      '100 steps: **37%**.',
      'A robot that is good in every step can still be bad at the whole task.',
    ],
    `MANY STEPS (3 min)
This is a THOUGHT EXPERIMENT, no measurement. Two assumptions: every step has the same chance, and the steps do not influence each other. Real tasks have easy and hard steps, and a robot can often repair something.

THE CALCULATION: 0.99 to the power of n. With 95% per step: 20 steps 36%, 100 steps less than 1%. With 99.9%: 100 steps 90%.

Ask: "How good must a step be if a task of 100 steps should succeed nine times out of ten?" 0.9 to the power of 1/100 = 0.99895, so about 99.9%. One failure in a thousand steps.

This is the reason why a film of ten seconds says little about an hour of housework.

IT IS ALSO THE REASON FOR THE NEXT SLIDE: one can improve every step, or one can notice a failure and try again. The second way is often cheaper.`,
  );
  bar(s, ['1 step', '10', '20', '50', '100 steps'], [['Success', [1, 10, 20, 50, 100].map((n) => r0(CA.steps['0.99'][n])), 'a']], 5.7, 1.3, 7.03, 3.95, {
    hi: 112,
    f: '0"%"',
    cf: 16,
    df: 18,
    title: 'Success of the whole task, if every step succeeds with 99%',
    alt: 'Bar chart: 99, 90, 82, 61 and 37 percent for 1, 10, 20, 50 and 100 steps',
  });
  formula(s, 'D3_part2_eq_chain', '20 steps, each with 99%', 5.7, 5.4, 7.03, 0.95, { fs: 24, split: 3.6, size: 17 });
  src(s, 'Own calculation. Assumption: independent steps, no second try', 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Notice the failure, and try again',
    null,
    `TRY AGAIN (3 min)
The same thought experiment, now with a bad step: 90%. The task has 20 steps.

WITHOUT a second try: 0.9 to the power of 20 = 12%.
WITH ONE more try per step: a step fails only if both tries fail: 0.1 × 0.1 = 0.01. So 99% per step, and 82% for the task.
WITH TWO more tries: 99.9% per step, 98% for the task.

THE CONDITION stands in the violet box: the robot must notice that the step failed, and the world must still be in order. An egg that has fallen cannot be grasped again.

HOW DOES A ROBOT NOTICE? The gripper is closed further than a lemon allows. The weight is missing. The lemon is still on the table in the next picture. Simple checks are often enough.

ASSUMPTION: the second try is as good as the first one and does not repeat the same mistake. A network that grasps beside the lemon because of a shortcut will do it again. Then trying again does not help.

Humans do this all the time. Watch somebody put a key into a lock in the dark.`,
  );
  {
    const y = 1.5;
    box(s, 'Do a step', 'works in 90% of the tries', 0.6, y, 3.2, 1.1, X.A, { fs: 20, fs2: 15 });
    box(s, 'Look: did it work?', 'needs a check that the robot can do', 4.6, y, 3.9, 1.1, X.T, { fs: 20, fs2: 15 });
    box(s, 'Next step', null, 9.3, y, 3.43, 1.1, X.OK, { fs: 20 });
    D.line(s, 3.84, y + 0.55, 4.55, y + 0.55, { arrow: true, w: 3, color: X.INK });
    D.line(s, 8.54, y + 0.55, 9.25, y + 0.55, { arrow: true, w: 3, color: X.INK });
    D.txt(s, 'yes', { x: 8.5, y: y + 0.1, w: 0.75, h: 0.35, fontSize: 16, bold: true, align: 'center' });
    D.line(s, 6.55, y + 1.14, 6.55, y + 1.6, { w: 3, color: X.INK });
    D.line(s, 6.55, y + 1.6, 2.2, y + 1.6, { w: 3, color: X.INK });
    D.line(s, 2.2, y + 1.6, 2.2, y + 1.14, { arrow: true, w: 3, color: X.INK });
    D.txt(s, 'no: once more', { x: 3.2, y: y + 1.65, w: 3, h: 0.35, fontSize: 16, bold: true, align: 'center' });
  }
  D.txt(s, 'A task of 20 steps, every step works in 90% of the tries:', { x: 0.6, y: 3.75, w: 12, h: 0.4, fontSize: 18 });
  ['no second try', 'one more try per step', 'two more tries per step'].forEach((t, i) => big(s, 0.6 + i * 4.11, 4.25, 3.91, `${r0(CA.retry20[i])}%`, t, [X.A, X.S, X.S][i], 1.25));
  keyCard(s, 'It works only if the robot **notices** the failure and nothing is broken by it.', 0.6, 5.7, 12.13, 0.75, 19);
  src(s, 'Own calculation. Assumption: every try is independent of the others', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'What a “task horizon” says',
    [
      'Some authors measure how **long** the tasks are that a robot can do.',
      'Length: the time that a practised person needs, steering the same robot.',
      'The **task horizon** is the length at which the robot reaches **half of the progress** on average.',
      'It is one point of a curve. Both robots in the picture have 100 s, and for tasks of 30 s one is much better.',
    ],
    `TASK HORIZON (4 min)
Part 1, item D3.G10, reads this claim word by word. Here is the short version.

THE NUMBERS (statement of the company Physical Intelligence, quoted by the news page Unite.AI on 16 December 2026): 8 s for π0.5, 39 s for π0.7, 6 min 53 s for π1. Our program could not open the page of the company itself, so we quote the news page.

HOW IT IS MADE: for every task the length is measured with an expert who steers the robot from a distance. Progress is the share of the necessary steps that the robot completed. A curve is fitted to progress against length, and the length at 50% is the task horizon.

WHAT IT DOES NOT SAY
- not: "the robot works for 6 min 53 s until it fails". The robot's own time is not measured.
- not: "it finishes half of such tasks". Half of the progress is something else than half of the tasks.
- not: how good the robot is at shorter or longer tasks. For this you need the whole curve.

THE PICTURE is invented: two robots with the same task horizon of 100 s. At 30 s the orange one has 99%, the teal one 73%. At 10 minutes it is 0 against 18%. An older version of this lecture calculated success rates for long tasks from the task horizon alone. That was wrong.

WHAT THE NUMBER IS GOOD FOR: one maker, the same tests, several versions. Then a growing horizon shows progress.`,
  );
  await pic(s, A + 'D3_part2_topic5_horizon.png', 'Two invented curves of progress against the length of the task; both cross 50 percent at 100 seconds, one falls steeply, one slowly', {
    key: 'Reported, December 2026: 8 s (π0.5), 39 s (π0.7), 6 min 53 s (π1).',
    src: `Picture: invented. Numbers: statement of the company, quoted by ${cites('uniteai2026')}`,
  });

  s = D.slide(
    'Text left',
    'Does it help to predict the picture, too?',
    [
      'A usual **VLA** (vision-language-action model, part 1) answers: “move like this”.',
      'A **world action model** answers twice: “move like this, and then the table will look like that”.',
      'Why could this help? To predict the picture, the network must learn how things move. It can learn this from films without a robot.',
      'It also costs more calculation. Which way is better is open.',
    ],
    `PREDICT AND ACT (3 min)
The first picture is what the camera sees. The three others are what such a model could predict. We made them ourselves by blurring pictures of our computer model: no such model was run.

THE IDEA: in a usual VLA only the movement is trained. A model that also has to predict the next pictures gets a second task. For this task, films of people are enough, and there are many more of them than robot recordings.

THE NAME: world action model (WAM). The tutorial by Zhang et al. (2026) defines it as a policy whose choice of a movement is coupled with a prediction of what will be seen.

DOES IT HELP? The authors of such models report good results, for example in the list of RoboLab (D3.9). But the models differ in size, data and training at the same time. A clean comparison changes one thing only.

Do not confuse it with a WORLD MODEL (D3.8): that one gets a movement and says what will happen. It does not choose. Details in D3.G19.`,
  );
  ['now: camera', 'in 1 s: predicted', 'in 2 s: predicted', 'in 3 s: predicted'].forEach((t, i) => {
    const x = 5.7 + (i % 2) * 3.58,
      y = 1.35 + Math.floor(i / 2) * 2.62;
    D.img(s, A + `D3_part2_slide11_topic5_wam${i}.jpg`, x, y, 3.08, 2.31, ['The arm at the start, sharp picture', 'Blurred picture: the hand is above the lemon', 'Blurred picture: the hand lifts the lemon', 'Blurred picture: the lemon is above the bowl'][i]);
    D.txt(s, t, { x, y: y + 2.31, w: 3.08, h: 0.28, fontSize: 14, color: i ? X.T : X.INK, bold: true });
  });
  src(s, `Drawn by ourselves, no real model. Definition: ${cites('zhang2026wam')}`, 5.7, 6.6, 7.03);
  D.deeper(s, 'D3.G19', 'Predict and act together');

  s = D.slide(
    'Title only',
    'What makes a task hard for a robot?',
    null,
    `HARD TASKS (4 min)
Ask first: "Which is harder for a robot: lifting a cup or buttoning a shirt?" Then: "Why?" The table gives five reasons.

THE EXAMPLES with a star come from the robot researcher Nima Fazeli (University of Michigan). In December 2026 the magazine Fortune reported four things that, in his words, no robot can do reliably: shuffle a deck of cards, fasten a small button, change a diaper, dice an onion finely. This is the opinion of one expert at one time. The list will change. The five reasons will stay longer.

GO THROUGH ONE EXAMPLE with all five: the small button. Tight: the button must go through a hole that is hardly larger. Soft: the cloth moves away. Hidden: the fingers cover the hole. Force: pull too much and the thread breaks. Steps: find, hold, tilt, push, take over, pull.

COUNT THE REASONS for other tasks: pouring water, closing a lunch box, picking raspberries, folding a shirt. The more reasons, the harder.

THE SHIRT of our question: soft, hidden, many steps, but it needs little precision and little force. This is why it is popular in films.`,
  );
  D.table(
    s,
    [
      ['What makes it hard', 'Why', 'Example'],
      ['**Tight:** millimetres decide', 'the network works with coarse pictures', 'fasten a small button *'],
      ['**Soft:** it changes its shape', 'the same cloth never lies the same way twice', 'change a diaper *, fold a shirt'],
      ['**Hidden:** the hand covers it', 'the camera sees nothing in the decisive moment', 'plug in a cable'],
      ['**Force:** too much, too little', 'a picture shows no force (B3)', 'dice an onion *, shuffle cards *'],
      ['**Many steps** in a row', 'every step can fail', 'clear the table'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.6, 3.63], fs: 17, rowH: [0.46, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  keyCard(s, '**Your turn:** count the reasons for your own task. The more of them it has, the more trials you should plan.', 0.6, 5.55, 12.13, 0.8, 18);
  src(s, `* Named as not yet reliable by the researcher N. Fazeli, December 2026: ${cites('shao2026')}`, 0.6, 6.55);

  s = D.slide(
    'Title only',
    'Four causes and what helps',
    null,
    `SUMMARY OF D3.5 (2 min)
Read the table from left to right with the lemon as the example.

1 The lemon always lay at one place: record it at many places (D3.6), and test at new places (D3.9).
2 The lemon moves: look more often, calculate ahead, and give the fast part of the work to a fast controller (D3.7).
3 Two chunks do not fit: skip what is over, and pull the new one towards the old one. In LeRobot this is one option of the command.
4 Many steps: check after every step and try again.

A FIFTH LINE could be "contact": pictures do not show force. B3 is the lecture about touch and contact, and D3.8 shows a prediction that looks right and is wrong about the force.

THE ANSWER to the question of the newcomer, first half: it fails in your kitchen mostly because your kitchen did not occur in the examples. The second half, how you find out, comes in D3.9.`,
  );
  D.table(
    s,
    [
      ['Cause', 'What you see', 'What helps', 'Where'],
      ['**Easiest rule**', 'goes to the usual place, ignores the word', 'change in the recordings what will change later', 'D3.6'],
      ['**Old picture**', 'always a little behind', 'look more often, calculate ahead', 'D3.7, A3'],
      ['**Answers do not fit**', 'a jerk at regular times', 'skip what is over, pull the new answer to the old one', 'D3.G12'],
      ['**Many steps**', 'good at the start, fails later', 'check every step, try again', 'C6'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.7, 3.7, 4.2, 1.53], fs: 18, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  keyCard(s, 'It often fails in my kitchen because **my kitchen did not occur in its examples.**', 0.6, 5.5, 12.13, 0.85, 20);

  // ════════════════ D3.6
  D.section('D3.6 Teach your own task', 'D3.6');
  s = opener(
    'D3.6',
    'How do you teach a model your own task?',
    ['A small arm, two cameras and about 50 demonstrations. Five steps: plan, record, look, train, run.'],
    'About 50 minutes',
    `Transition slide (1 min).
At the beginning the movements end everywhere (orange: outside the circle). With practice they come together (green: inside).

WHAT THIS TOPIC IS: a recipe for a project or a thesis, with the free model SmolVLA and the free software LeRobot.
WHAT IT IS NOT: a report of our own work. We have no arm and no graphics card here. The commands come from the documentation of LeRobot and were compared with it on 27 December 2026 (version 0.7.1). We did not run them. The experiments with small networks are our own.

THE FIVE STEPS: plan, record, look, train, run. The first three decide most. Students usually want to start with the fourth.`,
  );
  await D.fit(s, G + 'D3_part2_slide13_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: 26 movements that first end everywhere and later all end in the target');

  s = D.slide(
    'Title only',
    'What you need',
    null,
    `LIST (3 min)
ARM: the SO-101 is an open design with free plans and part lists. It comes in pairs. A person moves the LEADER, a small arm whose motors are not driven, so it is only a handle with angle sensors. The FOLLOWER is the robot and copies it (B2.5).
CAMERAS: ordinary USB cameras. Screw or glue them down. A camera that was moved changes every picture, and the network has never seen the new view.
GRAPHICS CARD: the documentation names about 4 hours for 20,000 steps on one NVIDIA A100. A smaller card needs a smaller batch and more time: the hardware page of LeRobot names 10 to 16 GB of memory for SmolVLA with a batch of 8. Many universities have a server, and there are free notebooks with limits.
TIME: our estimate for three students who do it for the first time. Cables, calibration and cameras take longest.

WITHOUT AN ARM: the last slide of this topic.

SAFETY: also a small arm can hurt an eye or pinch fingers. Nobody is within reach of the follower while it is switched on, also not the person at the leader. Glasses. Before anybody touches the robot or the things on its table: arm down on its support, power disconnected, checked. An emergency stop is not enough. Nobody leads the robot arm itself by hand with a program of their own (A2.4). So plan a support for the arm and a table that is larger than its reach.

Licences (read on 27 December 2026): LeRobot and SmolVLA (code and weights) Apache 2.0.`,
  );
  D.table(
    s,
    [
      ['', 'What', 'Remember'],
      ['**Arm**', 'for example the open SO-101: a light leader arm that a person moves, and the robot arm that copies it', 'calibrate both first'],
      ['**Cameras**', 'two USB cameras: one from outside, one at the wrist', 'fix them with screws'],
      ['**Examples**', 'about 50 demonstrations', 'one task, one sentence'],
      ['**Graphics card**', 'about 4 hours on a large card (A100)', 'smaller card: more time'],
      ['**Software**', 'LeRobot by Hugging Face, free', 'note the version'],
      ['**People**', 'one shows, one tidies up, one writes', 'about three evenings'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.0, 6.6, 3.53], fs: 17, rowH: [0.45, 0.68, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  keyCard(s, '**We did not run this recipe.** The commands come from the documentation (LeRobot 0.7.1). The experiments with small networks are ours.', 0.6, 5.7, 12.13, 0.75, 17);
  src(s, `${LR()}; number of evenings: our estimate`, 0.6, 6.6);

  s = D.slide(
    'Text left',
    'SmolVLA: one part reads, one part moves',
    [
      'It is small: 0.45 billion parameters.',
      'The **upper part** reads the pictures and your sentence. It was trained with pictures and texts from the web.',
      'The **lower part**, the action expert, starts with random numbers and turns them into 50 movements.',
      'When you teach it your task, the upper part stays as it is, it is **frozen**. The lower part learns.',
    ],
    `INSIDE SMOLVLA (4 min)
From the paper (Shukor et al., June 2025): 450 million parameters, about 100 million of them in the action expert. Each camera picture becomes only 64 tokens (in part 1 we counted 256 for a usual one). This makes it fast. The action expert works with flow matching (D3.2): ten small steps from noise to movement.

THE STATE OF THE ARM goes in as well: six numbers, five joint angles and the opening of the gripper. A small layer turns them into one more token for the upper part. Ask: "Why, if the camera sees the arm?" The picture is small, and the hand hides things. The angles are measured directly, also when the camera sees nothing.

"THE UPPER PART STAYS AS IT IS" is the setting that LeRobot uses if you change nothing (freeze_vision_encoder and train_expert_only are both true). Learning are the action expert and the small layers around it, for example the one for the state of the arm. This saves memory, and the knowledge from the web cannot be forgotten. In part 1 our toy network lost its old robots when all parameters were trained: from ${r0(T1.before_old.mean)}% to ${r0(T1.all_old.mean)}%.

DOES IT WORK? Statement of the authors: three real tasks with the small arm SO-100, 78% on average. In a test with the SO-101 the block lay at new places: 50% instead of 90%. D3.5 again.

More details and all settings: D3.G13.`,
  );
  {
    const X0 = 5.7;
    box(s, 'Camera 1', '64 tokens', X0, 1.35, 1.45, 0.8, X.S, { fs: 16, fs2: 14 });
    box(s, 'Camera 2', '64 tokens', X0 + 1.56, 1.35, 1.45, 0.8, X.S, { fs: 16, fs2: 14 });
    box(s, 'Arm', '6 numbers', X0 + 3.12, 1.35, 1.45, 0.8, X.G, { fs: 16, fs2: 14 });
    box(s, '“Put the lemon …”', 'your sentence', X0 + 4.68, 1.35, 2.35, 0.8, X.T, { fs: 16, fs2: 14 });
    [X0 + 0.72, X0 + 2.28, X0 + 3.84, X0 + 5.85].forEach((x) => D.line(s, x, 2.18, x, 2.5, { arrow: true, w: 2.5, color: X.INK }));
    box(s, 'Vision-language model', 'stays as it is', X0, 2.55, 7.03, 0.85, X.DK, { fs: 20, fs2: 15 });
    [X0 + 1.7, X0 + 5.3].forEach((x) => D.line(s, x, 3.43, x, 3.78, { arrow: true, w: 2.5, color: X.INK }));
    box(s, 'Action expert', 'learns your task', X0, 3.83, 7.03, 0.85, X.A, { fs: 20, fs2: 15 });
    D.line(s, X0 + 3.5, 4.71, X0 + 3.5, 5.05, { arrow: true, w: 2.5, color: X.INK });
    for (let i = 0; i < 50; i++) s.addShape(S.rect, { x: X0 + i * 0.1407, y: 5.1, w: 0.11, h: 0.42, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Movement' });
    D.txt(s, '50 movements at once, 6 numbers each: five joints and the gripper', { x: X0, y: 5.58, w: 7.03, h: 0.3, fontSize: 15, color: X.G, align: 'center' });
    D.txt(s, 'Token: a list of numbers for a small piece of a picture or a text (part 1)', { x: X0, y: 5.88, w: 7.03, h: 0.3, fontSize: 15, color: X.G, align: 'center' });
  }
  src(s, `${cites('shukor2025')}; ${LR()}`, 5.7, 6.3, 7.03);
  D.deeper(s, 'D3.G13', 'Inside, with all settings');

  s = D.slide(
    'Title only',
    'Step 1, plan: four sentences before you begin',
    null,
    `PLANNING (4 min)
Do it with the class for the lemon.

1. THE TASK, always in the same words. "Put the lemon into the blue bowl" and "lemon in bowl" are two different inputs for the network.
2. SUCCESS: "The lemon lies in the bowl after 20 seconds, and the bowl still stands." Decide it BEFORE you see results. Afterwards one tends to count half successes.
3. WHAT WILL CHANGE LATER: the list of D3.5. Everything on it must also change in the recordings.
4. WHAT STAYS FIXED: a robot does not have to do everything. But write it down. In a paper this is called "limitations", in a product "intended use". The law asks for it, too (E3).

GROUP WORK (5 minutes, not counted here): each group writes the four sentences for its own task, for example watering a plant or sorting screws. Two groups read aloud, the others look for what was forgotten.

CHECK: can a stranger decide with sentence 2 whether a trial was a success? If two people disagree, the sentence is not finished.`,
  );
  rows(
    s,
    [
      ['1  The task', '“Put the lemon into the blue bowl.” Always the same words, in every recording and later on the robot', X.T],
      ['2  Success', 'The lemon lies in the bowl after 20 seconds, and the bowl still stands', X.OK],
      ['3  What will change', 'Place of the lemon, light, other things on the table: change them in the recordings, too', X.A],
      ['4  What stays fixed', 'Cameras, bowl, table. This is allowed. Write it down: it is the limit of your promise', X.G],
    ],
    0.6,
    1.35,
    12.13,
    1.0,
    0.13,
    2.9,
    { f1: 20, f2: 18 },
  );
  keyCard(s, 'Write sentence 2 **before** you see a result. Otherwise you will count what you hope for.', 0.6, 5.85, 12.13, 0.75, 18);

  s = D.slide(
    'Text left',
    'Step 2, record: five places, ten times each',
    [
      'The makers of SmolVLA recommend about **50 demonstrations**: five places of the thing, ten times each.',
      'With 25 they were not content.',
      'Choose the places so that the later ones lie **between** them: the corners and the middle.',
      'Then change the light and add other things. The last five: at **other** places, for a test.',
      'A person moves a small second arm, the **leader**. The robot copies it. **Nobody is within its reach.**',
    ],
    `RECORDING (3 min)
The recommendation is in the documentation of SmolVLA: 50 recordings, five positions of a cube, ten each. "We tried similar dataset with 25 episodes, and it was not enough leading to a bad performance."

The general guide of LeRobot adds: keep the cameras fixed, always grasp in the same way, the thing must be visible, and add more variety only when the simple case works. "You should be able to do the task yourself by only looking at the camera images." This is a very good test: sit down in front of the screen, not in front of the table.

THE LAST FIVE of the 50 at other places than the first 45: the training keeps them back and measures the error on them (step 4). And go through the places in mixed order, so that the evening light does not belong to one place only.

WHY BETWEEN? Our networks of D3.5 were good up to a few centimetres beside the training. Between the places they have examples on several sides. Outside there is only one side.

THE COMMAND is called lerobot-record; the documentation has the complete line. It asks for the number of recordings and for the sentence. Keys: arrow to the right = finished, arrow to the left = record this one again.

WHAT IS RECORDED: the pictures, the angles and the sentence.

SAFETY WHILE RECORDING: the hand is at the leader and never at the robot. The follower copies every jerk, and at the start it goes to the pose of the leader at once. So both arms begin in the same pose, each on its support, and nobody is within reach of the follower.
THE NEXT PLACE OF THE LEMON: use the leader for this, too. After every recording the program gives 60 seconds (reset_time_s) in which it stores nothing and the follower still copies. If a person must reach in, for a bowl that has fallen over: arm down on its support, power disconnected, checked. An emergency stop is not enough. If the program ends because of this, continue with --resume=true.
AT THE END the program switches the motors off. An arm in the air falls. So every recording ends with the arm on its support.

How much time? 50 recordings of 15 seconds and 60 seconds between them: about one hour if nothing goes wrong.`,
  );
  await pic(s, A + 'D3_part2_slide17_topic6_places.png', 'The robot arm and a blue bowl on a table; five lemons with the numbers 1 to 5 mark the places', {
    key: 'Would more places be better? The next slide tries it.',
    src: `${LR()}. Picture: own computer model`,
  });

  s = D.slide(
    'Text left',
    'Many places or many repetitions?',
    [
      'Always 50 demonstrations, only their places differ. The network is the toy robot of part 1.',
      `One place: **${pl(1)}%**. Fifty places: **${pl(50)}%**.`,
      `Five against ten places: ${pl(5)} and ${pl(10)}%. The spread of the twelve trainings is much larger. We cannot tell them apart.`,
      'A real arm needs repetitions, too: every grasp is a little different. **So: some repetitions, and as many places as you can.**',
    ],
    `OUR EXPERIMENT (4 min)
The toy robot of part 1 (D3.3): a small network sees a picture of 24 × 32 pixels and a colour word and says where the hand must go. It has practised with five other robots. Now it gets 50 demonstrations of a new robot. Success: closer than 3 cm, the thing lies anywhere.

TWELVE TRAININGS for every bar: each of the six robots is the new one once, two sets of demonstrations.
1 place: mean ${TS.place_1.mean}%, from ${TS.place_1.lo} to ${TS.place_1.hi}
5 places: ${TS.place_5.mean}%, from ${TS.place_5.lo} to ${TS.place_5.hi}
10 places: ${TS.place_10.mean}%, from ${TS.place_10.lo} to ${TS.place_10.hi}
50 places: ${TS.place_50.mean}%, from ${TS.place_50.lo} to ${TS.place_50.hi}
An older version of this lecture had three trainings per bar and larger differences.

WHAT WE MAY SAY: one place is much worse than all others: its best training is worse than the worst of all the others. Fifty places are better than five on average. Five or ten: no answer from this experiment.

WHAT WE MAY NOT SAY: that a real robot has these percentages. In the toy, a repetition brings nearly nothing new, because the hand is a point and there is no grasping. On a real arm repetitions show small differences of the grasp. This is why the makers recommend ten.`,
  );
  await pic(s, A + 'D3_part2_topic6_places.png', `Four tables with lemon positions and four bars: 1 place ${pl(1)} percent, 5 places ${pl(5)}, 10 places ${pl(10)}, 50 places ${pl(50)}`, {
    key: 'Fifty recordings at one place are worth almost nothing at another place.',
    src: 'Own small networks, 12 trainings per bar. Not a real robot',
  });

  s = D.slide(
    'Title only',
    'What a good demonstration looks like',
    null,
    `A GOOD DEMONSTRATION (3 min)
The network copies everything: also your pauses, your detours and your mistakes.

CALM AND STEADY: no jerks. But also no waiting: if you stop to think, the network learns to stop there. A frequent sign: the robot freezes in front of the thing.
ALWAYS THE SAME WAY: if half of the recordings pass a vase on the left and half on the right, a network that gives the average goes through the middle (part 1, D3.2). Flow matching helps, and one clear way is still better.
VISIBLE: do the task while you look only at the camera pictures. If you cannot do it, the network cannot do it either.
COMPLETE: from the start pose on the support to the finished task, hand away from the thing, and back to the support. Then the network also learns when it is done, and the arm lies safely when the motors switch off.

WHAT ABOUT MISTAKES? One failed grasp that you repair with the leader is useful: it shows how to come back. Nobody puts the lemon back by hand while the arm is switched on. A recording that ends in a failure is useless here. Which mistakes one should record on purpose, and how a person corrects a running robot, is the subject of D5; D2.3 explains why a robot that only copies perfect runs gets lost.

Ask: "Who should record?" The person who is patient. And at least two people, if two people will use it later.`,
  );
  rows(
    s,
    [
      ['Calm', 'no jerks, and no pauses: a pause is copied like everything else', X.S],
      ['One way', 'always pass the cup on the same side, grasp the lemon in the same way', X.T],
      ['Visible', 'you can do the task if you look **only** at the camera pictures', X.A],
      ['Complete', 'from the support, until the hand is away from the bowl and back on the support', X.OK],
      ['Repairs allowed', 'the lemon slips, you grasp again **with the leader**: this shows how to come back', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.82,
    0.12,
    2.7,
    { f1: 20, f2: 18 },
  );
  keyCard(s, 'The network copies everything, also your pauses and detours.', 0.6, 6.05, 12.13, 0.6, 18);

  s = D.slide(
    'Title only',
    'Step 3, look at your recordings',
    null,
    `LOOK (3 min)
It is tempting to skip this step. It takes half an hour for 50 recordings, and it is the cheapest half hour of the project.

LeRobot has a program that shows a recording: the pictures of both cameras and the curves of all angles. For recordings that are public there is also a page in the browser.

WHAT ONE FINDS: a camera that was moved in the middle of the afternoon. One recording with the wrong sentence. Three seconds of waiting at the beginning. A recording in which the person pressed the key too early. Two cameras exchanged.

NUMBERS that help: length of every recording (one that is three times as long is suspicious), the smallest and largest value of every angle, and the places of the lemon as points on a sheet of paper. If the points lie in one corner, record again.

DELETE bad ones. 45 good recordings are better than 50 with five bad ones. This is experience, we have no measurement for it.

WRITE DOWN which ones you deleted, and why.`,
  );
  [
    ['See', X.S, ['Is the lemon in both pictures?', 'Did a camera move?', 'Is it bright enough?']],
    ['Movement', X.T, ['Long pauses?', 'Jerks in the curves?', 'Three times as long as the others?']],
    ['Set', X.A, ['The same sentence everywhere?', 'Places spread over the table?', 'Light and other things changed?']],
  ].forEach(([t, col, list], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.4, 3.91, 0.7, col, { fs: 21 });
    list.forEach((q, j) => {
      D.card(s, x, 2.25 + j * 1.0, 3.91, 0.88);
      D.txt(s, q, { x: x + 0.2, y: 2.25 + j * 1.0, w: 3.55, h: 0.88, fontSize: 18, valign: 'middle' });
    });
  });
  keyCard(s, 'Look at all of them. Delete the bad ones, and write down which and why.', 0.6, 5.45, 12.13, 0.85, 20);

  s = D.slide(
    'Text left',
    'A test without a network: replay',
    [
      'Put the lemon back exactly where it lay in one recording. Let the arm repeat this recording, **without any network**.',
      '**It works:** arm, cables and recording are fine.',
      '**It does not work:** no network can repair this. Look for a loose gear, a wrong calibration or a wrong unit.',
      'A replay sees no hand: **nobody within reach**, free table, limits.',
    ],
    `REPLAY (2 min)
The command is lerobot-replay with the name of the data set and the number of the recording. The arm goes through the recorded angles one after the other.

WHAT IT TESTS: the way from the numbers to the movement. If the lemon lies at the old place and the arm grasps beside it, then the same numbers no longer give the same movement. A mechanical reason (loose screw, slipped gear) or a new calibration.

WHAT IT DOES NOT TEST: seeing. The arm does not look at all.

SAFETY: the arm moves without looking and without knowing whether something has changed. So the slide "The first trial" holds already here: nobody within reach, free table, limits switched on, one person outside the reach at the switch, the first time without the lemon.
BEFORE THE START: put the lemon to its place while the power of the arm is disconnected. Lay the arm on its support, as at the start of the recording, because the program sends the first recorded pose at once. Without max_relative_target there is no limit at all.
AT THE END the motors switch off, and an arm that is not on its support falls.
BEFORE A REPAIR (screw, gear, calibration): arm down on its support, power disconnected, checked. An emergency stop is not enough.
ONLY RECORDINGS OF YOUR OWN ARM. Numbers of another arm, or numbers that a network made, need checks first (D3.G16).

THIS IS A GENERAL METHOD: divide the chain and test one part alone. We use it again on the slide "Where to look first".`,
  );
  D.code(
    s,
    `lerobot-replay \\
  --robot.type=so101_follower \\
  --robot.port=/dev/ttyACM0 \\
  --robot.id=my_arm \\
  --robot.max_relative_target=5 \\
  --dataset.repo_id=\${HF_USER}/lemon_DATE \\
  --dataset.episode=0   # which recording`,
    5.7,
    1.4,
    7.03,
    2.5,
    15,
  );
  {
    const y = 4.15;
    box(s, 'Recording', null, 5.7, y, 1.95, 0.8, X.S, { fs: 17 });
    box(s, 'no network', null, 8.24, y, 1.95, 0.8, X.LT, { fs: 17, color: X.G });
    box(s, 'Arm', null, 10.78, y, 1.95, 0.8, X.A, { fs: 17 });
    D.line(s, 7.69, y + 0.4, 8.2, y + 0.4, { arrow: true, w: 3, color: X.INK });
    D.line(s, 10.23, y + 0.4, 10.74, y + 0.4, { arrow: true, w: 3, color: X.INK });
  }
  keyCard(s, 'Test the parts one by one, first the arm, then the network.', 5.7, 5.2, 7.03, 0.85, 18);
  src(s, `${LR(' 0.7.1')}. Not run by us`, 5.7, 6.25, 7.03);

  s = D.slide(
    'Text left',
    'Step 4, train: one command',
    [
      'The program loads the finished model, reads your recordings and changes the action expert.',
      '**rename_map:** which of your cameras is number 1, which is number 2.',
      '**eval_split:** keeps one tenth of the recordings back, the last five of 50. Without it all are used.',
      '**batch_size:** how many moments it looks at before every small change. **steps:** how many changes.',
    ],
    `TRAINING (3 min)
The command is the one of the LeRobot documentation of SmolVLA (read on 27 December 2026, version 0.7.1), with our names for the data set. We did not run it.

HF_USER is your name at Hugging Face, where model and data are stored. The recordings get the date added to their name ("lemon_20261227_101500"); use the complete name.

NEW compared with older recipes: the line rename_map. The model smolvla_base expects the names camera1, camera2 and camera3. If your cameras are called top and wrist, you must say which is which. The same line is needed when the robot runs. Without it the program stops with an error.

THREE OPTIONS THAT ARE EASY TO FORGET (read in the program of version 0.7.1): eval_split is 0, eval_steps is 0 and save_freq is 20,000 if you do not set them. So without them no recording is kept back, no error is measured on other recordings, and the network is saved only at the end. With this command five of 50 are kept back, their error is measured every 1,000 steps, and four versions are saved (D3.G14).

THE LAST FIVE are the ones that are kept back, in the order of the recording. So record these five at other places than the first 45. If they show a place that the network already knows, the error looks too small.

batch_size: not enough memory on the graphics card? Take a smaller number.

TIME: about 4 hours on one A100 for 20,000 steps, says the documentation. Another page of LeRobot recommends to count passes through the data (5 to 10) instead of steps. The next slide calculates it.

WHICH NUMBER OF STEPS IS RIGHT? The documentation says: try. The loss alone does not tell you, as we shall see in two slides.

THE COMMAND UPLOADS YOUR MODEL to Hugging Face at the end. If you do not want this, add --policy.push_to_hub=false; for the recordings the option is --dataset.push_to_hub=false. Think of it before you film a kitchen with people in it. Without the upload you run the model from the folder outputs/train/lemon/checkpoints/last/pretrained_model.

COMMANDS CHANGE. Look at the present page before you type.`,
  );
  D.code(
    s,
    `lerobot-train \\
  --policy.path=lerobot/smolvla_base \\
  --policy.repo_id=\${HF_USER}/lemon_model \\
  --dataset.repo_id=\${HF_USER}/lemon_DATE \\
  --rename_map='{
    "observation.images.top":
      "observation.images.camera1",
    "observation.images.wrist":
      "observation.images.camera2"}' \\
  --dataset.eval_split=0.1 --eval_steps=1000 \\
  --batch_size=64 --steps=20000 --save_freq=5000 \\
  --policy.device=cuda \\
  --output_dir=outputs/train/lemon`,
    5.7,
    1.35,
    7.03,
    4.25,
    14.5,
  );
  keyCard(s, 'About 4 hours on a large graphics card. At the end it **uploads** the model. To avoid this: --policy.push_to_hub=false', 5.7, 5.68, 7.03, 0.75, 15.5);
  src(s, `${LR(' 0.7.1')}. Not run by us`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'How often does it see each picture?',
    [
      'Five of the 50 recordings are kept back. The other 45, of 15 seconds with 30 pictures per second: **20,250 moments**.',
      '20,000 steps with 64 moments each: **1.28 million**.',
      'So the network sees every moment about **63 times**.',
      'That is a lot of repetition. More steps do not bring new places, new light or new things. **Only new recordings do.**',
    ],
    `A SMALL CALCULATION (2 min)
45 × 15 × 30 = 20,250. 20,000 × 64 = 1,280,000. Divided: 63.2. With all 50 recordings in the training it would be 22,500 moments and 56.9 times.

THE TWO PAGES of the LeRobot documentation differ. The page of SmolVLA recommends 20,000 steps; the page about hardware says that such models are usually ready after 5 to 10 passes. For our data 10 passes would be 202,500 moments, about 3,200 steps with a batch of 64: less than one hour instead of four. Which one is right for your task, only a test shows. The command saves the model every 5,000 steps (save_freq), so you can compare (D3.G14).

IN THE PAPER the authors trained 200,000 steps for the real tasks and wrote that far fewer steps gave nearly the same result.

Ask: "What do you do if the robot fails at a new place: train longer or record more?" Record. The 63 repetitions already show everything that is in the pictures.`,
  );
  [
    ['20,250', 'moments in 45 recordings', X.S],
    ['1.28 million', 'moments seen in the training', X.T],
    ['63 times', 'every moment is seen', X.A],
  ].forEach(([n, t, col], i) => big(s, 5.7, 1.4 + i * 1.35, 7.03, n, t, col, 1.2));
  formula(s, 'D3_part2_eq_pass', 'steps × batch size, divided by the moments', 5.7, 5.45, 7.03, 1.05, { fs: 22, split: 4.0, size: 16 });

  s = D.slide(
    'Text left',
    'A small error is not yet success',
    [
      'The program shows the **loss**: how far the answers are from your recordings.',
      `In our toy it falls to almost zero. For 50 pictures that it never saw, the error stays at ${last(TS.loss).other_cm.toFixed(1)} cm.`,
      `Success at any place: ${r0(TS.loss[3].success)}% after 100 steps, ${r0(last(TS.loss).success)}% after 1,500.`,
      'The network knows its 25 recordings by heart. **Keep some recordings back** and measure the error on them.',
    ],
    `LOSS AND SUCCESS (4 min)
The toy robot with 25 demonstrations, 12 trainings, 1,500 steps.
Error on the 25 recordings (mean of the two coordinates): ${TS.loss[0].train_cm} cm at the start, ${TS.loss[3].train_cm} cm after 100 steps, ${last(TS.loss).train_cm} cm at the end.
Error on 50 other pictures of the same robot: ${TS.loss[0].other_cm} cm, ${TS.loss[3].other_cm} cm, ${last(TS.loss).other_cm} cm.
Success (closer than 3 cm, anywhere): ${TS.loss[0].success}%, ${TS.loss[3].success}%, ${last(TS.loss).success}%. Lowest and highest of the 12 at the end: ${last(TS.loss).lo} and ${last(TS.loss).hi}%.

So between step 100 and step 1,500 the violet curve still falls to a tenth of its value and below, and the success grows by a few points only.

WITH MORE DEMONSTRATIONS (part 1, same protocol, 400 steps): 25 give ${r0(T1.A_25.mean)}%, 50 give ${r0(T1.A_50.mean)}%, 200 give ${r0(T1.A_200.mean)}%.

KEEP SOME BACK: with the command of the slide before, the last five of the 50 recordings are not used for the training (eval_split=0.1). The error on them shows whether the network can do more than repeat. It is still not a success rate: it compares single answers and does not see how small errors add up on the way (D2.3). The last word has the robot.

THE USUAL NAMES: training loss, validation loss, overfitting (D0).`,
  );
  await pic(s, A + 'D3_part2_topic6_recorded.png', 'Two curves over the steps of the training: the error on the 25 recordings falls to almost zero, the error on 50 other pictures stays at 3.4 cm', {
    key: 'Do not stop at the violet curve. Look at pictures that the network has not seen.',
    src: 'Own small networks, mean of 12 trainings',
  });
  D.deeper(s, 'D3.G14', 'When do you stop?');

  s = D.slide(
    'Text left',
    'Step 5, run it',
    [
      'The robot, the cameras, the sentence and the **rename_map** must be the same as in the training.',
      '**task:** letter by letter the sentence of the recordings.',
      '**max_relative_target** limits each step: here 5° for a joint, 5 of 100 parts for the gripper. Without it there is no limit.',
      '**duration:** the run ends after 30 seconds. Then the arm **moves once more**, back to its start pose, and the motors switch off.',
    ],
    `RUN (3 min)
The command follows the documentation of SmolVLA in LeRobot 0.7.1, read on 27 December 2026. The program is called lerobot-rollout. We did not run it.

max_relative_target is a setting of the robot, not of the network. It limits the distance between the place where a joint is now and the place to which it is sent. The value is None if you do not set it, so there is no limit. THE UNIT: with the usual settings of this arm (use_degrees is true) the five joints use degrees. The gripper always has its own scale from 0 (closed) to 100 (open), so there 5 means 5 of these 100 parts, not 5 degrees. The value 5 is our suggestion for a first trial. Too small a limit makes the arm lag behind.
IT PROTECTS NO PERSON. With 30 commands per second, 5 degrees each time are still up to 150 degrees per second.

WHAT HAPPENS AT THE END (read in the program of version 0.7.1): after the 30 seconds, and also after Ctrl+C, the arm goes back to the pose that it had at the start. This takes 3 seconds, in a straight line for every joint and without looking. Then the motors switch off and the arm sinks. So start with the arm lying on its support, and nobody reaches in when the time is over.

A LARGE NETWORK ON A SLOW COMPUTER: add --inference.type=rtc. This is the real-time chunking of D3.5.

TO COUNT trials: --strategy.type=episodic with a number of episodes records every trial, so that you can look at the failures later. CAREFUL: between two episodes this program holds the arm at its start pose with the motors ON. This is no moment to put the lemon back by hand. With --strategy.type=base and one run for each trial the power can be disconnected in between.

ANOTHER COMPUTER can do the thinking: the documentation has a page about "remote inference". Then D3.7 matters: what does the arm do while it waits?`,
  );
  D.code(
    s,
    `lerobot-rollout --strategy.type=base \\
  --policy.path=\${HF_USER}/lemon_model \\
  --robot.type=so101_follower \\
  --robot.port=/dev/ttyACM0 \\
  --robot.id=my_arm \\
  --robot.max_relative_target=5 \\
  --robot.cameras="{ top: {...}, wrist: {...} }" \\
  --rename_map='{...}' \\
  --task="Put the lemon into the blue bowl" \\
  --duration=30`,
    5.7,
    1.35,
    7.03,
    3.85,
    14,
  );
  keyCard(s, 'Start with the arm on its support. Nobody within reach, also when the 30 seconds are over (next slide).', 5.7, 5.35, 7.03, 0.85, 17);
  src(s, `${LR(' 0.7.1')}. Shortened, not run by us`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Title only',
    'The first trial: nobody within reach',
    null,
    `SAFETY (3 min)
A network can give any answer. Nobody planned its movements, and nobody can list them.

DISTANCE: while a network moves a real arm, nobody is within its reach, also not with a hand, a tool or a camera. Nothing in reach can break or hurt. Glasses.
SWITCH: a real switch that cuts the power of the motors, in the hand of a person who stands outside the reach and only watches. Test it before the first run, with the arm on its support, because without power the arm falls. The switch is an additional measure and replaces no distance: a person reacts too late for a quick jerk.
LIMITS: small steps per command, low speed, low torque. Limits belong into the program between network and motors, or into the motors themselves, not into the network. They protect the lemon, the table and the arm. A program of our own protects no person (box in the chapter of part 1). A low speed or a small force alone does not, either.
BETWEEN TWO TRIALS somebody puts the lemon back. This is the moment in which people get hurt, because everybody thinks that the robot has finished. So every time: arm down on its support, power disconnected, checked. An emergency stop is not enough. Then the lemon. Then everybody goes out of reach, and the power comes back last.
AIR FIRST: run it above an empty table. Does the hand go to where the lemon would be? Do the joints move the right way? Then with a soft thing, then with the lemon, and with the glass bowl never.
WRITE every trial down from the first one on, also the bad ones.

THIS LIST IS FOR A SMALL ARM ON A TABLE. A larger robot, or one near other people, needs a risk assessment (E3).`,
  );
  rows(
    s,
    [
      ['Distance', 'nobody within reach, no hand and no tool. Nothing there that can break. Glasses on', X.A],
      ['A switch', 'one person outside the reach can cut the power. It replaces no distance. The arm then falls', X.S],
      ['Limits', 'small steps, low speed, low torque. They protect the lemon and the arm, **no person**', X.T],
      ['Between trials', 'arm on its support, power disconnected, checked. **Then** put the lemon back', X.A],
      ['Air first', 'empty table, then something soft, then the lemon. Write down every trial', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.85,
    0.12,
    2.3,
    { f1: 20, f2: 18 },
  );
  keyCard(s, 'No person has planned the movements of a network. The protection must hold for **every** answer.', 0.6, 6.17, 12.13, 0.6, 18);

  s = D.slide(
    'Title only',
    'It does not work: where to look first',
    null,
    `ORDER OF THE SEARCH (3 min)
Go from left to right. Every question takes a few minutes and rules out one part. Whoever touches the arm, the cameras or the lemon for this: arm down on its support, power disconnected, checked.

1 REPLAY fails: the arm. Calibration, screws, units (degrees or radians, the scale of another data set).
2 THE CAMERA PICTURE of today beside one of the recordings: same view, same brightness, same order of cameras?
3 THE SAME SENTENCE, the same rename_map, the right version of the model?
4 A PLACE OF THE TRAINING: put the lemon exactly to one of the recorded places. If it works there and not elsewhere, the network has learned the places: record more places.
5 ONLY NOW the network: more recordings, then other settings.

Ask: "Why is the training at the end?" Because it takes hours, and because the reasons before it are much more frequent, as far as reports of users show. We have no statistics.

THIS IS THE SAME IDEA as in every other technical search: begin with the simple parts and change one thing at a time.`,
  );
  [
    ['1', 'Replay', 'Does the arm repeat a recording?', X.S],
    ['2', 'Picture', 'Does the camera see what it saw then?', X.S],
    ['3', 'Command', 'Same sentence, same camera names?', X.T],
    ['4', 'Old place', 'Does it work where you recorded?', X.T],
    ['5', 'Network', 'Only now: more recordings, new training', X.A],
  ].forEach(([n, t, q, col], i) => {
    const x = 0.6 + i * 2.46;
    box(s, t, null, x, 1.6, 2.2, 0.85, col, { fs: 20 });
    if (i < 4) D.line(s, x + 2.22, 2.02, x + 2.44, 2.02, { arrow: true, w: 2.5, color: X.INK });
    D.card(s, x, 2.6, 2.2, 1.7);
    D.txt(s, q, { x: x + 0.15, y: 2.6, w: 1.92, h: 1.7, fontSize: 18, valign: 'middle', align: 'center' });
  });
  D.line(s, 0.6, 4.65, 12.73, 4.65, { arrow: true, w: 3, color: X.G });
  D.txt(s, 'takes minutes', { x: 0.6, y: 4.75, w: 4, h: 0.35, fontSize: 16, color: X.G });
  D.txt(s, 'takes hours', { x: 8.73, y: 4.75, w: 4, h: 0.35, fontSize: 16, color: X.G, align: 'right' });
  keyCard(s, 'Begin on the left. Change **one** thing, try again, write it down.', 0.6, 5.4, 12.13, 0.85, 20);

  s = D.slide(
    'Title only',
    'What you see, and what it may mean',
    null,
    `SIGNS (3 min)
A table for the wall. Each line is a first guess, no proof. Go through it with the four causes of D3.5.

BESIDE, ALWAYS THE SAME: a constant error points to the camera or the calibration, not to the network.
BESIDE, TO THE USUAL PLACE: shortcut.
FREEZES in front of the thing: pauses in the recordings, or the network waits for a picture that never comes.
JERKS at regular times: the change from one chunk to the next. Count: if it jerks every 50 movements, this is it. Try --inference.type=rtc.
RIGHT DIRECTION, MUCH TOO FAR: the numbers have another unit or another scale than in the training.
ALWAYS A LITTLE BEHIND, or the gripper closes too early or too late: old picture, or pictures and angles with different time stamps. Compare the times in a recording: does the curve of the gripper fit to the picture?
GOOD AT NOON, BAD IN THE EVENING: light. Record in the evening, too, and use a lamp.
THE SAME WHATEVER YOU SAY: all recordings had one sentence. This is no fault if you need only one task.

Every line is one of the tests in the matrix of D3.9.`,
  );
  D.table(
    s,
    [
      ['What you see', 'It may be', 'Try this first'],
      ['beside, always by the same amount', 'camera moved, calibration', 'replay; compare the pictures'],
      ['goes to the usual place', 'the easiest rule', 'record at more places'],
      ['stops in front of the thing', 'pauses in the recordings', 'cut or delete these recordings'],
      ['right direction, much too far', 'other units or another scale', 'replay; degrees or radians?'],
      ['a jerk at regular times', 'two chunks do not fit', '--inference.type=rtc'],
      ['good at noon, bad in the evening', 'light', 'a lamp; evening recordings'],
      ['does the same whatever you say', 'only one sentence in the training', 'a second task, a second sentence'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 3.7, 4.13], fs: 17, rowH: [0.46, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'First guesses, no proof. Change one thing at a time.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 17, bold: true });

  s = D.slide(
    'Title only',
    'No arm? Three ways to try it',
    null,
    `WITHOUT AN ARM (2 min)
THIS COURSE: the exercise of today needs only Webots. The three networks were trained with the same idea in small.
DATA OF OTHERS: the data set of the SmolVLA paper, lerobot/svla_so100_pickplace, is public: 50 recordings, five places, ten each. One can look at every recording in the browser, and train with it. The documentation uses it as its example. Without the arm one can calculate the error on recordings that were kept back, but no success rate.
SIMULATION: LeRobot can train and test in simulated worlds such as LIBERO and Meta-World. There one gets success rates, for the simulation.

LICENCES: every data set has its own licence. Read it before you publish something that was trained with it.

FOR A THESIS: "How many places does SmolVLA need in LIBERO?" can be answered with one graphics card and without a robot.`,
  );
  [
    ['This week', X.S, 'The exercise: three networks, one simulated arm. Only Webots.'],
    ['Recordings of others', X.T, 'Look at 50 real recordings in the browser, and train with them.'],
    ['A simulated arm', X.A, 'LeRobot trains and tests in LIBERO and Meta-World. Needs a graphics card.'],
  ].forEach(([t, col, q], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.5, 3.91, 0.8, col, { fs: 20 });
    D.card(s, x, 2.45, 3.91, 2.0);
    D.txt(s, q, { x: x + 0.25, y: 2.45, w: 3.45, h: 2.0, fontSize: 19, valign: 'middle' });
  });
  keyCard(s, 'Without an arm you can measure errors, and success in a simulation. Success on a real table needs a real table.', 0.6, 4.75, 12.13, 0.95, 19);
  src(s, `${LR()}. LIBERO: ${cites('liu2023')}. Meta-World: ${cites('yu2020')}`, 0.6, 5.95);

  // ════════════════ D3.7
  D.section('D3.7 Slow and fast', 'D3.7');
  s = opener(
    'D3.7',
    'How can a slow network steer a fast hand?',
    ['A large network understands the sentence, but it needs time. A hand must react at once. The work is divided.'],
    'About 27 minutes',
    `Transition slide (1 min).
The large wheel turns slowly and gives the direction. The small wheel turns quickly and follows every change. Below: the slow curve is the plan, the fast one is the movement around it.

The idea in five words: slow chooses, fast follows. (This is the one figure of speech of this lecture that we keep: "chooses" and "follows" are jobs of two programs.)

It is an old idea. Every robot in this course has it: a planner that runs once per second, a controller that runs 1,000 times per second (A6, C6). New is that both parts are networks, and that they are trained together.`,
  );
  await D.fit(s, G + 'D3_part2_slide25_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a large slow gear labelled “slow: what?” turns a small fast one labelled “fast: how?”');

  s = D.slide(
    'Title only',
    'Two jobs, two speeds',
    null,
    `TWO JOBS (3 min)
Read the table by columns.

THE LEFT JOB: read a sentence, find the blue bowl, decide what comes next. This needs a large network with knowledge from the web. It changes rarely: the sentence stays the same for the whole task.
THE RIGHT JOB: keep the hand above a cup that moves, react when the lemon slips. This needs little knowledge, but fresh pictures and angles.

ONE NETWORK FOR BOTH is possible: π0 and SmolVLA do it with chunks. But the arm is without a look during a chunk (D3.5).

THE NAMES "System 2" for the slow and "System 1" for the fast part are taken from the book "Thinking, Fast and Slow" by the psychologist Daniel Kahneman (2011): slow, careful thinking, and fast, automatic reactions. It is a comparison. It does not say that a network thinks like a person.

THE RATES are typical values: 1 to 10 answers per second for a large network, 50 to 200 commands per second for an arm. Below that, the controllers in the motors run even faster (A4).`,
  );
  D.table(
    s,
    [
      ['', 'Slow part', 'Fast part'],
      ['**Job**', 'reads the sentence, finds the things, chooses the next step', 'moves the hand, follows, corrects'],
      ['**Needs**', 'much knowledge: words, things, places', 'fresh pictures and angles'],
      ['**Size**', 'billions of parameters', 'millions'],
      ['**Answers per second**', 'about 1 to 10', 'about 50 to 200'],
      ['**Often called**', 'System 2', 'System 1'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.7, 4.9, 4.53], fs: 18, rowH: [0.48, 0.78, 0.66, 0.6, 0.6, 0.6] },
  );
  keyCard(s, 'The names come from psychology. They are a comparison: a network does not think like a person.', 0.6, 5.45, 12.13, 0.8, 18);
  src(s, `Names: ${cites('kahneman2011')}. Rates: typical values, see the slide “Who builds robots like this?”`, 0.6, 6.45);

  s = D.slide(
    'Text left',
    'Slow chooses, fast follows',
    [
      'Two cups move. The sentence says which one the hand should follow. It changes in the middle.',
      '**Only slow:** knows the right cup, but its answer comes once per second and is 0.4 s old.',
      '**Only fast:** sees the whole table and takes the nearest cup at once. It does not know the sentence.',
      '**Both:** the slow part says which cup and where, the fast part keeps the hand above it.',
    ],
    `THE EXPERIMENT (4 min)
Our own simulation, seen from above. No network: two simple programs with the speeds of a slow and a fast network. The hand moves at most 80 cm/s.

SLOW PART: a picture every second. Its answer ("the blue cup, at this place") arrives 0.4 s later.
FAST PART: a camera at the hand, 50 looks per second. It sees only what is near (14 cm).
ONLY FAST: here we are generous and let its camera see the whole table. It goes to the nearest cup. With 14 cm it would do a little worse, ${r0(CA.dual.fast_14cm.mean)} instead of ${r0(CA.dual.fast.mean)}% of the time.
BOTH: the slow part hands over two things, which cup and where it was. This brings the hand near the cup. The fast part takes over from there, and follows only the cup that was named.

The yellow ring marks the right cup. Below stands whether the hand is above it (closer than 2.5 cm).

WATCH the moment when the sentence changes: "only fast" stays at the wrong cup, for good.

Ask before the next slide: "How much of the time will each robot be above the right cup?" Write three guesses on the board.

The animation shows one of 200 random examples, a typical one.`,
  );
  await pic(s, G + 'D3_part2_slide27_topic7_dual.gif', 'Animation in three parts: the violet hand trails behind, the orange hand stays at the wrong cup, the teal hand follows the right cup', {
    key: '**Guess:** for how much of the time is each hand above the right cup?',
    src: 'Own simulation, one of 200 random examples',
  });

  s = D.slide(
    'Text left',
    'Together they are better than each alone',
    [
      `**Only slow:** ${du('slow')}%. The answer is right and too old: the cup has moved on.`,
      `**Only fast:** ${du('fast')}%. It follows well, but half of the time the wrong cup.`,
      `**Both:** ${du('both')}%.`,
      'What is missing to 100%? The time to go from one cup to the other, and the 0.4 s to 1.4 s until the new sentence reaches the hand.',
    ],
    `THE RESULT (3 min)
200 random movements of the cups. Share of the time with the hand above the right cup, mean, and in brackets the values between which 90% of the examples lie:
only slow: ${CA.dual.slow.mean}% (${CA.dual.slow.p5} to ${CA.dual.slow.p95})
only fast: ${CA.dual.fast.mean}% (${CA.dual.fast.p5} to ${CA.dual.fast.p95}); with a camera that sees only 14 cm ${CA.dual.fast_14cm.mean}%
both: ${CA.dual.both.mean}% (${CA.dual.both.p5} to ${CA.dual.both.p95})
An older version of this lecture showed one example only (4, 50, 81%).

WHY HALF for "only fast"? The sentence names one cup in the first half and the other one in the second half, and the fast part stays at one of them.

WHY 0.4 TO 1.4 s? The new sentence must wait for the next picture of the slow part (0 to 1 s), and then 0.4 s for the answer.

IS THE SLOW PART USELESS? Alone nearly, for a cup that moves. For a cup that stands still it would be enough. The faster the world, the more important is the fast part.

THIS IS A SIMPLE MODEL. It shows the division of work and says nothing about a certain robot.`,
  );
  bar(s, ['Only slow', 'Only fast', 'Both together'], [['Share of the time', [du('slow'), du('fast'), du('both')], 'a']], 5.7, 1.3, 7.03, 4.0, {
    hi: 90,
    f: '0"%"',
    cf: 17,
    df: 20,
    cols: [HX.t, HX.a, HX.s],
    title: 'Share of the time above the right cup, mean of 200 examples',
    alt: `Bar chart: only slow ${du('slow')} percent, only fast ${du('fast')}, both ${du('both')}`,
  });
  keyCard(s, 'The slow part has the knowledge, the fast part has the fresh picture.', 5.7, 5.45, 7.03, 0.9, 18);
  src(s, 'Own simulation', 5.7, 6.5, 7.03);

  {
    const ks = ['0.0', '0.1', '0.2', '0.4', '0.8'];
    s = D.slide(
      'Text left',
      'More answers do not make them younger',
      [
        'Two numbers are often mixed up:',
        '**Rate:** how many answers per second.',
        '**Delay:** how old the picture is when its answer arrives.',
        `We let the slow part answer 10 times per second instead of once. Alone it reaches ${r0(CA.dual_period['0.1'][0].mean)}% instead of ${r0(CA.dual_period['1.0'][0].mean)}%: still too old.`,
        'With a shorter delay it gets much better, as the picture shows.',
      ],
      `RATE AND DELAY (4 min)
A comparison: a newspaper that comes ten times a day, but always with the news of last week.

HOW CAN THE RATE BE HIGH AND THE DELAY LONG? Several computers work on different pictures at the same time, or one works like an assembly line. Every 0.1 s an answer comes out, and each one took 0.4 s.

THE NUMBERS, ten answers per second, share of the time above the right cup:
delay ${ks.map((k) => `${k} s: slow alone ${r0(CA.dual_delay[k][0].mean)}%, both ${r0(CA.dual_delay[k][1].mean)}%`).join('; ')}.
With a delay of 0.4 s and one answer per second: alone ${r0(CA.dual_period['1.0'][0].mean)}%, both ${r0(CA.dual_period['1.0'][1].mean)}%.

READ THE CHART: the orange curve falls quickly. The teal one falls slowly: the fast part repairs what the delay costs, as long as the cup is not lost.

WHAT TO ASK a seller who says "our model runs at 30 Hz": "How old is the picture when the arm moves?" The useful answer is in milliseconds, not in hertz.

Formula and the case in which the cup jumps away: D3.G15.`,
    );
    H.lines(
      s,
      ks.map(Number),
      [
        ['slow and fast together', ks.map((k) => CA.dual_delay[k][1].mean), 's'],
        ['only slow', ks.map((k) => CA.dual_delay[k][0].mean), 'a'],
      ],
      5.7,
      1.3,
      7.03,
      3.95,
      { xu: 0.2, xf: '0.0', lo: 0, hi: 100, unit: 25, fmt: '0"%"', xt: 'Delay of the slow part (s), always ten answers per second', title: 'Share of the time above the right cup', alt: 'Line chart: with growing delay the slow part alone falls from 69 to 2 percent; both together fall from 90 to 69 percent' },
    );
    keyCard(s, 'Ask for the **age of the picture** in milliseconds, not only for answers per second.', 5.7, 5.4, 7.03, 0.95, 18);
    src(s, 'Own simulation, 200 examples per point', 5.7, 6.5, 7.03);
    D.deeper(s, 'D3.G15', 'Age, rate and delay');
  }

  s = D.slide(
    'Title only',
    'What does the slow part say to the fast one?',
    null,
    `THE INTERFACE (3 min)
"Interface" means: what is handed over from one part to the other. Go through the four lines with the lemon.

WORDS: "grasp the lemon". A person can read along and check it. But words are coarse: where exactly, how hard?
POINTS: a place in the picture or in metres. Can be drawn into the picture and checked. Works well for grasping and putting down, badly for wiping or folding.
A PICTURE OF THE GOAL: "make it look like this". Contains many details. Expensive to calculate, and it can be wrong (D3.8).
HIDDEN NUMBERS: a list of some hundred numbers that both networks have agreed on during the training. Carries most, and no person can read it. GR00T N1 and Helix work this way.

THE TRADE: the more a person can check, the less fits through. In a factory one may prefer words and points, because one has to explain every stop.

C6 (who decides what?) and E3 (safety) return to the question of checking.`,
  );
  D.table(
    s,
    [
      ['It hands over', 'Example', 'Good', 'Bad'],
      ['**Words**', '“grasp the lemon”', 'a person can read it', 'coarse: where, how hard?'],
      ['**A point**', '21 cm in front, 8 cm to the left', 'can be drawn and checked', 'not enough for folding'],
      ['**A picture**', 'how it should look', 'many details', 'much calculation'],
      ['**Hidden numbers**', 'a list with some hundred numbers', 'carries most, learned together', 'no person can read it'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.5, 3.5, 3.2, 2.93], fs: 18, rowH: [0.5, 0.85, 0.85, 0.85, 0.85] },
  );
  keyCard(s, 'A person can check words and points by reading them. Hidden numbers carry more, and cannot be read.', 0.6, 5.55, 12.13, 0.85, 20);

  s = D.slide(
    'Title only',
    'Who builds robots like this? December 2026',
    null,
    `EXAMPLES (3 min)
All values are statements of the makers, read in December 2026.

GR00T N1 (NVIDIA, March 2025): the slow part is a vision-language model with 10 answers per second on a graphics card, the fast part writes 120 movements per second. Both are trained together.
HELIX 02 (Figure, January 2026): three levels. The slowest part reads the scene and the sentence (no rate given on the page). The middle one gives angles for the whole body 200 times per second. The fastest one is small (10 million parameters) and works 1,000 times per second for balance and contact. The page shows a dishwasher being emptied and filled for four minutes and gives no number of trials.
GEMINI ROBOTICS 2 (Google DeepMind, July 2026): one model for reasoning ("ER") plans and talks; a second one, a VLA, moves. The page gives no rates.
A CLASSICAL ROBOT (this course): planner, controller, motor. The same pattern without a network, since decades.

Ask: "What is really new?" The parts are networks, and what they hand over was learned.

Names and numbers of this slide will be out of date first. The pattern will not.`,
  );
  D.table(
    s,
    [
      ['Robot model', 'Slow part', 'Fast part', 'Handed over'],
      ['**GR00T N1**, NVIDIA, 2025', '10 answers per second', '120 movements per second', 'hidden numbers'],
      ['**Helix 02**, Figure, 2026', 'reads scene and sentence', '200 per second; a third part 1,000', 'hidden numbers'],
      ['**Gemini Robotics 2**, Google, 2026', 'a model that plans', 'a VLA that moves', 'instructions'],
      ['**A classical robot** (A6, C6)', 'planner, about 1 per second', 'controller, 100 to 1,000', 'a path'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 3.0, 3.4, 2.13], fs: 17, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  keyCard(s, 'The pattern is old. New is that both parts are networks and learned together what they hand over.', 0.6, 5.4, 12.13, 0.85, 19);
  src(s, `Statements of the makers: ${cites('nvidia2025gr00t', 'figure2026', 'deepmind2026')}`, 0.6, 6.5);

  s = D.slide(
    'Title only',
    'Where does each part run?',
    null,
    `WHERE? (3 min)
Three places. The question is always: what happens to the robot if the connection breaks?

ON THE ROBOT: safe against a lost connection. Limits: weight, heat, battery (D4).
NEARBY: a computer with a graphics card in the same room, connected by cable or good radio. A few milliseconds more. LeRobot calls this "remote inference": the arm keeps a store of movements and asks for new ones in time.
DATA CENTRE: the largest models. The way there and back takes tens of milliseconds, sometimes much more, and nobody promises a limit.

THE RULE: the fast part runs on the robot, and so do the limits and the time limits of our own program. The slow part may be elsewhere, if the robot can wait for it.

NOT THE PROTECTION OF PEOPLE: the limits of our program protect things. People are protected by distance or a fence, or by functions of the maker that were built and tested for this (E3). The emergency stop must work without our program and without the network.

ASK ABOUT THE PICTURES, too: a data centre receives pictures of a kitchen or a hospital. E3 and E6 deal with this.

D4.4 explains what a deadline is and how one measures the longest delay, not the mean.`,
  );
  [
    ['On the robot', X.S, 'a few ms', 'fast part, limits, time limits', 'weight, heat, battery'],
    ['A computer nearby', X.T, 'some ms more', 'large network, cable or good radio', 'the robot is tied to the room'],
    ['Data centre', X.A, 'tens of ms, sometimes seconds', 'the largest models, planning', 'connection may break; who sees the pictures?'],
  ].forEach(([t, col, d, g_, b_], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.4, 3.91, 0.75, col, { fs: 20 });
    [
      ['Way there and back', d],
      ['Good for', g_],
      ['Problem', b_],
    ].forEach(([h, q], j) => {
      D.card(s, x, 2.28 + j * 1.05, 3.91, 0.95);
      D.txt(s, h, { x: x + 0.2, y: 2.33 + j * 1.05, w: 3.5, h: 0.28, fontSize: 14, color: X.G });
      D.txt(s, q, { x: x + 0.2, y: 2.6 + j * 1.05, w: 3.55, h: 0.6, fontSize: 16.5, valign: 'middle' });
    });
  });
  keyCard(s, 'Fast part and limits belong **on the robot**. They protect things. Distance protects people (E3).', 0.6, 5.65, 12.13, 0.85, 20);

  s = D.slide(
    'Title only',
    'What if the slow part says nothing?',
    null,
    `SILENCE (3 min)
The connection breaks, the graphics card is busy, the program has crashed. The fast part gets no new goal. What should it do?

Ask first. The usual first answer is "stop". Then: "The arm holds a cup of hot tea. Should the motors be switched off?" The right answer depends on the arm, the load and the place. Also "hold" and "go on slowly" can be wrong, for example if a person is clamped. It must be decided before, by a person.

EVERY GOAL GETS A TIME: "valid for 2 seconds". The fast part checks the age of its goal in every cycle. Nobody has to notice the break: the goal simply becomes too old.

THREE LEVELS: first slow down and go on for a short time, then hold the position, then go to a safe pose or put the thing down. "Hold" is not "switch off": without power many arms fall.

TEST IT, in this order. First in simulation or without motors: let the slow part stop sending. Then on the real arm: nothing in the hand, nobody and nothing within reach, limits switched on, one person outside the reach at the switch that cuts the power, and stop the PROGRAM that sends the goals. Do not pull cables of the arm itself: a missing motor cable or power cable is another failure, and the arm falls. For a larger robot the instructions of the maker and the risk assessment decide (E3). LeRobot, for example, refreshes the last target while it waits for new movements.

C6.6 and E3.6 explain time limits and safe states.`,
  );
  {
    [
      ['Goal is fresh', 'younger than 0.5 s', 'work as usual', X.OK],
      ['Goal is old', '0.5 to 2 s', 'slow down', X.P],
      ['Goal is too old', 'more than 2 s', 'hold the position', X.A],
      ['Still nothing', 'after 10 s', 'put the thing down, go to the safe pose, call a person', X.DK],
    ].forEach(([t, w, q, col], i) => {
      const x = 0.6 + i * 3.08;
      box(s, t, w, x, 1.5, 2.85, 1.0, col, { fs: 19, fs2: 16 });
      D.card(s, x, 2.65, 2.85, 1.6);
      D.txt(s, q, { x: x + 0.18, y: 2.65, w: 2.5, h: 1.6, fontSize: 18, valign: 'middle', align: 'center' });
      if (i < 3) D.line(s, x + 2.87, 2.0, x + 3.06, 2.0, { arrow: true, w: 2.5, color: X.INK });
    });
  }
  keyCard(s, 'Every goal needs a time limit. **A person decides before the start** what happens when it is over.', 0.6, 4.55, 12.13, 0.95, 20);
  D.txt(s, 'Times and reactions are examples: they depend on the arm and the load. An arm without power falls. Try the silence in simulation first, then with an empty hand and **nobody within reach**.', { x: 0.6, y: 5.75, w: 12.1, h: 0.7, fontSize: 17 });

  // ════════════════ D3.8
  D.section('D3.8 World models', 'D3.8');
  s = opener(
    'D3.8',
    'Can a robot calculate what will happen?',
    ['Before you push a glass you know that it may fall. A **world model** gives a robot a part of this ability.'],
    'About 32 minutes',
    `Transition slide (1 min).
Many throws are calculated (violet). One of them hits the ring. Only this one is carried out (orange).

THE QUESTION: how can a robot try something without doing it? It needs a model that tells what would happen.

D2.8 showed a robot that learns a model of its own leg and plans with it. Today: things that are pushed, and pictures.`,
  );
  await D.fit(s, G + 'D3_part2_slide32_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: many imagined throws in violet, one real throw in orange that hits the ring');

  s = D.slide(
    'Title only',
    'A world model answers: what if?',
    null,
    `DEFINITION (3 min)
A world model gets the present state and a possible movement. It answers with the next state. "State" can be a few numbers (place and angle of a block), a picture, or a list of inner numbers.

TWO QUESTIONS, two networks:
- a VLA answers "What shall I do?"
- a world model answers "What happens if I do this?"
The second one does not choose. To act, one needs in addition a search: ask it about many movements and take the best one.

Ask: "Where do you use such a model yourself?" Parking a car, throwing a ball of paper into the basket, carrying a full cup.

THE NAME became popular with a paper by Ha and Schmidhuber (2018). The idea is older: a formula that says how far a robot on wheels gets when its wheels turn a little (B1.1) also answers "what if?", only it was written down by people.

The formula is read from right to left: the function f gets the state and the action and gives the next state.`,
  );
  box(s, 'State now', 'where the cup stands', 0.6, 1.5, 3.2, 1.15, X.S, { fs: 21, fs2: 16 });
  box(s, 'Movement', '“push 5 cm to the right”', 0.6, 2.95, 3.2, 1.15, X.A, { fs: 21, fs2: 16 });
  box(s, 'World model', 'learned from examples', 4.95, 2.2, 3.4, 1.2, X.T, { fs: 23, fs2: 16 });
  box(s, 'State afterwards', '“the cup stands 5 cm further”', 9.5, 2.2, 3.23, 1.2, X.INK, { fs: 20, fs2: 15 });
  D.line(s, 3.84, 2.07, 4.9, 2.6, { arrow: true, w: 3, color: X.INK });
  D.line(s, 3.84, 3.52, 4.9, 3.0, { arrow: true, w: 3, color: X.INK });
  D.line(s, 8.4, 2.8, 9.45, 2.8, { arrow: true, w: 3, color: X.INK });
  formula(s, 'D3_part2_eq_wm', 'f is the world model', 0.6, 4.45, 12.13, 0.95, { fs: 26, split: 8.6, size: 18 });
  keyCard(s, 'A VLA answers “what shall I do?” A world model answers “**what happens if** I do this?” It does not choose.', 0.6, 5.65, 12.13, 0.85, 19);
  src(s, `The name: ${cites('ha2018')}`, 0.6, 6.6);

  s = D.slide(
    'Title only',
    'Is this a simulator?',
    null,
    `SIMULATOR OR WORLD MODEL (3 min)
Both calculate the future. The difference is where the rules come from.

A SIMULATOR such as Webots or MuJoCo (C2): people wrote down the laws of motion. Somebody must build every thing: shape, mass, friction. Then it also works for situations that nobody has seen.
A LEARNED WORLD MODEL: a network has seen many examples "before, movement, after". Nobody has to build the things. It is right near its examples, and can be wrong elsewhere, without a warning.

Ask: "Which would you take for a robot arm made of metal? For dough?" Metal: simulator. Dough: learned, because the laws are hard to write down.

MIXTURES are common: a simulator for the arm, a learned part for what is hard to describe, for example the gears (C2, D2.8).

The last line is the reason for the rest of this topic: a learned model must be tested like every other network.`,
  );
  D.table(
    s,
    [
      ['', 'Simulator (Webots, MuJoCo)', 'Learned world model'],
      ['**Where the rules come from**', 'people wrote them down', 'from examples: before, movement, after'],
      ['**What you must give**', 'shape, mass, friction of every thing', 'many recordings'],
      ['**Good for**', 'metal, wheels, joints', 'cloth, dough, whole pictures'],
      ['**New situation**', 'the same laws still hold', 'can be wrong, without a warning'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 4.3, 4.53], fs: 18, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  keyCard(s, 'Both answer “what if?”. The learned one is only as good as its examples, like every other network.', 0.6, 5.55, 12.13, 0.85, 19);

  s = D.slide(
    'Text left',
    'Our example: a robot learns to push',
    [
      'A finger pushes a block with the shape of an L. Where does it go, and how much does it turn?',
      'We let the finger make random pushes in a simulator and wrote down: before, push, after.',
      'A small network learned from them. Then we asked it about **new** pushes.',
      `After 30 examples it is typically ${r0(PU.one_mm['30'].mean)} mm wrong, after 1,000 only ${r0(PU.one_mm['1000'].mean)} mm.`,
    ],
    `PUSHING (3 min)
OUR EXPERIMENT in the simulator MuJoCo: a flat block in the shape of an L, about 8 cm large, on a table with friction. The finger starts 9 cm from the middle of the block, on any side, and moves in a straight line, at most until 5 cm behind the middle. Some pushes miss the block, they are examples, too. The network has two hidden layers. It predicts how far the block moves and turns, seen from the block itself.

THE CHART: median error of the place after ONE new push; mean of six trainings with different random numbers.
${['30', '100', '300', '1000', '4000'].map((k) => `${(+k).toLocaleString('en')} pushes: ${PU.one_mm[k].mean.toFixed(1)} mm (${PU.one_mm[k].lo.toFixed(1)} to ${PU.one_mm[k].hi.toFixed(1)}), ${PU.one_deg[k].mean.toFixed(1)} degrees`).join('; ')}.

TWO OBSERVATIONS
1. The first examples help most. From 1,000 to 4,000 the error falls only a little.
2. It does not go to zero. Whether the edge of the block is just hit or just missed makes a large difference, and the network smooths over such jumps.

HERE THE WORLD IS A SIMULATOR, so we know the truth exactly. With a real robot, one push takes some seconds; 1,000 pushes are many hours, and the block must come back to the middle again and again. If a person does it: arm down on its support, power disconnected, checked, every time. It is better if the robot pushes the block back itself.`,
  );
  bar(s, ['30', '100', '300', '1,000', '4,000'], [['Error (mm)', ['30', '100', '300', '1000', '4000'].map((k) => PU.one_mm[k].mean), 't']], 5.7, 1.3, 7.03, 4.3, {
    hi: 22,
    f: '0.0',
    cf: 17,
    df: 18,
    xt: 'Random pushes for the training',
    title: 'Error of the place after one new push (mm)',
    alt: 'Bar chart: 19.2 mm after 30 pushes, 10.8 after 100, 5.5 after 300, 3.4 after 1,000 and 2.9 after 4,000',
  });
  keyCard(s, 'The first hundred examples help most.', 5.7, 5.75, 7.03, 0.65, 18);
  src(s, 'Own experiment in MuJoCo, mean of six trainings, typical (median) error', 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Try in the calculation, then do one thing',
    [
      'The block shall go to the green outline. The model does not know how. It only answers “what if?”.',
      '**1 Ask:** what happens with 600 different pushes?',
      '**2 Choose:** which result is nearest to the goal?',
      '**3 Do** this one push, for real.',
      '**4 Look** where the block is now, and begin again.',
      'No demonstration was needed for this goal.',
    ],
    `PLANNING WITH A MODEL (4 min)
The first picture (and the printed one) shows the result: four pushes from the grey start to the green goal, 0.5 cm beside it.

THE LOOP: ask, choose, do, look. This is called model predictive control (C7, D2.8). New here is only that the model was learned from random pushes.

THE VIOLET OUTLINES are some of the 600 predicted results. The orange one is the best. Then the block is pushed, and one sees the difference between orange (predicted) and black (real).

NEAREST means: distance in cm plus 3 cm for every radian (57 degrees) of angle.

SUCCESS: closer than 1.5 cm and 15 degrees within eight pushes. With the model of 4,000 pushes: ${su('look_4000')}% of 100 random goals (mean of six trainings, ${suR('look_4000')}). When it succeeded, it needed 3.3 pushes on average.

ADVANTAGE: a new goal needs no new training. A network that learned from demonstrations only knows the goals of its demonstrations.
DISADVANTAGE: the robot must calculate before every movement.

Search with 600 random pushes is the simplest way. Better ways: D3.G17.`,
  );
  await pic(s, G + 'D3_part2_slide35_topic8_push.gif', 'Animation: a black block in the shape of an L is pushed four times; violet outlines show imagined results; at the end it lies on the green goal', {
    cap: 'Violet: predicted results. Orange: the best one. Black: what really happened.',
    key: 'Ask for many, do one, look, and begin again.',
    src: 'Own experiment in the simulator MuJoCo, seen from above',
  });
  D.deeper(s, 'D3.G17', 'How to search better');

  s = D.slide(
    'Text left',
    'How many futures should it try?',
    [
      'The model is the same in all bars. Only the number of pushes that it compares is different.',
      'With **one** random push per step: below 1%. The model cannot choose.',
      `With **20**: ${su('futures_20')}%. With **100**: ${su('futures_100')}%.`,
      `With **600**: ${su('look_4000')}%. The gain gets smaller, the calculation longer.`,
    ],
    `NUMBER OF FUTURES (2 min)
Let them guess before you show the bars: "How many would you try?"

MEASURED: 100 random goals, six trainings, model of 4,000 pushes, at most eight pushes per goal.
1: 2 of 600 goals, that is 0.3% (in one of the six trainings two goals were reached by chance); 5: ${su('futures_5')}%; 20: ${su('futures_20')}%; 100: ${su('futures_100')}%; 600: ${su('look_4000')}%.

WHY NOT 100%? Two likely reasons: the model has an error of some millimetres and degrees, and the search looks only one push ahead, so it can get stuck near the goal.

THE PRICE: 600 questions to this small network take a moment. A world model that calculates whole pictures needs much longer for each one, and then 600 are too many. This is one reason why such models often calculate with inner numbers instead of pictures (D3.G16).

TOO MANY FUTURES can even hurt: with many tries the search finds just those pushes for which the model is wrong in a pleasant way (D3.G17).`,
  );
  bar(s, ['1', '5', '20', '100', '600'], [['Success', ['futures_1', 'futures_5', 'futures_20', 'futures_100', 'look_4000'].map((k) => (k === 'futures_1' ? PU.success[k].mean : su(k))), 's']], 5.7, 1.3, 7.03, 4.3, {
    hi: 100,
    f: '[<1]"below 1%";0"%"',
    cf: 17,
    df: 18,
    xt: 'Pushes that the model compares before each real push',
    title: 'Goals reached within eight pushes',
    alt: 'Bar chart: below 1, then 27, 63, 80 and 85 percent for 1, 5, 20, 100 and 600 futures',
  });
  keyCard(s, 'The model answers, the search makes the plan.', 5.7, 5.75, 7.03, 0.65, 18);
  src(s, 'Own experiment, 100 goals, mean of six trainings', 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Small errors add up',
    [
      'Now the model must predict ten pushes in a row, **without looking**. Each prediction starts from the one before.',
      `After one push it is typically ${PU.dream_cm[0].mean.toFixed(1)} cm wrong. This is a good model.`,
      `After ten pushes it is **${last(PU.dream_cm).mean.toFixed(1)} cm** and ${r0(last(PU.dream_deg).mean)}° wrong.`,
      'The first small error changes where the next push hits. A long prediction can look perfectly real and be wrong.',
    ],
    `ERRORS ADD UP (3 min)
Grey and black: what really happened. Violet: what the model predicted without looking. The picture is one typical example, with its own errors written below. The numbers on the left are typical (median) errors, mean of six trainings.

FROM ONE TO TEN PUSHES: ${PU.dream_cm.map((q) => q.mean.toFixed(1)).join(', ')} cm.

IN ONE EXAMPLE it does not grow in every step. The errors of the picture are 0.2, 1.4, 4.0, 2.4, 2.2, 4.7, 6.7, 7.5, 3.9 and 4.7 cm: two errors can partly cancel. The TYPICAL error grows with the number of steps.

WHY DOES IT GROW? Two reasons. Every step adds a new error. And a block that is 5 mm elsewhere is hit at another place, so it turns in another way. D2.G13 has the inequality for this.

A GENERATED FILM has the same problem. After some seconds things change their number, their size or their place. The film still looks good, because every single picture was made to look good.

SHORT PREDICTIONS ARE GOOD ONES. Next slide: what a robot makes of this.`,
  );
  await pic(s, A + 'D3_part2_topic8_drift.png', 'Three drawings after 1, 5 and 10 pushes: the predicted outline moves further and further away from the real block', {
    key: 'The more steps nobody checks, the larger the typical error. This is called **drift**.',
    src: 'Own experiment in MuJoCo. One example; in the text: typical (median) errors',
  });

  s = D.slide(
    'Text left',
    'Look after every push',
    [
      'Same model, same goals, two robots:',
      `[[s|One looks]] after every push and plans again: **${su('look_4000')}%** reach the goal.`,
      `[[a|One does not look.]] It pushes until its own calculation says “arrived”: **${su('blind')}%**.`,
      'In the picture the second robot stops after two pushes. By its own calculation it has arrived. The block is 3 cm beside the goal.',
    ],
    `LOOK AGAIN (3 min)
MEASURED: 100 goals, six trainings. With looking: ${su('look_4000')}% (${suR('look_4000')}), without looking: ${su('blind')}% (${suR('blind')}). The blind robot stops when its own prediction is within the tolerance; it makes ${PU.pushes.blind.mean.toFixed(1)} pushes on average. It places the finger where it BELIEVES the block to be. After the first errors it hits the block at the wrong point or misses it.

IN THE PICTURE the block ends 2.9 cm and 17 degrees beside the goal.

EVEN A BAD MODEL HELPS, if one looks: with a model from only 30 random pushes the looking robot still reaches ${su('look_30')}% of the goals. The good model without looking reaches ${su('blind')}%.

THIS IS FEEDBACK, the oldest idea of this course: measure, compare, correct (A2.5, A6).

Ask: "Where did we see this today?" The second cause of D3.5 (old pictures), and the arm that looks only once per chunk.`,
  );
  await pic(s, A + 'D3_part2_topic8_blind.png', 'Two drawings: with looking the block ends 0.4 cm beside the goal after three pushes; without looking 2.9 cm beside it after two pushes', {
    key: `A poor model and a look (${su('look_30')}%) beat a good model without a look (${su('blind')}%).`,
    src: 'Own experiment, 100 goals, mean of six trainings. Picture: one example',
  });

  s = D.slide(
    'Text left',
    'Right picture, wrong force',
    [
      'Two blocks look the same. One weighs 0.2 kg, the other 2 kg.',
      'The finger pushes both slowly. They move **in almost the same way**, and the model predicts both movements well.',
      'A second network learned the **force** from the same pushes, with the light block only. It says 0.7 N.',
      'For the heavy block we typically measured 6.8 N, **ten times more**. The picture does not show it.',
    ],
    `THE PICTURE DOES NOT SHOW THE FORCE (4 min)
OUR EXPERIMENT in MuJoCo. A finger that keeps its speed (6 cm/s) pushes the block. In the simulation the finger is as strong as necessary. Two separate networks learned from the same 2,000 pushes of the light block: one predicts the movement, the other the force. The measured force of a push is the median of the force while the finger touches the block.

281 test pushes, five trainings; the numbers are medians. Error of the place: about 3 mm for both blocks, because they move in almost the same way. Force: predicted ${PU.force.runs ? '0.67' : ''} N; measured 0.68 N (light; 90% of the pushes between 0.58 and 0.84) and 6.8 N (heavy; 5.8 to 8.4). The animation shows one typical test push: predicted 0.65 N, measured 0.67 and 6.7 N.

WHY THE SAME MOVEMENT? The push is slow. The finger decides where the block goes, and friction holds it everywhere else. The weight changes mainly how hard one must push. For a block that slides steadily and straight: force = friction coefficient × weight = 0.35 × 2 kg × 9.81 m/s² = 6.9 N. Real pushes turn the block and begin and end, so the measured values lie around this one.

"ALMOST": 264 of the 281 pairs of movements differ by less than 0.1 mm. In 17 the finger just touches a corner, and they differ more, at most 1.9 mm.

WHAT HAPPENS ON A REAL ROBOT? A small arm that cannot push with 7 N stands still, although the prediction looked right. With an egg it is the other way round: the prediction looks right, and the egg breaks.

FOR A MODEL THAT CALCULATES PICTURES this is the general limit: weight, friction, tension and temperature are not in the picture. The remedy: measure the force and let the model learn it, too (B3). How: D3.G18.`,
  );
  await pic(s, G + 'D3_part2_topic8_force.gif', 'Animation: two blocks are pushed and move in the same way; the force bars show 0.7 newton for the light one and 6.7 for the heavy one', {
    key: 'A prediction can be right to the eye and wrong for the hand.',
    src: 'Own experiment in MuJoCo, five trainings. Picture: one push. In the text: median of 281 pushes',
  });
  D.deeper(s, 'D3.G18', 'Why the same movement?');

  s = D.slide(
    'Title only',
    'What world models are used for',
    null,
    `THREE USES (3 min)
1 PLANNING: like our pushing robot. V-JEPA 2 (Meta, 2025) learned from more than a million hours of video and then from less than 62 hours of robot recordings. With this a robot arm could grasp and place things in rooms it had not seen, by comparing a predicted inner picture with a goal picture. Statement of the authors.
2 MORE EXAMPLES: a video model takes a real recording as the beginning and generates other endings. For GR00T N1, NVIDIA made 827 hours of generated video from 88 hours of real recordings, about nine times as much.
3 TESTS: a model imitates the world, and one tries the robot program in it before one risks a real glass. How far one can trust this: D3.G22.

OPEN MODELS: Cosmos 3 (NVIDIA, 2026) was trained, among other things, with 61,300 hours of recordings that contain movements, as the authors say. It is free under the licence OpenMDW 1.1.

THE LAST LINE of each card is what one has to check. All three uses share one weakness: if the model is wrong, the plan, the example or the test is wrong, too.`,
  );
  [
    ['Plan', X.S, 'Ask “what if?” and take the best movement.', 'V-JEPA 2: planning with less than 62 hours of robot recordings', 'Check: look after every step'],
    ['More examples', X.T, 'Generate new films from real recordings and train with them.', 'GR00T N1: 88 hours became 827 generated hours', 'Check: is the movement possible?'],
    ['Test', X.A, 'Try the robot program in the model first.', 'Useful for a first choice between versions', 'Check: does it agree with real tests?'],
  ].forEach(([t, col, a_, b_, c_], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.4, 3.91, 0.75, col, { fs: 22 });
    [a_, b_, c_].forEach((q, j) => {
      D.card(s, x, 2.28 + j * 1.18, 3.91, 1.06);
      D.txt(s, q, { x: x + 0.2, y: 2.28 + j * 1.18, w: 3.55, h: 1.06, fontSize: 17, valign: 'middle', bold: j === 2 });
    });
  });
  keyCard(s, 'If the model is wrong, the plan, the example and the test are wrong, too.', 0.6, 5.9, 12.13, 0.6, 18);
  src(s, `Statements of the authors: ${cites('assran2025', 'nvidia2025gr00t')}`, 0.6, 6.6);
  D.deeper(s, 'D3.G16', 'How they are trained');

  s = D.slide(
    'Title only',
    'A generated film: what can be wrong?',
    null,
    `CHECKING A GENERATED FILM (3 min)
Show any generated film of a robot, or let the students find one, and use the list. Generated films look so good that one has to look for mistakes on purpose.

NUMBER: count the things in the first and in the last picture.
CONTACT: does the cup move BEFORE the hand touches it? Does the hand go through the handle?
WEIGHT: does a full bucket swing like an empty one?
CAUSE: does the film show success although the movement was wrong? We suspect that models have seen more films of successes than of failures, and that this makes happy endings more likely. This is a guess. Test it by asking for a clearly wrong movement.
FORCE: cannot be seen at all, see the slide with the two blocks.

THE BEST TEST is not looking but measuring: give the model the movement of a real recording that it has not seen, and compare its film with what really happened. This is the same as our test with new pushes.

ALSO FOR NEWSPAPER READERS: a generated film of a robot is not a proof that the robot exists or can do this.`,
  );
  D.table(
    s,
    [
      ['Look at', 'Ask', 'Typical mistake'],
      ['**Number**', 'Are there as many things as before?', 'a third cup appears'],
      ['**Contact**', 'Does it move only when it is touched?', 'the hand goes through the handle'],
      ['**Weight**', 'Does a full bucket move like a full one?', 'it swings like an empty one'],
      ['**Cause**', 'Would this movement really succeed?', 'success after a wrong grasp'],
      ['**Force**', 'Is the arm strong enough? A film cannot show it', 'it stays unnoticed'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 5.3, 4.63], fs: 18, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  keyCard(s, 'The better test: give the model the movement of a real recording, and compare its film with what happened.', 0.6, 5.6, 12.13, 0.85, 19);

  // ════════════════ D3.9
  D.section('D3.9 Testing', 'D3.9');
  s = opener(
    'D3.9',
    'How do you find out whether it works?',
    ['One film, one number, one list of winners: none of them is enough. A good test changes one thing at a time and counts often enough.'],
    'About 31 minutes',
    `Transition slide (1 min).
Three bars near the top, then the plate moves a little and two of them fall to the floor. The numbers in the animation are an example. They are similar to those of LIBERO-PRO (D3.5).

THIS IS THE SECOND HALF of the question of the newcomer: "How do I find out before I trust it?"

Part 1 (D3.4) and D2.9 prepared it: what is counted as success, how many trials, how large is the range. We use these words and add: what do you change, who tests, and how do you compare two models.`,
  );
  await D.fit(s, G + 'D3_part2_slide39_topic9_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: three bars above 95 percent; after a small change two fall to 0 and one to 38 percent');

  s = D.slide(
    'Text left',
    'A maker’s own numbers: what is missing?',
    [
      'Google DeepMind published these values for its model Gemini Robotics 2 in July 2026.',
      'The robot had **other hands** in the two groups, and the first group shows averages of several tasks. So compare only inside a group.',
      'Its charts have thin lines, too: for “screw in a bulb” from about 27 to 46%. Probably a range, but the page does not explain it.',
      '**Still open:** how many trials? Which things, which rooms? Who started them, who counted?',
    ],
    `NUMBERS OF A MAKER (3 min)
Statement of the company, blog of 30 July 2026. The model is the same in both groups ("the same model checkpoint"), the robot is Apollo 2 in both, and the hands are different.
WHOLE BODY, Inspire hands: from the table 68.4%, from the floor 45.7%, from the shelf 76.3%. Each value is an average over several tasks of one kind. The page does not say how many.
SMALL JOBS, SharpaWave hands with 22 joints: unscrew a bulb 92%, screw it in 36%, tie a bag 44%, close a bag with a zip 40%, use a dustpan 32%. Each value belongs to one single task.
So 76% and 92% may not be compared: other hands, other kind of number. Unscrew against screw in may: same hands, single tasks.

It is good that the company also shows its low values.

Ask: "Why is unscrewing so much easier than screwing in?" To screw in, one must hit the thread (tight, hidden, force). See the slide "What makes a task hard".

THE THIN LINES in the charts of the company, read by us from the pictures: table 63 to 73, floor 39 to 52, shelf 72 to 80; unscrew 85 to 95, screw in 27 to 46, tie a bag 34 to 53, zip bag 30 to 49, dustpan 24 to 41. The page does not say what they mean. If they are 95% ranges like those of the slide "How much does 8 of 10 say?", the small jobs were tested with about 100 trials each (our own estimate).

WE DO NOT SAY that the numbers are wrong. We say what one needs in order to use them.

THE PAGE HAS MORE CHARTS, for example for an arm with a simple gripper (74 to 90%). We chose the two groups with the largest differences.

A TEST OF THE MAKER is a beginning. The next step is a test by somebody else: next slides.`,
  );
  bar(s, ['pick from the shelf', 'pick from the table', 'pick from the floor'], [['Success', [76, 68, 46], 's']], 5.7, 1.3, 7.03, 1.75, {
    dir: 'bar',
    hi: 110,
    f: '0"%"',
    cf: 15,
    df: 15,
    gap: 35,
    title: 'Whole body, Inspire hands: averages of several tasks',
    alt: 'Bar chart, whole body with Inspire hands, averages: shelf 76, table 68, floor 46 percent',
  });
  bar(s, ['unscrew a bulb', 'tie a bag', 'close a zip bag', 'screw in a bulb', 'use a dustpan'], [['Success', [92, 44, 40, 36, 32], 't']], 5.7, 3.1, 7.03, 2.6, {
    dir: 'bar',
    hi: 110,
    f: '0"%"',
    cf: 15,
    df: 15,
    gap: 35,
    title: 'Fingers, SharpaWave hands: single tasks',
    alt: 'Bar chart, small jobs with SharpaWave hands, single tasks: unscrew a bulb 92, tie a bag 44, zip bag 40, screw in a bulb 36, dustpan 32 percent',
  });
  keyCard(s, 'Same hands, single tasks: from 32 to 92%. A success rate belongs to a **test**.', 5.7, 5.8, 7.03, 0.65, 17);
  src(s, `${cites('deepmind2026')}, rounded, December 2026`, 5.7, 6.57, 7.03);

  s = D.slide(
    'Title only',
    'Three places to test',
    null,
    `THREE KINDS OF TESTS (3 min)
SIMULATION: cheap, exactly repeatable, thousands of trials. But it is not the real world, and models may be trained for exactly this test.
OWN TABLE: the real task. But the person who built the robot also starts the trials and counts. Without bad intention, one puts the lemon where it usually works.
OTHERS, BLIND: people in other laboratories try two models. They do not know which one is which. RoboArena (Atreya et al., 2025) works this way: seven universities, their own tables, their own tasks.

"BLIND" comes from medicine: neither the patient nor the doctor knows who gets the real medicine.

IN WHICH ORDER? First simulation, to throw out what clearly does not work. Then your own table. Then others.

FOR A STUDENT PROJECT the third column is possible, too: another group tests your robot, and a coin decides which version runs. Nobody tells them.`,
  );
  D.table(
    s,
    [
      ['', 'Simulation', 'Your own table', 'Others, blind'],
      ['**Trials**', 'thousands', '20 to 100', 'hundreds, by many'],
      ['**Good**', 'exactly repeatable, nothing breaks', 'the real task', 'no wish for a certain result'],
      ['**Bad**', 'contact, light and things differ from reality', 'you hope for success', 'much work, tasks differ'],
      ['**Use it to**', 'throw out what clearly fails', 'decide for your task', 'compare models'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.8, 3.6, 3.2, 3.53], fs: 18, rowH: [0.5, 0.65, 0.9, 0.9, 0.8] },
  );
  keyCard(s, '**Blind** means: the person who counts does not know which model is running.', 0.6, 5.4, 12.13, 0.8, 20);
  src(s, `Example of a blind test: RoboArena, ${cites('atreya2025')}`, 0.6, 6.4);
  D.deeper(s, 'D3.G22', 'Simulation and reality');

  s = D.slide(
    'Text left',
    'When all have 98%, the test is too easy',
    [
      'On LIBERO, four recent models report 97.1, 97.9, about 98 and 98.6%.',
      'Is the last one the best? The values differ by 1.5 points only, and each group measured its own model.',
      '**RoboLab-120** is harder. π0 and π0.5 have more than 90% in the usual test of LIBERO. Here they have 5 and 28%.',
      'A useful test is neither too easy nor too hard.',
    ],
    `TOO EASY (3 min)
LIBERO values: from the survey by Kadam and Parsa (November 2026), statements of the authors of OpenVLA-OFT, Qwen-VLA, X-VLA and SimVLA. Three groups reached this without any training on other robots. So the test can no longer show whether such training helps.

ROBOLAB-120 (NVIDIA, list of 7 December 2026): 120 tasks in simulation, mostly 1,200 trials per model. We show five of the models in the list. The first one, silos-0, has 1,070 of 1,200. It is a system in which a language model steers, not a VLA. Some systems of this kind think for about half a minute between two looks.

WHY CAN WE SAY "HARDER"? Because π0 and π0.5 were tested with both. For the LIBERO values see the slide about LIBERO-PRO (D3.5). The other models of the two lists are different ones.

EVERY TEST GETS OLD: as soon as it is well known, models are trained for it. The economist's rule: a measure that becomes a goal stops being a good measure (named after Charles Goodhart).

THE NUMBERS OF THIS SLIDE will change every month. The pattern stays: first a test is hard, then many train for it, then it is too easy.`,
  );
  bar(s, ['silos-0', 'Cosmos3-Nano (CamUVA)', 'Cosmos3-Nano (policy)', 'π0.5', 'π0'], [['Success', [89, 67, 37, 28, 5], 't']], 5.7, 1.3, 7.03, 3.95, {
    dir: 'bar',
    hi: 105,
    f: '0"%"',
    cf: 15,
    df: 16,
    title: 'RoboLab-120, five entries of the list, 7 December 2026',
    alt: 'Bar chart of five models: 89, 67, 37, 28 and 5 percent',
  });
  keyCard(s, 'If all are at the top, a test can no longer tell them apart.', 5.7, 5.4, 7.03, 0.75, 18);
  src(s, `Simulation. ${cites('kadam2026', 'robolab2026')}. Statements of the authors`, 5.7, 6.3, 7.03);

  // ranges
  {
    s = D.slide(
      'Text left',
      'How much does “8 of 10” say?',
      [
        'The line shows which true success rates fit to the result. The five lower results are all 80%.',
        '**8 of 10:** something between 49 and 94%.',
        '**80 of 100:** between 71 and 87%.',
        'Four times as many trials make the range about half as wide.',
        'And **1 of 1**? Between 21 and 100%, if this one trial was fixed before.',
      ],
      `RANGES (3 min)
The range is the Wilson interval with 95%: if one makes many such tests, about 95 of 100 of these ranges contain the true value. Formula: D3.G20; more in B2.G25.

VALUES: 8 of 10: ${CA.wilson['8/10'].map(r0).join(' to ')}%; 16 of 20: ${CA.wilson['16/20'].map(r0).join(' to ')}; 40 of 50: ${CA.wilson['40/50'].map(r0).join(' to ')}; 80 of 100: ${CA.wilson['80/100'].map(r0).join(' to ')}; 400 of 500: ${CA.wilson['400/500'].map(r0).join(' to ')}. 1 of 1: ${CA.wilson['1/1'].map(r0).join(' to ')}. 20 of 20: ${CA.wilson['20/20'].map(r0).join(' to ')}.

A QUICK RULE for values in the middle: plus and minus 1 divided by the square root of the number of trials. 100 trials: plus and minus 10 points. 25 trials: 20 points.

THE RANGE covers only chance. It does not cover that the test was too easy, that the lemon always lay in the light, or that somebody counted generously.

1 OF 1 AND FILMS: the range holds only if the trial was fixed before it began. A film that somebody chose from many tries gives no rate at all. It shows that the thing is possible.

20 OF 20 is not 100%: a robot that fails in 10% of the cases gets 20 of 20 in 12% of all tests.

Ask: "How would you report your own result?" "16 of 20, that is 80% (58 to 92)."`,
    );
    const W = [
      ['1 of 1', '1/1', 100],
      ['8 of 10', '8/10', 80],
      ['16 of 20', '16/20', 80],
      ['40 of 50', '40/50', 80],
      ['80 of 100', '80/100', 80],
      ['400 of 500', '400/500', 80],
    ];
    const X0 = 7.3,
      X1 = 12.35,
      Y = 1.95,
      st = 0.56;
    const f = (p) => X0 + ((X1 - X0) * p) / 100;
    D.card(s, 5.7, 1.3, 7.03, 4.45);
    D.txt(s, 'True success rates that fit (95%)', { x: 5.9, y: 1.38, w: 6.6, h: 0.35, fontSize: 16, bold: true });
    [0, 25, 50, 75, 100].forEach((p) => {
      D.line(s, f(p), Y - 0.05, f(p), Y + st * 6 - 0.02, { w: 1, color: X.L });
      D.txt(s, p + '%', { x: f(p) - 0.45, y: Y + st * 6, w: 0.9, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
    });
    W.forEach(([t, k, m], i) => {
      const [lo, hi] = CA.wilson[k],
        y = Y + st * i + 0.25,
        col = i ? X.S : X.A;
      D.txt(s, t, { x: 5.9, y: y - 0.2, w: 1.35, h: 0.4, fontSize: 16, bold: true, valign: 'middle' });
      s.addShape(S.roundRect, { x: f(lo), y: y - 0.08, w: f(hi) - f(lo), h: 0.16, rectRadius: 0.08, fill: { color: col }, line: { type: 'none' }, objectName: 'Range', altText: `${t}: ${r0(lo)} to ${r0(hi)} percent` });
      s.addShape(S.ellipse, { x: f(m) - 0.13, y: y - 0.13, w: 0.26, h: 0.26, fill: { color: X.W }, line: { color: X.INK, width: 2.5 }, objectName: 'Result' });
    });
    keyCard(s, 'One success also fits a robot that fails three times out of four.', 5.7, 5.87, 7.03, 0.65, 17);
    src(s, `Wilson interval: ${cites('brown2001interval')}`, 5.7, 6.6, 7.03);
    D.deeper(s, 'D3.G20', 'How many trials?');
  }

  s = D.slide(
    'Text left',
    'The worse robot often wins a short test',
    [
      'Robot B succeeds in 80% of all tries, robot A in 70%. Nobody knows this. We test both.',
      `With 5 or 10 tries each, the **worse** one is ahead in about ${r0(CA.worse_wins['10'][0])} of 100 tests.`,
      `With 100 tries it still happens in ${r0(CA.worse_wins['100'][0])} of 100.`,
      'To show a difference of ten points one needs about 300 tries **for each** robot. For 60 against 80%, about 90 are enough.',
    ],
    `COMPARING TWO (3 min)
CALCULATED exactly from the binomial distribution. In addition both are level in some tests: ${r0(CA.worse_wins['5'][1])} of 100 with 5 tries, ${r0(CA.worse_wins['10'][1])} with 10, ${r0(CA.worse_wins['20'][1])} with 20, ${r0(CA.worse_wins['50'][1])} with 50, ${r0(CA.worse_wins['100'][1])} with 100.

NUMBER OF TRIES NEEDED (each robot, 80% chance to find the difference, 5% false alarm): with Fisher's exact test 80 against 60%: ${CA.tries_needed['80-60'][1]}. 80 against 70%: ${CA.tries_needed['80-70'][1]}. 80 against 75%: ${CA.tries_needed['80-75'][1].toLocaleString('en')}. 95 against 90%: ${CA.tries_needed['95-90'][1]}. A simple formula for the first plan gives ${CA.tries_needed['80-60'][0]}, ${CA.tries_needed['80-70'][0]}, ${CA.tries_needed['80-75'][0].toLocaleString('en')} and ${CA.tries_needed['95-90'][0]} (D2.G23, D3.G20).

HOW TO DECIDE WITH REAL NUMBERS: not with the overlap of the two ranges. Two ranges can overlap although the difference is real (an example is in D3.G20). Ask how often two equally good robots would show such a difference or a larger one (D2.9). For 8 of 10 against 6 of 10 this is 63% of the cases: chance explains it easily.

WHAT TO DO if 300 tries are too many? Compare both robots in the SAME situations (next slide): this removes a part of the chance, because easy and hard scenes are the same for both. Or look for larger differences. Or write: "We cannot tell them apart."

"WE CANNOT TELL THEM APART" is not "they are equal". With more tries a difference might appear.

DO NOT STOP when your favourite is ahead: who looks after every ten tries and stops at the first "significant" difference gets a false alarm in 19% instead of 5% of the tests (D3.G20).`,
  );
  bar(s, ['5', '10', '20', '50', '100 tries each'], [['Worse one ahead', ['5', '10', '20', '50', '100'].map((k) => r0(CA.worse_wins[k][0])), 'a']], 5.7, 1.3, 7.03, 4.1, {
    hi: 28,
    f: '0"%"',
    cf: 16,
    df: 18,
    title: 'How often the worse robot is ahead (70% against 80%)',
    alt: 'Bar chart: 23, 22, 18, 10 and 4 percent for 5, 10, 20, 50 and 100 tries each',
  });
  keyCard(s, 'Test the **difference**, not the overlap of two ranges. If chance explains it easily, write: **“We cannot tell them apart.”**', 5.7, 5.5, 7.03, 0.95, 18);
  src(s, 'Own calculation, independent tries', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A fairer comparison: blind pairs',
    [
      'Both robots do the **same** task in the **same** scene, one after the other. A coin decides who begins.',
      'A person who does not know their names says which one did it better.',
      'A calculation like the one for chess players turns many such pairs into an order.',
      'In our example with six invented models the order still changes after 50 pairs.',
    ],
    `BLIND PAIRS (4 min)
ROBOARENA (Atreya et al., CoRL 2025): seven universities, seven models, 612 comparisons in pairs, 4,284 single trials in total. The person at the robot does not know which model runs. The authors write that about 100 comparisons already give a good order for their models.

OUR ANIMATION: six invented models K to Q with known strength. In every step two of them meet. The bars are the estimated strengths. In this example the order is wrong before 100 pairs and right after 100 and 200.
In 1,000 repeats the best model was found after 50 pairs in ${r0(CA.pairs['50'].best)}%, after 100 in ${r0(CA.pairs['100'].best)}%, after 400 in ${r0(CA.pairs['400'].best)}% of the cases. The complete order was right after 100 pairs in ${r0(CA.pairs['100'].all_right)}%.

WHY PAIRS? If the light is bad, it is bad for both. What both have in common falls out of the comparison.

IF BOTH ARE EQUALLY GOOD in a pair, the judge may say so. In our example a coin decides then.

WHAT IS LOST: the list says who is better, not how good. "First of six" may still mean 30% success.

IN A STUDENT PROJECT: 20 pairs, a coin, a friend who counts. If the new version wins 15 of 20 decided pairs, this would be rare for two equal versions (about 4% of such tests). 14 of 20 would not be enough (12%). The formula: D3.G21.`,
  );
  await pic(s, G + 'D3_part2_slide44_topic9_arena.gif', 'Animation: bars of six models K to Q change their order while the number of comparisons grows to 200', {
    key: 'Same task, same scene, a coin, and a judge who does not know the names.',
    src: `Own example with invented models. Method: ${cites('atreya2025', 'bradley1952')}`,
  });
  D.deeper(s, 'D3.G21', 'From pairs to a list');

  s = D.slide(
    'Title only',
    'Change one thing at a time',
    null,
    `THE MATRIX (3 min)
This is the most useful tool of D3.9. Rows: what you change. Columns: the models or versions. In every field: number of successes and number of trials.

THE FIRST ROW is the usual test. If it fails, you need not go on.
THEN one change per row. Not two: otherwise you do not know which one it was.
WHERE DO THE ROWS COME FROM? From the list of D3.5 (what was always the same in the recordings), and from the place where the robot will work.
A LAST ROW, if there is time: everything at once, as on a real evening. It is often worse than every single row.

THE VALUES in the table are invented. In the exercise you make such a table yourself, with real networks.

THE WORD NEEDS SPECIAL CARE. You can test it only in a scene with BOTH fruits, and you need a row with the same scenes and the old sentence. Then the two rows differ only in the word. And write down WHICH fruit the robot took: "no success" can mean the lemon, or nothing at all.

READING: version 2 copes better with a lemon that moves and with an orange beside it. Read the last two rows together. Old sentence: version 1 takes the lemon 8 times and the orange 7 times, version 2 the lemon 17 times. New sentence: the lemon 9 and 16 times. The word changes almost nothing, so nothing shows that they use it. The 7 successes of version 1 are no proof: it took the orange just as often when nobody asked for it. Usual test, light and camera: the two values are too close, we cannot tell the versions apart there.

SHUFFLE THE ORDER of all trials, if you can. Otherwise the last row is also the one with the warm motors and the evening light.

A MEAN over all rows hides this. If your customer never says "the orange", version 2 may be good enough for him.`,
  );
  D.table(
    s,
    [
      ['What we change', 'Version 1', 'Version 2', 'What it tells us'],
      ['**nothing** (the usual test)', '19 of 20', '18 of 20', 'both work'],
      ['**place** of the lemon', '**3 of 20**', '17 of 20', 'version 1 has learned a place'],
      ['**light:** a lamp in the evening', '15 of 20', '16 of 20', 'perhaps a small loss for both'],
      ['**camera** turned by 5°', '**6 of 20**', '**8 of 20**', 'both suffer'],
      ['**one more thing:** an orange', '**8 of 20**', '17 of 20', 'version 1 takes the orange in 7 trials'],
      ['same scenes, **word** “the orange”', '**7 of 20**', '**1 of 20**', 'they take the lemon 9 and 16 times, as before'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 1.6, 1.6, 4.73], fs: 18, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  keyCard(s, 'One row, one change. The mean of all rows would hide what matters: **where** it fails.', 0.6, 5.65, 12.13, 0.8, 19);
  src(s, 'Invented example: two versions of the lemon robot. In the exercise you measure such a table', 0.6, 6.55);

  s = D.slide(
    'Title only',
    'Not every failure is the same',
    null,
    `KINDS OF FAILURES (2 min)
Two robots with 80% can be very different. One stops and asks for help. The other throws the glass from the table.

WRITE DOWN for every failure what happened, in a few words, and put it into one of three groups:
HARMLESS: nothing is broken, the robot notices it and can try again.
NEEDS A PERSON: somebody must come and tidy up, after the power is disconnected.
DANGEROUS: something breaks, or somebody could be hurt. One single event of this kind stops the test. First find out why.

ALSO COUNT how often a person had to help during a "success". A trial in which a hand pushed the lemon a little is not a success.

THE RATE OF DANGEROUS EVENTS cannot be measured with 20 trials: a robot that has an accident in 14% of its trials gets through 20 trials without one in 5% of all such tests. So zero of 20 still fits rates up to about 14% (the quick rule of D2.9, 3 divided by the number of trials, gives 15%; the range on both sides by Wilson ends at 16%). People are protected by distance or a fence, or by functions of the maker that were built and tested for this, after a risk assessment (E3). A low speed or a small force alone protects nobody.

BEFORE SOMEBODY TIDIES UP, also for the lemon under the table: arm down on its support, power disconnected, checked. An emergency stop is not enough.

WHICH FAILURES should one record and train with? This is the subject of D5.`,
  );
  [
    ['Harmless', X.S, '“It missed the lemon and tried again.”', 'Count it. A second try may solve it.'],
    ['Needs a person', X.P, '“The lemon rolled under the table.”', 'Count it. **Power off first,** then the lemon.'],
    ['Dangerous', X.A, '“It swept the glass from the table.”', 'Stop the test. Find the reason first.'],
  ].forEach(([t, col, q, w], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.45, 3.91, 0.8, col, { fs: 21, color: col === X.P ? X.INK : X.W });
    D.card(s, x, 2.4, 3.91, 1.2);
    D.txt(s, q, { x: x + 0.2, y: 2.4, w: 3.55, h: 1.2, fontSize: 18, valign: 'middle' });
    D.card(s, x, 3.72, 3.91, 1.1);
    D.txt(s, w, { x: x + 0.2, y: 3.72, w: 3.55, h: 1.1, fontSize: 18, bold: true, valign: 'middle' });
  });
  keyCard(s, 'Zero accidents in 20 trials still fit a robot that has one in every seven trials. **Safety cannot be shown by a few trials.**', 0.6, 5.1, 12.13, 1.0, 19);
  D.txt(s, 'People are protected by distance or a fence, or by tested functions of the maker (E3). Low speed alone protects nobody.', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 17 });

  s = D.slide(
    'Title only',
    'Eight questions for every success rate',
    null,
    `EIGHT QUESTIONS (3 min)
For your notebook. Take a film or a page of a company, and let groups of two look for the answers for five minutes (not counted here). Usually three or four of the eight have an answer.

1 to 4 are about the test, 5 to 8 about the counting.

2 "Were these things in the training?" is the most important one after this lecture: a test with the things and places of the training measures memory.
5 WHO: the maker, or somebody else? Blind?
6 HOW FAST: many films run at four times the speed. It is often written very small.
7 HELP: did a person steer or repair (teleoperation)?
8 WHAT HAPPENED when it failed?

HAVE A LOOK at your own report with the same questions.

A PAPER THAT ANSWERS ALL EIGHT deserves more trust than one with a higher number.`,
  );
  {
    const Q = [
      ['1', 'Which task, in which words?'],
      ['2', 'Were these things and places in the training?'],
      ['3', 'What was changed on purpose?'],
      ['4', 'When was it a success? Decided before?'],
      ['5', 'Who tested, and who counted? Blind?'],
      ['6', 'How many trials? With which range?'],
      ['7', 'How fast, and did a person help?'],
      ['8', 'What happened when it failed?'],
    ];
    Q.forEach(([n, q], i) => {
      const x = 0.6 + (i % 2) * 6.18,
        y = 1.4 + Math.floor(i / 2) * 1.02,
        col = i < 4 ? X.S : X.A;
      D.card(s, x, y, 5.95, 0.9);
      D.dot(s, x + 0.18, y + 0.18, 0.54, col, n, { fs: 18 });
      D.txt(s, q, { x: x + 0.95, y, w: 4.85, h: 0.9, fontSize: 18.5, valign: 'middle' });
    });
  }
  keyCard(s, 'If the answer to number 2 is “yes”, the test may have measured only memory.', 0.6, 5.7, 12.13, 0.8, 20);
  src(s, `More detailed advice for robot tests: ${cites('kressgazit2024')}`, 0.6, 6.6);

  s = D.slide(
    'Title only',
    'Your own test, before you trust it',
    null,
    `YOUR OWN TEST (3 min)
This is the answer to "How do I find out before I trust it?"

1 WRITE the sentence of success and the list of what will change in your kitchen.
2 DRAW the places by chance: throw a die for the row and the column of a grid on the table. If you choose the place yourself, you choose the easy ones.
3 USUAL TEST: 20 trials. If it has less than 16 successes, stop and improve. (The limit is our proposal: choose your own one before you begin, and one for every row of the matrix. Where a failure is expensive, ask for more.)
4 MATRIX: 5 changes, 20 trials each. That is 100 trials. With the 20 trials of step 3 this makes 120. Between two trials somebody puts things back, and for this the arm lies on its support and its power is disconnected. With two minutes per trial: four hours (our estimate), so two afternoons. Shuffle the order of the 100 trials if you can, because the light changes and the motors get warm.
5 REPORT: "16 of 20 (58 to 92%)" for each row, with a word about the failures, the version of the model and the date.
6 AFTER EVERY CHANGE of the model, the camera or the software: again. At least the usual test.

ALL RUNS follow the slide "The first trial" of D3.6, also the last one. A robot that succeeded 119 times can still give any answer the next time.

20 TRIALS PER ROW show large effects such as 100 against 30%. They do not show whether 80 or 85% is better.

If two versions are to be compared: same places for both, a coin for the order, somebody else counts.`,
  );
  rows(
    s,
    [
      ['1  Write', 'the sentence of success, and what will change in your kitchen', X.T],
      ['2  Draw', 'the places by chance: a grid on the table and a die', X.S],
      ['3  Usual test', '20 trials. Less than 16 successes: stop here and improve', X.A],
      ['4  Matrix', 'five changes, one per row, 20 trials each, in mixed order', X.A],
      ['5  Report', '“16 of 20 (58 to 92%)” for every row, the failures in words, version and date', X.OK],
      ['6  Again', 'after every change of model, camera or program', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.68,
    0.09,
    2.5,
    { f1: 19, f2: 17.5 },
  );
  keyCard(s, '120 trials, about four hours, **power off** whenever somebody puts things back. It is tested in **your** kitchen.', 0.6, 6.05, 12.13, 0.65, 19);

  // ════════════════ exercise
  D.section('Exercise and summary', '');
  s = D.slide(
    'Text left',
    'This week in simulation: three networks for sale',
    [
      'Three invented companies sell you a network for your arm: “Press the red block.” Each says: 100% success.',
      'The networks are real. They are small, trained for this exercise, and they get pictures from a simulated camera.',
      'You have 20 trials for each test, and six ready tests. Which network do you buy?',
      'You need Webots, no graphics card and no internet. Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (2 min)
Files: D3_2_honest_test.zip, world worlds/honest_test.wbt, program controllers/buyer/buyer.py. The settings stand at the top of the program, and the control panel in the browser has the same ones.

WHAT EACH SETTING DOES
- NETWORKS: which networks are tested, "ABC" or only "C".
- TESTS: a list of tests, for example ["standard"] or ["moved", "word"].
- TRIALS: trials for every test and every network. All networks get the same scenes.
- CLOSE: an answer closer than this to the middle of the named block is a success.
- SCENES (not on the slide): the number of the first scene. Another number gives other places of the blocks.
- OWN_LIGHT, OWN_TURN, OWN_WORD (not on the slide): only for the test "own".

THE NETWORK gets a picture of 32 × 24 pixels and one word, and answers with a place. The arm presses there. A trial is a success if the answer is closer than CLOSE to the middle of the right block.

WHAT IS SIMPLIFIED: the program compares the answer of the network with the place of the block. The arm only shows it, and it cannot leave its own range. Nobody measures where the finger is. No forces, no grasping. The networks have about 4,600 parameters; SmolVLA has 450 million.

HOW LONG: one run of 20 trials with all three networks needs less than a minute in the fast mode.

THE FILM shows A and C with blocks that lie anywhere, as at the beginning of the lecture. It does not show B.

ON A REAL ROBOT the program would send positions to an arm. Then the slide "The first trial" of D3.6 holds: nobody within reach, and between two trials arm down on its support, power disconnected, checked.`,
  );
  await D.fit(s, G + 'D3_part2_slide48_simulation_test.gif', 5.7, 1.35, 7.03, 3.18, 'Recording from the simulation: an arm presses blocks on a table; circles show the answers of networks A and C');
  D.code(
    s,
    `NETWORKS = "ABC"        # which networks\nTESTS = ["standard"]    # which tests\nTRIALS = 20             # trials per test\nCLOSE = 15              # success if error < 15 mm`,
    5.7,
    4.7,
    7.03,
    1.55,
    15,
  );
  src(s, 'Recorded in Webots R2027a. In the film the blocks lie anywhere (test “moved”)', 5.7, 6.4, 7.03);

  // FIGURE D3_part2_exercise_panel_first.png | D3/D3_shared_panel_pictures.py D3_2
  s = D.slide(
    'Text left',
    'The control panel: guess first, then open the world',
    [
      '**1.** Write down your guesses (next slide). **The first run starts by itself** as soon as the world is open.',
      '**2.** Open **worlds/honest_test.wbt** in Webots. The control panel opens in your browser.',
      '**3.** Open an experiment, choose your answer, press **Run**.',
      '**4.** A target shows how far from the named block the answers are. Bars show the success of each test, with its range.',
      '**5.** Every run becomes a line of a table.',
    ],
    `THE CONTROL PANEL (1 min)
GUESS BEFORE YOU OPEN THE WORLD: the first run starts by itself, with the usual test. Show the next slide first and let the students write down their 18 numbers.

Then show the panel once live: open experiment 1, choose a network, press Run. The settings have the same names as in buyer.py.

IF THE PANEL DOES NOT OPEN, copy the address behind "Control panel:" from the Webots console into the browser.

THE TARGET: the grey square is the named block, the circle is the border: only marks inside it are successes. An error of exactly 15 mm would not count. Do not tell what will be seen there: the students shall find it out.

FAST, at the top of the panel, runs the simulation as quickly as the computer can. Use it for 100 trials.

WITHOUT THE PANEL: change the values at the top of buyer.py, save the file, reload the world.`,
  );
  await D.fit(s, A + 'D3_part2_exercise_panel_first.png', 5.7, 1.3, 7.03, 5.35, 'Control panel in the browser: experiment 1 asks which network you buy, offers four answers and has a Run button');

  s = D.slide(
    'Text left',
    'Six tests are ready',
    [
      '**standard:** as in the advertising.',
      '**moved:** the blocks lie anywhere.',
      '**word:** you say “blue”.',
      '**light:** a dark evening.',
      '**stranger:** an orange block is there, too.',
      '**camera:** somebody turned it by 10°.',
      'You can add your own test, for example green blocks or a very dark room.',
    ],
    `THE SIX TESTS (1 min)
The drawing shows one scene of each test from above. The yellow ring marks the block that has to be pressed.

They follow the list "What never changed can hide a shortcut" of D3.5: place, word, light, other things, camera.

THE NAMES in the drawing are the names in the program.

Let the students write down their guesses before they open the world: for each test and each network a number between 0 and 100. Then nobody can say afterwards that it was clear from the beginning.

THE OWN TEST has three settings: OWN_LIGHT, OWN_TURN and OWN_WORD, for example 0.1, 15 and "green". More ideas can be written into the function "prepare" of the program. The networks know only "red" and "blue". For every other word they get zeros, as if nobody had said anything.`,
  );
  await pic(s, A + 'D3_part2_exercise_scenes.png', 'Six drawings of a table from above, one for each test; a yellow ring marks the right block', {
    key: 'Write down your guess for each network **before you open the world**.',
    src: 'One example scene for each test, drawn from above',
  });

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `PREDICT (3 min)
Let the students write a number for each line before it runs.

DO NOT SHOW THE NEXT SLIDES before the exercise is done. They contain the results.

EXPERIMENT 1: decide now which network you would buy, and write it down. There is no right answer yet.
EXPERIMENT 3 is the matrix of D3.9. The line in the program: TESTS = ["standard", "moved", "word", "light", "stranger", "camera"]
EXPERIMENT 4 needs four runs, one for each number: TRIALS = 5, then 10, 20 and 100. The program prints a range behind every value, and in how many scenes A was right and B wrong, and the other way round. These two counts decide (sign test, D3.G20).
EXPERIMENT 5: a stricter rule for success. Think: which network has practised the usual places most?
EXPERIMENT 6: can you find something that C cannot do? Three runs: OWN_LIGHT = 0.1, then OWN_TURN = 15, then OWN_WORD = "green". Each starts from the settings as delivered.
NUMBER 7 in the panel is a task for the program: place, word, light and colours change at once. The lines stand in the README.

The settings of every line start from the program as delivered: NETWORKS = "ABC", TESTS = ["standard"], TRIALS = 20, CLOSE = 15.

IF THERE IS LITTLE TIME: 1, 2, 3 and 6.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings', 'Think first'],
      ['**1** The advertising', 'as delivered', 'All have 100%. Which one do you buy?'],
      ['**2** Two changes', 'TESTS = ["moved", "word"]', 'What did A learn, what did B learn?'],
      ['**3** The matrix', 'TESTS = the names of all six tests', 'For which customer is B good enough?'],
      ['**4** More trials', 'TESTS = ["stranger"], TRIALS = 5, then 10, 20, 100', 'When can you tell A and B apart?'],
      ['**5** A stricter rule', 'CLOSE = 8, TRIALS = 20, then 100', 'Who leads the list now? Is it the best?'],
      ['**6** Your own test', 'TESTS = ["own"]: light 0.1, turn 15, word "green"', 'Can you find something that C cannot do?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 5.2, 4.23], fs: 17, rowH: [0.48, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  keyCard(s, 'Every line starts from the settings as delivered: 20 trials, 15 mm. Number 7: your own test in the program.', 0.6, 6.15, 12.13, 0.6, 18);

  // results
  {
    s = D.slide(
      'Title only',
      'Equal in the usual test, far apart in the others',
      null,
      `RESULTS OF EXPERIMENTS 1 TO 3 (3 min)
Show this and the next slides only after the exercise.

20 trials per field, the scenes of the program as delivered. In brackets: 100 trials.
standard: A 100 (99), B 100 (100), C 100 (100)
moved: 15 (7), 100 (100), 100 (100)
word: 0 (0), 0 (0), 100 (100)
light: 0 (0), 90 (93), 100 (100)
stranger: 50 (46), 30 (43), 100 (100)
camera: 55 (55), 20 (15), 80 (69)

With ten other sets of 20 scenes: moved A 5 to 15%, light B 85 to 100%, stranger A 40 to 80 and B 40 to 60, camera A 50 to 85, B 10 to 35, C 60 to 85. All other fields stayed the same.

WHY 15% AND NOT 0 for A in "moved"? The blocks lie anywhere, and now and then the red one lies near its usual place. There A is right.
WHY IS A GOOD WITH THE TURNED CAMERA? The blocks stand at their usual places in this test. A answers with a place near the usual one, although the picture is turned. It is right for the wrong reason. In the same 100 scenes A was right and B wrong 42 times, the other way round 2 times.
WHY 0% IN THE DARK for A? Its answer depends a little on the brightness of the whole picture, and it had seen only one brightness.

WHICH ONE DO YOU BUY? It depends on the customer. B is enough for a customer who always wants the red block, has normal light, no orange things on the table and a camera that nobody can touch. C copes with the most changes, but it has limits, too (experiment 6). A only for a place where nothing ever moves.
Let two students play customers. Before they see the numbers each writes: what can change at my place, how many successes of 20 I need in each of these tests, what a failure costs me. "I buy none of them" is a good answer, too.

HOW LARGE IS THE CHANCE? The ranges for 20 trials are wide, for example B with the orange block: 15 to 52%. The large differences (0 against 100) are clear.`,
    );
    const T6 = ['standard', 'moved', 'word', 'light', 'stranger', 'camera'];
    bar(s, T6, ['A', 'B', 'C'].map((n, i) => [`network ${n}`, T6.map((t) => wb(M20, t)[i]), 'ats'[i]]), 0.6, 1.3, 12.13, 4.3, {
      hi: 115,
      f: '0',
      cf: 17,
      df: 15,
      gap: 40,
      title: 'Success in percent, 20 trials for each bar',
      alt: 'Bar chart. Standard: 100, 100, 100. Moved: 15, 100, 100. Word: 0, 0, 100. Light: 0, 90, 100. Stranger: 50, 30, 100. Camera: 55, 20, 80',
    });
    keyCard(s, 'All three passed the standard test: 20 of 20. **The first change separates them.**', 0.6, 5.75, 12.13, 0.7, 20);
    src(s, 'Measured in Webots R2027a, December 2026, with the exercise as unpacked', 0.6, 6.55);
  }

  {
    const st = ['stranger 5', 'stranger 10', 'stranger 20', 'stranger 100'];
    const p = (i) => st.map((k) => r0((100 * WB[k].successes.stranger[i]) / WB[k].trials));
    s = D.slide(
      'Text left',
      'After 20 trials it looked clear, after 100 it did not',
      [
        'Experiment 4: an orange block lies on the table, too. Is A better than B?',
        `After 5 trials: ${p(0)[0]} against ${p(1)[0]}%. After 20: ${p(0)[2]} against ${p(1)[2]}%. A looks better.`,
        `After 100: ${p(0)[3]} against ${p(1)[3]}%. **We cannot tell them apart.**`,
        'Both saw the same scenes. In 17 of the 100 A was right and B wrong, in 14 the other way round. A coin gives such a result easily.',
      ],
      `RESULT OF EXPERIMENT 4 (2 min)
The ranges printed by the program (95%):
5 trials: A 40 (12 to 77), B 0 (0 to 43)
10 trials: A 50 (24 to 76), B 20 (6 to 51)
20 trials: A 50 (30 to 70), B 30 (15 to 52)
100 trials: A 46 (37 to 56), B 43 (34 to 53)

THE FAIRER LOOK: all networks get the same scenes, so one can compare in pairs. The last column of the panel (for a run with one test) and the console count the scenes in which A was right and B wrong, and the other way round. C plays no part here; it was right in all 100. In 29 scenes A and B were both right, in 40 both wrong, in 17 only A of the two, in 14 only B. If A and B were equally good, a difference of this size or a larger one would come in 72% of all such tests (sign test, D3.G20). The overlap of the ranges does not decide, the comparison in pairs does.

WITH OTHER SCENES the picture changes: in ten other sets of 20 scenes A was ahead five times, B three times, and twice they were equal. All ten together: A 53%, B 49%.

THE MISTAKE to avoid: stopping after 5 or 20 trials because the result pleases. Decide the number of trials before you begin.

"WE CANNOT TELL THEM APART" does not say that A and B are equal. They fail in different ways: A stays near its usual place, B takes orange for red.

Ask: "How many trials would you need to show a difference of 3 points?" Some thousands with separate scenes. And: would such a small difference matter for your decision?`,
    );
    bar(s, ['5 trials', '10', '20', '100'], [['network A', p(0), 'a'], ['network B', p(1), 't']], 5.7, 1.3, 7.03, 4.2, {
      hi: 65,
      f: '0',
      cf: 17,
      df: 17,
      title: 'Test “stranger”: success in percent',
      alt: 'Bar chart. A: 40, 50, 50, 46 percent; B: 0, 20, 30, 43 percent for 5, 10, 20 and 100 trials',
    });
    keyCard(s, 'Decide how many trials you make **before** you see the first result.', 5.7, 5.65, 7.03, 0.8, 18);
    src(s, 'Measured in Webots R2027a', 5.7, 6.55, 7.03);
  }

  {
    const c8 = WB['close 8, 20 trials'].successes.standard,
      c100 = WB['close 8, 100 trials'].successes.standard;
    const mean = [0, 1, 2].map((i) => r0(['standard', 'moved', 'word', 'light', 'stranger', 'camera'].reduce((q, t) => q + wb(M20, t)[i], 0) / 6));
    s = D.slide(
      'Title only',
      'Two lists of winners from the same networks',
      null,
      `RESULT OF EXPERIMENT 5 (3 min)
LEFT LIST: only the usual test, with the stricter rule of 8 mm. 20 trials: A ${c8[0]}, B ${c8[1]}, C ${c8[2]} of 20. A leads. With 100 trials: ${c100[0]}, ${c100[1]}, ${c100[2]}. The scenes are the same for all: in 7 scenes A was right and C wrong, in 2 the other way round. For two equal networks a result like this or a clearer one would come in 18% of all such tests. So we cannot say that A is better, and a list that puts A in the first place says more than the numbers show.

RIGHT LIST: the mean of all six tests with 15 mm, 20 trials each: A ${mean[0]}%, B ${mean[1]}%, C ${mean[2]}%. The order is reversed.

NEITHER LIST IS WRONG. They answer different questions. "Who presses most exactly at the usual place?" and "Who still works when something changes?"

THE MEAN is a choice, too: it treats all six tests as equally important. For a customer who works only in the evening, the row "light" counts more. Give every row a weight, before you see the results.

FOR EVERY LIST OF WINNERS that you meet, ask: what was tested, what counted as a success, and what would change the order?`,
    );
    [
      ['Only the usual test, 8 mm', c8.map((k) => r0(5 * k)), 'A leads. It has practised only the usual places.'],
      ['Mean of all six tests, 15 mm', mean, 'C leads. It has practised changes.'],
    ].forEach(([t, v, q], i) => {
      const x = 0.6 + i * 6.18;
      bar(s, ['A', 'B', 'C'], [[t, v, i ? 's' : 'a']], x, 1.3, 5.95, 3.4, { hi: 118, f: '0"%"', cf: 18, df: 18, title: t, alt: `Bar chart ${t}: A ${v[0]}, B ${v[1]}, C ${v[2]} percent` });
      D.txt(s, q, { x: x + 0.2, y: 4.78, w: 5.6, h: 0.45, fontSize: 17, align: 'center' });
    });
    keyCard(s, 'With 100 trials the left list has 97, 94 and 92%: too close to tell them apart. **The choice of the test decided the order.**', 0.6, 5.4, 12.13, 0.95, 19);
    src(s, 'Measured in Webots R2027a, 20 trials per value', 0.6, 6.5);
  }

  {
    const o = (k) => WB[k + ', 100 trials'].successes.own;
    const row = (t, k, w) => [t, ...o(k).map((v) => String(v)), w];
    s = D.slide(
      'Title only',
      'C has limits, too',
      null,
      `RESULT OF EXPERIMENT 6 (3 min)
Own tests with 100 trials each. The students had 20: dark 0, 45, 0; camera 10, 0, 0; green 0, 0, 0; everything at once 10, 40, 100%.

VERY DARK (OWN_LIGHT = 0.1): B 57, C 0. The network with fewer kinds of training pictures is better here! We do not know why. C saw brightness from 0.35 to 1.35; 0.1 lies outside for all of them. Outside the training one cannot predict who fails.
CAMERA TURNED BY 15 DEGREES: A 9, B 0, C 0. C had seen only a few degrees. A is not good here, it only stays near the usual place.
GREEN BLOCK, NO KNOWN WORD: the program has numbers only for "red" and "blue". For "green" the networks get zeros, the same as for "orange". So this test does not show how a network understands a new word. It shows what happens with one more block and without a known word. The answers of A and B lie nearest to the red block in all 100 trials, as always. The answers of C lie nearest to the red block in 61, to the blue one in 25 and to the green one in 14 trials, and only 2 of them are closer than 15 mm to green. A network always answers with a place. It never says "I do not know this word".
PLACE, WORD, LIGHT AND COLOURS AT ONCE (blocks anywhere, four colours, both words, light 0.4 to 1.3; the camera stays): A 4, B 29, C 100.

THE PICTURES: A 900 pictures, blocks at their usual places, always "red". B 900 pictures, blocks anywhere, always "red". C 1,500 pictures, everything varied; it was also trained longer, 2,100 steps instead of 1,500.
C had more pictures AND more steps AND more variety. Which of them helped? The exercise cannot answer this, because three things were changed at once. A clean comparison would need a fourth network with 1,500 pictures like those of B and 2,100 steps.

WHAT THE SELLERS DID NOT SAY: from which pictures their networks learned. Question 2 of the eight.`,
    );
    D.table(
      s,
      [
        ['Own test', 'A', 'B', 'C', 'Was it in the pictures of C?'],
        row('place, word, light, colours at once', 'own all', 'yes'),
        row('very dark, light 0.1', 'own light 0.1', 'no: 0.35 to 1.35'),
        row('camera turned by 15°', 'own turn 15', 'no: only a few degrees'),
        row('green block, no known word (“green”)', 'own green', 'green blocks yes, a missing word no'),
      ],
      { x: 0.6, y: 1.4, w: 12.13, colW: [4.4, 1.2, 1.2, 1.2, 4.13], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65] },
    );
    [
      ['A', '900 pictures, usual places, always “red”', X.A],
      ['B', '900 pictures, places anywhere, always “red”', X.T],
      ['C', '1,500 pictures, longer training; place, word, light, camera, colours change', X.S],
    ].forEach(([n, t, col], i) => {
      const x = 0.6 + i * 4.11;
      D.card(s, x, 4.75, 3.91, 0.95);
      D.dot(s, x + 0.14, 4.96, 0.52, col, n, { fs: 17 });
      D.txt(s, t, { x: x + 0.8, y: 4.75, w: 3.0, h: 0.95, fontSize: 16, valign: 'middle' });
    });
    keyCard(s, 'Ask for the training pictures. They tell you where to look for failures.', 0.6, 5.85, 12.13, 0.65, 19);
    src(s, 'Successes in 100 trials, measured in Webots R2027a', 0.6, 6.57);
  }

  // ━━━━━━━━━━ take home
  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Hide the text and show only the numbers of the topics. Five students complete the sentences.

THE ANSWER TO THE NEWCOMER: "It probably fails in your kitchen because your kitchen did not occur in its examples. You find out with 20 usual trials and five changes, before you trust it."

NEXT: D4 puts such a network on a small computer. D5 asks how a robot goes on learning at work: which failures to record, how a person corrects it, and whether the new version is really better.`,
  );
  takeaway(
    s,
    [
      ['D3.5', 'A network often takes the easiest rule that fits its examples. Old pictures and long tasks make things worse.', X.A],
      ['D3.6', 'Record what will change later. Look at every recording, and keep some back for a test.', X.S],
      ['D3.7', 'The slow part chooses, the fast part follows. Ask how old the picture is.', X.T],
      ['D3.8', 'A world model answers “what if?”. It drifts, and it does not see the force: look after every step.', X.INK],
      ['D3.9', 'Change one thing at a time, count often enough, write down the range. If you cannot tell two apart, say so.', X.OK],
    ],
    0.95,
    1.06,
  );

  // ━━━━━━━━━━ quiz
  H.quiz(
    [
      {
        name: 'why it fails, and how to teach it',
        ask: [
          'All 50 recordings were made with the lemon at one place. The success in the usual test is 100%. What do you expect if the lemon lies 14 cm further?',
          'A cup moves at 5 cm/s. The picture is 0.6 s old when the hand arrives. How far beside the cup is it?',
          'A task has 20 steps, each succeeds with 95%, whatever happened before, no second try. How often does the whole task succeed?',
          'The loss is almost zero, and the robot fails at new places. Train longer, or record more?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are two slides later.

Question 3 needs a pocket calculator.`,
      },
      {
        name: 'fast and slow, models and tests',
        ask: [
          'A seller says: “Our model gives 30 answers per second.” What do you ask next?',
          'A world model predicts a push well, as you can see in its film. Why can the real arm still get stuck?',
          'Robot A has 9 of 10, robot B 7 of 10. Which one is better?',
          'You fix one single trial in advance, and it succeeds. Which true success rates fit to this? And if it is a film that somebody chose?',
        ],
        notes: `CHECK YOURSELF (3 min)
Question 7: let them vote first. Then ask for the ranges.
Question 8 was calculated on the slide "How much does 8 of 10 say?".`,
      },
    ],
    [
      'It will probably miss. In our test, eight networks with 300 pictures from one place had 98% there and 0% at 14 cm.',
      '5 cm/s × 0.6 s = 3 cm.',
      '0.95 multiplied by itself 20 times is 0.36: about one time in three.',
      'Record more, at more places. More steps show the same pictures again.',
      'How old is the picture when the arm moves? In milliseconds.',
      'The film does not show the force. The thing may be too heavy for the arm.',
      'We cannot tell them apart. Two equally good robots show such a difference or a larger one in 58% of all such tests.',
      'Everything from about 21 to 100%. A chosen film gives no rate: it only shows that it is possible.',
    ],
    `ANSWERS (2 min)
1 The curve on the slide "Success falls with the distance". The hand of our networks stopped about half way between the usual place and the lemon. They learned from 300 pictures each and had 98% in their usual test, so this is another experiment than the 50 recordings of the question: a hint and no calculation.
3 0.95 to the power of 20 = ${CA.steps['0.95'][20]}%.
4 In our toy the success grew by a few points only between step 100 and step 1,500.
6 Example: 0.7 N predicted, 6.8 N needed.
7 Fisher's exact test (D2.9): 9 of 10 against 7 of 10 gives 0.58. The ranges, 60 to 98% and 40 to 89%, show how little ten trials say. Their overlap alone decides nothing.
8 Nobody knows how many tries the film was chosen from.`,
  );

  // ━━━━━━━━━━ words
  D.terms(
    [
      ['Shortcut', 'A rule that is right in the examples for the wrong reason, and wrong when something changes.', 'D3.5'],
      ['Delay', 'The age of a picture at the moment when its answer moves the robot. Also called latency.', 'D3.5'],
      ['Real-time chunking', 'The next chunk is pulled towards the present one, so that the jump at the change becomes smaller. No guarantee.', 'D3.5'],
      ['Task horizon', 'The length of a task at which a robot reaches half of the progress on average. Length: time of a practised person.', 'D3.5'],
      ['World action model', 'A model that chooses a movement and also predicts what will be seen.', 'D3.5'],
      ['Benchmark', 'A fixed collection of tasks with which many models are compared, for example LIBERO.', 'D3.5'],
      ['Episode', 'One recording of a task from the beginning to the end.', 'D3.6'],
      ['Replay', 'The arm repeats a recording without a network. Tests arm, cables and recording.', 'D3.6'],
      ['Batch size', 'How many moments the training looks at before it changes the parameters once.', 'D3.6'],
      ['Training steps', 'How many times the parameters are changed during the training.', 'D3.6'],
      ['Loss', 'A number for how far the answers are from the recordings. Training makes it smaller.', 'D3.6'],
      ['Frozen', 'A part of a network whose parameters are not changed by the training.', 'D3.6'],
      ['Kept-back recordings', 'Recordings that are not used for the training, only for measuring the error. Also called validation data.', 'D3.6'],
      ['Overfitting', 'The network knows its recordings by heart and is bad with new pictures.', 'D3.6'],
      ['System 1, System 2', 'Names for a fast and a slow network that work together. Taken from psychology.', 'D3.7'],
      ['Rate', 'How many answers per second. It does not say how old they are.', 'D3.7'],
      ['Interface', 'What one part hands over to another: words, points, pictures or hidden numbers.', 'D3.7'],
      ['World model', 'A model that predicts the next state from the present state and a movement.', 'D3.8'],
      ['Planning with a model', 'Ask “what if?” for many movements, do the best one, look, and begin again.', 'D3.8'],
      ['Drift', 'A prediction moves away from the truth over many steps, because nobody checks it. The typical error grows.', 'D3.8'],
      ['Test matrix', 'A table: one change per row, one model per column, successes and trials in every field.', 'D3.9'],
      ['Blind test', 'The person who counts does not know which model is running.', 'D3.9'],
      ['Range', 'The true success rates that fit to a result, here with 95%. Also called confidence interval.', 'D3.9'],
      ['Saturation', 'All models are close to 100%. The test can no longer tell them apart.', 'D3.9'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Why it fails', ids: ['geirhos2020', 'zhou2025', 'fei2026', 'liu2023', 'black2025rtc', 'black2025', 'uniteai2026', 'zhang2026wam', 'shao2026'] },
      { head: 'Teaching a model', ids: ['shukor2025', 'lerobot_smolvla', 'lerobot', 'yu2020'] },
      { head: 'Slow and fast', ids: ['nvidia2025gr00t', 'figure2026', 'deepmind2026', 'kahneman2011'] },
      { head: 'World models', ids: ['ha2018', 'assran2025'] },
      { head: 'Testing', ids: ['atreya2025', 'kadam2026', 'robolab2026', 'kressgazit2024', 'brown2001interval', 'bradley1952'] },
      { head: 'Go deeper', ids: DEEPIDS },
      { head: 'Robot model in the pictures', ids: ['menagerie'], lines: ['SO-101: Apache 2.0. Rendered with MuJoCo'] },
      { head: 'Made for this course', lines: ['All other pictures, animations and charts: own simulations and calculations. Charts with numbers of other authors were drawn by us; the source stands on the slide', 'Exercise: Webots R2027a, Cyberbotics'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page itself.

Numbers of companies and papers are statements of their authors. The slides say so.

The task horizon of π1 is quoted from a news page, because the page of the company could not be read by our program.

The licences of LeRobot and SmolVLA were read on 27 December 2026. They can change. The robot model in the pictures keeps the licence of its maker.

The equations are pictures, so that they look the same on every computer. Their LaTeX source is in the alternative text.`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D3.G11', 'Why a network takes the shortcut', 'Two parameters, one easy, one hard'],
      ['D3.G12', 'Continue an answer that has started', 'Real-time chunking with its formulas and settings'],
      ['D3.G13', 'Inside SmolVLA, with its settings', 'What is trained, and what the authors measured'],
      ['D3.G14', 'When do you stop the training?', 'Saved models, and why the best one looks too good'],
      ['D3.G15', 'Rate, delay, and what the fast part repairs', 'The age of a picture, and a limit'],
      ['D3.G16', 'How world models are trained', 'States, inner numbers, pictures'],
      ['D3.G17', 'Planning with a learned model', 'Better search, and plans that are too good to be true'],
      ['D3.G18', 'Same picture, other force', 'Why the weight did not matter, and when it does'],
      ['D3.G19', 'Models that predict and act together', 'Four ways, and what is known'],
      ['D3.G20', 'How many trials do you need?', 'Range, planning, and two mistakes'],
      ['D3.G21', 'From comparisons in pairs to a ranking', 'The Bradley–Terry model'],
      ['D3.G22', 'Does a test in simulation say something about reality?', 'Two numbers that compare the orders'],
    ],
    `These slides are for readers who want formulas, limits and literature. They assume the mathematics of a second year: derivatives, matrices, probability.

Every item can be read alone. The violet button at the bottom leads back to the slide from which it is linked.`,
  );

  // ━━━━━━━━━━ G11
  s = D.deep(
    'D3.G11',
    'Text left',
    'A network with two parameters',
    [
      'The lemon lies at //x//, measured from its usual place in units of 10 cm. The network answers with //w x + b//. At the start //w// = 0 and //b// = 0.5.',
      '//s// is the spread of the places in the training, //η// = 0.5 the learning rate of gradient descent (D0.3).',
      'The error of //b// is halved in every step. The error of //w// shrinks with //s//², and //s// = 0.1 is small.',
      '**The constant answer is learned first**, the dependence on //x// much later.',
    ],
    `THE CALCULATION
Loss: mean of (w x + b - x) squared, divided by 2, with x of mean 0 and variance s squared.
Derivative with respect to b: b. With respect to w: (w - 1) times s squared.
Gradient descent with learning rate η: b becomes (1 - η) b, and (w - 1) becomes (1 - η s squared)(w - 1).

With η = 0.5: b is halved in every step. After 5 steps its error is 3%.
With s = 0.1 (1 cm): the factor for w - 1 is 0.995. After 100 steps 61% of the error are left, so w = 0.39. It takes ${CA.shortcut.spread['1'].steps_to_5} steps until 5% are left.

A real network has many more parameters and no such simple formula. Which rule it learns first depends on its structure, its start values and its training. The small calculation shows one mechanism that is often seen: what changes little in the examples has little influence on the training.

OUR LEMON NETWORKS (D3.5) followed the lemon for some centimetres. They were trained long enough to learn the small spread, but only near the usual place.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.85);
  [
    ['g11_model', 'The network, and the right answer', 1.45, 0.62],
    ['g11_step', 'One step of gradient descent', 2.75, 0.55],
    ['g11_num', 'After 100 steps, 61% of the error of w are left', 4.1, 0.62],
  ].forEach(([e, t, y, h]) => {
    D.txt(s, t, { x: 5.95, y, w: 6.5, h: 0.35, fontSize: 16, color: X.G });
    D.eq(s, 'D3_part2_eq_' + e, 5.95, y + 0.42, { w: 6.5, h, align: 'left', fs: 24 });
  });
  D.txt(s, 'So //w// = 0.39: a lemon 12 cm away is missed by 7.3 cm.', { x: 5.95, y: 5.45, w: 6.5, h: 0.5, fontSize: 18, bold: true });
  src(s, `The general idea: ${cites('geirhos2020')}. Calculation: own`, 5.7, 6.35, 7.03);

  s = D.deep(
    'D3.G11',
    'Text left',
    'Spread is worth more than patience',
    [
      'The same two parameters. How many steps until only 5% of the error of //w// are left?',
      'Three times the spread: nine times fewer steps, because //s//² decides.',
      '**What follows:** place the lemon far apart from the first recording on. In this calculation a small variation is learned late, and early stopping removes it.',
      '**Limits:** the model is linear and has no noise. Networks with many layers can learn several rules at once, and use the wrong one outside.',
    ],
    `NUMBERS: spread 1 cm: ${CA.shortcut.spread['1'].steps_to_5} steps; 3 cm: ${CA.shortcut.spread['3'].steps_to_5}; 6 cm: ${CA.shortcut.spread['6'].steps_to_5}. For b always ${CA.shortcut.steps_b}.

THE UNIT: x is measured in units of 10 cm. With other units the learning rate would have another meaning. If one could bring x itself to the spread 1 before the training, the difference would disappear in this small calculation. With a picture this is not possible: the place of the lemon is not one of the inputs, it is hidden in the pixels. The usual scaling (D3.2) is done for the pixels and for the movements.

A SECOND REMEDY against shortcuts is to remove the information: if the network sees only a small part around the thing, or if the camera moves with the hand, "the usual place" is no longer in the picture. The wrist camera of many robots helps in this way.

A TEST FOR SHORTCUTS: cover the lemon in the picture. If the answer does not change, the network did not use it in this picture.`,
  );
  bar(s, ['1 cm', '3 cm', '6 cm'], [['Steps', ['1', '3', '6'].map((k) => CA.shortcut.spread[k].steps_to_5), 'a']], 5.7, 1.3, 7.03, 4.3, {
    hi: 700,
    cf: 17,
    df: 18,
    xt: 'Spread of the lemon in the training',
    title: 'Steps until 5% of the error of w are left',
    alt: 'Bar chart: 598 steps with 1 cm spread, 66 with 3 cm, 16 with 6 cm',
  });
  keyCard(s, 'A test for shortcuts: cover the lemon in the picture. Does the answer change?', 5.7, 5.75, 7.03, 0.75, 17);

  // ━━━━━━━━━━ G12
  s = D.deep(
    'D3.G12',
    'Text left',
    'Which movements are already decided?',
    [
      'A chunk has //H// movements, for example 50. After //s// of them the next chunk begins.',
      'The calculation takes //d// movements of time. In this time the arm goes on with the old chunk: these //d// movements **cannot be changed any more**.',
      'The old chunk must last until the new one is ready. This gives the condition on the right.',
      'Between //d// and //H − s// both chunks have an opinion. The old one counts less and less.',
    ],
    `NAMES as in the paper of Black et al. (2025): H prediction horizon, s execution horizon, d inference delay, all counted in movements.

EXAMPLE: H = 50, 50 movements per second, calculation 100 ms: d = 5. With s = 25 the robot looks twice per second.

THE CONDITION: s must be at least d (otherwise calculations overlap) and at most H - d (otherwise the old chunk ends before the new one is there).

THE CHART shows the weight W_i of the old movement number i, equation 5 of the paper: 1 for the first d, falling to 0 at H - s, 0 afterwards.

THE OLD CHUNK IS TOO SHORT: s of its movements are over. The paper fills it up to H numbers; the filled places have the weight 0, so their values do not matter. One weight holds for all joints of a movement.

WHY NOT ONLY THE FIRST d? With a small d the constraint is weak, and the new chunk can choose another way (left instead of right around the cup). The soft weights keep the plan.`,
  );
  {
    const HZ = 50,
      d = 5,
      sx = 25;
    const W = [...Array(HZ).keys()].map((i) => (i < d ? 1 : i >= HZ - sx ? 0 : (() => { const c = (HZ - sx - i) / (HZ - sx - d + 1); return (c * (Math.exp(c) - 1)) / (Math.E - 1); })()));
    H.lines(s, [...Array(HZ).keys()], [['weight of the old chunk', W.map((v) => +v.toFixed(3)), 't']], 5.7, 1.3, 7.03, 2.95, { xu: 10, xf: '0', lo: 0, hi: 1, unit: 0.5, fmt: '0.0', xt: 'Movement number i of the new chunk', title: 'H = 50, s = 25, d = 5', leg: false, alt: 'Line chart: the weight is 1 for the first 5 movements, falls to 0 at number 25 and stays 0' });
  }
  D.card(s, 5.7, 4.35, 7.03, 2.15);
  D.eq(s, 'D3_part2_eq_g12_range', 5.95, 4.47, { w: 2.7, h: 0.45, align: 'left', fs: 24 });
  D.txt(s, 'condition', { x: 8.9, y: 4.47, w: 3.5, h: 0.45, fontSize: 16, color: X.G, valign: 'middle' });
  D.eq(s, 'D3_part2_eq_g12_weight', 5.95, 5.1, { w: 6.55, h: 1.3, align: 'left', fs: 24 });
  src(s, `${cites('black2025rtc')}, equation 5`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D3.G12',
    'Text top',
    'How the flow is bent',
    ['The network is not trained again. During the ten small steps from noise to movement (D3.2), a second term pulls the result towards the old chunk.'],
    `THE FORMULA is equation 2 of Black et al. (2025), shortened: A^τ is the chunk at the flow time τ, v the answer of the network, Â¹ = A^τ + (1 - τ) v the estimate of the finished chunk.

THE BRACKET is the difference between the old chunk Y and the estimated new one, weighted with W. The derivative says how the result changes if the present noisy chunk is changed. It is calculated by backpropagation through the network, so every step costs more than usual.

β LIMITS THE FACTOR in front of the bracket: near τ = 0 the second expression would be infinite, and then β is taken. The authors use β = 5 with 5 steps. In LeRobot the setting is called max_guidance_weight; the example in the documentation uses 10.

r_τ² = (1 - τ)² / (τ² + (1 - τ)²). It is given by the way in which noise and movement are mixed.

A PULL, NOT A GUARANTEE: the new chunk comes near the old one, but it need not be equal to it. The first d movements are taken from the old chunk in any case, because they are already on the way.

ALTERNATIVE without extra calculation: train the network with a part of the chunk already given. Then it must be trained again.`,
  );
  D.card(s, 0.6, 2.4, 12.13, 1.45);
  D.eq(s, 'D3_part2_eq_g12_guide', 1.2, 2.55, { w: 10.9, h: 1.15, fs: 24 });
  D.table(
    s,
    [
      ['Symbol', 'Meaning'],
      ['//v, v′//', 'direction of the network, and the corrected direction'],
      ['//Y//', 'what is left of the old chunk'],
      ['//Â¹//', 'the finished chunk, estimated from the present step'],
      ['//W//', 'the weights of the last slide'],
      ['//β//', 'limit for the factor in front'],
      ['//r//²', '(1 − τ)² / (τ² + (1 − τ)²), where τ is the flow time'],
    ],
    { x: 0.6, y: 4.0, w: 7.2, colW: [1.4, 5.8], fs: 16, rowH: [0.36, 0.36, 0.36, 0.36, 0.36, 0.36, 0.36] },
  );
  keyCard(s, 'The pull is strongest for the movements that will be carried out during the calculation. The new chunk need not be equal to the old one.', 8.05, 4.0, 4.68, 1.5, 18);
  src(s, `${cites('black2025rtc')}, equation 2`, 8.05, 5.7, 4.68);

  s = D.deep(
    'D3.G12',
    'Title only',
    'What was measured, and how to switch it on',
    null,
    `THE EXPERIMENTS (statement of the authors): π0.5 on two arms, six tasks, 480 trials, 28 hours of robot time. Artificial delays of 100 and 200 ms were added.

SYNCHRONOUS: the arm waits during the calculation. Works, but slowly.
TEMPORAL ENSEMBLING: several overlapping answers are averaged. With the added delays the arm swung so strongly that its protection stopped it.
REAL-TIME CHUNKING: no loss with the added delays, and faster than waiting.

SMOLVLA has a related idea: calculate while the arm moves. In a separate comparison the authors measured 9.7 s instead of 13.75 s per task, and 73 instead of 78% success on average (few trials, no range given).

THE COMMAND is from the documentation of LeRobot 0.7.1, not run by us. execution_horizon is the number of movements over which the old chunk is taken into account.

OUR OWN CALCULATION on the main slide used a simpler blending without a network.`,
  );
  D.table(
    s,
    [
      ['Way', 'During the calculation', 'With 0.1 to 0.2 s more delay'],
      ['**Wait**', 'the arm stands still', 'slower'],
      ['**Average** several answers', 'the arm moves', 'swings; stopped by its protection'],
      ['**Real-time chunking**', 'the arm moves', 'no clear loss'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.0, 3.9, 4.23], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65] },
  );
  D.txt(s, 'In LeRobot, added to the command of D3.6:', { x: 0.6, y: 4.1, w: 12, h: 0.4, fontSize: 18 });
  D.code(s, `--inference.type=rtc \\\n--inference.rtc.execution_horizon=10 \\\n--inference.rtc.max_guidance_weight=10.0`, 0.6, 4.55, 7.6, 1.35, 16);
  keyCard(s, 'Measured with one model (π0.5) on six tasks, 480 trials.', 8.45, 4.55, 4.28, 1.35, 18);
  src(s, `${cites('black2025rtc')}, statement of the authors; command: ${LR(' 0.7.1')}, not run by us`, 0.6, 6.15);

  // ━━━━━━━━━━ G13
  s = D.deep(
    'D3.G13',
    'Title only',
    'The settings of SmolVLA in LeRobot',
    null,
    `READ in the configuration file of LeRobot on 27 December 2026 (version 0.7.1). Values change between versions.

THE LANGUAGE-PICTURE PART is SmolVLM2 with 500 million parameters; only its first 16 layers are used. Pictures are scaled to 512 × 512 and shortened to 64 tokens each.

THE ACTION EXPERT has 75% of the width. In every second layer the movements look at each other (self-attention), in the others at the inner numbers of the upper part (cross-attention).

32 NUMBERS for state and action: robots with fewer numbers fill up with zeros (D3.G6).

n_action_steps = 50: without real-time chunking all 50 movements are used before the next look. At 30 movements per second these are 1.7 s without a look! A smaller value looks more often and costs more calculation.

THE STATE OF THE ARM (joint angles and gripper) goes through a small layer into the upper part, as one more token. This layer is trained, too (train_state_proj = True).

LEARNING RATE: it rises to 0.0001 during the first 1,000 steps and then falls to 0.0000025 along a cosine curve of 30,000 steps. If you train fewer steps, shorten this curve, too; the documentation recommends it.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Value', 'What it means'],
      ['freeze_vision_encoder', 'True', 'the part that sees is not changed'],
      ['train_expert_only', 'True', 'only the action expert (and small layers around it) learn'],
      ['chunk_size, n_action_steps', '50, 50', 'movements per answer; how many are used before the next look'],
      ['num_steps', '10', 'steps from noise to movement (flow matching)'],
      ['max_state_dim, max_action_dim', '32, 32', 'smaller robots fill up with zeros'],
      ['optimizer_lr', '1e-4', 'largest learning rate: reached after 1,000 steps, then it falls'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 1.5, 6.43], fs: 17, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  keyCard(s, '50 movements at 30 per second are **1.7 seconds without a look**. Set n_action_steps lower, or use real-time chunking.', 0.6, 5.6, 12.13, 0.85, 18);
  src(s, `Configuration file of LeRobot 0.7.1 (${D.cite('lerobot')}); ${cites('shukor2025')}`, 0.6, 6.6);

  s = D.deep(
    'D3.G13',
    'Text left',
    'What the authors measured',
    [
      'Three tasks with the small arm SO-100: put into a box, stack, sort. SmolVLA and π0 learned all three together, ACT each task alone.',
      'SmolVLA without practice with other robots: **51.7%** instead of 78.3%.',
      'One task with the newer SO-101, a toy block: **90%** at the places of the training, **50%** at new ones. ACT: 70 and 40%.',
      'Partial successes count, too. The paper gives no ranges, and the tests are small. Read 90 against 70 with care.',
    ],
    `SOURCE: Shukor et al. (2025), tables 2 to 4. Statement of the authors.

THE CHART: mean of three tasks. SmolVLA 75, 90, 70: mean 78.3. π0 100, 40, 45: mean 61.7. ACT 70, 50, 25: mean 48.3. Note that π0 is best in the first task.

ACT is a small network without language (D2.4). Therefore it was trained for each task alone. The part of it that sees had practised before with ordinary photographs (a ResNet from ImageNet), the part that moves started from zero. No part of it had practised with other robots. So the comparison has two differences at once: the practice before, and one or three tasks per network.

PRETRAINING: 481 data sets of the community, 22,900 recordings, 10.6 million pictures. This is little compared with the large models. For the last test on this slide the authors trained with 50 recordings, too.

OUR READING: the comparison was made by the makers of SmolVLA with their own arm. The tendency "small with practice on other robots beats small without it" fits to part 1. The exact order of SmolVLA and π0 needs more trials and other testers.`,
  );
  bar(s, ['SmolVLA', 'π0', 'ACT', 'SmolVLA without robots before'], [['Success', [78.3, 61.7, 48.3, 51.7], 't']], 5.7, 1.3, 7.03, 4.2, {
    dir: 'bar',
    hi: 95,
    f: '0.0"%"',
    cf: 15,
    df: 17,
    title: 'Mean of three real tasks',
    alt: 'Bar chart: SmolVLA 78.3, pi zero 61.7, ACT 48.3, SmolVLA without robot pretraining 51.7 percent',
  });
  keyCard(s, 'New places cost 40 points, also here.', 5.7, 5.65, 7.03, 0.65, 18);
  src(s, `${cites('shukor2025')}, statement of the authors`, 5.7, 6.45, 7.03);

  // ━━━━━━━━━━ G14
  s = D.deep(
    'D3.G14',
    'Text left',
    'Three numbers that disagree',
    [
      'The toy of D3.6 with 25 recordings. Three curves over the training:',
      '**Loss** on the recordings: falls until the end.',
      '**Error on other pictures:** nearly level after 100 steps.',
      '**Success:** grows by a few points only. The 12 trainings lie far apart: from 15 to 46% at the end.',
      'A rule that looks only at the loss would go on and on.',
    ],
    `VALUES (12 trainings)
${TS.loss.map((q) => `step ${q.step.toLocaleString('en')}: recordings ${q.train_cm} cm, others ${q.other_cm} cm, success ${q.success}% (${q.lo} to ${q.hi})`).join('\n')}

THE MATHEMATICS: the loss is a mean over the recordings. That this mean goes to zero says nothing about places that are not in the recordings (formula on the slide).

FOR ROBOTS there is one more gap: also a small error on other pictures does not guarantee success, because errors add up during the movement and the robot reaches states that no recording contains (D2.3). In published comparisons the error on kept-back recordings often does not rank models correctly; SIMPLER (D3.G22) shows this for its robots.

IN OUR TOY longer training did not hurt. With real recordings it can. Therefore the next slide.`,
  );
  D.table(
    s,
    [
      ['Steps', 'Recordings', 'Other pictures', 'Success'],
      ...[0, 3, TS.loss.length - 1].map((i) => {
        const q = TS.loss[i];
        return [q.step.toLocaleString('en'), `${q.train_cm.toFixed(2)} cm`, `${q.other_cm.toFixed(2)} cm`, `**${r0(q.success)}%** (${r0(q.lo)} to ${r0(q.hi)})`];
      }),
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.2, 1.7, 1.93, 2.2], fs: 17, rowH: [0.5, 0.65, 0.65, 0.65] },
  );
  D.card(s, 5.7, 4.05, 7.03, 0.95);
  D.eq(s, 'D3_part2_eq_g14_loss', 5.95, 4.25, { w: 6.5, h: 0.5, fs: 24 });
  keyCard(s, 'Judge a robot model by its success, in trials that you did not use for any choice.', 5.7, 5.2, 7.03, 0.95, 18);
  src(s, 'Own small networks, 12 trainings', 5.7, 6.3, 7.03);

  s = D.deep(
    'D3.G14',
    'Text left',
    'The best of four looks too good',
    [
      'Usual advice: save the model several times during the training, test each one, take the best.',
      'Suppose all four are equally good: 60%. With 20 trials each, the best one shows on average',
      `**${r0(CA.choose['4 of 20'])}%**. Nothing got better. We picked the one that was favoured by chance.`,
      '**So:** choose with one set of trials, then measure the chosen model again with **new** trials. Report only the second number.',
    ],
    `CALCULATION: the expected largest value of c independent results, each with n trials and the true rate 60% (exact, binomial distribution).
4 models, 20 trials: ${r0(CA.choose['4 of 20'])}%. 10 models, 20 trials: ${r0(CA.choose['10 of 20'])}%. 4 models, 100 trials: ${r0(CA.choose['4 of 100'])}%. 10 models, 100 trials: ${r0(CA.choose['10 of 100'])}%.
The results of the models are taken as independent. If all are tested in the same scenes, good and bad luck are often partly shared, because an easy scene is easy for all. Then the effect is smaller; if all four always succeed and fail together it is zero (60%). How much smaller cannot be said in general: it depends on how often they succeed and fail together. If good luck of one went together with bad luck of another, the effect would even be larger.

THIS HAPPENS EVERYWHERE where many are tried and one is shown: settings, random numbers of the training, prompts. A paper that reports "the best checkpoint" without a second test reports a number that is too high.

A PRACTICAL PLAN for D3.6: save every 5,000 steps (--save_freq=5000, 4 models). Test the four in the same 20 scenes. Take the best one or, if several cannot be told apart, the one with less training. Then 20 to 50 new trials for the report.

The same mechanism appears when a planner chooses the best of many predicted futures: D3.G17.`,
  );
  bar(s, ['1 model', 'best of 4', 'best of 10'], [['20 trials each', ['1', '4', '10'].map((c) => r0(CA.choose[`${c} of 20`])), 'a'], ['100 trials each', ['1', '4', '10'].map((c) => r0(CA.choose[`${c} of 100`])), 's']], 5.7, 1.3, 7.03, 4.3, {
    hi: 92,
    f: '0"%"',
    cf: 17,
    df: 17,
    title: 'Average result of the best one. True value of all: 60%',
    alt: 'Bar chart: with 20 trials 60, 71 and 76 percent; with 100 trials 60, 65 and 67 percent',
  });
  keyCard(s, 'Choose with old trials, report new ones.', 5.7, 5.75, 7.03, 0.65, 18);
  src(s, 'Own calculation, independent results', 5.7, 6.5, 7.03);

  // ━━━━━━━━━━ G15
  s = D.deep(
    'D3.G15',
    'Text left',
    'How old is the picture?',
    [
      '//D// is the delay from picture to answer, //T// the time between two answers.',
      'Just after an answer has arrived its picture is //D// old. Just before the next one: //D + T//.',
      'If the thing moves with //v//, the largest error is //v (D + T)//.',
      'A shorter //T// (more answers) can only remove its own part. The delay //D// stays.',
      'Our slow part has //D// = 0.4 s. Even with ten answers per second its picture is up to 0.5 s old.',
    ],
    `EXAMPLES
Belt of D3.5: D = 0.2 s, T = 0.2 s, v = 10 cm/s: from 2 to 4 cm.
π0 (part 1): one answer 73 ms; a chunk of half a second is used. The picture is up to 0.573 s old: 5.7 cm at 10 cm/s.

THE TABLE: share of the time above the right cup in our simulation, delay always 0.4 s.
Alone the slow part gains little from more answers. Together with the fast part it gains more, because the word and the position of the cup are renewed earlier.

MEASURE D from the picture to the movement, not only in the network: exposure, transfer, waiting for the graphics card, network, chunk, bus, motor. D4.4 shows how, and why the longest value matters and not the mean.

THE BEST REMEDY after a shorter D is prediction: with the speed v one calculates ahead by the age. The error then depends on how much the speed changes.`,
  );
  {
    const ks = ['0.1', '0.25', '0.5', '1.0', '2.0'];
    D.card(s, 5.7, 1.35, 7.03, 0.95);
    D.eq(s, 'D3_part2_eq_g15_age', 5.9, 1.55, { w: 3.4, h: 0.5, align: 'left', fs: 24 });
    D.eq(s, 'D3_part2_eq_g15_err', 9.4, 1.55, { w: 3.1, h: 0.5, align: 'left', fs: 24 });
    D.table(
      s,
      [['Time between two answers', 'Slow part alone', 'With the fast part'], ...ks.map((k) => [`${+k} s`, `${r0(CA.dual_period[k][0].mean)}%`, `${r0(CA.dual_period[k][1].mean)}%`])],
      { x: 5.7, y: 2.5, w: 7.03, colW: [2.9, 2.0, 2.13], fs: 17, rowH: [0.5, 0.48, 0.48, 0.48, 0.48, 0.48] },
    );
  }
  keyCard(s, 'Ten times more answers bring five points to the slow part alone. The delay of 0.4 s stays.', 5.7, 5.55, 7.03, 0.85, 17);
  src(s, 'Own simulation, 200 examples per value, delay 0.4 s', 5.7, 6.5, 7.03);

  s = D.deep(
    'D3.G15',
    'Text left',
    'What the fast part cannot repair',
    [
      'The camera of the fast part sees only 14 cm around the hand. The cup jumps 30 cm away.',
      `Now the hand usually has to wait for the slow part. On average it takes **${CA.dual_jump_s['1'].mean.toFixed(1)} s** until it is above the cup again.`,
      '**So** the slow part limits how fast the robot reacts to new **goals**, the fast part how well it follows an old one.',
    ],
    `NUMBERS: after the jump, mean ${CA.dual_jump_s['1'].mean} s, 5 to 95% of the examples: ${CA.dual_jump_s['1'].p5} to ${CA.dual_jump_s['1'].p95} s. With the slow part alone ${CA.dual_jump_s['0'].mean} s (counted as 5 s if it never came within 2.5 cm).

AN ESTIMATE: a new picture of the slow part comes after 0 to 1 s, its answer 0.4 s later, then the hand has to move 30 cm with at most 80 cm/s: about 0.4 s. In sum 0.8 to 1.8 s. This fits to most of the measured values. It is NO LOWER LIMIT. The cup also moves by itself, and sometimes it comes back into the view of the fast part or the hand has a shorter way. The quickest of the 200 examples took 0.36 s: the hand was above the cup before the first new answer of the slow part had arrived. 14 examples took less than 0.8 s, 20 more than 1.8 s, the longest 2.36 s. The jump came at a random moment between two pictures of the slow part.

DESIGN RULE: write down two times. How soon must the robot react to a disturbance (fast part)? How soon to a new instruction or a new situation (slow part)? The first is often 0.05 s, the second 1 s. Each part is chosen for its own time.

STABILITY: two parts that correct the same error with different delays can work against each other. Classical control solves this by making the inner loop several times faster than the outer one (A2.G18).`,
  );
  rows(
    s,
    [
      ['Fast part', 'the cup moves on: seen after 0.02 s, corrected at once', X.S],
      ['Slow part', 'cup gone or new sentence: next picture after 0 to 1 s, answer 0.4 s later', X.T],
      ['Hand', '30 cm with 80 cm/s: about 0.4 s', X.A],
    ],
    5.7,
    1.4,
    7.03,
    1.15,
    0.14,
    1.6,
    { f1: 17, f2: 17 },
  );
  keyCard(s, 'Write down two times: how soon must your robot react to a **disturbance**, how soon to a **new goal**?', 5.7, 5.4, 7.03, 1.0, 18);
  src(s, 'Own simulation, 200 examples', 5.7, 6.55, 7.03);

  // ━━━━━━━━━━ G16
  s = D.deep(
    'D3.G16',
    'Title only',
    'Three kinds of “state”',
    null,
    `THREE WAYS
NUMBERS: our pushing robot: place, angle. Six numbers in, three out. Needs somebody who measures the place of the block (camera with markers, simulator).
INNER NUMBERS (latent state): an encoder turns the picture into a list of numbers; the model predicts the list of the next picture. Nobody says what the numbers mean. Example V-JEPA 2: the encoder was trained with more than a million hours of video, the part with movements with less than 62 hours of robot recordings.
PICTURES: the model generates the next pictures. Best for people, most calculation. Example Cosmos 3 (NVIDIA, June 2026): sizes with 4, 16 and 64 billion parameters; 8.4 million recordings with movements, 61,300 hours in total, of which 5,360 hours are from robots (statement of the authors).

WHICH ONE? If you can measure the state, numbers are the cheapest and most exact way. For cloth or a whole kitchen there is no short list of numbers.

THE DREAMER FAMILY (Hafner et al., 2025) learns a latent model and trains its behaviour completely inside it; Wu et al. (2023) did this on real robots.`,
  );
  D.table(
    s,
    [
      ['The state is', 'Good', 'Bad', 'Example'],
      ['**a few numbers:** place, angle', 'exact, quick, easy to check', 'somebody must measure them', 'our pushing robot'],
      ['**inner numbers** of a network', 'made from pictures, quick', 'no person can read them', 'V-JEPA 2, Dreamer'],
      ['**pictures**', 'a person can look at them', 'much calculation; looks good when it is wrong', 'Cosmos 3'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.5, 3.2, 3.2, 2.23], fs: 17, rowH: [0.5, 0.95, 0.95, 0.95] },
  );
  keyCard(s, 'If you can measure the state, use the numbers. For cloth or a whole kitchen there is no short list.', 0.6, 5.0, 12.13, 0.9, 19);
  src(s, `${cites('assran2025', 'hafner2025', 'wu2023', 'nvidia2026cosmos')}`, 0.6, 6.1);

  s = D.deep(
    'D3.G16',
    'Text top',
    'What the training compares',
    ['The training needs triples: state, action, next state. The model predicts, and the **loss** //L// measures the difference to what really came next.'],
    `STATE MODEL: s are the measured numbers, a the action. Our network predicts the CHANGE of the state (how far the block moves), not the state itself: the change is small, and seen from the block itself it does not depend on where on the table the block lies. The slide shows the usual squared error. Our program uses absolute errors, divided by 3 cm for the place and 0.5 rad for the angle, so that both count about equally.

LATENT MODEL: o is the picture, E the encoder, z its inner numbers. The prediction is compared with the inner numbers of the next picture. The bar over E: a copy of the encoder that follows slowly and gets no gradient.

WHY THE COPY? There is a lazy solution: E gives the same numbers for every picture, and f always predicts these numbers. Then the prediction is perfect and useless. This is called collapse. A slow copy without gradient, or an additional loss that rebuilds the picture (as in Dreamer), prevents it in practice. V-JEPA 2 trains the encoder first, with films and hidden parts of the picture. For the robot it is then frozen, and only the model with the movements is trained.

LONGER PREDICTIONS: train with several steps in a row and compare each of them. Otherwise the model never sees its own errors (D2.G13).

ENSEMBLES: train five models with different random numbers. Where they disagree, none of them should be trusted (Chua et al., 2018; D2.G13).`,
  );
  [
    ['With measured numbers', 'g16_state', 2.45],
    ['With inner numbers from pictures', 'g16_latent', 4.0],
  ].forEach(([t, e, y]) => {
    D.card(s, 0.6, y, 12.13, 1.4);
    D.txt(s, t, { x: 0.9, y: y + 0.1, w: 11, h: 0.35, fontSize: 16, color: X.G });
    D.eq(s, 'D3_part2_eq_' + e, 0.9, y + 0.55, { w: 11.5, h: 0.6, align: 'left', fs: 24 });
  });
  keyCard(s, '//o// picture, //E// encoder, //z// inner numbers. **Collapse:** if //E// and //f// gave the same numbers for every picture, the loss would be zero and the model useless. The slow copy //Ē// helps against this.', 0.6, 5.55, 12.13, 0.95, 17);
  src(s, cites('assran2025', 'hafner2025', 'chua2018'), 0.6, 6.6);

  s = D.deep(
    'D3.G16',
    'Text left',
    'Generated recordings as training material',
    [
      'A video model gets one real picture and a sentence and generates a film. A second network guesses the movements that belong to it.',
      'GR00T N1: **88 hours** of real recordings became **827 hours**, about nine times as much.',
      'New are backgrounds, things and words. The physics is only as good as the video model.',
      '**Check:** play the guessed movements in a **simulator**, and throw away what does not fit.',
    ],
    `STATEMENT OF THE AUTHORS (NVIDIA, March 2025): 88 hours of teleoperation, 827 hours of generated video. In addition 780,000 trajectories from a simulator, which correspond to 6,500 hours.

THE PROBLEM: a video has no movements in it. A network that was trained with robot recordings looks at two pictures and guesses which movement lies between them (inverse dynamics), or inner "latent actions" are used (D3.G7).

WHAT CAN GO WRONG: the video shows a hand that goes through the handle. The guessed movement then teaches the robot something impossible. A network trained with it may still get better in general and worse in this point.

NOT DIRECTLY ON A REAL ARM: nobody has ever made this movement, so it is no recording for a replay. First the simulator. Then a program checks every step: joint limits, small steps, low speed, no collision with the table or with the arm itself. Only then the real arm, with the slide "The first trial" of D3.6: nobody within reach.

HOW ONE WOULD KNOW whether it helps: train twice, with and without the generated part, with several random numbers each, and test both blind on the real robot. The paper contains such a comparison for its own robot; an independent one is not known to us.`,
  );
  bar(s, ['real recordings', 'generated films'], [['Hours', [88, 827], 't']], 5.7, 1.3, 7.03, 3.9, { hi: 960, cf: 17, df: 20, title: 'Hours of material, GR00T N1', alt: 'Bar chart: 88 hours real, 827 hours generated' });
  keyCard(s, 'More hours are not automatically more information: nothing is in the films that the video model did not know.', 5.7, 5.35, 7.03, 0.95, 17);
  src(s, `${cites('nvidia2025gr00t')}, statement of the authors`, 5.7, 6.45, 7.03);

  // ━━━━━━━━━━ G17
  s = D.deep(
    'D3.G17',
    'Text top',
    'The best sequence of movements',
    ['Look for the movements //a//₁ … //a//ₖ whose predicted states cost least. Do the first one, look, plan again (model predictive control, C7).'],
    `THE COST in our example: distance to the goal in cm plus 3 cm for every radian of wrong angle. The number 3 decides how much a wrong angle counts compared with a wrong place; we chose it.

RANDOM SEARCH: 600 random pushes, take the best. Works because one push has only three numbers (where, which direction, how long).
CEM (cross-entropy method): try 100, keep the 10 best, draw the next 100 around them, repeat three to five times. Needs far fewer questions when a plan has many numbers.
MPPI: do not take the best one, but the weighted mean of all; good ones get large weights. Gives smoother movements.
GRADIENT: a network can be differentiated. Follow the slope of the cost. Quick, but it gets stuck: a push that misses the block has the slope zero.

OUR EXPERIMENT plans only one push ahead (K = 1). For goals behind an obstacle one would need longer plans.

Chua et al. (2018) use CEM with an ensemble of models, V-JEPA 2 uses CEM with a latent model.`,
  );
  D.card(s, 0.6, 2.4, 12.13, 1.15);
  D.eq(s, 'D3_part2_eq_g17_plan', 0.9, 2.52, { w: 7.2, h: 0.92, align: 'left', fs: 24 });
  D.eq(s, 'D3_part2_eq_g17_cost', 8.4, 2.7, { w: 4.1, h: 0.55, align: 'left', fs: 24 });
  D.table(
    s,
    [
      ['Search', 'How it works', 'Good for'],
      ['**Random**', 'try many, take the best', 'few numbers, as in our example'],
      ['**CEM**', 'try some, keep the best ten, try again around them', 'longer plans'],
      ['**MPPI**', 'weighted mean of all: good ones count more', 'smooth movements'],
      ['**Gradient**', 'follow the slope of the cost through the network', 'smooth problems; not for contact'],
    ],
    { x: 0.6, y: 3.7, w: 12.13, colW: [2.0, 6.0, 4.13], fs: 17, rowH: [0.45, 0.52, 0.52, 0.52, 0.52] },
  );
  src(s, `${cites('chua2018', 'assran2025')}`, 0.6, 6.4);

  s = D.deep(
    'D3.G17',
    'Text left',
    'Plans that are too good to be true',
    [
      'The search takes the push with the smallest **predicted** cost. Among many it finds those where the model is wrong in our favour.',
      'With one random push, prediction and reality agree on average.',
      `With 5,000 the weak model promises ${PU.hope['30_5000'][0].toFixed(1)} cm and gives ${PU.hope['30_5000'][1].toFixed(1)} cm.`,
      'The name for this is **model exploitation**. The formula: the smallest of several estimates with errors is on average too small.',
    ],
    `MEASURED: mean cost of the chosen push (distance plus 3 cm per radian), predicted and real, over 100 goals and six trainings.
Model from 30 pushes: ${['1', '20', '600', '5000'].map((k) => `${(+k).toLocaleString('en')} futures ${PU.hope['30_' + k][0]} predicted, ${PU.hope['30_' + k][1]} real`).join('; ')}.
Model from 4,000 pushes: ${['1', '20', '600', '5000'].map((k) => `${(+k).toLocaleString('en')} futures ${PU.hope['4000_' + k][0]} predicted, ${PU.hope['4000_' + k][1]} real`).join('; ')}.

THE REAL COST still falls with more futures here. The gap between promise and reality grows.

THE FORMULA: ĉ_i is the predicted cost of push number i. The mean of the smallest estimate is not larger than the smallest mean. It is Jensen's inequality for the minimum. If the errors are zero on average (assumption!), the right side is the smallest true cost. So the smallest estimate is too good on average, as soon as the errors can change which push looks best. The formula does not say how much. The same effect: the best of four saved models (D3.G14).

REMEDIES: an ensemble of models, with a price for disagreement; short plans; look after every step; stay near the examples (limit the pushes to those that occurred in the training).

ONE STRANGE PLAN is a sign: if a planner proposes something that no person would do, look at the model first.`,
  );
  bar(
    s,
    ['1 future', '20', '600', '5,000'],
    [
      ['predicted', ['1', '20', '600', '5000'].map((k) => PU.hope['30_' + k][0]), 't'],
      ['real', ['1', '20', '600', '5000'].map((k) => PU.hope['30_' + k][1]), 'a'],
    ],
    5.7,
    1.3,
    7.03,
    3.75,
    { hi: 18, f: '0.0', cf: 16, df: 15, title: 'Cost of the chosen push (cm), model from 30 examples', alt: 'Bar chart: predicted 14.7, 9.8, 8.0, 7.8; real 14.7, 10.7, 9.5, 9.3' },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.1);
  D.eq(s, 'D3_part2_eq_g17_hope', 5.95, 5.38, { w: 3.3, h: 0.75, align: 'left', fs: 24 });
  D.txt(s, 'Remedies: several models, short plans, look after every step', { x: 9.4, y: 5.25, w: 3.15, h: 1.0, fontSize: 16, valign: 'middle' });
  src(s, 'Own experiment, 100 goals, six trainings', 5.7, 6.45, 7.03);

  // ━━━━━━━━━━ G18
  s = D.deep(
    'D3.G18',
    'Text left',
    'Why the weight did not matter',
    [
      'The push is slow, the finger as strong as necessary. Then friction is the only force that resists.',
      'Both the pushing force and the friction grow with the mass //m//. In the balance of forces and moments //m// **cancels**: the block takes almost the same way.',
      'What does not cancel is the size of the force //F//.',
      '//µ// = 0.35 is the friction coefficient, //g// = 9.81 m/s².',
    ],
    `QUASI-STATIC PUSHING: the movement is so slow that acceleration forces are small compared with friction. With 6 cm/s this holds here.

THE FORMULA holds for a block that slides steadily and straight. Real pushes turn the block, and they begin and end; then the force can be lower or higher. The measured medians are ${PU.force.force_light[0].toFixed(2)} and ${PU.force.force_heavy[0].toFixed(2)} N.

MEASURED IN MUJOCO: difference between the movements of the 0.2 kg and the 2 kg block in 281 pushes: in 90% of them less than 0.0004 mm, in 17 more than 0.1 mm, in 5 more than 1 mm, at most 1.9 mm. In these few the finger just touches a corner, and the smallest difference decides whether it slips.

WHEN DOES THE MASS SHOW?
- fast pushes: acceleration counts, and the finger needs more force than the formula says. How far a block slides on afterwards depends on its speed and on µ, not on its mass;
- a finger with limited strength: it stops at the heavy block;
- an uneven distribution of the weight: the block turns about another point;
- lifting instead of pushing.

ASK A NETWORK to guess the weight from the picture alone: it can only use what usually is heavy (a full bottle, metal). Such a guess is useful and can be wrong.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'D3_part2_eq_g18_force', 5.9, 1.6, { w: 6.65, h: 0.5, fs: 24 });
  D.table(
    s,
    [
      ['Block', 'Error of the place', 'Force predicted', 'Force measured'],
      ['0.2 kg (as in the training)', '3.0 mm', '0.67 N', '0.68 N'],
      ['2 kg, looks the same', '3.0 mm', '0.67 N', '**6.8 N**'],
    ],
    { x: 5.7, y: 2.55, w: 7.03, colW: [2.5, 1.6, 1.45, 1.48], fs: 16, rowH: [0.75, 0.65, 0.65] },
  );
  keyCard(s, 'The mass shows if the push is fast, the finger weak, the weight uneven, or if you lift.', 5.7, 4.85, 7.03, 1.0, 18);
  src(s, 'Own experiment in MuJoCo, 281 pushes, five trainings', 5.7, 6.05, 7.03);

  s = D.deep(
    'D3.G18',
    'Title only',
    'How a model learns about force',
    null,
    `THREE STEPS
1 MEASURE: current of the motors (cheap, disturbed by friction in the gears), a force sensor at the wrist, or touch sensors in the fingers (B3).
2 GIVE A HISTORY: once the finger touches the thing and the thing slides steadily, the force tells how much it resists. (Before the contact the force is zero and says nothing. In our simulation the finger first travels at least 1.1 cm through the air.) If the model gets the last forces and movements as an input, it can use them for the next prediction. What one steady push tells is the product µ·m, about F / g: a heavy block on a smooth table and a light one on a rough table resist in the same way. Only if µ is known (here 0.35) the mass follows: m = F / (µ g). For the next push the product is enough.
3 PREDICT IT, TOO: the loss contains the force. Then the planner can avoid plans that need too much of it.

IN THE CONTROL: also a perfect prediction of force does not replace a limit. A controller that gives way (impedance control, B2.3) reacts within milliseconds when the prediction was wrong. This limit protects the thing and the arm, and no person.

WORK ON THIS: several groups add touch or force to VLA models and world models. We do not quote success rates here: the comparisons known to us are small and made by the authors.

A TASK for good students: change our script so that the pushes of the training use blocks of many different masses, and the measured force of the push before is an input of the model. Then test it with a mass that did not occur. With one mass only the network cannot learn what the new input means. (We have not done it.)`,
  );
  [
    ['1  Measure', X.S, 'Current of the motors, force sensor at the wrist, touch sensors in the fingers (B3)'],
    ['2  Remember', X.T, 'Give the model the forces of the last moments, and train with light and heavy things. The force **after the contact** tells how much a thing resists'],
    ['3  Predict', X.A, 'Let it predict the force, too. Then the plan can avoid pushes that are too strong'],
  ].forEach(([t, col, q], i) => {
    const x = 0.6 + i * 4.11;
    box(s, t, null, x, 1.5, 3.91, 0.85, col, { fs: 21 });
    D.card(s, x, 2.5, 3.91, 2.0);
    D.txt(s, q, { x: x + 0.22, y: 2.5, w: 3.5, h: 2.0, fontSize: 18, valign: 'middle' });
  });
  keyCard(s, 'And always a limit in the controller, for the things and the arm: it reacts within milliseconds when the prediction was wrong.', 0.6, 4.8, 12.13, 0.95, 19);

  // ━━━━━━━━━━ G19
  s = D.deep(
    'D3.G19',
    'Title only',
    'Four ways to couple prediction and movement',
    null,
    `AFTER THE TUTORIAL by Zhang, Zeng and Zhang (2026, preprint). The authors call a policy a world action model if its movements are coupled with a prediction of what will be seen: during the use, or at least during the training.

1 IMAGINE, THEN DO: generate a film, then calculate the movements that lead from picture to picture (inverse dynamics). An error in the film goes directly into the movement.
2 INNER NUMBERS: the video network calculates, but no picture is finished. The movement network reads its inner numbers.
3 TOGETHER: one network makes pictures and movements in the same process. It needs recordings with movements, and there are much fewer of these than films.
4 ONLY FOR THE TRAINING: the network must also predict pictures while it learns. On the robot this part is left out. No extra time.

COMPARE with D3.8: there a world model is asked "what if?" for many movements and a search chooses. Here the network gives the movement directly.

NAMES are not fixed yet. Read what a paper does, not what it calls itself.`,
  );
  D.table(
    s,
    [
      ['Way', 'What it does', 'Price'],
      ['**1 Imagine, then do**', 'makes a film, then calculates the movements for it', 'slow; an error in the film becomes an error of the hand'],
      ['**2 Inner numbers**', 'uses what the video network calculates inside, no finished picture', 'no picture that one could check'],
      ['**3 Together**', 'one network makes pictures and movements', 'needs recordings with movements'],
      ['**4 Only in the training**', 'predicting pictures is an extra exercise, left out on the robot', 'no prediction while it works'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 5.0, 4.13], fs: 17, rowH: [0.48, 0.85, 0.85, 0.85, 0.85] },
  );
  src(s, `Grouping after ${cites('zhang2026wam')}`, 0.6, 5.6);

  s = D.deep(
    'D3.G19',
    'Title only',
    'Does it help? What is known, what is not',
    null,
    `WHAT IS KNOWN
In the list of RoboLab-120 (simulation, 7 December 2026) a policy built on the video model Cosmos 3 Nano has 441 of 1,200 (36.8%), another one with the same base 2,404 of 3,600 (66.8%, CamUVA). π0.5, without a video part, has 336 of 1,200 (28.0%). So the lead over π0.5 is 9 or 39 points. The first entry (silos-0, a language model that steers) has 89.2%.

WHY THIS IS NOT A PROOF: these models differ in size, training data and the way they give movements. The same base model reaches 37 or 67%, depending on what was built on it.

A CLEAN COMPARISON would take one network and one data set, train it with and without the task of predicting pictures, several times each, and test both blind.

ARGUMENTS FOR: films without robots become useful; the network must learn how things move; a person can look at the prediction.
ARGUMENTS AGAINST: most pixels are unimportant for the hand; more calculation, so older pictures; force is not in the picture (D3.G18).

State of December 2026. This slide will be out of date first.`,
  );
  [
    ['For', X.S, ['films without robots become useful', 'must learn how things move', 'one can look at the prediction']],
    ['Against', X.A, ['most pixels do not matter to the hand', 'more calculation, older pictures', 'the force is not in the picture']],
  ].forEach(([t, col, list], i) => {
    const x = 0.6 + i * 6.18;
    box(s, t, null, x, 1.4, 5.95, 0.7, col, { fs: 21 });
    list.forEach((q, j) => {
      D.card(s, x, 2.22 + j * 0.78, 5.95, 0.68);
      D.txt(s, q, { x: x + 0.25, y: 2.22 + j * 0.78, w: 5.5, h: 0.68, fontSize: 18, valign: 'middle' });
    });
  });
  keyCard(s, 'In one list, two programs built on the **same** video model reach 37 and 67%. π0.5, without a video part, has 28%. So the lead is 9 or 39 points, depending on what else was changed.', 0.6, 4.75, 12.13, 1.15, 18);
  src(s, `RoboLab-120, simulation, list of 7 December 2026: ${cites('robolab2026')}`, 0.6, 6.1);

  // ━━━━━━━━━━ G20
  s = D.deep(
    'D3.G20',
    'Text left',
    'The range with a formula',
    [
      '//p̂// is the measured success rate, //n// the number of trials, //z// = 1.96 for 95%.',
      'This is the **Wilson interval**. It also works for 0 of 20 and 20 of 20, where the simple formula p̂ ± 1.96 √(p̂(1 − p̂)/n) gives a range of width zero.',
      '20 of 20: at least 84%.',
      'Between two ranges that overlap there can still be a real difference. Test the difference itself (D2.9, D2.G23).',
    ],
    `HOW IT IS MADE: take all true rates p for which the measured value p̂ is not further than 1.96 standard deviations away: |p̂ - p| <= z sqrt(p (1-p) / n). Solving this quadratic inequality for p gives the formula. The simple formula puts p̂ into the root instead of p.

BROWN, CAI AND DASGUPTA (2001) compared several intervals and recommend this one for small n.

VALUES: 0 of 20: 0 to 16%. 16 of 20: 58 to 92. 20 of 20: 84 to 100. 80 of 100: 71 to 87.

IN PYTHON: from statsmodels.stats.proportion import proportion_confint; proportion_confint(16, 20, method="wilson").

OVERLAP is only a first look. Two ranges may overlap although a test finds a difference, above all if both robots had the same scenes. Then calculate the test in pairs (next slide).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.75);
  D.eq(s, 'D3_part2_eq_g20_wilson', 6.2, 1.5, { w: 6.0, h: 1.45, fs: 24 });
  D.table(
    s,
    [
      ['Result', 'Simple formula', 'Wilson'],
      ['0 of 20', '0 to 0%', '0 to 16%'],
      ['16 of 20', '62 to 98%', '58 to 92%'],
      ['20 of 20', '100 to 100%', '84 to 100%'],
      ['80 of 100', '72 to 88%', '71 to 87%'],
    ],
    { x: 5.7, y: 3.3, w: 7.03, colW: [2.1, 2.6, 2.33], fs: 17, rowH: [0.48, 0.5, 0.5, 0.5, 0.5] },
  );
  src(s, `${cites('brown2001interval')}. Values: own calculation`, 5.7, 6.0, 7.03);

  s = D.deep(
    'D3.G20',
    'Text left',
    'Plan the number before you begin',
    [
      'Which difference do you want to find? This decides the number of trials for **each** of the two robots.',
      'Half the difference needs about four times as many.',
      '**Same scenes for both** can save many trials: then only those scenes count in which exactly one of the two succeeds.',
      'If exactly one succeeded in 8 scenes, and it was always robot B: p = 0.008. With 7 to 1: p = 0.07.',
    ],
    `THE CHART: trials per robot, so that a real difference is found in 80% of the cases, with 5% false alarms (two-sided), calculated with Fisher's exact test as in D2.G23. A formula for the first plan is (1.96 + 0.84)² · (p(1 − p) + q(1 − q)) / (p − q)². It gives a little less:
${[['60 or 80%', '80-60'], ['70 or 90%', '90-70'], ['80 or 90%', '90-80'], ['70 or 80%', '80-70'], ['90 or 95%', '95-90'], ['75 or 80%', '80-75']].map(([t, k]) => `${t}: formula ${CA.tries_needed[k][0].toLocaleString('en')}, exact test ${CA.tries_needed[k][1].toLocaleString('en')}`).join('; ')}.

SAME SCENES (paired test): write for each scene the pair of results. Scenes in which both succeed or both fail say nothing about the difference. For the others use the sign test (also called McNemar's test, exact version): if both were equally good, each of the k decided scenes would be a coin flip.
8 to 0: 2 × 0.5^8 = 0.0078. 7 to 1: 0.070. 9 to 3: 0.15. 12 to 4: 0.077.
How much it saves depends on how strongly the scenes decide the success. If they do not matter at all, nothing is saved.

WHAT p MEANS: if both were equally good, a result at least as one-sided would appear in this share of the tests. It is not the probability that B is better.

THE OVERLAP OF TWO RANGES IS NO TEST. An example: 1,000 same scenes, in 500 both succeed, in 8 more only B. A: 50.0% (46.9 to 53.1), B: 50.8% (47.7 to 53.9). The ranges are almost the same. But the sign test for 8 to 0 gives p = 0.008. The difference is real for this list of scenes, and small.`,
  );
  bar(s, ['60 or 80%', '70 or 90%', '80 or 90%', '70 or 80%', '90 or 95%', '75 or 80%'], [['Trials', ['80-60', '90-70', '90-80', '80-70', '95-90', '80-75'].map((k) => CA.tries_needed[k][1]), 't']], 5.7, 1.3, 7.03, 4.3, {
    dir: 'bar',
    hi: 1300,
    f: '#,##0',
    cf: 16,
    df: 16,
    title: 'Trials per robot to tell the two rates apart',
    alt: 'Bar chart: 90, 69, 214, 311, 466 and 1,133 trials',
  });
  keyCard(s, 'With 20 trials each you can find only very large differences.', 5.7, 5.75, 7.03, 0.65, 18);
  src(s, 'Own calculation with Fisher’s exact test: 80% chance to find it, 5% false alarms. Formula: D2.G23', 5.7, 6.5, 7.03);

  s = D.deep(
    'D3.G20',
    'Title only',
    'Two mistakes that make a test look better',
    null,
    `MISTAKE 1: TRIALS THAT RESEMBLE EACH OTHER
Ten starts of the lemon, ten trials from each. These are 100 trials, but if the place decides much of the success, the ten trials of one place say nearly the same. The formula gives the number of independent trials with the same information. m = trials per place, ρ (rho) = how similar the trials of one place are, between 0 and 1.
m = 10, ρ = 0.5: 100 / 5.5 = 18. ρ = 0.2: 100 / 2.8 = 36.
BETTER: 100 different places, one trial each. The same holds for days, lamps, persons and trainings: ten trials with each of ten trainings are not 100 trainings.

MISTAKE 2: LOOKING AGAIN AND AGAIN
Two equally good robots, up to 100 trials each, and one stops as soon as the difference is significant. With one look at the end: 5% false alarms. With a look after every 10 trials: 19% (own simulation).
BETTER: fix the number before, or use a method that allows looking: sequential tests, for robots for example Snyder et al. (2025).

BOTH MISTAKES happen without bad intention. Therefore write the plan down before the first trial.`,
  );
  box(s, 'Trials that resemble each other', null, 0.6, 1.4, 5.95, 0.75, X.A, { fs: 20 });
  D.card(s, 0.6, 2.28, 5.95, 3.1);
  D.txt(s, '10 places, 10 trials each. How many independent trials are they worth?', { x: 0.85, y: 2.36, w: 5.5, h: 0.75, fontSize: 17 });
  D.eq(s, 'D3_part2_eq_g20_cluster', 0.85, 3.15, { w: 5.4, h: 0.85, align: 'left', fs: 24 });
  D.txt(s, ['//m// = 10 trials per place, //ρ// how similar they are', `//ρ// = 0.5: **${r0(CA.cluster['100 tries, 10 per start, rho 0.5'])}** instead of 100`], { x: 0.85, y: 4.15, w: 5.5, h: 1.1, fontSize: 17 });
  box(s, 'Looking again and again', null, 6.78, 1.4, 5.95, 0.75, X.T, { fs: 20 });
  D.card(s, 6.78, 2.28, 5.95, 3.1);
  D.txt(s, 'Two equally good robots. Somebody stops as soon as one is “significantly” ahead.', { x: 7.03, y: 2.36, w: 5.5, h: 0.75, fontSize: 17 });
  D.table(s, [['Looks at the result', 'False alarms'], ['once, after 100 trials', '5%'], ['after every 10 trials', `**${r0(CA.peeking.every10)}%**`]], { x: 7.03, y: 3.3, w: 5.45, colW: [3.5, 1.95], fs: 17, rowH: [0.48, 0.55, 0.55] });
  keyCard(s, 'Many places, one trial each. Fix the number before you begin, or use a sequential test.', 0.6, 5.6, 12.13, 0.8, 18);
  src(s, `Own calculations. A sequential test for robots: ${cites('snyder2025')}`, 0.6, 6.55);

  // ━━━━━━━━━━ G21
  s = D.deep(
    'D3.G21',
    'Text left',
    'Every model gets a strength',
    [
      'In the **Bradley–Terry model** each robot //i// has a strength //s//ᵢ. Only the difference decides who wins.',
      'Equal strengths: 50%. One unit more: 73%. Two units: 88%.',
      'The strengths are chosen so that every robot has about as many expected wins as real wins (second formula). //λ// is a small pull towards 0.',
      'Only differences count: add the same number to all, and nothing changes.',
    ],
    `NAMES: w_ij is the number of wins of i against j, n_ij the number of comparisons between them.

THE SECOND FORMULA is the derivative of the log-likelihood, set to zero. Solve it with Newton steps or with a program for logistic regression. If one robot has won all its comparisons, its strength would become infinite. The term λ s_i on the right side prevents this. We use λ = 0.15; with λ = 0 one gets the original model.

ALL ROBOTS MUST BE CONNECTED by comparisons, directly or through others. Otherwise nothing is known about the difference between two groups.

THE ELO NUMBER of chess is the same model on another scale: 400 points mean ten to one.

TIES ("both good", "both failed"): count half a win for each, or use a model with ties. In our own example a coin decides. RoboArena asks for a preference.

ASSUMPTION: strength is one number. If A is good at cups and B at cloth, the winner depends on the task. Then make one list per kind of task, or say that one number is not enough.

RANGES: repeat the calculation many times with comparisons that are drawn anew (bootstrap). If the order of two robots changes in many of these repeats, do not give them different places.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.75);
  D.eq(s, 'D3_part2_eq_bt', 6.0, 1.5, { w: 5.6, h: 1.05, align: 'left', fs: 24 });
  D.eq(s, 'D3_part2_eq_g21_fit', 6.0, 2.9, { w: 6.4, h: 0.95, align: 'left', fs: 24 });
  D.table(s, [['Difference of strength', '0', '0.5', '1', '2', '3'], ['Wins of the stronger one', '50%', '62%', '73%', '88%', '95%']], { x: 5.7, y: 4.3, w: 7.03, colW: [2.78, 0.85, 0.85, 0.85, 0.85, 0.85], fs: 16, rowH: [0.55, 0.6] });
  src(s, cites('bradley1952'), 5.7, 5.7, 7.03);

  s = D.deep(
    'D3.G21',
    'Text left',
    'How many pairs until the order is right?',
    [
      'Six invented models. The strengths are 1.7, 1.2, 0.55, 0, −0.6 and −1.3.',
      `After 100 pairs the best one is found in ${r0(CA.pairs['100'].best)}% of the repeats, the whole order in ${r0(CA.pairs['100'].all_right)}%.`,
      'Neighbours in the list are the hard part: the first beats the second in only 62% of the pairs.',
      '**So:** a list needs ranges. Models that cannot be told apart share a place.',
    ],
    `VALUES from 1,000 repeats, pairs drawn at random, equal strengths in the result ordered by chance:
${['10', '25', '50', '100', '200', '400', '600', '1000'].map((k) => `${k} pairs: best one right ${CA.pairs[k].best}%, whole order right ${CA.pairs[k].all_right}%, two models in the right order ${CA.pairs[k].pairs_right}%`).join('\n')}

ROBOARENA had 612 comparisons between seven models. The authors report that about 100 comparisons give a good agreement with the final list in their case. This does not contradict our numbers: "good agreement" is less than "every place right".

SAVE PAIRS: choose pairs whose strengths are close, because a match between the best and the worst tells little.

TWO VERSIONS ONLY (the usual case in a project): no model is needed. Count the decided pairs. 15 to 5: p = 0.04; 14 to 6: p = 0.12 (sign test, D3.G20).`,
  );
  {
    const ks = ['10', '25', '50', '100', '200', '400', '600'];
    H.lines(
      s,
      ks.map(Number),
      [
        ['best model found', ks.map((k) => CA.pairs[k].best), 's'],
        ['whole order right', ks.map((k) => CA.pairs[k].all_right), 'a'],
      ],
      5.7,
      1.3,
      7.03,
      4.3,
      { xu: 100, xf: '0', lo: 0, hi: 100, unit: 25, fmt: '0"%"', xt: 'Number of comparisons', title: 'Share of 1,000 repeats', alt: 'Line chart: the best model is found in 81 percent after 100 pairs, the whole order is right in 45 percent' },
    );
  }
  keyCard(s, 'One number per robot hides that one is good at cups and the other at cloth.', 5.7, 5.7, 7.03, 0.75, 17);
  src(s, `Own simulation. Real example: ${cites('atreya2025')}`, 5.7, 6.55, 7.03);

  // ━━━━━━━━━━ G22
  s = D.deep(
    'D3.G22',
    'Text left',
    'Not the value, the order',
    [
      'Four robot programs were tested in reality and in three simulators (invented numbers).',
      'A simulator that gives **half** of every value is still useful: the order is right.',
      '**MMRV** asks for each program: which wrong order with another one costs most in reality? Then it takes the mean. 0 is best.',
      '//R// real value, //S// value in simulation, //N// number of programs. The bold 1 is 1 if the order is wrong, otherwise 0.',
    ],
    `MMRV = mean maximum rank violation (Li et al., SIMPLER, 2024).

OUR EXAMPLE: real success of four programs: 85, 60, 55, 20%.
HALF: 42.5, 30, 27.5, 10: r = 1, MMRV = 0.
ALMOST: 80, 50, 58, 22: two neighbours exchanged: r = 0.98, MMRV = 0.025. The exchanged ones differ by only 5 points in reality, so the damage is small.
USELESS: 55, 60, 50, 65: r = -0.63, MMRV = 0.51.

THE CORRELATION r (Pearson) measures whether the points lie on a line. It does not notice a wrong level, and it says little if all programs are nearly equally good.

BOTH NUMBERS depend on which programs you compare. With four programs a high r can appear by chance: give the number of programs and ranges.

WHAT NEITHER SHOWS: whether they fail for the same reasons. Look at the failures in both worlds.`,
  );
  D.table(
    s,
    [
      ['Program', 'Real', 'Half', 'Almost', 'Useless'],
      ...[0, 1, 2, 3].map((i) => [String(i + 1), `${r0(100 * CA.sim.real[i])}%`, ...['pessimist', 'swapped', 'wrong'].map((k) => `${+(100 * CA.sim[k].sim[i]).toFixed(1)}%`)]),
      ['**MMRV**', '', '**0**', '**0.025**', '**0.51**'],
      ['//r//', '', '1.00', '0.98', '−0.63'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.5, 1.2, 1.4, 1.4, 1.53], fs: 16, rowH: [0.44, 0.44, 0.44, 0.44, 0.44, 0.46, 0.46] },
  );
  D.card(s, 5.7, 4.7, 7.03, 1.2);
  D.eq(s, 'D3_part2_eq_g22_mmrv', 5.9, 4.85, { w: 6.65, h: 0.9, fs: 24 });
  src(s, `Measure: ${cites('li2024simpler')}. Numbers: invented`, 5.7, 6.05, 7.03);

  s = D.deep(
    'D3.G22',
    'Title only',
    'What was found with real robots',
    null,
    `SIMPLER (Li et al., 2024): several robot models were tested in reality and in a simulator that imitates the pictures of the real kitchen. For the four tasks of one robot, with a photograph of the real place as background ("visual matching"), r was 0.86 to 0.98 and MMRV 0.00 to 0.11 (mean of the parts of a task). The four values of MMRV: pick a can 0.031, move near 0.111, open and close a drawer 0.055, open a drawer and put an apple in 0.000. Statement of the authors.
NOT ALL WAS GOOD: closing a drawer alone had r = 0.77 and MMRV = 0.12, and one of the tasks with the second robot (carrot on a plate) r = 0.58 and MMRV = 0.11.

WHAT THEY DID FOR IT: the background is a real photograph; the behaviour of the motors was fitted (system identification); colours of the arm were adapted. Without this the agreement got worse.

THE ERROR ON RECORDINGS (mean squared error of the movements) ranked the models worse than the simulator did. This supports D3.G14.

KADIAN ET AL. (2020) did a similar comparison for robots that drive through rooms. In their first simulator the robots had learned to slide along walls, which works only there. After changing this setting the agreement was much better. Lesson for us: a model can learn the mistakes of a simulator.

C2.G19 (sim-to-real) continues this.

A PRACTICAL RULE: use the simulator to choose three out of twenty versions, then test the three in reality. Compare the two orders. If they disagree, trust the simulator less the next time.`,
  );
  rows(
    s,
    [
      ['It can work', 'SIMPLER: correlation 0.86 to 0.98 between simulated and real success for the tasks of one robot, but 0.58 for one task of another', X.S],
      ['It needs work', 'photographs as background, motors fitted to the real ones', X.T],
      ['Error on recordings', 'ranked the models worse than the simulator did', X.P],
      ['A warning', 'robots that drive learned to slide along the walls of one simulator. This worked only there', X.A],
    ],
    0.6,
    1.4,
    12.13,
    0.92,
    0.12,
    2.8,
    { f1: 19, f2: 18 },
  );
  keyCard(s, 'Use the simulator to choose three of twenty versions. Test the three in reality, and compare the two orders.', 0.6, 5.65, 12.13, 0.8, 18);
  src(s, `Statements of the authors: ${cites('li2024simpler', 'kadian2020')}`, 0.6, 6.55);

  await D.save(path.join(__dirname, '../decks/D3_2_What_They_Cannot_Do_Yet.pptx'));
})();
