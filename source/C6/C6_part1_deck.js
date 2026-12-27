// Lecture C6, part 1: Who decides what happens next?
// Main part for newcomers, "Go deeper" (C6.G1 to C6.G10) at the end; C6, part 2 continues with C6.G11.
// Every number is computed in C6/C6_part1_numbers.py, in C6/C6_part1_webots_variants.py (exercise) or in the script of the picture.
const fs = require('fs'),
  path = require('path');
const NAME = 'Who decides what happens next?';
const H = require('../lib/head.js')('C6', NAME, 1, 'C6_part1_title_picture.jpg');
const { D, pres, X, A, G, S, tb, W, src, cap, opener, fig, formula, cites, box, big, rows } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'C6_part1_chart_data.json'), 'utf8')),
  N = JSON.parse(fs.readFileSync(path.join(__dirname, 'C6_part1_numbers.json'), 'utf8')),
  CH = JSON.parse(fs.readFileSync(path.join(__dirname, 'C6_part1_chattering.json'), 'utf8'));
const CU = { t: N.cusum_run.r.map((_, i) => +(i * 0.05).toFixed(2)), r: N.cusum_run.r, g: N.cusum_run.g }; // slip of 0.08 rad/s, C6.G9
const DAMB = 'B9770E'; // amber for text on a light ground

// A behaviour tree from shapes, so that it can be changed in PowerPoint. A node: ['seq' | 'fal' | 'rs' | 'rf' | 'dec' | 'do' | 'ask', text, [children], state]
// Violet: nodes that decide. Teal: questions. Orange: actions. With a state (s, r, f, n) the colour shows the answer of the leaf or node.
const SIGN = { seq: 'Sequence  →', fal: 'Fallback  ?', rs: 'ReactiveSequence  →', rf: 'ReactiveFallback  ?' };
const STATE = { s: X.OK, r: X.A, f: 'C0392B', n: null };
const leaves = (n) => (n[2] && n[2].length ? n[2].reduce((q, k) => q + leaves(k), 0) : n[4] || 1);
const tree = (s, node, x, y, w, o = {}) => {
  const dy = o.dy || 1.05,
    h = o.h || 0.56,
    fs = o.fs || 15,
    unit = w / leaves(node);
  const put = (n, x0, y0) => {
    const span = leaves(n) * unit,
      cx = x0 + span / 2,
      kids = n[2] || [];
    let q = x0;
    kids.forEach((k) => {
      const kw = leaves(k) * unit;
      D.line(s, cx, y0 + h, q + kw / 2, y0 + dy, { color: 'AEB9C2', w: 2 });
      put(k, q, y0 + dy);
      q += kw;
    });
    const control = SIGN[n[0]] || n[0] === 'dec',
      text = SIGN[n[0]] ? (n[1] ? n[1] : SIGN[n[0]]) : n[1],
      bw = Math.min(span - 0.12, o.bw?.[n[0]] || (control ? 2.3 : 2.1));
    const st = n[3] && STATE[n[3]] !== undefined;
    const col = st ? STATE[n[3]] : control ? X.T : n[0] === 'ask' ? X.S : X.A;
    s.addText(D.runs(text), {
      shape: S.roundRect,
      rectRadius: control ? h / 2 : 0.07,
      x: cx - bw / 2,
      y: y0,
      w: bw,
      h,
      fill: { color: col || X.W },
      line: col ? { type: 'none' } : { color: 'AEB9C2', width: 1.5 },
      color: col ? X.W : X.G,
      bold: true,
      fontSize: fs,
      align: 'center',
      valign: 'middle',
      margin: 2,
      objectName: n[1] || SIGN[n[0]],
    });
    if (o.badge && MARK[n[3]])
      s.addText(MARK[n[3]], { shape: S.ellipse, x: cx + bw / 2 - 0.2, y: y0 - 0.16, w: 0.32, h: 0.32, fill: { color: X.W }, line: { color: col, width: 1.5 }, color: col, bold: true, fontSize: 14, align: 'center', valign: 'middle', margin: 0, objectName: 'Answer' });
  };
  put(node, x, y);
};
const MARK = { s: '✓', r: '…', f: '✗' };
const treeKey = (s, x, y, states) =>
  (states
    ? [['✓ success', X.OK], ['… running', X.A], ['✗ failure', 'C0392B'], ['not asked', null]]
    : [['decides', X.T], ['asks', X.S], ['acts', X.A]]
  ).forEach((k, i) => {
    D.card(s, x + i * 1.42, y + 0.05, 0.2, 0.2, { fill: k[1] || X.W, line: k[1] ? undefined : 'AEB9C2', r: 0.03, name: 'Key' });
    D.txt(s, k[0], { x: x + i * 1.42 + 0.28, y, w: 1.12, h: 0.3, fontSize: 14, color: X.G, valign: 'middle' });
  });
const bars = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, series.map((q) => ({ name: q[0], labels, values: q[1] })), {
    x, y, w, h,
    barDir: o.dir || 'col',
    barGrouping: o.group || 'stacked',
    barGapWidthPct: o.gap ?? 60,
    chartColors: series.map((q) => q[2]),
    ...D.chartFonts,
    catAxisLabelFontSize: 14,
    valAxisLabelFontSize: 13,
    valAxisMinVal: 0,
    valAxisMaxVal: o.max,
    valAxisMajorUnit: o.unit,
    valAxisLabelFormatCode: o.fmt || 'General',
    showValue: o.values !== false,
    dataLabelFormatCode: o.vfmt || o.fmt || 'General',
    dataLabelFontSize: 14,
    dataLabelColor: o.vcol || X.W,
    dataLabelFontBold: true,
    showLegend: series.length > 1,
    legendPos: 'b',
    legendFontSize: 14,
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt,
    catAxisTitleFontSize: 14,
    catAxisTitleColor: X.G,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt || o.title,
    objectName: o.title,
  });

(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    [{ text: NAME, options: { fontSize: 46 } }],
    ['Introduction to Robotics, lecture C6, part 1', 'Layers, behaviour trees, delays, and what to do when something breaks', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows a hotel corridor at night. A small robot brings an order to a room. One door is open, and light falls on the floor. This robot is our example for the whole lecture.

Ask: "What does this robot have to decide during the next minute?" Collect ten answers on the board and leave them there. Typical answers: which way, how fast, whether the open door matters, what to do if the guest does not open, whether the battery is enough. In a few minutes we sort them by how much time there is for each of them.

WHERE WE ARE
In the lectures C3 to C5 we built the parts: seeing, localising, mapping, finding a path. Each part worked alone. Today we ask who calls them, in which order, how fast, and what happens when one of them fails.

HOW C6 IS DIVIDED
Part 1, this deck: architectures (C6.1), state machines and behaviour trees (C6.2), the news “a guest!” on its way to the motor (C6.3), faults and recovery (C6.7).
Part 2: warehouse robot and self-driving car (C6.4), task planning (C6.5), language models as planners (C6.6).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (C6.G1 to C6.G10) are for readers who want definitions, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 220 minutes. The four topics need 44 + 60 + 44 + 40 = 188 minutes, the first six slides 11, the exercise, the take-home sentences, the quiz and the words 22. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, C6.1 and C6.2 (about 115 minutes); then C6.3, C6.7, exercise and quiz (about 105 minutes). The exercise can start after the first session: it needs C6.2, and from C6.7 the idea that silence needs a time limit.

SHORT VERSION (about 2 hours): slides 1 to 5; in C6.1 slides 7 to 9, 11 to 14, 16 and 18; in C6.2 slides 22 to 28, 31 and 33 to 36; in C6.3 slides 42 to 44, 46 to 49, 53 and 55; in C6.7 slides 58 to 60, 63 and 67 to 69; at the end slides 72, 73, 75 and 77. The other slides are for reading at home.

WHAT THEY NEED: adding, multiplying, percentages. Laser, map and path planner are explained again in one sentence where they appear.`,
  );
  H.roadmap(s, [
    ['C6.1', 'Who thinks slowly, and who reacts fast?', 'Plans, reflexes, and robots with several layers', '44 min', X.T],
    ['C6.2', 'How do you write down behaviour?', 'State machines and behaviour trees', '60 min', X.S],
    ['C6.3', 'How old is a decision?', 'The news “a guest!” on its way to the wheels', '44 min', X.A],
    ['C6.7', 'What if something breaks?', 'Finding faults, repairing them, calling for help', '40 min', DAMB],
  ]);
  D.txt(s, '**This week in simulation:** a hotel robot that works well on a perfect day. You make it survive the other days.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 17 });
  D.txt(s, 'Start, exercise and quiz: about 30 minutes more. C6.4 to C6.6 are in part 2.', { x: 0.6, y: 6.25, w: 12.1, h: 0.35, fontSize: 15, color: X.G });

  s = D.slide(
    'Text left',
    'The robot of today brings orders to hotel rooms',
    [
      'A **laser scanner** measures the distance to walls and people, 10 times per second.',
      'A **bumper** feels when the robot touches something.',
      'A **gyroscope** measures how fast the robot turns.',
      'Two wheels drive it at up to 1 metre per second. A small computer runs the programs, and a small controller next to the motors keeps the speed.',
      'It is an invented robot with ordinary values. All delays and success rates in this lecture are computed for it.',
    ],
    `THE EXAMPLE ROBOT (1 min)
The four sensors and the wheels come back in all four topics, so show them once.

The numbers are ordinary for small indoor robots, but they belong to no product. This is said on the slide, and the same is true for every delay and every success rate of this lecture: they are results of our own calculations.

The robot of the exercise is similar. It drives at 0.8 m/s.

How the sensors work: lecture A3. How two wheels steer a robot: B1.`,
  );
  await fig(s, A + 'C6_part1_opening_robot.png', 'Top view of a round robot with laser scanner, bumper, gyroscope, battery, computer and two driven wheels', { cap: 'Seen from above. The robot drives to the right.', key: 'Sensors in **teal**, the computer in **violet**, the drive in **orange**.', fs: 17 });

  s = D.slide(
    'Text top',
    'One evening, decisions of very different speed',
    ['The robot decides all the time, but not everything is equally urgent. On this scale each step to the right means ten times more time.'],
    `TIME SCALES (3 min)
Take the answers from the board and let the students place them on the axis. The times are examples, not measurements.

From left to right:
10 milliseconds: the speed of the wheels is corrected, a hundred times per second.
50 milliseconds: a suitcase stands in the way. Steer a little to the left.
1 second: which corridor leads to the lift?
10 seconds: the guest does not open. Knock again, or go?
2 minutes: two orders came in. Which room first?
1 hour: is there time to charge before breakfast?

Between the fastest and the slowest decision lies a factor of 360,000. One single program that does everything in one loop would have to run at the speed of the fastest decision, and each time it would also have to think about breakfast. So robots have several loops with different speeds.

Compare with yourself: you walk without thinking about your feet, you avoid a person without stopping your conversation, and at the same time you know that you want to be home by six.`,
  );
  {
    const t0 = 0.005, t1 = 9000, x0 = 0.9, x1 = 12.4, y = 4.35;
    const px = (t) => x0 + ((x1 - x0) * Math.log10(t / t0)) / Math.log10(t1 / t0);
    D.line(s, x0, y, x1, y, { w: 3, color: X.INK, arrow: true });
    [
      [0.01, '10 ms', 'Are the wheels fast enough?', X.A, 0],
      [0.05, '50 ms', 'A suitcase! A little to the left', X.S, 1],
      [1, '1 s', 'Which corridor goes to the lift?', X.T, 0],
      [10, '10 s', 'The door stays closed. Knock again?', X.T, 1],
      [120, '2 min', 'Two orders. Which room first?', X.T, 0],
      [3600, '1 h', 'Charge now or after breakfast?', X.T, 1],
    ].forEach(([t, l, q, col, dn]) => {
      const x = px(t),
        w = 2.55,
        bx = Math.max(0.6, Math.min(12.73 - w, x - w / 2)),
        by = dn ? 5.0 : 2.55;
      D.line(s, x, y, x, dn ? by : by + 1.0, { color: col, w: 2 });
      D.card(s, bx, by, w, 1.0);
      D.txt(s, q, { x: bx + 0.12, y: by, w: w - 0.24, h: 1.0, fontSize: 16, valign: 'middle', align: 'center' });
      D.dot(s, x - 0.13, y - 0.13, 0.26, col);
      D.txt(s, l, { x: x - 0.6, y: dn ? y - 0.55 : y + 0.2, w: 1.2, h: 0.35, fontSize: 17, bold: true, color: col, align: 'center' });
    });
  }
  D.txt(s, 'From 10 milliseconds to 1 hour is a factor of 360,000.', { x: 0.6, y: 6.35, w: 12.1, h: 0.35, fontSize: 16, color: X.G });

  s = D.slide(
    'Text top',
    'The whole loop, and the lecture for each part',
    ['You have met most boxes in earlier lectures. The violet one is new: it decides what should happen now. The others find out how.'],
    `THE WHOLE LOOP (2 min)
Walk once around the loop with one example: a guest puts a suitcase in the corridor.
The laser (A3) sees points. Localisation and map (C3, C4) say: something new at 3 metres. The decision box says: we still want to go to room 202. The path planner (C5) finds a way around it. The controller (B1) turns the path into wheel speeds. The motors (A4) push. The world changes, and the laser looks again.

THREE QUESTIONS THAT SUCH DRAWINGS LEAVE OPEN, and that are the subject of today:
1. Who starts the boxes, and who stops them? (C6.1, C6.2)
2. How long does one round take? (C6.3)
3. What happens if one box answers nothing, or something wrong? (C6.7)

ADVICE for a graduation project: build the complete, simple loop first and improve single boxes later. On the first day a robot that does everything badly is better than a robot on the last day that sees well and does not move.`,
  );
  {
    const B = [
      ['Sensors', 'A3', 0.6, X.S],
      ['What is where?', 'C3, C4', 3.1, X.S],
      ['Which way?', 'C5', 5.6, X.T],
      ['How fast?', 'A2, B1, B2', 8.1, X.T],
      ['Motors', 'A4', 10.6, X.A],
    ];
    B.forEach((b, i) => {
      box(s, b[0], b[1], b[2], 3.85, 2.13, 0.95, b[3], { fs: 17, fs2: 14 });
      if (i < 4) D.line(s, b[2] + 2.15, 4.32, b[2] + 2.48, 4.32, { arrow: true, w: 2.5, color: X.INK });
    });
    box(s, 'What now?', 'today: C6', 4.7, 2.3, 3.93, 0.95, X.T, { fs: 20, fs2: 14 });
    D.line(s, 4.6, 3.83, 5.3, 3.27, { arrow: true, w: 2.5, color: X.INK });
    D.line(s, 6.66, 3.27, 6.66, 3.83, { arrow: true, w: 2.5, color: X.INK });
    D.line(s, 8.0, 3.27, 8.9, 3.83, { arrow: true, w: 2.5, color: X.INK });
    box(s, 'The world', 'suitcases, guests, wet floors', 4.7, 5.45, 3.93, 0.85, 'DCE3E8', { color: X.INK, fs: 17, fs2: 14 });
    D.line(s, 11.66, 4.82, 11.66, 5.87, { w: 2.5, color: X.INK });
    D.line(s, 11.66, 5.87, 8.67, 5.87, { arrow: true, w: 2.5, color: X.INK });
    D.line(s, 4.66, 5.87, 1.66, 5.87, { w: 2.5, color: X.INK });
    D.line(s, 1.66, 5.87, 1.66, 4.84, { arrow: true, w: 2.5, color: X.INK });
    D.txt(s, '**How long does one round take?**  C6.3', { x: 0.6, y: 6.42, w: 5.9, h: 0.35, fontSize: 16 });
    D.txt(s, '**What if one box is silent?**  C6.7', { x: 6.83, y: 6.42, w: 5.9, h: 0.35, fontSize: 16, align: 'right' });
  }

  D.courseMap(
    'C6',
    `COURSE MAP (1 min)
C6 puts the parts of the course together. It uses sensors (A3), mobile robots (B1), ROS 2 (C1), localisation and maps (C3, C4) and planning (C5).

What comes from here: C7 to C9 look at special kinds of decisions (optimal motion, uncertainty, self-driving cars). D3 replaces some boxes of the loop by learned models. E1 has many robots, E3 is about safety, E4 about reliability of whole systems.`,
  );

  // ════════════════ C6.1
  D.section('C6.1 Architectures', 'C6.1');
  s = opener(
    'C6.1',
    'Who thinks slowly, and who reacts fast?',
    ['Thinking takes time, and the world does not wait. How much should a robot think before it moves? The answer shapes its **architecture**: how its programs are divided and connected.'],
    'About 44 minutes',
    `Transition slide (1 min).
Three circles, three speeds. The outer light needs one turn, the middle one three, the inner one nine. The outer one is the plan, the inner one keeps the wheels turning.

Ask: "Which circle can stop for a moment without harm?" The outer one. If the plan comes half a second later, the robot continues with the old one. If the inner circle stops, the wheels are no longer under control.`,
  );
  D.img(s, G + 'C6_part1_slide05_topic1_opener.gif', 7.35, 1.1, 5.4, 5.4, 'Three lights run on circles with three different speeds around a small robot');

  s = D.slide(
    'Text left',
    'First idea: look, think, then act',
    [
      '**Shakey** (1966 to 1972) was the first robot that planned its own actions. It took a picture, built a model of its rooms in the computer, searched for a plan, and then drove.',
      'This is called **deliberative**: sense, plan, act, one after the other.',
      'Such a robot finds routes through a building, and it can say why it does something.',
      'Its weak point: while it thinks, it does not look. The plan is made for the world in the picture.',
    ],
    `SENSE, PLAN, ACT (3 min)
Shakey was built at the Stanford Research Institute. It lived in a few rooms with doors and large simple blocks. From this project come two things of this course: the A* search (C5) and the STRIPS way of describing actions (part 2 of this lecture).

THE FIGURE: the three boxes work one after the other. The time of one round is the sum. The times are examples for our hotel robot: 0.2 s to look, 2 s to think, then 10 s of driving after the plan.

Ask: "Where does this idea still work today?" Wherever the world waits: a robot arm in a closed cell, a rover on Mars, a game of chess, the route of a truck.`,
  );
  [
    ['Look', '0.2 s', X.S],
    ['Think', '2 s', X.T],
    ['Act', '10 s', X.A],
  ].forEach((b, i) => {
    const y = 1.55 + i * 1.35;
    box(s, b[0], null, 6.2, y, 2.6, 0.95, b[2], { fs: 22 });
    D.txt(s, b[1], { x: 9.05, y, w: 1.6, h: 0.95, fontSize: 24, bold: true, color: b[2], valign: 'middle' });
    if (i < 2) D.line(s, 7.5, y + 0.97, 7.5, y + 1.33, { arrow: true, w: 2.5, color: X.INK });
  });
  D.line(s, 5.95, 4.72, 5.7, 4.72, { w: 2.5, color: X.INK });
  D.line(s, 5.7, 4.72, 5.7, 2.02, { w: 2.5, color: X.INK });
  D.line(s, 5.7, 2.02, 6.15, 2.02, { w: 2.5, color: X.INK, arrow: true });
  D.card(s, 5.7, 5.5, 3.42, 1.0);
  D.txt(s, '**Good** when the world waits: chess, a closed work cell', { x: 5.9, y: 5.5, w: 3.05, h: 1.0, fontSize: 16, valign: 'middle' });
  D.card(s, 9.31, 5.5, 3.42, 1.0);
  D.txt(s, '**Bad** when people walk through the plan', { x: 9.51, y: 5.5, w: 3.05, h: 1.0, fontSize: 16, valign: 'middle' });
  src(s, `${cites('sri_shakey', 'nilsson1984')}. Times: example.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'While the robot thinks, a person walks 2.8 metres',
    [
      'The robot takes a picture of the corridor. Then it computes a plan for 2 seconds.',
      'A person walks about 1.4 metres per second. After 2 seconds she is 2.8 metres away from the place in the picture.',
      'The plan leads around a place that is empty now, and straight into the person.',
      'Planning faster helps, but a map and a plan always describe the past.',
    ],
    `CALCULATE WITH THE CLASS (3 min)
1.4 m/s times 2 s = 2.8 m. The dashed violet line is the plan. It was correct for the picture.

WALKING SPEED: healthy adults walk at 0.94 to 1.43 m/s on average, depending on age and sex (a summary of 41 studies). We use 1.4 as a rounded, rather fast value.

Ask: "How long may the thinking take if the person should move less than 10 centimetres?" 0.1 / 1.4 = 0.07 seconds.

Ask: "Does it help to plan again and again?" Yes, and robots do this (once per second in the navigation program of C6.2). But a person can step out of a door between two plans.`,
  );
  await fig(s, G + 'C6_part1_topic1_thinking_and_walking.gif', 'A robot computes a plan for two seconds. In this time a person walks 2.8 metres, into the planned way', { cap: 'The faded person is the one in the picture.', key: '2 s × 1.4 metres per second = **2.8 metres**', src: `Walking speed: ${cites('bohannon2011')}.` });

  s = D.slide(
    'Text left',
    'Second idea: simple rules, and no plan',
    [
      'In 1986 Rodney Brooks proposed the opposite: connect the sensors with the motors through simple rules, without one large model of the world.',
      'This is called **reactive**. A sensor value goes in, a movement comes out.',
      'Such a robot is fast, and several rules together look lively.',
      'But these three rules have no memory and no goal. The robot can drive into the same dead end again and again.',
    ],
    `REACTIVE ROBOTS (3 min)
Read the code with the class. The functions laser, turn, steer and drive come with the robot. Plus means left, minus means right. This robot keeps away from most walls, and it arrives nowhere on purpose. The distances are in metres.

ASK: "Where does it fail?" A thin table leg between the three directions, a glass door, a corner where left and right change with every measurement. Three rules are a sketch, no finished program.

Brooks called his architecture subsumption: rules in layers, where a higher layer can take over from a lower one. More about it in C6.G1.

DEMONSTRATION on paper: draw a floor plan with one door and a dead end. A coin is the robot. One student moves it and follows only two rules: move straight on; if the coin touches a line, turn a quarter to the right. Does it find the door? Then ask: "Which single piece of information would help most?" Usually: where the door is, and where I have already been. That is a goal and a memory.

LINK TO MACHINE LEARNING: a neural network that turns one camera picture directly into a steering angle is reactive too, however many layers it has. It knows only the present picture, unless you give it memory and a goal as inputs.`,
  );
  D.code(
    s,
    `while True:
    left, front, right = laser()

    if front < 0.4:             # wall ahead
        turn(1 if left > right else -1)
    elif min(left, right) < 0.3:  # too close
        steer(0.2 if left > right else -0.2)
    else:
        drive(0.5)              # nothing special`,
    5.7, 1.35, 7.03, 3.3, 16,
  );
  D.card(s, 5.7, 4.85, 3.42, 1.55);
  D.txt(s, ['[[k|Can]]', 'Keep away from most walls and people, on a very cheap computer'], { x: 5.9, y: 4.95, w: 3.05, h: 1.4, fontSize: 16, paraSpaceAfter: 3 });
  D.card(s, 9.31, 4.85, 3.42, 1.55);
  D.txt(s, ['[[a|Cannot]]', 'Go to room 202. Remember that this way was a dead end'], { x: 9.51, y: 4.95, w: 3.05, h: 1.4, fontSize: 16, paraSpaceAfter: 3 });
  src(s, `${cites('brooks1986')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C6.G1', 'Architectures');

  s = D.slide(
    'Title only',
    'Three robots, the same corridor',
    null,
    `THE THREE ROBOTS (3 min)
It is a small simulation, computed with the same world for all three robots. Speed 1 m/s.

LEFT: a reactive robot that also knows the direction of the goal, a little more than the three rules of the last slide. It keeps away from walls. It has no map.
MIDDLE: the robot has a map and plans the shortest way with A* (lecture C5). The plan is 10.6 metres long. Then it drives after the plan.
RIGHT: the same plan, and a reflex that stops the robot when a person is directly in front of it.

Let it run twice. Ask before the end: "Which one arrives?" Do not explain yet, the next slide does.

The green circle is the goal. The amber dot is a person who walks from left to right.`,
  );
  D.img(s, G + 'C6_part1_slide08_topic1_archi.gif', 1.15, 1.25, 10.25, 5.29, 'Three robots in the same corridor: the first is stuck in a dead end, the second hits a person after 8 seconds, the third arrives after 13 seconds');
  D.txt(s, 'Green circle: goal. Amber: a person walks through. Own simulation, 1 metre per second.', { x: 1.15, y: 6.58, w: 11, h: 0.35, fontSize: 15, color: X.G });

  s = D.slide(
    'Title only',
    'Each idea fails in its own way, and both together arrive',
    null,
    `WHY? (3 min)
"What is the robot on the left doing wrong?" It follows its rule: go towards the goal and away from walls. At the end of the alley both wishes are equally strong and opposite. Mathematicians call this a local minimum. You may know it from training neural networks: gradient descent can get stuck for the same reason.

"Would it help the second robot to plan again every two seconds?" A little. But a person can appear in less than two seconds.

"Is the third robot perfect?" No. If a person stands in the corridor and talks on the phone for ten minutes, it waits for ten minutes. For this we need somebody above who says: this takes too long, find another way. That is topic C6.7.

THE TIMES: 10.6 m at 1 m/s are 10.6 s. The third robot waited for the person and needs 13 s.`,
  );
  [
    ['Only reflexes', 'stuck', 'The goal pulls it forward, the wall pushes it back. Both are equally strong, and it stands still. It cannot know that the way around exists.', X.A],
    ['Only a plan', 'collision after 8 s', 'The map shows the way around the wall. The person is not in the plan, and while it drives, the robot does not look.', X.A],
    ['Both', 'arrives after 13 s', 'The plan shows the way, the reflex waits for the person. It needs 2 seconds longer than planned.', X.OK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.4, 3.91, 4.1);
    D.txt(s, r[0], { x: x + 0.25, y: 1.6, w: 3.4, h: 0.45, fontSize: 22, bold: true });
    D.txt(s, r[1], { x: x + 0.25, y: 2.15, w: 3.4, h: 0.4, fontSize: 18, bold: true, color: r[3] });
    D.txt(s, r[2], { x: x + 0.25, y: 2.8, w: 3.41, h: 2.5, fontSize: 18 });
  });
  D.txt(s, 'The plan knows a lot and is slow. The reflex knows little and is fast. A robot among people needs both.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 19, bold: true });

  s = D.slide(
    'Text left',
    'Today: three layers with three clocks',
    [
      'Robots that work among people are usually built in **layers**. The upper ones are slow and know a lot. The lower ones are fast and know little.',
      '[[t|Top, once per second:]] where to, and along which corridor?',
      '[[s|Middle, 20 times:]] which speed now, around this suitcase?',
      '[[a|Bottom, 100 times:]] do the wheels really turn that fast?',
      'At 560 milliseconds the wheels meet a door sill. The bottom layer corrects it alone.',
    ],
    `LAYERS (4 min)
The animation shows one second. The wheel speed is simulated: a program with 100 steps per second follows the wish of the middle layer. The sill pulls the speed down by about 0.1 m/s. 60 milliseconds after the bump the speed is almost right again.

INSIDE THE MOTOR there is one more loop, for the current. It is faster still and sits in the motor electronics (A4). We do not count it here.

COMPARE WITH A RESTAURANT: the owner decides the menu once a month, the chef plans the evening, the cook turns the steak now.

A RULE OF THUMB: each lower layer runs several times faster than the one above, here 20 and 5 times. Then the upper one can treat the lower one as if it obeyed at once.

WHERE THEY LIVE: the lowest one on a small controller next to the motor. The middle one in a program on the robot. The top one there too, or on another computer, because it may be late.`,
  );
  await fig(s, G + 'C6_part1_topic1_three_clocks.gif', 'One second in three layers: one decision on top, 20 in the middle, 100 at the wheels. At 560 milliseconds a door sill disturbs the wheels', { cap: 'Own simulation of one second.', key: 'The upper two layers never hear about the door sill.' });
  D.deeper(s, 'C6.G1', 'Three layers');

  s = D.slide(
    'Title only',
    'What each layer knows, and how late it may be',
    null,
    `KNOWLEDGE AND TIME (2 min)
Read the table by columns. Knowledge grows upwards, and so does the time for an answer.

Ask: "Why not give the lowest layer the whole map, too?" It could not use it in 10 milliseconds, and it does not need it to turn a wheel.

Ask: "What happens if the top layer is one second late?" The robot continues with the last wish for a moment. Every layer should know how long an old wish is still good. After that it slows down and stops.

The computer column is typical, not a rule.`,
  );
  D.table(
    s,
    [
      ['Layer', 'What it knows', 'Time for an answer', 'Runs on'],
      ['[[t|Where to?]]', 'The whole building, the orders', 'Seconds', 'Robot computer, or a server'],
      ['[[s|Which way round?]]', 'The next few metres', '0.05 to 0.1 seconds', 'Robot computer'],
      ['[[a|Turn the wheels]]', 'Its own wheels, the nearest obstacle', '0.01 seconds, always', 'Small motor controller, robot computer'],
    ],
    { x: 0.6, y: 1.5, w: 12.13, colW: [2.8, 3.6, 2.7, 3.03], fs: 18, rowH: [0.55, 0.85, 0.85, 0.85] },
  );
  D.card(s, 0.6, 5.1, 12.13, 1.2);
  D.txt(s, '**What if a wish does not arrive?** The layer below may use the old one for a short, fixed time. Then it slows down and stops. Every wish needs a date of expiry.', { x: 0.9, y: 5.1, w: 11.5, h: 1.2, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Wishes go down, “I cannot” comes back up',
    [
      'A layer gives the next one a **wish**, without the details: “0.6 metres per second, slightly left”.',
      'The layer below knows better how to do it. It also knows first when it does not work.',
      'So it must be able to answer **“I cannot”**, with a reason.',
      'Without this answer the upper layer waits for a robot that stands in front of a closed corridor.',
    ],
    `REPORTING FAILURE (3 min)
Two rules for programmers:
1. A wish, not an instruction: "0.6 m/s, slightly left", not "motor 1: 2.3 ampere". Then the wheel layer can change without a change above.
2. Every function of a robot needs a way to report failure, with a reason. This becomes the central idea of C6.2: failure is an answer.

EXAMPLES: "The corridor is blocked" is information for the top layer only: it knows the second corridor. "One wheel slips" is corrected at the bottom, but the layers above should know it, because the position is now uncertain.

Ask: "Who in a company is most dangerous for a project?" The one who never says that something does not work.`,
  );
  [
    ['Where to?', X.T, 1.45],
    ['Which way round?', X.S, 3.35],
    ['Turn the wheels', X.A, 5.25],
  ].forEach((b) => box(s, b[0], null, 7.6, b[2], 3.2, 0.95, b[1], { fs: 19 }));
  [
    ['“to room 202, left corridor”', '“the corridor is blocked”', 2.42],
    ['“0.6 m/s, slightly left”', '“one wheel slips”', 4.32],
  ].forEach((r) => {
    D.line(s, 8.4, r[2], 8.4, r[2] + 0.9, { arrow: true, w: 3, color: X.INK });
    D.line(s, 10.0, r[2] + 0.9, 10.0, r[2], { arrow: true, w: 3, color: 'C0392B' });
    D.txt(s, r[0], { x: 5.6, y: r[2], w: 2.7, h: 0.9, fontSize: 16, valign: 'middle', align: 'right' });
    D.txt(s, r[1], { x: 10.1, y: r[2], w: 2.7, h: 0.9, fontSize: 16, valign: 'middle', color: 'C0392B', bold: true });
  });

  s = D.slide(
    'Text left',
    'Who gets the wheels? The smallest speed wins',
    [
      'Several programs want something from the wheels at the same moment.',
      'The path program wishes 0.8 metres per second. The check for obstacles sees a guest and allows 0.2. The bumper feels contact and allows nothing.',
      'The last program before the wheels takes the **smallest** number. A rule that decides between wishes is called **arbitration**.',
      'So the planner may make a mistake. A wish that is too fast is cut before it reaches the wheels.',
    ],
    `WHO HAS THE LAST WORD (3 min)
Ask: "Why the minimum and not the average?" Because of the guest. The average of 0.8, 0.2 and 0 is 0.33 m/s.

IN ROS 2: the navigation package Nav2 has a separate program for the check, the Collision Monitor. It sits between the controller and the wheels, and it works directly with the sensor data, without the map.

THE ORDER IS OUR DECISION, for robots among people. Brooks did it the other way round: in his robots a higher layer could take over from a lower one (C6.G1).

THE BUMPER HERE is an input of an ordinary program. It can spare the furniture. It is no protection of people: a bumper with that job is a protective device of its own, made and tested for it, and it acts without our program (next slides, and lecture E3).

Ask: "Can such a rule also do harm?" Yes: a robot that stops on a railway crossing, or a drone whose motors are switched off in flight. Stopping is not always safe. We come back to this in C6.7.`,
  );
  [
    ['Path program', 'wishes 0.8 m/s', X.T, 1.5],
    ['Obstacle check', 'allows 0.2 m/s', X.S, 3.0],
    ['Bumper', 'allows 0.0 m/s', X.S, 4.5],
  ].forEach((b) => {
    box(s, b[0], b[1], 5.7, b[3], 2.75, 1.05, b[2], { fs: 18, fs2: 16 });
    D.line(s, 8.47, b[3] + 0.52, 9.25, 3.52 + (b[3] - 3.0) * 0.25, { arrow: true, w: 2.5, color: X.INK });
  });
  D.dot(s, 9.3, 2.97, 1.1, X.INK, 'min', { fs: 22 });
  D.line(s, 10.42, 3.52, 10.9, 3.52, { arrow: true, w: 2.5, color: X.INK });
  box(s, 'Wheels', '0.0 m/s', 10.95, 3.0, 1.78, 1.05, X.A, { fs: 19, fs2: 17 });
  D.card(s, 5.7, 5.85, 7.03, 0.65);
  D.txt(s, 'The average would be 0.33 m/s, towards the guest.', { x: 5.95, y: 5.85, w: 6.6, h: 0.65, fontSize: 18, valign: 'middle' });
  src(s, `Obstacle check in ROS 2: ${cites('nav2_collision_monitor')}.`, 5.7, 6.6, 7.03);
  D.deeper(s, 'C6.G2', 'Who gets the wheels');

  s = D.slide(
    'Text left',
    'The planner proposes, a small check permits',
    [
      'This is the complete check in front of the wheels. It has eight lines.',
      'One can read it, test every branch, and say in advance what it does. Without a valid number (**nan**) it stops.',
      'For a planner with 100,000 lines, or a neural network with billions of parameters, this is much harder.',
      'So the limit sits in the small program, and as close to the wheels as possible.',
    ],
    `THE CHECK (3 min)
Go through the function with the three numbers of the table. "nearest" is the smallest distance of the last laser scan in the direction of travel, in metres. The limits 0.5 and 1.5 are examples. They come from time and braking, which we compute in C6.3: with the reflex on the short road, a robot at 0.2 m/s and a person who walks towards it need together about 0.44 m until the robot stands, so 0.5. From 0.8 m/s they need about 1.12 m, so 1.5.

WHY THE LAST LINE IS THE STOP: a function like this must be safe for every input. A broken sensor often gives "nan" (not a number). Questions such as "nan < 0.5" and "nan > 1.5" are both answered with False, so nan falls through all of them. Written the other way round ("if nearest < 0.5: stop ... else: wish"), the function would allow full speed for nan. Here driving needs a clear yes, and everything else is a stop.

LET THE CLASS TEST IT: which inputs do you need to run through every branch? Four: bumper True; nearest 3.0; nearest 1.0; nearest 0.3. This is a good start and no full proof. Test also float("nan") (0.0), exactly at the limits (0.5 gives 0.0, and 1.5 gives 0.2), and a negative wish: it passes, and a laser that looks forwards does not see what is behind the robot.

Ask: "What is missing?" The case that the laser has been silent for a while. Then "nearest" is an old number that still looks good. The program that calls the check must ask for the age first, and give 0.0 when the last scan is too old. This is the subject of C6.7. Also: this version is for driving forward only.

FOR SPECIALISTS: when v is reduced, the turning speed has to be reduced by the same factor, otherwise the robot leaves its path (C6.G2).`,
  );
  D.code(
    s,
    `# driving forwards
def safe_speed(wish, nearest, bumper):
    if bumper:             # contact
        return 0.0
    if nearest > 1.5:      # metres: free
        return wish
    if nearest > 0.5:      # somebody is near
        return min(wish, 0.2)
    return 0.0             # too close, or nan`,
    5.7, 1.35, 7.03, 2.95, 16,
  );
  D.table(
    s,
    [
      ['Wish', 'Nearest obstacle', 'Bumper', 'Allowed'],
      ['0.8 m/s', '3.0 m', 'no', '**0.8 m/s**'],
      ['0.8 m/s', '1.0 m', 'no', '**0.2 m/s**'],
      ['0.8 m/s', '1.0 m', 'contact', '**0.0 m/s**'],
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [1.5, 2.23, 1.6, 1.7], fs: 17, rowH: 0.47 },
  );
  D.deeper(s, 'C6.G2', 'A guard over a planner');

  s = D.slide(
    'Text left',
    'A reflex in ordinary software is no safety function',
    [
      'Our check is an ordinary program. If the main computer hangs, so does the check.',
      'If a **safety function** fails, the risk of harm rises at once. So it is separate, tested, and acts by itself.',
      'The red **emergency stop** is an additional measure: a person must see the danger and press.',
    ],
    `REFLEX AND SAFETY FUNCTION (3 min)
This slide prevents a dangerous misunderstanding: "a small check permits" is a good way to build software. It does not make a machine safe in the sense of the law and the standards.

WHAT MAKES THE DIFFERENCE is not "software or no software". A certified safety controller also runs software. The difference is what happens when it fails: a safety function is developed, tested and proved for its job, it does not need the main computer, and it acts by itself. It can also be a circuit without any program.

NAV2: the README of the Collision Monitor says that it does not provide hard real-time safety certifications. It works at the level of the CPU, with any sensor.

THE EMERGENCY STOP is an additional measure. It backs up the other protections and replaces none of them. It has its own standard (ISO 13850). It has priority over all other functions of the normal work, and no program may block it. But it must not weaken other protections, for example the release of a person who is trapped. It stays active until somebody resets it. The reset starts nothing: a person has to give a new order to start.

THE QUESTION IN THE GREY BOX is a question for the drawing board. Nobody tests it with people in the corridor. A good answer has two parts:
1. The motor controller stops the wheels when no new order comes for a fixed time (C1.1). This helps the robot and the furniture. If the robot can hurt somebody, this stop has to be a safety function too.
2. People are protected by a function that sees them without the main computer: a safety scanner and a safety controller take the power from the drive.
"The emergency stop" is a wrong answer: perhaps nobody has seen that the computer hangs.

Which functions a robot needs, and how reliable they have to be, follows from a risk assessment. That is lecture E3.`,
  );
  D.table(
    s,
    [
      ['', 'Reflex, ordinary software', 'Safety function'],
      ['Runs on', 'main computer', 'separate, certified parts'],
      ['Computer hangs', 'reflex gone', 'still stops the robot'],
      ['Job', 'keep a distance', 'stop before a person is hurt'],
      ['Example', 'our eight lines of code', 'safety scanner with safety controller'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.55, 2.74, 2.74], fs: 16, rowH: [0.5, 0.8, 0.8, 0.8, 0.9] },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.9);
  D.txt(s, 'On paper: the main computer fails. **What stops the robot?**', { x: 5.95, y: 5.5, w: 6.55, h: 0.9, fontSize: 17, valign: 'middle' });
  src(s, `${cites('nav2_collision_monitor', 'iso13849-1-2023', 'iso13850-2015', 'eu2023-1230')}. More in lecture E3.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C6.G8', 'What the standards say');

  s = D.slide(
    'Text left',
    'Where would you put a neural network?',
    [
      'Learned parts can sit in every layer. What counts is how long they need for one answer.',
      '[[t|On top:]] a large model understands “the guest in 202 is asleep, leave the soup at the door”.',
      '[[s|In the middle:]] a network turns camera pictures into the next piece of movement.',
      '[[a|At the bottom:]] a small network keeps a walking robot in balance.',
      'The last check stays a few readable rules.',
    ],
    `LEARNING AND LAYERS (3 min)
THE CALCULATION: a model that needs 1 second for an answer cannot steer around a person who appears 1 metre in front of a robot that drives at 1 m/s, however clever it is.

THE NUMBERS
50 per second: the walking policy of Rudin and colleagues (2022) runs at 50 Hz, and a motor controller works below it.
10 and 120 per second: in the humanoid model GR00T N1 (2025) a vision-language model runs at 10 Hz on a strong graphics card, and the part that makes the movements gives out 120 motor commands per second.
The values for "seconds" on top depend on model and computer; D4 is about this.

A PATTERN, "slow and fast": the slow model gives a wish: a goal, a sentence, a picture of the result. The fast one follows it until the next wish comes.

THE LAST WORD in this picture is the last word among our own programs. A safety function for people stands outside of it and does not ask any of these four layers (slide before).

Ask: "What should the middle layer do if the top one says nothing for ten seconds?" Finish the present step, stand still at the side, and report.`,
  );
  [
    ['Understands the wish', 'large model, seconds', 'may be late', X.T],
    ['Sees and steers', '10 to 120 answers per second', 'must be punctual', X.S],
    ['Keeps the balance', 'about 50 answers per second', 'must not stop', X.A],
    ['Checks and limits', 'a few readable rules', 'the last program', X.INK],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.23;
    box(s, r[0], r[1], 5.7, y, 4.35, 1.05, r[3], { fs: 18, fs2: 15 });
    D.txt(s, r[2], { x: 10.25, y, w: 2.5, h: 1.05, fontSize: 17, bold: true, valign: 'middle' });
  });
  src(s, `50 per second: ${cites('rudin2022')}. 10 and 120: ${cites('nvidia2025gr00t')}.`, 5.7, 6.4, 7.03);

  const EIGHT = [
    'A child runs in front of the robot',
    'The lift is out of order',
    'One wheel slips on a wet spot',
    'A suitcase stands in the corridor',
    'The battery lasts ten more minutes',
    'The guest says “come back later”',
    'The corridor is completely blocked',
    'The laser has been silent for half a second',
  ];
  s = D.slide(
    'Text top',
    'Your turn: which layer decides this?',
    ['Give each case to a layer: **top** (seconds), **middle** (a tenth of a second) or **bottom** (at once, without asking). For two of them one layer is not enough.'],
    `CLASS EXERCISE (4 min)
Two minutes in pairs, then raise hands: one finger for top, two for middle, three for bottom. The answers are on the next slide.

Let the students write the letters T, M, B on paper before they talk.`,
  );
  EIGHT.forEach((t, i) => {
    const x = 0.6 + (i % 2) * 6.18, y = 2.3 + Math.floor(i / 2) * 1.08;
    D.card(s, x, y, 5.95, 0.93);
    D.dot(s, x + 0.2, y + 0.19, 0.55, X.DK, String(i + 1), { fs: 18 });
    D.txt(s, t, { x: x + 0.95, y, w: 4.85, h: 0.93, fontSize: 19, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'The answers: the time decides, and layers talk to each other',
    null,
    `ANSWERS (3 min)
1 A child: BOTTOM. The reflex brakes. The middle layer may plan a new curve afterwards. This is the answer for our own programs. That the child is not hurt must not depend on them: it is the job of a safety function (C6.1, E3).
2 The lift: TOP. New way, or the order cannot be delivered.
3 Wheel slips: BOTTOM for the speed. But the layers above must know, because the position is now uncertain. First case with two layers.
4 Suitcase: MIDDLE. Go around it.
5 Battery: TOP. Finish the order or go home?
6 "Come back later": TOP. Needs understanding, and has time.
7 Blocked: TOP. Second case with two layers: at first it looks like number 4. The middle layer notices that it finds no way and reports "I cannot".
8 Silent laser: BOTTOM. Brake at once: without the laser the robot does not know who is in front of it. Then the top decides how to go on.

Other answers can be right if the reason is good. The question is always: how much time is there, and who knows enough?`,
  );
  [
    [
      [0, '[[a|Bottom]]', 'No time to ask'],
      [1, '[[t|Top]]', 'Needs another way'],
      [2, '[[a|Bottom]], tells the others', 'The position is now uncertain'],
      [3, '[[s|Middle]]', 'There is room around it'],
    ],
    [
      [4, '[[t|Top]]', 'Finish the order or go home?'],
      [5, '[[t|Top]]', 'Needs understanding, has time'],
      [6, '[[s|Middle]] notices, [[t|top]] decides', 'Only the top knows another corridor'],
      [7, '[[a|Bottom]]', 'Driving blind is dangerous'],
    ],
  ].forEach((g, k) => D.table(
    s,
    [['Case', 'Layer', 'Why'], ...g.map((r) => [`**${r[0] + 1}** ${EIGHT[r[0]]}`, r[1], r[2]])],
    { x: 0.6 + k * 6.18, y: 1.5, w: 5.95, colW: [2.35, 1.6, 2.0], fs: 16, rowH: [0.5, 1.0, 1.0, 1.0, 1.0] },
  ));

  // ════════════════ C6.2
  D.section('C6.2 State machines and behaviour trees', 'C6.2');
  s = opener(
    'C6.2',
    'How do you write down behaviour?',
    ['Every single skill of the robot works. Now somebody has to say what comes when, and what comes instead.'],
    'About 60 minutes',
    `Transition slide (1 min).
The light is a question that wanders through a tree: "What shall we do now?" Green means: done. Red means: did not work. Orange means: still working on it. After a short time the question starts again at the top.

Ask: "What happens after the red answer?" The light goes to the neighbour: there is a plan B.`,
  );
  D.img(s, G + 'C6_part1_slide14_topic2_opener.gif', 7.35, 1.1, 5.4, 5.4, 'A light wanders through a tree again and again. The nodes turn green, orange or red');

  s = D.slide(
    'Text left',
    'It starts with “if”, and after ten wishes it is a maze',
    [
      'The first program of our robot is short and clear. Then the wishes come: the guest may be asleep, the battery may be low.',
      'For every wish the programmer adds a variable with yes or no, a **flag**. In every “if” one has to think of all flags.',
      'Five flags have 32 combinations. Ten flags have 1,024. Many of them make no sense, and hardly any was tested.',
      'Can you find the mistake in this program?',
    ],
    `FLAGS (3 min)
Let the students find the mistake. There are several. A good one: the battery becomes low while the robot waits at the door. "waiting" stays True. After charging, the robot stands in the reception and waits for a door to open.

THE CALCULATION: n flags have 2 to the power of n combinations. Most of them make no sense (waiting and driving at the same time), but the program can get into them.

LINK TO SOFTWARE: you know this from user interfaces: isLoading, isError, isOpen. A window that is loading and has failed at the same time. One variable with one state helps there, too.

WHAT WE WANT: a form in which the behaviour of the whole robot fits on one page, in which one can see what it is doing now, and in which a new wish does not touch the old ones.`,
  );
  D.code(
    s,
    `if order and not waiting and not low_battery:
    drive_to(room)
if at_door and not knocked:
    knock()
    knocked = True
    waiting = True
if waiting and door_open:
    waiting = False
    if not low_battery:       # why here?
        hand_over()
if low_battery and not charging:
    drive_to(reception)       # and waiting?`,
    5.7, 1.35, 7.03, 3.75, 15,
  );
  formula(s, 'C6_part1_eq_flags2', 'Two values for each flag: yes or no.', 5.7, 5.3, 7.03, 1.0, { fs: 20, split: 4.3, size: 16 });

  s = D.slide(
    'Text left',
    'State machine: the robot does exactly one thing',
    [
      'Replace all flags by one variable: the **state**. The robot is always in exactly one of them.',
      'An **event** leads from one state to the next. Every arrow has the name of its event. What is not drawn cannot happen.',
      'The drawing fits on a sheet of paper. A hotel manager can read it and ask: “And if the guest does not open?”',
      'Lifts, washing machines and network connections are often written like this.',
    ],
    `STATE MACHINE (4 min)
Follow the orange point: in room 201 the door opens, in room 202 it does not.

Then ask the class: "Which event is missing?" Collect: the way is blocked, the guest refuses the order, the battery is low. Each answer is one more arrow, and each needs a decision. This is the value of the drawing: it shows the gaps BEFORE the robot stands in the corridor.

IN CODE: a dictionary from (state, event) to the next state. Everything that is not in the dictionary is an error, and the program can say so (C6.G5 has the code).

LIBRARIES for ROS 2: YASMIN, for example. In industry, PLC programs have used step chains for decades (lecture B2).

DEMONSTRATION: let a student play the machine. He may only say the name of his state. The class calls events. If there is no arrow, he must not react.`,
  );
  await fig(s, G + 'C6_part1_topic2_state_machine.gif', 'State machine with six states. An orange point moves along the arrows. In room 202 there is no answer for 10 seconds, and the robot leaves a note', { key: '**One state at a time.** The orange point shows where the robot is.' });
  D.deeper(s, 'C6.G5', 'State machine in code');

  s = D.slide(
    'Text left',
    'Every new fault needs an arrow from every state',
    [
      'Take a simple round with six states and six arrows. Now the battery can be low. This can happen in every state, so it needs six more arrows.',
      'The laser can be silent: six more. Somebody presses the stop button: six more.',
      'Three faults add 18 arrows to the first six.',
      'And one question stays open: where does the robot continue after charging?',
    ],
    `STATE MACHINES GROW FAST (3 min)
The number of new arrows is states times events, if every event can happen in every state. The machine on this slide is a simpler relative of the last one: a round with six states, without the note.

THERE ARE BETTER STATE MACHINES. In hierarchical ones (statecharts, David Harel 1987) you draw a box around all six states, and one arrow leaves the box. This solves a large part of the problem, and many industrial systems use it (C6.G5).

The deeper difference to the trees on the next slides: in a state machine each state knows who comes next. In a tree each branch knows only its own job and answers with success or failure. So one can cut out a branch and use it in another robot.

COMPARE WITH PROGRAMMING: an arrow in a state machine is like "goto". A branch in a tree is like a function call that returns.`,
  );
  await fig(s, G + 'C6_part1_topic2_more_arrows.gif', 'State machine with six states. Battery low, laser silent and stop button each add six arrows, together 24 arrows', { key: '6 states × 3 faults = **18 more arrows**', src: `A better drawing for this: statecharts, ${cites('harel1987')}.` });
  D.deeper(s, 'C6.G5', 'Statecharts');

  s = D.slide(
    'Text top',
    'Behaviour tree: every part answers with one of three words',
    ['A **behaviour tree** is another way to write the same job. Its lowest parts, the **leaves**, do something or ask something. Every leaf answers at once, with one of three words.'],
    `THREE ANSWERS (3 min)
THE THIRD ANSWER, RUNNING, makes the tree useful for robots. A normal function call blocks the program until it is finished. Driving to a room takes 40 seconds. During this time the tree must be able to ask other questions. So the leaf answers "running" and gives the control back immediately.

FAILURE is a normal answer. It tells the part above to try something else.

A QUESTION (condition) never answers "running". An ACTION may.

WHERE THE IDEA COMES FROM: programmers of computer games. A well-known early example is Halo 2 (talk of 2005). Two groups brought it into robotics in 2012.

In the drawings of this lecture: orange leaves act, teal leaves ask, violet nodes decide who is asked next.`,
  );
  [
    ['success', 'It is done, or: yes.', '“I am in front of room 202.”', X.OK],
    ['running', 'Still working on it. Ask me again soon.', '“I am on the way.”', X.A],
    ['failure', 'It did not work, or: no.', '“The corridor is blocked.”', 'C0392B'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    box(s, r[0], null, x, 2.45, 3.91, 0.75, r[3], { fs: 22 });
    D.card(s, x, 3.3, 3.91, 1.6);
    D.txt(s, [r[1], '//' + r[2] + '//'], { x: x + 0.22, y: 3.4, w: 3.5, h: 1.4, fontSize: 18, valign: 'middle', paraSpaceAfter: 6 });
  });
  D.txt(s, 'Two kinds of leaves:', { x: 0.6, y: 5.3, w: 2.0, h: 0.6, fontSize: 17, bold: true, valign: 'middle' });
  box(s, 'drive to 202', null, 2.65, 5.3, 1.9, 0.6, X.A, { fs: 17 });
  D.txt(s, 'an action, may answer “running”', { x: 4.7, y: 5.3, w: 3.1, h: 0.6, fontSize: 16, valign: 'middle' });
  box(s, 'battery good?', null, 7.85, 5.3, 1.9, 0.6, X.S, { fs: 17 });
  D.txt(s, 'a question, answers at once', { x: 9.9, y: 5.3, w: 2.85, h: 0.6, fontSize: 16, valign: 'middle' });
  src(s, `From games into robotics: ${cites('isla2005', 'iovino2022')}.`, 0.6, 6.45);

  s = D.slide(
    'Text left',
    'Sequence: one after the other, until one fails',
    [
      'The nodes above the leaves do no work. They only decide who is asked next.',
      'A **Sequence** asks the nodes below it, its **children**, from left to right.',
      '- One child fails: it stops and answers failure.',
      '- One child is running: it answers running. The next round goes on there.',
      '- All children succeed: it answers success.',
      'Its sign is an arrow. In Python it is like **and**.',
    ],
    `SEQUENCE (2 min)
"Do all of them, one after the other." If one fails, the whole thing has failed, and the rest is not even tried.

Python programmers know all([...]), which also stops at the first False.

"What does an empty Sequence answer?" Success, like all([]). A question for computer scientists.

EXAMPLE FROM THE CLASSROOM: getting to a lecture: get up AND take the bus AND find the room. The bus does not come: then there is no need to look for the room.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.0);
  tree(s, ['seq', '', [['do', 'drive to 202'], ['do', 'knock'], ['do', 'hand over']]], 5.8, 1.75, 6.83, { fs: 18, h: 0.7, dy: 1.5, bw: { do: 2.0, seq: 2.6 } });
  D.table(
    s,
    [
      ['drive to 202', 'knock', 'hand over', 'Sequence'],
      ['[[k|success]]', '[[a|running]]', 'not asked', '[[a|running]]'],
      ['[[k|success]]', '**failure**', 'not asked', '**failure**'],
      ['[[k|success]]', '[[k|success]]', '[[k|success]]', '[[k|success]]'],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [1.8, 1.7, 1.75, 1.78], fs: 17, rowH: 0.48 },
  );

  s = D.slide(
    'Text left',
    'Fallback: plan A, else plan B, else plan C',
    [
      'A **Fallback** also asks its children from left to right, but it looks for one that works.',
      '- One child succeeds: it stops and answers success.',
      '- One child is running: it answers running. The next round goes on there.',
      '- All children fail: it answers failure.',
      'Its sign is a question mark. In Python it is like **or**.',
      'Failure of plan A is the signal to ask plan B.',
    ],
    `FALLBACK (2 min)
"Try them until one works." Only if all have failed, the whole thing has failed. Python: any([...]).

THE NAME: py_trees and many game engines call it Selector.

THE ORDER of the children is an order of preference: the best way first, the most expensive one (a person) last.

Learn only these two nodes. Everything else in this topic is built from them, or is a small variation.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.0);
  tree(s, ['fal', '', [['do', 'short way'], ['do', 'long way'], ['do', 'call a person']]], 5.8, 1.75, 6.83, { fs: 18, h: 0.7, dy: 1.5, bw: { do: 2.0, fal: 2.6 } });
  D.table(
    s,
    [
      ['short way', 'long way', 'call a person', 'Fallback'],
      ['**failure**', '[[a|running]]', 'not asked', '[[a|running]]'],
      ['**failure**', '[[k|success]]', 'not asked', '[[k|success]]'],
      ['**failure**', '**failure**', '**failure**', '**failure**'],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [1.7, 1.75, 1.8, 1.78], fs: 17, rowH: 0.48 },
  );

  const FOUR = [
    ['seq', '', [['do', 'success', null, 's'], ['do', 'failure', null, 'f'], ['do', 'success', null, 's']]],
    ['fal', '', [['do', 'failure', null, 'f'], ['do', 'running', null, 'r'], ['do', 'success', null, 's']]],
    ['seq', '', [['do', 'success', null, 's'], ['fal', '', [['do', 'failure', null, 'f'], ['do', 'success', null, 's']]]]],
    ['fal', '', [['seq', '', [['do', 'success', null, 's'], ['do', 'failure', null, 'f']]], ['do', 'success', null, 's']]],
  ];
  s = D.slide(
    'Title only',
    'Four small trees: what does the top node answer?',
    null,
    `SMALL TREES (3 min)
Two minutes alone with pencil and paper. The colours show what each leaf would answer if somebody asked it.

Two questions for each tree: what does the top node answer, and which leaves are never asked?

The solution is on the next slide.`,
  );
  FOUR.forEach((t, i) => {
    const x = 0.6 + (i % 2) * 6.18, y = 1.3 + Math.floor(i / 2) * 2.7;
    D.card(s, x, y, 5.95, 2.55);
    D.dot(s, x + 0.15, y + 0.15, 0.5, X.DK, 'ABCD'[i], { fs: 18 });
    tree(s, t, x + 0.15, y + (i < 2 ? 0.45 : 0.2), 5.65, { fs: 16, h: 0.48, dy: i < 2 ? 1.2 : 0.82, bw: { do: 1.5, seq: 2.0, fal: 2.0 } });
  });

  s = D.slide(
    'Title only',
    'The answers, and the leaves that were never asked',
    null,
    `SOLUTION (3 min)
A: the second child fails, the Sequence stops. Failure. The third child is not asked.
B: the first child fails, the second is running. The Fallback answers running. The third child is not asked in this round.
C: first child success. The inner Fallback asks failure, then success, and answers success. So the Sequence answers success.
D: the inner Sequence answers failure. The Fallback asks the next child: success.

C and D show the important thing: a whole branch answers with the same three words as a leaf. So a branch can stand wherever a leaf can stand. This is why one can use branches again in other trees.`,
  );
  D.table(
    s,
    [
      ['Tree', 'Answer', 'What happened', 'Never asked'],
      ['**A** Sequence', '**failure**', 'The second child fails. A Sequence stops there.', 'the third leaf'],
      ['**B** Fallback', '[[a|running]]', 'The first child fails, the second is still working.', 'the third leaf'],
      ['**C** Sequence with a Fallback', '[[k|success]]', 'Inside, the Fallback finds a child that works.', 'all were asked'],
      ['**D** Fallback with a Sequence', '[[k|success]]', 'The Sequence fails, so the Fallback asks plan B.', 'all were asked'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 1.5, 5.03, 2.2], fs: 18, rowH: [0.5, 0.75, 0.75, 0.75, 0.75] },
  );
  D.card(s, 0.6, 5.25, 12.13, 1.15);
  D.txt(s, 'A whole branch answers with the same three words as a single leaf. So a branch can stand wherever a leaf can stand, also in the tree of another robot.', { x: 0.9, y: 5.25, w: 11.5, h: 1.15, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'The tree is asked again and again: one tick after the other',
    [
      'Many times per second the robot sends a question from the top: “what now?” This is a **tick**.',
      'The tick wanders from left to right. If a leaf answers running, Sequence and Fallback above it answer running too, and this round is over.',
      'Here the guest in 202 does not open. A **Timeout** around “knock” turns running into failure after 10 seconds.',
      'The Fallback then asks its second child, and the job ends with success.',
    ],
    `ONE TICK AFTER THE OTHER (4 min)
The animation runs the real tree library of this week's exercise. There are about 2 seconds between two ticks, so that one can follow. In reality it goes much faster: Nav2 asks its tree 100 times per second.

WATCH
Tick 1 to 3: "drive to 202" is running. The rest of the tree is grey: it was not asked.
Tick 4: arrived, success. In the same tick the question goes on to the right.
Tick 5 to 9: knocked, waiting. At tick 9 the robot has waited 9 seconds.
Tick 10: more than 10 seconds, the time is up. Failure goes up to the Sequence, from there to the Fallback, and the Fallback asks "leave a note". Success goes up to the top.

"drive to 202" IS NOT ASKED AGAIN after it has finished. This Sequence remembers where it was. Two slides later we see that this is sometimes wrong.

PLAY IT WITH THE CLASS: seven students stand like the tree. The lecturer calls "tick!". Each one passes the question on and gives the answer back up.

"What would happen without the 10-second limit?" The robot would stand in front of room 202 the whole night. The exercise shows it: still waiting after 180 seconds.`,
  );
  await fig(s, G + 'C6_part1_slide19_topic2_tick.gif', 'A tree with seven nodes is asked ten times. In tick 10 the time limit for knocking turns into failure, and the Fallback leaves a note', { cap: 'The library of the exercise, with about 2 seconds between two ticks.', key: 'The violet frame is the question on its way.' });
  D.deeper(s, 'C6.G3', 'What a tick is, formally');

  s = D.slide(
    'Title only',
    'Tick 9 and tick 10: one answer changes, and plan B begins',
    null,
    `THE MOMENT OF CHANGE (2 min)
Two pictures from the animation, side by side.

LEFT, tick 9: the leaf "knock" answers running, and so does everything above it. "hand over" and "leave a note" are not asked.

RIGHT, tick 10: the Timeout answers failure. The Sequence above it gives failure to the Fallback. The Fallback asks the next child. "leave a note" succeeds at once, so the Fallback and the whole tree answer success.

"drive to 202" is white in both pictures: it was finished earlier and is not asked again.

Let a student tell the right picture as a story, without the words of the tree: "He knocked, waited ten seconds, left a note, and was content."

There is no "if guest_is_asleep" anywhere.`,
  );
  [
    ['Tick 9: still waiting', ['seq', '', [['do', 'drive to 202', null, 'n', 0.9], ['fal', '', [['seq', '', [['do', 'knock, 10 s at most', null, 'r', 1.35], ['do', 'hand over', null, 'n']], 'r'], ['do', 'leave a note', null, 'n']], 'r']], 'r']],
    ['Tick 10: the time is up', ['seq', '', [['do', 'drive to 202', null, 'n', 0.9], ['fal', '', [['seq', '', [['do', 'knock, 10 s at most', null, 'f', 1.35], ['do', 'hand over', null, 'n']], 'f'], ['do', 'leave a note', null, 's']], 's']], 's']],
  ].forEach((t, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 4.6);
    D.txt(s, t[0], { x: x + 0.25, y: 1.47, w: 5.4, h: 0.4, fontSize: 19, bold: true });
    tree(s, t[1], x + 0.08, 2.05, 5.79, { fs: 14, h: 0.55, dy: 1.08, badge: true, bw: { do: 1.75, seq: 1.6, fal: 1.6 } });
  });
  treeKey(s, 0.6, 6.2, true);
  D.txt(s, 'The plan B needed no flag and no extra “if”.', { x: 6.8, y: 6.15, w: 5.9, h: 0.4, fontSize: 17, bold: true });

  s = D.slide(
    'Text left',
    'Some questions must be asked again and again',
    [
      '“Is the battery good?” At the start the answer was yes. Is it still true three rooms later?',
      'A normal Sequence remembers its successes. The left robot asks once, at the start. It delivers three orders and then stands in the corridor with an empty battery.',
      'The right robot asks at every tick. After room 201 the answer is no. It drives home, charges and finishes the work.',
    ],
    `THE BATTERY (3 min)
Both sides run the program of the exercise with the fault "battery": the robot starts with 42%, and every metre costs 3%.

LEFT: Sequence(battery good?, work). Battery empty after 29 seconds. The first tree of the exercise does not ask about the battery at all, and it ends in the same way. All three orders are delivered, but the robot does not come home. A task is not finished when the last order is delivered.
RIGHT: after the first room it drives home, charges, does the rest and is at home after 57 seconds with 51%. This tree also asks "already done?" (two slides later). With the guard alone it needs 60 seconds and knocks at 201 twice.

The question of the right robot is "Is there enough to come home from here, with 10% left?" So it depends on the place.

Ask: "Which other questions must be asked all the time?" The stop button, the laser, a person in the way.`,
  );
  await fig(s, G + 'C6_part1_topic2_battery_guard.gif', 'Two robots with a small battery. The left one asks once and stops with an empty battery after 29 seconds. The right one asks at every tick, charges and is home after 57 seconds', { cap: 'The exercise of this week, fault “battery”.', key: 'Same robot, same battery, same evening.' });

  s = D.slide(
    'Text left',
    'ReactiveSequence: what stands further left may interrupt',
    [
      'A **ReactiveSequence** starts again with its first child at every tick. A question on the left is asked all the time. It is called a **guard**.',
      'While the battery is good, the first child answers success, and the work goes on.',
      'When the answer changes, the first child begins to charge and answers running. The work on the right is interrupted.',
      'So the order of the children is an order of importance: stop button, laser, battery, work.',
    ],
    `REACTIVE SEQUENCE (3 min)
Read the tree aloud: "Is the battery good, or else make it good. Then work."

EXACTLY: at every tick it goes from left to right until a child answers running or failure. The children to the right of this one are not asked. If one of them was running, it is interrupted.

INTERRUPTING: the work on the right gets the message "halt". It has to leave everything in order: stop the wheels, close the gripper. In BehaviorTree.CPP every action has a function for this.

A MISTAKE THAT WE MADE in the exercise: when the robot comes back from charging, "work" starts from the beginning, and room 201 is knocked at a second time. The repair is on the next slide.

NAMES: BehaviorTree.CPP and Nav2 say ReactiveSequence. In py_trees the same thing is Sequence with memory=False. C6.G4 has a table.

LINK TO REINFORCEMENT LEARNING (D2): a policy also looks at the present state again at every step. A reactive tree is such a policy, written by a person.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.75);
  tree(s, ['rs', '', [['fal', '', [['ask', 'battery good?'], ['seq', '', [['do', 'drive home'], ['do', 'charge']]]]], ['do', 'the work', null, undefined, 1]]], 5.8, 1.55, 6.83, { fs: 15, h: 0.52, dy: 0.95, bw: { do: 1.55, ask: 1.6, seq: 1.8, fal: 1.8, rs: 2.7 } });
  treeKey(s, 8.4, 5.2);
  D.card(s, 5.7, 5.65, 7.03, 0.85);
  D.txt(s, 'Left: what must always be true. Right: the work.', { x: 5.95, y: 5.65, w: 6.6, h: 0.85, fontSize: 19, bold: true, valign: 'middle' });
  D.deeper(s, 'C6.G4', 'Memory and reactive nodes');

  s = D.slide(
    'Text left',
    'Ask “is it true?” before you make it true',
    [
      'After charging, the work starts again at the first room. Does the robot wake the guest in 201 twice?',
      'It does, if the tree asks “what is my next step?”',
      'It does not, if every step first asks: **is it already true?** Only if not, the robot makes it true.',
      'After every interruption this small Fallback finds the right place in the work again.',
    ],
    `THE MOST USEFUL PATTERN OF THIS TOPIC (3 min)
Fallback( is it true?, make it true ).

MEASURED IN THE EXERCISE: with the guard for the battery alone, the robot is at home after 60 seconds, but it has knocked at 201 twice. With "already delivered?" in front of every room it needs 57 seconds and wakes every guest once.

WHY IT IS STRONG: the tree does not need to remember what it did. If a colleague has delivered the order by hand in the meantime, the robot notices that, too, as long as somebody can answer the question.

THE NAME in the literature: the question is the postcondition of the action. Part 2 uses the same idea for planning: every action has effects, and a planner chains them.

THE LIMIT: the question must have an answer. "Has the guest got the order?" is easy to store, "Is the guest content?" is not.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.45);
  tree(s, ['fal', '', [['ask', 'is it true?'], ['do', 'make it true']]], 6.5, 1.65, 5.4, { fs: 18, h: 0.65, dy: 1.2, bw: { do: 2.2, ask: 2.2, fal: 2.4 } });
  D.table(
    s,
    [
      ['Is it true?', 'If not, make it true'],
      ['Battery good?', 'Drive home and charge'],
      ['Order delivered, or note left?', 'Go to the room and deliver'],
      ['On the third floor?', 'Take the lift'],
      ['Door open?', 'Knock and wait'],
    ],
    { x: 5.7, y: 4.0, w: 7.03, colW: [3.5, 3.53], fs: 17, rowH: 0.47 },
  );

  s = D.slide(
    'Text left',
    'One order as a program: twelve lines, no flag',
    [
      'This is the tree for one room, as you will write it this week. Read it from the outside to the inside:',
      '“Either the room is already done. Or go there, the short way or else the long way. Then knock, ten seconds at most, and hand over. Or else leave a note.”',
      'Every line is a sentence that a hotel manager can check.',
      '**Do** is an action, **Check** a question.',
    ],
    `CODE (4 min)
The library behind it has about 100 lines of Python and is part of the exercise. Students can read all of it.

FIND THE PATTERNS
- Fallback(Check(done), ...): is it true? make it true.
- Fallback(short, long): plan A, plan B.
- Timeout: patience with an end. PATIENCE is a number at the top of the file hotel.py: 10 seconds.
- Fallback(Sequence(...), note): a smaller result is better than none.

WHAT IS NOT IN THE TREE: how one drives, how one recognises an open door. Those are the skills (lectures B and C). The tree knows only their names and their answers.

IN REAL PROJECTS the tree is often an XML file, drawn with a graphical editor (Groot2 for BehaviorTree.CPP). Then the behaviour can be changed without compiling. In Python there is py_trees.

"The robot has left a note, and one minute later the guest opens the door. What does this tree do?" Nothing. The room counts as done. Is that right? This is a question for the hotel. A tree makes such questions visible.`,
  );
  D.code(
    s,
    `def order(room):
  return Fallback(
    Check(hotel.done, room),       # is it true?
    Sequence(
      Fallback(                    # plan A or B
        Do(hotel.drive_to, room, "short"),
        Do(hotel.drive_to, room, "long")),
      Fallback(
        Sequence(
          Timeout(PATIENCE, Do(hotel.knock_and_wait, room)),
          Do(hotel.hand_over, room)),
        Do(hotel.leave_note, room))))  # plan C`,
    5.7, 1.35, 7.03, 4.1, 13,
  );
  D.card(s, 5.7, 5.65, 7.03, 0.8);
  D.txt(s, 'Libraries: **BehaviorTree.CPP** (C++) and **py_trees** (Python).', { x: 5.95, y: 5.65, w: 6.6, h: 0.8, fontSize: 17, valign: 'middle' });
  src(s, `${cites('behaviortreecpp', 'pytrees')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C6.G4', 'Names in the libraries');

  s = D.slide(
    'Text left',
    'In a tree, a new fault is one new branch',
    [
      'The work stands on the right. For a low battery we add one branch on its left. The work is not changed.',
      'The laser may be silent: one more branch. After the stop button the robot waits for a new start order: one more, at the far left.',
      'Remember the state machine: there every fault needed an arrow from all six states.',
      'After a fault the next tick finds the way back to the work by itself, because every step asks “is it true?”.',
    ],
    `TREES GROW BY BRANCHES (2 min)
Compare with the animation of the state machine: 18 arrows there, 3 branches here.

This works because of the ReactiveSequence on top: every tick begins with the guard on the far left. It goes on to the next one only if the guard answers success. The first guard that answers running or failure ends the round, and what was running further to the right is stopped.

BE FAIR: the tree needs the questions. If the robot cannot answer "is this room done?", the tree does not find the way back by itself, either.

THE STOP BUTTON. The stopping itself is done by the emergency stop, without this program (C6.1). The branch in the tree makes the robot behave well afterwards. The question must not be "is the button free?": then the robot would drive off by itself as soon as somebody releases the button. The question is "has a person given the start order since the last stop?" Until then the branch answers running, and the robot stands still.`,
  );
  await fig(s, G + 'C6_part1_topic2_more_branches.gif', 'A behaviour tree with the work on the right. Three branches are added on the left: battery, laser and stop button', { key: 'State machine: **18 more arrows**. Tree: **3 more branches**.' });

  s = D.slide(
    'Title only',
    'State machine or behaviour tree?',
    null,
    `COMPARISON (3 min)
There is no winner. Both can describe the same behaviour, if the variables have finitely many values (C6.G5). The question is what is easy to read, to change and to test.

RULE OF THUMB
Few states, clear events, the same cycle every day: state machine. A lift, a gripper, a charging station.
Many things that can go wrong, tasks that are put together from skills: tree. Service robots, navigation, missions of drones.

THEY ARE OFTEN COMBINED: a tree at the top, and inside one leaf a small state machine, for example for docking.

A TYPICAL MISTAKE with trees: using them like a flow chart, with loops and "goto next" through variables. Then one has the disadvantages of both.

Ask: "Your washing machine?" State machine. "A robot that sets the table in a flat it does not know?" Tree, or a planner, see part 2.`,
  );
  D.table(
    s,
    [
      ['', 'State machine', 'Behaviour tree'],
      ['It answers', 'What am I doing, and what comes after this event?', 'What is the most important thing that is possible now?'],
      ['A new fault', 'An arrow from every state (fewer in statecharts)', 'One branch on the left'],
      ['Use a part again', 'Hard: the states know each other', 'Easy: every branch gives the same three answers'],
      ['A cycle that repeats', 'Natural', 'Start the tree again, or use an extra node'],
      ['Good for', 'Lift, gripper, charging station', 'Deliveries, search, tasks with many faults'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.4, 4.8, 4.93], fs: 18, rowH: [0.5, 0.8, 0.8, 0.8, 0.6, 0.8] },
  );
  D.txt(s, 'Many robots use both: a tree on top, and a small state machine inside one leaf.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 18 });
  D.deeper(s, 'C6.G5', 'What each can express');

  s = D.slide(
    'Text top',
    'A real one: the tree inside Nav2',
    ['**Nav2** is the usual navigation package of ROS 2. A behaviour tree in a text file decides what happens next. This is its standard tree, simplified.'],
    `A REAL TREE (3 min)
Source: the file navigate_to_pose_w_replanning_and_recovery.xml of Nav2 for ROS 2 Lyrical, read in December 2026. The drawing is simplified; the whole tree is in C6.G6.

READ IT TOGETHER
Top: RecoveryNode. It tries the work. If the work fails, it runs one repair and tries the work again. It allows 6 repairs on one trip, so 7 tries. If the seventh try fails, the navigation ends with failure. It ends earlier if the repairs themselves fail.
Left: the normal work. About once per second the tree looks whether a new path is needed. The robot follows the path all the time. A special Sequence (PipelineSequence) keeps both going.
Right: the repairs. RoundRobin takes a different one each time: clear the maps of obstacles (costmaps), turn on the spot by 90 degrees, wait 5 seconds, drive back 30 centimetres. If somebody gives a new goal, the repair stops.

You recognise everything: plan B, a guard, patience with an end.

FOR PROJECTS: a robot that turns on the spot in a corridor for no visible reason is probably in the right branch. The tree can be watched live.

C4 shows Nav2 as a whole.`,
  );
  box(s, 'RecoveryNode', 'work, repair, work: at most 6 repairs', 4.6, 2.3, 4.13, 0.8, X.T, { fs: 18, fs2: 14 });
  D.line(s, 6.66, 3.1, 3.2, 3.45, { color: 'AEB9C2', w: 2 });
  D.line(s, 6.66, 3.1, 9.9, 3.45, { color: 'AEB9C2', w: 2 });
  box(s, 'PipelineSequence', 'the work', 1.6, 3.45, 3.2, 0.75, X.T, { fs: 17, fs2: 14 });
  box(s, 'RoundRobin', 'one repair, next time the next one', 7.9, 3.45, 4.0, 0.75, X.T, { fs: 17, fs2: 14 });
  [
    ['Compute a path', 'checked every second', 0.6],
    ['Follow the path', 'all the time', 3.35],
  ].forEach((b) => {
    D.line(s, 3.2, 4.2, b[2] + 1.27, 4.75, { color: 'AEB9C2', w: 2 });
    box(s, b[0], b[1], b[2], 4.75, 2.55, 0.85, X.A, { fs: 16, fs2: 14 });
  });
  [
    ['Clear the', 'costmaps'],
    ['Spin', '90°'],
    ['Wait', '5 s'],
    ['Back up', '0.30 m'],
  ].forEach((b, i) => {
    const x = 6.35 + i * 1.62;
    D.line(s, 9.9, 4.2, x + 0.76, 4.75, { color: 'AEB9C2', w: 2 });
    box(s, b[0], b[1], x, 4.75, 1.52, 0.85, X.A, { fs: 16, fs2: 15 });
  });
  D.txt(s, 'A **costmap** is the map of obstacles that the planner uses.', { x: 0.6, y: 5.9, w: 12.1, h: 0.4, fontSize: 16 });
  src(s, `Nav2 for ROS 2 Lyrical, December 2026: ${cites('nav2_tree', 'nav2_docs')}. Scientific paper: ${cites('macenski2020')}.`, 0.6, 6.5);
  D.deeper(s, 'C6.G6', 'The whole tree of Nav2');

  s = D.slide(
    'Text left',
    'Your turn: the robot takes the lift',
    [
      'The robot must go from the ground floor to the third floor. It can press buttons by radio.',
      'Draw the tree. Use only Sequence, Fallback, ReactiveSequence, Timeout, and leaves that you invent.',
      'Think of the five cases on the right.',
      'Then exchange the drawings with another group. Try to break the other tree.',
    ],
    `CLASS EXERCISE (6 min)
Four minutes in groups of three, then exchange the drawings. One possible tree is on the next slide.

HOW TO BREAK A TREE: play the robot, and let somebody else decide what each leaf answers. Try the nastiest order: the door closes while the robot is half inside.

A lift is hard for a real robot: no map, often no network, and people very close to it.`,
  );
  [
    ['The lift is full', 'Wait. How many times?'],
    ['The door closes while the robot drives in', 'Which question must be asked at every tick?'],
    ['The lift does not come', 'How long is your patience?'],
    ['The robot is already on floor 3', '“Is it true?” before “make it true”'],
    ['Nothing works', 'Who gets the message, and what is in it?'],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.03;
    D.card(s, 5.7, y, 7.03, 0.9);
    D.dot(s, 5.88, y + 0.18, 0.54, X.DK, String(i + 1), { fs: 17 });
    D.txt(s, r[0], { x: 6.65, y: y + 0.08, w: 5.9, h: 0.38, fontSize: 18, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 6.65, y: y + 0.47, w: 5.9, h: 0.34, fontSize: 16, valign: 'middle', color: X.G });
  });

  s = D.slide(
    'Title only',
    'One possible tree for the lift',
    null,
    `ONE POSSIBLE SOLUTION (3 min)
Read it aloud: "Either I am already on floor 3. Or I drive to the lift, wait 2 minutes at most for one with room, drive in while the door is open, ride to floor 3, one minute at most, and drive out. Or else I call a person."

HOW THE FIVE CASES APPEAR
1 Full lift: the leaf "wait for a lift with room" is running until a lift with an open door and enough room is there. When a full one leaves, it presses the button again.
2 The door closes: "door open?" is asked at every tick while the robot drives in.
3 The lift does not come: Timeout.
4 Already there: the first question.
5 Nothing works: the last child of the Fallback.

BREAK IT: the door closes while the robot is half inside. The ReactiveSequence stops the robot. Is standing in the door right? Better: if it is already inside, continue; otherwise go back out. The tree does not know the answer, but it shows the place where somebody has to decide.

ONE MORE QUESTION for fast groups: the lift stops between two floors, and there is no network inside. "Call a person" fails, too. Who notices it? Somebody outside: the server of the hotel misses the regular sign of life of the robot. This is the heartbeat of C6.7.

Any tree that survives the questions of the other group is a good one.`,
  );
  D.card(s, 0.6, 1.3, 12.13, 4.3);
  tree(
    s,
    ['fal', '', [['ask', 'on floor 3?', null, undefined, 0.9], ['seq', '', [['do', 'drive to the lift'], ['dec', 'Timeout 120 s', [['do', 'wait for a lift with room', null, undefined, 1.3]]], ['rs', '', [['ask', 'door open?', null, undefined, 0.9], ['do', 'drive in', null, undefined, 0.9]]], ['dec', 'Timeout 60 s', [['do', 'ride to floor 3', null, undefined, 1.1]]], ['do', 'drive out', null, undefined, 0.8]]], ['do', 'call a person', null, undefined, 0.9]]],
    0.65, 1.5, 12.03, { fs: 15, h: 0.6, dy: 1.13, bw: { do: 1.75, ask: 1.55, dec: 1.75, seq: 2.0, fal: 2.0, rs: 2.3 } },
  );
  treeKey(s, 8.5, 5.85);
  D.txt(s, 'A **Timeout** gives its child a limited time. After that it answers failure.', { x: 0.6, y: 5.8, w: 7.7, h: 0.4, fontSize: 17 });
  D.txt(s, 'Still open: what should the robot do if the door closes while it is half inside?', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 17, bold: true });
  D.deeper(s, 'C6.G4', 'Timeout, Retry and others');

  // ════════════════ C6.3
  D.section('C6.3 One reading on its way', 'C6.3');
  s = opener(
    'C6.3',
    'How old is a decision?',
    ['A guest steps out of a door. When do the wheels begin to brake? We follow the news “a guest!” through all programs of the robot.'],
    'About 44 minutes',
    `Transition slide (1 min).
The yellow points are messages. The gates are programs. Each gate has its own clock and opens only for a moment. A message that comes too late waits for the next opening.

Ask: "Which point is the fastest, and why?" All move equally fast. The fastest one was lucky and met open gates.

CONNECTION TO A3: there we followed a camera picture inside one sensor. Now we follow a decision through the complete robot.`,
  );
  D.img(s, G + 'C6_part1_slide25_topic3_opener.gif', 7.35, 1.1, 5.4, 5.4, 'Yellow points travel through four gates that open and close with different rhythms');

  s = D.slide(
    'Text top',
    'Five parts between the guest and the brakes',
    ['Each program has its own clock. It wakes up, takes the newest message, works on it, and passes the result on. Then it sleeps until its next turn.'],
    `THE CHAIN (2 min)
These are the values of our example robot, ordinary for small indoor robots. They are not measurements of a product.

PERIOD: the time between two rounds. 10 rounds per second are a period of 100 milliseconds.

Ask the class to predict before the next slide: "The five working times together are 81 milliseconds. How long will it take until the robot brakes?" Collect numbers on the board.

The motor is no program. It needs about 50 milliseconds until the force is there.`,
  );
  D.table(
    s,
    [
      ['Part', 'Job', 'Rounds per second, and period', 'Working time'],
      ['[[s|Laser]]', 'Measures distances', '10, every 100 ms', '5 ms'],
      ['[[t|Map]]', 'Enters the points into the map', '5, every 200 ms', '15 ms'],
      ['[[t|Path follower]]', 'Chooses speed and direction', '20, every 50 ms', '10 ms'],
      ['[[a|Wheels]]', 'Tells the motors how fast to turn', '100, every 10 ms', '1 ms'],
      ['[[a|Motor]]', 'Builds up the force', 'no clock', '50 ms'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [2.2, 4.33, 3.6, 2.0], fs: 18, rowH: 0.55, align: ['left', 'left', 'right', 'right'] },
  );
  D.card(s, 0.6, 5.85, 12.13, 0.8);
  D.txt(s, 'All working times together: **81 ms**. How long until the robot brakes? Guess before you go on.', { x: 0.9, y: 5.85, w: 11.5, h: 0.8, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A guest steps out: the robot brakes after 330 milliseconds',
    [
      'The robot drives at 1 metre per second. At time zero a guest steps into the corridor.',
      'The laser has just looked in that direction. Its next look comes 96 milliseconds later.',
      'The news waits 141 milliseconds for the next round of the map program, and then for the path follower and the wheels.',
      'After 330 milliseconds the brakes begin to work. The robot has driven 33 centimetres, and needs 25 more to stop.',
    ],
    `ONE READING (4 min)
The animation is a calculation for our example robot, one of many possible moments. Braking with 2 m/s squared.

Amber: the news waits. Teal: a program works on it. Green: done.

LET THE CLASS ADD UP: waiting 96 + 141 + 7 + 5 = 249 ms. Working 5 + 15 + 10 + 1 + 50 = 81 ms. Together 330 ms. Three quarters of the time the news only waits.

A SECOND LOOK: 100 ms later the laser has looked again. This reading is ready at 201 ms, before the map program starts at 242 ms. It replaces the first one, and it shows the guest as well. So the news "a guest!" is no later. When the brakes begin, the news is 330 ms old, and the reading that was used only 134 ms. C6.G7 separates these two times.

Compare with the guesses on the board.

DEMONSTRATION: four students in a row. Each one counts silently to his own number (10, 20, 5, 1), again and again. Only at the end of a round he looks up, takes the paper from his neighbour and passes it on. Measure the time from the first to the last. Repeat. The time is different every time, although everybody works equally fast.`,
  );
  await fig(s, G + 'C6_part1_topic3_guest.gif', 'A robot drives towards a guest while the news travels through laser, map, path follower, wheels and motor. The robot stands after 58 centimetres', { cap: 'One example, in slow motion.', key: 'Waiting 249 ms, working 81 ms' });

  s = D.slide(
    'Title only',
    'Three quarters of the time the news waits',
    null,
    `THE TABLE OF ONE CASE (2 min)
This is the same case as in the animation. Read two lines aloud: "The news leaves the laser after 101 milliseconds. In front of the map program it waits 141, the program works 15, and the result leaves after 257."

Such a table is called a trace. How a real robot writes it: some slides later (time stamps).

The numbers are rounded to whole milliseconds.`,
  );
  D.table(
    s,
    [
      ['Times in milliseconds', 'waits', 'works', 'leaves after'],
      ['Laser', '**96**', '5', '101'],
      ['Map', '**141**', '15', '257'],
      ['Path follower', '**7**', '10', '274'],
      ['Wheels', '**5**', '1', '280'],
      ['Motor', '0', '50', '330'],
    ],
    { x: 0.6, y: 1.4, w: 7.4, colW: [2.9, 1.35, 1.35, 1.8], fs: 18, rowH: 0.58, align: ['left', 'right', 'right', 'right'] },
  );
  big(s, 8.4, 1.4, 4.33, '249 ms', 'waiting for the next round of a program', DAMB, 1.25);
  big(s, 8.4, 2.8, 4.33, '81 ms', 'working', X.S, 1.25);
  big(s, 8.4, 4.2, 4.33, '330 ms', 'until the brakes begin to work', X.A, 1.25);
  D.txt(s, 'A program with a slow clock costs much more time than a program with a long calculation.', { x: 0.6, y: 5.75, w: 12.1, h: 0.5, fontSize: 19, bold: true });

  s = D.slide(
    'Text left',
    'On average a message waits half a period',
    [
      'A program looks for messages every 200 milliseconds. A message arrives at some moment in between.',
      'If it comes just before the look, it waits almost nothing. Just after the look, it waits almost 200.',
      'All moments are equally likely. So the average is in the middle: **half a period**.',
      'You know this from a bus that comes every 20 minutes. Without a timetable you wait 10 minutes on average, and 20 at most.',
    ],
    `HALF A PERIOD (3 min)
In the picture: nine messages. Each red point is an arrival, the amber bar is the waiting time. The numbers are milliseconds. We chose the nine moments so that they are spread evenly; their average is exactly 100.

THE CONDITION: the message comes at a random moment, independent of the clock of the program. A guest does.

If two programs share one clock, the waiting times between them are no longer random. They repeat, lucky or unlucky (C6.G7).

SMALL TASK: a program runs 10 times per second. Average and longest waiting time? 50 and 100 milliseconds.`,
  );
  await fig(s, A + 'C6_part1_topic3_half_a_period.png', 'Nine messages arrive between the looks of a program every 200 milliseconds. Their waiting times lie between 14 and 188 milliseconds, on average 100', {});
  formula(s, 'C6_part1_eq_wait', 'Longest wait: one whole period.', 5.7, 5.25, 7.03, 1.2, { fs: 21, split: 3.9, size: 17 });

  s = D.slide(
    'Text left',
    'Good luck, average, bad luck: 81, 261, 441 milliseconds',
    [
      'The working time is always the same: 81 milliseconds. The waiting time depends on luck.',
      '**Good luck:** every program looks at the right moment. No waiting.',
      '**Average:** half a period in front of the laser, the map, the path follower and the wheels: 50 + 100 + 25 + 5 = 180.',
      '**Bad luck:** a whole period each time: 100 + 200 + 50 + 10 = 360.',
      'For safety only the longest time counts.',
    ],
    `BEST, AVERAGE, WORST (3 min)
Good luck: 81 ms, only work. Average: 180 ms of waiting, together 261 ms. Bad luck: 360 ms of waiting, together 441 ms.

THE SLOWEST CLOCK is the most expensive one: the map with 5 rounds per second costs 100 ms on average and 200 ms at most.

ALWAYS SAY WHICH ONE YOU MEAN: the average describes how the robot feels to a user. The longest time belongs into a calculation about safety. But our 441 ms are the longest time of a model with constant working times. On an ordinary computer nobody promises them: a program can be interrupted for longer. "Hard real time" means that a time limit is always kept (it does not mean "fast"), and somebody has to prove it. A third number is often used: the value that 95% of all cases stay below. Here it is 369 ms.

We checked the three numbers with 10,000 simulated guests: shortest 93, average 261, longest 436 ms.`,
  );
  bars(s, ['Good luck', 'Average', 'Bad luck'], [['Working', [81, 81, 81], '0B8A8F'], ['Waiting', [0, 180, 360], 'D98E1F']], 5.7, 1.3, 7.03, 4.4, { title: 'From the guest to the brakes, in milliseconds', max: 500, unit: 100, vfmt: '0;;', alt: 'Stacked bars: 81 milliseconds with good luck, 261 on average, 441 with bad luck. Almost the whole difference is waiting' });
  D.card(s, 5.7, 5.75, 7.03, 0.8);
  D.txt(s, 'At 1 m/s: **8 cm, 26 cm or 45 cm** before the brakes work.', { x: 5.95, y: 5.75, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'C6.G7', 'The delay, exactly');

  s = D.slide(
    'Text top',
    'Three offers: which one makes the robot faster?',
    ['The average is 261 milliseconds, the longest time 441. You can choose one improvement. Put the three offers in order before you go on.'],
    `PREDICT FIRST (2 min)
Hands up for A, B, C. Then let one student per group give the reason.

Do not show the next slide too early. Most people vote for the faster computer.

A: the four programs work in half the time: 31 ms become 15.5 ms. The motor stays as it is.
B: the map gets a period of 100 instead of 200 ms.
C: map and path follower do not have a clock any more. The message wakes them. Laser and wheels keep their clocks. How this works is explained two slides later.`,
  );
  [
    ['A', 'A new computer', 'All four programs calculate twice as fast.', X.T],
    ['B', 'A faster clock', 'The map program runs 10 times per second instead of 5.', X.S],
    ['C', 'An alarm bell', 'Map and path follower have no clock. A new message wakes them, and they work at once.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.4, 3.91, 3.1);
    D.dot(s, x + 0.25, 2.65, 0.75, r[3], r[0], { fs: 26 });
    D.txt(s, r[1], { x: x + 1.2, y: 2.65, w: 2.6, h: 0.75, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: 3.65, w: 3.4, h: 1.7, fontSize: 19 });
  });
  D.txt(s, 'Your order:  1. ____   2. ____   3. ____', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 21, bold: true });

  s = D.slide(
    'Text left',
    'Most of the delay is waiting, so change the clocks',
    [
      '**A, the new computer,** saves 16 milliseconds. The programs were only working for 31.',
      '**B, the faster map,** saves 50 on average and 100 at most.',
      '**C, the alarm bell,** saves 125 on average and 250 at most. The messages no longer wait in front of map and path follower.',
      'If a robot reacts slowly, first look for the program that sleeps longest.',
    ],
    `THE THREE OFFERS (3 min)
A: 81 - 15.5 = 65.5 ms of work. Average 245.5, longest 425.5 ms.
B: half of 100 instead of half of 200. Average 211, longest 341 ms. For this the map program needs 15% of a processor core instead of 7.5%.
C: only laser and wheels have a period. Average 81 + 50 + 5 = 136, longest 81 + 100 + 10 = 191 ms.

And the computing time for C? The map now runs 10 times per second (15% of a core), the path follower also only 10 times (10% instead of 20%). Together a little less than before.

A LIMIT: C works if each program is ready before the next message comes. If not, messages pile up (C6.G7).

If the computer is full, all of this changes: then programs wait for each other, and a faster computer does help. Lecture D4 is about this.`,
  );
  bars(s, ['Today', 'A: computer', 'B: map', 'C: alarm bell'], [['Average', [261, 246, 211, 136], '0B8A8F'], ['Longest', [441, 426, 341, 191], 'E4572E']], 5.7, 1.3, 7.03, 5.15, { group: 'clustered', gap: 50, title: 'From the guest to the brakes, in milliseconds', max: 500, unit: 100, alt: 'Bar chart of the average and the longest delay: today 261 and 441, new computer 246 and 426, faster map 211 and 341, woken by messages 136 and 191 milliseconds' });

  s = D.slide(
    'Text left',
    'A program can sleep until a message wakes it',
    [
      'Many programs run on a clock because this is easy to write: “do this 20 times per second”.',
      'The other way: the program waits for an **event**. A new message wakes it. If the processor is free, it begins at once.',
      'In ROS 2 the two versions differ in one line: a timer, or a subscription.',
      'Laser and wheels keep their clocks. A laser has to turn, and a wheel controller needs a steady rhythm.',
    ],
    `TIMERS AND EVENTS (3 min)
The code is shortened ROS 2 Python (rclpy). In the first version the callback only stores the message, and the timer uses it later. In the second version the callback works at once.

Beginners use timers everywhere, because the first tutorial does.

WORDS: "polling" (looking again and again) and "event-driven". The same discussion exists for web pages that ask a server every few seconds, or get a message from it.

"make_plan" stands for any work of the program.

How ROS 2 decides which callback runs next, and what happens when one callback takes long, is in C1.`,
  );
  D.txt(s, '**With a clock**', { x: 5.7, y: 1.3, w: 7, h: 0.35, fontSize: 18 });
  D.code(
    s,
    `self.create_subscription(Scan, "scan", self.store, 1)
self.create_timer(0.2, self.work)   # every 200 ms

def work(self):
    self.pub.publish(make_plan(self.newest))`,
    5.7, 1.7, 7.03, 1.95, 15,
  );
  D.txt(s, '**Woken by the message**', { x: 5.7, y: 3.95, w: 7, h: 0.35, fontSize: 18 });
  D.code(
    s,
    `self.create_subscription(Scan, "scan", self.work, 1)

def work(self, scan):               # at once
    self.pub.publish(make_plan(scan))`,
    5.7, 4.35, 7.03, 1.65, 15,
  );
  D.txt(s, 'Shortened ROS 2 code in Python.', { x: 5.7, y: 6.1, w: 7.03, h: 0.35, fontSize: 14, color: X.G });

  s = D.slide(
    'Text left',
    'We asked 10,000 guests to step out',
    [
      'A computer lets 10,000 guests step out at random moments, once for each version of the robot.',
      'With four clocks the delays spread from 90 to 440 milliseconds. So one guest is lucky, and the next one is not.',
      'Woken by messages, all delays lie between 81 and 191 milliseconds.',
      'The computer and the algorithms are the same. Only the way of calling them has changed.',
    ],
    `THE SIMULATION (3 min)
ASSUMPTIONS: the guest comes at a random moment. Every clock starts at its own random moment. Working times are constant. Messages between programs take no time, and the computer always has a free processor core. Periods and working times are those of the table.

RESULTS
Own clocks: average 261 ms, 95% of the cases below 369 ms, longest 436 ms (possible: 441).
Woken by messages (laser and wheels keep their clocks): average 136 ms, 95% below 181 ms, longest 191 ms.

HOW TO READ THE CHART: every pair of columns counts the guests whose delay lies in a window of 20 ms. The columns of one colour add up to 100%.

A narrow hill is worth a lot: a robot that always reacts after 0.15 seconds is easier to plan with than one that reacts after 0.1 or 0.4 seconds.

The program is in the course folder: C6_part1_numbers.py.`,
  );
  bars(s, N.hist.bins.map((b, i) => (i % 2 ? '' : String(b))), [['Every program has its own clock', N.hist.own.map((v) => +v.toFixed(1)), 'D98E1F'], ['Woken by messages', N.hist.event.map((v) => +v.toFixed(1)), '0B8A8F']], 5.7, 1.3, 7.03, 4.45, { group: 'clustered', gap: 15, values: false, title: 'How many of 10,000 guests, in %', xt: 'Delay until the brakes work (ms)', alt: 'Histogram of 10,000 delays. With own clocks they spread from 90 to 440 milliseconds, woken by messages they lie between 81 and 191' });
  D.card(s, 5.7, 5.85, 7.03, 0.7);
  D.txt(s, 'Average **261 ms** with clocks, **136 ms** with messages', { x: 5.95, y: 5.85, w: 6.55, h: 0.7, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'C6.G7', 'One start, one delay');

  s = D.slide(
    'Title only',
    'Three cautions when messages wake your programs',
    null,
    `CAUTIONS (2 min)
1 SILENCE. A program that is only woken by messages does not notice that there are none. It needs an alarm clock in addition: "if nothing came for 0.3 seconds, brake". Slowing down is not enough: without news the robot does not know who stands in front of it. This is the bridge to C6.7.

2 TOO MANY MESSAGES. Example in C6.G7: 10 messages per second, 120 ms of work for each. After one minute the program works on messages that are 10 seconds old. With a queue of length one the result is never older than about 0.2 seconds. In ROS 2 this is the depth of the queue (C1).

3 CONTROL. A controller for a motor computes with the time between two steps (A6). It wants a steady clock.

THE USUAL SOLUTION in one sentence: the chain from the sensor to the command is woken by messages, the lowest loop has a clock, and everybody has an alarm for silence.`,
  );
  [
    ['Silence', 'If the sensor stops, the bell never rings, and the program sleeps on.', 'Add a time limit: “nothing for 0.3 seconds? Brake.”', 'C0392B'],
    ['Too many messages', 'If they come faster than you can work, a queue grows, and you work on old news.', 'Keep only the newest message.', DAMB],
    ['Steady rhythm', 'A wheel controller calculates with the time between two steps.', 'Leave the lowest loop on its own clock.', X.T],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.7;
    D.card(s, 0.6, y, 12.13, 1.5);
    D.dot(s, 0.85, y + 0.42, 0.66, r[3], String(i + 1), { fs: 21 });
    D.txt(s, r[0], { x: 1.8, y, w: 2.6, h: 1.5, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 4.5, y, w: 4.1, h: 1.5, fontSize: 17, valign: 'middle' });
    D.txt(s, r[2], { x: 8.9, y, w: 3.6, h: 1.5, fontSize: 18, bold: true, valign: 'middle' });
  });

  s = D.slide(
    'Text left',
    'Milliseconds become centimetres',
    [
      'The **stopping distance** has two parts: driving on during the delay, and braking.',
      'At 1 m/s with bad luck: 45 + 25 = 70 centimetres. At 2 m/s it is 1.90 metres.',
      'A robot whose laser recognises a standing suitcase at 1.5 metres may drive at 1 m/s, and not at 2.',
      'A **person** also moves. If she walks towards the robot, both ways add up, and much more room is needed.',
    ],
    `FROM TIME TO DISTANCE (4 min)
d is the distance until the robot stands, v the speed, t the delay, a the braking in metres per second squared. Here t = 0.45 s (the 441 ms, rounded up, because a robot needs this time) and a = 2 m/s².

0.5 m/s: 0.225 + 0.063 = 0.29 m.
1.0 m/s: 0.45 + 0.25 = 0.70 m.
1.5 m/s: 0.675 + 0.563 = 1.24 m.
2.0 m/s: 0.90 + 1.00 = 1.90 m.
Needed distances are rounded up, allowed speeds down.
At low speed the delay is the larger part, at high speed the brake.

THE WALKING PERSON: until the robot stands, 0.45 + 0.5 = 0.95 s go by. In this time a person walks 1.4 x 0.95 = 1.33 m. Together with the robot 2.03 m (C6.G8). Protective fields in E3 are computed with this idea, with a walking speed of 1.6 m/s from a standard and with the times of a safety scanner, not with the times of our ordinary programs.

THREE WAYS OUT, let the students find them: drive slowly where you cannot see far (doors, corners); react more quickly; see further.

Hotel corridors: a door opens directly into the corridor. There may be half a metre between door and robot. At 1 m/s no reaction is quick enough. So the robot drives slowly past doors, in the middle of the corridor. The map layer decides this.`,
  );
  const V = N.stop.map((q) => q[0].toFixed(1) + ' m/s');
  bars(s, V, [['Driving on during the delay', N.stop.map((q) => +q[1].toFixed(2)), 'E4572E'], ['Braking', N.stop.map((q) => +q[2].toFixed(2)), '5F6E7B']], 5.7, 1.3, 7.03, 3.9, { title: 'Stopping distance, in metres (delay 0.45 s)', max: 2, unit: 0.5, fmt: '0.00', vfmt: '[<0.1]"";0.00', alt: 'Stacked bars: 0.29 metres at 0.5 metres per second, 0.70 at 1.0, 1.24 at 1.5 and 1.90 at 2.0' });
  formula(s, 'C6_part1_eq_dist', '**d** distance, **v** speed, **t** delay, **a** braking: 2 metres per second, every second', 5.7, 5.3, 7.03, 1.2, { fs: 22, split: 3.2, size: 16 });
  D.deeper(s, 'C6.G8', 'With a walking person');

  s = D.slide(
    'Text left',
    'Two roads: one understands, the other one reacts',
    [
      'A second, short road leads from the laser directly to the last check. Its only news: something is close.',
      'The **long road** knows the map, and where there is room to pass.',
      'The **short road** does not. Every scan wakes the check, which needs 5 milliseconds. After at most 171 milliseconds the brakes work.',
      'Your body does the same. The signal “hot!” turns back in the spinal cord.',
    ],
    `REFLEX AND THOUGHT (3 min)
Short road: laser (0 to 100 ms waiting, 5 ms work), check 5 ms, woken by the message, wheels (0 to 10 ms waiting, 1 ms work), motor 50 ms. Average 50 + 5 + 5 + 5 + 1 + 50 = 116 ms, longest 100 + 5 + 5 + 10 + 1 + 50 = 171 ms. From the same simulation, with constant working times.

THE CHECK RUNS BESIDE THE LONG ROAD. It keeps its limit ready, and the wheel program takes the smaller of the two: the wish and the limit. So the long road never waits for the check.

This is the picture of C6.1 again: the planner proposes, a small check permits. Now one also sees the reason: time.

THE SHORT ROAD IS NO PROTECTION OF PEOPLE. It is quicker, but it is still ordinary software on the main computer (C6.1).

HOW TO MEASURE IT on a real robot: robot on a support, wheels free, a box and a camera that sees the box and the wheels. Never let a person step in front of a robot to measure how quickly it stops.

IN ROS 2: the Collision Monitor of Nav2 works with zones around the robot, for example a stop zone and a slow zone. It reads the sensor directly and does not wait for the map.

THE BODY: the withdrawal reflex goes from the skin to the spinal cord and back to the muscle.

"Why not only the short road?" Then we would have the reactive robot from the beginning: it stops for every plant and never gets around it.

"What if both roads disagree?" The smaller speed wins.`,
  );
  D.txt(s, '**Long road**', { x: 5.7, y: 1.3, w: 3, h: 0.35, fontSize: 17 });
  [
    ['Laser', '10 per s', X.S],
    ['Map', '5 per s', X.T],
    ['Path', '20 per s', X.T],
    ['Check', 'smallest wins', X.S],
    ['Wheels', '100 per s', X.A],
  ].forEach((b, i) => {
    const x = 5.7 + i * 1.43;
    box(s, b[0], b[1], x, 1.7, 1.31, 0.95, b[2], { fs: 16, fs2: 14 });
    if (i < 4) D.line(s, x + 1.31, 2.17, x + 1.43, 2.17, { w: 2.5, color: X.INK });
  });
  D.line(s, 6.35, 2.65, 6.35, 3.3, { w: 3, color: X.A });
  D.line(s, 6.35, 3.3, 10.64, 3.3, { w: 3, color: X.A });
  D.line(s, 10.64, 3.3, 10.64, 2.68, { w: 3, color: X.A, arrow: true });
  D.txt(s, '**Short road:** is something close?', { x: 6.6, y: 3.38, w: 4.4, h: 0.35, fontSize: 17, color: X.A });
  D.table(
    s,
    [
      ['Until the brakes work', 'Average', 'Longest', 'At 1 m/s'],
      ['Long road', '261 ms', '441 ms', '45 cm'],
      ['Short road', '116 ms', '**171 ms**', '**18 cm**'],
    ],
    { x: 5.7, y: 4.15, w: 7.03, colW: [2.7, 1.4, 1.5, 1.43], fs: 18, rowH: 0.6, align: ['left', 'right', 'right', 'right'] },
  );
  src(s, `Reflex: ${cites('openstax_reflex')}. Zones: ${cites('nav2_collision_monitor')}.`, 5.7, 6.4, 7.03);
  D.deeper(s, 'C6.G8', 'Reflex and safety');

  s = D.slide(
    'Text left',
    'Do not guess: every reading carries its time',
    [
      'Where does your robot lose its time? The code does not show it, because the time is lost between the programs.',
      'The laser writes the moment of measurement into the message, the **time stamp**. Every program copies it into its own output.',
      'The wheel program compares: now, minus the time stamp. This is the **age** of the data.',
      'Data that is too old? **Brake.** And show the age on the screen: if it jumps from 0.2 to 0.8 seconds, you have found a fault.',
    ],
    `MEASURING (3 min)
WHY "not 0 <= age <= 0.5" and not "age > 0.5"? A negative age means that two clocks do not agree. And a stamp that is no number would pass the question "age > 0.5" without an alarm. Only a clear yes lets the robot drive.

THIS LINE RUNS AT EVERY ROUND of the wheel program, 100 times per second, also if no new command comes. Then the age of the last command grows until the robot brakes.

THE COMMON MISTAKE: a program takes a picture, works for 200 ms and writes the CURRENT time into its result. Then the result looks fresh, and the delay is invisible. In C1 we saw what late data does to a map.

TOOLS IN ROS 2: the header of a message has a field "stamp". The command "ros2 topic delay" compares it with the present time. For details there is ros2_tracing.

CLOCKS: if the laser and the motors sit on different computers, their clocks must agree, otherwise the difference has no meaning (A3).

THE NUMBERS OF OUR ROBOT: when the wheel program reads the command, the data is between 0.03 and 0.38 s old, 0.2 s on average (own calculation). The delay of 0.26 s from the guest to the brakes is longer: it also contains the wait before the laser looks, and the 0.05 s of the motor.

A NUMBER FOR EVERY READING helps, too: cmd.id = scan.id, in a field that you define yourself. Then one sees which readings were used, and which were replaced by a newer one before anybody looked at them.

WRITE DOWN two numbers: the average, and the value that 95% of the cases stay below. The longest one of a short test is often too good.

LINK TO SOFTWARE: in web services this is called distributed tracing: a number travels with a request through all services.`,
  );
  D.code(
    s,
    `def scan_arrived(scan):
    cmd = follow_path(scan)
    cmd.stamp = scan.stamp     # not now()!
    publish(cmd)

# at the wheels
age = now() - cmd.stamp
if not 0 <= age <= 0.5:        # seconds
    brake()`,
    5.7, 1.35, 7.03, 3.5, 17,
  );
  big(s, 5.7, 5.05, 3.42, '0.2 s', 'ordinary age when the wheel program reads the data', X.S, 1.4);
  big(s, 9.31, 5.05, 3.42, '0.5 s', 'our limit: longer than bad luck (0.38 s)', X.A, 1.4);
  D.deeper(s, 'C6.G7', 'Reaction time and age');

  s = D.slide(
    'Text left',
    'You calculate: a drone in the forest',
    [
      'A drone flies at **8 m/s**. Its camera takes 20 pictures per second. Every picture wakes the program that finds trees; it needs 40 ms.',
      'The path program runs 10 times per second and needs 10 ms. Then it takes 100 ms until the drone tilts and brakes.',
      '**1.** The longest time until it brakes?\n**2.** The way until it stands?\n**3.** It sees trees at 12 metres. Enough?\n**4.** What would you change first?',
    ],
    `CALCULATION (4 min)
Three minutes in pairs. The solution is on the next slide.

HINT for those who are stuck: longest time means that every message arrives just after its program has gone back to sleep. The camera also has a period: 1/20 s = 50 ms.

The formula for the way is on the slide "Milliseconds become centimetres". The drone brakes with 6 m/s².`,
  );
  [
    ['Camera', '20 pictures per second', X.S],
    ['Find trees', '40 ms, woken by each picture', X.S],
    ['Path', '10 rounds per second, 10 ms of work', X.T],
    ['Tilt the drone', '100 ms', X.A],
    ['Brake', '6 metres per second, every second', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.03;
    box(s, r[0], null, 5.7, y, 2.6, 0.85, r[2], { fs: 19 });
    D.txt(s, r[1], { x: 8.55, y, w: 4.2, h: 0.85, fontSize: 19, valign: 'middle' });
    if (i < 4) D.line(s, 7.0, y + 0.85, 7.0, y + 1.03, { w: 2.5, color: X.INK });
  });

  s = D.slide(
    'Title only',
    'The drone needs 7.8 metres, and most of it is braking',
    null,
    `SOLUTION (2 min)
1. 50 ms (camera) + 40 ms (find trees) + 100 ms (wait for the path program) + 10 ms + 100 ms (tilt) = 300 ms.
2. 8 x 0.300 = 2.40 m. Braking: 8 x 8 / (2 x 6) = 5.33 m. Together 7.73 m, rounded up 7.8 m.
3. Yes, with 4.2 m to spare. But only if the first picture already shows the tree. If the program misses it in four pictures, that costs 4 x 0.05 x 8 = 1.6 m. If it sees thin branches only at 6 m, it is not enough.
4. The easy change: wake the path program by the message. 200 instead of 300 ms, 0.8 m gained. The large change: fly more slowly. At 6 m/s the drone needs 1.8 + 3.0 = 4.8 m.

FOR FAST STUDENTS: at which speed are exactly 12 metres needed? v x 0.3 + v² / 12 = 12 gives about 10.3 m/s. And would 30 pictures per second be better? No: the program needs 40 ms for each, so it can take at most 25 per second. The rest piles up, or has to be thrown away (caution 2).`,
  );
  D.table(
    s,
    [
      ['Question', 'Way to the answer', 'Answer'],
      ['1. Longest time', '50 + 40 + 100 + 10 + 100 milliseconds', '**300 ms**'],
      ['2. Way until it stands', '8 × 0.300 + 8² / (2 × 6) = 2.40 + 5.33 metres', '**7.8 m**'],
      ['3. Are 12 metres enough?', 'Yes, if the first picture already shows the tree', '**4.2 m** to spare'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 6.23, 2.5], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65] },
  );
  D.txt(s, '4. What would you change first?', { x: 0.6, y: 4.15, w: 12, h: 0.4, fontSize: 19, bold: true });
  big(s, 0.6, 4.65, 5.95, '7.0 m', 'if the message wakes the path program: 100 ms less', X.S, 1.35);
  big(s, 6.78, 4.65, 5.95, '4.8 m', 'if the drone flies at 6 instead of 8 metres per second', X.A, 1.35);

  // ════════════════ C6.7
  D.section('C6.7 Faults and recovery', 'C6.7');
  s = opener(
    'C6.7',
    'What if something breaks?',
    ['Cables become loose, wheels slip, guests put beds into the corridor. What a robot does in the minute after that decides whether it is useful.'],
    'About 40 minutes',
    `Transition slide (1 min).
The line is the heartbeat of the robot. Every healthy program sends one from time to time. When it stops, a clock notices it, the robot changes its behaviour, and when the beat comes back, the work goes on.

Ask: "What is the most frequent fault of a robot in your own projects?" Often: a loose cable, an empty battery, the wrong Wi-Fi network.

This topic was a "maybe" in the course plan. The exercise uses its ideas, so do not leave it out completely.`,
  );
  D.img(s, G + 'C6_part1_slide33_topic7_opener.gif', 7.35, 1.1, 5.4, 5.4, 'A heartbeat line under a robot. It becomes flat, the robot turns orange, then the beat returns');

  s = D.slide(
    'Text top',
    'Four ways to fail, and each needs its own alarm',
    ['A program that crashes is easy to notice. The other three look healthy from the outside.'],
    `KINDS OF FAULTS (3 min)
Cover the lower half first and ask: "How would you notice it?"

CRASH: the operating system reports it. A supervisor starts the program again; in ROS 2 the launch file can do this. Danger: a program that crashes and restarts every five seconds. So count the restarts.

SILENCE: the program lives, but the cable is loose. In the exercise the laser becomes silent after 1.5 seconds. Without a check, the robot believes that the way is free, and crashes after 3 seconds.

WRONG VALUES: they arrive on time, and they are wrong. The lens is dirty, the wheel slips, the door is made of glass. This is the difficult case. Is the value possible at all? Does it fit the one before? Does it fit a second sensor?

SLOWNESS: everything is right, but too late, because a second program uses the same computer. Look at the age of the data (C6.3).

"Which of the four does a neural network have?" Mostly the third. It always gives an answer, also for a picture of something that it has never seen.

WORDS for specialists: a fault (loose cable) leads to an error (no new data), and the error to a failure (the robot hits the cart). The taxonomy is by Avizienis and others, see C6.G9.`,
  );
  const FT = [
    ['Crash', 'The program is gone.', 'The operating system', 'Start it again, and count', X.G, tb.TbBug],
    ['Silence', 'No message any more.', 'Only a clock', 'A time limit', X.P, tb.TbVolumeOff],
    ['Wrong values', 'On time, but not true.', 'Only a comparison', 'A second source', X.A, tb.TbMoodCrazyHappy],
    ['Slowness', 'Right, but too late.', 'Only the time stamp', 'Watch the age of the data', X.T, tb.TbClockHour4],
  ];
  for (const [i, r] of FT.entries()) {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.0, 2.86, 4.35);
    D.dot(s, x + 0.22, 2.25, 0.85, r[4], '');
    await D.icon(s, r[5], x + 0.36, 2.39, 0.57, i === 1 ? '17212B' : 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.2, y: 2.25, w: 1.6, h: 0.85, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.22, y: 3.3, w: 2.5, h: 0.6, fontSize: 18 });
    D.txt(s, 'Who notices it?', { x: x + 0.22, y: 4.05, w: 2.5, h: 0.3, fontSize: 14, color: X.G });
    D.txt(s, r[2], { x: x + 0.22, y: 4.35, w: 2.5, h: 0.6, fontSize: 17 });
    D.txt(s, 'Your alarm', { x: x + 0.22, y: 5.1, w: 2.5, h: 0.3, fontSize: 14, color: X.G });
    D.txt(s, r[3], { x: x + 0.22, y: 5.4, w: 2.5, h: 0.75, fontSize: 17, bold: true });
  }
  D.deeper(s, 'C6.G9', 'Detecting faults');

  s = D.slide(
    'Text left',
    'Silence is not “all clear”: it needs a time limit',
    [
      'A silent laser sends no obstacles. For a careless program this looks like an empty corridor.',
      'So the program notes with **its own clock** when a message arrives. If this is too long ago, it treats the sensor as dead.',
      'Such a regular sign of life is called a **heartbeat**, the alarm a **timeout**.',
      'Our laser sends 10 times per second. The limit is 0.3 seconds: three messages are missing.',
    ],
    `TIMEOUT (3 min)
The drawing: every point is a message of the laser, one every 0.1 seconds. The last one comes at 1.5 seconds, as in the exercise. At 1.8 seconds the limit is reached.

TWO QUESTIONS, TWO TIMES. "Is the sensor silent?" compares now with the moment of ARRIVAL, and both come from the clock of this computer. "Is the reading old?" compares now with the TIME STAMP of the measurement (C6.3). A program needs both. A laser that sends every 0.1 s, but always 0.35 s late, is not silent: only the second question finds it. And if the clocks of laser and computer differ, the time stamp says nothing about silence.

AT THE START nothing has arrived yet. Set robot.heard to a very old time, so that laser_ok() answers no until the first message is there.

HOW LONG SHOULD ONE WAIT? With one message every 0.1 s, one lost message makes a gap of 0.2 s. A limit below 0.2 s gives an alarm for every single lost message. A long limit is quiet, but the robot drives blind for longer. Three missing messages are an ordinary choice. This assumes that every message needs about the same time on its way. C6.G9 computes how often a false alarm happens.

During the 0.3 seconds a robot with 0.8 m/s drives on for 0.8 x 0.3 = 0.24 m. This belongs into the calculation of C6.3.

You know the idea from C1: the wheels of the mail robot stopped when no command arrived for 0.3 seconds.

IN THE EXERCISE the silence is simulated: the library ignores the laser from this moment and counts the age of the last scan itself. The rule for the tree is the same.

WHAT TO DO AT THE ALARM: brake. In the exercise the robot may go on slowly, because nobody is in the corridor.

Ask: "Who watches the watchman?" The last check in front of the wheels has a time limit itself; and the motor controller has one, too. But all of these are ordinary software. The protection of people does not depend on them (C6.1).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.95);
  {
    const px = (t) => 6.0 + t * 2.75, y = 2.75;
    D.txt(s, 'Messages of the laser', { x: 6.0, y: 1.5, w: 5, h: 0.4, fontSize: 18, bold: true });
    D.card(s, px(1.5), 2.25, px(1.8) - px(1.5), 1.0, { fill: 'F8DDAF', r: 0.02, name: 'Patience' });
    D.card(s, px(1.8), 2.25, px(2.35) - px(1.8), 1.0, { fill: 'F3B9A6', r: 0.02, name: 'Alarm' });
    D.line(s, 6.0, y, 12.5, y, { w: 2, color: X.G });
    for (let i = 0; i <= 15; i++) D.dot(s, px(i * 0.1) - 0.085, y - 0.085, 0.17, X.S);
    [0, 0.5, 1, 1.5].forEach((t) => D.txt(s, t.toFixed(1) + ' s', { x: px(t) - 0.4, y: 3.35, w: 0.8, h: 0.3, fontSize: 15, align: 'center', color: X.G }));
    D.txt(s, 'waits', { x: px(1.5) - 0.1, y: 1.9, w: 1.0, h: 0.32, fontSize: 15, align: 'center', bold: true, color: DAMB });
    D.txt(s, 'alarm: sensor dead', { x: px(1.8) - 0.1, y: 3.75, w: 2.2, h: 0.35, fontSize: 16, bold: true, color: 'C0392B' });
    D.txt(s, '1.8 s', { x: px(1.8) - 0.35, y: 3.35, w: 0.9, h: 0.3, fontSize: 15, align: 'center', bold: true, color: 'C0392B' });
  }
  D.code(
    s,
    `def scan_arrived(scan):
    robot.heard = now()       # not scan.stamp!
def laser_ok():
    return now() - robot.heard < 0.3  # s`,
    5.7, 4.45, 7.03, 1.45, 16,
  );
  D.txt(s, 'In the exercise this question stands at the far left of the tree.', { x: 5.7, y: 5.97, w: 7.03, h: 0.45, fontSize: 17, valign: 'middle' });
  D.deeper(s, 'C6.G9', 'How long to wait');

  s = D.slide(
    'Text left',
    'Two sensors that fail for different reasons',
    [
      'The wheels say: we are turning. The gyroscope says: we are not. One of them is wrong. We notice the fault without knowing the truth.',
      'Here one wheel spins on a wet floor for 1.2 seconds. Each curve alone looks healthy.',
      'The method works because the two have different weak points. Two equal wheel sensors would make the same mistake together.',
    ],
    `TWO SOURCES (3 min)
The chart is a simulation with noise. Real turns between 1.0 and 2.5 s (to the left) and between 6 and 7 s (to the right): both sensors agree. Between 4.0 and 5.2 s the wheel slips: the wheels report a turn of 0.55 rad/s that does not exist.

rad/s is the unit for turning speed: 1 rad is about 57 degrees.

WHICH ONE IS WRONG? Two sources can only say THAT something is wrong. For WHO one needs a third one, or knowledge: on a wet floor the wheels are wrong, and the gyroscope is right (C6.G9).

MORE PAIRS, let the students find them: the current of the motor against its speed (something is blocked). The laser against the map (I am not where I think). The camera against the laser (glass door). The commanded speed against the measured one (motor or cable).`,
  );
  H.lines(s, J.res.t, [['Wheels', J.res.w, 'a'], ['Gyroscope', J.res.g, 't']], 5.7, 1.3, 7.03, 4.3, { title: 'How fast do we turn? (rad/s)', lo: -1, hi: 1, unit: 0.5, fmt: '0.0', xu: 1, xf: '0', alt: 'Line chart: wheels and gyroscope agree, except between 4 and 5.2 seconds, where the wheels report a turn of 0.55 radians per second' });
  D.card(s, 5.7, 5.7, 7.03, 0.8);
  D.txt(s, 'From 4.0 to 5.2 seconds the two do not agree.', { x: 5.95, y: 5.7, w: 6.55, h: 0.8, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'The difference needs a limit, and some patience',
    [
      'The difference of the two is called a **residual**. Sensors are noisy, so it is never exactly zero.',
      'Our **limit** is 0.15. On a good day the largest difference was 0.10.',
      'Our **patience** is six measurements in a row. One of them comes every 0.05 seconds. The alarm rings 0.25 seconds after the start of the slip.',
      'A low limit gives false alarms, and soon they are ignored. A high limit finds the fault too late.',
    ],
    `LIMIT AND PATIENCE (3 min)
Same simulation as on the last slide. The slip starts at 4.0 s. The alarm comes at 4.25 s, at the sixth measurement above the limit.

WHY PATIENCE? With the noise of this example, single measurements cross the limit 0.15 about once in 7 minutes without any fault. Six in a row practically never do (C6.G9 has the calculation).

HOW DOES ONE FIND THE LIMIT? Record data of good days, look at the largest values, and stay above them. Then record or simulate the fault, and check that it is found in time.

LINK TO MACHINE LEARNING: this is anomaly detection, with the same conflict between false alarms and missed faults (precision and recall).

r has a sign: plus if the wheels report the faster turn to the left. The chart shows its size, without the sign, and the alarm compares this size with the limit.`,
  );
  H.lines(s, J.res.t, [['Size of the residual', J.res.r, 'a'], ['Limit 0.15', J.res.t.map(() => 0.15), 'g']], 5.7, 1.3, 7.03, 3.95, { title: 'Wheels minus gyroscope, without the sign (rad/s)', lo: 0, hi: 0.8, unit: 0.2, fmt: '0.0', xu: 1, xf: '0', alt: 'Line chart: the difference stays below 0.1 and jumps to 0.55 between 4 and 5.2 seconds. The limit is a line at 0.15' });
  formula(s, 'C6_part1_eq_residual', 'r is the residual, ω the turning speed. The size of r is compared with the limit.', 5.7, 5.35, 7.03, 1.1, { fs: 21, split: 3.8, size: 16 });
  D.deeper(s, 'C6.G9', 'Limits and false alarms');

  s = D.slide(
    'Text left',
    'The ladder: small remedies first, a person last',
    [
      'The robot cannot get through. Now what? It climbs a ladder of remedies. The cheap and harmless ones come first.',
      '**Case 1:** the map still contains a person who has left. Clearing the map is enough.',
      '**Case 2:** there really is a box. A new scan does not help, waiting does not help. The robot backs up and takes the other corridor.',
      'After every remedy the robot tries to drive again. In the tree this is a Fallback.',
    ],
    `RECOVERY (3 min)
You know this ladder from your computer: close the window, start the program again, start the computer again, ask a friend.

Draw it on the board: Fallback( drive, Sequence(clear the map, drive), Sequence(turn, drive), Sequence(wait, drive), Sequence(back up, drive), call a person ). The word "drive" stands behind every remedy: a clean map alone brings no order to room 202.

"Why turn on the spot?" The laser may have a blind area, or the localisation gets better when the robot sees the room from all sides.

"What does a guest think who sees a robot turning in circles?" That it is broken. Behaviour in trouble is also communication. Lecture E2.

In our drawing "back up, other way" is one rung. In Nav2 the robot only backs up; the next path then leads through the other corridor.`,
  );
  await fig(s, G + 'C6_part1_topic7_ladder.gif', 'Two cases with a ladder of five remedies. An old map entry is solved on rung 1, a real box on rung 4 through the other corridor', { key: 'The lowest rung that works is the best one.' });

  s = D.slide(
    'Text left',
    'Three rules for the ladder',
    [
      '**Harmless first.** Driving backwards is not harmless: many robots do not see what is behind them.',
      '**A limit for every rung,** in seconds and in tries. Without it a robot turns on the spot all night.',
      '**Count.** Ten small repairs per hour show that something larger is wrong.',
      'Nav2 has such a ladder: at most 6 repairs. If the work then fails once more, it reports failure.',
    ],
    `RULES (3 min)
The table shows the standard values of Nav2 for ROS 2 Lyrical (December 2026). 1.57 rad are 90 degrees.

Nav2 takes ONE rung after each failure, and the next one after the next failure. After the last rung it starts again with the first. With 6 repairs that means: clear, spin, wait, back up, clear, spin. After the sixth repair the work gets its seventh and last try. If it fails, too, the whole navigation has failed, and the program above has to decide.

A REPAIR CAN FAIL, TOO, for example if there is no room to turn. Then Nav2 takes the next rung at once. If the last rung of the list (back up) fails, the navigation ends at once, also before the sixth repair.

THE COUNTER belongs to one trip. A little progress between two failures does not set it back; it begins at zero with the next goal. So Nav2 itself does not notice "ten repairs per hour". It tells the number of repairs of the present trip in its feedback (number_of_recoveries). Your own program has to add them up and report them.

For a robot in a hotel one would change the values: a quarter turn in a narrow corridor with people looks strange, and 5 seconds are short if a guest is unlocking a door.`,
  );
  D.table(
    s,
    [
      ['Rung', 'Remedy in Nav2', 'Standard value'],
      ['1', 'Clear the maps of obstacles', 'both costmaps'],
      ['2', 'Spin on the spot', '1.57 rad = 90°'],
      ['3', 'Wait', '5 seconds'],
      ['4', 'Back up', '0.30 m at 0.15 m/s'],
      ['', '**Repairs on one trip, at most**', '**6**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [0.9, 3.63, 2.5], fs: 18, rowH: 0.62 },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.txt(s, 'The fifth rung, calling a person, is your job.', { x: 5.95, y: 5.35, w: 6.55, h: 1.05, fontSize: 18, valign: 'middle' });
  src(s, `Nav2 for ROS 2 Lyrical, December 2026: ${cites('nav2_tree')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C6.G6', 'The repairs of Nav2');

  s = D.slide(
    'Text top',
    'Doing less is often better than stopping',
    ['Between “carry on” and “stand still” there is a third way: do less, safely. This is **graceful degradation**.'],
    `LESS IS BETTER THAN NOTHING (3 min)
Cover the right column first. Ask for each line: "What can the robot still do?"

THE LASER IS SILENT: bumper and wheels still work. In our exercise nobody is in the corridor, so the robot may drive on at 0.3 instead of 0.8 m/s: it touches the cleaning cart gently and takes another way. All three orders arrive, after 104 seconds. With a working laser it needs 50.
IN A HOTEL WITH PEOPLE this is the wrong answer. Without its laser the robot cannot know whether somebody is near, and a low speed alone protects nobody. It stops and calls a person, unless a safety function covers the drive (E3).

NO WI-FI: a robot that needs the network for every step stands still in the lift.

THE CLOUD MODEL: the robot loses its conversation, and keeps its brakes and its routes.

THE RULE behind the table: the speed follows the quality of the information.

For software people: a web shop whose recommendation service has failed still sells things.`,
  );
  D.table(
    s,
    [
      ['What is lost', 'Bad: carry on', 'Bad: stand still', 'Better'],
      ['The laser', 'Hits the cart', 'Tells nobody', 'With people: stop and call. Closed corridor: crawl'],
      ['The Wi-Fi', 'Waits for an answer', 'Stands in the lift', 'Finish the order, report later'],
      ['Its own position', 'Enters a wrong room', 'Stands anywhere', 'Slow down, look for a known place'],
      ['Most of its energy', 'Stops on the way', 'Refuses all orders', 'Finish one order, then charge'],
      ['The model in the cloud', 'Repeats itself', 'Does nothing', 'Drive on, without talking'],
    ],
    { x: 0.6, y: 2.25, w: 12.13, colW: [2.6, 2.7, 2.5, 4.33], fs: 17, rowH: [0.45, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Rule: the speed follows the quality of the information. No information about people: stop.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Text top',
    'What may a machine do when it does not know what to do?',
    ['“If in doubt, stop” is right for a robot vacuum. Every machine needs its own **safe state**, also for the case that a sensor is lost. It is found before the machine runs for the first time.'],
    `SAFE STATE (4 min)
Cover the lower half and let the class discuss each machine for half a minute.

VACUUM: stand still, and say so. Somebody may still stumble over it, so not in the middle of a doorway.
DRONE: motors off is the worst answer. Hover, fly to a known place, land slowly. Even landing needs a place without people.
CAR: braking hard on a motorway is dangerous for those behind. A car goes to the side, slowly, with warning lights. For this it must still be able to see and to steer, so important parts exist twice (C9).
PATIENT LIFT: never let go. A brake holds the person, also without current, and the lift calls for help. It does not move by itself, because nobody knows what is under the person. A helper can lower it slowly by hand, also without current. (E3 has the same example.)

THE ANSWER DEPENDS ON WHAT STILL WORKS. A drone without its camera can still hover, a drone with an empty battery cannot. So the list has one line for every important part that can fail.

THREE QUESTIONS: What happens if the energy is suddenly gone? What happens if the machine stands exactly here for one hour? Who is near it?

AT HOME: find the safe state of a lift, of a robot arm that is welding, of a pump for medicine.

E3 looks at the standards for this.`,
  );
  const SF = [
    ['Robot vacuum', 'Stand still', 'It does not fall, and the people near it can walk around it.', X.S, tb.TbVacuumCleaner],
    ['Drone', 'Hover, then land', 'Motors off means a crash. And landing needs a free place.', X.P, tb.TbDrone],
    ['Self-driving car', 'To the side, slowly', 'Braking hard on a motorway is dangerous for the others.', X.T, tb.TbCar],
    ['Patient lift', 'Hold, call for help', 'A brake holds, also without current. A helper lowers it slowly by hand.', X.A, tb.TbHeartHandshake],
  ];
  for (const [i, r] of SF.entries()) {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.4, 2.86, 4.0);
    D.dot(s, x + 0.22, 2.65, 0.9, r[3], '');
    await D.icon(s, r[4] || tb.TbRobot, x + 0.37, 2.8, 0.6, i === 1 ? '17212B' : 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 0.22, y: 3.7, w: 2.5, h: 0.35, fontSize: 16, color: X.G });
    D.txt(s, r[1], { x: x + 0.22, y: 4.05, w: 2.55, h: 0.7, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 0.22, y: 4.8, w: 2.45, h: 1.5, fontSize: 17 });
  }
  D.deeper(s, 'C6.G8', 'Stop categories');

  s = D.slide(
    'Text left',
    'Many good steps make a mediocre job',
    [
      'An order needs five steps: lift, corridor, door, hand over, way home. Each one works in 99 of 100 cases.',
      'Together: about 95 of 100 orders, if the steps do not influence each other. With 20 steps only 82.',
      'One can make every step better. Or the robot notices a failure and tries again.',
      'If the second try also works in 99 of 100 cases, a step reaches 99.99%, and 20 steps 99.8%.',
      'Two conditions: it must notice the failure, and the reason for it must be gone.',
    ],
    `ARITHMETIC OF RELIABILITY (3 min)
0.99 to the power of 5 = 0.951. 0.99 to the power of 20 = 0.818.
With a second try: 1 - 0.01 x 0.01 = 0.9999 per step, for 20 steps 0.998.

THE TWO CONDITIONS, let the class find examples:
Notice: a gripper without a sensor believes that it holds the cup.
Reason gone: if the door is locked, it is locked the second time, too. So change something: another way, another grasp, more light. If the reason was chance (a guest walked past), the same try may work.

If the second try works in only half of the cases, 20 steps reach 90.5% (C6.G10).

Multiplying is allowed if the steps fail independently of each other.

LINK TO MACHINE LEARNING: 99% in a benchmark looks excellent. In a chain of twenty decisions, a hundred times a day, it means 18 complaints per day.

A1 had the chain for a warehouse. There the question was how many tests one needs.`,
  );
  {
    const n = [...Array(21).keys()];
    H.lines(s, n, [['Without a second try', n.map((k) => +(100 * 0.99 ** k).toFixed(2)), 'a'], ['With a second try for each step', n.map((k) => +(100 * 0.9999 ** k).toFixed(2)), 's']], 5.7, 1.3, 7.03, 3.95, { title: 'Jobs that succeed, in %', lo: 70, hi: 100, unit: 10, xu: 5, xf: '0', xt: 'Number of steps in the job', alt: 'Line chart: with 20 steps 82 percent of the jobs succeed without a second try and 99.8 percent with one' });
  }
  formula(s, 'C6_part1_eq_chain5', 'Five steps', 5.7, 5.4, 7.03, 0.95, { fs: 19, split: 5.6, size: 17 });
  D.deeper(s, 'C6.G10', 'Reliability with retries');

  s = D.slide(
    'Text left',
    'Two robots, 1,000 orders: who is better?',
    [
      '**Robot A** is precise. Each of the five steps works in 99% of the cases. If one fails, it calls a person.',
      '**Robot B** makes more mistakes: 97% per step. But it tries again, up to two more times. Each new try takes 40 seconds and works in 80% of the cases.',
      'Both notice 95% of their failures. The other 5% stay unnoticed. A call costs a person 3 minutes.',
      'One small square is one order.',
    ],
    `TWO ROBOTS (3 min)
Give the class one minute with the picture only: "Which robot would you buy?"

THE MODEL, our own calculation (C6_part1_numbers.py), not data of a product:
- an order has five steps, one after the other;
- robot A: 0.99 per step, no second try;
- robot B: 0.97 per step; after a noticed failure up to two more tries, each works with 0.8 and takes 40 seconds;
- every failure, also of a later try, is noticed with 0.95. An unnoticed failure makes the order wrong (for example the wrong door);
- after a call, a person finishes the order, 3 minutes per call;
- the steps do not influence each other.

Exact values per 1,000 orders: A 951.0 / 0 / 46.6 / 2.5. B 858.7 / 127.0 / 5.1 / 9.1. The picture shows rounded numbers. A simulation with 200,000 orders gives the same.

The next slide separates the five numbers.`,
  );
  await fig(s, A + 'C6_part1_topic7_thousand_orders.png', '1,000 squares for each robot. Robot A: 951 right at the first try, 47 with help from a person, 2 wrong and not noticed. Robot B: 859 at the first try, 127 after another try, 5 with help, 9 wrong and not noticed', { cap: 'Own calculation with the numbers on the left.', key: 'Robot A: 95% at the first try. Robot B: only 86%.' });

  s = D.slide(
    'Text top',
    'One “success rate” hides five different numbers',
    ['Both robots deliver almost everything in the end. They differ in the way to get there, and in who pays for it.'],
    `FIVE NUMBERS (3 min)
READ THE TABLE LINE BY LINE
First try: A is better. A film shows only this number.
In the end, without a person: B is better.
Cost of recovery: B needs 6.7 seconds more per order on average (1.9 hours of robot time per 1,000 orders).
Help from a person: A needs about nine times as many calls. 47 calls of 3 minutes are 2.3 hours, 5 calls are 15 minutes.
Wrong and not noticed: B is worse. A second try helps only if the failure was noticed. If B noticed 99% of its failures, this number would fall from 9 to about 2.

WHAT TO TAKE AWAY: a report about a robot should name all of these numbers. "98% success" without the word "first try" or "in the end" says little.

Ask: "Which robot would you take for medicine?" Then the last line counts most. "For a hotel with one person at night?" Then the line with the person.

How sure such numbers are after a test with 100 orders: A1 and C6.G10.`,
  );
  D.table(
    s,
    [
      ['Per 1,000 orders', 'Robot A: precise', 'Robot B: tries again'],
      ['Right at the first try', '[[k|951]]', '859'],
      ['Right in the end, without a person', '951', '[[k|986]]'],
      ['Cost of recovery: time of the robot', '[[k|none]]', '1.9 hours'],
      ['Help from a person', '47 calls, 2.3 hours', '[[k|5 calls, 15 minutes]]'],
      ['Wrong, and not noticed', '[[k|2]]', '9'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [5.13, 3.5, 3.5], fs: 19, rowH: 0.6 },
  );
  D.txt(s, 'Trying again helps only when the failure was noticed. So robot B needs better checks before it needs better hands.', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 18, bold: true });
  D.deeper(s, 'C6.G10', 'Tests and dependent errors');

  s = D.slide(
    'Text left',
    'How to call for help',
    [
      'The last rung of the ladder is a person. She looks after twenty robots and has thirty seconds.',
      'A good call answers four questions: where is the robot, what did it want, what has it tried, and what can I click?',
      'The robot makes proposals. The person only chooses.',
      'While it waits, it stands at the side of the way.',
    ],
    `CALLING A PERSON (3 min)
Compare both messages. Everybody has received the upper one, from a printer.

FOR SOFTWARE DEVELOPERS: an error message is a user interface. The reader did not write the program, is in a hurry, and does not see what you see.

WHY PROPOSALS? A click takes seconds, typing takes a minute. And the answers can be collected: after 500 calls you know the most frequent case, and that is the next thing to repair. Every call is also a labelled example for training.

SAFETY: the person in the office may propose a way. Our checks at the bottom still limit every movement, and the safety functions work without any of these programs.

"What should the robot say to a guest who stands in front of it?" Something short and true: "I cannot continue. Help is coming. You can walk past me."

SMALL TASK: rewrite the last error message of your own program in this form.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.05, { line: 'C0392B', lw: 1.5 });
  D.txt(s, '**Bad**', { x: 5.95, y: 1.35, w: 0.9, h: 1.05, fontSize: 17, valign: 'middle', color: 'C0392B' });
  D.txt(s, [{ t: 'Robot 7: ERROR 0x3F navigation aborted', o: { fontFace: 'Courier New' } }], { x: 6.9, y: 1.35, w: 5.7, h: 1.05, fontSize: 15, valign: 'middle' });
  D.card(s, 5.7, 2.6, 7.03, 3.35, { line: '2E9E5B', lw: 1.5 });
  D.txt(s, '**Good**', { x: 5.95, y: 2.75, w: 0.9, h: 0.4, fontSize: 17, color: X.OK });
  D.txt(
    s,
    ['**Robot 7, third floor, in front of room 314**', 'I want to bring an order to 318. A bed stands across the corridor. I have waited for 5 minutes. The other corridor is closed.', 'I am standing at the wall.'],
    { x: 6.9, y: 2.75, w: 5.6, h: 2.3, fontSize: 17, paraSpaceAfter: 6 },
  );
  ['Show camera', 'Wait 10 min', 'Go back', 'Call the floor'].forEach((t, i) => box(s, t, null, 5.95 + i * 1.66, 5.05, 1.56, 0.65, X.T, { fs: 15 }));

  s = D.slide(
    'Text left',
    'Calls per hour decide how many robots one person can serve',
    [
      'A robot calls after two hours of work on average, and each call takes 3 minutes. Then 20 robots need about half an hour of work per hour.',
      'This looks like room for 40 robots. But calls come at random moments. If the person is busy, the next robot waits.',
      'So decide first how long a robot may wait. For 3 minutes on average the limit is 29 robots, not 40.',
      'Fewer calls per robot help everybody. So count them.',
    ],
    `THE OPERATOR (2 min)
20 robots x 1/2 call per hour x 3 minutes = 30 minutes per hour, a little less in the table (48% of an hour), because a waiting robot does not work.

WHY THE LAST COLUMN? An average hides the bad evenings. With 40 robots one call in twenty waits longer than 23 minutes.

THE WAITING TIMES come from our own simulation of 400,000 calls: every robot works for a random time, two hours on average, then it calls, waits for its turn, is helped for 3 minutes, and works again. C6.G10 has a formula for the crowded case.

WITH 60 ROBOTS the person works without a break and can take 20 calls per hour. A third more robots than 45 do not bring more work, they only stand in the queue.

The same effect: a supermarket till, a hospital, a web server. Above about 80% every further percent costs a lot of waiting.

A robot that stands in the way while it waits causes the next call.

20 robots are an example. Real fleets differ very much. The number of robots per person is called fan-out in research. Lecture E1 is about fleets.`,
  );
  D.table(
    s,
    [
      ['Robots', 'Person is busy', 'A robot waits, on average', '95% wait less than'],
      ['20', '48%', '1.2 minutes', '5 minutes'],
      ['29', '69%', '**3 minutes**', '10 minutes'],
      ['40', '91%', '**9 minutes**', '23 minutes'],
      ['50', '99.6%', '**27 minutes**', '49 minutes'],
      ['60', '100%', '**57 minutes**', '79 minutes'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.1, 1.55, 2.38, 2.0], fs: 18, rowH: [0.8, 0.52, 0.52, 0.52, 0.52, 0.52] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.3);
  D.txt(s, 'Own simulation with these numbers. Calls come at random moments.', { x: 5.95, y: 5.0, w: 6.55, h: 1.3, fontSize: 17, valign: 'middle' });
  D.deeper(s, 'C6.G10', 'The queue of the operator');

  // ════════════════ exercise and closing
  D.section('This week in simulation', '');
  s = D.slide(
    'Text left',
    'This week: room service with obstacles',
    [
      'A robot brings orders to three rooms. The tree that you get works on a perfect day. Then you switch on the faults, and change 10 to 20 lines:',
      '- **cart:** a cleaning cart stands in the corridor.',
      '- **asleep:** the guest in 202 does not open.',
      '- **battery:** it is not enough for the whole evening.',
      '- **laser:** it becomes silent after 1.5 seconds.',
      '- **all:** everything on one evening.',
    ],
    `THE EXERCISE (2 min)
Folder: C6_1_room_service. It needs Webots R2027a and Python, no other packages. Not collected, not graded.

THE GUESS: the first run starts as soon as the world is open. To room 203 and back the robot has 16 m to drive, at 0.8 m/s. Each guest opens after 2 seconds, and handing over takes 1 second. Collect some numbers from the class. (Measured: 32 s. 20 s for driving, 9 at the doors, the rest for turning.) The README has a second guess: how many of the 14 nodes are asked in one tick? (2 to 5.)

A CONTROL PANEL opens in the browser; the next slide shows it. You write your tree in the program hotel.py. Our own tree is built in, so the experiments work without programming, too.

THE ANIMATION shows a complete tree on the worst evening (fault "all"): the laser is silent, the robot drives slowly, touches the cart, takes the long way, notices the low battery, charges, delivers to 201, leaves a note at 202, delivers to 203 and drives home. In our measurement this takes 145 seconds.

At the slow speed the robot touches the cart, and its bumper stops it. This is allowed only because nobody is in the corridor. Among people a robot with a silent laser stops and calls for help. The exercise says so, and E3 explains it.`,
  );
  await fig(s, G + 'C6_part1_slide41_simulation_sim1.gif', 'Webots: the robot in the hotel corridor with cart, low battery, silent laser and a sleeping guest. It drives slowly, takes the long way, charges, works on and returns', { cap: 'Webots, the evening with all faults, faster than in reality.', key: '**Guess before you open the world:** how long does a perfect evening take? The first run starts by itself.' });

  // pictures: C6_shared_exercise_pictures.py panel1
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'Open an experiment, choose what you expect, and press **Run**.',
      '**Your tree** stands in the file hotel.py. Change it, save the file, and press **Run: your tree**.',
      '**Our tree** is built in. Tick its ideas, one after the other, and see what each one changes.',
      '**This run** shows the hotel, the battery, and how much of it the way home needs.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 3, choose an answer, press "your tree". As delivered, this is the first tree.

THE PICTURES: on the left experiment 3 before the run. On the right our tree with a guard for the battery. Amber is the battery, teal is what the way home needs plus a reserve of 10%. When the two curves meet, the guard sends the robot home. It charges, and then the work begins again.

THE FIVE IDEAS: plan B for every drive, patience with an end and a note, a guard for the battery, the question "already done?", a guard for the laser. The five ideas are the solutions of the experiments 1 to 5.

"Fast" at the top does not wait for real time.`,
  );
  await D.fit(s, A + 'C6_part1_exercise_panel_first.png', 5.7, 1.35, 3.4, 5.0, 'Control panel in the browser: experiment 3 is open. It asks whether the robot can bring all three orders and still fail, and has two buttons: your tree and our tree with a guard.');
  await D.fit(s, A + 'C6_part1_exercise_panel_run.png', 9.25, 1.35, 3.48, 5.4, 'Control panel after the run with a guard: the hotel from above and two curves. The battery falls until it meets the curve of what the way home needs, then the robot drives home and charges.');

  s = D.slide(
    'Text left',
    'Your building blocks',
    [
      'You change the tree in the file hotel.py. The library (100 lines) and the hotel are finished.',
      'A board in the simulation shows live which node is running, has succeeded or has failed.',
      'The code on the right is the guard for the battery. Read it aloud before you use it.',
      'Draw your tree on paper first. Then change one thing at a time.',
    ],
    `BUILDING BLOCKS (2 min)
The code is a part of one possible solution. "go" and "order" are functions that the students write: go(place) = Fallback(short way, long way).

PATIENCE = 10 stands at the top of hotel.py, with the other numbers. A tree that uses the name follows when somebody changes the number.

ON THE BOARD: orange running, green success, red failure, grey not asked yet. The same colours as in the lecture. Black: stopped before it was ready, for example the work when a guard takes over. A full disc is an answer from this moment. A ring is an older answer: a Sequence does not ask a finished child again.

WHAT USUALLY GOES WRONG
- The guard for the battery stands inside the Sequence instead of in a ReactiveSequence on top.
- The time limit for knocking is forgotten.
- Everything is added at once, and then it is unclear which part works.
- After charging, the robot knocks at 201 a second time. This is intended: find out why.

FOR FAST STUDENTS: invent a sixth fault, build it into tools.py, and give it to a neighbour.`,
  );
  D.table(
    s,
    [
      ['Block', 'Meaning'],
      ['Sequence, Fallback', 'as in the lecture'],
      ['ReactiveSequence', 'starts again on the left at every tick'],
      ['Timeout(PATIENCE, …)', 'failure after 10 seconds'],
      ['Do(hotel.drive_to, 201, "long")', 'an action, with its values'],
      ['Check(hotel.battery_ok)', 'a question'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.5, 3.53], fs: 16, rowH: 0.46 },
  );
  D.code(
    s,
    `tree = ReactiveSequence(
  Fallback(Check(hotel.battery_ok),
    Sequence(go("reception"), Do(hotel.charge))),
  Sequence(order(201), order(202), order(203),
    go("reception")))`,
    5.7, 4.35, 7.03, 2.0, 15,
  );

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `SIX EXPERIMENTS (3 min)
First run each fault once with the original tree. Write down BEFORE you press play what you expect: how many orders arrive, and how does it end?

In the panel open the experiment and press "your tree". As delivered, this is the first tree. The panel sets the fault. After the prediction, students write their own tree or press the button of our tree.

QUESTIONS FOR THE CLASS NOW
Row 1: "The first tree meets the cart. How long does it take until it gives up?"
Row 3: "Can a robot deliver all three orders and still fail?"
Row 5: "Does plan B from experiment 1 help when the laser is silent?" Collect votes. The next slide has the answer.`,
  );
  D.table(
    s,
    [
      ['', 'Fault', 'Your task', 'Your prediction for the first tree'],
      ['1', 'cart', 'Give every drive a plan B: the corridor is a ring', ''],
      ['2', 'asleep', 'Limit the patience, and leave a note', ''],
      ['3', 'battery', 'Build a guard. Where must it stand?', ''],
      ['4', 'battery', 'One guest is woken twice. Why? Repair it with one question', ''],
      ['5', 'laser', 'First try only plan B. Then add a second guard', ''],
      ['6', 'all, then none', 'Everything together. Does it still work on a perfect day?', ''],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [0.5, 1.9, 5.73, 4.0], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );

  s = D.slide(
    'Title only',
    'What we measured: plan B does not help against silence',
    null,
    `RESULTS (3 min)
All values measured in Webots R2027a on 26 December 2026 with the program of the exercise, one run for each line, and again on 27 December 2026 with the control panel: the same results. Differences of a second are normal, because the laser has a little noise.

Row "cart": the first tree meets the cart, waits 3 seconds, reports failure, and a Sequence gives up at the first failure.
Row "battery": all orders delivered, and still a failure: the robot does not come home. With the guard alone it needs 60 seconds and wakes 201 twice. With "already done?" first: 57 seconds, everybody woken once.
Row "laser": with a short and a long way, but without a guard for the laser, it crashes as before. The robot does not know that there is a problem. Plan B needs somebody who notices that plan A has failed. The guard alone is not enough, either: the robot is slow, touches the cart gently, and gives up after 5 seconds without an order. Only both together bring all three.
Row "all": 145 instead of 32 seconds, two orders and a note, and the robot is at home.
The full tree costs nothing on a perfect day: also 32 seconds.`,
  );
  D.table(
    s,
    [
      ['Fault', 'First tree', 'What helps', 'Then'],
      ['none', '32 s, 3 orders, at home', 'nothing needed', 'full tree: also 32 s'],
      ['cart', 'gives up after 5 s, 0 orders', 'Fallback: short way, long way', '50 s, 3 orders'],
      ['asleep', 'still waiting after 180 s, 1 order', 'Timeout 10 s, else a note', '39 s, 2 orders, 1 note'],
      ['battery', '3 orders, empty after 29 s', 'guard on the left, and “already done?”', '57 s, 3 orders, at home'],
      ['laser', 'crash after 3 s', 'guard (laser good, else slow) and plan B', '104 s, 3 orders'],
      ['all', 'crash after 3 s', 'everything together', '145 s, 2 orders, 1 note'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.3, 3.8, 4.03, 3.0], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 0.6, 5.75, 12.13, 0.85);
  D.txt(s, '**Laser:** plan B alone crashes as well. The silent laser never answered “failure”, so plan B was never asked.', { x: 0.9, y: 5.75, w: 11.5, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own measurement in Webots R2027a, 27 December 2026.', 0.6, 6.65);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Let a student say the reason for each sentence before you explain it.

C6.1: between the correction of a wheel and the plan for the evening lies a factor of 360,000 in time.
C6.2: Fallback( is it true?, make it true ).
C6.3: in our robot 180 of 261 milliseconds were waiting.
C6.7: silence, wrong values and slowness need their own alarms.
All: this is also the best plan for a project.

NEXT TIME, part 2: a robot that finds the steps itself, a warehouse, a car, and the question whether a language model should plan.`,
  );
  H.takeaway(s, [
    ['C6.1', 'Plans are slow and know a lot, reflexes are fast. A small check is the last program before the wheels. People need a safety function in addition.', X.T],
    ['C6.2', 'Failure is an answer, and it leads to plan B. Important questions are asked at every tick.', X.S],
    ['C6.3', 'Most of the delay is waiting between the programs. Look at the clocks before you buy a computer.', X.A],
    ['C6.7', 'A silent sensor needs a time limit, and then the robot brakes. Report the first try, the end result and the help separately.', DAMB],
    ['All', 'Build the complete, simple loop first. Then make its parts better.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'layers and trees',
        ask: [
          'Your hand leaves the hot plate before the brain has decided anything. Which layer of a robot is like this, and why is it built this way?',
          'A Sequence has three children. They would answer success, failure, success. What does the Sequence answer? Which child is not asked?',
          'A Fallback has three children. They would answer failure, running, success. What does the Fallback answer?',
          'Sequence(battery good?, work) or ReactiveSequence(battery good?, work): what is the difference?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are two slides later.`,
      },
      {
        name: 'time and faults',
        ask: [
          'Messages arrive at random moments. A program looks for them 10 times per second. How long does one wait, on average and at most?',
          'A robot drives at 0.5 m/s. It needs 0.3 s to react and brakes with 1 metre per second, every second. How far until it stands?',
          'A job has 10 steps. Each works in 98% of the cases, independently of the others. How many of 100 jobs succeed on average?',
          'A delivery robot loses its laser on a railway crossing. What is the safe state?',
        ],
        notes: `CHECK YOURSELF (3 min)
Questions 5 to 7 need a calculator. Question 8 has more than one good answer; the reason counts.`,
      },
    ],
    [
      'The lowest layer. The way through the upper layers would take too long. A reflex knows little and is fast.',
      'Failure. The third child is not asked.',
      'Running. The third child is not asked in this round.',
      'The first asks about the battery once, at the start. The second asks at every tick and interrupts the work. It does not bring the robot home: this needs a plan B on the left.',
      'Half a period on average: 50 ms. At most one period: 100 ms.',
      '0.5 × 0.3 + 0.5² / (2 × 1) = 0.15 + 0.125 = 0.275 m, about 28 cm.',
      '0.98 multiplied ten times = 0.817, so on average about 82 of 100.',
      'Not on the rails. It needs a plan made before: leave slowly with the sensors that still work, or call for help at once.',
    ],
    `ANSWERS (2 min)
1 The signal turns back in the spinal cord. In the robot: the check in front of the wheels.
4 Run with the tree of the exercise and the fault "battery": the first version stops with an empty battery after 29 s. The second notices the low battery after room 201, answers failure and gives up after 11 s, with 26% left. It comes home only with the whole guard: Fallback(battery good?, Sequence(drive home, charge)) as the first child.
6 The formula of C6.3: v times t plus v squared by 2a.
7 82 is an average: one group of 100 jobs may give 78, the next one 86. If the steps influence each other, one may not multiply. With one second try per step, if every failure is noticed and the second try works as well as the first: 1 - 0.02 x 0.02 = 0.9996, to the power of 10 = 0.996.
8 "Stop" is not always the safe state, and driving blind is not safe, either. What the robot can still do without its laser has to be planned before: which other sensors see the rails and the way out, who is warned, and whether such a robot may cross rails at all. Ask for the reason, there is more than one good answer.`,
  );

  D.terms(
    [
      ['Architecture', 'The way in which the programs of a robot are divided and connected.', 'C6.1'],
      ['Deliberative', 'First look, then plan, then act.', 'C6.1'],
      ['Reactive', 'A sensor value goes in, a movement comes out at once, without a plan.', 'C6.1'],
      ['Layer', 'A part of the software with its own speed. The upper ones know more, the lower ones are faster.', 'C6.1'],
      ['Arbitration', 'The rule that decides whose wish reaches the wheels.', 'C6.1'],
      ['Safety function', 'A function whose failure would at once increase the risk of harm. It acts by itself, separate from the ordinary programs.', 'C6.1'],
      ['State machine', 'A program that is always in exactly one state. Events lead from one state to the next.', 'C6.2'],
      ['Behaviour tree', 'A program in the form of a tree. Every part answers with success, running or failure.', 'C6.2'],
      ['Leaf', 'The lowest part of a tree. It does something (action) or asks something (condition).', 'C6.2'],
      ['Tick', 'One round of questions through the tree, from the top, many times per second.', 'C6.2'],
      ['Sequence', 'Asks its children one after the other. The first failure ends it.', 'C6.2'],
      ['Fallback', 'Tries its children one after the other. The first success ends it.', 'C6.2'],
      ['ReactiveSequence', 'A Sequence that starts again with its first child at every tick. What stands left can interrupt.', 'C6.2'],
      ['Guard', 'A question on the left of the work that is asked at every tick, for example “battery good?”.', 'C6.2'],
      ['Timeout', 'A time limit. When it is over, waiting ends and counts as a failure.', 'C6.2'],
      ['Nav2', 'The usual navigation package of ROS 2. A behaviour tree decides what it does next. Its maps of obstacles are called costmaps.', 'C6.2'],
      ['Period', 'The time between two rounds of a program. 10 rounds per second: 100 milliseconds.', 'C6.3'],
      ['Event-driven', 'A program sleeps until a message wakes it, instead of looking at fixed times.', 'C6.3'],
      ['Time stamp', 'The moment of the measurement, written into the message. Now minus the stamp is the age of the data.', 'C6.3'],
      ['Heartbeat', 'A regular sign of life of a program or sensor.', 'C6.7'],
      ['Residual', 'The difference between two sources that should be equal. A large one is a sign of a fault.', 'C6.7'],
      ['Recovery', 'What a robot does after a failure to get back to work.', 'C6.7'],
      ['Graceful degradation', 'Doing less, but safely, when a part has failed.', 'C6.7'],
      ['Safe state', 'What a machine does when it does not know what to do. It is chosen in advance.', 'C6.7'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Facts on the main slides', ids: ['sri_shakey', 'nilsson1984', 'brooks1986', 'bohannon2011', 'rudin2022', 'nvidia2025gr00t', 'harel1987', 'isla2005', 'iovino2022', 'behaviortreecpp', 'pytrees', 'nav2_docs', 'nav2_tree', 'nav2_collision_monitor', 'macenski2020', 'openstax_reflex', 'iso13850-2015', 'iso13849-1-2023', 'eu2023-1230'] },
      { head: 'Go deeper', ids: ['gat1998', 'rosenblatt1997', 'sha2001', 'twist_mux', 'colledanchise2017', 'colledanchise2022', 'biggar2021', 'davare2007', 'durr2019', 'gunzel2021', 'gunzel2023', 'casini2019', 'iec60204-1-2021', 'iso13855-2024', 'iso3691-4-2023', 'avizienis2004', 'isermann2006', 'chen2002', 'page1954', 'hanley1983', 'little1961', 'olsen2004'] },
      { head: 'To read next', ids: [['colledanchise2018', 'The standard book. Chapters 1 to 3 need no mathematics']] },
      { head: 'Programs and icons', ids: [['tabler', 'MIT licence']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All animations, charts and success rates: own simulations and calculations for an invented robot. Title picture: rendered with MuJoCo'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page itself.

Nav2, BehaviorTree.CPP and py_trees were read in December 2026 in their own repositories: Nav2 1.5.4 (ROS 2 Lyrical), BehaviorTree.CPP 4.11.2, py_trees 2.6.0.

All delays in C6.3 and all success rates in C6.7 are calculated for an example robot. They are not measurements of a product.`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['C6.G1', 'Architectures since Brooks', 'Subsumption and its wires, three layers, blackboards, learned layers'],
      ['C6.G2', 'Who gets the wheels', 'Priorities with time limits, scaling a speed, a simple guard over a planner'],
      ['C6.G3', 'What a tick is, formally', 'Trees as switches between controllers, regions, what one can prove'],
      ['C6.G4', 'Memory, reactive nodes, decorators', 'Exact meaning, names in three libraries, switching to and fro'],
      ['C6.G5', 'Trees and state machines', 'Statecharts, translation, what each can express'],
      ['C6.G6', 'The standard tree of Nav2', 'Structure, retry counters, standard values'],
      ['C6.G7', 'The delay of a chain, exactly', 'Bounds, reaction time and age, one start one delay, queues'],
      ['C6.G8', 'Reflex and safety function', 'Stop categories, performance level, a person who walks'],
      ['C6.G9', 'Detecting faults', 'Time limits, false alarms, slow drifts, who is wrong'],
      ['C6.G10', 'Reliability with retries', 'Dependent failures, tests, the queue of the operator'],
    ],
    `GO DEEPER
Ten items for readers who want definitions, limits and literature. They need probability (B2.G items, A0) and some programming.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of C6 will continue with C6.G11: planning languages, task and motion planning, language models as planners, beliefs about the effects of actions.`,
  );

  // ──────────────── G1
  s = D.deep(
    'C6.G1',
    'Text left',
    'Subsumption: layers of small machines, joined by wires',
    [
      'This item shows which architectures exist, and which ideas survived.',
      'In Brooks’ design every layer is a complete behaviour: avoid, wander, explore. It consists of small state machines that send messages over wires.',
      'A higher layer can **suppress** the input of a module (replace the message) or **inhibit** an output (block it) for a fixed time.',
      'So the higher layer takes over. The rule “the check below may always slow down” is a later choice, made for robots among people.',
    ],
    `SUBSUMPTION
Brooks 1986: levels of competence, from 0 "avoid contact" and 1 "wander" to 2 "explore" and further. Every level works without the ones above it, and it goes on working when a higher one is added. Suppression acts on the input of a module, inhibition on its output, both for a given time after a message.

WHAT SURVIVED: build a complete simple robot first and add layers; no layer depends on a perfect world model; fast loops close to the hardware.

WHAT DID NOT SCALE: Gat (1998) reports that higher layers interfere with the inside of lower ones, so that they cannot be designed independently. A small change below forces changes above.

Colledanchise and Ögren (2017) show that a subsumption architecture can be written as a behaviour tree: a reactive Fallback, with the highest layer at the left.`,
  );
  [
    ['Explore', 1.5, X.T],
    ['Wander', 2.95, X.T],
    ['Avoid', 4.4, X.A],
  ].forEach((b, i) => {
    box(s, b[0], `level ${2 - i}`, 7.0, b[1], 2.4, 0.95, b[2], { fs: 18, fs2: 14 });
    D.line(s, 6.1, b[1] + 0.47, 6.95, b[1] + 0.47, { arrow: true, w: 2, color: X.INK });
  });
  D.line(s, 6.1, 1.97, 6.1, 4.87, { w: 2, color: X.INK });
  D.txt(s, 'Sensors', { x: 5.7, y: 5.0, w: 1.2, h: 0.35, fontSize: 16, bold: true, color: X.S });
  D.line(s, 9.4, 4.87, 11.2, 4.87, { arrow: true, w: 2.5, color: X.INK });
  box(s, 'Wheels', null, 11.25, 4.4, 1.45, 0.95, X.A, { fs: 17 });
  D.line(s, 9.4, 3.42, 10.2, 3.42, { w: 2.5, color: X.T });
  D.line(s, 10.2, 3.42, 10.2, 4.62, { w: 2.5, color: X.T, arrow: true });
  D.dot(s, 10.0, 4.67, 0.4, X.T, 'S', { fs: 15 });
  D.line(s, 9.4, 1.97, 9.8, 1.97, { w: 2.5, color: X.T });
  D.line(s, 9.8, 1.97, 9.8, 3.17, { w: 2.5, color: X.T, arrow: true });
  D.dot(s, 9.6, 3.22, 0.4, X.T, 'S', { fs: 15 });
  D.txt(s, '**S:** the higher layer replaces the message on this wire.', { x: 5.7, y: 5.6, w: 7.03, h: 0.4, fontSize: 16 });
  src(s, `${cites('brooks1986', 'gat1998', 'colledanchise2017')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C6.G1',
    'Title only',
    'Six architectures, and what each one is bad at',
    null,
    `TABLE
Read the last column first.

THE LAST COLUMN is about each design in its simple form. A modern planner goes on looking while it thinks, and a reactive robot may have a memory.

THREE LAYERS: a planner (deliberator), an executive (sequencer) and controllers. Gat describes the split by memory: controllers have none, the sequencer remembers the past, the planner looks into the future. The three clocks of C6.1 divide by speed, Gat divides by memory; in most robots both give the same layers. The executive is the subject of C6.2. Most robots with ROS 2 look like this: planner servers, a behaviour tree, controller servers.

BLACKBOARD: all modules read and write one common memory. Behaviour tree libraries use one for the values that leaves exchange. The danger is hidden coupling: every leaf can change every value.

END-TO-END: one network from pixels to motor commands (D2, D3).

LEARNED LAYERS: learned models as planner or as skill, with written checks below. "Slow and fast" models (D3) are of this kind.

SUBSUMPTION is the reactive idea, in several layers.`,
  );
  D.table(
    s,
    [
      ['Architecture', 'How it works', 'Strong', 'Weak'],
      ['Deliberative', 'Look, build a model, plan, act', 'Finds routes, can explain itself', 'Slow, blind while it thinks'],
      ['Subsumption', 'Layers of simple rules, joined by wires', 'Fast, works without a world model', 'Layers depend on each other’s inside'],
      ['Three layers', 'Planner, executive, controllers', 'Long plans and fast reactions', 'Needs clear contracts between layers'],
      ['Blackboard', 'All modules share one memory', 'Easy to add a module', 'Hidden dependencies'],
      ['End-to-end', 'One network from picture to motor', 'Skills that are hard to write as rules', 'A failure is hard to locate'],
      ['Learned layers', 'Models plan or move, rules check', 'Flexible, and still limited', 'Two worlds to test'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.9, 3.6, 3.43, 3.2], fs: 16, rowH: 0.65 },
  );
  D.txt(s, 'Each design in its simple form. Real robots mix them.', { x: 0.6, y: 6.1, w: 12.13, h: 0.35, fontSize: 16 });
  src(s, `Three layers: ${cites('gat1998')}.`, 0.6, 6.55);

  // ──────────────── G2
  s = D.deep(
    'C6.G2',
    'Text left',
    'Priorities, votes, or the smallest value',
    [
      'This item compares ways to combine several wishes for the same wheels.',
      '**Priority:** the most important source that is alive wins. Each source has a time limit. After that, the next source with a fresh command takes over.',
      '**Votes:** every behaviour gives points to many possible commands, and the best sum wins.',
      '**Smallest value:** good for limits. It says nothing about direction.',
      'Averaging wishes is dangerous: left and right around a tree give straight on.',
    ],
    `ARBITRATION
twist_mux is a small ROS 2 package. Every input topic has a priority (0 to 255) and a timeout. A lock blocks all inputs below its own priority, for example during a pause. A lock in this program is no emergency stop (C1).

WHEN THE JOYSTICK IS RELEASED, its time limit runs out, and the navigation takes the wheels again by itself, without a question. Everybody near the robot must know this. If the robot shall stay where it is, set the lock or end the navigation first. The values are those of the example file in the repository.

VOTES: DAMN, a distributed architecture for mobile navigation (Rosenblatt 1997). Behaviours vote for steering commands, and an arbiter adds the votes with weights. The dynamic window approach (C5) is a relative: it scores many possible speeds.

IF ALL SOURCES ARE SILENT, no new speed arrives. The wheel controller needs its own time limit, and stops.

COMMON PRACTICE combines two of them: a priority switch chooses the source (person, navigation, docking), and behind it a limiter takes the smallest allowed speed.

A TRAP with priorities: a source of high priority that sends "0 m/s" for ever blocks the robot. So a joystick should send only while its dead-man button is pressed.`,
  );
  D.table(
    s,
    [
      ['Source of the speed', 'Priority', 'Time limit'],
      ['Joystick of a person', '100', '0.5 s'],
      ['Keyboard', '90', '0.5 s'],
      ['Navigation', '10', '0.5 s'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.63, 1.7, 1.7], fs: 18, rowH: 0.52, align: ['left', 'right', 'right'] },
  );
  D.txt(s, 'Behind the priority switch, the limits:', { x: 5.7, y: 3.75, w: 7.03, h: 0.4, fontSize: 17 });
  D.card(s, 5.7, 4.2, 7.03, 1.0);
  D.eq(s, 'C6_part1_eq_minv', 5.7, 4.2, { fs: 21, w: 7.03, h: 1.0 });
  D.txt(s, 'The minimum is taken over speeds forward (v ≥ 0). For backwards one needs a second limit from the sensor at the back.', { x: 5.7, y: 5.35, w: 7.03, h: 0.8, fontSize: 16 });
  src(s, `${cites('twist_mux', 'rosenblatt1997')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C6.G2',
    'Text left',
    'Slow down without leaving the path',
    [
      'A mobile robot gets two numbers: forward speed **v** and turning speed **ω**. For ω ≠ 0 the radius of its curve is |v/ω|. For ω = 0 it drives straight.',
      'If a limiter reduces only v, the curve becomes tighter, and the robot leaves the path that the planner has checked.',
      'So multiply **both** with the same factor λ. The robot drives the same curve, only more slowly.',
      'For an arm: scale all joint speeds together. And the **clock of the plan** must run slower by λ, too.',
    ],
    `SCALING
Example: v = 0.8 m/s, ω = 0.8 rad/s, radius 1 m. Limit 0.2 m/s. Only v reduced: radius 0.2 / 0.8 = 0.25 m, the robot turns almost on the spot, into the wall at its side. Both scaled with λ = 0.25: v = 0.2, ω = 0.2, radius 1 m.

THE CLOCK OF THE PLAN. The path stays the same only if the plan waits for the robot. Example: a plan says "one second straight on with 0.8 m/s, then turn". With λ = 0.25 the robot has driven 0.2 m after one second, not 0.8 m. If the plan goes on with its own clock, the turn comes 0.6 m too early. So the time of the plan must run slower by the same factor (time scaling, A2.G14, C5), or the follower must look for its place on the path in every round, as in C5. The same holds for an arm.

STRAIGHT ON: for ω = 0 there is no radius. Then the scaling changes only v, and the robot stays on its line.

LIMITS OF THE IDEA: the real robot cannot change speed at once. During braking it has to follow the curve, too. And λ = 0 is a stop; a robot that has to turn away from an obstacle must be allowed to turn on the spot. For v = 0 the formula gives no limit at all, so turning on the spot needs its own limit for ω.

ONE MORE TRAP: after a stop the controller above may have collected a large error (integral wind-up, A6). Tell it that its command was limited.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'C6_part1_eq_scale', 5.7, 1.35, { fs: 20, w: 7.03, h: 1.35 });
  D.table(
    s,
    [
      ['', 'v', 'ω', 'Radius of the curve'],
      ['Wish', '0.8 m/s', '0.8 rad/s', '1.0 m'],
      ['Only v limited', '0.2 m/s', '0.8 rad/s', '[[a|0.25 m]]'],
      ['Both scaled, λ = 0.25', '0.2 m/s', '0.2 rad/s', '[[k|1.0 m]]'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.5, 1.3, 1.43, 1.8], fs: 17, rowH: 0.55, align: ['left', 'right', 'right', 'right'] },
  );
  D.txt(s, 'Numbers computed for this course.', { x: 5.7, y: 5.4, w: 7.03, h: 0.35, fontSize: 14, color: X.G });

  s = D.deep(
    'C6.G2',
    'Text left',
    'A simple controller stands by for a complex one',
    [
      'The complex controller drives as long as a **monitor** agrees. Before the robot reaches a state from which the simple controller could not save it, the monitor switches over.',
      'This is the **simplex architecture** of Lui Sha: use simplicity to control complexity. In reinforcement learning the same idea is called a shield.',
      'The proof of safety needs monitor, simple controller, switch, brakes and sensors.',
      'The difficult part is the border: when is the last moment to switch?',
    ],
    `SIMPLEX
Sha (2001). The set of states from which the simple controller can still keep the system safe is the recovery region. The monitor checks whether the next state is still inside. The delay of C6.3 belongs into this calculation: the switch must come one reaction time plus one braking way earlier.

FOR A ROBOT ON WHEELS the simple controller is "brake on the present curve", and the recovery region is: distance to the nearest obstacle on the curve larger than v t + v² / (2a). This is the check in front of our wheels, with a reason for its limits. Example: 1 m/s, short road of C6.3, longest delay 0.171 s, rounded up 0.18 s: 0.18 + 0.25 = 0.43 m. The delay already contains the 0.1 s between two looks of the laser.

A BRAKE IS NOT ALWAYS A SAFE CONTROLLER: for a drone or a walking robot the simple controller is hovering, or a step into a stable stance.

ASSURANCE: the complex part may be a learned network. Statements about safety then rest on monitor, simple controller, switch, brakes and sensors, and on the known longest delay. If one of them is wrong, the whole argument falls. And the complex part must not be able to disturb them, for example by using up the processor.

Shielding in reinforcement learning: D2.`,
  );
  box(s, 'Complex controller', 'planner, neural network', 5.75, 1.5, 2.9, 1.05, X.T, { fs: 17, fs2: 14 });
  box(s, 'Simple controller', 'brake on the present curve', 5.75, 3.9, 2.9, 1.05, X.S, { fs: 17, fs2: 14 });
  D.dot(s, 9.65, 2.68, 1.1, X.INK, 'switch', { fs: 16 });
  D.line(s, 8.68, 2.02, 9.75, 2.85, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 8.68, 4.42, 9.75, 3.62, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 10.77, 3.23, 11.25, 3.23, { arrow: true, w: 2.5, color: X.INK });
  box(s, 'Wheels', null, 11.28, 2.75, 1.42, 0.95, X.A, { fs: 17 });
  box(s, 'Monitor', 'can the simple one still save us?', 8.75, 1.35, 2.9, 0.75, 'DCE3E8', { fs: 15, fs2: 14, color: X.INK });
  D.line(s, 10.2, 2.12, 10.2, 2.66, { arrow: true, w: 2.5, color: X.INK });
  D.card(s, 5.7, 5.3, 7.03, 0.95);
  D.txt(s, 'Switch before the free distance is smaller than **v t + v² / (2a)**.', { x: 5.95, y: 5.3, w: 6.55, h: 0.95, fontSize: 17, valign: 'middle' });
  src(s, `${cites('sha2001')}.`, 5.7, 6.45, 7.03);

  // ──────────────── G3
  s = D.deep(
    'C6.G3',
    'Text top',
    'A behaviour tree is a switch between controllers',
    ['This item gives the exact definition, for nodes without memory (reactive nodes). A tree is a triple. The robot is in the state x. The tree contains a rule f that leads to the next state, a function r that gives the answer, and a time step Δt.'],
    `DEFINITION
After Colledanchise and Ögren (2017, and chapter 5 of their book). x is the complete state of robot and world, f the closed loop: the robot with the controller of this leaf. R, S, F: running, success, failure.

The three answers divide the state space into three regions. For every state x exactly one of them holds.

SEQUENCE: where the first child reports success, the second child decides. Everywhere else the first child decides, also about the answer. FALLBACK: the same with failure instead of success. More than two children: apply the rule again and again.

THIS IS THE MEMORYLESS VERSION: which leaf acts depends on the present state x only. It describes ReactiveSequence and ReactiveFallback. A node with memory needs an extra variable in x (C6.G4).

A tick is the evaluation of these functions, once per Δt, by function calls from the top.`,
  );
  D.card(s, 0.6, 2.35, 12.13, 0.95);
  D.eq(s, 'C6_part1_eq_tree', 0.6, 2.35, { fs: 20, w: 12.13, h: 0.95 });
  D.card(s, 0.6, 3.5, 5.95, 1.5);
  D.eq(s, 'C6_part1_eq_seq', 0.6, 3.5, { fs: 17, w: 5.95, h: 1.5 });
  D.card(s, 6.78, 3.5, 5.95, 1.5);
  D.eq(s, 'C6_part1_eq_fal', 6.78, 3.5, { fs: 17, w: 5.95, h: 1.5 });
  D.txt(s, 'Index 0 is the node, 1 and 2 are its children. **The result is again a triple of the same kind,** so trees can be put into trees.', { x: 0.6, y: 5.25, w: 12.13, h: 0.7, fontSize: 17 });
  src(s, `${cites('colledanchise2017', 'colledanchise2018')}.`, 0.6, 6.45);

  s = D.deep(
    'C6.G3',
    'Text left',
    'What follows from the definition',
    [
      'The regions of a node follow from those of its children, like **and** and **or** for sets.',
      '**Safety:** the first child of a reactive Sequence can guard a forbidden region. It must act early enough: one step of the other child, plus delay and braking, before the border.',
      '**Success** is certain if each child reaches its goal in finite time and keeps the goals of the earlier ones.',
    ],
    `SAFETY here is a word of control theory: the state never enters a forbidden region, in a model. It is no safety function for people (C6.1). The proof ends when the sensor is wrong, the program hangs or the brake is weak.

REGIONS
S_i, F_i, R_i are the regions of child i. For a reactive Sequence of two children: success only where both succeed. Failure where the first fails, or where the first succeeds and the second fails.

SAFETY (called safeguarding in the literature) has a condition: the first child must become active early enough. Counterexample: forbidden is everything from 1.0 on, and the guard acts from 1.0 on. In the state 0.9 the work is active and moves 0.2 in one step: 1.1. The guard was never asked in between. With a border at 0.8 it works. A delay and a braking way move the border further out (C6.G2, C6.G7).

SUCCESS in finite time: the condition "does not destroy the earlier results" is the usual reason for a tree that never finishes. Example: "open the door" and "carry the box" use the same hand. Then the robot opens, takes the box, the door closes, and so on.

GENERALISATION: decision trees, subsumption architectures and sequences of controllers can be written as behaviour trees (2017 paper).

BACKWARD CHAINING: replace every question by Fallback(question, action that makes it true), and put the needs of the action in front of it. This produces a tree automatically. Part 2 uses it for planning.`,
  );
  D.table(
    s,
    [
      ['', 'reactive Sequence', 'reactive Fallback'],
      ['Success region', 'S₁ ∩ S₂', 'S₁ ∪ (F₁ ∩ S₂)'],
      ['Failure region', 'F₁ ∪ (S₁ ∩ F₂)', 'F₁ ∩ F₂'],
      ['Child 2 acts in', 'S₁', 'F₁'],
      ['Empty node', 'success', 'failure'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.0, 2.5, 2.53], fs: 18, rowH: 0.6 },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.5);
  D.txt(s, ['**Example:** child 1 is “battery good, else charge”. The work acts only in S₁.', '∩: in both regions. ∪: in at least one of them.'], { x: 5.95, y: 4.85, w: 6.55, h: 1.3, fontSize: 16, valign: 'middle', paraSpaceAfter: 6 });
  src(s, `${cites('colledanchise2017', 'colledanchise2018')}.`, 5.7, 6.45, 7.03);

  // ──────────────── G4
  s = D.deep(
    'C6.G4',
    'Text top',
    'Same name, different meaning: nodes in three libraries',
    ['This item prevents a common mistake: a tree is copied from one library to another and behaves differently, because “Sequence” is not everywhere the same.'],
    `MEMORY
A node WITH memory remembers which child was running and continues there at the next tick. The earlier children are not asked again. A node WITHOUT memory (reactive) begins at the left at every tick.

BehaviorTree.CPP 4.11.2, Nav2 (uses BehaviorTree.CPP) and py_trees 2.6.0, read in December 2026.

THREE DETAILS
1. After a FAILURE: Sequence in BehaviorTree.CPP begins again at the first child. SequenceWithMemory continues at the child that has failed.
2. In py_trees the parameter memory has to be written, there is no default.
3. ReactiveSequence in BehaviorTree.CPP expects that at most one child answers running. In version 4.11.2 the check for this is switched off; after ReactiveSequence::EnableException(true) a second one throws an exception.

Nav2 adds its own nodes: PipelineSequence, RoundRobin, RecoveryNode (C6.G6).

OUR EXERCISE follows the names of BehaviorTree.CPP. It has no ReactiveFallback; the guard "is it fine, else repair it" uses a Fallback with memory on purpose (next slide).`,
  );
  D.table(
    s,
    [
      ['Behaviour', 'BehaviorTree.CPP 4.11', 'py_trees 2.6', 'Our exercise'],
      ['One after the other, goes on where it was', 'Sequence', 'Sequence(memory=True)', 'Sequence'],
      ['The same, also after a failure', 'SequenceWithMemory', '–', '–'],
      ['Starts again on the left at every tick', 'ReactiveSequence', 'Sequence(memory=False)', 'ReactiveSequence'],
      ['Plan A, else B, goes on where it was', 'Fallback', 'Selector(memory=True)', 'Fallback'],
      ['Plan A, else B, starts again on the left', 'ReactiveFallback', 'Selector(memory=False)', '–'],
    ],
    { x: 0.6, y: 2.25, w: 12.13, colW: [4.0, 2.75, 3.08, 2.3], fs: 16, rowH: 0.6 },
  );
  src(s, `Versions of December 2026: ${cites('behaviortreecpp', 'pytrees')}.`, 0.6, 6.3);

  s = D.deep(
    'C6.G4',
    'Text left',
    'Without memory the robot starts charging 99 times',
    [
      'We changed one word in the tree of the exercise: the Fallback of the battery guard became reactive.',
      'With memory, charging runs until the battery is full. The robot is home after 57 s with three deliveries.',
      'Without memory the question “battery good?” wins at 10%. The robot leaves, drives 5 cm, is below the limit, and returns. It charges 99 times for 0.03 s, and delivers one order.',
      'Engineers call this **chattering**. Two limits help, one low and one high: **hysteresis**.',
    ],
    `CHATTERING
Run with the exercise in plain Python (C6_part1_pictures_and_animations.py chatter): fault "battery", the tree with "already done?".

battery_ok asks: more than 3% per metre for the way home, plus 10%. At the reception that is 10%. Charging gives 10% per second in the exercise, driving costs 3% per metre. One time step of the simulation is 0.032 s, so one charge gives 0.3%. So the robot leaves with 10.2% and is below the limit after 5 cm.

HYSTERESIS: go home below 10% + way; leave only above, for example, 90%. A Fallback with memory does this without a second number: charge() is running until 100%, and the question is not asked in between.

WITH MEMORY the robot looks less often: while it charges, this Fallback does not look at its question again. Everything further left in the ReactiveSequence is still asked.

The same effect: a thermostat, a gear box between two gears, a robot between two equally good corridors. Colledanchise and Ögren describe the battery example in their chapter on design.`,
  );
  H.lines(s, CH.memory.t, [['Fallback with memory', CH.memory.b, 's'], ['Reactive Fallback', CH.reactive.b.slice(0, CH.memory.t.length), 'a']], 5.7, 1.25, 7.03, 2.95, { title: 'Battery in % during the first minute', lo: 0, hi: 100, unit: 25, xu: 10, xf: '0', alt: 'Line chart: with memory the battery is charged to 100 percent once. Without memory it stays near 10 percent' });
  H.lines(s, CH.reactive.zt, [['Reactive Fallback', CH.reactive.zb, 'a']], 5.7, 4.2, 7.03, 2.2, { title: 'Reactive Fallback, enlarged: battery in %', lo: 9.8, hi: 10.4, unit: 0.2, fmt: '0.0', xu: 1, x0: 19, x1: 24, xf: '0', alt: 'Line chart: the battery goes up and down between 9.9 and 10.2 percent, three times in five seconds' });
  src(s, `Own run of the exercise. The example in the literature: ${cites('colledanchise2018')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'C6.G4',
    'Title only',
    'Decorators and parallel nodes',
    null,
    `DECORATORS
A decorator has exactly one child. It changes the answer of the child, or the moment at which the child is asked.

Names in BehaviorTree.CPP: Timeout, RetryUntilSuccessful, Repeat, Inverter, ForceSuccess, ForceFailure, KeepRunningUntilFailure, Delay, RunOnce. In py_trees: Timeout, Retry, Repeat, Inverter, FailureIsSuccess, OneShot, EternalGuard. RateController belongs to Nav2.

RETRY COUNTS THE TRIES: in BehaviorTree.CPP num_attempts = 3 means the first try and at most two more. RecoveryNode in Nav2 counts the repairs: number_of_retries = 6 means at most 6 repairs, so at most 7 tries.

RATECONTROLLER: it starts its child at once, asks it in every tick while it is running, and after a success it waits for one period before the next start. The working time of the child comes on top. So "1 Hz" is about once per second, and no clock.

RETRY AND MEMORY: retry a Sequence only if its first steps may be done twice. "Already done?" in front of each step solves this.

HALT: when a Timeout or a ReactiveSequence interrupts an action, the action has to clean up: stop the wheels, cancel the goal in ROS 2. In BehaviorTree.CPP this is onHalted() of a StatefulActionNode. A missing clean-up is a common bug: the tree believes that the robot stands, and the old goal is still active.

PARALLEL: in every tick it asks its children one after the other, in the same thread. In BehaviorTree.CPP a child that is finished is not asked again. The node has two limits: success after so many successes (standard: all), failure after so many failures (standard: one). As soon as its own answer is fixed, it stops the others, and the children further to the right are not asked in this tick. So it is concurrency of behaviour, and no parallel computing. Colledanchise and Natale (2022) treat progress and shared resources.`,
  );
  D.table(
    s,
    [
      ['Node', 'What it does', 'Example', 'Watch out'],
      ['Timeout', 'running becomes failure after a time', 'knock, 10 s at most', 'The action must stop when it is halted'],
      ['Retry', 'failure starts the child again, at most n tries', 'grasp, 3 tries', 'Steps that were done are done twice'],
      ['Inverter', 'exchanges success and failure', 'no new goal?', 'running stays running'],
      ['RateController', 'after a success: waits before a new start', 'new path, about once per second', 'A node of Nav2'],
      ['Parallel', 'asks unfinished children until its own answer is fixed', 'drive, and play a sound', 'Two children must not use the same wheels'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.9, 3.8, 2.83, 3.6], fs: 17, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'The first four are **decorators**: nodes with exactly one child.', { x: 0.6, y: 5.8, w: 12.13, h: 0.4, fontSize: 17 });
  src(s, `${cites('behaviortreecpp', 'pytrees', 'nav2_docs', 'colledanchise2022')}.`, 0.6, 6.45);

  // ──────────────── G5
  s = D.deep(
    'C6.G5',
    'Text left',
    'A state machine in code, and how statecharts tame it',
    [
      'This item compares both forms for readers who have to choose one.',
      'A state machine is a table: (state, event) → next state. An entry that is missing is an ignored event, or an error. Decide which.',
      '**Statecharts** put states into a common box. One arrow from the box counts for all states inside: 1 instead of 6.',
      'A **history** entry leads back to the last state inside the box. This answers “where do we continue after charging?”',
    ],
    `STATECHARTS
David Harel, 1987: state diagrams plus depth (states inside states), orthogonality (parallel parts) and broadcast communication. Today they are part of UML and of many tools (Stateflow, SCXML).

With depth the round with six states needs 6 arrows for the work, and for each fault one arrow out of the box and one back to the history entry: 6 + 2 x 3 = 12 instead of 24, or 30 with ways back.

THE CODE: a dictionary is enough. Log every step with a time stamp. A log of (time, state, event) is the best tool for finding faults in a robot.

ENTRY ACTIONS: what happens on entering a state (start the timer for 10 s) belongs to the state, not to every arrow that leads there.

A BUG THAT TREES DO NOT HAVE, and state machines do: a state without an exit for the event that comes.`,
  );
  D.code(
    s,
    `NEXT = {
  ("drive", "arrived"):   "knock",
  ("knock", "opened"):    "hand over",
  ("knock", "10 s over"): "note",
  ("hand over", "done"):  "room done",
  ("note", "done"):       "room done",
  ("room done", "another"): "drive",
  ("room done", "no more"): "drive home",
}
def on_event(state, event):
    if (state, event) not in NEXT:
        log("ignored", state, event)
        return state
    return NEXT[state, event]`,
    5.7, 1.35, 7.03, 3.75, 14,
  );
  D.table(
    s,
    [
      ['6 states, 3 faults', 'Arrows for the faults'],
      ['Simple state machine', '18, without ways back'],
      ['Statechart with history', '6, with ways back'],
    ],
    { x: 5.7, y: 5.25, w: 7.03, colW: [3.5, 3.53], fs: 16, rowH: 0.38 },
  );
  src(s, `${cites('harel1987')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C6.G5',
    'Text left',
    'What can each of them express?',
    [
      'A tree without memory and variables chooses its action from the present input only. It cannot do “first A, then B” if the input does not show that A is finished.',
      'With variables (a blackboard) that have finitely many values, trees and state machines can express the same.',
      'Such a tree is a state machine in disguise, and harder to read.',
    ],
    `EXPRESSIVENESS
Biggar, Zamani and Shames (2021) order the architectures: pure behaviour trees = decision trees = teleo-reactive programs = reactive behaviour, strictly weaker than finite state machines. Trees with memory nodes lie strictly between. Trees with auxiliary variables are as strong as state machines, if these variables have finitely many values. A counter without a limit is more than a finite state machine has.

This is the reason why "Turing complete" or "more powerful" are weak arguments for a choice. The authors compare it with structured programming: goto can express everything, too.

TRANSLATION
State machine to tree: one variable holds the state; a Fallback of Sequences( state == i?, action i, set the next state). Correct, and unreadable.
Tree to state machine: every combination of memory positions becomes a state. Example: Sequence(drive, knock, hand over) with memory has three positions, so three states and the two ends, success and failure. Two such Sequences in a Parallel already have 3 x 3 = 9 states in which both are running.

PRACTICAL RULE: use questions about the world instead of variables about the program. If the world cannot answer (did I already say hello?), a variable is right.`,
  );
  D.table(
    s,
    [
      ['Form', 'What it can express'],
      ['Pure behaviour tree, decision tree', 'Reactions to the present input'],
      ['Tree with memory nodes', 'More, but not every state machine'],
      ['Finite state machine', 'Every behaviour with finitely many states'],
      ['Tree with variables, finitely many values', 'The same as state machines'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.4, 3.63], fs: 17, rowH: 0.68 },
  );
  D.card(s, 5.7, 5.05, 7.03, 1.1);
  D.txt(s, 'Before you choose, ask who has to read and change it.', { x: 5.95, y: 5.05, w: 6.55, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, `${cites('biggar2021')}.`, 5.7, 6.35, 7.03);

  // ──────────────── G6
  s = D.deep(
    'C6.G6',
    'Title only',
    'The standard tree of Nav2, node by node',
    null,
    `THE FILE
navigate_to_pose_w_replanning_and_recovery.xml, Nav2 1.5.4 for ROS 2 Lyrical, read on 26 December 2026. This item helps you to read it. Left out here: five selector nodes at the beginning (which planner, controller, goal checker and so on).

THE WORK
RateController 1 Hz: the planning part is started at once, asked in every tick until it is finished, and after a success it rests for one second. So about once per second (C6.G4).
CheckIfNewPathNeeded (a ReactiveSequence): goal not changed, goal nearer than 4 m, and the rest of the path still valid? Then no new path is computed. Otherwise ComputePathToPose runs.
FollowPath sends the path to the controller server.
PipelineSequence: while FollowPath is running, the planning part is asked again in every round. An ordinary Sequence would not do this.
Both parts have a small RecoveryNode of their own with one retry: clear only the costmap that belongs to them.

THE REPAIR
First: would a repair help at all? (WouldAControllerRecoveryHelp, WouldAPlannerRecoveryHelp, from the error codes.) Then GoalUpdated? If there is a new goal, no repair. Then RoundRobin.

For several goals (navigate through poses) there is a sister file; it plans every 3 seconds.`,
  );
  box(s, 'RecoveryNode “NavigateRecovery”', '6 retries', 4.4, 1.2, 4.53, 0.72, X.T, { fs: 16, fs2: 14 });
  D.line(s, 6.66, 1.92, 3.4, 2.2, { color: 'AEB9C2', w: 2 });
  D.line(s, 6.66, 1.92, 9.95, 2.2, { color: 'AEB9C2', w: 2 });
  box(s, 'PipelineSequence', '“NavigateWithReplanning”', 1.75, 2.2, 3.3, 0.72, X.T, { fs: 16, fs2: 14 });
  box(s, 'Sequence', null, 8.85, 2.2, 2.2, 0.55, X.T, { fs: 16 });
  [
    [2.0, 'RateController 1 Hz', X.T],
    [4.85, 'RecoveryNode, 1 retry', X.T],
  ].forEach((b) => {
    D.line(s, 3.4, 2.92, b[0], 3.2, { color: 'AEB9C2', w: 2 });
    box(s, b[1], null, b[0] - 1.35, 3.2, 2.7, 0.52, b[2], { fs: 15 });
  });
  D.line(s, 2.0, 3.72, 2.0, 3.95, { color: 'AEB9C2', w: 2 });
  box(s, 'RecoveryNode, 1 retry', null, 0.65, 3.95, 2.7, 0.52, X.T, { fs: 15 });
  D.line(s, 2.0, 4.47, 2.0, 4.7, { color: 'AEB9C2', w: 2 });
  box(s, 'path still good?', 'else ComputePathToPose', 0.65, 4.7, 2.7, 0.8, X.A, { fs: 15, fs2: 14 });
  D.line(s, 4.85, 3.72, 4.85, 4.7, { color: 'AEB9C2', w: 2 });
  box(s, 'FollowPath', null, 3.6, 4.7, 2.5, 0.8, X.A, { fs: 16 });
  [
    [7.85, 'repair useful?', X.S],
    [11.05, 'ReactiveFallback', X.T],
  ].forEach((b) => {
    D.line(s, 9.95, 2.75, b[0], 3.2, { color: 'AEB9C2', w: 2 });
    box(s, b[1], null, b[0] - 1.15, 3.2, 2.3, 0.52, b[2], { fs: 15 });
  });
  [
    [8.6, 'GoalUpdated?', X.S],
    [11.4, 'RoundRobin', X.T],
  ].forEach((b) => {
    D.line(s, 11.05, 3.72, b[0], 3.95, { color: 'AEB9C2', w: 2 });
    box(s, b[1], null, b[0] - 1.05, 3.95, 2.1, 0.52, b[2], { fs: 15 });
  });
  ['clear', 'Spin', 'Wait', 'BackUp'].forEach((t, i) => {
    const x = 6.6 + i * 1.55;
    D.line(s, 11.4, 4.47, x + 0.7, 4.95, { color: 'AEB9C2', w: 2 });
    box(s, t, ['costmaps', '1.57 rad', '5.0 s', '0.30 m'][i], x, 4.95, 1.42, 0.78, X.A, { fs: 15, fs2: 14 });
  });
  D.txt(s, '**PipelineSequence:** while FollowPath is running, the planning on its left is asked again in every round.', { x: 0.6, y: 5.9, w: 12.13, h: 0.4, fontSize: 16 });
  src(s, `Simplified from the file for ROS 2 Lyrical, December 2026: ${cites('nav2_tree')}.`, 0.6, 6.45);

  s = D.deep(
    'C6.G6',
    'Text left',
    'What happens when the way stays blocked?',
    [
      'RecoveryNode asks the work. After a failure it asks the repair. If the repair works, it counts one retry and asks the work again.',
      'RoundRobin remembers its place: each failure gets the next remedy.',
      'After the sixth repair the work gets a last try.',
      'A repair that fails passes the turn to the next one. If BackUp fails, the navigation ends at once.',
      'The counter belongs to one trip. Add up all trips yourself.',
    ],
    `RETRIES
Read from recovery_node.cpp and round_robin_node.cpp (branch lyrical).

RecoveryNode: number_of_retries = 6. Failure of the work: if fewer than 6 repairs were done, ask the repair branch. Success of the repair: retry_count + 1, work again. Failure of the repair branch, or 6 repairs used up: failure. The repair branch also fails if the error codes say that a repair would not help.

THE COUNTER goes back to zero only when the work succeeds, and that means: when the goal is reached. A few metres of progress between two failures do not count. So a long trip with seven problems fails, even if six of them were repaired. For the operator: the feedback of the action NavigateToPose contains number_of_recoveries, the repairs of the present trip (also the small ones inside the work). Nobody adds them up over the day.

RoundRobin: a child that answers success or failure moves the index on. Success ends the round with success. After a success of the last child it starts again with the first one. After a failure of the last child the whole RoundRobin fails (wrap_around is false in this tree).

TIME: 5 s for waiting, 0.30 / 0.15 = 2 s for backing up, some seconds for the spin; and before each failure the controller has tried for a while (progress checker). A blocked robot can stand in the corridor for a minute or more before Nav2 reports.

STANDARD VALUES of the nodes around it: the tree is ticked every 10 ms (bt_loop_duration), the behaviour server that spins and backs up works at 10 Hz and looks 2 s ahead for collisions.

CHANGE IT: copy the XML file, edit it (Groot2 can draw it), and give its name in the parameters of bt_navigator.`,
  );
  D.table(
    s,
    [
      ['Failure of the work', 'Repair'],
      ['1st and 5th', 'clear both costmaps'],
      ['2nd and 6th', 'Spin by 90°'],
      ['3rd', 'Wait for 5 s'],
      ['4th', 'BackUp: 0.30 m at 0.15 m/s'],
      ['7th, after the sixth repair', '**none: navigation reports failure**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.9, 4.13], fs: 17, rowH: 0.65 },
  );
  D.txt(s, 'If every repair itself works, and the way stays blocked.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `${cites('nav2_tree')}, December 2026.`, 5.7, 6.35, 7.03);

  // ──────────────── G7
  s = D.deep(
    'C6.G7',
    'Text left',
    'A bound for the longest delay of a chain',
    [
      'This item gives the formulas behind 81, 261 and 441 milliseconds, and their limits.',
      '**T** is the period of a program, **C** its longest response time: from its start to its result, with all interruptions.',
      'The longest delay is at most the sum of all periods and response times. It holds for programs with independent clocks that read the newest message at their start.',
      'The mean uses the mean response times, and needs random phases.',
      'The motor adds its 50 ms.',
    ],
    `THE BOUND
Davare and others (2007) use this sum for cars: every stage can miss its message by one period. Laser 105, map 215, follower 60, wheels 11: sum 391 ms, plus 50 ms for the motor: 441 ms.

TIGHTER BOUNDS exist if the programs share a processor and a schedule is known (Dürr et al. 2019), and for chains across several computers with different clocks (Günzel et al. 2021). For ROS 2 the executor adds its own waiting times (Casini et al. 2019, C1.G items).

C IS NOT THE COMPUTING TIME: on a busy computer a program is interrupted. Its response time can be many times its computing time. So measure it on the full robot.

COMMUNICATION is a stage, too: a radio link with 5 ms on average and 200 ms sometimes belongs into the sum with its longest value.

REGISTER OR QUEUE: the formula assumes that only the newest message counts. Queues are three slides further.

WHERE THE MEAN COMES FROM: the mean waiting time at random phase is T/2, and means may be added even if the phases depend on each other.`,
  );
  D.card(s, 5.7, 1.35, 3.42, 1.45);
  D.eq(s, 'C6_part1_eq_bound', 5.7, 1.35, { fs: 18, w: 3.42, h: 1.45 });
  D.card(s, 9.31, 1.35, 3.42, 1.45);
  D.eq(s, 'C6_part1_eq_meanL', 9.31, 1.35, { fs: 18, w: 3.42, h: 1.45 });
  D.table(
    s,
    [
      ['ms', 'T', 'C', 'T + C'],
      ['Laser', '100', '5', '105'],
      ['Map', '200', '15', '215'],
      ['Path follower', '50', '10', '60'],
      ['Wheels', '10', '1', '11'],
      ['Motor', '', '50', '50'],
      ['**Sum**', '', '', '**441**'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.8, 1.4, 1.4, 1.43], fs: 17, rowH: 0.44, align: ['left', 'right', 'right', 'right'] },
  );
  src(s, `${cites('davare2007', 'durr2019', 'gunzel2021', 'casini2019')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C6.G7',
    'Text left',
    'Reaction time and age of the data are two questions',
    [
      '**Reaction time:** something happens. How long until the first movement that takes it into account? This matters for a guest who steps out.',
      '**Age:** the wheels turn now. How old is the reading behind this movement? This matters for steering.',
      'With the motor both have the same average here (261 ms) and the same limit (441 ms). There is a proof that the two longest values are equal.',
      'A single case differs: the guest of C6.3 waited 330 ms, and the reading that made the robot brake was 134 ms old.',
      'Time stamps measure the age. The reaction time needs an event with a known moment.',
    ],
    `THE PICTURE
One event at a random moment. Amber: waiting. Dark teal: the round in which the news is worked on. Light teal: the other rounds. In this example 323 ms until the wheel command, and 50 ms more for the motor.

WHY THEY DIFFER IN ONE CASE: the news "a guest!" was in two readings, taken at 96 and at 196 ms. The map program used the second one. 330 - 196 = 134 ms.

WHERE THE AGE IS READ: at the wheel program, before the motor, it lies between 30 and 380 ms, 205 ms on average (C6.3). The values here contain the wheels' round and the 50 ms of the motor.

SIMULATION OF THE AGE: 400 seconds with clocks that drift slowly against each other. Age of the reading behind the present movement: shortest 89, average 262, longest 436 ms.

THE PROOF: Günzel and others (2023), "On the equivalence of maximum reaction time and maximum data age for cause-effect chains".

WHY THE AGE MATTERS FOR STEERING: a control loop with old data swings (A6). A rule of thumb: the total delay should be clearly shorter than the time in which the robot has to correct an error. At 1 m/s and 0.26 s the robot corrects where it was 26 cm ago. Remedy: predict the present pose from the old one with the wheel odometry (C3).

HOW TO MEASURE THE REACTION TIME: a light that is switched on by a computer, and a camera that sees light and wheel.`,
  );
  await fig(s, A + 'C6_part1_G7_four_clocks.png', 'Time lines of laser, map, path follower and wheels. An event waits for the next round of each program. The first wheel command comes after 323 milliseconds', { cap: 'One event and four clocks. Time runs to the right.', key: 'Longest reaction time = largest age' });
  src(s, `${cites('gunzel2023')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'C6.G7',
    'Text left',
    'One start, one delay: why tests can look too good',
    [
      'If all programs run on one computer with one clock, their phases are fixed at the moment of the start. The robot is then lucky, or unlucky, until it is switched off.',
      'We simulated 400 starts. The mean delay of one start lies between 186 and 333 ms.',
      'So a test after a single start says little. Start the robot many times.',
      'Better: choose the phases. Start the map shortly after the laser, and the follower shortly after the map.',
    ],
    `HARMONIC PERIODS
100, 200, 50 and 10 ms divide each other. With one common clock the pattern repeats every 200 ms, and the waiting times between the programs are the same in every such cycle of 200 ms. Only the moment of the event is random: it still spreads the delay over 200 ms.

SIMULATION: 400 random starts, 1,500 events each. Mean delay of the best start 186 ms (85 to 285), of the median start 265 ms, of the worst start 333 ms (231 to 431).

If the clocks are on different computers, they drift. Then the robot wanders slowly through all phases: good minutes and bad minutes. This looks like a mysterious fault.

THE WAITING TIMES ALTERNATE. The laser looks twice in each round of the map. In the example of C6.3 a laser result is ready at 101, 201, 301 ms, and the map starts at 242 and 442 ms: the results wait 141, 41, 141, 41 ms.

CHOSEN PHASES (offset scheduling): the map starts when a laser result is ready, the follower when the map result is ready, and so on. In the ideal case the mean delay is 81 + 50 + 50 = 181 ms: work, waiting for the laser, and half of the guests are seen by the laser round that the map does not use, which costs 100 ms more. Our best random start, 186 ms, comes close to this.

WAKING BY MESSAGES IS STILL BETTER: 81 + 50 + 5 = 136 ms, because the map then works on every scan, 10 instead of 5 times per second. With offsets one gets the same only if the map also runs 10 times per second.

THE SAME EFFECT EXISTS FOR TESTS OF LEARNED POLICIES: measure delays over many starts, and report the worst one.`,
  );
  bars(s, ['Best start', 'Median start', 'Worst start'], [['Mean delay (ms)', [186, 265, 333], '0B8A8F']], 5.7, 1.3, 7.03, 4.0, { gap: 70, title: 'Mean delay of the same robot after different starts, in ms', max: 400, unit: 100, alt: 'Bar chart: mean delay 186 milliseconds for the best start, 265 for the median start and 333 for the worst start' });
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Same programs, same computer. Own simulation of 400 starts.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });

  s = D.deep(
    'C6.G7',
    'Text left',
    'Queues turn a slow program into old news',
    [
      'A program needs 120 ms for each message, but 10 messages arrive per second. It is too slow by 20%.',
      'If all messages are kept, the backlog grows. After one minute 100 messages wait, and the result is 10 seconds old.',
      'With a queue for 10 messages the age stays near 1.1 seconds.',
      'With a queue for one message the program drops some readings and works on fresh ones: 0.2 seconds.',
    ],
    `OVERLOAD
600 messages arrive in one minute, 500 can be worked on. 100 wait. Computed in C6_part1_numbers.py.

FOR SENSOR DATA only the newest message matters: queue of length one ("keep last 1" in the quality of service of ROS 2, C1). FOR ORDERS every message matters: keep all, and make sure that the program is fast enough on average.

THE HIDDEN QUEUES: the buffer of the camera driver, the socket of the network, the queue of the executor. "Our picture is always 0.3 seconds old, although every program is fast" often has its reason there.

DROP AT THE BEGINNING of the chain, not at the end: work that will be thrown away should not be started.

A NEARLY FULL COMPUTER can be almost as bad, below 100% of load: if messages come at irregular moments, the mean waiting time grows without limit when the load comes near 100%. With a perfectly regular rhythm this does not happen: one message every 100 ms and 99 ms of work, and nobody waits. Real programs lie between the two. The operator in C6.G10 is a third case: the calls are irregular, but a fleet of N robots can never have more than N - 1 robots in front of one that waits.`,
  );
  D.table(
    s,
    [
      ['Queue for', 'Waiting after 1 minute', 'Age of the result'],
      ['1 message', '1', '[[k|0.2 s]]'],
      ['10 messages', '10', '1.1 s'],
      ['all messages', '100', '[[a|10.1 s, and growing]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.1, 2.4, 2.53], fs: 18, rowH: 0.62 },
  );
  D.card(s, 5.7, 4.2, 7.03, 1.9);
  D.txt(s, ['**Sensor data:** keep only the newest message.', '**Orders of guests:** keep them all, and make the program fast enough.'], { x: 5.95, y: 4.2, w: 6.55, h: 1.9, fontSize: 18, valign: 'middle', paraSpaceAfter: 8 });
  D.txt(s, 'Own calculation: 10 messages per second, 120 ms of work for each.', { x: 5.7, y: 6.25, w: 7.03, h: 0.35, fontSize: 14, color: X.G });

  // ──────────────── G8
  s = D.deep(
    'C6.G8',
    'Text top',
    'What the standards ask, and what a program may claim',
    ['This item gives the words that you need for lecture E3. A software reflex can be good engineering. The word **safety function** has a precise meaning in the standards.'],
    `STANDARDS
The table is a first orientation. The texts of the standards count, and a risk assessment for the real machine decides what is needed.

STOP CATEGORIES (IEC 60204-1). 0: the power of the drives is switched off at once; the machine rolls out or a brake falls in. 1: the machine brakes under control, then the power is switched off. 2: it brakes under control, and the power stays on. For an emergency stop only 0 and 1 are allowed (ISO 13850).

EMERGENCY STOP: it has priority over all functions of the normal work. But other protections must go on working, for example the release of a trapped person or a fire extinguisher. The regulation of the EU for machines says that it is a backup to other safeguarding measures and not a substitute for them, and that releasing the device must not restart the machine.

PERFORMANCE LEVEL (ISO 13849-1), from a to e: how probable is a dangerous failure of the safety function per hour? Level d means between one in a million and one in ten million hours. It asks also for structure (often two channels), diagnosis, and a controlled way of development.

SOFTWARE IS ALLOWED in a safety function, for example in a certified safety controller. It is developed, tested and proved for this job, on hardware that watches itself.

WHY AN ORDINARY PROGRAM DOES NOT REACH THIS: one computer, one operating system, no proof about its failures, updates every week.

PRODUCT STANDARDS: ISO 3691-4 for driverless trucks, ISO 13482 for care and service robots; E3 says which one applies.

A program may do more than the safety function, earlier and more politely. It must not be able to switch it off.`,
  );
  D.table(
    s,
    [
      ['Word', 'Meaning', 'Standard'],
      ['Stop category 0', 'Power off at once', 'IEC 60204-1'],
      ['Stop category 1', 'Brake under control, then power off', 'IEC 60204-1'],
      ['Stop category 2', 'Brake under control, power stays on', 'IEC 60204-1'],
      ['Emergency stop', 'An additional measure, pressed by a person, category 0 or 1. It weakens no other protection, and its reset starts nothing', 'ISO 13850'],
      ['Performance level a to e', 'How rarely the safety function fails dangerously. Level d: between 10⁻⁷ and 10⁻⁶ times per hour', 'ISO 13849-1'],
    ],
    { x: 0.6, y: 2.3, w: 12.13, colW: [2.9, 6.83, 2.4], fs: 17, rowH: [0.46, 0.52, 0.52, 0.52, 0.8, 0.8] },
  );
  src(s, `${cites('iec60204-1-2021', 'iso13850-2015', 'iso13849-1-2023', 'iso3691-4-2023')}. More in lecture E3.`, 0.6, 6.4);

  s = D.deep(
    'C6.G8',
    'Text left',
    'A person who walks needs more room than a suitcase',
    [
      'Until the robot stands, **t + v / a** seconds go by. In this time a person with the speed **w** comes closer.',
      'With w = 1.4 m/s, v = 1 m/s and our long delay both together need 2.03 metres.',
      'Driving half as fast saves 0.76 metres. The short road saves 0.64.',
      'A real protective field needs more: the resolution and the errors of the sensor, reaching arms, worn brakes.',
    ],
    `THE CALCULATION
t = 0.45 s (long road, 441 ms) or 0.18 s (short road, 171 ms), a = 2 m/s². The person walks straight towards the robot and does not stop. Every needed value is rounded up.

1.0 m/s, long: robot 0.45 + 0.25 = 0.70 m, person 1.4 x (0.45 + 0.5) = 1.33 m, together 2.03 m.
1.0 m/s, short: 0.43 + 0.96 = 1.39 m.
0.5 m/s, long: 0.29 + 0.98 = 1.27 m. Short: 0.16 + 0.61 = 0.77 m.
0.3 m/s, long: 0.16 + 0.84 = 1.00 m. Short: 0.08 + 0.47 = 0.55 m.

THE PERSON IS THE LARGER PART in all lines. Even a robot that crawls needs about half a metre. So a low speed alone protects nobody.

THESE DELAYS come from ordinary programs with constant working times. For a protective field one uses the times of the certified devices, from their manuals and from a measurement at the machine.

ISO 13855 uses the same kind of sum for the distance of a safeguard: approach speed times stopping time, plus additions for the kind of sensor. Take the approach speed and the additions from the standard, never from this slide.

A FAIR QUESTION: must the robot stand before the person touches it? For a light, slow, soft robot a touch may be acceptable: limits for force and pressure, E3.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'C6_part1_eq_person', 5.7, 1.35, { fs: 18, w: 7.03, h: 1.45 });
  D.table(
    s,
    [
      ['Speed of the robot', 'Long road, 0.45 s', 'Short road, 0.18 s'],
      ['1.0 m/s', '0.70 + 1.33 = **2.03 m**', '0.43 + 0.96 = **1.39 m**'],
      ['0.5 m/s', '0.29 + 0.98 = **1.27 m**', '0.16 + 0.61 = **0.77 m**'],
      ['0.3 m/s', '0.16 + 0.84 = **1.00 m**', '0.08 + 0.47 = **0.55 m**'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [1.83, 2.6, 2.6], fs: 17, rowH: 0.58 },
  );
  D.txt(s, 'Robot + person, in metres. A calculation for our example robot, no design rule for a product.', { x: 5.7, y: 5.55, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  src(s, `Walking speed: ${cites('bohannon2011')}. Standard for the distance: ${cites('iso13855-2024')}.`, 5.7, 6.35, 7.03);

  // ──────────────── G9
  s = D.deep(
    'C6.G9',
    'Text left',
    'How long should one wait before a sensor counts as dead?',
    [
      'This item shows how to choose limits by calculation.',
      'Messages get lost, even when the sensor is healthy. If **k** are lost in a row, there is a false alarm.',
      'One more period of patience makes false alarms 1/p times rarer. It costs one more period of driving blind.',
      'Losses often come in groups, for example by radio. Then the table is too optimistic.',
    ],
    `TIMEOUTS
f is the number of messages per second. A gap of at least k messages begins after a message that arrived, and then k are lost: rate f (1 - p) p^k. For small p the factor (1 - p) can be left out.

10 messages per second, 1% lost: k = 1: every 10 seconds. k = 2: every 17 minutes. k = 3: every 28 hours. k = 5: every 32 years.
With 5% lost: k = 3: every 14 minutes; k = 5: every 94 hours.

THE LITERATURE treats this as quality of service of failure detectors: detection time, rate of mistakes, and how long a mistake lasts (Chen, Toueg, Aguilera 2002).

ADD THE JITTER: a message can be late without being lost. The limit is therefore k periods plus a margin.

WORDS (Avizienis and others 2004): a FAULT is the cause (loose cable), an ERROR a wrong state in the system (the map is old), a FAILURE the wrong service that others see (the robot hits the cart). Detection should happen at the error, before the failure.`,
  );
  formula(s, 'C6_part1_eq_lost', '**f** messages per second, **p** share of lost messages, **k** missing messages in a row', 5.7, 1.35, 7.03, 1.35, { fs: 22, split: 2.9, size: 16 });
  D.table(
    s,
    [
      ['Limit', 'Reaction', 'False alarm, p = 1%', 'p = 5%'],
      ['2 missing', '0.2 s', 'every 17 minutes', 'every 42 s'],
      ['3 missing', '0.3 s', 'every 28 hours', 'every 14 minutes'],
      ['5 missing', '0.5 s', 'every 32 years', 'every 94 hours'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.4, 1.2, 2.43, 2.0], fs: 17, rowH: 0.62 },
  );
  D.txt(s, '10 messages per second. Losses independent of each other.', { x: 5.7, y: 5.6, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, `${cites('chen2002', 'avizienis2004')}.`, 5.7, 6.35, 7.03);

  s = D.deep(
    'C6.G9',
    'Text left',
    'Every limit is a bet against the noise',
    [
      'The noise of our residual has a standard deviation **σ** of 0.039 rad/s. How often does it cross the limit **h** without a fault?',
      'With h = 0.10 every 5 seconds, with 0.15 every 7 minutes, with 0.20 about every 2 days.',
      'With six in a row there was no alarm in 300 simulated hours. This patience costs at least 0.25 seconds.',
      'Residuals of real robots have heavier tails than the bell curve. Take the limits from recorded good days.',
    ],
    `FALSE ALARMS
σ = sqrt(0.025² + 0.03²) = 0.039 rad/s: the noise of wheels and gyroscope in the simulation. Φ is the distribution function of the normal distribution. 20 measurements per second.

h = 0.10: 2.6 σ, one crossing per 4.8 s.
h = 0.12: 3.1 σ, one per 24 s.
h = 0.15: 3.8 σ, one per 6.8 minutes.
h = 0.20: 5.1 σ, one per 46 hours.

SIX IN A ROW: for independent noise p⁶ is about 3 x 10⁻²⁴. Real noise is correlated: a bump in the floor lasts longer than one measurement. So the true number is larger, and has to be measured. No alarm in 300 hours shows only that there is at most about one in 100 hours (rule of three, C6.G10).

MISSED FAULTS: a slip of 0.08 rad/s was above 0.15 six times in a row in 0 of 1,000 simulated runs of one minute. The next slide has a better test for it.

THE BASE RATE: if faults are rare, most alarms are false even with a good test. 1 real slip per day and 1 false alarm per hour: 24 of 25 alarms are wrong, and people switch the alarm off.`,
  );
  formula(s, 'C6_part1_eq_false', 'n: the noise in one measurement. Φ: the bell curve, summed up', 5.7, 1.35, 7.03, 1.2, { fs: 19, split: 4.0, size: 15 });
  D.table(
    s,
    [
      ['Limit h', 'h / σ', 'One false alarm in, single measurement'],
      ['0.10 rad/s', '2.6', '5 seconds'],
      ['0.12 rad/s', '3.1', '24 seconds'],
      ['0.15 rad/s', '3.8', '7 minutes'],
      ['0.20 rad/s', '5.1', '46 hours'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [1.9, 1.2, 3.93], fs: 17, rowH: [0.55, 0.55, 0.55, 0.55, 0.55], align: ['left', 'right', 'right'] },
  );
  src(s, `Method: ${cites('isermann2006')}. Numbers computed for this course.`, 5.7, 6.0, 7.03);

  s = D.deep(
    'C6.G9',
    'Text left',
    'Small faults: add up the evidence',
    [
      'A wheel that slips slightly gives a residual of 0.08, half of our limit. Six in a row found it in 0 of 1,000 simulated minutes.',
      '**CUSUM** (cumulative sum) adds the residuals, minus a small allowance **κ** in each step. Noise cancels out, a constant error grows.',
      'In our simulation the alarm comes 0.4 seconds after the start.',
      'Large slips are found at once. But a slow drift of a healthy sensor also adds up.',
    ],
    `CUSUM
Page 1954. g grows if the residual is larger than κ on average. For a fault of known size δ one chooses κ = δ / 2, here 0.04. The limit H sets the false alarms, here 0.35. One sum for each sign: the second one adds -r.

SIMULATION, 1,000 runs of 60 s each:
slip 0.08 rad/s: six in a row found it in 0 of 1,000 runs, CUSUM in all, on average after 0.43 s.
slip 0.15: six in a row after 6.1 s, CUSUM after 0.14 s.
slip 0.55: 0.25 s and at the first measurement.
300 hours without a fault: no alarm in both tests (with independent, normal noise).

THE CHART shows one run. The slip starts at 5.0 s. The grey points of the residual hardly show it. The sum passes the limit at 5.4 s.

DRIFT: a gyroscope has a slowly changing offset (A3). CUSUM would call it a fault. So estimate the offset while the robot stands, or set κ above the largest allowed offset.

RELATIVES: the innovation test of a Kalman filter (C3) and the sequential probability ratio test of Wald.`,
  );
  H.lines(s, CU.t, [['Residual', CU.r, 'g'], ['Sum g', CU.g, 'a'], ['Limit H', CU.t.map(() => 0.35), 't']], 5.7, 1.3, 7.03, 3.85, { title: 'A slip of 0.08 rad/s starts at 5 seconds', lo: -0.2, hi: 1, unit: 0.2, fmt: '0.0', xu: 1, x0: 2, x1: 7, xf: '0', ls: 2.5, alt: 'Line chart: the residual shows only noise, but the cumulative sum rises from 5 seconds on and passes the limit at 5.4 seconds' });
  D.card(s, 5.7, 5.3, 7.03, 0.9);
  D.eq(s, 'C6_part1_eq_cusum', 5.7, 5.3, { fs: 17, w: 7.03, h: 0.9 });
  src(s, `${cites('page1954', 'isermann2006')}. Own simulation.`, 5.7, 6.35, 7.03);

  s = D.deep(
    'C6.G9',
    'Text left',
    'Who is wrong? With three sources one can often tell',
    [
      'Two sources show that something is wrong. With three sources, a large fault leaves its own pattern in the three differences.',
      'For the turning speed the third source can be the laser: how far did the walls turn between two scans?',
      'After the diagnosis the robot goes on with the two healthy sources.',
      'The table assumes one large fault at a time, and no common cause. A power cut takes all three.',
      'Any other pattern means: not sure.',
    ],
    `ISOLATION
r1 = wheels - gyroscope, r2 = gyroscope - laser, r3 = wheels - laser. A fault in one source changes the two residuals in which it appears. This table is called a signature matrix.

SMALL FAULTS: a fault near the limit may cross it in only one of the two differences. Then no line of the table fits. Do not exclude a sensor on such evidence; drive more slowly and look again. The three differences are also not independent: r3 = r1 + r2.

WHY NOT ALWAYS A MAJORITY? Two bad sources with the same weakness outvote the good one. Two encoders on the same slipping wheel agree with each other, and are wrong. Different principles are worth more than more pieces.

KNOWLEDGE CAN REPLACE THE THIRD SOURCE: a slipping wheel draws less motor current; a gyroscope does not jump by 0.5 rad/s while the robot stands.

LARGER SYSTEMS: observers for each kind of fault, or a filter for each hypothesis (C3, C8). Isermann's book is the standard text.

REPAIR AFTER DIAGNOSIS: raise the uncertainty of the bad sensor in the filter instead of removing it at once. If it is good again, the filter uses it again.`,
  );
  D.table(
    s,
    [
      ['Fault in', 'wheels − gyro', 'gyro − laser', 'wheels − laser'],
      ['none', 'small', 'small', 'small'],
      ['wheels (slip)', '[[a|large]]', 'small', '[[a|large]]'],
      ['gyroscope', '[[a|large]]', '[[a|large]]', 'small'],
      ['laser', 'small', '[[a|large]]', '[[a|large]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.9, 1.71, 1.71, 1.71], fs: 17, rowH: 0.65 },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.1);
  D.txt(s, 'Read a line: first and last difference large, the wheels are wrong.', { x: 5.95, y: 5.0, w: 6.55, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, `Method: ${cites('isermann2006')}.`, 5.7, 6.35, 7.03);

  // ──────────────── G10
  s = D.deep(
    'C6.G10',
    'Text left',
    'Measure how often the second try works',
    [
      'This item tells how far one may trust the multiplication of success rates.',
      '**p** is the success of a step, **q** the success of the second try after a failure, **n** the number of steps.',
      'If the failure is bad luck, q is as good as p. If the reason is still there (a locked door, a wrong map), q is near zero.',
      'So measure q separately. And change something before the second try.',
    ],
    `DEPENDENT FAILURES
p = 0.99, n = 20:
q = 0.99: step 0.9999, job 0.998.
q = 0.8: 0.998, job 0.961.
q = 0.5: 0.995, job 0.905.
q = 0: 0.99, job 0.818. The second try only costs time.

TWO KINDS OF FAILURES: transient (a bump, a reflection) and persistent (a cart, a broken sensor). Retries help against the first kind. Against the second kind one needs another way (Fallback) or a person.

NOTICING: with a share c of noticed failures the step becomes 1 - (1 - p)(1 - c q). For c = 0.95 and q = 0.8 a step of 0.99 reaches 0.9976. The part (1 - c)(1 - p) stays, however often one tries.

ROBOT B OF C6.7, one step: 0.97 + 0.03 x 0.95 x (0.8 + 0.2 x 0.95 x 0.8) = 0.9971. First try, or a noticed failure and a good second try, or a second noticed failure and a good third try. Five steps: 0.9971 to the power of 5 = 0.986, the 986 orders of the table.

STEPS ALSO DEPEND ON EACH OTHER: an order that begins with a poor localisation has trouble in all five steps. Then the number of perfect orders is higher than the product says, and the bad ones are worse.

E4 continues with series and parallel systems.`,
  );
  formula(s, 'C6_part1_eq_retry', null, 5.7, 1.35, 7.03, 1.0, { fs: 20 });
  D.table(
    s,
    [
      ['Second try works in', 'One step', '20 steps'],
      ['99% (bad luck)', '99.99%', '[[k|99.8%]]'],
      ['80%', '99.8%', '96.1%'],
      ['50%', '99.5%', '90.5%'],
      ['0% (the reason is still there)', '99%', '[[a|81.8%]]'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 18, rowH: 0.6, align: ['left', 'right', 'right'] },
  );
  D.txt(s, 'First try 99%. All failures are noticed.', { x: 5.7, y: 5.8, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  s = D.deep(
    'C6.G10',
    'Text left',
    'How many tests stand behind a success rate?',
    [
      'A step worked in 100 of 100 tests. With 95% confidence its success rate is at least 97.0%.',
      'Rule of three: no failure in n tests allows a failure rate of up to about **3 / n**.',
      'For 95% of the jobs with 20 steps, a step needs 99.74%.',
      'So test the whole job too, and write down all five numbers.',
    ],
    `TESTS
0.05 to the power of 1/100 = 0.970: the exact lower limit for 100 successes of 100. Rule of three: 3/100 = 3%, so at least 97%.

0.95 to the power of 1/20 = 0.99744. ln(0.05) / ln(0.99744) is about 1,170 tests without a single failure; the rule of three gives 3 / 0.00256 = 1,172.

A1.G9 has the same rule with more background, B2.G25 has intervals for success rates between 0 and 1.

THE FIVE NUMBERS of C6.7 for a test report: right at the first try, right in the end without help, cost of the recovery (time, extra tries), help from a person, wrong and not noticed. The last one needs an independent check: somebody has to look at every result, because the robot does not know about these failures.

COMPARE TWO ROBOTS in real tests: do not look whether their two ranges overlap. Use a test of the difference (C2.G19, D2.G23). Our table comes from a calculation, so it needs no such test.

CHANGE OF THE SOFTWARE: strictly speaking the counter starts again at zero after every change of the tested step.`,
  );
  big(s, 5.7, 1.4, 3.42, '97.0%', 'is the lower limit after 100 of 100 successes', X.S, 1.5);
  big(s, 9.31, 1.4, 3.42, '1,200', 'tests without a failure to show 99.74% for one step', X.A, 1.5);
  D.table(
    s,
    [
      ['What a good test report says', 'Robot A', 'Robot B'],
      ['Right at the first try', '95.1%', '85.9%'],
      ['Right without help', '95.1%', '98.6%'],
      ['Robot time for recovery, per order', '0 s', '6.7 s'],
      ['Help from a person', '4.7%', '0.5%'],
      ['Wrong and not noticed', '0.2%', '0.9%'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [3.93, 1.55, 1.55], fs: 16, rowH: 0.5, align: ['left', 'right', 'right'] },
  );
  src(s, `Rule of three: ${cites('hanley1983')}. Robots A and B: own calculation.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C6.G10',
    'Text left',
    'The queue in front of the operator',
    [
      '**N** robots work for the time **Z** on average, then each one calls. A call takes the time **S**. Together they get **X** answers per minute.',
      'One person gives at most 1/S answers. Then the mean waiting time **W** has a lower limit, the straight line in the chart.',
      'Near the ratio Z/S = 120/3 = 40 robots the person has almost no free time left.',
      'How many robots one person can serve (**fan-out**) depends on the waiting time that you accept: 29 for 3 minutes on average.',
    ],
    `THE LAW
Little's law for the whole cycle: N = X (Z + W + S). So W = N/X - Z - S. It holds for every distribution of the times. With X at most 1/S we get W at least N S - Z - S, and never less than 0. All times in minutes, X in answers per minute.

EXAMPLE: N = 60, Z = 120 min, S = 3 min: 180 - 120 - 3 = 57 minutes. The simulation gives 56.8, the difference is chance in a finite sample. N = 40: the limit is 0, the simulation gives 8.8 minutes, because calls come at random moments.

THE MODEL of the simulation: random working times (exponential, mean 2 hours), 3 minutes for every call, one person, first come first served, 400,000 calls after a warm-up of 20,000. In queueing theory: a machine repair model.

A COMMON SHORTCUT is the open queue M/D/1: calls from outside at a fixed rate, W = S rho / (2 (1 - rho)). At rho = 0.95 it gives 28.5 minutes. For a fleet this is too pessimistic: a robot that waits does not call again.

FEEDBACK MAKES IT WORSE: a waiting robot blocks a corridor, other robots get stuck and call, too. This is not in the model.

A person also needs time to understand a new situation before she can help. Olsen and Wood (2004) studied fan-out, the number of robots that one person can control.

WAYS OUT: fewer calls per robot, shorter calls (good messages), two people for one common queue instead of two separate ones.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.2);
  D.eq(s, 'C6_part1_eq_fleet', 5.7, 1.35, { fs: 19, w: 7.03, h: 1.2 });
  H.lines(s, N.fleet.n, [['Simulation', N.fleet.w.map((v) => +v.toFixed(2)), 'a'], ['Limit N S − Z − S', N.fleet.n.map((k) => Math.max(0, 3 * k - 123)), 't']], 5.7, 2.7, 7.03, 3.7, { title: 'Mean time until the person helps, in minutes', lo: 0, hi: 60, unit: 10, xu: 10, x1: 60, xf: '0', xt: 'Number of robots', alt: 'Curve: waiting time 1 minute with 20 robots, 9 with 40, 27 with 50 and 57 with 60. A straight line is the lower limit' });
  src(s, `Law: ${cites('little1961')}. Fan-out: ${cites('olsen2004')}. Own simulation.`, 5.7, 6.5, 7.03);

  await D.save(path.join(__dirname, '../decks/C6_1_Who_Decides_What_Happens_Next.pptx'));
  console.log('saved');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
