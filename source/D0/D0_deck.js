// Lecture D0 "How does a robot learn anything?", one deck.   node D0/D0_deck.js   ->  decks/D0_How_Does_a_Robot_Learn_Anything.pptx
// Order: opening, D0.1 to D0.6, exercise, wrap-up, Go deeper (D0.G1 to D0.G8).
// Numbers: D0/D0_numbers.py and D0/D0_exercise_many_starts.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('D0', 'How does a robot learn anything?', 0, 'D0_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const P = (n) => A + 'D0_' + n + '.png';
const M = (n) => G + 'D0_' + n + '.gif';
const OWN = 'Own calculation, programs in source/D0.';
const RUNS = 'Own runs of the exercise program, 30 random starts.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (mm|cm|pixels|knobs|numbers|of \d)/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
const _slide = D.slide,
  _txt = D.txt;
D.slide = (layout, title, body, notes) => _slide(layout, title, nb(body), notes);
D.txt = (s, t, o) => _txt(s, nb(t), o);

const key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};
// a row of cards with a heading and a text: [[head, text, colour]]
const cards = (s, list, y, h, o = {}) => {
  const n = list.length,
    gap = 0.2,
    w = (12.13 - gap * (n - 1)) / n;
  list.forEach((r, i) => {
    const x = 0.6 + i * (w + gap);
    D.card(s, x, y, w, h, o.line ? { line: r[2], lw: 2 } : {});
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.18, w: w - 0.5, h: 0.45, fontSize: o.f1 || 21, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.75, w: w - 0.5, h: h - 0.9, fontSize: o.f2 || 17, paraSpaceAfter: 6 });
  });
};
// three possible answers for "Predict first"
const choices = (s, list, y = 2.6, h = 0.95, step = 1.1) =>
  list.forEach((t, i) => {
    D.card(s, 0.6, y + i * step, 12.13, h);
    D.dot(s, 0.85, y + i * step + (h - 0.6) / 2, 0.6, X.A, 'ABC'[i], { fs: 20 });
    D.txt(s, t, { x: 1.75, y: y + i * step, w: 10.7, h, fontSize: 19, valign: 'middle' });
  });

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    'How does a robot learn anything?',
    ['Introduction to Robotics, lecture D0'],
    `WELCOME (2 min)
The picture shows the whole lecture: a cup, a row of 16 pixels that sees it, and lines of different strength that lead to one number, the place of the cup in millimetres. Today every one of these lines is opened.
The first question to the class: "Your phone recognises your face. Who wrote the rule for that?" Collect two answers. No person wrote it line by line. A program adjusted very many numbers until the answers fitted. What that means, step by step, is the subject of today.
Nothing about machine learning is expected. Two words from school help: average, and the slope of a line. Both are explained again when they come.

200 MINUTES (four hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 50 min: opening 8, D0.1 22, D0.2 20.
Hour 2, 50 min: D0.3 27, first part of D0.4 23 (up to "Another random start").
Hour 3, 50 min: rest of D0.4 4, D0.5 34, first part of D0.6 12 (up to "Three boxes").
Hour 4, 36 min: rest of D0.6 21, exercise and end 15. The rest of the hour is for questions, or for the first experiment together.
The exercise is homework or a laboratory lesson. The slide with its results opens the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, D0.G1 to D0.G8) are for readers who want formulas and special cases. The main slides never need them.

90 MINUTES
Opening 5 (title, questions, job). D0.1 13 without "What the copying costs" and "Outside the examples". D0.2 11 without the two slides about rules A and B and the wrong label. D0.3 19 without the slides on the five errors, on batches and on the program. D0.4 11: only neuron, edge and network. D0.5 15: ruler, blue cup, four colours, one small detector. D0.6 17: by heart, three boxes, shortcut, left half, five checks.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud.
D0.1 to D0.3 explain learning with two numbers, so that every step can be calculated on paper. D0.4 adds the neuron. D0.5 uses a real, very small picture. D0.6 is the part that matters most for a robot: when may you believe the result?`,
  );
  H.roadmap(
    s,
    [
      ['D0.1', 'Can a machine learn a rule from examples?', 'Written rules, copied answers, and a rule with two knobs', '22 min', X.INK],
      ['D0.2', 'How do you measure a bad answer?', 'Error, square, loss', '20 min', X.S],
      ['D0.3', 'Which number should change first?', 'Slope, step, and twelve lines of Python', '27 min', X.A],
      ['D0.4', 'What does a neuron do?', 'Multiply, add, bend, and learn in layers', '27 min', X.T],
      ['D0.5', 'How does a row of pixels become a decision?', '48 numbers go in, and a hand moves', '34 min', AMB],
      ['D0.6', 'Why can a perfect training result fail tomorrow?', 'By heart, shortcuts, and five checks', '33 min', X.OK],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: one cup, sixteen pixels, one number',
    [
      'A robot hand hangs over a table. Its camera delivers **one row of 16 pixels**. Each pixel shows 20 mm of the table.',
      'A pixel is three numbers: how much red, green and blue light it got. So the picture is a list of **48 numbers**.',
      'Wanted: a rule that turns the pixels into **one number**, the middle of the cup in mm.',
      'The hand has **10 mm of room** on each side. If it arrives further from the middle, the cup does not fit between the fingers.',
    ],
    `THE JOB (2 min)
This small world runs through the whole lecture, and it is also the exercise. A photo has far more pixels, but the way from the pixels to the number is the same.
The table is 320 mm wide: 16 x 20 mm. 16 pixels x 3 colours = 48 numbers, between 0 (dark) and 1 (bright). D0.5 comes back to them.
Let the class do it by eye: the red pixels are number 9 to 12 from the left. Four pixels, their middle lies at the line between pixel 10 and 11, that is at 10 x 20 mm = 200 mm.
Ask: "How did you do that?" People say: "I looked for the red ones and took the middle." That is a rule. The next slides ask whether a machine can find it alone.
The cup is 80 mm wide and the hand opens to 100 mm, therefore 10 mm on each side.
For questions: between 10 and 90 mm beside the middle a finger comes down on the cup. Beyond 90 mm both fingers come down beside it. Our program only compares the places. It does not calculate how the hand closes, or whether the cup breaks. So this lecture says "the hand fits", and it means: at most 10 mm beside the middle.`,
  );
  await H.fig(s, P('opening_job'), 'Drawing: a hand above a red cup on a table, below it a row of 16 pixels with four red ones; a rule turns them into 200 mm', {
    key: 'The hand goes where the number says. **With a wrong number it misses the cup.**',
  });

  s = D.slide(
    'Text left',
    'In 100 rounds, the hand finds the cup',
    [
      'Here a small network learns the job. It gets 400 pictures, each with the right answer.',
      'One **round** means: it has seen every picture once.',
      'At the beginning its numbers are random, and the hand goes anywhere.',
      'No person tells it what a cup is, or which pixels to look at.',
    ],
    `WATCH IT LEARN (2 min)
Let the animation run twice. It shows the same program after different numbers of rounds, with cups that were not in the training.
Each time another cup stands on the table, so this is no exact measurement of the progress. The measurement comes in D0.6.
Ask what changed between "after 2 rounds" and "after 100 rounds". The program text did not change. Its adjustable numbers did. (301 of the 401 changed between these two pictures. The other 100 belong to two neurons that gave out 0 for every picture in this time: 49 numbers for each neuron and one that leads to the answer. D0.4 explains this.)
Do not explain more now. By D0.5 the students can say what each of these numbers does.
All moving pictures and all numbers of this lecture come from our own small programs. They are in the exercise and in the folder source/D0.`,
  );
  await H.fig(s, M('opening_learning'), 'Animation: a hand looks for cups of four colours; before the training and after 2, 5 and 10 rounds it misses, after 20, 50 and 100 rounds it fits', {
    key: 'Inside are **401 adjustable numbers**. The training changes them. The program around them stays the same.',
  });

  D.courseMap(
    'D0',
    `COURSE MAP (1 min)
D0 is the bridge to all lectures that use a neural network: seeing (C3), grasping (D1), learning by trying and from a teacher (D2), robots with language models (D3), networks on small computers (D4).
What comes after today: finding things in photos (C3 part 1), learning by trying and by points (D2 part 1), learning from a teacher (D2 part 2), tokens and attention (D3 part 1), the same weights with fewer bits (D4 part 1), and new examples after the delivery (D5).
Readers who only want to know what robots can do today can come here right after A1.`,
  );

  // ═════════════════════════════ D0.1
  D.section('D0.1  Learning from examples', 'D0.1');
  s = opener(
    'D0.1',
    'Can a machine learn a rule from examples?',
    ['First we write a rule by hand and see where it breaks. Then we let examples do the work.'],
    'About 22 minutes',
    `TOPIC D0.1 (1 min)
Each row in the picture is what the camera saw, and the number beside it was measured with a ruler. Point at the last row: where is this cup? The class can answer without any rule of ours. It has seen seven examples.`,
  );
  await D.fit(s, P('topic1_opener'), 7.5, 0.95, 5.3, 5.5, 'Seven rows of pixels with a measured place each, and an eighth row with a question mark');

  s = D.slide(
    'Title only',
    'Predict first: where will a rule written by hand break?',
    null,
    `PREDICT (2 min)
Read the three lines of the rule. It is a good rule. A student could write it in ten minutes.
For those who want to try it: "clearly" means in our program that the red, green or blue value differs by more than 0.15 on the scale from 0 to 1. Without such a limit every pixel differs a little, because the light changes and the camera has noise. "Their middle" is the average of the centres of these pixels. If no pixel differs, the answer is the middle of the table, 160 mm.
Then ask for hands: which of the three situations breaks it? Several may be right. Do not say anything yet, the next slide shows all three.`,
  );
  D.code(s, '# 1. Remember the colour of the empty table.\n# 2. Find the pixels that clearly differ from it.\n# 3. Their middle is the middle of the cup.', 0.6, 1.35, 12.13, 1.15, 17);
  choices(s, ['A **blue** cup instead of a red one', 'A red **box** beside the cup', 'A **shadow** on the table'], 2.75, 0.9, 1.05);
  key(s, 'Which of these will send the hand to the wrong place?', 5.95, 0.7, 20);

  s = D.slide(
    'Text left',
    'The rule fails when something else changes, too',
    [
      'On an empty table the rule is good: on average 3 mm beside the middle, **for red and for blue cups**.',
      'It never asks “is this a cup?”. It asks “is this **not table**?”.',
      'A box or a shadow is not table either. On average the hand then lands 46 or 41 mm beside the cup.',
    ],
    `WHERE IT BREAKS (2 min)
Answer: B and C. The blue cup (A) is no problem for this rule, because it only looks for a difference.
The numbers in the picture belong to one example, a cup at 110 mm. The numbers in the text are averages over 200 pictures of each kind: red 3.3 mm, blue 3.0 mm, box 45.7 mm (never within the 10 mm of the hand), shadow 41.0 mm (13 of 100 within).
One could repair the rule: "a cup is four pixels wide", "a shadow is dark, but has no other colour". Each repair is again a rule with its own exceptions. For cups with handles, behind glass, in evening light, the list never ends.
We tested another hand-written rule as well: "find the red pixels". It ignores the shadow (2.9 mm), but fails with the blue cup (48.9 mm) and with the red box (45.8 mm).`,
  );
  await H.fig(s, P('topic1_rule'), 'Three pictures with the cup at 110 mm: alone the rule says 110, with a red box 162, with a shadow 192 mm', { key: 'Each repair is one more rule, **and each rule has its exceptions**.', src: OWN });

  s = D.slide(
    'Title only',
    'Two ways to get a rule',
    null,
    `TWO WAYS (2 min)
This is the definition from lecture A1: in machine learning a program finds its rules in many examples, instead of rules written by hand.
Stress the right column: people do not disappear. They choose the examples, measure the right answers, choose the kind of rule, and test. Most of the mistakes in D0.6 are made there.
Which way is better depends on the job. The last slides of D0.6 come back to this.`,
  );
  D.table(
    s,
    [
      ['', 'Written by hand', 'Machine learning'],
      ['A person supplies', 'the rule, step by step', 'many examples with their right answers'],
      ['The computer supplies', 'fast calculation', 'the search for numbers that fit the examples'],
      ['You can check it by', 'reading it', 'testing it, and sometimes by looking inside'],
      ['Good for', 'jobs that somebody can describe: “stop at 30 cm”', 'jobs that we can do, but not describe: “is this a cup?”'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 4.3, 4.93], fs: 18, rowH: [0.6, 0.8, 0.8, 0.8, 0.95] },
  );
  key(s, '**Machine learning:** a program finds its rule in examples, instead of getting it from a person.', 5.75, 0.8, 19);

  s = D.slide(
    'Text left',
    'An example is a question together with its answer',
    [
      'The **question**: 16 pixels.',
      'The **answer**: the place of the cup, measured with a ruler. It is called the **label**.',
      'People or good instruments must supply the labels. Wrong labels teach wrong things.',
    ],
    `EXAMPLES (2 min)
Give the class one minute: "How many millimetres does one pixel to the right mean?" From the middle (160) to 3 pixels right (220) are 60 mm, so about 20 mm for each pixel. And in the middle it is 160 mm. These are the two numbers that a machine will find on the next slides.
The measured values are not perfect: 62 instead of 60, 117 instead of 120, 241 instead of 240. Somebody read them from a ruler. Real labels always have small errors.
Learning from questions with known answers is called supervised learning. Learning from trial and reward, without right answers, is lecture D2 (part 1).`,
  );
  await H.fig(s, P('topic1_examples'), 'Five rows of pixels with a red cup at different places; beside each the measured place: 62, 117, 160, 220 and 241 mm', { key: 'Try it yourself: how many millimetres is **one pixel** worth?' });

  s = D.slide(
    'Text left',
    'First idea: copy the answer of the most similar example',
    [
      'Store all examples.',
      'Compare the new picture with every stored one: subtract the 48 numbers in pairs, square the differences, and add them up.',
      'Take the answer of the one with the smallest sum.',
      'With 400 stored pictures of red cups, the hand arrives only **2 mm** beside the middle.',
    ],
    `COPY (2 min)
This is called the nearest neighbour method. There is no training at all, only a memory.
Why squares? One could also add the differences without their signs. Here squares are a little better: 1.9 against 2.1 mm. D0.2 says more about squares.
In the picture the most similar of the 20 examples says 144 mm.
For our little row of pixels this is very good, better than the network of today. Say so. Learning is not always the best way.`,
  );
  await H.fig(s, P('topic1_nearest'), 'A new row of pixels, five stored rows with their answers; the most similar one has the answer 144 mm', {
    key: 'It works without any training. **So why do we need more?**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'What the copying costs',
    null,
    `THE PRICE (1 min)
Memory: 400 examples x (48 pixel values + 1 answer) = 19,600 numbers. The network of today keeps 401.
Time: every new picture has to be compared with every stored one.
Variety, step by step, always 400 examples: red cups 1.9 mm; four colours 2.9 mm; four colours with boxes and shadows 6.8 mm; any colour without boxes 6.0 mm; any colour with boxes and shadows 11.5 mm. "Any colour" means: drawn by chance, but clearly different from the table. In the last case 3,200 examples bring it down to 6.8 mm. Each new thing that may change needs its own examples.
A row has 48 numbers. A photo of 640 x 480 pixels has 921,600, and nearly all of them change with the light. "The most similar photo" is then easily one with the same light and another cup.
What we want: a short rule that also fits between the examples.`,
  );
  cards(
    s,
    [
      ['Memory', ['400 examples are **19,600 numbers**, and it needs all of them, for ever.', 'The network that we will build keeps 401.'], X.S],
      ['Time', ['Each new picture is compared with **every** stored one.', 'With 30 pictures in a second, this happens 30 times a second.'], X.A],
      ['Variety', ['Red cups alone: 1.9 mm. Cups of any colour, with boxes and shadows: **11.5 mm**.', 'With 3,200 examples it is 6.8 mm.'], X.T],
    ],
    1.4,
    3.0,
    { f2: 19 },
  );
  key(s, 'Copying looks up an answer. We want a **short rule** that also works between the examples.', 4.7, 1.0, 20);
  src(s, OWN + ' 30 pictures per second are an assumption.');

  s = D.slide(
    'Text left',
    'Second idea: a rule with two knobs',
    [
      'Count how many pixels to the right of the middle the cup stands. Call this [[s|x]].',
      'The answer is called [[a|ŷ]] (“y hat”): the place in mm.',
      '[[t|w]] says how many **mm one pixel** is worth.',
      '[[t|b]] is the answer for a cup **in the middle**.',
      'The form of the rule is fixed. The two numbers w and b are open: they are its **knobs**.',
    ],
    `TWO KNOBS (3 min)
Say the formula in words: "Take the pixels, multiply with the first knob, add the second knob."
The hat on the y is a habit: y is the measured, right answer, y hat is the guess of the rule.
Why start with so little? With two knobs everything can be drawn and calculated by hand. Everything that we learn here stays true for a rule with millions of knobs.
w stands for weight, b for bias. The words come again with the neuron in D0.4.
Examples for the check: w = 20, b = 160: a cup 3 pixels to the right stands at 20 x 3 + 160 = 220 mm.`,
  );
  H.formula(s, 'D0_eq_line', 'guess = first knob × pixels + second knob', 5.7, 1.35, 7.03, 1.25, { fs: 32, split: 3.7, size: 17 });
  D.table(
    s,
    [
      ['Cup stands', 'w = 20, b = 160', 'Measured'],
      ['2 pixels left, x = −2', '20 × (−2) + 160 = **120 mm**', '117 mm'],
      ['in the middle, x = 0', '20 × 0 + 160 = **160 mm**', '160 mm'],
      ['4 pixels right, x = 4', '20 × 4 + 160 = **240 mm**', '241 mm'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.35, 3.23, 1.45], fs: 17, rowH: 0.62 },
  );
  D.card(s, 5.7, 5.55, 7.03, 1.0);
  D.txt(s, 'These settings fit well. **How does a machine find them?**', { x: 5.95, y: 5.55, w: 6.55, h: 1.0, fontSize: 19, valign: 'middle' });
  D.deeper(s, 'D0.G1', 'Lines and classes');

  s = D.slide(
    'Text left',
    'Turn the knobs until the line fits',
    [
      'Each green point is one example: pixels to the right, millimetres upwards.',
      'The rule is a straight line. [[t|w]] tilts it, [[t|b]] lifts it.',
      '**Learning** means here: turn both knobs until the line lies close to all points.',
      'The best setting is 20 mm per pixel and 160 mm in the middle.',
    ],
    `TURN THE KNOBS (2 min)
Let the animation run. First only w turns, then only b, then both.
Ask: "How do you know, without looking at the picture, that one setting is better than another?" We need one number for it. This is the question of D0.2. In the corner you see the average distance between line and points; it is a first answer.
Best values: w = 20.0 and b = 160.0. The line then lies 1.2 mm beside the points on average, because the measurements are not perfect.`,
  );
  await H.fig(s, M('topic1_knobs'), 'Animation: two knobs turn; a line tilts and moves up until it goes through five green points', {
    key: 'A model with two knobs is a line. **A model with a million knobs can take many more shapes.**',
  });

  s = D.slide(
    'Text left',
    'Training and use are two different times',
    [
      '**Training:** guess, compare with the right answer, turn the knobs a little. Again and again.',
      '**Use:** the knobs stand still. A new picture goes in, a number comes out, and the hand moves. It is also called **inference**.',
      'The robot of this lecture is trained first. While it works, its numbers stay as they are.',
    ],
    `TWO TIMES (2 min)
Many people think that a robot learns while it works, like a child. That is possible, but it is a second step with its own problems (lecture D5). Here the training happens before the work, and it can happen on another, much larger computer.
In the training somebody knows the right answer. At work there is usually no one who knows it. So the robot does not hear that it was wrong. That is why testing before is so important (D0.6).
The words training and inference come again in lecture D4 (part 1).`,
  );
  await H.fig(s, P('topic1_loop'), 'Two rows. Training: pixels, rule with knobs, guess 130 mm, right 220 mm, the error turns the knobs. Use: pixels, rule, 112 mm, the hand', { key: 'While it works, no one corrects it. **So a robot must be tested before.**' });

  s = D.slide(
    'Title only',
    'Four words that you will meet everywhere',
    null,
    `WORDS (1 min)
Model is an everyday word with many meanings. In this lecture: a rule with adjustable numbers. A file with a trained model contains little more than these numbers.
Parameter and weight: in newspapers "a model with 7 billion parameters" means 7 billion knobs. Strictly, the weights are the numbers that something is multiplied with, and the biases are added. Both together are the parameters.`,
  );
  H.rows(
    s,
    [
      ['Model', 'a rule with adjustable numbers. Pixels go in, an answer comes out', X.T],
      ['Parameters', 'the adjustable numbers, our knobs. Most of them are weights: something is multiplied with them', X.T],
      ['Training', 'the search for numbers that fit the examples', X.S],
      ['Label', 'the right answer of an example', X.OK],
    ],
    0.6,
    1.4,
    12.13,
    0.98,
    0.14,
    2.6,
    { f1: 22, f2: 19 },
  );
  key(s, '“A model with 7 billion parameters” means: **a rule with 7 billion knobs.**', 5.95, 0.75, 19);

  s = D.slide(
    'Text left',
    'Between the examples it is good, outside it guesses',
    [
      'This camera has a wide-angle lens. Near the edge, one pixel shows more table.',
      'All examples came from the middle. There, a straight line fits.',
      'The learned rule goes on straight ahead. At the edge the hand arrives **51 mm** beside the cup.',
      'Nothing in the program says “I have never seen this”.',
    ],
    `OUTSIDE (2 min)
The teal area shows where the examples were: cups up to 3 pixels from the middle. The learned line is 11.2 mm per pixel. At 7.5 pixels the cup really stands 51 mm further than the line says.
Between known examples: interpolation. Outside: extrapolation. A learned rule gives an answer everywhere, and a wrong answer looks the same as a right one.
Ask for everyday examples: the growth of a child, continued to the age of 40.
Keep this picture in mind. In D0.6 the same thing happens with many numbers, where one cannot draw it any more.`,
  );
  await H.fig(s, P('topic1_outside'), 'Chart: the learned straight line fits the true curve where the examples were, and is 51 mm beside it at the edge', {
    key: 'A learned rule answers **every** question, also those for which it has no examples.',
    src: OWN,
  });

  // ═════════════════════════════ D0.2
  D.section('D0.2  Measuring a bad answer', 'D0.2');
  s = opener(
    'D0.2',
    'How do you measure a bad answer?',
    ['“Turn the knobs until it is good” needs a number for “good”. The choice of this number decides what is learned.'],
    'About 20 minutes',
    `TOPIC D0.2 (1 min)
The hand arrives 95 mm beside the middle. That is one answer. A rule gives many answers, some good, some bad. We need one number for all of them.`,
  );
  await D.fit(s, P('topic2_opener'), 7.5, 0.95, 5.3, 5.5, 'A hand stands 95 mm beside a red cup');

  s = D.slide(
    'Text left',
    'The error is the guess minus the right answer',
    [
      'We begin with a bad setting: 10 mm per pixel, 100 mm in the middle.',
      'For the cup in the middle the rule says 100 mm. The measured place is 160 mm.',
      '**Error** = guess − right answer = 100 − 160 = **−60 mm**.',
      'The sign tells the side. Minus: the hand arrives too far to the left.',
    ],
    `ERROR (2 min)
Let the class calculate one more: x = 3. Guess 10 x 3 + 100 = 130, right 220, error -90 mm.
All five errors: -12, -37, -60, -90, -101 mm. In the picture they are the orange lines between the rule and the points.
In lecture A6 (control) the error was "goal minus measured value". There the sign is the other way round. Here we use guess minus truth, as most books about learning do.`,
  );
  await H.fig(s, P('topic2_errors'), 'Chart: a line that is too low, five measured points above it, errors of -12, -37, -60, -90 and -101 mm', {
    key: 'Five examples, five errors. **How do we make one number out of them?**',
  });

  s = D.slide(
    'Text left',
    'The average error can be zero while the hand misses',
    [
      'Five tries: 30 mm too far right, 30 too far left, 20 right, 20 left, and one hit.',
      'The errors add up to zero. So their average is zero, although **four of five cups were missed**.',
      'Plus and minus must not cancel. Two ways: take the distance without the sign, or take the **square**.',
    ],
    `ZERO (2 min)
Ask first, before you show the lower part: "What is the average of these five errors?"
Without the sign: (30 + 30 + 20 + 20 + 0) / 5 = 20 mm.
Squares: (900 + 900 + 400 + 400 + 0) / 5 = 520 mm².
An average error with its sign is still useful for one thing: if it stays far from zero in many tries, something is shifted, for example the camera. Single errors can still have either sign: +100, -10 and -10 mm have the average +27 mm. Such a shift is called a bias in measurements, the same word as the second knob, with another meaning.`,
  );
  await H.fig(s, P('topic2_cancel'), 'Five arrows: +30, -30, +20, -20 and 0 mm; average with signs 0, average distance 20 mm, average square 520', { key: 'The training takes the **squares**. For people the average distance is easier to read: it is in mm.', fs: 17 });

  s = D.slide(
    'Text left',
    'The loss is one number for all examples',
    [
      'Square each error. Add the squares. Divide by the number of examples.',
      'The result is called the **loss L**. [[a|ŷ]] is a guess, [[k|y]] the right answer.',
      'The training has only one aim: **make the loss smaller**.',
      'Perfect guesses would give the loss 0.',
    ],
    `LOSS (4 min)
Do this one on the board, or let the class do it. It is the most important calculation of the topic.
Errors: -12, -37, -60, -90, -101. Squares: 144, 1,369, 3,600, 8,100, 10,201. Sum: 23,414. Divided by 5: 4,682.8. We print 4,683.
Exact name: mean squared error. The unit is mm². That is why a loss of 4,683 is hard to imagine. Its square root is 68 mm, a kind of typical error.
For other jobs there are other losses. For "cup, yes or no" see D0.G2. The word loss is always the same: one number that says how wrong the answers are.`,
  );
  H.formula(s, 'D0_eq_loss', null, 5.7, 1.35, 7.03, 1.15, { fs: 25 });
  D.table(
    s,
    [
      ['Guess', 'Right', 'Error', 'Square'],
      ['50', '62', '−12', '144'],
      ['80', '117', '−37', '1,369'],
      ['100', '160', '−60', '3,600'],
      ['130', '220', '−90', '8,100'],
      ['140', '241', '−101', '10,201'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [1.6, 1.6, 1.8, 2.03], fs: 17, rowH: 0.47, align: ['right', 'right', 'right', 'right'] },
  );
  D.card(s, 5.7, 5.7, 7.03, 0.9);
  D.txt(s, 'Sum 23,414, divided by 5: **the loss is 4,683**.', { x: 5.95, y: 5.7, w: 6.55, h: 0.9, fontSize: 20, valign: 'middle' });
  D.deeper(s, 'D0.G2', 'Where the loss comes from');

  s = D.slide(
    'Title only',
    'Predict first: which rule would you put into the robot?',
    null,
    `PREDICT (3 min)
Two rules were tested with five cups each. Let the class vote: A or B? Then ask which of the two has the smaller loss. Let them calculate.
Remind them of the hand: 10 mm of room on each side.
Do not resolve it here.`,
  );
  cards(
    s,
    [
      ['Rule A', ['is always 12 mm beside the middle.', 'Errors: 12, 12, 12, 12, 12'], X.S],
      ['Rule B', ['is right four times and once 50 mm beside.', 'Errors: 0, 0, 0, 0, 50'], X.T],
    ],
    1.4,
    2.5,
    { f1: 26, f2: 22, line: 1 },
  );
  key(s, 'The hand has **10 mm of room** on each side.', 4.15, 0.85, 20);
  key(s, 'Which rule would you take? And which one has the smaller **loss**?', 5.25, 1.1, 24);

  s = D.slide(
    'Text left',
    'Squares punish one large error harder than many small ones',
    [
      'Rule A has the smaller **loss**, but its hand never fits over a cup.',
      'With rule B it fits four times of five. The one large error makes the loss 500.',
      'The training follows the loss and nothing else. It would choose **A**.',
      'So always look at a second number that says what the robot really needs.',
    ],
    `SQUARES (3 min)
A: average distance 12, loss 144, fits 0 of 5 times. B: average distance 10, loss 500, fits 4 of 5 times.
Why not train directly for "how often does the hand fit"? Because this number jumps: turn a knob a little, and it usually does not change at all. The training needs a number that changes a little when a knob turns a little. D0.3 shows why.
So there are three numbers, and we use all of them today: the loss for the training, the average miss in millimetres for people, the share of cups over which the hand fits for the robot.
Is a large error really worse? For this hand, no: it does not fit, by little or by much. For a robot near a person, a large error can be much worse than many small ones. Then squares are a good choice.`,
  );
  await H.fig(s, P('topic2_squares'), 'Rule A: five small squares, loss 144, the hand fits 0 of 5 times. Rule B: one large square, loss 500, it fits 4 of 5 times', {
    key: 'The training needs the loss. **The robot needs the cup in its hand.**',
  });

  s = D.slide(
    'Text left',
    'One wrong label pulls the whole line',
    [
      'Somebody typed **41** instead of 241.',
      'With squares, this one point counts more than the other four. The line now gives 5 mm per pixel instead of 20.',
      'For the right answers the rule is then 53 mm beside, on average.',
    ],
    `ONE WRONG LABEL (2 min)
With the wrong label the smallest loss is at w = 5.2 and b = 120.
If you take distances instead of squares, the line hardly moves: 19.6 mm per pixel, 160 mm in the middle, 1.5 mm average miss. Large errors then pull with the same force as small ones.
Practical advice: after a training, sort the examples by their error and look at the worst ten pictures. Wrong labels are usually among them.
More about the choice between squares and distances: D0.G2.`,
  );
  await H.fig(s, P('topic2_outlier'), 'Chart: four points on a line and one far below; the line with the smallest loss is much too flat', { key: 'Sort the examples by their error, and look at the worst ten yourself. **Wrong labels are often among them.**', fs: 17, src: OWN });

  s = D.slide(
    'Text left',
    'Every setting of a knob has its loss',
    [
      'Leave the second knob at 160 mm. Turn only the first one, and write down the loss each time.',
      'Too flat and too steep are both bad. In between there is a **lowest point**.',
      'This picture has the form of a valley. Training means: walk down to its bottom.',
      'With two knobs it is a landscape. With 401 knobs one cannot draw it, but “down” still exists.',
    ],
    `VALLEY (3 min)
Values: at 10 and at 30 mm per pixel the loss is 1,083. At 20 it is 2.8. It is not zero, because the measured points do not lie exactly on a line.
Why not calculate the loss for all settings and take the best? For one knob that is easy. For two knobs with 100 settings each it is 10,000 calculations. For 401 knobs it is a product of 401 factors, each of them 100. That is impossible. So we need a way to go down without seeing the whole landscape.
For a straight line there is a formula that jumps to the bottom at once (D0.G1). For networks there is none.`,
  );
  await H.fig(s, P('topic2_valley'), 'Chart: the loss over the first knob is a valley with its lowest point at 20 mm per pixel', {
    key: 'Even in thick fog you can find the bottom of a valley: **feel where the ground goes down.**',
  });

  // ═════════════════════════════ D0.3
  D.section('D0.3  Changing the numbers', 'D0.3');
  s = opener(
    'D0.3',
    'Which number should change first?',
    ['All of them, a little, each in its own direction. Here is the calculation behind nearly every network.'],
    'About 27 minutes',
    `TOPIC D0.3 (1 min)
The picture shows the landscape from above, like a hiking map. Each ring is a line of equal loss. The orange way begins with a bad setting and arrives at the green point after about 60 steps. At the end of this topic the students can calculate the first step themselves.`,
  );
  await D.fit(s, P('topic3_opener'), 7.5, 0.95, 5.3, 5.5, 'Lines of equal loss seen from above, an orange way with many steps leads to the green lowest point');

  s = D.slide(
    'Text left',
    'Nudge one knob, and see what the loss does',
    [
      'Start: 10 mm per pixel, 100 mm. The loss is 4,683.',
      'Turn the **first** knob by 1. The loss falls by 205.',
      'Turn it back. Turn the **second** knob by 1. The loss falls by 119.',
      'Now we know two things: **which way** to turn, and **which knob** matters more.',
    ],
    `NUDGE (2 min)
This is how one would do it without any mathematics. Point out that the bars start at 4,300, so that the difference is visible.
Values: 4,682.8 at the start; 4,477.6 with w = 11; 4,563.8 with b = 101.
If the loss had grown, we would turn the knob the other way.`,
  );
  await H.fig(s, P('topic3_nudge'), 'Three bars: loss now 4,683, with the first knob plus one 4,478, with the second knob plus one 4,564', {
    key: 'Try each knob a little. **The change of the loss tells you what to do.**',
  });

  s = D.slide(
    'Text left',
    'The slope says which way, and how strongly',
    [
      '**Slope**: the change of the loss for each unit of the knob, measured with a **very small** nudge.',
      'At our start it is **−216**. The nudge by a whole unit gave −205, because the valley is curved.',
      '**Minus:** the loss falls when the knob goes up. So turn it up. **Plus:** turn it down.',
      '**Near the bottom** the slope gets small. At the bottom it is 0.',
    ],
    `SLOPE (3 min)
On a road, the slope is the metres you climb for each metre forward. Here it is the change of the loss for each unit of the knob.
Go through the points from left to right. At 12 mm per pixel the slope is -173: very steep, down to the right. At 16 it is -86, half as steep. At 20 it is zero. At 28 it is +173: now the way down leads to the left.
The green arrows always point to the bottom. They always point against the sign of the slope.
The two numbers -205 and -216: with a nudge of 1 one already moves along the curve, and there it is flatter. A nudge of 0.1 gives -21.5, that is -215 for each unit. A nudge of 0.01 gives -215.9 for each unit. The smaller the nudge, the closer to -216.
Mathematicians call the slope the derivative. Lecture A0 has more about slopes. For our lecture this slide is enough.`,
  );
  await H.fig(s, P('topic3_slope'), 'Chart: the valley of the loss with short lines that show the slope: -173, -86, 0 and +173; arrows point to the bottom', {
    key: 'Always go **against** the slope. Steep means: a large step helps.',
  });

  s = D.slide(
    'Title only',
    'All slopes together are the gradient',
    null,
    `GRADIENT (2 min)
With two knobs there are two slopes: -216 for w, -120 for b. Written as a list, they are the gradient.
The gradient points in the direction in which the loss grows fastest. The training goes the opposite way. (The same sentence stands in lecture D2 part 1.)
A picture for it: you stand on a slope in thick fog. You feel with your foot in which direction it goes up most steeply, and you go the opposite way.
Answer to the question of the topic: no knob goes first. All move at the same time, and the one with the steepest slope moves most.
In lecture C3 the word gradient was used for pictures: there it is the change of brightness from pixel to pixel. It is the same idea with other numbers.`,
  );
  D.table(
    s,
    [
      ['Knob', 'Slope at the start', 'What it says', 'So the training'],
      ['w, mm per pixel', '−216', 'loss falls when w grows, steeply', 'turns w up, a lot'],
      ['b, mm in the middle', '−120', 'loss falls when b grows', 'turns b up, about half as much'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 2.5, 3.63, 3.1], fs: 18, rowH: 0.8 },
  );
  D.card(s, 0.6, 4.1, 12.13, 1.25);
  D.txt(s, 'The list of all slopes, here **(−216, −120)**, is called the **gradient**. A network with 401 knobs has a gradient with 401 slopes.', { x: 0.9, y: 4.1, w: 11.5, h: 1.25, fontSize: 21, valign: 'middle' });
  key(s, 'No knob goes first. **All change at the same time**, and the one with the steepest slope changes most.', 5.6, 1.0, 20);

  s = D.slide(
    'Title only',
    'The five errors give both slopes',
    null,
    `WHERE THE SLOPES COME FROM (3 min)
No nudging is needed: two multiplications for each example are enough.
First thought, for one example: if the guess goes up by a very small d, the square goes from e² to (e + d)² = e² + 2 e d + d². The last part is tiny when d is tiny. So the slope of the square is 2 x error for each unit of the guess.
It is a slope, so it holds for a tiny change. With a whole millimetre the first example gives (-11)² - (-12)² = -23 and not -24.
Second thought: what does a knob do to the guess? One unit more of b lifts every guess by 1. One unit more of w lifts the guess by x, because the rule multiplies w with x.
So the slope of one example is 2 x error for b, and 2 x error x x for w.
Let the class fill in the last line together: 2 x (-101) = -202, and -202 x 4 = -808.
Sums: -24 - 74 - 120 - 180 - 202 = -600, divided by 5 = -120. 120 + 148 + 0 - 540 - 808 = -1,080, divided by 5 = -216.
Mathematicians call these two steps the chain rule. D0.G4 uses it for a whole network.`,
  );
  cards(
    s,
    [
      ['The guess goes up a very little', ['For each unit, the square changes by **2 × error**. This is its slope.'], X.INK],
      ['What does b do?', ['For each unit, the guess goes up by 1. Slope: **2 × error**'], X.T],
      ['What does w do?', ['For each unit, the guess goes up by x. Slope: **2 × error × x**'], X.T],
    ],
    1.35,
    1.7,
    { f1: 19, f2: 17 },
  );
  D.table(
    s,
    [
      ['Pixels x', 'Error', 'For b: 2 × error', 'For w: 2 × error × x'],
      ['−5', '−12', '−24', '120'],
      ['−2', '−37', '−74', '148'],
      ['0', '−60', '−120', '0'],
      ['3', '−90', '−180', '−540'],
      ['4', '−101', '−202', '−808'],
    ],
    { x: 0.6, y: 3.2, w: 12.13, colW: [2.2, 2.2, 3.6, 4.13], fs: 17, rowH: 0.42, align: ['right', 'right', 'right', 'right'] },
  );
  key(s, 'The **average** of each column is the slope: **−120** for b, **−216** for w.', 5.95, 0.75, 20);

  s = D.slide(
    'Text left',
    'One step: weight minus learning rate times slope',
    [
      '**η** (eta) is the **learning rate**, a small number that you choose. Here it is 0.04.',
      'First knob: 10 − 0.04 × (−216) = **18.64**',
      'Second knob: 100 − 0.04 × (−120) = **104.8**',
      'The loss falls from 4,683 to **3,070**. That was one step.',
    ],
    `ONE STEP (4 min)
Let everybody calculate both lines on paper. Minus times minus is plus, so both knobs grow.
Look at the picture: the line got steeper, but it is still far too low. One step is not enough.
This line of calculation is the one that the student writes in the exercise. It is the same for our two knobs and for a network with billions of them.`,
  );
  H.formula(s, 'D0_eq_step', 'new weight = old weight − learning rate × slope', 5.7, 1.35, 7.03, 1.15, { fs: 26, split: 4.1, size: 16 });
  D.img(s, P('topic3_step'), 5.7, 2.65, 7.03, (7.03 * 560) / 1240, 'Chart: the line before and after one step; it is steeper, but still below the points');
  D.card(s, 5.7, 5.95, 7.03, 0.7);
  D.txt(s, 'The line is steeper now, and still much too low. **So we repeat it.**', { x: 5.95, y: 5.95, w: 6.55, h: 0.7, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Sixty steps later the line fits',
    [
      'On the left you see the landscape of the loss from above. The orange way is the setting of the two knobs.',
      'On the right the same setting as a line.',
      'The first steps are long, because the ground is steep. Then the steps get shorter by themselves.',
      'This way of learning is called **gradient descent**: step by step against the slope.',
    ],
    `SIXTY STEPS (2 min)
Loss: 4,683 at the start, 3,070 after 1 step, 682 after 10, 131 after 20, 7.4 after 40, 3.0 after 60. The lowest possible value is 2.8.
Why does the way have a corner? The landscape is much steeper in the direction of w than of b. So w arrives after three or four steps, and b needs many small ones. This difference costs most of the time in real trainings, too. D0.G3 shows what one does about it.`,
  );
  await H.fig(s, M('topic3_way_down'), 'Animation: on the map of the loss a point walks to the lowest place; beside it the line moves until it goes through the five points', {
    key: 'The program never sees the whole landscape. **It calculates the slope at one place, and takes a step.**',
  });
  D.deeper(s, 'D0.G3', 'Gradient descent');

  s = D.slide(
    'Title only',
    'Predict first: how long should a step be?',
    null,
    `PREDICT (2 min)
The learning rate 0.04 needed about 50 steps until the loss was below 4. Now we take the same start and change only the learning rate.
Let the class vote for each line. Many expect that larger is always faster.`,
  );
  D.txt(s, 'With the learning rate 0.04, about 50 steps were enough. Only the learning rate changes now. What happens?', { x: 0.6, y: 1.35, w: 12.13, h: 0.8, fontSize: 20 });
  D.table(
    s,
    [
      ['Learning rate', 'A', 'B', 'C'],
      ['ten times smaller: 0.004', 'arrives as fast', 'needs about ten times as many steps', 'never arrives'],
      ['2.5 times larger: 0.1', 'needs only 20 steps', 'also needs about 50 steps', 'never arrives'],
    ],
    { x: 0.6, y: 2.4, w: 12.13, colW: [3.4, 2.7, 3.53, 2.5], fs: 19, rowH: 0.9 },
  );
  key(s, 'Choose A, B or C for each line, and write it down.', 5.5, 0.9, 21);

  s = D.slide(
    'Text left',
    'Too small is slow, too large never arrives',
    [
      '**0.004** needs 499 steps instead of 49. Every step is right, but tiny.',
      '**0.1** lowers the loss for two steps. But the first knob jumps over the bottom, further each time. Then the loss grows without end.',
      'There is no formula for the best learning rate of a network. People try several.',
    ],
    `LEARNING RATE (3 min)
Answers: B and C.
With 0.1 the loss goes 4,683, 3,760, 3,433, 3,578, and from there on up. In the first steps the second knob still improves. At the same time the first knob is further from the bottom after each step, and soon it decides. If you stop looking too early, you think it works.
For this landscape one can calculate the limit: 0.0926 (D0.G3). For a network there is no such calculation.
How to choose in practice: try 0.1, 0.01, 0.001 and 0.0001 for a short time. Take the largest one with which the loss falls without large jumps. Experiment 3 of the exercise does this.
Many programs make the learning rate smaller during the training: long steps at the beginning, short ones at the end.`,
  );
  await H.fig(s, P('topic3_rates'), 'Chart: the loss over 60 steps for three learning rates: 0.004 falls slowly, 0.04 arrives, 0.1 grows', {
    key: 'If the loss **grows** in a training, first make the learning rate smaller.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'One picture, one batch, one round',
    [
      'For the exact slope we would need all examples before each step. That is slow.',
      'A few examples give a rough slope that is good enough. These few are a **batch**.',
      'When every example was used once, one **round** is over. Books call it an **epoch**.',
      'Our exercise takes one step after **each picture**: 400 steps in one round.',
    ],
    `BATCH AND ROUND (3 min)
Count with the class: 400 pictures in batches of 16 are 25 steps in one round. In 100 rounds: 2,500 steps.
The slope from a few examples points a little into the wrong direction each time. On average it is right. The way down becomes a zigzag. This is called stochastic gradient descent, SGD. Stochastic means: with chance.
The idea is old. Robbins and Monro showed in 1951 that many small, noisy corrections arrive at the right value if the steps get smaller in a suitable way.
Large networks use batches also because a graphics processor can calculate many examples at the same time.
Lecture D3 uses the same word: the batch size is the number of examples the training looks at before it changes the parameters once.`,
  );
  await H.fig(s, P('topic3_batch'), 'Three fields with 400 squares: one picture per step gives 400 steps in one round, a batch of 16 gives 25, all pictures give 1', {
    key: 'A batch gives a **rough direction** for a small price. Most networks are trained this way.',
    src: `Idea of steps from few examples: ${D.cite('robbins1951')}`,
  });

  s = D.slide(
    'Text left',
    'The whole training fits on one slide',
    [
      'This program learns the two knobs from the five examples.',
      'Lines 5 to 9 collect the slopes. Lines 10 and 11 take the step.',
      'After 100 steps it prints **20.0 and 160.0**.',
      'Nowhere does it say “20 mm per pixel”. The number comes out of the examples.',
    ],
    `THE PROGRAM (2 min)
Type it in and run it, if there is a projector and time. It needs no extra package.
Line 7: guess minus truth. Lines 8 and 9: the slope is two times the average of error times input. For b the input is 1.
Let the students change the start values to 50 and 0: the result is the same, because this landscape has only one lowest point.
Then change 0.04 to 0.1 and look at the numbers.
The training loop of a large network has the same three parts: guess, slopes, step.`,
  );
  D.code(
    s,
    `xs = [-5, -2, 0, 3, 4]           # pixels
ys = [62, 117, 160, 220, 241]    # measured mm
w, b = 10, 100                   # two knobs
for step in range(100):
    slope_w = slope_b = 0
    for x, y in zip(xs, ys):
        error = w * x + b - y
        slope_w += 2 * error * x / 5
        slope_b += 2 * error / 5
    w = w - 0.04 * slope_w
    b = b - 0.04 * slope_b
print(round(w, 1), round(b, 1))`,
    5.7,
    1.35,
    7.03,
    4.4,
    15,
  );
  D.card(s, 5.7, 5.9, 7.03, 0.75);
  D.txt(s, 'Guess, collect the slopes, take a step. **These three parts are the training.**', { x: 5.95, y: 5.9, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });

  // ═════════════════════════════ D0.4
  D.section('D0.4  Neurons and networks', 'D0.4');
  s = opener(
    'D0.4',
    'What does a neuron do?',
    ['It multiplies, adds and bends. Primary school mathematics, repeated very often.'],
    'About 27 minutes',
    `TOPIC D0.4 (1 min)
So far the rule was a straight line. Now we build a part from which one can put together almost any shape. It is called a neuron. Four numbers come in, one goes out.`,
  );
  await D.fit(s, P('topic4_opener'), 7.5, 0.95, 5.3, 5.5, 'Four numbers go over orange and violet lines into a neuron, one number comes out');

  s = D.slide(
    'Text left',
    'A neuron multiplies, adds and bends',
    [
      'Each number that arrives is multiplied by the **weight** of its line.',
      'All products are added, and the **bias** is added, too.',
      'If the sum is below zero, the output is 0. Else it is the sum. This is **the bend**.',
      'Weights and bias are learned. The bend is fixed.',
    ],
    `NEURON (4 min)
Calculate with the class: 0.8 x 2 = 1.6. 0.5 x (-1) = -0.5. 0.2 x 0.5 = 0.1. Together 1.2. With the bias -0.3 we get 0.9. It is above zero, so the output is 0.9.
Second round, on the board: the first number is 0.2 instead of 0.8. Then 0.4 - 0.5 + 0.1 - 0.3 = -0.3. Below zero, so the output is 0. The neuron is silent.
The bias says how much must come together before the neuron answers.
A positive weight (orange) means: more of this number, more output. A negative weight (violet): more of it, less output. These colours stay the same in all pictures.
The bend has the name ReLU (rectified linear unit). Older networks used a soft S-curve instead. Glorot and others compared them in 2011: in their experiments the simple bend did as well or better.
Lecture D4 (part 1) uses the same neuron and asks how a chip calculates it.`,
  );
  await H.fig(s, P('topic4_neuron'), 'A neuron: 0.8 times 2, 0.5 times -1, 0.2 times 0.5, bias -0.3; the sum 0.9 goes through the bend and stays 0.9', {});
  H.formula(s, 'D0_eq_neuron', null, 5.7, 5.25, 7.03, 0.95, { fs: 21 });
  D.txt(s, 'x: inputs. w: weights. b: bias. h: output. max: the larger one of 0 and the sum.', { x: 5.7, y: 6.22, w: 7.03, h: 0.32, fontSize: 14 });
  src(s, `The simple bend in deep networks: ${D.cite('glorot2011')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'With two weights, a neuron finds an edge',
    [
      'This neuron looks at two neighbouring pixels. Its weights are **−1 and +1**, its bias is −0.1.',
      'On the empty table both pixels are equal. They cancel, and the output is 0.',
      'Where the red begins, the right pixel is larger. The output is **0.25**.',
      'The bias makes it silent for small differences, for example noise.',
    ],
    `EDGE (3 min)
Move over the row with the class. Table: 0.45 - 0.45 - 0.1 = -0.1, the bend makes it 0. Left edge of the cup: 0.80 - 0.45 - 0.1 = 0.25. Inside the cup: 0. Right edge: 0.45 - 0.80 - 0.1 = -0.45, so 0. This neuron finds left edges only.
Question: which weights find the right edge? +1 and -1.
Here we have chosen the weights by hand, to show what a neuron can do. In a network the training finds them.
Lecture C3 (part 1) uses the same idea on whole photos: right neighbour minus left neighbour.`,
  );
  await H.fig(s, M('topic4_edge'), 'Animation: a window of two pixels moves over the row; the output is 0.25 at the left edge of the cup and 0 everywhere else', {
    key: 'A neuron answers strongly to **one pattern**. Its weights say which one.',
  });

  s = D.slide(
    'Text left',
    'Without the bend, many neurons are one straight line',
    [
      '**Left:** two neurons without a bend. Each one is a straight line. Their sum is a straight line again.',
      'So a thousand of them can do no more than one.',
      '**Right:** the same two neurons with the bend. Their sum has a **corner**.',
      'A robot needs corners: the way to a cup is not a straight line of the pixel values.',
    ],
    `THE BEND (3 min)
Ask first: "What do you get when you add two straight lines?" Let somebody draw it.
Left: the two lines go in opposite directions and cancel to a flat line. With other weights the sum would be another straight line, but never anything else.
Right: below zero each neuron is silent. So on the left side only one neuron works, on the right side only the other. The sum is a V.
This small bend is the whole difference between a very long straight-line rule and a network.`,
  );
  await H.fig(s, P('topic4_straight'), 'Left: two straight lines, their sum is flat. Right: two bent lines, their sum is a V', {
    key: 'Straight plus straight stays straight. **The bend makes new shapes possible.**',
  });

  s = D.slide(
    'Text left',
    'More neurons, more corners',
    [
      'The wide-angle camera again. No straight line fits it. The best one misses by 7.7 mm on average.',
      'Four neurons put corners into the line. Sixteen follow the curve.',
      'With enough neurons, one layer can come **as close as you like** to any curve without jumps, on a limited range.',
    ],
    `CORNERS (3 min)
Average miss, middle one of 30 trainings: straight line 7.7 mm; 4 neurons 5.4 mm (1.7 to 7.7); 8 neurons 1.7 mm (0.6 to 7.7); 16 neurons 0.9 mm (0.3 to 1.7).
So with 4 neurons some starts found a very good curve and others did not get better than the line.
The sentence with "as close as you like" is a proved theorem (universal approximation, 1989). It says that good weights exist for every continuous curve on a limited range. It says nothing about finding them and nothing about places without examples. The textbook by Goodfellow, Bengio and Courville explains it in chapter 6.`,
  );
  await H.fig(s, P('topic4_corners'), 'Three charts: a straight line, 4 neurons and 16 neurons follow the curve of a wide-angle camera, with 7.7, 5.4 and 0.9 mm average miss', {
    key: 'Weights that fit **exist**. The training must still find them.',
    src: `${OWN} Theorem: ${D.cite('goodfellow2016')}, chapter 6.`,
  });

  s = D.slide(
    'Text left',
    'Layers of neurons make a network',
    [
      'Neurons that work side by side are a **layer**. The output of one layer is the input of the next.',
      'Several layers together are a **neural network**: a long calculation with many adjustable numbers.',
      'Ours has 48 numbers at the entrance, one layer of 8 neurons, and one sum at the exit.',
      '**“Deep” learning** means: many layers.',
    ],
    `NETWORK (3 min)
Count the knobs together: 48 x 8 = 384 weights, 8 biases, 8 weights to the exit, 1 bias at the exit. Together 401.
The picture shows a trained network. Orange lines are plus, violet lines are minus, thick lines are strong.
The weights of a layer are written as a table of numbers, with one line for each neuron. Mathematicians call such a table a matrix. "Multiply by a matrix" means: every neuron multiplies and adds. Lecture A0 has more about it.
Why several layers? The second layer can combine the patterns that the first one has found. In networks for photos, early layers answer to edges and colours, later ones to larger patterns (lecture C3 part 1).`,
  );
  await H.fig(s, P('topic4_network'), 'A network with 48 inputs, 8 neurons and one output, drawn with all its weights', {
    key: '48 × 8 weights + 8 biases + 8 weights + 1 bias = **401 numbers**',
  });

  s = D.slide(
    'Title only',
    'With 401 numbers, nudging one after the other is too slow',
    null,
    `401 NUMBERS (2 min)
The network of the slide before has 401 knobs. To nudge each one, the program calculates the loss 402 times: once as it is, and once for each knob.
One calculation of the answer costs 392 multiplications: 48 x 8 for the neurons, 8 for the answer. We count only the multiplications in the network. Additions, the loss and the step come on top. So 402 x 392 = 157,584 multiplications for one picture and one step.
With the way of the next slide it is 392 for the answer and 400 for all slopes together, that is 792. The 400 are: 8 for the slopes of the neurons, 384 for their weights, 8 for the weights to the answer.
The nudge gives the slope only roughly, as we saw. The way back gives it exactly.
For a network with 7 billion knobs the nudging would need 7 billion runs for each step.`,
  );
  H.big(s, 0.6, 1.4, 5.95, '157,584 multiplications', 'nudge each of the 401 knobs, for one picture', X.A, 1.4);
  H.big(s, 6.78, 1.4, 5.95, '792 multiplications', 'go back through the network once, for one picture', X.OK, 1.4);
  D.table(
    s,
    [
      ['What is calculated', 'Nudge each knob', 'Go back once'],
      ['The answer', '402 times', 'once'],
      ['All 401 slopes', 'from the 402 answers', 'in one way back, about as long as the way forward'],
    ],
    { x: 0.6, y: 3.05, w: 12.13, colW: [3.2, 3.6, 5.33], fs: 18, rowH: 0.75 },
  );
  key(s, 'The second way gives the **exact slopes** with about 1/200 of the multiplications. The next slide shows the idea.', 5.6, 0.95, 19);

  s = D.slide(
    'Text left',
    'Go back through the network, layer by layer',
    [
      '**Forwards:** the numbers run through the network, and a guess comes out.',
      '**Backwards:** we start with the slope at the answer, 2 × error. Each line multiplies it by its **weight**, with the sign. A silent neuron passes nothing on.',
      '**Then** every number changes a little against its slope.',
      'This is called **backpropagation**. It calculates the slopes of all weights in one way back.',
    ],
    `BACKPROPAGATION (2 min)
The name says it: propagate back. What runs back is a slope for each neuron: how much does the loss change if the output of this neuron changes a little? If several lines come back to one neuron, their slopes are added. From the slope of a neuron one gets the slopes of its weights: multiply by the number that came in through the line, as with 2 x error x x before.
Books often say "the error goes back". That is the short form. The step itself is the one that we know.
Rumelhart, Hinton and Williams made it known in 1986 with a short article in Nature. The mathematics behind it, the chain rule, is much older, and others had used the idea before.
Today no student writes this by hand. Program libraries such as PyTorch do it for every network.
The animation shows one real step of a small network. The third neuron is silent: its sum is below zero, so it gives 0, it passes no slope back, and its weights stay as they are. The changes are drawn 4 times larger than they are, otherwise nobody would see them. After this one step the guess is 178 mm instead of 130. The biases change, too; they are not drawn.
Whoever wants to calculate it once with a small network: D0.G4. It takes about ten minutes.`,
  );
  await H.fig(s, M('topic3_back'), 'Animation of one step: numbers run from left to right through a small network, the guess is 130 mm, right is 220 mm; slopes run back from the answer, but not through a silent neuron; then the weights change a little, and the new guess is 178 mm', {
    key: 'The way back costs about as much as the way forward, **for any number of weights**.',
    src: `${D.cite('rumelhart1986')} made the method known.`,
  });
  D.deeper(s, 'D0.G4', 'Calculate it by hand');

  s = D.slide(
    'Text left',
    'Another random start gives another result',
    [
      'The numbers of a network begin with **random** values. So each training takes another way down.',
      'We trained the same network 300 times. Most results lie between 5 and 15 mm. Two starts learned nothing.',
      'Therefore we repeat every experiment with **30 starts** and print the middle result, with the best and the worst.',
    ],
    `STARTS (2 min)
Same recipe, same number of examples, only the random numbers differ: the first weights, the examples and their order. Median 8.0 mm, half of the trainings between 7.2 and 9.7 mm. 15 of 300 are worse than 15 mm, 2 of them at 49 mm.
Why random at all? If all neurons began with the same numbers, they would all get the same slopes and stay equal for ever. Eight neurons would do the work of one.
How to read our numbers from here on: "8 mm (6 to 49)" means the middle one of 30 trainings, and in brackets the lowest and the highest.
The two starts that learned nothing: all 8 neurons became silent for every picture, so the answer is always the same number. The exercise shows it, too, if you try enough starts.
For the statistics of such comparisons see lectures C2 (part 2) and D2 (part 1).`,
  );
  await H.fig(s, P('topic3_starts'), 'Chart: 300 dots, one for each training; most between 5 and 15 mm, two at 49 mm', {
    key: '**One training proves little.** Ask for many starts, and for the spread.',
    src: 'Own runs: four colours, 8 neurons, 400 pictures, 100 rounds.',
  });

  s = D.slide(
    'Title only',
    'It is called a neuron, but it is no nerve cell',
    null,
    `NO NERVE CELL (2 min)
The name comes from 1943. McCulloch and Pitts described nerve cells as small switches in a logical calculation.
A nerve cell sends short electrical pulses. How brains learn is still a subject of research. Our neuron is one line of a program.
Rumelhart, Hinton and Williams wrote in 1986 about backpropagation that it is, in its present form, not a plausible model of learning in brains.
Words such as "it sees", "it knows" and "it has understood" are short forms. In this lecture they mean: the calculation gives a good answer for these pictures.`,
  );
  cards(
    s,
    [
      ['A nerve cell', ['is alive.', 'sends short pulses, and their timing matters.', 'learns in ways that are not fully understood (December 2026).'], X.S],
      ['A neuron in a network', ['is one line of a program.', 'gives out one number.', 'changes when the training program changes its weights.'], X.T],
    ],
    1.4,
    3.0,
    { f1: 24, f2: 20, line: 1 },
  );
  key(s, 'If somebody says “the network understands cups”, ask: **for which pictures does it give the right answer?**', 4.7, 1.1, 21);
  src(s, `The authors of backpropagation said it themselves: “not a plausible model of learning in brains” (${D.cite('rumelhart1986')}).`, 0.6, 6.1);

  s = D.slide(
    'Text left',
    'Most of the ideas are older than your computer',
    [
      'The neuron, learning from errors and the way back through the layers were known by **1986**.',
      'What came later: more examples, faster chips, and better ways to connect the neurons.',
      'In 2012, networks with 60 million numbers each, trained on more than a million photos, won a contest in recognising pictures by a wide margin.',
    ],
    `HISTORY (2 min)
1943 McCulloch and Pitts: nets of neurons described with logic.
1958 Rosenblatt: the perceptron, a model that learns.
1986 Rumelhart, Hinton, Williams: errors go back through the layers.
1998 LeCun and others: convolutional networks read handwritten digits. The same filter is used at all places (D0.5).
2012 Krizhevsky, Sutskever, Hinton: deep networks for photos, trained on graphics processors. The winning entry took the average of seven such networks. The right name was missing among their five best guesses for 15.3% of the photos, against 26.2% for the second-best entry. One network alone had 18.2%.
2017 Vaswani and others: the transformer, built on attention (D0.G6, lecture D3).
The list is short and leaves out many people. It shows only the steps that we use in this lecture.`,
  );
  await H.fig(s, P('topic4_history'), 'Time line: 1943 neurons as logic, 1958 perceptron, 1986 errors go back, 1998 one filter for all places, 2012 60 million numbers, 2017 transformers', {});
  D.card(s, 5.7, 4.55, 7.03, 1.45);
  D.txt(s, 'The ideas are old. New are the amounts: **examples, chips, and the size of the networks**.', { x: 5.95, y: 4.55, w: 6.55, h: 1.45, fontSize: 18, valign: 'middle' });
  D.txt(s, H.cites('mcculloch1943', 'rosenblatt1958', 'rumelhart1986', 'lecun1998', 'krizhevsky2017', 'vaswani2017'), { x: 5.7, y: 6.15, w: 7.03, h: 0.45, fontSize: 10.5, color: X.G });

  // ═════════════════════════════ D0.5
  D.section('D0.5  From pixels to a decision', 'D0.5');
  s = opener(
    'D0.5',
    'How does a row of pixels become a decision?',
    ['Now the rule gets the real picture: 48 numbers go in, and at the end a hand moves.'],
    'About 34 minutes',
    `TOPIC D0.5 (1 min)
Until now somebody told the rule how many pixels the cup is beside the middle. That was cheating. Now it gets the raw pixels and has to find out alone what matters.
The lines in the picture are real: they are the weights that our program has learned.`,
  );
  await D.fit(s, P('topic5_opener'), 7.5, 0.95, 5.3, 5.5, 'A row of 16 pixels, lines in orange and violet lead to one number in mm, below the hand above the cup');

  s = D.slide(
    'Text left',
    'For the program, a picture is a list of numbers',
    [
      'Each pixel has three numbers: how much **red**, **green** and **blue** light it got. 0 is dark, 1 is bright.',
      '16 pixels × 3 colours = **48 numbers**.',
      'The program does not know that number 9 and number 10 are neighbours, or that number 9 and number 25 belong to the same pixel.',
    ],
    `48 NUMBERS (2 min)
Compare the columns: over the cup the red value rises from 0.45 to 0.80, green and blue fall. This is all that "red cup" means in numbers.
Number 9 and number 25: the list has first all red values (1 to 16), then all green ones (17 to 32), then all blue ones. The ninth pixel has the numbers 9, 25 and 41.
In the pictures of our exercise the light, the colour of the cup and the noise are a little different each time. The table keeps its colour, but light and noise change its values, too. This drawing shows the pure colours.
A photo with 640 x 480 pixels is a list of 921,600 numbers.`,
  );
  await H.fig(s, P('topic5_48_numbers'), 'The 16 pixels with their red, green and blue values, written below as one list of 48 numbers', { key: 'The order of the list is always the same: **number 9 is the red value of the ninth pixel**.' });

  s = D.slide(
    'Text left',
    'First try: one single sum with 48 weights',
    [
      'No layer of neurons yet: every number gets **one weight**, all products are added, plus one bias. The answer is the place in mm.',
      'At the start all 48 weights are 0. The hand always goes to the middle of the table.',
      'After each picture every weight changes a little.',
    ],
    `ONE SUM (3 min)
Let the animation run and say what the colours mean: orange is plus, moves the hand to the right. Violet is minus, moves it to the left. White is zero.
The training has 400 pictures of red cups. The animation shows the weights after 10 and 200 pictures and after more rounds.
Average miss on new pictures: 50 mm at the start, 6 mm after 100 rounds.
This is experiment 1 of the exercise as delivered (one sum, NEURONS = 0, random start 1). You can look at each number there.`,
  );
  await H.fig(s, M('topic5_weights'), 'Animation: 48 squares, one for each weight, change from white to orange and violet while the hand comes closer to the cup', {
    key: 'Watch the colours: from 48 zeros a pattern grows. **No person has programmed it.**',
    src: 'Experiment 1 of the exercise: 400 pictures of red cups, random start 1.',
  });

  s = D.slide(
    'Text left',
    'The training has built a ruler',
    [
      'Look at the first line, the weights for **red**. On the left most are minus, on the right most are plus.',
      'Red light on the left moves the answer to the left. Red light on the right moves it to the right.',
      'Green and blue have mostly the opposite signs, because a red cup makes them **darker**.',
      'So the 48 weights work like a ruler that lies along the table.',
    ],
    `RULER (3 min)
The unit: mm of answer for one full unit of brightness (from 0 to 1). A weight of 41 at pixel 14: a cup there raises the red value by 0.35, which moves the answer 14 mm to the right.
The signs are a pattern with exceptions: the red weight of pixel 8 is +9, the one of pixel 16 is -2.
Why is it not a perfect ruler with even steps? The cup is always four pixels wide, so neighbouring weights share the work, and many combinations give nearly the same answers. The training has no reason to prefer a tidy one.
First and last pixel: the middle of the cup was always between 60 and 260 mm, so the cup never covered them. Their weights stayed small. Remember this for D0.6.
These are the weights of experiment 1 of the exercise, random start 1. Another start gives other numbers and the same pattern: mostly minus on the left, mostly plus on the right for red.
In the exercise the squares show the numbers inside the program. It counts in units of 100 mm, so its weights are 100 times smaller: 0.41 instead of 41.`,
  );
  await H.fig(s, P('topic5_ruler'), 'Table of the 48 learned weights: for red mostly minus on the left and mostly plus on the right, for green and blue the other way round', {
    key: 'The training was not told to build a ruler. **A ruler makes the loss small.**',
    src: 'Experiment 1 of the exercise, random start 1.',
  });

  s = D.slide(
    'Text left',
    'Add it up: one cup, one answer',
    [
      'An empty table gives 154 mm, near the middle.',
      'The cup raises the red values. Together this adds 24 mm.',
      'It makes green and blue darker, on the right side. This adds 13 and 17 mm.',
      '154 + 24 + 13 + 17 = **208 mm**. The cup stands at 210 mm.',
    ],
    `ADD (2 min)
That is the whole calculation: 48 products and one sum. No step in it says "cup" or "red".
The parts are rounded, and the cup was drawn without noise. It is the network of the slide before. 154 is what the bias and the 48 products give for the empty table. In the exercise you find the same numbers: run experiment 1, drag the red cup to 210 mm, and read the text below the squares. It shows the sum in two orders. The first one starts from the middle of the table (160, bias -1, all products +49), the second one is the order of this slide.
Ask: "What would this rule do with a blue cup?" That is the next slide.`,
  );
  await H.fig(s, P('topic5_sum'), 'The hand fits over the red cup at 210 mm; bars show empty table 154, red plus 24, green plus 13, blue plus 17, answer 208 mm', { key: '48 products and one sum. **No step says “cup” or “red”.**', src: 'Experiment 1 of the exercise, random start 1.' });

  s = D.slide(
    'Text left',
    'Predict first: the first blue cup',
    [
      'This rule was trained with 400 pictures of **red** cups. On new red cups it is 6 mm beside the middle.',
      'Now a **blue** cup stands at 220 mm. Everything else is as before.',
      '**A:** far on the other side',
      '**B:** near the middle of the table',
      '**C:** at the cup, or close to it',
    ],
    `PREDICT (2 min)
Let everybody write down a letter and a reason. Then vote.
Hint for those who want to calculate: what does a blue cup do to the red values, and what to the blue ones? Look back at the ruler.`,
  );
  await H.fig(s, P('topic5_blue_question'), 'A blue cup at 220 mm; three dashed lines show the possible places A at 100, B at 160 and C at 220 mm', { key: 'Write down A, B or C, **and your reason**.' });

  s = D.slide(
    'Text left',
    'The hand goes to the wrong side',
    [
      'A blue cup changes the numbers **the other way round**: red goes down, blue goes up.',
      'So the ruler works backwards. The cup stands on the right, the hand goes to the left.',
      'On average the miss is **81 mm**. For red cups it was 6 mm.',
      'The rule never learned “cup”. It learned “where is it redder than usual?”.',
    ],
    `BLUE (3 min)
Answer: A. In this example the hand goes to 105 mm instead of 220, 115 mm beside. It is the same network as on the three slides before.
Over 30 trainings the blue cups are missed by 81 mm on average (76 to 85). The hand still fits over about 7 of 100 blue cups: those that stand near the middle of the table, where left and right are the same.
In the picture no finger touches the cup. The hand is so far away that both fingers come down beside it.
Many people expect "it does not find the cup and stays in the middle". A learned rule does not know "not found". It adds up, whatever comes.
"It learned" is a short form. Exactly: with these weights the sum follows the red values.
This is a small case of what the last topic calls a shortcut.`,
  );
  await H.fig(s, P('topic5_blue'), 'The hand arrives at 105 mm, the blue cup stands at 220 mm; under a blue cup red goes down and blue goes up', { key: 'The rule works exactly as trained. **All its examples were red.**', src: 'Picture: random start 1. Averages: 30 random starts.' });

  s = D.slide(
    'Text left',
    'Four colours: one sum fails, eight neurons do better',
    [
      'We train again, now with red, blue, white and black cups.',
      '**One sum** is not enough. We calculated the best one for 20,000 pictures: it still misses by 26 mm on average.',
      '**Eight neurons** do better: some answer to bright cups, others to dark ones. The bend keeps them silent for the rest.',
      'Now the hand fits over 68 of 100 cups, instead of 30.',
    ],
    `FOUR COLOURS (3 min)
Average miss of one sum, by colour: red 14, blue 12, white 43, black 56 mm. With 8 neurons: 8, 8, 9, 8 mm.
All colours together: one sum 28 mm (26 to 35), 8 neurons 8 mm (6 to 49), 30 random starts. The 49 is the start in which all neurons became silent. With 16 neurons none of 100 starts failed like that.
Is it the fault of the training? No. We took 20,000 pictures and calculated the sum with the smallest average miss: 26.1 mm. A second calculation proves that no single sum can be better on these pictures. On our 200 test pictures this sum misses by 23 mm. (The sum with the smallest squares, D0.G1, gives 28 and 25 mm. "Best" always depends on what you measure.)
Why? A red cup raises only the red values, a blue cup only the blue ones, a white cup raises all three, a black cup lowers all three. The same 48 weights must give the right place for each of these changes, also with other light and with the noise of the camera.
What about a colour that was never shown? A green cup: 72 mm with 8 neurons (50 to 115). More variety in the examples helps only for what is in the examples.
Is 68 of 100 good? No. With 16 neurons the average miss falls from 8.1 to 6.7 mm (100 starts each). The exercise lets you try up to 16 neurons and 800 pictures.`,
  );
  await H.fig(s, P('topic5_colours'), 'Bars for red, blue, white and black cups: one sum misses by 14, 12, 43 and 56 mm, eight neurons by 8, 8, 9 and 8 mm', { key: 'Now it depends on the picture **which neurons answer**. One sum cannot do that.', src: RUNS });

  s = D.slide(
    'Text left',
    'Each neuron answers to a pattern that the training has found',
    [
      'Each line shows one neuron. Strong violet: it answers strongly when the cup stands there.',
      'One neuron answers to dark and blue cups on the left, another one mainly to red cups on the left.',
      'Such a pattern that helps with the answer is called a **feature**.',
    ],
    `FEATURES (3 min)
The picture belongs to one training: experiment 2 of the exercise with 8 neurons, start number 1. In another start other patterns appear, with other numbers. "Neuron 5 is the red neuron" is true only for this one network.
Two of the eight neurons give 0 for all these pictures. They do no work here. That happens often with this kind of bend.
Do not expect a tidy division of labour. Neuron 6 answers to white cups near the middle and, more weakly, to blue ones on the left. The network has only one reason to choose a pattern: the loss got smaller.
Older programs worked with features that people had designed, for example edges and corners. The step to learned features is the main change of the last years.`,
  );
  await H.fig(s, P('topic5_neurons'), 'Three neurons: at which places and for which colours of the cup they answer', { key: '“Red cup on the left” is **our** name for it. The network has only numbers.', src: 'Experiment 2 of the exercise with 8 neurons, random start 1.' });

  s = D.slide(
    'Text left',
    'From a number to the hand',
    [
      'The answer is a number in mm. The hand drives there and closes.',
      'Each mark is one new cup. Between −10 and +10 mm the hand fits.',
      'Here the hand fits over **135 of 200** cups. The worst answer is 29 mm beside.',
      'The average miss is 8 mm. That sounds like success, but on nearly every third cup a finger comes down.',
    ],
    `TO THE HAND (2 min)
This is one training that lies in the middle of our 30 starts: start number 10, average miss 8.4 mm.
An average miss below 10 mm does not mean that the hand fits over all cups. Many errors are smaller, some are much larger. The 10 mm are a limit for one cup, not for an average.
For a robot, translate the result of a network into the job: over how many cups a day does the hand not fit? With 100 cups a day and 68% it is about 32.
What our program does not say: how many of these cups break. It compares places and calculates no forces. Whether a cup is held in the end depends also on the closing, the friction and the weight.
What helps the robot besides a better network: a wider hand, a second look from near, a sensor in the finger that feels the edge. The network is one part of the machine.`,
  );
  await H.fig(s, P('topic5_hand'), 'Chart: 200 marks, where the hand arrives beside the middle of the cup; 135 lie within 10 mm, 65 lie between 10 and 29 mm', {
    key: 'Ask for the result **in the units of the job**: how many cups, not how much loss.',
    src: 'Own run of the exercise program: four colours, 8 neurons, random start 10.',
  });

  s = D.slide(
    'Text left',
    'Yes or no: a score and a threshold',
    [
      'Another job for the same network: **is there a cup at all?** Now the label is 1 for yes and 0 for no.',
      'The answer is a **score** between 0 and 1.',
      'You choose a limit, the **threshold**. Above it the robot acts.',
      'A low threshold misses few cups and gives false alarms. A high one does the opposite.',
    ],
    `SCORE (3 min)
The training: 400 pictures. In half of them stands a red cup. Of the others, half show an empty table and half a red box that is narrower than a cup. No shadows. The test pictures are made in the same way, but each one has a shadow. So the network makes mistakes. (Without shadows it was right in all test pictures.)
The points show one training with 300 test pictures. The table shows the middle of 30 trainings with 1,000 test pictures each, so it does not fit the points exactly.
Read the table: with a threshold of 0.1 the network misses 8% of the cups and gives a false alarm for 9% of the pictures without a cup. With 0.9 it misses 34% and has almost no false alarms.
Which one is right? It depends on what a mistake costs. A robot that only looks for something can live with false alarms. A robot that crushes what it grasps should be careful.
A score of 0.9 does not mean "right in 90 of 100 cases". D0.G8 checks this.
How a score between 0 and 1 is made out of a sum: D0.G1, second slide. Detectors that find many things in one photo: lecture C3 (part 1).`,
  );
  await H.fig(s, P('topic5_threshold'), 'Chart: scores of pictures with and without a cup, a threshold at 0.5, and a table of missed cups and false alarms for five thresholds', {
    key: 'No threshold is best for all jobs. **Ask what each kind of mistake costs.**',
    src: 'Points: one training, 300 test pictures with shadows. Table: middle of 30 trainings, 1,000 pictures each.',
  });

  s = D.slide(
    'Text left',
    'One small detector for the whole row',
    [
      'So far every pixel had its own weights. A cup on the left and a cup on the right were learned separately.',
      'Better: a **small filter** that looks at three pixels, and slides along the row. It uses the **same weights** at every place.',
      'The result is a score for each place. The best places give the answer.',
      'A network of such filters is called a **convolutional network**.',
    ],
    `CONVOLUTION (3 min)
The edge neuron of D0.4 already worked like this. New is that the training finds the weights of the filter.
The network in the animation has 4 filters. Each one sees 3 pixels with 3 colours: 9 weights and a bias. 4 x 10 + 4 weights for the score = 44 numbers instead of 401.
"The best places give the answer" exactly: the scores become shares that add up to 1 (softmax, D0.G1), and the answer is the average place, weighted with these shares.
In photos the filters slide in two directions, and many layers of them follow each other. LeCun and others read handwritten digits with this in 1998. The detector in lecture C3 (part 1) is built in the same way.`,
  );
  await H.fig(s, M('topic5_filter'), 'Animation: a window of three pixels slides over the row and gives a score for each place; the highest scores stand above the blue cup', {
    key: 'What the filter learns on the left **also works on the right**.',
    src: `Own run. Networks with shared weights for pictures: ${D.cite('lecun1998')}`,
  });
  D.deeper(s, 'D0.G5', 'Convolution');

  s = D.slide(
    'Text left',
    'Here, a good plan beats more numbers',
    [
      'With the sliding filters, 44 numbers do better than 401: **1 mm** instead of 8 mm.',
      'It even finds cups on the right after a training with cups **only on the left**.',
      'The reason: we have built in something that we know. **A cup is a cup, wherever it stands.**',
      'The filters do not have to learn that from examples.',
    ],
    `A GOOD PLAN (2 min)
Middle of 30 starts, in brackets lowest and highest. Cups of four colours in both comparisons: 8 neurons 8.3 mm (5.6 to 49.2), filters 1.0 mm (0.7 to 26.6). Trained only with cups on the left half, tested on the right half: 94 mm (69 to 102) against 1.1 mm (0.8 to 25.7).
To be fair: the filter network also knows from the start how many millimetres each pixel is away, and we used a better method for its steps. So the comparison shows what the whole plan is worth, not one single part.
It does not help against everything. Trained on red cups only, it also fails with blue ones: 74 mm. We have built in the place, not the colour.
How the neurons are connected is called the architecture of a network.`,
  );
  await H.fig(s, P('topic5_filter_bars'), 'Bars: on new pictures 8 mm with 8 neurons and 1 mm with 4 sliding filters; trained on the left and tested on the right 94 mm and 1 mm', {
    key: 'Tell the network what you know for sure. **It needs fewer examples for the rest.**',
    src: 'Own runs, cups of four colours, 30 random starts. The two networks were trained with different step rules.',
  });

  s = D.slide(
    'Text left',
    'The same recipe, only larger',
    [
      'All these networks learn in the way of today: guess, loss, slopes, step.',
      'What differs: the number of parameters, how the neurons are connected, and the examples.',
      'A **language model** learns to guess the next piece of a text. Such a piece is called a **token**.',
      'Robots use networks of this kind to connect words, pictures and movements.',
    ],
    `LARGER (2 min)
LeNet-5 of 1998 had 60,000 trainable numbers and read handwritten digits. AlexNet of 2012 had 60 million. OpenVLA, a model for robot arms from 2024, has 7 billion.
The bars use steps of ten: each bar is as much longer as the number has more digits. On a normal scale our networks would be invisible.
A language model needs no person who writes labels: the text itself says which word came next.
Usually one does not start from zero. One takes a network that was trained on a large collection and goes on training it with a few own examples. This is called fine-tuning. Lecture C3 (part 1) and lecture D3 use it.
Tokens, attention and transformers: D0.G6 gives the idea with our 16 pixels, lecture D3 (part 1) the rest.`,
  );
  await H.fig(s, P('topic5_sizes'), 'Bars: our one sum 49 numbers, our 8 neurons 401, LeNet-5 60,000, AlexNet 60 million, OpenVLA 7 billion', {
    key: '**Fine-tuning:** take a trained network, and go on training it with a few examples of your own.',
    fs: 17,
    src: H.cites('lecun1998', 'krizhevsky2017', 'kim2025openvla'),
  });
  D.deeper(s, 'D0.G6', 'Attention');

  // ═════════════════════════════ D0.6
  D.section('D0.6  Believing a result', 'D0.6');
  s = opener(
    'D0.6',
    'Why can a perfect training result fail tomorrow?',
    ['The loss is almost zero. The hand still misses the cup. Four reasons, and five checks that find them.'],
    'About 33 minutes',
    `TOPIC D0.6 (1 min)
Above: red cup, the hand fits. Below: the same network, a blue cup. It is the network that we use in this topic: 8 neurons, trained on red cups.
The four reasons: learned by heart, a shortcut, a gap in the examples, a test that was not a real test.`,
  );
  await D.fit(s, P('topic6_opener'), 7.5, 0.95, 5.3, 5.5, 'Above, the hand fits over a red cup; below, it stands far beside a blue cup');

  s = D.slide(
    'Title only',
    'Predict first: twenty pictures, three hundred rounds',
    null,
    `PREDICT (2 min)
Same network as before: four colours, 8 neurons. But only 20 pictures, and it sees each of them 300 times.
After the training the average miss on these 20 pictures is 3 mm, better than ever.
Vote. Then ask one person of each group for the reason.`,
  );
  cards(
    s,
    [
      ['Pictures', ['**20** instead of 400,', 'cups of four colours'], X.S],
      ['Rounds', ['**300** instead of 100'], X.A],
      ['Result on these 20', ['The hand is only **3 mm** beside, on average.'], X.OK],
    ],
    1.35,
    1.9,
    { f2: 19 },
  );
  choices(s, ['On new pictures it is about as good: 3 to 5 mm.', 'On new pictures it is a little worse: about 10 mm.', 'On new pictures it is almost useless: more than 30 mm.'], 3.5, 0.9, 1.03);

  s = D.slide(
    'Text left',
    'It knows its examples by heart',
    [
      'On its 20 pictures the miss falls to **3 mm**. On 200 new ones it stays at **37 mm**.',
      '401 numbers can fit 20 examples in very many ways. Most of these ways are wrong for all other pictures.',
      'This is called **overfitting**. Like a student who learns the old exam by heart and fails in the new one.',
    ],
    `BY HEART (3 min)
Answer: C. Middle of 30 starts: training 2.9 mm (1.7 to 5.3), new pictures 36.9 mm (25.6 to 44.7). Without any training it is 50 mm.
The gap between the two curves is the sign of overfitting. If you look only at the violet curve, everything seems perfect.
How well can a network learn by heart? We gave 20 pictures random answers that have nothing to do with the cup. 64 neurons reached 1 mm. Random answers contain no rule, one can only store them. Zhang and others did the same with large networks in 2017. With 50,000 small photos the training error became zero (D0.G7).
A common remedy is to stop the training when the result on kept-back pictures no longer improves. In our case it did not help, because the curve for new pictures does not rise again. More examples did help: next slide.`,
  );
  await H.fig(s, P('topic6_by_heart'), 'Chart: over 300 rounds the miss on 20 training pictures falls to 3 mm, on 200 new pictures it stays at 37 mm', {
    key: 'A good training result says: **it can repeat.** It does not say: it can do the job.',
    src: RUNS,
  });

  s = D.slide(
    'Text left',
    'More examples close the gap',
    [
      'With 10 pictures the training is perfect, and new pictures are missed by 46 mm.',
      'With 400 pictures both curves are close together.',
      'The training result gets **worse**, from 0 to 7 mm. That is good news: the network can no longer store everything.',
      'After 800 pictures, more of the same helps little.',
    ],
    `MORE EXAMPLES (3 min)
Training and new pictures, middle of 30 starts: 10 pictures 0.0 and 46 mm; 20: 0.2 and 37; 50: 2.3 and 19; 100: 4.3 and 11; 200: 5.9 and 8.5; 400: 7.2 and 8.3; 800: 6.8 and 7.2; 1,600: 7.2 and 7.2 mm.
All trainings had the same number of steps, 40,000. So with 20 pictures each one was seen 2,000 times. Therefore the training result here (0.2) is better than on the slide before (2.9 after 300 rounds).
How to read such a picture in practice: large gap, get more examples. Both curves together but too high, get a better network.
This is a cheap experiment that everybody can do: train with a quarter, a half and all of your examples.`,
  );
  await H.fig(s, P('topic6_examples'), 'Chart: the miss over the number of training pictures; new pictures fall from 46 to 7 mm, training pictures rise from 0 to 7 mm', {
    key: 'Large gap: get **more examples**. No gap, but still bad: get **a better network**.',
    src: OWN + ' 30 random starts, the same number of steps everywhere.',
  });
  D.deeper(s, 'D0.G7', 'Why it works on new ones');

  s = D.slide(
    'Text left',
    'Divide your pictures into three boxes',
    [
      '**Training:** the weights change because of them.',
      '**Kept back:** you look at them during the work, to choose how large the network is and when to stop.',
      '**Test:** used once, at the end, and never for choosing.',
      'Why three? Each time you choose, you fit the choice to the pictures you look at.',
    ],
    `THREE BOXES (3 min)
In books the kept-back box is called validation data. Lecture D3 says "kept back", too. In lecture C2 the word validation has a wider meaning: is the model good enough for its purpose?
A small experiment for the last line. We had 300 networks, each trained with 50 pictures. We drew 30 of them, took the one that was best on 20 kept-back pictures, and tested it on 180 other pictures. This was repeated 2,000 times. In the middle, the 20 pictures said 11.7 mm and the 180 others 16.4 mm. The choice had also used luck. Only pictures that were not used for the choice show how good the network is.
Choosing was still useful: all 300 networks together have 22.2 mm in the middle (each one tested with all 200 pictures). The networks that were not chosen, tested with the same 180 pictures, have 22.3 mm.
Usual sizes: most pictures for the training, some hundreds each for the other two. What counts is that the test is large enough for the statement that you want to make (lecture C2 part 2).`,
  );
  await H.fig(s, P('topic6_boxes'), 'Three boxes with pictures: training, kept back, test', {
    key: 'We took the best of 30 trainings. The pictures used for choosing said 12 mm, **others said 16 mm**.',
    src: OWN + ' Middle of 2,000 repetitions.',
  });

  s = D.slide(
    'Title only',
    'Predict first: the test is passed. Is the robot ready?',
    null,
    `PREDICT (2 min)
400 pictures for the training, and 200 test pictures that the network had never seen. Nothing was chosen with them: number of neurons, learning rate and rounds were fixed before. Result: 3 mm.
But all cups in the training and in the test were red, and the table was always empty.
In the exercise the curve "new pictures" is visible during the training. As soon as you change a setting because of this curve, these pictures are kept-back pictures and no longer a test. Then you need new ones for the last check. In the exercise: write TEST_SEED = 2_000_000 in kitchen.py, and use these pictures once. Do not take a small number. With TEST_SEED = 1 and SEED = 1 the 200 test pictures are exactly the first 200 training pictures.
Let the class put the three situations in an order: which is the easiest for the hand, which is the worst?`,
  );
  cards(
    s,
    [
      ['Trained with', ['400 pictures of **red cups**, nothing else on the table'], X.T],
      ['Tested with', ['200 other pictures of **red cups**, nothing else on the table'], X.S],
      ['Result', ['**3 mm** beside the middle. The hand fits over 97 of 100 cups.'], X.OK],
    ],
    1.35,
    1.9,
    { f2: 19 },
  );
  choices(s, ['In the evening a **shadow** falls on the table.', 'Somebody puts a **red box** beside the cup.', 'Somebody buys **blue cups**.'], 3.5, 0.9, 1.03);

  s = D.slide(
    'Text left',
    'Right for the wrong reason: a shortcut',
    [
      'The shadow does little harm. The red box and the blue cup make it useless.',
      'In all examples “the cup” and “the red place” were the same. Nothing in the loss could tell them apart.',
      'A **shortcut** is a rule that is right in all examples for the wrong reason.',
      'The test did not find it, because the test pictures had **the same gap**.',
    ],
    `SHORTCUT (4 min)
Middle of 30 starts: red cups 3.4 mm (2.8 to 6.2), shadow 8.4 mm (7.1 to 10.4), red box 36 mm (32 to 38), blue cups 90 mm (83 to 95).
Geirhos and others collected many such cases in 2020. Networks recognised cows on grass very well, and failed when the cow stood on a beach. Lecture E3 (E3.6) has a case from a hospital corridor: beside one door a cabinet stood during the training, and the network learned that a short distance means nothing there. When a person came out of this door, the cart drove on. Lecture D3 (D3.5) has one with a robot arm.
How to find it: four small tests, and in each of them only one thing is different. If you change colour, light and place at the same time, you see that it fails, but not why.
Is a shortcut a mistake of the network? No. The training did exactly what we asked for. The examples did not say what we meant.`,
  );
  await H.fig(s, P('topic6_shortcut'), 'Bars: red cups 3 mm, shadow 8 mm, red box beside the cup 36 mm, blue cups 90 mm', {
    key: 'Change **one thing at a time** in your tests. Then you see what the rule really uses.',
    src: `Own runs, 30 random starts. More cases: ${D.cite('geirhos2020')}`,
  });

  s = D.slide(
    'Text left',
    'The network fails where it had no examples',
    [
      'This network saw 400 pictures of red cups. The middle of every cup was in the **left half**. There it is excellent: 2.5 mm.',
      'On the right half it is 77 mm beside. The further to the right the cup, the further left the hand.',
      'Pixels 11 to 16 never saw a cup in the training, only the empty table.',
    ],
    `NEVER SHOWN (3 min)
8 neurons, red cups. Middle of 30 starts: left half 2.5 mm (1.5 to 3.8), right half 77 mm (72 to 86). Experiment 5 of the exercise does the same with one single sum: 3 and 79 mm.
Follow the violet line: up to 160 mm it lies on the green one. Then it bends down.
The reason is easy to see in this small world. The middle of each cup was between 60 and 160 mm. A cup is 80 mm wide, so it reached at most 200 mm, the end of pixel 10. Pixels 11 to 16 always showed the empty table. Their weights still changed a little, because the table is not black. They learned something about the light, and nothing about cups.
On a real robot the missing half can be: the night shift, wet floors, people in wheelchairs, the week before a holiday. Write a list before you collect examples.
A different plan of the network can close some gaps: the sliding filters of D0.5 found cups on the right without a single example there. But only because we had built in that knowledge.`,
  );
  await H.fig(s, P('topic6_left_half'), 'Chart: up to 160 mm the hand goes to the right place, beyond it turns back to the left; average miss 2.5 mm and 77 mm', { key: 'Before you collect examples, ask: **which situations will be missing?**', src: RUNS });

  s = D.slide(
    'Text left',
    'More variety helps, and it has a price',
    [
      'We put boxes and shadows into about half of the training pictures.',
      'The red box now does less harm: **16 mm** instead of 36.',
      'But when the cup stands alone, the second network is less exact: **5 mm** instead of 3.',
      'So with 8 neurons and 400 pictures, one thing gets better and another one gets worse.',
    ],
    `VARIETY (3 min)
Both networks are tested with the same pictures. Middle of 30 starts, trained with the cup alone and trained with boxes and shadows. Test with the cup alone: 3.4 mm (2.8 to 6.2) and 5.4 mm (3.6 to 9.5); shadow 8.4 and 6.7 mm; red box 36 and 16 mm.
In the exercise look at the column "Cup alone" for this comparison. The column "New pictures" says 8.3 mm for the second network: there the new pictures are of its own kind, about half of them with a box or a shadow. That is a harder test, so do not compare it with the 3.4 mm.
The red box: in all 30 pairs the second network was better, in 20 of 30 its miss was less than half.
16 mm is still too much for the hand. Boxes in the training help, but they do not solve it here.
What else could one do? More neurons, more pictures, another plan of the network, or a table with a rule: "nothing else stands here". The last one is often the cheapest.
In simulators variety costs little. Lecture C2 (part 2) calls it domain randomisation and shows its price, too.`,
  );
  await H.fig(s, P('topic6_variety'), 'Bars: cup alone 3 and 5 mm, a shadow 8 and 7 mm, a red box 36 and 16 mm, for a training without and with boxes and shadows', {
    key: 'Variety in the examples decides what the network can do. **It is planned by people.**',
    src: 'Own runs, red cups, 8 neurons, 30 random starts.',
  });

  s = D.slide(
    'Text left',
    'Ten pictures of one cup are not ten examples',
    [
      'A camera films 40 cups, 10 pictures each. In one film the cup moves by only about 1 mm.',
      '**Mixed:** chance decides for each picture. So most films are in the training and in the test. The test says 5 mm, new cups say 20.',
      '**Whole films apart:** the test says 23 mm, new cups say 24.',
      'The first way is a mistake with a name, **data leakage**: the training has already seen parts of the test.',
    ],
    `LEAKAGE (3 min)
320 pictures for the training, 80 for the test, middle of 30 starts. Mixed: 32 to 38 of the 40 films were in both. Test 5.2 mm, but 200 new pictures of other cups 20.0 mm. Whole films apart: test 22.6 mm, new pictures 23.5 mm.
The mixed network is not worse. It is even a little better, because it saw pictures of nearly all 40 films. Only its test is wrong.
Robots record films all the time, so this mistake is very easy to make. Keep together what belongs together: all pictures of a film, a room, a day or a person go into the same box.
It happens to experts: Kapoor and Narayanan found it in 17 fields of research, in 294 published papers (2023).`,
  );
  await H.fig(s, P('topic6_films'), 'Left: single pictures of a film are mixed into training and test, the test says 5 mm, new pictures 20 mm. Right: whole films are kept apart, 23 and 24 mm', {
    key: 'Keep together what belongs together: **whole films, whole days, whole rooms**.',
    src: `Own runs, 30 random starts. How often it happens in research: ${D.cite('kapoor2023')}`,
  });
  D.deeper(s, 'D0.G8', 'Leaks and calibration');

  s = D.slide(
    'Title only',
    'Five checks before you believe a number',
    null,
    `FIVE CHECKS (4 min)
Use this list for your own network and for every advertisement: "Our robot recognises objects with 99% accuracy."
Let the class ask the five questions about this sentence.
1 is the box "test". 2 is the film. 3 is shortcut and gap. 4 is the random start. 5 is the hand with its 10 mm.
How many tries are needed for a claim: lecture C2 (C2.G19) and lecture E3.`,
  );
  H.rows(
    s,
    [
      ['1  New?', 'Were the test pictures never used, neither for the training nor for choosing?', X.S],
      ['2  Apart?', 'Do test and training come from different films, days, rooms, people?', X.S],
      ['3  Different?', 'Is there a test for each thing that can change: light, colour, place, other objects?', X.T],
      ['4  Repeated?', 'How many trainings, with which spread? How many test cases?', X.T],
      ['5  Useful?', 'Is the result given in units of the job: cups out of 100, seconds, broken parts?', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.88,
    0.13,
    2.7,
    { f1: 21, f2: 19 },
  );
  src(s, 'All five come from the experiments of this topic.', 0.6, 6.55);

  s = D.slide(
    'Title only',
    'When should a robot not learn?',
    null,
    `NOT LEARN (2 min)
Learning is one tool among others. In lecture A6 a controller with a few numbers holds an arm, and one can calculate when it stays stable.
Many robots mix both: a network finds the cup, a formula calculates the joint angles (A2.3), a simple rule stops the arm when the force is too high.
Lecture E3 (E3.6) shows how a simple, checkable program watches over a network.
Ask for examples from the class for each column.`,
  );
  cards(
    s,
    [
      ['Better a formula or a rule', ['when somebody can write it down: distance from wheel turns, joint angles.', 'when it must be proved: “stop if the force is above the limit”.', 'when there are only a few examples.'], X.S],
      ['Better learning', ['when we can do it, but not describe it: “this is a cup”.', 'when there are many examples of all situations.', 'when a mistake is seen in time, and can be repaired.'], X.T],
    ],
    1.35,
    3.65,
    { f1: 22, f2: 19, line: 1 },
  );
  key(s, 'Many robots do both: **a network finds the cup, a formula moves the arm, and a simple rule stops it in an emergency.**', 5.25, 1.15, 20);

  // ═════════════════════════════ EXERCISE AND END
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: train it, and look at every number',
    [
      'You need Python and a browser, no simulator and no other package.',
      '**The first training starts by itself. So write down a guess before.** It learns only from red cups. How far will the hand be from the middle of a **blue** cup?',
      'Open a terminal in **webots_exercises/D0_sixteen_pixels** and type **python3 start.py** (Windows: **py start.py**).',
      'Drag the cup, change its colour, add a red box. The hand and the sum follow at once.',
    ],
    `THE PANEL (2 min)
Collect the guesses first: about as close as with red cups, two or three times as far, or more than ten times as far? This is experiment 1, and it runs as soon as the program starts.
Then show it live if you can. Click a square to read its weight. The other exercises of the course run in Webots, this one does not need it. The panel looks the same.
Drag the cup over the table, then switch to blue and drag again.
A training takes from half a second to half a minute. With "Slow, to watch" one can follow the weights.
In the picture: a training with red cups. Below the weights, the panel shows what each pixel adds to the answer.`,
  );
  await H.fig(s, P('exercise_panel_cup'), 'Part of the control panel: hand, cup, pixels, a slider for the cup, buttons for its colour, and the 48 weights as coloured squares', {});

  s = D.slide(
    'Text left',
    'You write the line that learns',
    [
      'Open the file **controllers/sixteen_pixels/my_step.py**. The program calls this function **for every weight, after every picture**.',
      'It gets the weight, its slope and the learning rate, and gives back the new weight.',
      'As delivered it gives back the old weight. So nothing changes, and the hand misses by 50 mm.',
      'Which line belongs here? You have seen it today. Save the file, choose **experiment 8** and press **Run**.',
    ],
    `YOUR LINE (2 min)
The solution is the formula of D0.3: weight - rate * slope. Do not show it. If somebody writes plus instead of minus, the loss grows, and the program reports weights that are too large. That is a good moment to ask why.
With the right line the result is exactly the one of experiment 1.`,
  );
  D.code(
    s,
    `def my_step(weight, slope, rate):
    """Gives back the new value
    of one weight."""

    return weight    # What belongs here?`,
    5.7,
    1.35,
    7.03,
    2.2,
    18,
  );
  D.card(s, 5.7, 3.75, 7.03, 2.85);
  D.txt(s, ['**How do you know that it works?**', '- The average miss falls below 7 mm.', '- It is the same as with our own line (experiment 1).', '- If the weights get too large, look at your sign.'], { x: 5.95, y: 3.9, w: 6.55, h: 2.55, fontSize: 19, paraSpaceAfter: 8, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Eight experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiments 1 to 7 need no programming. Each has a question with three answers in the panel. Choose one before the run. After the run the panel shows a hint or a new question, not a full explanation: this is the next slide and your discussion.
Minimum for everybody: 1, 4 and 6. For people who program: 8.
The panel sets all values of an experiment by itself. Whoever changes them by hand in sixteen_pixels.py needs all of them. Experiment 4: four colours, 8 neurons, 20 pictures, 300 rounds. Experiment 7: four colours, 8 neurons, 50 pictures, 100 rounds, random start 1 to 5.
The numbers come on the next slide. If the class does the exercise at home, stop before it.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'What changes', 'Question'],
      ['1  Learn from red cups', 'nothing', 'How far is the hand from the middle of a **blue** cup?'],
      ['2, 3  Four colours; the step', 'neurons; learning rate', 'Is one sum enough? What does a step that is too long do?'],
      ['4  Twenty pictures, 300 rounds', 'four colours, 8 neurons', 'How good is it on new pictures?'],
      ['5  Never on the right', 'middle of all cups on the left', 'What happens with cups in the right half?'],
      ['6  A red box beside the cup', '8 neurons; boxes and shadows', 'Does variety help, and what does it cost?'],
      ['7, 8  Luck; your line', 'five random starts; your function', 'How different are five trainings? Does yours learn?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 3.2, 5.23], fs: 17, rowH: 0.66 },
  );
  key(s, 'Write your prediction down. A wrong one shows you what to look at.', 6.1, 0.65, 18);

  s = D.slide(
    'Title only',
    'For the next lesson: what we measured',
    null,
    `RESULTS (5 min, in the next lesson)
Compare with the results of the class. Average miss in mm, the middle one of 30 random starts, in brackets the lowest and the highest.
Experiment 3, 20 rounds: learning rate 0.0001 gives 32 mm, 0.01 gives 6 mm, with 0.2 the weights became too large in 30 of 30 runs.
Experiment 5: one sum, red cups, left half in the training. (With 8 neurons it is 77 mm, slide "The network fails where it had no examples".)
Experiment 6: with boxes and shadows in the training, about half of the new pictures of the same kind have them, too. The fair comparison is the column "Cup alone": 3.4 mm without variety in the training, 5.4 mm with it. This is the price. The gain is the red box: 16 instead of 36 mm, less than half in 20 of 30 pairs.
Experiments 4 and 7: four colours, 8 neurons.
Experiment 7, the five starts of the panel: 21.7, 20.1, 21.9, 39.9 and 20.8 mm. The worst is about twice as bad as the others.
Experiment 8: as delivered 50 mm. With the right line the same as experiment 1.
If somebody in the class got 49 mm in experiment 2 with 8 neurons: that is the start in which all neurons became silent. Change SEED.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Training pictures', 'New pictures', 'Another test'],
      ['1  Red cups, one sum', '6.0 (5.4 to 7.3)', '6.0 (5.5 to 7.3)', 'blue cups **81**'],
      ['2  Four colours, 8 neurons', '7.2 (4.4 to 49)', '8.3 (5.6 to 49)', 'one sum: **28**'],
      ['4  The same, 20 pictures, 300 rounds', '2.9 (1.7 to 5.3)', '**36.9** (25.6 to 44.7)', ''],
      ['5  Only on the left, one sum', '3.1 (2.7 to 3.7)', '3.1 (2.9 to 3.7)', 'right half **79**'],
      ['6  Red cups, 8 neurons, boxes and shadows', '6.8 (4.1 to 12.2)', '8.3 (6.5 to 12.5)', 'red box **16**, without them 36'],
      ['7  As 2, but 50 pictures', '9.4 (5.7 to 27)', '20.4 (**15 to 40**)', ''],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 2.3, 2.53, 3.0], fs: 16, rowH: 0.64 },
  );
  key(s, 'All numbers: average miss in mm. The middle one of 30 random starts, in brackets the lowest and the highest.', 6.0, 0.7, 17);

  s = D.slide(
    'Title only',
    'What our little world leaves out',
    null,
    `LEFT OUT (1 min)
A small world is useful because one can see everything in it. One must know its limits.
Copying the nearest example beats our network here: 2.9 mm against 8 mm for four colours. In a world with 48 numbers this works. It is a reason to always compare with a simple method first.
Numbers such as "20 pictures are too few" belong to this world only. The kinds of mistakes are the same in large ones.`,
  );
  H.rows(
    s,
    [
      ['One row, 16 pixels', 'A photo has far more pixels, and the cup can be turned, half hidden or behind glass', X.S],
      ['Always one cup', 'There is no empty table and no second cup, so it never has to say “nothing there”', X.S],
      ['Perfect labels', 'Our program knows where the cup stands. People who measure make mistakes', X.OK],
      ['A small network', 'Real ones have millions of numbers, and other plans fit them better', X.T],
      ['A simple method wins', 'Copying the most similar of 400 examples misses by 3 mm, our 8 neurons by 8 mm', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    3.5,
    { f1: 19, f2: 18 },
  );
  key(s, 'Always compare with a **simple method** first. It may be enough.', 6.12, 0.58, 18);

  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (2 min)
Cover the right side and let the class say one sentence for each topic. Then compare.`,
  );
  H.takeaway(
    s,
    [
      ['D0.1', 'Learning means: change the **numbers of a rule** until its answers fit the examples.', X.INK],
      ['D0.2', 'The **loss** is one number for all errors. The training follows it, and nothing else.', X.S],
      ['D0.3', 'All numbers change at the same time, each a little **against its slope**.', X.A],
      ['D0.4', 'A neuron **multiplies, adds and bends**. Many together can follow almost any shape.', X.T],
      ['D0.5', 'The weights follow what helped in the examples, for example “red”. They do not know “cup”.', AMB],
      ['D0.6', 'A good training result shows that it can **repeat**. Test with what is new, one change at a time.', X.OK],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'calculate',
        ask: [
          'A rule says: 20 mm per pixel, 160 mm in the middle. A cup stands 2 pixels to the right of the middle and is measured at 207 mm. What is the guess, and what is the error?',
          'Four errors: +4, −4, +10, −10 mm. Calculate the average error, the average distance and the loss (average of the squares).',
          'A weight is 5. Its slope is +30, the learning rate is 0.1. What is the new weight?',
          'A neuron gets the numbers 1 and 0.5. Its weights are 0.6 and −2, its bias is 0.1. What does it give out?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'You have 400 pictures and take batches of 8. How many steps are there in one round, and how many in ten rounds?',
          '48 numbers go into a layer of 4 neurons, and one sum follows. How many numbers can the training change?',
          'Training pictures: 2 mm. New pictures: 30 mm. What has happened, and what do you try first?',
          'All your training and test pictures were taken on sunny mornings. The test result is excellent. What do you test next, and how?',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThe last two questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      'Guess 20 × 2 + 160 = 200 mm. Error 200 − 207 = −7 mm: too far to the left.',
      'Average error 0 mm, average distance 7 mm, loss 58 mm².',
      '5 − 0.1 × 30 = 2. The slope is positive, so the weight gets smaller.',
      '0.6 − 1 + 0.1 = −0.3. Below zero, so it gives out 0.',
      '400 / 8 = 50 steps in one round, 500 in ten rounds.',
      '48 × 4 + 4 + 4 + 1 = 201 numbers.',
      'It knows its examples by heart (overfitting). First try: more examples, with more variety.',
      'Pictures that differ in one thing only, for example the same places in the evening. Then rain, then lamps.',
    ],
    `ANSWERS (2 min)
2: (4 + 4 + 10 + 10) / 4 = 7. (16 + 16 + 100 + 100) / 4 = 232 / 4 = 58.
3: weight minus learning rate times slope.
6: 192 weights, 4 biases, 4 weights to the sum, 1 bias.
7: other good answers: a smaller network, or knowledge that you build in, such as sliding filters. First check that the two groups of pictures are of the same kind.
8: if you change light and place at the same time and it fails, you do not know the reason. Also right: look whether test and training pictures come from the same mornings, because then they may be nearly the same pictures.`,
  );

  D.terms(
    [
      ['Machine learning', 'A program finds its rule in many examples, instead of getting it from a person.', 'D0.1'],
      ['Label', 'The right answer that belongs to an example, for example the measured place of the cup.', 'D0.1'],
      ['Model, parameter', 'A model is a rule with adjustable numbers. These numbers, weights and biases, are its parameters.', 'D0.1'],
      ['Training, inference', 'Training: the search for numbers that make the loss small. Inference: the use of the trained model, its numbers stand still.', 'D0.1'],
      ['Loss', 'One number that says how wrong the answers are, here the average of the squared errors (mean squared error). The training makes it smaller.', 'D0.2'],
      ['Gradient', 'The list of all slopes: the direction in which the loss grows fastest. The training goes the opposite way.', 'D0.3'],
      ['Learning rate', 'The factor of the slope in each step. Too small: very slow. Too large: the loss grows.', 'D0.3'],
      ['Batch, round', 'Batch: the examples before one step. Round, also called epoch: every example was used once.', 'D0.3'],
      ['Backpropagation', 'A calculation that goes back from the answer through the layers and gives the slopes of all weights.', 'D0.4'],
      ['Neuron', 'Multiplies every number that arrives by the weight of its line, adds up the products and a bias, and sends the sum through a bend (ReLU).', 'D0.4'],
      ['Weight, bias', 'A weight says how strongly one number counts for the next one. The bias is added to the sum.', 'D0.4'],
      ['Neural network', 'A long calculation with many adjustable numbers, built from layers of neurons.', 'D0.4'],
      ['Score, threshold', 'A score between 0 and 1 says how strongly the network answers. Above the threshold, the robot acts.', 'D0.5'],
      ['Convolutional network', 'A network with small filters that slide over the picture and use the same weights at every place.', 'D0.5'],
      ['Fine-tuning', 'To go on training a network that is already trained, with examples of your own job.', 'D0.5'],
      ['Overfitting', 'The model knows its examples by heart. New ones are much worse.', 'D0.6'],
      ['Shortcut', 'A rule that is right in all examples for the wrong reason, and wrong as soon as something changes.', 'D0.6'],
      ['Test set, data leakage', 'Test set: examples that were never used, not even for choosing. For choosing there are kept-back examples (validation data). Leakage: the test contains something that the training has already seen.', 'D0.6'],
    ],
    `WORDS
For reading at home, no time in the lesson. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'A good place to continue', ids: [['goodfellow2016', 'Free to read online. Chapters 5, 6, 8 and 9']] },
      { head: 'Learning and networks', ids: ['mcculloch1943', 'robbins1951', 'rosenblatt1958', 'polyak1964', 'rumelhart1986', 'hochreiter1997', 'lecun1998', 'glorot2011', 'kingma2015', 'krizhevsky2017', 'vaswani2017', 'baydin2018', 'lu2020', 'kim2025openvla'] },
      { head: 'Believing a result', ids: ['huber1964', 'krogh1991', 'srivastava2014dropout', 'zhang2017', 'guo2017', 'belkin2019', 'geirhos2020', 'koh2021', 'kapoor2023'] },
      {
        head: 'Pictures, numbers and tools',
        lines: [
          'All pictures, animations and measured numbers were made for this course. Programs: source/D0 and webots_exercises/D0_sixteen_pixels.',
          'The cups, the table and the camera are simulated. The numbers belong to this small world, not to a product.',
        ],
      },
    ],
    `SOURCES
Opened as full text, and read in the parts that we use: Rumelhart, LeCun, McCulloch (first page), Krizhevsky, Zhang, Belkin, Baydin, Kingma, Geirhos, Goodfellow.
Only the abstract or the page of the publisher: Rosenblatt, Robbins, Huber, Glorot, Lu, Krogh, Srivastava, Hochreiter, Koh, Kapoor.
Used in other lectures of the course and not opened again for this one: Vaswani, Guo, Kim, Polyak.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D0.G1', 'Lines, classes and probabilities', 'Least squares in one calculation, logistic curve, softmax'],
      ['D0.G2', 'Where the loss comes from', 'Squares, distances and cross-entropy are statements about errors'],
      ['D0.G3', 'Gradient descent and the learning rate', 'The largest step, condition number, momentum, Adam'],
      ['D0.G4', 'Backpropagation by hand', 'A network with nine numbers, forwards and backwards'],
      ['D0.G5', 'Convolution: one detector for all places', 'Shared weights, and what they give for free'],
      ['D0.G6', 'Attention: a soft look into a row', 'Softmax over 16 pixels, position, sequences'],
      ['D0.G7', 'Why it works on new pictures, and when not', 'Random labels, weight decay, double descent'],
      ['D0.G8', 'Leaks, calibration, and a changed world', 'Four kinds of leaks, three kinds of shift'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. School mathematics with derivatives is needed here, and for some slides matrices.`,
  );

  // ───────────── G1
  s = D.deep(
    'D0.G1',
    'Text left',
    'For a line, one calculation is enough',
    [
      '//Here you get the best line without any training, and you see why networks need steps.//',
      'At the bottom of the valley all slopes are zero. For a line these are two equations with two unknowns, and they can be solved.',
      '**x̄** and **ȳ** are the averages of the inputs and the right answers. In our example they are 0 and 160.',
    ],
    `LEAST SQUARES
Inputs -5, -2, 0, 3, 4, sum 0, so x̄ = 0. Sum of the squares: 25 + 4 + 0 + 9 + 16 = 54.
Answers 62, 117, 160, 220, 241: sum 800, average 160.
Sum of x (y - 160) = (-5)(-98) + (-2)(-43) + 0 + 3 x 60 + 4 x 81 = 490 + 86 + 180 + 324 = 1,080. w = 1,080 / 54 = 20.
With many inputs the same idea gives the normal equations. X is the table with one example in each line (with a column of ones for the bias), y the list of right answers. For the 48 pixel values and the bias this is a system with 49 unknowns. Solved directly for 400 red cups it misses new ones by 6.2 mm (5.8 to 6.6), the training with 100 rounds by 6.0 mm: the same within the spread. Blue cups: 81 mm in both cases. So the mistake with the blue cups does not come from the training steps, but from the examples and the form of the rule.
If two inputs always change together, X'X has no inverse. Then many settings are equally good. In practice one solves it with a QR or SVD method, never with an explicit inverse.
With a hidden layer and its bends the equations are no longer linear, and there is no such formula.`,
  );
  H.formula(s, 'D0_eq_g1_ls', null, 5.7, 1.35, 7.03, 1.15, { fs: 21 });
  H.formula(s, 'D0_eq_g1_num', null, 5.7, 2.65, 7.03, 1.0, { fs: 21 });
  H.formula(s, 'D0_eq_g1_normal', 'with many inputs: X is the table of all examples, w the list of all weights', 5.7, 3.8, 7.03, 1.0, { fs: 23, split: 3.2, size: 15 });
  D.card(s, 5.7, 4.95, 7.03, 1.6);
  D.txt(s, 'For the 48 pixels this gives 6.2 mm on new red cups and 81 mm on blue ones, **the same as the training**. So the mistake comes from the examples, not from the steps.', { x: 5.95, y: 4.95, w: 6.55, h: 1.6, fontSize: 17, valign: 'middle' });

  s = D.deep(
    'D0.G1',
    'Text left',
    'Yes or no: press the sum between 0 and 1',
    [
      'A sum s can be any number. For “yes or no” we want a number between 0 and 1.',
      'The **logistic curve** does this. e is 2.718.',
      's = 0 gives 0.5. A large s comes close to 1, a very negative one close to 0.',
      'With the right loss (D0.G2), p is an **estimate of a probability**. How good this estimate is must be checked with new pictures (D0.G8).',
    ],
    `LOGISTIC
s = 2: 1/(1 + e^-2) = 1/(1 + 0.135) = 0.88. s = -2: 0.12. The two add up to 1.
Turned around: s = ln(p/(1-p)), the logarithm of the odds. One more unit of s multiplies the odds by 2.7.
A sum followed by this curve is called logistic regression. The perceptron of Rosenblatt (1958) used a hard step instead of the curve. A hard step has the slope zero everywhere, so gradient descent cannot use it.
The network of the slide "Yes or no" in D0.5 has 8 neurons, then one sum, then this curve.
Two words: s is called the raw score or logit, it can be any number. What D0.5 calls the score is p, between 0 and 1.
Why only an estimate? The loss of D0.G2 is smallest when p is the true probability. But a network with few examples, with the wrong form, or with an unfinished training does not reach this point.`,
  );
  await H.fig(s, P('G1_logistic'), 'The logistic curve: -2 gives 0.12, 0 gives 0.5, 2 gives 0.88', {});
  H.formula(s, 'D0_eq_g1_sig', null, 5.7, 4.75, 7.03, 1.1, { fs: 24 });

  s = D.deep(
    'D0.G1',
    'Text left',
    'More than two answers: softmax',
    [
      'Is the cup on the left, in the middle or on the right? The network gives one **raw score** (logit) for each answer.',
      '**Softmax** makes shares out of the scores: raise e to each score, then divide by the sum. All shares are positive and add up to 1.',
      'The loss is the negative logarithm of the share of the right answer. It is called **cross-entropy**.',
    ],
    `SOFTMAX
e² = 7.39, e¹ = 2.72, e⁰ = 1.00, sum 11.11. Shares 0.67, 0.24, 0.09.
Loss if "left" is right: -ln 0.665 = 0.41. If "right" is right: -ln 0.090 = 2.41. A share of 1 for the right answer gives the loss 0.
The slope of this loss with respect to a score is share minus label (label 1 for the right answer, 0 for the others). So the slope has the same simple form as with squares: guess minus truth.
With two answers softmax becomes the logistic curve of the difference of the scores.
If you add the same number to all scores, nothing changes. Programs use this and subtract the largest score first, so that e to the power of it does not overflow.
Softmax comes back in attention (D0.G6), in lecture D3 (D3.G1) and in lecture C4 (part 2) for pictures and words.`,
  );
  await H.fig(s, P('G1_softmax'), 'Table: scores 2, 1 and 0 become the shares 0.67, 0.24 and 0.09; the loss would be 0.41, 1.41 or 2.41', {});
  H.formula(s, 'D0_eq_g1_soft', null, 5.7, 4.3, 7.03, 1.25, { fs: 24 });
  D.txt(s, 's: raw scores. p: shares. ln: natural logarithm. The sum goes over all possible answers j.', { x: 5.7, y: 5.68, w: 7.03, h: 0.3, fontSize: 14 });

  // ───────────── G2
  s = D.deep(
    'D0.G2',
    'Text left',
    'A loss is a statement about the errors',
    [
      '//Here you see where a loss comes from: it follows from what you believe about the errors.//',
      'Ask: with which weights w would the answers y that we measured be **most probable**? This is the principle of maximum likelihood.',
      'Many probabilities are multiplied. The logarithm turns the product into a sum, and the minus sign turns “largest” into “smallest”.',
    ],
    `MAXIMUM LIKELIHOOD
P(y | x, w) is the probability (density) of the measured answer y, if x goes in and the weights are w. Assumption: the examples are independent of each other.
Line 1, normal distribution: errors spread symmetrically with the same standard deviation sigma for all examples. Then the logarithm is a square.
Line 2, Laplace distribution: large errors are much more frequent than in the normal distribution. b here is the width of the distribution, not the bias. Then the logarithm is a distance.
Line 3, yes or no: y is 1 or 0.
If the size of the error differs from example to example, and you know it, divide each square by its sigma². That is the weighted least squares of lecture C3 (part 2), and the Kalman filter uses the same idea.
A constant in front of the sum does not change where the minimum is. It changes the size of the slopes, so it changes which learning rate is right.`,
  );
  H.formula(s, 'D0_eq_g2_like', null, 5.7, 1.35, 7.03, 0.95, { fs: 22 });
  [
    ['Errors spread like a bell curve: **squares**', 'D0_eq_g2_gauss'],
    ['Large errors are more frequent: **distances**', 'D0_eq_g2_lap'],
    ['Yes or no: **cross-entropy**', 'D0_eq_g2_bern'],
  ].forEach((r, i) => {
    const y = 2.45 + i * 1.38;
    D.card(s, 5.7, y, 7.03, 1.26);
    D.txt(s, r[0], { x: 5.95, y: y + 0.08, w: 6.55, h: 0.34, fontSize: 16, valign: 'middle' });
    D.eq(s, r[1], 5.95, y + 0.45, { fs: 17, w: 6.55, h: 0.72 });
  });

  s = D.deep(
    'D0.G2',
    'Text left',
    'Squares, distances, or a mixture',
    [
      '**Squares** expect no very large errors. If one comes, it pulls the line with all its force.',
      '**Distances** pull with the same force for small and large errors. At zero they have a corner.',
      '**Huber (1964)** mixes them: squares for small errors, a straight line for large ones.',
      'The wrong label from D0.2 (41 instead of 241) shows the difference.',
    ],
    `ROBUST LOSSES
Huber loss with limit d: e²/2 for |e| below d, d|e| - d²/2 above. The slope is e, but never more than d. In the chart d is 1.345 times the usual error, a common choice: with purely normal errors its precision is still 95% of that of squares.
In the table the limit is 5 mm. With 1 mm the average miss is 2.1 mm, with 10 mm it is 5.8 mm. So the limit is one more number that somebody must choose.
The line with the smallest sum of distances goes through the middle values (median regression). It is not unique in general.
Squares against the right answers: 52.8 mm average miss; distances: 1.5 mm.
A robust loss is no permission to stop looking at the data. If 20 of 100 labels are wrong in the same way, no loss helps.
In detectors of lecture C3 a similar smooth loss is used for the corners of the boxes.`,
  );
  await H.fig(s, P('G2_losses'), 'Left: loss over the error for squares, distances and Huber. Right: the distributions of errors that belong to them', {});
  D.table(
    s,
    [
      ['One wrong label of five', 'mm per pixel', 'Middle', 'Average miss'],
      ['Squares', '5.2', '120', '53 mm'],
      ['Distances', '19.6', '160', '1.5 mm'],
      ['Huber, limit 5 mm', '19.1', '158', '3.4 mm'],
    ],
    { x: 5.7, y: 4.87, w: 7.03, colW: [2.5, 1.6, 1.2, 1.73], fs: 15, rowH: 0.39 },
  );
  src(s, `${OWN} Mixture: ${D.cite('huber1964')}`, 5.7, 6.5, 7.03);

  // ───────────── G3
  s = D.deep(
    'D0.G3',
    'Text left',
    'When does a step become too large?',
    [
      '//Here you calculate the largest learning rate for the two knobs, and see why some trainings crawl.//',
      'Along one axis of the valley the loss has a **curvature λ**: how fast the slope changes.',
      'Each step multiplies the distance e to the bottom (with its sign) by 1 − ηλ. It shrinks only if this factor lies between −1 and 1.',
      'This must hold for **all** directions. The steepest one sets the limit, the flattest one the time.',
    ],
    `CONVERGENCE
For a quadratic loss with the curvature matrix (Hessian) H: error after a step = (I - eta H) x error before. Along each eigenvector of H it is a simple multiplication.
Our example: H = 2 x average of [x², x; x, 1] = [21.6, 0; 0, 2]. Curvatures 21.6 and 2, because the average of x is 0. Limit 2/21.6 = 0.0926. That is why 0.1 failed on the slide in D0.3: 1 - 0.1 x 21.6 = -1.16. For b the factor was 0.8, so this knob still came closer. That is why the loss fell in the first two steps.
Condition number kappa = 21.6 / 2 = 10.8. The best fixed learning rate is 2/(21.6 + 2) = 0.0847. The factor per step is 9.8/11.8 = 0.83 in both directions.
Steps until the loss is below 4: 23 with the best rate, 49 with 0.04, 499 with 0.004.
A network has another curvature at each place, and also places that curve down. Then these formulas hold only near a minimum and for small steps.`,
  );
  H.formula(s, 'D0_eq_g3_iter', null, 5.7, 1.35, 7.03, 1.1, { fs: 21 });
  H.formula(s, 'D0_eq_g3_best', null, 5.7, 2.6, 7.03, 1.1, { fs: 19 });
  D.table(
    s,
    [
      ['Learning rate', 'Factor for w (λ = 21.6)', 'Factor for b (λ = 2)', 'Steps'],
      ['0.004', '0.91', '0.99', '499'],
      ['0.04', '0.14', '0.92', '49'],
      ['0.0847, the best', '−0.83', '0.83', '23'],
      ['0.1', '−1.16', '0.80', 'never'],
    ],
    { x: 5.7, y: 3.9, w: 7.03, colW: [1.9, 2.2, 1.93, 1.0], fs: 16, rowH: [0.62, 0.45, 0.45, 0.45, 0.45] },
  );
  src(s, OWN + ' Steps until the loss is below 4.', 5.7, 6.5, 7.03);

  s = D.deep(
    'D0.G3',
    'Text left',
    'Where you put the zero changes the valley',
    [
      'The same five examples, but now the pixels are counted from the **first pixel** and not from the middle.',
      'Now both knobs work against each other: more mm per pixel must be paid back with a smaller second knob. The valley becomes long and narrow.',
      'κ grows from 11 to 427. With the rate η* of the formula it takes 883 steps instead of 23.',
      'So: **centre your inputs** and bring them to a similar size.',
    ],
    `CONDITION
The 16 pixels are numbered from 0 to 15. Zero is the centre of the first pixel, and the middle of the picture is at 7.5. The inputs are now x + 7.5, and their average is 7.5 instead of 0. The matrix 2 x [average of x², average of x; average of x, 1] has the curvatures 136 and 0.32. Their ratio is 427.
The rate of the formula is the best one for the worst possible start. For our start a smaller rate, 0.01, is quicker: 554 steps (next slide).
The rule with the smallest loss is the same line. Only the way to it is longer.
In our exercise the pixel values go in as they are, between 0 and 1. The answer is shifted and scaled: the network calculates (place - 160)/100, and the program turns this back into millimetres. The two other networks of this lecture (filters in D0.G5, attention in D0.G6) also subtract 0.45 from every pixel value.
Large networks keep the numbers in the right size inside as well, layer by layer (batch normalisation, layer normalisation).`,
  );
  await H.fig(s, P('G3_valleys'), 'Two maps of the loss: round rings when pixels are counted from the middle, long narrow ones when counted from the first pixel', {
    key: 'The data did not change. **The way of counting did.**',
    src: OWN,
  });

  s = D.deep(
    'D0.G3',
    'Text left',
    'Momentum and Adam',
    [
      '**Momentum:** the step remembers the earlier slopes g, like a heavy ball. Zigzag cancels, a steady direction adds up. β is often 0.9.',
      '**Adam:** each weight gets its own step size. It divides the average slope by the usual size of the slope.',
      'In the long narrow valley both save most of the steps. In the round one they save nothing.',
    ],
    `MOMENTUM AND ADAM
Steps until the loss is below 4. Counted from the middle: plain with 0.08: 23; momentum 0.9 with 0.016: 28; Adam with 3: 24. Counted from the first pixel: plain with its best rate among those tried (0.01): 554; momentum 0.016: 48; Adam 3: 74. The rates were tried on a grid, so other values may be a little better.
Adam's rates look large here, because one step of Adam is about eta itself, in units of the knob. For networks with normalised numbers 0.001 is a usual start.
m-hat and v-hat: m and v start at zero and are too small at first. They are divided by 1 - beta^t. The authors propose beta1 = 0.9, beta2 = 0.999, epsilon = 10^-8.
Momentum: Polyak 1964 (heavy ball). Adam: Kingma and Ba 2015.
Adam is not always better on new examples. Compare both with the same number of tries for the learning rate.`,
  );
  H.formula(s, 'D0_eq_g3_mom', 'momentum', 5.7, 1.35, 7.03, 0.9, { fs: 21, split: 5.4, size: 16 });
  H.formula(s, 'D0_eq_g3_adam', null, 5.7, 2.4, 7.03, 1.1, { fs: 17 });
  D.table(
    s,
    [
      ['Steps until the loss is below 4', 'Counted from the middle, κ = 11', 'Counted from the first pixel, κ = 427'],
      ['Plain', '23', '554'],
      ['Momentum', '28', '48'],
      ['Adam', '24', '74'],
    ],
    { x: 5.7, y: 3.7, w: 7.03, colW: [2.43, 2.3, 2.3], fs: 16, rowH: [0.8, 0.5, 0.5, 0.5] },
  );
  src(s, `Own calculation, best of the tried learning rates. ${H.cites('polyak1964', 'kingma2015')}`, 5.7, 6.2, 7.03);

  s = D.deep(
    'D0.G3',
    'Text left',
    'One picture at a time: noise, and a limit',
    [
      'With one picture per step the slope is noisy. The weights never stand still at the bottom, they shake around it. **The larger η, the larger the shaking.**',
      'For our one sum over 48 numbers, a wide range of rates works: 0.003 to 0.03.',
      'Near 0.1 single pictures push the weights further away than they were. With 0.1 the weights got too large in **26 of 30** trainings, with 0.11 in all.',
    ],
    `NOISE AND LIMIT
Average miss after 20 rounds, middle of 30 starts: 0.0001: 32 mm; 0.001: 7.8; 0.003: 6.5; 0.01: 6.1; 0.03: 6.5; 0.08: 11.6 (5.8 to 37.6); 0.09: 14.7 (6.2 to 68.2). "Too large" means here: after 20 rounds the average miss is above 1,000,000 mm, or no number at all. With 0.1 this happened in 26 of 30 starts, with 0.11 and all larger rates that we tried in 30 of 30. With 0.09 it did not happen in 20 rounds. This does not prove that 0.09 is safe for longer trainings.
For one example with input x the squared loss has the curvature 2(|x|² + 1) in the direction of x. The step overshoots by more than it corrects if eta is above 1/(|x|² + 1). For our pictures this limit lies between 0.07 and 0.15. For steps with all pictures it is 0.105.
Robbins and Monro (1951): with steps eta_k that become smaller, so that their sum is infinite but the sum of their squares is finite, for example 1/k, the noise averages out.
In practice: a constant rate first, then a smaller one, for example along a cosine curve.
The batch size matters, too: with a batch of B independent examples the noise of the slope falls with the square root of B.`,
  );
  await H.fig(s, P('G3_rates'), 'Chart: the average miss after 20 rounds over the learning rate; lowest between 0.003 and 0.03; with 0.1 the weights get too large in 26 of 30 trainings, with 0.2 in all', {
    key: 'The range of good rates is wide, **and it ends suddenly**.',
    src: `Own runs, 30 random starts. Steps that get smaller: ${D.cite('robbins1951')}`,
  });

  // ───────────── G4
  s = D.deep(
    'D0.G4',
    'Text left',
    'Forwards: a network with nine numbers',
    [
      '//Here you calculate one complete training step of a network with pencil and paper.//',
      'Two inputs, two neurons, one output: 4 weights + 2 biases + 2 weights + 1 bias = 9 numbers.',
      '**Neuron 1:** 0.5 × 1 + 0.25 × 2 + 0 = 1',
      '**Neuron 2:** −1 × 1 + 1 × 2 − 0.5 = 0.5',
      '**Answer:** 2 × 1 + 1 × 0.5 + 0.5 = 3',
      'Right is 4. Error −1, loss 1.',
    ],
    `FORWARDS
Both sums are positive, so the bend changes nothing here. If one of them were negative, the output of this neuron would be 0, and the slopes of its own weights as well.
Notation: x inputs, W weights of the neurons (one line per neuron), b their biases, u = Wx + b the sums, h = max(0, u) the outputs, v and c weights and bias of the answer. y-hat = v h + c.
W = [0.5, 0.25; -1, 1], b = (0, -0.5), v = (2, 1), c = 0.5.
Loss for one example: L = (y-hat - y)² = (3 - 4)² = 1.`,
  );
  await H.fig(s, P('G4_forward'), 'Network with inputs 1 and 2, neurons 1 and 0.5, answer 3; the right answer is 4 and the loss is 1', {
    key: 'The network keeps the numbers in the circles. **The way back needs them.**',
  });

  s = D.deep(
    'D0.G4',
    'Text left',
    'Backwards: every slope from the one before',
    [
      '**Answer:** loss = error², so its slope is 2 × error = **−2**.',
      '**Weight 2** (neuron 1 to answer): −2 × what came through this line, 1. Slope −2.',
      '**Neuron 1:** −2 × the weight of its line, 2. Slope −4.',
      '**Weight 0.5** (input 1 to neuron 1): −4 × input 1. Slope **−4**.',
      'The pattern: the slope that arrives, times what stands on the line.',
    ],
    `BACKWARDS
All slopes: dv = (-2 x 1, -2 x 0.5) = (-2, -1), dc = -2. Neurons: dh = (-2 x 2, -2 x 1) = (-4, -2). Both sums were positive, so the bend passes the slope on unchanged. dW: neuron 1 (-4 x 1, -4 x 2) = (-4, -8), neuron 2 (-2 x 1, -2 x 2) = (-2, -4). db = (-4, -2).
One step with eta = 0.01: every number minus 0.01 times its slope. The new answer is 3.65, the loss falls from 1 to 0.122.
Our first check was the nudge: we changed each of the nine numbers by a tiny amount and compared. All nine slopes agree.
If several examples are in the batch, their slopes are averaged. If an output is used at several places, the slopes that come back from there are added.`,
  );
  await H.fig(s, P('G4_backward'), 'The same network with the slopes: answer -2, neurons -4 and -2, weights -4, -2, -8, -4, -2 and -1', {});
  H.formula(s, 'D0_eq_g4_chain', null, 5.7, 4.95, 7.03, 1.0, { fs: 18 });
  D.txt(s, 'This multiplication along the way is the **chain rule**. One step with η = 0.01, and the loss falls from 1 to 0.12.', { x: 5.7, y: 6.07, w: 7.03, h: 0.55, fontSize: 15 });

  s = D.deep(
    'D0.G4',
    'Text left',
    'The same for any number of layers',
    [
      '**δ** (delta) holds the slopes of the sums of layer l, one for each neuron.',
      'δ of a layer: take δ of the next layer, go back through its weights, multiply with the slope f′ of the bend: 1 above zero, else 0.',
      'The slopes of the weights: δ times the inputs of the layer.',
      '⊙ means: multiply number by number.',
    ],
    `ANY NUMBER OF LAYERS
u(l) = W(l) h(l-1) + b(l), h(l) = f(u(l)). delta(l) = dL/du(l). The slope for the biases is delta(l) itself.
Cost: the way back uses each weight twice, once to hand delta back and once for its own slope. So it costs a small multiple of the way forward. For our network 392 multiplications forward, 400 back (the slopes for the 48 inputs are not needed). In general the factor is a small constant (Baydin and others 2018).
Memory: all outputs h must be kept until the way back is done. That is why training needs much more memory than use.
At the corner of the bend there is no slope in the strict sense. Programs take 0 there.
Problem of deep networks: the way back is a product of many matrices, one for each layer. If these matrices make most vectors shorter, almost nothing arrives at the first layers. If they make them longer, the slopes explode. Remedies: the bend instead of the S-curve, shortcuts that add the input of a block to its output, normalisation, good start values.
A neuron whose sum is negative for all examples gets the slope 0. If its inputs are the fixed pixels and the steps are plain ones, it stays silent for ever ("dying ReLU"). In a deeper network the layers before it still change, so it can come back. In our 300 starts all 8 neurons became silent in two cases.`,
  );
  H.formula(s, 'D0_eq_g4_delta', null, 5.7, 1.35, 7.03, 1.2, { fs: 18 });
  D.table(
    s,
    [
      ['Our network, one picture', 'Multiplications, about'],
      ['Forwards', '392'],
      ['Backwards, all 401 slopes', '400'],
      ['The step', '401'],
      ['Nudging instead', '157,584'],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [4.43, 2.6], fs: 17, rowH: 0.48, align: ['left', 'right'] },
  );
  H.formula(s, 'D0_eq_g4_check', 'the nudge as a test: compare a few weights before you trust your own code', 5.7, 5.35, 7.03, 1.05, { fs: 18, split: 4.0, size: 14 });
  src(s, H.cites('rumelhart1986', 'baydin2018', 'lu2020'), 5.7, 6.5, 7.03);

  // ───────────── G5
  s = D.deep(
    'D0.G5',
    'Text left',
    'Move the picture, and the answers move along',
    [
      '//Here you see what a sliding filter gives you for free, and what it does not.//',
      'This filter has the weights **−1, 0, +1** on the red values. It answers at the left edge of the cup.',
      'When the cup moves five pixels, the answer moves five pixels. This property is called **equivariance**.',
      'It holds for every filter that slides pixel by pixel, away from the edges of the picture. No training is needed for it.',
    ],
    `EQUIVARIANCE
f(shift(x)) = shift(f(x)): first move the picture and then filter, or first filter and then move the result, gives the same.
It holds exactly for whole pixels and away from the edges of the picture. At the edge the filter looks beyond the picture, and one must decide what stands there. In this drawing the first and the last answer are set to 0. Our trained filter network repeats the pixel at the edge.
The final answer of the filter network is a place in mm. It should not stay equal and not "move along" in a list: it should grow by the shift, here by 100 mm.
The values: right neighbour minus left neighbour = 0.80 - 0.45 = 0.35 at two places. At the right edge -0.35, and the bend makes it 0.
Steps larger than one pixel (stride) and pooling break the property a little: a cup that moves by one pixel can then change the answer.
Turning and size are not included. A turned cup is a new pattern for the filter. That is why one shows turned and scaled pictures in the training (augmentation).`,
  );
  await H.fig(s, P('G5_shift'), 'Two rows of pixels with the cup at different places; below each the answers of the filter stand at the left edge of the cup', {});
  H.formula(s, 'D0_eq_g5_eq', null, 5.7, 5.15, 7.03, 0.95, { fs: 23 });

  s = D.deep(
    'D0.G5',
    'Text left',
    'Few weights, used at many places',
    [
      'i: place in the row. f: number of the filter. c: colour. k: left neighbour, itself, right neighbour.',
      'One filter has 3 × 3 = 9 weights and a bias. It is used at 16 places.',
      '**LeNet-5** of 1998 had about 341,000 connections, but only 60,000 different numbers to learn.',
      'In photos the filter has a second direction, for example 3 × 3 pixels.',
    ],
    `SHARED WEIGHTS
Our filter network: 4 filters x (9 weights + 1 bias) = 40, plus 4 weights that make one score for each place out of the 4 filter outputs = 44. A bias for the score is not needed, because softmax ignores it.
The scores go through softmax. The answer is the sum of share x place in mm. The places are known (10, 30, 50 ... mm).
Training: 400 pictures, 2,500 steps with Adam and batches of 16. The dense network of the exercise: 40,000 steps with one picture each. So the training effort differs.
The slope of a shared weight is the sum of its slopes at all places.
Strictly, the formula is a correlation: the filter is not turned around as in the mathematical convolution. For learned weights this makes no difference.
LeNet-5: 340,908 connections, 60,000 trainable parameters (LeCun and others, 1998).`,
  );
  H.formula(s, 'D0_eq_g5_conv', null, 5.7, 1.35, 7.03, 1.35, { fs: 20 });
  D.table(
    s,
    [
      ['Average miss in mm', '8 neurons, 401 numbers', '4 filters, 44 numbers'],
      ['Four colours, new pictures', '8.3 (5.6 to 49)', '1.0 (0.7 to 27)'],
      ['Four colours, only left; tested right', '94', '1.1 (0.8 to 26)'],
      ['Trained on red, tested on blue', '90', '[[a|74]]'],
      ['Trained on red, with a red box', '36', '[[a|12]]'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.55, 1.8, 1.68], fs: 15.5, rowH: [0.65, 0.5, 0.5, 0.5, 0.5] },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.65);
  D.txt(s, 'The place is built in, the colour is not. **It must still see blue cups to find them.**', { x: 5.9, y: 5.8, w: 6.65, h: 0.65, fontSize: 16, valign: 'middle' });
  src(s, `Own runs, 30 random starts. ${D.cite('lecun1998')}`, 5.7, 6.53, 7.03);

  // ───────────── G6
  s = D.deep(
    'D0.G6',
    'Text left',
    'Attention: a soft look into a row',
    [
      '//Here you see attention with 16 pixels, before lecture D3 uses it for words.//',
      'Each pixel gets a **score**: how well does it fit to what we look for?',
      'Softmax turns the scores into **weights** that add up to 1. The answer is the average of all places, weighted with them.',
      'Here the three red pixels get 0.32 each.',
    ],
    `ATTENTION
Example: cup at 190 mm. Scores: table 0.6, half covered pixels 3.5, red pixels 6.3. Softmax: 0.3175 for each of the three red ones, 0.0181 for the two half ones, 0.0010 for each of the other eleven. The picture shows rounded values.
Answer with the exact weights: 189.5 mm. The rounded ones of the picture would give 190.
Watch the word: these weights are calculated anew for every picture. The weights of a neuron are learned and then stand still.
The name attention is a comparison. The program does not concentrate on anything. It calculates an average with unequal shares.
A hard choice (only the pixel with the highest score) has no useful slope. The soft one has, so it can be trained.`,
  );
  await H.fig(s, P('G6_attention'), 'The 16 pixels with scores, weights and places in mm; the red pixels get weights of 0.32, the sum of weight times place is 189.5 mm', { key: 'These weights are calculated **anew for every picture**. The weights of a neuron stand still after the training.', fs: 17, src: OWN });

  s = D.deep(
    'D0.G6',
    'Text left',
    'Query, key and value',
    [
      '**Query q:** what we look for, a list of d learned numbers.',
      '**Key k:** what each pixel offers, d numbers made from its colour with learned weights.',
      'q · k: multiply in pairs and add, a number for “fits well”.',
      '**Value v:** what is collected, here the place in mm.',
      'Lecture D3 (D3.G1) uses the same formula with words.',
    ],
    `QUERY, KEY, VALUE
Our example: d = 4. The key of a pixel is K x (red, green, blue), with a learned table K of 4 x 3 numbers. The query is one learned list of 4 numbers. Together 16 numbers. The values are the known places.
Trained on 400 pictures of red cups, 30 starts: new red cups 2.7 mm (2.6 to 2.7); right half after a training on the left half 2.4 mm; blue cups 68 mm; red box 38 mm.
Why so exact? Every pixel is treated in the same way, so a place needs no examples of its own. That is the same advantage as with the filter. The price is the same, too: red is still the only thing it looks for.
Root of d: with random numbers of size 1 the product q k has the variance d. Without the division softmax would become almost a hard choice for long lists, and its slopes would vanish (Vaswani and others, 2017).
In a transformer every token has its own query, key and value, all three calculated from the token. In our example there is only one query.`,
  );
  H.formula(s, 'D0_eq_g6_share', null, 5.7, 1.35, 7.03, 1.25, { fs: 18 });
  D.table(
    s,
    [
      ['Trained on red cups', 'One sum, 49 numbers', 'Attention, 16 numbers'],
      ['New red cups', '6.0 mm', '2.7 mm'],
      ['Red cups, only left; tested right', '79 mm', '2.4 mm'],
      ['Red box beside the cup', '39 mm', '[[a|38 mm]]'],
      ['Blue cups', '81 mm', '[[a|68 mm]]'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [3.23, 1.9, 1.9], fs: 16, rowH: [0.65, 0.53, 0.53, 0.53, 0.53] },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.65);
  D.txt(s, 'Another plan of the network, **the same shortcut**: it looks for red.', { x: 5.9, y: 5.8, w: 6.65, h: 0.65, fontSize: 16.5, valign: 'middle' });
  src(s, `Own runs, 30 random starts. Formula: ${D.cite('vaswani2017')}`, 5.7, 6.53, 7.03);

  s = D.deep(
    'D0.G6',
    'Text left',
    'Sequences: handed on, or all at once',
    [
      'Words, sounds and movements come one after the other.',
      '**Recurrent networks** hand a memory from step to step. The error must also go back through all steps, and it easily fades away. The LSTM (1997) has gates against this.',
      '**Attention** connects every token with every other in one step. That costs n × n pairs.',
      'It does not see the **order**. So the position is added to each token.',
    ],
    `SEQUENCES
Order: swap two pixels in our attention example and swap their values with them. The answer stays the same. For our cup that is fine, because the place comes in through the value. For "the dog bites the man" it is not. So a number pattern for the position is added to each token before the first layer (position encoding), or the position enters the scores.
Cost: twice as many tokens, four times as many pairs. For long texts and films people use variants that skip pairs.
The picture shows attention without a mask: every token looks at all five, also at itself, 25 pairs. In a language model that writes, a token may look at itself and at the earlier tokens, not at later ones (causal mask), because the later ones are what must be guessed. Then 15 of the 25 pairs remain.
LSTM: Hochreiter and Schmidhuber describe in 1997 why the error signal shrinks or explodes when it is handed back through many steps, and propose cells with gates.
Transformer: Vaswani and others, 2017. How a transformer controls a robot arm: lecture D3 (part 1).`,
  );
  await H.fig(s, P('G6_sequence'), 'Left: five tokens, a memory is handed from one step to the next. Right: every token is connected with every other, without a mask', {
    key: 'Twice as many tokens: **four times as many pairs**.',
    src: H.cites('hochreiter1997', 'vaswani2017'),
  });

  // ───────────── G7
  s = D.deep(
    'D0.G7',
    'Text left',
    'Learning by heart proves nothing',
    [
      '//Here you see why a small training loss tells you so little about new pictures.//',
      '**ℓ** is the loss of one example, **𝔼** the average over all pictures that could come. We see only the n training pictures.',
      'The rest is the **gap**. Nothing in the training shows it.',
      'We gave 20 pictures **random answers**. The networks learned them, too.',
    ],
    `RANDOM ANSWERS
Right answers: 300 rounds. Random answers: 1,000 rounds, the answers of the 20 pictures were shuffled so that they have nothing to do with the cup. 8 neurons: training 2.6 mm (0.2 to 24.3). 64 neurons: 1.1 mm (0 to 6.1). New pictures: 68 and 66 mm, worse than always answering "middle" (50 mm). With the right answers, 1,000 rounds bring the training to 0.7 mm.
Zhang and others (2017) did this with large networks. With random labels for the 50,000 small photos of CIFAR-10 the training error became zero. With random labels for more than a million photos of ImageNet the network still gave the wanted label for 95.2% of the training photos. So the size of the network and a small training loss cannot explain why networks usually work on new examples.
Kept-back examples estimate the first term directly: with n test pictures the uncertainty falls with the square root of n. This is why every claim needs a test set.
What makes the gap small in practice: many examples, the right built-in knowledge (convolution), the way of training. A complete theory does not exist (state of December 2026).`,
  );
  H.formula(s, 'D0_eq_g7_gap', null, 5.7, 1.35, 7.03, 1.35, { fs: 21 });
  D.table(
    s,
    [
      ['20 pictures', 'Training', 'New pictures'],
      ['Right answers, 8 neurons', '2.9 mm (1.7 to 5.3)', '37 mm'],
      ['Random answers, 8 neurons', '2.6 mm (0.2 to 24)', '68 mm'],
      ['Random answers, 64 neurons', '1.1 mm (0 to 6)', '66 mm'],
      ['Always say “middle”', '', '50 mm'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.03, 2.3, 1.7], fs: 16, rowH: 0.5 },
  );
  D.card(s, 5.7, 5.55, 7.03, 0.85);
  D.txt(s, 'Random answers contain no rule. **They can only be stored.**', { x: 5.95, y: 5.55, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, `Own runs, 30 random starts. Idea of the test: ${D.cite('zhang2017')}`, 5.7, 6.53, 7.03);

  s = D.deep(
    'D0.G7',
    'Text left',
    'Known remedies, and a test whether they help',
    [
      '**Weight decay:** large weights cost extra. λ says how much. In each step every weight shrinks a little.',
      '**Stop early:** when kept-back pictures get no better.',
      '**Dropout:** switch off random neurons during the training.',
      'In our small world a small decay and stopping early changed **almost nothing**. A large decay was worse. More pictures helped.',
      'So test a remedy before you believe in it.',
    ],
    `REMEDIES
Our runs, middle of 30 starts, new pictures, four colours, 8 neurons. Weight decay after 300 rounds, for 20 and 50 training pictures: lambda 0: 36.9 and 18.6 mm; 0.0001: 36.9 and 18.7; 0.001: 36.7 and 18.5; 0.003: 37.2 and 18.3; 0.01: 36.6 and 20.9; 0.03: 38.5 and 31.3. Stopping early, with 25 kept-back pictures and at most 1,000 rounds: 36.3 and 18.3 mm; the last round of the same trainings gave 37.0 and 18.7. 400 pictures and also 300 rounds: 7.1 mm (5.2 to 48.9; in the bad start all neurons are silent). The spread between the starts (25 to 45 mm and 13 to 35 mm) is much larger than these differences.
Why did it not help here? The curve for new pictures falls and then stays flat. It does not rise again, so there is no good moment to stop. And 20 pictures do not contain the information for all places and colours.
This is no argument against the remedies in general. Krogh and Hertz showed in 1991 for simple cases when a small decay improves the result. Srivastava and others showed in 2014 gains from dropout on many collections.
The second formula: the slope of lambda w² is 2 lambda w, so the step contains the factor (1 - 2 eta lambda). With Adam the two forms are not the same any more.
Augmentation: change the training pictures in ways that do not change the answer, for example brightness. This is again built-in knowledge.`,
  );
  H.formula(s, 'D0_eq_g7_decay', null, 5.7, 1.35, 7.03, 1.2, { fs: 17 });
  D.table(
    s,
    [
      ['New pictures, four colours', '20 pictures', '50 pictures'],
      ['300 rounds, no remedy', '36.9 mm', '18.6 mm'],
      ['300 rounds, decay λ = 0.001', '36.7 mm', '18.5 mm'],
      ['300 rounds, decay λ = 0.03', '38.5 mm', '31.3 mm'],
      ['1,000 rounds, no remedy', '37.0 mm', '18.7 mm'],
      ['The same, stopped early', '36.3 mm', '18.3 mm'],
      ['With 400 pictures, 300 rounds', '7.1 mm', '7.1 mm'],
    ],
    { x: 5.7, y: 2.65, w: 7.03, colW: [3.43, 1.75, 1.85], fs: 16, rowH: 0.42 },
  );
  D.card(s, 5.7, 5.75, 7.03, 0.65);
  D.txt(s, 'Remedies use the examples better. **They add no information.**', { x: 5.9, y: 5.75, w: 6.65, h: 0.65, fontSize: 15.5, valign: 'middle' });
  src(s, `Own runs, 30 random starts. ${H.cites('krogh1991', 'srivastava2014dropout')}`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D0.G7',
    'Text left',
    'Double descent: larger can be better again',
    [
      '60 examples, and more and more adjustable numbers.',
      'With **60 numbers** a perfect fit is just possible, almost always in only one way. This one is wild between the examples: 179 mm.',
      'With 3,200 numbers there are many perfect fits. The method picks the one with the **smallest weights**. It is smooth: 13 mm.',
      'So “too many parameters” is no complete explanation for overfitting.',
    ],
    `DOUBLE DESCENT
Set-up: random neurons whose weights are not trained, only the last sum is fitted, by least squares. Among all perfect fits the one with the smallest sum of squared weights is taken. 30 starts. New pictures: 5 numbers 47 mm; 40: 30 mm; 60: 179 mm (41 to 8,755); 100: 21 mm; 3,200: 13 mm.
In the middle of the 30 starts the training error is zero from 60 numbers on. One start is an exception: its 60 random neurons were not independent of each other (rank 59), so no perfect fit exists, and 1.0 mm remains in the training.
Belkin and others described this in 2019 and called it double descent: the usual valley first, then a peak where the model can just fit all examples, and then a second way down.
The peak depends on the method. With weight decay it gets much smaller. Our networks that are trained step by step do not show it clearly.
Practical meaning: near the peak more parameters can hurt, and even more examples can hurt, if they move the peak to where you are. Far beyond the peak both help.`,
  );
  await H.fig(s, P('G7_double'), 'Chart: the miss on new pictures falls, has a peak of 179 mm at 60 numbers, and falls again to 13 mm at 3,200 numbers', {
    key: 'It also matters **which of the perfect fits** the method picks.',
    src: `Own calculation. Description of the effect: ${D.cite('belkin2019')}`,
  });

  // ───────────── G8
  s = D.deep(
    'D0.G8',
    'Title only',
    'Four ways to fool yourself with a test',
    null,
    `LEAKS
//Here you get a list of leaks, a check for scores, and names for the ways in which the world can change.//
1: near copies. Our films: the test said 5.2 mm, new pictures 20.0 mm.
2: the choice. Best of 30 trainings by 20 pictures, 2,000 repetitions, middle values: the 20 say 11.7 mm, 180 others 16.4 mm.
3: preparation. Example: subtract the average brightness of all pictures, including the test. Usually a small effect, sometimes a large one, for example when one chooses the best features with all data.
4: a sign that is there only in the data. Example: all pictures with a cup were taken by camera A, all without by camera B.
Kapoor and Narayanan (2023) list eight kinds of leakage. They collected reports from 17 fields with 294 affected papers.
A practical rule: write down the test and the way of dividing before you train. Then lock the test pictures away.`,
  );
  D.txt(s, '//Here you get a list of leaks, a check for scores, and names for the ways in which the world can change.//', { x: 0.6, y: 1.25, w: 12.13, h: 0.4, fontSize: 16 });
  D.table(
    s,
    [
      ['Leak', 'What happens', 'In our world', 'Remedy'],
      ['Near copies', 'The same cup is in training and test', 'says 5 mm, new cups say 20', 'divide by film, day, room, person'],
      ['The choice', 'The test was used to choose the best model', 'says 12 mm, other pictures say 16', 'a third box, used once'],
      ['The preparation', 'Averages or features were made with all data', 'not tested', 'prepare with training data only'],
      ['A sign from outside', 'The camera or the day tells the answer', 'not tested', 'ask how the pictures were made'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [2.3, 3.7, 3.03, 3.1], fs: 17, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  src(s, `Own runs, 30 random starts. More kinds: ${D.cite('kapoor2023')}`, 0.6, 6.0);

  s = D.deep(
    'D0.G8',
    'Text left',
    'Is a score of 0.9 right in 90 of 100 cases?',
    [
      'Sort the test pictures into five groups by their score for “cup”. Compare the average score of a group with the share that really shows a cup.',
      'On the green line both are equal. This is called **calibrated**.',
      'With shadows, our detector is not. Take all pictures with a score from 0.2 to below 0.4: their average score was 0.29, but **69%** showed a cup.',
      'The training had no shadows. The **calibration error**, the average distance over all groups, is 9%.',
    ],
    `CALIBRATION
The detector "cup, yes or no" of D0.5, trained without shadows, tested with shadows. 30 trainings.
Groups: average score 0.02, cup in 12% of the pictures; 0.29: 69%; 0.50: 79%; 0.70: 86%; 0.98: 99%.
In the formula: n_b pictures in group b, n in total. Middle of 30 trainings: 8.7% (4.6 to 13.8).
Guo and others sort in another way: by the confidence of the answer that the network gives, the larger one of p and 1 - p, and they compare it with the share of right answers. For us: average confidence 94.9%, right 88.2% (84.4 to 91.1), error with ten groups 6.7% (3.1 to 11.1). Always say which of the two you use.
On pictures like in the training the network was right in all cases, and both errors are 0.2%.
Guo and others (2017) found that large modern networks were too sure of themselves, and that one number, the temperature, repairs much of it: divide all scores by T before softmax, and choose T with kept-back pictures. There is no guarantee that this T also fits other kinds of pictures.`,
  );
  await H.fig(s, P('G8_calibration'), 'Chart: share of pictures with a cup over the score; the points lie above the line of equality', {});
  H.formula(s, 'D0_eq_g8_ece', null, 5.7, 4.95, 7.03, 1.1, { fs: 18 });
  src(s, `Own runs, 30 random starts. ${D.cite('guo2017')}`, 5.7, 6.3, 7.03);

  s = D.deep(
    'D0.G8',
    'Title only',
    'Three ways in which the world can change',
    null,
    `SHIFT
P(x, y) is the probability of a picture x together with its answer y. It can be split in two ways, and each part can change.
Input shift, also called covariate shift: P(x) changes, P(y | x) stays. Example: in winter many more of the pictures are dark. The same dark picture still means the same place. The best rule stays the same, but the network has few examples there. (This is exact only if nothing except the picture decides which pictures come more often.) Remedy: examples from the new situation; if both distributions overlap, one can give rare examples more weight.
Label shift: P(y) changes, P(x | y) stays: tables with a cup look as before, there are only fewer of them. Example: in the training half of the pictures show a cup, in the kitchen one of twenty. If this and the scores are right, they can be corrected: multiply the odds by the ratio of the new to the old odds.
Concept shift: P(y | x) changes. Example: the same picture means another answer, because the camera was mounted 40 mm further to the left. If one knows the shift, one can correct all old labels. If not, one must measure new ones.
Where do our blue cups belong? Many people call this an input shift, too, and lecture D5 does so. It is an extreme case: in practice the training has no picture that is similar. Then giving more weight to rare examples does not help, only new examples or built-in knowledge. And strictly, P(y | x) also changes a little: a noisy picture that is a bit redder at one place and bluer at another meant the first place in the old world, and means the second one in the new world. The three names are models. A real change is often a mixture.
WILDS (Koh and others, 2021) collects ten cases from practice, for example other hospitals, other camera traps, other years. In all of them networks were clearly worse on the new part.
How a robot notices the change at work, and learns again without forgetting: lecture D5.`,
  );
  H.formula(s, 'D0_eq_g8_shift', 'x: the picture. y: the right answer. Each part can change on its own.', 0.6, 1.35, 12.13, 0.95, { fs: 24, split: 7.6, size: 17 });
  D.table(
    s,
    [
      ['Name', 'What changes', 'With our cups', 'What helps'],
      ['Input shift (covariate shift)', 'P(x): other pictures. P(y | x) stays', 'many more dark pictures than before', 'examples of the new kind'],
      ['Label shift', 'P(y): other shares. P(x | y) stays', 'most tables are empty now', 'correct the scores'],
      ['Concept shift', 'P(y | x): the same picture, another answer', 'somebody moved the camera by 40 mm', 'correct the labels, train again'],
    ],
    { x: 0.6, y: 2.5, w: 12.13, colW: [2.2, 3.9, 3.13, 2.9], fs: 17, rowH: [0.55, 0.78, 0.78, 0.78] },
  );
  key(s, 'All three together are called **distribution shift**. Which one it is decides what you do.', 5.6, 0.8, 18);
  src(s, `Ten collections from practice: ${D.cite('koh2021')}`, 0.6, 6.55);

  await D.save(path.join(__dirname, '../decks/D0_How_Does_a_Robot_Learn_Anything.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
