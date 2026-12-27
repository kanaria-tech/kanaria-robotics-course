// D4, part 1: builds decks/D4_1_Which_Computer_Runs_Which_Loop.pptx
//   node D4/D4_part1_deck.js
// Numbers: D4_part1_numbers.py, D4_part1_detector_quantisation.json (server), D4_part1_detector_on_laptop.json (laptop),
//   D4_shared_small_network_experiments.json, D4_part1_webots_variants.json, D4_part1_timer_jitter.json
// Pictures: D4_part1_new_pictures.py, D4_part1_animations_2d.py, D4_part1_animations_real_time.py, D4_part1_title_picture_and_opener_animations.py, D4_part1_pictures.py
const fs = require('fs'),
  path = require('path');
const NAME = 'Which computer runs which loop?';
const H = require('../lib/head.js')('D4', NAME, 1, 'D4_part1_title_picture.jpg');
const { D, pres, X, A, G, S, src, opener, big, box, rows, cites, HX } = H;
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f)));
const M1 = read('D4_part1_detector_quantisation.json'),
  ML = read('D4_part1_detector_on_laptop.json'),
  M2 = read('D4_shared_small_network_experiments.json');
const DAMB = '8A5A00'; // dark amber, for text
// a bar chart that can be edited in PowerPoint
const bars = (s, o) =>
  s.addChart(pres.charts.BAR, o.series, {
    x: o.x, y: o.y, w: o.w, h: o.h,
    barDir: o.dir || 'col',
    barGrouping: 'clustered',
    chartColors: o.cols,
    barGapWidthPct: o.gap ?? 55,
    ...D.chartFonts,
    catAxisLabelFontSize: o.cf || 14,
    catAxisLabelColor: X.INK,
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || '0',
    dataLabelFontSize: o.lf || 15,
    dataLabelFontBold: true,
    valAxisMinVal: o.lo ?? 0,
    valAxisMaxVal: o.hi,
    ...(o.log ? { valAxisLogScaleBase: 10 } : {}),
    ...(o.dir === 'bar' ? { catAxisOrientation: 'maxMin' } : {}),
    showLegend: o.series.length > 1,
    legendPos: 'b',
    legendFontSize: 14,
    legendColor: X.INK,
    showTitle: !!o.title,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt,
    objectName: o.title || o.alt,
  });
// names for source lines when two pages of one maker are used, or when the maker's name alone says too little
const JETSON = 'NVIDIA, pages Jetson Orin and Jetson Thor',
  YOLOX = 'YOLOX (Megvii)';
// H.fig, but the card of the key sentence is not higher than it has to be
const fig = async (s, file, alt, o = {}) => {
  if (!o.key || o.cap) return H.fig(s, file, alt, o);
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    y = 1.42 + (7.03 * (m.pageHeight || m.height)) / m.width;
  await H.fig(s, file, alt, { ...o, key: undefined });
  key(s, o.key, 5.7, y, 7.03, Math.min((o.src ? 6.45 : 6.6) - y, 0.95), o.fs);
};
// one key sentence in a card
const key = (s, t, x, y, w, h, fs_ = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs_, valign: 'middle' });
};
// a card with a coloured head, a sentence and a short list
const column = (s, x, w, y, h, head, col, sub, list, foot) => {
  D.card(s, x, y, w, h);
  s.addShape(S.roundRect, { x: x + 0.22, y: y + 0.22, w: w - 0.44, h: 0.66, rectRadius: 0.08, fill: { color: col }, line: { type: 'none' }, objectName: head });
  D.txt(s, head, { x: x + 0.22, y: y + 0.22, w: w - 0.44, h: 0.66, fontSize: 22, bold: true, color: col === X.P ? X.INK : X.W, align: 'center', valign: 'middle' });
  D.txt(s, sub, { x: x + 0.25, y: y + 1.05, w: w - 0.5, h: 0.95, fontSize: 18, bold: true });
  D.txt(s, list, { x: x + 0.25, y: y + 2.05, w: w - 0.5, h: h - 2.2 - (foot ? 1.3 : 0), fontSize: 17, paraSpaceAfter: 6 });
  if (foot) {
    D.line(s, x + 0.25, y + h - 1.4, x + w - 0.25, y + h - 1.4, { w: 1, color: 'CBD3D9' });
    D.txt(s, foot, { x: x + 0.25, y: y + h - 1.32, w: w - 0.5, h: 1.2, fontSize: 16, valign: 'middle' });
  }
};
(async () => {
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture D4, part 1', 'Small computers, small models, answers in time', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture looks through the shell of a humanoid robot. Every orange chip sits at a joint. This model has 29 joints, so we drew 29 small motor controllers. The violet chip in the chest is the main computer. The teal one stands for the electronics of the cameras. The joints are at their true places; the computers are drawn where a designer would put them.

Ask: "How many computers are in this room?" The students count laptops, then telephones. Then come the projector, the headphones, the card reader at the door, the air conditioner, the watch.

HOW D4 IS DIVIDED
Part 1, this deck: which computers a robot has (D4.1), how a neural network fits into a small one (D4.2), and what it means to be in time (D4.4).
Part 2: robot, edge or cloud, measuring a detector, running a thousand robots, updates, and unusual hardware.

TWO LAYERS
The main slides are for everybody. The dark slide "Go deeper" at the end opens eleven items for engineers and graduate students. A violet button at the bottom of a main slide leads to them. The main slides do not need them.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 1',
    null,
    `ROADMAP (1 min)
Total: about 165 minutes with everything. Opening 12, D4.1 37, D4.2 49, D4.4 41, exercise and wrap-up 26. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: the opening, D4.1 and D4.4 (about 90 minutes), then D4.2, exercise and wrap-up (about 75 minutes). D4.4 does not need D4.2, but the exercise needs both.

SHORT VERSION, about 100 minutes: in D4.1 leave out the grid, "One chip, two numbers", the two slides on tokens and the two on "Does it fit?". In D4.2 leave out whole numbers, calibration, practice, distillation and the engine. In D4.4 leave out "Will everybody be in time?", "How late is the camera at worst?" and the Mars story. In the wrap-up leave out "Was it luck?".

THE RED THREAD: "in time" does not mean "fast". It means "before the deadline", also on a bad day. Every topic comes back to it.

WHERE IT CONNECTS: three clocks and the reflex near the wheels come from C6, messages from C1, sampling and buses from A3, motor control from A4, balance and power from A5.`,
  );
  H.roadmap(s, [
    ['D4.1', 'Which computers live in a robot?', 'Microcontroller, small Linux computer, graphics chip, network chip, and which loop runs where', '37 min', X.S],
    ['D4.2', 'How does a large network fit into a small box?', 'Fewer bits, fewer weights, a small pupil, and an engine that reads the file well', '49 min', X.T],
    ['D4.4', 'What does it mean to be in time?', 'Deadlines, late answers, priorities, Linux for robots', '41 min', X.A],
  ]);
  key(
    s,
    '**Our example today** is a waiter robot on two wheels. A small network keeps it upright. How coarse may the numbers of this network be, and how late may its answers come?',
    0.6, 4.75, 12.13, 1.1, 19,
  );
  D.txt(s, 'D4.3 and D4.5 to D4.7 are in part 2.', { x: 0.6, y: 6.1, w: 12.1, h: 0.35, fontSize: 15, color: X.G });

  D.courseMap(
    'D4',
    `WHERE WE ARE (1 min)
A robot needs programs (C1), eyes (C3) and a plan (C6). Today we ask on which computer all this runs.

D0 explains how a network learns. If your class has not seen it, use the slide "Four words" in D4.1: it says what a network, a weight, training and inference are.

D3 showed large models for robots. Today we see what such a model asks from a computer. Part 2 leads to E1 (many robots together).`,
  );

  s = D.slide(
    'Text left',
    'One robot, 37 computers',
    [
      '“Which computer is in the robot?” A humanoid like the one in the picture has a list of them.',
      '**In every joint** sits a small computer that controls one motor, thousands of times per second.',
      '**In the chest** sits a larger one. It keeps the balance, plans the path and talks to the outside.',
      '**Next to it** a chip that does one thing well: neural networks.',
      'Cameras, laser, battery and radio bring their own.',
    ],
    `COUNTING COMPUTERS (2 min)
The table is an EXAMPLE, not the parts list of a product: 29 motor controllers (one for each joint of this model), one main computer, one for networks, four inside sensors (two cameras, laser scanner, inertial sensor), one in the battery, one in the radio. Together 37.

Do not explain yet why there are so many. Ask instead: "Why does the robot not use one big computer for everything? It would be cheaper to program." Write three answers of the class on the board. The next slides come back to them.`,
  );
  D.img(s, A + 'D4_part1_slide03_opening_xray.jpg', 5.7, 1.35, 3.35, 5.25, 'X-ray view of a humanoid robot with a small chip in each joint and a large one in the chest');
  D.table(
    s,
    [
      ['Example', 'How many'],
      ['Motor controllers, one in each joint', '29'],
      ['Main computer', '1'],
      ['Computer for networks', '1'],
      ['Inside cameras, laser, inertial sensor', '4'],
      ['Battery and radio', '2'],
      ['**Together**', '**37**'],
    ],
    { x: 9.25, y: 1.35, w: 3.48, colW: [2.5, 0.98], fs: 16, rowH: [0.5, 0.85, 0.6, 0.75, 0.85, 0.65, 0.65] },
  );

  s = D.slide(
    'Text left',
    'One computer for everything? Then it must never restart',
    [
      'Two waiter robots drive to a table. After 1.5 seconds a program fills the memory, and the large computer **restarts**. Linux needs about half a minute for that.',
      '**Left:** the same computer also keeps the balance. The wheels keep their last speed, and the robot falls **0.9 seconds** later.',
      '**Right:** balance and wheels have a small computer of their own. No new goal arrives, so the robot stops, stands and waits.',
    ],
    `THE ANSWER TO THE NEWCOMER'S QUESTION (2 min)
Computed with the plane model of the exercise robot: centre of mass 0.24 m above the axle, balanced 100 times per second by the network with 336 weights. In the left half the commands stop, and the wheels keep the last commanded speed. In the right half only the goal stops moving.

The clock in the animation begins one second after the start of the calculation; the restart comes at 2.5 s of the model, the left robot falls (lean of more than 57 degrees) at 3.4 s.

Ask before you start it: "The big computer restarts. What will each robot do?"

LINK TO C6: the lowest layer goes on working when the layers above are silent. Here it needs its own computer for that, because a layer that lives on the crashed computer is gone, too.

A WALKING ROBOT is harder: it cannot stand still in the middle of a step. Its small computers need a plan for this case, for example to let the joints sink down slowly.`,
  );
  await fig(s, G + 'D4_part1_opening_restart.gif', 'Animation: the robot with one computer falls when the computer restarts; the robot with several computers stands and waits', {
    key: 'One failure must not take everything down.',
  });

  s = D.slide(
    'Text left',
    'Three more reasons: wires, time and energy',
    [
      '**Wires.** In our example a motor needs 7 wires: 3 for its power, 4 for the sensor of its angle. With 29 joints that is 203 wires through shoulders and hips. A small computer in the joint needs 4.',
      '**Time.** The current of a motor is corrected 20,000 times per second. A computer that also shows web pages and writes files cannot promise that.',
      '**Energy.** A small chip can do an easy job with less than 1 watt. A large one needs several watts even when it waits.',
    ],
    `WHY NOT ONE BIG COMPUTER? (2 min)
WIRES: the seven wires are an example: three for a motor without brushes, four for a digital angle sensor (two for its supply, two for the data). With a small computer in every joint, all joints share two wires for power and two for data. The bus comes from A3.

TIME: 20,000 per second is the usual clock of a motor driver (A4). Between two corrections are 0.05 milliseconds.

ENERGY: think of a sensor that wakes up once per hour. We calculate such a case in "Sort it yourself".

Compare with the list of the class on the board. The usual answer that is still missing: a small program is easier to test completely than a large one.

YOUR BODY does the same: the hand leaves the hot plate through the spinal cord, before the brain has decided anything (C6).`,
  );
  await fig(s, A + 'D4_part1_opening_wires.png', 'Two drawings of a humanoid: left all wires run to the middle, right one cable connects a small computer in each joint', {
    key: 'Put the computer where the work is.',
  });

  s = D.slide(
    'Text left',
    'What happens while the robot says one sentence',
    [
      'A guest asks our waiter robot a question. A language model on a small computer needs about **two seconds** for a short answer.',
      'In the same two seconds the camera delivers 60 pictures, the balance is corrected 200 times, and each motor controller makes **40,000 decisions**.',
      'Each of them is a **loop**: a job that is repeated again and again. Which loop may pause for one second? Only the sentence.',
    ],
    `FOUR SPEEDS IN ONE BODY (2 min)
The animation shows two seconds in slow motion, about four times slower.

The rates are typical values, and the balance is the one of our exercise: 20,000 per second for the current in a motor (A4), 100 for the balance, 30 for the camera, half a sentence per second for a language model. We calculate the last one in D4.1.

DEMONSTRATION: one student is the language model and thinks about "What is the best city in Türkiye, and why?" Another one taps the table as fast as possible. Count the taps until the answer comes: usually 10 to 20. In the robot the ratio is 40,000 to 1.

Ask: "Which of the four may pause for a second?" Language may. Without pictures the robot must drive slowly or stop. Balance and motors must not pause at all.`,
  );
  await fig(s, G + 'D4_part1_opening_two_seconds.gif', 'Animation: four counters run for two seconds: motor current 40,000, balance 200, pictures 60, sentences 1', {
    key: 'Jobs with such different clocks do not share one computer well.',
  });

  // ════════════════════════════════════════════════ D4.1
  D.section('D4.1 Computers on a robot', 'D4.1');

  s = opener(
    'D4.1',
    'Many brains in one body',
    ['A chip that costs less than a coffee controls the motor. A chip with the power of a workstation looks at the world. What is each of them good at?'],
    'About 37 minutes',
    `TOPIC D4.1 (1 min)
The white dots are messages on the wires: commands go out to the joints, measured angles come back.

The plan: four kinds of computer, four words about networks, then three limits that decide what a computer can do for a robot: energy, calculating speed, memory. At the end we put every loop of the robot in its place.`,
  );
  await D.fit(s, G + 'D4_part1_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: X-ray view of a humanoid robot, messages run between the computer in the chest and the chips in the joints');

  const boards = (list) =>
    list.forEach((r, i) => {
      const x = 0.6 + i * 6.18;
      D.card(s, x, 1.35, 5.95, 5.25);
      D.img(s, A + r[1], x + 0.25, 1.55, 2.55, 1.357, 'Drawing of a board: ' + r[0]);
      D.txt(s, r[0], { x: x + 3.0, y: 1.55, w: 2.8, h: 0.8, fontSize: 22, bold: true, color: r[2], valign: 'middle' });
      D.txt(s, r[3], { x: x + 3.0, y: 2.33, w: 2.8, h: 0.6, fontSize: 16, color: X.G });
      D.txt(s, r[4], { x: x + 0.25, y: 3.15, w: 5.45, h: 2.3, fontSize: 18, paraSpaceAfter: 7 });
      D.line(s, x + 0.25, 5.62, x + 5.7, 5.62, { w: 1, color: 'CBD3D9' });
      D.txt(s, r[5], { x: x + 0.25, y: 5.7, w: 5.45, h: 0.75, fontSize: 18, bold: true, valign: 'middle' });
    });
  s = D.slide(
    'Title only',
    'Two computers for programs: microcontroller and Linux board',
    null,
    `THE FIRST TWO FAMILIES (2 min)
MICROCONTROLLER: processor, memory and inputs on one chip. Your program is alone, or it shares the chip with a few tasks of a tiny operating system. At home: washing machine, keyboard, electric toothbrush.

SMALL LINUX COMPUTER: the size of a credit card, some gigabytes of memory, all the software you know from a laptop. At home: router, television. Its weak point for a robot: many programs share the processor, and an ordinary system does not promise when yours is next. D4.4 is about this.

The values are typical ranges, not those of a product. The drawings show no particular product.

Ask: "Which of them is in a robot vacuum cleaner?" Usually both: one for motors and brushes, one for the map.`,
  );
  boards([
    ['Microcontroller', 'D4_part1_slide06_topic1_b1.png', X.A, 'At home: washing machine', ['- **One program**, or a few small tasks', '- Memory: kilobytes to a few megabytes', '- Ready in milliseconds', '- Often less than 1 watt'], 'In the robot: motors, simple sensors, stop button'],
    ['Small Linux computer', 'D4_part1_slide06_topic1_b2.png', HX.k, 'At home: router, television', ['- **Many programs** at the same time', '- Memory: some gigabytes', '- Ready in about half a minute', '- About 3 to 15 watts'], 'In the robot: map, path, messages, recordings'],
  ]);

  s = D.slide(
    'Title only',
    'Two computers for networks: graphics chip and network chip',
    null,
    `THE OTHER TWO FAMILIES (2 min)
GRAPHICS CHIP (GPU, graphics processing unit): made for computer games, with many simple calculating units. You can program them freely. NVIDIA calls its computers for robots Jetson: a Linux computer and a graphics chip on one small board. The range "4 to 128 GB, 7 to 130 W" is the one of this family, a statement of the maker.

NETWORK CHIP (NPU, neural processing unit): it multiplies long lists of numbers, with little energy. It comes as a card, or it is built into another chip. Weak point: it knows only certain steps, and usually only whole numbers with 8 or fewer bits. A step that it does not know runs on the slow processor beside it.

THE BORDERS MELT: there are microcontrollers with an NPU inside. We meet one, the STM32N6, in a few minutes.

Ask: "Which of the four do you carry with you?" A telephone contains all four kinds.`,
  );
  boards([
    ['Graphics chip (GPU)', 'D4_part1_slide06_topic1_b3.png', X.INK, 'At home: game console', ['- **Many simple units** calculate together', '- Memory: 4 to 128 gigabytes', '- Runs almost every network', '- About 7 to 130 watts'], 'In the robot: large networks, many cameras'],
    ['Network chip (NPU)', 'D4_part1_slide06_topic1_b4.png', X.T, 'At home: your telephone', ['- Can do **one thing**: long sums of products', '- Often only short whole numbers', '- Needs a translated network', '- A few watts or less'], 'In the robot: one network, all day long'],
  ]);
  src(s, `Memory and power of the Jetson boards: ${JETSON}, December 2026. Other values: typical ranges.`);

  s = D.slide(
    'Text left',
    'Four words: network, weight, training, inference',
    [
      'A **network** is a long calculation with numbers: numbers go in, numbers come out. Ours gets four numbers about the robot and answers with one command.',
      'A **weight** says how strongly one number counts for the next one.',
      '**Training** finds good weights from many examples. It takes hours or weeks, on large computers.',
      '**Inference** uses the finished weights for one answer. This happens on the robot, again and again.',
      'Every number is stored in **bits** (0 or 1). Eight bits are one **byte**.',
    ],
    `FOUR WORDS (3 min)
Lecture D0 explains how training works. Here we need only the words.

THE PICTURE shows the real network of the exercise: 4 inputs, twice 16 neurons, 1 output. 4 x 16 + 16 x 16 + 16 x 1 = 336 weights. Every line is one weight. Thick lines are large weights; orange is positive, violet is negative.

BITS AND BYTES: the next slides count in them. 32 bits are 4 bytes. One million weights with 4 bytes each are 4 megabytes (MB).

THE FOUR INPUTS are the lean, the speed of leaning, the place (minus on one side of the goal, plus on the other), and the speed that the wheels were told last. The output is an acceleration for the wheels, forwards or backwards.

WHAT DOES A NEURON DO? It multiplies each number that arrives by the weight of the line, adds up the products and one number of its own (the offset, or bias). In the two middle layers the result then goes through a simple bent curve that makes every negative number zero. The output has no such curve. So a network consists almost only of multiplications and additions. The 33 offsets are not drawn.

NUMBERS TO COMPARE: this network has 336 weights, the small detector YOLOX-nano 904,467, a language model on a robot some billions.

Ask: "How many multiplications does our robot make per second for its balance?" 336 weights x 100 answers = 33,600. A microcontroller does this without effort. For a detector the answer is different.`,
  );
  await fig(s, A + 'D4_part1_topic1_four_words.png', 'Drawing of the network of the exercise: four inputs, two layers with 16 neurons, one output, 336 lines', {
    key: 'A network is almost only: multiply, then add up.',
  });

  s = D.slide(
    'Text left',
    'Many simple calculators work together',
    [
      'A network multiplies one block of numbers by another: a **matrix product**. For blocks of 8 × 8 numbers that is 512 products.',
      'A normal processor (left) does few products per step, here **8**.',
      'On the right 64 simple units form a **grid**, as in many network chips. They pass the numbers on, like people who pass buckets of water.',
      'The same products need 64 steps on the left and 22 on the right.',
    ],
    `THE GRID OF CALCULATORS (2 min)
An exact count for a simple model, not a simulation of a certain chip.

EACH BLOCK: 8 x 8 results, each one a sum of 8 products: 512.

LEFT: 512 products / 8 per step = 64 steps.
RIGHT: 64 units, each one collects one number of the result. The rows of the first block flow in from the left, the columns of the second from above. The numbers need time to reach the far corner, so the wave runs along the diagonal. Finished after 3 x 8 - 2 = 22 steps.

A grid like this is called a systolic array. Many network chips are built around one; Google described such a chip for its computing centres in 2017. A graphics chip has groups of freely programmable units instead: more flexible, more energy.

DEMONSTRATION: eight students stand in a row and pass pens from hand to hand. The first pen needs eight steps. If a new pen starts in every step, one arrives in every step. Part 2 uses the two words for this: latency and throughput.`,
  );
  await fig(s, G + 'D4_part1_topic1_grid.gif', 'Animation: a processor computes a matrix product in 64 steps, a grid of 64 units in 22 steps', {
    key: 'Without gaps between the blocks the grid does up to **64 products per step**: eight times as many.',
    src: `Idea of the grid: ${cites('kung1982', 'jouppi2017')}. Own count of the steps.`,
  });
  D.deeper(s, 'D4.G1', 'How full is the grid?');

  s = D.slide(
    'Text left',
    'Fetching a number costs more than using it',
    [
      'The battery is small, and heat has to leave the robot. So **energy** limits what a robot can calculate.',
      'The chart compares five actions. Multiplying two small numbers and adding the result counts as 1.',
      'Fetching one such number from the **main memory** costs about **700 times** as much. From a small memory on the chip it costs 5.',
      'So a smaller network saves energy twice: fewer numbers to fetch, and shorter ones.',
    ],
    `ENERGY OF ONE NUMBER (3 min)
The axis is logarithmic: every step to the right is a factor of ten.

THE NUMBERS come from a talk by Mark Horowitz (2014) for chips of that time (45 nanometres), in picojoules: adding two 8-bit whole numbers 0.03, multiplying them 0.2, together 0.23. A small memory on the chip (8 kilobytes): 10 for 64 bits, so 1.25 for 8 bits. The main memory: at least 1,300 for 64 bits, so 162.5 for 8 bits and 650 for 32 bits. We divide everything by 0.23. The value for 8 bits is an eighth of the access to 64 bits. So it holds if the neighbours are used, too; a single byte costs up to eight times more.

NEWER CHIPS: engineers of Google published values for 7 nanometres in 2021. Calculating became three times cheaper, the main memory did not. So the gap has grown. D4.G1 shows both rows.

A PICTURE FOR THE CLASS: boiling an egg takes ten minutes. Driving to the supermarket for one egg takes an hour. So we buy ten eggs and keep them in the kitchen. Chips do the same: they fetch many numbers at once and keep them near (cache).

QUESTION: "A network has 5 million weights with 32 bits. All of them are read once from the main memory for every picture, 30 times per second. How many watts?" 5 million x 650 pJ = 3.25 mJ per picture, times 30 = about 0.1 W. Fine. "And 7 billion weights?" 137 W at the same rate. No robot can afford that.`,
  );
  bars(s, {
    series: [
      {
        name: 'Energy',
        labels: ['Multiply and add, 8 bits', 'Fetch 8 bits, memory on the chip', 'Multiply and add, 32 bits', 'Fetch 8 bits, main memory', 'Fetch 32 bits, main memory'],
        values: [1, 5.4, 20, 707, 2826],
      },
    ],
    x: 5.7, y: 1.35, w: 7.03, h: 5.05, dir: 'bar', cols: [HX.p], log: true, lo: 1, hi: 40000, fmt: '#,##0', lf: 17, cf: 15, gap: 45,
    title: 'Energy (one small multiply-and-add = 1), logarithmic',
    alt: 'Bar chart: multiply and add 8 bits 1, fetch from small memory 5, multiply and add 32 bits 20, fetch 8 bits from main memory 707, fetch 32 bits 2,826',
  });
  src(s, `Calculated from ${cites('horowitz2014')}, chips with 45 nm.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D4.G1', 'Energy, TOPS, roofline');

  s = D.slide(
    'Title only',
    'What a TOPS number counts, and what it does not',
    null,
    `TOPS (2 min)
TOPS = tera operations per second = a trillion (a million million) additions or multiplications in one second. One "multiply and add" usually counts as two operations.

Read the three cards, then the sentence below them.

COMPARISON: a car maker says "300 km/h". Down a mountain? Without seats? For how many seconds? A top speed says little about the time you need to work.

SPARSE: the chip skips products with zero. It counts as if at least half of the weights were zero. If your network has no zeros, use the "dense" value, about half. On the chips of NVIDIA the zeros must also lie in a fixed pattern: two of four neighbours (D4.G6).

Ask: "Your colleague says: the new chip has 30 times more TOPS, so our network runs 30 times faster. What do you answer?" Ask which numbers were counted, and measure your own network.`,
  );
  column(s, 0.6, 3.89, 1.95, 3.55, 'Which numbers?', X.T, 'Counted with 4, 8 or 16 bits?', ['Shorter numbers are easier: with 4 bits often **twice** as many operations.'], null);
  column(s, 4.72, 3.89, 1.95, 3.55, 'With zeros?', X.S, 'Counted “sparse” or “dense”?', ['**Sparse:** half of the products contain a zero. They are skipped, and counted anyway.'], null);
  column(s, 8.84, 3.89, 1.95, 3.55, 'For how long?', X.A, 'It is the highest possible speed.', ['All units are busy in every step. A real network reaches a **part** of it.'], null);
  D.txt(s, 'Makers advertise with **TOPS**: a trillion additions and multiplications per second. Ask three questions.', { x: 0.6, y: 1.25, w: 12.1, h: 0.6, fontSize: 18, valign: 'middle' });
  key(s, 'Two TOPS numbers can be compared only if all three answers are the same.', 0.6, 5.7, 12.13, 0.85, 20);
  D.deeper(s, 'D4.G1', 'Energy, TOPS, roofline');

  s = D.slide(
    'Text left',
    'One chip, two numbers: both are correct',
    [
      'The maker of the Hailo-10H says **40 TOPS** with 4-bit numbers and **20 TOPS** with 8-bit numbers. It is the same chip.',
      'NVIDIA gives **67 TOPS** for the Orin Nano when half of the weights are zero, and **33 TOPS** when they are not.',
      'So “67 against 40” compares two different things. With 8 bits and without zeros the pair is 33 against 20.',
      'Even then nothing is said about the memory, or about your network.',
    ],
    `THE SAME CHIP TWICE (2 min)
All four numbers are statements of the makers, read on 26 December 2026.

Hailo-10H: 40 TOPS (INT4), 20 TOPS (INT8), typical power 2.5 W. It is the chip on the card "AI HAT+ 2" for the Raspberry Pi 5.
Jetson Orin Nano with 8 GB: 67 sparse INT8 TOPS, 33 dense INT8 TOPS, 7 to 25 W.

INT4 and INT8 are whole numbers with 4 and 8 bits. D4.2 explains how a network can work with them.

An interesting detail for those who ask: the maker of the Raspberry Pi writes that for pictures its new card with 40 TOPS is about as fast as its older one with 26 TOPS. The 26 were counted with 8 bits.

Ask: "Which of the four numbers would you use for the detector of our waiter robot?" The dense 8-bit ones, and only to choose which boards to test.`,
  );
  bars(s, {
    series: [{ name: 'TOPS', labels: ['Hailo-10H, 4-bit numbers', 'Hailo-10H, 8-bit numbers', 'Orin Nano, 8-bit, half zeros', 'Orin Nano, 8-bit, no zeros'], values: [40, 20, 67, 33] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.2, dir: 'bar', cols: [HX.t], hi: 80, fmt: '0', lf: 19, cf: 16, gap: 45,
    title: 'Highest speed in TOPS, says the maker',
    alt: 'Bar chart: Hailo-10H 40 and 20 TOPS, Orin Nano 67 and 33 TOPS',
  });
  key(s, 'Counted in the same way are only **20 and 33**.', 5.7, 5.7, 7.03, 0.75);
  src(s, `${cites('hailo10h', 'nvidia_orin')}, 26 December 2026.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The highest speed and the real speed',
    [
      'The STM32N6 is a microcontroller with a network chip inside. Data sheet: 600 billion operations per second.',
      'A small detector needs about **1 billion** for one picture. That would be **1.7 milliseconds**.',
      'The maker also measured a detector of this size: **21 milliseconds**, twelve times longer.',
          ],
    `PEAK AND REALITY (2 min)
YOLOX-nano: we counted 522,553,408 multiplications for a picture of 416 x 416 pixels, with the additions 1.05 billion operations. 1.05 / 600 = 1.7 ms.

THE MEASUREMENT is by ST: model st_yoloxn (d033_w025), 416 x 416 pixels, 8 bits, on the board STM32N6570-DK, 21.3 ms. It is a similar network with about the same number of weights, not the identical one. So read "about a twelfth of the peak", not more.

WHERE DOES THE REST GO? Units that wait for numbers from the memory, steps that do not fill the grid, steps that run on the normal processor. D4.G1 calculates two of these effects.

THE DATA SHEET counts 288 multiply-and-add in each clock step, at 1 GHz: 288 x 2 x 1 billion = 576 billion. The maker rounds to 600.

A PEAK VALUE IS STILL USEFUL: if the network does not fit at the peak, it will never fit.`,
  );
  [
    ['1.7 ms', 'calculated from the highest speed', X.G],
    ['21.3 ms', 'measured by the maker on its own board', X.A],
    ['47', 'pictures per second. Our waiter robot needs 10 to 30.', HX.k],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.72;
    D.card(s, 5.7, y, 7.03, 1.57);
    D.txt(s, r[0], { x: 5.95, y, w: 2.45, h: 1.57, fontSize: 38, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: 8.45, y, w: 4.05, h: 1.57, fontSize: 18, valign: 'middle' });
  });
  src(s, `${cites('stm32n6_ds', 'st_yoloxn')}; own count for YOLOX-nano. The two networks are similar, not identical.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G1', 'Why only a part is reached');

  s = D.slide(
    'Title only',
    'Computers for robots in December 2026',
    null,
    `A TABLE THAT WILL GET OLD (2 min)
All values are statements of the makers, read on 26 December 2026. Names and numbers change; the three questions from the last slides stay.

HOW TO READ IT: first the memory (does my network fit?), then the power (can my battery feed it?), then the speed, with its number format.

JETSON THOR counts with 4-bit decimal numbers (FP4), the Orin family with 8-bit whole numbers. You may not divide one by the other.

THE CARD FOR THE RASPBERRY PI contains the Hailo-10H chip. The power is that of the chip alone, a typical value; the Raspberry Pi 5 comes on top. Price of the card on the page of the maker in December 2026: 200 dollars; in January 2026 it was 130. Memory became expensive in 2026. This is one more reason for small networks. Look up prices on the day when you buy.

STM32N6: 600 GOPS = 0.6 TOPS. The maker does not write with which numbers it counted. It gives 3 TOPS per watt, so the network part needs about 0.6 / 3 = 0.2 watts at full speed; the rest of the chip comes on top.

Our own measurements in this lecture were made on a server and on a laptop, not on these boards.`,
  );
  D.table(
    s,
    [
      ['Computer', 'Speed at most, and how it is counted', 'Memory', 'Power'],
      ['**Jetson Thor T5000**', '2,070 (4-bit decimals, half zeros)', '128 GB, 273 GB/s', '40 to 130 W'],
      ['**Jetson AGX Orin**', '275 (8 bits, half zeros)', '64 GB, 205 GB/s', '15 to 60 W'],
      ['**Jetson Orin Nano**', '67 (8 bits, half zeros), 33 (no zeros)', '8 GB, 102 GB/s', '7 to 25 W'],
      ['**AI HAT+ 2**, card for the Raspberry Pi 5', '40 (4 bits), 20 (8 bits)', '8 GB', '2.5 W, chip only'],
      ['**STM32N6**, microcontroller', '0.6 (not stated how)', '4.2 MB', '0.2 W (our estimate)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.5, 2.2, 1.93], fs: 17, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'From top to bottom the memory falls **30,000 times**. The speeds are counted in different ways, so do not divide them. For a small job the last line is enough.', 0.6, 5.45, 12.13, 0.95);
  src(s, `Speed in TOPS, statements of the makers, 26 December 2026: ${JETSON}; ${cites('rpi2026hat', 'hailo10h', 'st2024')}.`);

  s = D.slide(
    'Text left',
    'How fast can a robot talk? Look at the memory',
    [
      'A language model writes one **token** after the other. A token is a piece of a word.',
      'For **every** token it reads **all** its weights once from the memory.',
      'So there is a limit: how often per second can the memory deliver the whole model?',
      'Example: 7 billion weights with 4 bits are **3.5 GB**. The memory of an Orin Nano delivers 102 GB per second.',
    ],
    `THE RULE OF THUMB FOR LANGUAGE MODELS (2 min)
READ THE FORMULA: speed at most = memory speed divided by the size of the model. 102 / 3.5 = 29 tokens per second.

SIZE: 7 billion weights x half a byte = 3.5 billion bytes = 3.5 GB.

WHERE DO THE TWO SECONDS FROM THE OPENING COME FROM? A short answer has about 40 tokens. At 20 tokens per second, a realistic part of the limit, this takes two seconds.

A token is on average about three quarters of an English word. In Turkish a word has more tokens, because the endings are separate pieces.

EXCEPTIONS for those who ask: if several questions are answered together, the weights are read once for all of them. Models with "experts" read only a part of their weights for each token.

A DETECTOR IS DIFFERENT: YOLOX-nano uses each weight of its filters about 583 times for one picture. If the chip can keep the intermediate results in its own memory, the calculators are the limit there.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.7);
  D.eq(s, 'D4_part1_eq_tok', 5.9, 1.45, { fs: 24, w: 6.63, h: 1.3 });
  D.eq(s, 'D4_part1_eq_tokn', 5.9, 2.75, { fs: 22, w: 6.63, h: 1.2 });
  key(s, '**Tokens per second:** how many pieces of words the model writes.\n**Memory speed:** gigabytes that arrive per second.\n**Size of the model:** weights × bytes for each weight.', 5.7, 4.25, 7.03, 1.5, 17);
  key(s, 'More TOPS do not help here. A smaller model does.', 5.7, 5.9, 7.03, 0.75);

  s = D.slide(
    'Text left',
    'The same model on three computers',
    [
      'The bars show the limit for a model with 7 billion weights and 4 bits.',
      'The Thor has far more TOPS than the Orin Nano, but its memory is only **2.7 times** faster. So it talks 2.7 times faster, not 30 times.',
      'A model with 3 billion weights reaches 68 on the Orin Nano.',
      'Our waiter robot needs only 3 to 4 tokens per second to speak as fast as a person. It needs more to **begin** early.',
    ],
    `THREE COMPUTERS (2 min)
102 / 3.5 = 29, 204.8 / 3.5 = 59, 273 / 3.5 = 78 tokens per second at most. In practice a program reaches a part of this.

TASK for the class: "The same model with 16 bits for each weight?" 14 GB. It does not fit into the 8 GB of the Orin Nano at all. On the AGX Orin 204.8 / 14 = 15 tokens per second at most.

SPEAKING SPEED: a person says about 150 words per minute, 2.5 per second. With about 1.3 tokens per word that is 3 to 4 tokens per second. But a robot that starts to speak only when the whole answer is ready lets the guest wait. So it should speak while it writes.

THE POINT for the lecture: look for the narrow place first. Here it is the memory.`,
  );
  bars(s, {
    series: [{ name: 'Limit', labels: ['Orin Nano, 102 GB/s', 'AGX Orin, 205 GB/s', 'Thor T5000, 273 GB/s'], values: [29.1, 58.5, 78] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.1, dir: 'bar', cols: [HX.t], hi: 95, fmt: '0', lf: 20, cf: 17, gap: 50,
    title: 'Tokens per second at most, 7 billion weights with 4 bits',
    alt: 'Bar chart: Orin Nano 29, AGX Orin 59, Thor 78 tokens per second',
  });
  key(s, 'First find the narrow place. Then make it wider.', 5.7, 5.6, 7.03, 0.85);
  src(s, `Calculated. Memory speed: ${JETSON}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'What a detector keeps in memory',
    null,
    `A CALCULATION WITH A REAL NETWORK (2 min)
Purpose: students should be able to do this sum before they buy anything.

THE NETWORK is YOLOX-nano, an open detector for 80 kinds of objects (Apache 2.0 licence). C3 explains what a detector does: it draws a box around every object. We counted from the file: 904,467 weights, 523 million multiplications for a picture of 416 x 416 pixels.

INTERMEDIATE RESULTS: a layer writes its results into the working memory, and they stay there until the last layer that needs them is finished. We went through the network step by step. At the worst moment 2,076,672 values are alive at the same time. With one byte each: 2.08 MB.

Ask before you uncover the second card: "Which needs more room, the weights or the intermediate results?" Most students say the weights, because everybody talks about "a model with one million parameters".

AN ESTIMATE, NOT A PROMISE. We counted the steps of the file as they are, with one byte for each number. The real need can be larger: about 8,000 of the 904,467 numbers are offsets and similar values with 32 bits, and the engine needs working space. It can be smaller, too: an engine that joins each activation with the step before it needs 1.38 MB for the intermediate results, 2.29 MB together. The memory report of the engine decides.

HALF THE WIDTH, HALF THE HEIGHT is a calculation. This network takes only sizes that are multiples of 32: 224 or 192, not 208. And the file must be made again for the new size.

YOUR OWN PROGRAM, the picture from the camera and the messages need memory, too.`,
  );
  [
    ['0.90 MB', 'Weights', '904,467 numbers, one byte (8 bits) each. They never change.', X.T],
    ['2.08 MB', 'Intermediate results', 'what one layer hands to the next, at the worst moment', X.A],
    ['2.98 MB', 'Together', 'estimated for the network alone. Your program, the picture and the engine need room, too', X.INK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 3.1);
    D.txt(s, r[0], { x: x + 0.25, y: 1.55, w: 3.4, h: 0.9, fontSize: 40, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.5, w: 3.4, h: 0.45, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 0.25, y: 3.0, w: 3.4, h: 1.2, fontSize: 17, color: X.G });
    if (i < 2) D.txt(s, i ? '=' : '+', { x: x + 3.85, y: 2.4, w: 0.32, h: 0.7, fontSize: 28, bold: true, color: X.G, align: 'center' });
  });
  key(
    s,
    'The intermediate results need **more** room than the weights. They depend on the size of the picture: with half the width and half the height, only about a quarter is left. The weights stay the same.',
    0.6, 4.7, 12.13, 1.2, 19,
  );
  D.txt(s, 'The network: **YOLOX-nano**, a small detector that finds 80 kinds of objects in a picture of 416 × 416 pixels.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, `Own count from the file of ${YOLOX}, ${cites('ge2021')}, Apache 2.0 licence.`);

  s = D.slide(
    'Title only',
    'Does the detector fit into the chip?',
    null,
    `DOES IT FIT? (2 min)
2.98 MB / 0.264 MB = 11. Even with joined steps (2.29 MB) it would be almost nine times too large. The RP2040 is the chip of the Raspberry Pi Pico: 264 kilobytes of working memory, two small processor cores, up to 133 MHz.

THE STM32N6 has 4.2 MB. About 1.2 MB would be left for the picture, the engine and your own program. That is a sum on paper. Before you buy, let the tool of the maker translate the network and read its memory report. In practice the weights may also lie in a slower memory outside, and only the intermediate results must be inside.

THE ORIN NANO has 8 GB, 2,700 times more than needed. But Linux, the map and the other networks want their part, and the processor and the graphics chip share this memory.

THREE WAYS OUT if it does not fit: a smaller picture, a smaller network, shorter numbers. D4.2 is about the second and the third.

Ask: "What happens if we use the RP2040 and a picture of 128 x 128 pixels?" The network must be exported again for this size. Then the intermediate results shrink to 0.20 MB, but the weights still need 0.90 MB.`,
  );
  D.table(
    s,
    [
      ['Chip', 'Working memory', 'YOLOX-nano needs about 3 MB'],
      ['**RP2040**, a classic microcontroller', '0.26 MB', 'No. It is about eleven times too large'],
      ['**STM32N6**, a microcontroller with a network chip', '4.2 MB', 'Probably. About 1.2 MB would be left'],
      ['**Jetson Orin Nano**, with a graphics chip', '8,000 MB', 'Yes, together with everything else'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.4, 2.5, 4.23], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75] },
  );
  D.txt(s, 'If it does not fit', { x: 0.6, y: 4.45, w: 6, h: 0.4, fontSize: 20, bold: true });
  [
    ['Smaller picture', 'fewer intermediate results, but small objects disappear', X.S],
    ['Smaller network', 'fewer weights: train again', X.T],
    ['Shorter numbers', 'fewer bits for each weight and each result', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 4.95, 3.89, 1.5);
    D.txt(s, r[0], { x: x + 0.25, y: 5.08, w: 3.4, h: 0.4, fontSize: 19, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.25, y: 5.5, w: 3.4, h: 0.85, fontSize: 17 });
  });
  src(s, `Memory: ${cites('rp2040_docs', 'stm32n6_ds', 'nvidia_orin')}.`);

  s = D.slide(
    'Text top',
    'Which loop runs where',
    ['A **loop** is repeated again and again: measure, calculate, act. How often, and what if it is late once?'],
    `THE MAP OF THE LOOPS (3 min)
Read the table from below. It is the body of the title picture.

RULE 1: a loop runs on the simplest computer that can do it. The simplest one is often the most punctual one.

RULE 2: slow loops send goals, fast loops keep them. The planner says "to that table". The balance loop says "this speed". The motor controller says "this current". When the planner is silent, the balance loop keeps the last goal and stands still. We saw it in the opening. It is the picture of the three layers from C6.

ASK the class to fill in the column "If it is late once" before you show it.

THE ORANGE LINE: above it we look for a computer that can do much (D4.2 makes the job smaller). Below it we look for one that is punctual (D4.4).

EXCEPTION: small drones run everything except the camera on one microcontroller, because every gram counts. In A2 the loops of the flight controller PX4 ran with 50 to 1,000 per second.

The rates are typical values. The balance of our waiter robot runs with 100, a walking robot needs several hundred.`,
  );
  D.table(
    s,
    [
      ['Loop', 'How often', 'If it is late once', 'Computer'],
      ['**Understand** a sentence', 'about 1 per second', 'The guest waits a moment', 'Graphics chip or cloud'],
      ['**See:** find people, tables, free floor', '10 to 60 per second', 'One old picture', 'Graphics or network chip'],
      ['**Plan the path**', '1 to 20 per second', 'It follows the old path', 'Linux computer'],
      ['**Balance**', '100 to 1,000 per second', 'It leans, then it may fall', 'Microcontroller, or Linux with priorities'],
      ['**Motor current**', 'about 20,000 per second', 'The force jumps', 'Microcontroller in the joint'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [3.65, 2.65, 2.9, 2.93], fs: 17, rowH: [0.46, 0.62, 0.62, 0.62, 0.72, 0.62] },
  );
  D.line(s, 0.6, 4.52, 12.73, 4.52, { w: 3, color: X.A, dash: 'dash' });
  key(s, 'Above the orange line we need **power**. Below it we need **punctuality**.', 0.6, 6.0, 12.13, 0.65, 19);

  const jobs = [
    ['1', 'Stop the wheels when the bumper is pressed', X.A],
    ['2', 'Find ripe tomatoes in 5 pictures per second', X.S],
    ['3', 'Keep the wheels at exactly 0.4 m/s', X.A],
    ['4', 'Draw a map of the greenhouse', HX.k],
    ['5', 'Answer: “How many tomatoes will be ripe on Friday?”', X.T],
    ['6', 'Measure the soil once per hour, for two years, with one battery', X.P],
  ];
  s = D.slide(
    'Text top',
    'Sort it yourself: six jobs, five computers',
    ['A robot drives through a greenhouse and looks for ripe tomatoes. Choose a computer for each job, and say why in one sentence.'],
    `CLASS ACTIVITY (3 min)
Pairs, two minutes, then compare with the neighbours. There is not always one right answer; the reason counts. The next slide has our suggestion.

Tell the class the two questions again: how often, and what happens if it is late once? For job 6 there is a third one: how much energy does the computer need while it waits?`,
  );
  jobs.forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 2.2 + Math.floor(i / 2) * 1.08;
    D.card(s, x, y, 5.95, 0.94);
    D.dot(s, x + 0.2, y + 0.2, 0.54, X.DK, r[0], { fs: 17 });
    D.txt(s, r[1], { x: x + 0.95, y, w: 4.85, h: 0.94, fontSize: 18, valign: 'middle' });
  });
  [
    ['Microcontroller', X.A],
    ['Linux computer', HX.k],
    ['Graphics chip', X.INK],
    ['Network chip', X.T],
    ['Cloud', X.G],
  ].forEach((r, i) => box(s, r[0], '', 0.6 + i * 2.47, 5.65, 2.25, 0.8, r[1], { fs: 17 }));

  s = D.slide(
    'Title only',
    'Our suggestion for the greenhouse',
    null,
    `ANSWERS (2 min)
1. It must work when everything else has crashed. A direct wire to the motor driver is even simpler. A stop button that protects people needs a certified safety function (E3); a program on a microcontroller alone is not enough for that.
2. One fixed network, all day long: this is the best case for a network chip. A graphics chip also works and needs more power.
3. The wheel speed needs a correction every few milliseconds.
4. Large memory, many programs, no strict time limit.
5. The guest of the greenhouse can wait some seconds, and the connection may fail. The robot can ask again later.
6. A Linux computer needs watts even when it does nothing. Two years are 17,520 hours; at 3 watts that would be 53 kilowatt-hours. A car battery holds about 0.6. A microcontroller sleeps between two measurements.

FOLLOW-UP: "You may buy only two computers. Which?" A Linux board with a network chip, and a microcontroller. The microcontroller is the last one that you can leave out.`,
  );
  rows(
    s,
    [
      ['1  Bumper', '**Microcontroller.** It must work when the large computer has crashed.', X.A],
      ['2  Tomatoes', '**Network chip.** One fixed network, all day long.', X.T],
      ['3  Wheel speed', '**Microcontroller.** Several hundred corrections per second, each one in time.', X.A],
      ['4  Map', '**Linux computer.** Much memory, and a second more or less does no harm.', HX.k],
      ['5  Question', '**Cloud**, or a computer in the office. The answer may take some seconds.', X.G],
      ['6  Soil', '**Microcontroller** that sleeps. A Linux board with 3 watts would need 53 kWh in two years: about 90 car batteries.', X.A],
    ],
    0.6, 1.35, 12.13, 0.76, 0.12, 2.6, { f1: 19, f2: 18 },
  );

  // ════════════════════════════════════════════════ D4.2
  D.section('D4.2 Making a network fit', 'D4.2');

  s = opener(
    'D4.2',
    'Making a network fit',
    ['A network is trained on a computer that fills a cupboard. Then it has to live in a robot. How do we make it smaller, and what do we lose?'],
    'About 49 minutes',
    `TOPIC D4.2 (1 min)
The animation shows two ways. First the thin connections disappear: pruning. Then the remaining colours become only two: fewer bits. Then the network fits into the chip.

Ask: "The photos on your telephone are JPEG files, often ten times smaller than the original. Do you see the difference?" Hardly. A network can be compressed in a similar way and for a similar reason: it carries more precision than the job needs.

The plan: fewer bits (most of the time), fewer weights, a small pupil, and the way from the training computer to the robot.`,
  );
  await D.fit(s, G + 'D4_part1_slide14_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a network loses its thin connections, its weights become coarse, and it shrinks into a chip');

  s = D.slide(
    'Text left',
    'A model is a very long list of numbers',
    [
      'The finished network is a file full of weights, a **model**. Its size: **number of weights × bytes for each weight**.',
      'A **bit** is a 0 or a 1. Eight bits are one **byte**.',
      'In training each weight is a decimal number (floating point) with 32 or 16 bits. The finished network often needs fewer.',
    ],
    `SIZE OF A MODEL (2 min)
The right column: with 32 or 16 bits the language model does not fit into an Orin Nano at all. With 8 bits it leaves 1 GB for the rest of the robot, with 4 bits 4.5 GB.

Calculate one line together: 9 million weights x 4 bytes = 36 MB. With one byte: 9 MB.

The real files: YOLOX-s has 8,956,707 weights. The file with 32 bits has 35.9 MB, our version with 8 bits 9.3 MB. The rest is the description of the network and the scale factors.

THE LAST ROW is the extreme case: one bit for each weight. Such networks exist; they are in part 2.

A FREQUENT CONFUSION: "8 bits" does not mean that the network can calculate only up to 255. The sums are collected with 32 bits. Only the weights and the values between the layers are coarse.

NUMBER FORMATS: decimal numbers with 32 or 16 bits are called FP32 and FP16. Whole numbers with 8 or 4 bits are called INT8 and INT4. Graphics chips like FP16, network chips like INT8.`,
  );
  D.table(
    s,
    [
      ['Bits for each weight', 'Small detector, 0.9 million', 'Detector, 9 million', 'Language model, 7 billion'],
      ['**32**', '3.6 MB', '36 MB', '28 GB'],
      ['**16**', '1.8 MB', '18 MB', '14 GB'],
      ['**8**', '0.9 MB', '9 MB', '7 GB'],
      ['**4**', '0.45 MB', '4.5 MB', '**3.5 GB**'],
      ['**1**', '0.11 MB', '1.1 MB', '0.9 GB'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.5, 1.85, 1.75, 1.93], fs: 18, rowH: [0.85, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'An Orin Nano has 8 GB for everything. With 4 bits the language model leaves more than half of it free.', 5.7, 5.4, 7.03, 1.15);
  D.deeper(s, 'D4.G5', 'Language models, 4 bits');

  s = D.slide(
    'Text left',
    'Quantisation: a ruler with few marks',
    [
      '**Quantisation** means: a weight may take only values that are marks on a ruler.',
      'With 8 bits the ruler has 255 marks, with 4 bits 15, with 2 bits three.',
      'We store the **number of the mark**, a small whole number. Once for the whole layer we store the distance between two marks: the **scale**.',
      'The animation shows 9,216 real weights of a detector. Look how the smooth hill becomes a few needles.',
    ],
    `QUANTISATION (2 min)
You know the idea from A3: a converter from voltage to number also takes the nearest step.

WHAT YOU SEE: how often each value occurs among the weights of one layer of YOLOX-tiny (96 x 96 connections). Most weights are near zero, a few are large. The height of the picture is adapted in every step, so look at the shape, not at the height.

"TYPICAL ERROR" in the corner: the size of the rounding errors compared with the size of the weights (root of the mean square of both).

WHY 255 MARKS AND NOT 256? We use -127 to +127, so that the ruler is symmetric and zero is exactly a mark. Zero must be exact, because it occurs often.`,
  );
  await fig(s, G + 'D4_part1_topic2_ruler.gif', 'Animation: histogram of the weights of a layer; with fewer bits the weights jump to fewer and fewer marks', {
    key: 'Few marks, short numbers, small file.',
    src: `Weights: YOLOX-tiny (Megvii).`,
  });
  D.deeper(s, 'D4.G2', 'Mathematics of the ruler');

  s = D.slide(
    'Text left',
    'One bit less: about twice the error',
    [
      'With one bit less the ruler has half as many marks. The distance between them doubles, and so does the typical error.',
      'With 8 bits a weight is wrong by about 1%, with 4 bits by 20%.',
      'Why can a network live with 20%? Some errors go up, some go down. In a sum of 1,000 products they largely **cancel**.',
      'In our test only about **1/20** of the possible error was left.',
    ],
    `HOW LARGE IS THE ERROR? (2 min)
The same layer of YOLOX-tiny as on the last slide. Values: 8 bits 1.1%, 7 bits 2.3, 6 bits 4.6, 5 bits 9.6, 4 bits 20.4, 3 bits 48.1, 2 bits 96. With 2 bits almost every weight becomes zero.

THE CANCELLING: we took 1,000 weights of this layer with 4 bits and multiplied them by random inputs between 0 and 1. If all errors had pointed in the same direction, the sum would have been wrong by 39.7. In fact it was wrong by 1.86, about 1/21 (typical values of 4,000 repetitions). In theory, errors that have nothing to do with each other grow only with the root of N. For errors of equal size that gives 1,000 / root(1,000) = 32. Ours have different sizes, and their mean is not exactly zero.

Ask: "When does this not work?" When all errors point in the same direction, for example if we always round down. Then the network fails at once.

COMPARISON: ten people guess the length of a table. Single guesses are wrong by 20 centimetres, the average by much less.`,
  );
  bars(s, {
    series: [{ name: 'Error', labels: ['8 bits', '7', '6', '5', '4', '3 bits'], values: [1.1, 2.3, 4.6, 9.6, 20.4, 48.1] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.25, cols: [HX.a], hi: 54, fmt: '0"%"', lf: 18, cf: 17, gap: 40,
    title: 'Typical error of a weight in one layer of a detector',
    alt: 'Column chart: 8 bits 1 percent, 7 bits 2, 6 bits 5, 5 bits 10, 4 bits 20, 3 bits 48 percent',
  });
  key(s, 'From 8 bits to 3 bits: five times doubled.', 5.7, 5.75, 7.03, 0.7);
  src(s, `Own calculation, weights: YOLOX-tiny (Megvii).`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G2', 'Error of the rounding');

  s = D.slide(
    'Text left',
    'Five weights by hand, with 8 bits',
    [
      'The largest of our five weights, without its sign, is **1.27**. It gets the last mark, number 127.',
      '**Step 1:** divide it by 127. This is the scale, 0.01.',
      '**Step 2:** divide every weight by the scale and round. This is the number of the mark.',
      '**Back:** multiply the number of the mark by the scale.',
      'With 8 bits these five weights lose nothing.',
    ],
    `DO IT ON THE BOARD (3 min)
READ THE FORMULAS: s is the scale, w is a weight, q is the number of its mark.

0.62 / 0.01 = 62. -1.27 / 0.01 = -127. 0.05 / 0.01 = 5. And back: 62 x 0.01 = 0.62.

The five weights have only two decimals, so nothing is lost here. A weight of 0.623 would come back as 0.62.

THIS IS THE FUNCTION quantise in the exercise. Four lines of Python: largest value, scale, round, back.

QUESTION: "One single weight is 12.7 instead of 1.27. What happens to the others?" The scale becomes 0.1, ten times larger. 0.62 becomes 0.6, 0.05 becomes 0 (or 0.1), 0.31 becomes 0.3, -0.88 becomes -0.9. One large weight spoils the ruler for all others. We need this in a few minutes.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.95);
  D.eq(s, 'D4_part1_eq_s', 5.9, 1.4, { fs: 19, w: 6.63, h: 0.95 });
  D.eq(s, 'D4_part1_eq_q', 5.9, 2.35, { fs: 19, w: 6.63, h: 0.9 });
  D.table(
    s,
    [
      ['Weight', 'Number of the mark', 'Back'],
      ['0.62', '62', '0.62'],
      ['−1.27', '−127', '−1.27'],
      ['0.05', '5', '0.05'],
      ['0.31', '31', '0.31'],
      ['−0.88', '−88', '−0.88'],
    ],
    { x: 5.7, y: 3.45, w: 7.03, colW: [2.2, 2.8, 2.03], fs: 18, rowH: [0.48, 0.47, 0.47, 0.47, 0.47, 0.47] },
  );
  D.txt(s, '**s** scale   **w** weight   **q** number of the mark', { x: 5.7, y: 6.42, w: 7.03, h: 0.35, fontSize: 16, color: X.G });

  s = D.slide(
    'Text left',
    'Your turn: the same weights with 3 bits',
    [
      'With 3 bits there are only seven marks: −3, −2, −1, 0, 1, 2, 3.',
      'The largest weight, 1.27, gets the mark 3. So the scale is 1.27 / 3 = **0.423**.',
      'Fill in the table: divide by 0.423, round, multiply again.',
      'Which weight changes most? Do two weights become equal?',
    ],
    `EXERCISE ON PAPER (2 min)
Pairs, two minutes. A telephone is a good calculator.

Tip for the class: 0.62 / 0.423 = 1.46. Which mark is nearest?

The solution is on the next slide.`,
  );
  const three = (full) =>
    D.table(
      s,
      [
        ['Weight', 'Divided by 0.423', 'Nearest mark', 'Back'],
        ['0.62', '1.46', full ? '1' : '?', full ? '0.42' : '?'],
        ['−1.27', full ? '−3.00' : '?', full ? '−3' : '?', full ? '−1.27' : '?'],
        ['0.05', full ? '0.12' : '?', full ? '**0**' : '?', full ? '**0.00**' : '?'],
        ['0.31', full ? '0.73' : '?', full ? '1' : '?', full ? '0.42' : '?'],
        ['−0.88', full ? '−2.08' : '?', full ? '−2' : '?', full ? '−0.85' : '?'],
      ],
      { x: 5.7, y: 1.35, w: 7.03, colW: [1.5, 2.2, 1.83, 1.5], fs: 19, rowH: [0.55, 0.62, 0.62, 0.62, 0.62, 0.62] },
    );
  three(false);
  key(s, 'Why 3? With 3 bits there are 2 × 2 × 2 = 8 patterns. We use 7 of them, so that the ruler is the same on both sides of zero.', 5.7, 5.25, 7.03, 1.2);

  s = D.slide(
    'Text left',
    'With 3 bits, small weights disappear',
    [
      'The small weight 0.05 has become **zero**. This connection no longer exists.',
      '0.62 and 0.31 have become **the same number**. The network can no longer tell them apart.',
      'The largest weight is exact, because the ruler was made for it.',
      'A layer with many small weights and one large one suffers most. A few slides later a detector goes blind for this reason.',
    ],
    `SOLUTION (1 min)
0.62 / 0.4233 = 1.46, mark 1, back 0.42.
-1.27 / 0.4233 = -3, back -1.27.
0.05 / 0.4233 = 0.12, mark 0, gone.
0.31 / 0.4233 = 0.73, mark 1, back 0.42.
-0.88 / 0.4233 = -2.08, mark -2, back -0.85.

In the exercise the network of the robot goes the same way: with 5 bits it stands as before, with 3 bits it falls.`,
  );
  three(true);
  key(s, 'Rounding hurts the small numbers most.', 5.7, 5.25, 7.03, 0.95, 20);

  s = D.slide(
    'Text top',
    'Multiply whole numbers, scale once at the end',
    ['If every number is “scale times whole number”, the scales can wait until the end. The long sum needs only **whole numbers**. Our five weights meet the inputs 1.0, 0.5, −0.2, 0.8 and 0.1. With the scale 1/127 the inputs get the marks 127, 64, −25, 102 and 13.'],
    `WHY SHORT NUMBERS CAN SAVE TIME (2 min)
READ THE FORMULA: w are the weights, x the inputs, s with a small w or x are their scales, q the numbers of the marks. The sign sum means: add up over all inputs.

THE EXAMPLE uses the five weights from before and five inputs 1.0, 0.5, -0.2, 0.8, 0.1. The inputs have their own ruler with the scale 1/127 = 0.00787. Their marks are 127, 64, -25, 102, 13.

The sum of the whole numbers: 7,874 - 8,128 - 125 + 3,162 - 1,144 = 1,639.
Times both scales: 1,639 x 0.01 x 0.00787 = 0.129. Exact would be 0.135. The error comes from rounding the inputs.

Two multiplications with decimal numbers at the end, instead of five in the sum. In a real layer: two instead of several hundred.

ASK: "How large can the sum become?" One product is at most 127 x 127 = 16,129. A thousand of them: 16 million. That does not fit into 16 bits, but easily into 32. So the sum is collected with 32 bits.`,
  );
  D.card(s, 0.6, 2.4, 12.13, 1.5);
  D.eq(s, 'D4_part1_eq_dot', 0.8, 2.4, { fs: 28, w: 11.7, h: 1.5 });
  D.card(s, 0.6, 4.05, 12.13, 1.05);
  D.eq(s, 'D4_part1_eq_dotn', 0.8, 4.05, { fs: 20, w: 11.7, h: 1.05 });
  D.txt(s, '**w** weight, **x** input, **s** their scales, **q** numbers of the marks (whole numbers)', { x: 0.6, y: 5.2, w: 12.1, h: 0.4, fontSize: 17, color: X.G });
  key(s, 'With whole numbers we get **0.129**. Exact would be 0.135. The error comes from rounding the inputs.', 0.6, 5.7, 12.13, 0.85, 19);
  D.deeper(s, 'D4.G2', 'Only whole numbers');

  s = D.slide(
    'Text left',
    'Are whole numbers faster? On our two processors, yes',
    [
      'We let one processor core calculate long sums of products, and we measured how many it finishes per second.',
      'With 8-bit whole numbers the server is **3.7 times** faster than with 32-bit decimals, the laptop **4 times**.',
      'The reason: a step of the processor takes a fixed number of bits. Short numbers: more of them in one step.',
      'This is the sum alone. A whole network behaves differently. Wait a few slides.',
    ],
    `THE SUM ALONE (2 min)
OUR MEASUREMENT: one long sum of products, one processor core, instructions that take many numbers at once.
Server (Intel Xeon, 2.3 GHz): 46.6 billion products per second with 32-bit decimals, 171.7 with 8-bit whole numbers. One run.
Laptop (Apple M5 Pro): three runs, median 20 and 83; the runs differ by 8%. The laptop was also used for other work at that time.

WHY NOT EXACTLY FOUR TIMES? Loading numbers and collecting the sum cost time, too.

NOT EVERY PROCESSOR HAS SUCH INSTRUCTIONS for 8-bit numbers. On an old one 8 bits can even be slower. The documentation of ONNX Runtime says so. We come back to this with the whole detector.

ALSO MEASURED on the laptop: 16-bit decimals, 43 billion per second. A good middle way if 8 bits lose too much.`,
  );
  bars(s, {
    series: [
      { name: '32-bit decimals', labels: ['Server', 'Laptop'], values: [47, 20] },
      { name: '8-bit whole numbers', labels: ['Server', 'Laptop'], values: [172, 83] },
    ],
    x: 5.7, y: 1.35, w: 7.03, h: 4.4, cols: [HX.g, HX.t], hi: 195, fmt: '0', lf: 19, cf: 18, gap: 60,
    title: 'Billion products per second, one processor core',
    alt: 'Column chart: server 47 and 172, laptop 20 and 83 billion products per second',
  });
  key(s, 'Short numbers give the processor more numbers per step.', 5.7, 5.85, 7.03, 0.65);
  src(s, 'Own measurement: Intel Xeon 2.3 GHz (one run) and Apple M5 Pro (median of three runs).', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Calibration: how long is the ruler for the values?',
    [
      'The weights are known in advance. The values that **flow** through the network depend on the picture.',
      'So we send typical pictures through it and note which values arrive: **calibration**.',
      'In one layer of a detector half of the values are below 1.2, but the largest is 60.7. A ruler up to 60.7 is very coarse for most of them.',
      'Use pictures from the **real place of work**.',
    ],
    `CALIBRATION (2 min)
REAL DATA: the values after the first layer of YOLOX-tiny for five pictures, 5.2 million numbers. The median is 1.13, the largest 60.7.

THE CARDS on the right show the two mistakes: too long and too short.

WHICH PICTURES? If you calibrate with bright office pictures and the robot works in a dark hall, the ruler is wrong. A few hundred pictures are usual. They need no labels, because we only look at the size of the values.

Ask: "Which pictures would you take for the greenhouse robot?" Morning, noon and evening, wet leaves, sun from the front, an empty row.`,
  );
  [
    ['Ruler too long', 'The marks are far apart. All values are rounded coarsely.', X.S, 1.35, [0, 0.33, 0.66, 1]],
    ['Ruler too short', 'Large values are **cut off**: they all become the last mark.', X.A, 3.75, [0, 0.12, 0.24, 0.36]],
  ].forEach((r) => {
    const [t, u, col, y, m] = r;
    D.card(s, 5.7, y, 7.03, 2.25);
    D.txt(s, t, { x: 5.95, y: y + 0.12, w: 6.5, h: 0.4, fontSize: 19, bold: true, color: col });
    D.txt(s, u, { x: 5.95, y: y + 0.52, w: 6.5, h: 0.4, fontSize: 17 });
    const x0 = 6.2, w0 = 5.9, y0 = y + 1.75;
    D.line(s, x0, y0, x0 + w0 * m[3], y0, { w: 3, color: X.INK });
    m.forEach((q) => D.line(s, x0 + w0 * q, y0 - 0.12, x0 + w0 * q, y0 + 0.12, { w: 3, color: X.INK }));
    [0.02, 0.03, 0.05, 0.06, 0.08, 0.1, 0.13, 0.17, 0.22, 0.28, 0.5, 0.96].forEach((q) => D.dot(s, x0 + w0 * q - 0.08, y0 - 0.42, 0.16, q > m[3] ? X.A : X.S, '', { fs: 8 }));
  });
  key(s, 'Dots: the values that arrive. Most are small.', 5.7, 6.1, 7.03, 0.5, 16);

  s = D.slide(
    'Text left',
    'The best ruler cuts off a few values',
    [
      'The animation moves the end of the ruler over the real values of that layer. We use 4 bits here: 16 marks.',
      'If it is short, the **cut-off** values make the error (orange). If it is long, the **rounding** does (teal).',
      'The best end is at **41%** of the largest value. It cuts off about one value in 1,500, and the error falls from 19% to 3%.',
      'With 8 bits there are 256 marks, and the end of the ruler matters much less.',
    ],
    `CUT OFF OR ROUND? (2 min)
LEFT: the vertical line is the last mark of the ruler. Note that the height is logarithmic, so the orange part looks much larger than it is: 0.07% of the values.
RIGHT: error over the length of the ruler. Error here: mean square of the errors divided by the mean square of the values. Full length 19.3%, best place 3.4%. The value 0 is always a mark. A third of the values lie a little below 0 (down to -0.28). With 4 bits they all become 0; this makes only a small part of the error.

WITH 8 BITS the same test gives 0.068% for the full length and 0.051% for the best end. That is why the easiest rule "take the largest value" is usually good enough for 8 bits, and bad for 4.

Ask: "Why is the bottom of the black curve so flat?" Around the best place one error grows while the other falls. Small mistakes in choosing the end do no harm.

IN THE EXERCISE the constant RANGE does the same. With 8 bits our robot stands with a ruler that is 16 times too long. With 4 bits it falls when the ruler is four times too long.`,
  );
  await fig(s, G + 'D4_part1_topic2_calibration.gif', 'Animation: the end of the ruler moves; the error from cutting and the error from rounding change in opposite directions', {
    key: 'Fewer bits: choose the end of the ruler with more care.',
    src: `Own calculation: first layer of YOLOX-tiny (Megvii), five pictures.`,
  });
  D.deeper(s, 'D4.G3', 'Where the ruler ends');

  s = D.slide(
    'Text left',
    'The detector that went blind',
    [
      'We gave the small detector YOLOX-nano 8 bits, in the easiest way: one ruler for each layer.',
      'The program reported no error. The file looked perfect. But the network found **no chair, no table and no plant**.',
      'With **one ruler for each filter** it can see again, but not as well as before.',
      'A **filter** is a small group of weights that looks for one pattern in the picture.',
    ],
    `A REAL ACCIDENT (2 min)
This happened while we prepared this lecture.

THE EXPERIMENT: YOLOX-nano, 30 computer-made pictures of a room with chairs, a table and a plant, 112 visible objects. The number is the "average precision" in percent: 100 would be perfect, 0 means that nothing correct was found. A box counts as correct if the name is right and it overlaps the true box by more than 45%. All three kinds of object are counted together (C3.G9 explains the measure). Calibration with 10 other pictures. Program: ONNX Runtime 1.29 on our server.
32 bits: 67.6. 8 bits, one ruler for each layer: 0.0. One ruler for each filter: 42.7.

WAS IT REALLY BLIND? On the laptop the file with one ruler for each layer still drew 20 boxes in the 30 pictures. All of them said "banana", and there is no banana in the room.

REPEATED ON A LAPTOP: 67.7, 0.0 and 55.3. The last number depends on the processor. We did not find out why; so measure on the computer of your robot.

Ask before the next slide: "Why did it go blind? Remember the five weights with 3 bits."`,
  );
  bars(s, {
    series: [{ name: 'Precision', labels: ['32 bits', '8 bits, one ruler for each layer', '8 bits, one ruler for each filter'], values: [M1.nano.float.ap, 0, M1.nano.channel.ap] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.0, dir: 'bar', cols: [HX.s], hi: 85, fmt: '0', lf: 22, cf: 17, gap: 45,
    title: 'YOLOX-nano in our room: average precision (100 = perfect)',
    alt: 'Bar chart: 32 bits 68, 8 bits with one ruler per layer 0, 8 bits with one ruler per filter 43',
  });
  key(s, 'After every change of the numbers: measure again, with your own pictures.', 5.7, 5.5, 7.03, 0.95);
  src(s, `Own measurement: 30 pictures, 112 objects, server. Network: ${cites('ge2021')}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Why it went blind: one ruler for large and small',
    [
      'In one layer of this network the largest filter has weights up to **11.4**, the weakest only up to **0.03**.',
      'A common ruler has marks every 0.09. All nine weights of the weakest filter are nearest to zero. The filter is gone. In this layer that happened to 4 of 16.',
      'Is this the reason? We rounded **only this one layer** and left all others exact. The score fell from 68 to **12**.',
      'With its own ruler the weakest filter keeps its shape.',
    ],
    `ONE RULER FOR 16 FILTERS (2 min)
The picture shows real weights. The layer has 16 filters with 3 x 3 weights each. Largest weight of all: 11.37. Largest weight of the weakest filter: 0.0317. The ratio is 359. The common scale is 11.37 / 127 = 0.0895. Everything below half of it, 0.0448, is rounded to zero.

THE TEST (laptop, only weights rounded, score of the 30 pictures): nothing rounded 68. Only this layer, one ruler: 12. All 30 layers of this kind: 8. All other 83 layers: 51. All 113 layers: 0. All 113 layers with one ruler for each filter: 69. So with a ruler for each filter the weights are no problem. What is still lost on the slide before (68 to 43) comes from the values between the layers.

WHY DOES ONE LOST FILTER BREAK THE NETWORK? In this kind of layer every filter looks at one channel only (depthwise convolution). If the filter is zero, this channel carries no information for all following layers.

ORDINARY CONVOLUTIONS are more tolerant: every filter mixes all channels, and the sizes differ less. The next slide compares.

THE SECOND RULER COSTS almost nothing: 16 scales instead of one. Today most programs use one scale for each filter for the weights as a standard setting. We had switched it off to see what happens.`,
  );
  await fig(s, A + 'D4_part1_topic2_two_filters.png', 'Three rulers: the largest filter up to 11.4; the weakest filter lies completely in the zone that is rounded to zero; with its own ruler all nine weights are kept', {
    key: 'One ruler for each filter costs almost nothing.',
    src: `True weights of one layer of YOLOX-nano (Megvii).`,
  });
  D.deeper(s, 'D4.G3', 'Layer, filter, equalising');

  s = D.slide(
    'Text left',
    'Three detectors with 8 bits: size and quality',
    [
      'The two larger networks have ordinary filters. They lose almost nothing.',
      'In only 30 pictures, a difference of one or two points may be chance.',
      'Compare YOLOX-tiny with 8 bits and YOLOX-nano with 32 bits: 5.3 against 3.7 MB, but 74 against 68 points.',
      'So a larger network with short numbers can be the better small network.',
    ],
    `SIZE AND QUALITY (2 min)
Measured with ONNX Runtime 1.29 on our server, one ruler for each filter, 30 pictures with 112 objects. On the laptop: nano 68 to 55, tiny 75 to 74, s 87 to 85.

YOLOX-s takes pictures of 640 x 640 pixels, the two smaller ones 416 x 416.

FILES: 3.66 to 1.23 MB, 20.22 to 5.34 MB, 35.86 to 9.29 MB. Not exactly a quarter, because names, scales and the description of the network stay.

OUR ROOM IS A COMPUTER DRAWING with simple furniture. The numbers say nothing about these networks in general. The authors publish results on thousands of real photographs. For YOUR robot only YOUR pictures count.

HOW LARGE IS CHANCE? One object more or less changes the share of found objects by 0.9 points. The average precision does not follow such a simple rule: it looks at the correct and the false boxes together, and one object more can change it by nothing at all. So we tested it on the laptop. We drew 30 pictures by lot from our 30 pictures (some came twice, some not at all) and compared 32 and 8 bits on the same draw, 2,000 times. In 95% of the draws nano lost 7 to 16 points. For tiny the change lay between -4 and +1, for s between -6 and +1. So the loss of nano is real, and the small losses of the other two may be chance.

Ask: "Which one would you choose for the waiter robot?" We cannot know yet. The time is missing.`,
  );
  D.table(
    s,
    [
      ['32 → 8 bits', 'Size of the file', 'Average precision'],
      ...[['YOLOX-nano', 'nano'], ['YOLOX-tiny', 'tiny'], ['YOLOX-s', 's']].map((r) => {
        const m = M1[r[1]],
          q = m.channel;
        return ['**' + r[0] + '**', `${m.mb.toFixed(1)} → ${q.mb.toFixed(1)} MB`, `${m.float.ap.toFixed(0)} → **${q.ap.toFixed(0)}**`];
      }),
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.0, 2.5, 2.53], fs: 20, rowH: [0.65, 0.8, 0.8, 0.8] },
  );
  key(s, 'The files become up to **3.9 times** smaller. The quality stays for two networks and falls for the third.', 5.7, 4.85, 7.03, 1.3, 19);
  src(s, `Own measurement in 30 pictures of a computer-made room, 112 objects. Networks: ${cites('ge2021')}, Apache 2.0.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Are 8 bits faster? On one computer yes, on the other no',
    null,
    `THE SAME NETWORKS ON TWO COMPUTERS (2 min)
Ask before you show it: "8 bits calculate four times faster in the long sum. How much faster will the whole detector be?"

SERVER, Intel Xeon 2.3 GHz, one core: nano 21.3 to 20.4 ms, tiny 55.6 to 22.6, s 188.8 to 72.4.
LAPTOP, Apple M5 Pro, one core, ten rounds over 30 pictures, median: nano 9.4 to 10.0 ms, tiny 13.9 to 23.6, s 48.2 to 84.8. We repeated it with a second program: 9.1 to 9.8, 13.4 to 22.2, 45.6 to 79.3. The laptop was not completely idle, but the pattern was the same in every round.

WHAT WE MEASURED: the time that one processor core works for the network alone. Preparing the picture and reading the boxes are not included. The files with 8 bits were made on each computer with the same program and the same settings.

WHY? This is our explanation, we did not test it: the network is more than the long sums. Values are converted to 8 bits and back, the bent curves are looked up, blocks are rearranged. And the program has fast parts for some processors and number formats, and slow ones for others. On the server the 8-bit parts are very good. On the laptop the 32-bit parts are.

WHAT WE LEARN: "8 bits are faster" is a statement about one computer, one program and one network. Neither of our two is a robot computer. On a network chip that knows only 8 bits there is no choice at all.

C3 uses the times of the laptop with 32 bits: 9, 13 and 43 ms.`,
  );
  [
    ['Server: 8 bits are up to 2.6 times faster', 0.6, [21.3, 55.6, 188.8], [20.4, 22.6, 72.4], 215],
    ['Laptop: 8 bits are up to 1.8 times slower', 6.78, [9.4, 13.9, 48.2], [10.0, 23.6, 84.8], 97],
  ].forEach((r) =>
    bars(s, {
      series: [
        { name: '32-bit decimals', labels: ['YOLOX-nano', 'YOLOX-tiny', 'YOLOX-s'], values: r[2] },
        { name: '8-bit whole numbers', labels: ['YOLOX-nano', 'YOLOX-tiny', 'YOLOX-s'], values: r[3] },
      ],
      x: r[1], y: 1.3, w: 5.95, h: 4.1, cols: [HX.g, HX.t], hi: r[4], fmt: '0', lf: 17, cf: 16, gap: 50,
      title: r[0],
      alt: `${r[0]}. Milliseconds with 32 bits: ${r[2].map(Math.round).join(', ')}; with 8 bits: ${r[3].map(Math.round).join(', ')}`,
    }),
  );
  key(s, 'Milliseconds for one picture. The networks were the same. Processor and engine decide together, so **measure on the computer of your robot**. Note the different scales of the two charts.', 0.6, 5.5, 12.13, 0.95, 19);
  src(s, 'Own measurement, one core, ONNX Runtime 1.29: Intel Xeon 2.3 GHz; Apple M5 Pro, median of 10 rounds over 30 pictures.');

  s = D.slide(
    'Title only',
    'Measure first, then choose the bits',
    null,
    `A PLAN FOR EVERY PROJECT (2 min)
The five steps are the answer to "How many bits should I take?"

STEP 1 is the baseline: the unchanged network. Without it you cannot say what a change has cost.
STEP 2: numbers, written down before the tests. For the waiter robot for example: at least 10 pictures per second, at least 70 points in our own test pictures, at most 10 watts.
STEP 3: look into the documentation of chip and program. A graphics chip of the Jetson family calculates well with 16-bit decimals and with 8-bit whole numbers. A Hailo chip knows 8 and 4 bits. Our laptop is fastest with decimals.
STEP 4: quality, time, memory and power, with all other programs running.
STEP 5: if two versions meet the goals, take the one that is easier to maintain. That may be the original.

8 BITS ARE A GOOD CANDIDATE on many chips. As a rule for all of them the sentence "take 8 bits first" is wrong; the last slide showed a counterexample.

Part 2 (D4.7) uses the same plan for networks with one bit.`,
  );
  rows(
    s,
    [
      ['1  Baseline', 'Measure the network **as it is** on the computer of the robot: quality, time, memory, power.', X.S],
      ['2  Goal', 'Write down what you need. Example: 10 pictures per second, at least 70 points, at most 10 W.', X.S],
      ['3  Formats', 'Which numbers does this chip calculate fast? 16-bit decimals, 8-bit whole numbers, 4 bits?', X.T],
      ['4  Compare', 'Try each of them with your own pictures. Measure everything from step 1 again.', X.T],
      ['5  Choose', 'Take the version that reaches the goal. If the original reaches it, keep the original.', X.A],
    ],
    0.6, 1.35, 12.13, 0.88, 0.13, 2.4, { f1: 20, f2: 19 },
  );
  D.txt(s, 'On many chips 8 bits win. On our laptop they lost.', { x: 0.6, y: 6.42, w: 12.1, h: 0.4, fontSize: 18, bold: true, color: X.INK });

  s = D.slide(
    'Text left',
    'Let the network practise with coarse numbers',
    [
      'With very few bits, rounding **after** the training damages many networks.',
      'Better: round the weights already **during** the training. The network then finds weights that survive the rounding.',
      'Our test: a small network reads handwritten digits. Down to 5 bits both ways are equal. With **3 bits** the practice brings back 8 points.',
      'This is **quantisation-aware training**. It costs a new training. For 8 bits calibration is usually enough.',
    ],
    `QUANTISATION-AWARE TRAINING (2 min)
OUR EXPERIMENT: 1,797 small pictures of handwritten digits (8 x 8 pixels) that come with scikit-learn. A network with two layers of 64 neurons, weights and values both quantised, five repetitions with different random numbers, 600 unseen digits. With 32 bits: 97.9% correct.

Rounded afterwards / practised: 8 bits 97.8 / 98.0. 6 bits 97.8 / 98.1. 5 bits 97.8 / 97.7. 4 bits 95.9 / 97.5. 3 bits 84.9 / 93.4. The repetitions differ by 0.6 to 1.6 points, so the first three pairs are equal.

HOW IT WORKS: in each step the network calculates with rounded weights, but the corrections are collected on the exact ones. D4.G4 explains how this is possible.

COMPARISON: a musician who will play on an old piano should practise on an old piano.

LARGE LANGUAGE MODELS are too expensive to train again. They get 4 bits with clever corrections afterwards, see D4.G5.`,
  );
  const labs = ['8 bits', '6 bits', '5 bits', '4 bits', '3 bits'];
  bars(s, {
    series: [
      { name: 'rounded after the training', labels: labs, values: M2.bits.after.slice(0, 5) },
      { name: 'practised with rounding', labels: labs, values: M2.bits.during.slice(0, 5) },
    ],
    x: 5.7, y: 1.35, w: 7.03, h: 5.05, cols: [HX.a, HX.k], lo: 70, hi: 102, fmt: '0', lf: 17, cf: 17, gap: 45,
    title: 'Correct digits in percent (the axis starts at 70)',
    alt: 'Column chart: with 3 bits 85 percent when rounded afterwards, 93 percent when practised with rounding',
  });
  src(s, `Own experiment, 5 repetitions, 600 test pictures. Digits: ${cites('sklearn_digits')}. Method: ${cites('jacob2018')}.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D4.G4', 'Learning on a staircase');

  s = D.slide(
    'Text left',
    'Pruning: cut the thin branches',
    [
      'Many weights are almost zero. **Pruning** makes the smallest ones **exactly** zero. We cut in the two large layers, which hold 95% of all weights.',
      'Remove half of them: the network still reads the digits as before.',
      'Remove 90%: only 70% of the digits are correct. After a **short new training** with the weights that are left, 97% are correct.',
      'The remaining weights learn to do the work of the removed ones.',
    ],
    `PRUNING (2 min)
THE ANIMATION shows the first layer of a digit network (64 inputs, 64 of its 128 neurons) while the smallest weights are removed. The curves are averages of five repetitions. Orange: only cut. Green: cut, then 20 more rounds of training.

Percent correct, cut / trained again: 0% removed: 98.5. 50%: 98.0 / 98.4. 80%: 87.8 / 98.1. 90%: 70.4 / 97.0. 95%: 40.8 / 93.9. 98%: 21.1 / 82.1.

The idea was tested on large networks in 2015: Han and others removed most weights of networks for photographs without loss of quality.

WHAT WAS CUT: only the first two of three layers, 24,576 of 25,856 weights. "90% removed" is 86% of the whole network.

Ask: "Now nine of ten numbers are zero. Is the network ten times faster?" Collect guesses. The next slide has the measurement.`,
  );
  await fig(s, G + 'D4_part1_topic2_pruning.gif', 'Animation: more and more weights are removed; the accuracy falls late, and training again repairs most of it', {
    key: 'A network has more weights than it needs. How many more, only a test can tell.',
    src: `Own experiment, 5 repetitions. Digits: ${cites('sklearn_digits')}. Method: ${cites('han2015')}.`,
  });
  D.deeper(s, 'D4.G6', 'Which weights to cut');

  s = D.slide(
    'Text left',
    'A zero still costs time',
    [
      'We multiplied a large table of weights by a list of numbers, first full, then with 90% zeros.',
      'The time is **the same**. The processor multiplies by zero like by any other number.',
      'A program that stores only the other 10% must read an address for each number. On our laptop this was **four times slower**.',
      'If whole **rows** disappear, the table is smaller. Then the time falls to a sixth.',
    ],
    `ZEROS AND TIME (2 min)
MEASURED ON THE LAPTOP (Apple M5 Pro): a matrix with 1,024 x 1,024 weights times a vector, median of many repetitions: full 14.3 microseconds, 90% zeros 14.3, only the numbers that are left (sparse format of SciPy) 58, 90% of the rows removed 2.4.

ON THE SERVER, with another library: 140, 139 and 44 microseconds. There the special format was 3 times faster. So again: it depends on the computer and the program.

WHY NOT TEN TIMES FASTER with a tenth of the rows? Starting the calculation and reading the vector stay the same.

TWO KINDS OF PRUNING: single weights (good for the size of the file), or whole filters and neurons (the tables really become smaller, so an ordinary program gains, too; the quality usually suffers more).

"SPARSE" TOPS: some chips skip zeros if in every small group the same number of weights is zero, for example two of four. D4.G6 shows a picture.`,
  );
  bars(s, {
    series: [{ name: 'Time', labels: ['Full table', '90% zeros, same program', '90% zeros, special format', '90% of the rows removed'], values: [14.3, 14.3, 58, 2.4] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.35, dir: 'bar', cols: [HX.a], hi: 70, fmt: '0', lf: 20, cf: 17, gap: 45,
    title: 'Microseconds for 1,024 × 1,024 weights, laptop',
    alt: 'Bar chart: full table 14 microseconds, 90 percent zeros 14, special format 58, rows removed 2',
  });
  key(s, 'Zeros alone save no time here. Missing rows do.', 5.7, 5.8, 7.03, 0.7);
  src(s, 'Own measurement, Apple M5 Pro, one core, median. On our server the special format was 3 times faster.', 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G6', 'Two of four, formats');

  s = D.slide(
    'Text left',
    'Distillation: a small network learns from a large one',
    [
      'A large network, the **teacher**, looks at this digit. Its answer is not “eight”. It says: 25% five, 23% eight, 18% six.',
      'This answer says which digits **look alike**. A small network, the **pupil**, learns to give the same answers.',
      'And the teacher can answer for thousands of pictures, without a person who writes the correct number under each one.',
      'The network of our waiter robot is a pupil, too. Its teacher was a formula.',
    ],
    `KNOWLEDGE DISTILLATION (2 min)
IN PAPERS the pupil is called "student".
THE PICTURE is a real test digit from the data set. The correct answer is 8. Look at it with half-closed eyes: a five would be possible. The chart shows the answer of the teacher, softened a little (temperature 3, see D4.G6), so that small differences become visible.

IN ROBOTICS: a large model in the computing centre labels the pictures of all robots, a small one runs on the robot. Skills are distilled as well: a teacher that sees the exact state of a simulator, a pupil that sees only the camera.

OUR EXERCISE: the network with 336 weights learned to imitate an optimal controller (LQR, A2). The teacher is a formula.

A LEGAL REMARK: some large commercial models forbid in their terms to train a competing model with their answers. Read the terms.`,
  );
  D.card(s, 5.7, 1.35, 2.35, 3.9);
  D.img(s, A + 'D4_part1_slide24_topic2_digit.png', 5.88, 1.6, 2.0, 2.0, 'A handwritten digit, 8 by 8 pixels, that could be a five or an eight');
  D.txt(s, 'A person wrote an 8.', { x: 5.8, y: 3.85, w: 2.15, h: 0.8, fontSize: 18, bold: true, align: 'center' });
  bars(s, {
    series: [{ name: 'Teacher', labels: ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'], values: M2.soft.p.map((v) => Math.round(v * 100)) }],
    x: 8.2, y: 1.35, w: 4.53, h: 3.9, cols: [HX.t], hi: 32, fmt: '0', lf: 14, cf: 16, gap: 25,
    title: 'What the teacher says (percent)',
    alt: 'Column chart: the teacher gives 25 percent for five, 23 for eight, 18 for six, 11 for three',
  });
  key(s, 'The pupil sees how sure the teacher is. One single word would hide this.', 5.7, 5.4, 7.03, 0.95);
  src(s, `Digits: ${cites('sklearn_digits')}. Method: ${cites('hinton2015')}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Our test: a pupil with 910 numbers',
    [
      'The pupil is **93 times** smaller than one teacher network.',
      'With 100 pictures it reads 85% of the digits, with 1,197 pictures and the answers of the teacher **96%**.',
      'Most of the jump comes from **more pictures**: with labels made by hand it is almost as good.',
      'The teacher had learned from the same 1,197 labels. It saves work later, when it labels **new** pictures.',
    ],
    `WHAT THE TEST SHOWS, AND WHAT IT DOES NOT (2 min)
Ten repetitions, 600 test digits.
Teacher: three networks with 85,002 numbers each (84,480 weights and 522 offsets), together 98.4%.
Pupil: one network with 910 numbers (888 weights and 22 offsets). 85,002 / 910 = 93.
Pupil with 100 labels made by hand: 85.1% (repetitions differ by 2.9 points).
Pupil with 1,197 teacher answers: 96.3% (0.9).
Pupil with 1,197 labels made by hand: 95.8% (1.05).

READ IT WITH CARE. The step from 85 to 96% is mostly the step from 100 to 1,197 pictures. The fair comparison is the last two lines, with the same pictures: in ten pairs the soft answers were better 7 times, equal once and worse twice, on average by 0.5 points (standard error 0.17). So they help a little here. The ten tests share pictures, so this is a hint and no proof.

WHAT WE DID NOT SHOW: that labels are saved. Our teacher needed all 1,197 labels itself. For that test you need new pictures without labels.

Ask: "What does the pupil learn if the teacher is wrong?" The mistakes of the teacher. So a part of the pictures must still be checked by people.`,
  );
  D.table(
    s,
    [
      ['Who', 'Weights and offsets', 'Learned from', 'Correct'],
      ['**Teacher**', '3 × 85,002', '1,197 labels made by hand', '98.4%'],
      ['**Pupil**, little data', '910', '100 labels made by hand', '85.1%'],
      ['**Pupil**, with teacher', '910', '1,197 teacher answers', '**96.3%**'],
      ['**Pupil**, for comparison', '910', '1,197 labels made by hand', '95.8%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.15, 1.45, 2.33, 1.1], fs: 18, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  key(s, 'Pictures are cheap, labels are expensive. A finished teacher makes labels for new pictures.', 5.7, 5.4, 7.03, 0.95);
  src(s, `Own experiment, 10 repetitions, 600 test pictures. Digits: ${cites('sklearn_digits')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G6', 'Distillation as a formula');

  s = D.slide(
    'Text left',
    'From the training computer to the robot',
    [
      'A trained network is a description: which steps, in which order, with which weights.',
      '**ONNX** is an open file format for it.',
      'On the robot an **engine** turns the file into a program that is fast on this chip.',
      '**ONNX Runtime** runs on many computers. **TensorRT** is the engine of NVIDIA for its own graphics chips.',
    ],
    `ONNX, ONNX RUNTIME, TENSORRT (2 min)
THE WAY: a network trained with PyTorch, exported as an ONNX file, read by an engine on the robot. For computer science students: ONNX is like source code, the engine is like a compiler for one processor.

TENSORRT builds a file for one deployment configuration. Its documentation says that such an engine is normally not portable to a graphics chip of another family. So keep the ONNX file, and build the engine on the robot, or on the same type of board.

OTHER ENGINES: OpenVINO (Intel), the tools of Hailo and Qualcomm for their network chips, LiteRT and ExecuTorch for telephones and small devices.

TYPICAL TROUBLE: a step that the format does not know; a picture size that is fixed in the file; a preparation of the picture that was part of the training program and is now missing. The last one is frequent: the network expects values from 0 to 255 and gets 0 to 1. There is no error message, only bad results. The slide after the next one helps.`,
  );
  [
    ['Training', 'a program such as PyTorch', X.T],
    ['File', 'ONNX: steps and weights', X.INK],
    ['Engine', 'ONNX Runtime, TensorRT ...', X.S],
    ['Robot', 'one type of chip', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.08;
    box(s, r[0], '', 5.7, y, 2.4, 0.8, r[2], { fs: 21 });
    D.txt(s, r[1], { x: 8.35, y, w: 4.38, h: 0.8, fontSize: 19, valign: 'middle' });
    if (i < 3) D.line(s, 6.9, y + 0.82, 6.9, y + 1.06, { w: 3, color: X.G, arrow: true });
  });
  key(s, 'TensorRT builds for **one type of chip**. Keep the ONNX file and build again for another one.', 5.7, 5.55, 7.03, 0.9);
  src(s, `${cites('onnx_about', 'onnxruntime', 'tensorrt_docs')}, December 2026.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G7', 'From file to chip');

  s = D.slide(
    'Text left',
    'The engine rebuilds the network before it starts',
    [
      'The file of YOLOX-tiny contains 279 steps. ONNX Runtime found the same pair of steps 74 times and melted each pair into **one**.',
      'It also joins other neighbours and rearranges the memory.',
      'The answer stayed the same, except for the last digits. No weight was changed.',
    ],
    `WHAT THE ENGINE DOES (2 min)
THE PAIR is "Sigmoid, then multiply". Together the two are a bent curve with the name SiLU. The engine has one fast program for it.

SERVER (Intel Xeon, one core): 279 steps become 209, 74 ms become 50.
LAPTOP (Apple M5 Pro, one core): 279 become 256, because the engine adds 60 steps that rearrange the numbers for this processor; 30.5 ms become 17.6. So the number of steps is no measure of the speed.
The largest difference in the output was 0.00004.

TENSORRT goes further: while it builds the engine, it can try several variants of a step on the real chip and keep the fastest.

Ask: "Why does the training program not do this by itself?" It must be able to change everything at any time. The robot needs one fixed network, millions of times.`,
  );
  await fig(s, G + 'D4_part1_topic2_engine.gif', 'Animation: in the network, sigmoid and multiplication are fused into one step; 279 steps become 209 and 74 milliseconds become 50', {
    src: 'Own measurement with ONNX Runtime 1.29, one core.',
  });
  big(s, 5.7, 4.62, 3.42, '74 → 50 ms', 'server, one picture', X.T, 1.12);
  big(s, 9.31, 4.62, 3.42, '31 → 18 ms', 'laptop, one picture', X.S, 1.12);
  key(s, 'This gain costs no quality. Take it before you round any number.', 5.7, 5.84, 7.03, 0.62);
  D.deeper(s, 'D4.G7', 'What an engine does');

  s = D.slide(
    'Title only',
    'Did the network survive the journey? Five tests',
    null,
    `ACCEPTANCE TEST FOR A MODEL (2 min)
Every conversion can break the network without an error message. So test it like new software, always with the same pictures.

TEST 1 is the cheapest one, and it comes first. Take one picture, save the raw output of the original network, and compare the exported file with it, before any number is rounded. The difference should be almost zero. If not, stop: do not round a network that is already broken. A file with 8 bits gives other raw numbers and can still be good. For it test 2 decides, not test 1.
TEST 2: our small detector was blind, and the program reported success.
TEST 3: an empty picture is important. Does the network invent something?
TEST 4: on the robot, with all other programs running, after a quarter of an hour, when the chip is warm.
TEST 5: read the report of the engine. If the network chip does not know one step in the middle, the numbers travel out to the processor and back again.

FOR SOFTWARE ENGINEERS: tests 1 to 3 belong into the automatic test that runs after every change (C1). A model is a build product. It gets a version number, and the test pictures and results belong to it.`,
  );
  D.table(
    s,
    [
      ['Test', 'How', 'What it finds'],
      ['**1. Same answer?**', 'One picture, before and after the export', 'Wrong export, swapped colours'],
      ['**2. Still good?**', 'Your own pictures with labels, before and after', 'Filters that were rounded to zero'],
      ['**3. Difficult pictures?**', 'Dark, blurred, half covered, empty', 'Weak points that the average hides'],
      ['**4. Fast on the robot?**', 'On the real chip, warm, with all programs', 'Data sheets that promised too much'],
      ['**5. Where does it run?**', 'The report of the engine, step by step', 'Steps that run on the slow processor'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.9, 4.23], fs: 18, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, 'Keep the test pictures together with the network. Repeat the tests after every change.', 0.6, 5.6, 12.13, 0.9);

  s = D.slide(
    'Title only',
    'Four ways to make a network smaller or faster',
    null,
    `SUMMARY OF D4.2 (2 min)
Let the class say for each line which measurement of today belongs to it.

1. Engine: 74 to 50 ms, same answers.
2. Fewer bits: files up to 3.9 times smaller; on the server 2.5 times faster, on the laptop slower; nano lost 25 points.
3. Fewer weights: 90% removed in two layers, 97% of the digits correct after a new training; single zeros seldom save time, it depends on the computer.
4. A pupil: 93 times smaller, 96% instead of 98%.

THE ORDER is a suggestion: from cheap to expensive. The ways can be combined: a pupil with 8 bits in a good engine is common.

BRIDGE to D4.4: we now know how long one answer takes, on average. For a control loop this is not enough.`,
  );
  D.table(
    s,
    [
      ['Way', 'What changes', 'What it can cost', 'New training?'],
      ['**A good engine**', 'Steps are joined, memory is planned', 'Nothing, if test 1 is passed', 'No'],
      ['**Fewer bits**', 'Every number becomes shorter', 'Quality, most of all in networks with tiny filters', 'Only with very few bits'],
      ['**Fewer weights**', 'Small weights or whole filters disappear', 'Quality. Single zeros seldom save time', 'Yes, a short one'],
      ['**A small pupil**', 'A new, smaller network', 'Some quality, and it learns the mistakes, too', 'Yes, a complete one'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 3.7, 3.73, 2.2], fs: 18, rowH: [0.5, 0.9, 0.9, 0.9, 0.9] },
  );
  key(s, 'Start at the top. Measure after every step. Stop when the network is fast enough.', 0.6, 5.75, 12.13, 0.8, 20);

  // ════════════════════════════════════════════════ D4.4
  D.section('D4.4 Being in time', 'D4.4');

  s = opener(
    'D4.4',
    'Too late is wrong',
    ['An answer can be correct and useless, because it came a moment too late. How do we build a program that keeps its appointments?'],
    'About 41 minutes',
    `TOPIC D4.4 (1 min)
The metronome beats regularly. Look at the dots below: one of them is late, again and again. In music you would notice this one at once, although the average is perfect.

DEMONSTRATION: clap a steady rhythm with the class. Then clap the same number per minute with one late beat. Everybody notices it. A control loop is the same: the worst beat counts, not the average.

The plan: what "in time" means, what a late answer costs, how punctual an ordinary computer is, how priorities help, and how to write a punctual loop.`,
  );
  await D.fit(s, G + 'D4_part1_slide27_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a metronome, and below it a row of beats of which one comes too late');

  s = D.slide(
    'Text left',
    '“In time” means: before the deadline',
    [
      'The train leaves at 8:00. Ayşe arrives between 7:55 and 7:57, every day. Can comes around 7:30, but on two of ten days something happens, and he comes after 8:00.',
      'On **average** Can is 18 minutes earlier. But he misses two trains.',
      '**Real time** means: the moment counts as much as the answer. Each answer has a **deadline**, the latest moment that was agreed. It does not mean fast.',
      'A robot catches 100 trains per second.',
    ],
    `THE RED THREAD OF THIS LECTURE (2 min)
The two travellers are invented. Minutes before 8:00: Ayşe 5, 4, 5, 3, 4, 5, 4, 4, 5, 3 (average 4.2). Can 30, 28, 31, -4, 29, 30, 27, 32, -7, 30 (average 22.6).

DEADLINE: the latest moment that was agreed for the answer. Exactly at this moment is still in time. What a late answer costs is a second question; the slide "Hard, firm, soft" asks it.
REAL TIME: the moment of an answer counts as much as the answer. A loop that runs once per hour can be a real-time loop, if the hour counts.

HOW STRICT? A hard deadline must be kept every time, also on the worst day. C1 speaks about this case: a limit exists, and it is always kept. Of firm and soft deadlines a few may be missed. The slide "Hard, firm, soft" shows the difference.

Ask: "Who would you send if the train were the last one of the week?" Ayşe, although she is slower.

100 TRAINS PER SECOND: the balance of our waiter robot needs a new command every 10 milliseconds.`,
  );
  await fig(s, A + 'D4_part1_topic4_train.png', 'Arrival times of two travellers on ten days: Ayşe always a few minutes before 8:00, Can mostly at 7:30 but twice after 8:00', {
    key: 'Look at the worst day. The average hides it.',
  });

  s = D.slide(
    'Title only',
    'Which computer would you buy for the waiter robot?',
    null,
    `VOTE (1 min)
Read the two data sheets. Let the class vote by raising hands, and write the result on the board. Almost everybody takes B.

Do not answer questions about the pauses yet. If somebody asks "How long are they?", praise the question: it is the right one. The answer is on the next slide.`,
  );
  [
    ['Computer A', X.S, '15 ms', 'on average', 'It needs 15 milliseconds for every answer. So it gives 67 answers per second, one after the other.'],
    ['Computer B', X.A, '3 ms', 'on average', 'It gives up to 100 answers per second and needs 2 milliseconds for almost every one. Now and then it is busy with something else.'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 3.7);
    s.addShape(S.roundRect, { x: x + 0.3, y: 1.6, w: 5.35, h: 0.7, rectRadius: 0.08, fill: { color: r[1] }, line: { type: 'none' }, objectName: r[0] });
    D.txt(s, r[0], { x: x + 0.3, y: 1.6, w: 5.35, h: 0.7, fontSize: 24, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.3, y: 2.45, w: 2.6, h: 0.95, fontSize: 48, bold: true, color: r[1], valign: 'middle' });
    D.txt(s, r[3], { x: x + 2.95, y: 2.45, w: 2.7, h: 0.95, fontSize: 20, color: X.G, valign: 'middle' });
    D.txt(s, r[4], { x: x + 0.3, y: 3.5, w: 5.35, h: 1.35, fontSize: 20 });
  });
  key(s, 'Both run the same network and give the same answers. The robot is pushed from time to time. **Raise your hand: A or B?**', 0.6, 5.35, 12.13, 1.1, 21);

  s = D.slide(
    'Text left',
    'The faster computer falls',
    [
      'Computer A needs 15 ms, always. So a new command comes every 15 ms, without a gap. Its robot stands.',
      'Computer B is **more than four times faster** on average. But about once per second it is busy for 0.12 seconds. During this time the wheels keep the last command.',
      'Its robot survived the first four pauses. The fifth came together with a push.',
      'That is why such faults are hard to find. In a short test everything works.',
    ],
    `THE CENTRAL EXPERIMENT OF D4.4 (3 min)
Computed with the plane model of the exercise robot: centre of mass 0.24 m above the axle, three pushes, the network with 32-bit numbers, so only the time matters.

A: always 15 ms. Average 15, worst 15. Stands, largest lean 11 degrees. A never reaches the 100 answers per second that we planned for this robot. Its own appointments, one every 15 ms, it always keeps.
B: 2 ms, with pauses of 120 ms about once per second. Average 3.3 ms (the answers that were finished before the fall), worst 122 ms. Falls after 5.4 seconds.

WE CHOSE THE TIMES OF THE PAUSES so that the fifth one meets a push. In the exercise the pauses come at random moments. There we ran each setting with 20 other random orders: 16 of 20 robots fell. The slide "Was it luck?" shows them.

WHY DOES IT FALL? During a pause the wheels keep the last command, so nobody answers what happens in the meantime. The push comes at 4.2 seconds, just when the fifth pause begins. For 0.12 seconds the old command goes on and does not answer the push. At the end of the pause the robot leans 12.5 degrees and tips further with 128 degrees per second. That is too much.

IS IT REALLY THIS PAUSE? We calculated the run again without it: the robot stands, with a largest lean below 10 degrees. With only this pause it falls. A pause is never harmless in itself: the second one came during the recovery after the first push, and this time it went well.

WHERE DO SUCH PAUSES COME FROM? A file is written, a large picture is copied, Python cleans up its memory, the system installs an update.

ASK A MAKER FOR: the worst case, and how often it happens. The variation of the time is called jitter.`,
  );
  await fig(s, G + 'D4_part1_topic4_late.gif', 'Animation: two balancing robots are pushed; the one whose computer is always a little slow stands, the one whose computer is usually fast but sometimes busy falls', {
    key: 'A was slower, and it left no gap. B was faster, with gaps.',
  });

  s = D.slide(
    'Title only',
    'Hard, firm, soft: what does a late answer cost?',
    null,
    `THREE CLASSES OF DEADLINES (2 min)
The definitions follow the thesis of Robert Davis (University of York, 1995); the words are common in this field.

HARD: if the answer is late, the system has failed. A brake pedal that works after two seconds is a broken brake.
FIRM: a late answer is worth nothing, but nothing serious happens. In a video call a picture that comes too late is thrown away; you see a short jump.
SOFT: a late answer is still useful, but less. The pizza is cold, and you eat it.

ASK for other examples from the day of the students. A heart pacemaker (hard). A lottery ticket (firm: after the drawing it is worth nothing). Homework with a deduction for each day (soft).

Do not mix up "hard" with "fast". The appointment with the train of the last slide is firm, once per day.`,
  );
  column(s, 0.6, 3.89, 1.35, 4.15, 'Hard', X.A, 'One late answer is a failure', ['Everyday life: the **brakes** of a car', 'Two seconds too late: they have failed.'], null);
  column(s, 4.72, 3.89, 1.35, 4.15, 'Firm', X.P, 'A late answer is worth nothing', ['Everyday life: a picture in a **video call**', 'A late picture is thrown away. The call goes on.'], null);
  column(s, 8.84, 3.89, 1.35, 4.15, 'Soft', X.S, 'A late answer is still useful, but less', ['Everyday life: a **pizza**', 'After an hour it is cold. You eat it anyway.'], null);
  key(s, 'Fast or slow plays no part here. Ask what a **late** answer costs.', 0.6, 5.7, 12.13, 0.85, 20);
  src(s, `Definitions after ${cites('davis1995')}. The examples are ours.`);

  s = D.slide(
    'Title only',
    'The same three classes in a robot',
    null,
    `FROM THE PIZZA TO THE ROBOT (2 min)
HARD in our robot: the current in the motor, and stopping when the bumper is pressed. Guarantee them: a simple program, a computer of its own, a calculated worst case.
FIRM: one round of the balance. A single lost round can be survived, many in a row cannot: in our exercise pauses of 80 ms made the robot fall in 8 of 20 runs. How many are allowed, only tests can say. (Our exercise does not throw a late command away: it uses it when it comes. That is a decision of the designer; for one lost round the old command is better than none.)
SOFT: the map, the answer to a guest.

THE SAME JOB CAN CHANGE ITS CLASS. To see a person in front of the robot is soft while it stands, firm while it creeps, hard while it drives fast. The deadline follows from speed and stopping distance (C6, E3).

FOR THE DESIGN: treat only the hard ones as hard. Promises for the worst case are expensive: in time, in tests, in hardware.

Ask: "What about the battery display?" Soft. "And the switch that turns the battery off when it gets too hot?" Hard; it sits on a chip of its own in the battery.`,
  );
  column(s, 0.6, 3.89, 1.35, 5.2, 'Hard', X.A, 'Promise it, for the worst case', ['- Current of a motor', '- Stop when the bumper is pressed'], '**Do:** a simple program on its own computer');
  column(s, 4.72, 3.89, 1.35, 5.2, 'Firm', X.P, 'Throw it away and count it', ['- One round of the balance', '- A picture of a moving ball'], '**Do:** use the last value, and act if many are lost in a row');
  column(s, 8.84, 3.89, 1.35, 5.2, 'Soft', X.S, 'Keep it short on average', ['- Map of the building', '- Answer to a guest'], '**Do:** measure, and tell the person that it takes a moment');

  s = D.slide(
    'Text left',
    'How punctual is an ordinary computer?',
    [
      'We asked a Linux server: “Wake my program every millisecond.” The program notes how late it was woken, 60,000 times in one minute.',
      'Usually it was only 0.07 ms late. But in **1,285** cases it was late by more than a whole millisecond. The next appointment had already passed.',
      'The worst case was **10 ms**.',
      'The chart shows that the late ones came all the time, not only at the start.',
    ],
    `A MEASUREMENT, AND ITS LIMITS (2 min)
WHERE: a shared server in a computing centre, a virtual machine with two processor cores and an ordinary Linux kernel. About ten programs wanted to run at the same time. One run of 60 seconds. A second run on another day would give other numbers, but the same picture.

A COMPUTER LIKE THIS IS NOT IN A ROBOT. We use it because it shows the problem clearly. The Raspberry Pi 5 of a published study follows in a few minutes.

THE NUMBERS: median 0.073 ms, 99% below 2.5 ms, 99.9% below 6.5 ms, worst 10.5 ms, 1,285 of 60,000 (2.1%) later than 1 ms. In the six parts of ten seconds: 312, 222, 237, 234, 192, 88.

JITTER is the word for this variation.

Ask: "Which of the numbers would an advertisement print?" The median, 0.07 ms.

C1.G9 has the same test on a Mac laptop, which is no real-time system, either.`,
  );
  bars(s, {
    series: [{ name: 'Late', labels: ['0 to 10 s', '10 to 20', '20 to 30', '30 to 40', '40 to 50', '50 to 60 s'], values: [312, 222, 237, 234, 192, 88] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.1, cols: [HX.a], hi: 350, fmt: '0', lf: 18, cf: 15, gap: 40,
    title: 'Late rounds (more than 1 ms) in every 10 seconds',
    alt: 'Column chart: 312, 222, 237, 234, 192 and 88 late rounds in six parts of ten seconds',
  });
  key(s, 'Two of 100 rounds came too late. For a loop with 1,000 rounds per second that is about 20 in every second.', 5.7, 5.6, 7.03, 0.85);
  src(s, 'Own measurement: shared server, virtual machine, ordinary Linux kernel, busy, one run of 60 s.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'High priority helps, but makes no promise',
    [
      'A **priority** tells the system who may run first. We started the same program again, with a high priority.',
      'Now 7 of 60,000 rounds were too late, instead of 1,285. Much better, and still not zero.',
      'They came in two groups, at 15.6 and at 43.0 seconds. A test of two seconds would have missed them in **9 of 10** cases.',
      '“We have not seen it” is no proof.',
    ],
    `BETTER, BUT NO PROOF (2 min)
Second run on the same server, 60 seconds, real-time priority (SCHED_FIFO, 80): median 0.027 ms, 99% below 0.07 ms, 99.9% below 0.26 ms, worst 4.9 ms, 7 rounds later than 1 ms. The first late round came after 15.6 seconds.

BOTH AXES OF THE ANIMATION ARE LOGARITHMIC. Otherwise you would see one column on the left and nothing on the right. The rare cases are the interesting ones.

CHANCE: 7 in 60,000 is one in 8,571, about every 8.6 seconds. If the late rounds came independently of each other, a test of two seconds would show none with a probability of 79%. In our recording they came in groups of 2 and 5, so 93% of all windows of two seconds show none. A group is also worse for a controller than the same number of single late rounds.

RULE OF THREE: if n rounds were all in time, the true rate of late rounds can still be about 3/n. To say "fewer than one in a million" you need three million rounds in time, 50 minutes at 1,000 per second.

WHY NOT ZERO? Some parts of the ordinary kernel cannot be interrupted. And this server is a virtual machine: its host can take the processor away at any moment. No program inside can prevent that. So never close a balance loop in a data centre.`,
  );
  await fig(s, G + 'D4_part1_topic4_timer.gif', 'Animation: two histograms of delays grow; the ordinary program has 1,285 delays above one millisecond, the one with high priority 7', {
    key: 'For a promise we need a system that was built for it.',
    src: 'Own measurement: shared server, virtual machine, ordinary Linux kernel, one run of 60 s each.',
  });
  D.deeper(s, 'D4.G10', 'What a test can prove');

  s = D.slide(
    'Text top',
    'Where do the milliseconds go?',
    ['A control loop is usually late because it **waits**.'],
    `CAUSES AND WHAT HELPS (2 min)
Show the left column first and let the students guess the right one.

LOG FILE: a line of text usually takes microseconds. Sometimes the memory card tidies up, and it takes a tenth of a second or more. Put the text into a queue; another task writes it. If the queue is full, throw text away, never wait.
MEMORY: asking the system for new memory is usually fast and sometimes slow. In Python and Java the system decides when it cleans up.
LOCK: a lock protects data that two tasks share. Whoever comes second waits. The Mars probe comes in a few minutes.
OTHER PROGRAMS: priorities, and a processor core of its own for the loop.
HEAT: the chip slows down to protect itself, usually after some minutes, never in the short test. A Raspberry Pi does this from about 80 degrees Celsius.
RADIO: a message can need a tenth of a second or never arrive.

HOW DO YOU FIND OUT WHICH ONE IT WAS? Note the time at the start and the end of every round in memory. After the test look at the ten worst rounds.

The times are typical orders of magnitude, not measurements of one system.`,
  );
  D.table(
    s,
    [
      ['In the loop', 'Usually', 'Sometimes', 'Better'],
      ['**Write a log file**', '0.01 ms', '100 ms', 'Hand the text to another task'],
      ['**Get new memory**', '0.001 ms', 'several ms', 'Reserve it before the start'],
      ['**Wait for a lock**', '0', 'until the other is ready', 'Hold locks for a short time'],
      ['**Other programs**', '0', 'several ms', 'High priority, a core of its own'],
      ['**The chip is hot**', 'full speed', 'slower for minutes', 'Cooling, long tests'],
      ['**Message by radio**', '5 ms', '100 ms, or never', 'Do not wait for it'],
    ],
    { x: 0.6, y: 1.95, w: 12.13, colW: [2.8, 1.7, 3.5, 4.13], fs: 18, rowH: [0.48, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53] },
  );
  key(s, '**Never wait in a fast loop.**', 0.6, 5.85, 12.13, 0.75, 22);
  src(s, `Typical orders of magnitude, not one measured system. Heat: ${cites('rpi_thermal')}.`);

  s = D.slide(
    'Text left',
    'Three jobs, one processor: one after the other',
    [
      'A small computer has three jobs. **Wheels:** 1 ms of work every 5 ms. **Balance:** 2 ms every 10 ms. **Camera:** 14 ms every 40 ms.',
      'Together they need only 75% of the time. Is everybody in time?',
      'One after the other: **no**. While the camera works for 14 ms, the wheels should run three times. They wait.',
      'In 80 ms, 8 deadlines are missed.',
    ],
    `ONE AFTER THE OTHER (2 min)
The same animation is on the next slide. Here look only at the upper half. Stop it, if you like, when the first orange cross appears.

An exact calculation in steps of 0.05 ms. The deadline of each job is the start of its next round. The wheels miss 6 of 16 deadlines, the balance 2 of 8. The camera is always in time (17 ms).

"WHEELS" is the loop that keeps the speed of the wheels, 200 times per second. The current of the motor (20,000 per second) runs on a chip of its own and is not in this picture.

Ask: "The processor sleeps for a quarter of the time. How can somebody be late?" Because the free time comes at the wrong moment.

Ask: "What would you change, without a faster processor?" Collect ideas: cut the camera job into pieces, or let the others interrupt it.`,
  );
  await fig(s, G + 'D4_part1_topic4_three_jobs.gif', 'Animation: time lines of three jobs; one after the other misses 8 deadlines, with interruptions none is missed', {
    cap: 'Look at the upper half first. Orange crosses are missed deadlines.',
  });

  s = D.slide(
    'Text left',
    'The urgent job may interrupt',
    [
      'Now look at the lower half. The job that runs more often may **interrupt** the others. The camera is cut into pieces and continues later.',
      'The camera is ready after 25 ms instead of 17. But **no deadline is missed**, with the same processor and the same work.',
      'A **real-time operating system** does this: it lets the ready task with the highest priority run.',
      'Three of them for microcontrollers: **FreeRTOS, Zephyr, NuttX**.',
    ],
    `PRIORITIES (3 min)
Longest answer times: wheels 1 ms, balance 3 ms, camera 25 ms.

"More often means more urgent" is called rate-monotonic. Liu and Layland proved in 1973: if priorities are fixed and the deadline of each job is its next start, no other fixed order can do better.

A REAL-TIME OPERATING SYSTEM (RTOS) for a microcontroller is small, some ten kilobytes. It keeps a list of tasks with priorities and changes between them within microseconds. There is no window and no update in the background. micro-ROS runs on such systems (C1).

DEMONSTRATION: one student reads a text aloud (camera). Whenever you raise your hand, he stops, says "wheels", and continues at exactly the same place. The text takes longer, but every "wheels" comes at once. What did the student have to remember? His place in the text. A computer does the same: it saves the state of the interrupted task.

A COOKING PICTURE: you cut vegetables, a long job. When the milk boils over, you interrupt. The vegetables wait without harm.`,
  );
  await fig(s, G + 'D4_part1_topic4_three_jobs.gif', 'Animation: time lines of three jobs; one after the other misses 8 deadlines, with interruptions none is missed', {
    cap: 'Below, the frequent job has the higher priority.',
    src: `${cites('liu1973', 'zephyr_sched', 'freertos')}. Own calculation.`,
  });

  s = D.slide(
    'Text top',
    'Will everybody be in time? Add up the shares',
    ['Before we build it, we can check it. Each job needs a **share** of the processor: its work divided by its period, the time from one planned start to the next. For three jobs with priorities, up to about **78%** (exactly: 77.97%) is always safe.'],
    `THE QUICK TEST (2 min)
Liu and Layland, 1973: if the sum of the shares is not larger than a certain limit, all deadlines are kept, whatever the start times are. The limit is 100% for one job, 82.8% for two, 77.9% for three, 75.6% for four, and 69.3% for very many (all rounded down, because just above the limit a job can be late). D4.G8 shows where these numbers come from.

IT HOLDS IF the jobs do not wait for each other, if the urgent one may interrupt at any time, if the more frequent one has the higher priority, and if each job must be ready before its own next start.

READ THE FORMULA: on the left the work of each job divided by its period, on the right the limit for three jobs. 1/5 + 2/10 + 14/40 = 0.20 + 0.20 + 0.35 = 0.75.

If the sum is larger than the limit but below 100%, the test says nothing. It may still work. Then we need the exact test of the next slide.

TAKE THE LONGEST TIME that the work can need, not the average. For a simple program on a microcontroller it can be calculated. On a large processor it is difficult; engineers measure it and add a reserve.

Ask: "Why is it not 100%?" Because a job can become ready at a bad moment, when the others have just started.`,
  );
  D.card(s, 0.6, 2.35, 12.13, 1.5);
  D.eq(s, 'D4_part1_eq_u', 0.8, 2.35, { fs: 26, w: 11.7, h: 1.5 });
  [
    ['Wheels', '1 of 5 ms', '20%', X.A],
    ['Balance', '2 of 10 ms', '20%', X.P],
    ['Camera', '14 of 40 ms', '35%', X.S],
    ['Together', 'below 77.9%: safe', '75%', HX.k],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 4.05, 2.89, 1.55);
    D.dot(s, x + 0.2, 4.25, 0.28, r[3], '', { fs: 10 });
    D.txt(s, r[0], { x: x + 0.6, y: 4.17, w: 2.2, h: 0.45, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.2, y: 4.6, w: 1.25, h: 0.85, fontSize: 30, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 1.42, y: 4.6, w: 1.4, h: 0.85, fontSize: 16, color: X.G, valign: 'middle' });
  });
  key(s, 'Above this limit the jobs **may** still be in time: see the next slide. Above 100% nothing helps.', 0.6, 5.75, 12.13, 0.8, 19);
  src(s, `${cites('liu1973')}. In the formula: work of each job (longest case) divided by its period.`);
  D.deeper(s, 'D4.G8', 'Where 78% comes from');

  s = D.slide(
    'Text left',
    'How late can the camera be at worst?',
    [
      'The worst moment for the camera is when **all three jobs become ready together**.',
      'Until it is ready, more urgent jobs go first eight times: 5 times the wheels (1 ms each) and 3 times the balance (2 ms each).',
      'It is ready after **25 ms**. The next picture comes after 40 ms, so the camera is in time.',
      'The longer the camera job, the more of them go first.',
    ],
    `THE EXACT TEST (3 min)
Count the pieces in the picture. The wheels become ready at 0, 5, 10, 15 and 20 ms: five times before the camera is finished. The balance becomes ready at 0, 10 and 20: three times. Two of these eight jobs run before the camera begins. The other six interrupt it four times: at 5 and 15 ms the wheels alone, at 10 and 20 ms the wheels and the balance.

HOW DO WE KNOW HOW MANY JOBS GO FIRST BEFORE WE KNOW THE RESULT? We try. Start with 14 ms: the wheels come 3 times, the balance 2 times, that makes 21. In 21 ms they come 5 and 3 times, that makes 25. In 25 ms again 5 and 3 times. The number no longer changes. This is the longest answer time. D4.G8 has the formula. A3 used a similar calculation for messages on a CAN bus.

A BETTER CAMERA NETWORK: it needs 18 instead of 14 ms. The shares add up to 85%, above 78. The exact test: 18, 26, 30, 30. The camera is ready after 30 ms: in time. With 24 ms it would need exactly 40, with 25 ms it is late.

Ask: "What happens if a fourth job with 2 ms every 20 ms is added?" 0.85 in total. Camera: 14 + 5 + 6 + 2 x 2 = 29 at first, then with 6 rounds of the wheels 30, stays at 30. In time.`,
  );
  await fig(s, A + 'D4_part1_topic4_camera_worst.png', 'Time line: all three jobs become ready together; eight more urgent jobs go first, and the camera is ready after 25 milliseconds');
  [
    ['14 ms', 'its own work', X.S],
    ['+ 5 ms', 'wheels, 5 × 1', X.A],
    ['+ 6 ms', 'balance, 3 × 2', DAMB],
    ['25 ms', 'ready, at worst', X.INK],
  ].forEach((q, n) => big(s, 5.7 + n * 1.79, 4.25, 1.66, q[0], q[1], q[2], 1.05));
  key(s, 'This is a **proof**. It holds for every day, if the work times are right.', 5.7, 5.5, 7.03, 0.95);
  D.deeper(s, 'D4.G8', 'The exact test');

  s = D.slide(
    'Text left',
    'Linux can be punctual, too',
    [
      'Ordinary Linux gives all programs a **fair** share. Some of its own work cannot be interrupted.',
      'With **PREEMPT_RT** the most urgent task may interrupt almost everywhere.',
      'It was an extra for about twenty years. Since version 6.12 (November 2024) it is part of the official Linux.',
      'Your program still needs a **priority**.',
    ],
    `REAL-TIME LINUX (2 min)
THE DRAWING: the urgent task becomes ready while the kernel, the central part of Linux, works for somebody else, for example for the network card. In the ordinary kernel it has to wait until this work is finished. With PREEMPT_RT the kernel work is interrupted. The lengths are invented.

WHAT IS CHANGED: most locks inside the kernel can be interrupted, and the work for devices runs in ordinary tasks with priorities. A few short parts stay uninterruptible. The scheduler for ordinary programs is not changed, so an ordinary program still gets no promise.

IT IS A BUILD OPTION: the kernel must be compiled with it, or you install a package that has it.

WHERE IT IS USED: many robot arms and walking robots are driven from a PC or a small Linux computer with this kernel, at 250 to 1,000 rounds per second. Motor currents (20,000 per second) stay on the microcontroller.

COMPUTERS FOR ROBOTS often offer such a kernel as an option. Look it up for your board.`,
  );
  [
    ['Ordinary kernel', 1.35, 4.3, X.A, 'The urgent task waits.'],
    ['Kernel with PREEMPT_RT', 3.85, 1.95, HX.k, 'The urgent task starts almost at once.'],
  ].forEach((r, i) => {
    const y = r[1],
      x0 = 6.0,
      ready = x0 + 1.75;
    D.card(s, 5.7, y, 7.03, 2.35);
    D.txt(s, r[0], { x: 5.95, y: y + 0.1, w: 3.6, h: 0.45, fontSize: 19, bold: true });
    D.txt(s, r[4], { x: 9.0, y: y + 0.1, w: 3.55, h: 0.45, fontSize: 16, bold: true, color: r[3], align: 'right', valign: 'middle' });
    const seg = (a, w, col, t, row) =>
      s.addText(t, { shape: S.rect, x: x0 + a, y: y + 0.75 + row * 0.62, w, h: 0.5, fill: { color: col }, color: X.W, fontSize: 15, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: t || 'work' });
    if (i === 0) {
      seg(0, 4.15, X.G, '', 1);
      D.txt(s, 'kernel work for a device', { x: x0 + 1.95, y: y + 1.37, w: 2.15, h: 0.5, fontSize: 15, bold: true, color: X.W, valign: 'middle' });
      seg(4.2, 1.5, X.T, 'urgent task', 0);
    } else {
      seg(0, 1.85, X.G, 'kernel work', 1);
      seg(1.9, 1.5, X.T, 'urgent task', 0);
      seg(3.45, 2.3, X.G, 'kernel work', 1);
    }
    D.line(s, ready, y + 0.62, ready, y + 1.98, { w: 2.5, color: X.INK, dash: 'dash' });
    D.txt(s, 'urgent task is ready', { x: ready - 1.0, y: y + 1.97, w: 2.6, h: 0.32, fontSize: 14, color: X.INK });
  });
  D.txt(s, 'A drawing with invented lengths.', { x: 5.7, y: 6.22, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  src(s, `${cites('linux612', 'rudra2024', 'linux_rt_theory')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G10', 'Real-time Linux');

  s = D.slide(
    'Text left',
    'Kernel and priority: you need both',
    [
      'A study of 2026 measured a Raspberry Pi 5 under heavy load. A flight control loop must run every **4 ms**.',
      'An ordinary program was about 9 ms late at worst, with **both** kernels.',
      'With a real-time priority the worst delay was 1.8 ms on the ordinary kernel and **0.2 ms** with PREEMPT_RT.',
      'The third way: the program tells Linux its period and its work, and Linux plans with the deadline.',
    ],
    `MEASURED VALUES FROM A PUBLISHED STUDY (2 min)
Giacomossi and others, 2026 (we read the preprint; the conference paper has another title). Raspberry Pi 5, processor fixed at 2.4 GHz, Ubuntu 24.04, kernel 6.8 as the ordinary and as the real-time version. The load came from a stress program. 10,000 rounds for each setting, 250 rounds per second, that is 40 seconds.

WORST DELAY in ms, ordinary / PREEMPT_RT:
ordinary program 8.6 / 9.0; real-time priority (SCHED_FIFO 99) 1.85 / 0.22; deadline scheduler (SCHED_DEADLINE) 0.44 / 0.20.

READ IT: start at 8.6 ms, the ordinary program on the ordinary kernel. The new kernel alone did not help it (9.0). The priority alone brings 1.85. Both together bring 0.22, about 38 times less than at the start.

LIMITS OF THE STUDY: 10,000 rounds are 40 seconds, and a longer test can show a larger worst case. The rule of three helps only where no round was too late, and only if the rounds do not depend on each other. Then fewer than about 3 of 10,000 rounds are too late. Reading sensors and driving motors was not included.

A WARNING: with the highest priority an endless loop in your program can block the whole computer. Keep a watchdog, and keep a second connection open while you test.`,
  );
  bars(s, {
    series: [
      { name: 'ordinary kernel', labels: ['Ordinary program', 'Real-time priority', 'With deadline'], values: [8.626, 1.848, 0.443] },
      { name: 'PREEMPT_RT kernel', labels: ['Ordinary program', 'Real-time priority', 'With deadline'], values: [9.015, 0.224, 0.197] },
    ],
    x: 5.7, y: 1.35, w: 7.03, h: 4.2, cols: [HX.g, HX.s], hi: 10.5, fmt: '0.0', lf: 19, cf: 17, gap: 50,
    title: 'Worst delay in milliseconds, Raspberry Pi 5 under load',
    alt: 'Column chart: ordinary program 8.6 and 9.0 ms, real-time priority 1.8 and 0.2 ms, deadline scheduler 0.4 and 0.2 ms',
  });
  key(s, 'From 8.6 to 0.2 ms: the kernel **and** the priority.', 5.7, 5.7, 7.03, 0.75);
  src(s, `${cites('giacomossi2026pre')}, Table 4: stressed system, 10,000 rounds each.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G10', 'The whole table');

  s = D.slide(
    'Text left',
    'The key that restarted a spacecraft',
    [
      'July 1997, Mars. The probe Pathfinder has landed, and its computer restarts again and again.',
      'The task for the **weather** has a low priority. It holds a key: only one task at a time may use the shared data.',
      'A very urgent task needs the key and waits. Then tasks with a middle priority start, in our drawing the **radio**, and interrupt the weather task.',
      'Now the urgent task waits for the radio, although the radio does not need the key.',
    ],
    `PRIORITY INVERSION (2 min)
A true story. Mike Jones made it known in 1997 after a talk by David Wilner, whose company had made the operating system. A few days later Glenn Reeves, who had led the software team of the probe, corrected some details. We follow Reeves.

THE TASKS: the one that hands out the data of the information bus (urgent), several tasks of middle priority (the drawing shows one, the radio), the collection of weather data (low). The key is a lock (mutex, for "mutual exclusion"): it protects shared data, so that no task reads them half written.

THE ANIMATION is a sketch with invented times and the correct logic. Look at the upper half. Another task checks in every round whether the bus task has finished. If not, it restarts the computer. In our drawing this check is called watchdog. It did what it was built for.

NAME: priority inversion. The middle one wins against the high one.

DEMONSTRATION with three students and one pen: one writes slowly with the only pen (low), the second needs the pen for something urgent (high), the third one asks the first to tell a long story (middle).

Ask: "How would you repair it, from Earth?"`,
  );
  await D.fit(s, G + 'D4_part1_topic4_key.gif', 5.7, 1.35, 7.03, 4.88, 'Animation: time lines of three tasks; without inheritance the high-priority task waits until the watchdog restarts the computer, with inheritance it finishes in time');
  src(s, `${cites('jones1997', 'reeves1997')}. The times in the animation are invented.`, 5.7, 6.45, 7.03);
  D.deeper(s, 'D4.G9', 'Locks and priorities');

  s = D.slide(
    'Text left',
    'The repair: borrow the priority',
    [
      'The repair was one setting: whoever holds the key **borrows the priority** of the one who waits for it.',
      'Look at the lower half. The weather task cannot be interrupted by the radio now. It finishes quickly, returns the key, and the bus task is in time.',
      'The team had seen this restart before the landing, but could not make it happen again. After it came on Mars, they repeated the same work in the laboratory and had it in less than 18 hours.',
    ],
    `PRIORITY INHERITANCE (2 min)
The setting existed in the operating system, but it was switched off for this kind of lock. It was one value for all locks of this kind. So the team first tested on Earth whether anything else changed. Then they sent the change to Mars, and the restarts stopped.

WHY WAS IT NOT FOUND EARLIER? It needed weather data and much work of middle priority at the same time. On Mars there were more data than anybody had expected and tested (Reeves).

COMPARE WITH OUR ROBOT: it survived four pauses, and in the fifth one it fell. A rare restart that cannot be repeated is a message. Write it down and look for it.

WHAT YOU CAN DO IN YOUR CODE: locks of Linux (pthread mutex) have an option for it, PTHREAD_PRIO_INHERIT. In a small real-time system use a "mutex", not a "binary semaphore": in FreeRTOS only the mutex lends its priority.
Even better: hold a lock only for a few copied numbers, or do without it.

Ask: "Why did the watchdog help and harm at the same time?" It brought the probe back to a known state. The data that were already collected stayed in the memory, but the rest of the work of that day had to wait until the next day.`,
  );
  await D.fit(s, G + 'D4_part1_topic4_key.gif', 5.7, 1.35, 7.03, 4.88, 'Animation: time lines of three tasks; without inheritance the high-priority task waits until the watchdog restarts the computer, with inheritance it finishes in time');
  src(s, `${cites('reeves1997', 'sha1990')}. The times in the animation are invented.`, 5.7, 6.45, 7.03);
  D.deeper(s, 'D4.G9', 'Inheritance and ceiling');

  s = D.slide(
    'Text left',
    'Say when, not how long',
    [
      'A loop should run every 2 ms. Each round has 0.5 ms of work.',
      '**sleep(2 ms)** after the work gives a round every 2.5 ms: 400 per second, not 500. And the rate changes with the work.',
      'Better: note the **next appointment** and sleep until then. A late round does not move the following ones.',
      'On our laptop we counted 288 to 293 rounds per second with sleep, and 500 with appointments.',
    ],
    `APPOINTMENTS (2 min)
THE PICTURE: above, each round starts later than planned, by 0.5, 1, 1.5 ms and so on. Below, every round starts on the grid.

MEASURED on a laptop (Apple M5 Pro, macOS, Python), several runs of 4 seconds: 288, 289 and 293 rounds per second with sleep, 499.9 with appointments. The calculation says 400 at best. The rest is lost because the system wakes the program a little late each time. With appointments these delays do not add up. An earlier run gave 333; the number depends on what else the computer does.

WHY IT MATTERS: a controller calculates with a time step. If it believes in 2 ms and the real step is 2.5 ms, every sum over time is 20% too small, and every rate of change 25% too large. A2 showed what wrong time steps do.

PICTURE: "Come again two hours after you have finished" or "Come at 10, 12 and 14 o'clock".`,
  );
  await fig(s, A + 'D4_part1_topic4_sleep.png', 'Two time lines of 10 milliseconds: with sleep only four rounds fit and each starts later; with appointments five rounds start every 2 milliseconds', {
    key: 'Appointments keep the clock. Pauses add up every delay.',
    src: 'Own measurement: Apple M5 Pro, macOS, Python; a laptop is no real-time system.',
  });

  s = D.slide(
    'Text left',
    'A punctual loop in Python',
    [
      '**next_time** is the appointment, on a clock that never jumps.',
      'After waking up, the loop asks: how late am I? It **skips** and **counts** the rounds that are over. It does not hurry.',
      'Too many lost? Then the robot goes into its safe state, **before** the next command.',
      'The controller gets the time that has really passed.',
      'For 100 rounds per second Python is often enough. For 1,000 rounds use C or C++. Measure it.',
    ],
    `A LOOP IN PYTHON (2 min)
Go through the code line by line.

os.sched_setscheduler with SCHED_FIFO and 80: this program runs before all ordinary programs. The function exists only on Linux, and the user needs the right to use it (an administrator, or a limit "rtprio" set for this user). If the loop never sleeps, it can block the computer. So test it with a second connection open.

time.monotonic is a clock that never jumps. The time of day can jump when the computer sets its clock (C1).

LOOK AT THE CLOCK AFTER THE SLEEP, not before it: the system can also wake the program too late. missed is the number of rounds that are over. It is rounded, so a round that starts more than half a period late counts as lost. The appointment moves by whole periods and stays on the grid.

FIRST THE QUESTION, THEN THE COMMAND. If too many rounds are lost, safe_state() comes before control_step(). In the other order a robot that is already falling would first get one more ordinary command. MAX_LOST is not in the listing: there is no number that fits every robot. The next slide says how to find it.

MISSED COUNTS ONE GAP. Many small gaps are bad, too: watch lost over the last seconds as well. A start that is less than half a period late is not counted here; D4.G11 measures it.

THE FIRST TEST of such a loop on a real robot: on a stand, the wheels free in the air, nobody's hands near them, and one person at the switch that cuts the power.

now - last is the time between two rounds. Normally it is PERIOD. After a pause it is longer, and a controller that adds up or compares values must know that.

max(0, ...) is needed because a negative time is an error for sleep.

IS PYTHON A GOOD IDEA? For 50 to 100 rounds per second usually yes, as in our exercise. For 1,000 the cleaning of the memory and the interpreter add delays. ros2_control does such a loop for you in C++ (C1).`,
  );
  D.code(
    s,
    `import os, time
# real-time priority: Linux only
os.sched_setscheduler(0, os.SCHED_FIFO,
                      os.sched_param(80))
PERIOD, lost = 0.002, 0
last = next_time = time.monotonic()
while running:
    next_time += PERIOD      # the appointment
    time.sleep(max(0, next_time - time.monotonic()))
    now = time.monotonic()   # awake: how late?
    missed = round((now - next_time) / PERIOD)
    next_time += missed * PERIOD   # skip
    lost += missed                 # and count
    if missed > MAX_LOST:  # before any command
        safe_state(); break
    control_step(now - last)
    last = now`,
    5.7, 1.35, 7.03, 4.55, 15,
  );
  key(s, 'A loop that does not know that it is late cannot react.', 5.7, 6.0, 7.03, 0.6);
  D.deeper(s, 'D4.G11', 'The same loop in C');

  s = D.slide(
    'Title only',
    'Late anyway? The plan is made before',
    null,
    `WHAT TO DO WHEN IT HAPPENS (2 min)
No system is always in time. So the robot needs a plan for every number of lost rounds.

ONE LATE ROUND: keep the last command, and do not run two rounds quickly after each other.

SEVERAL IN A ROW: the physics gives the size of the limit. Our robot tips in a few tenths of a second. An arm has a point of no return, behind which its motor is too weak (A6.5). A robot that leans too far has one, too. In the simulation pauses of 80 ms made the robot fall in 8 of 20 runs, so the limit must be clearly below that.

WE GIVE NO NUMBER ON PURPOSE. With pauses of 50 ms our robot stood, but in one run for each setting. That does not show that 50 ms are safe. The limit comes from many tests with pauses at the worst moments: first in the simulation, then with a robot that is held by something that catches it.

SILENCE: the program that is late cannot notice it itself if it hangs. Therefore another computer watches: the microcontroller of the wheels waits for a new command. If none comes for a fixed time, it goes into its safe state. C6 calls this heartbeat and timeout.

WHAT IS THE SAFE STATE of a robot on two wheels? Not "motors off", because then it falls. Ask the class. Possible answers: the small computer keeps the balance alone and stands; or side supports fold out.

THE COUNT goes into the log. A robot whose number of late rounds grows from week to week tells you that something has changed.`,
  );
  rows(
    s,
    [
      ['One late round', 'Keep the last command. Go on with the **next** appointment, do not hurry through the missed ones.', X.S],
      ['Several in a row', 'Go into a safe state **before** the next command. How many are too many? Only tests with pauses at the worst moment can say.', DAMB],
      ['Silence', 'A **second** computer notices it, for example the one at the wheels, and goes into a safe state.', X.A],
      ['Afterwards', 'Count and store every late round. If the number grows from week to week, something has changed.', X.T],
    ],
    0.6, 1.35, 12.13, 1.02, 0.13, 2.9, { f1: 21, f2: 19 },
  );
  key(s, 'For our robot “motors off” is no safe state, because it would fall. The small computer must keep the balance alone.', 0.6, 5.98, 12.13, 0.65, 18);

  // ════════════════════════════════════════════════ EXERCISE AND WRAP-UP
  D.section('This week in simulation', '');

  s = D.slide(
    'Text left',
    'This week in simulation: a small brain',
    [
      '**Guess first,** because the first run starts by itself. A robot on two wheels carries a cup. A network with **336 weights** keeps it upright. In 42 seconds it is pushed eight times. Does it still stand at the end? How far does it lean at most: about 5°, 15° or 45°?',
      '**1.** Then open **small_brain.wbt** in Webots. The control panel opens in your browser.',
      '**2.** Open an experiment, guess again, and press **Run**.',
      'Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the first run of experiment 1: weights with 32 bits, 2 ms for each decision. So collect the guesses first, and do not tell the result. "Fallen" means a lean of more than 57 degrees. Folder of the exercise: D4_1_small_brain (as a zip file: unzip it first), world worlds/small_brain.wbt. The network decides 100 times per second, and the robot drives between two flags.

The animation is a recording with weights of 4 bits, after the first push. On the left of the board: how far the robot leans over time. On the right: the weights of the middle layer as colours.

THE NETWORK has three layers with 16, 16 and 1 neurons and four inputs: lean, speed of leaning, place (0 at the goal, at most 0.8 m to each side), and the speed that the wheels were told. It was trained to imitate an optimal controller (distillation, the teacher is a formula).

THE ORDER OF EVENTS: the pushes always come at the same moments. The pauses of the computer and the errors of the sensors come from random numbers, and with the same settings they are the same in every run (SEED = 1). So two people with the same settings see almost the same result. At the border between standing and falling another computer can decide differently.

TIME NEEDED: about 45 minutes for all experiments. One run is 42 seconds of simulated time, less if the simulation runs faster.

WITHOUT TIME show two runs: 3 bits for the weights, and then 32 bits with pauses of 120 ms.`,
  );
  await fig(s, G + 'D4_part1_slide37_simulation_ex1.gif', 'Recording: a balancing robot with a cup drives to a flag, above it the lean over time and the weights as colours', {
    cap: 'A run with 4 bits for each weight, after the first push',
    key: 'Two questions: **How few bits** are enough? **How late** may the answers come?',
    src: 'Own simulation in Webots R2027a.',
  });

  // FIGURE D4_part1_exercise_panel_first.png | D4/D4_shared_panel_pictures.py D4_1
  s = D.slide(
    'Text left',
    'The control panel: guess first, then press Run',
    [
      '**1.** Open an experiment and choose what you expect.',
      '**2.** Press **Run**. The panel draws two curves: how far the robot leans, with the pushes, and how old the command of the wheels is.',
      '**3.** Every run becomes a line of a table. You can lay the curves of old runs behind the new one.',
      'The sliders have the same names as the numbers in **small_brain.py**.',
    ],
    `THE CONTROL PANEL (1 min)
Show it once live: open experiment 1, choose an answer, press Run for "As delivered".

IF THE PANEL DOES NOT OPEN, copy the address behind "Control panel:" from the Webots console into the browser.

THE LETTERS A to F on the buttons are those of the next slides. Experiment 1 has A, B and C, experiment 4 has D and E, experiment 5 has F. Experiment 6 repeats one test with other random numbers. Number 7 is a task for the program: every neuron gets its own ruler.

FAST, at the top of the panel, runs the simulation as quickly as the computer can.

WITHOUT THE PANEL: change the values at the top of small_brain.py, save the file, reload the world.`,
  );
  await D.fit(s, A + 'D4_part1_exercise_panel_first.png', 5.7, 1.3, 7.03, 5.35, 'Control panel in the browser: experiment 1 asks with how many bits the robot falls, offers four answers and has four Run buttons');

  s = D.slide(
    'Title only',
    'The numbers that you may change',
    null,
    `SETTINGS (2 min)
The names are the same in the control panel and in the program small_brain.py.

WEIGHT_BITS and VALUE_BITS belong to D4.2. "Values" are the numbers that go into a layer: the four inputs and the values between the layers.
RANGE is the length of the ruler for the values: 1 means up to the largest value that was seen before, 2 means twice as long, 0.5 cuts off everything above the half.
LOOP_MS, CALCULATION_MS, PAUSE_MS and PAUSE_EVERY belong to D4.4.

STEPS OF 2 MS: the simulation moves in steps of 2 ms. So use even numbers for LOOP_MS, CALCULATION_MS and PAUSE_MS. An odd one works like the next even one. PAUSE_EVERY counts in seconds, and there 1.5 is fine, too.

SEED is the eighth number: it gives other moments of the pauses and other small errors of the sensors.

HOW THE SLOW COMPUTER WORKS in the exercise: the program reads the sensors, calculates, and waits with the result until the calculation time is over. Until then the wheels keep the last command.

THE FIRST RUN has these values. Let the students read the largest lean from their own run, and do not tell it before (we measured 16 degrees). All later results are compared with this baseline.`,
  );
  D.table(
    s,
    [
      ['Name', 'Meaning', 'At the start'],
      ['**WEIGHT_BITS**', 'Bits for each weight', '32'],
      ['**VALUE_BITS**', 'Bits for each value that goes into a layer', '32'],
      ['**RANGE**', 'Length of the ruler for the values (2 = twice as long)', '1'],
      ['**LOOP_MS**', 'A new decision every ... milliseconds', '10'],
      ['**CALCULATION_MS**', 'Time that one decision needs', '2'],
      ['**PAUSE_MS**, **PAUSE_EVERY**', 'Sometimes the computer is busy: so many milliseconds, on average every ... seconds', '0 and 1'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 7.2, 1.73], fs: 20, rowH: [0.52, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'The first run has these values. Write down its largest lean: this is your **baseline**.', 0.6, 5.85, 12.13, 0.8, 20);

  s = D.slide(
    'Title only',
    'Guess first: stands or falls?',
    null,
    `PREDICTIONS (2 min)
The first run has shown the baseline. Now every student writes six guesses on paper, before the next runs: "stands calmly", "stands, but nervous" or "falls". Then the runs. The next slides show our results; keep them for the next lesson if you can.

THE ERRORS are those of the 336 weights of this robot: root of the mean square of the rounding errors, divided by the same value of the weights. Each of the three layers has its own ruler. They are smaller than on the slide "One bit less", because that was another network.

HINTS if the class needs them: A to C belong to the ruler. For D to F think of the train at 8:00.

The first four use one changed number each. Put it back before you try the next one.

FAST STUDENTS: find the largest PAUSE_MS with which the robot still stands. Then change the time between the pauses and look again. The result has something to do with luck.`,
  );
  D.table(
    s,
    [
      ['', 'Change', 'What it does', 'Your guess'],
      ['**A**', 'Weights with 5 bits', 'Typical error of the weights: 6%', '?'],
      ['**B**', 'Weights with 4 bits', 'Typical error 12%', '?'],
      ['**C**', 'Weights with 3 bits', 'Typical error 30%, and 157 of 336 weights become zero', '?'],
      ['**D**', 'Calculation always 16 ms', 'Average 16 ms, worst 16 ms', '?'],
      ['**E**', 'Calculation always 26 ms', 'Average 26 ms, worst 26 ms', '?'],
      ['**F**', '2 ms, with pauses of 120 ms', 'Average 4 ms, worst 122 ms', '?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 4.3, 5.03, 2.0], fs: 20, rowH: [0.52, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  D.txt(s, 'Compare with your first run. Write down for each line: stands calmly, stands but nervous, or falls.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 19, bold: true });

  s = D.slide(
    'Title only',
    'Our results: bits and ruler',
    null,
    `RESULTS, FIRST PART (2 min)
Measured in Webots R2027a on a laptop: 42 seconds, eight pushes with 53 newtons for 0.03 seconds at the height of the tray. Every line is one run; on the same computer the simulation repeats it exactly.

BITS FOR THE WEIGHTS: 8, 6 and 5 bits behave like 32 (average lean 3.1 degrees, largest 16). 4 bits: 30 degrees. 3 bits: falls after 9.1 s. 2 bits: after 3.3 s.
336 weights with 4 bits are 168 bytes, about as long as one short text message. (Packed; the 33 offsets of the neurons come on top. The exercise calculates with ordinary numbers in Python and only rounds them.)

WEIGHTS AND VALUES: both with 8 bits as before; both 5: 17 degrees; both 4: 23 degrees; both 3: falls after 4.4 s.

RULER with 8 bits: 16 times too long 19 degrees; four times too short: falls after 8.9 s, because the large values are cut off.
RULER with 4 bits: twice too long it falls, too, but as delivered (SEED = 1) only after 40.7 s, almost at the end. With 20 other values of SEED it fell every time, after 3.7 to 29.0 s. A test of 30 seconds would have shown a robot that stands. With a ruler of the right length it never fell in 20 runs. Four times too long: falls after 9.7 s.

Ask: "Why does a ruler that is too short hurt more than one that is too long, with 8 bits?" The large values are the ones that are needed after a push.`,
  );
  D.table(
    s,
    [
      ['Change', 'Largest lean', 'Result'],
      ['As delivered', '16°', 'stands'],
      ['**A** Weights with 8, 6 or 5 bits', '16°', 'stands as before'],
      ['**B** Weights with 4 bits', '30°', 'stands, but nervous'],
      ['**C** Weights with 3 bits', '', '**falls after 9 s**'],
      ['All with 8 bits, ruler 16 times too long', '19°', 'stands'],
      ['All with 8 bits, ruler 4 times too short', '', '**falls after 9 s**'],
    ],
    { x: 0.6, y: 1.35, w: 7.6, colW: [4.0, 1.5, 2.1], fs: 17, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  big(s, 8.45, 1.35, 4.28, '168 bytes', 'are enough for all weights: 336 weights with 4 bits', X.T, 1.45);
  key(s, 'With 8 bits the ruler may be much too long. It must not be too short, because the large values are needed after a push.', 8.45, 3.0, 4.28, 2.33, 19);
  key(s, 'From 8 down to 5 bits the robot stands as before. With 4 bits it leans twice as far, with 3 bits it falls.', 0.6, 5.7, 12.13, 0.85, 20);
  src(s, 'Own runs in Webots R2027a, 42 s each, eight pushes.');

  s = D.slide(
    'Title only',
    'Our results: late answers',
    null,
    `RESULTS, SECOND PART (2 min)
Measured in Webots R2027a on a laptop, weights with 32 bits.

CALCULATION TIME, always the same: 8 and 10 ms 17 degrees, 16 ms 21, 18 ms 25, 20 ms 31, 22 ms falls after 10.0 s, 26 ms after 4.2 s, 30 ms after 4.0 s.

TWO THINGS CHANGE AT ONCE in D and E: the answer is old, and there are fewer answers. The next decision starts only when the last one is ready: 62 per second in D, 38 in E, 100 in the baseline.

TIME BETWEEN TWO DECISIONS: up to 50 ms it stands (38 degrees), 60 ms falls after 19 s.

PAUSES about once per second: 50 ms 16 degrees, 80 ms 21, 100 ms 27, 120 ms falls after 3.7 s. The average calculation time of this run was 3.9 ms, a quarter of the computer that always needed 16 ms and stood. The first push comes at 3.0 s, a pause at 3.2 s: the robot cannot correct while it recovers.

PAUSES about every two seconds: 150 ms stands with 33 degrees, 200 ms falls after 28 s.

Ask: "150 ms every two seconds stood for 42 seconds. Is it safe?" Let the class discuss. The next slide answers.`,
  );
  D.table(
    s,
    [
      ['Change', 'Largest lean', 'Result'],
      ['**D** Calculation always 16 ms', '21°', 'stands'],
      ['Calculation always 20 ms', '31°', 'stands, barely'],
      ['**E** Calculation always 26 ms', '', '**falls after 4 s**'],
      ['Pauses of 80 ms, every second', '21°', 'stands'],
      ['**F** Pauses of 120 ms, every second', '', '**falls after 4 s**'],
      ['Pauses of 150 ms, every 2 seconds', '33°', 'stands. Is it safe?'],
    ],
    { x: 0.6, y: 1.35, w: 7.6, colW: [4.0, 1.5, 2.1], fs: 17, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  await D.fit(s, G + 'D4_part1_slide38_simulation_ex1b.gif', 8.45, 1.35, 4.28, 2.1, 'Recording: the robot with the sometimes busy computer is pushed and falls');
  D.txt(s, 'Run F at the first push', { x: 8.45, y: 3.47, w: 4.28, h: 0.32, fontSize: 14, color: X.G });
  big(s, 8.45, 3.9, 2.05, '16 ms', 'average of D: stands', X.S, 1.35);
  big(s, 10.68, 3.9, 2.05, '4 ms', 'average of F: falls', X.A, 1.35);
  key(s, 'The average did not show the problem. The worst case did: 16 ms against 122 ms.', 0.6, 5.7, 12.13, 0.85, 20);
  src(s, 'Own runs in Webots R2027a, 42 s each, eight pushes.');

  s = D.slide(
    'Text left',
    'Was it luck? Twenty runs with other pauses',
    [
      'With the same settings the pauses always come at the same moments. We repeated four settings with 20 other random orders each.',
      'Pauses of 80 ms had looked safe. In **8 of 20** runs the robot fell.',
      'Pauses of 150 ms every two seconds stood in our run. In **12 of 20** it fell.',
      'Most falls come shortly after a push: a pause interrupts the recovery.',
    ],
    `ONE RUN IS NO PROOF (2 min)
Every point is one run in Webots; its place shows when the robot fell. The vertical lines are the eight pushes. Runs without a point stood for the whole 42 seconds.

80 ms about every second: 8 of 20 fell. 120 ms every two seconds: 10. 150 ms every two seconds: 12. 120 ms every second: 16.

THE OTHER RANDOM NUMBERS change the pauses and the small errors of the sensors. The pauses decide: without pauses the robot stood in all 20 runs, with a largest lean of 16 degrees each time.

A PAUSE does not have to begin during the push. The robot needs about a second to recover, and it cannot correct while the computer is busy.

HOW EXACT IS "8 of 20"? With 20 runs the true rate can lie between about 22 and 61% (95% range). It is certainly not zero.

IF YOU WANT TO TRY: SEED in the control panel chooses other moments of the pauses. Experiment 6 does this six times. Our test program is D4_part1_webots_variants.py.

LINK TO E3 (testing) and to the Mars probe: rare faults need many runs, bad conditions on purpose, and a count.

Ask: "How would you make a test in which the fault appears quickly?" Start a pause with each push, and shortly after each push. Do this in the simulation. A real robot needs something that catches it.`,
  );
  await fig(s, A + 'D4_part1_exercise_luck.png', 'Points show when the robot fell in 80 runs with four settings; 8, 10, 12 and 16 of 20 runs ended with a fall, mostly shortly after a push', {
    key: 'One good run shows that it **can** work. It does not show that it always will.',
    src: 'Own runs in Webots R2027a, 20 random orders for each setting.',
  });

  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Let the students give an example from this lecture for each sentence.

1. Motor controller and language model: 40,000 answers against one.
2. Orin Nano and Thor: the memory decides how fast they talk. Fetching a number: 700 times the energy.
3. One detector was blind after the conversion. On the server 8 bits were faster, on the laptop slower.
4. Two travellers, two robots, one Mars probe.
5. The queue for the log file, and the next appointment instead of a pause.

BRIDGE TO PART 2: we can make one network small and one loop punctual. In part 2 the robot leaves the laboratory: it has a radio connection that sometimes fails, a chain of programs with a hidden bottleneck, and 999 brothers and sisters.`,
  );
  H.takeaway(s, [
    ['Many', 'A robot has many computers. Each loop runs on the simplest one that can do the job, and one failure does not take everything down.', X.S],
    ['Memory', 'Fetching numbers costs more than calculating with them. Small networks save space, time and energy.', X.T],
    ['Measure', 'Start with the unchanged network. Then compare number formats on the computer of your robot, with your own pictures.', HX.k],
    ['In time', 'In time means **before the deadline**, also on a bad day. It does not mean fast. Ask for the worst case; the average hides it.', X.A],
    ['Wait', 'Never wait inside a fast loop. Say when the next round starts, and count the late ones.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'computers and networks',
        ask: [
          'Why does the motor not get its 20,000 commands per second directly from the large Linux computer? Give two reasons.',
          'A language model has 3 billion weights with 4 bits. The memory delivers 102 GB per second. How many tokens per second are possible at most?',
          'The largest weight is 2.54. Write 0.50, −0.32 and 0.005 with 8 bits.',
          'After the change to 8 bits a detector no longer finds any of your objects, and there is no error message. What is a likely reason?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. Question 2 and 3 need a calculator. The answers are two slides later.`,
      },
      {
        name: 'in time',
        ask: [
          'The balance needs a new command every 10 ms. Computer A needs 2 ms on average and 90 ms at worst, computer B always 9 ms, everything included. Which one is always in time?',
          'Hard, firm or soft: the switch that turns off a battery that is too hot; one picture of a moving ball; the map of the building?',
          'Three jobs: 1 ms every 4 ms, 3 ms every 10 ms, 10 ms every 50 ms. Are they always in time if the more frequent one has the higher priority?',
          'A loop should run every 4 ms. It does 1 ms of work and then calls sleep(4 ms). How often per second does it run? How often should it run?',
        ],
        notes: `CHECK YOURSELF (3 min)
For question 7 use the quick test. For question 8 draw a time line.`,
      },
    ],
    [
      'It needs a promise every 0.05 ms, and Linux with many programs cannot give it. And the small chip still works when the large one restarts.',
      '3 billion × half a byte = 1.5 GB. 102 / 1.5 = 68 tokens per second.',
      'Scale 2.54 / 127 = 0.02. So 0.50 → 25, −0.32 → −16, 0.005 → 0.25 → 0.',
      'One ruler for all filters of a layer. The weak filters were rounded to zero.',
      'B: its worst case, 9 ms, is below 10 ms. The worst case of A lasts nine rounds.',
      'Hard, firm, soft.',
      '0.25 + 0.30 + 0.20 = 0.75, below 0.779. Yes.',
      'A round takes 1 + 4 = 5 ms or a little more: at most 200 per second. It should be 250.',
    ],
    `ANSWERS (2 min)
1 A third reason: wires. A small computer in the joint needs four, not seven for each motor.
2 In practice a program reaches a part of this limit.
4 What helps: one ruler for each filter, and a test with your own pictures after every conversion.
5 In the exercise pauses of 80 ms made the robot fall in 8 of 20 runs.
7 The exact longest times: 1, 4 and 26 ms. For the third job: 10 + 7 x 1 + 3 x 3 = 26.
8 With appointments instead of a pause: 250 per second.`,
  );

  D.terms(
    [
      ['Microcontroller', 'A chip with processor, memory and inputs that runs one program or a few small tasks.', 'D4.1'],
      ['GPU', 'Graphics processing unit: a chip with many simple calculating units that can be programmed freely.', 'D4.1'],
      ['NPU', 'Neural processing unit: a chip that calculates the long sums of networks with little energy, and little else.', 'D4.1'],
      ['Network, weight', 'A long calculation with numbers. A weight says how strongly one number counts for the next one.', 'D4.1'],
      ['Training, inference', 'Training finds good weights from examples. Inference uses them for one answer.', 'D4.1'],
      ['TOPS', 'Trillion operations per second. The highest possible speed, counted in different ways by different makers.', 'D4.1'],
      ['Token', 'A piece of a word. A language model writes one after the other.', 'D4.1'],
      ['Loop', 'A job that is repeated: measure, calculate, act.', 'D4.1'],
      ['Quantisation', 'Numbers with few bits: every value is moved to the nearest mark of a ruler.', 'D4.2'],
      ['Scale', 'The distance between two marks of the ruler. Number of the mark times scale gives the value back.', 'D4.2'],
      ['Calibration', 'Sending typical pictures through a network to find out how long the ruler for its values must be.', 'D4.2'],
      ['Filter', 'A small group of weights that looks for one pattern in a picture.', 'D4.2'],
      ['Baseline', 'The measurement of the unchanged system. All later results are compared with it.', 'D4.2'],
      ['Pruning', 'Making small weights exactly zero, or removing whole filters.', 'D4.2'],
      ['Distillation', 'A small network (pupil) learns to give the answers of a large one (teacher).', 'D4.2'],
      ['ONNX', 'An open file format for trained networks. An engine on the robot reads it and calculates.', 'D4.2'],
      ['Deadline', 'The latest moment that was agreed for an answer. Hard, firm or soft: that says what a late one costs.', 'D4.4'],
      ['Real time', 'The moment counts as much as the answer: each answer has a deadline. It does not mean fast.', 'D4.4'],
      ['Jitter', 'The variation of the time at which something happens.', 'D4.4'],
      ['Period', 'The time from one planned start of a job to the next. 100 rounds per second: 10 milliseconds.', 'D4.4'],
      ['Priority', 'A number that decides who may run first, and who may interrupt whom.', 'D4.4'],
      ['Real-time operating system', 'A small system that lets the ready task with the highest priority run. Examples: FreeRTOS, Zephyr, NuttX.', 'D4.4'],
      ['PREEMPT_RT', 'A build option of Linux: the most urgent task may interrupt almost everywhere.', 'D4.4'],
      ['Lock', 'A key for shared data: only one task at a time may use them. The others wait.', 'D4.4'],
    ],
    `Words of the lecture with a short explanation (1 min). The grey number is the topic in which the word appears first.

Use it before part 2: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Computers and energy', ids: ['nvidia_orin', 'nvidia_thor', 'rpi2026hat', 'rpi_hat2_page', 'hailo10h', 'st2024', 'stm32n6_ds', 'st_yoloxn', 'rp2040_docs', 'horowitz2014', 'jouppi2021', 'jouppi2017', 'kung1982', 'williams2009', 'sze2017'] },
      { head: 'Making a network fit', ids: ['jacob2018', 'nagel2021', 'gholami2021', 'krishnamoorthi2018', 'bengio2013', 'frantar2023', 'lin2024awq', 'han2015', 'zhou2021nm', 'hinton2015', 'bennett1948', 'onnx_about', 'onnxruntime', 'ort_quant', 'tensorrt_docs'] },
      { head: 'Being in time', ids: ['davis1995', 'liu1973', 'lehoczky1989', 'joseph1986', 'audsley1993', 'davis2007', 'sha1990', 'wilhelm2008', 'jones1997', 'reeves1997', ['giacomossi2026pre', 'arXiv names as its published form an ETFA paper with another title, doi:10.1109/ETFA68377.2026.11724768'], 'linux612', 'rudra2024', 'linux_rt_theory', 'linux_sched', 'linux_deadline', 'zephyr_sched', 'freertos', 'rpi_thermal'] },
      { head: 'To read next', ids: [['buttazzo2024', 'Chapters 1 to 4 for D4.4']] },
      { head: 'Data, networks, robot model', ids: [['yolox_github', 'Apache 2.0 licence'], 'ge2021', 'sklearn_digits', ['alpaydin1998', 'CC BY 4.0 licence; we show single digits as grey squares'], ['menagerie', 'Unitree G1, BSD 3-Clause licence; the chips were added by us']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All animations, charts and measurements that name no other source. Server: Intel Xeon 2.3 GHz, one core. Laptop: Apple M5 Pro, one core. None of them is a robot computer'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page itself. The values of the makers were read on 26 December 2026. They change quickly; look them up again before you buy something.

MEASURED FOR THIS LECTURE: speed and precision of the YOLOX networks (server and laptop), the long sums (server and laptop), the table of weights with zeros (server and laptop), the digit experiments, the punctuality of the 1,000 rounds per second (server, one run each), the loop with sleep (laptop), and all runs of the exercise (laptop).
READ IN THE PREPRINT: the values of Giacomossi and others. We did not read the conference paper that arXiv names as its published form; it has another title.
CALCULATED: the grid of calculators, the three jobs on one processor, the restart and the two balancing robots.
SKETCHED with invented times: the Mars probe, the two travellers, the drawing of the kernel.
EXAMPLES without a source: the list of 37 computers, the seven wires, the typical times in "Where do the milliseconds go?".`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D4.G1', 'Energy, TOPS and the roofline', 'Energy per operation, how full a grid is, memory or calculators'],
      ['D4.G2', 'The mathematics of the ruler', 'Scale and zero point, error, whole-number inference'],
      ['D4.G3', 'Where the ruler ends', 'Choosing the range, per layer or per filter, equalising'],
      ['D4.G4', 'Learning through a staircase', 'Straight-through estimator, results'],
      ['D4.G5', 'Language models with 4 bits', 'Groups, GPTQ, AWQ, memory of a conversation'],
      ['D4.G6', 'Fewer weights', 'Which weights, two of four, distillation loss'],
      ['D4.G7', 'From file to chip', 'What an engine does, fallback, acceptance test in code'],
      ['D4.G8', 'Proofs for priorities', 'Bound, response time, earliest deadline first'],
      ['D4.G9', 'Locks and priorities', 'Blocking time, inheritance, ceiling'],
      ['D4.G10', 'Real-time Linux in detail', 'Policies, PREEMPT_RT, measured values, evidence'],
      ['D4.G11', 'A loop with appointments in C', 'Absolute timer, locked memory, missed rounds'],
    ],
    `GO DEEPER
Eleven items for readers who want derivations, limits and literature. They need calculus, linear algebra and some programming.

In class, use an item only when somebody asks, or as homework for one group. The violet button leads back to the main slide.

Part 2 of D4 continues with D4.G12.`,
  );

  // ──────────────── G1
  s = D.deep(
    'D4.G1',
    'Text left',
    'Energy per operation, 2014 and 2021',
    [
      'This item shows where energy and speed go, and how to tell whether memory or calculators limit a network.',
      'From 45 to 7 nanometres a multiply-and-add became about 3 times cheaper. An access to the external memory (DDR) did not.',
      'So the ratio for one 8-bit number grew from about 700 to **2,100**.',
      'High-bandwidth memory (HBM2) beside the chip needs 250 to 450 pJ per 64 bits. Local memory (SRAM) and reuse of each value matter most.',
    ],
    `ENERGY TABLE
Horowitz (2014) gives values for 45 nm at 0.9 V. Jouppi and others (2021, Table 2) compare 45 nm and 7 nm in the paper on the TPUv4i.

Calculation for 8 bits: add + multiply 45 nm: 0.03 + 0.2 = 0.23 pJ; 7 nm: 0.007 + 0.07 = 0.077 pJ. DDR: 1,300 pJ per 64 bits = 162.5 pJ per 8 bits. Ratios: 707 and 2,110.
For 32-bit decimals: 0.9 + 3.7 = 4.6 pJ; 0.38 + 1.31 = 1.69 pJ. DDR: 650 pJ. Ratios 141 and 385.

CONSEQUENCE for the design of chips: large local memories, a flow of data that uses each fetched value many times (systolic, row-stationary), and short numbers. Sze and others (2017) is a good survey.

SHARE OF AN ACCESS: 162.5 pJ is an eighth of 1,300 pJ. It holds only if all 64 bits are used. A single byte from a random place costs the whole access.

The table counts dynamic energy of the operation only, without control logic and leakage.`,
  );
  D.table(
    s,
    [
      ['Energy in picojoules', '45 nm', '7 nm'],
      ['8-bit whole: add / multiply', '0.03 / 0.2', '0.007 / 0.07'],
      ['32-bit decimal: add / multiply', '0.9 / 3.7', '0.38 / 1.31'],
      ['Local memory 8 KB, 64 bits', '10', '7.5'],
      ['Local memory 1 MB, 64 bits', '100', '14'],
      ['External memory DDR, 64 bits', '1,300', '1,300'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.75, 1.55, 1.73], fs: 18, rowH: [0.52, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, '8 of the 64 bits of a DDR access: 162.5 pJ. One multiply-and-add with them: 0.077 pJ (7 nm). The calculation hardly counts.', 5.7, 5.4, 7.03, 0.95);
  src(s, `${cites('jouppi2021', 'horowitz2014')}; survey: ${cites('sze2017')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G1',
    'Text left',
    'The roofline: memory or calculators?',
    [
      'The **operational intensity** I says how many operations a program does for each byte that it moves from or to the external memory.',
      'The speed is limited by the calculators (P) **or** by memory speed B times I, whichever is smaller.',
      'Orin Nano, 8 bits, dense: the two meet at 33,000 / 102 ≈ **320 operations per byte**.',
      'A language model that writes one token at a time has I = 2 to 4. It reaches about 1% of the 8-bit peak.',
    ],
    `ROOFLINE (Williams, Waterman, Patterson 2009)
INTENSITY of a language model: each weight is used once per token, one multiplication and one addition: 2 operations. With 8 bits per weight: I = 2. With 4 bits: I = 4. So P(4 bits) = 4 x 102 GB/s = 0.41 TOPS out of 33 (1.2%).

A batch of n conversations uses each weight n times: I grows by n, until the memory for the conversations is the limit.

WHICH CEILING? 33 TOPS counts 8-bit whole numbers. A language model with 4-bit weights calculates with 16-bit decimals, whose ceiling is lower. Its point does not move, because it lies far to the left of both.

YOLOX-nano: 1.05 billion operations. Weights only (0.90 MB): I = 1,155, too optimistic. With the picture that comes in (0.52 MB) and the result that goes out (0.30 MB), one byte each: I = 606, the point in the picture. That is the case in which all intermediate results stay in local memory. If every convolution reads its input from outside and writes its output back, I falls to about 50, far left of the knee.

The roof is an upper bound. The measured point lies below it because of dependencies between steps, unused units and the time to start a step.

Example for exercises: draw the roofline of your own laptop with a STREAM test (memory) and a matrix product (calculators).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, 'D4_part1_eq_roof', 5.9, 1.35, { fs: 22, w: 6.63, h: 0.95 });
  D.img(s, A + 'D4_part1_G1_roofline.png', 5.7, 2.4, 7.03, 7.03 * 720 / 1240, 'Roofline of the Orin Nano: up to 320 operations per byte the memory limits, above it the calculators; language models lie far left');
  src(s, `${cites('williams2009')}. Peak and memory speed: ${cites('nvidia_orin')}. Points: calculated.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G1',
    'Text left',
    'What one TOPS number contains',
    [
      '**STM32N6:** 288 multiply-and-add per clock step × 2 operations × 1 GHz = 576 GOPS. The data sheet rounds to 600.',
      'So one multiply-and-add counts as **two** operations. Some makers count it as one: another factor of 2.',
      '**A grid** of n × n units (output stays in place) needs K·n + 2n − 2 steps for K products of n × n blocks in a row. Its use η follows.',
      'One single 8 × 8 product keeps the grid busy for 36% of the time.',
    ],
    `COUNTING THE PEAK
Data sheet STM32N6: 1 GHz, 288 MAC per cycle, 600 GOPS. The marketing number needs MAC = 2 OPS.

USE OF THE GRID: the first number needs n - 1 steps to reach the last column and n - 1 to reach the last row; then K n rows flow through. K = 1: n^3 / (n^2 (3n - 2)) = 8 / 22 = 36%. K = 10: 85%. K = 100: 98%.

OTHER LOSSES: layers whose size is no multiple of n leave units empty. Depthwise convolutions fill only one column of a grid; this is why a network with few multiplications can be slow on an NPU.

MEASURED: YOLOX-nano has 1.05 billion operations. ST reports 21.3 ms for st_yoloxn d033_w025 at 416 x 416 with 8 bits: 1.05 / 0.0213 = 49 GOPS, 8% of the peak. The two networks are similar, not identical, so this is a rough comparison and no measured use of the chip.

QUESTIONS FOR A DATA SHEET: number format? MAC = 1 or 2? sparse? which clock and power mode? measured on which network?`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'D4_part1_eq_grid', 5.85, 1.35, { fs: 20, w: 6.73, h: 1.35 });
  D.table(
    s,
    [
      ['STM32N6, detector of about 1 billion operations', ''],
      ['Peak in the data sheet', '600 GOPS'],
      ['Time at the peak', '1.7 ms'],
      ['Time measured by the maker', '21.3 ms'],
      ['1.05 billion operations / 21.3 ms', 'about 50 GOPS, **a twelfth of the peak**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [4.2, 2.83], fs: 18, rowH: [0.8, 0.58, 0.58, 0.58, 0.58] },
  );
  src(s, `${cites('stm32n6_ds', 'st_yoloxn', 'kung1982', 'jouppi2017')}. Operations: YOLOX-nano.`, 5.7, 6.4, 7.03);

  // ──────────────── G2
  s = D.deep(
    'D4.G2',
    'Text top',
    'Uniform quantisation: scale s and zero point z',
    ['This item gives the formulas behind the ruler: rounding, its error, and a layer that uses only whole numbers.'],
    `AFFINE AND SYMMETRIC QUANTISATION (Jacob and others 2018; Nagel and others 2021)
q = clip(round(w / s) + z, q_min, q_max), w_hat = s (q - z).

SYMMETRIC (z = 0): for weights. -127 to 127 instead of -128 keeps the range symmetric; on some processors it also avoids an overflow in the 16-bit intermediate sums.
AFFINE (any whole z): for values that are not centred, for example after ReLU or SiLU. The real value 0 must be exactly representable, because padding and ReLU produce it; therefore z is a whole number. It can also come out as 0.

Example from the main part: values between -0.28 and 60.7 with 4 bits: s = 60.94 / 15 = 4.06, z = round(0.28 / 4.06) = 0, marks 0 to 15. The ruler really goes from 0 to 60.9. Symmetric 4 bits would waste half of the marks.

GRANULARITY: per tensor, per channel, per group. The scale must be constant along the direction in which the products are summed, otherwise the scale cannot be pulled out of the sum. For convolutions this allows one scale per output channel, not per input channel.`,
  );
  D.card(s, 0.6, 2.05, 12.13, 1.6);
  D.eq(s, 'D4_part1_eq_affine', 0.8, 2.05, { fs: 25, w: 11.7, h: 1.6 });
  D.table(
    s,
    [
      ['', 'Symmetric, z = 0', 'Affine, z is chosen'],
      ['**Used for**', 'Weights', 'Values between layers, often ≥ 0'],
      ['**Marks (8 bits)**', '−127 to 127', '0 to 255, or −128 to 127'],
      ['**Real zero**', 'Always a mark', 'A mark, because z is a whole number'],
      ['**Extra work**', 'None', 'A correction with the sum of the weights'],
    ],
    { x: 0.6, y: 3.9, w: 12.13, colW: [2.4, 4.2, 5.53], fs: 17, rowH: [0.44, 0.48, 0.48, 0.48, 0.48] },
  );
  src(s, `${cites('jacob2018', 'nagel2021', 'gholami2021')}.`);

  s = D.deep(
    'D4.G2',
    'Text left',
    'The error of the ruler: 6 dB for each bit',
    [
      'If the error is spread evenly between −s/2 and s/2, its variance is **s²/12** (Bennett, 1948).',
      'Each bit about halves s: the signal-to-noise ratio (SNR) grows by about **6 dB**.',
      'With the exact step s the formula and the measured rounding agree down to 3 bits. The short rule on the right is good from about 6 bits.',
      'With 2 bits the assumption fails: most weights fall on one mark.',
      'Errors with mean 0 that are independent of each other grow only with √N in a sum of N products.',
    ],
    `ROUNDING ERROR
Layer of YOLOX-tiny, 96 x 96 x 1 x 1 weights, largest |w| = 2.232, rms = 0.450.

The step is s = w_max / (2^(b-1) - 1). For large b this is about w_max / 2^(b-1), which gives the short rule 6.02 b + 4.77 - 20 log10(w_max / rms).
Exact step: 39.0, 32.9, 26.7, 20.4, 13.8, 6.4 dB for 8 to 3 bits. Short rule: 39.0, 33.0, 27.0, 21.0, 14.9, 8.9 dB. At 3 bits it is wrong by 2.5 dB, because 3 steps are not 4.

Measured SNR: 8 bits 39.0, 7: 32.8, 6: 26.7, 5: 20.3, 4: 13.8, 3: 6.4 dB. Relative error = 10^(-SNR/20): 1.1% ... 48%.

INDEPENDENT is a condition. If all errors were equal, they would grow with N, although their mean over many trials may be 0.

SUM OF PRODUCTS: 1,000 weights of this layer with 4 bits times random inputs between 0 and 1, repeated 4,000 times. Typical error of the sum (rms) 1.86; if all errors had the same sign 39.7 (sum of the sizes), 21 times more. Theory for errors with mean 0: 0.0917 x sqrt(1/3) x sqrt(1,000) = 1.67, where 0.0917 is the typical error of one weight and 1/3 the mean square of the inputs. The rest comes from the mean of the errors, which is -0.0016 and not exactly 0: 500 x 0.0016 = 0.80, and the root of 1.67^2 + 0.80^2 is 1.85.

BIAS: rounding errors of one filter need not have the mean 0. The systematic part shifts the output of the whole channel; bias correction measures the shift and subtracts it (D4.G3).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'D4_part1_eq_noise', 5.85, 1.35, { fs: 18, w: 6.73, h: 1.5 });
  bars(s, {
    series: [{ name: 'SNR', labels: ['8 bits', '7', '6', '5', '4', '3 bits'], values: [39.0, 32.8, 26.7, 20.3, 13.8, 6.4] }],
    x: 5.7, y: 3.0, w: 7.03, h: 3.4, cols: [HX.s], hi: 45, fmt: '0.0', lf: 17, cf: 16, gap: 45,
    title: 'Measured signal-to-noise ratio in dB, one layer of YOLOX-tiny',
    alt: 'Column chart: 39.0, 32.8, 26.7, 20.3, 13.8 and 6.4 decibels for 8 down to 3 bits',
  });
  src(s, `${cites('bennett1948')}. Own calculation, weights: YOLOX-tiny (Megvii).`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G2',
    'Text top',
    'A layer that needs only whole numbers',
    ['The factor M contains all three scales. It is stored as a 32-bit whole number M₀ and a shift to the right, so no decimal arithmetic is left.'],
    `INTEGER-ONLY INFERENCE (Jacob and others 2018)
Real layer: y = sum w x + b. With y = s_y (q_y - z_y), x = s_x (q_x - z_x), w = s_w q_w:

q_y = z_y + (s_w s_x / s_y) [ sum q_w q_x - z_x sum q_w + q_b ], with the bias stored as a 32-bit whole number with scale s_w s_x.

The second sum contains only weights: it is calculated in advance. This is the "extra work" of an affine ruler for the values. If the weights had a zero point as well, a third sum with the inputs would be needed in every call; therefore weights are symmetric.

SIZE OF THE ACCUMULATOR: with inputs from 0 to 255 and weights from -127 to 127 one product is at most 255 x 127 = 32,385. 32 bits hold 66,311 of them, 16 bits one. If both are symmetric (127 x 127 = 16,129), it is 133,144 and two. The bias and the correction with z_x need a part of the room. M_0 times the sum needs 64 bits for a moment. At the end clip keeps the result between the first and the last mark.

SATURATION: older processor instructions (AVX2, AVX512 without VNNI) add two products into 16 bits and can overflow. ONNX Runtime recommends to use 7-bit weights there (option reduce_range).

ACTIVATIONS: ReLU is a clip. Other curves (SiLU, sigmoid) become a table with 256 entries.`,
  );
  D.card(s, 0.6, 2.3, 12.13, 1.7);
  D.eq(s, 'D4_part1_eq_int', 0.75, 2.3, { fs: 22, w: 11.83, h: 1.7 });
  rows(
    s,
    [
      ['q', 'whole numbers with 8 bits; index w: weights, x: inputs, y: outputs', X.T],
      ['z, and q with b', 'zero points of inputs and outputs; offset (bias) with 32 bits', X.S],
      ['32-bit sum', 'has room for 66,311 products of 255 × 127. A 16-bit sum has room for only one.', X.A],
    ],
    0.6, 4.2, 12.13, 0.68, 0.1, 2.6, { f1: 18, f2: 18 },
  );
  src(s, `${cites('jacob2018')}. Overflow on older processors: ${cites('ort_quant')}.`);

  // ──────────────── G3
  s = D.deep(
    'D4.G3',
    'Text left',
    'Choosing the end of the ruler',
    [
      'This item shows how tools choose the range, and what to do when filters differ in size.',
      'The best end c* minimises cut-off error plus rounding error. The first falls with c, the second grows roughly with c².',
      'For few bits the best end moves inwards: 4 bits at 41% of the largest value (error 19.3% → 3.4%), 8 bits at 79% (0.068% → 0.051%).',
      'Weights too: with 3 bits a ruler of 42% halves the error, from 48% to 24%.',
    ],
    `RANGE SETTING
VALUES: first activation of YOLOX-tiny, 5 pictures, 5.19 million values, maximum 60.7, median 1.13. Affine ruler from the smallest value (-0.28) to c, with a whole-number zero point, so 0 is a mark. Relative mean square error with 4 bits: 19.35% at the full range, 3.43% at 41%. 8 bits: 0.068% and 0.051%.

THE REAL ENDS: because z is rounded, the first and the last mark are not exactly the wished ends. For c = 24.8 the step is 1.67 and z = 0, so the marks go from 0 to 25.0. "Cut off" in the formula means: x lies outside the first and the last mark. Above the last mark lie 3,526 values, one in about 1,500. Below the first mark, between -0.28 and 0, lie 35% of all values; they become 0. Parts of the error: rounded 2.41 points, cut off above 0.82, cut off below 0.19.

WEIGHTS of the layer 96 x 96 (rms error): 4 bits 20.4% at the full range, 13.1% at 55%. 3 bits: 48.1%, 23.6% at 42%.

METHODS in tools: min-max; moving average of min and max; percentile (99.9 or 99.99%); mean square error; entropy (Kullback-Leibler divergence between the histograms before and after). For the last layer of a classifier an error measure on the output probabilities is better, because the order of the largest values matters.

STATIC OR DYNAMIC: static = the range is fixed after the calibration. Dynamic = the range is measured for each input at run time; good for transformers with values that vary a lot, more expensive. The documentation of ONNX Runtime recommends dynamic for transformers and recurrent networks and static for convolutional ones.

HOW MUCH DATA: the range of a layer converges quickly; a few hundred pictures are enough if they cover the place of work.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'D4_part1_eq_clip', 5.85, 1.35, { fs: 20, w: 6.73, h: 1.5 });
  D.table(
    s,
    [
      ['Method', 'Rule', 'Good for'],
      ['**Min-max**', 'largest value', '8 bits, no outliers'],
      ['**Percentile**', 'cut off 0.1 or 0.01%', 'outliers'],
      ['**Mean square error**', 'minimum of the formula', 'few bits'],
      ['**Entropy**', 'histograms stay similar', 'values with long tails'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [2.35, 2.5, 2.18], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62] },
  );
  src(s, `${cites('nagel2021', 'ort_quant')}. Numbers: own calculation with YOLOX-tiny.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'D4.G3',
    'Text left',
    'One layer, one filter, or equalised filters',
    [
      '**Per filter** (per channel): one scale for each output channel. Standard for weights today.',
      'If the hardware allows only one scale per layer, **equalise**: for ReLU a channel can be divided by S and multiplied again in the next layer. The bias of the first layer is divided, too. The output stays the same.',
      'S makes the ranges r₁ and r₂ of both layers equal.',
      '**Bias correction** then removes the mean shift that rounding leaves in a channel.',
    ],
    `CROSS-LAYER EQUALISATION
For a positive homogeneous activation f(s x) = s f(x), ReLU for example: W2 f(W1 x) = (W2 S) f(S^-1 W1 x). S is diagonal, positive. S_i = (1/r_2i) sqrt(r_1i r_2i) gives both ranges the value sqrt(r_1i r_2i). The bias of layer 1 belongs to W1 x and must be scaled as well: b1' = S^-1 b1. A channel whose range is zero in one of the two layers keeps S_i = 1. It does not hold exactly for SiLU.

MobileNetV2 on ImageNet, 8 bits (table of the white paper by Nagel and others 2021): decimals 71.72%; one ruler per layer 0.12%; with equalisation 69.91; with equalisation and absorbing the bias 70.92; one ruler per filter 70.65.

WITHOUT BIAS CORRECTION and with large biases the second step "absorbing the bias" moves a part of b1 into the next layer.

The pattern is the same as in our blind detector: YOLOX-nano, too, uses depthwise convolutions, whose filters have very different ranges. In our network the most extreme layer has a ratio of 719 between the largest and the weakest filter; the layer of the main slide has 359.

WHY NOT PER INPUT CHANNEL? The scale must leave the sum. See D4.G2.

OTHER TOOLS: AdaRound learns for each weight whether to round up or down; quantisation-aware training is the last step (D4.G4).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'D4_part1_eq_equal', 5.85, 1.35, { fs: 21, w: 6.73, h: 1.35 });
  bars(s, {
    series: [{ name: 'Top-1', labels: ['32-bit decimals', '8 bits, one ruler per layer', '... equalised', '... and bias absorbed', '8 bits, one ruler per filter'], values: [71.72, 0.12, 69.91, 70.92, 70.65] }],
    x: 5.7, y: 2.85, w: 7.03, h: 3.6, dir: 'bar', cols: [HX.t], hi: 85, fmt: '0.0', lf: 17, cf: 15, gap: 35,
    title: 'MobileNetV2 on ImageNet: correct pictures in percent',
    alt: 'Bar chart: 71.7 percent with decimals, 0.1 with one ruler per layer, 69.9 equalised, 70.9 with bias absorbed, 70.7 per filter',
  });
  src(s, `${cites('nagel2021', 'krishnamoorthi2018')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G4
  s = D.deep(
    'D4.G4',
    'Text left',
    'Learning through a staircase',
    [
      'This item explains how a network can be trained although rounding has no useful slope.',
      'The derivative of a staircase is 0 almost everywhere. With the true derivative no weight would ever change.',
      'The **straight-through estimator** keeps the rounding in the forward direction and pretends in the backward direction that it is the identity, within the range.',
      'The exact weight w collects small corrections until its rounded value jumps to the next mark.',
    ],
    `STRAIGHT-THROUGH ESTIMATOR (Bengio and others 2013)
Forward: w_hat = s clip(round(w/s)). Backward: dL/dw = dL/dw_hat if |w| <= s q_max, otherwise 0.

IT IS A BIASED ESTIMATE of the slope, and it works well in practice down to 3 or 4 bits. With one bit it is the central idea of binary networks (part 2).

THE SCALE CAN BE LEARNED, TOO: with the same trick one gets a derivative with respect to s (learned step size). The network then finds its own compromise between cutting off and rounding.

BATCH NORMALISATION must be folded into the weights before the rounding is simulated, because the robot runs the folded layer (Jacob and others 2018).

IN CODE (PyTorch, fixed scale): u = w.clamp(-limit, limit), then w_hat = u + (quantise(w) - u).detach(). The derivative is 1 inside and 0 outside, as in the formula. The shorter form w + (quantise(w) - w).detach() passes 1 everywhere.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'D4_part1_eq_ste', 5.85, 1.35, { fs: 22, w: 6.73, h: 1.45 });
  D.img(s, A + 'D4_part1_G4_staircase.png', 5.7, 2.95, 7.03, 7.03 * 620 / 1240, 'Left the staircase of rounding with slope zero, right the ramp that is used for the correction');
  src(s, `${cites('bengio2013', 'jacob2018')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G4',
    'Text left',
    'What the practice brings, and when it is worth it',
    [
      'Digits, network with 64 + 64 neurons, weights and values quantised, five repetitions (mean ± standard deviation).',
      'Down to 5 bits there is no difference beyond chance. At 3 bits the gain is 8 to 9 points.',
      'With 2 bits both fail in our recipe: about 10%, which is guessing.',
      '**Order of attempts:** engine without rounding, 16-bit decimals, calibration with one scale per filter, better range, equalisation, and training with rounding last.',
    ],
    `RESULTS OF OUR EXPERIMENT
D4_shared_small_network_experiments.py; 1,797 pictures of 8 x 8 pixels, 600 for the test. With 32 bits 97.9 ± 0.6%.

rounded after / trained with rounding:
8 bits 97.8 ± 0.7 / 98.0 ± 0.7
6 bits 97.8 ± 0.9 / 98.1 ± 0.6
5 bits 97.8 ± 0.9 / 97.7 ± 0.7
4 bits 95.9 ± 1.5 / 97.5 ± 0.7
3 bits 84.9 ± 1.6 / 93.4 ± 0.9
2 bits 10.3 / 9.5

A repeat of the experiment on the laptop gave the same picture (3 bits: 84.9 and 93.7).

THE ORDER OF ATTEMPTS follows the flow charts in Nagel and others (2021): first without training, then with. Keep first and last layer at 8 bits when the others have 4: they are small and sensitive.

FAIR? The right column got 20 more rounds of training, starting from the finished network. The left column got none.

COST: training with rounding needs the training data, the training program and usually a tenth of the original training time or less. For a network bought from somebody else you may have none of the three.`,
  );
  D.table(
    s,
    [
      ['Bits', 'Rounded afterwards', 'Trained with rounding'],
      ...[0, 1, 2, 3, 4, 5].map((i) => [`**${M2.bits.b[i]}**`, `${M2.bits.after[i].toFixed(1)} ± ${M2.bits.after_s[i].toFixed(1)}%`, `${i === 3 || i === 4 ? '**' : ''}${M2.bits.during[i].toFixed(1)} ± ${M2.bits.during_s[i].toFixed(1)}%${i === 3 || i === 4 ? '**' : ''}`]),
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.1, 2.9, 3.03], fs: 19, rowH: [0.55, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'With 32 bits: 97.9 ± 0.6%. Test: 600 unseen digits.', 5.7, 5.8, 7.03, 0.6, 17);
  src(s, `Own experiment. Digits: ${cites('sklearn_digits')}. Order of attempts after ${cites('nagel2021')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G5
  s = D.deep(
    'D4.G5',
    'Text left',
    'Four bits for language models: small groups',
    [
      'This item explains why language models work with 4 bits, and what else needs memory.',
      'Only the **weights** get 4 bits. The calculation stays in 16-bit decimals, because only the memory is too slow.',
      'Each **group** of 32 to 128 weights has its own scale. One large weight spoils the ruler only for its neighbours.',
      'With groups of 32 and a 16-bit scale: 4 + 16/32 = **4.5 bits** per weight.',
    ],
    `WEIGHT-ONLY QUANTISATION WITH GROUPS
Chart: the layer 96 x 96 of YOLOX-tiny with 4 bits, symmetric, largest value of each group as its end. Relative rms error: one scale for all 9,216 weights 20.4%, groups of 96 12.4%, 64: 11.6%, 32: 10.3%, 16: 8.9%. This layer is only an example; it is not a language model.

COST: 16 bits of scale per group: group 128 → 4.125 bits per weight, 64 → 4.25, 32 → 4.5, 16 → 5.

7 billion weights x 4.5 bits = 3.9 GB instead of 3.5 GB. So "4-bit models" are 3% (groups of 128) to 13% (groups of 32) larger than the plain calculation, and tokens per second fall by about the same share.

DURING THE CALCULATION the 4-bit numbers are unpacked and multiplied by their scale inside the graphics chip, close to the calculators. The external memory delivers only 4.5 bits.

VALUES (activations) of language models have strong outliers in a few channels. This is why giving the values 4 bits as well is much harder.`,
  );
  bars(s, {
    series: [{ name: 'Error', labels: ['one scale for all', 'groups of 96', 'groups of 64', 'groups of 32', 'groups of 16'], values: [20.4, 12.4, 11.6, 10.3, 8.9] }],
    x: 5.7, y: 1.35, w: 7.03, h: 4.2, dir: 'bar', cols: [HX.a], hi: 24, fmt: '0.0"%"', lf: 18, cf: 17, gap: 45,
    title: 'Error with 4 bits: smaller groups, better rulers',
    alt: 'Bar chart: error 20.4 percent with one scale, 12.4, 11.6, 10.3 and 8.9 percent with groups of 96, 64, 32 and 16 weights',
  });
  key(s, 'Groups of 32 halve the error for 0.5 extra bits per weight. A fifth bit for every weight would do the same.', 5.7, 5.65, 7.03, 0.8, 17);
  src(s, `Own calculation with one layer of YOLOX-tiny (Megvii).`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G5',
    'Title only',
    'GPTQ and AWQ: better rounding without retraining',
    null,
    `TWO METHODS
GPTQ (Frantar and others, ICLR 2023): goes through a layer column by column. After a column has been rounded, the error that this causes in the output of the layer is compensated by changing the columns that are not rounded yet. The output does not stay exactly the same; the error becomes smaller. The change follows from the second derivatives (Hessian) of the squared output error, H = 2 X X^T with a small number added on the diagonal, estimated with some hundred text samples. One pass, no gradient descent. It rounds a model with 175 billion weights to 3 or 4 bits in a few hours on one graphics card.

AWQ (Lin and others, MLSys 2024): observes that about 1% of the channels matter most, and that they are found by the size of the values that flow through, not by the size of the weights. The weights of all input channels are multiplied by factors S before rounding, and the values that arrive are divided by S: y = Q(W S) S^-1 x, about W x. A short search finds S from the size of the values; important channels get large factors. No Hessian, needs little calibration data.

BOTH keep the file format simple: 4-bit marks, one scale (and zero point) per group.

HOW TO CHECK A QUANTISED LANGUAGE MODEL: perplexity on a text alone is not enough. Test the task of the robot: correct tool calls, correct language, refusals. In part 2 and D3 this comes back.`,
  );
  [
    ['GPTQ', X.T, ['**Idea:** round one column of weights. Then change the columns that are still exact, so that the output of the layer changes as little as possible.', '**Needs:** second derivatives of the output error, from some hundred text samples', '**Published for** 3 and 4 bits, up to 175 billion weights']],
    ['AWQ', X.S, ['**Idea:** a few channels matter most. They carry the largest **values**, not the largest weights. Scale them up before rounding.', '**Needs:** the size of the values, from a small sample of texts', '**Published for** 3 and 4 bits, also on a Jetson Orin']],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 3.95);
    D.txt(s, r[0], { x: x + 0.3, y: 1.5, w: 5.3, h: 0.55, fontSize: 26, bold: true, color: r[1], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.3, y: 2.15, w: 5.35, h: 3.35, fontSize: 18, paraSpaceAfter: 9 });
  });
  key(s, 'A good score on texts is not enough. Test the finished model with the **tasks of the robot**.', 0.6, 5.55, 12.13, 0.95, 19);
  src(s, `${cites('frantar2023', 'lin2024awq')}.`);

  s = D.deep(
    'D4.G5',
    'Text left',
    'The conversation needs memory, too',
    [
      'For every token of the conversation the model keeps two vectors in each layer: **key** and **value**. Without them it would have to read the whole text again for each new token.',
      'Example with 7 billion weights: 32 layers, width 4,096, 16-bit decimals: **0.5 MB for each token**.',
      '4,096 tokens, some pages of text, need 2.1 GB. With 3.5 GB of weights: 5.6 of 8 GB.',
      'Newer models share keys and values between heads and need a part of this.',
    ],
    `MEMORY OF THE CONVERSATION (KV CACHE)
bytes = 2 (key, value) x layers x width x bytes per number x tokens = 2 x 32 x 4,096 x 2 = 524,288 bytes per token.
x 4,096 tokens = 2.15 GB (2 GiB).

WITH GROUPED-QUERY ATTENTION, g groups for h heads, it shrinks by g/h, often 1/4 to 1/8.

SPEED: these vectors are read for every new token, too. So the size in the formula "tokens per second" is weights + conversation. At the end of the example: 102 / (3.5 + 2.1) = 18 instead of 29 tokens per second.

FOR A ROBOT: a system prompt with a long list of tools and rules costs memory and reading time in every conversation. Its cache can be stored and loaded again (prompt cache).

FIRST TOKEN: reading the question is limited by the calculators, because all its tokens are processed together; writing the answer is limited by the memory. A data sheet with only one number for "tokens per second" hides this.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'D4_part1_eq_kv', 5.85, 1.35, { fs: 19, w: 6.73, h: 1.45 });
  D.table(
    s,
    [
      ['Tokens in the conversation', 'Memory with weights', 'Tokens per second at most'],
      ['0', '3.5 GB', '29'],
      ['1,024', '4.0 GB', '25'],
      ['4,096', '5.6 GB', '18'],
      ['8,192', '7.8 GB', '13'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.5, 2.2, 2.33], fs: 18, rowH: [0.8, 0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, 'Calculated for an Orin Nano: 102 GB per second, 8 GB in total.', { x: 5.7, y: 6.15, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, `Memory speed: ${cites('nvidia_orin')}. Own calculation for an example model.`, 5.7, 6.55, 7.03);

  // ──────────────── G6
  s = D.deep(
    'D4.G6',
    'Text left',
    'Which weights to remove: one by one, two of four, whole rows',
    [
      'This item compares the kinds of pruning, and gives the loss function of distillation.',
      '**Size** is the usual criterion: small |w| first. It is good enough in most cases.',
      'Free choice always keeps the most of the squared weights. In our example whole rows keep the least; that depends on the weights.',
      '**N:M patterns** (2 of 4) are the compromise for hardware: every group has the same number of products, so all units stay busy.',
    ],
    `KINDS OF PRUNING
The picture: an 8 x 8 matrix with random normal weights; half of them are removed in three ways. Kept share of the sum of squares: 95% (free), 92% (2 of 4), 75% (whole rows). Free choice can never keep less than the other two, because it may choose the same weights as they do. The order of the other two is no law: if two rows hold almost all large weights, whole rows win. For real networks the row result is better after a new training, because the network can move its information.

N:M SPARSITY (Zhou and others 2021): of each group of M neighbouring weights at most N are not zero. NVIDIA's chips since the A100 (2020) support 2:4. The index inside a group of 4 costs 2 bits per kept weight. The "sparse" TOPS of the Jetson Orin assume this pattern.

HOW TO CUT: in small steps, with training between them. The learning-rate schedule matters more than the criterion.

OTHER CRITERIA: size of the gradient times weight (first-order Taylor), second derivatives (Optimal Brain Damage, LeCun 1989), or learning gates.

STRUCTURED: remove filters with the smallest norm, then also the matching input channels of the next layer. The result is an ordinary smaller network, so an ordinary program gains without a special format. How much time it saves, a measurement must show: a small table can fit a processor better or worse than a large one.`,
  );
  await fig(s, A + 'D4_part1_G6_two_of_four.png', 'Three 8 by 8 matrices with half of the weights removed: single weights keep 95 percent of the squared weights, two of four 92, whole rows 75', {
    key: 'The same number of weights is left in all three. Only the last one becomes an ordinary **smaller** matrix, with half of the products.',
    src: `Random example matrix. Pattern: ${cites('zhou2021nm')}. Method: ${cites('han2015')}.`,
  });

  s = D.deep(
    'D4.G6',
    'Title only',
    'When does a sparse format pay? Measured twice',
    null,
    `SPARSE MATRIX TIMES VECTOR
Matrix 1,024 x 1,024, 32-bit decimals, one core.
Server (Intel Xeon 2.3 GHz): full 140 microseconds, 90% zeros 139, CSR format 44.
Laptop (Apple M5 Pro, median of many repetitions): full 14.3, 90% zeros 14.3, CSR format 58, 90% of the rows removed 2.4. The slowest tenth of the repetitions on the laptop took more than twice the median, because other programs ran at the same time.

WHY THE DIFFERENCE? On the laptop the full product uses a very fast matrix unit of the processor through the library of the maker. The CSR loop cannot use it: for each number it reads a column index and jumps in the vector. On the server the full product was ten times slower than on the laptop, so the special format could win.

CSR (compressed sparse row): values, column indices (32 bits each), row pointers. Memory with 10% non-zeros and 32-bit values: 2 x 10% = 20% of the full matrix. With 8-bit values the index is four times larger than the value; then bit masks or relative indices are used.

RULE: calculate the break-even with your library. Below about 90 to 95% zeros a full product usually wins on processors with wide vector units.`,
  );
  D.table(
    s,
    [
      ['1,024 × 1,024 weights × vector', 'Server, one core', 'Laptop, one core'],
      ['Full matrix', '140 µs', '14 µs'],
      ['90% zeros, same program', '139 µs', '14 µs'],
      ['90% zeros, only the others stored (CSR)', '**44 µs**', '58 µs'],
      ['90% of the rows removed', 'not measured', '**2.4 µs**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.1, 3.0, 3.03], fs: 20, rowH: [0.55, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, [
    '- **CSR** (compressed sparse row) stores the values and a 32-bit column number for each. With 10% of the weights left the file has 20% of the size.',
    '- The laptop has a fast unit for full matrices. The jumps of the sparse loop cannot use it.',
    '- The better the hardware is at full matrices, the more zeros are needed before a sparse format pays.',
  ], { x: 0.6, y: 4.75, w: 12.13, h: 1.85, fontSize: 18, paraSpaceAfter: 7 });
  src(s, 'Own measurements: Intel Xeon 2.3 GHz; Apple M5 Pro, median, other programs were running.');

  s = D.deep(
    'D4.G6',
    'Text top',
    'Distillation as a formula',
    ['The pupil is trained on two targets: the true label y, and the soft answer of the teacher at temperature T.'],
    `DISTILLATION LOSS (Hinton and others 2015)
z are the outputs before softmax. Softmax with temperature: p_i = exp(z_i / tau) / sum exp(z_j / tau). Large tau: flat distribution, small differences between unlikely classes become visible.

L = (1 - alpha) H(y, p_S) + alpha T^2 KL(p_T || p_S), both p at temperature T in the second term. The gradient of the second term falls roughly with 1/T^2, so the factor T^2 keeps its size roughly the same (Hinton and others say "roughly unchanged"). This is good for large T and not exact for small T. Example with two outputs, teacher 6 and 0, pupil 0 and 0: with the factor the gradient is 0.50 for T = 1, 1.14 for T = 3 and 1.5 for very large T. Without it: 0.50, 0.13, and almost 0.

LIMIT for large T: the second term becomes the squared difference of the centred outputs z.

OUR TEST: teacher = average of three networks (85,002 numbers each), trained with the 1,197 labels. T = 3, alpha = 1: the pupil itself saw only the answers of the teacher and no label. Pupil with 910 numbers: 96.3 ± 0.9% with teacher answers, 95.8 ± 1.05% with the true labels, both on 1,197 pictures, ten repetitions. Compared pair by pair (same pictures, same start) the difference is 0.48 points with a standard error of 0.17. The ten test sets overlap, so the true uncertainty is larger.

OTHER VARIANTS: imitate intermediate layers, distil a slow iterative policy (diffusion) into one with few steps (D3), teacher with privileged information in simulation (D2).`,
  );
  D.card(s, 0.6, 2.1, 12.13, 1.7);
  D.eq(s, 'D4_part1_eq_kd', 0.75, 2.1, { fs: 21, w: 11.83, h: 1.7 });
  rows(
    s,
    [
      ['H, KL', 'cross-entropy with the true label; Kullback–Leibler divergence between two distributions', X.INK],
      ['T', 'temperature. Large T shows small differences between unlikely answers. Our test: T = 3', X.A],
      ['T²', 'keeps the size of the gradient roughly the same when T changes; best for large T', X.A],
      ['α', 'weight of the teacher. Without labels α = 1', X.S],
    ],
    0.6, 4.0, 12.13, 0.56, 0.08, 1.5, { f1: 19, f2: 18 },
  );
  src(s, `${cites('hinton2015')}.`);

  // ──────────────── G7
  s = D.deep(
    'D4.G7',
    'Title only',
    'What an engine does with the file',
    null,
    `FROM GRAPH TO PROGRAM
This item shows the steps between an ONNX file and a fast program, where they fail, and how to test automatically.

GRAPH: constant folding (calculate in advance what does not depend on the input), removal of unused nodes, fusion (convolution + batch normalisation + activation), choice of the memory layout (NCHW, NHWC, blocked).

OUR MEASUREMENT with YOLOX-tiny, ONNX Runtime 1.29, one core. Server: 279 nodes become 209, 74 to 50 ms. Laptop: 256 nodes (74 fused activations, 60 transposes added for the layout), 30.5 to 17.6 ms. Largest difference of the output 4e-5.

QUANTISED GRAPHS in ONNX are usually written with pairs QuantizeLinear / DequantizeLinear (QDQ). The engine moves these pairs and replaces "dequantise, convolve, quantise" by one whole-number step. If a pair is in the wrong place, the fusion fails and the network becomes slower than before.

TENSORRT builds for one deployment configuration (graphics chip, version). Its documentation describes a hardware compatibility mode as an exception. TensorRT rounds symmetrically (z = 0) and supports INT8, INT4 for weights, FP8 and FP4 depending on the chip.`,
  );
  rows(
    s,
    [
      ['1  Simplify', 'Calculate constants in advance, remove steps without a use', X.S],
      ['2  Fuse', 'Convolution + normalisation + activation become one step. YOLOX-tiny: 74 pairs', X.S],
      ['3  Arrange', 'Order the numbers in memory as the processor likes them. This can **add** steps', X.T],
      ['4  Choose', 'Pick the fastest program for each step. TensorRT can time variants on the chip', X.T],
      ['5  Plan memory', 'Reuse the space of results that are no longer needed: the peak falls', X.A],
      ['6  Place whole numbers', 'Merge “back to decimals, calculate, round” into one 8-bit step', X.A],
    ],
    0.6, 1.35, 12.13, 0.72, 0.1, 3.0, { f1: 19, f2: 18 },
  );
  D.txt(s, 'Server: 279 → 209 steps, 74 → 50 ms. Laptop: 279 → 256 steps, 31 → 18 ms.', { x: 0.6, y: 6.3, w: 12.1, h: 0.35, fontSize: 17, bold: true });
  src(s, `Own measurement with ONNX Runtime 1.29. TensorRT: ${cites('tensorrt_docs')}.`);

  s = D.deep(
    'D4.G7',
    'Text left',
    'One unknown step can nearly double the time',
    [
      'A network chip (NPU) knows a fixed list of steps. The rest **falls back** to the processor.',
      'Each change of the place copies the intermediate results, converts the format and waits.',
      'Typical cases: SiLU instead of ReLU, resizing, sorting the boxes at the end, shapes that depend on the input.',
      '**Better:** change the network before the training, cut the last steps off and write them yourself, and read the placement report of the engine.',
    ],
    `FALLBACK
The bars are a calculated example, not a measurement: a network with 10 ms of work on the NPU. One step in the middle is unknown. The intermediate result at this place has 1.6 MB; copy out and back with 1 GB/s: 2 x 1.6 = 3.2 ms; the step on the processor 4 ms; two synchronisations 0.5 ms each. Together 10 + 3.2 + 4 + 1 = 18.2 ms.

WHAT TO LOOK FOR in the report: number of partitions. One is ideal. Every further one means two copies.

POST-PROCESSING (non-maximum suppression) is almost always done on the processor. Export the network without it. This also makes the 8-bit version better: the last layers often mix coordinates (0 to 416) and probabilities (0 to 1) in one tensor. One ruler for both rounds the probabilities away. This is a frequent reason for a "blind" detector; give the two outputs separate rulers, or cut the graph before they are joined.

IN OUR EXPERIMENT the last layers were rounded, too. We also tried it with these layers in decimals (server). One ruler for each layer: 0.0 points in both cases. One ruler for each filter: 42.7 and 42.6. So this effect was not our reason.`,
  );
  const part = (y, list, sum, col) => {
    let x = 5.95;
    D.card(s, 5.7, y, 7.03, 2.0);
    list.forEach((q) => {
      const w = q[1] * 0.325;
      s.addText(w > 0.9 ? q[0] : '', { shape: S.rect, x, y: y + 0.72, w: w - 0.03, h: 0.62, fill: { color: q[2] }, color: q[2] === X.P ? X.INK : X.W, fontSize: 15, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: q[0] });
      x += w;
    });
    D.txt(s, sum, { x: 5.95, y: y + 0.12, w: 6.5, h: 0.45, fontSize: 19, bold: true, color: col });
  };
  part(1.35, [['all steps on the network chip', 10, X.T]], 'All steps known: 10 ms', HX.k);
  D.txt(s, '10 ms', { x: 5.95, y: 2.75, w: 3, h: 0.4, fontSize: 15, color: X.G });
  part(3.55, [['chip', 5, X.T], ['copy', 2.1, X.P], ['processor', 4, X.A], ['copy', 2.1, X.P], ['chip', 5, X.T]], 'One step in the middle unknown: 18 ms', X.A);
  D.txt(s, '5 + copy and wait 2.1 + 4 + copy and wait 2.1 + 5 ms', { x: 5.95, y: 4.95, w: 6.5, h: 0.4, fontSize: 15, color: X.G });
  key(s, 'Assumed values: 1.6 MB of results, copied at 1 GB per second.', 5.7, 5.75, 7.03, 0.7, 16);

  s = D.deep(
    'D4.G7',
    'Text left',
    'An acceptance test that runs after every change',
    [
      'Store with the network: 100 to 500 pictures with labels, the outputs of the original, and the limits.',
      '**Test 1** compares the raw outputs of the training program and of the exported file, before any rounding. Limit: about 10⁻⁴.',
      '**Test 2** compares the quality with the baseline and with the goal.',
      '**Test 3** takes the 99.9th percentile of the time on the robot, warm, after some hundred runs that are not counted.',
      'With few objects the quality itself is uncertain: give an interval.',
    ],
    `ACCEPTANCE TEST IN CODE
Three versions of the network take part: the one in the training program, the exported file with decimals, the file with 8 bits. Do not use test 1 for the file with 8 bits: its raw numbers differ by much more (in our detector by up to about 3), and it can still be good.

The code is a sketch with ONNX Runtime; the functions quality(), pictures and labels belong to your project.

UNCERTAINTY: with 112 objects, a recall of 0.70 has a 95% interval of about 0.61 to 0.78. To see a loss of 2 points with certainty you need thousands of objects, or a paired comparison: count the objects that only one of the two versions finds (McNemar's test). The paired test is much sharper, because both versions see the same pictures. These two rules are for the share of found objects. The average precision is no such share: draw the test pictures again by lot many times, compare both versions on the same draw, and look how far the difference spreads (slide "Three detectors with 8 bits").

TIME: discard the first runs (memory is reserved, the clock rises). Then at least 1,000 runs for a 99.9th percentile that rests on one value; better 10,000. Report the median, the percentile, the largest value, and the temperature.

WHERE IT RUNS: tests 1 and 2 on the build server after every change; test 3 on a robot that is reserved for tests. E3 continues with this idea.

VERSION: store the hash of the ONNX file, the version of the engine and the calibration pictures. Without them the result cannot be repeated.`,
  );
  D.code(
    s,
    `import numpy as np, onnxruntime as rt

base = rt.InferenceSession("detector.onnx")
small = rt.InferenceSession("detector_8bit.onnx")
name = base.get_inputs()[0].name

# 1  after the export: same raw numbers?
raw = base.run(None, {name: pictures[0]})[0]
assert np.abs(raw - raw_from_training).max() < 1e-4

# 2  after rounding: still good enough? (0 to 100)
assert quality(small) >= quality(base) - 2
assert quality(small) >= 70     # the goal

# 3  on the robot, warm: 10 pictures per second?
assert np.quantile(times_ms, 0.999) <= 100`,
    5.7, 1.35, 7.03, 4.75, 14,
  );
  D.txt(s, 'A sketch: quality(), pictures, raw_from_training and times_ms belong to your project. Test 1 is for the export, test 2 for the rounding.', { x: 5.7, y: 6.15, w: 7.03, h: 0.6, fontSize: 14, color: X.G });

  // ──────────────── G8
  s = D.deep(
    'D4.G8',
    'Text left',
    'Where the 78% comes from',
    [
      'This item gives the tests that prove deadlines: a quick one, an exact one, and one for another rule.',
      '**Model:** n independent jobs that can be interrupted, period Tᵢ, longest work Cᵢ, deadline = period. **Rate monotonic:** shorter period, higher priority.',
      'Among fixed priorities no other order is better. The worst case is the **critical instant**: all jobs become ready together.',
      'The bound is sufficient, not necessary. If all periods are multiples of each other, 100% is possible.',
    ],
    `LIU AND LAYLAND 1973
IDEA OF THE PROOF for two jobs with T1 < T2 < 2 T1: the critical instant is the moment when both become ready together. Fill the processor completely: C1 = T2 - T1, C2 = 2 T1 - T2 (any more work and job 2 misses). The use is U = C1/T1 + C2/T2. With x = T2/T1: U = x - 1 + (2 - x)/x = x + 2/x - 2. Minimum at x = sqrt(2): U = 2 (sqrt(2) - 1) = 0.8284. For n jobs the worst case has T_(i+1)/T_i = 2^(1/n), and U = n (2^(1/n) - 1), which tends to ln 2.

DO NOT ROUND UP: the limit for three jobs is 0.779763. The jobs (2,600 every 10,000), (3,275 every 12,600) and (4,126 every 15,875) use 77.98%, and the third one is ready at 15,876, one step too late. The chart shows the limits rounded down.

OPTIMALITY: if two neighbouring priorities contradict the periods, exchange them; the pair stays feasible.

EXACT TEST: Lehoczky, Sha and Ding (1989) showed for random jobs that the average limit is about 88%.

DEADLINE SHORTER THAN PERIOD: deadline-monotonic order is optimal; use the response time of the next slide.

LIMITS OF THE MODEL: change of tasks costs time (add it to C), locks (D4.G9), several cores (none of this carries over directly), interrupts of devices (treat them as jobs with the highest priority).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'D4_part1_eq_ll', 5.85, 1.35, { fs: 24, w: 6.73, h: 1.45 });
  bars(s, {
    series: [{ name: 'Limit', labels: ['1 job', '2', '3', '4', '5', 'very many'], values: [100, 82.8, 77.9, 75.6, 74.3, 69.3] }],
    x: 5.7, y: 2.95, w: 7.03, h: 3.45, cols: [HX.s], hi: 115, fmt: '0.0"%"', lf: 17, cf: 16, gap: 45,
    title: 'Always safe with fixed priorities (rounded down)',
    alt: 'Column chart: 100, 82.8, 77.9, 75.6, 74.3 and 69.3 percent for 1, 2, 3, 4, 5 and very many jobs',
  });
  src(s, `${cites('liu1973', 'lehoczky1989')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G8',
    'Text left',
    'The exact test: longest response time',
    [
      'Rᵢ is the longest time from the moment job i is ready until it is finished. **hp(i)** are the jobs with higher priority, **Bᵢ** the time that a lower job can block it (D4.G9).',
      'Start with Rᵢ = Cᵢ + Bᵢ and repeat until Rᵢ no longer changes, or is above the deadline.',
      'The brackets mean “round up”.',
      'Job i is safe if Rᵢ ≤ Dᵢ, also for deadlines shorter than the period.',
    ],
    `RESPONSE TIME ANALYSIS (Joseph and Pandya 1986; Audsley and others 1993)
Our three jobs: wheels (C 1, T 5), balance (2, 10), camera (14, 40).
Camera: 14 → 14 + 3 x 1 + 2 x 2 = 21 → 14 + 5 + 6 = 25 → 25.

VARIANTS: camera 18 ms: 18, 26, 30, 30 (use 0.85). 24 ms: 24, 35, 39, 40, 40: exactly in time (use 1.0; the periods 5, 10, 40 are multiples of each other). 25 ms: 44, too late.
Quiz: jobs (1, 4), (3, 10), (10, 50): responses 1, 4, 26.

RELATED: the test for messages on a CAN bus (A3.G14; Davis and others 2007). It is not the same equation. A message that has started cannot be interrupted. So one calculates the waiting time w until it starts, w = B + sum of ceil((w + one bit) / T_k) C_k, and adds the message itself: R = w + C. B is the longest message with lower priority.

DEADLINE LONGER THAN PERIOD: several instances of the same job overlap; the first one need not be the worst (busy period analysis).

JITTER OF THE START J_j: replace R_i by R_i + J_j in the bracket.

In ROS 2 the executor adds its own order on top of the operating system: see the chain analysis in C1 and C6.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'D4_part1_eq_rta', 5.85, 1.35, { fs: 24, w: 6.73, h: 1.45 });
  D.table(
    s,
    [
      ['Try R, camera', 'Wheels, 5 ms', 'Balance, 10 ms', 'New R'],
      ['14 ms', '3 × 1', '2 × 2', '14 + 3 + 4 = 21'],
      ['21 ms', '5 × 1', '3 × 2', '14 + 5 + 6 = 25'],
      ['25 ms', '5 × 1', '3 × 2', '**25**, finished'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [1.4, 1.75, 1.88, 2.0], fs: 17, rowH: [0.8, 0.56, 0.56, 0.56] },
  );
  key(s, 'A camera job of 24 ms would need exactly 40 ms: in time. With 25 ms it is late.', 5.7, 5.6, 7.03, 0.8);
  src(s, `${cites('joseph1986', 'audsley1993')}. A related test for messages: ${cites('davis2007')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G8',
    'Text left',
    'Another rule: the earliest deadline first',
    [
      '**EDF** gives the processor to the job whose deadline is nearest. The priority changes from start to start.',
      'On one processor it is optimal: if any order keeps all deadlines, EDF does. The test is one line.',
      'Example: 2 ms every 5 ms and 4 ms every 7 ms: use 97%. Fixed priorities miss one deadline (8 > 7 ms), EDF misses none.',
      '**Overload:** with fixed priorities the upper jobs stay safe as long as they pass the test alone; those below can be late. With EDF any job can be late.',
    ],
    `EARLIEST DEADLINE FIRST
Test for deadlines equal to the periods: sum C_i/T_i <= 1, necessary and sufficient (Liu and Layland 1973). For shorter deadlines: demand bound function.

THE PICTURE: exact simulation over 35 ms (the least common multiple of 5 and 7), steps of 0.05 ms. 2/5 + 4/7 = 0.971.

WHY ARE FIXED PRIORITIES STILL MORE COMMON? They are easy to build in small systems, the behaviour in overload is predictable, and the standards and tools for vehicles and aircraft know them.

LINUX: SCHED_DEADLINE is EDF with a budget (constant bandwidth server). A task declares runtime, deadline and period. The kernel accepts it only if the sum fits (95% of the processor as a standard setting) and stops a task that uses more than its budget. So one faulty task cannot take the time of the others (D4.G10).

SEVERAL CORES: global EDF is no longer optimal. Common in practice: give each task a fixed core and use the test per core.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, 'D4_part1_eq_edf', 5.85, 1.35, { fs: 19, w: 3.2, h: 0.95 });
  D.txt(s, 'exact test for EDF, if each deadline is the next start', { x: 9.2, y: 1.35, w: 3.4, h: 0.95, fontSize: 16, valign: 'middle' });
  D.img(s, A + 'D4_part1_G8_two_rules.png', 5.7, 2.45, 7.03, 7.03 * 700 / 1240, 'Time lines of two jobs over 35 milliseconds: fixed priorities miss one deadline, earliest deadline first misses none');
  src(s, `${cites('liu1973', 'buttazzo2024')}. Own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G9
  s = D.deep(
    'D4.G9',
    'Text left',
    'How long can a lock hold up the most important job?',
    [
      'We put a lock into the test: the camera holds it for 3 ms, and the wheels need it, too.',
      '**Without inheritance** the balance runs in between. The wheels wait 3 + 2 ms and are ready after 6 ms: too late. More middle jobs make it worse.',
      '**With inheritance** the wheels wait only for the locked part. All jobs stay in time.',
    ],
    `BLOCKING TIME IN THE EQUATION
R_i = C_i + B_i + sum of the interruptions.

Jobs of the main part: wheels (1, 5), balance (2, 10), camera (14, 40). The camera holds the lock for 3 of its 14 ms.

Wheels: R = 1 + 3 = 4 ms <= 5.
Balance: it does not use the lock, but it is blocked as well, because the camera runs with the borrowed priority: B = 3. R: 5 → 2 + 3 + 1 = 6 → 2 + 3 + 2 = 7 → 7 ms <= 10.
Camera: B = 0, R = 25 as before.

If the locked part took 5 ms, the wheels would need 6 ms > 5: late. The table shows how the limit of the locked part follows from the test: at most 4 ms.

HOW TO SHORTEN IT: calculate outside, lock only for exchanging a pointer or copying a few numbers. Or use a "newest value" buffer without a lock (double buffer with an atomic index, sequence lock). ros2_control offers such a realtime buffer.

WITHOUT INHERITANCE the wheels wait for the locked part plus all work of the middle jobs that becomes ready in this time: W = 3 + 2 x ceil(W / 10) = 5 ms, together with their own work 6 ms. A bound exists as long as the work of the middle jobs is known. It grows with every middle job, and it does not exist if one of them can run for any time.`,
  );
  D.table(
    s,
    [
      ['Lock held for 3 ms', 'Wheels', 'Balance', 'Camera'],
      ['Deadline', '5 ms', '10 ms', '40 ms'],
      ['Lock with inheritance: B', '3 ms', '3 ms', '0'],
      ['Longest response, no lock', '1 ms', '3 ms', '25 ms'],
      ['Lock, no inheritance', '**6 ms, late**', '3 ms', '25 ms'],
      ['**Lock, with inheritance**', '**4 ms**', '**7 ms**', '**25 ms**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.93, 1.5, 1.3, 1.3], fs: 17, rowH: [0.5, 0.54, 0.54, 0.54, 0.54, 0.54] },
  );
  key(s, 'With inheritance the lock may be held for 4 ms at most.', 5.7, 5.0, 7.03, 0.95);
  src(s, `Equation: ${cites('audsley1993')}. Own calculation with the jobs of the main part.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'D4.G9',
    'Title only',
    'Inheritance or ceiling?',
    null,
    `PROTOCOLS (Sha, Rajkumar, Lehoczky 1990)
PRIORITY INHERITANCE: the holder gets the highest priority of the tasks that wait. Blocked at most once per lock and at most once per lower task: B_i <= sum over min(number of locks, number of lower tasks) locked parts. Chains are possible. Deadlock is possible if two tasks take two locks in different order.

PRIORITY CEILING: each lock has a ceiling = the highest priority of all its users. A task may take a lock only if its priority is higher than the ceilings of all locks held by others. Then: at most one block, of one locked part, and no deadlock.

IMMEDIATE CEILING (highest locker, PTHREAD_PRIO_PROTECT in POSIX, also in OSEK/AUTOSAR): the holder gets the ceiling priority at once. Same worst case, fewer changes of tasks, easier to build. The ceilings must be known when the program is built.

SUPPORT: Linux: PTHREAD_PRIO_INHERIT (futex PI) and PTHREAD_PRIO_PROTECT. In the kernel with PREEMPT_RT the sleeping spinlocks use inheritance. FreeRTOS: mutexes inherit, binary semaphores do not.

MARS PATHFINDER: the lock was inside the function select() of the operating system. The option was one global value for all locks of this kind. The team checked by analysis and tests that the change had no bad side effect, and sent it up as a patch (Reeves 1997; the short version of Jones 1997 differs in some details).

SEVERAL CORES need other protocols; the simple bounds no longer hold.`,
  );
  D.table(
    s,
    [
      ['', 'No protocol', 'Inheritance', 'Ceiling (immediate)'],
      ['**Priority of the holder**', 'its own', 'that of the most important task that waits', 'at once that of the most important **user**'],
      ['**Blocked for**', 'the locked part and all work of the middle jobs', 'one locked part per lock or lower task', 'one locked part in all'],
      ['**Deadlock**', 'possible', 'possible', 'impossible on one processor'],
      ['**Must be known**', 'nothing', 'nothing', 'all users of each lock'],
      ['**POSIX option**', 'PRIO_NONE', 'PRIO_INHERIT', 'PRIO_PROTECT'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 2.2, 3.5, 3.68], fs: 17, rowH: [0.5, 0.82, 0.82, 0.6, 0.6, 0.6] },
  );
  key(s, 'The shortest lock is best: copy the newest value and leave. On Pathfinder one changed option ended the restarts.', 0.6, 5.55, 12.13, 0.9);
  src(s, `${cites('sha1990', 'reeves1997')}.`);

  // ──────────────── G10
  s = D.deep(
    'D4.G10',
    'Title only',
    'Four ways to get the processor in Linux',
    null,
    `SCHEDULING POLICIES
This item shows which rules Linux offers, what PREEMPT_RT changes, what a study measured, and what a measurement can prove.

SCHED_OTHER: fair share; "nice" (-20 to 19) changes the share, not the order.
SCHED_FIFO: priorities 1 to 99. The task runs until it sleeps or a higher one is ready.
SCHED_RR: like FIFO, but tasks of the same priority take turns.
SCHED_DEADLINE: runtime, deadline, period; EDF with budget; stands above FIFO. The kernel accepts a new task only if it fits (admission).

THROTTLING: as a standard setting real-time tasks together may use at most 95% of the time (sched_rt_runtime_us 950,000 of 1,000,000). It protects against an endless loop, and it can stop your control loop for 50 ms if the core is full. In the study on the next slide it was switched off.

USEFUL SETTINGS: a core of its own (isolcpus or cpuset, nohz_full), interrupts of devices on other cores (IRQ affinity), fixed clock (governor "performance"), memory locked (mlockall), no deep sleep states.

RIGHTS: CAP_SYS_NICE or a limit "rtprio" in /etc/security/limits.d.`,
  );
  D.table(
    s,
    [
      ['Policy', 'Who runs?', 'Use it for', 'Danger'],
      ['**SCHED_OTHER**', 'Everybody gets a fair share', 'Everything without a deadline', 'No promise at all'],
      ['**SCHED_FIFO**', 'Highest priority (1 to 99), until it sleeps', 'Control loops', 'An endless loop blocks the core'],
      ['**SCHED_RR**', 'As FIFO, equal ones take turns', 'Several equal loops', 'As FIFO'],
      ['**SCHED_DEADLINE**', 'Nearest deadline, with a budget of time', 'Loops with a known work time', 'Budget too small: stopped until the next period'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.65, 3.6, 2.75, 3.13], fs: 17, rowH: [0.5, 0.75, 0.75, 0.75, 0.85] },
  );
  key(s, 'As a standard setting, real-time tasks may use 95% of each second. A loop that fills its core is stopped for up to 50 ms.', 0.6, 5.35, 12.13, 0.95);
  src(s, `${cites('linux_sched', 'linux_deadline')}.`);

  s = D.deep(
    'D4.G10',
    'Text left',
    'What PREEMPT_RT changes, and what it leaves',
    [
      '**Locks in the kernel** (spinlocks) become locks that can sleep and be interrupted, with priority inheritance.',
      '**Most interrupts of devices** run as tasks, normally with priority 50. So your loop with 80 comes first.',
      '**Not changed:** the fair scheduler. In the table all ordinary programs, also with nice −19, are at worst later than one period of 4,000 µs.',
      '**Left over:** short parts with interrupts switched off, the hardware itself (firmware, shared memory bus) and your own code.',
    ],
    `PREEMPT_RT AND THE STUDY
Kernel documentation "Theory of operation": spinlock_t becomes a sleeping lock based on rtmutex with priority inheritance; raw_spinlock_t stays; forced threaded interrupts with SCHED_FIFO 50; softirqs in task context.

TABLE: Giacomossi and others 2026, Table 4: Raspberry Pi 5, 2.4 GHz fixed, Ubuntu 24.04, kernels 6.8.0-raspi and 6.8.0-raspi-realtime, stress load, 250 Hz, 10,000 rounds, core isolated, throttling off, input and output not included. Largest latency in microseconds. We show five of the eight settings; round robin (priority 50: 787 / 225, 99: 472 / 182) and DEADLINE with a budget of 400 microseconds (345 / 209) are missing. The numbers are from the preprint (arXiv, second version).

SOMETHING TO DISCUSS: on the ordinary kernel FIFO 50 (700) was better than FIFO 99 (1,848). With one run of 40 seconds each, a rare event decides about the largest value. Do not read too much into single maxima. This is a good example for the next slide.

Without load the ordinary program had 2,724 and 2,570 microseconds: a quiet test says little about the loaded system.

THROUGHPUT: a real-time kernel does somewhat less work in total, because it changes tasks more often. Use it only where a loop needs it.`,
  );
  D.table(
    s,
    [
      ['Largest delay under load, in µs', 'Ordinary kernel', 'PREEMPT_RT'],
      ['Ordinary program', '8,626', '9,015'],
      ['Ordinary, nice −19', '9,424', '4,351'],
      ['FIFO, priority 50', '700', '160'],
      ['FIFO, priority 99', '1,848', '224'],
      ['DEADLINE, budget 800 µs', '443', '197'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 18, rowH: [0.8, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Raspberry Pi 5, one loop with 250 rounds per second, 10,000 rounds each. The period is 4,000 µs.', 5.7, 5.35, 7.03, 0.95, 17);
  src(s, `${cites('giacomossi2026pre')}, Table 4; ${cites('linux_rt_theory')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D4.G10',
    'Text left',
    'What a measurement can prove',
    [
      '**Rule of three:** n rounds without a late one: with 95% confidence the rate is below 3/n.',
      'That holds only for independent rounds and for the same load, temperature and version.',
      'A measured maximum is a **lower** limit of the worst case. An upper limit needs an analysis of program and processor. For large processors this is very hard.',
      'So put hard deadlines on simple hardware, and test the rest for a long time.',
    ],
    `EVIDENCE
RULE OF THREE: P(no event in n) = (1 - p)^n = 0.05 → p ≈ 3/n. The rounds must be independent. Late rounds often come in groups: in our timer test 7 late rounds came in 2 groups. Then the number of independent pieces of evidence is much smaller than n, and the true uncertainty is larger.

TABLE for 1,000 rounds per second: 1 minute = 60,000 rounds → 5 in 100,000. 50 minutes = 3 million → 1 in a million. 35 days = 3 billion → 1 in a billion.

FOR COMPARISON: a loop with 1,000 rounds per second makes 3.6 million rounds per hour. A rate of one in a million is still 3.6 late rounds per hour.

WORST-CASE EXECUTION TIME (WCET): Wilhelm and others (2008) describe the two families: static analysis (safe upper bound, needs a model of the processor) and measurement (no safe bound). Caches, branch prediction and shared memory make static bounds very pessimistic or impossible on modern chips.

WHAT PRACTICE DOES: (1) hard functions on a microcontroller or a safety controller, (2) monitor with a timeout on a second computer, (3) long tests with extra load, at the highest temperature, with the logs of the worst rounds, (4) a counter in the product.`,
  );
  D.table(
    s,
    [
      ['Test at 1,000 rounds per second', 'Rounds, none late', 'True rate below (95% confidence)'],
      ['1 minute', '60,000', '1 in 20,000: up to 180 per hour'],
      ['50 minutes', '3 million', '1 in a million: 3.6 per hour'],
      ['35 days', '3 billion', '1 in a billion: 1 in 12 days'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.3, 1.9, 2.83], fs: 18, rowH: [0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'The robot must survive each late round.', 5.7, 4.8, 7.03, 0.9, 19);
  src(s, `${cites('wilhelm2008')}. Table: rule of three, 95% confidence.`, 5.7, 6.4, 7.03);

  // ──────────────── G11
  s = D.deep(
    'D4.G11',
    'Text left',
    'A loop with appointments in C',
    [
      'This item shows the skeleton that most controllers under Linux have.',
      '**TIMER_ABSTIME:** the kernel sleeps until a moment, not for a length of time.',
      '**mlockall:** all memory stays in the main memory. A page that has to be fetched from the disk would take milliseconds.',
      '**Before the loop:** reserve memory, open files, touch the stack once.',
      '**In the loop:** no printf, no malloc, no lock without inheritance.',
    ],
    `C SKELETON (Linux)
Compile with: gcc -O2 -Wall loop.c -o loop. Run it with the right to use real-time priorities. This is a skeleton; check the return value of every call in a real program (sched_setscheduler fails without the right, and then the program runs with ordinary priority without a warning).

clock_nanosleep returns EINTR if a signal arrives before the appointment. Because the time is absolute, the loop calls it again with the same argument. Any other value is a mistake in the call; a real program stops there.

late is the delay of the start. It does not say when the round was finished. Measure the end of write_motors(), too, if the deadline belongs to the motors. Keep three counts apart: rounds that were skipped, rounds that started late, and rounds that were finished after the deadline.

int64_t, NOT long: on a small computer with 32 bits a long ends at 2,147,483,647. In nanoseconds that is 2.1 seconds. PERIOD_NS should have 64 bits as well, for example ((int64_t)2000000).

This version catches up after a pause. The next slide changes that.

Our timer test in the main part uses the same call (source/D4/D4_part1_timer_jitter.c).

IN C++ std::this_thread::sleep_until with std::chrono::steady_clock does the same.

IN ROS 2 the controller manager of ros2_control has such a loop. Its parameters set the priority of the thread, lock the memory and choose the core.

LOGGING: write the times into an array that was reserved before; save it after the loop has ended, or let another task empty a ring buffer.`,
  );
  D.code(
    s,
    `struct sched_param p = { .sched_priority = 80 };
sched_setscheduler(0, SCHED_FIFO, &p);
mlockall(MCL_CURRENT | MCL_FUTURE);

struct timespec next;
clock_gettime(CLOCK_MONOTONIC, &next);

while (running) {
    add_ns(&next, PERIOD_NS);        // appointment
    while (clock_nanosleep(CLOCK_MONOTONIC,
           TIMER_ABSTIME, &next, NULL) == EINTR) {}
    int64_t late = now_ns() - to_ns(&next);
    if (late > PERIOD_NS / 2) late_starts++;
    read_sensors();
    control_step(PERIOD_NS * 1e-9);
    write_motors();
}`,
    5.7, 1.35, 7.03, 5.0, 14.5,
  );
  src(s, `Policies: ${cites('linux_sched')}. add_ns, now_ns and to_ns are small helper functions.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D4.G11',
    'Text left',
    'After a long pause: catch up or skip?',
    [
      'The loop of the last slide **catches up**: after a pause of 50 ms it runs 25 rounds of 2 ms without a break.',
      'A clock needs that. A controller would calculate 25 times with nearly the same sensor values.',
      'Better: **skip** the missed appointments, stay on the grid, and **measure** how much time has passed.',
      'If too many rounds are lost, go to the safe state **before** the next command, and leave the loop.',
    ],
    `SKIP, STAY ON THE GRID
The arithmetic: k = late / PERIOD, rounded to the nearest whole number. next += k * PERIOD. The appointments stay multiples of the period, so other loops that are synchronised with this one stay in step. Because k is rounded and not cut off, the next round comes between half a period and one and a half periods after this one, never directly behind it.

THE CONTROLLER after a gap: integral term: either add with the true dt, or leave it unchanged. Derivative term: divide by the true dt, or skip it for one round. Filters and observers (B2): several prediction steps, one correction.

WHY MEASURE? The difference of two appointments is not the time between two measurements. Example with 2 ms: last round at 0, next appointment at 2, the program wakes at 5.5 ms. It is 3.5 ms late, so k = 2: the rounds of 2 and 4 ms are lost. The appointment moves to 6, and the following round comes at 8. Since the last round 5.5 ms have passed. The controller needs 5.5.

BREAK leaves the control loop. After safe_state() no normal command may follow until a person or a start procedure allows it.

HOW MANY LOST ROUNDS ARE ALLOWED? The physics gives the size. A pole that turns about the axle tips with the time constant sqrt(l / g), where l = (I + m h^2) / (m h). For the exercise robot: m = 3 kg, h = 0.24 m (height of the centre of mass), I = 0.0432 kg m^2, so l = 0.30 m and the time constant T = 0.17 s. A robot that leans and does not turn yet has the lean θ0 cosh(t/T): 1.5 times as large after the first 0.17 s, then 2.4 times in the second, later about 2.7 times (e) in each. A push that already turns it makes the first step larger. The wheels that go on driving are not in this estimate.

MEASURED IN THE SIMULATION: pauses of 80 ms led to a fall in 8 of 20 runs. For the loop on this slide that is k = 7 or 8. So MAX_LOST must be clearly below 7 for this robot with rounds of 10 ms. With pauses of 50 ms the robot stood, in one run for each setting. That sets no safe limit. A6 has the two ideas behind it: the age of the data (A6.3) and the point of no return (A6.5).

LIMIT ALL OUTPUTS after a gap: the first command after a pause can be large.

ros2_control passes the measured period to update(time, period); use it instead of a constant.`,
  );
  D.code(
    s,
    `// before the loop
int64_t last_ns = to_ns(&next), lost = 0;
// in the loop, after waking up
int64_t now = now_ns(), late = now - to_ns(&next);
int64_t k = (late + PERIOD_NS / 2) / PERIOD_NS;
if (k > 0) {                       // missed rounds
    add_ns(&next, k * PERIOD_NS);  // back to the grid
    lost += k;
    if (k > MAX_LOST) { safe_state(); break; }
}
read_sensors();
control_step((now - last_ns) * 1e-9); // measured
write_motors();
last_ns = now;`,
    5.7, 1.35, 7.03, 3.45, 14,
  );
  [
    ['0.17 s', 'time constant of tipping, √(0.30 m / 9.81 m/s²). From rest a lean grows 1.5 times in it, later about 2.7 times in each', X.T],
    ['8 of 20', 'runs ended with a fall when the pauses had 80 ms: k = 7 or 8. MAX_LOST must be clearly below 7. Only tests can set it', X.A],
  ].forEach((r, i) => {
    const y = 4.9 + i * 0.85;
    D.card(s, 5.7, y, 7.03, 0.76);
    D.txt(s, r[0], { x: 5.9, y, w: 1.45, h: 0.76, fontSize: 24, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: 7.4, y, w: 5.2, h: 0.76, fontSize: 15, valign: 'middle' });
  });

  await D.save(path.join(__dirname, '../decks/D4_1_Which_Computer_Runs_Which_Loop.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
