// Lecture A1 "What a robot is", one deck.   node A1/A1_deck.js   ->  decks/A1_What_a_Robot_Is.pptx
// Order: opening, how the course works, A1.1 to A1.5, exercise, wrap-up, Go deeper (A1.G1 to A1.G10).
// Numbers: A1/A1_numbers.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('A1', 'What a robot is', 0, 'A1_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const gi = require('react-icons/gi');
const AMB = 'B9770E'; // darker amber for text

// a row of three cards with a round icon, a heading and a text
const three = async (s, list, y = 2.0, h = 3.6) => {
  for (let i = 0; i < 3; i++) {
    const [head, text, Ic, col] = list[i],
      x = 0.6 + i * 4.11;
    D.card(s, x, y, 3.91, h);
    D.dot(s, x + 0.25, y + 0.25, 0.95, col, '');
    await D.icon(s, Ic, x + 0.47, y + 0.47, 0.51, W, head);
    D.txt(s, head, { x: x + 0.25, y: y + 1.35, w: 3.45, h: 0.42, fontSize: 20, bold: true, color: col });
    D.txt(s, text, { x: x + 0.25, y: y + 1.82, w: 3.45, h: h - 1.92, fontSize: 16, paraSpaceAfter: 6 });
  }
};
// one key sentence in a card over the whole width
const key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};

// a second way back on a violet slide, beside the one that lib/deck.js makes (same look)
const alsoBack = (s, no) =>
  s.addText(`◂  Slide ${no}`, { shape: S.roundRect, rectRadius: 0.08, x: 6.58, y: 7.0, w: 1.12, h: 0.34, fontSize: 11, bold: true, color: X.W, fill: { color: X.T }, line: { color: X.T, width: 1 }, align: 'center', valign: 'middle', margin: 2, objectName: 'goto:slide:' + no });

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    'What a robot is',
    ['Introduction to Robotics, lecture A1'],
    `WELCOME (2 min)
This is the first lecture of the course. It expects no knowledge at all.
Every robot in this picture is a real product or research platform, drawn from the model that its maker published: TIAGo (PAL Robotics), ANYmal C (ANYbotics), X2 (Skydio), G1 (Unitree), UR5e (Universal Robots) and, on the floor, TurtleBot3 Burger (ROBOTIS). We take the smallest one apart in A1.2.
First question to the class: "Which of these would you trust alone in your home, and why?" Write two or three answers on the board. They usually name falling over, breaking things, or privacy. All three come back in A1.3.

150 MINUTES (three hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 49 min: slides 1 to 25, without 9 (opening 9, A1.1 40).
Hour 2, 48 min: slides 26 to 44 (A1.2 35, first part of A1.3 13).
Hour 3, 53 min: slides 45 to 69, without 68 (rest of A1.3 16, A1.4 7, A1.5 20, exercise and end 10).
The exercise itself is not in this time. Give it as homework or plan a laboratory lesson. Slide 68 with the results opens the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, A1.G1 to A1.G10) are for readers who want formulas and special cases. The main slides never need them.

90 MINUTES
Opening 5: slides 1, 2, 4, 6. A1.1 27: slides 11, 12, 13, 15, 16, 21, 22, 24, 25. A1.2 26: slides 27, 29, 32 to 37. A1.3 18: slides 41, 42, 44, 46, 47, 48. A1.5 5: slides 58, 59, 60. Exercise and end 9: slides 65, 67, 69. The rest is for reading at home.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for today',
    null,
    `ROADMAP (1 min)
Read only the five questions aloud. The small grey lines are for people who read the slides at home.
The robot on the right is our example through the whole lecture. It is also the robot of the exercise.`,
  );
  H.roadmap(
    s,
    [
      ['A1.1', 'What counts as a robot, and since when?', 'A simple test, some history, bodies, autonomy, safety', '40 min', X.INK],
      ['A1.2', 'What is inside one?', 'Sense, think, act: one small robot, part by part', '35 min', X.S],
      ['A1.3', 'Why is it still so hard?', 'Noise, delay, contact, rare events', '30 min', X.A],
      ['A1.4', 'Who uses robots, and for what?', 'Factory, warehouse, hospital, farm, home', '7 min', AMB],
      ['A1.5', 'Can you read a robot you have never seen?', 'Taking a robot apart, on paper', '20 min', X.T],
    ],
    8.1,
  );
  await D.fit(s, A + 'A1_slide02_opening_tb3.png', 9.15, 1.45, 3.4, 4.1, 'The small robot TurtleBot3 Burger');
  cap(s, 'TurtleBot3 Burger. At the end of today you can name every part and say why it is there.', 9.15, 5.65, 3.4, 0.9);

  D.courseMap(
    'A1',
    `COURSE MAP (1 min)
Five parts, from the body to people and society. Show only the headings of the columns. The next slides say in which order a newcomer should read.`,
  );

  // ───────────────────────────── how the course works
  D.section('How this course works', '');

  s = D.slide(
    'Text left',
    'Two layers: one for everybody, one for the curious',
    [
      '**Main slides** are for somebody who starts from zero. School mathematics is enough.',
      '**Go deeper slides** stand at the end of each lecture. They have a violet line at the top and hold the formulas, the proofs and the special cases.',
      'A [[t|violet button]] on a main slide takes you there. A button on the violet slide brings you back.',
    ],
    `TWO LAYERS (1 min)
Show the button once: this slide has none, but the slide "A robot senses, decides and acts" has one. Click it, look at the violet slide, and click the way back.
The buttons work in presentation mode and in the PDF.
The book has the same two layers with the same numbers: A1.G1 on the slides is A1.G1 in the book.`,
  );
  await H.fig(s, A + 'A1_opening_two_layers.png', 'A main slide with the violet button, and the Go deeper slide it leads to', {
    key: 'Skip every violet slide, and you can still follow the whole course.',
  });

  s = D.slide(
    'Text top',
    'Every lecture ends with the same pages',
    ['New words are printed in **bold** where they appear first, and they are explained right there. If you forget one, look at the last pages of the lecture.'],
    `THE LAST PAGES (1 min)
For people who study alone: read "Sentences to take home" first, then the lecture, then "Check yourself". The answers to the eight questions stand on the slide after them. The way to each answer is in the notes there, and at the end of the book.
In the book there is also a glossary of all words with the Turkish terms.`,
  );
  const last = [
    ['Sentences to take home', 'The main ideas, one line each', md.MdOutlineLightbulb, AMB],
    ['Check yourself', 'Questions, and then a slide with the answers', md.MdOutlineQuiz, X.S],
    ['Words of this lecture', 'Each new word in one or two lines', md.MdOutlineMenuBook, X.INK],
    ['Sources', 'Where each number comes from', md.MdOutlineFactCheck, X.G],
    ['Go deeper', 'The violet slides', md.MdOutlineZoomIn, X.T],
  ];
  for (let i = 0; i < 5; i++) {
    const x = 0.6 + i * 2.46;
    D.card(s, x, 2.45, 2.29, 3.6);
    D.dot(s, x + 0.67, 2.75, 0.95, last[i][3], '');
    await D.icon(s, last[i][2], x + 0.89, 2.97, 0.51, W, last[i][0]);
    D.txt(s, last[i][0], { x: x + 0.12, y: 3.9, w: 2.05, h: 0.66, fontSize: 17, bold: true, align: 'center', valign: 'middle' });
    D.txt(s, last[i][1], { x: x + 0.12, y: 4.62, w: 2.05, h: 1.3, fontSize: 15, align: 'center' });
  }

  s = D.slide(
    'Title only',
    'You learn by trying: predict, run, compare',
    null,
    `EXERCISES (1 min)
Most lectures have an exercise with a simulated robot. A simulator is a program that computes how a robot and its surroundings move. Ours is called Webots. It is free and works on Windows, macOS and Linux.
The steps are the same every time, so students learn them once. The details come at the end of this lecture.
Why predict first? If you only watch, everything looks obvious afterwards. A prediction that was wrong shows you exactly what you have not understood yet.
Nothing is collected and nothing is graded.`,
  );
  [
    ['1', 'Predict', 'Say what will happen before you see it.', X.T],
    ['2', 'Run', 'Change a number in the browser and start the robot.', X.A],
    ['3', 'Compare', 'Was your guess right? If not, you have found something to learn.', X.S],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.72;
    D.card(s, 0.6, y, 4.85, 1.57);
    D.dot(s, 0.8, y + 0.4, 0.75, r[3], r[0], { fs: 24 });
    D.txt(s, r[1], { x: 1.8, y: y + 0.14, w: 3.5, h: 0.4, fontSize: 20, bold: true, color: r[3] });
    D.txt(s, r[2], { x: 1.8, y: y + 0.55, w: 3.5, h: 0.95, fontSize: 16 });
  });
  D.img(s, G + 'A1_slide54_simulation_webots_run.gif', 5.7, 1.35, 7.03, 4.39, 'Animation: the small robot drives between wooden boxes in the simulator');
  D.card(s, 5.7, 5.84, 7.03, 0.8);
  D.txt(s, 'The robot lives in a free simulator on your computer. **You cannot break it.**', { x: 5.95, y: 5.84, w: 6.55, h: 0.8, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Title only',
    'What you need, and what you do not need',
    null,
    `WHAT YOU NEED (1 min)
Lecture A0 is the bridge for everybody who has forgotten school mathematics or has never written a program. It comes right after this lecture.
A computer from the last ten years is enough for the exercises.
People from medicine, design, law or the workshop floor are welcome here. Robots need them too.`,
  );
  const need = [
    ['You need', X.OK, md.MdOutlineCheck, ['**School mathematics.** Lecture A0 repeats what we use, from units to sine and cosine.', '**A computer.** The simulator Webots and the language Python are free.', '**Paper and pencil** for your guesses.']],
    ['You do not need', X.G, md.MdOutlineClose, ['**A robot.** The simulated ones follow the same physics.', '**Experience with programs.** Sliders are enough at first, and A0 starts with Python.', '**Electronics or mechanics.** Each lecture explains what it uses.']],
  ];
  for (let i = 0; i < 2; i++) {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 5.2);
    D.txt(s, need[i][0], { x: x + 0.3, y: 1.55, w: 5.3, h: 0.5, fontSize: 24, bold: true, color: need[i][1] });
    for (let j = 0; j < 3; j++) {
      await D.icon(s, need[i][2], x + 0.3, 2.42 + j * 1.35, 0.42, i ? '5F6E7B' : '2E9E5B', i ? 'not needed' : 'needed');
      D.txt(s, need[i][3][j], { x: x + 0.95, y: 2.35 + j * 1.35, w: 4.75, h: 1.2, fontSize: 18 });
    }
  }

  s = D.slide(
    'Title only',
    'A good order for a first journey',
    null,
    `READING ORDER (1 min)
The course map is sorted by subject. A newcomer should read in another order, so that each lecture needs only what came before. The complete order:
A1, A0, C2 part 1, A3 part 1, B1 part 1, A3 part 2, A4, A5, A2, A6, B1 part 2, C1, D0, C2 part 2, C0, C3, C4 part 1, C5, C4 part 2, C7, C6, C8, C9, B2 part 1, D1, B2 part 2, B3, B4, D2 part 2, D2 part 1, D3, D5, D6, D4, E1, E2, E3, E6, E7, E4, E5, E8.
E8 "Build your own robot" is a project. It starts in the first week and runs beside everything else.
In a class the teacher chooses. Somebody who only wants to know what robots can do today can read A1, D0, C9, E2, E3 and E5.`,
  );
  const route = [
    ['1', 'Your first robot', 'A1, A0, C2 part 1, A3 part 1, B1 part 1', X.A],
    ['2', 'Bodies and motion', 'A3 part 2, A4, A5, A2, A6, B1 part 2', X.S],
    ['3', 'Programs that find the way', 'C1, D0, C2 part 2, C0, C3, C4 part 1, C5, C4 part 2, C7, C6, C8, C9', X.T],
    ['4', 'Arms and hands', 'B2 part 1, D1, B2 part 2, B3, B4', AMB],
    ['5', 'Robots that learn', 'D2 part 2, D2 part 1, D3, D5, D6, D4', X.T],
    ['6', 'People and products', 'E1, E2, E3, E6, E7, E4, E5, E8', X.G],
  ];
  D.line(s, 1.02, 1.8, 1.02, 5.75, { w: 4, color: 'C9D2DA' });
  route.forEach((r, i) => {
    const y = 1.35 + i * 0.78;
    D.dot(s, 0.72, y + 0.03, 0.6, r[3], r[0], { fs: 20, line: W });
    D.card(s, 1.6, y, 11.13, 0.66, { fill: i ? X.LT : X.LT, line: i ? undefined : X.A, lw: 2 });
    D.txt(s, r[1], { x: 1.85, y, w: 3.7, h: 0.66, fontSize: 19, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[2], { x: 5.55, y, w: 7.1, h: 0.66, fontSize: 16, valign: 'middle' });
  });
  D.txt(s, '**You are at step 1.** The project of E8, a robot of your own, runs beside the lectures from the first week.', { x: 0.6, y: 6.15, w: 12.13, h: 0.5, fontSize: 18, valign: 'middle' });

  // what grows old: the same data as the table at the end of the book
  const LIVE = require('../lib/living.json');
  const every = (k) => Object.values(LIVE.lectures).filter((l) => l[0] === k).length;
  s = D.slide(
    'Title only',
    'This course is alive: a small part of it grows old',
    null,
    `WHAT GROWS OLD (for reading at home; 1 min if you show it)
Most of this course will be right for decades: a lever, a feedback loop and a noisy sensor do not change. Laws, prices, products and versions do. Everything of this kind was read in December 2026.
The count on the left is rough. A program looked for laws, standards, prices, versions and results of the years 2024 to 2026 and found them in about 4 of 100 paragraphs of the book. Lecture E5 was not counted.
For students: look at the date beside a fact. If it is older than the table allows, treat it as history and open the source.
For teachers: the table at the end of the book, "What grows old, and when to look again", names the sections. Before a new term, look at the sections of your own lectures. The numbers of the sections are the same on the slides and in the book.`,
  );
  D.card(s, 0.6, 1.35, 3.95, 5.2);
  for (let i = 0; i < 25; i++) D.card(s, 1.2 + (i % 5) * 0.56, 1.62 + Math.floor(i / 5) * 0.56, 0.5, 0.5, { fill: i === 13 ? X.A : 'C9D2DA', r: 0.05, name: i === 13 ? 'one part of 25 grows old' : 'stays' });
  D.txt(s, '**About 1 of 25** paragraphs in the book names a law, a price, a version or a new result.', { x: 0.85, y: 4.6, w: 3.5, h: 1.0, fontSize: 17 });
  D.txt(s, 'The other 24 are made to last.', { x: 0.85, y: 5.75, w: 3.5, h: 0.5, fontSize: 17, color: X.G });
  D.txt(s, 'How often should somebody look again?', { x: 4.85, y: 1.35, w: 7.88, h: 0.42, fontSize: 20, bold: true });
  [
    ['half', X.A, 'D3 and D6'],
    ['year', AMB, 'some sections'],
    ['two', X.S, 'some sections'],
    ['five', X.OK, 'the foundations'],
  ].forEach(([k, col, where], i) => {
    const y = 1.92 + i * 0.86;
    D.card(s, 4.85, y, 7.88, 0.74);
    D.txt(s, LIVE.classes[k].name, { x: 5.05, y, w: 1.95, h: 0.74, fontSize: 17, bold: true, color: col, valign: 'middle' });
    D.txt(s, LIVE.classes[k].short, { x: 7.0, y, w: 3.55, h: 0.74, fontSize: 16, valign: 'middle' });
    D.txt(s, `**${every(k)} lectures**\n${where}`, { x: 10.6, y, w: 2.05, h: 0.74, fontSize: 13, color: X.G, valign: 'middle' });
  });
  D.card(s, 4.85, 5.45, 7.88, 1.1);
  D.txt(s, '**Look at the date beside a fact.** If it is old, open the source. The complete table is at the end of the book.', { x: 5.05, y: 5.45, w: 7.5, h: 1.1, fontSize: 17, valign: 'middle' });
  src(s, 'Own count in the chapters of the book, December 2026.');

  // ═════════════════════════════ A1.1
  D.section('A1.1 What counts as a robot', 'A1.1');

  s = opener(
    'A1.1',
    'What counts as a robot, and how did we get here?',
    ['The word is about a hundred years old, the idea is much older. First we need a test that tells a robot from other machines.'],
    'About 40 minutes',
    `TRANSITION (1 min)
The definition matters outside the classroom too: it decides what the statistics count and which safety rules apply.
The robot in the picture is ANYmal C, a four-legged inspection robot.`,
  );
  await D.fit(s, G + 'A1_slide04_topic1_opener.gif', 7.6, 1.1, 5.4, 5.4, 'Animation: the four-legged robot ANYmal C walks');

  s = D.slide(
    'Text top',
    'Which of these are robots?',
    ['Decide before you turn the page. For each one, find a **reason**.'],
    `VOTE (3 min)
Read the eight machines one by one and ask for hands. Write the counts on the board. Do not correct anybody yet.
What usually happens: nearly everybody says yes to the robot vacuum and the self-driving car; the room is split on the lift and the surgical robot.
Take one disagreement and ask both sides for one sentence. Listen for three ideas: it senses, it decides, it acts. Write each one on the board when it comes.`,
  );
  const items = [
    ['Washing machine', md.MdLocalLaundryService],
    ['Lift', md.MdElevator],
    ['3D printer', tb.TbPrinter],
    ['Chatbot', md.MdOutlineChatBubbleOutline],
    ['Robot vacuum', null],
    ['Remote-controlled car', gi.GiJoystick],
    ['Surgical robot', gi.GiScalpel],
    ['Self-driving car', fa.FaCarSide],
  ];
  for (let i = 0; i < 8; i++) {
    const x = 0.6 + (i % 4) * 3.075,
      y = 1.95 + Math.floor(i / 4) * 2.4;
    D.card(s, x, y, 2.9, 2.25);
    if (!items[i][1]) await D.fit(s, A + 'A1_slide05_topic1_vac.png', x + 0.6, y + 0.27, 1.7, 1.1, 'Robot vacuum');
    else await D.icon(s, items[i][1], x + 0.95, y + 0.3, 1.0, '17212B', items[i][0]);
    D.txt(s, items[i][0], { x: x + 0.1, y: y + 1.55, w: 2.7, h: 0.45, fontSize: 18, bold: true, align: 'center' });
  }

  s = D.slide(
    'Text left',
    'A robot senses, decides and acts',
    [
      'A **robot** is a machine with a body that does three things again and again:',
      '[[s|It senses.]] A **sensor** turns something in the world into a number, for example a distance.',
      '[[t|It decides.]] A program uses the number to choose what comes next.',
      '[[a|It acts.]] An **actuator**, usually a motor, moves something.',
    ],
    `DEFINITION (3 min)
Connect the three cards to what was said in the vote.
The word that starts arguments is "decide". A sharper question: does what the machine MEASURES change what it DOES NEXT?
The third question is wider than "does it move something?": a heater or a lamp changes something real, too.
The three questions are a first filter. They find machines that react to the world. Whether we call such a machine a robot also depends on its purpose (does it move itself or things?) and on how much it does without a person. The next slide shows it.
A machine that misses one of the three can still be useful and clever.
Question: "Does a robot need a computer?" No. The first two electronic "tortoises" of 1948/49 had two vacuum tubes; they come in two slides.
The official definition of the standard ISO 8373 is in A1.G1.`,
  );
  const tests = [
    ['Sense', X.S, md.MdOutlineSensors, 'Does it measure the world?', 'A wind-up toy does not.'],
    ['Decide', X.T, md.MdOutlineAccountTree, 'Does the measurement change what comes next?', 'Not with an electric drill. You decide.'],
    ['Act', X.A, md.MdOutlineOpenWith, 'Does it change something real?', 'A chatbot does not. It only writes.'],
  ];
  for (let i = 0; i < 3; i++) {
    const t = tests[i],
      y = 1.35 + i * 1.8;
    D.card(s, 5.85, y, 6.88, 1.65);
    D.dot(s, 6.08, y + 0.32, 1.0, t[1], '');
    await D.icon(s, t[2], 6.33, y + 0.57, 0.5, W, t[0]);
    D.txt(s, t[0], { x: 7.35, y: y + 0.14, w: 2.4, h: 0.36, fontSize: 18, bold: true, color: t[1] });
    D.txt(s, t[3], { x: 7.35, y: y + 0.5, w: 5.2, h: 0.36, fontSize: 17, bold: true });
    D.txt(s, t[4], { x: 7.35, y: y + 0.9, w: 5.2, h: 0.62, fontSize: 15.5, color: X.G });
  }
  D.deeper(s, 'A1.G1', 'The official definition');

  s = D.slide(
    'Title only',
    'Between machine and robot there is no sharp line',
    null,
    `RESULTS (3 min)
Go back to the votes on the board. A small dot means "only a little". Spend the time on the interesting ones.
WASHING MACHINE: we mean a simple one. It measures the water and closes the valve, so it reacts a little. The order of its steps never changes. Newer ones weigh the laundry and choose the programme, and then the dots grow.
3D PRINTER: it holds the temperature of its nozzle, but the shape comes from a file, whatever happens on the plate.
LIFT: it has three full dots, yet hardly anybody calls it a robot. Our test is a first filter, not a law.
SURGICAL ROBOT: the surgeon moves the controls and the arms follow. It decides little. The industry statistics still count it, as a medical robot.
SELF-DRIVING CAR: three full dots. The statistics of the robot makers leave cars out.
What people and standards ask in addition: does it move itself or things on purpose, and how much does it do without a person?
What the statistics include and leave out: International Federation of Robotics, World Robotics 2026, press conference; more in A1.G1.`,
  );
  const verdict = [
    [0.5, 0.5, 1, 'Checks the water. Its steps stay the same'],
    [1, 1, 1, 'Few people call it a robot'],
    [0.5, 0.5, 1, 'Checks its heat. The shape comes from a file'],
    [0, 1, 0, 'Has no body'],
    [1, 1, 1, 'A robot', 1],
    [0, 0, 1, 'You decide'],
    [1, 0.5, 1, 'The surgeon decides. Still counted as a robot'],
    [1, 1, 1, 'A robot by our test', 1],
  ];
  [['senses', X.S], ['decides', X.T], ['acts', X.A]].forEach((l, i) => {
    D.dot(s, 0.62 + i * 1.6, 1.24, 0.26, l[1], '');
    D.txt(s, l[0], { x: 0.97 + i * 1.6, y: 1.19, w: 1.2, h: 0.36, fontSize: 17, bold: true, color: l[1], valign: 'middle' });
  });
  s.addShape(S.ellipse, { x: 5.62, y: 1.24, w: 0.26, h: 0.26, fill: { color: X.LT }, line: { color: 'A9B5BF', width: 1.75 }, objectName: 'Example: a little' });
  s.addShape(S.ellipse, { x: 5.69, y: 1.31, w: 0.12, h: 0.12, fill: { color: X.INK }, line: { color: X.INK, width: 0.5 }, objectName: 'Example: a little' });
  D.txt(s, 'only a little', { x: 5.97, y: 1.19, w: 2.0, h: 0.36, fontSize: 17, color: X.G, valign: 'middle' });
  for (let i = 0; i < 8; i++) {
    const x = 0.6 + (i % 4) * 3.075,
      y = 1.72 + Math.floor(i / 4) * 2.47,
      v = verdict[i];
    D.card(s, x, y, 2.9, 2.32, v[4] ? { line: X.OK, lw: 2.5 } : {});
    if (!items[i][1]) await D.fit(s, A + 'A1_slide05_topic1_vac.png', x + 0.15, y + 0.16, 1.05, 0.62, 'Robot vacuum');
    else await D.icon(s, items[i][1], x + 0.2, y + 0.16, 0.62, '17212B', items[i][0]);
    [X.S, X.T, X.A].forEach((c, j) => {
      const what = ['senses', 'decides', 'acts'][j] + (v[j] === 1 ? ': yes' : v[j] ? ': a little' : ': no');
      s.addShape(S.ellipse, { x: x + 1.6 + j * 0.4, y: y + 0.32, w: 0.3, h: 0.3, fill: { color: v[j] === 1 ? c : X.LT }, line: { color: v[j] === 1 ? c : 'A9B5BF', width: 1.75 }, objectName: what });
      if (v[j] === 0.5) s.addShape(S.ellipse, { x: x + 1.68 + j * 0.4, y: y + 0.4, w: 0.14, h: 0.14, fill: { color: c }, line: { color: c, width: 0.5 }, objectName: what });
    });
    D.txt(s, items[i][0], { x: x + 0.2, y: y + 0.92, w: 2.6, h: 0.4, fontSize: 17.5, bold: true });
    D.txt(s, v[3], { x: x + 0.2, y: y + 1.33, w: 2.55, h: 0.9, fontSize: 15.5, color: v[4] ? X.OK : X.G, bold: !!v[4] });
  }

  s = D.slide(
    'Text top',
    'The idea is old, the word is from 1920',
    ['For many centuries, people have built machines that move by themselves. Most of them could not react to the world.'],
    `HISTORY 1 (2 min)
AL-JAZARI worked in Diyarbakır. His book of ingenious devices was finished in 1206: water clocks, automatic servants, and a boat with four musicians. In Türkiye many students know his name; ask them.
ČAPEK: in the play R.U.R. the robots are artificial workers, more like living beings than machines. The word comes from "robota", Czech for forced labour. In the play they rebel. The play was published in Prague in 1920.
WIENER: his book "Cybernetics" makes one science of it: animals and machines measure the error, correct, repeat. Feedback itself is older. Governors held the speed of steam engines, and in 1868 James Clerk Maxwell calculated when such a governor is stable.
GREY WALTER, a brain researcher in Bristol, built two small "tortoises", Elmer and Elsie, with a light sensor, a touch sensor and two vacuum tubes. He described them in 1950.
Sources: al-Jazari, translated by Hill (1974); Čapek (1920); Maxwell (1868); Wiener (1948); Walter (1950).`,
  );
  const tl = [
    ['1206', 'Al-Jazari, Diyarbakır', 'His book shows water clocks and mechanical musicians.', X.INK],
    ['1920', 'Karel Čapek, writer', 'His play R.U.R. gives us the word **robot**, from “robota”, Czech for forced labour.', X.INK],
    ['1948', 'Norbert Wiener, USA', 'One science for animals and machines: both measure their error and correct it.', X.A],
    ['1950', 'Grey Walter, Bristol', 'He describes two electric “tortoises” that find a light and drive around obstacles.', X.A],
  ];
  D.line(s, 0.75, 2.62, 12.6, 2.62, { w: 2.5 });
  tl.forEach((t, i) => {
    const x = 0.6 + i * 3.1;
    D.dot(s, x, 2.48, 0.28, t[3], '');
    D.txt(s, t[0], { x, y: 2.9, w: 2.8, h: 0.55, fontSize: 30, bold: true, color: t[3] });
    D.txt(s, t[1], { x, y: 3.45, w: 2.85, h: 0.36, fontSize: 16, bold: true });
    D.txt(s, t[2], { x, y: 3.85, w: 2.8, h: 1.55, fontSize: 16 });
  });
  key(s, '**Feedback** means: measure what you have done, compare it with what you want, and correct.', 5.6, 0.95);
  src(s, H.cites('aljazari1974', 'capek1920', 'wiener1948', 'walter1950'));

  s = D.slide(
    'Text left',
    'Two sensors and two motors can look alive',
    [
      'In 1984 the brain researcher Valentino Braitenberg described tiny cars. They existed only on paper.',
      'Two light sensors are wired straight to two motors. **More light, faster wheel.** The robot has nothing else.',
      '**Straight wires:** it turns away from the lamp.',
      '**Crossed wires:** it turns towards the lamp.',
      'People who watch it say “it is afraid” or “it attacks”.',
    ],
    `BRAITENBERG (3 min)
Let the class guess first: which of the two will go to the lamp? Both start in the same place and look in the same direction. Only the wires differ. Then explain with the left one. The sensor nearer to the lamp gets more light. Its wire goes to the wheel on the same side. That wheel turns faster, so the car turns away.
The paths are computed from the two wheel speeds, not drawn by hand. The program knows no collision with the lamp: imagine that it hangs above the floor.
The words "afraid" and "attacks" are ours. Inside there is only a wire. Keep this in mind for every robot film you see on the internet.
You can build this vehicle in the exercise (last lines of its README).`,
  );
  await H.fig(s, G + 'A1_slide09_topic1_brait.gif', 'Animation: two small vehicles near a lamp, one with straight wires turns away, one with crossed wires turns towards it', {
    cap: 'The same start for both. Orange: wheels. Teal: light sensors. Yellow: lamp and wires.',
    key: 'A simple loop in a rich world can look clever. **Look at the loop first.**',
    src: `After ${D.cite('braitenberg1984')}. The paths are computed for this course.`,
  });

  s = D.slide(
    'Text left',
    'The first factory robots repeated a stored movement',
    [
      'In **1961** the robot arm Unimate started work in a car factory of General Motors in New Jersey. It took hot metal parts out of a casting machine.',
      'A person moved the arm to each point once. The arm stored the points and repeated them all day. This is called **teach and repeat**.',
      'The arm does not look. If the part lies somewhere else, the hand stays empty.',
    ],
    `TEACH AND REPEAT (3 min)
Watch the left picture once, then the right one. The movement is exactly the same. Only the place of the part differs by 6 cm.
Ask: "What are the two ways to repair this?" (Make sure the part always lies in its place, or give the robot a camera.) For decades industry chose the first way, and it still works very well.
George Devol filed the patent in 1954 ("Programmed article transfer", granted 1961). With Joseph Engelberger he built the Unimate.
The arm in the animation is a modern one (Franka Emika Panda), because no free model of the Unimate exists. The movement is ours.
Source: IEEE Spectrum, "In 1961, the first robot arm punched in".`,
  );
  await H.fig(s, G + 'A1_topic1_teach_and_repeat.gif', 'Animation: two equal robot arms repeat the same stored movement; the left one takes the part, the right one closes on air because the part lies 6 cm away', {
    key: 'So the factory was built around the arm: **every part in its place, and no person near it.**',
    src: `${H.cites('spectrum_unimate', 'devol1961')}. Animation: a modern arm, for illustration.`,
  });

  s = D.slide(
    'Title only',
    'Think first, or react first?',
    null,
    `TWO SCHOOLS (3 min)
SHAKEY (SRI, 1966 to 1972) was the first mobile robot that reasoned about its own actions. The search method A* (1968), which every route planner knows, was invented in this project. Lecture C5 explains it.
BROOKS (MIT, 1986) turned the order around: connect sensors to motors in several simple layers that all run at the same time.
Ask: "You carry a full cup through a crowded room. When do you plan, and when do you react?" We do both.
Today almost every robot has both: quick reactions below, plans above. How these layers are built is in A1.G3 and in lecture C6.`,
  );
  const chain = (list, x0, y, w, gap) =>
    list.forEach((b, i) => {
      H.box(s, b[0], null, x0 + i * (w + gap), y, w, 0.68, b[1], { fs: 15 });
      if (i) D.line(s, x0 + i * (w + gap) - gap + 0.02, y + 0.34, x0 + i * (w + gap) - 0.02, y + 0.34, { arrow: true, color: X.INK });
    });
  [0, 1].forEach((i) => D.card(s, 0.6 + i * 6.18, 1.35, 5.95, 4.25));
  D.txt(s, 'Think, then act', { x: 0.85, y: 1.5, w: 5.4, h: 0.45, fontSize: 22, bold: true, color: X.T });
  D.txt(s, 'Shakey, Stanford Research Institute, 1966 to 1972', { x: 0.85, y: 1.95, w: 5.5, h: 0.32, fontSize: 14.5, color: X.G });
  chain([['Sense', X.S], ['Map', X.T], ['Plan', X.T], ['Act', X.A]], 0.85, 2.5, 1.18, 0.24);
  D.txt(s, ['It looks at the room, makes a plan, and only then moves.', '**Good:** it can solve a puzzle with several steps.', '**Weak:** while it thinks, the world moves on.'], { x: 0.85, y: 3.55, w: 5.45, h: 1.95, fontSize: 17, paraSpaceAfter: 7 });
  D.txt(s, 'React at once', { x: 7.03, y: 1.5, w: 5.4, h: 0.45, fontSize: 22, bold: true, color: X.A });
  D.txt(s, 'Rodney Brooks, MIT, 1986', { x: 7.03, y: 1.95, w: 5.5, h: 0.32, fontSize: 14.5, color: X.G });
  ['Explore', 'Wander', 'Avoid obstacles'].forEach((t, i) => {
    const y = 2.4 + i * 0.35;
    H.box(s, 'Sense', null, 7.03, y, 1.1, 0.3, X.S, { fs: 13 });
    H.box(s, t, null, 8.5, y, 2.5, 0.3, X.T, { fs: 13 });
    H.box(s, 'Act', null, 11.35, y, 1.1, 0.3, X.A, { fs: 13 });
    D.line(s, 8.15, y + 0.15, 8.48, y + 0.15, { arrow: true, color: X.INK });
    D.line(s, 11.02, y + 0.15, 11.33, y + 0.15, { arrow: true, color: X.INK });
  });
  D.txt(s, ['Simple rules connect sensors to motors. All rules run at the same time.', '**Good:** quick, and hard to surprise.', '**Weak:** good reactions alone do not make a plan.'], { x: 7.03, y: 3.55, w: 5.45, h: 1.95, fontSize: 17, paraSpaceAfter: 7 });
  key(s, 'Most robots today do both: **quick reactions below, slower plans above.**', 5.75, 0.75);
  src(s, H.cites('sri_shakey', 'brooks1986'), 0.6, 6.6);
  D.deeper(s, 'A1.G3', 'How programs are layered');

  s = D.slide(
    'Text right',
    'From 1997: robots leave the prepared world',
    [
      '**1997.** The rover Sojourner drives on Mars. Radio signals need minutes, so it must avoid rocks by itself.',
      '**2004.** Cars without a driver race through a desert in the USA. The best one stops after 12 of 229 km.',
      '**2005.** Second race, 19 months later. The car Stanley arrives after 212 km and wins.',
      '**2012.** Amazon announces that it buys Kiva, a maker of warehouse robots, for about 775 million dollars.',
    ],
    `HISTORY 2 (1 min)
SOJOURNER was part of NASA's mission Mars Pathfinder.
THE PHOTO was taken by the camera of the lander on the second day on Mars, late in the afternoon: see the long shadows. The rover had just left the lander. NASA put the picture together from eight images; the slide shows a part of it. Number PIA01551, credit NASA/JPL.
DARPA GRAND CHALLENGE: DARPA is the research agency of the US Department of Defense. First race on 13 March 2004: no car finished, the best drove 7.4 of 142 miles. Second race on 8 October 2005: Stanley (Stanford) needed 6 h 53 min for 212 km, and four other cars finished too. Ask what changed in 19 months. Mostly software: estimating from uncertain measurements where the ground is safe. A part of it was learned from examples while driving, seven years before the next slide begins.
KIVA: 775 million dollars is the price in the announcement of March 2012. The robots carry whole shelves to the people. The robot does the walking, the person does the picking. A good division of work was worth more than a cleverer robot.
Sources: NASA; DARPA; Thrun et al. (2006); Amazon press release.`,
  );
  D.img(s, A + 'A1_topic1_sojourner_photo.jpg', 0.6, 1.38, 7.05, 4.7, 'Photo of the rover Sojourner on Mars: a small vehicle with metal wheels and a flat solar panel on top, beside parts of the lander');
  cap(s, 'The first rover on Mars, July 1997, beside parts of its lander. Photo: NASA/JPL', 0.6, 6.16, 7.05, 0.3);
  src(s, H.cites('nasa_pathfinder', 'darpa_grandchallenge', 'thrun2006', 'amazon_kiva'), 0.6, 6.68, 12.1);

  s = D.slide(
    'Text top',
    'From 2012: learning from examples works much better',
    ['Engineers used to write most rules by hand. In **machine learning**, the computer finds the rules in many examples. The idea is older; now it made a large step.'],
    `HISTORY 3 (1 min)
2012: the network AlexNet won an image recognition contest by a wide margin. "Neural network" is the name of the kind of program that learns here; lecture D0 explains it from zero.
2019: ANYmal walked with a controller that was trained in simulation (Hwangbo et al.).
2020: Waymo opened rides without a driver to the public near Phoenix, inside a fixed area in the suburbs. Lecture C9 is about such cars.
2023: RT-2 (Zitkovich et al.) joined a large language and image model with a robot arm. The arm followed sentences that were not in its robot training.
The last line of the slide is the message. Learning is one way to fill the box "think". The loop stays.`,
  );
  const lr = [
    ['2012', 'Seeing', 'A program that learned from photos names what is in a picture.'],
    ['2019', 'Walking', 'The four-legged ANYmal walks with rules learned in simulation.'],
    ['2020', 'Driving', 'Waymo opens taxi rides without a driver to the public, in one part of the Phoenix area.'],
    ['2023', 'Following words', 'RT-2 turns a camera picture and a sentence into movements of an arm.'],
  ];
  D.line(s, 0.75, 2.62, 12.6, 2.62, { w: 2.5 });
  lr.forEach((t, i) => {
    const x = 0.6 + i * 3.1;
    D.dot(s, x, 2.48, 0.28, X.T, '');
    D.txt(s, t[0], { x, y: 2.9, w: 2.8, h: 0.55, fontSize: 30, bold: true });
    D.txt(s, t[1], { x, y: 3.45, w: 2.85, h: 0.36, fontSize: 17, bold: true, color: X.T });
    D.txt(s, t[2], { x, y: 3.85, w: 2.75, h: 1.55, fontSize: 16 });
  });
  key(s, 'The loop stays: sense, decide, act. **Learning is a new way to fill the middle part.**', 5.6, 0.95);
  src(s, H.cites('krizhevsky2017', 'hwangbo2019', 'waymo2020', 'zitkovich2023'));

  s = D.slide(
    'Title only',
    'The body decides what a robot can do',
    null,
    `ROBOT BODIES (3 min)
All seven are real machines. They move here only to show their joints; the motions are ours.
Do not read the captions aloud. Ask: "You must inspect a chemical plant with stairs. Which body? And without stairs?" Then: "You must load a dishwasher."
LEGS go where wheels cannot, but standing already costs energy. ROTORS go nearly anywhere, for a short time. An ARM is exact, but cannot leave its place. The HUMANOID fits stairs and tools made for us, and pays with difficult balance.
There is no best body, only a best body for a job. Lectures B1, B2 and B4 take them one by one.
Models: UR5e (Universal Robots), TurtleBot3 Burger (ROBOTIS), ANYmal C (ANYbotics), G1 (Unitree), X2 (Skydio), TIAGo (PAL Robotics), Shadow Hand (Shadow Robot).`,
  );
  const types = [
    ['arm', 'Arm', 'Exact, but only within its reach'],
    ['wheel', 'Wheels', 'Good on floors, lost at the first stair'],
    ['quad', 'Four legs', 'Climbs stairs, needs more energy'],
    ['hum', 'Humanoid', 'Fits rooms made for people, can fall'],
    ['drone', 'Drone', 'Goes nearly anywhere, for a short time'],
    ['mm', 'Arm on wheels', 'Brings the arm to the work'],
    ['hand', 'Hand', 'Many joints for many shapes'],
  ];
  for (let i = 0; i < 8; i++) {
    const x = 0.6 + (i % 4) * 3.075,
      y = 1.22 + Math.floor(i / 4) * 2.82;
    D.card(s, x, y, 2.92, 2.7);
    if (i < 7) {
      D.img(s, G + `A1_slide14_topic1_t_${types[i][0]}.gif`, x + 0.33, y + 0.04, 2.26, 1.937, 'Animation: ' + types[i][1]);
      D.txt(s, types[i][1], { x: x + 0.14, y: y + 1.9, w: 2.65, h: 0.3, fontSize: 16, bold: true });
      D.txt(s, types[i][2], { x: x + 0.14, y: y + 2.18, w: 2.7, h: 0.5, fontSize: 14, color: X.G });
    } else {
      D.txt(s, 'And more', { x: x + 0.2, y: y + 0.25, w: 2.5, h: 0.35, fontSize: 18, bold: true });
      D.txt(s, ['- Boats, submarines', '- Soft robots', '- Wearable robots', '- Swarms'], { x: x + 0.2, y: y + 0.75, w: 2.6, h: 1.8, fontSize: 16, paraSpaceAfter: 6 });
    }
  }

  s = D.slide(
    'Text left',
    'A tidy world is easier than a clever robot',
    [
      '**Structured world:** everything has its place. A welding arm finds each part where it was yesterday.',
      '**Unstructured world:** a home. Chairs move, children run, the cat sleeps on the charger.',
      '**One job or many?** “Help in the kitchen” is hundreds of jobs.',
      'Most robots that earn money today do **one job**. They are in the lower part of the map.',
    ],
    `STRUCTURE (3 min)
The positions on the map are our judgement, not measured data. Invite the class to disagree; that is the exercise.
Let them place: a milking robot, a hospital delivery robot, a cooking robot.
A useful habit for the whole course: before you ask "which method?", ask "can we make the world simpler?" A line on the floor or a marker on a shelf can replace months of programming.`,
  );
  D.card(s, 5.85, 1.35, 6.88, 5.3);
  s.addShape(S.ellipse, { x: 6.5, y: 4.4, w: 6.1, h: 1.72, fill: { color: X.OK, transparency: 78 }, line: { type: 'none' }, objectName: 'Earning money today' });
  s.addShape(S.ellipse, { x: 9.95, y: 1.5, w: 2.6, h: 1.75, fill: { color: X.T, transparency: 80 }, line: { type: 'none' }, objectName: 'Research' });
  D.line(s, 6.4, 6.2, 12.5, 6.2, { arrow: true, w: 2, color: X.INK });
  D.line(s, 6.4, 6.2, 6.4, 1.55, { arrow: true, w: 2, color: X.INK });
  D.txt(s, 'World: tidy and known', { x: 6.45, y: 6.27, w: 2.8, h: 0.3, fontSize: 14, color: X.G });
  D.txt(s, 'open and changing', { x: 10.1, y: 6.27, w: 2.4, h: 0.3, fontSize: 14, color: X.G, align: 'right' });
  s.addText('Jobs: one  →  many', { x: 4.55, y: 3.68, w: 3.2, h: 0.3, rotate: 270, fontSize: 14, color: X.G, margin: 0, align: 'center', isTextBox: true });
  [
    ['Welding arm', 7.05, 5.3],
    ['Warehouse robot', 8.05, 4.8],
    ['Robot vacuum', 10.1, 5.3],
    ['Laboratory arm', 7.1, 3.75],
    ['Inspection drone', 10.35, 4.05],
    ['Self-driving car', 10.75, 3.45],
    ['Surgical robot', 7.9, 2.95],
    ['Home humanoid', 10.35, 2.45],
  ].forEach((p) => {
    D.dot(s, p[1], p[2], 0.2, X.INK, '');
    D.txt(s, p[0], { x: p[1] + 0.27, y: p[2] - 0.06, w: 1.9, h: 0.32, fontSize: 15, bold: true, valign: 'middle' });
  });
  D.txt(s, 'Earning money today', { x: 8.35, y: 5.72, w: 2.4, h: 0.3, fontSize: 14, color: '1F7A44', bold: true, align: 'center' });
  D.txt(s, 'Research', { x: 10.4, y: 1.72, w: 1.7, h: 0.3, fontSize: 14, color: X.T, bold: true, align: 'center' });

  s = D.slide(
    'Text top',
    'Autonomy comes in steps',
    ['**Autonomy** means doing a job without the help of a person. Ask: who acts, who watches, and who helps when something goes wrong?'],
    `STEPS OF AUTONOMY (3 min)
These four steps are ours. They are a simple version of what the car industry writes down in the standard SAE J3016 (levels 0 to 5, see A1.G2).
What separates the steps is the person. Step 2: must watch all the time. Step 3: may do something else, but must be ready when the machine calls. Step 4: nobody has to be ready; the machine reaches a safe stop alone, and help may come later.
The second step is hard for people: the machine does nearly everything, and the person should still watch all the time. People get bored and look away.
Ask: "On which step is a robot vacuum when it hangs on a cable and beeps?" (On the fourth, for its job in a flat without open stairs: it stands still, and nothing bad happens until you come. It still needs you to go on with the work. Being safe and finishing the job are two different things.)`,
  );
  const st = [
    ['1', 'You steer', 'You do everything. The machine follows.', 'Toy car with a remote control', X.G],
    ['2', 'It helps', 'It does a part. You watch all the time.', 'Drone that holds its place while you steer', X.S],
    ['3', 'It calls you', 'It works alone. You must be ready when it calls.', 'Delivery robot with a person at a screen', X.T],
    ['4', 'It copes alone', 'Nobody must be ready. In trouble it stops safely by itself.', 'Taxi without a driver, in a mapped area', X.A],
  ];
  st.forEach((r, i) => {
    const x = 0.6 + i * 3.07,
      top = 4.05 - i * 0.52;
    D.card(s, x, top, 2.92, 6.62 - top);
    D.dot(s, x + 0.2, top + 0.2, 0.55, r[4], r[0], { fs: 19 });
    D.txt(s, r[1], { x: x + 0.88, y: top + 0.2, w: 2.0, h: 0.55, fontSize: 19, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.2, y: top + 0.92, w: 2.6, h: 0.95, fontSize: 15.5 });
    D.txt(s, r[3], { x: x + 0.2, y: 5.93, w: 2.6, h: 0.6, fontSize: 14.5, color: X.G, valign: 'bottom' });
  });
  D.deeper(s, 'A1.G2', 'The levels for cars');

  s = D.slide(
    'Text top',
    '“Autonomous” says little without three answers',
    ['Autonomous at **what**? **Where** and when? And **what if** it cannot go on? The three answers are called task, domain and fallback.'],
    `TASK, DOMAIN, FALLBACK (2 min)
Give the class the sentence "Our robot is fully autonomous" from an advertisement and let them ask the three questions.
DOMAIN: engineers also say "operational design domain", the list of conditions for which the machine was built and tested.
FALLBACK: what the robot does when it cannot continue. For a robot on the floor, standing still is usually a good fallback. For a drone in the air it is not. Ask why.
The surgical robot has little autonomy and great value. More autonomy is not always better.`,
  );
  const cl = [
    ['Robot vacuum', 'Clean the floor', 'One flat, dry floor', 'Stop, beep and wait'],
    ['Taxi without a driver', 'Bring people to an address', 'Mapped streets, allowed weather', 'Park at the side and ask for help'],
    ['Surgical robot', 'Move instruments very steadily', 'An operating room', 'It stops, and the team goes on by hand'],
  ];
  cl.forEach((c, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.35, 3.91, 4.25);
    D.txt(s, c[0], { x: x + 0.25, y: 2.5, w: 3.5, h: 0.45, fontSize: 21, bold: true });
    [['Task', X.A], ['Domain', X.S], ['Fallback', X.T]].forEach((k, j) => {
      D.txt(s, k[0], { x: x + 0.25, y: 3.12 + j * 1.13, w: 3.4, h: 0.35, fontSize: 16, bold: true, color: k[1] });
      D.txt(s, c[j + 1], { x: x + 0.25, y: 3.46 + j * 1.13, w: 3.45, h: 0.7, fontSize: 17 });
    });
  });

  s = D.slide(
    'Text left',
    'A requirement is a promise that can be checked',
    [
      '“The robot drives safely” sounds good. But how would you test it?',
      'A **requirement** says what must happen, where, how well and how often, so that two people who test it come to the same answer.',
      'Write it down **before** you build. Afterwards it is easy to call any result a success.',
    ],
    `REQUIREMENT (3 min)
Build the sentence with the class, piece by piece, before you show the four cards.
The exercise at the end of this lecture tests it: first in one room, then in ten rooms with the boxes in other places (experiment 6).
Let the class find the hole in the sentence: a robot that stands still touches nothing, too. Better: "... drives at least ten metres and touches nothing". The exercise uses this better sentence.
"10 of 10" is a small test. What it can show and what it cannot show comes in A1.3.
Exercise in pairs (1 min): write a requirement for a robot that brings coffee. Typical first try: "It brings the coffee fast". Ask: how fast, how full, how often?
More in lecture E4.`,
  );
  D.txt(s, 'A requirement for our small robot', { x: 5.85, y: 1.35, w: 6.88, h: 0.4, fontSize: 19, bold: true });
  [
    ['Where?', 'In a room with boxes 30 cm high,', X.S],
    ['What?', 'the robot drives for two minutes', X.A],
    ['How well?', 'and touches nothing,', X.T],
    ['How often?', 'in 10 of 10 tests, each time with the boxes in other places.', X.INK],
  ].forEach((r, i) => {
    const y = 1.85 + i * 0.93;
    D.card(s, 5.85, y, 6.88, 0.8);
    D.txt(s, r[0], { x: 6.1, y, w: 1.7, h: 0.8, fontSize: 17, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: 7.85, y, w: 4.75, h: 0.8, fontSize: 18, valign: 'middle' });
  });
  D.card(s, 5.85, 5.75, 6.88, 0.85, { fill: X.DK });
  D.txt(s, 'In the exercise you test it, in ten rooms.', { x: 6.1, y: 5.75, w: 6.4, h: 0.85, fontSize: 19, bold: true, color: X.P, valign: 'middle' });

  s = D.slide(
    'Text top',
    'Safe means: people stay unhurt, also on a bad day',
    ['A sensor breaks. A child runs in front of the robot. **Safety** means that the danger for people stays small enough even then. Engineers first list what can hurt somebody. Then they work in this order:'],
    `SAFETY (3 min)
The order comes from the standard ISO 12100, safety of machinery. Before it comes a list: what can hurt whom, when, and how badly? Then: first make the design itself less dangerous, then add protection, and only for what is left give information and training. Told here in our own words.
Ask why warning comes last. (Because people forget, are tired, or cannot read the sign.)
Our small robot weighs one kilogram and drives 0.22 metres per second. This helps, but the list is not empty: a wheel can pull in hair or a finger, a battery can burn, and the robot can fall from the table onto a foot. Let the class find more.
"Safe" never means "no danger at all". Somebody must decide how small is small enough. Lecture E3 is about this.
A stop button is an additional measure. It helps only if somebody is near, sees the danger and is fast enough. So it replaces no other protection.
BEFORE ANYBODY TOUCHES A ROBOT, to clean it, to repair it or to change a part: robot down on a support, power disconnected, checked (try to start it, nothing may move). An emergency stop is not enough, because the energy is still connected. Lecture A5 (part 1) shows the three steps.`,
  );
  await three(
    s,
    [
      ['1. Less danger by design', 'Light, slow, soft, round, no gap for a finger. What is not there cannot hurt.', md.MdOutlineSpa, X.OK],
      ['2. Add protection', 'It stops when a person is close or a sensor falls silent. A **stop button** is an extra. It replaces no other protection.', md.MdOutlineShield, X.S],
      ['3. Warn and explain', 'Signs, lights, training. The weakest step, because people forget.', md.MdOutlineCampaign, AMB],
    ],
    2.45,
    3.3,
  );
  key(s, 'Ask of every robot: **who can be hurt, what if a part fails, and how does it stop?**', 5.88, 0.75);
  src(s, `Order of the steps: ${D.cite('iso12100-2010')}, in our own words`, 0.6, 6.7);

  // ═════════════════════════════ A1.2
  D.section('A1.2 Sense, think, act', 'A1.2');

  s = opener(
    'A1.2',
    'What is inside one?',
    ['We open a real robot that weighs one kilogram. It has every kind of part that a large robot has.'],
    'About 35 minutes',
    `TRANSITION (1 min)
If you have a robot, a robot toy or a robot vacuum at hand, put it on the table now.
The picture shows TurtleBot3 Burger (ROBOTIS), taken apart in the computer.`,
  );
  await D.fit(s, A + 'A1_slide18_topic2_tb3_x.png', 8.2, 0.5, 3.9, 6.5, 'Exploded view of the small robot TurtleBot3 Burger');

  s = D.slide(
    'Text left',
    'Sense, think, act, and then again',
    [
      'A robot does not make one big plan and then close its eyes. It goes round a **loop**:',
      '[[s|Sense:]] how far is the wall?',
      '[[t|Think:]] is that too close? (“Think” is our short word for “decide”.)',
      '[[a|Act:]] drive on, or turn.',
      'Each round is based on a new measurement. Our small robot does about **16 rounds per second**. In one round it moves less than one centimetre.',
    ],
    `THE LOOP (3 min)
Follow the point around the ring. The world is a station, too: after each action it looks different.
Numbers from the exercise: one round takes 64 milliseconds, that is 15.6 rounds per second. This is the rhythm of the simulated program. The scanner of the real robot turns about five times per second or faster, so there the program would work with the newest scan it has. At 0.13 m/s the robot drives 8 mm in one round.
Ask: "What would happen with one round every ten seconds?" (It would drive 1.3 m between two looks, more than the distance at which it should turn.)
The three colours stay the same in the whole course: teal for sensing, violet for thinking, orange for acting.`,
  );
  await H.fig(s, G + 'A1_topic2_loop.gif', 'Animation: a point runs around a ring with four stations: world, sense, think, act', {
    key: 'A mistake in one round can be corrected in the next. **That is why the loop is so useful.**',
    src: 'Speed and time of one round: exercise of this lecture.',
  });

  s = D.slide(
    'Title only',
    'One kilogram of robot',
    null,
    `ONE KILOGRAM (3 min)
Let the class guess the weight and the battery life before you show the table.
ENERGY is what the battery holds. POWER is energy per time. 20 watt-hours in two and a half hours is 8 watts on average. A bright LED lamp needs about the same.
If watt-hours are new to somebody: lecture A0 explains energy and power. For now it is enough to know that a bigger number means a longer drive.
0.22 m/s is slow. A person walks five to six times as fast. For learning, slow is good: nothing breaks.
All numbers: ROBOTIS, manual of TurtleBot3. The average power is our calculation.`,
  );
  D.img(s, G + 'A1_topic2_tb3_explode.gif', 0.6, 1.3, 4.52, 5.39, 'Animation: the small robot comes apart into its layers and goes together again');
  D.table(
    s,
    [
      ['Property', 'TurtleBot3 Burger', 'What it means'],
      ['Size', '14 × 18 × 19 cm', 'Fits on a sheet of paper'],
      ['Weight', '1 kg', 'You can lift it with one hand'],
      ['Top speed', '0.22 metres per second', 'Much slower than walking'],
      ['Battery', '20 watt-hours', 'Drives for up to two and a half hours'],
      ['Computers', 'Two small ones', 'One for the map, one for the motors'],
    ],
    { x: 5.5, y: 1.35, w: 7.23, colW: [1.35, 2.68, 3.2], fs: 16, rowH: 0.62 },
  );
  D.card(s, 5.5, 5.35, 7.23, 1.1);
  D.txt(s, '**Energy** is counted in watt-hours, **power** (energy per time) in watts. 20 watt-hours in 2.5 hours: on average **8 watts**, about as much as an LED lamp.', { x: 5.75, y: 5.35, w: 6.75, h: 1.1, fontSize: 17, valign: 'middle' });
  src(s, `Data: ${D.cite('tb3_manual')}. Average power: own calculation.`, 5.5, 6.55, 7.2);

  s = D.slide(
    'Title only',
    'Every part has a job',
    null,
    `PARTS (4 min)
Go from top to bottom. For each part ask: "What could the robot no longer do without it?"
LASER SCANNER on top: nothing blocks its view there. It sees one flat slice of the room.
SMALL COMPUTER: a Raspberry Pi 4, about as large as a bank card. It runs the big programs.
CONTROL BOARD: a very small computer that does a few simple jobs at a fixed rhythm. It sends the wanted speeds to the motors and reads what they report. It also carries a sensor for turning and tilting.
MOTORS are actuators, but these two are small units with more inside: a sensor, the encoder, that counts how far the motor has turned, and a tiny controller that holds the speed (ROBOTIS, manual of the XL430).
BATTERY at the bottom: the heavy part sits low, so the robot does not fall over. This decision was made long before the first line of the program.
PLATES with many holes: you can screw on something new.`,
  );
  const im = await D.fit(s, A + 'A1_slide18_topic2_tb3_x.png', 4.9, 1.2, 3.5, 5.55, 'Exploded view of the small robot with labelled parts');
  const lab = (side, py, px, ty, col, t, d) => {
    const L = side === 'l',
      tx = L ? 0.6 : 8.95,
      w = 3.78,
      ex = im.x + im.w * px,
      ey = im.y + im.h * py;
    D.line(s, L ? tx + w + 0.08 : tx - 0.08, ty + 0.2, ex, ey, { color: col, w: 1.75 });
    s.addShape(S.ellipse, { x: ex - 0.05, y: ey - 0.05, w: 0.1, h: 0.1, fill: { color: col }, line: { color: W, width: 1 }, objectName: 'Anchor' });
    D.txt(s, t, { x: tx, y: ty, w, h: 0.36, fontSize: 18, bold: true, color: col, align: L ? 'right' : 'left' });
    D.txt(s, d, { x: tx, y: ty + 0.36, w, h: 0.72, fontSize: 15.5, align: L ? 'right' : 'left' });
  };
  lab('r', 0.07, 0.74, 1.3, X.S, 'Laser scanner', 'Measures the distance to the walls all around.');
  lab('l', 0.405, 0.52, 2.0, X.T, 'Small computer', 'Finds the way and talks to you by radio.');
  lab('l', 0.655, 0.45, 3.45, X.T, 'Control board', 'Tells the motors how fast, at a steady rhythm.');
  lab('r', 0.855, 0.55, 5.6, X.G, 'Battery', 'The heavy part sits low, so the robot does not fall over.');
  lab('l', 0.875, 0.28, 4.95, X.A, 'Two motors', 'Turn the wheels and hold the speed. The **encoder** inside counts how far.');
  lab('r', 0.27, 0.86, 2.6, X.G, 'Plates', 'The skeleton. The holes are for new parts.');
  lab('r', 0.885, 0.9, 4.2, X.A, 'Wheels', 'Here a number becomes motion.');

  s = D.slide(
    'Title only',
    'Two things flow through a robot: numbers and energy',
    null,
    `NUMBERS AND ENERGY (2 min)
Follow the arrows first: measurements go to the computers, commands go to the motors, the robot moves, and the world looks different afterwards.
Then look at the yellow lines: one battery feeds every part.
The motors of this robot are units with an encoder and a tiny controller inside. The control board tells them the speed, and they hold it by themselves. So the wheels keep their speed even while the small computer is busy. The teal arrow brings the counted turns back.
Source: ROBOTIS, manuals of TurtleBot3 and of the motor XL430.
From our experience, the arrows are a good place to look first when a robot does not work: a loose plug, a broken cable, a battery that is nearly empty.`,
  );
  const bx = (x, y, w, h, col, t, d, o = {}) =>
    s.addText(
      [
        { text: t, options: { bold: true, fontSize: 17, breakLine: true } },
        { text: d, options: { fontSize: 14.5 } },
      ],
      { shape: S.roundRect, rectRadius: 0.07, x, y, w, h, fill: { color: col }, color: W, align: 'center', valign: 'middle', margin: 5, objectName: t, ...o },
    );
  bx(0.6, 1.7, 2.5, 1.1, X.S, 'Laser scanner', 'distances');
  bx(0.6, 3.3, 2.5, 1.1, X.S, 'Motion sensor', 'turning, tilting');
  bx(4.35, 1.7, 2.9, 1.1, X.T, 'Small computer', 'where am I, where to go?');
  bx(4.35, 3.3, 2.9, 1.1, X.T, 'Control board', 'wanted speed for each wheel');
  bx(8.5, 3.3, 2.2, 1.1, X.A, 'Two motors', 'hold this speed');
  bx(11.05, 1.7, 1.68, 2.7, X.LT, 'The world', 'floor, walls, people', { line: { color: X.INK, width: 1.5 }, color: X.INK });
  bx(0.6, 5.0, 10.1, 0.8, X.P, 'Battery', 'gives energy to every part with a yellow line', { color: X.INK });
  [[0.6, 1.7, 2.5], [0.6, 3.3, 2.5], [4.35, 1.7, 2.9], [4.35, 3.3, 2.9], [8.5, 3.3, 2.2]].forEach(([x, y, w]) =>
    s.addShape(S.rect, { x: x + 0.12, y: y + 0.98, w: w - 0.24, h: 0.08, fill: { color: X.P }, line: { type: 'none' }, objectName: 'fed by the battery' }),
  );
  const ar = (a, b, c, d, o = {}) => D.line(s, a, b, c, d, { arrow: true, w: 2.5, color: X.INK, ...o });
  ar(3.12, 2.25, 4.33, 2.25);
  ar(3.12, 3.85, 4.33, 3.85);
  ar(5.4, 2.82, 5.4, 3.28);
  ar(6.2, 3.28, 6.2, 2.82);
  ar(7.27, 3.65, 8.48, 3.65);
  ar(8.48, 4.1, 7.27, 4.1, { color: X.S });
  ar(10.72, 3.85, 11.03, 3.85);
  D.txt(s, 'commands', { x: 7.27, y: 3.32, w: 1.25, h: 0.3, fontSize: 14, align: 'center', color: X.G });
  D.txt(s, 'turns counted', { x: 7.2, y: 4.15, w: 1.35, h: 0.3, fontSize: 14, align: 'center', color: X.S });
  D.line(s, 11.9, 1.68, 11.9, 1.3, { w: 2.5, color: X.INK });
  D.line(s, 11.9, 1.3, 1.85, 1.3, { w: 2.5, color: X.INK });
  ar(1.85, 1.3, 1.85, 1.68);
  D.txt(s, 'the world has changed, so measure again', { x: 4.3, y: 1.34, w: 5.6, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  D.txt(s, '**Arrows carry numbers. The battery gives energy.** When a robot does not move, look at the connections first: a loose plug or an empty battery.', { x: 0.6, y: 6.15, w: 12.13, h: 0.65, fontSize: 17 });

  s = D.slide(
    'Title only',
    'Fast jobs and slow jobs',
    null,
    `FAST AND SLOW (2 min)
Compare with your own body: you catch a falling cup before you have thought about it. Planning a holiday takes days.
Our small robot uses two computers, one for each kind of job, and the fastest job, holding the wheel speed, even runs inside the motors. That is common, but not necessary. Some robots have one computer that shares its time carefully, large ones have ten or more.
What matters is that a slow job must never stop a fast one. If the program that draws the map needs half a second longer, the wheels must still keep their speed.
Orders of magnitude and the usual layers are in A1.G3.`,
  );
  const sp = [
    ['Fast, simple, regular', 'Many times per second, always at the same rhythm', ['Hold the speed of the wheels', 'Stop at the edge of a stair'], 'Like a **reflex**: you pull your hand away from a hot plate.', X.A, md.MdOutlineBolt],
    ['Slow, but thoughtful', 'Once per second, or only when needed', ['Draw a map of the flat', 'Choose the way to the kitchen'], 'Like a **plan**: you think about the way before you leave.', X.T, md.MdOutlineMap],
  ];
  for (let i = 0; i < 2; i++) {
    const x = 0.6 + i * 6.18,
      r = sp[i];
    D.card(s, x, 1.35, 5.95, 4.2);
    D.dot(s, x + 0.25, 1.58, 0.9, r[4], '');
    await D.icon(s, r[5], x + 0.45, 1.78, 0.5, W, r[0]);
    D.txt(s, r[0], { x: x + 1.35, y: 1.55, w: 4.4, h: 0.45, fontSize: 22, bold: true, color: r[4] });
    D.txt(s, r[1], { x: x + 1.35, y: 2.0, w: 4.4, h: 0.6, fontSize: 15.5, color: X.G });
    D.txt(s, r[2].map((q) => '- ' + q), { x: x + 0.3, y: 2.85, w: 5.4, h: 1.0, fontSize: 18, paraSpaceAfter: 6 });
    D.txt(s, r[3], { x: x + 0.3, y: 4.2, w: 5.4, h: 1.1, fontSize: 18 });
  }
  key(s, 'A slow job must never hold up a fast one. **That is why many robots have two computers.**', 5.75, 0.8);
  D.deeper(s, 'A1.G3', 'How programs are layered');
  const fastAndSlow = s.no; // the second slide with a button to A1.G3: lib/deck.js knows only the way back to the first one

  s = D.slide(
    'Text top',
    'The robot does not see a room, it sees distances',
    ['A **laser scanner** sends out light and measures the distance to the first thing that the light hits. Left: the room. Right: **everything the robot knows about it**.'],
    `SCANNER (3 min)
Let it run once. Then ask the class to look ONLY at the right half and to describe the room. When could they tell that something is a box? (After two sides are visible. They still do not know what is inside.)
Three things to see:
1. Shadows: behind each object there is nothing. "Not measured" is not the same as "empty".
2. The walls on the right are fuzzy. The simulated scanner is wrong by about 2 cm.
3. To draw the points in the right place, the animation uses the TRUE position of the robot. A real robot does not know it. It must find map and position together (lecture C4).
The scanner in our exercise gives 360 distances per turn, one per degree. The animation draws 48 to stay readable.
Ask: "What does a glass door look like?" (Like an open door, because much of the light goes through.)`,
  );
  await D.fit(s, G + 'A1_topic2_scanner.gif', 2.0, 2.1, 9.3, 4.4, 'Animation: a robot scans a room with laser rays and collects the measured points');
  D.txt(s, 'The room from above', { x: 2.0, y: 6.52, w: 4.4, h: 0.3, fontSize: 15, color: X.G, align: 'center' });
  D.txt(s, 'What the robot has measured', { x: 6.9, y: 6.52, w: 4.4, h: 0.3, fontSize: 15, color: X.G, align: 'center' });

  s = D.slide(
    'Text left',
    'Two wheels are enough to go anywhere',
    [
      'Our robot has no steering wheel. It has two motors, one for each wheel.',
      '**Same speed:** it goes straight.',
      '**Both forward, one faster:** it drives a curve, towards the slower wheel.',
      '**Same speed, opposite directions:** it turns on the spot.',
      'It can never slide sideways. The program chooses only two numbers in each round.',
    ],
    `TWO WHEELS (3 min)
Play it with two volunteers who hold a broomstick between them. Both walk at the same speed: straight. One walks faster: a curve. One goes forward, one backward: they turn on the spot.
A small ball or roller at the back supports the robot; it is not driven.
The numbers in the animation are radians per second; one turn is 6.28 radians. 4 and 5 give a curve with a radius of 72 cm. The formulas are in A1.G5.
What about 4 and -2? Opposite directions, but not equal: the robot turns and also moves forward a little.
"Anywhere" means anywhere on a flat floor with enough space to turn.`,
  );
  await H.fig(s, G + 'A1_topic2_wheels.gif', 'Animation: three small robots from above: equal wheel speeds drive straight, unequal speeds drive a curve, equal speeds in opposite directions turn on the spot', {
    cap: 'Numbers: how fast the wheels turn, in radians per second (A1.G5).',
    key: 'Everything the robot does on the floor comes from **two wheel speeds**.',
  });
  D.deeper(s, 'A1.G5', 'Two wheels: the equations');

  s = D.slide(
    'Text left',
    'One rule is enough to drive through a room',
    [
      'The first program of this course has one rule:',
      '**Is something ahead closer than half a metre? Then turn. If not, drive.**',
      'The robot does not know where it is. It has no map and no goal. Still it finds its way between the boxes, because it looks again 16 times per second.',
      'You run this program in the exercise.',
    ],
    `ONE RULE (3 min)
Say the rule aloud and let the class play the robot: "wall at 80 cm?" (drive) "at 40 cm?" (turn).
"Ahead" means a narrow part of the view: 40 of the 360 distances. At half a metre, this window is 34 cm wide. The robot itself is 18 cm wide.
The animation follows the same rule with the same numbers as the exercise and runs about five times as fast as the real robot.
Ask: "Will it ever get stuck?" Collect opinions, do not answer. Experiments 1 and 2 answer it.
For those who want to see the program: nine lines, explained one by one in A1.G4.`,
  );
  await H.fig(s, G + 'A1_topic2_rule.gif', 'Animation: a small robot drives through a room with boxes; when the free distance ahead falls below half a metre it turns', {
    key: 'A simple rule, repeated often, can do a lot. **It needs no map.**',
  });
  D.deeper(s, 'A1.G4', 'The program, line by line');

  s = D.slide(
    'Text top',
    'When does the robot stop?',
    ['A loop goes on for ever. Somebody has to say when it ends. This is the **stopping condition**, and every robot needs one before it starts.'],
    `STOPPING CONDITION (3 min)
Ask first: "When should a robot vacuum stop?" Collect. Then sort the answers into the three cards.
The exercise has only the first kind: it stops after two minutes. In experiment 2 the robot gets stuck, and because nobody wrote a rule for that, it goes on pushing. The class will see it.
Third card: who decides what "danger" is? The robot measures a distance or a force; people choose the limit.
Standing still is a safe state for a robot on the floor. For a drone it is not. We come back to this in lectures C6 and E3.`,
  );
  await three(
    s,
    [
      ['The job is done', 'The floor is clean. The box is on the shelf. Two minutes are over.', md.MdOutlineFlag, X.OK],
      ['It is stuck', 'The wheels turn, but the picture stays the same. After three tries: stop and **call a person**.', md.MdOutlineReplay, AMB],
      ['It is dangerous', 'A person is too close. A sensor falls silent. Then: stop **first**, ask later.', md.MdOutlinePanTool, X.A],
    ],
    2.3,
    3.4,
  );
  key(s, 'If you forget the second rule, the robot pushes against a wall until its battery is empty.', 5.88, 0.75);

  s = D.slide(
    'Text left',
    'Looking while you move is better than a perfect start',
    [
      'Two equal robots should follow the line. On both, the right wheel is **3% too fast**. No robot is perfect.',
      '**Without looking** (open loop): it drives as planned and never checks. After 4 metres it is about 1.5 metres off.',
      '**With looking** (closed loop): it measures how far it is from the line and where it points, and steers back. It ends 2 centimetres off.',
    ],
    `OPEN AND CLOSED LOOP (4 min)
Close your eyes and walk to the door: open loop. Open them: closed loop. Let a volunteer try, with somebody beside them.
Both robots have the same error. The second one does not remove the error, it corrects its effect again and again.
Everyday examples. Open loop: a toaster with a timer. Closed loop: a fridge that measures its temperature.
Computed for the data of TurtleBot3, 20 seconds at 0.2 m/s: 1.45 m off the line and turned by 43 degrees.
The rule in the simulation: the turn rate is -2.1 times the distance to the side, minus 1.12 times the angle, and at most 1.2 radians per second.
A robot can be closed loop in one thing and open loop in another. The factory arm of A1.1 measures the angles of its joints and corrects them all the time. But it does not measure where the part is. For the job, it is open loop.
How strongly a robot should steer back is the question of lecture A6, and of A1.3 today.`,
  );
  await H.fig(s, G + 'A1_slide27_topic2_openclosed.gif', 'Animation: two robots with the same wheel error follow a line; the one that does not measure drifts away, the one that measures stays on the line', {
    key: '**Feedback** corrects errors that you did not know before you started.',
    src: 'Own calculation with the data of the small robot, 20 seconds at 0.2 metres per second.',
  });

  s = D.slide(
    'Text left',
    'Feedback cannot repair everything',
    [
      'The scanner looks straight ahead, about 17 centimetres above the floor. It sees the box, so the robot stops.',
      'At a step down, the light meets nothing. For the robot this means: the way is free.',
      '**What is not measured cannot be corrected.**',
      'And some mistakes cannot be undone. In the air, turning the wheels does not help.',
    ],
    `LIMITS OF FEEDBACK (3 min)
The program in this picture is not the one of the exercise. It stops 25 cm before anything the scanner sees. The robot in the exercise turns at half a metre.
Ask: "Which second sensor would solve this?" (One that looks down at the floor. The robot vacuum in A1.5 has several.)
A shoe is the same problem: it is lower than 17 cm, so the light passes above it.
Four cases in which feedback does not help: the error is not measured (step, shoe); the measurement comes too late (A1.3); the motor is too weak to correct; the mistake cannot be undone (stairs, broken glass).
A bad plan is another one: a robot that follows the wrong line perfectly still arrives in the wrong room.
So robots need both: a reasonable plan, and feedback.`,
  );
  await H.fig(s, G + 'A1_topic2_blind_spot.gif', 'Animation from the side: above, the light of the scanner hits a box and the robot stops; below, the light passes over a step down and the robot falls', {
    cap: 'The rule in this picture: stop 25 cm before anything the scanner sees.',
    key: 'Before you improve the program, ask: **can the robot see the problem at all?**',
  });

  s = D.slide(
    'Title only',
    'Change the body, and the jobs stay the same',
    null,
    `SAME JOBS, OTHER BODIES (1 min)
Cover one column with your hand and let the class guess it.
The table is a simplified picture: each cell names one typical part, not all of them.
This is why one course can treat very different robots. Somebody who understands the loop of the small robot understands the loop of a drone.
The seven rows return as the seven questions in A1.5.`,
  );
  D.table(
    s,
    [
      ['Job', 'Small robot', 'Drone', 'Robot arm'],
      ['[[s|Sense]]', 'Distance to the walls', 'Tilt and height', 'Angle of each joint'],
      ['[[t|Think fast]]', 'Hold the wheel speed', 'Stay level', 'Follow the path'],
      ['[[t|Think slowly]]', 'Find a way to the kitchen', 'Fly around a tree', 'Choose where to grasp'],
      ['[[a|Act]]', 'Two wheels', 'Four propellers', 'Six joints and a hand'],
      ['**Energy**', 'Battery for hours', 'Battery for minutes', 'A socket in the wall'],
      ['**Skeleton**', 'Plates and spacers', 'Light frame', 'Stiff metal tubes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 3.35, 3.33, 3.35], fs: 18, rowH: 0.62 },
  );
  key(s, 'Learn the loop once, and you can read any robot.', 5.95, 0.75, 20);

  // ═════════════════════════════ A1.3
  D.section('A1.3 Why robots are hard', 'A1.3');

  s = opener(
    'A1.3',
    'Why is it still so hard?',
    ['The loop fits on one slide. The real world does not. Four enemies wait for every robot.'],
    'About 30 minutes',
    `TRANSITION (1 min)
Go back to the answers to the first question of today: whom would you trust alone in your home, and why? Most of the worries belong to one of the four enemies on the next slides.`,
  );
  await D.fit(s, A + 'A1_slide29_topic3_grip_dark.png', 7.6, 1.2, 5.0, 5.2, 'A robot hand holds a box');

  s = D.slide(
    'Text left',
    'What is easy for us is hard for machines',
    [
      'In 1997 a computer beat the world champion in chess. To fold a towel is still a task for research (December 2026).',
      'In 1988 the robot researcher Hans Moravec described this: what a small child does easily is often very hard for a machine. It is called **Moravec’s paradox**.',
      'His explanation: animals have practised seeing and moving for hundreds of millions of years. Chess is new.',
    ],
    `MORAVEC'S PARADOX (2 min)
Let a student take a key out of a full pocket without looking. Then ask how they did it. They cannot say. What we cannot describe, we cannot easily program. This is one reason to let robots learn from examples (lecture D2).
1997: the computer Deep Blue beat Garry Kasparov.
A warning for everybody who uses chatbots: a program that writes well has not yet shown that it can pick up a glass.
Sources: Moravec, Mind Children (1988); Campbell and others, Deep Blue (2002).`,
  );
  const mv = [
    ['Easy for computers, hard for us', X.T, [[fa.FaChessKnight, 'Win at chess'], [md.MdOutlineCalculate, 'Multiply two long numbers'], [md.MdOutlineMap, 'Remember every street']]],
    ['Easy for a small child, hard for robots', X.A, [[gi.GiTowel || md.MdDryCleaning, 'Fold a towel'], [md.MdOutlineKey, 'Find the keys in a bag'], [md.MdOutlineDirectionsWalk, 'Walk over toys']]],
  ];
  for (let i = 0; i < 2; i++) {
    const y = 1.35 + i * 2.66;
    D.card(s, 5.7, y, 7.03, 2.52);
    D.txt(s, mv[i][0], { x: 5.95, y: y + 0.15, w: 6.5, h: 0.4, fontSize: 19, bold: true, color: mv[i][1] });
    for (let j = 0; j < 3; j++) {
      const x = 5.95 + j * 2.24;
      D.dot(s, x + 0.56, y + 0.72, 0.9, mv[i][1], '');
      await D.icon(s, mv[i][2][j][0], x + 0.77, y + 0.93, 0.48, W, mv[i][2][j][1]);
      D.txt(s, mv[i][2][j][1], { x: x, y: y + 1.72, w: 2.05, h: 0.7, fontSize: 16, align: 'center' });
    }
  }
  src(s, H.cites('moravec1988', 'campbell2002'), 5.7, 6.62, 7.0);

  s = D.slide(
    'Title only',
    'Four enemies of every robot',
    null,
    `FOUR ENEMIES (2 min)
Overview. Each one gets its own slides. The programs in later lectures are mostly answers to these four.
Let the class find an everyday example for each: a fuzzy photo, a video call with an echo, a wet glass, a lift that is out of order once a year.`,
  );
  const en = [
    ['Noise', 'Every measurement is a little wrong. So is every movement.', 'The robot thinks it is here. It is 20 cm further left.', md.MdOutlineBlurOn, X.S],
    ['Delay', 'Thinking takes time, and the world does not wait.', 'The picture is old when the wheels react.', md.MdOutlineHourglassEmpty, X.T],
    ['Contact', 'When you touch something, small errors have large effects.', 'The glass slips, or it breaks.', md.MdOutlineTouchApp, X.A],
    ['Rare events', 'What works 99 times can still fail the next time.', 'A child in a costume. A cable on the floor.', md.MdOutlineReportProblem, AMB],
  ];
  for (let i = 0; i < 4; i++) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 2.68,
      e = en[i];
    D.card(s, x, y, 5.95, 2.52);
    D.dot(s, x + 0.25, y + 0.3, 1.0, e[4], '');
    await D.icon(s, e[3], x + 0.49, y + 0.54, 0.52, W, e[0]);
    D.txt(s, e[0], { x: x + 1.5, y: y + 0.22, w: 4.2, h: 0.45, fontSize: 23, bold: true, color: e[4] });
    D.txt(s, e[1], { x: x + 1.5, y: y + 0.72, w: 4.25, h: 0.8, fontSize: 17 });
    D.txt(s, e[2], { x: x + 1.5, y: y + 1.62, w: 4.25, h: 0.75, fontSize: 15.5, color: X.G });
  }

  s = D.slide(
    'Text left',
    'Noise: the longer it drives, the less it knows',
    [
      '**Noise** means small random errors. Wheels slip a little. A measurement is a little too long or too short.',
      'Here 260 equal robots drive the same ten metres. They only count the turns of their wheels. Each one **thinks** it is on the line.',
      'At the end, half of them are more than 60 cm away from it.',
    ],
    `NOISE (3 min)
Each orange dot is one simulated robot. The dark robot is the place where all of them think they are.
Two kinds of error are built in. A constant one: each robot has slightly wrong wheels and always turns a little to the same side. A random one: a little slip in every step of 8 cm.
Median distance from the line at the end: 60 cm. The numbers depend on the errors that we chose for this simulation. Real robots can be better or worse.
Look at the shape: a thin curved band. The robots know quite well how far they have driven, but not how far to the side they are.
The name for counting turns to find your place is odometry or dead reckoning (lecture B1).
Ask: "How could you halve the error without better motors?" (Look at something you know, halfway.)`,
  );
  await H.fig(s, G + 'A1_topic3_spread.gif', 'Animation: 260 simulated robots spread out sideways while they drive ten metres', {
    cap: 'Each dot is one simulated robot. The dark robot: where all think they are.',
    key: 'More counting does not help. **The robot must look at the world again:** a wall, a door, a sign.',
    src: 'Own simulation with chosen errors: 0.55° per metre constant, 2.1° random after one metre.',
  });

  s = D.slide(
    'Text left',
    'One degree is enough to miss the door',
    [
      'The robot is turned by only **one degree** too far. You would not see it.',
      'After 10 metres it is 17 centimetres beside its path. In a narrow door, it hits the frame.',
      'So a small error in direction becomes a large error in place, if the way is long enough.',
    ],
    `ONE DEGREE (2 min)
Show one degree with your arm: at the end of an arm of 60 cm it is one centimetre.
Rule for the head: one degree is 1.7 cm per metre.
Check: 10 m times the sine of 1 degree = 0.17 m.
Ask: "What about two degrees after five metres?" (Also 17 cm.)
How a constant and a random error add up over the way is in A1.G6.`,
  );
  await H.fig(s, A + 'A1_topic3_one_degree.png', 'Drawing: a robot turned by one degree is 17 centimetres beside its path after ten metres', {
    key: '**One degree is 1.7 centimetres for every metre.**',
    fs: 22,
  });
  D.deeper(s, 'A1.G6', 'How position errors grow');

  s = D.slide(
    'Text left',
    'Delay: late information makes the robot swing',
    [
      '**Delay** is the time between measuring and reacting.',
      'Three robots have the same rule: go to the line, faster when it is far away. Only the age of their measurement differs.',
      '**Fresh:** it arrives calmly.',
      '**0.3 seconds old:** it goes a little too far and comes back.',
      '**0.9 seconds old:** it corrects an error that is long gone. Each swing is larger than the last.',
    ],
    `DELAY (3 min)
The shower in a hotel: you turn the tap, nothing happens, you turn more, then it is too hot, you turn back too far.
Two ways to help: make the delay shorter, or react more gently. To measure more often is not enough if each measurement is still old when it is used. In the shower we do the second.
How much delay is allowed depends on the rule and on the robot. For the simple rule in this animation the limit is 0.78 s. For another robot it is another number. The calculation and its conditions are in A1.G7.
Mars: a radio signal needs several minutes. Nobody can steer a rover from the Earth like a toy car. So the rover gets a goal and drives by itself.`,
  );
  await H.fig(s, G + 'A1_topic3_delay.gif', 'Animation: three robots with fresh, 0.3 second old and 0.9 second old measurements approach a line; the last one swings more and more', {
    cap: 'Left: the robots and the line. Right: their position over time.',
    key: 'Two ways to help: **use fresher data, or react more gently.**',
    src: 'Own simulation. The robot closes its distance to the line with 2 per second.',
  });
  D.deeper(s, 'A1.G7', 'When does it get unstable?');

  s = D.slide(
    'Text left',
    'During the delay, the robot drives blind',
    [
      'Light falls into the camera, a program looks at the picture, another one decides, the motor reacts. Many small times add up. Here: **0.14 seconds**.',
      'A small robot drives 3 centimetres in this time, a car in the city 2 metres.',
      'After that it still has to brake.',
    ],
    `DRIVEN BLIND (2 min)
The parts of our example: camera 33 ms, finding objects 50 ms, deciding 20 ms, messages 10 ms, motor 30 ms, together 143 ms. These are our own example values, not measurements of a certain robot.
Speed times time: 0.22 m/s x 0.143 s = 3 cm; 1.5 m/s: 21 cm; 5 m/s: 72 cm; 13.9 m/s (50 km/h): 2.0 m.
With braking, for the warehouse robot: 0.21 m blind plus 0.75 m to brake at 1.5 m/s² = 0.96 m. So it must see at least one metre ahead.
The same sum in the exercise, experiment 3: 0.22 m/s x 1.28 s = 28 cm. The robot turns at 30 cm, but this is measured from the scanner, and the front of the robot is 6.5 cm ahead of it. So nothing is left.
A typical mistake in student projects: old pictures wait in a queue, and the program looks at the past. Always take the newest one.`,
  );
  await H.fig(s, A + 'A1_topic3_driven_blind.png', 'Drawing: distance driven during 0.14 seconds of delay: small robot 3 cm, warehouse robot 21 cm, drone 72 cm, car 2 metres', {
    key: '**The robot must see further than it drives blind, plus the way it needs to brake.**',
    src: 'Own calculation. The delay of 143 milliseconds is an example: 33 + 50 + 20 + 10 + 30.',
  });

  s = D.slide(
    'Text left',
    'Contact: the same grip lifts one box and not the other',
    [
      'Both hands get the same commands: same way up, same force. Both boxes weigh one kilogram.',
      'Only the surface is different. **Friction** is the force between two surfaces that works against sliding.',
      'You cannot see friction in a photo. You feel it when you touch.',
      'Why not squeeze harder? Try that with an egg.',
    ],
    `CONTACT (3 min)
A physics simulation (MuJoCo) with a model of the hand by Franka Robotics. Each finger presses with 12 newtons. The friction number is 0.25 on the left and 0.60 on the right. The box needs at least 0.41, so on the left the fingers slide up along the box, and it never leaves the table. The calculation is in A1.G8.
Newton is the unit of force: a bar of chocolate (100 g) weighs about one newton.
Ask: "The cardboard box gets wet. What happens?" The program is the same, the robot is the same, and now it may lose the box.
Two ways to help: measure the force and give way (lecture B2), or learn from many grasps (lectures D1 and D2).`,
  );
  [
    ['low', 'Smooth surface', X.A],
    ['high', 'Rough surface', X.OK],
  ].forEach((g, i) => {
    const x = 5.7 + i * 3.6;
    D.card(s, x, 1.35, 3.43, 4.35);
    D.img(s, G + `A1_slide35_topic3_grip_${g[0]}.gif`, x + 0.085, 1.42, 3.26, 3.61, i ? 'Animation: rough surface: the robot hand goes up and the box comes along' : 'Animation: smooth surface: the robot hand goes up, the fingers slide off, and the box stays on the table');
    D.txt(s, g[1], { x: x + 0.1, y: 5.12, w: 3.23, h: 0.42, fontSize: 19, bold: true, color: g[2], align: 'center' });
  });
  D.card(s, 5.7, 5.8, 7.03, 0.7);
  D.txt(s, 'The program is the same. **The surface makes the difference.**', { x: 5.95, y: 5.8, w: 6.55, h: 0.7, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in MuJoCo. Each finger presses with 12 newtons, the weight of 1.2 kilograms.', 5.7, 6.62, 7.0);
  D.deeper(s, 'A1.G8', 'Friction and stiffness');

  s = D.slide(
    'Text left',
    '99% sounds good. In a warehouse it is ten failures a day',
    [
      'A robot arm takes parcels from a box. It succeeds **99 times out of 100**. For an exam, that would be excellent.',
      'But it works all day: **1,000 parcels**. So we expect about ten failures a day. If each one needs a person, somebody walks there ten times.',
      'So always ask two questions: how often does it succeed, and **how often does it try?**',
    ],
    `99 PERCENT (3 min)
Each small square is one attempt of one day.
Expected number: 1,000 x 0.01 = 10. It is an average. If the attempts are independent, most days have between 4 and 17 failures.
99.9% would mean one failure a day, 99.99% one in ten days.
A failure is not a disaster if the robot notices it and tries again. What costs money is the failure that needs a person. Ask a maker for both numbers: failures, and calls for help.
1,000 attempts a day is our example. A robot vacuum starts once a day; 99% there means a failure every three months.`,
  );
  await H.fig(s, A + 'A1_topic3_thousand_picks.png', 'Picture: one thousand small squares, ten of them orange, for ten failures in one thousand attempts', {
    cap: 'One day of work: 1,000 attempts, 10 failures.',
    key: 'Ten failures a day are an average. **What counts is how many of them need a person.**',
  });

  s = D.slide(
    'Text left',
    '100 good tests do not prove 99%',
    [
      'You test a robot 100 times. It never fails. Is it 99% reliable? You do not know yet.',
      'A robot that fails 2 times in 100 can also pass this test: about **one time in eight**.',
      '**Rule of three:** after good tests without one failure, the failure rate may still be **up to 3 divided by the number of tests**.',
    ],
    `RULE OF THREE (4 min)
Conditions, please say them: the tests are independent of each other, they are done under the same conditions as the later work, and not one failure happened. Then the statement holds with 95% confidence. If the tests were done in one tidy laboratory, they say nothing about a kitchen.
Check: a 98% robot passes 100 tests in a row with the chance 0.98^100 = 13%, about one in eight.
DEMO VIDEOS: one successful film shows that it is possible. It does not show how often. Ask how many attempts are behind it.
Common mistake: "300 tests prove that it is 99%". They are no proof. They support the sentence "it fails at most 1 time in 100", with 95% confidence. What this means is in A1.G9.
The proof, and the 275 million miles for cars without a driver, are in A1.G9.
Source: Hanley and Lippman-Hand (1983).`,
  );
  D.table(
    s,
    [
      ['Good tests, no failure', 'Failure rate may be up to', 'So it works at least'],
      ['30', '10%', '90%'],
      ['100', '3%', '97%'],
      ['**300**', '**1%**', '**99%**'],
      ['3,000', '0.1%', '99.9%'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.15, 2.53, 2.35], fs: 17, rowH: [0.72, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 4.85, 7.03, 1.6);
  D.txt(s, '**Only if** no test fails, the tests do not influence each other, and place and task are the same as later at work. With 95% confidence.', { x: 5.95, y: 4.85, w: 6.55, h: 1.6, fontSize: 18, valign: 'middle' });
  src(s, D.cite('hanley1983'), 5.7, 6.55, 7.03);
  D.deeper(s, 'A1.G9', 'How many tests are enough?');

  s = D.slide(
    'Text left',
    'Long jobs multiply small failures',
    [
      'To make tea takes about 20 steps: find the kettle, hold it, open the tap, and so on.',
      'Each step works **95 times out of 100**. How often do you get tea?',
      'All 20 steps must work. If they do not influence each other, we multiply: 0.95 × 0.95 × … = **0.36**. In about two of three tries there is no tea.',
      'The best help: notice a failed step and **try again**.',
    ],
    `LONG JOBS (3 min)
Let the class guess before you show the number. Most say 80 or 90 percent.
0.95 to the power of 20 is 0.36. With 99% per step it is 0.82. For 90% over 20 steps you need 99.5% per step.
If the robot notices a failed step and has a second try with the same chance, 95% per step becomes 99.75%, and 20 steps then work in 95% of the cases.
If the steps do influence each other, the number changes. In the extreme case that all 20 fail together or not at all, the job works 95 times out of 100.
"About 20 steps" is our own count. Let the class count theirs; it is good practice for lecture C6.`,
  );
  const steps = Array.from({ length: 31 }, (_, i) => i);
  H.lines(
    s,
    steps,
    [
      ['99.5% per step', steps.map((n) => 100 * 0.995 ** n), 'k'],
      ['99% per step', steps.map((n) => 100 * 0.99 ** n), 's'],
      ['95% per step', steps.map((n) => 100 * 0.95 ** n), 'a'],
    ],
    5.7,
    1.3,
    7.03,
    4.35,
    { lo: 0, hi: 100, unit: 25, xu: 5, xf: '0', xt: 'Number of steps', title: 'Chance that the whole job works (%)', alt: 'Chart: chance of finishing a job over the number of steps, for three success rates per step' },
  );
  D.card(s, 5.7, 5.78, 7.03, 0.8);
  D.txt(s, 'At 20 steps: **90%** (green), **82%** (teal), **36%** (orange).', { x: 5.95, y: 5.78, w: 6.55, h: 0.8, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Title only',
    'What helps against the four enemies',
    null,
    `WHAT HELPS (1 min)
This slide is a preview of the course. Do not explain the answers now, only say where they come.
The first thing that helps against all four: make the job easier. A mark on the floor, a tray with fixed places, a slower speed.`,
  );
  D.table(
    s,
    [
      ['Enemy', 'What helps', 'Where in the course'],
      ['[[s|Noise]]', 'Measure again, and combine several sensors', 'A3, C3, C4'],
      ['[[t|Delay]]', 'Shorter ways, gentler reactions, two levels of thinking', 'A6, C1, D4'],
      ['[[a|Contact]]', 'Feel the force, and give way', 'A4, B2, D1'],
      [{ t: '**Rare events**', color: AMB }, 'Test a lot, notice failures, stop safely', 'C6, E3, E4'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.3, 7.03, 2.8], fs: 20, rowH: 0.78 },
  );
  key(s, 'And against all four: **make the job easier.** A mark on the floor can be worth more than a new program.', 5.6, 0.95, 19);

  // ═════════════════════════════ A1.4
  D.section('A1.4 Who uses robots', 'A1.4');

  s = opener(
    'A1.4',
    'Who uses robots, and for what?',
    ['Robots are at work in more places than you see. A short walk through six of them, and the question every buyer asks.'],
    'About 7 minutes',
    `TRANSITION (1 min)
In the short version of the lecture this topic is reading at home.
Picture: an arm welds a steel frame, and a fence keeps people away. Our own 3D scene with the model of a UR5e.`,
  );
  await D.fit(s, A + 'A1_topic4_factory.jpg', 6.9, 1.7, 5.9, 4.2, 'A robot arm welds a steel frame on a table, with a fence behind it, 3D drawing');

  s = D.slide(
    'Title only',
    'Every 52 seconds, a factory gets a new robot',
    null,
    `FACTORY ROBOTS (1 min)
The numbers are from the International Federation of Robotics (IFR), World Robotics 2026, for the year 2025: 603,307 new industrial robots, 5,079,078 in use, 354,226 of the new ones in China (59%). The USA installed 38,428.
52 seconds is our calculation: 31.5 million seconds in a year divided by 603,307.
Ask before you show it: "Which country buys the most?" and "How many are humanoid?" (Makers reported almost 6,900 humanoid robots sold in 2025: 603,307 / 6,900 = 87. The two numbers come from two surveys, so 87 compares sizes, it is not an exact ratio.)
What counts as an industrial robot is defined in the ISO standard: in short, an automatic arm that can be programmed for different jobs, with three or more axes. More in A1.G1.`,
  );
  const big3 = async (list) => {
    for (let i = 0; i < 3; i++) {
      const [num, head, text, Ic, col] = list[i],
        x = 0.6 + i * 4.11;
      D.card(s, x, 1.35, 3.91, 4.2);
      D.dot(s, x + 0.25, 1.6, 0.9, col, '');
      await D.icon(s, Ic, x + 0.45, 1.8, 0.5, W, head);
      D.txt(s, num, { x: x + 0.25, y: 2.7, w: 3.5, h: 0.75, fontSize: 40, bold: true, color: col });
      D.txt(s, head, { x: x + 0.25, y: 3.45, w: 3.5, h: 0.4, fontSize: 19, bold: true });
      D.txt(s, text, { x: x + 0.25, y: 3.95, w: 3.45, h: 1.45, fontSize: 17 });
    }
  };
  await big3([
    ['603,000', 'new in 2025', 'Factory robots that started work in one year, in the whole world.', md.MdOutlinePrecisionManufacturing, X.A],
    ['5.1 million', 'at work', 'Factory robots in use at the end of 2025.', md.MdOutlineFactory, X.S],
    ['59%', 'in China', 'More than half of all new factory robots were installed there.', md.MdOutlinePublic, X.T],
  ]);
  key(s, 'For each **humanoid** robot that makers reported for 2025, factories got **87 of these robots**. Most of them are arms.', 5.75, 0.8);
  src(s, 'International Federation of Robotics (2026), reports on industrial and on service robots, rounded. 52 seconds and 87: own calculation.');

  s = D.slide(
    'Title only',
    'Outside the factory: many small helpers',
    null,
    `SERVICE ROBOTS (1 min)
Numbers for 2025 from the IFR, World Robotics 2026, press conference, page 28: about 250,000 professional service robots, 15,300 medical robots, 34.2 million consumer robots.
READ THE SMALL PRINT: these numbers come from 238 of the 1,001 makers that the IFR knows. They are not scaled up, so the real numbers are higher. Other makers answer in each year, so the IFR warns against comparing the years.
Good habit for every statistic: who was asked, what was counted, what was left out? Cars without a driver are not in these numbers.
Number of robots is not the same as money: one surgical robot costs far more than a vacuum cleaner.`,
  );
  await big3([
    ['250,000', 'sold to companies', 'They carry goods, clean halls, bring food to tables.', md.MdOutlineLocalShipping, X.S],
    ['15,300', 'sold for medicine', 'Few, but expensive. Each type needs a long approval.', md.MdOutlineMedicalServices, X.T],
    ['34 million', 'sold for the home', 'Mostly for floors and lawns. This is how most people meet a robot.', md.MdOutlineHome, X.A],
  ]);
  key(s, '**Read the small print:** only 238 of 1,001 makers gave numbers. The real numbers are higher.', 5.75, 0.8);
  src(s, 'Year 2025: International Federation of Robotics (2026), market presentation, page 28, rounded');

  const mk3 = async (list, title, notes) => {
    s = D.slide('Title only', title, null, notes);
    for (let i = 0; i < 3; i++) {
      const e = list[i],
        x = 0.6 + i * 4.11,
        w = 3.91;
      D.card(s, x, 1.3, w, 5.4);
      s.addImage({ path: A + e[1], x: x + 0.1, y: 1.4, w: w - 0.2, h: 2.25, altText: e[2], objectName: e[0] + ' picture' });
      D.txt(s, e[0], { x: x + 0.2, y: 3.75, w: w - 0.4, h: 0.42, fontSize: 21, bold: true });
      [['Job', e[3], X.A], ['Why', e[4], X.S], ['Hard', e[5], X.T]].forEach((r, j) => {
        D.txt(s, r[0], { x: x + 0.2, y: 4.27 + j * 0.8, w: 0.75, h: 0.75, fontSize: 16, bold: true, color: r[2] });
        D.txt(s, r[1], { x: x + 0.97, y: 4.27 + j * 0.8, w: w - 1.12, h: 0.78, fontSize: 16 });
      });
    }
  };
  await mk3(
    [
      ['Factory', 'A1_topic4_factory.jpg', 'A robot arm welds a steel frame on a table, with a fence behind it, 3D drawing', 'Weld, paint, load machines', 'Good quality at three in the morning too', 'Every new product needs new work'],
      ['Warehouse', 'A1_topic4_warehouse.jpg', 'A flat driving robot carries a shelf with parcels, and a second one drives without a load, 3D drawing', 'Carry shelves and parcels', 'People walk less', 'To grasp a million different things'],
      ['Hospital', 'A1_slide43_topic4_medical_c.jpg', 'Sketch of a surgical set-up with three arms', 'Hold and move instruments', 'Steady hands through small openings', 'Proof that it is safe, and trust'],
    ],
    'Where the world is prepared for the robot',
    `PLACES 1 (1 min)
For each place ask the same three things: what is the job, why a robot, what is hard? Students can do it for any other place themselves.
WAREHOUSE: some robots bring the whole shelf to the person. The robot does the driving, the person does the grasping. A good division of work.
HOSPITAL: lecture E7 is about medical robots.
Pictures: our own 3D scenes. The factory has the model of a UR5e with our own welding tool. The warehouse robots are our own design. The surgical set-up is a sketch with three research arms, not a real product.`,
  );
  await mk3(
    [
      ['Farm', 'A1_topic4_farm.jpg', 'A farm robot on four wheels drives over a row of young plants, 3D drawing', 'Milk, weed, harvest', 'Too few people at harvest time', 'Mud, sun, soft fruit, no two plants alike'],
      ['Home', 'A1_topic4_home.jpg', 'A robot vacuum on a wooden floor, with a sofa behind it and crumbs in front of it, 3D drawing', 'Clean floors, cut grass', 'Few people like the job', 'Every home is different, and the price must be low'],
      ['Rescue and defence', 'A1_topic4_rescue.jpg', 'A robot on tracks with a camera on a mast drives over broken concrete, 3D drawing', 'Search, clear explosives', 'Keep people out of danger', 'No radio, no map, and hard questions of right and wrong'],
    ],
    'Where nothing is prepared',
    `PLACES 2 (1 min)
FARM: close to home for Çukurova. Milking robots work well because the cow comes to the robot: again the world was made simpler. Soft fruit is still hard. Ask who has worked in a harvest and what would confuse a robot.
HOME: a factory accepts a price of 50,000 euros, a home does not.
DEFENCE: students will have opinions. Keep to two questions: who decides, and who is responsible? They return in lectures E3 and E5.
Pictures: our own 3D scenes. The robots are our own designs, no real products. The farm robot loosens weeds beside the plants with small blades.`,
  );

  s = D.slide(
    'Text left',
    'A robot is bought when it pays for itself',
    [
      'A buyer asks: after how many years has the robot earned its price? This is the **payback time**.',
      'Example: a robot cell (robot, hand, fence and programs) costs 100,000 euros. It saves 50,000 a year and needs 8,000 for service.',
      '100,000 ÷ (50,000 − 8,000) = **2.4 years**',
      'If it works only half as much, it saves 25,000. Then it takes almost **six years**.',
    ],
    `PAYBACK (2 min)
The numbers are invented and round, for practice.
Two shifts: 100 / (50 - 8) = 2.4 years. One shift: 100 / (25 - 8) = 5.9 years. Payback is where a line crosses zero.
Ask: "Whose work is saved here?" Say it openly. Sometimes people get better work, sometimes they do not. Lectures E3 and E5 come back to this.
What the simple formula leaves out (interest, changes of the product, breakdowns) is in A1.G10. Lecture E4 asks when to buy and when to build.
Whether six years are too long depends on how long the product is made and how long the robot lasts. Ask the class for an example of each.`,
  );
  const yrs = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  H.lines(
    s,
    yrs,
    [
      ['Works two shifts a day', yrs.map((t) => -100 + 42 * t), 's'],
      ['Works one shift a day', yrs.map((t) => -100 + 17 * t), 'a'],
    ],
    5.7,
    1.3,
    7.03,
    4.4,
    { lo: -100, hi: 250, unit: 50, xu: 1, xf: '0', xt: 'Years', title: 'Money earned minus money spent (thousand euros)', alt: 'Chart: money over eight years for two shifts and one shift; the lines cross zero after 2.4 and 5.9 years' },
  );
  D.card(s, 5.7, 5.78, 7.03, 0.8);
  D.txt(s, 'The same robot pays back fast in one place and slowly in another.', { x: 5.95, y: 5.78, w: 6.55, h: 0.8, fontSize: 18, bold: true, valign: 'middle' });
  D.deeper(s, 'A1.G10', 'Payback with interest');

  // ═════════════════════════════ A1.5
  D.section('A1.5 Take a robot apart', 'A1.5');

  s = opener(
    'A1.5',
    'Can you read a robot you have never seen?',
    ['A mechanic opens the bonnet of a car. You can read a robot with seven questions and its manual. No screwdriver needed.'],
    'About 20 minutes, half of it group work',
    `TRANSITION (1 min)
Ask students to form groups of three now, so that they sit together when the exercise starts. Working alone at home is fine too.`,
  );
  await D.fit(s, A + 'A1_slide46_topic5_vac_x.png', 7.5, 0.6, 5.2, 6.3, 'Exploded view of a robot vacuum');

  s = D.slide(
    'Title only',
    'Seven questions to read any robot',
    null,
    `THE METHOD (2 min)
These are the rows of the table in A1.2, turned into questions. The first one is new and matters most: the job.
The order is important. If you start with the parts, you describe a robot without understanding it.
Question 5: battery energy divided by running time is the average power. Example on the slide after the next.`,
  );
  const sq = [
    ['1', 'What is the job, and where?', 'Task, domain, fallback', X.INK],
    ['2', 'What does it sense?', 'What would go wrong without it?', X.S],
    ['3', 'Where does it think?', 'What must be fast, what may be slow?', X.T],
    ['4', 'How does it act?', 'Count the motors', X.A],
    ['5', 'What feeds it?', 'Battery energy ÷ running time = power', AMB],
    ['6', 'What holds it together?', 'Material, weight, place of the heavy parts', X.G],
    ['7', 'Whom does it talk to?', 'People, an app, other robots', X.G],
  ];
  sq.forEach((r, i) => {
    const c = i < 4 ? 0 : 1,
      y = 1.35 + (c ? i - 4 : i) * 1.32,
      x = c ? 6.78 : 0.6;
    D.card(s, x, y, 5.95, 1.18);
    D.dot(s, x + 0.2, y + 0.26, 0.66, r[3], r[0], { fs: 21 });
    D.txt(s, r[1], { x: x + 1.08, y: y + 0.17, w: 4.75, h: 0.4, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 1.08, y: y + 0.6, w: 4.8, h: 0.42, fontSize: 16, color: X.G });
  });
  D.card(s, 6.78, 5.31, 5.95, 1.18, { fill: X.DK });
  D.txt(s, '**And then:** what did they leave out, and why?', { x: 7.0, y: 5.31, w: 5.5, h: 1.18, fontSize: 20, color: X.P, valign: 'middle' });

  s = D.slide(
    'Text left',
    'An example: a robot vacuum',
    [
      '**The job:** clean the floor of one flat, alone, without falling down the stairs, at a price a family can pay.',
      'From top to bottom: [[s|laser scanner]], cover, [[t|circuit board]], battery, dust bin and [[a|fan]], a bumper with [[s|switches]], [[a|wheels and brushes]].',
      '**How many motors can you find?** The answer is on the next slide.',
    ],
    `ROBOT VACUUM (2 min)
A model drawn for this course. It resembles many products and copies none.
If you own an old robot vacuum, bring it and a screwdriver. Before anybody opens it: put it down on the table, take the battery out, and press the start button. Nothing may move. Nobody opens the battery itself.
Let the class look for the motors. There are six: two wheels, main brush, side brush, fan, and one that spins the laser. Most people find four.
Some products have more: a pump for water, a motor that lifts the brush over carpets.`,
  );
  await D.fit(s, G + 'A1_topic5_vac_explode.gif', 5.75, 1.25, 7.0, 5.45, 'Animation: a robot vacuum opens into its layers');

  s = D.slide(
    'Title only',
    'The same robot, read with the seven questions',
    null,
    `TEARDOWN TABLE (1 min)
This is a model answer for the group work. Leave it on the screen while they work.
The robot is our own model. Its size, battery and running time are assumed values of the usual order, not those of a product.
Do the battery together: 50 watt-hours in 2 hours are 25 watts on average, three times as much as TurtleBot3. Which part needs the most? Probably the fan. How would you find out? (Compare the running time at low and at high fan speed. Never put an ear or a finger to a running motor.)
The third column is the important one. A list of parts without reasons is not yet an answer.`,
  );
  D.table(
    s,
    [
      ['Question', 'What we find', 'Why'],
      ['**1  Job**', 'Clean one flat, every day, alone', 'If it cannot go on: stop, beep, wait'],
      ['[[s|2  Senses]]', 'Laser scanner, bumper, sensors that look down', 'Map; low things; stairs'],
      ['[[t|3  Thinks]]', 'One computer for the map, one for the motors', 'The map can wait. The stairs cannot'],
      ['[[a|4  Acts]]', '**Six motors:** 2 wheels, 2 brushes, fan, scanner', 'Only two of them move the robot'],
      ['**5  Energy**', '50 watt-hours for 2 hours: 25 watts', 'Probably most of it for the fan'],
      ['**6  Skeleton**', 'Plastic, 35 cm wide, 10 cm high', 'Low enough for the space under a sofa'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.95, 5.45, 4.73], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 0.6, 5.68, 12.13, 0.62);
  [['**7  Talks to**', 0.7, 1.8], ['A phone, and its charging station', 2.65, 5.3], ['You can start it from work', 8.1, 4.5]].forEach(([q, x, w]) => D.txt(s, q, { x, y: 5.68, w, h: 0.62, fontSize: 17, valign: 'middle' }));
  src(s, 'Own model of a robot vacuum. Size, battery and running time are assumed values.', 0.6, 6.45, 12.1);

  s = D.slide(
    'Title only',
    'Four choices the designers had to defend',
    null,
    `DESIGN QUESTIONS (2 min)
Give the groups two minutes with this slide BEFORE you show the next one. One question per group is enough.
"Because it looks nice" does not count. Each choice has a reason that you can find from the job.
Extra question for fast groups: why does it have a side brush on only one side? (It keeps the wall on that side.)`,
  );
  await D.fit(s, A + 'A1_slide46_topic5_vac_x.png', 0.6, 1.3, 4.3, 5.4, 'Exploded view of a robot vacuum');
  ['Why is it round, when rooms have corners?', 'Why is the laser on top, where it makes the robot higher?', 'It has a laser. Why does it need a bumper too?', 'Why do some sensors look down, and why more than one?'].forEach((t, i) => {
    const y = 1.35 + i * 1.33;
    D.card(s, 5.3, y, 7.43, 1.18);
    D.dot(s, 5.52, y + 0.24, 0.7, X.T, '?', { fs: 26 });
    D.txt(s, t, { x: 6.5, y, w: 6.0, h: 1.18, fontSize: 21, bold: true, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'What the designers probably thought',
    null,
    `POSSIBLE ANSWERS (2 min)
Say "probably": we were not in the room. Good detectives separate what they see from what they conclude.
ROUND: a round robot that turns on the spot needs no extra space. So the program can plan its way without thinking about the direction (lecture C5). Some makers build D-shaped robots for the corners.
LASER ON TOP: some makers use a camera instead, which needs light.
BUMPER: glass, black surfaces and low things. Two sensors that fail in DIFFERENT situations help more than two that fail together.
LOOKING DOWN: this check runs in the fast part and overrules everything else. Three tests, not one: a sensor that is covered, a sensor that is unplugged, and a black mat on the floor. On a black mat some robots stop although there is no edge.
Each guess comes with a test. A guess that you cannot test is only an opinion.
WHOEVER TRIES IT AT HOME: switch the robot off and take the battery out, if the manual shows how, before you put tape or paper on it. Then test on the floor, far from any stairs.`,
  );
  [
    ['Round', 'It can always turn on the spot, even between the legs of a chair.', X.T, 'let it drive into a narrow dead end.'],
    ['Laser on top', 'Only there the view is free on all sides.', X.S, 'cover half of it with paper and watch the map.'],
    ['Bumper as well', 'The laser misses low things and glass. The switch feels them.', X.S, 'put a low box in its way.'],
    ['Looking down', 'A fall cannot be undone. So this check comes first, and one broken sensor must not be enough.', X.A, 'cover one sensor with dark tape, far from any stairs. It should refuse to drive.'],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 2.7;
    D.card(s, x, y, 5.95, 2.55);
    D.txt(s, r[0], { x: x + 0.28, y: y + 0.18, w: 5.4, h: 0.42, fontSize: 21, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.28, y: y + 0.64, w: 5.4, h: 1.1, fontSize: 17 });
    D.txt(s, '**Test:** ' + r[3], { x: x + 0.28, y: y + 1.82, w: 5.4, h: 0.6, fontSize: 16, color: X.G });
  });

  s = D.slide(
    'Text left',
    'Your turn: take one apart on paper',
    [
      '**In groups of three, 7 minutes.** Choose a robot and find the maker’s manual or data sheet.',
      'Fill in the sheet on the next slide. Mark every guess with a question mark.',
      '**Only on paper.** Before anybody opens a real robot: robot down on a support, power disconnected, checked.',
      'Then finish one sentence for the class: **“The best decision in this robot is … because …”**',
    ],
    `GROUP WORK (10 min: 7 for the work, 3 for sharing)
ONLY ON PAPER: "checked" means that somebody tries to start the robot, and nothing moves. An emergency stop is not enough, because the energy is still connected (lecture A5, part 1).
Walk around. Many groups copy the advertisement. Send them to the data sheet or the manual.
Give different robots to different groups. Hearing the sentences at the end is the best part. Keep it quick.
PHONES AND AI ASSISTANTS are welcome. An assistant fills the sheet in seconds, sometimes with invented numbers. So every value needs the page of the maker's document. A group that finds a mistake of the assistant has learned more than one that copies.
Nothing is graded. Alone at home: take your own robot vacuum, or a toy.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Where to look', 'What to watch for'],
      ['**Spot**, four legs', 'bostondynamics.com', 'How many motors?'],
      ['**UR5e**, arm', 'universal-robots.com', 'What if it touches a person?'],
      ['**A camera drone**', 'dji.com', 'Weight, battery and flying time'],
      ['**A robot vacuum**', 'The manual at home', 'How many sensors?'],
      ['**A lawn mower**', 'The maker’s manual', 'How does it know where the garden ends?'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.95, 2.35, 2.73], fs: 16, rowH: [0.5, 0.82, 0.82, 0.82, 0.82, 0.82] },
  );

  s = D.slide(
    'Title only',
    'Teardown sheet: print this page',
    null,
    `SHEET (for printing)
Print one per group, or copy the table onto paper. Column 3 is for the reason, column 4 for the page number of the source, or a question mark for a guess.`,
  );
  D.txt(s, 'Robot: ______________________________     Group: ______________________________', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 17 });
  D.table(
    s,
    [['Question', 'What we find', 'Why it is there', 'Page, or “?”'], ...['1  Job and place', '2  Senses', '3  Thinks', '4  Acts', '5  Energy', '6  Skeleton', '7  Talks to'].map((q) => [`**${q}**`, ' ', ' ', ' '])],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.2, 4.4, 4.03, 1.5], fs: 16, rowH: [0.45, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53] },
  );
  D.txt(s, 'What did they leave out? ______________________________________________________________', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 17 });

  // ═════════════════════════════ EXERCISE
  D.section('Exercise and wrap-up', '');

  s = D.slide(
    'Title only',
    'How every exercise works',
    null,
    `HOW EXERCISES WORK (4 min)
Show it live if you can: ask for the first guess, open the world, wait for the page, choose an experiment, answer, run.
THE FIRST RUN starts by itself when the world opens. So its question stands in the README file, and everybody answers it before.
WEBOTS is free: cyberbotics.com, version R2027a. Python 3 must be installed too. Open the world with File > Open World. The exercise needs no internet.
THE PICTURE on the right shows a run with other numbers than in the six experiments, so it gives no result away.
THE WAY FROM ABOVE is measured by the simulator. The robot does not know it. It has no map.
THE PAGE opens in your browser by itself. If not, copy the address behind "Control panel:" from the console of Webots.
FAST at the top of the page does not wait for real time: two minutes of the robot take a few seconds.
THE PROGRAM: the page never changes your file. The same values stand at the top of the program. After you have changed one there, save the file and press "Back to the values in the program": the run then uses your numbers. The buttons of the experiments always use the numbers of the README, also if you have changed the file. So an experiment stays the same for everybody.
Sliders are enough. Step 6 is for everybody who wants to go on.`,
  );
  [
    ['1', 'Guess', 'Read the first question in the **README** file.', X.T],
    ['2', 'Open the world', 'In **Webots**: File, Open World. The first run starts.', X.INK],
    ['3', 'The page opens', 'The **control panel** appears in your browser.', X.S],
    ['4', 'Predict, then run', 'Choose an experiment and an answer. Press Run.', X.A],
    ['5', 'Compare', 'Each run is one line in the table of results.', X.S],
    ['6', 'Change the program', 'To use your own numbers, press **Back to the values in the program**.', X.INK],
  ].forEach((r, i) => {
    const y = 1.3 + i * 0.9;
    D.card(s, 0.6, y, 5.3, i === 5 ? 1.0 : 0.8);
    D.dot(s, 0.74, y + 0.14, 0.52, r[3], r[0], { fs: 18 });
    D.txt(s, r[1], { x: 1.42, y: y + 0.07, w: 4.4, h: 0.28, fontSize: 16.5, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[2], { x: 1.42, y: y + 0.35, w: 4.3, h: i === 5 ? 0.6 : 0.42, fontSize: 14.5, valign: 'middle' });
  });
  D.img(s, A + 'A1_exercise_panel_run.png', 6.15, 1.3, 3.828, 5.3, 'The page in the browser after a run: three numbers, the way of the robot from above, and a curve');
  [
    ['Three numbers', 'What the robot does now.', 1.42, 1.75, 9.75],
    ['Seen from above', 'Only for you. The robot does not know this picture.', 2.75, 3.3, 9.3],
    ['The curve', 'How far the way ahead was free.', 4.75, 5.6, 9.85],
    ['Below it', 'The table of all your runs.', 5.85, null],
  ].forEach(([a, b, y, py, px]) => {
    D.txt(s, a, { x: 10.35, y, w: 2.4, h: 0.32, fontSize: 16.5, bold: true, color: X.INK });
    D.txt(s, b, { x: 10.35, y: y + 0.33, w: 2.4, h: 0.85, fontSize: 14.5, color: X.G });
    if (py) D.line(s, 10.28, y + 0.17, px, py, { color: X.INK, w: 1.5 });
  });

  s = D.slide(
    'Text left',
    'This week: your first loop',
    [
      'The small robot drives through a room with wooden boxes, with the one rule from A1.2.',
      'You check a promise: **in two minutes it drives at least 10 metres and touches nothing**. First in one room, then in ten.',
      'Then you change one number at a time: when it turns, how fast it drives, how old its measurements are.',
      '**Write down your first guess before you open the world.** The first run starts by itself.',
      'You need Webots and Python 3. The world is **first_loop.wbt** in the folder A1_first_loop.',
    ],
    `EXERCISE (1 min)
Folder: webots_exercises/A1_first_loop. World: worlds/first_loop.wbt. The README has all steps.
The picture shows the panel before a run: first the question, then your answer, then the button Run.
Not collected, not graded.
THE PROMISE is the requirement from A1.1 without its hole: a robot that stands still touches nothing, too, so it must also drive at least ten metres.
THE FIRST GUESS: as soon as the world is open, the robot drives with the normal values. This is experiment 1. So ask the class for this guess before you open the world: does it touch a box in two minutes?
A wrong guess is worth more than a right one: it shows where your picture of the robot is not right yet.
Values marked "live" in the panel change at once, while the robot drives.`,
  );
  await H.fig(s, A + 'A1_exercise_panel_predict.png', 'The control panel asks for a prediction before the experiment starts', {
    key: 'Predict, run, compare. **Nothing is collected, nothing is graded.**',
  });

  s = D.slide(
    'Title only',
    'Six experiments: what do you expect?',
    null,
    `PREDICT (4 min)
Collect predictions by a show of hands. Do NOT show the next slide before the experiments are done, or keep it for the next lesson.
In the control panel: choose the experiment with this number.
In the program (first_loop.py) the same values are: 1 nothing; 2 STOP_AT = 0.15; 3 CRUISE = 6.67 and STOP_AT = 0.3, then also DELAY = 20; 4 BOXES = False, RIGHT_WHEEL = 0.97, SECONDS = 10; 5 LIST_DEVICES = True, SECONDS = 10; 6 STOP_AT = 0.25 and ROOM = 1 to 10.
Delay of 20 steps: 20 x 64 ms = 1.28 s. In the first 1.28 s there is no scan of this age yet; the robot then uses its very first one.
THE PROMISE in number 6: it drives at least ten metres in two minutes and touches nothing. With the button Fast the ten rooms take a few minutes; a class can share them.
Hints, only if asked: for 3 multiply speed and delay; for 4 look at "Looking while you move".`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Your guess'],
      ['**1**', 'Nothing. This is the run that starts by itself', 'Does it touch a box in two minutes?'],
      ['**2**', 'It turns later: at 15 cm, not at 50 cm', 'Braver, or stuck?'],
      ['**3**', 'It drives faster and turns at 30 cm, first with fresh data, then with data 1.3 seconds old', 'Which of the two runs gets stuck?'],
      ['**4**', 'Empty room, the right wheel 3% slower', 'How far beside the line is it after ten seconds?'],
      ['**5**', 'It prints a list of its parts', 'How many sensors, how many motors?'],
      ['**6**', 'It turns at 25 cm, in ten other rooms', 'In how many of the ten does it keep the promise?'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [0.85, 6.1, 5.18], fs: 18, rowH: [0.5, 0.6, 0.6, 0.8, 0.6, 0.6, 0.6] },
  );
  key(s, '**Write down six guesses now.** The promise: in two minutes it drives at least 10 metres and touches nothing.', 5.85, 0.8);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (first 5 minutes of the next lesson)
Simulator Webots R2027a, two simulated minutes per run, experiments 4 and 5 ten seconds. Small differences on other computers are normal.
How the exercise measures: "touched" is the first contact higher than 3 cm above the floor, with anything. "Stuck" means that the robot stayed within 5 cm and turned by less than 20 degrees for at least five seconds; the time in the table is the beginning of this rest, and the word goes away if the robot gets free again. "Driven" counts every small movement over the whole run. The panel also names what it touched: a box or the wall. "Kept" means: at least ten metres and no touch in the first two minutes.
1: one run without a touch. Does it prove the requirement? No. We asked for 10 of 10 runs, each time with the boxes in other places. Number 6 shows why. With the normal value of 50 cm the robot keeps the promise in all ten rooms, and at 30 cm too (own runs).
2: at half a metre the window of 40 distances is 34 cm wide, at 15 cm only 10 cm. The robot is 18 cm wide, so its sides are not protected. Its left side touches a box after 16 s, and it never gets free. It trembles between turning and driving; this is why 5.6 m are counted although it ends 2.1 m from the start.
3: with data 1.28 s old the robot drives 28 cm blind. It turns at 30 cm from the scanner, and its front is 6.5 cm ahead of the scanner. It touches a box after 10 s and turns, but now the scanner is only 6 cm away from the box. It sees nothing nearer than 12 cm. So the rule says "the way is free", and the robot pushes against the box until the end.
4: turned by 13 degrees. The formula in A1.G5 says 16 cm and 14 degrees.
5: sensing: laser scanner, two wheel position sensors, accelerometer, gyroscope, compass. Acting: the two wheel motors. The real scanner has a small motor of its own that turns it; the program does not see it.
6: kept in the rooms 2, 3, 6 and 10, broken in the other six, each time by a touch with a box. In all ten rooms it drove more than ten metres. Whoever tests only room 2 says "it works". Ask: how many rooms would you test before you sell it? Ten good rooms are no proof either: by the rule of three the failure rate may still be up to 3 ÷ 10 = 30%. More in A1.G9.`,
  );
  D.table(
    s,
    [
      ['No.', 'What we changed', 'Driven', 'What happened'],
      ['**1**', 'Nothing', '14.6 m', '[[k|It touched nothing]]'],
      ['**2**', 'It turns at 15 cm', '5.6 m', '[[a|Touched a box after 16 s and stayed there]]'],
      ['**3**', 'Faster, fresh data', '22.8 m', '[[k|It touched nothing]]'],
      ['**3**', 'Faster, data 1.3 seconds old', '2.4 m', '[[a|Touched a box after 10 s and stayed there]]'],
      ['**4**', 'Right wheel 3% slower', '1.3 m', '14 cm beside the line after ten seconds'],
      ['**5**', 'Print the list of parts', '', 'Eight parts: six sensors, two motors'],
      ['**6**', 'It turns at 25 cm, in ten rooms', '13 to 14.6 m', '[[a|Kept the promise in only 4 of the 10 rooms]]'],
    ],
    { x: 0.6, y: 1.25, w: 12.13, colW: [0.85, 4.2, 1.7, 5.38], fs: 18, rowH: 0.54 },
  );
  key(s, 'Why number 2? At 15 cm, the view of the robot is only **10 cm wide**. The robot itself is **18 cm wide**.', 5.75, 0.85);
  src(s, 'Own runs in Webots R2027a, two simulated minutes each, numbers 4 and 5 ten seconds. “Driven” counts every small movement.');

  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `WRAP-UP (1 min)
Ask a student to say each line in their own words. Ask which one was new.
Next lecture for a newcomer: A0, the toolbox (school mathematics, units, and the first steps in Python).`,
  );
  H.takeaway(
    s,
    [
      ['A1.1', 'A robot **senses, decides and acts**, again and again. How much it decides by itself differs from robot to robot.', X.INK],
      ['A1.1', 'Do not ask “is it autonomous?” Ask: **what for, where, and what if it cannot go on?**', X.INK],
      ['A1.2', 'The loop runs again and again. **Looking again** corrects errors, but only those the robot can measure.', X.S],
      ['A1.3', '**Noise, delay, contact and rare events** make robots hard. Before the numbers: how often does it try?', X.A],
      ['A1.4', 'Most robots work where the world was **prepared** for them.', AMB],
      ['A1.5', '**Seven questions** help you to read any robot. Start with the job, not with the parts.', X.T],
    ],
    0.8,
    0.9,
  );

  const quizNotes = 'CHECK YOURSELF (for reading, or as homework)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on a slide after the questions.';
  H.quiz(
    [
      {
        name: 'what a robot is',
        ask: [
          'A fridge keeps the temperature. Is it a robot? Use the test with three questions.',
          '“The robot avoids people well.” Turn this into a requirement that you can test.',
          'Both wheels turn forward, the left one faster. Where does the robot go?',
          'A toaster with a timer: open loop or closed loop? How do you notice it?',
        ],
        notes: quizNotes,
      },
      {
        name: 'why it is hard',
        ask: [
          'A shoe, 10 cm high, lies in front of our small robot. What does the scanner see? What can happen?',
          'A robot drives 2 metres per second. Its delay is 0.1 seconds. How far does it drive blind?',
          'A robot passes 30 tests without a failure. Do these tests show that it is 99% reliable?',
          'Each of 5 steps works 9 times out of 10. The steps do not influence each other. How often does the whole job work?',
        ],
        notes: quizNotes,
      },
    ],
    [
      'It passes the test: it senses, decides and acts, because it cools. But its purpose is not to move itself or other things. So few people call it a robot.',
      'For example: “In a corridor with three walking people it drives 20 metres and stays 0.5 metres away from each, in 20 of 20 tests.”',
      'A curve to the **right**, towards the slower wheel.',
      '**Open loop.** Nothing looks at the bread. Frozen bread stays pale.',
      'Nothing: its light passes 17 cm above the floor. The robot drives on and may push the shoe or get stuck.',
      '2 × 0.1 = **0.2 metres**. The way for braking comes on top.',
      '**No.** By the rule of three, its failure rate may still be up to 3 ÷ 30 = 10%.',
      '0.9 × 0.9 × 0.9 × 0.9 × 0.9 = **0.59**, about six times out of ten.',
    ],
    `ANSWERS (for reading)
1. It measures the temperature, switches the cooling on or off, and cools, which changes something real. So it passes the first filter. The official definition also asks for a purpose: to move itself, to handle things or to place them (A1.G1). Our three questions do not ask for this, and the fridge does not have it.
2. Good answers say where, what, how well and how often. To repeat the test, somebody must also write down how fast the people walk and where they start.
3. Speeds with the same sign, but not equal: a curve towards the slower wheel. If the left one were faster but turned backwards, the answer would be different.
4. How you notice it: change something that the machine does not expect, here the temperature of the bread.
5. What is not measured cannot be corrected. What happens then depends on the shoe: a light one is pushed away, a heavy one stops the robot, and the wheels may slip. Help: a bumper, a camera, a second sensor lower down.
6. Speed times time: 2 m/s x 0.1 s = 0.2 m.
7. The tests do not show that the robot is bad. They only do not show 99%. The failure rate is a property of the robot in its task. In the next 30 attempts there can be more or fewer failures than this rate says, by chance. The rule also needs tests that are independent of each other and under the same conditions as the later work.
8. All steps must work, so we multiply. This is allowed because the steps do not influence each other. If they do influence each other, these five numbers are not enough to know the result: it can be anything between 0.5 and 0.9. It is 0.9 if all steps always fail together, and 0.5 if in every bad job exactly one step fails.
The longer answers are at the end of the book.`,
  );

  D.terms(
    [
      ['Robot', 'A machine with a body that senses, decides and acts, again and again.', 'A1.1'],
      ['Sensor', 'A part that turns something in the world into a number, for example a distance.', 'A1.1'],
      ['Actuator', 'A part that moves something, usually a motor.', 'A1.1'],
      ['Feedback', 'Measure what you have done, compare it with what you want, and correct.', 'A1.1'],
      ['Teach and repeat', 'A person shows the arm each point once. The arm stores the points and repeats them.', 'A1.1'],
      ['Machine learning', 'A program finds its rules in many examples, instead of rules written by hand.', 'A1.1'],
      ['Structured world', 'A place where everything has its fixed position, like a factory cell. A home is unstructured.', 'A1.1'],
      ['Autonomy', 'Doing a job without the help of a person. It comes in steps.', 'A1.1'],
      ['Task, domain, fallback', 'What the robot does, where and when it may do it, and what happens if it cannot go on.', 'A1.1'],
      ['Requirement', 'A sentence that says what must happen, where, how well and how often, so that you can test it.', 'A1.1'],
      ['Safety', 'The danger for people stays small enough, even when a part fails or somebody makes a mistake.', 'A1.1'],
      ['Simulator', 'A program that computes how a robot and its surroundings move. Ours is called Webots.', 'Exercise'],
      ['Loop', 'Sense, think, act, and again from the start. Our small robot does 16 rounds per second.', 'A1.2'],
      ['Laser scanner', 'It sends out light and measures the distance to the first thing that the light hits.', 'A1.2'],
      ['Encoder', 'A sensor in the motor that counts how far the motor has turned.', 'A1.2'],
      ['Control board', 'A small, simple computer that does a few jobs at a steady rhythm, like sending the wanted speeds to the motors.', 'A1.2'],
      ['Energy, power', 'Energy is what a battery holds (watt-hours). Power is energy per time (watts).', 'A1.2'],
      ['Stopping condition', 'The rule that says when the loop ends: the job is done, the robot is stuck, or it is dangerous.', 'A1.2'],
      ['Open loop', 'The robot follows its plan and never checks the result.', 'A1.2'],
      ['Closed loop', 'The robot measures the result again and again and corrects it. The same as feedback.', 'A1.2'],
      ['Moravec’s paradox', 'What a small child does easily is often hard for a machine, and the other way round.', 'A1.3'],
      ['Noise', 'Small random errors in every measurement and every movement.', 'A1.3'],
      ['Delay', 'The time between measuring and reacting. During this time the robot drives blind. Also called latency.', 'A1.3'],
      ['Friction', 'The force between two surfaces that works against sliding.', 'A1.3'],
      ['Success rate', 'How many of 100 attempts work, on average. Always ask how often the robot tries.', 'A1.3'],
      ['Rule of three', 'After a number of good tests without a failure, the failure rate may still be up to 3 divided by that number.', 'A1.3'],
      ['Industrial robot', 'An automatic arm for industry that can be programmed for different jobs. It has three or more axes.', 'A1.4'],
      ['Service robot', 'A robot that works for people outside of factory production: in a warehouse, a hospital, at home.', 'A1.4'],
      ['Payback time', 'The time until the savings are as large as the price.', 'A1.4'],
      ['Teardown', 'Taking a machine apart, or reading it, to learn why it was built like this.', 'A1.5'],
    ],
    `WORDS (for reading)
All words in bold from the main part. The number after the word is the topic where it is explained. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['correll2022', 'Textbook, its text is open on GitHub'], ['lynch2017', 'Free PDF, for motion and arms'], ['astrom2021', 'Free PDF, for feedback']] },
      { head: 'History', ids: ['aljazari1974', 'maxwell1868', 'capek1920', 'wiener1948', 'walter1950', 'devol1961', 'spectrum_unimate', 'sri_shakey', 'hart1968', 'braitenberg1984', 'brooks1986', 'moravec1988', 'nasa_pathfinder', 'campbell2002', 'darpa_grandchallenge', 'thrun2006', 'amazon_kiva', 'krizhevsky2017', 'hwangbo2019', 'waymo2020', 'zitkovich2023'] },
      { head: 'Facts and numbers', ids: ['ifr2026press', 'ifr2026industrial', 'ifr2026service', 'tb3_manual', 'xl430_manual', 'hanley1983', 'kalra2016', 'morgan2026'] },
      { head: 'Standards', ids: ['iso8373-2021', 'iso12100-2010', ['saej3016-2026', 'The levels are told here in our own words']] },
      {
        head: 'Robots in the pictures, and tools',
        ids: ['menagerie', 'turtlebot3', 'webots_github', 'todorov2012', ['nasa_pia01551', 'Photo of Sojourner, shown in part']],
        lines: [
          'ANYmal C (ANYbotics), UR5e (Universal Robots), G1 (Unitree), X2 (Skydio), TIAGo (PAL Robotics), Shadow Hand (Shadow Robot), Panda and its hand (Franka Robotics), TurtleBot3 Burger (ROBOTIS).',
          'Robot vacuum, surgical set-up, and the robots for warehouse, farm and rescue: own models, no real products. Animations and calculations: made for this course, programs in the folder source/A1.',
          'Icons, recoloured: Material Design icons (Google, Apache 2.0), Tabler (MIT), Font Awesome Free (CC BY 4.0), game-icons.net (CC BY 3.0: Joystick and Towel by Delapouite, Scalpel by Lorc).',
        ],
      },
    ],
    `SOURCES
Every number on the slides has its source here, or is our own calculation. The programs are in the folder source/A1; the numbers are printed by A1_numbers.py.
Web pages were read in December 2026.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.section('Go deeper', '');
  D.deepOpener(
    [
      ['A1.G1', 'What the standard calls a robot', 'The official sentence, and what the statistics count'],
      ['A1.G2', 'Levels of autonomy, for cars and for robots', 'Six levels, told by the role of the person'],
      ['A1.G3', 'How robot programs are layered', 'Reflexes, skills and plans'],
      ['A1.G4', 'The first program, line by line', 'The exercise in nine lines of Python'],
      ['A1.G5', 'Two wheels: the equations', 'From two wheel speeds to a curve'],
      ['A1.G6', 'How position errors grow', 'Constant and random errors'],
      ['A1.G7', 'Delay: when does a loop become unstable?', 'A limit, its derivation, and its conditions'],
      ['A1.G8', 'Contact: friction and stiffness', 'How hard must a hand squeeze?'],
      ['A1.G9', 'How many tests are enough?', 'The rule of three, and 275 million miles'],
      ['A1.G10', 'Payback, with less simple numbers', 'What interest changes'],
    ],
    `GO DEEPER
From here on the slides are for readers who want details. They use formulas, and each item starts with one sentence that says what you get. In class, show at most one of them.`,
  );

  s = D.deep(
    'A1.G1',
    'Title only',
    'The official definition says “a degree of autonomy”',
    null,
    `ISO 8373
Here you get the official sentence and its limits.
The quotation is from ISO 8373:2021, Robotics, Vocabulary. The standard adds that the mechanism performs locomotion, manipulation or positioning.
"Mechanism" is the body, "actuated" the motors, "programmed" the deciding. Autonomy is a term of its own in the standard: to do the intended tasks from the current state and from sensing, without a person stepping in. So it holds two of our words, sensing and deciding, and the absence of the person.
Difficult cases for a discussion: a washing machine is programmed and actuated, but does not move itself or handle single things. A thermostat senses, decides and acts, but has no mechanism that moves or positions anything.
A definition in a standard has a purpose: people who write contracts and safety rules must mean the same thing.`,
  );
  D.txt(s, '//Here you get the official sentence, word by word, and see where it differs from our simple test.//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  D.card(s, 0.6, 1.75, 12.13, 1.0, { fill: X.DK });
  D.txt(s, 'A robot is a “programmed actuated mechanism with a degree of autonomy”', { x: 0.85, y: 1.75, w: 11.6, h: 1.0, fontSize: 24, bold: true, color: W, valign: 'middle', align: 'center' });
  [
    ['programmed', 'Somebody wrote its rules, or it learned them from examples.', X.T],
    ['actuated mechanism', 'It has moving parts and motors. **In our test:** it acts.', X.A],
    ['a degree of autonomy', 'It does its task from what it measures, without a person stepping in. **In our test:** it senses and decides. How much is enough stays open.', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.95, 3.91, 2.15);
    D.txt(s, r[0], { x: x + 0.25, y: 3.08, w: 3.5, h: 0.42, fontSize: 19, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.25, y: 3.55, w: 3.45, h: 1.45, fontSize: 16.5 });
  });
  key(s, 'The purpose must be to move itself, to handle things or to place them. This is why a fridge falls out, although it senses, decides and acts.', 5.3, 1.05, 18);
  src(s, H.cites('iso8373-2021'));

  s = D.deep(
    'A1.G1',
    'Title only',
    'What the robot statistics count, and what they leave out',
    null,
    `STATISTICS
Whoever reads "five million robots" should know which machines were counted.
INDUSTRIAL ROBOT in ISO 8373, in our own words: an arm (manipulator) that works automatically, can be programmed again and used for several purposes, has three or more programmable axes, stands still or on a moving base, and is used for automation in industry. A machine with one programmable axis is not an industrial robot.
The International Federation of Robotics uses these words for its statistics. It explains in its press conference which machines are included.
The surgical robot is the interesting case: it decides little, and it is counted.
Service robots: 238 of 1,001 known makers answered. The result is not scaled up to all makers, and the group of makers changes from year to year.
Humanoids: almost 6,900 reported as sold in 2025 (summary of the service robot report); the press presentation says nearly 7,000, taller than 140 cm. Compared with 603,307 industrial robots, that is one reported humanoid for 87 factory robots. The two numbers come from different surveys.`,
  );
  D.table(
    s,
    [
      ['Counted', 'Not counted'],
      ['Automatic arms for industry, for different jobs, with three or more axes (industrial robots)', 'Programs without a body, such as chatbots and “software robots”'],
      ['Robots for transport, cleaning, farming (service robots)', 'Machines that are only steered from a distance'],
      ['Medical robots, also when the surgeon steers', 'Cars without a driver'],
      ['Robots for the home', 'Household machines such as washing machines'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.13, 6.0], fs: 18, rowH: [0.55, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'So a “number of robots” depends on a decision. **For each number ask: who was asked, and what was left out?**', 5.35, 0.95, 19);
  src(s, 'International Federation of Robotics (2026), market presentation and service report; first line after ISO 8373 (2021). In our own words.');

  s = D.deep(
    'A1.G2',
    'Title only',
    'Six levels for cars, told by the role of the person',
    null,
    `LEVELS FOR CARS
Here you get the six levels of the car industry in our own words. The standard is SAE J3016. The newest edition is from September 2026. It keeps the six levels from 0 to 5 and describes them through the roles of driver and car. We did not read the full text of this edition; the summary follows reports about it and the older edition.
The large step is between 2 and 3. At level 2 the person drives, even if the hands do nothing. At level 3 the car drives, but the person must be ready.
At level 4 no person is needed to reach a safe state, inside the stated conditions. Outside of them the car does not drive by itself.
The level belongs to a function in its conditions, not to a car: the same car can have a level 2 function on the motorway and nothing in the city.
The standard defines technical words. What is allowed on a road is decided by the law of each country.
More in lecture C9 (self-driving cars).`,
  );
  D.txt(s, '//Here you get the levels of the car industry, and the question that separates them.//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  D.table(
    s,
    [
      ['Level', 'The car', 'The person'],
      ['**0**', 'Warns, or helps for a moment', 'Drives'],
      ['**1**', 'Helps with steering **or** with speed', 'Drives, watches, and does the rest'],
      ['**2**', 'Helps with steering **and** speed', 'Drives, and watches all the time'],
      ['**3**', 'Drives, in stated conditions', 'Must take over when the car calls, or when it clearly has a fault'],
      ['**4**', 'Drives, and reaches a safe stop by itself, in stated conditions', 'Is not needed there'],
      ['**5**', 'Drives wherever a person could. None exists (December 2026)', 'Is a passenger'],
    ],
    { x: 0.6, y: 1.7, w: 12.13, colW: [0.9, 6.8, 4.43], fs: 17, rowH: 0.56 },
  );
  key(s, 'The large step lies between 2 and 3: **who is watching the road?**', 5.85, 0.75, 19);
  src(s, `After ${H.cites('saej3016-2026')}, in our own words, no text of the standard`);

  s = D.deep(
    'A1.G2',
    'Title only',
    'The same three questions work for every robot',
    null,
    `ROBOTS
The levels were written for cars on roads. For a robot vacuum or an arm they do not fit, but the questions behind them do.
Read the table line by line and let the class put the four steps of A1.1 next to each line: vacuum step 4 (nobody has to be ready; it stops safely and waits), delivery robot step 3 (a person at a screen is ready), welding arm step 4 inside its fence, surgical robot step 1 to 2.
The welding arm is interesting: it copes alone only because its world is prepared. Take away the fence and it is on no step at all.
A robot can change its step during one job.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Who acts?', 'Who watches?', 'Who helps when it cannot go on?'],
      ['Robot vacuum', 'The robot', 'Nobody', 'You, when it beeps'],
      ['Delivery robot in a hospital', 'The robot', 'One person for many robots', 'This person, from a distance'],
      ['Welding arm behind a fence', 'The robot', 'The fence and its switches', 'A technician, after it has stopped'],
      ['Surgical robot', 'The surgeon, through the robot', 'The surgeon', 'The surgeon and the team'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 2.9, 3.0, 3.03], fs: 17, rowH: [0.6, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'A step describes **one job in one place**, not the machine. The same robot can be on step 3 in the hall and on step 1 at the lift.', 5.55, 1.0, 19);

  s = D.deep(
    'A1.G3',
    'Title only',
    'Three layers: reflexes, skills, plans',
    null,
    `LAYERS
Here you see how most robot programs are organised, and why.
The rates are orders of magnitude from our own experience, not measurements of a certain product.
History: Shakey (1966 to 1972) worked with a plan at the top. Brooks (1986) built only from reactions, layer over layer, and called it subsumption: a higher layer can take over the output of a lower one. In the years after that, many groups joined both ideas: reactions below, plans above, and something in the middle that starts and stops the skills.
Lecture C6 builds the middle layer (state machines and behaviour trees), lecture C5 the plans, lecture A2 the reflexes.
Modern robots that learn often have the same shape: a large network a few times per second, a small fast one below.`,
  );
  D.txt(s, '//Here you see how most robot programs are organised, and what each layer gives to the next one.//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  [
    ['Plans', 'about once per second, or when needed', '“Go to the kitchen, through the hall.”', X.T, 'C5'],
    ['Skills', 'about 10 times per second', '“Follow the corridor.” “Pass the door.”', X.S, 'C6'],
    ['Reflexes', '100 to 1,000 times per second', '“Hold the wheel speed.” “Stop at the stairs.”', X.A, 'A2'],
  ].forEach((r, i) => {
    const y = 1.72 + i * 1.4;
    D.card(s, 0.6, y, 9.6, 1.12);
    H.box(s, r[0], null, 0.6, y, 2.1, 1.12, r[3], { fs: 22 });
    D.txt(s, r[2], { x: 2.95, y: y + 0.12, w: 7.0, h: 0.45, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1] + `, lecture ${r[4]}`, { x: 2.95, y: y + 0.6, w: 7.0, h: 0.4, fontSize: 16, color: X.G });
    if (i < 2) {
      D.line(s, 4.6, y + 1.14, 4.6, y + 1.4, { arrow: true, w: 2.5, color: X.INK });
      D.line(s, 7.6, y + 1.4, 7.6, y + 1.14, { arrow: true, w: 2.5, color: X.S });
    }
  });
  D.txt(s, ['**Down:** goals and commands.', '[[s|Up:]] what was measured, and “I cannot”.'], { x: 10.4, y: 2.2, w: 2.4, h: 2.2, fontSize: 16, paraSpaceAfter: 10 });
  key(s, 'Each layer works without waiting for the one above. If the plan is late, the robot still does not fall down the stairs.', 5.9, 0.72);
  src(s, `Reactive layers: ${H.cites('brooks1986')}. Rates: orders of magnitude, own experience.`);
  alsoBack(s, fastAndSlow);

  s = D.deep(
    'A1.G3',
    'Text left',
    'Why reflexes should not wait for plans',
    [
      'A map program needs 20 milliseconds, but now and then half a second.',
      'If the same loop also checks for stairs, the robot drives **11 centimetres** in this half second without looking.',
      '**Two solutions:** a second computer for the reflexes, or one computer on which the urgent job may interrupt the other.',
      'Such a system is called **real-time**: not fast, but always in time.',
    ],
    `REAL TIME
0.22 m/s x 0.5 s = 0.11 m. The times of the map program are example values.
"Real-time" is often misunderstood as "very fast". It means that the answer comes before a fixed limit, every time, not only on average.
Two computers are common, not necessary. A second computer has another advantage: when the large one crashes, the small one can still stop the motors.
How ROS 2 and a control board share the work: lecture C1.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.1);
  D.txt(s, 'One loop for everything', { x: 5.95, y: 1.5, w: 6.5, h: 0.4, fontSize: 18, bold: true, color: X.A });
  const row = (y, list) => list.forEach(([x, w, c, t]) => H.box(s, t || ' ', null, 5.95 + x, y, w, 0.5, c, { fs: 13 }));
  row(2.05, [[0, 0.42, X.S], [0.46, 0.5, X.T], [1.0, 0.42, X.S], [1.46, 3.7, X.T, 'map, this time half a second'], [5.2, 0.42, X.S], [5.66, 0.5, X.T]]);
  D.txt(s, 'Between these two looks at the stairs: 11 cm', { x: 7.0, y: 2.62, w: 5.3, h: 0.35, fontSize: 15, color: X.G });
  D.txt(s, 'Reflexes separate from the map', { x: 5.95, y: 3.55, w: 6.5, h: 0.4, fontSize: 18, bold: true, color: X.OK });
  row(4.05, Array.from({ length: 12 }, (_, i) => [i * 0.53, 0.42, X.S]));
  row(4.75, [[0.1, 0.5, X.T], [1.1, 3.7, X.T, 'map'], [5.3, 0.5, X.T]]);
  D.txt(s, 'The looks at the stairs come at the same rhythm, whatever the map program does.', { x: 5.95, y: 5.45, w: 6.5, h: 0.8, fontSize: 16, color: X.G });
  D.txt(s, 'Teal: look at the stairs. Violet: work on the map.', { x: 5.7, y: 6.52, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  alsoBack(s, fastAndSlow);

  s = D.deep(
    'A1.G4',
    'Text left',
    'The first program: nine lines of Python',
    [
      '//Here you read the program of the exercise and see where sense, think and act stand in it.//',
      'The language is **Python**. Everything behind # is a remark for people, so nine lines do the work.',
      '[[s|Sense:]] the scanner gives 360 distances. We take the smallest of the 40 in front.',
      '[[t|Think:]] one comparison.',
      '[[a|Act:]] two numbers go to the two wheels.',
    ],
    `THE PROGRAM
This is a shortened copy of first_loop.py from the exercise. Left out: the control panel, the measuring from above, the switches for the experiments.
robot.step(64) waits until 64 milliseconds of simulated time have passed. It gives back -1 when the simulator is closed; then the loop ends.
ahead = min(...) is the most careful choice: the closest of the 40 distances decides.
Somebody who has never programmed can read lecture A0 first (topic A0.6).`,
  );
  D.code(
    s,
    `while robot.step(64) != -1:      # one round

    # SENSE
    scan = lidar.getRangeImage() # 360 distances
    ahead = min(scan[160:200])   # the closest

    # THINK
    if ahead < 0.5:              # half a metre
        l, r = 1.5, -1.5         # turn
    else:
        l, r = 4.0, 4.0          # drive

    # ACT
    left.setVelocity(l)
    right.setVelocity(r)`,
    5.7,
    1.35,
    7.03,
    4.6,
    15,
  );
  D.txt(s, 'Shortened from first_loop.py in the exercise. 4.0 radians per second are 0.13 metres per second on the floor.', { x: 5.7, y: 6.05, w: 7.03, h: 0.55, fontSize: 14, color: X.G });

  s = D.deep(
    'A1.G4',
    'Title only',
    'Three numbers decide how this robot behaves',
    null,
    `THE NUMBERS
0.5 metres: at which distance it turns, measured from the scanner. The front of the robot is 6.5 cm ahead of the scanner. At 0.13 m/s it would need about three seconds to reach the box, so there is much reserve. With a delay of 1.28 s and full speed it drives 28 cm; if it turns at 30 cm, nothing is left (experiment 3).
Below 0.12 metres the rule never works: the simulated scanner measures nothing nearer than 12 cm. We tried 0.10: the robot never turned and pushed against a box after 16 s. The scanner LDS-02 of the real robot starts at 16 cm.
160 to 200: the window, 40 rays, one degree apart, 20 on each side of the middle. No ray points exactly ahead: numbers 179 and 180 lie half a degree to the left and to the right, the outermost ones 19.5 degrees. Each ray stands for one degree, so together they are a slice of 40 degrees. The program compares the length of the light ray. So at the turning distance d the slice is 2 x d x sin(20 degrees) wide: 34 cm at 0.5 m, 10 cm at 0.15 m. The robot is 18 cm wide. So a turning distance of 0.15 m cannot protect the sides of the robot.
64 milliseconds: the time of one round.
Question before you go on: how would you write the window so that it protects the whole robot at every distance? The next slide has an answer.`,
  );
  D.table(
    s,
    [
      ['Number', 'What it decides', 'What happens if you change it'],
      ['**0.5** metres', 'When it turns', 'Smaller: it comes closer and sees less of what is beside it. Below 0.12 it never turns, because the scanner cannot measure so near'],
      ['**160 to 200**', 'Which part of the view counts as “ahead”', 'Narrower: the corners of the robot touch the boxes. Wider: it turns in front of open doors'],
      ['**64** milliseconds', 'How often it looks', 'Longer: it drives further between two looks'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 4.2, 5.53], fs: 18, rowH: [0.5, 0.95, 0.95, 0.65] },
  );
  H.big(s, 0.6, 5.05, 3.91, '34 cm', 'width of the window at 0.5 metres', X.S, 1.4);
  H.big(s, 4.71, 5.05, 3.91, '18 cm', 'width of the robot', X.INK, 1.4);
  H.big(s, 8.82, 5.05, 3.91, '10 cm', 'width of the window at 0.15 metres: too narrow', X.A, 1.4);

  s = D.deep(
    'A1.G4',
    'Text left',
    'Look as wide as the robot is',
    [
      'Near the robot, the slice of 40 degrees is narrow. It can miss the corner of a box.',
      'A better question for each distance: does this point lie in the way of the robot?',
      'A point at distance d and angle α lies d × sin α to the side. Half of the robot is 9 cm, and its corners swing out when it turns. So everything within 12 cm to each side counts.',
    ],
    `THE WINDOW
Dashed: the way of the robot, 18 cm wide. In the picture the corner of the box is 8 cm beside the middle and 19 cm ahead. The robot turns at 20 cm. The outermost ray of the slice (19.5 degrees) meets the box only at 24 cm, so the robot drives on and touches it.
Why 12 cm: half of the robot is 9 cm. When it turns on the spot, its back corner swings out to 11 cm. One more centimetre is reserve.
The program needs four more lines. They are in the book, section A1.G4:
for every distance in front, a = 179.5 - i degrees (the middle lies between the numbers 179 and 180); if abs(scan[i] * sin(a)) < 0.12, then ahead = the smallest scan[i] * cos(a).
Measured in Webots R2027a with A1_window_test.py, one run of two minutes for each case, in a copy of the exercise. At 0.5 and 0.3 metres both windows touch nothing. At 0.2 metres the slice touches a box after 16 s, the new window drives 13.7 m without a touch. At 0.15 metres: 16 s, and 14.0 m without a touch.
One run each: this shows that it can work, not how often (see A1.G9).`,
  );
  D.img(s, A + 'A1_G4_window.png', 5.7, 1.35, 7.03, 3.628, 'Two robots seen from above in front of a box. Left: the slice of 40 degrees passes the corner of the box. Right: a window as wide as the robot meets it.');
  D.table(
    s,
    [
      ['It turns at', 'Slice of 40 degrees', '12 cm to each side'],
      ['0.2 metres', 'touches a box after 16 s', '13.7 m, no touch'],
      ['0.15 metres', 'touches a box after 16 s', '14.0 m, no touch'],
    ],
    { x: 5.7, y: 5.1, w: 7.03, colW: [1.73, 2.75, 2.55], fs: 15, rowH: [0.38, 0.38, 0.38] },
  );
  H.src(s, 'Dashed: the way of the robot, which turns at 20 cm. Own runs in Webots R2027a, one per case, two minutes each.');

  s = D.deep(
    'A1.G5',
    'Text left',
    'Two wheel speeds give one speed and one turn rate',
    [
      '//Here you calculate the path of a robot with two wheels, and check it against the exercise.//',
      'r: radius of a wheel. L: distance between the wheels. ω: how fast a wheel turns, in radians per second. One turn is 6.28 radians.',
      'The **average** of the wheels gives the speed v. The **difference** gives the turn rate Ω. Positive is to the left.',
    ],
    `TWO WHEELS
Derivation: without slip, each wheel moves over the floor with r times omega. The point in the middle between the wheels moves with the average of both. In one second the right wheel gets further ahead than the left one by r (omega_R - omega_L); on the lever arm L this is an angle.
Example with TurtleBot3: r = 0.033 m, L = 0.160 m. Wheels 4 and 5 rad/s: v = 0.149 m/s, turn rate = 0.033/0.160 x 1 = 0.206 rad/s = 11.8 degrees per second.
Conditions: flat floor, wheels that do not slip, both wheels of the same size.
Special cases: both speeds zero, it stands. Equal: straight ahead, turn rate zero. Equal with opposite signs: the speed is zero, it turns on the spot. There is no pair of speeds that moves it directly to the side; to get there it must turn and drive.
Lecture B1 does the same for other vehicles.`,
  );
  H.formula(s, 'A1_eq_v', 'speed of the robot, from the average', 5.7, 1.35, 7.03, 1.15, { fs: 26, split: 3.9, size: 16 });
  H.formula(s, 'A1_eq_turn', 'turn rate, from the difference', 5.7, 2.62, 7.03, 1.15, { fs: 26, split: 3.9, size: 16 });
  D.table(
    s,
    [
      ['Left, right', 'Speed', 'Turn rate', 'Path'],
      ['4 and 4', '0.13 m/s', '0', 'straight'],
      ['4 and 5', '0.15 m/s', '12° per second', 'curve to the left'],
      ['1.5 and −1.5', '0', '−35° per second', 'turns to the right'],
    ],
    { x: 5.7, y: 3.95, w: 7.03, colW: [1.9, 1.25, 1.75, 2.13], fs: 16, rowH: 0.55 },
  );
  src(s, `r = 33 mm, L = 160 mm: ${D.cite('turtlebot3')}. Formulas: ${H.cites('lynch2017')}, chapter 13.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A1.G5',
    'Text left',
    'The radius of the curve, and a check with the simulator',
    [
      'Speed divided by turn rate gives the **radius ρ** of the curve. With wheels at 4 and 5 it is 72 centimetres.',
      'At the same average speed, a smaller difference gives a larger circle. If both wheels turn equally fast, the robot drives straight ahead.',
      '**Check, experiment 4:** the right wheel is 3% slower. The formulas say 16 cm beside the line and 14 degrees after ten seconds. The simulator says 14 cm and 13 degrees.',
    ],
    `RADIUS
rho = v / Omega = L/2 (omega_R + omega_L)/(omega_R - omega_L). For 4 and 5: 0.08 x 9/1 = 0.72 m.
The difference alone does not say how large the circle is: 1 and 1.5 are closer together than 4 and 5, but the radius is only 0.08 x 2.5/0.5 = 0.40 m. Both the sum and the difference count. Equal speeds: no radius, a straight line. Both zero: it stands.
Experiment 4: omega_L = 4.0, omega_R = 3.88 rad/s. Omega = 0.033/0.160 x (-0.12) = -0.0248 rad/s = -1.42 degrees per second, after ten seconds -14.2 degrees. Sideways: about 1/2 v Omega t² = -0.16 m, that is 16 cm to the right. In this course positive is to the left. The exercise counts to the right, so it prints 14 and 13 without a minus sign.
Measured in Webots: 14 cm and 13 degrees. Likely reasons for the difference: the robot needs a moment to reach its speed, and the wheels slip a little in the simulation. We did not separate the two.
A model that is right within 10 to 15% is good enough to plan a test, but not to park.`,
  );
  H.formula(s, 'A1_eq_radius', null, 5.7, 1.35, 7.03, 1.35, { fs: 26 });
  D.table(
    s,
    [
      ['Experiment 4', 'Formula', 'Simulator'],
      ['Beside the line', '16 cm', '14 cm'],
      ['Turned by', '14°', '13°'],
      ['Driven', '1.3 m', '1.3 m'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.83, 2.1, 2.1], fs: 18, rowH: 0.58 },
  );
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.txt(s, 'The model leaves out slip and the time to reach full speed. **Know what your model leaves out.**', { x: 5.95, y: 5.5, w: 6.55, h: 1.0, fontSize: 18, valign: 'middle' });

  s = D.deep(
    'A1.G6',
    'Text left',
    'A constant error grows with the square of the distance',
    [
      '//Here you see how fast a robot loses its place when it only counts wheel turns.//',
      '**Constant error b:** the robot always turns a little to the same side, for example because one wheel is larger. Twice the distance gives **four times** the error.',
      '**Random error σ:** small slips in both directions. They partly cancel. Twice the distance gives **2.8 times** the error.',
      'd is the distance driven, y the error to the side. Angles are in radians: 1° = 0.0175.',
    ],
    `ERRORS
Constant: the direction after distance s is b s; the sideways error is the sum of b s ds, that is b d²/2. (Small angles, straight way.)
Random: the direction is a random walk with the standard deviation sigma times the square root of s. The sideways error is the integral of a random walk: variance sigma² d³/3.
Why d³/3: the directions at the ways s and t have the covariance sigma² min(s, t). Summed over both from 0 to d this gives sigma² d³/3.
2 to the power of 3/2 is 2.83.
Values of our animation: b = 0.55 degrees = 0.0096 radians per metre, sigma = 2.1 degrees = 0.0367 radians after one metre. One robot has one fixed b. In the animation each robot has its own, drawn at random with the standard deviation 0.55 degrees per metre. So the numbers here are typical errors of the whole group (one standard deviation).
The animation moves in steps of 7.7 cm and also adds 5% random error to the length of each step. At 10 m: 48 cm and 67 cm, together 82 cm. The animation with 260 robots gives 88 cm; a random sample is never exact. The 60 cm on the slide in A1.3 is another measure, the median: half of the robots are further away.
A constant error can be removed by calibration, a random one cannot. The full treatment: lecture B1 and lecture C3.`,
  );
  H.formula(s, 'A1_eq_const', 'constant error', 5.7, 1.35, 3.43, 1.0, { fs: 22, split: 1.9, size: 15 });
  H.formula(s, 'A1_eq_random', 'random error', 9.3, 1.35, 3.43, 1.0, { fs: 22, split: 2.05, size: 15 });
  const dist = Array.from({ length: 41 }, (_, i) => i / 2),
    rad = Math.PI / 180;
  H.lines(
    s,
    dist,
    [
      ['constant part', dist.map((d) => (0.55 * rad * d * d) / 2), 'a'],
      ['random part', dist.map((d) => 2.1 * rad * Math.sqrt(d ** 3 / 3)), 's'],
    ],
    5.7,
    2.45,
    7.03,
    3.95,
    { lo: 0, hi: 2, unit: 0.5, xu: 5, xf: '0', xt: 'Distance driven (m)', title: 'Typical error to the side (m)', alt: 'Chart: constant and random part of the sideways error over 20 metres' },
  );
  src(s, 'Own calculation: b = 0.55° per metre, σ = 2.1° after one metre, small angles.', 5.7, 6.5, 7.03);

  s = D.deep(
    'A1.G6',
    'Text left',
    'Which error should you fight first?',
    [
      'On a **short way** the random part is larger, on a **long way** the constant part. Here they are equal after about 19 metres.',
      '**The constant part** can be measured and removed. This is **calibration**: drive a long line, measure the error, correct the wheel size in the program.',
      '**The random part** stays. Only a new look at something known removes it.',
    ],
    `WHICH ERROR
Equal when b d²/2 = sigma d^1.5 / sqrt(3), so d = (2 sigma / (b sqrt(3)))² = (2 x 2.1/(0.55 x 1.732))² = 19.4 m.
Values from the table are typical errors (one standard deviation).
Calibration of a two-wheeled robot in practice: drive a square in both directions. Lecture B1 (part 1) has the method.`,
  );
  D.table(
    s,
    [
      ['Distance', 'Constant part', 'Random part', 'Together'],
      ['1 m', '0.5 cm', '2 cm', '2 cm'],
      ['5 m', '12 cm', '24 cm', '27 cm'],
      ['10 m', '48 cm', '67 cm', '82 cm'],
      ['20 m', '192 cm', '189 cm', '270 cm'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.6, 1.9, 1.83, 1.7], fs: 18, rowH: 0.62 },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.6);
  D.txt(s, 'From 10 to 20 metres, the error grows from 0.8 to 2.7 metres. **A robot that never looks up is soon lost.**', { x: 5.95, y: 4.75, w: 6.55, h: 1.6, fontSize: 19, valign: 'middle' });
  src(s, 'Own calculation with the values of the animation. Together: square root of the sum of the squares.', 5.7, 6.5, 7.03);

  // the rule of the animation "delay", computed again for the charts:  dx/dt = K (1 - x(t - tau))
  const delayed = (K, tau, T, every, dt = 0.001) => {
    const d = Math.round(tau / dt),
      x = new Array(Math.round(T / dt) + d + 2).fill(0);
    for (let k = d; k < x.length - 1; k++) x[k + 1] = x[k] + dt * K * (1 - x[k - d]);
    return Array.from({ length: Math.round(T / every) + 1 }, (_, i) => x[d + Math.round((i * every) / dt)]);
  };
  s = D.deep(
    'A1.G7',
    'Text left',
    'For the simplest rule, the limit is K times τ',
    [
      '//Here you get a limit for the delay, and you see why it holds for one kind of robot only.//',
      '**The rule:** the speed is K times the distance that is left. x is the position, x* the goal.',
      '**τ** (tau) is the age of the measurement.',
      'Only the product counts. A robot that reacts half as strongly (K) may have twice the delay (τ).',
    ],
    `DELAY
K has the unit 1/second: K = 2 per second means that the robot would close the distance in half a second if it kept its first speed.
In the animation K = 2: K tau = 0, 0.6 and 1.8.
Up to K tau = 1/e = 0.37 (0.18 s) it does not go over the goal. Between 0.37 and 1.57 it swings, but the swings get smaller. Above pi/2 = 1.57 (0.78 s) they grow. Limits for a delay are rounded down here: 0.785 becomes 0.78.
Conditions: K is positive, the goal stands still, and the robot stood still before the start (so all old measurements are equal). The speed follows the command at once and has no upper limit, the delay is constant, and the robot measures all the time.
The limit 1/e needs the condition about the start: with other old measurements the robot can go over the goal once, even for a small K tau. The limit pi/2 does not need it.
Lecture A6 treats stability in general.`,
  );
  H.formula(s, 'A1_eq_dde', null, 5.7, 1.35, 7.03, 0.85, { fs: 24 });
  const tt = Array.from({ length: 91 }, (_, i) => i / 10);
  H.lines(
    s,
    tt,
    [
      ['Kτ = 0.3', delayed(2, 0.15, 9, 0.1), 'k'],
      ['Kτ = 0.6', delayed(2, 0.3, 9, 0.1), 's'],
      ['Kτ = 1.2', delayed(2, 0.6, 9, 0.1), 't'],
      ['Kτ = 1.8', delayed(2, 0.9, 9, 0.1), 'a'],
    ],
    5.7,
    2.3,
    7.03,
    3.35,
    { lo: -2, hi: 4, unit: 1, xu: 1, xf: '0', title: 'Position over time, the goal is 1', alt: 'Chart: position over time for four values of K times tau; the last one swings more and more' },
  );
  H.formula(s, 'A1_eq_edge', null, 5.7, 5.75, 7.03, 0.75, { fs: 17 });

  s = D.deep(
    'A1.G7',
    'Text left',
    'Where π/2 comes from',
    [
      'Look at the error e = x* − x. It follows de/dt = −K e(t − τ).',
      'Try a swing: e grows or shrinks like exp(s t). Then s must fulfil the equation on the right.',
      '**At the edge** the swing keeps its size: s is purely imaginary, s = iω. Its size gives ω = K. Its angle gives ωτ = π/2.',
      'Both together: **Kτ = π/2**. In words: the correction comes a quarter of a swing too late, so it pushes at the wrong moment.',
    ],
    `DERIVATION
s = -K exp(-s tau). With s = i omega: i omega = -K exp(-i omega tau). Sizes: omega = K. Angles: i has the angle pi/2, -1 has the angle pi (or -pi), so pi/2 = pi - omega tau, that is omega tau = pi/2 for the smallest delay.
Is this the first edge? For tau = 0 the only solution is s = -K, so the loop is stable. When tau grows, a solution can only become unstable by crossing the imaginary axis. It does so at K tau = pi/2, 5 pi/2, 9 pi/2 and so on. At each crossing the solutions move to the right, so the loop never becomes stable again after pi/2.
One swing takes 2 pi / omega; the delay pi/(2 omega) is a quarter of it.
The other limit, K tau = 1/e: put u = -s tau, then u exp(-u) = K tau. The left side is largest at u = 1, with the value 1/e. So a real solution exists only up to K tau = 1/e.
Numbers for K = 2 per second: a swing takes 3.1 s, the limit is 0.78 s.
Further reading: Åström and Murray, Feedback Systems, chapter on delays and margins (free PDF).`,
  );
  H.formula(s, 'A1_eq_char', null, 5.7, 1.35, 7.03, 1.0, { fs: 28 });
  const per = Array.from({ length: 81 }, (_, i) => i / 10);
  H.lines(
    s,
    per,
    [
      ['error now', per.map((t) => Math.cos(2 * t)), 'k'],
      ['error as the robot sees it, a quarter swing old', per.map((t) => Math.cos(2 * t - Math.PI / 2)), 'a'],
    ],
    5.7,
    2.5,
    7.03,
    3.95,
    { lo: -1, hi: 1, unit: 0.5, xu: 1, xf: '0', x1: 6, title: 'At the edge: Kτ = π/2, with K = 2 per second', alt: 'Chart: two waves, the seen error comes a quarter of a swing later than the real one' },
  );
  src(s, `Method: ${D.cite('astrom2021')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A1.G7',
    'Title only',
    'Another robot has another limit',
    null,
    `CONDITIONS
Please do not take K tau < 1.57 as a law for robots. It holds for the model on the first slide of this item.
Second line: the wheels need time to follow the command (a lag with the time constant 0.2 s). Then the limit for K = 2 falls from 0.78 s to 0.64 s. Calculated from the phase at the frequency where the loop gain is one, and checked by simulation: at 0.62 s the swings shrink, at 0.68 s they grow.
Third line: a robot that looks every h seconds, uses this measurement until the next look, and has no other delay. The error is multiplied by 1 - K h in each step. It shrinks only if K h is smaller than 2, for K = 2 per second if h is below 1 second. Above K h = 1 it already goes over the goal.
Fourth line: the same rule, but the robot can drive at most 1 metre per second, the goal is 1 metre away and the delay is 0.9 seconds. The robot goes 0.65 metres too far, comes back, goes 0.65 metres too far on the other side, and so on without an end. With a smaller error at the start (0.1 metres) the swings grow until they have the same size. With a delay of 0.7 seconds they die out, and without a delay there is no swing at all. So the speed limit does not make the loop unstable. It only keeps the swings from growing further.
How much reserve a robot needs cannot be read from this table. You find it by testing with the real delay and a longer one.
Numbers: A1_numbers.py. Lecture A6 goes on from here.`,
  );
  D.table(
    s,
    [
      ['Model', 'Limit for K = 2 per second', 'What it shows'],
      ['Speed follows at once', '0.78 seconds', 'The simple formula, π/2 divided by K'],
      ['Wheels need 0.2 seconds to follow', '0.64 seconds', 'Every slow part takes away some of the reserve'],
      ['It looks only every h seconds, no other delay', 'h below 1 second', 'Rare looks alone can make it swing, too'],
      ['At most 1 metre per second', '0.78 seconds', 'With 0.9 seconds it swings without an end, 0.65 metres to each side'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.2, 3.3, 4.63], fs: 18, rowH: 0.72 },
  );
  key(s, 'The idea holds for all: **more delay needs a gentler reaction.** The number must be found for each robot, and it needs a reserve.', 5.4, 1.05, 19);
  src(s, 'Own calculation, checked by simulation (A1_numbers.py)');

  s = D.deep(
    'A1.G8',
    'Text left',
    'Friction decides whether the box stays in the hand',
    [
      '//Here you calculate how hard a hand must squeeze, and why touching hard things is risky.//',
      'Each finger presses with the force F. Friction can carry at most **μ F** per finger. The number **μ** (mu) belongs to the pair of surfaces: rubber on glass has another μ than steel on glass.',
      'Two fingers must carry the weight m g:',
    ],
    `FRICTION
1 kg weighs 9.81 N. With 12 N per finger the needed friction number is 9.81 / 24 = 0.41.
mu = 0.25 holds 2 x 0.25 x 12 = 6.0 N: the fingers slide off. mu = 0.60 holds 14.4 N: it stays, with a reserve of 47%.
When the hand accelerates upwards with a, the weight stays m g, but the fingers must carry m (g + a).
mu F is the largest force that friction can give before the box slides (static friction). While it slides, friction is still there, often a little smaller.
With a safety factor of 2 and mu = 0.6: F = 2 x 9.81 / (2 x 0.6) = 16.4 N per finger.
The simple law (Coulomb friction) is a good first model for dry, hard surfaces. For soft or wet ones it is only a rough guess.
Forces that press from other directions, and turning in the hand: lectures B2 (part 2) and D1.`,
  );
  D.eq(s, 'A1_eq_grip', 0.6, 4.05, { fs: 30, w: 4.75, h: 0.7 });
  D.txt(s, 'If F is not enough: squeeze harder, use rubber, or put a finger **under** the box.', { x: 0.6, y: 4.95, w: 4.75, h: 0.9, fontSize: 17 });
  D.img(s, A + 'A1_G8_friction.png', 5.7, 1.35, 4.1, 2.916, 'Drawing: two fingers press a box from the sides with the force F; friction at both sides pulls up, the weight pulls down');
  D.table(
    s,
    [
      ['Box of 1 kg, 12 N per finger', 'μ = 0.25', 'μ = 0.60'],
      ['Friction can carry', '6.0 N', '14.4 N'],
      ['Weight', '9.8 N', '9.8 N'],
      ['Result', '[[a|slides out]]', '[[k|stays]]'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 17, rowH: 0.52 },
  );
  H.big(s, 9.95, 1.35, 2.78, '0.41', 'the smallest μ that holds this box', X.A, 2.916);

  s = D.deep(
    'A1.G8',
    'Text left',
    'One millimetre can cost 100 newtons',
    [
      'Press your finger into a cushion: one millimetre more changes almost nothing. Press against a table: the force rises at once.',
      '**Stiffness k** says how many newtons one more millimetre costs. Δx is the error in position, ΔF the change of the force.',
      'A stiff arm that only knows positions can break things, or hurt somebody.',
    ],
    `STIFFNESS
100 N/mm is an example value for a stiff arm against a stiff surface. Arm, hand and surface work like springs in a row: 1/k = 1/k1 + 1/k2 + ... Two parts with 100 N/mm each give 50 N/mm together. If one part is much softer than the others, it alone decides. The formula holds for small ways, where the force grows evenly.
100 N is the weight of ten kilograms.
Ways to help: a soft fingertip (lower k), a hand that measures the force and gives way (force and impedance control, lecture B2 part 2), slow movement near contact.
The change is also sudden: before the contact the force is zero. A program tuned for moving in free air can start to swing when it touches something.`,
  );
  H.formula(s, 'A1_eq_stiff', 'change of the force = stiffness × way', 5.7, 1.35, 7.03, 1.1, { fs: 30, split: 3.6, size: 18 });
  D.table(
    s,
    [
      ['The hand touches', 'Stiffness (example)', 'Force for 1 mm'],
      ['A soft pad', '1 N per mm', '1 N, like a bar of chocolate'],
      ['A hard surface', '100 N per mm', '100 N, like a sack of 10 kg'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.0, 2.2, 2.83], fs: 17, rowH: [0.55, 0.75, 0.75] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.45);
  D.txt(s, 'Two ways to help: **measure the force**, or build in a **soft part** that gives way without any sensor. A robot that gives way is called **compliant**.', { x: 5.95, y: 5.0, w: 6.55, h: 1.45, fontSize: 18, valign: 'middle' });

  s = D.deep(
    'A1.G9',
    'Text left',
    'Where the rule of three comes from',
    [
      '//Here you see how many tests without a failure support a claim, and what must be true for that.//',
      'p is the chance that one attempt fails. The chance that n attempts in a row work is (1 − p) multiplied n times.',
      'Which p is so large that this would happen only 5 times out of 100? That p is our limit, with **95% confidence**.',
      'For small p the result is close to 3 divided by n.',
    ],
    `RULE OF THREE
(1-p)^n = 0.05. Take the logarithm: n ln(1-p) = ln 0.05 = -3.0. For small p, ln(1-p) is about -p, so p is about 3/n.
Exact values: 30 tests 9.5%, 100 tests 2.95%, 300 tests 0.99%.
"95% confidence" belongs to the method, not to this one robot. The method: say in advance how many tests you do, count the failures, and read the limit that belongs to this count. No failure gives 1 - 0.05^(1/n), about 3/n; one failure gives a higher limit, two an even higher one. If many people work like this, the true failure rate is not above their limit in at least 95% of the test series, in the long run.
Example: a robot fails 4 times in 100. It passes 100 tests without a failure in only 1.7% of all series (0.96^100). Only then the method gives a limit that is too low, about 3%. With one failure or more its limit is above 4%.
It does not mean that this robot is good with a probability of 95%. And whoever reports only the series without a failure breaks the rule.
Conditions: independent attempts, the same failure rate for all, no failure observed, number of tests fixed before.
With one or two failures the limit is about 4.7/n and 6.3/n (from the sum of the first terms of the Poisson distribution, for many tests and rare failures). See lectures D3 and E3.
Source: Hanley and Lippman-Hand (1983), "If nothing goes wrong, is everything all right?"`,
  );
  H.formula(s, 'A1_eq_zero', 'n good tests in a row', 5.7, 1.35, 7.03, 0.95, { fs: 26, split: 4.3, size: 17 });
  H.formula(s, 'A1_eq_three', 'the rule of three', 5.7, 2.42, 7.03, 0.95, { fs: 26, split: 4.3, size: 17 });
  D.table(
    s,
    [
      ['Good tests n', 'Exact limit for p', 'Rule: 3 / n'],
      ['30', '9.5%', '10%'],
      ['100', '2.95%', '3%'],
      ['300', '0.99%', '1%'],
      ['3,000', '0.10%', '0.1%'],
    ],
    { x: 5.7, y: 3.55, w: 7.03, colW: [2.3, 2.5, 2.23], fs: 17, rowH: 0.55 },
  );
  src(s, D.cite('hanley1983'), 5.7, 6.5, 7.03);

  s = D.deep(
    'A1.G9',
    'Text left',
    'Test drives alone can hardly show that a car is safe',
    [
      'In the USA in 2013, about 1.1 **people died** in traffic per 100 million miles.',
      'To show with 95% confidence that cars without a driver are not worse, they must drive **275 million miles** without one death.',
      'A newer study counts **cars in deadly crashes** (data of 2023). It arrives at 190 million.',
      'After a large change in the program, the old miles prove less.',
    ],
    `275 MILLION MILES
Kalra and Paddock (RAND, 2016): 1.09 deaths per 100 million miles in 2013. Rule of three: 3 / 1.09e-8 = 275 million miles. With 100 cars, day and night, at 25 miles per hour: 12.5 years.
Both calculations assume that the rate stays the same on every mile.
Morgan (RAND, December 2026) repeats it with data from 2023: 1.58 cars involved in deadly crashes per 100 million miles give 190 million miles. A harder question: suppose that a fleet is 20% better than people. How far must it drive to show it? 4.4 billion miles, if we accept that the test finds the difference only every second time (50% power), and 8.9 billion miles for 80% power.
The two studies count different things (people who died; cars in deadly crashes), so the numbers cannot be compared directly.
Kilometres: 275 million miles are 443 million km.
What else helps: test tracks, simulation, counting near misses, a safe design, and watching the fleet after the start. Lectures C9 and E3.`,
  );
  H.big(s, 5.7, 1.35, 3.43, '275 million', 'miles without a death (study of 2016)', X.A, 1.55);
  H.big(s, 9.3, 1.35, 3.43, '12.5 years', 'for 100 cars, day and night', X.T, 1.55);
  D.table(
    s,
    [
      ['What helps, too', 'Why'],
      ['Simulation', 'Rare cases as often as you like'],
      ['Counting near misses', 'They happen more often than accidents'],
      ['Safe design', 'Fewer ways to fail, and a safe stop'],
      ['Watching after the start', 'Learn from every car on the road'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [2.9, 4.13], fs: 16.5, rowH: [0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  src(s, H.cites('kalra2016', 'morgan2026'), 5.7, 6.5, 7.03);

  s = D.deep(
    'A1.G9',
    'Text left',
    'A second try helps a lot, if the robot notices the failure',
    [
      'One try works with the chance q, so it fails with 1 − q. With a second try, the step fails only when **both** tries fail.',
      'With q = 0.95 this is 0.05 × 0.05 = 0.0025. The job with 20 steps now works 95 times out of 100, not 36.',
      '**Two conditions:** the robot must notice the failure, and the second try must work just as often, although the first one has failed. A broken glass gives no second try.',
    ],
    `RETRY
q_step = 1 - (1-q)^2 = 1 - 0.05² = 0.9975. Over 20 steps: 0.9975^20 = 0.951.
The 95% of the second try is the chance AFTER a first failure. It is often lower, because the cause of the failure is still there.
The same result without a second try needs 99.75% per step.
A second try with the same picture and the same plan often fails in the same way. Change something: another direction, another grasp.
How a program notices a failure and what it does then: lecture C6 (part 2).`,
  );
  H.formula(s, 'A1_eq_retry', 'a step with two tries: 0.95 becomes 0.9975', 5.7, 1.35, 7.03, 1.15, { fs: 24, split: 3.9, size: 15.5 });
  H.lines(
    s,
    steps,
    [
      ['one try', steps.map((n) => 100 * 0.95 ** n), 'a'],
      ['with a second try', steps.map((n) => 100 * 0.9975 ** n), 'k'],
    ],
    5.7,
    2.65,
    7.03,
    3.85,
    { lo: 0, hi: 100, unit: 25, xu: 5, xf: '0', xt: 'Number of steps, each works 95 times out of 100', title: 'Chance that the whole job works (%)', alt: 'Chart: chance of finishing the job with one try and with a second try per step' },
  );

  s = D.deep(
    'A1.G10',
    'Text left',
    'Interest makes a weak case weaker',
    [
      '//Here you add one thing to the simple payback time: money that comes later is worth less today.//',
      'C is the price, S the saving per year after costs, i the interest per year (8% is 0.08), n the number of years.',
      'The robot is paid when the savings cover the price **and** the interest.',
      'If S is not larger than i times C, the robot never pays for itself.',
    ],
    `INTEREST
The saving S comes at the end of each year. The sum of all savings, each divided by (1+i)^year, must reach C: S (1 - (1+i)^-n)/i = C. Solve for n.
Example (thousand euros, invented): C = 100. Two shifts: S = 42, simple 2.4 years, with 8% interest 2.7 years. One shift: S = 17, simple 5.9 years, with interest 8.3 years.
The good case hardly changes. The weak case becomes much weaker.
The formula knows money only at the end of each year. So 2.7 and 8.3 are values between two payment days. They compare cases well, but the robot has paid only on the next payment day: at the end of year 3 and at the end of year 9.
If the savings come in evenly during the year, another formula holds, t = -ln(1 - C ln(1+i)/S) / ln(1+i). It gives 2.6 and 7.8 years.
Limit, for payments at the end of the year: S must be larger than i C = 8. For S = 8 the savings only pay the interest. Without interest (i = 0) use C / S.
What this still leaves out: next slide.`,
  );
  H.formula(s, 'A1_eq_pay', null, 5.7, 1.35, 7.03, 1.35, { fs: 26 });
  D.table(
    s,
    [
      ['The robot cell from A1.4', 'Simple', 'n with 8% interest', 'Paid at the end of'],
      ['Two shifts, saves 42 a year', '2.4 years', '2.7', 'year 3'],
      ['One shift, saves 17 a year', '5.9 years', '**8.3**', '**year 9**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.63, 1.25, 1.6, 1.55], fs: 16, rowH: 0.68 },
  );
  D.card(s, 5.7, 5.25, 7.03, 1.15);
  D.txt(s, 'A good case hardly changes. **A weak case becomes much weaker.**', { x: 5.95, y: 5.25, w: 6.55, h: 1.15, fontSize: 19, valign: 'middle' });
  src(s, 'Invented numbers, thousand euros. Price 100. Each saving comes at the end of its year.', 5.7, 6.5, 7.03);

  s = D.deep(
    'A1.G10',
    'Title only',
    'What the payback formula leaves out',
    null,
    `LEFT OUT
A formula that is easy to calculate is easy to believe. Go through the four cards with the example of A1.4 and ask which one would change the answer most.
Rule for the reader of an offer: ask for the calls for help per day, and who answers them.
With one shift the same breakdowns turn 17 into 14.5: 25 x 0.9 - 8.
Lecture E4 asks when to buy and when to build.`,
  );
  [
    ['The robot is not the whole price', 'Hand, fence, programs, training and installation belong to it too. Ask for the price of the whole cell.', X.S],
    ['It does not always run', 'If it stands still for one day in ten, it saves 45 and not 50, but the service still costs 8. So 42 becomes 37.', X.A],
    ['The product changes', 'A cell that is built for one part must pay before the part goes out of use.', X.T],
    ['Some gains have no price tag', 'Fewer injuries, steady quality, an answer when nobody applies for the job.', X.OK],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.4 + Math.floor(i / 2) * 2.15;
    D.card(s, x, y, 5.95, 1.98);
    D.txt(s, r[0], { x: x + 0.28, y: y + 0.2, w: 5.4, h: 0.42, fontSize: 20, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.28, y: y + 0.72, w: 5.4, h: 1.15, fontSize: 17 });
  });
  key(s, 'Work out the case once with your hopes and once with half of them. **If only the first one pays, wait.**', 5.8, 0.8);

  await D.save(path.join(__dirname, '../decks/A1_What_a_Robot_Is.pptx'));
})();
