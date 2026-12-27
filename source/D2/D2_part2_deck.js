// Lecture D2, part 2: Learning by watching
// Main part for newcomers, "Go deeper" (D2.G15 to D2.G24) at the end.
// Numbers: D2/D2_part2_numbers.py calculates or collects every number of the slides and writes D2_part2_numbers.json, which is read here.
const fs = require('fs'),
  path = require('path');
const NAME = 'Learning by watching';
const H = require('../lib/head.js')('D2', NAME, 2, 'D2_part2_title_picture.jpg');
const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, roadmap, takeaway, cites, formula, fig } = H;
const NUM = JSON.parse(fs.readFileSync(path.join(__dirname, 'D2_part2_numbers.json'), 'utf8'));
const P = 'D2_part2_',
  SIM = 'Measured in Webots for this lecture, December 2026.',
  SIM1 = 'Measured in Webots with the first version of the exercise, December 2026.', // the 50 copies: D2_part2_webots_copies.py
  OWN = 'Own calculation for this lecture, December 2026.',
  AUTH = 'Results of the authors.';

// bars with a number at the end of each one. values: one list, or [[name, list], ...] for several series
const bar = (s, labels, values, cols, x, y, w, h, title, alt, o = {}) => {
  const many = Array.isArray(values[0]);
  s.addChart(pres.charts.BAR, many ? values.map((v) => ({ name: v[0], labels, values: v[1] })) : [{ name: o.name || 'Value', labels, values }], {
    x,
    y,
    w,
    h,
    barDir: o.dir || 'bar',
    barGrouping: 'clustered',
    chartColors: cols,
    barGapWidthPct: o.gap || 40,
    ...D.chartFonts,
    catAxisLabelFontSize: o.lf || 15,
    catAxisLabelColor: X.INK,
    catAxisOrientation: o.dir ? 'minMax' : 'maxMin',
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt,
    catAxisTitleFontSize: 13,
    catAxisTitleColor: X.G,
    valAxisHidden: true,
    valAxisMinVal: 0,
    valAxisMaxVal: o.max,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || '0',
    dataLabelFontSize: o.vf || 16,
    dataLabelFontBold: true,
    showLegend: many,
    legendPos: 'b',
    legendFontSize: 14,
    legendColor: X.INK,
    showTitle: true,
    title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: alt,
    objectName: title,
  });
};
// a line chart with named places on the horizontal axis: [[name, values, colour], ...]
const curves = (s, labels, series, x, y, w, h, title, alt, o = {}) =>
  s.addChart(
    pres.charts.LINE,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x,
      y,
      w,
      h,
      chartColors: series.map((q) => H.HX[q[2]] || q[2]),
      lineSize: 3.5,
      lineDataSymbol: o.dots === false ? 'none' : 'circle',
      lineDataSymbolSize: 8,
      ...D.chartFonts,
      catAxisLabelFontSize: 14,
      valAxisLabelFontSize: 13,
      valAxisMinVal: 0,
      valAxisMaxVal: o.max || 100,
      valAxisMajorUnit: o.unit || 25,
      showLegend: series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 13,
      catAxisTitleColor: X.G,
      showTitle: true,
      title,
      titleFontSize: 15,
      titleColor: X.INK,
      altText: alt,
      objectName: title,
    },
  );
// a horizontal range for each row: mean as a bar end, smallest and largest result as a thin line. list: [label, {mean, lo, hi}, colour, text]
const ranges = (s, list, x, y, w, o = {}) => {
  const L = o.label || 2.6,
    R = o.right || 1.6,
    W = w - L - R,
    step = o.step || 0.6,
    top = o.max || 100;
  list.forEach((r, i) => {
    const Y = y + i * step,
      hh = step * 0.62;
    D.txt(s, r[0], { x, y: Y, w: L - 0.12, h: hh, fontSize: o.fs || 16, valign: 'middle' });
    s.addShape(S.rect, { x: x + L, y: Y, w: W, h: hh, fill: { color: 'E9EDF1' }, line: { type: 'none' }, objectName: 'scale' });
    s.addShape(S.rect, { x: x + L, y: Y, w: Math.max(0.03, (W * r[1].mean) / top), h: hh, fill: { color: r[2] }, line: { type: 'none' }, objectName: 'mean: ' + r[1].mean });
    const y0 = Y + hh / 2,
      a = x + L + (W * r[1].lo) / top,
      b = x + L + (W * r[1].hi) / top;
    D.line(s, a, y0, b, y0, { w: 2.5, color: X.INK });
    for (const q of [a, b]) D.line(s, q, y0 - 0.09, q, y0 + 0.09, { w: 2.5, color: X.INK });
    D.txt(s, r[3], { x: x + L + W + 0.14, y: Y, w: R - 0.14, h: hh, fontSize: o.fs || 16, bold: true, valign: 'middle' });
  });
};
// a card with one key sentence
const key = (s, t, x, y, w, h, fs = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.45, h, fontSize: fs, valign: 'middle', paraSpaceAfter: 4 });
};
// cards next to each other: [head, text, colour]
const cards = (s, list, x, y, w, h, o = {}) => {
  const g = o.gap ?? 0.14,
    W = (w - g * (list.length - 1)) / list.length;
  list.forEach((r, i) => {
    const X0 = x + i * (W + g);
    D.card(s, X0, y, W, h);
    D.txt(s, r[0], { x: X0 + 0.18, y: y + 0.1, w: W - 0.3, h: o.hh || 0.42, fontSize: o.f1 || 18, bold: true, color: r[2] || X.INK, valign: 'middle' });
    D.txt(s, r[1], { x: X0 + 0.18, y: y + 0.1 + (o.hh || 0.42) + 0.04, w: W - 0.3, h: h - (o.hh || 0.42) - 0.22, fontSize: o.f2 || 15, paraSpaceAfter: 4 });
  });
};
// one row of 16 camera pixels, seen from the driver's seat: '1' road, '0' grass
const strip = (s, bits, x, y, w, h) =>
  bits.split('').forEach((v, k) =>
    s.addShape(S.rect, { x: x + (k * w) / 16, y, w: w / 16 - 0.02, h, fill: { color: v === '1' ? '6B737D' : 'A9C795' }, line: { type: 'none' }, objectName: v === '1' ? 'road' : 'grass' }),
  );

(async () => {
  let s;

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture D2, part 2', 'Copying a teacher, collecting examples, testing', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
Two arms over a table with a cup and three blocks. You can see such a table in many laboratories today. A person shows a task about fifty times. Then the arms do it alone, sometimes well, sometimes not.

Today we ask when copying works, when it fails, and how to measure the difference.

Ask: "Which skill did you learn by watching, without any explanation?" (Making tea, tying a tie from a film.)

HOW D2 IS DIVIDED
Part 2, this deck: learning by watching (D2.3, D2.4, D2.5) and testing (D2.9).
Part 1: learning by trying (D2.1, D2.2, D2.6, D2.7, D2.8). The numbers of the topics are fixed, therefore they jump here.
In the reading order of the course this deck comes first. It needs nothing from part 1. Where a word of part 1 appears, one sentence explains it.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (D2.G15 to D2.G24) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 225 minutes. Opening 11, D2.3 52, D2.4 57, D2.5 47, D2.9 39, exercise, take-home sentences and quiz 21. The number in brackets at the top of every note is the time for that slide.

THREE SESSIONS: first the opening, D2.3 and the exercise slides (about 75 minutes; this is all that the exercise needs). Then D2.4 and the slides about recording from D2.5 (about 70). Then the rest of D2.5, D2.9 and the quiz (about 80).

SHORT VERSION (about 90 minutes): opening; from D2.3 the pairs, the push, "Let the copy drive" and the chart with the lessons; from D2.4 "Two good ways", the piece of movement and "Cleaning noise"; from D2.5 the three maps and the quiet start; from D2.9 the first four slides and "Is B better than A?".

If time is short, do not leave out D2.9. Every final project needs it.

ONE EXAMPLE runs through the lecture: a small car on a winding road, the car of the exercise. It learns to steer from 16 pixels.

WHAT THEY NEED: camera, joint angle, gripper, a loop in Python, and the idea that a network learns its weights from examples.`,
  );
  roadmap(
    s,
    [
      ['D2.3', 'Is copying a teacher enough?', 'A small car learns a road from 16 pixels, and leaves it after a push', '52 min', X.A],
      ['D2.4', 'How do you copy the movement of a hand?', 'Pieces of movement instead of single commands, and diffusion', '57 min', X.T],
      ['D2.5', 'Where do the examples come from?', 'Ways to record people, what makes a good example, whose data it is', '47 min', X.S],
      ['D2.9', 'Does it really work?', 'How many tests are enough, and what a test result means', '39 min', X.OK],
    ],
    12.13,
    1.05,
    1.22,
    1.45,
  );

  s = D.slide(
    'Title only',
    'Easier to show than to say',
    null,
    `TWO WAYS TO TEACH (3 min)
Do it live: ask a student to write on the board a rule that gives points for "fold this sheet of paper nicely". After one minute, take a sheet and fold it. Everybody has understood.

LEFT: learning by trying, part 1. After every step the robot gets a number, the reward. It says how good the step was, and the robot looks for the way. It can become better than the person.
RIGHT: learning by watching, today. The example shows the way. From copying alone the robot will hardly become better than the teacher.

Ask for each task at the bottom: say or show?
- Keep a drone at a height of 2 metres: say. One number is enough.
- Butter a slice of bread: show.
- Drive a race: say (the time), and a demonstration to start with.

VOCABULARY: imitation learning, learning from demonstration, behaviour cloning (the simplest form). The person is called expert, teacher or operator. One recording is a demonstration, an episode or a trajectory.`,
  );
  for (const [i, c] of [
    ['Say what is good', 'Learning by trying (part 1)', md.MdStar, X.P, ['A **number** after every step, the reward', 'The robot must find the way itself', 'Very many tries, usually in a simulator', 'Can become better than people']],
    ['Show how it is done', 'Learning by watching (today)', md.MdVisibility, X.T, ['An **example** from beginning to end', 'The way is already in the example', 'Few tries, often on the real robot', 'Hardly ever better than the teacher']],
  ].entries()) {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 3.75);
    D.dot(s, x + 0.3, 1.6, 0.8, c[3], '');
    await D.icon(s, c[2], x + 0.45, 1.75, 0.5, 'FFFFFF', c[0]);
    D.txt(s, c[0], { x: x + 1.35, y: 1.55, w: 4.4, h: 0.5, fontSize: 23, bold: true, valign: 'middle' });
    D.txt(s, c[1], { x: x + 1.35, y: 2.03, w: 4.4, h: 0.35, fontSize: 15, color: X.G });
    D.txt(s, c[4], { x: x + 0.35, y: 2.75, w: 5.3, h: 2.25, fontSize: 18, paraSpaceAfter: 9 });
  }
  key(s, '**Say or show?** Keep a drone at a height of 2 metres. Butter a slice of bread. Drive a race.', 0.6, 5.35, 12.13, 0.95, 19);

  s = D.slide(
    'Text left',
    'A good copy still fails',
    [
      'A teacher drives a small car for one lap. The car films the road and stores how the teacher steers. Then it drives alone and does what the teacher did.',
      'As long as nothing happens, it stays on the road in **100 of 100** exams.',
      'Now somebody turns the car a little, three times in ten seconds. It stays on the road in **52 of 100**.',
      'So why does such a good copy fail?',
    ],
    `THE QUESTION OF TODAY (3 min)
The film shows the car of this week's exercise in the simulator Webots: one exam. After the first push the car comes back. After the second one it leaves the road. The film was made with the first version of the exercise. Later the program was corrected, so the exams on your own screen are a little different. The numbers on the slide belong to the corrected program.

"Exam": ten seconds of driving, on another part of the road each time. Somebody turns the car three times, by 28 to 42 degrees. The learner sees each push for the first time in its pictures at 2, 5 and 8 seconds. The exam is passed if the car is still on the road at the end.

Let the students guess the reason before you go on. Typical answers: too few examples, too few pixels, the program is too simple. We will test the first answer in topic D2.3: three times as many laps do not repair it.

MEASURED: 100 exams with SEED = 1. With other pushes the same copy gets 45 to 59 of 100.`,
  );
  await fig(s, G + P + 'simulation_copy.gif', 'Recording: a small car on a winding road in the simulator, next to it the 16 pixels that it sees and the most similar picture of its memory; at the end it leaves the road', {
    cap: 'One exam, filmed with the first version of the exercise.',
    key: 'I can show the robot what to do. How many examples, and which ones, does it need?',
    src: SIM,
  });

  D.courseMap(
    'D2',
    `COURSE MAP (1 min)
You are at D2, in the part about learning robots.

FROM BEFORE: how a network learns from examples (D0), robot arms and grippers (B2), simulation and the gap to reality (C2).
NEXT: learning by trying (D2, part 1), large models that understand language and pictures (D3), and learning on the job (D5): which failures to record, corrections by a person, forgetting.`,
  );

  // ════════════════ D2.3
  D.section('D2.3 Copying a teacher', 'D2.3');

  // animation made by D2/D2_part2_opener_animations.py, part "o1"
  s = opener(
    'D2.3',
    'Copying a teacher',
    ['Teal: the teacher. Orange: the copy. Somebody turns both cars by the same angle. One of them knows the way back.'],
    'About 52 minutes',
    `TRANSITION (1 min)
Both cars get the same push at the same place. The teacher knows the exact position and steers back. The copy has watched the teacher for one perfect lap. In this lap the teacher was never at the edge of the road. So the copy has never seen what to do there.

Ask: "Did the copy learn badly?" No. It learned what it was shown.

This car is our example for the whole topic, and also the exercise of this week.

THE TOPIC: first how a copy learns, then why it fails, then how to repair it, and at the end a second problem: the right action for the wrong reason.`,
  );
  await D.fit(s, G + P + 'topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two cars on a winding road get the same push, the teal one stays on the road, the orange one leaves it');

  s = D.slide(
    'Text left',
    'Copying is learning from pairs',
    [
      'The teacher drives one lap. Twenty times per second we store a pair: **what the camera saw**, and **how the teacher steered**. After 22.4 seconds we have 448 pairs.',
      'The picture is only one row of 16 pixels, 31 cm ahead of the car.',
      'Then a program must answer: for a new picture, what would the teacher do?',
      'The name of this method is **behaviour cloning**.',
    ],
    `PAIRS (3 min)
Explain the picture: grey is road, green is grass. The four rows are real rows of one lap (rounded to road or grass). In the first row the road is about in the middle: drive nearly straight on. In the second row the road is on the left: steer to the left. The numbers are the steering in radians per second. Positive is left. 1.3 radians per second are 74 degrees per second.

NO REWARD, no simulator, no tries: only stored pairs. This is ordinary supervised learning (lecture D0).

THE NAME: behaviour cloning, also behavioural cloning. An early example is ALVINN, D. Pomerleau, Carnegie Mellon University, 1988: a van learned to follow a road. It comes at the end of this topic.

Many robot arms of today are trained in this way: picture and joint angles in, movement out (D2.4).

Ask: "What will go wrong?" Collect the guesses and come back to them two slides later.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.0);
  D.txt(s, 'What the camera saw', { x: 5.95, y: 1.45, w: 4.2, h: 0.4, fontSize: 17, bold: true, color: X.S });
  D.txt(s, 'What the teacher did', { x: 10.2, y: 1.45, w: 2.45, h: 0.4, fontSize: 17, bold: true, color: X.A });
  [
    ['0000111111110000', '+0.2', 'nearly straight'],
    ['0111111111000000', '+1.3', 'to the left'],
    ['0000000111111111', '−1.6', 'to the right'],
    ['0000011111111110', '−0.3', 'a little to the right'],
  ].forEach((r, i) => {
    const y = 2.05 + i * 0.8;
    strip(s, r[0], 5.95, y, 4.0, 0.55);
    D.txt(s, `**${r[1]}**   ${r[2]}`, { x: 10.2, y, w: 2.45, h: 0.55, fontSize: 15, valign: 'middle' });
  });
  cap(s, 'Grey: road, green: grass. Steering in radians per second, + is left.', 5.7, 5.45, 7.03, 0.35);
  key(s, 'No reward and no tries: only 448 stored pairs.', 5.7, 5.9, 7.03, 0.7);

  // picture made by D2/D2_part2_animations_2d.py, part "neighbours"
  s = D.slide(
    'Text left',
    'What does the copy do with a new picture?',
    [
      'Our copy is as simple as possible. It has no network. It only has a memory.',
      'For a new picture it looks for the **three most similar** pictures of the lap: those with the smallest difference in the 16 pixels. It does what the teacher did there, on average.',
      'Here somebody has just turned the car. The memory has no such picture. The most similar ones say +1.4. The teacher would steer +3.3 now.',
      'So the copy turns to the correct side, but **too little**.',
    ],
    `THE LEARNER (4 min)
The method is called nearest neighbours. "Learning" is only storing; all the work happens when you ask. It is a real method of machine learning, and good for small problems. You can always ask it "why?", and it shows you the pictures from its memory.

THE PROGRAM in the exercise:
nearest = sorted(memory, key=difference)[:3]
return sum of their steering / 3

"difference" is the sum of the squared differences of the 16 pixels.

THE EXAMPLE is from our own simple simulation of the same road: the first picture after a push. It is the drive of the film on the next slide, after its second push. The three neighbours: +1.4 each. The teacher at this place: +3.3. The teacher never had to steer so strongly in the lap: the largest value there is about 1.6.

WOULD A NETWORK DO BETTER? It would give a smoother answer. But it has the same 448 examples, and none of them shows a car that points to the edge of the road.

WHAT IT DOES NOT KNOW: what a road is, what a car is, and that grass is bad.`,
  );
  await fig(s, A + P + 'topic3_neighbours.png', 'A new row of pixels after a push; below, the three most similar rows of the memory, each one with the steering +1.4; the answer is the average, +1.4', {
    cap: 'Steering in radians per second, + is left.',
    key: 'It does not know what a road is. It only **remembers**.',
    src: 'Own simulation of the same road',
  });

  // animation made by D2/D2_part2_animations_2d.py, part "leave"
  s = D.slide(
    'Text left',
    'One push, and the copy may be lost',
    [
      'As long as nothing happens, every picture looks like one of the lap, and the copy drives well.',
      'After a push the copy steers back too little. Sometimes this is enough, as after the first push here. After the second one every new picture is stranger than the last.',
      'With pictures of cats this cannot happen: a wrong answer does not change the next picture. A robot **chooses its next picture itself**, by what it does.',
    ],
    `THE PROBLEM (4 min)
Let the film run twice. The black circles are the pushes: both cars are turned by the same angle, about 35 degrees. The copy comes back from the first push. After the second one it leaves the road.

Look at the row of pixels at the bottom: after the second push the road is only at the edge of the picture. Such a row does not exist in the memory.

WHAT HAPPENS AFTER THE SECOND PUSH, calculated for this drive. The difference from the most similar stored picture grows from picture to picture, from 3.2 in the first to 7.3 in the tenth; before the push it was nearly 0. The copy says +1.4 all the time. The teacher would steer +3.3 in the first picture and +3.5, the largest possible value, from the fourth one on.

IT DOES NOT ALWAYS END LIKE THIS: in this simulation the copy left the road in 14 of 60 drives. In the others the pictures became normal again, and the copy came back, sometimes just before the edge.

MEASURED in the exercise (Webots, 100 exams, SEED = 1): without pushes 100 of 100, with pushes 52 of 100.

THE TECHNICAL NAME: distribution shift, or covariate shift. Ordinary learning assumes that the test pictures come from the same source as the training pictures. Here the program itself decides which pictures it will see next. One wrong step, and the assumption is broken.

Ask: "Do the cats have this problem?" No. If a program calls one cat a dog, the next picture is not stranger because of it.

THE FILM is from our own simple simulation of the same road. The two numbers below it are from Webots.`,
  );
  await D.fit(s, G + P + 'topic3_leave.gif', 5.7, 1.35, 7.03, 3.63, 'Animation: the teacher and the copy drive on the same road and get the same pushes; the copy comes back from the first push and leaves the road after the second one');
  [
    ['100 of 100', 'the copy in Webots, no pushes', X.OK],
    ['52 of 100', 'the copy in Webots, three pushes', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 3.63, 5.15, 3.4, r[0], r[1], r[2], 1.25));
  src(s, `Numbers: exams of the copy, measured in Webots. Film: our own simple simulation`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Small mistakes multiply',
    [
      'A program that is right in 99% of all steps sounds good. Is it good enough for a robot?',
      'Our car decides 20 times per second. One exam of ten seconds has 200 decisions.',
      'Suppose that every step has the same risk of 1%, and that a mistake cannot be repaired. Then all 200 decisions must be right: only **13%** of the drives.',
      'Even with 99.9% per step, nearly one drive in five contains a mistake.',
    ],
    `THE MULTIPLICATION (3 min)
0.99 multiplied 200 times by itself is 0.134. After one second (20 steps) 0.82, after five seconds (100 steps) 0.37. With 99.9 percent per step: after 200 steps 0.82.

THE ASSUMPTIONS: as long as no mistake has happened, the next step is right with a probability of 99 percent, always the same number; and one mistake is fatal. Neither is exactly true. An average of 99 percent alone is not enough for this calculation. The next slide drops the last one.

YOU KNOW THIS CALCULATION from lecture B2: a robot cell with eight steps, each one 98 percent reliable, works in 0.98^8 = 85 percent of the cases.

Ask: "What can we do if we cannot get better than 99 percent?" Two answers, and both will come:
1. Make fewer decisions: ten pieces of one second instead of 200 single steps. 0.99^10 = 0.90. This helps only if a whole piece is about as reliable as one single command was. This is the idea of D2.4.
2. Learn to come back after a mistake. This is the rest of this topic.`,
  );
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.25);
    lines(
      s,
      t,
      [
        ['99% right per step', t.map((v) => 100 * 0.99 ** (v * 20)), 'a'],
        ['99.9% right per step', t.map((v) => 100 * 0.999 ** (v * 20)), 's'],
      ],
      5.7,
      1.35,
      7.03,
      3.85,
      {
        title: 'Drives without a mistake (%), 20 decisions per second',
        xt: 'seconds',
        xu: 2,
        xf: '0',
        lo: 0,
        hi: 100,
        unit: 25,
        alt: 'Line chart: with 99 percent per step only 13 percent of the drives are without a mistake after ten seconds, with 99.9 percent 82 percent',
      },
    );
  }
  D.card(s, 5.7, 5.35, 7.03, 1.25);
  D.eq(s, P + 'eq_grow', 5.95, 5.35, { fs: 27, w: 3.2, h: 1.25 });
  D.txt(s, 'right in every one of 200 steps', { x: 9.3, y: 5.35, w: 3.3, h: 1.25, fontSize: 17, valign: 'middle' });
  D.deeper(s, 'D2.G15', 'Why errors add up');

  s = D.slide(
    'Text left',
    'What counts is the way back',
    [
      'Mistakes only add up like this if there is **no way back**.',
      'Imagine two copies. Both make a mistake in 1% of their steps. The first one is lost after its first mistake. The second one needs five steps to repair it.',
      'So the share of mistakes does not tell enough about a copy. We must also ask: does it know the way back?',
    ],
    `THE WAY BACK (3 min)
OWN CALCULATION with random numbers: 200 steps, a mistake in 1 percent of the steps. No way back: all steps after the first mistake are lost, on average 114 of 200. With a way back of 5 steps: 9.6 of 200.

FOR LONGER DRIVES the difference grows. With 400 steps: 303 against 19.

A PICTURE FOR THE CLASS: walk on a wide mountain path, or on a narrow ridge. The number of small wrong steps is the same.

THE THEORY behind it (Ross and Bagnell, 2010; Ross and others, 2011): without a way back the loss can grow with the square of the length of the task. With a way back it grows only in proportion to the length. See D2.G15.

OUR CAR is between the two cases. It comes back from some pushes and not from others.

Ask: "Where could the copy learn the way back?" Only at places where somebody shows it.`,
  );
  {
    const e = NUM.deeper.errors,
      i = e.T.indexOf(200);
    [
      ['No way back', e.no_way[i], X.A],
      ['Back after five steps', e.way[i], X.OK],
    ].forEach((r, k) => {
      const y = 1.4 + k * 2.05;
      D.card(s, 5.7, y, 7.03, 1.85);
      D.txt(s, r[0], { x: 5.95, y: y + 0.1, w: 3.5, h: 0.45, fontSize: 19, bold: true, color: r[2], valign: 'middle' });
      D.txt(s, `**${Math.round(r[1])}** of 200 steps lost`, { x: 9.2, y: y + 0.1, w: 3.35, h: 0.45, fontSize: 18, align: 'right', valign: 'middle' });
      s.addShape(S.rect, { x: 5.95, y: y + 0.75, w: 6.55, h: 0.7, fill: { color: 'D5DBE1' }, line: { type: 'none' }, objectName: '200 steps' });
      s.addShape(S.rect, { x: 5.95 + 6.55 * (1 - r[1] / 200), y: y + 0.75, w: (6.55 * r[1]) / 200, h: 0.7, fill: { color: r[2] }, line: { type: 'none' }, objectName: 'lost steps' });
    });
  }
  cap(s, 'Average of many drives. Both copies make a mistake in 1% of the steps.', 5.7, 5.5, 7.03, 0.35);
  key(s, 'The same risk in every step, a very different loss.', 5.7, 5.88, 7.03, 0.6);
  src(s, OWN, 5.7, 6.57, 7.03);
  D.deeper(s, 'D2.G15', 'The theory behind it');

  s = D.slide(
    'Text left',
    'A place that the teacher never showed',
    [
      'The chart shows how far the car is from the middle of the road.',
      'The perfect teacher stays within 4 cm, most of the time within 2 cm. All 448 pictures come from there. The copies go much further out, and **there their memory is empty**.',
      'A better network alone does not repair this. It would learn from the same pictures.',
      'The third curve is a **disturbed** teacher: somebody shakes the steering, and the teacher must correct all the time. The lap is ugly. As a lesson it is much better.',
    ],
    `WHERE ARE THE PICTURES? (4 min)
MEASURED in Webots, share of the time in steps of 2 cm. The edge of the road is at 17 cm.
Perfect teacher: 88 percent within 2 cm, 12 percent between 2 and 4 cm, never further (ten laps).
Copy (50 copies, 100 exams each, with pushes): 57 percent within 2 cm, 18 percent beyond 6 cm.
Disturbed teacher: 32 percent within 2 cm, 16 percent beyond 6 cm, up to about 14 cm (ten laps).

Ask: "Which driving teacher do you want: one who only shows perfect driving on a straight road, or one who also shows how to catch a car that slides?"

SOMETHING TO REMEMBER: the better the teacher drives, the less the copy learns about mistakes. A perfect expert never leaves the middle, so the way back is missing.

FOR LATER: this is why a small error on stored pictures and success on the road often do not fit together. The stored test pictures come from the same perfect laps.`,
  );
  {
    const l = Array.from({ length: 9 }, (_, i) => `${i * 2}–${i * 2 + 2}`);
    curves(
      s,
      l,
      [
        ['perfect teacher', NUM.teacher.calm.slice(0, 9), 's'],
        ['disturbed teacher', NUM.teacher.disturbed.slice(0, 9), 't'],
        ['the copies', NUM.copies['lap/0'].far.slice(0, 9), 'a'],
      ],
      5.7,
      1.35,
      7.03,
      4.05,
      'Where is the car? (% of the time)',
      'Line chart: the perfect teacher is almost always within 2 centimetres of the middle, the disturbed teacher up to about 10, the copies up to 16',
      { dots: false, xt: 'distance from the middle of the road (cm)' },
    );
  }
  key(s, 'A teacher who never makes a mistake never shows how to repair one.', 5.7, 5.5, 7.03, 0.9);
  src(s, SIM1, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'We asked fifty copies',
    [
      'Is our copy a typical one? We trained 50 copies. Each one watched its own lap, with another starting point, and then took 100 exams.',
      'The average is **72 of 100**. The worst copy reached 51, the best one 80. The copy of the exercise, with about 50, is one of the weak ones.',
      'The curve shows when they leave the road: after each push about one car in ten is lost.',
      'No copy was perfect. The problem does not belong to one unlucky lap.',
    ],
    `FIFTY COPIES (3 min)
MEASURED in Webots: 50 copies, 100 exams each, together 5,000 exams of ten seconds. Average 71.7, middle one 73, lowest 51, highest 80.

STILL ON THE ROAD, all copies together: 100 percent until the first push at 2 seconds, 89 percent after 3 seconds, 80 after 6, 72 after 10. The pushes come at 2, 5 and 8 seconds.

WHICH PROGRAM? The 50 copies, their corrections and the lessons on the next slides were measured with the first version of the exercise. There the exams of these copies began at random places, and every push took 0.05 s more. Later we corrected small faults in the program of the exercise. The 50 copies were not measured again. The learner of the exercise was, with ten times 100 exams before and after the corrections: 53 and 51 of 100, and after a disturbed lap 96 and 96. So we expect the same picture for the 50 copies.

WHY IS THE COPY OF THE EXERCISE WEAKER? Its lap always starts at the same place, place 0. We gave a copy of this lap ten other sets of exams: 55.5 of 100 on average (47 to 62). So the reason is this lap and not the exams. What exactly makes this lap a weaker lesson, we do not know.

WHAT THE 50 HAVE IN COMMON: the same teacher, the same road, 448 pictures, the same rule with three neighbours.

IF YOU KNOW PROBABILITIES: 0.9 x 0.9 x 0.9 = 0.73. So the three pushes behave nearly like three independent risks of 10 percent.

Ask: "What would you write if you had trained only one copy?" That is why we show many copies from now on. More in D2.9 and D2.G24.`,
  );
  curves(
    s,
    Array.from({ length: 11 }, (_, i) => String(i)),
    [['one perfect lap', NUM.copies['lap/0'].alive, 'a']],
    5.7,
    1.35,
    7.03,
    3.1,
    'Still on the road after some seconds (%), 5,000 exams',
    'Line chart: 100 percent until the first push at 2 seconds, then 89, 80 and 72 percent after the three pushes',
    { xt: 'seconds. Pushes at 2, 5 and 8' },
  );
  D.txt(s, 'Exams on the road, of 100: average, worst and best copy', { x: 5.7, y: 4.6, w: 7.03, h: 0.38, fontSize: 16, bold: true });
  ranges(s, [['50 copies', NUM.copies['lap/0'], X.A, '72']], 5.7, 5.1, 7.03, { label: 1.4, right: 0.8, step: 0.8 });
  key(s, 'One perfect lap is not enough, **whichever lap you take**.', 5.7, 5.75, 7.03, 0.65);
  src(s, SIM1, 5.7, 6.52, 7.03);

  // animation made by D2/D2_part2_animations_2d.py, part "dagger"
  s = D.slide(
    'Text left',
    'Let the copy drive, let the teacher comment',
    [
      'The copy needs pictures from the side of the road. So let the **copy** drive. It goes to its own strange places.',
      'The teacher does not steer. For every picture the teacher only notes: “Here I would have done this.” These new pairs go into the memory. Then the copy tries again.',
      'The method is called **DAgger**. The important word is **where**: the new examples come from the places where the copy goes.',
    ],
    `DAGGER (4 min)
DAgger = dataset aggregation, S. Ross, G. Gordon, D. Bagnell, 2011.

THE LOOP: 1. learn from all pairs. 2. let the copy drive. 3. the teacher writes the right answer for every picture. 4. add them and go to 1.

THE FILM shows twelve test drives, always the same twelve. Orange: left the road. Still on the road: 8 of 12, then 12 and 12. These drives are only the test; the copy does not learn from them. The new examples come from two other drives in each round, the practice drives. The teacher notes the right steering for them, and the memory grows from 448 to 848 and 1,248 pictures. The film is from our own simple simulation; the next slide has the numbers from Webots.

HUMAN TEACHERS: it is hard to say "I would have steered 1.3 to the left" when you do not steer. So in practice the person takes over for a moment when it becomes dangerous, and these corrections are recorded. One such method is HG-DAgger (M. Kelly and others, 2019). Lecture D5 is about this way of learning on the job.

A RISK: the copy must make real mistakes to learn from them. In a simulator this costs nothing. On a real robot it needs a plan for safety: limits for speed and force, a space without people, and a trained person at the stop button. None of these alone is enough: a slow robot can also injure somebody, and every stop takes time. The students of this course do it only in the simulator.

Ask: "Why is it not enough that the teacher drives three more laps?" The teacher goes to the same places again. We test it on the slide after the next one.`,
  );
  await D.fit(s, G + P + 'topic3_dagger.gif', 5.7, 1.35, 7.03, 3.63, 'Animation: the same twelve test drives three times. Before the corrections 8 of 12 cars stay on the road, after one correction 12, after two corrections 12. The teacher corrects two other drives in each round');
  {
    const y = 5.2;
    box(s, 'The copy drives', '', 5.7, y, 2.0, 0.75, X.A, { fs: 16 });
    box(s, 'The teacher comments', '', 8.05, y, 2.33, 0.75, X.T, { fs: 16 });
    box(s, 'The memory grows', '', 10.73, y, 2.0, 0.75, X.S, { fs: 16 });
    D.line(s, 7.74, y + 0.37, 8.01, y + 0.37, { arrow: true, w: 3 });
    D.line(s, 10.42, y + 0.37, 10.69, y + 0.37, { arrow: true, w: 3 });
    D.line(s, 11.73, y + 0.79, 11.73, y + 1.12, { w: 3 });
    D.line(s, 11.73, y + 1.12, 6.7, y + 1.12, { w: 3 });
    D.line(s, 6.7, y + 1.12, 6.7, y + 0.79, { arrow: true, w: 3 });
  }
  src(s, `Method: ${cites('ross2011')}. Film: own simulation`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'How much do corrections help?',
    [
      'We gave 30 of the copies three rounds of corrections. In each round the copy makes two drives of at most ten seconds, and the teacher notes the right steering.',
      'After **one round** the average rises from 72 to 95 of 100, and every copy is better than before.',
      'Two more rounds bring no clear change. In the second round 14 of the 30 copies had fewer successes than before. With 50 exams each, this can be chance.',
    ],
    `CORRECTIONS, MEASURED (3 min)
MEASURED in Webots: the first 30 of the 50 copies, each with its own lap, 50 exams after each round. Average 72.0, then 95.2, 94.7 and 94.8 of 100. Worst copy 58, 82, 74, 84. Best copy 84, then 100 three times. Pictures in the memory, average: 448, 802, 1,202, 1,586.
FIRST ROUND: plus 23 points (95 percent range 20 to 26), and better for each of the 30 copies. THIRD ROUND against the first: minus 0.4 points (range minus 2.6 to plus 1.8). So we see no further gain. A small one could still be hidden.

ONE ROUND: two drives of at most ten seconds, and the new pairs go into the memory after each drive. If the copy leaves the road, the drive ends. So the number of new pictures differs from copy to copy: 98 to 400 in the first round.

Ask: "Why does the first round help the most?" After it, the most frequent strange places are in the memory. The later rounds find rarer ones. We have not examined why 5 of 100 exams still fail.

THE COSTS: the teacher must be there. In our case it is a program that never gets tired. A person needs breaks, and people do not always give the same answer for the same picture.`,
  );
  D.txt(s, 'Exams on the road (%)', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [0, 1, 2, 3].map((r) => [r ? `after ${r} round${r > 1 ? 's' : ''}` : 'only the lap', NUM.copies['rounds/' + r], r ? X.T : X.A, String(Math.round(NUM.copies['rounds/' + r].mean))]),
    5.7,
    1.95,
    7.03,
    { label: 1.85, right: 0.7, step: 0.8, fs: 17 },
  );
  cap(s, 'Bar: average of 30 copies, 50 exams each. Black line: worst to best copy.', 5.7, 5.2, 7.03, 0.35);
  key(s, 'One round, about 350 new pictures: **from 72 to 95.** We see no gain from the next two rounds.', 5.7, 5.6, 7.03, 0.8);
  src(s, SIM1, 5.7, 6.5, 7.03);

  // picture made by D2/D2_part2_animations_2d.py, part "ways"
  s = D.slide(
    'Title only',
    'Two ways to show the way back',
    null,
    `TWO WAYS (4 min)
LEFT: for comparison, a perfect lap.

MIDDLE: a DISTURBED TEACHER (noise injection; M. Laskey and others, "DART", 2017). A random disturbance is added to the steering. The teacher sees the car leave the middle and steers back. Important: we store what the teacher WANTED, and not the disturbance. Ask why. Otherwise the copy learns to shake.

RIGHT: the COPY DRIVES, the teacher comments. The orange line is the path of the copy after a push, the teal arrows are the comments.

A THIRD WAY, without the picture here: calculate it. The first self-driving cars used it. Move the camera picture a little to the side, or take the picture of a second camera at the side, and calculate how the teacher would steer from there. It comes on the slide "The same problem since 1988".

COMPARE THE RISK: the copy that drives must make real mistakes. The disturbed teacher corrects all the time, but with a strong disturbance even our teacher leaves the road (WOBBLE = 1 in the exercise). The calculated pictures need no extra driving at all, but they are not exactly real.

Ask: "Which way would you use for data from real roads?" Only the third one. Nobody may disturb a driver on a public road, and no untested copy may drive there. The first two ways belong into the simulator, or onto a closed test area with a safety plan.`,
  );
  await D.fit(s, A + P + 'topic3_ways.png', 0.6, 1.3, 12.13, 3.65, 'Three drawings of a curve: a smooth perfect lap; a lap with small detours that the teacher corrects; the path of the copy after a push with teal arrows of the teacher that point back to the middle');
  cards(
    s,
    [
      ['A perfect lap', 'All pictures come from the middle of the road. The way back is missing.', X.A],
      ['A disturbed teacher', 'Somebody shakes the steering. We store the corrections of the teacher.', X.S],
      ['The copy drives', 'It makes its own mistakes. The teacher notes the right steering.', X.T],
    ],
    0.6,
    5.1,
    12.13,
    1.35,
    { gap: 0.18, f1: 18, f2: 16 },
  );
  src(s, `Disturbed teacher: ${cites('laskey2017')}. Corrections: ${cites('ross2011')}`, 0.6, 6.58);

  s = D.slide(
    'Text left',
    'The kind of example counts, not the number',
    [
      'Five lessons, 30 to 50 copies for each. Every copy watched its own lap.',
      '**Three perfect laps** have three times as many pictures as one. They do not help: the car drives along the same line again.',
      '**One disturbed lap** has only as many pictures as one perfect lap, and 94 of 100 exams are passed.',
      'Corrections help about as much.',
    ],
    `WHAT HELPS (4 min)
MEASURED in Webots. Average (worst to best copy), number of copies, exams for each copy, pictures:
1 perfect lap: 71.7 (51 to 80), 50 copies, 100 exams, 448 pictures.
3 perfect laps: 71.3 (63 to 81), 30 copies, 100 exams, 1,343 pictures.
1 lap and 1 round of corrections: 95.2 (82 to 100), 30 copies, 50 exams, 802 pictures on average.
1 lap and 3 rounds: 94.8 (84 to 100), 30 copies, 50 exams, 1,586 pictures on average.
1 disturbed lap: 93.5 (75 to 100), 50 copies, 100 exams, 448 pictures.

ONE OR THREE PERFECT LAPS: difference minus 0.5 points, 95 percent range minus 2.8 to plus 1.8. So two more laps probably bring at most about 2 points. Do not say "more laps make it worse". This data cannot tell the two apart.

THE STRONGEST COMPARISON: a perfect lap and a disturbed lap have the same number of pictures, 448. Difference 22 points, range 20 to 24. Only two of the 50 disturbed copies were not better than the best perfect one.

CORRECTIONS OR A DISTURBED TEACHER? The two are close together here. We do not choose a winner.

THE EXERCISE uses one fixed lap, which is a weak one: 52 of 100. Its results come at the end of the lecture.

THE SAME IN A STUDY OF 2011: in a racing game the copy did not become better with more laps of the teacher, because the laps were all similar. With DAgger it learned to stay on the track (Ross and others).`,
  );
  {
    const q = (n) => NUM.copies[n];
    D.txt(s, 'Exams on the road (%)', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
    ranges(
      s,
      [
        ['1 perfect lap', q('lap/0'), X.A, '72'],
        ['3 perfect laps', q('laps3/0'), X.A, '71'],
        ['1 lap, 1 round of corrections', q('rounds/1'), X.T, '95'],
        ['1 lap, 3 rounds', q('rounds/3'), X.T, '95'],
        ['1 disturbed lap', q('wobble/0'), X.S, '94'],
      ],
      5.7,
      1.95,
      7.03,
      { label: 2.75, right: 0.7, step: 0.67 },
    );
  }
  cap(s, 'Bar: average of 30 or 50 copies. Black line: from the worst to the best copy.', 5.7, 5.35, 7.03, 0.35);
  key(s, 'One perfect or one disturbed lap, **448 pictures each: 72 or 94.**', 5.7, 5.75, 7.03, 0.72);
  src(s, SIM1, 5.7, 6.55, 7.03);

  // animation made by D2/D2_part2_animations_2d.py, part "brake"
  s = D.slide(
    'Text left',
    'The right action for the wrong reason',
    [
      'Imagine a camera in a car. It sees the road and the dashboard. When the teacher brakes, a small light goes on.',
      'The copy finds a very good rule: “If the light is on, brake.” It fits nearly every recorded picture.',
      'On the road the light goes on only **after** braking. So the copy never begins to brake.',
      'The copy has confused cause and effect. This is called **causal confusion**.',
    ],
    `THE BRAKE LIGHT (3 min)
SOURCE: P. de Haan, D. Jayaraman, S. Levine, "Causal confusion in imitation learning", 2019. The light on the dashboard is their example for thinking, not a test on a road; the drawing is ours.

Tell it as a riddle. Ask: "What did the copy learn?" Let the students find it before you show the second half of the film.

MEASURED RESULTS exist for another extra input, the history of the car's own path. The study quotes a team that trained driving in a video game with and without it (Wang and others, 2019). With the history the network fitted the recordings better, and the driving was worse: 6.5 against 3.4 collisions for every 100 metres. More in D2.G19.

THE SAME WITH PEOPLE: a child sees that people open umbrellas and that it rains. Does the umbrella make the rain?

WHY DOES THE TEST ON RECORDINGS NOT SHOW IT? In the recordings the light and the braking always come together. Only when the copy itself must decide does the difference appear.`,
  );
  await fig(s, G + P + 'topic3_brake.gif', 'Animation: in the recording the teacher brakes and a light goes on; later the copy sees an obstacle, waits for the light and does not brake', {
    cap: 'A thought experiment from the study. The drawing is ours.',
    key: 'Good results on recordings do not show **why** a copy acts.',
    src: `Example: ${cites('dehaan2019')}`,
  });
  D.deeper(s, 'D2.G19', 'Copycats and shortcuts');

  s = D.slide(
    'Title only',
    'More copies with a wrong reason',
    null,
    `MORE EXAMPLES (3 min)
Cover the second column. Read the first one and ask: "Which rule could the copy find?"

THE LAST COMMAND: we give the copy its own last steering as an additional input. It sounds useful. But at 20 decisions per second the best guess for the next command is "the same as before". This copy drives straight on into every curve. People call it a copycat.

THE AFTERNOON LIGHT: all demonstrations were recorded between two and four o'clock, always with the same shadow. In the morning the shadow is missing.

THE HAND IN THE PICTURE: while recording, the hand of a person puts the cup down and moves away. The copy learns: when the hand is gone, start. Later no hand comes.

The second and the third row are our own examples for thinking; the first one is described in studies (D2.G19).

WHAT HELPS: leave out inputs that contain the answer. Change everything that must not matter. Let the copy act and correct it. And test with the robot, not with recordings.`,
  );
  D.table(
    s,
    [
      ['What the copy sees', 'The rule that it may find', 'On the robot'],
      ['the road **and its own last command**', '“the same again”', 'reacts late in every curve'],
      ['the table, **always in the afternoon light**', '“if the shadow is there, grasp”', 'waits for the shadow'],
      ['the cup **and the hand that puts it down**', '“if the hand goes away, start”', 'waits for a hand'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.0, 3.8, 3.33], fs: 18.5, rowH: [0.52, 0.82, 0.82, 0.82] },
  );
  cards(
    s,
    [
      ['Leave it out', 'Does the copy need this input?', X.S],
      ['Change it', 'Other light, background, people', X.T],
      ['Test the robot', 'Recordings are not enough', X.A],
    ],
    0.6,
    4.7,
    12.13,
    1.25,
    { gap: 0.18, f1: 19, f2: 17 },
  );
  src(s, `First row: ${cites('dehaan2019')}, and D2.G19. Other rows: our examples`, 0.6, 6.2);
  D.deeper(s, 'D2.G19', 'Copycats and shortcuts');

  s = D.slide(
    'Title only',
    'The same problem since 1988',
    null,
    `HISTORY (3 min)
1988: D. Pomerleau, ALVINN. A van of Carnegie Mellon University follows a road. The input: a camera picture with 30 x 32 pixels and a small picture of a range finder. It learned from 1,200 road pictures that a computer had drawn.
1991: the same author lets the network learn while a person drives. The person drives too well: the van is always in the middle. So every picture is also moved to the side by calculation, with the matching steering. This is the third way to show the way back.
2011: DAgger (Ross, Gordon, Bagnell).
2016: M. Bojarski and others (NVIDIA). Three cameras; the pictures of the cameras at the sides get a corrected steering. 72 hours of driving. On a typical drive between two towns in New Jersey the car steered by itself for about 98 percent of the time. Lane changes and turns into another road are not counted. "By itself" means the steering only; a person could take over.
2023: ACT and Diffusion Policy for robot arms (next topic).

THE COMMON POINT: in each case somebody noticed that perfect driving is not enough as a lesson.

Ask: "How would you move a camera picture to the side in our exercise?" Move the 16 pixels by one or two places and add a little steering. Try it.`,
  );
  {
    const L = [
      ['1988', 'A van learns from pictures that a computer has drawn', X.S],
      ['1991', 'It learns from a person at the wheel. Every picture is also **moved to the side**', X.T],
      ['2011', 'DAgger: the copy drives, the **teacher comments**', X.A],
      ['2016', 'Three cameras: the ones **at the sides** show the way back', X.T],
      ['2023', 'Robot arms learn with **pieces of movement**', X.S],
    ];
    D.line(s, 0.9, 2.05, 12.43, 2.05, { w: 4, color: 'C9CFD6' });
    L.forEach((r, i) => {
      const x = 0.6 + i * 2.46;
      D.dot(s, x + 0.95, 1.8, 0.5, r[2], '');
      D.txt(s, r[0], { x, y: 1.25, w: 2.3, h: 0.45, fontSize: 21, bold: true, align: 'center', color: r[2] });
      D.card(s, x, 2.55, 2.3, 2.25);
      D.txt(s, r[1], { x: x + 0.15, y: 2.62, w: 2.02, h: 2.1, fontSize: 17, valign: 'middle', align: 'center' });
    });
  }
  key(s, 'Perfect driving is not enough as a lesson. In 1991, 2011 and 2016 people found the same answer in different forms: add **the way back**.', 0.6, 5.1, 12.13, 1.0, 19);
  src(s, cites('pomerleau1988', 'pomerleau1991', 'ross2011', 'bojarski2016', 'zhao2023'), 0.6, 6.35);

  s = D.slide(
    'Title only',
    'Copying or trying?',
    null,
    `COMPARISON (3 min)
"Trying" is the topic of part 1: the robot gets a number after every step, the reward, and looks for the way itself.

Let the students decide for three projects:
- A drone that shall fly through a window: a good simulator exists, a crash is expensive. Trying, in simulation.
- A kitchen arm that puts wet plates into a machine: no good simulator, but people can show it. Copying.
- A robot that plugs in a cable, faster than a person: copy first, then improve by trying.

THE LAST ROW is a common recipe. In the study HIL-SERL (J. Luo and others, 2025) real arms got demonstrations, corrections by a person and rewards. The same tasks were also tested with imitation and corrections by a person, but without trying (HG-DAgger, in two tasks plain copying): on average 49.7 percent success. With trying: 100 of 100 in nearly all tasks, and faster movements. Most tasks had 100 tests, one of them only 10.

The table shows tendencies. There are exceptions for every line.`,
  );
  D.table(
    s,
    [
      ['', 'Copying', 'Trying (part 1)'],
      ['**Needs**', 'a person who can show it', 'a reward and very many tries'],
      ['**Practice of the robot**', 'none, or little', 'hours to years, usually simulated'],
      ['**How good can it get?**', 'about as good as the teacher', 'sometimes better than people'],
      ['**Typical failure**', 'a situation that nobody has shown', 'a loophole in the reward'],
      ['**Good for**', 'hands, kitchens, laboratories', 'legs, drones, games'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 4.5, 4.53], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, '**Both together:** first copy a person, then improve by trying. In one study with real arms imitation, mostly with corrections by a person, reached 49.7% on average. With trying, nearly every task reached 100%.', 0.6, 5.4, 12.13, 1.05, 17.5);
  src(s, `${cites('luo2025')}. ${AUTH}`, 0.6, 6.6);
  D.deeper(s, 'D2.G16', 'From movements to a wish');

  // ════════════════ D2.4
  D.section('D2.4 Copying movements of hands', 'D2.4');

  // animation made by D2/D2_part2_opener_animations.py, part "o2"
  s = opener(
    'D2.4',
    'From noise to movement',
    ['Twenty-four times the same question: how do I get around the tree? A network starts with random lines and cleans them, step by step.'],
    'About 57 minutes',
    `TRANSITION (1 min)
This is a real diffusion model, trained for this lecture on 200 examples, walks that a program has drawn. About half of them go left around the tree, half go right. Every line starts as noise. After 50 small steps each line is a clean path. Some pass on the left, some on the right.

Ask: "Where do you know this from?" Many programs that make pictures from text work with the same method. There the result is a picture, here it is a movement.

THE TOPIC: topic D2.3 was about the examples. This one is about the network: what kind of answer should it give? First the problem with averages, then pieces of movement, then diffusion.`,
  );
  await D.fit(s, G + P + 'topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: twenty-four noisy lines become smooth paths on both sides of a tree');

  // animation made by D2/D2_part2_animations_2d.py, part "tree"
  s = D.slide(
    'Text left',
    'Two good ways, and the average is a crash',
    [
      'A program draws 200 walks around a tree. About half of them go left, the others right.',
      'A usual network learns the answer with the smallest average error. Between left and right, this is the **middle**. Whoever starts near the centre often walks into the tree, although every example was right.',
      'Another network has learned that there are two good answers. It **chooses** one of them.',
      'This happens often: you can take a cup by the handle or from above.',
    ],
    `THE AVERAGE PROBLEM (4 min)
Do it in the classroom: put a chair in the middle and ask five students to walk past it. Some go left, some right. "What is the average path?" Through the chair.

THE EXPERIMENT: 200 walks around a tree, made by a program, with different starting points. Both networks see the same walks. Left film: a network that gives one answer, trained with the squared error. Right film: a diffusion model, explained later in this topic. The start of a path is known, the way around the tree is the answer.

WHICH AVERAGE? Not one average of all 200 walks. The squared error asks for the average of the walks that begin at the same start. In our program somebody who starts a little to the left also goes left more often. So the average is another one for each start, and near the centre it leads into the tree. Our network does not hit this average exactly, because it has only 200 examples.

BOTH FILMS begin at the same seven starting points, spread evenly. "Hit" means: at the middle of the tree the path is closer than the radius of the tree. This is training number 1 of 20. In this training the network with one answer hits the tree from 36 percent of 200 starting points, the lowest share of all 20.

NAME: data with several good answers are called multimodal. In other papers "multimodal" means "pictures and language". Two different things with one name.

A CONSEQUENCE FOR RECORDING: demonstrations of one person in one style are easier to learn than those of ten people with ten styles (D2.5).`,
  );
  await fig(s, G + P + 'topic4_tree.gif', 'Animation: on the left, paths of a network that averages run into a tree; on the right, paths of a diffusion model pass on both sides', {
    cap: 'The same 200 examples, two kinds of network.',
    key: 'Two correct examples can have a **wrong average**.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Why the middle looks best to the network',
    [
      'Training compares the answer with the teacher. The usual measure is the **squared error**: the difference, multiplied by itself.',
      'From the same start, half of the teachers go left (−0.6), half go right (+0.6).',
      'The middle is always a bit wrong. Each real way is perfect in half of the cases, and very wrong in the other half. On average the middle has the smallest error.',
    ],
    `THE CALCULATION (3 min)
Write it on the board; it is short.

Answer 0: the difference is 0.6 each time, squared 0.36. Average 0.36.
Answer +0.6: the difference is 0 or 1.2, squared 0 or 1.44. Average 0.72.

In general the squared error is smallest at the mean of the answers that the teachers gave in the SAME situation (the conditional mean). Another start has another mean. For a temperature sensor this is exactly what we want. For a movement around an obstacle it can be a crash.

Ask: "What about the absolute difference instead of the square?" Then every answer between the two ways has the same error, 0.6 on average. The network has no reason to choose one of the two good ways.`,
  );
  D.table(
    s,
    [
      ['Answer of the network', 'Teacher went left (−0.6)', 'Teacher went right (+0.6)', 'Average'],
      ['middle: 0', '0.6² = 0.36', '0.6² = 0.36', { t: '0.36, the smallest', color: X.A }],
      ['right: +0.6', '1.2² = 1.44', '0² = 0', '0.72'],
      ['left: −0.6', '0² = 0', '1.2² = 1.44', '0.72'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.7, 1.85, 1.85, 1.63], fs: 16.5, rowH: [0.8, 0.72, 0.72, 0.72] },
  );
  key(s, 'The squared error asks for the **average**. For a temperature this is right. For a way around a tree it is not.', 5.7, 4.75, 7.03, 1.25);

  s = D.slide(
    'Text left',
    'Twenty trainings, the same result',
    [
      'One training can be a lucky one. So we trained both networks 20 times, with other random numbers and new examples.',
      'The network that averages walked into the tree from **52%** of the starting points: 36% in the best training, 69% in the worst.',
      'The diffusion model never hit the tree. About half of its paths passed on the left, like those of the teachers.',
    ],
    `TWENTY TRAININGS (3 min)
How to read the chart: the coloured bar is the average of 20 trainings. The thin black line goes from the smallest to the largest result.

NUMBERS: each training had its own 200 walks as examples. Both networks were tested from the same 200 starting points. Average network: 52.4 percent hit the tree (35.5 to 69.0). Diffusion with 50 steps of cleaning: 0 hits in 20 x 200 = 4,000 walks. Share that passes on the left: 51 percent (43.5 to 62). In the examples: 49.5 percent (43.5 to 59.5).

"Never" means: not in these 4,000 walks. The small network and the simple task are our own; a robot with a camera is harder.

WHY SO MANY TRAININGS? In D2.9 we will see how much a single result can deceive. The same rule holds for our own experiments.`,
  );
  ranges(
    s,
    [
      ['One answer, squared error', NUM.tree.average, X.A, '52%'],
      ['Diffusion, 50 steps', NUM.tree.diffusion, X.T, '0%'],
    ],
    5.7,
    1.95,
    7.03,
    { label: 2.55, right: 0.95, step: 0.75 },
  );
  D.txt(s, 'Walks that hit the tree', { x: 5.7, y: 1.4, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  D.txt(s, 'Diffusion: walks that pass on the left', { x: 5.7, y: 3.65, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [
      ['The teachers', NUM.tree.left_data, X.S, '50%'],
      ['Diffusion, 50 steps', NUM.tree.left, X.T, '51%'],
    ],
    5.7,
    4.2,
    7.03,
    { label: 2.55, right: 0.95, step: 0.75 },
  );
  cap(s, 'Bar: average of 20 trainings. Black line: from the smallest to the largest result.', 5.7, 5.85, 7.03, 0.35);
  src(s, OWN, 5.7, 6.5, 7.03);

  // picture made by D2/D2_part2_animations_2d.py, part "heads"
  s = D.slide(
    'Title only',
    'Three kinds of answers',
    null,
    `THREE KINDS OF ANSWERS (3 min)
The last part of a network, the one that gives the answer, is called its head. The part in front of it, which looks at the picture, can be the same.

ONE NUMBER: the simplest. It gives the average of the teachers for this picture.
POINTS FOR EACH BOX: divide the possible answers into boxes, for example 256. The network gives points for each box, and we draw one box by chance, boxes with many points more often. Language models work in this way: their boxes are pieces of words. For movements the boxes are a little coarse, and every joint needs its own ones.
FROM NOISE TO AN ANSWER: start with a random number and move it, step by step, to a place where teachers have been. Different starts lead to different answers. This is the idea of diffusion.

The bars and the lines are drawn as an example, not measured.

Ask: "Which of the three is enough for a car that follows a line?" The first one: there is only one good answer.`,
  );
  await D.fit(s, A + P + 'topic4_heads.png', 0.6, 1.3, 12.13, 3.92, 'Three drawings: one number gives the average and points at the tree; points for boxes show two groups of good boxes; many noise points are moved to the left or to the right of the tree');
  cards(
    s,
    [
      ['Gives the average', 'Fast and simple. Good if there is one good way.', X.A],
      ['Draws a box by chance', 'Knows several ways. Language models answer like this.', X.T],
      ['Cleans a random start', 'Knows several ways and gives exact numbers. Needs many steps.', X.S],
    ],
    0.6,
    5.35,
    12.13,
    1.3,
    { gap: 0.18, f1: 17, f2: 15 },
  );

  // animation made by D2/D2_part2_animations_2d.py, part "chunk"
  s = D.slide(
    'Text left',
    'Not one command: a piece of movement',
    [
      'You do not decide 50 times per second how to move your hand. You decide once: “take the cup”.',
      'A network can do the same. It gets one picture and answers with the next **100 commands**. This is an **action chunk**, a piece of movement.',
      'Fewer decisions can mean fewer mistakes, if each piece is good.',
      'The network may also answer at every moment and average all its opinions about **now**. This makes the movement smoother.',
    ],
    `ACTION CHUNKS (4 min)
The idea in this form: T. Zhao and others, 2023. The network is called ACT, action chunking with transformers. The robot is ALOHA; the two arms of the first slide are of the same kind.

THE FILM: each row is the answer to one picture, here eight commands for the next eight moments. The black frame is "now". Below: the average of all opinions about now. In the study the oldest opinion has the largest weight (D2.G17).

THE CARDS: 100 commands at 50 per second are 2 seconds. One answer took about 0.01 s on their graphics card.

CONNECTION to "Small mistakes multiply": ten decisions of one second instead of 200 single ones. 0.99 multiplied ten times by itself is 0.90, not 0.13. This is right only if a whole piece is as reliable as one command was. If each of its 20 commands had its own risk of 1 percent, nothing would be won.

Ask: "What is the disadvantage?" Somebody moves the cup during these two seconds. We measure this on one of the next slides.`,
  );
  await fig(s, G + P + 'topic4_chunk.gif', 'Animation: every new picture gives a row of eight future commands; all opinions about the present moment are averaged');
  [
    ['100', 'commands for one picture', X.T],
    ['2 s', 'of movement, 50 per second', X.S],
    ['0.01 s', 'for one answer of the network', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 2.39, 5.15, 2.25, r[0], r[1], r[2], 1.3));
  src(s, `Numbers: ${cites('zhao2023')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G17', 'Action chunks in detail');

  s = D.slide(
    'Text left',
    'Pieces helped two arms a lot',
    [
      'The team behind this idea compared different lengths in a simulator. Two arms pass a cube from one to the other, or put a peg into a tube.',
      'With single commands almost nothing worked. With pieces of 100 commands it was nearly one half.',
      'With still longer pieces the result fell again a little. A robot that does not look for four or eight seconds cannot correct itself.',
    ],
    `THE STUDY (3 min)
SOURCE: T. Zhao and others, 2023, figure about the length of the pieces. The numbers are the average of four settings: two simulated tasks, each with demonstrations from a program and from people. For each setting three trainings with 50 tests each.

1 command: 1 percent. 100 commands: 44 percent. For 200 and 400 commands the curve is a little lower.

WHY DO PIECES HELP SO MUCH? The authors name two reasons. First, fewer decisions, so mistakes multiply less. Second, pauses: in many demonstrations the person waits for a moment. During a pause all pictures look the same, and in most of them the right single command is "do not move". We test the second reason on the next slide but one.

The chart is drawn by us from the two numbers in the text of the paper.`,
  );
  bar(s, ['1 command', '100 commands'], [1, 44], [H.HX.a, H.HX.t], 5.7, 1.4, 7.03, 3.3, 'Successful tests in the simulator (%), by the length of a piece', 'Bar chart: 1 percent success with single commands, 44 percent with pieces of 100 commands', { max: 54, gap: 60 });
  key(s, ['Average of four settings: two tasks, each one with examples from people and from a program. Three trainings each, 50 tests for each training.'], 5.7, 4.9, 7.03, 1.35, 17);
  src(s, `${cites('zhao2023')}. ${AUTH}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'How long may the robot not look?',
    [
      'During a piece the robot does not look. We tested this with our car: it takes a picture, drives a piece, and looks again.',
      'A quarter of a second without looking does almost no harm. With half a second and pushes, **half of the cars** leave the road. With three quarters of a second nearly all do.',
      'In half a second the car moves 30 cm. The road is only 34 cm wide.',
    ],
    `THE LENGTH OF A PIECE (4 min)
OWN SIMULATION, a simple calculation of the same road, without Webots: 50 copies, 100 drives of ten seconds each. Every copy has learned from six disturbed laps, so it knows the way back. The answer is the piece of steering that followed the most similar picture.

With three pushes, average of 50 copies: 0.05 s 100 percent; 0.25 s 99 (lowest copy 93); 0.5 s 48 (23 to 69); 0.75 s 5; 1 s 1.
Without pushes: 100; 100; 95 (77 to 100); 19; 1.

The pushes come at any moment of a piece, by chance. If they always came just before a new look, the result would be too good: 80 instead of 48 percent for half a second.

Without pushes three quarters of a second is too long, too: the road has curves.

A COMPROMISE in practice: calculate a piece of 16 or 50 commands, but use only the first ones, then look again. (The name for this is receding horizon.) The next piece can be calculated while the robot still executes the last one.

Ask: "Which length would you choose for a robot that pours water? For one that catches a ball?"`,
  );
  bar(
    s,
    ['0.05 s', '0.25 s', '0.5 s', '0.75 s', '1 s'],
    [
      ['without pushes', [1, 5, 10, 15, 20].map((k) => Math.round(NUM.pieces.calm[k].mean))],
      ['with three pushes', [1, 5, 10, 15, 20].map((k) => Math.round(NUM.pieces.push[k].mean))],
    ],
    [H.HX.s, H.HX.a],
    5.7,
    1.35,
    7.03,
    3.95,
    'Drives that stay on the road (%), by the length of a piece',
    'Bar chart, without and with pushes: 0.05 s 100 and 100, 0.25 s 100 and 99, 0.5 s 95 and 48, 0.75 s 19 and 5, 1 s 1 and 1 percent',
    { dir: 'col', max: 116, gap: 45, vf: 14 },
  );
  key(s, 'The faster the world changes, the shorter the piece.', 5.7, 5.45, 7.03, 0.85);
  src(s, `${OWN} Average of 50 copies, simple simulation.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'A pause that belongs to the task',
    [
      'Imagine a gripper that closes around a cup. For 0.4 seconds the arm must wait. In the pictures nothing changes. We tested this with a simulated hand.',
      'A copy with single commands sees the same picture again and again. It often waits too long, or it leaves too early.',
      'A long piece contains the **end** of the pause. With 1.5 seconds nearly every try was good.',
    ],
    `THE PAUSE (4 min)
OWN SIMULATION: a hand moves to a cup, must stay there for 0.4 s (then the gripper is closed), and lifts it. Only the movement of the hand is simulated, no gripper and no cup. The copy sees only the place of the hand, with a little noise. 60 demonstrations, 50 copies, 200 tests each. A try is good if the hand stays at the cup for at least 0.4 s without a break and is up after 5 s.

RESULTS, average (lowest to highest copy): single commands of 0.05 s 52 percent (0.5 to 97); 0.25 s 51 (36 to 69); 0.5 s 78 (68 to 88); 1 s 85 (75 to 100); 1.5 s 99.7 (94 to 100).

LOOK AT THE FIRST BAR: the average is 52, but one copy has nearly 0 and another 97. With single commands the result differs a lot from training to training.

WHY CAN THE HAND NOT KNOW? The picture at the beginning and at the end of the pause is the same. The hand would need a memory, or a clock, or a sensor in the gripper. A long piece is a simple kind of memory.

Not every pause is good: the pause at the very start of a recording is a problem (D2.5).`,
  );
  D.txt(s, 'Good tries (%), by the length of a piece', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [
      ['0.05 s', NUM.pieces.pause[1], X.A, '52'],
      ['0.25 s', NUM.pieces.pause[5], X.A, '51'],
      ['0.5 s', NUM.pieces.pause[10], X.P, '78'],
      ['1 s', NUM.pieces.pause[20], X.T, '85'],
      ['1.5 s', NUM.pieces.pause[30], X.T, '99.7'],
    ],
    5.7,
    1.95,
    7.03,
    { label: 0.95, right: 0.85, step: 0.58 },
  );
  cap(s, 'Bar: average of 50 copies. Black line: from the worst to the best copy.', 5.7, 4.95, 7.03, 0.35);
  key(s, 'With single commands one copy fails nearly always, another one hardly ever.', 5.7, 5.4, 7.03, 0.95, 17);
  src(s, `${OWN} Simple simulation of a hand.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G17', 'Why the pause is hard');

  s = D.slide(
    'Text left',
    'Fifty demonstrations, two low-cost arms',
    [
      'With pieces of movement, two arms learned fine work on a real table: put a battery into a remote control, put a shoe on a foot, open a small cup.',
      'For most tasks a person showed it **50 times**. The network has 80 million weights and learned for about 5 hours on one graphics card.',
      'The last bar is a black strip that must go through a small loop. The cameras hardly saw it against the black background.',
      'A network cannot repair what the camera does not see.',
    ],
    `ACT IN NUMBERS (3 min)
SOURCE: T. Zhao and others, 2023. Real robot, results of the authors. 25 tests for each task, one training. 50 demonstrations for each task, 100 for the strip.

25 tests: 96 percent means 24 of 25. The range in which the true rate probably is goes from about 80 to 99 percent. We come back to this in D2.9.

WHY IT MADE AN IMPRESSION in 2023: many people believed that such fine work needs expensive arms, force sensors and exact models. Here arms with a lot of play did it, because the robot always looks and corrects, like a person with thick gloves.

HOW DOES THE NETWORK LOOK? Four cameras go through a picture network. A transformer combines the pictures with the joint angles and gives 100 x 14 numbers: 100 moments, 14 motors.

Ask: "Why are 50 demonstrations enough here?" One task, one table, one light, one shoe. Move the table, and it can fail. General robots are lecture D3.`,
  );
  bar(
    s,
    ['Battery into a remote', 'Shoe on a foot', 'Slide a zip bag open', 'Open a small cup', 'Tear and hang a tape', 'Strip through a loop'],
    [96, 92, 88, 84, 64, 20],
    [H.HX.t],
    5.7,
    1.35,
    7.03,
    3.75,
    'Successful tests on the real robot (%), 25 tests each',
    'Bar chart: battery 96, shoe 92, zip bag 88, cup 84, tape 64, strip 20 percent',
    { max: 116 },
  );
  [
    ['50', 'demonstrations for most tasks', X.S],
    ['25', 'tests for each task', X.T],
    ['5 h', 'of training on one graphics card', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 2.39, 5.15, 2.25, r[0], r[1], r[2], 1.3));
  src(s, `${cites('zhao2023')}. ${AUTH}`, 5.7, 6.55, 7.03);

  // animation made by D2/D2_part2_animations_2d.py, part "denoise"
  s = D.slide(
    'Text left',
    'Cleaning noise, step by step',
    [
      'How can a network choose, and not average? The idea comes from programs that make pictures.',
      'Start with a random movement, a scribble. Ask the network: “Which part of this is noise?” Take a little of it away. Ask again. After some dozen steps a clean movement remains.',
      'Chance decides whether it goes left or right.',
      'This method is called **diffusion**.',
    ],
    `DIFFUSION (4 min)
THE FILM: our own model. 24 different scribbles, the same start and the same end. Violet will pass on the left, orange on the right. Ask the students to follow one line: "At which step do you know on which side it will pass?"

IN A ROBOT: the network also gets the camera picture and the joint angles. The "line" is a piece of movement, an action chunk again, for example 16 moments for each joint. While the robot executes the first 8, the next piece is cleaned. This is the Diffusion Policy of C. Chi and others, 2023.

ACT also has a random part, but it is switched off when the robot works. There it gives one answer for one picture (D2.G17).

THE WORD comes from physics: a drop of ink spreads in water until everything is evenly grey. Adding noise is like this. The network learns the way back.`,
  );
  await fig(s, G + P + 'topic4_denoise.gif', 'Animation: twenty-four random scribbles become smooth paths around a tree in 50 steps', {
    cap: 'Our own model: 24 scribbles with the same start and the same end.',
    key: 'The same question can get **different good answers**. None of the 24 goes through the tree.',
    src: OWN,
  });
  D.deeper(s, 'D2.G18', 'Diffusion policy in detail');

  s = D.slide(
    'Text left',
    'How does a network learn to clean?',
    [
      'It is ordinary learning from examples:',
      '**1.** Take a movement of the teacher.',
      '**2.** Add noise, sometimes a little, sometimes a lot. We know exactly what we have added.',
      '**3.** The network gets the noisy movement, the camera picture, and how much noise there is.',
      '**4.** It must guess the noise. We compare, and correct the weights.',
      'The right answer is always known, because we made the noise ourselves.',
    ],
    `TRAINING (3 min)
Follow the arrows: teacher and noise are mixed. The network sees the mixture, the camera picture and a number that says how much noise is in the mixture. Without this number it would not know whether to take away a little or a lot. Its guess is compared with the noise that we have added.

ASK the critical question: "On the slide 'Why the middle looks best to the network' the squared error gave the middle. We use the squared error again. Why does it not give the middle here?" The answer: with much noise the best guess really is something between the two ways. But then the path is moved only a little, and the question is asked again. Now the path is a bit closer to one side, and the best guess for this place points to that side.

OUR MODEL: 200 examples, two layers with 256 neurons, 20,000 steps of training: a few minutes on an ordinary computer. The program has about 60 lines.

FLOW MATCHING is a younger relative of this method and is used in several of the large models of lecture D3. There the way from noise to movement is a straight line in the training.`,
  );
  {
    box(s, 'Teacher', 'a clean movement', 5.7, 1.75, 2.05, 1.0, X.S, { fs2: 14 });
    box(s, 'Noise', 'made by us', 5.7, 3.2, 2.05, 1.0, X.A, { fs2: 14 });
    box(s, 'Mixture', 'a noisy movement', 8.2, 2.75, 2.05, 1.0, X.G, { fs2: 14 });
    box(s, 'Network', 'guesses the noise', 10.68, 2.75, 2.05, 1.0, X.T, { fs2: 14 });
    box(s, 'Camera picture', 'what the robot sees', 10.68, 1.35, 2.05, 0.85, X.S, { fs: 15, fs2: 14 });
    box(s, 'Noise level', 'a little or a lot?', 8.2, 1.35, 2.05, 0.85, X.G, { fs: 15, fs2: 14 });
    D.line(s, 9.9, 2.25, 10.8, 2.71, { arrow: true, w: 3 });
    box(s, 'Compare', 'How wrong was the guess?', 8.2, 4.55, 4.53, 0.9, X.DK, { fs2: 14 });
    D.line(s, 7.8, 2.4, 8.15, 2.9, { arrow: true, w: 3 });
    D.line(s, 7.8, 3.65, 8.15, 3.45, { arrow: true, w: 3 });
    D.line(s, 10.3, 3.25, 10.63, 3.25, { arrow: true, w: 3 });
    D.line(s, 11.7, 2.25, 11.7, 2.7, { arrow: true, w: 3 });
    D.line(s, 11.7, 3.8, 11.7, 4.5, { arrow: true, w: 3 });
    D.line(s, 6.72, 4.25, 6.72, 5.0, { w: 3, color: X.A });
    D.line(s, 6.72, 5.0, 8.15, 5.0, { arrow: true, w: 3, color: X.A });
    key(s, 'If a network can recognise the noise, it can take it away.', 5.7, 5.7, 7.03, 0.8);
  }

  // equation D2_part2_eq_add, picture made by D2/D2_part2_animations_2d.py, part "noise"
  s = D.slide(
    'Title only',
    'A little noise, or a lot of it',
    null,
    `THE MIXTURE (3 min)
Read the formula aloud. The number a says how much of the movement is left. a = 1: no noise at all. a close to 0: nearly only noise.

WHY THE SQUARE ROOTS? With them the size of the mixture stays about the same for every a, if the movements are scaled so that their values also have a spread of about 1. The squares of the two factors add up to 1: a + (1 - a) = 1.

THE FOUR PICTURES: the same walks of the teachers with more and more noise. The share in the corner is the factor in front of the movement, the root of a. After 50 steps only 9 percent are left, and nobody can see any more who went left. So the robot can start with pure noise.

DURING THE TRAINING the program takes a random step between 1 and 50 for each example. On the robot the way goes backwards, from right to left in the pictures.

Next: 50 steps need time. How many are necessary?`,
  );
  await D.fit(s, A + P + 'G18_noise.png', 0.6, 1.3, 12.13, 2.75, 'Four drawings of the same walks around a tree: without noise, and after 6, 16 and 50 steps of added noise; at the end nothing of the two ways can be seen');
  D.card(s, 0.6, 4.25, 12.13, 0.95);
  D.eq(s, P + 'eq_add', 0.85, 4.25, { fs: 24, w: 11.6, h: 0.95 });
  cards(
    s,
    [
      ['a close to 1', 'Almost only the movement', X.S],
      ['a close to 0', 'Almost only noise. The robot starts here', X.A],
      ['In the training', 'a is chosen by chance', X.T],
    ],
    0.6,
    5.35,
    12.13,
    1.15,
    { f1: 17, f2: 16 },
  );
  D.deeper(s, 'D2.G18', 'The formulas');

  s = D.slide(
    'Text left',
    'Fifty steps take time',
    [
      'Every step of cleaning is a full run through the network. So people take **larger steps**, and fewer of them.',
      'With one or two steps, half of the walks hit the tree. With 5 steps it is about 1 in 20, with 20 steps less than 1 in 100.',
      'The original Diffusion Policy was trained with 100 steps and used **10** on the robot. One answer took 0.1 seconds.',
    ],
    `STEPS AGAINST TIME (3 min)
OWN CALCULATION: 20 trained models, 200 walks each. The method with larger steps is called DDIM (D2.G18). Walks that hit the tree, average (lowest to highest training): 1 step 49 percent (21 to 71); 2 steps 50 (26 to 72); 3 steps 18 (12 to 30); 5 steps 5.5 (1.5 to 8); 10 steps 1.6 (0.5 to 4); 20 steps 0.7 (0 to 1.5).

WHY IS ONE STEP SO BAD? The network has only one chance to answer. The start is nearly pure noise and says almost nothing about the way. So the best single answer is close to the average of all ways, as in the network at the beginning of this topic: 52 percent there, 49 percent here.

THE ROBOT: 0.1 s on a graphics card RTX 3080 (Chi and others, 2023). For a car 0.1 s is long. For a hand it is acceptable, because it is still executing the last piece.

A CAMERA with 30 pictures per second gives three pictures while the network thinks once. Two of them are never used. The picture is old when the answer comes (lecture A3).`,
  );
  D.txt(s, 'Walks that hit the tree (%), by the number of steps', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [
      ['1 step', NUM.tree.few[1], X.A, '49'],
      ['2 steps', NUM.tree.few[2], X.A, '50'],
      ['3 steps', NUM.tree.few[3], X.P, '18'],
      ['5 steps', NUM.tree.few[5], X.T, '5.5'],
      ['10 steps', NUM.tree.few[10], X.T, '1.6'],
      ['20 steps', NUM.tree.few[20], X.OK, '0.7'],
    ],
    5.7,
    1.9,
    7.03,
    { label: 1.15, right: 0.8, step: 0.55 },
  );
  cap(s, 'Bar: average of 20 trainings. Black line: from the smallest to the largest result.', 5.7, 5.25, 7.03, 0.35);
  key(s, 'One large step gives **almost the average** again.', 5.7, 5.65, 7.03, 0.7);
  src(s, `Chart: own calculation. Steps and time on the robot: ${cites('chi2023')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G18', 'Fewer steps');

  s = D.slide(
    'Text left',
    'What did the original study find?',
    [
      'The Diffusion Policy was tested on 15 tasks from four earlier collections: pushing, stacking, spreading a sauce, setting up a kitchen.',
      'On average it was **46.9%** better than the best earlier method, compared in relation to that method.',
      'Executing 8 of the 16 planned commands, and then looking again, was best in most tasks.',
    ],
    `DIFFUSION POLICY (3 min)
SOURCE: C. Chi and others, 2023. 15 tasks from four benchmarks, simulated and real. "46.9 percent" is a relative improvement: an old success of 50 percent and a new one of 73.5 percent would be 47 percent better. Results of the authors.

THE PIECE: the network plans 16 commands. The robot executes 8, then a new piece comes. If the robot executes only 1, the movement becomes restless; if it executes all, it reacts late. It is the same compromise as in our two tests.

ANOTHER RESULT of the study: with diffusion, commands that say WHERE the hand should be worked better than commands that say how FAST it should move. For the older methods in their comparison it was the other way round. See D2.G21.

LINK: LeRobot, an open library, contains ACT, Diffusion Policy and several large models with the same commands for recording, training and running. State of December 2026: version 0.7.1.`,
  );
  {
    D.txt(s, 'One piece of movement in this study', { x: 5.7, y: 1.4, w: 7.03, h: 0.4, fontSize: 17, bold: true });
    for (let i = 0; i < 16; i++) {
      s.addShape(S.roundRect, { x: 5.7 + i * 0.44, y: 1.95, w: 0.4, h: 0.75, rectRadius: 0.04, fill: { color: i < 8 ? X.A : 'D9D5F0' }, line: { type: 'none' }, objectName: 'command ' + (i + 1) });
      D.txt(s, String(i + 1), { x: 5.7 + i * 0.44, y: 1.95, w: 0.4, h: 0.75, fontSize: 14, bold: true, align: 'center', valign: 'middle', color: i < 8 ? X.W : X.T });
    }
    D.txt(s, '**executed**, then a new picture', { x: 5.7, y: 2.78, w: 3.5, h: 0.4, fontSize: 16, color: X.A });
    D.txt(s, 'planned, but replaced', { x: 9.22, y: 2.78, w: 3.5, h: 0.4, fontSize: 16, color: X.T });
  }
  [
    ['15', 'tasks', X.S],
    ['+46.9%', 'better than the best earlier method, relative', X.T],
    ['0.1 s', 'for one plan on a graphics card', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 2.39, 3.5, 2.25, r[0], r[1], r[2], 1.55));
  key(s, 'Plan far ahead, execute a short part, look again.', 5.7, 5.3, 7.03, 0.95);
  src(s, `${cites('chi2023')}. ${AUTH}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Which kind of answer for which task?',
    null,
    `CHOICE (3 min)
Read the table from top to bottom: from simple to complicated, from small to large.

MOST SIMILAR PICTURE: for small tasks and for understanding. It can show you why it did something.
ONE ANSWER: good enough if there is one good way. Fast and simple.
ACT: a piece of movement. Good for fine work that one person shows in one style.
DIFFUSION: if people do it in different ways. It needs several steps for each answer.
LARGE ROBOT MODELS (SmolVLA, pi 0.5 and others): lecture D3. They have learned from many other robots before.

HOW TO START in a project: with the simplest one that fits. With an SO-101 arm and one task: ACT. If it does not work, look at the data first.

Ask: "You have 30 demonstrations of one person who presses a doorbell. Which one do you take?" One answer, or ACT.

The recommendations are ours. They follow from the studies and tests of this topic; there is no study that compares all five on all tasks.`,
  );
  D.table(
    s,
    [
      ['Answer of the program', 'Good if ...', 'Weak if ...', 'Example'],
      ['**Most similar picture**', 'the task is small', 'the pictures have many details', 'our car'],
      ['**One answer**', 'there is one good way', 'people do it in different ways', 'follow a line'],
      ['**A piece of movement** (ACT)', 'it is fine work in one style', 'the world changes quickly', 'battery into a remote'],
      ['**Diffusion**', 'there are several good ways', 'the computer is slow', 'push an object into place'],
      ['**Large robot model**', 'the task is given in words', 'it must be small and fast', 'lecture D3'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.6, 3.0, 2.33], fs: 17, rowH: [0.46, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, '**Begin with the simplest one that fits.** If it does not work, look at your recordings first.', 0.6, 5.5, 12.13, 0.95, 19);

  s = D.slide(
    'Text left',
    'How many times must I show it?',
    [
      'In October 2026 one study tested this with a low-cost arm: put a green felt ball into a basket. Each point is the result of 40 tests.',
      '**ACT** starts without any robot experience. With 12 demonstrations it fails, with 100 it is good.',
      '**π0.5** is a large model that has seen many robots before. It is better at the beginning. From 25 demonstrations on, more hardly help it here.',
      '**SmolVLA** is a small model of the same kind.',
    ],
    `HOW MANY DEMONSTRATIONS (3 min)
SOURCE: arXiv 2610.37170, October 2026, a preprint, arm SO-101. Successes in 40 tests with 12, 25, 50, 100, 200 demonstrations:
ACT: 1, 11, 18, 37, 35. pi 0.5: 16, 28, 27, 30, 29. SmolVLA: 2, 4, 21, 14, 15.

WHAT EXACTLY WAS TRAINED: ACT from the beginning; only the part that looks at pictures had seen ordinary photos before (ImageNet). For pi 0.5 the whole part that makes the movements was trained further. Another recipe for the same model, which changes only 0.07 percent of the weights (LoRA), succeeded in only 4 of 110 tests. So "pi 0.5" in the chart means this model with this recipe.

Ask: "Is ACT with 100 demonstrations better than with 200?" 37 against 35 of 40. The data cannot tell the two apart. The authors say: differences below about 25 points are not resolved in their study. The large steps are clear, for example ACT from 1 to 37.

WHAT IT MEANS FOR A PROJECT: plan about 100 demonstrations for one simple task and a new network. In the study one demonstration took 17 seconds. With putting back the ball, 100 of them are one afternoon.

The chart is drawn by us from the numbers of the paper.`,
  );
  curves(
    s,
    ['12', '25', '50', '100', '200'],
    [
      ['ACT', [1, 11, 18, 37, 35], 't'],
      ['π0.5, large model', [16, 28, 27, 30, 29], 's'],
      ['SmolVLA, small model', [2, 4, 21, 14, 15], 'p'],
    ],
    5.7,
    1.35,
    7.03,
    4.1,
    'Successes in 40 tests, by the number of demonstrations',
    'Line chart: successes in 40 tests for 12, 25, 50, 100 and 200 demonstrations: ACT 1, 11, 18, 37, 35; pi 0.5 16, 28, 27, 30, 29; SmolVLA 2, 4, 21, 14, 15',
    { max: 40, unit: 10, xt: 'number of demonstrations' },
  );
  key(s, 'In this study a new network needed about **100** demonstrations.', 5.7, 5.55, 7.03, 0.8);
  src(s, `${cites('cowling2026')}, preprint. ${AUTH}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G20', 'More data, more success?');

  s = D.slide(
    'Text left',
    'What one study can say, and what not',
    [
      'The study says clearly: in this task 12 demonstrations are too few for ACT. 1 of 40 against 37 of 40 is no accident.',
      'It leaves open whether ACT is better than π0.5. With 100 demonstrations it is 37 against 30 of 40. Deal these 67 successes out by chance: in 7% of all deals the difference is as large, or larger.',
      'The authors name these limits themselves. This makes the study useful.',
    ],
    `READING A STUDY (3 min)
WHAT WAS DONE: for ACT and SmolVLA four trainings with other random numbers for each number of demonstrations, ten tests each, together 40. For pi 0.5 three models. One person showed the task, tested it and knew which model was running. The tests were in darker light than the demonstrations. The authors list all of this themselves.

TWO LEVELS OF CHANCE:
1. The test. The team tested twelve models twice on the same ten places. The two results differed by 2 of 10 on average. Nothing had changed.
2. The training. SmolVLA with 50 demonstrations: the four trainings got 3, 9, 3 and 6 of 10 (D2.G24).

THE 7 PERCENT is the p-value; we explain such numbers in D2.9. The authors give p = 0.07, and Fisher's exact test gives 0.066. It belongs to a game: 67 successes and 13 failures are in a bag, and chance deals them out to the two models, 40 each. It is no proof in either direction. It does not show that ACT is better, and it does not show that both are equal.
(For two robots with the same true rate, where the number of successes is not fixed, the answer depends on this rate: a difference of 7 or more appears in 5 percent of the comparisons at a rate of 84 percent, and in 11 percent at 70 percent.)

Ask: "Which sentence may you write in your report?" "In this test ACT with 100 demonstrations had 37 of 40 successes, pi 0.5 had 30 of 40." Not: "ACT is better than pi 0.5."`,
  );
  H.rows(
    s,
    [
      ['One task', 'a felt ball into a basket', X.S],
      ['One arm', 'SO-101, on one table', X.S],
      ['One person', 'showed the task and judged the tests', X.S],
      ['Four trainings', 'for each point, ten tests each', X.A],
      ['Tested twice', 'the same model differs by 2 of 10 on average', X.A],
    ],
    5.7,
    1.4,
    7.03,
    0.72,
    0.13,
    2.1,
    { f1: 17, f2: 16 },
  );
  key(s, 'A result belongs to its test. **Write down both.**', 5.7, 5.7, 7.03, 0.75);
  src(s, `${cites('cowling2026')}, preprint. Four trainings: ACT and SmolVLA`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G24', 'Trainings and tests');

  // ════════════════ D2.5
  D.section('D2.5 Collecting examples', 'D2.5');

  // animation made by D2/D2_part2_title_picture_and_animations_3d.py, part "o3"
  s = opener(
    'D2.5',
    'Collecting examples',
    ['One hand moves the teal arm. The orange arm follows and does the work. Cameras and joint angles are recorded, many times per second.'],
    'About 47 minutes',
    `TRANSITION (1 min)
The two arms are SO-101, an open design that can be printed. You know the pair of leader and follower from lecture B2. (Here it is rendered, with a small delay of the follower.)

THE SITUATION: programs that write text could learn from the texts of the internet. For robots there is no such source. A website with the joint angles and finger forces of a billion people does not exist. Somebody must make the examples.

Ask: "How many hours of film are on the internet?" and "How many of them contain the angle of the elbow?" Hardly any.

THE TOPIC: how to record, what makes a good example, how much data there is, and the people in it.`,
  );
  await D.fit(s, G + P + 'topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a teal leader arm is moved by hand, an orange follower arm copies the movement');

  const ways = async (list, y, h) => {
    for (const [i, c] of list.entries()) {
      const w = 3.93,
        x = 0.6 + i * 4.1;
      D.card(s, x, y, w, h);
      D.dot(s, x + 0.25, y + 0.22, 0.75, c[2], '');
      await D.icon(s, c[1], x + 0.39, y + 0.36, 0.47, 'FFFFFF', c[0]);
      D.txt(s, c[0], { x: x + 1.15, y: y + 0.22, w: w - 1.3, h: 0.75, fontSize: 20, bold: true, valign: 'middle' });
      D.txt(s, c[3], { x: x + 0.25, y: y + 1.15, w: w - 0.45, h: 1.15, fontSize: 17 });
      D.txt(s, ['[[k|+]]  ' + c[4], '[[a|−]]  ' + c[5]], { x: x + 0.25, y: y + 2.35, w: w - 0.45, h: h - 2.45, fontSize: 17, paraSpaceAfter: 8 });
    }
  };
  s = D.slide(
    'Title only',
    'Recording with the robot',
    null,
    `WITH THE ROBOT (3 min)
In all three ways the robot itself does the task while we record. So its cameras and joints see exactly what they will see later.

TWO ARMS, leader and follower: the person moves a small copy of the arm. Same joints, same limits. In the simple version the person does not feel the force at the gripper. ALOHA, SO-101 and many laboratories work in this way. The name is teleoperation.

GLASSES OR JOYSTICK: the position of the hand is measured, and the robot calculates its joint angles (inverse kinematics, lecture A2). It works for robots that do not look like a small copy, for example humanoids. It needs practice, and there is a delay.

GUIDING BY HAND: many arms can be made soft, and the person takes the arm and moves it. The person feels the force. (Lead-through programming, lecture B2.) But hands and arms of the person are in the camera picture, and later they are missing.

Ask: "Which one would you use for a humanoid with two hands?" Glasses.

SAFETY: with two arms, glasses or a joystick the person stays out of reach of the arm that moves. For guiding by hand the maker must have built and tested a function for it, and nobody leads a real arm by hand with a program of their own (A2.4). Low speed, limited force and somebody at the stop button are additional measures. None of them alone is enough (lecture E3).`,
  );
  await ways(
    [
      ['Two arms', md.MdPanTool, X.S, 'A person moves a small copy of the arm. The robot follows.', 'joints and cameras fit exactly', 'the person feels no force'],
      ['Glasses or joystick', md.MdVisibility, X.T, 'The movement of the hand is measured. The robot calculates its joints.', 'works for many kinds of robots', 'needs practice, reacts with a delay'],
      ['Guiding by hand', md.MdBackHand, X.A, 'The arm is made soft. The person takes it and moves it.', 'the person feels the force', 'the person is in the camera picture'],
    ],
    1.35,
    4.05,
  );
  key(s, 'The robot itself does the task. So the recordings **fit the robot exactly**, but they are slow and stay in one place.', 0.6, 5.6, 12.13, 0.95, 18.5);

  s = D.slide(
    'Title only',
    'Recording without the robot',
    null,
    `WITHOUT THE ROBOT (3 min)
GRIPPER IN THE HAND: a real gripper with a handle and a camera. The person takes it into kitchens and shops. The best known design is UMI (C. Chi and others, 2024). In their test with a cup, recording was more than three times faster than with a controlled robot arm, and about half as fast as with the bare hand.

FILMS OF PEOPLE: very many hours exist. But a film does not contain the force or the joint angles, and a human hand is not a gripper. To use films for robots is a large field of research.

SIMULATION: a program makes examples without a person, or people control a simulated robot. The number is limited only by computers. The examples are as good as the simulator (lecture C2).

THE RULE: the further away from the robot, the more examples you can get, and the less exactly each of them fits. The name for this difference is embodiment gap.

Ask: "You want a robot that folds towels in 100 different hotels. How do you record?" The gripper in the hand: the places are different, and nobody has to carry a robot.`,
  );
  await ways(
    [
      ['Gripper in the hand', md.MdBackHand, X.A, 'A gripper with a handle and a camera. It can go everywhere.', 'fast, in real kitchens and shops', 'the robot may not reach every place'],
      ['Films of people', md.MdVideocam, X.INK, 'People at work, for example with a camera on the head.', 'very many hours exist', 'no force, no joint angles, another hand'],
      ['Simulation', md.MdComputer, X.OK, 'A program invents the examples in a simulator.', 'as many as the computers can make', 'only as good as the simulator'],
    ],
    1.35,
    4.05,
  );
  key(s, 'The further away from the robot, the **more** examples you get, and the **less exactly** they fit.', 0.6, 5.6, 12.13, 0.95, 18.5);
  src(s, `Gripper in the hand: for example UMI, ${cites('chi2024')}`, 0.6, 6.62);

  // animation made by D2/D2_part2_animations_2d.py, part "leader"
  s = D.slide(
    'Text left',
    'Store what the person wanted',
    [
      'The follower pushes against a wall and cannot go further. The leader, the arm in the hand of the person, goes a little further.',
      'The difference between the two makes the **force**: the motors pull the follower towards the leader, like a spring.',
      'If you store only where the follower was, the copy touches the wall without pushing.',
    ],
    `IS AND WANTED (3 min)
THE FILM: a drawing. The person moves the teal arm to the right. The orange one stops at the wall. The distance between the two grows, and with it the force.

WHY A FORCE? Each joint of a simple arm has a position controller (lecture A2): motor torque = stiffness x (wanted angle - measured angle). If the follower is blocked, the difference stays, and so does the torque.

EXAMPLE for one joint at rest: stiffness 20 Nm per radian, difference 0.05 radians (3 degrees): 20 x 0.05 = 1 Nm. If the gripper is 25 cm from this joint and pushes at a right angle, this is a force of 4 N. For an arm with several joints the calculation needs the Jacobian (lecture A2).

SO THE DIFFERENCE IS AN ANGLE OR A DISTANCE, not a force. The controller makes a force out of it. Another arm with another stiffness makes another force from the same difference.

WHAT CAN GO WRONG in programs: the two columns are mixed up, or the action is stored one step too late. Play a recording on the robot, slowly and without objects, before you train, with somebody who knows the robot at the stop button. If the replay looks wrong, find the reason first: mixed-up columns, another starting place, a wrong rate.

Ask: "For which tasks does this matter?" Wiping, pressing a button, putting a plug into a socket, holding an egg.`,
  );
  await fig(s, G + P + 'topic5_leader.gif', 'Animation: a person moves the leader arm 17 cm to the right, the follower arm stops at a wall after 11 cm; the difference between the two makes the push', {
    cap: 'A drawing: the person pushes, the follower is stopped by the wall.',
    key: 'The robot sees where the arm **is**. The action is where the person **wanted** it.',
  });
  D.deeper(s, 'D2.G21', 'What is an action?');

  s = D.slide(
    'Text left',
    'What is in ten seconds of showing?',
    [
      'One recording with two arms and four cameras, ten seconds long. Fifty times per second everything is stored.',
      'Nearly all of the data are pictures. The movement itself is tiny.',
      'Every value needs a **time stamp**. If the camera is 0.1 seconds behind the arm, the network learns to act on old pictures.',
      'Store the date, the program version and the success, too.',
    ],
    `ONE RECORDING (3 min)
Calculate with the students: 10 s x 50 per second = 500 moments. x 4 cameras = 2,000 pictures. Each 640 x 480 x 3 bytes = 0.92 MB. Together 1.84 GB. The angles: 500 x 14 numbers x 4 bytes = 28 kB. The pictures are about 66,000 times larger.

AS FILMS: with 2 Mbit per second for each camera: 4 x 10 s x 2 Mbit/s = 80 Mbit = 10 MB. The compression removes fine details. If the task depends on a thin thread, look whether the thread is still visible in the film.

A COMMON FORMAT, LeRobot (version 3 of the format, December 2026): numbers in tables (Parquet files), pictures as MP4 films, and files that describe the whole set. Many recordings share one file.

A MISTAKE THAT HAPPENS EASILY: recorded with 30 moments per second and executed with 50. The robot moves 1.7 times too fast. Store the rate together with the data.`,
  );
  D.table(
    s,
    [
      ['In ten seconds', 'Number', 'Size'],
      ['Moments', '10 s × 50 = 500', ''],
      ['Pictures', '500 × 4 cameras = 2,000', { t: '1.8 GB', color: X.A }],
      ['Joint angles', '500 × 14 = 7,000 numbers', { t: '28 kB', color: X.S }],
      ['Pictures as films', '4 films of ten seconds', 'about 10 MB'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.0, 3.2, 1.83], fs: 17, rowH: [0.48, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.5, 7.03, 1.75);
  D.txt(s, 'One picture: 640 × 480 points, 3 bytes for each point', { x: 5.95, y: 4.58, w: 6.6, h: 0.45, fontSize: 16, color: X.G, valign: 'middle' });
  D.eq(s, P + 'eq_data', 5.95, 5.05, { fs: 21, w: 6.5, h: 1.1 });
  src(s, 'Films calculated with 2 Mbit per second for each camera', 5.7, 6.5, 7.03);

  // picture made by D2/D2_part2_animations_2d.py, part "maps"
  s = D.slide(
    'Title only',
    'Sixty demonstrations, three maps',
    null,
    `VARIETY (4 min)
OUR EXPERIMENT: a simulated table of 56 x 34 cm, a hand that starts at the bottom, a cup. A network learns from 60 demonstrations. Then we put the cup on 384 places of the table. Green: the hand arrives (closer than 2 cm). Black points: the places where the cup stood in the demonstrations.

Ask before you show the numbers: "Which robot is the best one, if we test all three only at the place of the first map?" All of them are perfect there. This is the danger: whoever records at one place and tests at the same place believes that everything is fine.

WHAT TO VARY: place and direction of the object, the object itself, light, background, height of the table, start of the arm. What to keep: the style of the movement.

A RELATED IDEA: in a simulator a program makes the variety (domain randomisation, lecture C2). On a real table a person has to move the cup.

The maps show one training for each kind. The next slide has 40 of them.`,
  );
  D.txt(s, 'A network learns to bring a hand to a cup, each time from **60** demonstrations. Only the places of the cup are different. Green: the hand arrives.', { x: 0.6, y: 1.25, w: 12.13, h: 0.72, fontSize: 18, valign: 'middle' });
  await D.fit(s, A + P + 'topic5_maps.png', 0.9, 2.1, 11.5, 3.75, 'Three maps of a table: with 60 demonstrations at one place 37 percent of the table works, with five places and with sixty places all of it');
  key(s, 'All three robots are perfect at the first place. **A test only there would hide the difference.**', 0.6, 5.98, 12.13, 0.62, 18);
  src(s, OWN, 0.6, 6.66);

  s = D.slide(
    'Text left',
    'How many places are enough?',
    [
      'One map can be a lucky one. So we repeated every experiment 40 times.',
      'Every network gets **60** demonstrations. At **one** place they work on 47% of the table. Divided over **ten** places they work on 99%.',
      'Even 20 demonstrations at 20 places are better than 60 at one place.',
      'This task is easy. A real robot needs more examples, but a large study found the same order.',
    ],
    `PLACES AGAINST REPETITIONS (3 min)
RESULTS, share of the 384 places that work, average of 40 repetitions (lowest to highest). Always 60 demonstrations, divided over random places: 1 place 47 percent (16 to 93); 2 places 70 (24 to 98); 3 places 82 (33 to 100); 5 places 93 (60 to 100); 10 places 99.1 (88 to 100); 20 places 100. "One place" means: within about 1 cm, because nobody puts a cup down exactly. In every repetition the places are drawn again.

FEWER DEMONSTRATIONS, one at each random place: 5 demonstrations 46 percent, 10 demonstrations 89, 20 demonstrations 99.6.

THE PLACE ITSELF MATTERS, TOO: the one place of the first map, near the middle, gives 42 percent on average. The five places of the second map were chosen by us, spread well, and give 99.6. Five random places give 93.

THE LARGE STUDY: F. Lin and others, 2025, with a gripper in the hand, more than 40,000 demonstrations and more than 15,000 tests on real robots. The success in new places grew with the number of places and objects in the training. More demonstrations at the same place helped only up to a point. Their proposal: about 32 places, each with another object, 50 demonstrations each (D2.G20).

Ask: "You have one hour. Do you record 60 times at one place, or do you move the cup after every recording?" Move it.`,
  );
  D.txt(s, 'Always 60 demonstrations: share of the table that works (%)', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [
      ['1 place', NUM.places.k1, X.A, '47'],
      ['3 places', NUM.places.k3, X.S, '82'],
      ['5 places', NUM.places.k5, X.S, '93'],
      ['10 places', NUM.places.k10, X.S, '99'],
      ['20 places', NUM.places.k20, X.OK, '100'],
    ],
    5.7,
    1.95,
    7.03,
    { label: 2.0, right: 0.85, step: 0.62 },
  );
  cap(s, 'Random places. Bar: average of 40 repetitions. Black line: smallest to largest result.', 5.7, 5.05, 7.03, 0.5);
  key(s, '**Move the cup after every recording.**', 5.7, 5.65, 7.03, 0.75);
  src(s, `${OWN} Large study: ${cites('lin2025scaling')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G20', 'More data, more success?');

  // animation made by D2/D2_part2_animations_2d.py, part "idle"
  s = D.slide(
    'Text left',
    'The quiet start of a recording',
    [
      'You press the record button. You look at the arm. You take a breath. Then you begin. The recording now starts with two or three seconds in which nothing happens.',
      'For the network this is a lesson: “In the starting picture, do nothing.”',
      'Later the robot sees the starting picture and does nothing. So the picture does not change, and it does nothing again. It may wait for ever.',
    ],
    `THE QUIET START (3 min)
THE FILM: above, a recording with a quiet start. Below, a robot that has learned from such recordings. It does not move, and therefore it sees the same picture again.

THE LOOP: picture -> do nothing -> the same picture. The robot itself decides what it will see next. This is the same difference from ordinary learning as on the road in D2.3.

DIFFERENCE FROM THE PAUSE AT THE CUP: that pause belongs to the task, and long pieces help. The pause at the start has no meaning. Cut it away.

HOW TO CUT: look for the first moment at which a joint has moved more than a small limit, for example 1 degree, and keep about 0.2 seconds before it. Do not cut pauses in the middle.

Ask: "Is it better to press the button after the movement has begun?" Then the beginning is missing, and the robot does not know how to start.`,
  );
  await fig(s, G + P + 'topic5_idle.gif', 'Animation: a recording begins with a quiet time; later the robot sees the starting picture and stays still again and again', {
    cap: 'A drawing: the recording above, the robot below.',
    key: 'The robot sees the first picture, waits, and sees **the first picture again**.',
  });

  s = D.slide(
    'Text left',
    'What cutting changed in one study',
    [
      'In the study with the felt ball every recording began with a quiet time, in the middle 2.8 seconds long.',
      'The team trained the same kind of diffusion network in two ways: with the original recordings, and with the quiet start **cut away**.',
      'With the original ones the arm hardly ever started. After the cut it did in nine of ten tests, and the successes went from 3% to 33%.',
      'Two limits: the tests were on different days, and two networks trained later did start without the cut. ACT always started.',
    ],
    `CUT OR NOT (3 min)
SOURCE: arXiv 2610.37170, October 2026, a preprint. Diffusion Policy on an SO-101 arm, all numbers of demonstrations together.
Original recordings: the arm never started in 106 of 110 tests, 3 successes in 110.
Quiet start removed: never started in 15 of 150 tests, 49 successes in 150.
The cut had a median of 2.8 seconds and removed 17.4 percent of all pictures.
ACT, trained with the original recordings: 0 of 300 tests without a start.

LIMITS, named by the authors: the two groups were tested on different days. Later, two newly trained models with the original recordings did start in most of their tests. So the effect is large in this study, but it does not always appear.

WHAT TO REMEMBER: look at your recordings before you train. No new network and no new demonstrations were necessary here.

OTHER THINGS TO LOOK FOR: the hand of the person is in the picture and will be missing later. The camera moved between two days. Recordings end before the gripper opens.`,
  );
  bar(
    s,
    ['The arm never started', 'Success'],
    [
      ['original recordings', [96, 3]],
      ['quiet start cut away', [10, 33]],
    ],
    [H.HX.g, H.HX.k],
    5.7,
    1.35,
    7.03,
    3.9,
    'Diffusion network, share of all tests (%)',
    'Bar chart: with the original recordings the arm never started in 96 percent of the tests and succeeded in 3 percent; after the cut 10 and 33 percent',
    { max: 116, gap: 50 },
  );
  key(s, '**Look at your recordings before you train.** Play twenty of them from beginning to end.', 5.7, 5.4, 7.03, 0.95);
  src(s, `${cites('cowling2026')}, preprint. ${AUTH} 110 and 150 tests`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'How much robot data is there?',
    null,
    `DATA SETS (3 min)
State of December 2026, read on the page of each project. One recording is one demonstration of some seconds.

OPEN X-EMBODIMENT is a collection of other data sets. The first version (2023): more than one million recordings, 60 data sets, 22 types of robots. The table of the project now lists 2,419,193 recordings from 72 data sets. Do not combine the large number with the 22 robots: they belong to different versions.
AGIBOT WORLD BETA: 1,003,672 recordings of about 100 robots of one kind.
ROBOMIND: four kinds of robots. DROID: 13 institutions, one kind of arm, 52 buildings. BRIDGEDATA V2: one low-cost arm; 9,731 of its recordings were made by a program and not by a person.

THE LAST COLUMN is the licence: what you may do with the data. BY: you must name the source. NC: not for commercial use. SA: if you change it and pass it on, use the same licence. A collection can contain parts with other conditions, so read the page of each part. (No legal advice; details in D2.G22.)

Ask: "Your start-up wants to train with AgiBot World. May it?" The licence says "non-commercial". So: ask the owner first.`,
  );
  D.table(
    s,
    [
      ['Data set', 'Recordings', 'What is in it', 'Licence'],
      ['**Open X-Embodiment**', '2.4 million', 'a collection of 72 data sets', 'CC BY 4.0, parts may differ'],
      ['**AgiBot World Beta**', '1.0 million', '2,976 hours, 217 tasks', { t: 'CC BY-NC-SA 4.0', color: X.A }],
      ['**RoboMIND**', '107,000', '306 hours, four kinds of robots', 'Apache 2.0'],
      ['**DROID**', '76,000', '350 hours, one arm in 52 buildings', 'CC BY 4.0'],
      ['**BridgeData V2**', '60,000', 'one low-cost arm, 24 places', 'CC BY 4.0'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 1.9, 4.23, 3.0], fs: 17.5, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'Read the **licence** before you train. “NC” means: not for commercial use.', 0.6, 5.5, 12.13, 0.85, 19);
  src(s, `Project pages, December 2026; ${cites('oxe_table', 'agibot2025', 'robomind2025', 'khazatsky2024', 'walke2023')}`, 0.6, 6.52);
  D.deeper(s, 'D2.G22', 'Licences and versions');

  s = D.slide(
    'Text left',
    'Count the hours, too',
    [
      'A million recordings sounds like a lot. But one recording is about eleven seconds long. The million recordings of AgiBot are **2,976 hours**.',
      'A person who works 1,700 hours per year could make them in less than two years.',
      'So people look for other sources. One open collection has 100,405 hours of film from cameras on the heads of factory workers.',
      'An open question of research: how do you turn the film of a human hand into the movement of a robot hand?',
    ],
    `HOURS (3 min)
CALCULATE: AgiBot 2,976 h x 3,600 s / 1,003,672 = 10.7 s for each recording. DROID 350 h / 76,000 = 17 s. RoboMIND 305.5 h / 107,000 = 10 s. 2,976 h / 1,700 h per year = 1.75 years.

FILMS FROM THE HEAD: Ego4D 3,670 hours of daily life, from many countries. Egocentric-100K 100,405 hours, about two million clips, from factories, without sound; the page states the licence Apache 2.0 and asks for contact data before the download.

WHAT IS MISSING in the films: the force, the joint angles, and what the person wanted.

Ask: "Are a million recordings of other robots as useful as a million of your own robot?" No: other arms, other cameras, other tables. But they help at the beginning. The large models of lecture D3 are trained with them first. Then you add some dozen recordings of your own.

The bars show thousands of hours. Two bars are robots, two are films of people.`,
  );
  bar(
    s,
    ['DROID (robot)', 'AgiBot World Beta (robots)', 'Ego4D (films, daily life)', 'Egocentric-100K (films, factories)'],
    [0.35, 2.976, 3.67, 100.405],
    [H.HX.s],
    5.7,
    1.35,
    7.03,
    3.9,
    'Hours of recording, in thousands',
    'Bar chart in thousands of hours: DROID 0.35, AgiBot World Beta 3.0, Ego4D 3.7, Egocentric-100K 100.4',
    { max: 122, fmt: '0.0', lf: 14 },
  );
  key(s, 'Many hours of film exist, but **without forces and joint angles**.', 5.7, 5.4, 7.03, 0.9);
  src(s, `Project pages, December 2026; survey: ${cites('ye2026')}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'A good day of recording: before and during',
    null,
    `CHECKLIST, FIRST PART (3 min)
For everybody who will do a project with a robot arm. Tell it as the story of one day.

BEFORE. Write one sentence that says what a success is, for example: "The ball lies in the basket within 30 seconds, and nobody has helped." You need it for the tests, too. Fix the camera with screws, not with tape. Mark the place of the table on the floor. Do the task ten times without recording: this makes the movement calm.

ONE STYLE means: always from the same side, about the same speed. We saw why in D2.4: two styles have an average that nobody has shown.

DURING. A list with random places, written before. Without a list people put the cup back to nearly the same place, again and again.

REPAIRS: grasp a little beside the cup, notice it, and correct. This shows the way back, like the disturbed teacher in D2.3.

BAD ONES: mark them at once as bad. Do not throw them away without a note; the number of bad tries says something about the task.

Ask: "Which point is the most boring one?" Moving the cup every time. It is also the most important one.`,
  );
  const lists = (list, w, gap, h) =>
    list.forEach((r, i) => {
      const x = 0.6 + i * (w + gap);
      D.card(s, x, 1.35, w, h);
      D.txt(s, r[0], { x: x + 0.3, y: 1.47, w: w - 0.5, h: 0.5, fontSize: 22, bold: true, color: r[1], valign: 'middle' });
      r[2].forEach((q, k) => {
        D.dot(s, x + 0.3, 2.2 + k * 0.92, 0.44, r[1], String(k + 1), { fs: 15 });
        D.txt(s, q, { x: x + 0.92, y: 2.05 + k * 0.92, w: w - 1.15, h: 0.78, fontSize: 18, valign: 'middle' });
      });
    });
  lists(
    [
      ['Before', X.S, ['Say in one sentence what a success is', 'Fix the camera, mark the place of the table', 'Practise ten times without recording', 'Decide on **one** style of movement']],
      ['While you record', X.A, ['Move the object after **every** recording, with a random list', 'Show some repairs, not only perfect movements', 'Keep your own hands out of the picture', 'Mark bad recordings at once']],
    ],
    5.98,
    0.17,
    4.45,
  );
  key(s, 'Vary the **places**. Keep the **style**.', 0.6, 5.95, 12.13, 0.65, 19);

  s = D.slide(
    'Title only',
    'A good day of recording: after',
    null,
    `CHECKLIST, SECOND PART (2 min)
WATCH: play 20 recordings from beginning to end, with all cameras. Most problems can be seen in the first five.

LENGTHS: draw a histogram of the durations. Very short ones were often stopped, very long ones contain a mistake or a pause.

CUT the quiet start and the quiet end. Keep the original files.

KEEP SOME AWAY: ten recordings that the network never sees in the training. The error on them shows whether the network has only learned the recordings by heart. But remember D2.3: a small error on recordings does not tell you how the robot will do.

TRAIN EARLY: the first training after 20 recordings, on the same evening. It will not work well. But you will see the loose camera, the wrong time stamp or the mixed-up columns before you have recorded 200.

Ask: "What do you do if the first training does not work?" Replay one recording on the robot, slowly, with somebody who knows the robot at the stop button. If the replay fails, the problem is in the data or in the program, not in the network.`,
  );
  H.rows(
    s,
    [
      ['1  Watch', 'Play 20 recordings from beginning to end, with all cameras', X.T],
      ['2  Compare lengths', 'Very short and very long recordings often contain a mistake', X.T],
      ['3  Cut', 'Remove the quiet start and the quiet end. Keep the original files', X.T],
      ['4  Keep some away', 'Ten recordings that the network never sees in the training', X.T],
      ['5  Train early', 'After 20 recordings, on the first evening, not after a week', X.A],
    ],
    0.6,
    1.4,
    12.13,
    0.76,
    0.12,
    3.1,
    { f1: 19, f2: 18 },
  );
  key(s, 'The first evening shows you the loose camera. The hundredth recording does not repair it.', 0.6, 5.9, 12.13, 0.7, 18.5);

  s = D.slide(
    'Title only',
    'A data sheet for our lap',
    null,
    `A DATA SHEET (4 min)
In 2021 T. Gebru and others proposed that every data set should come with a sheet, as every electronic part does. Their paper has a long list of questions. Here is a short version, filled in for the smallest data set of this course: the lap of the exercise, 448 pairs.

Go through it line by line and ask for each one: "What goes wrong if this line is missing?"
- OWNER: nobody knows whom to ask.
- PERMITTED USES: a company uses it, and later has to take its product back.
- CALIBRATION: the camera looked 31 cm ahead. If you mount it higher, the pictures do not fit any more.
- NOT IN IT: the most useful line. No pushes, only one direction. A reader sees at once that the copy will not know the way back.
- VERSION: two people compare results and do not notice that they have used different data.
- DELETE: necessary as soon as people are in the data.

THE LICENCE: the README of the exercise says: "World and program written for this course. You may change and reuse them freely." It does not name the recorded lap. So a careful reader asks the author before passing on a recording. This is a good example of a line that looks easy and is not.

DELETING the lap is easy: the program keeps it only in its memory, and every run records it again.

IN THE PROJECT of the students: one such sheet for every data set, before the first training. D2.G22 has more questions.`,
  );
  D.table(
    s,
    [
      ['Question', 'Answer for the lap of the exercise D2_2'],
      ['What is in it?', '448 pairs: 16 camera pixels and the steering of the teacher, 20 per second'],
      ['Who owns it, who may use it?', 'the author of the course; world and program: free to change and reuse'],
      ['How was it measured?', 'camera row 31 cm ahead, 74 cm wide; steering in rad/s, left is positive'],
      ['What is **not** in it?', { t: 'pushes, the other direction, other light, other roads', color: X.A }],
      ['Which version?', 'Webots R2027a, SEED = 1, program of December 2026'],
      ['How is it deleted?', 'it disappears when the program ends; no people in it'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 8.43], fs: 17.5, rowH: [0.46, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  key(s, 'Write the sheet **before** the first training.', 0.6, 5.8, 12.13, 0.72, 18.5);
  src(s, `Idea of the data sheet: ${cites('gebru2021')}`, 0.6, 6.62);
  D.deeper(s, 'D2.G22', 'More questions to answer');

  s = D.slide(
    'Text left',
    'There are people in the pictures',
    [
      'Whoever films a kitchen also films the people in it: faces, voices, letters on the table.',
      'In Türkiye the law on personal data (KVKK) applies, in the European Union the GDPR. Both ask for a legal ground and a clear purpose, for no more data than necessary, and for deletion when the reason has gone.',
      'A camera that sees only the hands makes a project easier.',
    ],
    `PEOPLE (3 min)
This is no legal advice. For a real project ask the data protection office of the university or the company before the first recording.

THE LAWS, in our own words:
- KVKK, law no. 6698 of Türkiye: Article 4 principles (lawful, for a clear purpose, not more than needed, not longer than needed), Article 5 conditions, for example explicit consent, Article 7 deletion, Article 10 duty to inform, Article 11 rights of the person, Article 12 security.
- GDPR, Regulation (EU) 2016/679: Article 5 principles, Article 6 legal grounds, Article 17 right to erasure, Article 25 data protection from the design on.

IS A FACE A SPECIAL KIND OF DATA? A picture of a person is personal data. It becomes biometric data, with stricter rules, when it is processed with special technical means to identify the person (GDPR, Recital 51).

CONSENT is one of several legal grounds. The law does not always ask for it in writing. For a project of students a written agreement is a good habit, because everybody can read later what was agreed.

DELETION is a technical task: you must find all recordings of one person. This needs a number for each person in the table. The list that connects numbers and names is personal data, too: keep it in another place, and only few people may open it. What about a network that was trained with these films? This question is not settled. Best: ask for consent for the training, too.

More in lecture E3 (safety, law and ethics).`,
  );
  H.rows(
    s,
    [
      ['1', '**Whom does the camera see?** Also in the background?', X.S],
      ['2', '**What is the legal ground?** For example consent', X.T],
      ['3', '**Do we need all of it?** Hands are often enough', X.P],
      ['4', '**Can we find and delete one person?** How?', X.A],
    ],
    5.7,
    1.4,
    7.03,
    0.98,
    0.16,
    0.75,
    { f1: 24, f2: 17 },
  );
  key(s, 'Ask the data protection office **before** the first recording.', 5.7, 5.98, 7.03, 0.52, 17);
  src(s, `${cites('kvkk6698', 'eu2016-679')}, in our own words. No legal advice.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'The people who show',
    [
      'The person who shows the task is in the data, too. The recordings tell how fast this person works, and when they are tired.',
      'A skill that somebody shows to a machine is **work**. It needs a clear agreement.',
      'And whose way of working do we copy? If only right-handed young people show the task, the robot knows one kind of body.',
    ],
    `THE TEACHERS (3 min)
DISCUSSION, 5 minutes if there is time: a factory films the hands of 100 workers for one year. Then robots do a part of this work. To whom do the films belong? Should the workers get something for them? Would you agree? There is no answer in these notes, because people disagree about it.

THE RECORDINGS OF WORKERS are personal data if the person can be recognised, also without a face, for example by a number and the time of the shift.

QUALITY AND FAIRNESS belong together here: A. Mandlekar and others (2021) compared copies of better and of worse operators with 100 demonstrations each. The difference was 27 and 35 percentage points in two tasks (D2.G20). So a team will want the recordings of its best people. This has consequences for the pay and for the pressure on them.

Ask: "Which people are missing in our data?" Left-handed people, people in a wheelchair, children, people with other plates and other recipes.

CONNECTION: lecture E3 for ethics, lecture E2 for people with different abilities.`,
  );
  cards(s, [['What is recorded?', 'Hands, speed, breaks, mistakes', X.S]], 5.7, 1.4, 7.03, 1.12, { f1: 20, f2: 17 });
  cards(s, [['What may be done with it?', 'One robot, a product, sale to others?', X.T]], 5.7, 2.66, 7.03, 1.12, { f1: 20, f2: 17 });
  cards(s, [['Who earns with it?', 'Pay for the recording, or a share later?', X.P]], 5.7, 3.92, 7.03, 1.12, { f1: 20, f2: 17 });
  cards(s, [['Who is missing?', 'Left-handed people, other bodies, other kitchens', X.A]], 5.7, 5.18, 7.03, 1.12, { f1: 20, f2: 17 });

  // ════════════════ D2.9
  D.section('D2.9 Testing', 'D2.9');

  // animation made by D2/D2_part2_opener_animations.py, part "o4"
  s = opener(
    'D2.9',
    'Does it really work?',
    ['One hundred tries of the same robot. The white point is what we have measured. The amber bar shows where the true rate probably is.'],
    'About 39 minutes',
    `TRANSITION (1 min)
A robot that succeeds in 70 percent of all tries. We test it one hundred times. Watch the amber bar at the bottom: in the beginning it is very wide, at the end it is still 18 points wide.

Ask when the first row is finished: "What would you write in your report now?"

THE TOPIC: what a test result means, how many tests are enough, how to compare two robots in a fair way, and how to report it. It needs only school mathematics, and every final project needs it.

WORD: the "true rate" is the share of successes that we would find with very, very many tests under the same conditions. We never see it. We can only narrow it down.`,
  );
  await D.fit(s, G + P + 'topic9_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a field of one hundred tests fills with green and orange squares, the amber range of the possible true rate becomes narrower');

  // animation made by D2/D2_part2_animations_2d.py, part "ten"
  s = D.slide(
    'Text left',
    'The same robot, tested again and again',
    [
      'This robot succeeds in 70% of all tries. We know it, because a computer plays its part with random numbers.',
      'We test it **ten times** and write down the result. Then we do the same again and again.',
      'Usually it is 6, 7 or 8. But sometimes it is 4, and sometimes 10. The robot has never changed.',
      'So if your robot had 6 of 10 yesterday and has 8 of 10 today, this alone does not show that it has become better.',
    ],
    `CHANCE IN A TEST (4 min)
The film is a calculation with random numbers: 400 series of ten tests. The theory is the binomial distribution: 6, 7 or 8 successes in 70 percent of all series, 9 or 10 in 15 percent, 5 or fewer in 15 percent.

DEMONSTRATION: every student throws a coin ten times and counts heads. Write the results on the board. Among thirty students somebody usually has 8 or more (82 of 100 classes). "You with the 8: how did you train your coin?" Then: "A robot with a success rate of 50 percent behaves like your coin."

A SECOND EFFECT: ten groups test ten equally good robots. One of them gets 9 of 10 and writes a paper. The others write nothing. All ten worked correctly, and the reader still gets a wrong picture. The name is publication bias.

Two kinds of chance add up: in the training and in the test. Here it is only the test.`,
  );
  await fig(s, G + P + 'topic9_ten.gif', 'Animation: a histogram of the successes in ten tries grows; results between 2 and 10 appear for the same robot');
  [
    ['70%', 'of all series: 6, 7 or 8 of 10', X.S],
    ['15%', 'of all series: 9 or 10', X.OK],
    ['15%', 'of all series: 5 or fewer', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 2.39, 5.2, 2.25, r[0], r[1], r[2], 1.3));

  s = D.slide(
    'Text left',
    'Twenty tests of our own copy',
    [
      'The same happens with a program that nobody changed: the car of topic D2.3, one lap, with pushes.',
      'We gave the **same** copy twenty tests with ten exams each. Only the pushes were different.',
      'The results go from 2 of 10 to 8 of 10. The first one, with the standard settings of the exercise, was an 8. It looks as if copying works well.',
      'All 200 exams together: 117 successes, 59%.',
    ],
    `OUR OWN CAR (3 min)
MEASURED in Webots, exercise D2_2, standard settings, SEED = 1 to 20, ten exams each: 8 7 6 5 6 7 5 6 2 8 7 6 6 4 7 6 6 6 3 6. Together 117 of 200.

SEED is the start value of the random numbers. It decides in which direction and how hard somebody turns the car. The lap of the teacher is the same each time, so the copy is the same.

WITH SEED = 1, the standard of the exercise, ten exams give 8 of 10. With 100 exams the same copy gets 52 of 100. We nearly wrote "80 percent" on a slide.

THE 1,000 EXAMS ON THE NEXT SLIDE are the first ten of these tests, made longer: 100 exams instead of ten, together 512 successes. So 100 of the exams are in both counts. The 900 new ones alone: 452 successes, 50 percent.

IS THIS A TRICK? In a way. The exercise uses a set of pushes that shows a lucky result: of the twenty sets 2 give 8 of 10. The README and the panel say so, but only after the student has run the test with 100 exams.

A robot with a true rate of 50 percent gets 8 or more of 10 in about one of 18 series (5.5 percent).

SIMULATION HAS AN ADVANTAGE: 100 tests cost half a minute here. On a real robot, with somebody who puts the car back, they cost hours. This is why many papers with real robots have 10 to 20 tests, and why you have to read them carefully.`,
  );
  {
    const all = NUM.settings['standard/10'].all;
    const k = [2, 3, 4, 5, 6, 7, 8];
    bar(s, k.map((q) => q + ' of 10'), k.map((q) => all.filter((v) => v === q).length), [H.HX.a], 5.7, 1.35, 7.03, 3.75, 'How often did each result appear in 20 tests?', 'Bar chart: 2 of 10 appeared once, 3 of 10 appeared once, 4 of 10 appeared once, 5 of 10 appeared twice, 6 of 10 appeared nine times, 7 of 10 appeared four times, 8 of 10 appeared twice', { dir: 'col', max: 10, gap: 35 });
  }
  key(s, 'Same car, same program, same memory: **2 to 8 of 10**.', 5.7, 5.3, 7.03, 0.95, 19);
  src(s, SIM, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Say how sure you are',
    [
      'Do not write “80%”. Write “8 of 10”, and add the range in which the true rate probably is.',
      'For 8 of 10 this range goes from 49% to 94%. In 1,000 exams our car had 51%. This is inside.',
      '“Probably” means: if we do this again and again, the range contains the true rate in about 95 of 100 cases.',
      'A program calculates it. The exercise prints it after every run.',
    ],
    `THE RANGE (4 min)
The range is the Wilson interval for 95 percent; the formula stands in B2.G25. In Python: statsmodels, proportion_confint(8, 10, method="wilson"). The exercise has it in five lines.

HOW TO READ THE BARS: the point is what we measured, the bar is the range.

EXAMPLES: 8 of 10: 49 to 94 percent. 16 of 20: 58 to 92. 40 of 50: 67 to 89. 80 of 100: 71 to 87. 400 of 500: 76 to 83. All are "80 percent".

THE SMALL PRINT: the range is right only if the tests are independent and the conditions stay the same. It is a statement about the method: 95 of 100 such ranges contain the true rate. Whether this one range does, nobody knows. If the gripper gets warm and slips more and more, no formula helps.

Ask: "Your friend writes 100 percent. What do you ask?" Of how many? For 3 of 3 the range begins at 44 percent. This is no guarantee: a robot with a true rate of 30 percent also has 3 of 3 in about 3 of 100 series (0.3 x 0.3 x 0.3 = 0.027).

OUR CAR: 51 percent in 1,000 exams is also a measured number, and not the true rate. Its own range is narrow, 48 to 54 percent.`,
  );
  {
    const L = [
      ['8 of 10', 49.0, 94.3],
      ['16 of 20', 58.4, 91.9],
      ['40 of 50', 67.0, 88.8],
      ['80 of 100', 71.1, 86.7],
      ['400 of 500', 76.3, 83.3],
    ];
    const x0 = 7.25,
      W = 4.1,
      at = (v) => x0 + ((v - 40) / 60) * W;
    D.card(s, 5.7, 1.35, 7.03, 4.75);
    D.txt(s, 'Result', { x: 5.95, y: 1.45, w: 1.3, h: 0.4, fontSize: 16, bold: true });
    D.txt(s, 'The true rate is probably here', { x: x0, y: 1.45, w: 3.9, h: 0.4, fontSize: 16, bold: true });
    D.txt(s, 'Range', { x: 11.5, y: 1.45, w: 1.15, h: 0.4, fontSize: 16, bold: true });
    L.forEach((r, i) => {
      const y = 2.0 + i * 0.68;
      D.txt(s, r[0], { x: 5.95, y, w: 1.35, h: 0.5, fontSize: 17, valign: 'middle' });
      s.addShape(S.roundRect, { x: at(r[1]), y: y + 0.1, w: at(r[2]) - at(r[1]), h: 0.3, rectRadius: 0.05, fill: { color: X.P }, line: { type: 'none' }, objectName: 'range of ' + r[0] });
      s.addShape(S.ellipse, { x: at(80) - 0.1, y: y + 0.15, w: 0.2, h: 0.2, fill: { color: X.W }, line: { color: X.INK, width: 1.5 }, objectName: 'measured 80%' });
      D.txt(s, `${Math.round(r[1])}–${Math.round(r[2])}%`, { x: 11.5, y, w: 1.2, h: 0.5, fontSize: 17, bold: true, valign: 'middle' });
    });
    for (const v of [40, 60, 80, 100]) {
      D.line(s, at(v), 5.4, at(v), 5.5, { w: 1.5, color: X.G });
      D.txt(s, v + '%', { x: at(v) - 0.4, y: 5.53, w: 0.8, h: 0.35, fontSize: 14, color: X.G, align: 'center' });
    }
    D.line(s, at(40), 5.4, at(100), 5.4, { w: 1.5, color: X.G });
  }
  cap(s, 'All five tests have the same result, 80%.', 5.7, 6.15, 7.03, 0.35);
  src(s, 'Wilson interval, 95%. The formula stands in lecture B2, B2.G25', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'How many tests are enough?',
    [
      'More tests make the range narrower, but slowly. For half the width you need about **four times** as many tests.',
      'And if the robot never fails? A robot that fails in every fourth try still passes ten tests in 1 of 18 cases.',
      'A simple rule: after n tests without a failure, the failure rate is probably below **3 divided by n**. “Probably” means 95% again.',
    ],
    `NUMBER OF TESTS (4 min)
THE WIDTH falls with the square root of the number of tests. 8 of 10: 45 points wide. 80 of 100: 16 points. 400 of 500: 7 points.

THE RULE OF THREE (Hanley and Lippman-Hand, 1983): no failure in n independent tests, then the failure rate is at most about 3/n, with 95 percent confidence. This is an upper limit, a range with only one side. n = 10: rule 30 percent, exactly 26 percent. n = 60: rule 5 percent, exactly 4.9 percent. For large n it is very good.

CHECK with the class: a robot with 25 percent failures, ten tests: 0.75 multiplied ten times by itself is 0.056, one of 18.

Ask: "How many tests without a failure do you need to say: less than 1 of 1,000 deliveries goes wrong?" About 3,000. This is one reason why testing alone cannot show that a robot is safe (lecture E3).

HOW MANY FOR A PROJECT? For "does it work at all": 10. For a number in a report: 50 to 100. For a comparison: the slide after the next one.`,
  );
  D.table(
    s,
    [
      ['Tests', 'No failure in all tests: the failure rate is probably below', 'Width of the range at 80%'],
      ['10', '3 / 10 = 30%', '45 points'],
      ['20', '3 / 20 = 15%', '34 points'],
      ['50', '3 / 50 = 6%', '22 points'],
      ['100', '3 / 100 = 3%', '16 points'],
      ['500', '3 / 500 = 0.6%', '7 points'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.0, 3.4, 2.63], fs: 17, rowH: [0.78, 0.5, 0.5, 0.5, 0.5, 0.5] },
  );
  key(s, ['**10 tests** answer: does it work at all?', '**100 tests** give a number that you can write down.'], 5.7, 4.95, 7.03, 1.3, 18.5);
  src(s, `Rule of three: ${cites('hanley1983')}. More in lecture B2, B2.G25`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Is B better than A?',
    [
      'The old program gets 6 of 10, the new one 8 of 10. Is it better?',
      'Imagine that both are equally good. Put all 20 results into a bag: 14 successes, 6 failures. Draw ten for A, the rest is for B. In **63%** of all draws the difference is as large as ours, or larger. So this test cannot tell the two apart.',
      'With 60 and 80 of 100 it is only 0.3%. This number is the **p-value**. Many studies take 5% as the limit.',
    ],
    `COMPARING (4 min)
The numbers come from Fisher's exact test. In Python: scipy.stats.fisher_exact([[8, 2], [6, 4]]).

60 percent against 80 percent, always the same difference: 10 tests each: p = 0.63. 20 each: 0.30. 50 each: 0.049. 100 each: 0.003.

WHAT THE p-VALUE IS: suppose that both are equally good, and that there are always 14 successes in 20 tests, as here. Then it is the share of all ways to deal them out in which the difference is at least as large as ours. D2.G23 calculates it. What it is NOT: the probability that both are equal.

A QUESTION THAT SOUNDS THE SAME: two robots with a true rate of 70 percent are tested ten times each. How often do they differ by two or more? In 46 percent. Here the number of successes is not fixed, so the answer is another one.

THE LIMIT OF 5 PERCENT is an agreement, not a law of nature. 4.9 and 5.1 percent say almost the same. Report the number itself.

Ask: "What can you do if you have only 10 tests?" Look for a more sensitive measure: the time, the distance to the target, the number of corrections, a harder task. Or test both on the same places in pairs (D2.G23).`,
  );
  D.table(
    s,
    [
      ['Tests for each', 'A', 'B', 'p-value', 'Can the test tell them apart?'],
      ['10', '6', '8', '63%', { t: 'no', color: X.A }],
      ['20', '12', '16', '30%', { t: 'no', color: X.A }],
      ['50', '30', '40', '4.9%', { t: 'just about', color: 'B9770E' }],
      ['100', '60', '80', '0.3%', { t: 'yes', color: X.OK }],
    ].map((r) => [r[0], typeof r[1] === 'string' && /^\d/.test(r[1]) ? `${r[1]} and ${r[2]}` : 'Successes, A and B', r[3], r[4]]),
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.35, 1.95, 1.5, 2.23], fs: 17, rowH: [0.78, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Always 60% against 80%. Only the **number of tests** changes.', 5.7, 4.85, 7.03, 1.0);
  src(s, 'Own calculation, Fisher’s exact test', 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G23', 'Is B better than A?');

  s = D.slide(
    'Text left',
    'Plan the number of tests before',
    [
      'How many tests does a comparison need? It depends on how large the difference really is.',
      'A large step is visible soon. A step from 70 to 80% needs more than **300 tests for each robot**.',
      'Decide the number before you begin, and test to the end. Whoever looks after every few tests and stops on a good day will often “find” a difference between two equal robots.',
      'There are methods that allow you to stop early. They have their own rules.',
    ],
    `PLANNING (3 min)
OWN CALCULATION: number of tests for each robot, so that Fisher's test finds the difference (p below 5 percent) in at least 80 percent of all comparisons. 50 against 90 percent: 23. 70 against 90: 69. 70 against 85: 131. 70 against 80: 311.

STOPPING ON A GOOD DAY: we let the computer compare two equally good robots, 100 tests each. Looking once at the end: a wrong "difference" in 3.5 percent of the comparisons. Looking after every 5 tests and stopping at the first p below 5 percent: in 13 percent. Four times as often.

METHODS FOR STOPPING EARLY exist: D. Snyder and others (2025) made one for robots. It keeps the 5 percent and needs up to 32 percent fewer tests than a comparable method, according to the authors.

Ask: "Your robot improved from 90 to 95 percent. Can you show it with 40 tests?" No. More than 400 would be necessary. Test something more difficult instead.`,
  );
  bar(
    s,
    ['50 against 90%', '70 against 90%', '70 against 85%', '70 against 80%'],
    [NUM.deeper.needed['0.5 0.9'][0], NUM.deeper.needed['0.7 0.9'][0], NUM.deeper.needed['0.7 0.85'][0], NUM.deeper.needed['0.7 0.8'][0]],
    [H.HX.t],
    5.7,
    1.35,
    7.03,
    3.75,
    'Tests for each robot, to see the difference in 80% of the cases',
    'Bar chart: 23 tests to see 50 against 90 percent, 69 for 70 against 90, 131 for 70 against 85, 311 for 70 against 80',
    { max: 370 },
  );
  key(s, 'Half the difference needs about **four times** as many tests.', 5.7, 5.3, 7.03, 0.95);
  src(s, `Own calculation. Stopping early: ${cites('snyder2025')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G23', 'Pairs, looking too early');

  s = D.slide(
    'Title only',
    '“No difference found” is not “equal”',
    null,
    `TWO DIFFERENT SENTENCES (3 min)
A small test finds hardly anything. With 10 tests each, two robots with 60 and 80 percent are told apart in only 6 percent of all comparisons. With 100 tests each it is 84 percent.

So "p is above 5 percent" has two possible reasons: the robots are about equal, or the test was too small. The number alone does not say which.

THE RANGE OF THE DIFFERENCE helps. 8 of 10 against 6 of 10: the difference is +20 points, and its range goes from -19 to +52. Everything is possible: B much better, B worse. 80 of 100 against 60 of 100: also +20 points, but the range goes from +7 to +32. B is better, by some amount in this range.

TO SHOW THAT TWO ROBOTS ARE ABOUT EQUAL you need a range that is narrow and lies around zero. For example: "The difference is between -4 and +4 points." This needs very many tests.

Ask: "The new gripper is cheaper. The test with 10 tries found no difference to the old one. May we write that it is as good?" No. Write: "Our test was too small to tell them apart."

(The range is calculated from the two Wilson intervals: method 10 in Newcombe, 1998.)`,
  );
  {
    const x0 = 4.7,
      W = 5.6,
      at = (v) => x0 + ((v + 30) / 90) * W;
    D.card(s, 0.6, 1.35, 12.13, 3.05);
    D.txt(s, 'Difference between B and A, and its range', { x: 0.85, y: 1.45, w: 8, h: 0.4, fontSize: 17, bold: true });
    D.line(s, at(0), 1.95, at(0), 3.75, { w: 2, color: X.INK });
    for (const v of [-20, 0, 20, 40]) D.txt(s, (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v), { x: at(v) - 0.5, y: 3.8, w: 1, h: 0.4, fontSize: 15, color: X.G, align: 'center' });
    [
      ['8 of 10 against 6 of 10', -18.7, 52.1, X.P, 'cannot tell'],
      ['80 of 100 against 60 of 100', 7.3, 31.9, X.OK, 'B is better'],
    ].forEach((r, i) => {
      const y = 2.05 + i * 0.85;
      D.txt(s, r[0], { x: 0.85, y, w: 3.7, h: 0.6, fontSize: 18, valign: 'middle' });
      s.addShape(S.roundRect, { x: at(r[1]), y: y + 0.12, w: at(r[2]) - at(r[1]), h: 0.36, rectRadius: 0.05, fill: { color: r[3] }, line: { type: 'none' }, objectName: 'range of the difference' });
      s.addShape(S.ellipse, { x: at(20) - 0.12, y: y + 0.18, w: 0.24, h: 0.24, fill: { color: X.W }, line: { color: X.INK, width: 1.5 }, objectName: 'measured +20' });
      D.txt(s, r[4], { x: 10.6, y, w: 2.0, h: 0.6, fontSize: 18, bold: true, valign: 'middle', color: i ? X.OK : 'B9770E' });
    });
  }
  cards(
    s,
    [
      ['Do not write', '“There is no difference between A and B.” “The new gripper is as good as the old one.”', X.A],
      ['Write', '“Our test with ten tries each was too small to tell A and B apart.”', X.OK],
    ],
    0.6,
    4.6,
    12.13,
    1.45,
    { gap: 0.2, f1: 20, f2: 18 },
  );
  src(s, `Own calculation, 95% ranges. Method: ${cites('newcombe1998')}. In points: +20 means 80% against 60%.`, 0.6, 6.25);
  D.deeper(s, 'D2.G23', 'Is B better than A?');

  s = D.slide(
    'Title only',
    'Monday against Tuesday',
    null,
    `A FAIR TEST (3 min)
Program A was tested on Monday, program B on Tuesday. B had more successes. What else was different on Tuesday? Collect: the light, the battery, the camera was touched, the cup was put down a little more kindly, the person was more relaxed, the gripper was new.

THE FOUR RULES
1. MIX: A, B, B, A ... in random order, on the same day. Then everything that changes slowly hits both.
2. SAME PLACES: write the places of the cup on a list before, and use the same list for both. A helpful method: show a half transparent picture of the starting scene over the live camera picture, so that you can put the cup exactly there.
3. BLIND: the person who puts down the cup does not know which program will run. Many people help their favourite without noticing. This rule comes from medicine.
4. DECIDE BEFORE: what is a success, how many tests, how long may it take, what happens if somebody has to help?

IN OUR EXERCISE the pushes of the exams come from their own list. So two learners with the same SEED and the same KICK get the same starting places and the same pushes, whatever happened in the practice before. In our first version there was one list for everything: the teacher and the corrections used random numbers from it, too, and after them the exams were others. A comparison in pairs was not possible. This mistake is easy to make.

SOURCE for a thesis: H. Kress-Gazit and others, "Robot learning as an empirical science", 2024, a preprint. It recommends these points and more.`,
  );
  for (const [i, r] of [
    ['Mix them', 'A, B, B, A, B ... in random order, on the same day. Light and battery hit both.', md.MdShuffle, X.S],
    ['Same places', 'Write a list of starting places before. Use it for both.', md.MdPlace, X.T],
    ['Test blind', 'Whoever puts down the cup does not know which program will run.', md.MdVisibilityOff, X.A],
    ['Decide before', 'What is a success? How many tests? What if somebody has to help?', md.MdEditNote, X.OK],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.4 + Math.floor(i / 2) * 2.2;
    D.card(s, x, y, 5.95, 2.05);
    D.dot(s, x + 0.3, y + 0.3, 0.85, r[3], '');
    await D.icon(s, r[2], x + 0.46, y + 0.46, 0.53, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.4, y: y + 0.25, w: 4.3, h: 0.5, fontSize: 22, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 1.4, y: y + 0.8, w: 4.35, h: 1.1, fontSize: 18 });
  }
  key(s, 'Without these rules you may compare **Monday with Tuesday**, and not A with B.', 0.6, 5.85, 12.13, 0.72, 18.5);
  src(s, `${cites('kressgazit2024')}, preprint`, 0.6, 6.66);

  s = D.slide(
    'Text left',
    'What is a success?',
    [
      'It sounds simple: the ball is in the basket. But what if it lies on the edge, or falls in at second 31?',
      'Write the rule before the first test: **where**, **until when**, **with or without help**.',
      'One team compared its own notes with the recordings of all 1,340 tests. In 27 of them the note was wrong.',
    ],
    `SUCCESS (3 min)
SOURCE: arXiv 2610.37170, October 2026. The person wrote down each result during the tests. Afterwards every test was compared with the recordings (films and joint angles). They contradicted 27 of 1,340 notes (2.0 percent). 16 successes became failures, 6 failures became successes, the other 5 got another kind of failure. The number of successes changed from 473 to 463.

Ten of the 27 changes were neighbouring lines of the list that had been mixed up. Even a careful person writes into the wrong line.

THE CONSEQUENCE: film the tests, with a number that you can see in the picture. Then somebody else can count again. Point the camera at the robot and the object, not at people. If people are in the picture, the rules of D2.5 apply.

EXAMPLE OF A RULE: "The ball lies inside the basket and does not touch the edge, 30 seconds after the start at the latest. Nobody touches the robot, the ball or the basket. If somebody stops the arm for safety, it is a failure."

Ask: "Is a stop for safety a failure?" In the report: yes, and count it separately. For the design of the robot it was the right decision.`,
  );
  D.table(
    s,
    [
      ['A rule for the felt ball', ''],
      ['Where?', 'inside the basket, not on the edge'],
      ['Until when?', '30 seconds after the start'],
      ['Help?', 'nobody touches robot, ball or basket'],
      ['Stopped for safety?', 'counts as a failure, noted separately'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.4, 4.63], fs: 17.5, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  [
    ['1,340', 'tests, all checked with the recordings', X.S],
    ['27', 'wrong notes: 16 too good, 6 too bad, 5 other', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 3.6, 4.6, 3.43, r[0], r[1], r[2], 1.5));
  src(s, `Check of the notes: ${cites('cowling2026')}, preprint. The rule is our example.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Six lines for every test',
    [
      '“70%” alone hides most of what is interesting. A good report always has the same six lines.',
      'The list of the **failures** tells you what to repair next: here the camera, not the gripper.',
    ],
    `THE REPORT (3 min)
The six lines are the same in the whole course (E4.G10 explains them).

THE EXAMPLE is invented, but its numbers fit together: 28 of 40 is 70 percent, the range is 55 to 82 percent, and 9 + 2 + 1 = 12 failures.

Ask: "What do you repair first?" The camera at the edge of the table. It could bring up to 9 of 40 more: from 70 to at most 92 percent. The gripper: 2 of 40. This small list saves weeks.

HELP: how often did somebody touch the robot or the object? A robot that needs help twice per hour cannot work alone at night. For products this number is often as important as the success rate.

THREE QUESTIONS, three numbers: the same places as in the training? New places? New objects? 95, 60 and 10 percent for one robot would be nothing unusual. Say which one you report.

FOR THE FINAL PROJECT: this table is the template.`,
  );
  D.table(
    s,
    [
      ['Task', 'put a cup onto a shelf'],
      ['Conditions', '40 places from a list, two cups, two kinds of light'],
      ['Success', 'cup stands on the shelf after 60 s, nobody has helped'],
      ['Number of runs', '40, all filmed'],
      ['Result', '**28 of 40** (70%, range 55 to 82%). Failures: **9** cup not found, **2** cup slipped, **1** arm stopped'],
      ['Versions', 'program 1.3, data set 2, camera fixed on 3 May'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.75, 5.28], fs: 17, rowH: [0.5, 0.72, 0.72, 0.5, 1.05, 0.72], head: false },
  );
  cap(s, 'An example, not a real test. The six lines are used in the whole course (E4.G10).', 5.7, 5.75, 7.03, 0.4);

  s = D.slide(
    'Title only',
    'Can you read a claim?',
    null,
    `READING CLAIMS (4 min)
Show one row after the other and hide the right column.

1. "95 percent": of how many? 19 of 20 gives a range from 76 to 99 percent. New objects or the ones from the training?
2. "15 points better": with ten tests each this cannot be told apart from chance. Same day? Same places? Which number is behind it, a difference or a relative improvement (46.9 percent in D2.4 was relative)?
3. A film without a cut is better than a film with cuts. But it is one try. Which number has it? Is it played at the original speed? Many films say "4x" in a corner. Is somebody steering outside the picture?
4. "Ten minutes of demonstrations": and what came before? A model that has already seen a million recordings? That is allowed, but it belongs to the sentence.
5. "99 percent in simulation": see lecture C2.

HOMEWORK, voluntary: find a robot film on the internet and write down three questions that it does not answer.

BE FRIENDLY with authors. Most of them work carefully, and their space is limited. The questions help them, too.`,
  );
  D.table(
    s,
    [
      ['The claim', 'What you ask'],
      ['“Our robot succeeds in **95%** of all cases.”', 'Of how many? 19 of 20 means: between 76 and 99%. With objects that it knew?'],
      ['“Our method is **15 points better**.”', 'How many tests? Same day, same places, in mixed order?'],
      ['A film **without a cut**', 'Which try is it? Which speed? Is somebody steering outside the picture?'],
      ['“Learned from only **ten minutes** of demonstrations.”', 'And what had the network seen before?'],
      ['“**99%** in simulation.”', 'And on a real floor? (Lecture C2)'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.2, 6.93], fs: 18, rowH: [0.5, 0.78, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'A good claim says: how many tests, under which conditions, and what the failures were.', 0.6, 5.95, 12.13, 0.7, 18.5);

  // ════════════════ exercise and wrap-up
  D.section('Exercise and wrap-up', '');

  // animation: recording of the exercise, D2/D2_part2_webots_recording_to_gif.py
  s = D.slide(
    'Text left',
    'This week in simulation: stay on the road',
    [
      '**Guess first,** because the first run starts by itself. A teacher drives one lap, and the learner stores 448 pictures. Then it drives alone, and somebody turns the car three times in every exam. How many of **ten exams** does it pass?',
      '**1.** Then open **young_driver.wbt** in Webots and press play.',
      '**2.** The screen shows what the car sees and the most similar picture of its memory.',
      '**3.** Improve the learner: choose an experiment in the **control panel** in your browser, or change **young_driver.py**.',
      'The exercise is not collected and not graded.',
    ],
    `THE EXERCISE (3 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the first run of experiment 1: one perfect lap, ten exams, three pushes in each. So collect the guesses first, and do not tell the result. Folder of the exercise: D2_2_stay_on_the_road, world worlds/young_driver.wbt. A second question for the class: after the car was turned, does the learner drive back to the middle of the road?

The film is a recording of the first version of the exercise: one exam. After the first push the car comes back. After the second one it leaves the road. (Texts and time were added.) The exams on your own screen are a little different, because the program was corrected later.

THE PROGRAM is short: the learner has five lines. Everything else (teacher, camera, exams) is in car.py.

LAPS: laps that the teacher drives, 22.4 seconds each.
WOBBLE: 0.5 disturbs the teacher, who must steer back.
CORRECTIONS: rounds in which the learner drives and the teacher notes the right steering.
KICK: how far the car is turned in the exams, 35 means 28 to 42 degrees. PRACTICE_KICK: the same in the rounds of corrections.
NEIGHBOURS: the learner asks the three most similar pictures.
TRIALS: number of exams, ten seconds each. SEED: other random numbers, so other pushes.

TIME: one run with ten exams is about two minutes of simulated time. In the fast mode it takes some seconds on a new computer.

THE LEARNER HERE sees a simulated camera picture, and the car has wheels and friction. In our simple calculation of the same road (used for some films of D2.3) the copy is better: about 80 instead of 52 of 100. Two simulators, two results (lecture C2).

Please open the exercise once on your own computer before the lecture.`,
  );
  await D.fit(s, G + P + 'simulation_copy.gif', 5.7, 1.35, 7.03, 3.25, 'Recording: a small car on a winding road in Webots, next to it the 16 pixels that it sees and the most similar picture; at the end it leaves the road');
  D.code(
    s,
    `LAPS = 1          # laps that the teacher drives
WOBBLE = 0.0      # 0.5: somebody disturbs the teacher
CORRECTIONS = 0   # learner drives, teacher comments
KICK = 35         # degrees, three times per exam
TRIALS = 10       # number of exams`,
    5.7,
    4.8,
    7.03,
    1.7,
    14.5,
  );

  // picture: D2_shared_panel_pictures.py D2_2
  s = D.slide(
    'Text left',
    'The control panel: where does it leave the road?',
    [
      'Open an experiment, choose what you expect, and press **Run**.',
      'The map shows the road from above, the way of the teacher and the way of the learner. An **orange circle** marks each place where the car left the road.',
      'The curve shows the distance from the middle of the road. At 17 cm the road ends.',
      'The last column of the results is the range in which the **true rate** probably is. Look at it before you say that one learner is better.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run. With "Fast" at the top a run with ten exams takes some seconds.

THE PICTURE shows a run with other values (6 exams, pushes of 60 degrees, SEED 7). They are in none of the six experiments, so the picture does not answer the first guess.

LOOK AT THE CURVE: during the first 22 seconds the teacher drives (violet) and stays within a few centimetres of the middle. Then the exams begin (teal). The first 1.6 seconds of each exam are not drawn, so that one sees where the next exam begins. After each push the distance grows, and either the car comes back or the line reaches 17 cm.

TWO LEARNERS: with the same SEED and the same KICK all learners get the same exams, and the program prints which ones a learner has lost. So compare exam by exam, and count only the exams that one of the two has passed and the other one not. More in D2.G23.

THE SETTINGS stand at the top of young_driver.py, with the same names.`,
  );
  await D.fit(s, A + P + 'exercise_panel_map.png', 5.7, 1.35, 7.03, 5.35, 'Control panel after a run with pushes of 60 degrees and six exams. A map shows the winding road from above, the way of teacher and learner and orange circles where the learner left the road');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `PREDICT FIRST (4 min)
Let the students write their predictions down before they press play. The results are on the next slide; show them in the next lecture, or at the end of the exercise.

The values stand at the top of young_driver.py; the control panel shows the same experiments as a list and sets every value. In the program, set the other values back after each experiment.

QUESTIONS that belong to the experiments:
1. Is a copy good as long as nothing happens?
2. Three times as many pictures: does it drive better?
3. What changes if the learner drives and the teacher comments?
4. A disturbed teacher drives an ugly lap. Is the lesson better or worse?
5. How much do you believe a test with ten exams?
6. Stronger pushes, 40 to 60 degrees instead of 28 to 42: first only in the exams (KICK = 50), then also in the corrections (PRACTICE_KICK = 50). Is a learner still good when the exam is harder than the practice? And does harder practice help?

TRIALS = 100 takes about half a minute in the fast mode, if every exam is passed or failed quickly.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'In the program', 'Predict first'],
      ['**1**  No pushes', 'KICK = 0', 'Is copying easy as long as nothing happens?'],
      ['**2**  More laps', 'LAPS = 3', 'Three times as many pictures: does it drive better?'],
      ['**3**  Corrections', 'CORRECTIONS = 1, then 3', 'The learner drives, the teacher comments. What changes?'],
      ['**4**  Disturbed teacher', 'WOBBLE = 0.5', 'An ugly lap: a better or a worse lesson?'],
      ['**5**  A larger test', 'TRIALS = 100: as delivered, LAPS = 3, CORRECTIONS = 3, WOBBLE = 0.5', 'How far is it from the result with ten exams?'],
      ['**6**  Stronger pushes', 'TRIALS = 100, CORRECTIONS = 3, KICK = 50, then also PRACTICE_KICK = 50', 'Is it still good when the exam is harder than the practice?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.7, 4.9, 4.53], fs: 17, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'Write your predictions down. Then run the experiments, one after the other.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Six experiments: what we measured',
    null,
    `RESULTS (4 min)
All values measured in Webots R2027a with the exercise world in December 2026, on a Mac. The first two columns of numbers are with SEED = 1, as in the exercise. The last column: ten tests with 100 exams each, SEED = 1 to 10; the smallest and the largest result. The test with SEED = 1 is also the column before.

ANOTHER COMPUTER can give slightly different numbers.

WITH TEN EXAMS one can hardly tell the learners apart, with 100 one can. With the same SEED and the same KICK each learner gets the same exams.

1. Copying is easy as long as nothing happens.
2. More of the same laps do not help here: 51 against 52, and over ten SEEDs 50 against 51 on average. In all ten sets the learner with three laps lost more exams, but only one or two more.
3. Corrections help a lot. With SEED = 1 the first round gives 72. This is the worst of the ten SEEDs; the average is 94, and after three rounds 96.
4. The disturbed lap has the same number of pictures as the standard: 448.
5. Four values of the column with 100 exams belong to experiment 5. The first ten of the 100 exams are the ten exams of the first column. Ten exams said 8 of 10. A hundred say 52 of 100.
6. Stronger pushes only in the exams: 65 of 100 instead of 100. With stronger pushes in the corrections, too, it is 84. So harder practice seems to help. But over ten SEEDs the averages are 79 and 81, and harder practice was better in only 4 of the ten. We cannot say that it helps: 100 exams for one learner of each kind are not enough. The drives with corrections end earlier with harder pushes, so there are fewer pictures: 1,371 instead of 1,648.

BOTH TOGETHER, LAPS = 3 and WOBBLE = 0.5: 100 of 100 with SEED = 1, 94 to 100 for ten SEEDs. This is hardly better than one disturbed lap (91 to 99).

Ask at the start of the next lecture: "Who believed the 8 of 10?"`,
  );
  {
    const g = (n) => NUM.settings[n + '/100'],
      row = (t, n, ten, col) => [t, `${ten} of 10`, `**${g(n).seed1}** of 100`, { t: g(n).n > 1 ? `${g(n).lo} to ${g(n).hi}` : 'not repeated', color: col }];
    D.table(
      s,
      [
        ['Setting', 'Ten exams', '100 exams', '100 exams, ten SEEDs'],
        row('**Standard:** one perfect lap', 'standard', 8, X.A),
        row('**1**  KICK = 0', 'nokick', 10, X.G),
        row('**2**  LAPS = 3', 'laps3', 7, X.A),
        row('**3**  CORRECTIONS = 3', 'corr3', 10, X.OK),
        row('**4**  WOBBLE = 0.5', 'wobble', 10, X.OK),
        row('**6**  CORRECTIONS = 3, KICK = 50', 'corr3_kick50', 9, 'B9770E'),
      ],
      { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 1.9, 2.9, 2.63], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
    );
  }
  key(s, 'A copy needs pictures of the **way back**. And ten exams alone would have deceived us: 8 of 10 looks good, 52 of 100 does not.', 0.6, 5.7, 12.13, 0.78, 17.5);
  src(s, 'Measured with the exercise in Webots R2027a on a Mac, December 2026. CORRECTIONS = 1: 9 of 10; 72 of 100; 72 to 99. **6** with PRACTICE_KICK = 50: 10; 84; 69 to 89.', 0.6, 6.6);

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to complete the sentences.

If only one sentence stays: a copy is good near the situations that it has seen.

The answer to the question of the beginning, "I can show the robot what to do: why does it still fail after a perfect copy?": because a perfect teacher never shows the way back from a mistake.

NEXT, part 1: what if nobody can show it? Then the robot has to try. After that, lecture D3: large models that have seen many robots. And lecture D5: learning on the job, where a robot collects its own failures.`,
  );
  takeaway(
    s,
    [
      ['D2.3', 'A copy is good only near the places where the teacher has been. Show the way back, too: with corrections or with a disturbed teacher.', X.A],
      ['D2.4', 'Do not average good answers: choose one. And answer with a piece of movement, as long as the world stands still.', X.T],
      ['D2.5', 'Move the cup after every recording, cut the quiet start, and write a data sheet. Ask the people in the pictures.', X.S],
      ['D2.9', 'Write how many tests, not only the percentage. If the data cannot tell A and B apart, say so.', X.OK],
    ],
    1.13,
    1.27,
  );

  const quizNotes = (where) => `CHECK YOURSELF (4 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the ${where}. Readers without a teacher: write your answers down first.`;
  H.quiz(
    [
      {
        name: 'copies and movements',
        notes: quizNotes('slide after the next one'),
        ask: [
          'In every step a copy makes a fatal mistake with a probability of 1%. It decides 20 times per second. How many of 100 drives of ten seconds are without a mistake? And if it decides once per second?',
          'You have one perfect lap. You may add two more perfect laps, or replace your lap by one disturbed lap. What do you choose, and why?',
          'Half of the teachers go left (−0.6), half go right (+0.6). Which answer has the smallest squared error, and why is it a bad answer?',
          'An arm must wait 0.4 s until its gripper is closed. A copy with single commands often waits too long. Why? What helps?',
        ],
      },
      {
        name: 'examples and tests',
        notes: quizNotes('next slide'),
        ask: [
          'You have time for 60 demonstrations with a cup. Where do you put the cup, and what do you keep the same?',
          'All your recordings begin with three seconds without movement. What will the robot probably do? What do you do?',
          'A robot passes 20 of 20 tests. What can you say about its failure rate?',
          'A has 6 of 10 successes, B has 8 of 10. A friend writes: “A and B are equally good.” Another one: “B is better.” What do you write?',
        ],
      },
    ],
    [
      '0.99 multiplied 200 times by itself: about 13 of 100. With 10 decisions: 90.',
      'The disturbed lap: 94 against 71 of 100 on average in our tests. It shows the way back.',
      '0, the average of the teachers at this place. It leads into the tree.',
      'All pictures of the pause look the same. A long piece contains the end of the pause.',
      'After every recording at another place, from a random list. Keep the style.',
      'It may wait for ever in the first picture. Cut the quiet start, keep the original files.',
      'Rule of three: probably below about 3 / 20 = 15%, if the conditions stay the same.',
      '“Our test was too small to tell A and B apart.” (14 successes, dealt out by chance: 63%.)',
    ],
    `ANSWERS (4 min)
1. 0.99^200 = 0.134. 0.99^10 = 0.904.
2. Webots, 100 exams for each copy: three perfect laps 71 (30 copies), one disturbed lap 94 (50 copies). The number of pictures is 1,343 against 448. In the exercise with SEED = 1: 51 and 97.
3. Error of 0: 0.36 in each case. Error of +0.6: 0 or 1.44, average 0.72.
4. In our test single commands were good in 52 percent of the tries on average, with copies between 0 and 97. Pieces of 1.5 seconds: 99.7 percent.
5. Our test: 60 at one place work on 42 percent of the table on average, 20 at different places on 99.6 percent.
6. In the study with the felt ball the arm did not start in 106 of 110 tests. After the cut: 15 of 150. Not every method has this problem: ACT always started.
7. An upper limit with 95 percent confidence. Exactly: 1 - 0.05^(1/20) = 13.9 percent. The rule of three says 15. It is no guarantee.
8. The first friend mixes up "no difference found" and "equal". The second one believes a difference that chance often makes.`,
  );

  D.terms(
    [
      ['Imitation learning', 'Learning from examples that somebody shows. Also: learning from demonstration.', 'D2.3'],
      ['Demonstration', 'One recording of the task from beginning to end: what the robot saw and what it was told to do.', 'D2.3'],
      ['Behaviour cloning', 'The simplest imitation: learn “what would the teacher do for this picture?” from stored pairs.', 'D2.3'],
      ['Nearest neighbours', 'A learner that stores all examples and answers with the average of the most similar ones.', 'D2.3'],
      ['Distribution shift', 'The robot meets situations that are not in its examples, because its own mistakes lead it there.', 'D2.3'],
      ['DAgger', 'The copy drives, the teacher says what would have been right, and these new pairs are added to the examples.', 'D2.3'],
      ['Disturbed teacher', 'Somebody disturbs the teacher during the demonstration, so that the recording contains the way back. Also: noise injection.', 'D2.3'],
      ['Causal confusion', 'The copy finds a rule that fits the recordings but names the wrong reason.', 'D2.3'],
      ['Multimodal data', 'Examples with several good answers for the same situation. Their average can be a bad answer.', 'D2.4'],
      ['Squared error', 'The difference between two numbers, multiplied by itself. A network that makes it small answers with the average.', 'D2.4'],
      ['Action chunk', 'A piece of movement: the network answers one picture with many commands for the next moments.', 'D2.4'],
      ['ACT', 'Action chunking with transformers. A network from 2023 that answers with pieces of movement.', 'D2.4'],
      ['Diffusion', 'A method that starts with noise and cleans it step by step until a picture or a movement remains.', 'D2.4'],
      ['Diffusion Policy', 'A robot controller that makes its pieces of movement with diffusion.', 'D2.4'],
      ['Teleoperation', 'A person controls the robot from a distance, for example with a second arm or with glasses.', 'D2.5'],
      ['Leader and follower', 'Two arms of the same shape. The person moves the leader, the follower does the work.', 'D2.5'],
      ['Embodiment gap', 'The difference between the body in the recording and the body of the robot that learns from it.', 'D2.5'],
      ['Data sheet', 'One page that says what is in a data set, who may use it, how it was measured and how it is deleted.', 'D2.5'],
      ['Personal data', 'All information about a person who can be recognised, for example a face or a voice.', 'D2.5'],
      ['True rate', 'The share of successes in very many tests under the same conditions. We can only narrow it down.', 'D2.9'],
      ['Range (95%)', 'Calculated from the tests. If we do this again and again, about 95 of 100 such ranges contain the true rate. Also: confidence interval.', 'D2.9'],
      ['Rule of three', 'After n tests without a failure, the failure rate is probably below 3 divided by n (95% confidence).', 'D2.9'],
      ['p-value', 'Deal the counted successes out to both robots by chance: how often is the difference as large as ours, or larger?', 'D2.9'],
      ['Blind test', 'The person who prepares and judges the test does not know which program is running.', 'D2.9'],
    ],
    `WORDS OF THIS LECTURE (for reading at home)
All words that were explained in this lecture, with the topic where they appear first. The glossary of the book contains them, too, with the Turkish terms.`,
  );

  D.sources(
    [
      { head: 'Studies with numbers on the main slides', ids: ['pomerleau1988', 'pomerleau1991', 'bojarski2016', 'ross2011', 'laskey2017', 'dehaan2019', 'luo2025', 'zhao2023', 'chi2023', 'cowling2026', 'chi2024', 'lin2025scaling', 'mandlekar2021'] },
      { head: 'Data sets and tools (state of December 2026)', ids: ['openx2024', 'oxe_table', 'agibot2025', 'robomind2025', 'khazatsky2024', 'walke2023', 'fastumi2025', 'egocentric100k', 'ye2026', 'lerobot071', 'lerobot_v3', 'gebru2021'] },
      { head: 'Tests and laws', ids: ['brown2001interval', 'hanley1983', 'newcombe1998', 'snyder2025', 'kressgazit2024', 'kvkk6698', 'eu2016-679'] },
      {
        head: 'Go deeper',
        ids: ['ross2010', 'kelly2019', 'wang2019planview', 'foster2024', 'simchowitz2025', 'spencer2021', 'ng2000', 'abbeel2004', 'ziebart2008', 'ho2016gail', 'christiano2017', 'act_program', 'ho2020ddpm', 'song2021ddim', 'chi2025ijrr', 'mcnemar1947', 'henderson2018', 'agarwal2021'],
      },
      {
        head: 'Made for this course',
        lines: [
          'Car: exercise D2_2 in Webots R2027a. Other own results: simple simulations',
          'Charts with numbers from papers: drawn by us',
        ],
      },
      { head: 'Robot models and icons', ids: [['menagerie', 'ALOHA 2 (BSD-3-Clause licence) and SO-101 (Apache 2.0 licence). Robot models keep the licence of their makers'], 'material_icons'] },
    ],
    `SOURCES
Figures and animations without a source line were drawn, simulated or rendered for this course. You may change and reuse our own drawings and charts. The robot models keep the licence of their makers, and the icons (Material Design icons) have the Apache 2.0 licence.

PREPRINTS in the list (December 2026) have not been checked by reviewers. We say so on the slides.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  s = D.deepOpener(
    [],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need probability, sums and the notation of the main slides. The items continue the numbers of part 1 (D2.G1 to D2.G14).

The measured values come from D2/D2_part2_deeper_numbers.py, D2_part2_average_against_diffusion.py, D2_part2_pieces_of_movement.py and D2_part2_webots_copies.py.

Related items in other lectures: B2.G25 (formulas for success rates), D2.G9 (learning from old recordings with rewards), D3.G4 (flow and diffusion in large models), E4.G10 (one way of testing).`,
  );
  [
    ['D2.G15', 'Why errors add up', 'Two bounds, a small model, newer results'],
    ['D2.G16', 'From movements to a wish', 'Inverse reinforcement learning'],
    ['D2.G17', 'Action chunks in detail', 'Training of ACT, average, pauses'],
    ['D2.G18', 'Diffusion policy in detail', 'Noise plan, loss, steps, settings'],
    ['D2.G19', 'Copycats and shortcuts', 'When more input makes a copy worse'],
    ['D2.G20', 'How success grows with data', 'Places, repetitions, teachers'],
    ['D2.G21', 'What is an action?', 'Four choices, delays'],
    ['D2.G22', 'Data sets', 'Questions, licences, deletion'],
    ['D2.G23', 'Is B better than A?', 'Exact test, pairs, looking early'],
    ['D2.G24', 'Trainings and tests', 'Two kinds of chance'],
  ].forEach((q, i) =>
    s.addText(
      [
        { text: q[0] + '   ', options: { bold: true, color: X.P, fontSize: 15 } },
        { text: q[1], options: { bold: true, color: X.W, fontSize: 15, breakLine: true } },
        { text: q[2], options: { color: 'C9D2DA', fontSize: 14 } },
      ],
      { x: i < 5 ? 5.2 : 9.2, y: 0.95 + (i % 5) * 1.05, w: 3.9, h: 0.75, margin: 0, valign: 'middle', isTextBox: true, objectName: 'goto:' + q[0] },
    ),
  );
  const wide = (s, eq, y, h, fs = 22) => {
    D.card(s, 0.6, y, 12.13, h);
    D.eq(s, P + 'eq_' + eq, 0.85, y, { fs, w: 11.6, h });
  };
  const body = (s, t, y, h, o = {}) => D.txt(s, t, { x: 0.6, y, w: 12.13, h, fontSize: 17, paraSpaceAfter: 7, ...o });

  // ---- G15
  s = D.deep(
    'D2.G15',
    'Title only',
    'Why errors add up: two bounds',
    null,
    `TWO BOUNDS
T is the number of steps, epsilon the probability of a wrong action in a state that the teacher visits, J the expected sum of costs, with costs between 0 and 1 for each step.

FIRST BOUND (Ross and Bagnell, 2010; Theorem 2.1 in Ross and others, 2011). epsilon is an average over all steps of the teacher's drives. The proof: let e_t be the probability of a wrong action at step t of a teacher's drive, so e_1 + ... + e_T = T x epsilon. The first mistake happens at step t with probability at most e_t. In the worst case the T - t + 1 steps from there on cost 1 each, and this is at most T. Sum: at most T x (e_1 + ... + e_T) = T^2 x epsilon. If the risk is the same in every step, the sum is only about half of it.

SECOND BOUND (Ross, Gordon and Bagnell, 2011, Theorem 3.2). DAgger trains on the states that the copy itself visits. u says how much one wrong action can raise the cost of the rest of the drive, if the teacher drives from then on. The theorem says: at least one of the policies of all rounds keeps the bound. Its assumptions:
1. The training loss is bounded and strongly convex, and it is never smaller than the count of wrong actions (0 or 1 for each step).
2. epsilon_N is this loss, and not the share of wrong actions itself: the smallest average loss that one fixed policy of the class could have had, chosen afterwards, on the states of ALL rounds.
3. The teacher may help with the driving in the first rounds, but its share must fall quickly, at least like (1 - alpha)^(i-1) in round i.
4. Each round has unlimited examples, and the number of rounds N grows about like u T (without logarithms).

"NO REGRET" IS NOT ENOUGH. It means: over many rounds the average loss comes as close as you like to the loss of the best fixed policy. The bound also needs a speed. With a strongly convex loss the distance falls about like 1/N, and u T rounds leave a rest of O(1). If it fell only like 1/sqrt(N), u T rounds would leave a rest that grows like sqrt(u T).

LIMITED EXAMPLES (Theorem 3.4): with a fixed number of drives in each round, N grows like u^2 T^2 log(1/delta). The bound then holds with a probability of at least 1 - delta, and epsilon_N is replaced by the loss on the recorded drives.

OUR CAR uses nearest neighbours. This is no training with a strongly convex loss, so the theorem does not cover it.

IF u IS SMALL, the teacher can repair a mistake quickly. If one mistake ends everything, u is as large as T, and DAgger has no advantage in this bound either.`,
  );
  wide(s, 'G15_bc', 1.35, 0.95, 24);
  wide(s, 'G15_dagger', 2.42, 0.95, 24);
  D.table(
    s,
    [
      ['Symbol', 'Meaning'],
      ['J, T', 'expected cost of one drive (each step costs 0 to 1), number of steps'],
      ['[[k|ε]]', 'share of wrong actions, average over all steps **where the teacher goes**'],
      ['[[k|ε]] with N', 'smallest average training loss of one fixed policy, **where the copies of all N rounds go**'],
      ['u', 'how much one mistake raises the later cost at most, if the teacher drives afterwards'],
    ],
    { x: 0.6, y: 3.55, w: 12.13, colW: [1.5, 10.63], fs: 16.5, rowH: [0.42, 0.42, 0.42, 0.42, 0.42] },
  );
  body(s, 'First bound: after a mistake every later step may cost 1. Second bound: it holds for one of the N policies, with about uT rounds, unlimited examples in each round and a strongly convex loss (exact conditions: notes).', 5.75, 0.85);
  src(s, cites('ross2010', 'ross2011'), 0.6, 6.66);

  s = D.deep(
    'D2.G15',
    'Text left',
    'A small model of the two cases',
    [
      'A copy makes a mistake in 1% of its steps. We count the lost steps in a drive of T steps.',
      '**No way back:** after the first mistake everything is lost. The loss grows like T² for short drives, and like T for long ones.',
      '**Way back:** a mistake costs 5 steps, then the copy is on the road again. The loss grows like T from the beginning.',
      'The numbers in brackets are the bounds. For long drives the first one is far too high: it allows more lost steps than there are.',
    ],
    `THE MODEL
It shows the two kinds of growth. It is no test of DAgger: nothing learns here, the risk of a mistake and the way back are simply given. For this model u is the number of lost steps, 5.
Program: D2/D2_part2_deeper_numbers.py. The first mistake is drawn from a geometric distribution with p = 0.01.

THE FORMULA: the first mistake comes at step t if t - 1 steps were right and this one is wrong, so its probability is 0.99^(t-1) x 0.01. Then T - t + 1 steps are lost. For T = 200 the sum is 114. The limit on the right side leaves out the factor 0.99^(t-1), and gives 201. For short drives both are nearly equal.

NUMBERS for T = 25, 50, 100, 200, 400, 800:
no way back: 3.0, 11, 37, 114, 303, 701; bound epsilon T^2: 6.25, 25, 100, 400, 1,600, 6,400.
way back of 5 steps: 1.1, 2.3, 4.7, 9.6, 19, 38; bound u epsilon T with u = 5: 1.25, 2.5, 5, 10, 20, 40.

T = 200 is one exam of our car: ten seconds with 20 decisions per second. The share of drives without any mistake is 0.99^200 = 13 percent.

THE CAR IS BETWEEN THE TWO CASES: it comes back from some pushes and not from others. The model does not predict its success rate.`,
  );
  {
    const e = NUM.deeper.errors,
      f = (v) => (v < 10 ? v.toFixed(1) : Math.round(v).toLocaleString('en-US'));
    D.table(
      s,
      [
        ['Steps T', 'Lost, no way back (bound)', 'Lost, way back (bound)', 'Without a mistake'],
        ...[1, 2, 3, 4, 5].map((i) => [String(e.T[i]), `**${f(e.no_way[i])}**  (${f(e.bound[i])})`, `**${f(e.way[i])}**  (${f(e.bound_back[i])})`, e.perfect[i] < 0.1 ? '0.03%' : `${Math.round(e.perfect[i])}%`]),
      ],
      { x: 5.7, y: 1.4, w: 7.03, colW: [1.1, 2.3, 2.1, 1.53], fs: 17, rowH: [0.8, 0.58, 0.58, 0.58, 0.58, 0.58] },
    );
  }
  D.card(s, 5.7, 5.3, 7.03, 1.1);
  D.eq(s, P + 'eq_G15_why', 5.9, 5.3, { fs: 17, w: 6.6, h: 1.1 });
  src(s, OWN, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G15',
    'Title only',
    'Newer results: when is copying really worse?',
    null,
    `NEWER RESULTS
FOSTER, BLOCK, MISRA (NeurIPS 2024): they measure the error in another way, with the logarithmic loss (the network gives probabilities). If the class of networks contains the teacher and the total reward of a task is limited, the number of examples that plain copying needs does not grow with the length of the task. In this sense corrections do not always win.

SIMCHOWITZ, PFROMMER, JADBABAIE (COLT 2025): continuous actions, a stable system and a smooth teacher without chance. Every smooth copy without chance can have an error that is exponentially larger in the length of the task than the error on the examples. The ways out that they name fit to today's practice: pieces of movement, policies with chance such as diffusion, and examples that are spread around the path of the teacher.

SPENCER AND OTHERS (2021, preprint): three cases. Easy: the teacher has visited everything that matters, and copying with enough data works. Medium: the copy stays near the teacher's states, and a simulator helps. Hard: the copy goes to states that the teacher never visits; then a teacher must answer there.

READ THE CONDITIONS: the four results do not contradict each other. They make different assumptions about the loss, the class of networks and the system.`,
  );
  D.table(
    s,
    [
      ['Result', 'Conditions', 'What follows'],
      ['Ross and Bagnell, 2010', 'costs from 0 to 1, right or wrong actions', 'copying can lose up to ε T² steps'],
      ['Foster and others, 2024', 'logarithmic loss, network can copy the teacher, limited total reward', 'the number of examples need not grow with T'],
      ['Simchowitz and others, 2025', 'continuous actions, smooth copy without chance', 'the error can grow exponentially with T'],
      ['Spencer and others, 2021', 'three cases: how far does the copy leave the places of the teacher?', 'only the hardest case needs a teacher there'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 4.9, 4.13], fs: 17, rowH: [0.48, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'For our car: a push leads to places outside of the lap. **A disturbed lap** spreads the examples around it.', 0.6, 5.35, 12.13, 1.05, 17.5);
  src(s, cites('ross2010', 'foster2024', 'simchowitz2025') + '; ' + cites('spencer2021') + ', preprint', 0.6, 6.6);

  // ---- G16
  s = D.deep(
    'D2.G16',
    'Title only',
    'From movements to a wish',
    null,
    `INVERSE REINFORCEMENT LEARNING
Reinforcement learning (part 1): the reward is given, the behaviour is wanted. The inverse problem: the behaviour is given, the reward is wanted. A. Ng and S. Russell formulated it in 2000 and showed the difficulty at once: many rewards explain the same behaviour. A reward of zero everywhere explains every behaviour.

MAXIMUM ENTROPY (B. Ziebart and others, 2008): among all probability distributions that have the same average counts as the teacher, take the one that assumes least. This gives the formula. A way that costs 1 more is e = 2.7 times less probable. The first use: routes of taxi drivers.

THE GRADIENT is easy to read: if the model walks through more mud than the teacher, mud must become more expensive.

COST AND REWARD: cost = -reward.

WHY NOT COPY DIRECTLY? The wish can be used in a new world, where the movements of the teacher do not fit. The price: we must be able to plan or to practise with the wish, in a model of the world or in a simulator.

NAMES: IRL, inverse optimal control. Relatives on the next but one slide.`,
  );
  cards(
    s,
    [
      ['Copying', 'asks: what did the teacher **do** here?', X.A],
      ['Inverse reinforcement learning', 'asks: what did the teacher **want**?', X.T],
    ],
    0.6,
    1.35,
    12.13,
    1.15,
    { gap: 0.2, f1: 19, f2: 17 },
  );
  wide(s, 'G16_maxent', 2.65, 1.05, 22);
  wide(s, 'G16_grad', 3.85, 1.05, 22);
  body(
    s,
    [
      'Cheap ways are more probable than expensive ones. Z makes the sum of all probabilities 1.',
      'Learning: if the model visits mud more often than the teacher, [[k|w₂]] grows.',
      'Many wishes explain the same walks. The formula chooses the probabilities that assume least.',
    ],
    5.05,
    1.5,
    { paraSpaceAfter: 5 },
  );
  src(s, cites('ng2000', 'ziebart2008'), 0.6, 6.66);

  s = D.deep(
    'D2.G16',
    'Text left',
    'A wish works in a new world',
    [
      'A world of 9 × 9 fields. Grass costs 1, mud costs 6 more. The teacher walks the cheapest way to the flag, 20 times.',
      'Two copies: one remembers the **place**, the other one the **view** (mud around it, direction of the flag). A third learner looks for the wish and then plans.',
      'We test in new worlds: is the way as cheap as the way of the teacher?',
      'The third learner knows the price of grass and learns the extra price of mud: 2.0 to 6.1 instead of 6. Several prices explain the same walks.',
    ],
    `THE TEST
Program: D2/D2_part2_deeper_numbers.py. WHAT THE THIRD LEARNER KNOWS: every field costs 1. Only the extra price of mud is learned. Its model says: the probability of a way falls with e^(-cost/0.5); the number 0.5 (the "temperature") is our choice. It says how strictly the teacher is expected to take the cheapest way. With another number the found price can be another one. (If ALL prices and the temperature are doubled, the probabilities stay the same. Here this cannot happen, because the price of a field is fixed at 1.) A world is used as a lesson only if at least 5 of the 20 walks make a detour around mud.
30 lessons. Each lesson: 20 walks in one world, then 50 new worlds with 4 starts each, together 6,000 starts. A walk counts as good if it reaches the flag and is as cheap as the best way.

RESULTS, average of 30 lessons (lowest to highest): copy of the place 6.5 percent (3 to 12), copy of the view 30.3 (9.5 to 52), plan with the learned wish 97.7 (93 to 100). Learned price of mud: 2.0 to 6.1, middle one 3.1.

THE COMPARISON IS NOT QUITE FAIR: the third learner gets more knowledge. It is told that only the number of fields and of mud fields can matter, and it has a perfect map of the new world for planning. This is the point of the method: it moves the difficulty from the examples to the model of the world.

IN THE PICTURE: left, eight of the 20 walks. Right, a new world; the copy of the view walks into the mud and never arrives.`,
  );
  await fig(s, A + P + 'G16_wish.png', 'Two maps with grass and mud: on the left the teacher walks around the mud; on the right, in a new world, the copy walks into the mud and the plan with the learned wish goes around it', {
    cap: 'Left: the lesson. Right: one of the new worlds.',
  });
  {
    const q = NUM.deeper.irl;
    [
      [`${Math.round(q['copy of the place'][0])}%`, 'copy of the place', X.A],
      [`${Math.round(q['copy of the view'][0])}%`, 'copy of the view', X.A],
      [`${Math.round(q.wish[0])}%`, 'plan with the wish', X.T],
    ].forEach((r, i) => big(s, 5.7 + i * 2.39, 5.6, 2.25, r[0], r[1], r[2], 0.87 + 0.25));
  }

  s = D.deep(
    'D2.G16',
    'Title only',
    'Relatives of this idea, and its limits',
    null,
    `RELATIVES
APPRENTICESHIP LEARNING (P. Abbeel and A. Ng, 2004): do not look for the true reward. Look for a behaviour whose average features (time on the grass, distance to other cars) are the same as those of the teacher. If the reward is a weighted sum of these features, the behaviour is then about as good as the teacher's.

GAIL, generative adversarial imitation learning (J. Ho and S. Ermon, 2016): a second network, the judge, learns to tell the teacher from the copy. The score of the judge, a number, becomes the reward of the copy: high where the judge takes it for the teacher. It needs few demonstrations and many tries.

PREFERENCES (P. Christiano and others, 2017): people compare two films. This is in part 1, topic D2.7. Learning from corrections during the work comes in lecture D5.

LIMITS
- The features must be chosen, or learned from very many examples.
- Each step of the learning needs a solution of the forward problem (planning or practice).
- What is assumed about the person differs. Behaviour cloning and GAIL want to do the same as the teacher, good or bad. Maximum entropy assumes that better ways are more probable. Apprenticeship learning promises to be about as good as the teacher. For preferences nobody has to be able to show the task: people only have to say, without too many contradictions, which of two films is better.
- The found reward is not unique. Test the behaviour, and do not trust the numbers of the reward.`,
  );
  D.table(
    s,
    [
      ['Method', 'What it learns', 'What else it needs'],
      ['**Behaviour cloning**', 'an answer for each picture', 'nothing'],
      ['**Maximum entropy**, 2008', 'prices for features', 'a map or a model for planning'],
      ['**Apprenticeship learning**, 2004', 'a behaviour with the same average features', 'a simulator or a model, features'],
      ['**GAIL**, 2016', 'a judge and a behaviour that the judge cannot tell from the teacher', 'very many tries'],
      ['**Preferences**, 2017', 'a reward that explains the choices of people', 'comparisons instead of examples, and many tries'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.8, 4.7, 3.63], fs: 17, rowH: [0.48, 0.55, 0.62, 0.62, 0.78, 0.62] },
  );
  key(s, 'With examples a copy can hardly be better than its teacher. For preferences nobody has to show the task. Several rewards fit: **test the behaviour, not the reward.**', 0.6, 5.4, 12.13, 0.95, 17.5);
  src(s, cites('ziebart2008', 'abbeel2004', 'ho2016gail', 'christiano2017'), 0.6, 6.6);

  // ---- G17
  s = D.deep(
    'D2.G17',
    'Title only',
    'How ACT is trained',
    null,
    `TRAINING OF ACT
ACT is trained as a conditional variational autoencoder. A second small network, the encoder q, sees the piece of the teacher and the joint angles, and writes a short summary z of the STYLE: faster or slower, a bit more from the left. The main network gets the pictures, the joint angles and z, and must give the piece.

FIRST TERM: the absolute difference between the piece of the teacher and the answer (L1). The authors say that it models the movements more exactly than the squared error.
SECOND TERM: it keeps z close to a standard normal distribution, so that z cannot carry too much. beta = 10.

ON THE ROBOT z is set to zero, the middle of the distribution. So ACT gives ONE answer for one picture. It is good for one style, not for a choice between left and right.

HOW MUCH DOES z HELP? In simulation with human demonstrations: 35.3 percent with it, 2 percent without. With demonstrations of a program there was almost no difference.

SETTINGS from the paper: 4 encoder and 7 decoder layers, width 512, 8 heads, pieces of 100, learning rate 0.00001, batch 8, dropout 0.1, about 80 million weights.`,
  );
  wide(s, 'G17_loss', 1.35, 1.1, 24);
  D.table(
    s,
    [
      ['Part', 'Meaning'],
      ['[[s|a]] with t : t+k', 'the piece of the teacher: k = 100 commands for 14 motors'],
      ['[[a|â]]', 'the answer of the network, made from four pictures, the joint angles and z'],
      ['z', 'a short summary of the style. In the training it comes from the encoder q. **On the robot it is 0**'],
      ['β, D with KL', 'keeps z close to a standard normal distribution; β = 10'],
    ],
    { x: 0.6, y: 2.65, w: 12.13, colW: [2.4, 9.73], fs: 17, rowH: [0.44, 0.52, 0.52, 0.75, 0.52] },
  );
  body(s, ['With demonstrations of people the variable z was important: 35.3% success with it, 2% without it (simulation).', 'With z = 0 one picture has **one** answer. ACT fits fine work in one style, not a choice between two ways.'], 5.6, 0.95, { paraSpaceAfter: 5 });
  src(s, `${cites('zhao2023')}. ${AUTH}`, 0.6, 6.62);

  s = D.deep(
    'D2.G17',
    'Text left',
    'Averaging many opinions about now',
    [
      'If the network answers at every step, there are up to k opinions about the present moment. The oldest is k − 1 steps old.',
      'ACT weights them with w = exp(−m i), and i = 0 is the **oldest** one. The published program uses m = 0.01.',
      'With k = 100 the newest opinion still has 37% of the weight of the oldest. The average opinion is 58 steps old: **1.2 seconds**.',
      'So the movement is smooth, but it reacts late. In the study the averaging brought 3.3 points.',
    ],
    `TEMPORAL ENSEMBLE
CALCULATED: weights exp(-0.01 i) for i = 0 ... 99. Newest weight: exp(-0.99) = 0.37. The weighted average of i is 41.3, so the average age is 99 - 41.3 = 57.7 steps, at 50 steps per second 1.15 s.

m = 0.01 stands in the program of the authors (file imitate_episodes.py, version 76cf30b of March 2023). A smaller m gives newer opinions relatively more weight; for m = 0 all opinions count the same. For a negative m the newest opinion would count most.

THE NUMBER 3.3 percentage points: average gain for ACT in the study. For another method in the same comparison (nearest neighbours in pictures) the averaging made the result worse.

AN AVERAGE AGAIN: if two opinions want to go around the tree on different sides, their average is in the middle. The averaging is safe only if the opinions agree about the way. Diffusion policies therefore usually execute one piece and do not average.

A YOUNGER WAY for the change from one piece to the next: real-time chunking, lecture D3.`,
  );
  D.card(s, 5.7, 1.4, 7.03, 1.35);
  D.eq(s, P + 'eq_G17_ens', 5.85, 1.4, { fs: 20, w: 6.7, h: 1.35 });
  lines(
    s,
    Array.from({ length: 100 }, (_, i) => i),
    [['weight', Array.from({ length: 100 }, (_, i) => Math.exp(-0.01 * (99 - i))), 't']],
    5.7,
    2.9,
    7.03,
    2.75,
    { title: 'Weight of an opinion, by its age in steps', xt: 'age of the opinion (steps of 20 ms)', xu: 20, xf: '0', lo: 0, hi: 1, unit: 0.25, fmt: '0.00', x1: 100, alt: 'Line chart: the weight rises from 0.37 for the newest opinion to 1 for the oldest one, 99 steps old' },
  );
  key(s, 'The oldest opinion counts 2.7 times as much as the newest one.', 5.7, 5.75, 7.03, 0.65, 16.5);
  src(s, cites('zhao2023', 'act_program'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D2.G17',
    'Text left',
    'Why single commands do not get through a pause',
    [
      'During the pause the place of the hand is the same. It does not say how long the hand has waited.',
      'A small network with one command gives the average of “wait” and “go up”: a very slow start. Its timing depends on accidents of the training.',
      'With a piece of 30 commands the time is counted **inside** the piece: wait, and then go up.',
      'In theory the state is incomplete here: the time since the arrival is missing.',
    ],
    `THE PAUSE IN DETAIL
Program: D2/D2_part2_pieces_of_movement.py. 60 demonstrations. The hand starts at a random distance, needs 0.5 to 1 s to the cup, waits 0.4 to 0.8 s, and goes up. A gripper would need 0.4 s to close; gripper and cup themselves are not simulated. A small network gets the noisy place of the hand and answers with K commands. Test: did the hand stay at the cup for at least 0.4 s without a break, and is it up after 5 s? 50 copies, 200 tests each.

AVERAGE (lowest to highest copy), by the length of the piece: 1 command 52.4 percent (0.5 to 97); 2: 37.5 (3.5 to 85); 5: 50.6 (35.5 to 69); 10: 78 (67.5 to 88); 15: 81.8 (64 to 92.5); 20: 85.4 (75 to 99.5); 30: 99.7 (94 to 100); 40: 99.8 (94.5 to 100).

THE RESULT IS NOT MONOTONE: two commands are a little worse than one on average. We have no proof for the reason; the spread between the copies is large in both cases.

IN THE LANGUAGE OF PART 1: the place of the hand is not a Markov state. Remedies: a longer piece, a memory in the network, a clock as an input, or a sensor that says "the gripper is closed". The last one is the best engineering.`,
  );
  D.txt(s, 'Good tries (%), all lengths that we tested', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  ranges(
    s,
    [1, 2, 5, 10, 15, 20, 30, 40].map((k) => [`${k} command${k > 1 ? 's' : ''}`, NUM.pieces.pause[k], k < 10 ? X.A : k < 30 ? X.P : X.T, NUM.pieces.pause[k].mean.toFixed(NUM.pieces.pause[k].mean > 99 ? 1 : 0)]),
    5.7,
    1.9,
    7.03,
    { label: 1.6, right: 0.85, step: 0.48, fs: 15 },
  );
  cap(s, '1 command = 0.05 s. Bar: average of 50 copies. Black line: worst to best copy.', 5.7, 5.85, 7.03, 0.4);
  src(s, `${OWN} Simple simulation of a hand.`, 5.7, 6.5, 7.03);

  // ---- G18
  s = D.deep(
    'D2.G18',
    'Title only',
    'Diffusion: the noise and the exercise for the network',
    null,
    `NOISE PLAN AND LOSS
x_0 is a clean piece of movement, for example 16 moments x 7 joints written as one long vector. beta_j is the variance of the noise that step j adds. alpha-bar_k is the product of all (1 - beta_j) up to k, the square of the factor in front of the movement. So we can jump from x_0 to any step k at once; no loop is needed in the training.

THE EXERCISE FOR THE NETWORK: draw a clean piece, a step k and noise epsilon. Mix them. The network gets x_k, the number k and the condition o (pictures, joint angles). It must guess epsilon. The loss is the simple version of Ho, Jain and Abbeel (2020). It drops the weights of the exact likelihood bound; the authors found better pictures with it.

WHY THE NOISE AND NOT THE MOVEMENT? Both are possible: from x_k and epsilon you can calculate x_0. Other programs predict x_0 or a mixture of both (v-prediction).

THE CONDITION o: the network must run many times for one plan, but the pictures have to be processed only once. This saves much time.

HOW MUCH OF x_k IS MOVEMENT? If the values of the clean movements have a variance of 1, alpha-bar is also the share of the variance that belongs to the movement. Otherwise it is not. In our tree model alpha-bar is 0.63 after 16 steps, but the share is 14 percent for the first point of the walk and 73 percent for the ninth, because the walks differ little at the start and much beside the tree.

LINK TO THE SCORE, the gradient of the logarithm of a density. Two densities must be told apart.
- For ONE known clean movement: the gradient of log q(x_k | x_0) is exactly -epsilon / sqrt(1 - alpha-bar), with the noise that we have drawn.
- For ALL movements that fit to o: the gradient of log p_k(x_k | o) is the same formula with the AVERAGE noise, the mean of all epsilon that are possible for this x_k and o. The network is trained with the squared error, so its guess is close to this average. That is why its guess divided by -sqrt(1 - alpha-bar) is an estimate of the second gradient. See D3.G4 for flow matching.`,
  );
  wide(s, 'G18_noise', 1.35, 1.1, 22);
  wide(s, 'G18_loss', 2.6, 1.0, 24);
  D.table(
    s,
    [
      ['Symbol', 'Meaning'],
      ['[[s|x₀]], [[a|ε]]', 'clean piece of movement of the teacher; noise with mean 0 and variance 1'],
      ['k, β, ᾱ', 'step 1 to K; variance of the noise added in one step; square of the factor in front of the movement'],
      ['[[t|ε]] with w', 'the network with weights w. It guesses the noise'],
      ['[[k|o]]', 'what the robot sees: camera pictures and joint angles. No noise is added to it'],
    ],
    { x: 0.6, y: 3.75, w: 12.13, colW: [2.0, 10.13], fs: 16.5, rowH: [0.42, 0.44, 0.44, 0.44, 0.44] },
  );
  body(s, 'It is ordinary learning with a squared error, so each guess is an average, too. But only a small step follows. After some steps only one of the ways still fits to the noisy movement, and the average no longer mixes left and right.', 6.0, 0.65, { fontSize: 16 });
  src(s, cites('ho2020ddpm', 'chi2023'), 0.6, 6.7);

  s = D.deep(
    'D2.G18',
    'Title only',
    'Back from noise to a movement',
    null,
    `SAMPLING
DDPM (Ho and others, 2020): start with x_K = noise. For k = K ... 1: guess the noise, take a part of it away, and add a little fresh noise z (not in the last step). The fresh noise is part of the theory: each step draws from a distribution.

DDIM (Song and others, 2021): first calculate from the guess what the clean movement would be, x-hat_0. Then add noise again, but only as much as belongs to a smaller step j. No fresh noise. j can be much smaller than k, therefore 10 steps can replace 100. The trained network stays the same.

OUR TEST (20 trainings, 200 walks each; walks that hit the tree): DDPM with 50 steps 0.0 percent. DDIM: 50 steps 0.2, 20 steps 0.7, 10 steps 1.6, 5 steps 5.5, 3 steps 18, 2 steps 50, 1 step 49.

ONE STEP: the best guess for x-hat_0 under the squared error is the average of all movements that fit to the noisy start x_K and to the condition. In our plan alpha-bar at the last step is 0.008, so x_K contains only 9 percent of the movement: it says almost nothing, and the average is close to the average over all ways. Close, not equal: 48.9 percent hits here, 52.4 for the network that averages. (With alpha-bar exactly 0 the formula for x-hat_0 cannot be used, because it divides by zero.)

IN THE FILM "Cleaning noise, step by step" the lines are drawn after each step of DDPM.`,
  );
  wide(s, 'G18_step', 1.35, 1.2, 21);
  wide(s, 'G18_ddim', 2.7, 1.2, 21);
  cards(
    s,
    [
      ['DDPM, 2020 (upper line)', 'Take away a part of the guessed noise, add a little fresh noise z. In the last step z = 0. All K steps are necessary.', X.T],
      ['DDIM, 2021 (lower line)', 'Calculate the clean movement, go back to a smaller step j. Large steps. This form has no fresh noise.', X.S],
    ],
    0.6,
    4.05,
    12.13,
    1.4,
    { gap: 0.2, f1: 18, f2: 16.5 },
  );
  body(s, 'In **one** step from almost pure noise, the best x̂₀ is close to the average of all movements that fit to the picture. In our test it hits the tree about as often as the averaging network: 49% and 52%.', 5.65, 0.9);
  src(s, cites('ho2020ddpm', 'song2021ddim') + '. Test: own calculation', 0.6, 6.62);

  s = D.deep(
    'D2.G18',
    'Title only',
    'Settings: the study and our small model',
    null,
    `SETTINGS
SOURCE: tables 7 and 8 of the long version of the paper (Chi and others, journal, 2025). The values are for the variant with a convolutional network; the transformer variant differs a little.

STEPS ON THE ROBOT: the text of the paper names 10 steps and 0.1 s on an RTX 3080; the table of settings lists 16 steps for the real tasks. Both are far below the 100 of the training.

THREE HORIZONS: the network sees the last 2 observations, plans 16 commands and executes 8 of them, in the real task of pushing a T-shaped block only 6. Executing 8 was best for most tasks in their comparison.

POSITION OR VELOCITY: with diffusion, position control gave better results than velocity control. For two older methods it was the other way round. The authors explain it so: with position commands there are more clearly different ways (more modes), and diffusion can handle them; and errors of velocity commands add up.

OUR MODEL: a walk of 16 points around a tree, condition: the start. Two layers of 256 neurons, 20,000 steps of training, 200 demonstrations. It is a toy to see the effect, no robot controller.

FOR A PROJECT: LeRobot has a Diffusion Policy with similar standard values. Change one thing at a time.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Diffusion Policy, 2023', 'Our tree model'],
      ['Input', '2 last pictures and joint positions', 'start of the walk'],
      ['One piece', '16 commands planned, 6 or 8 executed', '16 points of the walk'],
      ['Steps in the training', '100', '50'],
      ['Steps when it works', '10 to 16 on the robot (DDIM)', '50 (DDPM), or 1 to 50 (DDIM)'],
      ['Weights', '67 million, and 22 million for the pictures', 'about 77,000'],
      ['Time for one answer', '0.1 s on an RTX 3080', 'not measured'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 5.0, 4.23], fs: 17, rowH: [0.48, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, 'Diffusion worked better with commands that say **where** the hand should be than with commands that say how fast it should move.', 0.6, 5.55, 12.13, 0.9, 17.5);
  src(s, `${cites('chi2025ijrr')}, real tasks, convolutional variant. ${AUTH}`, 0.6, 6.6);

  // ---- G19
  s = D.deep(
    'D2.G19',
    'Title only',
    'Copycats: more input can make a copy worse',
    null,
    `CAUSAL CONFUSION
The copy sees x = (picture, extra input). The training rewards every rule that fits the recordings. It cannot see what is cause and what is effect.

BRAKE LIGHT, a thought experiment (de Haan, Jayaraman, Levine, 2019): in the recordings the light on the dashboard goes on when the driver brakes. "Light on -> brake" is right in nearly all pictures. On the road the copy does not begin to brake.

OWN LAST COMMAND, "copycat": at 20 commands per second the next command is nearly the last one. Predicting "the same again" has a tiny error on the recordings. J. Spencer and others (2021) describe the same loop: a copy that has once braked goes on braking.

SEVERAL PICTURES IN A ROW contain hints about the last command: from two pictures one can often see how the car has just moved. The hint is not exact (inertia, wind, delays), but it can be enough for the rule "the same again". Therefore a history can make copying worse, although it is useful for the task.

MEASURED IN DRIVING (D. Wang and others, 2019, Table II; quoted as Table 1 in de Haan), in a video game. Without the history of the car's path the network fitted the recordings less well: the perplexity, a measure of the misfit, was 0.989 against 0.834. But the driving was better: 269 against 145 metres between two interventions, and 3.4 against 6.5 collisions for every 100 metres. No person intervened: the driver program of the game took over when the car was stuck or stood still for 30 seconds. So a small error on the recordings can point in the wrong direction.

Try it in the exercise: give the learner its last steering as a 17th input ("Going further" in the README).`,
  );
  D.table(
    s,
    [
      ['Extra input', 'Rule that the copy finds', 'On the recordings', 'On the robot'],
      ['brake light (thought experiment)', 'light on: brake', 'nearly perfect', 'does not begin to brake'],
      ['own last command', 'the same again', 'very small error', 'late in every curve'],
      ['several pictures in a row', 'guess the last command, repeat it', 'small error', 'can be worse than one picture'],
      ['time since the start', 'at second 4: close the gripper', 'small error', 'closes also if the cup is elsewhere'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 3.9, 2.3, 2.83], fs: 17, rowH: [0.48, 0.62, 0.62, 0.78, 0.78] },
  );
  key(s, 'In the recordings the extra input is a **consequence** of what the teacher did. On the robot it is a consequence of what the copy did.', 0.6, 5.0, 12.13, 1.1, 18);
  src(s, `${cites('dehaan2019')}; ${cites('spencer2021')}, preprint. Last row: our example`, 0.6, 6.4);

  s = D.deep(
    'D2.G19',
    'Text left',
    'What helps against the wrong reason',
    [
      '**Leave it out.** Does the robot, not the error on the recordings, get better with this input?',
      '**Break the link.** Vary light, background and start. Then a shadow no longer predicts the answer.',
      '**Ask at the places of the copy.** With corrections (DAgger) the wrong rule makes visible mistakes.',
      '**Intervene.** Change one input by hand and look whether the action changes.',
    ],
    `REMEDIES
DE HAAN AND OTHERS (2019) learn a policy that can work with different subsets of the inputs. Then they find the right subset with a few tries in the real task or with questions to the teacher. The name for "change one thing and see what happens" in the theory of causes is an intervention.

A CHEAP TEST FOR A CAMERA ROBOT: cover one part of the picture (the clock, the window, the gripper) and look how much the action changes. If the action depends on the window, the copy has learned the wrong reason.

MORE DATA OF THE SAME KIND do not help: the wrong rule fits them, too. This is a difference from chance errors, which become smaller with more data.

PIECES OF MOVEMENT reduce the copycat problem: at a new picture the network must predict 100 commands, and "the same again" is a bad answer for the later ones. The authors of ACT name this as a reason (confounders within a piece).

LINK: D1 and D3 have the same problem for the recognition of objects: a network can learn the table instead of the cup.`,
  );
  H.rows(
    s,
    [
      ['Test', 'cover one part of the picture: does the action change?', X.S],
      ['Data', 'vary everything that must not matter', X.T],
      ['Loop', 'let the copy act, correct it there', X.A],
      ['Measure', 'success on the robot, not the error on recordings', X.OK],
    ],
    5.7,
    1.4,
    7.03,
    0.85,
    0.15,
    1.5,
    { f1: 18, f2: 17 },
  );
  key(s, 'More recordings of the same kind do not help: the wrong rule fits them, too.', 5.7, 5.5, 7.03, 0.9, 17.5);
  src(s, cites('dehaan2019', 'ross2011'), 5.7, 6.55, 7.03);

  // ---- G20
  s = D.deep(
    'D2.G20',
    'Text left',
    'Places and objects count more than repetitions',
    [
      'A team recorded more than 40,000 demonstrations with a gripper in the hand and made more than 15,000 tests on real robots.',
      'The gap to a perfect score fell with the number of **places and objects** like a power law. Twice as many: the gap shrinks to 62 to 67% of its size.',
      'With a fixed number of places, more demonstrations helped only up to a point.',
      'Their proposal: 32 places, each with its own object, 50 demonstrations each. New places then reached about 90%.',
    ],
    `DATA SCALING LAWS
SOURCE: F. Lin and others, ICLR 2025. Two tasks: pour water, arrange a computer mouse. The score counts the steps of a task that were reached (0 to 1), it is not a success rate. The test: new places and new objects.

THE LAW: gap = 1 - score = b x N^(-c). Fitted for pairs of place and object: pour water b = 1.07, c = 0.579; mouse b = 1.26, c = 0.683. Doubling N multiplies the gap by 2^(-c): 0.67 and 0.62.

CALCULATE for 32 pairs: gap 0.14 and 0.12, so scores of 0.86 and 0.88.

LIMITS: only six points for each line (1, 2, 4, 8, 16, 32), two tasks for the fit and two more for the check. The authors calculate that a score of 0.99 would need 1,191 pairs for the mouse task (with all digits of b and c; with the rounded ones above you get about 1,190 to 1,230), and say that nobody has tested this. The lines are valid only for the measured range, 1 to 32 pairs. Below one pair the formula would even give a negative score.

OUR SMALL EXPERIMENT with the cup shows the same order: 10 places with one demonstration each (89 percent of the table) are better than 60 demonstrations at one place (47 percent). The numbers cannot be compared.

"About 90 percent" is the result of the check with four tasks in 8 new places.`,
  );
  D.card(s, 5.7, 1.4, 7.03, 0.95);
  D.eq(s, P + 'eq_G20_law', 5.9, 1.4, { fs: 21, w: 6.6, h: 0.95 });
  lines(
    s,
    Array.from({ length: 125 }, (_, i) => 1 + i / 4),
    [
      ['pour water', Array.from({ length: 125 }, (_, i) => 100 * Math.min(1, 1.068 * (1 + i / 4) ** -0.579)), 's'],
      ['arrange a mouse', Array.from({ length: 125 }, (_, i) => 100 * Math.min(1, 1.263 * (1 + i / 4) ** -0.683)), 'a'],
    ],
    5.7,
    2.5,
    7.03,
    3.85,
    { title: 'Gap to a perfect score (%), fitted lines', xt: 'number of training pairs (place and object)', x0: 0, x1: 32, xu: 8, xf: '0', lo: 0, hi: 100, unit: 25, alt: 'Line chart: the fitted gap falls from about 100 percent with one pair to 14 and 12 percent with 32 pairs' },
  );
  src(s, `${cites('lin2025scaling')}. ${AUTH} Lines drawn from their formulas`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G20',
    'Text left',
    'Not every teacher is an equally good teacher',
    [
      'Another team let six people control a simulated arm: two with much experience, two with some, two with little.',
      'Copies learned from 100 demonstrations of each group. Between the best and the least experienced group they differed by 27 points in one task and by 35 in the other.',
      'So a small number of calm, uniform demonstrations can be worth more than many hurried ones.',
    ],
    `QUALITY OF THE TEACHERS
SOURCE: A. Mandlekar and others, CoRL 2021. Tasks "can" (put a can into a bin) and "square" (put a nut on a square peg), in simulation. Plain copying with 100 demonstrations of the "better" against the "worse" operators.

"WORSE" is the word of the paper for people with little practice with this device. It says nothing about the people.

WHAT MAKES A DEMONSTRATION GOOD FOR A LEARNER? Short, without pauses, one style, and no change of the plan in the middle. Mixtures of good and less good demonstrations were still useful for the networks with memory.

THE OTHER SIDE: perfect demonstrations do not show repairs (D2.3). Good for learning means: one calm style, and repairs that are shown on purpose.

OPERATORS ALSO LEARN: the 100th demonstration of a person is faster than the first. If you compare two networks, do not train one with the first and the other with the last recordings.

PEOPLE AND PAY: see the main slide "The people who show".`,
  );
  bar(s, ['Can into a bin', 'Nut on a square peg'], [27, 35], [H.HX.t], 5.7, 1.4, 7.03, 2.9, 'Difference between the two copies (points)', 'Bar chart: difference in success of 27 points for the can and 35 points for the nut', { max: 44, gap: 55 });
  key(s, ['**One calm style**, without pauses.', '**Repairs** shown on purpose.', '**Notes** about who has recorded what.'], 5.7, 4.5, 7.03, 1.75, 18);
  src(s, `${cites('mandlekar2021')}, simulation, 100 demonstrations each. ${AUTH}`, 5.7, 6.5, 7.03);

  // ---- G21
  s = D.deep(
    'D2.G21',
    'Title only',
    'What is an action? Four choices',
    null,
    `FOUR CHOICES
The same demonstration can be stored with different actions. A network trained with one kind cannot be used with another one.

WANTED JOINT ANGLES: exact for the arm that made the recording. The difference between wanted and measured angle makes the force, together with the stiffness of the controller (main slide "Store what the person wanted"). Another arm cannot use them.

HAND POSE IN THE FRAME OF THE BASE: any arm with the same reach can use it, with inverse kinematics. But if the base moves by 5 cm, all places are wrong by 5 cm.

DIFFERENCE FROM STEP TO STEP: needs no common origin. But small errors add up like the steps of a person with closed eyes.

HAND POSE RELATIVE TO THE HAND AT THE START OF THE PIECE: used by UMI (Chi and others, 2024). No calibration of the base is needed if the camera sits at the hand, and errors do not add up inside a piece. T is the pose of the hand as a 4 x 4 matrix (lecture A2).

ALSO TO DECIDE: rotation as quaternion, as angles or as the first two columns of the rotation matrix; the gripper as open/closed or as a width; the scaling of the numbers to a common range.`,
  );
  D.table(
    s,
    [
      ['Action', 'Good', 'Difficult'],
      ['**Wanted joint angles**', 'exact, keeps the push against a wall', 'fits one kind of arm only'],
      ['**Hand pose, seen from the base**', 'fits other arms, too', 'the base must stand exactly as before'],
      ['**Change from step to step**', 'needs no common origin', 'small errors add up'],
      ['**Hand pose, relative to the start of the piece**', 'no common origin, errors do not add up in a piece', 'the camera should sit at the hand'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.3, 4.0, 3.83], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.8] },
  );
  wide(s, 'G21_rel', 4.75, 0.95, 24);
  body(s, 'T is the pose of the hand as a 4 × 4 matrix, t₀ the moment at which the piece begins. The gripper in the hand uses this form.', 5.85, 0.6, { fontSize: 16.5 });
  src(s, cites('chi2024'), 0.6, 6.62);

  s = D.deep(
    'D2.G21',
    'Text left',
    'Delays: three clocks in one robot',
    [
      'A camera picture is old when it arrives. The joint angles are younger. The gripper starts late after a command.',
      'In recordings with a hand-held gripper, picture and movement belong to the same moment. On the robot they do not.',
      'So the program must **align** them, and throw away the first commands of a plan, which are already in the past.',
      'Without this, quick movements such as throwing suffer most.',
    ],
    `DELAYS
UMI (Chi and others, 2024) measures every delay of the system: camera, angles, arm, gripper. Their figure names about 100 ms for the arm and 120 ms for the gripper as an example. Commands are sent earlier by this time.

EXAMPLE, calculated: picture 50 ms old, network 100 ms, arm 100 ms. The first command that can still be executed in time belongs to 50 + 100 + 100 = 250 ms after the picture. With 50 commands per second these are 12.5 commands: throw away the first 13 of the piece.

HOW TO MEASURE THE DELAY OF A CAMERA: film a running clock on a screen, show the camera picture next to it, and take a photo of both. The difference is the delay of camera and screen. Lecture A3 has more ways.

IN THE EXERCISE the order is: the learner sees a picture and chooses its steering, then somebody turns the car, then the car drives 50 ms with the steering for the OLD picture. Only the next picture shows the push. This small detail changed the results of our own simple simulation, too: it now has the same order.

A HISTORY OF ANGLES must have the same spacing in time as in the training. Otherwise the network sees a wrong speed.`,
  );
  {
    const x0 = 5.95,
      u = 6.5 / 300;
    D.card(s, 5.7, 1.4, 7.03, 3.35);
    D.txt(s, 'Example: which command is still in time?', { x: 5.95, y: 1.5, w: 6.5, h: 0.4, fontSize: 17, bold: true });
    [
      ['picture travels, 50 ms', 0, 50, X.S],
      ['network thinks, 100 ms', 50, 150, X.T],
      ['arm reacts, 100 ms', 150, 250, X.A],
    ].forEach((r, i) => {
      const y = 2.1 + i * 0.62;
      s.addShape(S.roundRect, { x: x0 + r[1] * u, y, w: (r[2] - r[1]) * u, h: 0.45, rectRadius: 0.05, fill: { color: r[3] }, line: { type: 'none' }, objectName: r[0] });
      D.txt(s, r[0], i < 2 ? { x: x0 + r[2] * u + 0.12, y, w: 2.8, h: 0.45, fontSize: 16, valign: 'middle' } : { x: x0, y, w: r[1] * u - 0.12, h: 0.45, fontSize: 16, valign: 'middle', align: 'right' });
    });
    D.line(s, x0, 4.1, x0 + 6.5, 4.1, { w: 2, color: X.G });
    for (const v of [0, 100, 200, 300]) D.txt(s, v + ' ms', { x: x0 + v * u - (v === 300 ? 0.8 : v ? 0.4 : 0), y: 4.18, w: 0.8, h: 0.35, fontSize: 14, color: X.G, align: v === 300 ? 'right' : v ? 'center' : 'left' });
  }
  key(s, '250 ms, 50 commands per second: the first **13 commands** of the plan are already in the past.', 5.7, 4.95, 7.03, 1.25, 18);
  src(s, `Idea: ${cites('chi2024')}. The numbers are an example.`, 5.7, 6.5, 7.03);

  // ---- G22
  s = D.deep(
    'D2.G22',
    'Title only',
    'Questions for the data sheet of a robot data set',
    null,
    `THE LONGER LIST
T. Gebru and others (2021) order their questions into seven groups: motivation, composition, collection process, preprocessing and labelling, uses, distribution, maintenance. The table has all seven, in short words (distribution = passing on). The right column adds what a robot needs: calibration, delays, versions of the program.

A SECOND EXAMPLE to compare with our lap: DROID. Motivation: many places for one kind of arm. Composition: 76,000 recordings, 350 hours, 564 scenes. Collection: 50 people, 13 institutions, 12 months. Distribution: licence CC BY 4.0.

WHAT IS OFTEN MISSING in published robot data: the delay of the cameras, the meaning of the action (wanted or measured angle), the number of failed tries, and whether the people in the pictures have agreed.

A DATA CARD on a platform such as Hugging Face is a short form of the same idea. LeRobot stores the rate, the names of the joints and the shape of all values in a file that belongs to the data set.

FOR THE PROJECT: write the sheet together with the first 20 recordings, not at the end.`,
  );
  D.table(
    s,
    [
      ['Group', 'Questions', 'Special for robots'],
      ['**Purpose**', 'For which task, who paid for it?', 'Which robot, which gripper?'],
      ['**Contents**', 'How many? What is missing?', 'Failed tries, places, objects, light'],
      ['**Recording**', 'Who, when, on which legal ground?', 'Rate, **delays**, calibration files'],
      ['**Processing**', 'What was cut? Is the original kept?', 'Quiet start cut? Action = wanted or measured?'],
      ['**Use**', 'What is it not good for?', 'What is dangerous on another arm?'],
      ['**Passing on**', 'Who gets it, under which licence?', 'Films of people: who may see them?'],
      ['**Care**', 'Who answers questions?', 'Versions of program and robot'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.8, 5.2, 5.13], fs: 16, rowH: [0.44, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'A stranger must be able to use the data without calling you.', 0.6, 5.9, 12.13, 0.62, 17.5);
  src(s, `Groups shortened after ${cites('gebru2021')}; right column: ours`, 0.6, 6.64);

  s = D.deep(
    'D2.G22',
    'Title only',
    'What a licence allows, and what it does not say',
    null,
    `LICENCES, IN PLAIN WORDS (no legal advice)
State of December 2026, read on the project pages. Always open the page yourself: licences change, and a collection can contain parts with other conditions.

CC BY 4.0 (DROID, BridgeData V2, table of Open X-Embodiment): use, change and pass on, also for commercial use. You must name the source, link to the licence, and say what you have changed.
CC BY-NC-SA 4.0 (AgiBot World): not for commercial use. If you pass on a changed version, it must have the same licence.
APACHE 2.0 (RoboMIND, Egocentric-100K, FastUMI-100K, the program LeRobot): use, change and pass on; keep the licence text and the notes, and say in changed files that you have changed them. It was made for programs and contains rules about patents.
NO LICENCE ON THE PAGE happens often with small data sets. It does not mean "free": without permission you may usually not copy the data. Ask the authors.

"NON-COMMERCIAL" IS ABOUT THE USE, not about who you are: the licence asks whether the use is mainly for a commercial advantage or for payment. So a company is not always excluded, and a university is not always allowed. In doubt ask the owner.

WHAT A LICENCE DOES NOT SAY
- whether the people in the pictures have agreed. This is a question of data protection law and not of copyright.
- whether a trained network counts as a changed version of the data. This is discussed; the answer can differ between countries. Ask a lawyer before you sell a product.`,
  );
  D.table(
    s,
    [
      ['Licence', 'Example', 'Commercial use?', 'Conditions, in short'],
      ['**CC BY 4.0**', 'DROID, BridgeData V2', { t: 'yes', color: X.OK }, 'name source and licence, say what was changed'],
      ['**CC BY-NC-SA 4.0**', 'AgiBot World Beta', { t: 'no', color: X.A }, 'the same, and the same licence for changed versions'],
      ['**Apache 2.0**', 'RoboMIND, FastUMI-100K', { t: 'yes', color: X.OK }, 'keep licence text and notes, mark changed files'],
      ['**No licence on the page**', 'many small data sets', { t: 'ask', color: 'B9770E' }, 'without permission you may usually not copy it'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.75, 2.75, 1.93, 4.7], fs: 16.5, rowH: [0.48, 0.7, 0.7, 0.7, 0.7] },
  );
  cards(
    s,
    [
      ['The licence does not say', 'whether the people in the films have agreed.', X.S],
      ['It is discussed', 'whether a trained network is a changed version of its data.', X.T],
    ],
    0.6,
    5.0,
    12.13,
    1.4,
    { gap: 0.2, f1: 18, f2: 17 },
  );
  src(s, `Project pages, December 2026. No legal advice. ${cites('khazatsky2024', 'walke2023', 'agibot2025', 'robomind2025', 'fastumi2025')}`, 0.6, 6.58);

  s = D.deep(
    'D2.G22',
    'Text left',
    'Versions and deletion',
    [
      'A result needs the exact data set. Give every version a number, and never change it afterwards.',
      'Deleting one person means: find all recordings of this person, in the originals, the cut copies and the backups, and make a new version.',
      'This is easy with a **number for each person**. Keep the list of names in another, protected place.',
      'The networks that were trained before still exist. Write down which network used which version.',
    ],
    `VERSIONS AND DELETION
THE CHAIN: original -> cut version -> training set -> network -> robot. For each arrow store: from which version, with which program, when.

A HASH (for example SHA-256) is a short number calculated from all bytes. If one byte changes, the hash changes. Write the hash of the data into the report of the training.

DELETION, technical side: several recordings can share one film file (LeRobot format 3). To remove one recording, the file must be written again. Test this once before you collect data of people.

THE LIST that connects numbers and names is personal data, too. Few people may open it, and it is deleted when it is no longer needed.

THE LAW: KVKK Article 7 and GDPR Article 17 speak about deletion; there are conditions, exceptions and time limits. What happens to a network that has learned from the data is not settled. "Machine unlearning" is a field of research; in practice people train again without the data.

SO DECIDE BEFORE: Is a face necessary? Can we make it unrecognisable before the first storage? Then there may be nothing to delete later.

No legal advice; ask the data protection office.`,
  );
  {
    const L = [
      ['Original films', 'v1', X.S],
      ['Cut version', 'v1.1 from v1', X.S],
      ['Training set', 'v1.1, without 10 for the check', X.T],
      ['Network', 'trained on v1.1, 3 May', X.A],
      ['Robot in the test', 'network 3 May, program 1.3', X.OK],
    ];
    L.forEach((r, i) => {
      box(s, r[0], '', 5.7, 1.4 + i * 0.92, 2.7, 0.68, r[2], { fs: 17 });
      D.txt(s, r[1], { x: 8.6, y: 1.4 + i * 0.92, w: 4.1, h: 0.68, fontSize: 17, valign: 'middle' });
      if (i < 4) D.line(s, 7.05, 2.1 + i * 0.92, 7.05, 2.3 + i * 0.92, { arrow: true, w: 3 });
    });
  }
  D.txt(s, 'An example. Each line names the version it was made from.', { x: 5.7, y: 5.95, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `${cites('kvkk6698', 'eu2016-679')}. No legal advice. Format: ${cites('lerobot_v3')}`, 5.7, 6.5, 7.03);

  // ---- G23
  s = D.deep(
    'D2.G23',
    'Text left',
    'Where do the 63 percent come from?',
    [
      'A has 6 of 10, B has 8 of 10: together 14 successes in 20 tests. If both are equally good, chance decides which tests belong to A.',
      'How many of the 14 successes fall to A? The table shows the probabilities.',
      'Add the probabilities of all results that are not more probable than ours. The sum is **0.63**.',
    ],
    `FISHER'S EXACT TEST
The number of successes of A, if 14 successes are distributed over 20 tests by chance, has the hypergeometric distribution:
P(k) = C(14, k) x C(6, 10 - k) / C(20, 10). C(20, 10) = 184,756.

P(4) = 1,001 x 1 / 184,756 = 0.0054
P(5) = 2,002 x 6 / 184,756 = 0.0650
P(6) = 3,003 x 15 / 184,756 = 0.2438
P(7) = 3,432 x 20 / 184,756 = 0.3715
P(8), P(9), P(10) are the same as P(6), P(5), P(4).
Sum without P(7): 0.6285.

IT IS CONSERVATIVE: with small numbers it rarely reaches 5 percent exactly. In our simulation two equal robots with 100 tests each were called different in 3.5 percent of the comparisons and not in 5.

OTHER TESTS exist (Barnard, Boschloo) that find real differences a little more often. For a course report Fisher's test is enough.

PYTHON: scipy.stats.fisher_exact([[8, 2], [6, 4]]) gives 0.628.`,
  );
  D.table(
    s,
    [
      ['Successes of A and B', 'Probability', 'At least as unusual as ours?'],
      ['4 and 10, or 10 and 4', '2 × 0.0054', { t: 'yes', color: X.A }],
      ['5 and 9, or 9 and 5', '2 × 0.0650', { t: 'yes', color: X.A }],
      ['**6 and 8**, or 8 and 6', '2 × 0.2438', { t: 'yes, our result', color: X.A }],
      ['7 and 7', '0.3715', { t: 'no', color: X.G }],
      ['Sum of the rows with “yes”', { t: '0.63', color: X.A }, ''],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.9, 1.75, 2.38], fs: 17, rowH: [0.78, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'If 14 successes are dealt out by chance, **more than half** of the results look like ours, or more extreme.', 5.7, 5.2, 7.03, 1.0, 17.5);
  src(s, OWN, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G23',
    'Title only',
    'How many tests? A formula for the plan',
    null,
    `NUMBER OF TESTS
The formula comes from the normal approximation. 1.96 belongs to the limit of 5 percent (two sides), 0.84 to a chance of 80 percent to find the difference (the power). For 90 percent take 1.28 instead of 0.84.

EXAMPLE: p = 0.7, q = 0.9: 7.84 x (0.21 + 0.09) / 0.04 = 58.8, so 59. Fisher's exact test needs 69, because it is more careful. Take the formula for the first plan and add about 10 to 20 percent for larger numbers, more for small ones.

ALL FOUR ROWS: formula 7.84 x (0.25 + 0.09)/0.16 = 16.7 -> 17; 58.8 -> 59; 7.84 x (0.21 + 0.1275)/0.0225 = 117.6 -> 118; 7.84 x (0.21 + 0.16)/0.01 = 290.1 -> 291. Exact test (calculated by adding up all cases): 23, 69, 131, 311.

HALF THE DIFFERENCE: the denominator is the square of the difference, so about four times as many tests.

WITH WHICH p AND q? You do not know them. Take the present rate for p, and for q the smallest improvement that would matter for you. If the plan says 300 tests and you have time for 40, change the question: a harder task, a finer measure, or pairs (next slide).`,
  );
  wide(s, 'G23_n', 1.35, 1.35, 24);
  D.table(
    s,
    [
      ['True rates p and q', 'Formula', 'Exact test, 80% of the cases'],
      ['50 and 90%', '17', '23'],
      ['70 and 90%', '59', '69'],
      ['70 and 85%', '118', '131'],
      ['70 and 80%', '291', '311'],
    ],
    { x: 0.6, y: 2.95, w: 7.2, colW: [2.6, 1.7, 2.9], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52, 0.52] },
  );
  D.card(s, 8.0, 2.95, 4.73, 2.56);
  D.txt(s, ['**n:** tests for each robot', '**1.96:** limit of 5% for a false alarm', '**0.84:** 80% chance to find a real difference', '**p, q:** true rates that you want to tell apart'], { x: 8.25, y: 3.0, w: 4.3, h: 2.45, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });
  key(s, 'You do not know p and q before. Take the present rate, and the smallest improvement that would matter to you.', 0.6, 5.7, 12.13, 0.75, 17.5);
  src(s, `${OWN} More about intervals: B2.G25`, 0.6, 6.6);

  s = D.deep(
    'D2.G23',
    'Text left',
    'Pairs: the same places for both robots',
    [
      'Some places on the table are easy, some are hard. If A and B get **the same** places, this difference disappears from the comparison.',
      'Look only at the places where the two disagree. If both are equally good, each disagreement is like a coin. This is the test of McNemar.',
      'In our calculation with 60 places, a common list found a real difference in 58% of the cases, two separate lists in 46%.',
    ],
    `PAIRS
EXAMPLE in the table: 60 places. Both successful 30, only A 6, only B 16, none 8. A has 36 of 60, B has 46 of 60. Disagreements: 22. Under "equally good" the 16 comes from a coin that is thrown 22 times: P(16 or more) x 2 = 0.052. (Exact version of the test of McNemar, 1947.) Fisher's test on 36 and 46 of 60, which ignores the pairs, gives 0.077.

OUR CALCULATION: chance decides for each place, 50 to 50, whether it is easy (A 95, B 98 percent) or hard (A 35, B 65 percent). So a list has about 30 hard places, seldom exactly 30. Two plans, 60 places for each robot, 20,000 repetitions. One random list for both robots, test of McNemar: difference found (p below 0.05) in 57.6 percent. Each robot with its own random list, Fisher's test: 45.7 percent.

WHEN PAIRS DO NOT HELP: if the result at a place is pure chance. In the study with the felt ball the same model gave another result at 40 of 120 places when it was tested twice. Pure chance would have given 44. So there the places explained little.

IN SIMULATION pairs are free. But the same SEED is not always enough. In the first version of our exercise the teacher and the corrections used random numbers from the same list, so two learners with the same SEED got other pushes. Now the exams have their own list: the same SEED and the same KICK give the same exams. Example with 100 exams, SEED = 1, one perfect lap against the same lap and one round of corrections: 20 exams only the second learner passed, 0 only the first one.

PYTHON: scipy.stats.binomtest(16, 22).pvalue.`,
  );
  D.table(
    s,
    [
      ['60 places', 'B successful', 'B failed'],
      ['**A successful**', '30', { t: '6 (only A)', color: X.A }],
      ['**A failed**', { t: '16 (only B)', color: X.OK }, '8'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.23, 2.4, 2.4], fs: 18, rowH: [0.52, 0.68, 0.68] },
  );
  cards(
    s,
    [
      ['p = 0.052', 'pairs: a coin thrown 22 times shows 16 or more on one side', X.T],
      ['p = 0.077', 'without pairs: 36 of 60 against 46 of 60', X.G],
    ],
    5.7,
    3.6,
    7.03,
    1.45,
    { f1: 22, f2: 16.5 },
  );
  key(s, 'The same places cost nothing. The comparison becomes sharper if some places are really harder.', 5.7, 5.25, 7.03, 1.05, 17.5);
  src(s, `Test: ${cites('mcnemar1947')}. The table is an example.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G23',
    'Text left',
    'Looking too early',
    [
      'Two equally good robots. After every 5 tests somebody calculates p and stops at the first value below 5%.',
      'With one look at the end, after 100 tests each, there is a false alarm in 3.5% of the comparisons. With 19 looks it is **13.4%**.',
      'The reason: each look is a new chance for a false alarm.',
    ],
    `LOOKING TOO EARLY
Program: D2/D2_part2_deeper_numbers.py. Both robots have a true rate of 70 percent. 19 looks: after 10, 15, 20 ... 100 tests each. Fisher's test with the limit of 5 percent.

SEQUENTIAL TESTS are made for looking often. D. Snyder and others (2025) propose a method for comparing two robot policies (STEP). It keeps the limit for false alarms, whenever you stop. According to the authors it needs up to 32 percent fewer tests than other sequential methods and comes close to the best possible one.

A SIMPLE FORM: divide 5 percent by the number of looks. With 5 planned looks, use 1 percent at each look. This is safe, and somewhat wasteful.

THE SAME EFFECT IN OTHER CLOTHES: testing ten versions and reporting the best one. Taking the best of 20 checkpoints. Repeating a series "because the light was bad", but only when the result was bad. In all cases say in the report how many comparisons you have made. This helps the reader, but it does not repair the false alarms: a result with many looks is a hint, and a new test with a fixed number can confirm it.`,
  );
  bar(s, ['One look at the end', '19 looks, stop at the first p < 5%'], [3.5, 13.4], [H.HX.a], 5.7, 1.4, 7.03, 2.7, 'False alarms with two equal robots (%)', 'Bar chart: 3.5 percent false alarms with one look, 13.4 percent with 19 looks', { max: 17, fmt: '0.0', gap: 55 });
  cards(
    s,
    [
      ['Fix the number', 'and test to the end', X.S],
      ['Use a method for many looks', 'a sequential test', X.T],
      ['Always say it', 'how often you have looked', X.P],
    ],
    5.7,
    4.3,
    7.03,
    1.75,
    { f1: 17, f2: 16, hh: 0.72 },
  );
  src(s, `${OWN} Sequential test: ${cites('snyder2025')}`, 5.7, 6.5, 7.03);

  // ---- G24: see part "g24"

  // ---- G24
  s = D.deep(
    'D2.G24',
    'Text left',
    'Two kinds of chance: the training and the test',
    [
      'Train 50 copies and test each one 100 times. The results differ for two reasons: the copies are different, and 100 tests are only a sample.',
      'Both parts add up as **variances**, the squares of the spread.',
      'The spread of our 50 results is 5.4 points. The tests alone would give 4.5. So about 3 points are left for real differences between the copies.',
      'With 10 tests for each copy the tests alone would give 14 points. The difference between the copies would be hidden.',
    ],
    `TWO SPREADS
FORMULA: sigma is the spread (standard deviation) of the true rates of the copies, p-bar the average rate, n the number of tests for each copy. The variance of the counted rates is sigma^2 plus the average variance of the binomial distribution.

OUR CAR: 50 copies, n = 100, p-bar = 0.717. Spread of the results 5.4 points. Tests alone: sqrt(0.717 x 0.283 / 100) = 4.5 points. Solved for sigma: 3.1 points. With n = 10: sqrt(0.717 x 0.283 / 10) = 14 points.

ANOTHER CASE: in the study with the felt ball four trainings of SmolVLA with the same 50 demonstrations got 3, 9, 3 and 6 of 10. One training of the diffusion network with 100 demonstrations scored 0 of 20, another one 6 of 10. There the trainings differ more than the tests explain.

IN PART 1 (D2.G14) the same question comes for learning by trying. There the spread between the trainings is often larger.

SOURCES for good practice: Henderson and others (2018); Agarwal and others (2021): show the results of all runs, or intervals, and not only the average.`,
  );
  D.card(s, 5.7, 1.4, 7.03, 1.45);
  D.eq(s, P + 'eq_G24_var', 5.85, 1.4, { fs: 19, w: 6.75, h: 1.45 });
  bar(s, ['All together', 'Tests alone (100 for each)', 'Differences between copies'], [NUM.copies['lap/0'].sd, NUM.copies['lap/0'].sd_tests, NUM.copies['lap/0'].sd_copies], [H.HX.t], 5.7, 3.0, 7.03, 2.6, 'Spread of the results of 50 copies (points)', 'Bar chart: spread of all results 5.4 points, from the tests alone 4.5, between copies 3.1', { max: 6.8, fmt: '0.0', lf: 14 });
  cap(s, 'The squares add up: 4.5² + 3.1² ≈ 5.4².', 5.7, 5.75, 7.03, 0.4);
  src(s, SIM1, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G24',
    'Title only',
    'More trainings, or more tests?',
    null,
    `PLANNING
You want to compare two METHODS, not two trained robots. Then one training of each is not enough, however many tests you make: the training could have been a lucky one.

HOW TO DIVIDE 200 TESTS? With the formula of the last slide the variance of the average is sigma^2/m + (p(1-p) - sigma^2)/(m n), for m trainings with n tests each. For a fixed total m x n the second part stays the same. The first part becomes smaller with more trainings. So: as many trainings as you can pay, with few tests each.

THE MIDDLE COLUMN is the standard deviation of the result if somebody repeats everything, trainings and tests. For one robot that is already trained only the tests count: sqrt(0.7 x 0.3 / 200) = 3.2 points. So one training with 200 tests says a lot about this robot and little about the method. (A 95 percent range is about four standard deviations wide.)

NUMBERS in the table: p = 0.7, sigma = 10 points (the trainings differ clearly), 200 tests altogether. One training with 200 tests: sqrt(0.01 + 0.20/200) = 10.5 points. 4 trainings with 50: sqrt(0.0025 + 0.001) = 5.9. 10 with 20: sqrt(0.001 + 0.001) = 4.5. 20 with 10: sqrt(0.0005 + 0.001) = 3.9.

THE COST: a training takes hours of computing, a test takes a person at the robot. Put your own costs into the formula.

IN THE REPORT say both numbers: "5 trainings with different random numbers, 40 tests each", and show each training as a point.`,
  );
  D.table(
    s,
    [
      ['200 tests, divided into', 'Spread, if you repeat all', 'What it can say'],
      ['1 training × 200 tests', { t: '10.5 points', color: X.A }, 'about this one robot (3.2 points), not the method'],
      ['4 trainings × 50 tests', '5.9 points', 'about the method, roughly'],
      ['10 trainings × 20 tests', '4.5 points', 'about the method'],
      ['20 trainings × 10 tests', { t: '3.9 points', color: X.OK }, 'about the method, little about each robot'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.0, 3.6, 4.53], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66] },
  );
  cards(
    s,
    [
      ['Is this robot good enough?', 'One training, many tests. This is the question before you use it.', X.S],
      ['Is this method better?', 'Several trainings of each method, with some tests each. This is the question of a study.', X.T],
    ],
    0.6,
    4.8,
    12.13,
    1.45,
    { gap: 0.2, f1: 19, f2: 17 },
  );
  src(s, `Own calculation for a spread of 10 points between trainings. Good practice: ${cites('henderson2018', 'agarwal2021')}`, 0.6, 6.5);

  await D.save(path.join(__dirname, '../decks/D2_2_Learning_by_Watching.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
