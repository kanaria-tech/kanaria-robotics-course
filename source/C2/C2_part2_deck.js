// Lecture C2, part 2: Can you trust a simulation?
// Main part for newcomers, "Go deeper" (C2.G11 to C2.G23) at the end. C2.G1 to C2.G10 are in part 1.
// Numbers: C2/C2_part2_numbers.py, C2_part2_numbers_adaptation.py, C2_part2_main_numbers.py (cart), C2_part2_cup_finder_training_runs.py (pictures),
// C2_part2_exercise_runs.py (Webots), C2_part2_deeper_numbers.py (Go deeper), C2_part2_measure_times.py (computing times).
const fs = require('fs'),
  path = require('path');
const NAME = 'Can you trust a simulation?';
const H = require('../lib/head.js')('C2', NAME, 2, 'C2_part2_title_picture.jpg');
const { D, pres, X, A, G, md, tb, src, cap, opener, fig, formula, cites, box, big, rows, HX } = H;
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = read('C2_part2_chart_data.json'),
  M = read('C2_part2_main_numbers.json'),
  Q = read('C2_part2_deeper_numbers.json'),
  CUP = read('C2_part2_cup_finder_results.json');
const OWN = 'Our own calculation with the short program of the exercise.';
const WEBOTS = 'Test world: Webots R2027a, our own runs.';
// computing times, measured with C2_part2_measure_times.py
const T_PIC = '0.03 s',
  T_TOTAL = '5 minutes',
  T_COMP = 'one laptop (Apple M5 Pro)';

(async () => {
  let s;
  // picture over the right column (1240 x 640), below it a card with a formula and a short text
  const figeq = async (s, file, alt, eq, text, o = {}) => {
    await D.fit(s, file, 5.7, 1.35, 7.03, 3.63, alt);
    formula(s, eq, text, 5.7, 5.15, 7.03, o.src ? 1.3 : 1.45, { fs: 22, split: 3.4, size: 15.5, ...o });
    if (o.src) src(s, o.src, 5.7, 6.55, 7.03);
  };
  // bar chart in the style of the course
  const bars = (s, series, colors, x, y, w, h, o = {}) =>
    s.addChart(pres.charts.BAR, series, {
      x, y, w, h, barDir: o.dir || 'col', barGrouping: 'clustered', chartColors: colors, barGapWidthPct: o.gap || 50, ...D.chartFonts, catAxisLabelFontSize: o.cat || 14, catAxisLabelColor: X.INK,
      catAxisOrientation: o.dir === 'bar' ? 'maxMin' : 'minMax', valAxisHidden: o.hide !== false, valAxisMinVal: 0, valAxisMaxVal: o.hi, valGridLine: { style: 'none' }, showValue: o.values !== false, dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.fmt || '0', dataLabelFontSize: o.lab || 15, dataLabelFontBold: true, dataLabelColor: X.INK, showLegend: series.length > 1, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
      showCatAxisTitle: !!o.xt, catAxisTitle: o.xt, catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: o.title, titleFontSize: 16, titleColor: X.INK, altText: o.alt, objectName: o.title,
    });
  // lines over a row of labels (the steps of the labels are not equal, for example 100, 500, 2,000)
  const catline = (s, labels, series, x, y, w, h, o) =>
    s.addChart(pres.charts.LINE, series.map((q) => ({ name: q[0], labels, values: q[1] })), {
      x, y, w, h, chartColors: series.map((q) => HX[q[2]]), lineSize: 3, lineDataSymbol: 'circle', lineDataSymbolSize: 8, ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 14, valAxisMinVal: 0, valAxisMaxVal: o.hi, valAxisMajorUnit: o.unit,
      showLegend: series.length > 1, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: o.title, titleFontSize: 16, titleColor: X.INK, altText: o.alt, objectName: o.title,
    });
  // question cards: letter, answer, small text
  const choices = (s, list, y, h) =>
    list.forEach((c, i) => {
      const w = (12.13 - 0.25 * (list.length - 1)) / list.length,
        x = 0.6 + i * (w + 0.25);
      D.card(s, x, y, w, h);
      D.dot(s, x + 0.22, y + 0.25, 0.62, X.T, 'ABCDE'[i], { fs: 19 });
      D.txt(s, c[0], { x: x + 1.0, y: y + 0.2, w: w - 1.15, h: 0.72, fontSize: c[2] || 19, bold: true, valign: 'middle' });
      D.txt(s, c[1], { x: x + 0.25, y: y + 1.0, w: w - 0.45, h: h - 1.1, fontSize: 16 });
    });

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    [
      'Introduction to Robotics, lecture C2, part 2',
      'From the simulation to the robot, invented pictures, digital twins',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (2 min)
All these pictures show the same cup on the same table. None of them is a photo. A program made each picture with other colours, another light and other objects. In C2.5 we use them to train a program that finds the cup.

QUESTION OF THE DAY: a robot program works perfectly in the simulator. On the real robot it fails. Why, and what can you do about it before the real robot moves?

HOW C2 IS DIVIDED
Part 1: what happens inside a simulator, which one to choose, how to build a world.
Part 2, this deck: how much of the result is true for the real robot.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (C2.G11 to C2.G23) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back. C2.G1 to C2.G10 are in part 1.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 165 minutes. The three topics need 76 + 28 + 30 = 134 minutes. The start needs 12, the exercise, the take-home sentences and the quiz 19 minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the start and C2.3 (about 90 minutes; this is what the exercise needs), then C2.5, C2.6, exercise and quiz (about 75 minutes).

SHORT VERSION (about 75 minutes): the first five slides; from C2.3 training, prediction and result, the four differences, the delay, the four ways, the push test, many worlds, the ladder and the list before the first test; from C2.5 the training of a camera program, the three kinds of pictures with the result, and the rules for a fair test; from C2.6 model, shadow and twin, the three test benches and the two robots; then the exercise.

WHAT THEY NEED: part 1 of this lecture (step, friction, contact), force = mass times acceleration, and percent. Words about learning and networks are explained when they come. More about them is in D0 (basics) and D2 (learning to act).

C2.4 is in part 1, so the numbers jump from C2.3 to C2.5.`,
  );
  H.roadmap(s, [
    ['C2.3', 'Why does it work here and not there?', 'What differs, which difference hurts, and four ways across the gap', '76 min', X.A],
    ['C2.5', 'Can a camera learn from invented pictures?', 'Pictures from a program, and a fair test', '28 min', X.S],
    ['C2.6', 'What if the simulation runs next to the real robot?', 'Digital twins, test benches with real hardware', '30 min', X.T],
  ]);
  [4, 5, 6].forEach((i, k) =>
    D.img(s, A + D.fullName(`c2_road${i}.jpg`), 0.6 + k * 4.12, 4.62, 3.89, 1.55, ['A simulated cart between two worlds', 'Many invented pictures of the same cup', 'A robot arm and its transparent copy'][k]),
  );
  D.txt(s, '**This week in simulation:** you train a cart in one world and send it into another one.', { x: 0.6, y: 6.3, w: 12.1, h: 0.42, fontSize: 17 });

  s = D.slide(
    'Text left',
    'A cart that delivers parcels',
    [
      'This cart is the example of the whole lecture. It drives **1.5 m** to the green line. A shelf stands 15 cm behind the line.',
      'The parcels weigh between 0 and 6 kg. The empty cart weighs 2 kg.',
      'The program has two numbers. The **pull** is stronger when the goal is far away. The **brake** is stronger when the cart is fast.',
      'Both count with a sign: behind the line the pull points back.',
      'Too much pull: it hits the shelf. Too much brake: it is slow.',
    ],
    `THE EXAMPLE (3 min)
Move a book on the desk by hand and speak: "Far away: push hard. Fast: brake. Near and slow: do almost nothing."

THE FORMULA: 100 times in each second the program calculates one force. Example with pull 100 N/m and brake 20 Ns/m: the goal is 1 m away and the cart drives 2 m/s. Force = 100 x 1 − 20 x 2 = 60 N. The largest command is 30 N, so it orders 30 N.

SIGNS: the way to the goal is 1.5 m minus the place of the cart. Behind the line it is negative, so the pull points back. The speed is negative when the cart rolls back, and then the brake pushes forwards.

In lecture A2 (part 2) this is called a PD controller, and A6 studies it in depth. The pull is written kp, the brake kd. You find these names in the program of the exercise.

ARRIVED means: closer than 5 cm to the line, and it stays there until the end of the drive, at 5 s. The time counts until this moment. The cart may still roll or tremble a little inside the 5 cm. (The program of the exercise notes the last step of 0.01 s outside, so a time can be 0.01 s too short.)
TOO LATE means: at 4.9 s it is not inside the 5 cm, or it leaves them again. A cart that comes in only during the last 0.1 s has not shown that it stays, so it counts as too late, too.
A CRASH means: the middle of the cart goes further than 1.65 m.

The picture is a recording of the exercise in Webots.`,
  );
  await D.fit(s, G + D.fullName('c2_ex2.gif'), 5.7, 1.35, 7.03, 4.15, 'Recording from Webots: a cart with a parcel drives along a rail to a green line in front of a shelf; a board draws its position');
  formula(s, 'C2_part2_eq_drive', '', 5.7, 5.65, 7.03, 0.95, { fs: 17 });

  s = D.slide(
    'Text top',
    'In this lecture, Webots plays the role of reality',
    ['We cannot bring a real cart onto a slide. So we use **two simulated worlds**, and the program knows only one of them.'],
    `TWO WORLDS (2 min)
Say it clearly: no result of the cart in this lecture was measured on a real robot. "Practice world" and "test world" are both calculated.

WHY THIS IS STILL USEFUL: the program does not know the properties of the test world, as it does not know those of a real cart. And we can look up the truth afterwards. With a real cart we could never be sure how large the friction "really" is.

WHERE IT ENDS: our test world differs in four numbers. A real cart has cables, dust, a warm motor, an uneven rail. So a method that fails in the test world will probably fail in reality too. A method that works in the test world still has to be tried on the real cart, step by step.

Real robots appear on three slides, each with its source: the learned motor model, the three robots, and the bench for a flight computer.`,
  );
  D.table(
    s,
    [
      ['', 'Practice world', 'Test world'],
      ['**What it is**', 'a program of 15 lines that we wrote', 'the simulator Webots'],
      ['**What it is for**', 'the cart is trained here', 'the finished cart must work here'],
      ['**Its properties**', 'we choose them', 'unknown to the cart: friction, delay, weak motor, parcels'],
      ['**A real cart**', 'is not needed', 'would have more differences than these'],
    ],
    { x: 0.6, y: 2.15, w: 12.13, colW: [2.5, 4.4, 5.23], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 0.6, 5.85, 12.13, 0.75);
  D.txt(s, 'A result from Webots is **not a measurement on a real robot**. It shows how a method behaves when the world is different.', { x: 0.85, y: 5.85, w: 11.7, h: 0.75, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A model can be wrong and still useful',
    [
      'The statistician George Box wrote in 1979: “All models are wrong but some are useful.”',
      'A model leaves things out. So the question is always: **useful for what?**',
      'The same simulation can be good enough for one decision and useless for the next one.',
    ],
    `USEFUL FOR WHAT? (2 min)
Go through the table from the top and let the class vote before you uncover the right column.

ROW 1: even a very rough model finds a plus sign that should be a minus sign.
ROW 2: this depends on delay, friction and mass. Those must be right. It is the subject of C2.3.
ROW 3: the simulator knows nothing about wear, unless somebody has measured and described it.

THE SENTENCE is the heading of a section in Box's text (page 202). He did not say that all models are equally bad.

Part 1 ended with a similar thought: a simulator contains only what somebody has put into it.`,
  );
  D.table(
    s,
    [
      ['Question about the cart', 'Is a simple simulation enough?'],
      ['Does the program start, and does the cart drive in the right direction?', '**Yes**'],
      ['Does it stop in front of the shelf at full speed?', '**Only if** delay, friction and mass are right'],
      ['Which wheel bearing breaks first?', '**No.** Wear is not in the model'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.9, 3.13], fs: 18, rowH: [0.55, 1.15, 1.15, 1.0] },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, 'Do not ask “is the simulator good?”. Ask “**is it good enough for this decision?**”', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `${cites('box1979')}, p. 202.`, 5.7, 6.55, 7.03);

  D.courseMap(
    'C2',
    `COURSE MAP (1 min)
This part of C2 comes later than part 1, because it uses words from the lectures about control (A2), sensors (A3) and motors (A4). All of them are explained again in one sentence.

Learning programs are the subject of module D. Here we need only the idea: a program tries many settings and keeps the best one. D0 explains networks, D2 explains how a robot learns to act, often in a simulation. Everything in this lecture about the gap also holds there.`,
  );

  // ════════════════ C2.3
  D.section('C2.3 From simulation to reality', 'C2.3');

  s = opener(
    'C2.3',
    'Why does it work here and not there?',
    ['Two carts balance a pole with the same program. The lower one gets its commands 90 ms later, and its motor is 20% weaker. Both are calculated.'],
    'About 76 minutes',
    `Transition slide (2 min).
Let the animation run once without words. Ask: "Which of the two programs is better?" It is the same program.

Both carts are simulated with MuJoCo. The upper one lives in the world for which the program was made. In the lower world everything arrives 90 ms later and the motor gives 80% of the force. A delay of 90 ms is less than the time of a blink (100 to 400 ms).

Ask: "Which of the two changes is the bad one?" Collect votes. The answer comes with the chart of the four errors.`,
  );
  await D.fit(s, G + 'C2_part2_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two carts balance a pole; the upper pole stays up, the lower one falls because its commands arrive 90 milliseconds later and its motor is weaker');

  s = D.slide(
    'Text left',
    'Training: 300 tries, keep the fastest',
    [
      'Which pull and which brake are best? The computer tries **300 pairs** in the practice world and measures the time to the goal.',
      'It keeps the fastest pair. This search is a simple form of **training**: a program improves numbers by trying.',
      '119 pairs hit the shelf, 78 were too late, 103 arrived.',
      'The winner needs **0.54 s**. In the simulator the 300 tries take less than a second.',
    ],
    `TRAINING (3 min)
Each dot is one try. Both axes are stretched (5, 20, 100, 400), because small and large numbers are equally interesting.

READ THE PICTURE TOGETHER: lower right, much pull and little brake: orange, the cart hits the shelf. Upper left, much brake and little pull: grey, too late. Between them is a green band. The fastest pairs stand near the orange edge.

WINNER: pull 118 N/m, brake 21 Ns/m, 0.54 s.

THE PRACTICE WORLD: empty cart of 2 kg, friction 1 N, no delay, motor as strong as ordered. These are guesses.

WORD: training means that a program changes its own numbers until a measured result becomes better. Learning programs in module D have thousands or millions of numbers, and they search in a cleverer way. The idea is the same.

A real cart would need 300 drives and 119 new shelves.`,
  );
  await fig(s, G + 'C2_part2_topic3_search.gif', 'Animation: 300 dots appear, one for each pair of pull and brake; 103 pairs arrive, 119 hit the shelf, 78 are too late; the fastest pair is marked, 0.54 seconds', {
    key: 'The **fastest pairs lie at the edge**: a little more pull, and the cart hits the shelf.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict: how many parcels arrive?',
    null,
    `PREDICT (2 min)
Let everybody write a number between 0 and 6 on paper. Then ask for hands: who has A, B, C?

Do not show the next slide before all have written something. A prediction that was wrong is remembered better than a result that was only read.

HELP, if they ask: the test world has friction, a delay, a motor that is a little weak, and the parcels. The program does not know any of this.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.55);
  D.txt(s, ['The winner of the training drives six times in the **test world**, with parcels of 0, 1, 2, 3, 4 and 6 kg.', 'In the practice world it needed 0.54 s and never touched the shelf.'], { x: 0.95, y: 1.35, w: 11.4, h: 1.55, fontSize: 21, valign: 'middle' });
  choices(
    s,
    [
      ['All six arrive', 'It was the best of 300. A little friction does not matter.', 21],
      ['The light ones arrive', 'The cart was trained empty, so heavy parcels are the problem.', 21],
      ['None arrives', 'Even the empty cart is a different cart there.', 21],
    ],
    3.2,
    2.3,
  );
  D.txt(s, 'Write your answer down. The next slide shows the result.', { x: 0.6, y: 5.9, w: 12.1, h: 0.45, fontSize: 19, bold: true });

  s = D.slide(
    'Text left',
    'Result: none of the six parcels arrives',
    [
      'In the practice world the cart arrives after 0.54 s.',
      'In the test world it hits the shelf six times, even without a parcel.',
      'We also tried the 20 fastest pairs of the training. The best of them delivered 3 of 6 parcels, 14 delivered none.',
      'The difference between a simulation and reality is called the **reality gap** (also: sim-to-real gap). Here is the same effect between two simulations.',
    ],
    `RESULT (2 min)
0 of 6. The winner of the training is one of the worst pairs in the test world.

THE 20 FASTEST PAIRS deliver 0, 0, 0, 1, 0, 0, 1, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0 and 3 parcels.

WHY A SHORT PROGRAM AND WEBOTS CAN BE COMPARED: we also gave our short program the four properties of the test world. Then it shows the same times as Webots, to a hundredth of a second. So the crash comes from these properties and has nothing to do with the simulator itself.

Ask: "Was the training useless?" No. The search did what we asked. We asked it about the wrong world.

The question "how large is the gap?" and how to measure it is in C2.G9 (part 1).`,
  );
  await fig(s, G + 'C2_part2_topic3_two.gif', 'Animation: left, the cart arrives in the practice world after 0.54 seconds; right, in the test world six carts with parcels from 0 to 6 kilograms all hit the shelf', {
    key: '**0.54 s in the practice world. 0 of 6 in the test world.**',
    src: WEBOTS,
  });

  s = D.slide(
    'Text top',
    'Four differences between the two worlds',
    ['Now we may look up the truth. We changed one property of the practice world at a time and let the winner drive again.'],
    `THE FOUR DIFFERENCES (3 min)
Each row is one run in our short program: only this property is changed, everything else stays as in the practice world.

FRICTION 2 N instead of 1 N: 0.55 s, almost no change. More friction even helps to brake.
MOTOR 85%: it passes the line by 8.5 cm, comes back, and arrives after 0.93 s.
DELAY 50 ms: it drives to 1.85 m if there is no shelf. Crash.
PARCEL OF 1 KG: 1.67 m, 2 cm too far. Crash. With 6 kg: 2.05 m.

So two of the four differences are enough for a crash, each one alone.

Ask: "Which of these would you have thought of?" Many name the parcel and forget the delay.

WHERE DOES A DELAY COME FROM? The camera needs time for a picture, the program calculates, the message travels, the motor builds up its force. 50 ms in total is a normal value for a robot.`,
  );
  D.table(
    s,
    [
      ['Property', 'Practice world', 'Test world', 'Only this one is changed'],
      ['**Friction**', '1 N', '2 N', 'arrives, 0.55 s'],
      ['**Strength of the motor**', '100% of the ordered force', '85%', 'arrives late, 0.93 s'],
      ['**Delay** from decision to force', 'none', '50 ms', '[[a|crash]]'],
      ['**Parcel**', 'none', '0 to 6 kg', '[[a|crash]] with 1 kg already'],
    ],
    { x: 0.6, y: 2.15, w: 12.13, colW: [3.5, 3.0, 2.3, 3.33], fs: 18.5, rowH: [0.52, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'The delay is only one twentieth of a second. **Without a parcel it already ends at the shelf.**', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, OWN);

  s = D.slide(
    'Text left',
    'A search also finds the mistakes of the model',
    [
      '“Arrived” means closer than 5 cm to the line. The winner drives **4.98 cm** too far in the practice world. It uses the whole tolerance.',
      'This is no accident. A search keeps what is fast, whatever the reason.',
      'The practice world has no delay. So the winner has almost no reserve for one.',
      'So the best result in a simulation is also the most suspicious one.',
    ],
    `SEARCHES FIND LOOPHOLES (3 min)
Draw the last 25 cm on the board: line at 1.50 m, tolerance from 1.45 to 1.55 m, shelf at 1.65 m. The winner turns at 1.5498 m.

NO RESERVE: with a delay of only 10 ms the same pair passes the tolerance, comes back, and needs 0.78 s in place of 0.54 s. With 50 ms it crashes. (Calculated with all digits of the winner: pull 117.931, brake 20.697. With the rounded 118 and 21 it turns at 1.545 m.)

A FAMOUS COLLECTION: Lehman and more than 50 other researchers collected such stories (2020). In one of them, simulated creatures should learn to move. Some of them made their bodies vibrate so that they sank a little into the floor in each step. The simulator pushed them out again, and this error drove them forward.

THE WORDS "it wants" or "it cheats" are only pictures. The program compares numbers and keeps the smallest one.

WHAT TO DO: look at the winner in slow motion. Ask why it is so fast. Give it a safety distance. Test it in a world that was not used for the search.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.75);
    D.txt(s, 'The last 25 cm in the practice world', { x: 5.95, y: 1.45, w: 6.5, h: 0.4, fontSize: 17, bold: true });
    const px = (m) => 6.2 + ((m - 1.44) / 0.23) * 6.2;
    D.line(s, 6.0, 4.05, 12.45, 4.05, { w: 2.5, color: X.G });
    s.addShape(pres.ShapeType.rect, { x: px(1.45), y: 2.95, w: px(1.55) - px(1.45), h: 1.1, fill: { color: X.OK, transparency: 75 }, objectName: 'tolerance' });
    D.line(s, px(1.5), 2.6, px(1.5), 4.05, { w: 3, color: X.OK });
    s.addShape(pres.ShapeType.rect, { x: px(1.65), y: 2.4, w: 0.16, h: 1.65, fill: { color: X.INK }, objectName: 'shelf' });
    D.dot(s, px(1.5498) - 0.14, 3.62, 0.28, X.A, '');
    D.txt(s, '**line**\n1.50 m', { x: px(1.5) - 0.6, y: 4.15, w: 1.2, h: 0.6, fontSize: 14, align: 'center' });
    D.txt(s, '**winner**\n1.5498 m', { x: px(1.5498) - 0.7, y: 4.15, w: 1.4, h: 0.6, fontSize: 14, align: 'center', color: X.A });
    D.txt(s, '**shelf**\n1.65 m', { x: px(1.65) - 0.55, y: 4.15, w: 1.2, h: 0.6, fontSize: 14, align: 'center' });
    D.txt(s, 'counts as arrived', { x: px(1.45), y: 1.95, w: px(1.55) - px(1.45), h: 0.35, fontSize: 14, color: X.OK, align: 'center' });
    D.txt(s, '1.45 to 1.55 m', { x: px(1.45), y: 2.22, w: px(1.55) - px(1.45), h: 0.35, fontSize: 14, color: X.OK, align: 'center' });
  }
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.txt(s, 'In published experiments, simulated creatures learned to **use an error of the contact calculation** to move forward.', { x: 5.95, y: 5.25, w: 6.55, h: 1.2, fontSize: 18, valign: 'middle' });
  src(s, `${cites('lehman2020')}. ${OWN}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G16', 'the winner is too good');

  s = D.slide(
    'Title only',
    'Where any robot can differ from its simulation',
    null,
    `FIVE PLACES (3 min)
Our cart had four differences. This is the list for any robot. Go through it with one robot that the class knows, for example a vacuum robot:

BODY: the battery is heavier than in the drawing, a wheel has 1 mm more radius. After 10 m this is a clear error.
MOTORS: play in the gears, less force when the battery is empty.
CONTACT: carpet, a wet floor, the leg of a chair that moves.
SENSORS: the sun shines into the distance sensor.
COMPUTER: messages wait in a queue.

Which one is the largest? It depends on the task. Grasping: contact. Fast driving and flying: delay and motors. Camera: light.

WRONG NUMBER OR MISSING THING? These five are mostly wrong numbers, and a measurement can correct them. More dangerous is a thing that is missing in the simulation: a child, an open door, the sun in the camera. No measurement tells you that it is missing. Go to the real place and make a list.

Ask: "Which of the five can you measure on a desk, without the moving robot?" Body and computer, partly the motors.`,
  );
  {
    const L = [
      ['Body', 'mass, sizes, loose screws, cables', X.S, md.MdScale],
      ['Motors', 'friction, play in the gears, less force when hot', X.A, md.MdSettings],
      ['Contact', 'floor, grip, soft or wet objects', 'B26B00', md.MdTouchApp],
      ['Sensors', 'noise, light, a camera that is not where you think', X.S, md.MdSensors],
      ['Computer', 'delay, lost messages, limited computing time', X.T, md.MdTimer],
    ];
    for (let i = 0; i < 5; i++) {
      const x = 0.6 + i * 2.47;
      D.card(s, x, 1.4, 2.25, 3.7);
      D.dot(s, x + 0.2, 1.62, 0.75, L[i][2], '');
      await D.icon(s, L[i][3], x + 0.325, 1.745, 0.5, 'FFFFFF', L[i][0]);
      D.txt(s, L[i][0], { x: x + 0.2, y: 2.55, w: 1.95, h: 0.45, fontSize: 22, bold: true, color: L[i][2] });
      D.txt(s, L[i][1], { x: x + 0.2, y: 3.05, w: 1.9, h: 1.95, fontSize: 17 });
    }
  }
  D.card(s, 0.6, 5.4, 12.13, 1.1);
  D.txt(s, 'You cannot make all of them right. **Find out which ones matter for your task**, and take care of those first.', { x: 0.9, y: 5.4, w: 11.5, h: 1.1, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Predict: which single error is the worst?',
    null,
    `PREDICT (2 min)
A new start: this pair was trained in a world with all properties of the empty test cart (pull 232, brake 54). It arrives after 0.62 s and drives 3.7 cm past the line, within the tolerance.

Now ONE property is different from the training. Which change drives the cart furthest beyond the line?

Let the class rank the four: worst, second, third, best. Write the ranking of the majority on the board. The next slide has the answer.

This question is called a sensitivity analysis: how sensitive is the result to an error in one number?`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.45);
  D.txt(s, ['This time the cart was trained with the right values. It turns 3.7 cm behind the line.', 'Then **one** value of the world changes. In which case does it drive furthest?'], { x: 0.95, y: 1.35, w: 11.4, h: 1.45, fontSize: 21, valign: 'middle' });
  choices(
    s,
    [
      ['A parcel', 'The cart is 50% heavier: 3 kg instead of 2 kg.', 21],
      ['Later force', 'The delay is 100 ms instead of 50 ms.', 21],
      ['Less friction', 'Half of the friction: 1 N instead of 2 N.', 21],
      ['Weak motor', 'The motor has 15% less force.', 21],
    ],
    3.1,
    2.4,
  );
  D.txt(s, 'Rank the four from bad to harmless. The next slide shows the result.', { x: 0.6, y: 5.9, w: 12.1, h: 0.45, fontSize: 19, bold: true });

  s = D.slide(
    'Text left',
    'Result: the delay hurts most',
    [
      '50 ms more delay: the cart drives **47 cm** too far. The shelf stands at 15 cm.',
      '50% more mass: 17 cm, also a crash.',
      'Friction and motor: 8 cm. Not good, but the shelf survives.',
      'Now you know where to work first. Measure the delay and think about the parcels. The friction can wait.',
    ],
    `SENSITIVITY (3 min)
Compare with the ranking on the board.

THE NUMBERS are distances beyond the line, calculated without the shelf. With the right values: 3.7 cm.
Mass + 50%: 17.4 cm. Delay + 50 ms: 47.4 cm. Half the friction: 7.9 cm. Motor 15% weaker: 7.8 cm. In the other direction: a motor with 15% more force 2.1 cm, twice the friction 0 cm, 30% less mass 2.9 cm.

SURPRISE: a weaker motor drives FURTHER. It also brakes with less force.

ONLY FOR THIS CART: a slow cart would not care about 50 ms. The ranking belongs to one task, one speed and one controller. Do the test again when you change them.

HOW TO DO IT WITH YOUR ROBOT: change one number of the simulation by a realistic amount, run the task, write down the result. Ten numbers need ten runs. C2.G15 shows what happens when several numbers change together.`,
  );
  bars(s, [{ name: 'cm beyond the line', labels: ['50 ms more delay', '50% more mass', 'half the friction', 'motor 15% weaker', 'right values'], values: [J.sens['Delay 50 ms longer'], J.sens['Heavier: +50% mass'], J.sens['Friction half as large'], J.sens['Motor 15% weaker'], 3.7] }], [HX.a], 5.7, 1.35, 7.03, 3.95, {
    dir: 'bar', hi: 56, gap: 45, cat: 16, fmt: '0" cm"', title: 'How far does the cart drive beyond the line?', alt: 'Bar chart: 50 milliseconds more delay 47 centimetres, 50 percent more mass 17, half the friction 8, motor 15 percent weaker 8, right values 4 centimetres',
  });
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.txt(s, 'Everything above **15 cm** hits the shelf.', { x: 5.95, y: 5.45, w: 6.55, h: 1.0, fontSize: 19, valign: 'middle' });
  src(s, OWN, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G15', 'all errors together');

  s = D.slide(
    'Text left',
    'Why a delay is so bad',
    [
      'The program chooses a force for the place where the cart **was**. When the force arrives, the cart is somewhere else.',
      'At 3 m/s and 50 ms this is **15 cm**, as much as the distance between line and shelf.',
      'The brake comes too late, then it is too strong for too long.',
      'A fast robot therefore needs a short delay, or a program that calculates with it.',
    ],
    `OLD INFORMATION (3 min)
The violet cart shows the place that the program knew when it chose the present force.

BY HAND: 3 m/s x 0.05 s = 0.15 m. Let the students do the same for 1 m/s (5 cm) and for a car with 30 m/s and 0.1 s (3 m).

THE ANIMATION is the winner of the training, empty, in the test world, slowed down. Its largest speed is 4.6 m/s, so the largest distance is 23 cm. When it passes the line it still has 3 m/s.

COMPARE WITH A SHOWER: you turn the tap, nothing happens, you turn more, then it is too hot. The longer the pipe, the slower you must turn.

THREE THINGS HELP: make the delay shorter, drive slower, or predict: "in 50 ms the cart will be there" and calculate the force for that place. A6.G3 explains how much delay a controller can bear (the phase margin), and C2.G15 calculates it for this cart.`,
  );
  await figeq(s, G + 'C2_part2_topic3_old_news.gif', 'Animation: a cart drives to the goal and hits the shelf; a pale copy behind it shows where it was 50 milliseconds before; the distance grows to 23 centimetres', 'C2_part2_eq_newsn', 'Distance = speed × delay. This is how old the information is, in metres.', { fs: 22, split: 3.7, src: OWN });

  s = D.slide(
    'Title only',
    'Four ways across the gap',
    null,
    `THE MAP OF C2.3 (2 min)
The next slides follow this order. A real project uses several of them together.

1 MEASURE: for everything that stays the same from day to day.
2 VARY: for everything that changes or that you cannot measure.
3 FEEL: the robot measures while it works and adapts.
4 GO UP SLOWLY: tests in small steps, because the first three are never perfect.

COMPARE WITH A DRIVER in a rented car: he reads the size in the papers (measure), he has driven many cars (vary), he tries the brake in the car park (feel), and he does not start on the motorway (small steps).`,
  );
  rows(
    s,
    [
      ['1  Measure', 'Push the real robot, record it, and put the measured values into the simulation.', X.S],
      ['2  Vary', 'Practise in many worlds that are all a little different.', X.T],
      ['3  Feel', 'Let the robot find out during the work what is different now.', X.A],
      ['4  Go up in small steps', 'From the simulation to full speed, with a test at each step.', X.OK],
    ],
    0.6, 1.4, 12.13, 0.98, 0.16, 3.7, { f1: 23, f2: 19 },
  );
  D.txt(s, 'Ways 1 to 3 make the program better. **Way 4 protects the robot and the people.**', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 19 });

  s = D.slide(
    'Text left',
    'Way 1, measure: one push shows a lot',
    [
      'Order 12 N for half a second and record the speed of the empty cart. The curve has three parts.',
      '**Nothing:** the cart starts 50 ms late. This is the delay.',
      '**Up:** while it is pushed, it gains 4.1 m/s in each second.',
      '**Down:** the push has ended, and it loses 1.0 m/s in each second. This is the friction.',
      'Three numbers from one second of driving.',
    ],
    `ONE PUSH (3 min)
This is experiment 2 of the exercise (MEASURE = True). Webots gives the same numbers: 50 ms, 4.10 m/s², 1.00 m/s², and calculates friction and push from them.

ACCELERATION is the change of the speed in one second. 4.1 m/s in each second is written 4.1 m/s².

ON A REAL ROBOT the points jump up and down because of noise. Then use many points: put a straight line through each part, or repeat the push ten times. Do it on both directions, because gears and tilted floors make a difference.

SAFETY ON A REAL ROBOT: a push is a movement without feedback. Nothing corrects the way, and nothing stops the cart. Use a small force and a rail that is longer than the calculated way, with a firm stop at both ends. Nobody is within reach, and a separate protective stop works without the program. An emergency stop is an additional measure and replaces no other protection.

WHAT STOPS THE CART HERE? After one second it is 1.35 m from the start and still drives 1.6 m/s. The shelf stands at 1.65 m. The program of the exercise ends the recording at this moment and orders the motor to hold the cart where it is. Without this active stop the cart would hit the shelf 0.2 s later. Without a shelf it would roll on to 2.64 m.

Ask: "Why the empty cart?" Its mass can be put on a scale: 2.0 kg. The next slide needs it.`,
  );
  await fig(s, G + 'C2_part2_topic3_push.gif', 'Animation: a cart is pushed with 12 newtons for half a second; its speed stays zero for 50 milliseconds, rises by 4.1 metres per second in each second, then falls by 1.0', {
    key: 'Delay, speeding up, slowing down: **three readings from one curve.**',
    src: OWN,
  });
  D.deeper(s, 'C2.G12', 'a better movement');

  s = D.slide(
    'Text left',
    'From the curve to friction and force',
    [
      'Force = mass × acceleration. The empty cart weighs 2 kg.',
      '**While it slows down**, only friction acts.',
      '**While it speeds up**, the push must win against friction.',
      'We ordered 12 N, but only 10.2 N arrive. The motor has **85%** of the strength that we expected.',
      'Now friction, delay and motor can be corrected in the practice world.',
    ],
    `BY HAND (3 min)
Let the class calculate before you show the cards.

1. Slowing down with 1.0 m/s²: friction = 2 kg x 1.0 m/s² = 2.0 N. The practice world had 1 N.
2. Speeding up with 4.1 m/s²: the difference between push and friction is 2 kg x 4.1 m/s² = 8.2 N. So the push is 8.2 + 2.0 = 10.2 N.
3. 10.2 / 12 = 0.85.

WHERE CAN 15% GO? A lower voltage of the battery, losses in the gears, a wrong number in the data sheet. For the simulation the reason is not important, only the number.

A HIDDEN CONDITION: we needed the mass from a scale. With a mass of 4 kg the same curve would give a friction of 4 N and a push of 20.4 N. The movement alone cannot tell the difference. C2.G13 is about this.`,
  );
  [
    ['1  Slowing down: friction', 'C2_part2_eq_push1', X.A],
    ['2  Speeding up: the real push', 'C2_part2_eq_push2', X.S],
  ].forEach((c, i) => {
    const y = 1.35 + i * 1.75;
    D.card(s, 5.7, y, 7.03, 1.6);
    D.txt(s, c[0], { x: 5.95, y: y + 0.08, w: 6.5, h: 0.42, fontSize: 18, bold: true, color: c[2] });
    D.eq(s, c[1], 5.95, y + 0.5, { fs: 19, w: 6.55, h: 1.0 });
  });
  D.card(s, 5.7, 4.85, 7.03, 1.6);
  D.txt(s, '3  Strength of the motor', { x: 5.95, y: 4.93, w: 6.5, h: 0.42, fontSize: 18, bold: true, color: X.T });
  D.txt(s, '10.2 N of 12 N = **85%**', { x: 5.95, y: 5.4, w: 6.55, h: 0.9, fontSize: 26, valign: 'middle', align: 'center' });
  D.deeper(s, 'C2.G13', 'what a push cannot show');

  s = D.slide(
    'Text left',
    'The computer turns the knobs',
    [
      'With more unknowns, reading by eye is too slow. The computer does it.',
      'It moves the simulated cart with the same forces and compares the two curves. Then it changes friction, delay and strength a little, until the curves lie on top of each other.',
      'Finding the numbers of a model from a recorded movement is called **system identification**.',
    ],
    `IDENTIFICATION (3 min)
Points: the "measured" speed. It comes from our short program with the values of the test world plus random noise of 0.03 m/s, as a sensor would give it.
Line: the model with the present values of the three knobs. It starts with bad guesses: 0.3 N, 5 ms, 115%.
Violet: the forces that were ordered, first forwards, then backwards.

FOUND: 1.99 N, 50 ms, 85%. The remaining error of 0.03 m/s is the noise.

REMAINING ERROR: square all differences between points and line, take their average, then the square root (root mean square). It is a kind of average distance, in m/s, in which large differences count more.

THE MOVEMENT goes forwards and backwards on purpose. A cart that only creeps shows almost nothing about its delay.

EVERY LARGE ROBOT is treated like this. For an arm with six joints there are dozens of unknown numbers (masses, centres of mass, frictions), and the computer finds most of them from half a minute of movement.

C2.G11 shows the calculation, how sure the numbers are, and what can go wrong.`,
  );
  await fig(s, G + 'C2_part2_topic3_fit.gif', 'Animation: the curve of a model moves to the measured points while three values change to a friction of 1.99 newtons, a delay of 50 milliseconds and a motor strength of 85 percent', {
    key: 'The simulated and the measured cart get **the same commands**. The rest is comparison.',
    src: 'Calculated example: the “measured” points come from our program, with added noise.',
  });
  D.deeper(s, 'C2.G11', 'how sure are the numbers?');

  s = D.slide(
    'Text left',
    'Test the model on another movement',
    [
      'A model fits well to the movement from which its numbers were taken. This says little.',
      'Example: this cart has a friction that grows with the speed. Our model has a constant one. On the first movement the error is small.',
      'On **another movement** the remaining error is three times as large.',
      'So keep one recording aside. Do not use it for the fit, only for the test.',
    ],
    `VALIDATION (3 min)
Both pictures: points = measured (calculated with noise), line = model.

LEFT, the movement of the fit: remaining error 0.04 m/s, hardly more than the noise of 0.03 m/s. It looks fine.
RIGHT, a movement that was not used: 0.12 m/s. While it slows down and at the end the points leave the line.

THE REASON: the real friction here is 1.2 N plus 1.1 N for each m/s, and a little more near standstill. The model has only one constant friction. The fit chose a compromise: 2.0 N. For the first movement the compromise is good, for the second one it is not.

WITH THE RIGHT FORM of the model the error is 0.03 m/s on both movements.

THE SAME RULE holds for all learning programs: a test with the training data says little. It comes back in C2.5 and D0.

The word for this step is validation: checking whether the model is good enough for its purpose. Do not mix it up with the "validation data" of a network (D0): these are pictures that you look at again and again during the work.`,
  );
  await fig(s, A + 'C2_part2_topic3_other_movement.png', 'Two charts of speed over time; on the movement of the fit the model follows the points with a remaining error of 0.04, on another movement it is 0.12 metres per second', {
    key: 'Fit with one recording. **Test with another one.**',
    src: 'Calculated example with noise.',
  });
  D.deeper(s, 'C2.G14', 'what the errors tell you');

  s = D.slide(
    'Text left',
    'What is hard to write down can be learned',
    [
      'The robot dog ANYmal has motors with springs, gears and electronics. This is hard to describe with formulas.',
      'Researchers recorded the joints for less than **4 minutes**. Then they trained a **neural network** with these data: a long calculation with many adjustable numbers.',
      'It took the place of the motors in the simulation. There the dog learned to walk.',
    ],
    `A LEARNED PART OF THE SIMULATION (3 min)
This is a real robot, and the numbers come from the paper.

WHAT GOES IN, WHAT COMES OUT? In: how far the joint was from its target and how fast it turned, now and at two earlier moments. Out: the torque (the turning force) of the motor. More than one million examples in less than 4 minutes, because 12 equal motors were recorded 400 times per second.

NEURAL NETWORK in one sentence: a long calculation with many adjustable numbers, which are changed until the output fits to the examples. This one is small: three layers with 32 units each. D0.4 explains networks from the beginning.

WHY NOT LEARN THE WHOLE ROBOT? The rest (masses, joints) is well known from the construction. Learn only what is missing.

RESULT on the real robot: 1.5 m/s. The best earlier controller on this robot reached 1.2 m/s.

THEY ALSO WROTE: the recorded movement must contain slow and fast parts, otherwise the trained network starts to vibrate in simulation.`,
  );
  {
    const b = [
      ['Record', 'real joints, less than 4 min', X.S],
      ['Train', 'a small network copies the motor', X.T],
      ['Practise', 'the dog learns in the simulation', X.DK],
      ['Run', 'the same program on the real robot', X.A],
    ];
    b.forEach((q, i) => {
      box(s, q[0], q[1], 5.7, 1.35 + i * 0.95, 3.75, 0.78, q[2], { fs: 17, fs2: 14 });
      if (i < 3) D.line(s, 7.57, 2.15 + i * 0.95, 7.57, 2.28 + i * 0.95, { arrow: true, w: 2.5, color: X.INK });
    });
  }
  big(s, 9.75, 1.35, 2.98, '1.2 m/s', 'fastest earlier program on this robot', X.G, 1.72);
  big(s, 9.75, 3.26, 2.98, '1.5 m/s', 'learned in simulation, measured on the real robot', X.A, 1.72);
  D.card(s, 5.7, 5.3, 7.03, 1.15);
  D.txt(s, '**Learn from data only what is hard to describe.**', { x: 5.95, y: 5.3, w: 6.55, h: 1.15, fontSize: 18.5, valign: 'middle' });
  src(s, `${cites('hwangbo2019')}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Measured well, and still five crashes',
    [
      'We put the measured friction and delay into the practice world and trained again.',
      'The **empty** cart now arrives in the test world, after 0.62 s.',
      'With any parcel it still hits the shelf. We measured the empty cart, but every parcel makes it a different cart.',
      'Measuring helps for things that stay the same. For things that change, we need another way.',
    ],
    `THE LIMIT OF MEASURING (2 min)
This is experiment 3 of the exercise.

Ask first: "What will happen with the parcels?" Most see it now: the training knew only the cart of 2 kg.

0.59 s in the practice world, 0.62 s in the test world. The prediction for the empty cart is good. The remaining difference comes from the weaker motor, which is not a setting of the exercise. It arrives, but it trembles at the goal, about 4 cm to and fro: the brake (75) is too strong for a delay of 50 ms, and our rule of 5 cm does not see it.

MORE EXAMPLES of things that change from day to day: load, battery, temperature, floor, light, wear, people.

Could we measure every parcel? Yes, with a scale at the start. That is another good solution, and way 3 does something similar without a scale.`,
  );
  D.table(
    s,
    [
      ['Parcel', 'Before: guessed', 'Now: measured'],
      ['0 kg', 'crash', '[[k|0.62 s]]'],
      ['1 kg', 'crash', 'crash'],
      ['2 kg', 'crash', 'crash'],
      ['3 kg', 'crash', 'crash'],
      ['4 kg', 'crash', 'crash'],
      ['6 kg', 'crash', 'crash'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.8, 2.6, 2.63], fs: 18, rowH: [0.5, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52] },
  );
  D.card(s, 5.7, 5.3, 7.03, 1.15);
  D.txt(s, '**1 of 6.** The cart is now right for the world in which it was measured, and only for that one.', { x: 5.95, y: 5.3, w: 6.55, h: 1.15, fontSize: 18.5, valign: 'middle' });
  src(s, WEBOTS, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Way 2, vary: practise in many worlds',
    [
      'Now we train in **20 practice worlds** at once. In each one the cart has another mass, drawn at random between 2 and 8 kg.',
      'A pair of numbers wins only if it is good **on average in all 20 worlds**.',
      'Result in the test world: **6 of 6**, on average after 1.38 s. The cart has become more careful, and slower.',
      'This is called **domain randomisation**: random changes of the practice world.',
    ],
    `MANY WORLDS (3 min)
This is experiment 5 of the exercise: measured friction and delay AND varied mass. Both ways together.

THE WINNER: pull 104, brake 38. Average in practice 1.24 s, in the test world 1.38 s. Times: 1.44, 1.38, 1.26, 1.13, 1.10, 1.96 s.

THE IDEA IN ONE SENTENCE: if the cart is good in 20 different worlds, then the test world is only number 21. This is a hope and no proof: the test world can lie outside of everything that the 20 worlds contain.

DOMAIN is another word for "kind of world" here. RANDOMISATION means that random numbers choose its properties.

WHY SLOWER? One pair of numbers must fit to 2 kg and to 8 kg. It is a compromise, and the light cart drives too carefully.

WHO USES IT? Tobin and others for pictures (2017), Peng and others for the masses and frictions of a robot arm (2018), and OpenAI for a robot hand. Two of these come again on later slides.

THE EXERCISE COUNTS a crash as 9 s and a cart that is too late as 6 s when it takes the average of the 20 worlds.`,
  );
  await fig(s, G + 'C2_part2_topic3_many.gif', 'Animation: left, twelve small practice worlds with different loads; right, in the test world all six parcels arrive after 1.10 to 1.96 seconds', {
    key: '**If it works in 20 different worlds, it may also work in the next one.**',
    src: `${WEBOTS} Idea: ${cites('tobin2017', 'peng2018')}.`,
  });
  D.deeper(s, 'C2.G16', 'average, worst case');

  s = D.slide(
    'Text left',
    'Was it luck? 200 repetitions',
    [
      'A training uses random numbers. We repeated both trainings with **200 different start numbers**.',
      '**Only the mass varied:** mostly 4 or 5 parcels arrive, all six in 5% of the trainings.',
      '**Measured and varied:** always 5 or 6. All six in 51% of the trainings.',
      'So “6 of 6” on the last slide was a normal result, but also a lucky one. One run says little.',
    ],
    `REPEAT (3 min)
The START NUMBER (also called seed) decides all random numbers of a run. The same start number gives the same result again. Another one can give another pair of numbers.

HOW OFTEN DO 0 TO 6 PARCELS ARRIVE?
Only the mass varied (experiment 4): 2 parcels 1 time, 3 parcels 29 times, 4 parcels 74, 5 parcels 86, 6 parcels 10.
Measured and varied (experiment 5): 5 parcels 98 times, 6 parcels 102.
In both cases the missing parcel is one of the heavy ones.
Guessed (experiment 1): 0 parcels 195 times, 1 parcel 5 times.

IN WEBOTS we repeated ten start numbers (11 to 20). Experiment 4: 3, 3, 5, 3, 6, 3, 5, 4, 4, 4 parcels. Experiment 5: 5, 5, 5, 6, 6, 6, 6, 5, 6, 6. This fits.

RULE: whenever a program contains random numbers, repeat it and show the spread. This also holds for papers that you read. Ask: "How many start numbers did they use?"`,
  );
  {
    const a = M['200 start numbers, experiment 4'].delivered,
      b = M['200 start numbers, experiment 5'].delivered;
    bars(s, [{ name: 'only the mass varied', labels: ['2', '3', '4', '5', '6'], values: a.slice(2).map((v) => v / 2) }, { name: 'measured and varied', labels: ['2', '3', '4', '5', '6'], values: b.slice(2).map((v) => v / 2) }], [HX.t, HX.s], 5.7, 1.35, 7.03, 4.0, {
      hi: 60, fmt: '[>0.4]0"%";""', xt: 'parcels that arrive, of 6', title: 'Share of 200 trainings', alt: 'Bar chart of 200 trainings: with only the mass varied 15 percent deliver 3, 37 percent 4, 43 percent 5 and 5 percent 6 parcels; measured and varied 49 percent deliver 5 and 51 percent 6',
    });
  }
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, '**Never judge a training by one run.** Repeat it, and show the spread.', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 18.5, valign: 'middle' });
  src(s, `${OWN} Ten start numbers repeated in Webots.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G19', 'how many tries?');

  s = D.slide(
    'Text top',
    'Measure it or vary it?',
    ['Does it stay the same from day to day, and can you measure it? Then measure it. Otherwise vary it.'],
    `WHICH WAY FOR WHICH NUMBER? (3 min)
Cover the right columns and let the class decide row by row.

ARM LENGTHS: known to a fraction of a millimetre from the drawing. Varying them would only make the training harder.
DELAY: measure the middle, and vary around it, because it jumps.
FRICTION IN THE GEAR: it changes with temperature and age. Both.
FLOOR: you do not know the next floor.

DO NOT VARY WHAT YOU KNOW: every variation costs performance. The empty cart needed 1.44 s instead of 0.62 s.

VARY AROUND THE MEASURED VALUE: this is the usual way. First identification, then a range around the result. C2.G17 shows how the range follows from the data.`,
  );
  D.table(
    s,
    [
      ['Property', 'What to do', 'Why'],
      ['Lengths, mass of the empty robot', '[[s|measure]]', 'stays the same, easy to measure'],
      ['Delay', '[[s|measure]] and [[t|vary]] a little', 'has a middle value, but it jumps'],
      ['Friction in the gears', '[[s|measure]] and [[t|vary]]', 'changes with temperature and age'],
      ['Load, floor, wind, light', '[[t|vary]]', 'different every day'],
      ['People who push the robot', '[[t|vary]]', 'cannot be measured before'],
    ],
    { x: 0.6, y: 2.15, w: 12.13, colW: [4.3, 3.7, 4.13], fs: 18.5, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'More variety makes the robot slower. **Do not vary what you know.**', { x: 0.6, y: 6.1, w: 12.1, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Text left',
    'How much variety is right?',
    [
      'We made the range of the practice worlds wider and wider. 0 means one world, 1 means about as different as the test worlds.',
      '**Too little** (left): fast, but most carts fail.',
      '**Enough** (about 1): all arrive.',
      '**Too much** (right): the cart must also be ready for worlds that never come. It becomes slow, and by 3 the failures are back.',
    ],
    `HOW MUCH? (3 min)
Each point is the average of six trainings with 60 practice worlds. Each result was tested in 300 test worlds with other values of mass, friction, delay and motor (calculated with our short program). This makes 1,800 drives for each point.

VARIETY 0: 0% arrive. 0.2: 16%. 0.4: 48%. 0.6: 87%. 0.8: 99.5%, 1.3 s. 1.0: 100%, 1.5 s. 2.0: 100%, 2.5 s. 3.0: 95%, 3.4 s (93 of the 1,800 fail). 4.0: 39%, 4.5 s. We did not calculate a point between 2 and 3, so we do not know where the failures begin.

WHAT IS 0? One world: 2 kg, 1 N, no delay, motor 100%.
WHAT IS 1? Mass 2 to 10 kg, friction 0.1 to 4 N, delay 0 to 100 ms, motor 75 to 100%. At 2 the worlds may lie twice as far away from the world of 0, and so on. There is no negative friction, so values below 0 N become 0 N: at 2 the friction is 0 to 7 N. The motor never falls below 20%. The test worlds have 2 to 8 kg, 1 to 3 N, 30 to 70 ms and 80 to 95%.

WHY DOES IT FAIL ON THE RIGHT? Imagine a driver who must be ready for ice at any moment, also in summer. At a certain point there is no pair of numbers that works in all practice worlds, and the average is ruled by the extreme ones.

THE RIGHT AMOUNT: as wide as the real differences, and a little more. This is why measuring first helps: it tells you how wide the range has to be.

Experiment 6 of the exercise shows the right side.`,
  );
  {
    const V = J.variety.filter((q) => q[0] <= 4),
      x = V.map((q) => q[0]);
    H.lines(s, x, [['parcels that arrive', V.map((q) => q[1]), 's']], 5.7, 1.35, 7.03, 2.45, {
      lo: 0, hi: 100, unit: 50, x1: 4, xu: 1, xf: '0', fmt: '0"%"', xt: 'variety of the practice worlds', title: 'Parcels that arrive', alt: 'Line chart: the share of parcels that arrive rises from 0 to 100 percent at a variety of 1, stays there until 2 and falls to 39 percent at 4',
    });
    H.lines(s, x.slice(1), [['time', V.slice(1).map((q) => q[2]), 'a']], 5.7, 3.85, 7.03, 2.0, {
      lo: 0, hi: 5, unit: 2.5, x1: 4, xu: 1, xf: '0', fmt: '0.0" s"', xt: 'variety of the practice worlds', title: 'Time to the goal', alt: 'Line chart: the average time to the goal rises from 0.8 to 4.5 seconds',
    });
  }
  ['too little', 'enough', 'too much'].forEach((t, i) => box(s, t, '', 5.7 + i * 2.39, 5.95, 2.25, 0.5, [X.A, X.OK, X.A][i], { fs: 16 }));
  src(s, OWN, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G17', 'ranges from measurements');

  s = D.slide(
    'Text left',
    'Way 3, feel: how heavy is this parcel?',
    [
      'You lift an unknown bag carefully first. After a moment you know its weight, and you choose the right force.',
      'The cart can do the same. It pushes with 12 N for 0.16 s and measures how fast it speeds up.',
      'Slow start: heavy parcel. The formula gives the mass.',
      'Then it takes the pull and the brake that belong to this mass. This is called **adaptation**.',
    ],
    `ADAPTATION (3 min)
BY HAND: real push 10.2 N (12 N x 0.85), friction 2.0 N. The measured acceleration is 2.05 m/s². Mass = 8.2 / 2.05 = 4 kg. So the parcel weighs 2 kg.

Let the class do another one: acceleration 1.025 m/s². Mass = 8 kg, parcel 6 kg.

THE STEPS in our program:
1. Before the drive, a table with good pairs for 13 masses between 2 and 8 kg was trained in simulation.
2. 0 to 0.16 s: push with 12 N. The first 50 ms nothing happens (delay).
3. The program compares the speed at 90 ms and at 150 ms and calculates the mass. At 160 ms it chooses the pair.
4. It takes the pair from the table and drives.

WHAT MUST BE KNOWN? Friction, delay and the strength of the motor. We measured them with way 1. If they are wrong, the mass is wrong, too (C2.G18).

ROBOT DOGS do this with a second small network. It looks at the last half second of the movement and estimates what is different. This is described in C2.G18.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.2);
  D.txt(s, 'From the acceleration to the mass', { x: 5.95, y: 1.43, w: 6.5, h: 0.42, fontSize: 18, bold: true, color: X.S });
  D.eq(s, 'C2_part2_eq_mass', 5.95, 1.85, { fs: 22, w: 6.55, h: 1.6 });
  D.card(s, 5.7, 3.7, 7.03, 1.5);
  D.eq(s, 'C2_part2_eq_massn', 5.95, 3.7, { fs: 21, w: 6.55, h: 1.5 });
  D.card(s, 5.7, 5.35, 7.03, 1.1);
  D.txt(s, 'The cart alone weighs 2 kg, so **the parcel weighs 2 kg**.', { x: 5.95, y: 5.35, w: 6.55, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Result: feeling the parcel saves time',
    [
      'Left: one pair of numbers for all parcels, trained in many worlds. Average **1.35 s**.',
      'Right: the cart first feels the parcel for 0.16 s, then chooses its numbers. Average **1.03 s**.',
      'The empty cart gains most: 0.73 s instead of 1.36 s.',
      'It does not have to be careful for a parcel that it does not carry.',
    ],
    `COMPARE (2 min)
Times with one pair: 1.36, 1.33, 1.33, 1.25, 1.08, 1.75 s. With feeling: 0.73, 0.87, 0.98, 1.09, 1.18, 1.34 s.

LOOK AT THE 4 KG PARCEL: 1.08 s against 1.18 s. Here the common pair happens to fit, and the 0.16 s of feeling are lost time. Adaptation pays when the worlds are very different.

ALL PARCELS ARRIVE in both cases.

WHY 1.35 s AND NOT 1.38 s as in the exercise? This is a separate calculation. Both sides were trained with 4,000 pairs in place of 300, and with the right strength of the motor. The common pair here is 279 and 98.

THE CALCULATION has no noise. With a noisy speed sensor the estimate would be worse: at 0.15 s a cart of 5 kg is estimated with a spread of about half a kilogram (C2.G18).

Ask: "What would you do if the parcel can slide on the cart?" Feel again from time to time.`,
  );
  await fig(s, G + 'C2_part2_topic3_adapt.gif', 'Animation: left, six carts with one common pair of numbers arrive after 1.08 to 1.75 seconds; right, carts that feel their load first arrive after 0.73 to 1.34 seconds', {
    key: '**First feel, then drive:** 1.03 s instead of 1.35 s on average.',
    src: 'Our own calculation with the values of the test world, without noise.',
  });
  D.deeper(s, 'C2.G18', 'estimate while driving');

  s = D.slide(
    'Text left',
    'Way 4: go up in small steps',
    [
      'Do not jump from the simulation to full speed. Climb this ladder.',
      'Go up only when the step below has worked several times. If something surprises you, go one step down and find out why.',
      'Take the surprise back into the simulation: measure what was different. After that, the simulation is better than before.',
    ],
    `THE LADDER (3 min)
SAFETY, steps 3 to 5: nobody is within reach while the power is on, the speed is low at first, and a separate protective stop works without the program. A low speed or a small force alone protects nobody. An emergency stop is an additional measure and replaces no other protection.
Before hands go near the robot (wheels in the air, propellers off, a cable to repair): the robot is down on a support, its power is disconnected, and this is checked.

From bottom to top:
1. PRACTICE SIMULATION: fast, many tries. Make it harder than necessary before you leave it: push the simulated robot, switch a sensor off for a moment, change the floor.
2. SECOND SIMULATOR: finds programs that use a mistake of the first one. This is what Webots does for our cart.
3. REAL ROBOT, WITHOUT CONTACT: wheels in the air, free space around the arm, propellers taken off. Then everybody steps back and the power comes on. Does it turn in the right direction? Do the values of the sensors make sense?
4. SLOW AND WEAK: for example one tenth of the speed, a limit for the force, no parcel. How slow is slow enough? The risk assessment of your laboratory decides, and no number on a slide.
5. FASTER, THEN HEAVIER: behind a fence, one change at a time. First more speed without a parcel, then a small parcel at low speed, and so on until full speed and full load.

WHAT CAN GO WRONG at step 3 that no simulation shows? A swapped cable, a sensor that is mounted upside down.

Ask: "Which step do people like to skip?" The third.`,
  );
  {
    const L = [
      ['Faster, then heavier', 'one change at a time, behind a fence', X.A],
      ['Slow, weak, empty', 'limits for speed and force', 'B26B00'],
      ['Real robot, wheels in the air', 'directions and sensors', X.T],
      ['A second simulator', 'other physics, other mistakes', X.S],
      ['The practice simulation', 'many tries, nothing breaks', X.DK],
    ];
    L.forEach((q, i) => box(s, q[0], q[1], 5.7 + (4 - i) * 0.55, 1.35 + i * 0.83, 7.03 - (4 - i) * 0.55, 0.74, q[2], { fs: 17, fs2: 14 }));
  }
  D.card(s, 5.7, 5.6, 7.03, 0.95);
  D.txt(s, '**Change one thing at a time.** On the real robot: nobody within reach, and a separate protective stop.', { x: 5.95, y: 5.6, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Before a real robot moves for the first time',
    null,
    `A LIST FOR THE LABORATORY (3 min)
Read it aloud with the group before every first test. It takes one minute.

NOBODY WITHIN REACH: no hands, hair or feet. Whoever has to touch the robot first puts it down on a support, disconnects its power and checks this. An emergency stop is not enough for that. A drone on a desk is tested without propellers, always.
PROTECTIVE STOP: a separate one that works without your program, for example a door contact at the fence. The responsible person tests it; you look at the record of the test. An arm or a drone can fall when the power is cut: know this before.
EMERGENCY STOP: within reach of the person who watches. It is an additional measure and replaces no other protection.
LIMITS: set them in the motor controller, one level below your program. Then a wrong line of code cannot exceed them. A low speed alone protects nobody.
RIGHT RECEIVER: a robot listens to messages. Make sure that your simulation and the real robot do not listen to the same ones (C2.6 comes back to this).
WHAT DO I EXPECT? If you cannot say it, you cannot notice that something is wrong.

This list does not replace the risk assessment and the safety rules of your laboratory. Lecture E3 is about safety, with the standards.`,
  );
  rows(
    s,
    [
      ['Nobody within reach', 'no hands, hair or feet; wheels in the air or propellers off', X.A],
      ['Protective stop', 'a separate one that works without your program, and it was tested', X.A],
      ['Limits', 'low speed; speed and force are limited below your program', X.S],
      ['Right receiver', 'the command goes to the robot that you mean', X.T],
      ['Expectation', 'you have said aloud what will happen in the first second', X.T],
      ['Recording', 'commands and sensors are saved, so that you can compare later', X.INK],
    ],
    0.6, 1.35, 12.13, 0.72, 0.1, 2.9, { f1: 20, f2: 18 },
  );
  D.txt(s, 'If one line is missing, the robot waits. An emergency stop is an extra and replaces none of these. **More: lecture E3.**', { x: 0.6, y: 6.32, w: 12.1, h: 0.42, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Three real robots that crossed the gap',
    null,
    `REAL RESULTS (3 min)
These three are real robots. The numbers come from the papers. The pictures are drawn from free models of similar robots: the dog is a later version of ANYmal, the hand is of the same maker, and the drone is another one. The authors show videos of the real robots on their pages.

ANYMAL (2019): walking learned in about four hours of computing on a normal desktop computer. The motors were replaced by a learned model.

THE HAND (2019): the program that moves the fingers was trained only in simulation, with ranges that grew by themselves during the training. The test: ten tries of one fixed sequence with 43 steps (26 turns of a face and 17 flips of the whole cube). Six of the ten tries reached at least half of it (22 steps), two reached the end. The order of the turns was calculated by a normal program for the cube. Only the movements of the fingers were learned.

SWIFT (2023): a racing drone against three champions. 5 of 9, 4 of 7 and 6 of 9 races won, together 15 of 25. They corrected the simulation with about 50 seconds of real flight and trained again. This is ways 1 and 4 together. It also flew the fastest race of the event. It lost some races by collisions: the program did not take less risk when it was in front.

Ask: "Which of our ways do you see in which project?"`,
  );
  [
    ['ANYmal', 'robot dog, 2019', '1.5 m/s', 'faster than all earlier programs on this robot', 'Way 1: motor model learned from less than 4 min of data. Way 2: small random changes.', X.S],
    ['Robot hand', 'cube puzzle, 2019', '6 of 10', 'tries reached half of a long sequence, 2 of 10 the whole', 'Way 2: random worlds, whose ranges grow during the training.', X.T],
    ['Swift', 'racing drone, 2023', '15 of 25', 'races won against three human champions', 'Way 1: corrected with about 50 s of real flight, then trained again.', X.A],
  ].forEach((c, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 5.0);
    D.txt(s, c[0], { x: x + 0.25, y: 1.42, w: 3.4, h: 0.45, fontSize: 23, bold: true, color: c[5] });
    D.txt(s, c[1], { x: x + 0.25, y: 1.87, w: 3.4, h: 0.33, fontSize: 15, color: X.G });
    D.img(s, A + `C2_part2_topic3_three_${['dog', 'hand', 'drone'][i]}.jpg`, x + 0.25, 2.2, 3.39, 1.49, ['Drawing of a robot dog, model ANYmal C', 'Drawing of a robot hand, model Shadow Hand', 'Drawing of a drone with four propellers, model Skydio X2'][i]);
    D.txt(s, c[2], { x: x + 0.25, y: 3.7, w: 3.4, h: 0.65, fontSize: 32, bold: true, valign: 'middle' });
    D.txt(s, c[3], { x: x + 0.25, y: 4.35, w: 3.4, h: 0.7, fontSize: 16 });
    D.txt(s, c[4], { x: x + 0.25, y: 5.15, w: 3.4, h: 1.1, fontSize: 16 });
  });
  src(s, `${cites('hwangbo2019', 'openai2019', 'kaufmann2023')}. Drawings: free models of similar robots, ${cites('menagerie')}.`);

  s = D.slide(
    'Title only',
    'You decide: which way fits?',
    null,
    `DISCUSSION (3 min)
Four groups, one case each, two minutes. Each group names one or two of the four ways and gives a reason. The next slide shows one possible answer.`,
  );
  rows(
    s,
    [
      ['A  Robot arm in a factory', 'It moves the same part 5,000 times a day, always in the same way.', X.S],
      ['B  Robot dog on a farm', 'Mud, grass, stones, and a load that changes every day.', X.T],
      ['C  Small drone', 'You have changed the battery. The new one is 60 g heavier.', X.A],
      ['D  Gripper for tomatoes', 'No simulator describes how a ripe tomato is squeezed.', 'B26B00'],
    ],
    0.6, 1.4, 12.13, 0.98, 0.16, 3.9, { f1: 20, f2: 19 },
  );
  D.txt(s, '**Measure, vary, feel, small steps:** which one do you start with, and why?', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 20 });

  s = D.slide(
    'Title only',
    'One possible answer',
    null,
    `ANSWERS (2 min)
Other answers can be right too, if the reason is good.

A: everything stays the same, so an exact measurement pays. The gain is speed: no reserve for worlds that never come.
B: mud cannot be measured before. Many worlds in the training, and an estimate during walking.
C: one number has changed and it is known. Put 60 g into the model. If the battery is changed often, let the drone feel its weight: how much thrust does it need to hover?
D: the simulation is the weak point here. Learn from real grasps, begin with a small force, and measure the force in the fingers. A3 and B3 are about such sensors.

IN ALL FOUR CASES way 4 belongs to it.`,
  );
  D.table(
    s,
    [
      ['Case', 'Start with', 'Reason'],
      ['**A  Arm in a factory**', '[[s|measure]]', 'nothing changes, so one exact measurement is enough'],
      ['**B  Dog on a farm**', '[[t|vary]], then [[a|feel]]', 'the ground is different at each step'],
      ['**C  Drone, new battery**', '[[s|measure]] (a scale)', 'one known number has changed'],
      ['**D  Gripper for tomatoes**', 'real tries, then [[t|learn]]', 'the simulation does not contain the important thing'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 3.4, 5.13], fs: 19, rowH: [0.52, 0.9, 0.9, 0.9, 0.9] },
  );
  D.txt(s, '**Small steps** belong to every case.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 20 });

  // ════════════════ C2.5
  D.section('C2.5 Invented pictures', 'C2.5');

  s = opener(
    'C2.5',
    'Can a camera learn from invented pictures?',
    ['The same cup in worlds that do not exist. The program that draws the picture also draws the white box, because it has put the cup there.'],
    'About 28 minutes',
    `Transition slide (2 min).
None of these pictures is a photo. The colours are absurd on purpose. The white box around the cup was not drawn by a person.

Ask: "Why would you show a robot a table with purple stripes?" Let them guess. The answer comes in the experiment.

In C2.3 the movement had a gap between simulation and reality. Here it is the camera that has one: pictures from a program look different from photos.`,
  );
  await D.fit(s, G + D.fullName('c2_s2.gif'), 7.2, 0.75, 5.7, 5.9, 'Animation: the same cup on a table with changing colours, patterns and lights; a white box always marks the cup');

  s = D.slide(
    'Text top',
    'How does a camera program learn?',
    ['A rule that finds the cup in a million coloured dots is hard to write by hand. So the program learns from pictures with the right answer.'],
    `LEARNING FROM EXAMPLES (3 min)
Walk along the arrows with one picture.

NEURAL NETWORK: a long calculation with many adjustable numbers. Ours has 28,642. At the beginning they are random, and the answers are nonsense.
LABEL: the right answer that belongs to a picture. Here: the place of the cup on the table, in centimetres.
COMPARE: the distance between the answer of the network and the label is the error.
CHANGE: all numbers are moved a little in the direction that makes the error smaller. This is done 3,000 times, each time with 64 pictures.

TEST SET: pictures that were never used in the training. A network can learn its training pictures by heart. Only new pictures show whether it has learned what a cup looks like.

D0 explains how the numbers are changed. D1 is about finding objects in pictures. For today this picture is enough.`,
  );
  {
    const b = [
      ['Picture', 'with a cup somewhere', X.S],
      ['Neural network', '28,642 adjustable numbers', X.T],
      ['Answer', '“12 cm to the left”', X.A],
      ['Compare', 'with the right answer: the **label**', X.DK],
    ];
    b.forEach((q, i) => {
      const x = 0.6 + i * 3.12;
      box(s, q[0], q[1].replace(/\*\*/g, ''), x, 2.5, 2.75, 1.2, q[2], { fs: 19, fs2: 15 });
      if (i < 3) D.line(s, x + 2.79, 3.1, x + 3.08, 3.1, { arrow: true, w: 2.5, color: X.INK });
    });
    D.line(s, 11.33, 3.75, 11.33, 4.25, { w: 2.5, color: X.T });
    D.line(s, 11.33, 4.25, 5.1, 4.25, { w: 2.5, color: X.T });
    D.line(s, 5.1, 4.25, 5.1, 3.75, { w: 2.5, color: X.T, arrow: true });
    D.txt(s, 'change the numbers a little, then take the next pictures', { x: 5.3, y: 4.32, w: 5.9, h: 0.35, fontSize: 15, bold: true, color: X.T, align: 'center' });
  }
  rows(
    s,
    [
      ['Label', 'the right answer to a picture, for example the place of the cup', X.INK],
      ['Test set', 'pictures that the network has never seen; only they show what it has learned', X.INK],
    ],
    0.6, 4.95, 12.13, 0.68, 0.1, 2.2, { f1: 19, f2: 18 },
  );
  D.txt(s, 'More about networks in D0, about cameras that find objects in D1.', { x: 0.6, y: 6.5, w: 12.1, h: 0.3, fontSize: 14, color: X.G });

  s = D.slide(
    'Text left',
    'Who gives the right answers?',
    [
      'A training set for a warehouse robot could have **10,000 photos with 5 objects each**.',
      'Somebody has to draw a box around every object. In a study a fast method needed 7 seconds per box, the usual one 35 seconds with its check.',
      'A program that draws the picture knows the answers already, because it has put the objects there.',
      'Pictures made by a program are called **synthetic data**.',
    ],
    `THE COST OF ANSWERS (2 min)
BY HAND: 10,000 x 5 = 50,000 boxes. 50,000 x 7 s = 350,000 s = 97 hours, more than two weeks of work. With 34.5 s per box: 479 hours, twelve weeks.

THE TIMES come from a study with paid workers on the internet: 7.0 s per box if they click on the four outermost points of the object, against 34.5 s with the usual method (25.5 s for drawing, 9.0 s for checking).

THE COMPUTER: we measured ${T_PIC} per picture of 640 x 480 dots with areas and distances, on ${T_COMP}. This makes about ${T_TOTAL} for 10,000 pictures, without building the scene and without writing the files. More realistic pictures with reflections take seconds to minutes each.

NOT IN THIS CALCULATION: somebody must build the 3D models and the scene first. This can take days.

SOME ANSWERS CANNOT BE DRAWN by hand at all: the exact distance of every dot, or the angle of a cup.`,
  );
  [
    ['A person, 7 s per box', 'C2_part2_eq_cost', X.A],
    ['A program, one picture after the other', 'C2_part2_eq_rend', X.S],
  ].forEach((c, i) => {
    const y = 1.35 + i * 1.95;
    D.card(s, 5.7, y, 7.03, 1.8);
    D.txt(s, c[0], { x: 5.95, y: y + 0.1, w: 6.5, h: 0.42, fontSize: 19, bold: true, color: c[2] });
    D.eq(s, c[1], 5.95, y + 0.55, { fs: 22, w: 6.55, h: 1.15 });
  });
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.txt(s, 'The program needs a scene first: 3D models, lights, a camera. **Building it is the real work.**', { x: 5.95, y: 5.25, w: 6.55, h: 1.2, fontSize: 18, valign: 'middle' });
  src(s, `${cites('papadopoulos2017')}. Pictures: our own measurement, ${T_COMP}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'One scene, every answer for free',
    [
      'The program knows where each object stands. So it can write down any answer you need.',
      '**Boxes:** where is which object?',
      '**Areas:** which dot belongs to which object?',
      '**Distance:** how far away is each dot? Red is near, blue is far.',
      'All answers are exact. Labels from people have small errors.',
    ],
    `FOUR ANSWERS (2 min)
Top left: the picture, as the network sees it.
Top right: the distance of each dot, in colours. A person could not draw this.
Bottom left: each dot has the number of its object (segmentation).
Bottom right: boxes with names.

One more answer is not drawn here: the exact place and direction of each object in 3D. A gripper needs this one.

Ask: "Which answer does a robot need that must not drive over cables?" Areas: cables are thin and lie diagonally, a box would contain mostly floor.`,
  );
  [
    ['c2_lab1.jpg', 'the picture', 'A rendered table with a cup and six other objects'],
    ['c2_lab2.jpg', 'distance', 'The same scene as a map of distances: near parts red, far parts blue'],
    ['c2_lab3.jpg', 'areas', 'The same scene with one flat colour for each object'],
    ['c2_lab4.jpg', 'boxes', 'The same scene with a named box around each object'],
  ].forEach((c, i) => {
    const x = 5.7 + (i % 2) * 3.58,
      y = 1.35 + Math.floor(i / 2) * 2.6;
    D.img(s, A + D.fullName(c[0]), x, y, 3.0, 2.25, c[2]);
    D.txt(s, c[1], { x, y: y + 2.26, w: 3.0, h: 0.3, fontSize: 15, bold: true, align: 'center' });
  });

  s = D.slide(
    'Text left',
    'Random numbers decide how the world looks',
    [
      'The program changes everything that is **not** important: colours, patterns, light, camera, other objects.',
      'Only the shape of the cup and its reddish colour stay similar.',
      'So a certain table or a certain light is no reliable hint. Only the cup is in every picture.',
      'It is the same idea as the many practice worlds of the cart: **domain randomisation**, now for pictures.',
    ],
    `STRANGE ON PURPOSE (2 min)
Ask: "What do all 24 pictures have in common?" The cup: its shape and its reddish colour. This is what the network can learn.

WHAT IS RANDOM HERE: the pattern of table and wall (one colour, gradient, squares, stripes, clouds), direction, colour and strength of the light, 0 to 6 other objects with random colours, the camera (a few centimetres and degrees), noise and blur.

THE IDEA (Tobin and others, 2017): if the variety is large enough, a real photo is only one more variant. They trained with such pictures only and found objects in real photos with an average error of about 1.5 cm.

A SEARCH FINDS LOOPHOLES, again: if the table is always brown and the light always comes from the left, the network may learn the shadow in place of the cup.

DO NOT PROMISE TOO MUCH: variety makes such hints unreliable. Which part of a picture our network really uses, we did not test (C2.G20).`,
  );
  await D.fit(s, A + D.fullName('c2_grid.jpg'), 5.7, 1.35, 7.03, 2.75, 'Twenty-four small pictures of the same cup with random tables, walls, lights and other objects');
  D.card(s, 5.7, 4.3, 7.03, 2.15);
  D.txt(s, ['Changes in every picture: **table, wall, light, other objects, camera, noise**', 'Stays similar: **the cup**'], { x: 5.95, y: 4.3, w: 6.55, h: 2.15, fontSize: 20, valign: 'middle', paraSpaceAfter: 10 });
  src(s, `Idea: ${cites('tobin2017')}. All pictures are our own.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G20', 'which variety matters?');

  s = D.slide(
    'Title only',
    'Our experiment: where is the cup?',
    null,
    `THE EXPERIMENT (3 min)
The task: look at a small picture (64 x 64 dots) and say where the cup stands on the table, in centimetres.

SAY IT CLEARLY: the "photos" in this experiment are NOT real photos. They are rendered as well, but with other rules: a wooden table, a patterned wall, warm light from the side, a camera that is mounted a little differently, colour error, darker corners, noise and JPEG compression. We need a stand-in, because then the exact place of the cup is known. A real camera has more surprises than this.

NUMBERS: 6,000 clean pictures, 6,000 varied pictures, 800 stand-in photos for training, and for each test 800 pictures that no network has seen. Every set was made with its own random numbers.

FIVE RUNS of each training, with other start numbers. We show the middle value and the spread.

CONTROL: a program that always answers "in the middle of the table" is wrong by 27 cm on average. A network that is not better than this has learned nothing useful.

The network and all numbers: C2/C2_part2_cup_finder_*.py.`,
  );
  [
    ['c2_k1.jpg', '6,000 clean pictures', 'always the same table, wall and light', X.A, 'Three pictures of a cup on a plain table, always with the same colours'],
    ['c2_k2.jpg', '6,000 varied pictures', 'random tables, walls, lights, objects', X.S, 'Three pictures of a cup in strange, random worlds'],
    ['c2_k3.jpg', '800 “photos” for the test', 'a wooden table, never seen in the training', X.INK, 'Three pictures that look like photos: a cup and other objects on a wooden table'],
  ].forEach((c, i) => {
    const y = 1.35 + i * 1.62;
    D.card(s, 0.6, y, 12.13, 1.5);
    D.img(s, A + D.fullName(c[0]), 0.75, y + 0.1, 3.97, 1.3, c[4]);
    D.txt(s, c[1], { x: 5.0, y: y + 0.2, w: 7.5, h: 0.5, fontSize: 21, bold: true, color: c[3], valign: 'middle' });
    D.txt(s, c[2], { x: 5.0, y: y + 0.72, w: 7.5, h: 0.5, fontSize: 18, valign: 'middle' });
  });
  D.txt(s, 'The “photos” are **stand-ins: also made by a program**, but with other rules. Real cameras have more surprises.', { x: 0.6, y: 6.25, w: 12.1, h: 0.42, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Predict: which network finds the cup?',
    null,
    `PREDICT (1 min)
The table is about 1.2 m wide. Let the class write down two numbers: the typical error in centimetres for network 1 and for network 2.

HELP: whoever always answers "in the middle of the table" is wrong by 27 cm.

Both networks are equally large and were trained equally long. On new pictures of its own kind, network 1 is wrong by only 0.2 cm, network 2 by 2.7 cm.`,
  );
  choices(
    s,
    [
      ['Network 1', 'Trained with 6,000 clean pictures. On new clean pictures its typical error is only 0.2 cm.', 23],
      ['Network 2', 'Trained with 6,000 varied pictures. On new varied pictures its typical error is 2.7 cm.', 23],
    ],
    1.35,
    2.2,
  );
  D.card(s, 0.6, 3.85, 12.13, 1.7);
  D.txt(s, ['Now both look at 800 “photos” of a wooden table. They have never seen this table.', 'How many centimetres are they wrong? The answer “always in the middle” is wrong by 27 cm.'], { x: 0.95, y: 3.85, w: 11.4, h: 1.7, fontSize: 21, valign: 'middle' });
  D.txt(s, 'Write down two numbers. The next slide shows the result.', { x: 0.6, y: 5.9, w: 12.1, h: 0.45, fontSize: 19, bold: true });

  s = D.slide(
    'Text left',
    'Result: the varied pictures win',
    [
      '**Clean pictures:** typical error **32 cm**. This is worse than always answering “in the middle”.',
      '**Varied pictures:** typical error **5 cm**. In five trainings it was between 3.7 and 5.9 cm.',
      'The first network was nearly perfect at home. It works only for the table of its training.',
      'Look at the last two pictures: with a partly hidden cup the second network fails, too.',
    ],
    `RESULT (3 min)
"Typical error" is the middle value (median): half of the 800 answers are better, half are worse.

CLEAN: 31.6 cm in the middle of five runs, from 30.3 to 32.5. 2% of the answers are closer than 5 cm.
VARIED: 5.2 cm, from 3.7 to 5.9. 48% of the answers are closer than 5 cm. But the middle value hides the bad ones: 5% of the answers are wrong by more than 43 cm.

THE PICTURES are four more photos of the same kind (they do not belong to the 800). We chose them to show two good answers and two failures. Networks of the first start number. Circle: the cup. Cross: the answer. In pictures 3 and 4 a bottle or a box hides part of the cup.

THE SAME PATTERN AS WITH THE CART: excellent in the practice world, useless outside. And a more careful training is a little worse at home (2.7 instead of 0.2 cm), but it works elsewhere.

IS 5 CM GOOD ENOUGH? To answer this for a gripper you need its opening, the width of the cup and the direction of the grasp. With an opening of 8 cm and a cup of 7 cm only half a centimetre is left on each side. The next slide makes it better.`,
  );
  await fig(s, A + 'C2_part2_topic5_found.jpg', 'Four photos, twice: above, the answers of the network trained with clean pictures are 20 to 49 centimetres off; below, those of the network trained with varied pictures are 4 to 31 centimetres off', {
    key: 'Clean: **32 cm**. Varied: **5 cm**. Always the middle: 27 cm.',
    src: 'Our own experiment, five trainings each, 800 stand-in photos that were not used in the training.',
  });

  s = D.slide(
    'Text left',
    'A few photos help a lot',
    [
      'Now we add some photos with labels to the training.',
      '**20 photos alone** are not enough: 29 cm.',
      '**6,000 invented pictures and 20 photos:** 2.3 cm.',
      'With 100 photos alone the result depends on luck: between 1.2 and 27 cm in five trainings.',
      'With 400 photos alone it is best: 0.7 cm. With real photos, somebody has to label them all.',
    ],
    `MIX THEM (3 min)
Each dot is one training. The line connects the middle values. The scale at the side is stretched: from 0.5 to 1 is as far as from 5 to 10.

MIDDLE VALUES in cm:
photos alone: 20 photos 28.9; 100 photos 3.4; 400 photos 0.71.
invented pictures first, then both together: 0 photos 5.2; 20 photos 2.3; 100 photos 1.6; 400 photos 1.3.

LOOK AT 100 PHOTOS ALONE: 1.2, 2.4, 3.4, 4.1 and 27 cm. The same 800 photos to choose from, the same program, another start number. If we had run it only once, we could have told you any of these results. In an earlier version of this lecture we did exactly that, and the claim was wrong.

HOW LONG WAS THE TRAINING? One step uses 64 pictures. Photos alone: 1,500 steps. Invented pictures: 3,000 steps, then 1,000 more steps with 48 invented pictures and 16 photos each. Is this fair? We repeated the trainings with 4,000 steps for all. Photos alone: 29 cm with 20, 2.3 cm with 100 (from 1.0 to 27), 0.65 cm with 400. Invented pictures alone: 4.6 cm. So the result stays the same.

WHY IS THE MIX NOT BEST WITH 400? Three of four pictures in each step are still invented ones, so the network also has to stay good in strange worlds. The next slide shows what this is good for.

IN THE LITERATURE: Tremblay and others (2018) found the same for cars in photos: invented pictures plus real ones were better than the real ones alone.`,
  );
  await fig(s, A + 'C2_part2_topic5_photos.png', 'Chart of the middle error over the number of photos: photos alone fall from 29 centimetres with 20 photos to 0.7 with 400; with 6,000 invented pictures the error falls from 5 to 1.3 centimetres', {
    key: '**Invented pictures and 20 photos** do the work of about 100 photos.',
    src: `Our own experiment. Similar result with real photos: ${cites('tremblay2018')}.`,
  });

  s = D.slide(
    'Text left',
    'Then the robot moves to another room',
    [
      'New table, new wall, light from the other side. We test the same networks again, without new training.',
      'Trained with **400 photos alone:** 0.7 cm at home, **13 cm** in the new room.',
      'Trained with **invented pictures and 400 photos:** 1.3 cm at home, **5 cm** in the new room.',
      'All photos came from one room. The network without invented pictures works well only there.',
    ],
    `ANOTHER ROOM (2 min)
Left the chart from the last slide, right the same networks in a second room. It is a stand-in as well: a darker table with another grain, another wall, a cooler light from the left.

MIDDLE VALUES in the new room, in cm:
photos alone: 20 photos 27; 100 photos 18; 400 photos 13 (five trainings: 8.6 to 21.7).
with invented pictures: 0 photos 10; 20 photos 6.7; 100 photos 6.0; 400 photos 4.9 (3.8 to 6.0).

WHAT IT MEANS FOR YOUR PROJECT: a test in the same room does not say how it works in the next room. Test where the robot will work. And take the photos for the training in several rooms.

Ask: "Your robot was trained with photos from the laboratory in summer. What will be different in January?" Light, curtains, clothes, the place of the tables.`,
  );
  await fig(s, A + 'C2_part2_topic5_rooms.png', 'Two charts: in the room of the photos the error falls to 0.7 centimetres; in another room photos alone stay at 13 centimetres or worse, invented pictures with photos reach 5', {
    key: 'A very good test result can belong to **one room** only.',
    src: 'Our own experiment with stand-in photos, five trainings each.',
  });

  s = D.slide(
    'Title only',
    'What invented pictures often leave out',
    null,
    `WHAT IS MISSING (2 min)
Take a mug or a glass and a phone camera to class. Hold the glass in front of the camera and move it quickly. Then show the picture.

GLASS: light goes through it and is bent. Simple rendering programs, also ours, do not calculate this. Slower ones do.
FAST MOVEMENT: the picture is smeared. Easy to add, often forgotten.
DIRT: fingerprints, scratches, a drop on the lens.
RARE THINGS: a cup that lies on its side, a child's drawing of a cup, two cups in each other. The program contains only what somebody has thought of.
WRONG FREQUENCY: in an invented set each object may appear equally often. In reality you see 200 cups and one pair of scissors.

WHEN ARE INVENTED PICTURES THE RIGHT CHOICE? Screws in a box: yes, an exact drawing of each part exists. Is a tomato ripe? No, the colour is the task, and photos of tomatoes are cheap. A toy robot that follows a black line? It needs no network at all, ten lines of code are enough.

Ask: "What will your robot see in the first week that you have not put into the program?"`,
  );
  {
    const L = [
      ['Glass and metal', 'Light passes through or is reflected. **Help:** a slower program that follows the light, or real photos.', X.S, md.MdLocalBar],
      ['Fast movement', 'A fast object is smeared. **Help:** add the faults of your own camera to the pictures.', X.A, md.MdMotionPhotosOn],
      ['Dirt and wear', 'Fingerprints on the lens, a cup with a stain. **Help:** look at real photos first, make a list.', 'B26B00', md.MdCleaningServices],
      ['Rare things', 'A cup that lies on its side. **Help:** collect the failures of the real robot.', X.T, md.MdQuestionMark],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 1.4, 2.86, 3.7);
      D.dot(s, x + 0.22, 1.62, 0.75, L[i][2], '');
      await D.icon(s, L[i][3], x + 0.345, 1.745, 0.5, 'FFFFFF', L[i][0]);
      D.txt(s, L[i][0], { x: x + 0.22, y: 2.5, w: 2.5, h: 0.5, fontSize: 21, bold: true, color: L[i][2] });
      D.txt(s, L[i][1], { x: x + 0.22, y: 3.05, w: 2.5, h: 1.95, fontSize: 17 });
    }
  }
  D.card(s, 0.6, 5.4, 12.13, 1.1);
  D.txt(s, 'An invented picture contains only what somebody has put into the program. **The test needs real photos.**', { x: 0.9, y: 5.4, w: 11.5, h: 1.1, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Four rules for a fair test',
    null,
    `A FAIR TEST (3 min)
1. REAL PHOTOS FOR THE TEST. Our experiment used stand-ins, because we wanted to show the idea with exact numbers. For your robot this is not enough: photograph the real table with the real camera.

2. SET THEM ASIDE FIRST. Before the training starts, put the test photos into a separate folder. If you look at the test result, change something, and test again with the same photos, they slowly become training photos.

3. OTHER PLACES, OTHER DAYS. Twenty photos in a row from the same position are almost one photo.

4. SEVERAL RUNS. Show the middle and the spread.

WHICH PICTURES FOR WHAT?
Invented: many examples, exact labels, dangerous or rare situations.
Real for training: a small number, from several places.
Real for the test: always.

PEOPLE IN PHOTOS: ask before you photograph, and do not publish faces. Data protection laws apply also in a student project.`,
  );
  rows(
    s,
    [
      ['1  Real photos', 'The test photos come from the real camera, at the place where the robot will work.', X.S],
      ['2  Set aside', 'They are put away before the training starts, and never used for it.', X.T],
      ['3  Several places', 'Other tables, other light, other days.', X.A],
      ['4  Several runs', 'Train at least five times. Show the middle value and the spread.', X.INK],
    ],
    0.6, 1.4, 12.13, 0.95, 0.15, 3.3, { f1: 22, f2: 19 },
  );
  D.txt(s, '**For training** you can mix invented and real pictures. **For the test, only real ones count.**', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 20 });

  // ════════════════ C2.6
  D.section('C2.6 Digital twins and test benches', 'C2.6');

  s = opener(
    'C2.6',
    'A simulation next to the real robot',
    ['Until now the simulation came first and the robot later. Here both run at the same time and exchange numbers.'],
    'About 30 minutes',
    `Transition slide (2 min).
Left stands for the real arm, right for its copy in the computer. In this animation both are simulated: it shows the idea.

Measurements go to the copy. Advice and new settings come back.

Ask: "What can you do with a copy that always knows the state of the real robot?" Collect three ideas. Compare them with the slide on uses.`,
  );
  await D.fit(s, G + D.fullName('c2_s3.gif'), 7.2, 0.75, 5.7, 5.9, 'Animation: a robot arm and a transparent copy of it move together; dots run from the arm to the copy and back');

  s = D.slide(
    'Text top',
    'Model, shadow or twin?',
    ['Many products are called “digital twin”. One question sorts them: **which values travel by themselves, without a person?**'],
    `THREE WORDS (3 min)
The order model, shadow, twin was proposed by Kritzinger and others in 2018, after they had read many publications in which everything was called "twin".

MODEL: somebody types in new values. Example: our practice world, corrected once with the measured friction.
SHADOW: the measured values arrive by themselves, for example every minute. The copy follows the robot. A person looks at it and decides.
TWIN: in addition, the copy changes something at the robot without a person. Example: it finds that a parcel is heavy and sends a lower speed.

THE EXAMPLES IN THE TABLE are ours.

A TWIN CAN DO DAMAGE, because it changes the real robot by itself. So it needs limits: which values may it change, and by how much? A twin is an ordinary program. Its alarms and limits protect the machine and the work. They are no protective device for people.

Two boxes that look the same on a poster can be very different. Ask the seller: "Which values go in by themselves? Which ones come out by themselves?"`,
  );
  D.table(
    s,
    [
      ['', 'Digital model', 'Digital shadow', 'Digital twin'],
      ['**From the robot to the copy**', 'by hand', '[[s|automatic]]', '[[s|automatic]]'],
      ['**From the copy to the robot**', 'by hand', 'by hand', '[[a|automatic]]'],
      ['**Example: our cart**', 'we type in the measured friction once', 'the copy receives position and speed all the time', 'the copy notices a heavy parcel and lowers the speed'],
    ],
    { x: 0.6, y: 2.15, w: 12.13, colW: [3.2, 2.8, 3.0, 3.13], fs: 18.5, rowH: [0.52, 0.8, 0.8, 1.35] },
  );
  D.txt(s, 'A twin changes the real robot without asking. **So it needs limits for what it may change.**', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, `The three words after ${cites('kritzinger2018')}. Table and examples are our own.`);

  s = D.slide(
    'Title only',
    'Which of the three is it?',
    null,
    `QUESTION (2 min)
Two minutes in pairs. For each case ask the two questions of the table: do values from the real thing arrive by themselves? Does the copy change the real thing by itself?

The next slide has the answers.

CASE 4 is history. After the explosion on the way to the Moon, astronauts on the ground worked in the training simulators in Houston and at the Kennedy Space Center. They tried out new procedures before these were read up to the crew by radio.`,
  );
  rows(
    s,
    [
      ['1  Building plan in 3D', 'An architect changes it when somebody has moved a wall.', X.INK],
      ['2  Map on your phone', 'It shows where the bus is now. You decide which one to take.', X.INK],
      ['3  Heating of a school', 'A computer model of the building receives the temperatures and moves the valves.', X.INK],
      ['4  Apollo 13, April 1970', 'Astronauts on the ground tried out new procedures in simulators, then told the crew by radio.', X.INK],
    ],
    0.6, 1.4, 12.13, 0.98, 0.16, 3.9, { f1: 20, f2: 18.5 },
  );
  D.txt(s, '**Model, shadow or twin?** Decide for each case, and give the reason.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 20 });
  src(s, `Case 4: ${cites('compton1989')}, Appendix 8.`);

  s = D.slide(
    'Title only',
    'The answers',
    null,
    `ANSWERS (1 min)
1. Model: both directions by hand.
2. Shadow: the position arrives by itself, but the phone does not steer the bus.
3. Twin: temperatures in, valves out, no person in between.
4. Model, in today's words: people carried the information in both directions. The idea behind it, to try something on a copy before you do it on the real thing, is the same as today. The words "digital twin" came decades later.

Ask for more examples from the class: navigation in a car (shadow), autopilot with a model of the aircraft (the model is part of the controller; people argue about the word).`,
  );
  D.table(
    s,
    [
      ['Case', 'In', 'Out', 'It is a'],
      ['**1  Building plan**', 'by hand', 'by hand', '[[t|model]]'],
      ['**2  Map with the bus**', 'automatic', 'by hand: you decide', '[[s|shadow]]'],
      ['**3  Heating of a school**', 'automatic', 'automatic: valves', '[[a|twin]]'],
      ['**4  Apollo 13**', 'by radio, by people', 'by radio, by people', '[[t|model]], with today’s words'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 2.9, 3.0, 2.63], fs: 19, rowH: [0.52, 0.85, 0.85, 0.85, 0.85] },
  );
  D.txt(s, 'Case 4 shows the oldest use: **try it on the copy before you do it on the real thing.**', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 20 });

  s = D.slide(
    'Title only',
    'What is a twin used for?',
    null,
    `FOUR USES (3 min)
WATCH: one screen shows 40 robots with their loads and temperatures.
TRY FIRST: a new path is driven on the copy. If the copy does not touch anything, the real arm does it, slowly at first and with nobody within reach. A movement without a collision on the copy is no proof that the real one is safe: the copy does not know everything that stands in the real room, and the steps of C2.3 still apply.
FIND FAULTS: the next slide has an example. After an accident, the recorded movement can be played again on the copy to look for the cause.
PLAN: "What happens if we buy a third robot?"

THE STANDARD: ISO 23247 describes how a twin for a factory is put together. Its parts have numbers: 1 overview and general principles (2021), 2 reference architecture (2021), 3 digital representation of manufacturing elements (2021), 4 information exchange (2021), 5 digital thread for digital twin (2026), and 6 digital twin composition (2026). We know parts 3 to 6 only by title and a short summary. C2.G23 has more.

IN ADVERTISING you read numbers such as "30% less downtime". Ask how they were measured, and compared with what. We do not show such numbers, because we found none that could be checked.`,
  );
  {
    const L = [
      ['Watch', 'See the load, temperature and wear of all robots on one screen.', X.S, md.MdVisibility],
      ['Try first', 'Test a new movement on the copy. Then the robot does it slowly, with nobody within reach.', X.T, md.MdPlayCircle],
      ['Find faults', 'Compare what the robot does with what it should do.', X.A, md.MdTroubleshoot],
      ['Plan', 'What happens with a third robot, or with other parcels?', 'B26B00', md.MdAccountTree],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 1.4, 2.86, 3.45);
      D.dot(s, x + 0.22, 1.62, 0.75, L[i][2], '');
      await D.icon(s, L[i][3], x + 0.345, 1.745, 0.5, 'FFFFFF', L[i][0]);
      D.txt(s, L[i][0], { x: x + 0.22, y: 2.5, w: 2.5, h: 0.5, fontSize: 22, bold: true, color: L[i][2] });
      D.txt(s, L[i][1], { x: x + 0.22, y: 3.05, w: 2.5, h: 1.7, fontSize: 17.5 });
    }
  }
  D.card(s, 0.6, 5.1, 12.13, 1.35);
  D.txt(s, 'The standard **ISO 23247** describes how a twin for a factory is put together. It has six parts (December 2026). Parts 5 and 6 are from 2026: the “digital thread” and the combination of several twins.', { x: 0.9, y: 5.1, w: 11.5, h: 1.35, fontSize: 18.5, valign: 'middle' });
  src(s, `${cites('iso23247-1-2021')}; Parts 2 to 4 (2021), 5 and 6 (2026).`);
  D.deeper(s, 'C2.G23', 'the six parts');

  s = D.slide(
    'Text left',
    'A copy that notices wear',
    [
      'The copy calculates how large the friction in a gear **should** be. The robot measures how large it **is**. The difference is called the **residual**.',
      'At first it is close to zero. Then it grows.',
      'In week 34 the computer continues the curve and warns: the limit is reached in about week 38.',
      'A person orders a new gear and changes it on a free day (**predictive maintenance**). So this copy is a **shadow**.',
    ],
    `RESIDUAL (3 min)
This is a calculated example, not a recording of a real gear. The friction of 2 N m starts to grow after week 14, first slowly, then faster. For about ten weeks the growth is hidden in the noise. Each point is one weekly estimate with noise of 0.07 N m. The chart shows the estimated friction. The residual is the height above the line of 2 N m.

SHADOW OR TWIN? The measured values arrive by themselves, and a person decides. By the table at the beginning of this topic it is a shadow. If the copy also lowered the speed of the robot by itself, it would be a twin.

THE CURVE also contains a slow, harmless swing of 0.05 N m, as from warm and cold weeks. C2.G21 shows what such a swing does to an alarm.

PREDICTIVE MAINTENANCE: repair when the data show that a part will soon fail, and not after a fixed number of weeks or after the failure.

SAFETY: before anybody changes the gear, the robot is down on a support, its power is disconnected, and this is checked (A5.7). The alarm itself comes from a program and a sensor. It helps to plan repairs and is no protection for people near the robot.

N m is the unit of a torque: the turning effect. Friction in a gear is a torque, friction of the cart is a force.

IN THE ANIMATION: the alarm comes in week 28, when the mean of three values is more than 0.25 N m above normal. Then a curve is put through the last points and continued. In week 34 it predicts the limit for week 38. In the calculation the limit is really reached between week 39 and 40, so the forecast is one to two weeks early. A forecast becomes better when the date comes closer.

WHY NOT AN ALARM AT THE FIRST HIGH POINT? Because of the noise. A sensitive alarm rings too often, and after the third false alarm people ignore it. How to choose the limit is the subject of C2.G21.

WHAT THE COPY DOES NOT KNOW: the reason. It could be wear, a cold hall, or a new grease.`,
  );
  await figeq(s, G + D.fullName('c2_wear.gif'), 'Animation: the weekly friction of a gear stays at 2 newton metres until week 25, then rises; a dashed curve predicts that the limit is reached in week 38', 'C2_part2_eq_res', 'r is the residual. Healthy robot: about zero, with a little noise.', { fs: 21, split: 3.9, src: 'Calculated example, no recording of a real gear.' });
  D.deeper(s, 'C2.G21', 'when to give an alarm');

  s = D.slide(
    'Text top',
    'Three test benches before the real robot',
    ['Before a program moves a real machine, more and more parts of the test become real. Each stage has a name with **“in the loop”**: the tested part runs in a circle with a simulated robot.'],
    `IN THE LOOP (3 min)
"Loop" means the circle: sensor values go to the program, commands go to the robot, the robot moves, new sensor values come.

STAGE 1, MODEL IN THE LOOP (MIL): the idea is tested. The controller is a drawing or a few lines in Python. Our practice world is this stage.
STAGE 2, SOFTWARE IN THE LOOP (SIL): the final program, as it will run on the robot, but on a normal computer. Finds mistakes in the code: a wrong unit, a division by zero.
STAGE 3, HARDWARE IN THE LOOP (HIL): the final program on the real computer of the robot. The robot itself is still calculated. Finds: too slow, too little memory, a wrong cable or protocol.

THE EXERCISES of this course are stage 2.

CARS, AIRCRAFT AND DRONES are tested like this, because the first real test is expensive and dangerous. Isermann and others described such a bench for engine controllers in 1999.`,
  );
  D.table(
    s,
    [
      ['Stage', 'What is real?', 'What does it find?'],
      ['**1  Model in the loop**', 'nothing yet: the idea is a formula or a sketch', 'a wrong idea, for example too little braking'],
      ['**2  Software in the loop**', 'the final **program**, on a normal computer', 'mistakes in the code, for example a wrong unit'],
      ['**3  Hardware in the loop**', 'program and **computer** of the robot', 'too slow, too little memory, a wrong connection'],
    ],
    { x: 0.6, y: 2.45, w: 12.13, colW: [3.5, 4.4, 4.23], fs: 18.5, rowH: [0.52, 0.85, 0.85, 0.85] },
  );
  D.txt(s, 'In all three stages the robot itself is **calculated**. The first movement of a real robot comes after them.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Text left',
    'A real flight computer, a calculated drone',
    [
      'The computer on the left is real, and so is the program in it. The drone, the air and the wind are calculated.',
      'The simulator sends sensor values: “you tilt 5° to the right”. The program answers with commands for the motors, as in a real flight.',
      'The program needs no change for this. If the drone falls, only a calculation falls.',
      '**Before you connect the simulator:** battery disconnected and checked, then propellers off, then motors disconnected.',
    ],
    `HARDWARE IN THE LOOP (3 min)
The drone in the animation is really calculated (MuJoCo, 1.3 kg), with two gusts of wind of 3 N. The computer on the left is our drawing.

EXAMPLE FROM REAL LIFE: PX4 is a free program for drones. Its guide describes this mode: the normal program runs on the real flight computer, and a simulator is connected by a cable. State of the guide for version 1.18, December 2026: this mode is maintained by volunteers, and it may not work with the newest version. So check it before you plan a project around it.

SAFETY, say it slowly and in this order:
1. The drone stands on a support. Disconnect the battery and check that nothing can start.
2. Propellers off. Always, also when "only the simulation" runs.
3. Disconnect the motors.
4. Only now connect the flight computer to the simulator. A second person knows what you are doing.
WHY? If the special mode is not switched on, or a setting is wrong, the same commands go to the real motors. The guide says nothing about propellers on this page, so we say it here.

We show no commands on this slide on purpose. Whoever tries it should read the whole guide, together with somebody who knows the drone.`,
  );
  await fig(s, G + 'C2_part2_topic6_hil.gif', 'Animation: a real flight computer with four empty motor sockets exchanges sensor values and commands with a calculated drone, which balances after two gusts of wind', {
    key: '**Battery, propellers, motors: all off.** Then connect the simulator.',
    src: `Example of such a mode: ${cites('px4_hitl')}. Drone model: ${cites('menagerie')}.`,
  });

  s = D.slide(
    'Title only',
    'What this bench finds, and what it cannot find',
    null,
    `TWO LISTS (2 min)
Cover the right column and ask: "Which mistakes stay invisible?"

LEFT: everything inside the computer and its connections.
RIGHT: everything that is calculated is only as good as its model.

THE COMMON MISTAKE: "It has passed the hardware test, so it can fly." It has passed a test with a calculated drone. The ladder of C2.3 still has to be climbed, beginning with the step "wheels in the air", or for a drone "propellers off".

EXTRA DELAY: the cable and the simulator add some milliseconds that the real drone does not have. If the program is nervous on the bench, this can be the reason.`,
  );
  [
    ['Finds', X.OK, ['the program is too slow on this computer', 'too little memory', 'a wrong unit or a swapped sign in a message', 'what happens when a sensor stops', 'a program that stops after two hours']],
    ['Cannot find', X.A, ['a screw that becomes loose', 'a motor that gets hot', 'a swapped cable to a real motor', 'wind and vibrations that are not in the model', 'a camera that looks into the sun']],
  ].forEach((c, i) => {
    const x = 0.6 + i * 6.2;
    D.card(s, x, 1.35, 5.93, 3.9);
    box(s, c[0], '', x, 1.35, 5.93, 0.62, c[1], { fs: 21 });
    D.txt(s, c[2].map((t) => '- ' + t), { x: x + 0.3, y: 2.15, w: 5.4, h: 3.0, fontSize: 20, paraSpaceAfter: 9 });
  });
  D.txt(s, 'After this bench comes the ladder of C2.3, **from the lowest step**.', { x: 0.6, y: 5.6, w: 12.1, h: 0.5, fontSize: 20 });

  s = D.slide(
    'Text left',
    'One message can reach two robots',
    [
      'A simulated robot often listens to the same messages as the real one. This is practical: the same program works for both.',
      'It is also dangerous. If both are switched on, in the same network, with the same number and names, **both can move**.',
      'So the real arm is **without power** while you simulate: down on a support, disconnected, checked. In addition, give the simulation its own network, number or names.',
    ],
    `WHO IS LISTENING? (3 min)
Show the animation once without a word. Ask: "Who was standing next to the real arm?"

HOW IT HAPPENS: you test a new movement in the simulator on your laptop. The laptop is in the same wireless network as the arm in the laboratory. A colleague has switched on the arm.

WHEN DOES THE REAL ARM MOVE, TOO? The two programs must find each other in the network, use the same domain number, the same names and settings that fit, and the controller of the real arm must be switched on. With the usual settings this happens easily.

HOW TO SEPARATE:
1. While somebody works with the simulation, the real robot is down on a support, its power is disconnected, and this is checked. A pressed stop button is not enough: anybody can release it.
The next measures come in addition:
2. Another network for the simulation, or none.
3. ROS 2 (the common language of robot programs, lecture C1): programs in the same network with the same domain number can find each other. Without a setting everybody has the number 0, and the search goes through the local network. Give the simulation another number, or let it search only on your own computer (C1.2 shows both settings).
4. Other names for the messages: "sim_arm/command" and "arm/command".
Numbers and names help against mistakes. They are no lock.

THE OTHER WAY ROUND: a real robot can also receive the clock of the simulator and stop, or jump.

This is also a reason why the twin of the first slides needs limits. Who may send a command to a robot at all is the subject of E6.`,
  );
  await fig(s, G + 'C2_part2_topic6_two_robots.gif', 'Animation: one message from a program goes to a simulated arm and also to a real arm; both arms start to move', {
    key: 'Before the first command: **which robots are listening?**',
    src: `ROS 2: ${cites('ros2_docs_domain', 'ros2_docs_range')}. Arm: ${cites('menagerie')}.`,
  });

  s = D.slide(
    'Text left',
    'The robot does not wait for the computer',
    [
      'A simulation alone may be slow. Next to a real robot, each step must be ready before the real time has passed. This is called **real time**.',
      'Fast enough on average does not help. In the second row two values come too late.',
      'Our simulated robot dog needs 0.005 ms for a step of 2 ms. That is an average load of **0.25%**.',
      'Then other programs used the computer, too. Of four million steps **11 took longer than 2 ms**. The slowest took 17 ms.',
    ],
    `REAL TIME (3 min)
Each grey line is a deadline. Each block is one calculation. Teal: the part before its deadline. Orange: the part after it, so this value comes too late.

ROW 1: always ready before the next line.
ROW 2: one step takes too long (other programs, a new contact), and it delays the next one, too.
ROW 3: always slower than real time. The delay grows and grows.

THE LOAD ON THIS SLIDE is the average computing time divided by the time step. 0.005 / 2 = 0.0025 = 0.25%. This is the average of part 1 (about 200,000 steps in each second on one core of an Apple M5 Pro). Such an average guarantees nothing. A proof that all deadlines are met needs the longest computing time of each task (C2.G22, D4.G8).

BAD MOMENTS: we timed four million steps of the dog, one after the other, while other programs used the same computer. The middle value was 0.006 to 0.007 ms. Eleven steps took longer than 2 ms, the slowest one 17 ms. Probably the operating system had stopped our program for a moment and let another one calculate. This is why robots use operating systems or small computers that can guarantee a time (C1).

ONE LATE VALUE is usually no disaster. In our calculation the cart still stops correctly when 1% of the commands come 100 ms late. When EVERY command is 30 ms later, it hits the shelf. C2.G22 has the numbers.`,
  );
  await figeq(s, G + D.fullName('c2_rt.gif'), 'Animation: three rows of calculations against deadlines; in the first row all are in time, in the second two are late, in the third almost all are late', 'C2_part2_eq_load', '', { fs: 19, src: 'Robot dog Unitree Go2 in MuJoCo, one core of an Apple M5 Pro, December 2026.' });
  D.deeper(s, 'C2.G22', 'when is late too late?');

  s = D.slide(
    'Title only',
    'Do you need a twin?',
    null,
    `DECIDE (2 min)
Go through the questions from top to bottom, for the cart, for a wind turbine and for a robot arm in the laboratory.

CART: a simulation is enough.
WIND TURBINE: it is far away, a repair is expensive, and it has many sensors. A twin can pay.
ARM IN THE LABORATORY: a shadow is nice to have. Without somebody who corrects it, it is wrong after half a year.

THE HIDDEN COST is the last line. A copy that is not updated after each repair shows a robot that no longer exists. It needs a person, time and a budget.

Start small: one machine, one question, one measured value.`,
  );
  rows(
    s,
    [
      ['Which decision?', 'If no decision depends on it, you do not need a twin.', X.T],
      ['Is a simulation enough?', 'For one design or one test: yes. A connection to the robot is not necessary.', X.S],
      ['Who changes the robot?', 'If a person decides, a shadow is enough.', X.S],
      ['What does a fault cost?', 'A twin pays when a standstill is expensive or the machine is far away.', X.A],
      ['Who looks after it?', 'After each repair the copy must be corrected, too.', X.A],
    ],
    0.6, 1.35, 12.13, 0.82, 0.13, 3.9, { f1: 20, f2: 18.5 },
  );
  D.txt(s, 'Begin with **one machine, one question and one measured value.**', { x: 0.6, y: 6.15, w: 12.1, h: 0.45, fontSize: 20 });

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'C2');

  s = D.slide(
    'Text left',
    'This week in simulation: trained here, used there',
    [
      'Your cart practises in a short program and then delivers six parcels in Webots.',
      '**1.** Unzip **C2_2_two_worlds.zip** and open **worlds/two_worlds.wbt** in Webots.',
      '**2.** Predict first and write it down: how many of the six parcels will arrive?',
      '**3.** Press play. The training is over in a moment, then the six drives begin. A **control panel** opens in your browser.',
      '**4.** Change the practice worlds until all parcels arrive. Predict before each run.',
    ],
    `THE EXERCISE (3 min)
The recording shows the cart with good settings: experiment 5.

THE FIRST RUN STARTS BY ITSELF when the students press play. So ask for the prediction of experiment 1 before that.

SETTINGS: the control panel in the browser has all of them, and the experiments. The same values stand at the top of controllers/deliver/deliver.py: MASS, FRICTION, DELAY (each a range from ... to ...), MEASURE and SEED. Whoever prefers the program changes them there, saves, and reloads the world.

(2.0, 2.0) means: always 2.0. (2.0, 8.0) means: in each of the 20 practice worlds another value between 2 and 8.

THE FILE tools.py contains the properties of the test world. Do not read them before you have measured them.

The random numbers are fixed, so everybody gets the same results. SEED = 3 is the start number. Another number gives another training.

FOR FAST STUDENTS (in the README): add the weak motor, choose by the worst world and not by the average, punish the trembling, or let the cart feel its parcel. In 200 trainings with our short model all six parcels arrive 102 times with the settings of experiment 5, and 182 times with the weak motor in the practice world. For the worst world we give no number: try it.`,
  );
  await D.fit(s, G + D.fullName('c2_ex2.gif'), 5.7, 1.35, 7.03, 4.15, 'Recording: the cart delivers parcels in Webots, and a board draws its position over time');
  D.card(s, 5.7, 5.65, 7.03, 0.95);
  D.txt(s, 'The recording shows better practice worlds than the delivered ones. **Nothing is collected and nothing is graded.**', { x: 5.95, y: 5.65, w: 6.55, h: 0.95, fontSize: 17.5, valign: 'middle' });

  // pictures: C2_panel_pictures.py
  s = D.slide(
    'Text left',
    'The control panel: open, predict, run',
    [
      'Open an experiment, choose what you expect, and press the button.',
      'You see one curve for each parcel. Every finished run becomes a line in a table.',
      'Under **Your own values** you choose the practice worlds yourself, each as a range **from ... to**.',
      'The same values stand at the top of the program **deliver.py**.',
    ],
    `THE PANEL (2 min)
Show it once live with experiment 1. Put the browser beside the Webots window. "Fast" at the top runs the simulation faster than real time. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE PICTURES show experiment 3: on the left before the run, on the right during its first drive. The position goes upwards, the time to the right. The lines are the start, the goal (with the 5 cm on both sides) and the shelf. The picture stops before the goal on purpose, so that it does not give away the result. After several runs, thin grey curves show an earlier run for comparison.`,
  );
  await D.fit(s, A + 'C2_part2_exercise_panel.png', 5.7, 1.35, 3.5, 4.9, 'Control panel in the browser: experiment 3 is open. It asks whether it is enough to know the empty cart, offers three answers, and has one button, measured friction and delay');
  await D.fit(s, A + 'C2_part2_exercise_panel_run.png', 9.35, 1.35, 3.38, 4.9, 'The panel during a run: the curve of the empty cart rises from the start and is still below the lines of the goal and the shelf; five other curves will follow');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
Write the predictions down before you press play.

Each line starts from the settings as delivered: MASS = (2.0, 2.0), FRICTION = (1.0, 1.0), DELAY = (0.0, 0.0), MEASURE = False.

Experiments 1 to 5 repeat what the lecture has shown, now in your hands. Experiment 6 is new.

THE PANEL HAS TWO MORE. 7: experiment 4 with four other start numbers. 8: practise only with the heaviest cart.

If students work alone, tell them to stop here. The results are on the next slide.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings in deliver.py', 'Write down first'],
      ['**1  As delivered**', 'nothing changed', 'How many of six parcels arrive?'],
      ['**2  Measure**', 'MEASURE = True', 'How large are friction and delay?'],
      ['**3  Measured**', 'FRICTION = (2.0, 2.0), DELAY = (0.05, 0.05)', 'Is it enough to know the empty cart?'],
      ['**4  Many loads**', 'MASS = (2.0, 8.0)', 'And without measuring?'],
      ['**5  Both**', 'the settings of 3 and 4 together', 'How much slower is the empty cart?'],
      ['**6  Far too much**', 'MASS = (1.0, 40.0), FRICTION = (0.0, 10.0), DELAY = (0.0, 0.3)', 'Can there be too much variety?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.1, 4.13], fs: 16.5, rowH: [0.46, 0.64, 0.64, 0.64, 0.64, 0.64, 0.84] },
  );
  D.txt(s, '**Each line starts from the settings as delivered.** The control panel has two more experiments, 7 and 8.', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Title only',
    'What we measured in the test world',
    null,
    `RESULTS (4 min)
"Measured" means: read from Webots, which plays the role of reality.

1. The best result of the training is the worst one in the test world.
2. Start after 50 ms, + 4.10 m/s², − 1.00 m/s². With the 2 kg from the scale: friction 2.0 N, push 10.2 N for the ordered 12 N.
3. Only the empty cart. Every parcel is another cart. Look at the empty cart (0 kg, 0.62 s) in the panel: it arrives, but it does not stand still. It trembles about 4 cm to and fro, with the full force of the motor. The brake is too strong for a delay of 50 ms. "Arrived" only means closer than 5 cm, so the training did not avoid it. A learner does what we measure, not what we mean.
4. Without measuring anything, but with many loads: 1.20, 1.11, 0.91, 1.28, 1.60 s, and a crash with 6 kg.
5. 1.44, 1.38, 1.26, 1.13, 1.10, 1.96 s. The empty cart needs 1.44 s, and in experiment 3 it needed 0.62 s: compare these two, not the average 1.38 s with 0.62 s. This is the price of being careful. (In 80 of 200 calculated trainings the empty cart of experiment 5 trembles at the goal, too: 6 of 6 does not mean safe.)
6. All arrive after about 3.5 s. The cart has practised with up to 40 kg and up to 0.3 s of delay, so it creeps.

WHY IS THE PRACTICE TIME OF 6 LONGER (4.65 s)? The column "practice world" is the average of the 20 practice worlds. A crash counts there as 9 s, a cart that is too late as 6 s. (Too late: at 4.9 s it is not inside the 5 cm, or it leaves them again.) In experiment 6 the winner arrived in 11 of its 20 worlds (after 3.55 s on average) and was too late in the other nine.

LUCK: experiment 7 repeats experiment 4 with the start numbers 11, 12, 13 and 15. It gives 3, 3, 5 and 6 parcels. In a separate measurement we took ten start numbers, 11 to 20. Then experiment 4 gives 3 to 6 parcels in Webots, and experiment 5 gives 5 or 6. Experiment 6 gives 6, once 4.

ANOTHER GOOD SOLUTION (experiment 8): practise in one world only, with the heaviest cart (MASS = (8.0, 8.0)) and the measured friction and delay: 6 of 6, 1.40 s, and 6 of 6 for all ten other start numbers. For two numbers the worst case is easy to guess. For a robot with 30 joints it is not.

Ask at the start of the next lecture: "In which experiment was your prediction wrong?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Practice world', 'Test world', 'What it shows'],
      ['**1  As delivered**', '0.54 s', '[[a|0 of 6]]', 'best in practice, worst outside'],
      ['**2  Measure**', 'no training', '50 ms, 2.0 N, 10.2 N', 'one push gives three numbers'],
      ['**3  Measured**', '0.59 s', '1 of 6, 0.62 s', 'right only for the empty cart'],
      ['**4  Many loads**', '1.09 s', '5 of 6, 1.22 s', 'variety also helps against unknown errors'],
      ['**5  Both**', '1.24 s', '[[k|6 of 6]], 1.38 s', 'measure what stays, vary what changes'],
      ['**6  Far too much**', '4.65 s', '6 of 6, 3.48 s', 'too much variety makes the cart slow'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.8, 2.0, 3.0, 4.33], fs: 17.5, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'Practice: average of all practice worlds, late carts count as 6 s. Test: average of the parcels that arrived.', { x: 0.6, y: 6.2, w: 12.1, h: 0.4, fontSize: 17 });
  src(s, 'Our runs in Webots R2027a with the start number of the exercise.');

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers of the topics and ask four students to complete the sentences.

ANSWER TO THE QUESTION OF THE DAY: it works here and not there because the program was made for one world. Before the real robot runs it, you can measure what stays the same, vary what changes, let the robot feel the rest, and test in small steps.

NEXT: the same ideas return when robots learn to act (D2) and when several programs work together in a robot (C1).`,
  );
  H.takeaway(
    s,
    [
      ['C2.3', 'The best result in a simulation can be the worst one outside, because the search also uses the mistakes of the model.', X.A],
      ['C2.3', 'Measure what stays the same, vary what changes, feel the rest, and go to the real robot in small steps.', X.A],
      ['C2.5', 'Strange, varied pictures teach a camera more than clean ones. The test needs real photos.', X.S],
      ['C2.6', 'A twin exchanges numbers with the real robot. Before you send a command, know which robot is listening.', X.T],
    ],
    1.08,
    1.22,
  );

  H.quiz(
    [
      {
        name: 'the gap',
        ask: [
          'A cart drives 2 m/s. Its commands arrive 100 ms late. How far does it move before a new command has an effect?',
          'An empty cart of 3 kg slows down by 0.5 m/s in each second when it is not pushed. How large is the friction?',
          'A training gives 0.54 s in the simulation, the best value of 300 tries. Name one reason to be careful.',
          'Which property would you measure, which one would you vary: the length of the arm, the light in the room?',
        ],
        notes: `CHECK YOURSELF 1 (3 min)
Two minutes alone with pencil and paper, then compare with the neighbour. The answers are on a slide after the second set, so that readers without a teacher can check themselves, too.`,
      },
      {
        name: 'pictures, twins, tests',
        ask: [
          'A network finds the cup in 99% of its training pictures. What do you still have to test?',
          'Why does it help to show a robot a table with purple stripes?',
          'A program receives the temperature of a machine every minute and shows it to a person. Model, shadow or twin?',
          'You test a new program with a simulated arm. The real arm is switched on in the same network. What can happen, and what do you do?',
        ],
        notes: `CHECK YOURSELF 2 (3 min)
Two minutes alone, then compare. The answers are on the next slide.`,
      },
    ],
    [
      '20 cm: 2 m/s × 0.1 s.',
      '1.5 N: 3 kg × 0.5 m/s².',
      'The search also uses mistakes of the model. Test the winner in another world.',
      'Measure the arm, because it stays the same. Vary the light, because it changes.',
      'Pictures that were not in the training: real photos, from other places and days.',
      'The tables are all different, so no colour or pattern is a reliable hint. Only the cup is in every picture.',
      'A shadow: the values arrive by themselves, but a person decides.',
      'Both arms can move. Disconnect the power of the real one and check it. In addition, separate networks and numbers.',
    ],
    `ANSWERS (2 min)
1. 2 x 0.1 = 0.2 m.
2. Force = mass x acceleration = 3 x 0.5 = 1.5 N.
3. Also good: "the practice world has no delay", "one run says little", "it stops at the edge of the tolerance".
4. The delay would be a third example: measure it, and vary it a little.
5. If the photos come from the same room and the same day, the test is too easy.
6. The idea has a name: domain randomisation. The network sees many tables, so a certain table is no reliable hint. This is the idea behind it. Our experiment shows that varied pictures give better results. It does not show which part of a picture the network uses.
7. If the program switched the machine off by itself, it would be a twin.
8. As long as somebody works with the simulation, the real arm is down on a support, its power is disconnected, and this is checked. A pressed stop button is not enough: anybody can release it. In addition: another network, another domain number, other names.`,
  );

  D.terms(
    [
      ['Practice world, test world', 'A program is trained in the first one and has to work in the second one. In this lecture both are simulated.', 'C2.3'],
      ['Training', 'A program improves its own numbers by trying or by examples.', 'C2.3'],
      ['Reality gap', 'The difference between what happens in simulation and what happens in reality.', 'C2.3'],
      ['Pull and brake', 'The two numbers of the program: force for each metre of distance, and force for each m/s of speed.', 'C2.3'],
      ['Delay', 'The time from a decision until the force arrives.', 'C2.3'],
      ['Sensitivity', 'How much a result changes when one number changes.', 'C2.3'],
      ['System identification', 'Finding the numbers of a model from a recorded movement.', 'C2.3'],
      ['Remaining error', 'After a fit: a kind of average distance between the points and the calculated line.', 'C2.3'],
      ['Validation', 'Checking whether a model is good enough for its purpose, with data that were not used before.', 'C2.3'],
      ['Domain randomisation', 'Training in many worlds whose properties are chosen at random.', 'C2.3'],
      ['Adaptation', 'The robot finds out during its work what is different, and changes its behaviour.', 'C2.3'],
      ['Start number (seed)', 'It decides all random numbers of a run. The same start number gives the same result.', 'C2.3'],
      ['Neural network', 'A long calculation with many adjustable numbers. Training finds them from examples.', 'C2.3'],
      ['Typical error', 'The middle value of all errors of the cup finder: half are larger, half are smaller.', 'C2.5'],
      ['Label', 'The right answer that belongs to a training picture.', 'C2.5'],
      ['Synthetic data', 'Pictures or measurements made by a program, with exact labels.', 'C2.5'],
      ['Test set', 'Examples that were never used in the training. They show what was learned.', 'C2.5'],
      ['Digital model', 'A copy in the computer. New values are typed in by hand.', 'C2.6'],
      ['Digital shadow', 'A copy that receives the values of the real robot by itself.', 'C2.6'],
      ['Digital twin', 'A copy that also changes the real robot by itself.', 'C2.6'],
      ['Residual', 'Measured value minus expected value.', 'C2.6'],
      ['Predictive maintenance', 'Repairing a part when the data show that it will soon fail.', 'C2.6'],
      ['Software, hardware in the loop', 'A test with a calculated robot. Real is the program, or the program and the computer of the robot.', 'C2.6'],
      ['Real time', 'Each result is ready before its deadline, not only on average.', 'C2.6'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words. Words about steps, contact and friction are in the list of part 1.`,
  );

  D.sources(
    [
      { head: 'From simulation to reality', ids: ['box1979', 'lehman2020', 'hwangbo2019', 'openai2019', 'kaufmann2023', 'tobin2017', 'peng2018'] },
      { head: 'Pictures', ids: ['papadopoulos2017', 'tremblay2018'] },
      { head: 'Twins and test benches', ids: ['kritzinger2018', 'iso23247-1-2021', 'iso23247-2-2021', 'iso23247-3-2021', 'iso23247-4-2021', 'iso23247-5-2026', 'iso23247-6-2026', 'compton1989', 'px4_hitl', 'ros2_docs_domain', 'ros2_docs_range', 'isermann1999'] },
      {
        head: 'Go deeper',
        ids: ['ljung1999', 'swevers1997', 'atkeson1986', 'gautier1990', 'gautier1992', 'raue2009', 'sobol2001', 'saltelli2010', 'muratore2022', 'rockafellar2000', 'chebotar2019', 'ramos2019', 'acosta2022', 'lee2020', 'kumar2021', 'clopper1934', 'hanley1983', 'page1954', 'isermann2006', 'liu1973', 'fmi302'],
      },
      { head: 'To read next', ids: [['muratore2022', 'Overview of learning with random worlds']] },
      {
        head: 'Robot models, icons, our own pictures',
        ids: ['webots_github', ['menagerie', 'UR5e, Skydio X2, Unitree Go2, ANYmal C, Shadow Hand'], 'material_icons', 'tabler'],
        lines: ['Our own: all animations, pictures and charts (MuJoCo, Webots, Python). No real photo is used.'],
      },
    ],
    `Full references are in the database of the course (lib/references). Entries were checked at the publisher, at Crossref, at arXiv or on the page of the project.

ISO 23247: we name the parts and say in our own words what they are about. Nothing is copied from the standard.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  D.section('Go deeper', 'Go deeper');

  D.deepOpener(
    [
      ['C2.G11', 'System identification step by step', 'Model, fit, uncertainty'],
      ['C2.G12', 'A movement that shows the parameters', 'Information, limits, designed movements'],
      ['C2.G13', 'What a movement cannot show', 'Identifiability, weak directions, a known mass'],
      ['C2.G14', 'Residuals and the test on another movement', 'White noise, wrong model form'],
      ['C2.G15', 'Sensitivity, and why a delay is worst', 'Sobol’ indices, phase'],
      ['C2.G16', 'Many worlds: average, worst case, bias', 'Randomisation as an optimisation problem'],
      ['C2.G17', 'Ranges from measurements', 'Bayes’ rule, adaptive randomisation'],
      ['C2.G18', 'Estimate while driving', 'Recursive least squares, learned adaptation'],
      ['C2.G19', 'How many tries prove something?', 'Binomial intervals, rule of three, comparison'],
      ['C2.G20', 'Which variety does the work?', 'Ablation, number of pictures'],
      ['C2.G21', 'When to give an alarm', 'False alarms, CUSUM'],
      ['C2.G22', 'Late values', 'Jitter, lost commands, deadlines'],
      ['C2.G23', 'Standards and tools', 'State of December 2026'],
    ],
    `GO DEEPER
Thirteen items for readers who want the formulas, the limits and the literature. They need derivatives, matrices and the normal distribution (A0). C2.G1 to C2.G10 are in part 1. C2.G9 there answers the question "How large is the gap to reality?".

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

All numbers without a source were calculated with C2/C2_part2_deeper_numbers.py. The data of the "measurements" come from the model of the cart with added noise, so the true values are known and the methods can be checked.`,
  );

  // ──────────────── G11
  s = D.deep(
    'C2.G11',
    'Text left',
    'Identification 1: write down the model and its unknowns',
    [
      'After this item you can fit a model to a recorded movement and say how certain each value is.',
      '**1. Model.** Mass m, speed v, ordered force F. Unknown (orange): strength s, delay τ, friction.',
      '**2. Known values.** The mass comes from a scale (2.0 kg).',
      '**3. Record** command and speed with one common clock, 100 values per second.',
      '**4. Fit** the unknowns, **5.** calculate their uncertainty, **6.** test on another recording (C2.G14).',
    ],
    `THE PROCEDURE
Ljung's book is the standard reference for system identification. For robot arms see Atkeson et al. (1986) and Swevers et al. (1997).

The friction force acts against the speed. A real cart sticks at standstill until the pushing force is larger than the friction. Our program does not model this sticking: between -0.02 and +0.02 m/s the friction changes in proportion to the speed, so a gently pushed cart creeps very slowly. For the strong pushes here the difference is small.

COMMON CLOCK: a shift between the clocks of command and speed appears as a wrong delay. This is a frequent mistake: the "delay" of 12 ms then belongs to the recorder and not to the robot.

IN THE EXAMPLES: 2.2 s of movement, 220 values, white noise with a standard deviation of 0.03 m/s, forces up to 16 N.

START VALUES: the table shows those of the fit on the main slide. For the 400 repeats on the next slide we started at 1 N, 20 ms and 1.0. Good start values are near the truth, but the fit must not depend on them. Try several.

ROBOT ARMS: the equations of motion are linear in the masses, first moments and inertias, so that the torque is Y(q, dq, ddq) times the vector of parameters. This makes a linear fit possible. The equations of motion are in the Go deeper part of A2 (part 2).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'C2_part2_eq_G11_model', 5.95, 1.35, { fs: 24, w: 6.55, h: 1.5 });
  D.table(
    s,
    [
      ['Unknown', 'Start value', 'Where it shows in the recording'],
      ['delay τ', '5 ms', 'first moment after a jump of the force'],
      ['friction', '0.3 N', 'slowing down without a force; change of direction'],
      ['strength s', '1.15', 'speeding up, compared with slowing down'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [1.7, 1.4, 3.93], fs: 16, rowH: [0.46, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 5.65, 7.03, 0.85);
  D.txt(s, 'Orange in the formula: what the fit has to find.', { x: 5.95, y: 5.65, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, `${cites('ljung1999', 'atkeson1986')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G11',
    'Text left',
    'Identification 2: fit accelerations or the whole curve?',
    [
      '**Way A:** differentiate the measured speed and solve a linear system for each possible delay. Fast, but differentiation makes the noise larger, and the sign of a noisy speed is often wrong near zero.',
      '**Way B:** simulate the whole movement ŷ(p) and change p until the sum of squared differences is smallest. It needs several rounds and start values.',
      'With the same 400 noisy recordings, way B is 16 times more certain about the friction, and way A has a **systematic** error of 0.12 N.',
    ],
    `EQUATION ERROR AND OUTPUT ERROR
Way A is called the equation error method, way B the output error method.

A: columns F(t − τ) and minus the direction of the speed that was measured one step earlier (between -0.02 and 0.02 m/s in proportion to it); b = m dv/dt. For each delay from 0 to 110 ms, in steps of 1 ms, one linear system is solved. The best delay wins. The noise of the speed enters the matrix (sign v) and makes the estimate biased. A smoothing filter helps, if the SAME filter is used on the command.

B: the formula shows the classic method of Levenberg and Marquardt. J contains the derivatives of the simulated curve with respect to the three parameters (here by finite differences). λ = 0 gives Gauss-Newton, a large λ small and safe steps. Our program uses a relative of it with limits for the parameters (least_squares of SciPy, method "trust region reflective"). Start values: 1 N, 20 ms, 1.0. Columns scaled with 1 N, 10 ms and 0.1.

NUMBERS (400 repeats, true values 2 N, 50 ms, 0.85):
A: friction 2.12 +/- 0.11 N, delay 50 +/- 1.6 ms, strength 0.856 +/- 0.009.
B: friction 1.999 +/- 0.007 N, delay 50 +/- 0.4 ms, strength 0.850 +/- 0.002.

Way B can stop in a local minimum, for example when the start value of the delay is wrong by more than half a period of a periodic movement. Use several start values.`,
  );
  D.card(s, 5.7, 1.35, 3.4, 1.6);
  D.txt(s, 'A: accelerations', { x: 5.85, y: 1.42, w: 3.1, h: 0.35, fontSize: 15, bold: true, color: X.A });
  D.eq(s, 'C2_part2_eq_G11_ls', 5.75, 1.75, { fs: 19, w: 3.3, h: 1.15 });
  D.card(s, 9.33, 1.35, 3.4, 1.6);
  D.txt(s, 'one round of B', { x: 9.48, y: 1.42, w: 3.1, h: 0.35, fontSize: 15, bold: true, color: X.S });
  D.eq(s, 'C2_part2_eq_G11_gn', 9.38, 1.75, { fs: 17, w: 3.3, h: 1.15 });
  D.card(s, 5.7, 3.08, 7.03, 1.2);
  D.txt(s, 'B: whole curve', { x: 5.85, y: 3.12, w: 1.9, h: 0.35, fontSize: 15, bold: true, color: X.S });
  D.eq(s, 'C2_part2_eq_G11_oe', 7.2, 3.08, { fs: 18, w: 5.4, h: 1.2 });
  D.table(
    s,
    [
      ['400 repeats', 'Friction (true 2 N)', 'Delay (true 50 ms)', 'Strength (true 0.85)'],
      ['A', '2.12 ± 0.11 N', '50 ± 1.6 ms', '0.856 ± 0.009'],
      ['B', '1.999 ± 0.007 N', '50 ± 0.4 ms', '0.850 ± 0.002'],
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [1.25, 1.95, 1.85, 1.98], fs: 14.5, rowH: [0.5, 0.52, 0.52] },
  );
  D.txt(s, '± is one standard deviation of the 400 results.', { x: 5.7, y: 6.12, w: 7.03, h: 0.32, fontSize: 14, color: X.G });
  src(s, 'Our own calculation, noise 0.03 m/s.', 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G11',
    'Text left',
    'Identification 3: how certain is each value?',
    [
      'The derivatives J of the simulated curve also give the uncertainty. C is the covariance matrix, r are the residuals, n is the number of values.',
      'One recording is enough for the calculation. We checked it with 2,000 recordings: 94.5% of their regions contain the true values.',
      'The cloud is long and diagonal: a larger friction with a stronger motor fits almost as well. So give the correlation (0.91) together with the two values.',
      'The formula knows noise, but **not a wrong model**.',
    ],
    `UNCERTAINTY OF THE FIT
C = sigma² (JᵀJ)⁻¹ is the linear approximation. It is good if the model is nearly linear within the uncertainty, the noise is white, and the model has the right form.

1.97 is the factor of the t distribution with 217 degrees of freedom for 95%.

THE FIGURE: the ellipse is calculated from the formula around the true values. 91% of the 400 fits lie inside. This is a picture of the spread. The test of the method is another one: draw the region around EACH fit, from its own recording, and count how often it contains the truth. In 2,000 recordings: 94.5%.

SINGLE INTERVALS contain the truth in 97% (friction), 95% (delay) and 95% (strength) of 400 repeats.

WHEN THE NOISE IS COLOURED (neighbouring residuals are similar), the formula is too optimistic. Use the bootstrap with blocks, or repeat the experiment.

The best use: draw samples from this distribution for the domain randomisation (C2.G17). Then friction and strength vary together, as the data allow it, and not independently.`,
  );
  await figeq(s, A + 'C2_part2_G11_clouds.png', 'Cloud of 400 fits in the plane of friction and strength; it is long and diagonal, and the ellipse calculated with the formula surrounds most of it', 'C2_part2_eq_G11_cov', '', { fs: 18, src: 'Our own calculation.' });

  // ──────────────── G12
  s = D.deep(
    'C2.G12',
    'Text left',
    'Every movement carries information',
    [
      'This item shows how to choose the movement for an identification.',
      'The information matrix collects how strongly the output reacts to each parameter. Its inverse limits the precision of every unbiased estimate (Cramér-Rao bound).',
      'A slow, gentle movement says little: the friction hides the rest.',
      'Jumps show the delay. Changes of direction show the friction. Strong forces show the strength of the motor.',
    ],
    `INFORMATION
J(u) are the derivatives of the output with respect to the parameters, for the command u. Sigma is the noise.

THREE MOVEMENTS of 2.2 s each:
Slow and gentle: 3.2 N times a sine. The cart nearly stands still most of the time; it reaches 0.14 m/s.
One push: 12 N for 0.5 s, as in the exercise. For the complete slowing down it needs 2.7 m of free rail.
Designed: six steps between −16 N and 16 N, found by a search (next slide).

SAFETY: the most informative movement is often the most violent one. So the limits for force, speed and place belong in the search. But the limits of a program protect nobody. On a real robot nobody is within reach, the rail has a firm stop at both ends, and a separate protective stop works without the program. An emergency stop is an additional measure.`,
  );
  await figeq(s, A + 'C2_part2_G12_movements.png', 'Force and speed over 2.2 seconds for three movements: a gentle sine, one push, and a designed sequence with changes of direction', 'C2_part2_eq_G12_info', '', { fs: 19, src: `${cites('swevers1997', 'gautier1992')}. Values: our own calculation.` });

  s = D.deep(
    'C2.G12',
    'Text left',
    'A designed movement: more precise, on a short rail',
    [
      'We tried 20,000 random step sequences with at most 16 N and a way of at most 1.5 m.',
      'The best one has the largest determinant of the information matrix (**D-optimal**). The friction becomes 40 times more precise than with the gentle movement.',
      'It drives up to 1.27 m to **one** side. So the cart must start near the other end of the rail.',
    ],
    `RESULTS (one standard deviation, from the information matrix, checked with 400 repeats each)
gentle: friction 0.25 N, delay 11 ms, strength 0.088, condition number 138.
one push: 0.0095 N, 1.1 ms, 0.0020, condition 36, needs 2.7 m.
designed: 0.0063 N, 0.43 ms, 0.0017, condition 11, needs 1.3 m.
WHERE DOES THE CART START? The search left the start free and limited only the length of the way. The designed sequence drives to one side only, up to 1.27 m from the start. Started in the middle of a rail of 1.5 m, the cart would leave the rail after about one second. The table shows needed values, so they are rounded up, and a real rail needs some reserve.
The 95% intervals of the single values contained the truth in 93 to 98% of the repeats.
The designed sequence is the best of the 20,000 that were tried. A better one can exist.

CONDITION NUMBER: the ratio of the largest to the smallest singular value of J. It compares directions and says nothing about the absolute precision: a very weak movement can have a small condition number. It also depends on the scaling of the columns, here 1 N, 10 ms and 0.1.

OTHER CRITERIA: the smallest eigenvalue (E-optimal), the trace of the inverse (A-optimal), or the condition number, which Gautier and Khalil (1992) minimised for robots.

FOR ARMS WITH SIX JOINTS, sums of sines are common.

A PROBLEM WITHOUT A FIRST STEP: the best movement depends on the unknown parameters. Start with a rough fit, design, record, repeat.

SWEVERS et al. use finite Fourier series: periodic, so that several periods can be averaged, and the derivatives come from the formula and not from noisy data.`,
  );
  D.table(
    s,
    [
      ['2.2 s of movement', 'Gentle', 'One push', 'Designed'],
      ['Friction (2 N)', '± 0.25 N', '± 0.010 N', '[[s|± 0.006 N]]'],
      ['Delay (50 ms)', '± 11 ms', '± 1.1 ms', '[[s|± 0.4 ms]]'],
      ['Strength (0.85)', '± 0.09', '± 0.002', '[[s|± 0.0017]]'],
      ['Condition number', '138', '36', '11'],
      ['Rail that is needed', '0.08 m', '2.7 m', '1.3 m'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.35, 1.5, 1.58, 1.6], fs: 16.5, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.45);
  D.txt(s, 'The **condition number** compares the most and the least visible combination of the parameters. 1 means: equally visible. It does not say how precise they are.', { x: 5.95, y: 5.0, w: 6.55, h: 1.45, fontSize: 17, valign: 'middle' });
  src(s, `Our calculation. ${cites('gautier1992', 'swevers1997')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G13
  s = D.deep(
    'C2.G13',
    'Text left',
    'Friction, strength and mass hide behind each other',
    [
      'You learn to recognise parameters that no movement of this kind can show.',
      'Only strength divided by mass and friction divided by mass appear in the equation. Multiply all three by the same number: the speed curve stays the same.',
      'We fitted the recording with wrong masses from 1 to 5 kg. The remaining error was 0.030 m/s every time.',
      'A perfect fit therefore does not prove that the parameters are right.',
    ],
    `STRUCTURAL IDENTIFIABILITY
A parameter is identifiable if different values give different outputs. Here the three-parameter family (s, F_f, m) has one direction that is not visible.

HOW TO SEE IT IN THE NUMBERS: take the derivatives J with respect to delay, friction, strength and mass, scale the columns, and look at the singular values: 8.2, 7.3, 0.70 and 4e-12. The last one is zero except for rounding. Its direction is friction : strength : mass = 1 : 0.425 : 1 (true ratio 2 : 0.85 : 2).

PROFILE LIKELIHOOD (Raue et al. 2009): fix one parameter at several values, fit all the others, and draw the smallest error over the fixed parameter. A flat line means: not identifiable. This is what the table shows. The method also works for nonlinear models, and it shows the practical case: identifiable in theory, but the curve is so flat that the data do not suffice.

FOR ROBOT ARMS: of the ten inertia values of each link only certain combinations influence the torques (base parameters, Gautier and Khalil). A fit gives these combinations. The single masses in a file can be wrong, although the movement is right.

DOES IT MATTER? For this motor and this cart no: only the ratios count. It matters as soon as something is added, for example a parcel of known mass.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'C2_part2_eq_G13_scale', 5.95, 1.35, { fs: 23, w: 6.55, h: 1.45 });
  D.table(
    s,
    [
      ['Assumed mass', 'Fitted friction', 'Fitted strength', 'Remaining error'],
      ['1 kg', '1.00 N', '0.43', '0.030 m/s'],
      ['2 kg (true)', '2.00 N', '0.85', '0.030 m/s'],
      ['3 kg', '3.01 N', '1.28', '0.030 m/s'],
      ['5 kg', '5.01 N', '2.13', '0.030 m/s'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [1.75, 1.75, 1.75, 1.78], fs: 16, rowH: [0.46, 0.5, 0.5, 0.5, 0.5] },
  );
  D.card(s, 5.7, 5.7, 7.03, 0.75);
  D.txt(s, 'The error cannot decide between these four rows.', { x: 5.95, y: 5.7, w: 6.55, h: 0.75, fontSize: 17, bold: true, valign: 'middle' });
  src(s, `Method: ${cites('raue2009', 'gautier1990')}. Values: our own calculation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G13',
    'Text left',
    'Add something that you know',
    [
      'A second recording with a known load of 2 kg breaks the tie. The same force now gives a smaller acceleration.',
      'a₁ is the acceleration without the load, a₂ with it. Both contain the same force and the same friction, so these cancel.',
      'Now a wrong mass shows in the error: the smallest one is at 2.0 kg, with an uncertainty of 0.017 kg.',
      'Other known things: a second motor, a spring, a force sensor, a slope.',
    ],
    `A KNOWN MASS
m a1 = s F − F_f and (m + Δm) a2 = s F − F_f. Subtract: m = Δm a2 / (a1 − a2).
With a1 = 4.10 and a2 = 2.05 m/s²: m = 2 x 2.05 / 2.05 = 2 kg.

A hidden condition of this short formula: the friction must not depend on the load. For real wheels it does. The way out: let each recording contain a push AND a rolling out. While pushing, m a_push = s F − F_f. While rolling out, m a_roll = −F_f. The difference is a_push − a_roll = s F / m, without any friction. Two recordings (with and without the load) are still enough.

THE NUMBERS come from two complete recordings (with and without the load) that are fitted together. For the wrong masses only friction, delay and strength were fitted.

GENERAL RULE: if a parameter cannot be seen, there are three possibilities. Add a known part. Measure it with another instrument (a scale). Or combine the parameters into one that can be seen, and do not claim more.`,
  );
  {
    const L = [1, 1.5, 2, 2.5, 3, 4, 5],
      I = Q.identifiable,
      at = (k, m) => I[k][I.masses.indexOf(m)];
    H.lines(s, L, [['empty cart only', L.map((m) => at('error', m)), 'g'], ['with a second recording, 2 kg more', L.map((m) => at('error_with_plate', m)), 's']], 5.7, 1.35, 7.03, 3.55, {
      lo: 0, hi: 0.2, unit: 0.05, x0: 1, x1: 5, xu: 1, xf: '0', xt: 'assumed mass of the empty cart in kg', title: 'Remaining error of the fit in m/s', alt: 'Two curves over the assumed mass: with the empty cart only the remaining error is 0.03 for every mass; with a second recording it has a clear minimum at 2 kilograms',
    });
  }
  formula(s, 'C2_part2_eq_G13_plate', '', 5.7, 5.1, 7.03, 1.35, { fs: 20 });
  src(s, 'Our own calculation, noise 0.03 m/s.', 5.7, 6.55, 7.03);

  // ──────────────── G14
  s = D.deep(
    'C2.G14',
    'Text left',
    'Residuals tell you if the model has the right form',
    [
      'This item gives two tests for a fitted model.',
      '**Test 1: look at the residuals.** Measured minus simulated should be noise without a pattern.',
      'ρ₁ compares each residual with its neighbour. For white noise it lies within ±0.13 (n = 220) in 95% of the cases.',
      'Right form: ρ₁ = −0.01. Wrong form of the friction: ρ₁ = 0.35, and the averaged curve has waves.',
    ],
    `RESIDUAL ANALYSIS
Both fits use a constant friction. The data on the right were made with another law: 1.2 N plus 1.1 N s/m times the speed, plus an extra 1.0 N near standstill that disappears with exp(−(v/0.15)²). This last part is the Stribeck effect.

THE REMAINING ERROR alone (the root mean square) hardly warns you: 0.039 instead of 0.030 m/s. The pattern does.

VALUES: averages over 200 recordings. The recording in the picture on the right has 0.38. The average of the residuals is subtracted before the calculation.

MORE TESTS: residuals over speed, over command and over time. Correlation between the residuals and the old commands: if there is one, the model misses a part of the dynamics. A histogram for outliers.

The limit 1.96/sqrt(n) is an approximation for white noise and for one lag. If you look at 20 lags, about one of them is outside by chance.

The noise of a real sensor is often not white. Record the standing robot first, to know its pattern.`,
  );
  await figeq(s, A + 'C2_part2_G14_residuals.png', 'Two charts of residuals over time; on the left only noise around zero, on the right a wave of 0.04 metres per second under the noise', 'C2_part2_eq_G14_rho', '', { fs: 20, src: 'Calculated example with noise 0.03 m/s.' });

  s = D.deep(
    'C2.G14',
    'Text left',
    'Test 2: another movement, chosen for the task',
    [
      'Predict a recording that was not used for the fit. Compare the error with the noise.',
      'With the wrong form of the friction it grows to four times the noise.',
      'The test movement should be similar to the **task**: same speeds, same loads.',
      'A model is valid **for a purpose and a range**. Write both next to its numbers.',
    ],
    `VALIDATION
For the wrong form the fit finds 2.0 N, 43 ms and 0.83. The delay is wrong by 7 ms: the fit uses every free number to hide the error of the form.

REMAINING ERROR: root mean square of measured minus simulated speed.

A NORMALISED VALUE: 1 − (remaining error / standard deviation of the output) is called the fit in many programs. 100% is perfect; it can be negative.

ONE STEP AHEAD OR FREE RUN? Predicting the next value from the last measured one is easy and hides many errors. A simulation runs freely for many steps. Test it in the same way as you will use it.

CHAOS: with contacts, small differences at the start grow quickly. Then compare distributions (where do 50 thrown boxes end?) and not single curves. Acosta and others compared physics engines with real throws in this way (part 1, C2.G9).

WHAT TO WRITE IN A REPORT: the model and its form, the recordings, the values with intervals and correlations, both errors (fit and test), the range of speeds and loads, the date.`,
  );
  D.table(
    s,
    [
      ['Remaining error in m/s (noise: 0.030)', 'Fit', 'Other movement', 'Neighbours ρ₁'],
      ['Right form of the friction', '0.030', '[[k|0.030]]', '−0.01'],
      ['Wrong form of the friction', '0.039', '[[a|0.117]]', '0.35'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.9, 0.95, 1.6, 1.58], fs: 16, rowH: [0.72, 0.62, 0.62] },
  );
  D.card(s, 5.7, 3.6, 7.03, 2.85);
  D.txt(s, ['**A complete report on an identification contains**', '- the model and what it leaves out', '- values with intervals and correlations', '- the errors of fit and test', '- the range of speeds and loads'], { x: 5.95, y: 3.65, w: 6.55, h: 2.75, fontSize: 17, valign: 'middle', paraSpaceAfter: 4 });
  src(s, `${cites('ljung1999')}, chapter 16. Values: our own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G15
  s = D.deep(
    'C2.G15',
    'Text left',
    'All errors at the same time: Sobol’ indices',
    [
      'The main part changed one number at a time. Here all of them change together, and you learn to divide the blame.',
      'First formula: the share of the variance of the result that disappears if one property p is known exactly. Second formula: also its effects together with the others.',
      'The delay explains 76% of the variance, although all four ranges are realistic. So measure the delay first.',
      'The first shares add up to 0.98: interactions are small **in these ranges**.',
    ],
    `GLOBAL SENSITIVITY
Ranges: mass 2 to 3 kg, friction 1 to 3 N, delay 30 to 70 ms, strength 0.75 to 0.95, independent and uniform. Result y: furthest point of the cart beyond the line. Controller: 232/54.

First-order and total: delay 0.76 / 0.78, mass 0.13 / 0.15, friction 0.07 / 0.07, strength 0.03 / 0.03. Estimated with the method of Saltelli and others (2010).

ONE TENTH MORE around the middle of the ranges: delay + 3.6 cm, mass + 3.1 cm, friction − 1.1 cm, strength − 2.6 cm. Per percent, mass and delay are nearly equally important. The delay has the larger share, because its range is much wider (+/- 40% against +/- 20%). So a ranking always depends on the ranges.

INTERACTION: the pair 232/54 with + 20 ms alone gives 20.6 cm, + 50% mass alone 17.4 cm, both together 31.6 cm.

COST: (k + 2) N runs with k parameters. For a slow simulator use a screening method (Morris) or a fitted substitute model first.`,
  );
  {
    const k = ['delay', 'mass', 'friction', 'strength'],
      ix = [2, 0, 1, 3];
    bars(s, [{ name: 'alone (first order)', labels: k, values: ix.map((i) => Q.sensitivity.first[i]) }, { name: 'with all interactions (total)', labels: k, values: ix.map((i) => Q.sensitivity.total[i]) }], [HX.s, HX.t], 5.7, 1.35, 7.03, 3.55, {
      hi: 0.95, fmt: '0.00', title: 'Share of the variance of the furthest point', cat: 15, alt: 'Bar chart of Sobol indices: delay 0.76 and 0.78, mass 0.13 and 0.15, friction 0.07 and 0.07, strength 0.03 and 0.03',
    });
  }
  formula(s, 'C2_part2_eq_G15_sobol', '', 5.7, 5.1, 7.03, 1.35, { fs: 17 });
  src(s, `${cites('sobol2001', 'saltelli2010')}. Values: our own calculation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G15',
    'Text left',
    'A late brake pushes: the delay costs phase',
    [
      'Let the cart swing around the goal. In time, the braking force always acts against the speed. 50 ms late, it helps the movement during 37% of the time.',
      'A delay τ turns the control signal back by the angle ωτ. We need it at the crossover frequency ω, where the loop gain is 1.',
      'The phase margin is the angle that is left before the swinging grows. It gives the largest allowed delay.',
      'More pull means a higher frequency, so less delay is allowed.',
    ],
    `PHASE MARGIN OF THE CART
Open loop: s (kp + kd jω) / (m (jω)²). Friction is left out, the limit of 30 N too.

TUNED PAIR 232/54, empty cart: ω_c = 23.3 rad/s, margin without delay 79.6 degrees. 50 ms cost 23.3 x 0.05 rad = 66.9 degrees. Largest delay for a controller without time steps: 1.389 rad / 23.3 = 59.5 ms. Our controller holds each command for 10 ms, which acts like 5 ms of delay (another 6.7 degrees). So this estimate allows about 54 ms.
CAREFUL PAIR 104/38 (experiment 5), empty cart: ω_c = 16.5 rad/s, 50 ms cost 47 degrees, 85.2 minus 5 = about 80 ms.
CAREFUL PAIR with 6 kg parcel: ω_c = 4.7 rad/s, 223 minus 5 = about 218 ms.
THE CALCULATION IN STEPS of 10 ms is exact for this linear model, so it decides: the largest root must be below 1. Tuned pair: 0.991 with 50 ms (stable), 1.013 with 60 ms (unstable). Careful pair: 0.988 with 70 ms (stable), 1.001 with 80 ms (slightly unstable: the swinging grows slowly). With 6 kg it is stable up to 210 ms. The same controller on a heavy cart reacts more slowly.

So the training in many worlds found a lower crossover frequency by itself. A6.G3 explains crossover frequency and phase margin from the beginning.

THE FIGURE shows a sine of this frequency (period 270 ms). The product of speed and brake force is positive during 2 x 67 of 360 degrees, that is 37% of the time. With another frequency it is another share.

PREDICTION: with a model of the cart the controller can calculate where the cart will be after 50 ms (Smith predictor). It works as well as the model.`,
  );
  await figeq(s, A + 'C2_part2_G15_late_brake.png', 'Two pairs of waves: with a brake in time the force is always opposite to the speed; 50 milliseconds late there are zones where both have the same sign', 'C2_part2_eq_G15_phase', 'In steps of 10 ms: the tuned pair is stable with 50 ms, not with 60. The careful one with 70, not with 80.', { fs: 20, split: 4.3, src: 'Our own calculation, linear model without friction.' });

  // ──────────────── G16
  s = D.deep(
    'C2.G16',
    'Text left',
    'Why the winner looks too good',
    [
      'You learn why a result in training must be tested in new worlds, even if training and test use the same ranges.',
      'θ are the numbers of the controller, ξ the properties of a world, J the cost (here: time).',
      'The minimum is taken over n worlds that were drawn by chance. It uses their peculiarities. So its value is, on average, below the true optimum.',
      'With one world the winner promises 0.94 s. Even the best pair needs 1.35 s on average (grey line). The winner needs 3.55 s elsewhere: it was chosen badly.',
    ],
    `SIMULATION OPTIMISATION BIAS
Second formula: the expected value of the minimum is smaller than or equal to the minimum of the expected value. Muratore and others describe this for robot learning: the bias is optimistic on average and becomes smaller with more domains. In one single training the result elsewhere can also be better by luck.

NUMBERS: mean time in the n practice worlds, then in 4,000 other worlds of the same ranges:
1: 0.94 / 3.55; 2: 1.09 / 2.46; 5: 1.23 / 1.78; 10: 1.28 / 1.54; 20: 1.30 / 1.46; 50: 1.32 / 1.40; 100: 1.34 / 1.37; 500: 1.35 / 1.35 s.
Each value is the average of 300 trainings. The practice worlds were drawn from a separate pool. A crash counts as 9 s, a cart that is too late as 6 s.

TWO DIFFERENCES, do not mix them up. The grey line is the best of the 1,000 pairs, 1.35 s in the 4,000 other worlds. (It is chosen and tested in the same 4,000 worlds, so it is itself a little too good.)
Below the line: 0.94 instead of 1.35 s. This is the bias of the formula. The promise is too good.
Above the line: 3.55 instead of 1.35 s. This is the cost of a badly chosen pair. The formula says nothing about it. With one practice world the winners crash in 30% of the other worlds, and each crash counts as 9 s. Their carts that arrive need only 1.26 s.

THE SAME EFFECT in machine learning is overfitting, in statistics the winner's curse: the best of many noisy measurements is partly the luckiest one.

WHAT TO DO: test in worlds that were not used for the choice, report that number, and use enough worlds. In reinforcement learning with thousands of parallel worlds this part of the gap is small. The part "none of the worlds is like reality" remains.`,
  );
  {
    const W = Q['winner too good'];
    catline(s, W.map((w) => String(w[0])), [['in the practice worlds', W.map((w) => w[1]), 's'], ['in 4,000 other worlds', W.map((w) => w[2]), 'a'], ['the best pair of all', W.map(() => Q['best pair of the 1,000']), 'g']], 5.7, 1.35, 7.03, 3.55, {
      hi: 4, unit: 1, xt: 'number of practice worlds', title: 'Average time of the winner in seconds', alt: 'Three curves over the number of practice worlds: the time in practice rises from 0.94 to 1.35 seconds, the time in other worlds falls from 3.55 to 1.35, and a level line at 1.35 shows the best pair of all',
    });
  }
  D.card(s, 5.7, 5.1, 7.03, 1.4);
  D.eq(s, 'C2_part2_eq_G16_bias', 5.85, 5.1, { fs: 19, w: 6.75, h: 1.4 });
  src(s, `${cites('muratore2022')}. Values: our own calculation. Crash: 9 s, too late: 6 s.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G16',
    'Text left',
    'Average, worst case, or the worst 5%?',
    [
      'Domain randomisation usually minimises the **average** cost over all worlds. This allows rare disasters, if they are rare enough.',
      '**Worst case:** good for safety, but one impossible world in the range spoils the result.',
      '**CVaR** is between the two: the average of the worst part, here of the worst 5% (α = 0.95).',
      'The median is dangerous here: it does not notice 20% crashes, because they are not in the middle.',
    ],
    `WHICH CRITERION?
Each criterion chose a pair in 500 practice worlds. This training was repeated 200 times with new practice worlds, and each winner was tested in 4,000 other worlds. A crash counts as 9 s.

average: middle pair 113 / 45. Average 1.35 s, 0.09% crashes, slowest arrived cart 1.93 s. 36 of the 200 trainings gave a pair with some crashes, at most 0.57%.
worst world: 194 / 77. 1.45 s, no crash, slowest 1.79 s.
worst 5% (CVaR): 177 / 68. 1.41 s, no crash, slowest 1.81 s.
median: 147 / 46. Median 1.23 s, average 2.76 s, 19.9% crashes.

The cost of a crash is a decision by people. With 9 s per crash the average already avoids nearly all of them. With a smaller value it would accept more.

CVaR: Rockafellar and Uryasev (2000). c becomes the value at risk (the 95% quantile). The formula is convex in c and can be minimised together with θ.

STATIC, ADAPTIVE, ADVERSARIAL: Muratore and others sort the methods in this way. Static: fixed ranges. Adaptive: ranges follow data (C2.G17). Adversarial: an opponent looks for difficult worlds during the training, similar to the worst case.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.05);
  D.eq(s, 'C2_part2_eq_G16_goal', 5.95, 1.35, { fs: 20, w: 6.55, h: 1.05 });
  D.table(
    s,
    [
      ['Pair with the best', 'Average', 'Slowest arrived', 'Crashes'],
      ['average', '[[s|1.35 s]]', '1.93 s', '0.1%'],
      ['worst world', '1.45 s', '[[s|1.79 s]]', 'none'],
      ['average of the worst 5%', '1.41 s', '1.81 s', 'none'],
      ['median', '2.76 s', '1.94 s', '[[a|20%]]'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [2.95, 1.25, 1.65, 1.18], fs: 15.5, rowH: [0.5, 0.47, 0.47, 0.47, 0.47] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.25);
  D.eq(s, 'C2_part2_eq_G16_cvar', 5.95, 5.2, { fs: 19, w: 6.55, h: 1.25 });
  src(s, `${cites('rockafellar2000', 'muratore2022')}. Values: average of 200 trainings, a crash counts as 9 s.`, 5.7, 6.55, 7.03);

  // ──────────────── G17
  s = D.deep(
    'C2.G17',
    'Text left',
    'From one push to a range of worlds',
    [
      'You learn to calculate the range for the randomisation from data, so that it does not have to be guessed.',
      'ξ are the unknown properties, y the recorded push. Each world gets a weight: how well does it explain the recording?',
      'Before: friction 0 to 5 N, delay 0 to 120 ms, strength 60 to 110%.',
      'After one push: 2.3 ± 0.2 N, 55 ± 4 ms, 89 ± 2%. Friction and strength move **together** (correlation 0.98).',
    ],
    `BAYES' RULE FOR WORLDS
We drew 5 million worlds from the wide range (uniform), simulated the push for each, and gave weights exp(−sum of squares / (2 σ²)). About 2,300 effective samples remained.

THE RECORDING was poor on purpose: 1 s, 100 values, with a noise of 0.10 m/s. So the range after it is not tiny. The true values (2 N, 50 ms, 85%) lie near the edge of the cloud, about 1.5 standard deviations away. This is normal for one single noisy recording.

THE CORRELATION is the important result. If friction and strength are randomised independently within their ranges, most worlds contradict the data. Draw from the cloud.

ASSUMPTION: the model has the right form. If not, the cloud becomes narrow around wrong values. Keep a minimum width.

WITHOUT A FORMULA for the probability: BayesSim (Ramos and others) learns the way back from recordings to parameters with a neural network. This also works for simulators that are slow or not differentiable.`,
  );
  await figeq(s, A + 'C2_part2_G17_ranges.png', 'Two scatter plots: grey points fill the whole range before the push; after it only a narrow diagonal cloud near the true value remains', 'C2_part2_eq_G17_bayes', '', { fs: 20, src: `Our own calculation. Learned variant: ${cites('ramos2019')}.` });

  s = D.deep(
    'C2.G17',
    'Text left',
    'Does the calculated range help?',
    [
      'We trained the cart with three kinds of practice worlds, 20 times each, and tested with all loads.',
      '**One guessed world:** fast, but 21% of the drives fail.',
      '**Wide ranges:** all arrive, 1.54 s.',
      '**Ranges from one push:** 99.5% arrive, 1.31 s. In the worst of the 20 trainings 90% arrived.',
      'Real projects do this in turns: practise, measure with the real robot, correct the ranges, practise again.',
    ],
    `ADAPTIVE RANDOMISATION
THE RECORDING: 1 s, 100 values, sensor noise 0.10 m/s. EACH TRAINING uses 40 practice worlds. The times are averages of the drives that arrived.

In all three cases the mass was varied from 2 to 8 kg. Only friction, delay and strength differ: one guessed value, the wide range before the push, or the cloud after the push.

guess: 79.3% (worst of 20 trainings 44.9%), 1.23 s.
wide: 100% (100%), 1.54 s.
one push: 99.5% (90.1%), 1.31 s.

SAFETY: every new program that comes out of this loop is a first test again. Nobody within reach, low speed, a separate protective stop that works without the program (C2.3, way 4).

CHEBOTAR and others (2019) close the loop between simulation and reality: they compare the movement of the real robot with the simulated one and move the distribution of the parameters. They showed it with a peg swinging into a hole and with opening a cabinet drawer.

OPENAI's automatic domain randomisation works in the other direction: the ranges start small and become wider as soon as the program is good enough at their edge. No real data are needed for this. The final ranges are very wide, and the training needs an enormous amount of simulation (about 13,000 years of simulated experience for the hand).

WHICH ONE? If you can measure: from data. If you cannot, or if the robot changes later: growing ranges.`,
  );
  D.table(
    s,
    [
      ['Friction, delay and strength in practice', 'Arrive', 'Worst of 20', 'Time'],
      ['one guessed value', '[[a|79%]]', '45%', '1.23 s'],
      ['wide ranges', '[[k|100%]]', '100%', '1.54 s'],
      ['ranges from one push', '[[s|99.5%]]', '90%', '1.31 s'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.3, 1.2, 1.43, 1.1], fs: 16.5, rowH: [0.72, 0.6, 0.6, 0.6] },
  );
  {
    const b = [['Practise', X.T], ['Real robot', X.A], ['Compare', X.S], ['New ranges', X.DK]];
    b.forEach((q, i) => {
      box(s, q[0], '', 5.7 + i * 1.8, 4.35, 1.6, 0.7, q[1], { fs: 15 });
      if (i < 3) D.line(s, 7.31 + i * 1.8, 4.7, 7.49 + i * 1.8, 4.7, { arrow: true, w: 2.25, color: X.INK });
    });
    D.line(s, 11.9, 5.05, 11.9, 5.4, { w: 2.25, color: X.INK });
    D.line(s, 11.9, 5.4, 6.5, 5.4, { w: 2.25, color: X.INK });
    D.line(s, 6.5, 5.4, 6.5, 5.07, { w: 2.25, color: X.INK, arrow: true });
  }
  D.txt(s, 'The loop of Chebotar and others. Growing ranges without real data are the other way (robot hand of OpenAI).', { x: 5.7, y: 5.6, w: 7.03, h: 0.75, fontSize: 16 });
  src(s, `${cites('chebotar2019', 'openai2019')}. Values: our own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G18
  s = D.deep(
    'C2.G18',
    'Text left',
    'Estimate the mass while driving',
    [
      'This item shows how a robot improves an estimate with every new value, without storing the old ones.',
      'â is the acceleration for 1 N, φ the force after friction summed over time, P the uncertainty of â, σ the noise.',
      'Recursive least squares: new estimate = old estimate + gain × surprise.',
      'After 150 ms the mass of a 5 kg cart is known to ±0.45 kg, after 300 ms to ±0.12 kg (one standard deviation). A light cart is known sooner.',
    ],
    `RECURSIVE LEAST SQUARES
Model: v(t) = a φ(t), with φ = the sum of (s F − F_f) dt after the delay, and a = 1/m. The estimate of the mass is 1/â.

Noise of the speed 0.03 m/s, 100 values per second, force 12 N, 400 tries.
Standard deviation at 150 / 200 / 300 ms:
2 kg: 0.07 / 0.04 / 0.02 kg. 5 kg: 0.45 / 0.25 / 0.12 kg. 8 kg: 1.15 / 0.60 / 0.30 kg.
The error grows roughly with m², because dm = − m² da.

THE MEAN of the 400 estimates after 150 ms is 1.93, 4.86 and 7.73 kg: slightly too small, because the friction at the start is approximated. After 1 s this error has almost gone.

WHEN THE LOAD CHANGES, for example when a parcel is taken away, the old values belong to another mass. Start again: set φ to zero and P to its first, large value. The cart must stand still at this moment, because v = a φ says: no push yet, no speed yet. If it still moves, use the change of the speed since the restart, v − v₀ = a φ.
EXAMPLE of the mistake: a cart of 5 kg drives 1 m/s when the estimate starts again. After 0.1 s of pushing φ = 8.2 N x 0.1 s = 0.82 Ns, and the speed is 1.164 m/s. With v = a φ the mass is 0.82 / 1.164 = 0.70 kg. With the change of the speed it is 0.82 / 0.164 = 5 kg.

EXCITATION: as long as φ is zero, nothing is learned. The equation v = a φ holds from the start of a push at standstill until the cart stops. So weigh during a push.

A Kalman filter with a constant state is the same calculation (C3, part 2).`,
  );
  await figeq(s, A + 'C2_part2_G18_mass.png', 'Estimated mass over time for carts of 2, 5 and 8 kilograms; the bands are wide after 0.1 seconds and narrow after 0.3 seconds', 'C2_part2_eq_G18_rls', '', { fs: 15, src: 'Our own calculation, noise 0.03 m/s.' });

  s = D.deep(
    'C2.G18',
    'Text left',
    'What the estimate assumes, and a learned variant',
    [
      'The estimate is only as good as the assumed strength and friction (with a hat). With wrong ones it stays wrong, however long it measures.',
      'A robot dog does not need the mass itself. It needs the right movement.',
      '**RMA** (Kumar and others): one network walks. A second one looks at the last 0.5 s of movement and gives a short code for “what is different”.',
      'Both were trained only in simulation.',
    ],
    `BIAS OF THE ESTIMATE
Numbers: F = 12 N, truth s = 0.85, F_f = 2 N: 8.2 N. Assumed s = 1, F_f = 1 N: 11 N, so the mass comes out 34% too large. Assumed s = 0.7, F_f = 3 N: 5.4 N, 34% too small. More data do not help: this is a systematic error.

RMA, RAPID MOTOR ADAPTATION: in the first phase the walking network gets the true properties of the simulated world (friction, load, strength of the motors) in a compressed form, the "extrinsics". In the second phase another network learns to guess this code from the last 50 steps of states and actions, because the real robot does not know its true friction.

ON THE REAL ROBOT (Unitree A1): 70% success walking down stairs on a hiking trail, 80% on a cement pile and a pile of pebbles. No camera was used.

INTERPRETATION: the code is not a measured mass. Different causes can give the same code, when they need the same reaction. This avoids the problem of C2.G13.

LEE and others (2020) use a similar idea. A teacher network is trained first; it knows the terrain of the simulation. A student network learns to do the same with what the robot feels in its own body only: the joints and the movement of the body, over the last moments. It has no knowledge of the terrain.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'C2_part2_eq_G18_wrong', 5.95, 1.35, { fs: 22, w: 6.55, h: 1.35 });
  D.table(
    s,
    [
      ['Assumed motor and friction', 'Estimated mass'],
      ['85% and 2 N (true)', 'right'],
      ['100% and 1 N', '[[a|34% too heavy]]'],
      ['70% and 3 N', '[[a|34% too light]]'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [4.1, 2.93], fs: 16, rowH: [0.46, 0.46, 0.46, 0.46] },
  );
  box(s, 'last 0.5 s', 'states, commands', 5.7, 5.0, 2.0, 0.85, X.S, { fs: 15, fs2: 14 });
  box(s, 'Network 2', '10 per second', 8.0, 5.0, 2.1, 0.85, X.T, { fs: 15, fs2: 14 });
  box(s, 'Network 1', '100 per second', 10.63, 5.0, 2.1, 0.85, X.A, { fs: 15, fs2: 14 });
  D.line(s, 7.71, 5.42, 7.98, 5.42, { arrow: true, w: 2.25, color: X.INK });
  D.line(s, 10.12, 5.42, 10.61, 5.42, { arrow: true, w: 2.25, color: X.INK });
  D.txt(s, 'code: “what is different”', { x: 8.6, y: 5.9, w: 3.5, h: 0.35, fontSize: 14, align: 'center' });
  src(s, `${cites('kumar2021', 'lee2020')}. Table: our own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G19
  s = D.deep(
    'C2.G19',
    'Text left',
    'What does “6 of 6” prove?',
    [
      'You learn to read a success rate like a measurement, with an interval.',
      'The bars show which true success rates agree with the result (95% Clopper-Pearson interval).',
      '6 of 6 agrees with a true rate of 54%. 5 of 6 and 6 of 6 cannot be told apart. Condition: the tries are drawn at random from the later use.',
      'Rule of three: no failure in n tries means a failure rate p below about 3/n. For “below 5%” you need 59 tries without any failure.',
    ],
    `INTERVALS FOR SUCCESS RATES
Clopper and Pearson (1934): the exact interval from the binomial distribution. It contains the true rate in at least 95% of the cases, often more.

VALUES: 0/6: 0 to 46%. 5/6: 36 to 100%. 6/6: 54 to 100%. 20/20: 83 to 100%. 100/100: 96.4 to 100%. 300/300: 98.8 to 100%.

RULE OF THREE: (1 − p)^n = 0.05 gives p = 1 − 0.05^(1/n), about 3/n for large n. It is a one-sided limit; the bars in the figure are two-sided. So for 100 tries without a failure the rule gives 97% and the bar 96.4%. 59 tries: 4.95%. Hanley and Lippman-Hand (1983).

CONDITION: the tries must be drawn at random from the later use, and must be independent. The six parcels of the exercise were chosen by us, from 0 to 6 kg. They are a useful test, but strictly speaking the interval does not apply to them. Six drives with the same parcel under the same lamp are not six independent tries either.

IN SIMULATION tries are cheap. Then the interval becomes narrow, but only for the simulated worlds. It says nothing about the gap.

EXAMPLE FROM THE MAIN PART: Swift won 15 of 25 races, interval 39 to 79%. The hand of OpenAI: 6 of 10 has an interval of 26 to 88%.`,
  );
  await figeq(s, A + 'C2_part2_G19_intervals.png', 'Bars of 95 percent intervals: 0 of 6 up to 46 percent, 5 of 6 from 36, 6 of 6 from 54, 20 of 20 from 83, 100 of 100 from 96.4, 300 of 300 from 98.8 percent', 'C2_part2_eq_G19_three', 'p is the failure rate that is still possible after n tries without a failure.', { fs: 20, split: 4.0, src: `${cites('clopper1934', 'hanley1983')}.` });

  s = D.deep(
    'C2.G19',
    'Text left',
    'Is program B really better than A?',
    [
      '**Fisher’s exact test** keeps the total number of successes and asks: how often does chance alone divide them at least so unequally?',
      '15 against 18 of 20 looks better, but chance explains it easily: p = 41%.',
      '80 against 92 of 100: only 2%.',
      'Better than more tries: test both on the **same** cases (same parcel, same start), and measure a number such as time or distance.',
    ],
    `COMPARING TWO PROGRAMS
Fisher's exact test, two-sided: 5 against 6 of 6: p = 1.0. 15 against 18 of 20: p = 0.41. 80 against 92 of 100: p = 0.024.

WHAT p MEANS HERE: the two programs are equal, and the total number of successes is as we saw it, for example 33 of 40. Now chance alone deals the 33 successes to the two programs. p is the probability of all divisions that are at most as likely as ours. It is not the probability that the programs are equal.

EXAMPLE 5 AGAINST 6 OF 6: 11 successes and one failure. One of the two programs must have the failure, so the division is always 5 and 6: p = 100%. The question "how often do two equal programs differ by at least one of six?" is another one. Its answer depends on the true rate, which nobody knows: 77% for a true rate of 50%.

PAIRED TESTS: if both programs run the same cases, count only those in which exactly one succeeds, and test whether they are divided equally (McNemar's test). Fisher's test is for separate cases. In simulation this is easy: use the same start numbers for both.

A CONTINUOUS MEASURE (distance to the goal) contains more information than yes/no. Then use bootstrap intervals for the difference.

SEVERAL TRAININGS: a comparison of two METHODS needs several trainings of each. 1,000 tests of one single training say much about this one and little about the method. Our cup finder shows it: with 100 photos alone, five trainings gave 1.2 to 27 cm.

MANY COMPARISONS: you test 20 variants that are all equal to the old one. If the tests are independent and each one gives a false alarm in exactly 5% of the cases, the chance is 1 − 0.95^20 = 64% that at least one variant looks different, better or worse. That at least one looks BETTER has a chance of 1 − 0.975^20 = 40%. (Fisher's test gives a false alarm in at most 5% of the cases, usually in fewer. Then these chances are smaller, too.)`,
  );
  D.table(
    s,
    [
      ['Program A', 'Program B', 'p: at least so unequal by chance, same total'],
      ['5 of 6', '6 of 6', '100%'],
      ['15 of 20', '18 of 20', '41%'],
      ['80 of 100', '92 of 100', '[[k|2%]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.75, 1.75, 3.53], fs: 16.5, rowH: [0.75, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.15, 7.03, 2.3);
  D.txt(s, ['**Before you compare two methods**', '- decide on the measure and the number of tries first', '- use the same cases for both', '- train each method several times', '- report all runs, also the bad ones'], { x: 5.95, y: 4.2, w: 6.55, h: 2.2, fontSize: 17, valign: 'middle', paraSpaceAfter: 5 });
  src(s, 'Fisher’s exact test, two-sided. Our own calculation.', 5.7, 6.55, 7.03);

  // ──────────────── G20
  s = D.deep(
    'C2.G20',
    'Text left',
    'Which variety does the work?',
    [
      'You learn to test each kind of variety separately. Switch **one** off, train again, compare (an **ablation**).',
      'Without **other objects** the error on the photos, where other objects stand on the table, is 26 cm. Without **patterns** on table and wall: 18 cm. Without varied **light:** 8 cm.',
      'Without variation of the camera or of noise and blur the result becomes a little **better**.',
      'So variety helps only where practice and use really differ. Elsewhere it makes the task harder.',
    ],
    `ABLATION
Middle of five trainings, 6,000 pictures each, tested with the 800 stand-in photos of the first room; smallest and largest of the five in brackets.
all kinds: 5.2 cm (3.7 to 5.9)
without other objects: 25.9 (19.3 to 27.1)
without patterns of table and wall: 18.4 (13.8 to 22.2)
without light: 8.4 (6.9 to 11.6)
without camera: 3.3 (3.2 to 4.1)
without noise, blur, colour error: 3.4 (2.9 to 3.6)

WHAT "OFF" MEANS: no other objects: only the cup stands on the table. No patterns: table and wall have one fixed colour each. No varied light: one lamp in a fixed place. Fixed camera: always the nominal place, direction and opening. No noise: the picture stays as it was drawn, also without the change of colour and contrast. The experiment shows how the results differ. It does not show which part of a picture a network uses.

WHY IS THE CAMERA DIFFERENT? The network must give the place on the table in centimetres, from one small picture. If the camera moves by some centimetres and degrees from picture to picture, this place becomes uncertain, and the network cannot see the camera. In the photos the camera has one fixed position close to the nominal one. If your camera is mounted firmly, measure it (calibration, A3), and vary only the remaining uncertainty.

THIS IS A SMALL EXPERIMENT with one object and stand-in photos. The ranking will be different for your robot. The method, one kind off at a time and several runs, stays the same.

THE SAME QUESTION WITH REAL PHOTOS (Tobin and others, table II): without other objects in the training the error on photos with other objects grows from 1.8 to 7.2 cm. A moving camera helps there a little (2.4 without, 1.8 cm with it). Noise has almost no effect. So two of three points agree with our experiment, and the camera does not.`,
  );
  {
    const K = [['all kinds', 'random'], ['no other objects', 'without things'], ['no patterns', 'without surfaces'], ['no varied light', 'without light'], ['fixed camera', 'without camera'], ['no noise, no blur', 'without sensor']];
    bars(s, [{ name: 'cm', labels: K.map((k) => k[0]), values: K.map((k) => CUP['median of the runs'][k[1]].real[0]) }], [HX.t], 5.7, 1.35, 7.03, 4.0, {
      dir: 'bar', hi: 30, gap: 40, cat: 15, fmt: '0.0" cm"', title: 'Typical error on the photos', alt: 'Bar chart: with all kinds of variety 5.2 centimetres, without other objects 25.9, without patterns 18.4, without varied light 8.4, with a fixed camera 3.3, without noise and blur 3.4',
    });
  }
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, 'Vary what really differs, and **test it by switching it off.**', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Our own experiment, middle of five trainings. A study with real photos: ${cites('tobin2017')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G20',
    'Text left',
    'How many pictures, and in which order?',
    [
      'With 100 varied pictures the network learns nothing useful. The error falls only with thousands of **different** worlds.',
      'All trainings in the chart had 3,000 steps with 64 pictures each. With few pictures the network sees the same ones again and again, and learns them by heart.',
      'Two ways to add real photos: first invented, then both together (ours), or first invented, then only real (**fine-tuning**).',
      'Keep some invented pictures in the mix if the robot will also work in other rooms.',
    ],
    `NUMBER OF PICTURES
Middle of five trainings (smallest to largest), first room:
100: 29.9 cm (26.8 to 30.6), no better than "always in the middle"
500: 24.3 cm (21.6 to 30.2); on new varied pictures already 5.7 cm
2,000: 10.7 cm (5.6 to 17.1)
6,000: 5.2 cm (3.7 to 5.9)

TOBIN and others found the same shape in real photos: the error falls quickly until some thousand pictures, then slowly.

THE MIX in our experiment: 3,000 steps with 64 invented pictures, then 1,000 steps with 48 invented pictures and 16 photos each. For "photos alone" the network sees only photos, for 1,500 steps. With 4,000 steps for every network (first room / other room, middle of five): 20 photos 29 / 27 cm, 100 photos 2.3 / 16 cm, 400 photos 0.65 / 14 cm, invented pictures alone 4.6 / 9.1 cm. The order does not change.

FINE-TUNING with real photos only was not part of our experiment: we trained with photos alone, with invented pictures alone, and with the mix. So our numbers do not show what a network forgets during fine-tuning. They show that the mix was better than photos alone in the other room (5 against 13 cm with 400 photos). Tremblay and others trained with invented pictures of cars, then fine-tuned with real ones, and were better than with the real pictures alone.

GENERATED PICTURES: since about 2023, networks that generate pictures are also used to change invented or real training pictures. Their labels are not exact any more, because the generator can move the cup. Check a sample by eye.`,
  );
  {
    const N = [100, 500, 2000, 6000],
      R = CUP['median of the runs'];
    catline(s, N.map((n) => n.toLocaleString('en')), [['room of the photos', N.map((n) => R[n === 6000 ? 'random' : 'random ' + n].real[0]), 's'], ['another room', N.map((n) => R[n === 6000 ? 'random' : 'random ' + n].room2[0]), 'a']], 5.7, 1.35, 7.03, 4.0, {
      hi: 35, unit: 5, xt: 'number of different invented pictures', title: 'Typical error in cm', alt: 'Two falling curves over the number of invented pictures: in the room of the photos from 30 centimetres with 100 pictures to 5 with 6,000, in another room from 31 to 10',
    });
  }
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, 'Always answering “in the middle of the table” gives 27 cm.', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Our own experiment. Fine-tuning: ${cites('tremblay2018')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G21
  s = D.deep(
    'C2.G21',
    'Text left',
    'An alarm: early or reliable?',
    [
      'You learn to choose the limit of an alarm from the number of false alarms that you accept.',
      'z is the residual divided by its normal spread σ. One measurement per week.',
      '**Limit 2σ:** fast (7.5 weeks), but in 70% of the years without any fault it rings at least once.',
      '**Limit 3σ:** 7% of the years, 10 weeks.',
      '**CUSUM** adds up small differences above κ. It finds a small, constant shift much earlier.',
    ],
    `ALARMS
Residual of the weekly friction, σ = 0.07 N m, one-sided test (only "too high" counts), 52 weeks, 20,000 simulated years. The signal is simpler than on the slide with the gear (C2.6): only noise, and wear that grows by the same formula. In the picture it starts after week 15.

A SLOW, HARMLESS CHANGE rings the alarm, too. The curve of the main part also swings slowly by 0.05 N m, as from warm and cold weeks. If the expected value does not contain this swing, a healthy gear gives a false alarm in 72% of the years with this CUSUM (13% without the swing), and in 19% with the 3σ limit (7% without). A CUSUM finds small lasting shifts, whatever their reason. So the expected value must follow the temperature.

NO PROTECTION FOR PEOPLE: this alarm is calculated by a program from a sensor. It helps to plan repairs and is no protective device.

one value above 2σ: false alarm within a year 70%, mean time to the alarm 7.5 weeks after the start.
one value above 3σ: 6.6%, 10.1 weeks.
CUSUM κ = 0.5, h = 4: 13.4%, 9.0 weeks.
CUSUM κ = 0.5, h = 4.8: 6.1%, 9.5 weeks.
The sum starts at zero, g_0 = 0. Values below κ make it smaller, but never smaller than zero. The picture uses h = 4.

FOR A SMALL CONSTANT SHIFT of one σ the difference is large: 3σ limit 43.8 weeks, CUSUM (h = 4.8) 10.0 weeks, with the same number of false alarms. For the wear, which grows faster and faster, the advantage is small.

70% AND NOT 2.3%: 52 chances per year. 1 − 0.977^52 = 0.70.

κ is half of the shift that you want to find, in units of σ. h follows from the allowed false alarms. Page (1954).

TWO COSTS: a missed fault and a false alarm. People stop looking after several false alarms. Isermann's book treats fault diagnosis for machines.`,
  );
  await figeq(s, A + 'C2_part2_G21_alarm.png', 'The same residuals twice: a single value passes the limit of 3 sigma in week 26, the sum of the differences passes its limit in week 19', 'C2_part2_eq_G21_cusum', '', { fs: 20, src: `${cites('page1954', 'isermann2006')}. Calculated example.` });

  // ──────────────── G22
  s = D.deep(
    'C2.G22',
    'Text left',
    'Late values: how many, how late, and what then?',
    [
      'This item shows which kind of lateness the cart survives.',
      'With 10% late values this cart arrives nearly always, if the motor keeps the **last** command. With **no force** meanwhile it is worse.',
      'A constant extra delay of only 30 ms is worse than 10% of the values 100 ms late.',
      'Measure the delay and its jumps (**jitter**).',
    ],
    `JITTER AND LOST COMMANDS
Tuned pair 232/54, empty cart, delay of 50 ms included. 4,000 drives for each line, with random late values. Numbers: distance beyond the line (median and 99% value) and share of drives that hit the shelf.

all in time: 3.7 cm.
1% late by 100 ms: 3.7 / 5.8 cm, 0%.
10%: 3.7 / 10.0 cm, 0.3%.
30%: 5.8 / 22.4 cm, 5.8%.
30%, and no force until the next value: 12.2 / 37.6 cm, 39%.
every value 30 ms late: 29.3 cm, 100%.
every value 100 ms late: 96.5 cm, 100%.

WHY IS THE CONSTANT DELAY WORSE? When a command is late, the motor keeps the previous one, and the next command arrives in time. A late command that arrives after a newer one is thrown away. The constant delay acts in every moment (C2.G15).

HOLD OR ZERO? Hold is better for short gaps. After a longer silence (for example 0.2 s) the robot must stop in a planned way: a cart brakes, a drone hovers and lands. The part of the program that watches the silence is called a watchdog; the 0.2 s are its time limit. A watchdog is a rule in an ordinary program and does not protect people. That needs a separate protective stop.

HARD REAL TIME: a missed deadline is a failure. SOFT: it lowers the quality. The motor current control (10 to 40 kHz) is hard, a camera at 30 pictures per second mostly soft. 

LIU AND LAYLAND (1973): n tasks always meet their deadlines if the total load is not larger than n(2^(1/n) − 1), which goes to 69% for many tasks. LOAD here is not an average as in C2.6. For each task it is the LONGEST computing time divided by the period, and the time for switching between the tasks is included. Example: a step of 2 ms that needs 0.005 ms on average and 17 ms at worst has an average load of 0.25%, but for this proof 850%. D4.G8 shows the calculation. Conditions: one processor, periodic tasks that do not wait for each other, each deadline is the start of the next period, a task with a shorter period has the higher priority and may interrupt the others. A higher load does not prove that a deadline is missed; then it has to be calculated in more detail. C1 has more about it.`,
  );
  D.table(
    s,
    [
      ['Commands of the cart', 'Beyond the line', 'Hits the shelf'],
      ['all in time', '4 cm', '0%'],
      ['10% are 100 ms late', '4 cm', '0.3%'],
      ['30% are 100 ms late', '6 cm', '6%'],
      ['the same, no force meanwhile', '12 cm', '[[a|39%]]'],
      ['every command 30 ms later', '29 cm', '[[a|100%]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [4.1, 1.5, 1.43], fs: 15.5, rowH: [0.75, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.txt(s, '**Hold for a short gap, then stop as planned.** A **watchdog** watches the time. It does not protect people.', { x: 5.95, y: 5.45, w: 6.55, h: 1.0, fontSize: 17, valign: 'middle' });
  src(s, `Middle value of the drives. Our own calculation. Deadlines: ${cites('liu1973')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G23
  s = D.deep(
    'C2.G23',
    'Title only',
    'Standards for twins and models, December 2026',
    null,
    `STANDARDS
WHAT WE KNOW, AND HOW: we have not read the six parts of ISO 23247, because they cost money. For parts 3 to 6 we saw only the titles and short summaries that a web search showed (December 2026). The questions in the table are our own words for these titles. For more, read the documents.

ISO 23247, "Automation systems and integration: Digital twin framework for manufacturing".
Part 1: overview and general principles (2021). Part 2: reference architecture (2021). Part 3: digital representation of manufacturing elements (2021). Part 4: information exchange (2021). Part 5: digital thread for digital twin (2026). Part 6: digital twin composition (2026).

WHAT IT IS NOT, by its title: a file format or a program. It is a framework. So do not expect that two products which "follow ISO 23247" understand each other. Ask for the interface.

FMI, the Functional Mock-up Interface, is a different thing: a real interface for exchanging simulation models between programs. Version 3.0.2. A model is packed into a file (FMU) with a description in XML and with compiled code, source code or both. Many tools can export and import it. It is useful for test benches: the supplier of the motor can deliver a model without its source code.

CHECK the current versions before you cite them: standards are revised.`,
  );
  D.table(
    s,
    [
      ['Document', 'What it answers', 'Year'],
      ['ISO 23247-1', 'Which words do we use, and what must a twin in a factory be able to do?', '2021'],
      ['ISO 23247-2', 'Of which building blocks does it consist?', '2021'],
      ['ISO 23247-3', 'Which information describes the things in a factory?', '2021'],
      ['ISO 23247-4', 'How do the parts of a twin exchange information?', '2021'],
      ['ISO 23247-5 and -6', 'How are the data of a whole product life connected (digital thread)? How are several twins combined?', '2026'],
      ['FMI 3.0.2', 'How does one program use a simulation model that was made with another one?', '2024'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 8.23, 1.2], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.8, 0.62] },
  );
  D.txt(s, 'ISO 23247 orders words and building blocks. It is **not a file format**. FMI is an interface that programs can use directly.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, `${cites('iso23247-1-2021', 'fmi302')}. Questions in our own words, after the titles.`);

  await D.save(path.join(__dirname, '../decks/C2_2_Can_You_Trust_a_Simulation.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
