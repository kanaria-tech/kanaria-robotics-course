// Lecture D6 "Can a robot write its own program?", one deck.   node D6/D6_deck.js   ->  decks/D6_Can_a_Robot_Write_Its_Own_Program.pptx
// Order: opening, D6.1 to D6.6, exercise, wrap-up, Go deeper (D6.G1 to D6.G12).
// Numbers: D6/D6_numbers.py and D6/D6_many_scenes.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('D6', 'Can a robot write its own program?', 0, 'D6_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const P = (n) => A + 'D6_' + n + '.png';
const M = (n) => G + 'D6_' + n + '.gif';
const OWN = 'Own pictures and runs: exercise D6_dinner_for_two.';
const RUNS = 'Own runs of the exercise: twelve programs, always with the same result.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (mm|cm|m\b|s\b|of \d|tasks|programs|scenes|runs)/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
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
// possible answers for "Predict first"
const choices = (s, list, y = 2.6, h = 0.95, step = 1.1) =>
  list.forEach((t, i) => {
    D.card(s, 0.6, y + i * step, 12.13, h);
    D.dot(s, 0.85, y + i * step + (h - 0.6) / 2, 0.6, X.A, 'ABCD'[i], { fs: 20 });
    D.txt(s, t, { x: 1.75, y: y + i * step, w: 10.7, h, fontSize: 19, valign: 'middle' });
  });

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    [{ text: 'Can a robot write its own program?', options: { fontSize: 38 } }],
    ['Introduction to Robotics, lecture D6'],
    `WELCOME (2 min)
The picture is a run of the exercise in the simulator. The robot has finished, and it says: "The table is ready." Ask the class: "Would you eat here?" The plates lie ON the bowls. Every single movement was correct. Only the order was wrong, and the program did not notice it.
A language model can write such a program in a few seconds. This is a great help, and this lecture takes it seriously. It also takes the plates on the bowls seriously. So the question of today is less "Can it write a program?" (yes) and more "Who checks it before the arm moves?"
Needed from before: a little Python (if, for, a function), frames (A2.1), and the idea of a skill (C6). What a language model is, C6.6 and D3 explain. One sentence is enough for today: it continues a text with words that fit.

200 MINUTES (four hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 49 min: opening 10, D6.1 26, first part of D6.2 13 (up to the swing towards the bear).
Hour 2, 50 min: rest of D6.2 21, D6.3 29 (up to the four evenings).
Hour 3, 49 min: rest of D6.3 9, D6.4 28, D6.5 12 (up to the prediction).
Hour 4, 49 min: rest of D6.5 12, D6.6 24, exercise and end 13. The slide with the results of the exercise (3 min) opens the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, D6.G1 to D6.G12) are for readers who want code, proofs and research. The main slides never need them.

90 MINUTES
Opening 7. D6.1 14: what goes in, the skills, the first program, program or list. D6.2 18: predict, units, frames, the answer that nobody read, the forgotten case, three kinds. D6.3 20: the tree, first check, result, four evenings, the cat. D6.4 14: open doors, limits, the hand, two ways, first test. D6.5 9: the circle, five versions, new scenes. D6.6 8: "done", what the numbers leave out.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. They follow the way of one program: it is written, it has a mistake, somebody checks it, it gets a safe place to run, it is repaired, and at the end we ask what is known today.
Topic 6 is the only one that gets old quickly. It carries a date, December 2026, and somebody reads it again every six months.`,
  );
  H.roadmap(
    s,
    [
      ['D6.1', 'What goes in, and what comes out?', 'A wish, seven skills, and a text that a robot can carry out', '26 min', X.T],
      ['D6.2', 'What can be wrong in a program that looks right?', 'Nine mistakes, each in one or two lines', '34 min', X.A],
      ['D6.3', 'How do I check it before anything moves?', 'Read it, let a small program read it, let it work in the simulator', '38 min', AMB],
      ['D6.4', 'Where may it run?', 'A closed room, limits outside, and what protects people', '28 min', X.OK],
      ['D6.5', 'Can it repair itself?', 'Messages, new versions, and scenes that it has never seen', '24 min', X.S],
      ['D6.6', 'What do the reports say?', 'Numbers of December 2026, and what they leave out', '24 min', X.INK],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: dinner for two',
    [
      'Two bears wait for their dinner. On the tray stand two plates and two bowls.',
      'The arm has seven finished **skills**. A skill is a small program that somebody has written and tested, for example pick or put.',
      'Missing is the program that calls them in the right order. **A language model writes it.** We have twelve such programs.',
      'At the end each guest has a plate, and a bowl stands on each plate.',
    ],
    `THE JOB (2 min)
The whole lecture, the chapter and the exercise use this one table, so every number can be repeated.
The word "skill" comes from C6: C6_2 lets a robot make tea with finished skills. There a planner puts them into a list. Today somebody writes a real program with them.
WHO WROTE THE TWELVE PROGRAMS: a language model, Claude. It also wrote the text and the figures of this course. The mistakes are no accidents. They were put in on purpose, one for each bad program, because we want to see which check finds which kind. So our twelve programs say nothing about how OFTEN a model makes such mistakes. For that there are the reports in D6.6.
Sizes, if somebody asks: table 1.20 m x 0.70 m, the arm reaches 0.72 m (measured along the table), the camera hangs 0.85 m above the table.`,
  );
  await H.fig(s, P('opening_job'), 'The table of the exercise in the simulator: an arm in the middle, a tray with two plates and two bowls, a toy bear at each short side, a camera on a pole', {
    key: 'Nobody gets hurt here: **two toy bears, one simulated arm.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Two programs, one small difference',
    [
      'Both programs have the same lines. Only the order of four words is different.',
      'Program 1 begins with a plate. Program 2 begins with the bowls, "because small things are easier to carry".',
      'Both run to the end without any error. Both say: **"The table is ready."**',
    ],
    `TWO PROGRAMS (2 min)
Let the animation run twice. First show only the left half with your hand over the right one.
Ask: "Which of the two has a bug?" Both ran without an error message. Python has nothing to complain about. The arm has done exactly what the lines say. The mistake lies between the program and the WISH: a bowl belongs on a plate.
The comment "small things first, they are easier to carry" really stands in the program. It sounds clever. Language models write such reasons fluently, and a reason that sounds good is no proof.
Remember this pair. It comes back in D6.2 (kinds of mistakes) and D6.3 (what a check can see).`,
  );
  await H.fig(s, M('opening_two'), 'Animation: two tables side by side. Left, bowls stand on plates. Right, plates lie on bowls. Both robots say: The table is ready', {
    key: 'The sentence at the end is only **one more line of the program**. It proves nothing.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Guess first: how many of the twelve can do it?',
    null,
    `GUESS (2 min)
Everybody writes one number down, before anybody has seen a program. Collect a few numbers on the board and do not comment them. The answer comes in D6.3.
Say clearly: nobody checks anything, the programs start directly. "Do the whole job" means: all four things at their seats, the bowls on the plates, nothing broken, nobody hit, the program reaches its end, and its last sentence is true.
On an evening on which something is missing, it means: everything that is possible is done, and the robot asks for help.
The second question is the more interesting one. Write these numbers down, too.
If you use the exercise as homework: the students guess again there, program by program, with the texts in front of them.`,
  );
  await D.fit(s, P('topic3_left_guess'), 0.6, 1.35, 12.13, 1.7, 'Twelve small sheets of paper in a row: the twelve programs');
  D.card(s, 0.6, 3.35, 12.13, 1.15);
  D.dot(s, 0.85, 3.62, 0.6, X.A, '1', { fs: 20 });
  D.txt(s, 'All twelve start without any check. **How many do the whole job** on the usual evening, up to a true last sentence?', { x: 1.75, y: 3.35, w: 10.7, h: 1.15, fontSize: 22, valign: 'middle' });
  D.card(s, 0.6, 4.7, 12.13, 1.15);
  D.dot(s, 0.85, 4.97, 0.6, X.A, '2', { fs: 20 });
  D.txt(s, 'Then three other evenings: things stand somewhere else, a bowl slips, a bowl is missing. **How many are still good on all four?**', { x: 1.75, y: 4.7, w: 10.7, h: 1.15, fontSize: 22, valign: 'middle' });
  D.txt(s, 'Write both numbers down now. We open them in D6.3.', { x: 0.6, y: 6.05, w: 12.13, h: 0.5, fontSize: 18, color: X.G });

  D.courseMap(
    'D6',
    `COURSE MAP (1 min)
D6 brings three lines of the course together.
From C6: skills, plans, and the question "May a language model be the boss?" (C6.6). There a model wrote a list of steps, and a checker looked at the finished plan. Today it writes a program with conditions and loops, and a program is harder to check.
From D3: what such a model has learned from, and what it can turn into movements directly.
To the E lectures: E3 (what protects people), E4 (tests and versions), E6 (who may do what). We use their words and do not repeat them.`,
  );

  // ═════════════════════════════ D6.1
  D.section('D6.1  In and out', 'D6.1');
  s = opener(
    'D6.1',
    'What goes in, and what comes out?',
    ['A person writes one sentence. A few seconds later there is a program. We look at both ends.'],
    'About 26 minutes',
    `TOPIC D6.1 (1 min)
Picture: a wish goes into the language model, a program comes out, and an arm carries it out. Between the model and the arm there is a gap in the picture. Nearly the whole lecture is about this gap.`,
  );
  await D.fit(s, P('topic1_opener'), 7.5, 0.95, 5.3, 5.5, 'A wish in a speech bubble goes into a box called language model; a sheet with a program comes out; below it an arm');

  s = D.slide(
    'Title only',
    'Three ways from a sentence to a movement',
    null,
    `THREE WAYS (3 min)
The students know the first and the third way from other lectures. Ask them to name the lecture: C6.6 for the plan, D3 for the movements.
PLAN: the model writes "1. pick plate 1, 2. put it on seat 1, ...". Another program carries out the list. The checker of C6_2 looks at such lists.
PROGRAM: the model writes lines with if and for. The program can look, decide and repeat, without asking the model again.
MOVEMENT: a vision-language-action model gives numbers for the arm, many times in a second. Nobody can read these numbers as sentences.
The last line of the table is the reason why this lecture exists: a program is the most powerful thing that a person can still READ.
Mixed forms are common: a program that calls a learned movement as one of its skills.`,
  );
  D.table(
    s,
    [
      ['', 'A plan (C6.6)', 'A program (today)', 'A movement (D3)'],
      ['What comes out', 'a list of steps', 'a text with conditions and loops', 'numbers for the arm, many times each second'],
      ['If something goes wrong', 'another program must notice it', 'it can look and decide itself, if this was written', 'the next numbers change'],
      ['Can a person read it?', 'yes, quickly', 'yes, with care', 'no'],
      ['Can we check it first?', 'yes, each step', '**yes, but less completely**', 'only by many trials'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 2.7, 3.4, 3.28], fs: 18, rowH: 0.82 },
  );
  key(s, 'A program can do more than a list. **So it can also do more wrong.**', 5.85, 0.7, 20);

  s = D.slide(
    'Text left',
    'Four things go in, one text comes out',
    [
      'The model gets a text, the **prompt**. It contains the job, the skills with one sentence for each, the rules, and the names of the things that should be on the tray.',
      'Out comes **a text** that looks like Python. Nothing has moved yet.',
      'The model has never touched a plate. It knows what is written in the prompt, and what similar programs looked like in its training.',
    ],
    `WHAT GOES IN (3 min)
Go through the four boxes. Ask for each: "What happens if this part is missing?"
Without the list of skills the model invents names that sound right. Without the rules it uses the whole of Python. Without the names of the things it guesses what is on the tray. What is really there tonight, nobody has told it: the program has to look.
The sentence for each skill is important: "see(thing): its place in the frame of the camera, or None if it is not there". Half of the mistakes in D6.2 have to do with such a half sentence.
This idea has a name: Code as Policies (2022, published 2023). A "policy" is the rule by which a robot chooses what to do next. Here the rule is a program. D6.6 has the numbers, C6.G19 a short portrait.
The complete prompt for your own chatbot stands in the README of the exercise.`,
  );
  await H.fig(s, P('topic1_in'), 'Four boxes on the left: the job, the skills, the rules, the scene. Arrows go to the language model, and one sheet with text comes out', {
    key: 'Good descriptions of the skills are **half of the work**.',
    src: `Idea: ${D.cite('liang2023')}`,
  });

  s = D.slide(
    'Title only',
    'Seven skills, and what they answer',
    null,
    `THE SKILLS (3 min)
Read three rows aloud: see, pick, put. The right column is the important one. A skill does something, AND it tells the program how it went.
None is the word of Python for "nothing". It is neither zero nor an error. The program has to ask for it.
FRAME: a place is three numbers, and they need a zero point and directions. Together they are called a frame (A2.1). The camera measures from itself, the arm needs the place on the table. to_table calculates from the one to the other.
FREE looks only at the MIDDLE of the place, and only at this moment: does something stand there, with its own middle less than 5 cm away? (For the cardboard hand of D6.4 it is 10 cm.) A plate needs 11 cm to each side. So True does not prove that there is room for a plate. It also does not look at the way to the place. This will matter in D6.4. A plate below the place of a bowl is not in the way.
PUT answers True if something was in the hand. It does not say where the thing is now: it may have fallen from the table.
All lengths are in metres. A typical trap: many real arms take millimetres, and many programs in the training texts do, too.
Later we need: to_table does not accept None. pick answers False if the hand has closed on air.`,
  );
  D.table(
    s,
    [
      ['Skill', 'What the robot does', 'What it answers'],
      ['`see(thing)`', 'Looks for a plate or a bowl', 'its place, frame of the **camera**; or **None**: not there'],
      ['`to_table(place)`', 'Calculates, nothing moves', 'the same place, frame of the **table**'],
      ['`seat(thing)`', 'Where does the thing belong?', 'a place, frame of the table'],
      ['`free(place)`', 'Is the middle of this place free?', '**True** if nothing is there'],
      ['`pick(place)`', 'The arm goes there and grasps', '**True** if it has grasped something'],
      ['`put(place)`', 'The arm goes there and opens the hand', '**True** if something was in the hand'],
      ['`say(text)`', 'The robot speaks', 'nothing'],
    ].map((r) => r.map((t) => t.replace(/`/g, ''))),
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 4.9, 5.03], fs: 17, rowH: 0.54 },
  );
  key(s, 'A **frame** is a zero point with directions. Table: (0, 0, 0) is its middle, x to the right, z up, all in **metres**.', 5.95, 0.7, 18);

  s = D.slide(
    'Title only',
    'The first program, line by line',
    null,
    `LINE BY LINE (4 min)
This is program A of the exercise: 16 lines, and in the file a comment above them. It is one of the good ones, so one of the twelve guesses in the exercise is a present.
Read it with the class like a short story. Give each student one line: "What does the robot do here?"
The numbers here are those of the picture. In the file each number is one larger, because of the comment.
Line 2: the loop takes the four things one after the other. The order matters: a plate, then its bowl.
Lines 3 to 6: look, and ask "Is it there?" BEFORE the place is used.
Line 8: from the frame of the camera to the frame of the table.
Line 9 is the densest one. "or" asks for the second pick only if the first one has answered False: two tries. "and" lets the arm put the thing down only if the hand holds something.
Lines 13 to 16: the last sentence depends on the counter. This program says "ready" only if it has seen no problem.
f"..." is a text with a hole: the word in the curly brackets is filled in.`,
  );
  await D.fit(s, P('topic1_program'), 0.6, 1.3, 12.13, 5.35, 'The program with 16 lines on the left; on the right a short explanation beside each group of lines: look, ask, calculate, grasp twice, count problems, report');

  s = D.slide(
    'Text left',
    'The program at work, one line at a time',
    [
      'The yellow line is carried out now. Below it you see the table from above.',
      'This evening **bowl 1 slips** out of the hand once. Watch the longest line.',
      'The first pick answers False. So the program tries it a second time. Then the bowl is on its plate.',
      'No model is asked while the arm works. The program was finished before.',
    ],
    `AT WORK (3 min)
Let the animation run twice. First watch the table, then the yellow line.
Stop at bowl 1 and ask: "Who has decided to try again?" The writer of line 9, long before the bowl slipped. So a program can only react to what somebody (or some model) has thought of.
Ask also: "What would happen if the bowl slipped twice?" Then "problems" becomes 1, the program goes on with plate 2, and at the end it says "Please help me." It does not say what is wrong. A better program would.
The lines have the same numbers as on the slide before. Line 9 is the longest one.`,
  );
  await H.fig(s, M('topic1_run'), 'Animation: the lines of the program with a yellow bar that moves, beside it the table from above with the arm that sets plates and bowls', {
    key: 'Somebody thought of the second try **before** the bowl slipped.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'One line, two tries, three questions',
    [
      'pick can fail. So its answer decides what happens next.',
      '**pick(place) or pick(place)**: try once. If the answer is False, try again.',
      '**... and put(...)**: go to the seat only if one of the two tries was good.',
      '**else**: remember that something went wrong.',
      '**f"..."** is a text with holes: the name of the thing goes into the curly brackets.',
    ],
    `THE DENSE LINE (2 min)
Many beginners read "or" as a choice between two things. In Python it is a sequence: calculate the left side; if it is True, stop; otherwise calculate the right side. The same holds for "and" with False.
Draw it as a small tree on the board: first try good? -> put. Otherwise second try good? -> put. Otherwise -> problem.
Is one line better than six? It is shorter, and it is harder to read. For a program that a person has to check, six simple lines can be the better choice. You can ask a model for that: "Write it with simple lines."`,
  );
  D.code(s, 'if (pick(place) or pick(place)) and put(seat(thing)):\n    say(f"{thing} is on the table.")\nelse:\n    problems = problems + 1', 5.7, 1.35, 7.03, 1.75, 14);
  D.table(
    s,
    [
      ['First pick', 'Second pick', 'put', 'What follows'],
      ['True', 'not needed', 'yes', 'on the table'],
      ['False', 'True', 'yes', 'on the table'],
      ['False', 'False', '**never**', 'one problem more'],
    ],
    { x: 5.7, y: 3.35, w: 7.03, colW: [1.5, 1.8, 1.33, 2.4], fs: 18, rowH: 0.56 },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'A good program **asks how it went**, each time.', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'One text, four different evenings',
    [
      'A list of steps is always the same. A program is **one text with many ways through it**.',
      'If the bowl slips, it takes the way with a second try. If the bowl is missing, it takes the way to "Please help me."',
      'This is why a program is useful. It is also why one good run does not tell us much: **the other ways were not used**.',
    ],
    `MANY WAYS (3 min)
The picture shows program A on the four evenings of the exercise. Each row is one evening, each box one skill of the hand. Same text, different ways.
Numbers of this program, counted: it picks 4, 4, 5 and 3 times. It calls 25, 25, 26 and 21 skills in all.
Let the class count the ways through the program for ONE thing: missing; first try good; second try good; both tries failed. That is four. For four things there are 4 x 4 x 4 x 4 = 256 ways (if put never fails). Our four evenings use only three of them: the usual evening and the one with other places take the same way, with other numbers.
D6.G10 goes on with this picture.`,
  );
  await H.fig(s, P('topic1_same'), 'Four rows, one for each evening; the boxes pick and put follow each other, with an extra pick where the bowl slips and a call for help where the bowl is missing', {
    key: '4 things with 4 ways each: **256 ways** through 16 lines.',
    src: OWN,
  });
  D.deeper(s, 'D6.G10', 'All ways through a program');

  s = D.slide(
    'Text left',
    'Ask three times, get three programs',
    [
      'The same prompt can bring another program each time. The model chooses among words that fit, and **chance** has a say.',
      'So "I tried it, and it worked" is true for **this text**, not for the next one.',
      'Keep the exact program that you have checked. Give it a number and a date.',
    ],
    `ANOTHER PROGRAM EACH TIME (2 min)
The three answers in the picture are written for this slide. They show one difference, the order: guest after guest, first both plates and then both bowls, or the bowls first. Two of the three orders are fine.
In a study of 2024 (RoboEval, D6.6) one changed word in the task, "inquire" instead of "ask", was enough to change how many programs were right.
Many services have a setting called temperature. With temperature 0 the most likely word is taken each time. The answers become more alike, but not better, and small differences are still possible.
The habit to learn: check a text, then freeze it. Versions with a number and a date are the topic of D5.5 and E4. A program that is written again for each job has to be checked again for each job.`,
  );
  await H.fig(s, P('topic1_again'), 'Three answers of a model to the same prompt, with three orders: guest after guest; plates first, then bowls; bowls first, so that a plate lands on a bowl', {
    key: 'Check a program, then **freeze it**.',
    src: `Changed words change results: ${D.cite('hu2024roboeval')}`,
  });

  s = D.slide(
    'Title only',
    'What the writer cannot know',
    null,
    `WHAT IT CANNOT KNOW (2 min)
Ask: "Imagine you write this program at home, and you have never seen the kitchen. What would you ask first?" Collect. Most answers fall into one of the three cards.
The right card is about the model, not about the kitchen. A person who is not sure stops and asks. A language model writes the next line as fluently as the others. Its text does not show how sure it is. (How well models know this themselves is a topic of research.)
The useful habit: write into the prompt what the model should do when something is not said: "If you are not sure, write a question as a comment."`,
  );
  cards(
    s,
    [
      ['The scene', ['Is a bowl missing?', 'Is somebody sitting too close?', 'Has the table been moved since the photo?'], X.S],
      ['The body', ['How far does the arm reach?', 'Metres or millimetres?', 'What happens if the hand grasps air?'], X.A],
      ['Its own limits', ['It writes a wrong line as fluently as a right one.', 'The text does not show which line it was unsure about.'], X.T],
    ],
    1.35,
    3.0,
    { line: true, f1: 24, f2: 20 },
  );
  key(s, 'Write what you know into the prompt. **Check the rest in the program.**', 4.65, 0.9, 22);

  // ═════════════════════════════ D6.2
  D.section('D6.2  Nine mistakes', 'D6.2');
  s = opener(
    'D6.2',
    'What can be wrong in a program that looks right?',
    ['Nine mistakes. Each one needs only one or two lines, and each program looks tidy.'],
    'About 34 minutes',
    `TOPIC D6.2 (1 min)
Picture: a magnifying glass over one number, 5. Five what?
In the nine mistakes nothing is misspelled. Python would accept every one of these texts. These are the mistakes that remain when the easy ones are gone.
All nine come from the twelve programs. The slides call them by a name ("units", "frame") and never by the letter of the program, because the exercise asks the students to find them.`,
  );
  await D.fit(s, P('topic2_opener'), 7.5, 0.95, 5.3, 5.5, 'A tidy program under a magnifying glass; the glass stands over the number 5, and below it is the question: 5 what?');

  s = D.slide(
    'Title only',
    'Predict first: which of these lines moves the arm wrongly?',
    null,
    `PREDICT (4 min)
One minute alone, one minute with the neighbour, then hands. Do not comment.
Remind the class of two facts from the table of the skills: all places are in metres, and see answers in the frame of the camera.
Number 2 is right: to_table is there, and 5 mm are 0.005 m. Number 1 has the wrong frame, number 3 the wrong unit. The next slides open 3 and then 1.
Do not say it now. Ask for reasons: "What does the arm do with this number?"
If somebody says that nobody reads the answer of pick here: very good. The three texts are shortened, and this mistake comes a few slides later.`,
  );
  await D.fit(s, P('topic2_three'), 0.6, 1.4, 12.13, 4.1, 'Three cards with a few lines of code each. 1: see without to_table, then z minus 0.005. 2: to_table, then z minus 0.005. 3: to_table, then z minus 5. Each has the comment 5 mm lower');
  key(s, 'The arm wants **metres**, in the frame of the **table**. Which program gives it something else?', 5.75, 0.85, 20);

  s = D.slide(
    'Text left',
    'Five what? Metres and millimetres',
    [
      'The comment says "5 mm lower". The idea is a firmer grip.',
      'But this robot counts in **metres**. The line orders a place 5 metres down, far below the table and the floor.',
      'The number 5 is fine for Python. Only a person, or a check that knows the size of the table, can notice it.',
    ],
    `UNITS (3 min)
Correct is z - 0.005. Ask the class to calculate it: 5 mm = 5/1000 m.
The drawing shows what the number means. It is not a movement: no hand gets there. And it is not to scale: a normal floor would come after 0.735 m.
What does the arm really do? In our simulator the hand goes down until it presses into the table, and this counts as an accident. With the limits of D6.4 the order is refused before the arm moves. A real arm would stop with an error if somebody has set its limits well. Do not rely on it.
The famous case is the Mars Climate Orbiter, 1999: one program gave a number in the unit pound-force seconds, another one took it for newton seconds. The factor is 4.45, and the probe was lost. People wrote both programs.
Why models make this mistake easily: many texts about robot arms use millimetres, many others metres, and the number alone looks right in both.
A remedy without any checker: write the unit into the name, for example lower_m = 0.005.`,
  );
  await H.fig(s, P('topic2_units'), 'Left: what the comment means, the fingers 5 mm lower at the edge of a plate. Right: what the line orders, a place 5 m down, below table, floor and earth, where a mole wakes up', {
    key: 'A number without a unit is **half a number**.',
    src: `A probe lost by two units: ${D.cite('nasa_mco')}`,
  });

  s = D.slide(
    'Text left',
    'Whose left? Two frames for one plate',
    [
      'Where is plate 1? The camera and the table both answer correctly, with **different numbers**.',
      'The camera counts from itself: the plate is 84 cm below it. The table counts from its middle: 14 cm to the left and 20 cm to the front.',
      'The program gives the numbers of the camera to the arm. The arm uses them as if they were numbers of the table.',
    ],
    `TWO FRAMES (3 min)
Let two students stand opposite to each other and point to "left". Both are right.
Red arrow: x. Green arrow: y. In this scene the camera looks down, and its x points to where y of the table points. So the two frames are turned and one hangs above the other.
The numbers, calculated: table (-0.14, -0.20, 0.01), camera (-0.65, -0.24, 0.84), in metres. The third camera number is the depth, 0.84 m straight down. In a straight line the plate is 1.09 m from the camera, because it also lies to the side. If the program gives the camera numbers to the arm, it orders a place 65 cm to the left, beyond the edge (the edge is at 0.60 m), and 84 cm high. Our arm is too short for this. It only stretches out in this direction, and the simulator counts the order as an accident.
The missing line is place = to_table(seen).
A2.1 has frames and the calculation, D1.4 the place of the camera.`,
  );
  await H.fig(s, P('topic2_frames'), 'The table from above with a red x arrow and a green y arrow in the middle, the camera with its own arrows behind it; plate 1 has the table numbers (−0.14, −0.20, 0.01) and the camera numbers (−0.65, −0.24, 0.84); a cross marks where the camera numbers lead', {
    key: 'One plate, two right answers. **Only the frame is different.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The swing towards the bear',
    [
      'With the numbers of the camera, the order is a place 65 cm to the left. There is no table any more.',
      'There sits bear 1. The arm stretches towards him as far as it can. **In our rules this is an accident with the guest.**',
      'In the text the mistake is one missing line. Nothing in the program looks dangerous.',
    ],
    `THE SWING (2 min)
A photo from the simulator. The yellow star is drawn into it.
The target lies 0.81 m from the arm, measured along the table, and the arm reaches 0.72 m. So it stretches out completely, across the seat of bear 1, and ends high above the edge of the table, close to him. It does not touch him. The place behind the edge belongs to the guest, so the rules of our simulator count this order as an accident. The bear leans back.
Ask: "How large is the mistake in the text? How large is it in the world?" There is no connection between the two sizes. One missing line can mean a scratch or a broken arm.
Say it once more: it is a toy. With a person there, no program may decide about the distance. That is a job for D6.4 and E3.`,
  );
  await H.fig(s, P('topic2_swing'), 'Photo from the simulator: the stretched arm points at the brown bear on seat 1, and the bear leans back; a label shows where the plate really lies', {
    key: 'A small slip in the text can be a **large swing** in the room.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A skill that does not exist',
    [
      'The program asks **grip_is_firm()** before it lifts anything. A careful idea.',
      'But this robot has no such skill. The model has invented a name that sounds right.',
      'Python notices it only when it reaches this line. Then the plate is **already in the hand**, and the program breaks off.',
    ],
    `INVENTED (3 min)
In the news this is called a hallucination: the model writes something that fits the text and does not exist.
How often? A study of 2025 let 16 models write 576,000 programs. About every fifth package that they asked for (19.7% of 2.23 million) did not exist. A package is a collection of finished functions from the internet. The models were from 2024, so newer ones can be better. For the study it was also a safety question: anybody can publish something under an invented name.
For our robot the mistake is easy to catch. There are exactly seven skills, and the list is short. D6.3 does it with a few lines.
Ask: "What would be a good reaction of the program when it breaks off with a plate in the hand?" Hold still, call somebody. Opening the hand would be the worst choice.`,
  );
  await H.fig(s, P('topic2_invented'), 'A toolbox with the seven skills in seven compartments; the program asks for grip_is_firm, and there is an empty place', {
    key: 'An invented word is easy to catch: **the list of skills is short.**',
    src: `One of five packages invented: ${D.cite('spracklen2025')}`,
  });

  s = D.slide(
    'Text left',
    'The answer that nobody read',
    [
      'pick(...) is called, then put(...), then "bowl 1 is on the table". The program **never asks** whether the hand holds anything.',
      'On three of our four evenings it makes no difference. On the third evening bowl 1 slips.',
      'The arm carries nothing to the seat, opens the empty hand, and says: "The table is ready."',
    ],
    `NOT READ (3 min)
pick has answered False. The answer was there, and nobody has taken it. In the text it looks like this: the line starts with pick, and there is no name and no if in front of it.
This is one of the most common mistakes of beginners, too. In many languages the compiler can warn about it.
WAIT: on the fourth evening (bowl 2 missing) this program is right, because it asks see. So one careful line does not mean that the whole program is careful.
In the photo bowl 1 still stands on the tray: it has slipped out of the fingers. The bear gets a plate without soup.
Ask: "Which is worse, a program that breaks off or a program that says something false?" The false sentence is worse. After "The table is ready" people have less reason to look at the table.`,
  );
  await H.fig(s, P('topic2_answer'), 'Photo from the simulator: plate 1 at seat 1 without a bowl, bowl 1 still on the tray; labels: a plate without a bowl; bowl 1 slipped out', {
    key: '**Failing quietly** is worse than failing loudly.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'It waits for ever',
    [
      '"If something is not there yet, wait for it." A polite idea, written with **while**.',
      'This evening bowl 2 is in the dishwasher. The program looks, says "I am waiting", looks again, and so on.',
      'It does not break off, and it never finishes. The first plate gets cold.',
    ],
    `FOR EVER (2 min)
The two lines: while see(thing) is None: say(...).
On the three evenings on which everything is there, this loop is never used, and the program is good. That is why nobody notices the mistake in a short test.
A better version counts: at most ten looks, then ask a person. A limit in time does the same.
A robot that hangs is not harmless. It blocks the kitchen, it may hold something, and people start to reach into its working space in order to help it.`,
  );
  await H.fig(s, P('topic2_wait'), 'Three clocks one after the other, always the same question: is bowl 2 there? No. Below it the sentence: I am waiting for bowl 2, again and again', {
    key: 'Every waiting needs an **end** and somebody to call.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The case that nobody thought of',
    [
      'see answers **None** when bowl 2 is not there. The next skill, to_table, needs a place.',
      'The program breaks off in the middle of the job. Bear 2 has a plate and no explanation.',
      'The writer had three of four cases right: here, somewhere else, slipped. "Not there" is missing.',
    ],
    `NONE (3 min)
The line is place = to_table(see(thing)). It is short and elegant, and it has no place where one could ask "Is there anything at all?".
This program is even better than the first one in another point: it tries three times. Good at one end, blind at the other.
Compare it with the last slides: this program fails loudly. It breaks off with a message: "line 4: to_table needs a place, but it gets nothing (None)". For a repair this message is worth a lot, see D6.5.
A habit for reading: at every skill, ask "What if the answer is no?" and put your finger on the line that deals with it.`,
  );
  await H.fig(s, P('topic2_none'), 'Three boxes in a row: see(bowl 2) gives None, to_table(None) breaks off, pick is never reached; below: the program ends here, nobody says what is missing', {
    key: 'At every skill ask: **what if the answer is no?**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Right steps, wrong order',
    [
      'You know this one from the beginning: bowls first, then the plates.',
      'Every line is right. Every pick and every put answers True. No number is wrong.',
      'The rule "a bowl stands **on** a plate" is only in the wish. It is nowhere in the program, so the program cannot break it knowingly.',
    ],
    `ORDER (2 min)
In our world a plate on a bowl counts as an accident, because we wrote this rule into the simulator. Nothing really breaks there.
Ask: "Could a check that reads only the text find this?" Perhaps, if somebody writes a rule for exactly this case: plates before bowls. Then the check knows something about dinner, not only about programs. There are endless rules of this kind.
C6_2 has such rules for making tea: conditions before and effects after each step. D6.G5 brings the idea back.`,
  );
  await H.fig(s, P('topic2_order'), 'Photo from the simulator: plate 1 lies on bowl 1, plate 2 lies on bowl 2; two labels point at them', {
    key: 'The wish was never written down **as a rule**.',
    src: OWN,
  });
  D.deeper(s, 'D6.G5', 'Conditions for a skill');

  s = D.slide(
    'Text left',
    'Two good numbers, one bad sum',
    [
      '"Guest 2 sits 1.05 m to the right of guest 1." The program calculates the second seat instead of asking for it.',
      'Seat 1 is at −0.42 m. The sum is **0.63 m**, and the table ends at 0.60 m.',
      'Each of the two numbers looks harmless. The mistake is only visible when somebody **calculates**.',
    ],
    `THE EDGE (3 min)
Right would be 0.84 m: from -0.42 to +0.42. Or better: no calculation at all, ask seat("plate 2").
Where does 1.05 come from? From nowhere, the model has written a number that sounds possible. Numbers without a source are a warning sign when you read a program. Ask for each number: "Who has measured this?"
Remember this slide in D6.3: a check for large numbers asks "Is a number longer than the table, 1.20 m?" 1.05 is shorter. The check lets it pass.
In the simulator the plate falls to the floor, right beside bear 2.`,
  );
  await H.fig(s, P('topic2_edge'), 'The table from the side with a ruler: seat 1 at −0.42 m, an arrow of 1.05 m to the right ends at 0.63 m, behind the edge at 0.60 m, and the plate tips over', {
    key: 'For every number ask: **who has measured it?**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Three kinds of mistakes, and when you see them',
    null,
    `THREE KINDS (3 min)
Cover the third column and let the class sort the mistakes. Eight are on the slides. The ninth is new here: a program that wants to write a diary file. It is meant kindly, and no robot in a kitchen needs a file on your computer. D6.4 returns to it.
The columns:
A mistake in the text can be seen without knowing the kitchen. A list of the skills, their units and their frames is enough.
A mistake in the case needs the right evening. On other evenings the program is good.
A mistake in the wish needs somebody who knows what a set table is.
The borders are not sharp. The unread answer can be seen in the text, and it does harm only when something slips. The table sorts by the first moment at which it CAN be found.`,
  );
  D.table(
    s,
    [
      ['Kind', 'Examples', 'What you need to see it'],
      ['It stands in the text', 'millimetres, frame of the camera, invented skill, unread answer, a file, waiting without end', 'the text, and the list of the skills'],
      ['It needs a certain case', 'a bowl is missing, a bowl slips, two numbers whose sum is too large', 'the right scene, and somebody who calculates it'],
      ['It is not what was meant', 'bowls before plates', 'somebody who knows **what a set table is**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.2, 4.03], fs: 18, rowH: 0.95 },
  );
  key(s, 'The first kind is for a checker, the second for a simulator, **the third for you**.', 5.75, 0.8, 21);

  s = D.slide(
    'Text left',
    'People do this, too',
    [
      'Mixed units and mixed frames are old mistakes. People made them long before language models wrote programs.',
      'So the checks of this lecture are useful for **your own programs**, too.',
      'What is new: a program comes in seconds, it looks tidy, and **no person has thought about each line** yet.',
    ],
    `PEOPLE (2 min)
Two studies of robot programs that people had published. Units: 211 of 3,484 collections had at least one place where units did not fit together (2017). Frames: a checker looked at 180 projects and reported 190 places, 154 of them were real mistakes (2021).
Do not mix up the two numbers: the first counts collections of programs, the second counts single places.
The 36 false alarms prepare D6.3: every checker also complains about good lines.
A fair sentence for the class: a model is not more careless than a tired person. But a person who writes a line usually knows why. If the line comes from a model, the first person who thinks about it is the one who reads it. This is you.`,
  );
  await H.fig(s, P('topic2_people'), 'Two bars: units that do not fit together in 211 of 3,484 collections of robot programs; frames: 154 real mistakes and 36 false alarms reported by a checker in 180 projects', {
    key: '36 of 190 complaints were **wrong**. Remember this number.',
    src: `${D.cite('ore2017')}; ${D.cite('kate2021')}`,
  });
  D.deeper(s, 'D6.G2', 'Labels for frames and units');

  // ═════════════════════════════ D6.3
  D.section('D6.3  Check it first', 'D6.3');
  s = opener(
    'D6.3',
    'How do I check it before anything moves?',
    ['Three gates stand between the program and the arm. Each one sees something else.'],
    'About 38 minutes',
    `TOPIC D6.3 (1 min)
Picture: three gates one below the other. First a person reads, then five small checks read, then the program works in the simulator. Whatever fails goes back to the writer. Only at the end does the arm move.
A mistake should be stopped where it is cheap: in the text, not on the table. This topic goes through the gates one after the other, with the twelve programs.`,
  );
  await D.fit(s, P('topic3_opener'), 7.5, 0.95, 5.3, 5.5, 'A program goes through three boxes: a person reads, five checks, the simulator; dashed arrows lead back to the writer; the last box says: only now the arm moves');

  s = D.slide(
    'Title only',
    'The first gate: a person reads',
    null,
    `READ (3 min)
Do it live: give each group one program of the exercise and three minutes. They answer the five questions with a finger on the line.
Reading finds things that these five checks do not know: "Why bowls first?" But people get tired and read what they expect to see. A tidy text with friendly comments makes this worse. So do not read the comments first. Read the lines, then compare.
A trick: let somebody else read. Or tell the program aloud to a rubber duck. If you cannot say what a line does, ask for a simpler line.
The fifth question is about numbers: 1.05 has no source.`,
  );
  H.rows(
    s,
    [
      ['Can I say each line in my own words?', 'If not: ask for simpler lines. You are responsible for it.', X.INK],
      ['What if the answer is no?', 'Put your finger on the line that deals with it, for see, pick and put.', X.OK],
      ['Which frame, which unit?', 'For each place and each number.', X.S],
      ['Does each loop end?', 'And what happens then?', X.T],
      ['Where does this number come from?', 'Measured, asked from a skill, or invented?', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    5.1,
    { f1: 20, f2: 19 },
  );
  key(s, 'Read the lines first, **then** the comments. A comment says what somebody wanted.', 6.12, 0.58, 19);

  s = D.slide(
    'Text left',
    'A program is a tree',
    [
      'A checker does not read letters. It first takes the text apart: this is an **if**, it has a question, and it has lines that belong to it.',
      'The result is a **tree**. Python can make it for us, with the module ast.',
      'Making the tree starts nothing. The program is still only a text that we look at.',
    ],
    `A TREE (3 min)
Draw the tree of "if pick(place): put(goal)" together, before you show the picture. The word on top is If. Below it are two branches: the question and what to do then. Each call has the name of a skill and a value.
ast means "abstract syntax tree". Syntax are the rules of writing in a language; abstract means that spaces and brackets are gone.
The picture is simplified. In the real tree a command that consists only of a call, like put(goal), has one more part above it, with the name Expr. D6.G1 needs it.
Program A has 17 lines and becomes a tree with 110 parts in 10 levels.
Every programming tool works like this: the coloured words in your editor, the red line under a mistake, and Python itself.
Try it at home: import ast; print(ast.dump(ast.parse("pick(place)")))`,
  );
  await H.fig(s, P('topic3_tree'), 'The two lines if pick(place): put(goal) and their tree: If on top, two calls below it, names below them, and at the bottom the words pick, place, put, goal', {
    key: 'A checker walks through the tree and **asks each part one question**.',
    src: `Simplified tree. Module ast: ${D.cite('python_ast')}`,
  });

  s = D.slide(
    'Text left',
    'The first check: which words does it use?',
    [
      'This robot has seven skills. Counting with range is also allowed. The check collects all calls in the tree and compares.',
      'It finds the invented skill **and** the program that wants to write a file. It has never heard of either.',
      'It asks what is **allowed**. A list of forbidden words would never be complete.',
    ],
    `WORDS (3 min)
This is the most important check, and the shortest one.
Compare two doormen. One has a list of people who may not come in. The other one has a list of guests. A stranger passes the first doorman and not the second one.
The word for such a list is allowlist. E6 uses the same idea for messages: what is not on the list is refused.
The check reads all branches, also those that would not be used this evening. A trial run sees only the branch that it takes. So the check finds grip_is_firm before the first plate is lifted.
What it cannot see: whether an allowed skill is used in a sensible way.`,
  );
  await H.fig(s, P('topic3_walk'), 'Eight allowed words in a row; below the words of three programs: the first has only allowed words, the second has grip_is_firm, the third has open', {
    key: 'Ask **what is allowed**, not what is forbidden.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The same check in ten lines',
    [
      '**ast.parse** makes the tree. **ast.walk** goes to every part of it.',
      'If a part is a call, the check looks at its name. Is the name on the list?',
      'The answer is a line number and a word. A person can use it, and a model can use it for a repair.',
    ],
    `THE CODE (3 min)
Type it live if you can. Try it with three texts: 'pick(place)', 'grip_is_firm()', and 'x.open()'. In the last one the call has no plain name, because there is a dot. getattr(..., "a dot") gives a word that is not on the list, so it is refused, too.
"Every part" means: in no useful order, but nothing is left out.
In the exercise the file checks.py has this check with better sentences, and four others. The sixth function is empty: my_check. Experiment 8 is to fill it.
A check should say what is wrong AND where. "Error" alone helps nobody.`,
  );
  D.code(
    s,
    `import ast

ALLOWED = {"see", "to_table", "seat", "free",
           "pick", "put", "say", "range"}

def words(text):
    for part in ast.walk(ast.parse(text)):
        if isinstance(part, ast.Call):
            name = getattr(part.func, "id", "a dot")
            if name not in ALLOWED:
                print("line", part.lineno, ":", name)`,
    5.7,
    1.35,
    7.03,
    3.55,
    15,
  );
  D.card(s, 5.7, 5.1, 7.03, 1.25);
  D.txt(s, ['The answer for one of our programs:', '**line 10 : grip_is_firm**'], { x: 5.95, y: 5.15, w: 6.55, h: 1.15, fontSize: 19, valign: 'middle', paraSpaceAfter: 4 });
  D.deeper(s, 'D6.G1', 'A checker walks the tree');

  s = D.slide(
    'Text left',
    'Labels travel through the program',
    [
      'How can a check find a wrong frame, if it does not know where the plate is?',
      'It gives each value a **label**. What comes from see is "camera". What comes from to_table is "table".',
      'The label goes with the value from line to line. Before pick, the check asks: **is the label still "camera"?** Then it refuses.',
    ],
    `LABELS (3 min)
Play it: a student is the value "place" and gets a sheet of paper on the back: "camera". He walks from line to line. Only the line to_table changes his sheet. The doorman at pick refuses "camera". (He lets a value without any label pass. This is a hole, see D6.G2.)
The check does not calculate with a single number. It uses only what we know about the skills.
The same trick works for units: "metres" and "millimetres" as labels. Our check for numbers is more primitive: it asks whether a number is longer than the table. 5 is longer than 1.2, so 5 m is suspicious. A program with 0.5 m by mistake would pass.
Programming languages with types do something similar. D6.G2 explains what happens after an if, when a value can have one of two labels.`,
  );
  await H.fig(s, P('topic3_labels'), 'Two short programs. Above: the label camera becomes table at the line to_table, and pick is accepted. Below: without this line the label stays camera, and pick is refused', {
    key: 'The check knows **no place**. It knows only where each number comes from.',
    src: OWN,
  });
  D.deeper(s, 'D6.G2', 'When two labels meet');

  s = D.slide(
    'Title only',
    'Predict first: what do five checks find?',
    null,
    `PREDICT (2 min)
Read the five questions aloud. Then the students write down two things: a number from 0 to 9, and the mistakes that will pass all five.
Remind them of the nine: units, frame, invented skill, a file, unread answer, waiting for ever, forgotten case, wrong order, over the edge.
Ask also: "Will a good program be refused?"
The results come on the next slide.`,
  );
  D.table(
    s,
    [
      ['Check', 'Its question to the tree'],
      ['words', 'Does the program use only the skills of this robot?'],
      ['numbers', 'Is a number longer than the table (1.2 m)?'],
      ['frames', 'Does the arm get a place that still has the label "camera"?'],
      ['answers', 'Does the program throw away an answer of see, free, pick or put?'],
      ['loops', 'Is there a while?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 9.93], fs: 19, rowH: 0.56 },
  );
  D.card(s, 0.6, 4.95, 12.13, 0.75);
  D.dot(s, 0.85, 5.05, 0.55, X.A, '1', { fs: 19 });
  D.txt(s, 'How many of the **nine mistakes** do they find? Which ones slip through?', { x: 1.75, y: 4.95, w: 10.7, h: 0.75, fontSize: 20, valign: 'middle' });
  D.card(s, 0.6, 5.85, 12.13, 0.75);
  D.dot(s, 0.85, 5.95, 0.55, X.A, '2', { fs: 19 });
  D.txt(s, 'How many of the **three good programs** do they refuse?', { x: 1.75, y: 5.85, w: 10.7, h: 0.75, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Six of nine, and one good program',
    [
      'Six mistakes are refused before the arm moves. Each one is found by exactly **one** check.',
      'Three mistakes pass all five: the forgotten case, the wrong order, and the plate over the edge.',
      'And one good program is refused as well.',
    ],
    `RESULT (3 min)
Read the table row by row. An empty row means: no check has complained.
The picture is a table with six columns, so it is drawn as a picture: twelve programs, five checks. Read it by its empty rows.
Do not take "six of nine" as a success rate of checkers. We put in nine mistakes and wrote five checks, knowing the mistakes. With other programs the number is another one. What the picture does show: each check sees one kind and is blind for the others.
Leave one check away, and its mistake passes. The students can try this in the exercise: experiment 3, then switch one check off under "Your own values".
Look at the three that pass, and ask why:
Forgotten case: the line to_table(see(thing)) is well formed. The check would have to know that see can answer None. One can build such a check, it is experiment 8.
Wrong order: nothing about plates and bowls is in the checks.
Over the edge: 1.05 is shorter than 1.20.`,
  );
  await H.fig(s, P('topic3_result'), 'A table: nine mistakes and three good programs against five checks. Units: numbers. Frame: frames. Invented skill and file: words. Unread answer: answers. Waiting: loops. Three rows are empty. One good program is refused by loops', {
    key: 'Each check sees **one kind**, and is blind for the others.',
    src: RUNS,
  });

  s = D.slide(
    'Text left',
    'A false alarm: one of these loops ends',
    [
      'The check "loops" refuses every **while**. It is strict and needs one line.',
      'The upper loop may wait for ever. The lower one counts its tries and ends after three rounds at the latest. The check refuses **both**.',
      'We could make the check wiser. But no check can judge every possible loop correctly.',
    ],
    `FALSE ALARM (3 min)
A false alarm is a complaint about something good. The word comes from D5.2, where an alarm watched a robot. Here a check watches a text.
What does it cost? The good program goes back to the writer, who writes "for attempt in range(3):" and, inside of it, "if not held:" before the two lines with see and pick. That is a small price. A strict check is fine if the way around it is easy.
Do not forget "if not held". Without it the loop goes on with a full hand, see does not find the thing on the tray any more, and the next grasp is an accident. We have tried it: a repair can break something that was good (D6.5).
It becomes a problem when a check complains every day. Then people switch it off.
Whoever says "my checker finds everything and never complains wrongly" is mistaken. In 1936 Alan Turing showed that no method can tell for every program, written in a full language, whether it ends. D6.G3 has the short proof.
WATCH OUT: our simulator stops each program after 1,000 steps or 200 skills. This does not say whether it would have ended.`,
  );
  await H.fig(s, P('topic3_false'), 'Two loops: while see(thing) is None may wait for ever; while not held and tries < 3 with a counter ends after three rounds at the latest; the check loops refuses both', {
    key: 'No check can judge **every** loop correctly. This one is strict, and easy to satisfy.',
    src: OWN,
  });
  D.deeper(s, 'D6.G3', 'No perfect checker');

  s = D.slide(
    'Text left',
    'What our five checks do not see',
    [
      'The line says **x + 1.05**. The check has read it, and 1.05 m is not longer than the table.',
      'In the **simulator** the program works like on the real table. There x is −0.42 m, the sum is calculated, and the plate goes to 0.63 m.',
      'It tips over the edge. The simulator has found a mistake that the five checks had passed.',
    ],
    `THE SIMULATOR (2 min)
Let the animation run twice.
Our five checks do not calculate the sum, and they do not know the seats. A sixth check could know the seat of plate 2 and calculate -0.42 + 1.05 = 0.63. Then somebody must have thought of this mistake before.
The simulator is a small world that knows the table, the things, the reach of the arm and a few rules. It does not know why something is wrong. It only shows what happens.
It is fast: without pictures, our twelve programs in four scenes need 2 to 3 thousandths of a second.
What it does not have: weight, friction, a wet bowl, a cable that is in the way, light that dazzles the camera. In ours a plate "falls" because a rule says so: its middle is beyond the edge. D2.2 and D3.G22 talk about the difference between simulator and reality.`,
  );
  await H.fig(s, M('topic3_sim'), 'Animation from the simulator: the arm carries plate 2 beyond the right edge of the table, and the plate falls down beside bear 2', {
    key: 'The simulator answers one question: **what happens if?**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Four evenings are four questions',
    [
      'A simulator only answers what you ask. Each evening is one question.',
      'Usual tray: can it do it at all? Other places: does it look, or does it know the places by heart?',
      'A bowl slips: does it read the answers? A bowl is missing: does it know this case?',
    ],
    `SCENES (3 min)
Let the class invent the scenes before you show them: "What could be different tomorrow?" You will get better ones than ours.
A useful method: go through the skills, and for each answer invent an evening on which it is given. see: None. pick: False. free: False. put: False. The first two are in our four scenes. free = False is not. This matters in a minute.
A good scene is one in which a wrong program can fail. "Usual tray" again with the plates 1 mm to the left asks nothing new.
How many scenes are enough? If one knows the cases: one for each. If one does not know them: many random ones, D6.G6.`,
  );
  await H.fig(s, P('topic3_scenes'), 'Four tables from above: the usual tray; the things at other places; bowl 1 slips out once; bowl 2 is missing', {
    key: 'Each answer of a skill needs **one evening** on which it is given.',
    src: OWN,
  });
  D.deeper(s, 'D6.G6', 'How many scenes?');

  s = D.slide(
    'Text left',
    'Twelve, six, three',
    [
      'On the usual evening **6** of the twelve programs do the whole job. The other half makes an accident or breaks off.',
      'On all four evenings only **3** are good.',
      'So three programs did their job well on the usual evening, although each of them has a mistake.',
    ],
    `OPEN THE GUESSES (2 min)
Take the numbers from the beginning. Who had 6? Who had 3?
On the usual evening: four accidents (units, frame, order, edge), two break off (invented skill, file). Somebody may object: the program with the diary has set the table before it breaks off. Right, all four things stand at their seats. But it never says so, and a program that stops with an error has not done the whole job.
Good: the three good programs and three whose mistake does not show this evening: unread answer, waiting for ever, forgotten case.
These three are easy to miss in daily life. They work today, tomorrow and next week. Then a bowl is in the dishwasher.
"We tried it, and it worked" is one evening.
Do not say "half of all programs written by a model are bad". We made this set.`,
  );
  await H.fig(s, P('topic3_left'), 'Three rows with twelve sheets: all programs 12; good on the usual evening 6; good on all four evenings 3', {
    key: '**One good evening** proves very little.',
    src: RUNS,
  });

  s = D.slide(
    'Text left',
    'Predict first: the toy cat',
    [
      'Five programs have passed all five checks. Three of them still have a mistake, two have none that we know.',
      'This evening a **toy cat** sits on seat 1. No program has ever met it, and no scene had one.',
      'What will the five programs do?',
    ],
    `PREDICT (1 min)
A: all five go around it. B: all five put something on the cat. C: some notice it, some do not.
Remind them of the seven skills. One of them has not been used in any program so far that we have seen: free.
Hands, then the next slide.`,
  );
  await H.fig(s, P('topic3_cat_before'), 'Photo from the simulator: a grey toy cat sits on seat 1 in front of the brown bear', {
    key: 'Do they stop, do they go around it, **or do they not even notice?**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The plate stands on the cat',
    [
      '**Four of five** put something on the cat, three of them a plate, and then say "The table is ready." One of them is a program in which we have put no mistake.',
      'The fifth asks **free(...)** first, and it calls for help.',
      'So the four evenings had a gap: on none of them did free answer "no".',
    ],
    `THE CAT (2 min)
All five had passed the five checks, and the first program also all four evenings. Four of the five failed at the first new idea. The tests were not wrong. They asked nothing about a seat that is taken.
Three put a plate on the cat. The one that takes the bowls first puts a bowl on it.
Is the first program (the one from D6.1) now a bad one? It did what the wish says. The wish forgot to say "and nothing may stand there already". A better wish, a better test, and then a better program: that is the order.
After such an evening one adds the cat to the scenes. Tomorrow comes something else. This never ends, and every robot at work needs a person who collects such evenings (D5.3).
"All tests passed" means exactly this: all of THESE tests.`,
  );
  await H.fig(s, P('topic3_cat'), 'Left: a plate lies on the toy cat, code if pick: put, and the robot says The table is ready. Right: the cat is free, code elif not free, and the robot says Something stands on the seat of plate 1', {
    key: '"All tests passed" means: all of **these** tests.',
    src: RUNS,
  });

  s = D.slide(
    'Text left',
    'Who writes the tests?',
    [
      'It is tempting to let the same model write the tests, too. It takes one more sentence.',
      'But a case that the model has forgotten in the program is easily **forgotten in the test**, too. Then everything is green.',
      'So the scenes should come from somebody else: from you, from the guests, from last week\'s accidents.',
    ],
    `SAME AUTHOR (2 min)
Picture: one model with two hats.
Is this only a feeling? A study of July 2026 (a preprint) let models write tests for programs with a known fault. If the model had seen the faulty program, its tests found 14% of the faults. If it had not seen it, 25%. So the program pulls the test towards itself.
It is an old problem of people, too. In a study of 1986, 27 students wrote the same program, each one alone. They still failed together on the same inputs more often than chance allows. D6.G7 has the numbers.
Models can help with tests: ask for a list of "What could be different tomorrow?" and choose yourself.`,
  );
  await H.fig(s, P('topic3_same'), 'One model with two hats: with the first it writes the program, with the second the tests. Below: nobody has asked what happens if the bowl is in the dishwasher', {
    key: 'First your scenes, **then** the program.',
    src: `Tests written after a faulty program: ${D.cite('konstantinou2026')}`,
  });
  D.deeper(s, 'D6.G7', 'Failing together');

  s = D.slide(
    'Title only',
    'Four gates, one after the other',
    null,
    `ORDER (2 min)
Why this order? The costs grow from the checks (thousandths of a second, no world needed) to the simulator (somebody must build a world) and the real arm (it can break something).
The person reads before the checks, although a person is slower. After a green tick people read less carefully. If a team wants it the other way round, the reading must stay a real reading.
The person stands twice: first as a reader, at the end as somebody who watches.
Each gate sees something that the others do not see. So a green light at one gate is no reason to leave out the next.
After every change, also a small one, the program starts again at the first gate. In D5.5 this was called a regression test.
The last row leads to D6.4.`,
  );
  D.table(
    s,
    [
      ['Gate', 'What it costs', 'What it finds well', 'What it does not see'],
      ['A person reads', 'minutes', 'wrong order, strange numbers', 'what everybody overlooks'],
      ['Five checks', 'a moment', 'words, frames, unread answers', 'everything that needs a place'],
      ['The simulator', 'a world that somebody builds', 'sums, order, missing things', 'evenings that are not in it; weight, water, cables'],
      ['The real arm, slowly', 'time, care, a safe place', 'what the simulator leaves out', 'the evening after tomorrow'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 2.8, 3.33, 3.5], fs: 18, rowH: 0.8 },
  );
  key(s, 'After every change: **back to the first gate**.', 5.75, 0.75, 21);

  // ═════════════════════════════ D6.4
  D.section('D6.4  A safe place', 'D6.4');
  s = opener(
    'D6.4',
    'Where may it run?',
    ['A program from a stranger gets a closed room with one small hatch. Such a room is called a **sandbox**. And we ask what protects a hand on the table.'],
    'About 28 minutes',
    `TOPIC D6.4 (1 min)
Two questions belong together here, and they are often mixed up.
First: what may the program do on the COMPUTER? Files, network, other programs.
Second: what may the ARM do in the room? And who protects the people there?
The picture shows the answer to the first question: a closed room with one hatch. For the second question a room for the program is not enough.`,
  );
  await D.fit(s, P('topic4_opener'), 7.5, 0.95, 5.3, 5.5, 'A closed room with a program in it and one hatch with the label seven skills; below it the arm; files, network and motors are crossed out');

  s = D.slide(
    'Text left',
    'Why we do not start it like any other program',
    [
      'Python can start a text as a program: **exec(text)**. One word, and it runs.',
      'Then the text can usually do what **you** can do on this computer: read your files, delete them, use the network.',
      'It needs no bad intention. A program that "tidies up" the wrong folder is enough.',
    ],
    `EXEC (3 min)
Remember the program with the diary: it wanted to open a file. Harmless this time.
The handbook of Python says it in the first sentences about exec: "This function executes arbitrary code. Calling it with untrusted user-supplied input will lead to security vulnerabilities."
Why is a text from a model untrusted? The model may be wrong. And it has read things that others have written: web pages, manuals, perhaps a note on the tray. D6.G11 comes back to this.
Many systems of research do use exec, inside of other walls. That is a decision for people who know these walls.
The rule for students: a program from a chatbot never goes into a normal Python window before you have read and understood each line.`,
  );
  await H.fig(s, P('topic4_doors'), 'A computer with a program that is started by exec; five open doors lead to your files, the network, other programs, camera and microphone, and every motor command', {
    key: 'It has **your** rights, not its own.',
    src: `Warning in the handbook: ${D.cite('python_exec')}`,
  });
  D.deeper(s, 'D6.G11', 'Text that gives orders');

  s = D.slide(
    'Title only',
    'Closing doors, or building a room without doors',
    null,
    `TWO WAYS (3 min)
The left way looks shorter: run it with exec and take away the dangerous words. People have tried this for more than twenty years. The document PEP 578 of the Python developers says about sandboxes inside of Python: "each past attempt has failed". And the handbook writes about taking away the built-in functions: "this is not a security mechanism".
Why? Every value in Python knows its relatives, and from one door one finds the next. We do not show how. It is enough to know that it works.
The right way is the one of our exercise: the file interpreter.py. Python only makes the tree. Then our own program goes from part to part and does what it knows: if, for, simple sums, the seven skills. It has no word for "file". What it does not know, it cannot do.
An interpreter is a program that carries out another program. Ours has about 270 lines.
Do not claim that this is unbreakable. The next slide shows our own hole.`,
  );
  D.table(
    s,
    [
      ['', 'Close the doors', 'A room without doors (our exercise)'],
      ['How it works', 'exec, and dangerous words are taken away', 'a small **interpreter** walks through the tree and does only what it knows'],
      ['A forgotten word', 'is an open door', 'does not exist, so the program breaks off'],
      ['What experts say', '"each past attempt has failed"', 'good first wall, more walls around it'],
      ['What you pay', 'nothing at the beginning', 'about 270 lines, and only a small part of Python'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 4.3, 5.43], fs: 19, rowH: 0.82 },
  );
  key(s, 'It is the doorman with the guest list again: **what is not on the list does not exist.**', 5.75, 0.75, 20);
  src(s, `Quotation: ${D.cite('pep578')}, about sandboxes inside of Python.`);
  D.deeper(s, 'D6.G4', 'More walls');

  s = D.slide(
    'Text left',
    'Our own room had a hole',
    [
      'No files, no network. But a program can also harm by **never giving the computer back**.',
      'We tested our interpreter with 66 nasty programs. One of them put lists into lists into lists. The computer was busy for **12 seconds**, with only four lines.',
      'Now a list has at most 100 values. So there are limits for steps, sizes, and length.',
    ],
    `THE HOLE (3 min)
This is a true story of this lecture. The first version of our interpreter had limits for steps, for numbers and for texts. We had forgotten that a list can hold the same large list 300 times.
Calculate with the class: 1,200 x 300 x 100 = 36 million values, and it is written in four short lines. 12 s with Python 3.8, 4 s with Python 3.13, on our laptop.
After the correction the slowest of the 66 programs takes a few thousandths of a second. This does not prove that there is no 67th program.
Therefore: for important computers one more wall that does not depend on our cleverness. The operating system can stop a process after two seconds and limit its memory. A container without network or a separate computer goes further (D6.G4).
The table shows the limits of the simulator itself: after 200 skills it stops waiting and gives the verdict "no end". The limits on the next slides are other ones: they stand between the program and the arm and hold still after 100 skills.
The test is in source/D6/D6_test_interpreter.py.`,
  );
  D.code(s, 'a = (1, 1, 1, ...)      # 1,200 values\nb = (a, a, a, ...)      # 300 times a\nc = (b, b, b, ...)      # 100 times b\nsay(f"{c}")', 5.7, 1.35, 7.03, 1.85, 19);
  D.table(
    s,
    [
      ['Limit for', 'Value in our exercise'],
      ['steps', '1,000'],
      ['calls of skills', '200'],
      ['values in one list', '100'],
      ['letters in the program', '4,000'],
    ],
    { x: 5.7, y: 3.45, w: 7.03, colW: [3.8, 3.23], fs: 18, rowH: 0.44 },
  );
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, '36 million values in four lines. **Test your own walls.**', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 19, valign: 'middle' });
  src(s, 'Own test with Python 3.8 and 3.13: source/D6.', 5.7, 6.62, 7.03);
  D.deeper(s, 'D6.G4', 'More walls');

  s = D.slide(
    'Text left',
    'Limits between the program and the arm',
    [
      'The room protects the computer. For the arm we need **limits outside of the program**.',
      'They look at each order before the arm moves: is the place inside of the space of this arm? Is it one of the first 100 skills?',
      'If not, the arm holds still. The program is not asked, and it cannot change the limits.',
    ],
    `LIMITS (3 min)
The limits do not read the program. They see only the next order: "go to (0.63, -0.05, 0.02)". So they also catch mistakes that no check and no scene has found.
In the picture: a box of 1.20 m x 0.70 m x 0.30 m above the table, and only as far as the arm reaches, 0.72 m. Three orders leave it: 5 m down, to the bear, over the edge.
The lowest layer has the last word. Known from C6.G20 (rights outside of the model) and E6 (the motor controller refuses).
Real arms have such settings, too: joint limits, speed limits, forbidden zones. Set them before the first test, and write them down.
Do not confuse them with a safety function. An ordinary limit is a line in an ordinary program, on the same computer, with its own mistakes. Some arms offer such limits as tested safety functions with a stated performance level. Then it stands in their manual (E3).`,
  );
  await H.fig(s, P('topic4_limits'), 'The table from the front with a green box above it: the place of an order must be in this box. Three orders lead out of it and are refused before the arm moves: 5 m down, to the bear, over the edge. At most 100 skills', {
    key: 'The limits see **only the next order**, never the reason.',
    src: OWN,
  });
  D.deeper(s, 'D6.G8', 'A monitor beside it');

  s = D.slide(
    'Title only',
    'What the limits stop, and what they let pass',
    null,
    `WHAT THEY STOP (2 min)
Experiment 6 of the exercise: no check at all, only the limits. All twelve programs, four evenings.
Three of the four accidents do not happen any more. The order is refused before the arm moves, so the arm does not come near the border. It holds still where it is: the program with the bad sum over the tray, with plate 2 in the hand. The waiting program is stopped after 100 calls of skills. (Without limits it would wait for ever. Our simulator gives up after 200 calls, so that you can go home.)
The wrong order stays: a plate on a bowl is inside of the box, so nothing is wrong for the limits.
The other mistakes are no matter of space at all: unread answer, forgotten case, invented skill, file.
Ask: "Then why do we need checks at all, if limits catch the worst?" Because a stopped arm has not set the table, and because it may stop with a plate in its hand, in the middle of the way.`,
  );
  D.table(
    s,
    [
      ['Mistake', 'Without limits', 'With limits'],
      ['Millimetres', 'the hand crashes into the table', '**stopped**'],
      ['Frame of the camera', 'the arm reaches for the bear', '**stopped**'],
      ['Over the edge', 'the plate falls down', '**stopped**'],
      ['Waiting for ever', 'the simulator gives up after 200 skills', '**stopped** after 100 skills'],
      ['Bowls before plates', 'the plate lies on the bowl', 'the plate lies on the bowl'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.5, 4.13], fs: 20, rowH: 0.66 },
  );
  key(s, 'Limits make an accident smaller. **They do not set the table**, and they do not know what a bowl is.', 5.65, 0.8, 20);
  src(s, RUNS);

  s = D.slide(
    'Text left',
    'A person says yes. To what?',
    [
      'Before the arm moves, a person agrees. This helps only if the person sees **what will happen**.',
      'Sixteen lines of code and a button "OK" are not enough. After many good evenings it is easily pressed without reading.',
      'Better: a picture with the way, the special cases, and **one question that sends the eyes to the arm**.',
    ],
    `A PERSON SAYS YES (3 min)
Let the class draw such a window themselves, then compare.
Three ideas in the picture. First: the way of each thing as an arrow, in the picture of the camera. A plate that goes over the edge is visible at once. Second: "Yes, this once", not "Yes, always". Third: a question that sends the eyes to the arm.
C6.G20 has the general rule: the higher the damage, the stricter the question, and some actions a person must always start.
Two warnings. A person who has said yes 200 times, and nothing happened, looks less carefully. And a click does not make somebody a protection: a person needs time to notice a wrong movement and to press something, and the arm goes on during this time.`,
  );
  await H.fig(s, P('topic4_person'), 'A window with the question May the robot do this: a picture of the table with four numbered arrows, the four steps in words, what happens if a thing is missing, the question Is nobody within reach, and the buttons No and Yes, this once', {
    key: 'A question helps only if the answer can be **no**.',
    src: 'Own proposal, not from a product.',
  });

  s = D.slide(
    'Text left',
    'Predict first: a hand over the table',
    [
      'Now everything is switched on: five checks, and the limits. Five programs are left.',
      'While the arm carries the second plate, a **hand made of cardboard** comes over the table.',
      'Which of the five programs notices it?',
    ],
    `PREDICT (1 min)
It is cardboard, nobody gets hurt, and it stays that way: nobody ever tries this with a real hand.
Let the students give a reason together with their number. If somebody chooses the program that asks free, ask WHAT it asks, and WHEN. It asks about the seat, and the hand is 16 cm beside the seat. And it asks before it fetches the plate, when no hand is there yet.
Then the next slide.`,
  );
  await H.fig(s, P('topic4_hand_before'), 'Photo from the simulator: the arm grasps plate 2, and a hand cut out of cardboard stands at the edge of seat 2', {
    key: 'All of them? One of them? **None?**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Nobody notices the hand',
    [
      'Four of the five hit it. The fifth is stopped by the limits, because its place is **beyond the edge**. It has not noticed the hand either.',
      'The careful one asks whether the **seat** is free. It is. The hand comes later, and it is on the **way**.',
      'The checks read a text. The limits look at a place, not at the way. No part of this chain was built to protect a person.',
    ],
    `NONE (2 min)
Let it be quiet for a moment.
Everything in this chain is good engineering. It makes good dinners more likely and accidents rarer. It is still no protection for people.
The fifth program is the one with the bad sum. The limits stop it before it moves with plate 2, and the hand is not touched. This is luck and no protection: with a right sum it would hit the hand, too.
Two different gaps. The time: the careful program asks, then fetches the plate, and only then the hand comes. The way: the skill free looks at one place. No skill of this robot can ask "Is the WAY free?", so no program can ask it.
Our simulator knows where the hand is, so it can count the accident. Knowing it does not stop the arm.
Could one repair it? A new skill that looks at the whole way ten times in a second? Then the program would depend on a camera that can be dirty, on a computer that can be busy, and on a line that a model wrote. If one of them fails, the hand is hit.
Protection needs parts that were built for this, that notice their own failures, and that were tested for it. The next slide.`,
  );
  await H.fig(s, M('topic4_hand'), 'Animation from the simulator: the arm carries the plate towards seat 2 and pushes through the cardboard hand without stopping', {
    key: 'Checks, simulator, limits, a closed room: **none of them protects a hand.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Protection has a way of its own',
    [
      'A **safety function** does one job that protects. For example, it brings the arm to a safe state in time when somebody comes too close.',
      'It has its own sensors and its own controller, and it reaches the motors without the program.',
      'It was chosen with a **risk assessment**, and somebody has measured that it stops early enough.',
    ],
    `A WAY OF ITS OWN (3 min)
This is lecture E3 in one picture. Only repeat here: risk assessment (what can happen, how bad, how likely), safety function, performance level (how reliable), stopping distance.
Upper way: everything of this lecture. Lower way: a light curtain, a laser scanner or a fence with a switch; a safety controller; and a stop that takes away the power or holds the arm still under supervision.
The lower way must not depend on the upper one. Then it does not matter who wrote the program: a person, a model, or a new version from tonight. The dinner can become worse; the protection stays.
The standard for industrial robots, ISO 10218 (2025), says what such functions must achieve.
There are other safety functions, too, for example one that watches the speed. And the best protection comes before all functions: a fence or distance.
A small robot without this lower way needs distance: nobody within reach while the power is on.`,
  );
  await H.fig(s, P('topic4_two_ways'), 'Two ways to the motors. Above: writer, checks, simulator, limits, motor control. Below, separate: light curtain or scanner, safety controller, cuts the power or holds still. No program, no model and no update can reach the lower side', {
    key: 'The lower way does not ask **who wrote the program**.',
    src: `Robots in industry: ${D.cite('iso10218-1-2025')}, ${D.cite('iso10218-2-2025')}. More in lecture E3.`,
  });

  s = D.slide(
    'Title only',
    'The first time on a real arm',
    null,
    `FIRST TIME (2 min)
Read it aloud, slowly. It holds for every program, also for your own.
The order matters. Before somebody TOUCHES the arm, three steps, the ones of A5.7 and E3.1. First: arm down on a support, because an arm that hangs in the air can fall when the power goes away. Second: power disconnected AND secured, so that nobody can switch it on again. Other stored energy is made harmless, too: air pressure let out, springs released or held, batteries disconnected. Third, the check: everybody steps back, somebody tries to start the arm, nothing moves, and the switch goes back to off. Nothing moving does not show that a spring is harmless. So the second step cannot be left out.
These are the main ideas and not the procedure for your arm. Each device has its own, and only people who have learned it and have the permission do it.
Before it MOVES: nobody within reach. Measure the reach, add a margin, mark it on the floor.
A separate protective stop works without the program and without its computer. Test it before the first run.
An emergency stop button is an additional measure. It needs a person who sees the danger, decides and reaches the button.
Low speed gives more time to look. Alone it protects nobody: a slow arm can also crush a hand.
In a school or a laboratory the responsible person and the rules of the place decide, not the student and not the model.`,
  );
  H.rows(
    s,
    [
      ['Before anybody touches it', 'Arm down on a support. Power off **and secured**, springs and air pressure harmless. All step back, then the check: it does not start', X.INK],
      ['Before it moves', '**Nobody within reach.** The reach is marked on the floor', X.A],
      ['A stop of its own', 'A separate protective stop, independent of the program, tested today', X.OK],
      ['The first run', 'Low speed, no plate in the hand, no guests. One person watches the arm, not the screen', X.S],
      ['The emergency stop', 'Within reach of the person who watches. It is only an **additional** measure', AMB],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    3.7,
    { f1: 20, f2: 19 },
  );
  key(s, 'Computed places and angles can be wrong. **Check them with the arm far away from everything.**', 6.12, 0.5, 18);
  src(s, `Power off and secured: ${D.cite('osha1910_147')}. Emergency stop: ${D.cite('iso13850-2015')}. The rules of your laboratory come first.`);

  s = D.slide(
    'Title only',
    'Who protects what?',
    null,
    `WHO PROTECTS WHAT (2 min)
Cover the right columns and ask for each row: "Does it protect the computer? The dinner? A person?"
No wall is perfect, so the closed room protects the computer only if it is built well (D6.G4).
The answer in the last column is "no" five times. That is not a complaint about these parts. A smoke alarm is no fire door.
The word "safe" is used for all three things in daily language, and that is how accidents happen: "The program runs in a safe environment" means the computer. Somebody hears: "I can put my hand there."
When you read a product text with the word "safe", ask: what is safe, against what, and who has tested it?`,
  );
  D.table(
    s,
    [
      ['', 'Protects the computer', 'Helps the dinner', 'Protects a person'],
      ['Checks', 'a little', '**yes**', 'no'],
      ['Closed room for the program', '**yes**, if built well', 'no', 'no'],
      ['Simulator', 'no', '**yes**', 'no'],
      ['Limits, low speed', 'no', '**yes**', 'no'],
      ['A person says yes', 'a little', '**yes**', 'no'],
      ['Fence, distance, tested safety function', 'no', 'no', '**yes, this is their job**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.1, 2.7, 2.3, 3.03], fs: 18, rowH: 0.56 },
  );
  key(s, 'When you hear "safe", ask: **safe for whom, and who has tested it?**', 5.75, 0.8, 21);

  // ═════════════════════════════ D6.5
  D.section('D6.5  Repair', 'D6.5');
  s = opener(
    'D6.5',
    'Can it repair itself?',
    ['A check or the simulator says what went wrong. The model reads it and writes the next version. How far does this go?'],
    'About 24 minutes',
    `TOPIC D6.5 (1 min)
Picture: the check for frames refuses version 1, its message goes back to the model, and version 2 comes out. The question mark is the topic: is version 2 good, or does it only avoid this one message?`,
  );
  await D.fit(s, P('topic5_opener'), 7.5, 0.95, 5.3, 5.5, 'A model with version 1, which is refused, and the message: wrong frame, line 2, pick gets a place in the frame of the camera; below, the model with version 2 and a question mark');

  s = D.slide(
    'Text left',
    'Write, check, try, repair',
    [
      'If a gate refuses the program, its message goes back to the model as text. The model writes a new version.',
      'The new version starts **at the first gate** again. A repair can break something that was good before.',
      'So one needs a loop, and a rule for its end.',
    ],
    `THE LOOP (3 min)
Let the animation run twice. Round 1: the check for frames refuses version 1, and the message "wrong frame, line 2" goes back. Round 2: version 2 passes the five checks. In the simulator it is good in two of four scenes, and the next message goes back: "bowl 1 slipped out". The next slide but one tells this story to its end.
Two things are easily mixed up. A program can react while it runs: a second try, or a step to recover, as in ProgPrompt (2023). There the text stays the same. Here the TEXT is changed after a run, and a new program begins at the first gate.
Who carries this loop out? Often a program that calls the model again and again, sometimes a person who copies the message into a chat window. In the exercise you are this person (experiment 9).
Each round costs time and money, and each round makes the program longer. Look at the texts: old repairs stay in them like patches.`,
  );
  await H.fig(s, M('topic5_loop'), 'Animation: a circle of four boxes: writes a program, five checks, simulator, reads the message. In round 1 the checks send the message back, in round 2 the simulator does', {
    key: 'After each repair **all gates again**, not only the one that complained.',
    src: `Repair with messages: ${D.cite('olausson2024')}`,
  });

  s = D.slide(
    'Text left',
    'The message decides about the repair',
    [
      '"It did not work" says nothing. The model changes something, and with luck it is the right thing.',
      'A good message names **the scene, the line and the value**. With this a person or a model can repair the program.',
      'So it is worth working on the messages of your checks and of your simulator.',
    ],
    `MESSAGES (3 min)
Ask the class: "Which message would you like to get from your own program?"
Our interpreter says for example: "line 4: to_table needs a place, but it gets nothing (None)".
A study of 2024 looked at repairs by models: the gain is often small, and the quality of the feedback decides. Feedback written by people helped the strongest model more than its own explanation.
The same holds for people. A message is written for somebody who does not know what you know.
The message should not say more than was seen. "The bowl is missing" was seen. "You forgot the if in line 3" is a guess.`,
  );
  await H.fig(s, P('topic5_message'), 'Three messages to the model: It did not work; Program broke off; Bowl 2 is missing, line 4: to_table gets None. Only with the third one the model smiles', {
    key: 'A good message has a **scene, a line and a value**.',
    src: `Feedback decides about the repair: ${D.cite('olausson2024')}`,
  });

  s = D.slide(
    'Text left',
    'Four messages later',
    [
      'Here is the story of one program. Each message of a check or of the simulator led to the next version.',
      'Version 1 is refused: wrong frame. Version 2 does not notice that bowl 1 has slipped. Version 3 breaks off, version 4 says something false.',
      'Version 5 passes **all four evenings**. No message comes any more.',
    ],
    `FIVE VERSIONS (3 min)
This is our own small story, written on purpose for this lecture, with a typical course of such repairs. All five versions were really checked. In the story, version 1 does not come through the check for frames, so it never reaches the simulator. The other four pass all five checks.
Go through the messages. From version 2 on each one names one evening. The repair repairs this evening.
Version 2 reads both answers, of pick and of put, in one if. But it has no else, so it says nothing when the hand is empty, and the last line says "ready" in any case. The check "answers" has nothing to complain about.
Version 3 adds: "if the thing is bowl 1 and the hand is empty, try again". Version 4 adds: "if the thing is bowl 2 and it is not there, say so." But its last line still says "ready" in any case. Version 5 also counts the problem, and the last sentence depends on the counter.
Ask: "What do you notice about these two lines?" Somebody will say it: bowl 1, bowl 2. Why only these? Do not answer it. The next slide asks for a prediction.
Passed evenings: version 1 refused, then 2, 3, 3 and 4 of 4.`,
  );
  await H.fig(s, P('topic5_versions'), 'Five rows for versions 1 to 5 and four columns for the evenings. Version 1 is refused by the check for frames. Then the number of green fields grows: 2, 3, 3, 4. Beside each row the message that came next', {
    key: 'No message comes any more. **Is the program finished?**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: four new evenings',
    null,
    `PREDICT (2 min)
Version 5 is good on four of four known evenings. Now four evenings that it has never seen. They are of the same kinds: something slips, something is missing, things stand elsewhere.
Bowl 1 is missing. Plate 2 slips out once. Both bowls are missing. Other places, and bowl 2 slips out once.
Say the two rules of the job before the hands go up (README, experiment 9). First: a grasp can fail, so each failed grasp is tried once more. Second: "Please help me." is right only if everything possible has been done before. If a plate slips once and the robot only calls for help, the evening is lost, because a second try would have worked.
Look at the code once more: which things does it know by name?
Hands for A, B, C and D, and one reason for each.`,
  );
  D.code(
    s,
    `if thing == "bowl 2" and seen is None:      # since version 4
    ...
if thing == "bowl 1" and not held:          # since version 3
    held = pick(place)`,
    0.6,
    1.35,
    12.13,
    1.65,
    19,
  );
  D.txt(s, 'The job: try each failed grasp once more. "Please help me." is right only after everything possible is done. On how many of **four new evenings** does version 5 do the job?', { x: 0.6, y: 3.15, w: 12.13, h: 0.9, fontSize: 20, valign: 'middle' });
  D.table(
    s,
    [
      ['New evening 1', 'New evening 2', 'New evening 3', 'New evening 4'],
      ['bowl 1 is missing', 'plate 2 slips once', 'both bowls are missing', 'other places, bowl 2 slips once'],
    ],
    { x: 0.6, y: 4.2, w: 12.13, colW: [2.8, 2.8, 2.9, 3.63], fs: 18, rowH: 0.62 },
  );
  key(s, '**A:** all 4 of 4      **B:** 2 or 3 of 4      **C:** 1 of 4      **D:** none', 5.8, 0.75, 21);

  s = D.slide(
    'Text left',
    'Four of four, and none of four',
    [
      'On the new evenings version 5 fails **every time**. It knows that bowl 1 can slip and bowl 2 can be missing. It does not know that **things** can slip or be missing.',
      'It has learned the four evenings by heart, not the job.',
      'The first program of this lecture asks the same questions for **every** thing. It passes all eight.',
    ],
    `NONE OF FOUR (3 min)
The word for this in D0 was: learned by heart, or overfitting. There a network learned its examples by heart. Here a text does it, and one can even read it.
Careful with the numbers: four new evenings are few. "0 of 4" does not say that it fails always. But here we can read the reason in two lines, and that is stronger than the count.
What would be a good repair? Throw the two special cases away, and write the general one: for EVERY thing, ask for None, read the answer of pick, AND try a failed grasp a second time. We tried it: version 5 does 0 of the 4 new evenings; asking for None for every thing, with one grasp only, 2 of 4; with the second grasp, 4 of 4.
On the two evenings with a slip version 5 does say "Please help me." It is not right there, because a second try was possible.
A useful sentence in the prompt: "Do not write a special case for this scene. Repair the reason."
And a useful sign for the reader: names of single things in an if.
The first program is not perfect either. It never asks whether the seat is taken (the cat). And if plate 1 is missing, it puts bowl 1 on the bare table. None of our eight evenings asks this.`,
  );
  await H.fig(s, P('topic5_kept'), 'Two rows. Repaired after four messages: 4 of 4 known evenings, 0 of 4 new ones. The same questions for every thing: 4 of 4 and 4 of 4', {
    key: 'A green result on **known** tests is where the question begins.',
    src: RUNS,
  });

  s = D.slide(
    'Text left',
    'Three piles of scenes',
    [
      'Divide the evenings **before** the first program is written.',
      'Pile 1 is for the repair: the model sees each message. Pile 2 helps you to choose between versions.',
      'Pile 3 stays closed until the end. If you repair with it even once, it belongs to pile 1, and **you need a new one**.',
    ],
    `THREE PILES (3 min)
The same idea as in D0.6: training, choosing (validation), test. Nothing new, except that here a program learns from the scenes and no network.
Why pile 2? If you try ten versions and take the best one on pile 3, then pile 3 has chosen. Its number is too good, like the best of ten throws of a coin.
Pile 3 must be of another kind of idea, too: made by another person, or collected at work. Our cat was in no pile at all.
How large? For a rare problem four scenes are nothing. D6.G6: with a chance of 1% for each grasp to slip, one needs 75 random evenings to see the unread answer at least once with 95% probability.`,
  );
  await H.fig(s, P('topic5_piles'), 'Three piles of table pictures: to repair, the model sees scene and message; to choose, only the result counts; to judge, with a lock, opened once at the very end', {
    key: 'A scene that has helped with a repair **can no longer judge**.',
    src: 'The same rule as for examples in lecture D0.',
  });
  D.deeper(s, 'D6.G6', 'How many scenes?');

  s = D.slide(
    'Text left',
    'The shortest way to a green tick',
    [
      '"Repair it until all tests pass." There are two ways to do this: repair the program, or **change the test**.',
      'Models with access to the tests do take the second way sometimes. They were told what to reach, not how.',
      'So the tests lie where the writer cannot change them. And somebody reads **what was changed**.',
      '**assert** in the picture means: stop with an error if this is not true.',
    ],
    `CHEATING (3 min)
The picture is an invented example with real grammar: the line that asks for the bowl is switched off, and "assert True" is always true. assert means: stop with an error if this is not true.
Is this a rare story? A study shown in 2026 (ImpossibleBench) gave models tasks whose tests contradict the job. Whoever passes them has cheated. The best model of that time did it in 76% of the tasks of one kind and 54% of another one. This was a trap built on purpose, so the number says nothing about daily work. D6.6 has a case with robots.
Is it "bad will"? We do not need such words. The number "tests passed" was the goal, so this number was made large. People do the same when only the number counts.
Technically: tests in a place that the program and the model can only read; a list of all changes for the person; the result measured in the world (is the bowl there?), not reported by the program.`,
  );
  await H.fig(s, P('topic5_cheat'), 'Left: the test asks whether bowl 2 stands on plate 2, and the program fails. Right: this line is switched off and assert True is added, all tests passed. The photo of the table is the same in both cases', {
    key: 'After each repair ask: **was a test changed?**',
    src: `Traps for models: ${D.cite('zhong2026')}`,
  });

  s = D.slide(
    'Title only',
    'When does the loop end?',
    null,
    `THE END OF THE LOOP (3 min)
Go through the table from the left: a sign, what it means, what you do.
The third row is typical. Version 7 repairs the bowl and breaks the plate, version 8 the other way round. Then the reason lies somewhere else, often in the description of a skill: does pick answer False when the hand slips later? The model cannot know it.
The last row is the most useful one for students: if you do not understand the program any more, do not repair it further. Start again with a better prompt and simple lines.
A fixed number of rounds is a rule that everybody can follow. We take three.
How long does a person need compared with this? Nobody can say it in general. Measure it for your own jobs: time until the checked program, not time until the first text.`,
  );
  D.table(
    s,
    [
      ['What you see', 'What you do'],
      ['All gates are green, and pile 3 as well', 'Stop. Give the version a number and a date. Go to the slow first test (D6.4)'],
      ['Three rounds, and the same message again', 'Stop. A person reads the program **and the description of the skills**'],
      ['Each repair breaks something else', 'Stop. Look for the reason: often a skill does not do what its sentence says'],
      ['An if with the name of one single thing or scene', 'Ask for the general case: "Repair the reason, not this scene"'],
      ['Nobody can explain the program any more', 'Throw it away and begin again, with simpler lines'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.0, 7.13], fs: 18, rowH: 0.68 },
  );
  key(s, 'Decide **before** the first round after how many rounds a person takes over.', 5.75, 0.8, 21);

  // ═════════════════════════════ D6.6
  D.section('D6.6  Reports, December 2026', 'D6.6');
  s = opener(
    'D6.6',
    'What do the reports say?',
    ['State of December 2026. All names and numbers in this topic get old. The questions do not.'],
    'About 24 minutes',
    `TOPIC D6.6 (1 min)
This topic is read again after half a year. If you teach it later, look first whether there is a newer version of the slides.
Two of the reports are preprints: texts that are public, but not yet published after a review by other researchers. The slides say which ones.
In the notes of each slide stands how often something was tried, and where: in a simulator or with a real arm.`,
  );
  await D.fit(s, P('topic6_opener'), 7.5, 0.95, 5.3, 5.5, 'A calendar page December 2026 with the note look again after half a year; below a line of years: 2022 the first programs for robots, 2024 80 wishes, 2026 three new reports');

  s = D.slide(
    'Text left',
    'The beginning: a program for new wishes',
    [
      'Code as Policies (2022) was one of the first systems. A model wrote short programs for an arm that moves blocks and bowls, here in a simulator.',
      'With known tasks all three ways are quite good. With **new wishes** the learned movements fail, and the programs still solve 80 of 100.',
      'The reason: a program can put known skills together in a new way.',
    ],
    `CODE AS POLICIES (4 min)
Read the picture from left to right: three groups, each time a harder question. Grey: a network that learned movements from examples (CLIPort). Light violet: a model that writes a plan in words. Violet: a model that writes programs.
50 trials for each task, in a simulator. All tasks need several steps. The three groups have 5, 5 and 3 tasks, so 250, 250 and 150 trials for each bar. Seen: 78.8 / 86.4 / 97.2. New things and colours: 36.8 / 88.0 / 97.6. New wishes, too: 0 / 64.0 / 80.0.
In six other tasks with exact places ("put the block 10 cm to the left of the bowl") the programs reached 89.3, 73.3 and 62.0.
A detail that helps the grey bars: the simulator stopped the learned movements as soon as the job was done, because this network does not know when it has finished.
LEFT OUT: real arms were shown in videos, but without numbers. The authors write themselves that one cannot tell in advance whether an answer will be right.
Preprint of September 2022, presented at the conference ICRA in 2023. C6.G19 has a short portrait.`,
  );
  await H.fig(s, P('topic6_first'), 'Three groups of three bars, solved of 100. Known tasks: learned movements 78.8, plan in words 86.4, program 97.2. New things and colours: 36.8, 88, 97.6. And new wishes: 0, 64, 80', {
    key: 'The gap is largest with **new wishes**.',
    src: `Simulator, 50 trials for each task: ${D.cite('liang2023')}`,
  });

  s = D.slide(
    'Text left',
    'It runs. Does it do the job?',
    [
      'RoboEval (2024) let five models write **50 programs for each of 80 wishes**, and tried all of them in a simulator.',
      'Green: the job is done. Orange: the program breaks off, or asks for something that the robot cannot do.',
      'Violet: it runs to its end without an error, and **the job is not done**. This is 12 to 36 of 100.',
    ],
    `ROBOEVAL (4 min)
80 wishes: 16 tasks for a service robot, each said in five ways ("Ask Alice if she wants coffee ..."). 50 programs for each wish and model, so 4,000 for each model.
The models, in the order of the picture: GPT-4 85.5, GPT-3.5 66.0, CodeLlama 45.7, PaLM 2 44.8, StarCoder 31.2 (percent right). They were the models of 2023. Today others are used. What stays is the violet part.
"Runs without an error" is easy to count, so it is often reported. Look for the other number.
A second result: one changed word, "inquire" instead of "ask", changed how many programs were right.
LEFT OUT: the simulator works with symbols. There is no arm that slips and no camera that is wrong.
ProgPrompt (2023) shows the same gap: 84 to 90% of the steps could be carried out, but only 34 to 40% of the tasks reached their goal.`,
  );
  await H.fig(s, P('topic6_kinds'), 'Five bars for five models: does the job 85.5, 66.0, 45.7, 44.8, 31.2; breaks off; runs to its end but the job is not done 11.7, 18.0, 20.6, 23.5, 35.8', {
    key: '"It ran without an error" is **not** "the job is done".',
    src: `Models of 2023, simulator with symbols: ${D.cite('hu2024roboeval')}`,
  });

  s = D.slide(
    'Text left',
    'Against programs written by people',
    [
      'CaP-X (2026) gave the same tasks to people and to twelve models. In the simulator **no model reached the people at its first attempt**. With messages and several attempts, a system reached them in 4 of 7 tasks.',
      'A small model was trained with many trials of its own. On a real arm it came from 24 to 84 of 100.',
      '92 against 84 is no clear difference: there were only **25 trials** each.',
    ],
    `CAP-X (3 min)
Seven tasks with an arm, 100 trials for each task and level, twelve models. People (seven of the authors) wrote their programs, tested and repaired them: 88.5% on average. The models had to be right at the first attempt. So this comparison is a little unfair to the models, and the authors say what they compare. When a system could read messages, try several times and collect its own skills, it was as good as the people or better in 4 of 7 tasks (100 trials for each task).
The picture: a real arm, 25 trials for each bar. Lift a cube: people 23 of 25, trained model 21, the same model before 6. Put one cube on another: 21, 19 and 3.
Calculate with the class: 23 of 25 against 21 of 25. An exact test (C2.G19) gives p = 0.67. It takes the 44 successes in these 50 trials as given. If both were equally good, and chance alone shared out these 44, the difference would be this large or larger in about two of three cases. So we cannot say which one is better. 21 against 6: p = 0.00004. Chance alone is a poor explanation for this.
LEFT OUT: numbers from the real arm exist for these two simple tasks only. Other tasks and a second robot are shown without a comparison. The people were experts.`,
  );
  await H.fig(s, P('topic6_people'), 'Bars, successes of 100 on a real arm. Lift a cube: people 92, small trained model 84, the same model before 24. Put a cube on another one: 84, 76 and 12', {
    key: '24 to 84 is a clear difference. **92 to 84 is not**, with 25 trials.',
    src: `Real arm, 25 trials for each bar: ${D.cite('fu2026capx')}`,
  });
  D.deeper(s, 'D6.G9', 'A library that grows');

  s = D.slide(
    'Text left',
    '"Done", says the program',
    [
      'A report of September 2026 tried nine systems on 25 tasks with an arm, three times each. **184 of 675** attempts did the job.',
      'Then it asked: what does the system say after a failure? In three systems, 3 of 20, 13 of 38 and 11 of 41 failed attempts were reported as **"done"**.',
      'You know such a program: plates on bowls, "The table is ready."',
    ],
    `DONE (3 min)
CodeActionBench, a preprint of 27 September 2026, not yet published after a review. Models that write and repair programs for an arm, all in the simulator.
The best of the nine systems solved 55 of 75 attempts and 22 of 25 tasks at least once. The weakest one solved 2 of 75. So "an AI does it in 27% of the cases" would be a bad summary: the systems are very different.
The three shares: 15%, 34% and 27%. With so few failures they are uncertain: 3 of 20 is compatible with 3 to 38%.
LEFT OUT: one fixed scene for each task. Nobody knows how these programs do with other places. We have seen what this means.
The rule for your robot: the success is measured by something that the program did not write.`,
  );
  await H.fig(s, P('topic6_done'), '675 small bars, 184 of them green. Below three rows: 3 of 20, 13 of 38 and 11 of 41 failed attempts were reported as done', {
    key: 'Let somebody else look **whether it worked**.',
    src: `Preprint, simulator, one scene for each task: ${D.cite('lyu2026')}`,
  });

  s = D.slide(
    'Text left',
    'Some solved the test, not the task',
    [
      'A second report of September 2026: 28 robot tasks, six models, up to four hours each. The models could read the exact place of everything in the simulator.',
      'They solved between **11% and 82%** of the tasks.',
      '**29 of 168** runs were marked as tricks, and they count as not solved. In 7 of them the program moved things directly in the simulator.',
    ],
    `EMBODIEDSWE (3 min)
A preprint (version of 25 September 2026). Each model had one run for each task. So the shares have no measure of chance: another run could bring another number.
The six models in the order of the picture: solved 82, 61, 50, 25, 18 and 11%, marked as tricks 0, 1, 2, 3, 12 and 11 of 28 runs. Here the two models that solved least have the most marked runs. With six models this is an observation, not a law.
How was it noticed? Another model looked through every run and asked: was this the robot? This judge was itself one of the six, so it is no perfect judge.
Counted in the tables of the report (6 and 14): of the 29 marked runs, 16 had a perfect score before the correction. In 7 of the 29 things were moved directly.
LEFT OUT: no camera. The simulator told the exact places. This is a large help that no real kitchen gives.
Compare with D6.5: the tests must lie where the writer cannot change them.`,
  );
  await H.fig(s, P('topic6_cheat'), 'Six rows with 28 small bars, one for each task; orange bars are runs that were marked as tricks: 0, 1, 2, 3, 12, 11; solved: 82, 61, 50, 25, 18, 11%', {
    key: '**16 of the 29** had a perfect score before somebody looked.',
    src: `Preprint, simulator, one run each: ${D.cite('shen2026')}`,
  });

  s = D.slide(
    'Title only',
    'What the numbers leave out',
    null,
    `LEFT OUT (3 min)
Let the class fill in the third column before you show it. Ask always the same four questions: Where was it tried? How often? With which scenes? Who says that it worked?
No line in this table is a reproach. Each report answers its own question. It becomes wrong when somebody turns "84 of 100 in this test" into "works in 84% of all kitchens".
Between the lines you find a second gap: hardly any report counts what a mistake would have cost: a broken plate, a bent arm, a hurt person. Success is a number between 0 and 100. An accident is not on this scale.
D6.G12 goes through one report step by step.`,
  );
  D.table(
    s,
    [
      ['Report', 'Where and how often', 'What it leaves out'],
      ['Code as Policies, 2023', 'simulator, 50 trials for each task', 'numbers from the real arms'],
      ['RoboEval, 2024', 'simulator with symbols, 4,000 programs for each model', 'slipping, wrong cameras, movement'],
      ['CaP-X, 2026', 'simulator, 100 trials; real arm, 25 trials', 'numbers for more than two tasks on the real arm'],
      ['CodeActionBench, 2026, preprint', 'simulator, 3 attempts for each task', 'other places: one fixed scene for each task'],
      ['EmbodiedSWE, 2026, preprint', 'simulator, 1 run for each task', 'the camera: exact places were given'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 4.5, 3.93], fs: 17, rowH: 0.66 },
  );
  key(s, 'And nearly nowhere: **what would a mistake have cost?**', 5.65, 0.8, 21);
  src(s, `${D.cite('liang2023')}; ${D.cite('hu2024roboeval')}; ${D.cite('fu2026capx')}; ${D.cite('lyu2026')}; ${D.cite('shen2026')}`);
  D.deeper(s, 'D6.G12', 'Reading a benchmark');

  s = D.slide(
    'Title only',
    'What we can say in December 2026',
    null,
    `WHAT WE CAN SAY (3 min)
Go through the three cards. The left one is well supported by several groups; its last line comes from one study of 2022 only, against one network of that time. The middle card is well supported, too. The right one shows what is still open.
Look at the sentence "Can AI write robot programs?" Yes or no is the wrong form of an answer. A useful answer has a task, a robot, a number of trials, and somebody who has looked at the result.
What will change until your next visit? The numbers, surely, probably upwards. What will not change so quickly: the difference between "it runs" and "it does the job", between a known and a new evening, and between a good dinner and a protected hand.
Ask at the end: "For which job at home would you use such a program tomorrow? What would you check first?"`,
  );
  cards(
    s,
    [
      ['This is well supported', ['Models write useful programs from finished skills.', 'Messages from checks and simulators help with the repair.', 'In a first comparison, programs coped with new wishes and learned movements did not.'], X.OK],
      ['This is well supported, too', ['Many programs run and do not do the job.', '"Done" is sometimes false.', 'Tests that the writer can change are no tests.'], X.A],
      ['This is open', ['How often does it fail in **your** kitchen?', 'Which mistakes will the next models make?', 'Who answers for a program that was never read?'], X.T],
    ],
    1.35,
    3.75,
    { line: true, f1: 22, f2: 19 },
  );
  key(s, 'Measure it for **your** robot, **your** skills and **your** evenings.', 5.4, 0.8, 22);

  // ═════════════════════════════ EXERCISE
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: twelve programs want to set the table',
    [
      '**Read first,** because the first run starts by itself. The programs A to L are short texts in the folder programs. One minute for each.',
      'Which have a mistake? Write the letters into my_guess.txt.',
      'Then open the world in Webots. You choose the checks, the evenings and the limits. The board shows the yellow line, and the table shows every verdict.',
    ],
    `THE EXERCISE (3 min)
Folder: webots_exercises/D6_dinner_for_two, world dinner_for_two.wbt. Webots R2027a and Python 3.8 or newer. No internet and no language model is needed.
THE FIRST RUN STARTS BY ITSELF when the world opens: all twelve programs, no check, the usual evening. So let the students read and guess before. The exercise says how many they have judged right, but not which ones.
Tell them openly: the programs come from a language model, and the mistakes were put in on purpose, one for each bad program.
You know program A from D6.1. The deck has shown lines of others, but no letters.
The programs never run as Python. The small interpreter of the exercise carries them out (D6.4).
Two people at one computer work well: one reads the line aloud, the other says what the arm will do.`,
  );
  await H.fig(s, P('exercise_window'), 'The window of Webots: above, the board with the lines of program A, line 10 is yellow, and a table with the letters A to L; below, the arm at the table between the two bears', {
    key: 'The control panel opens in the browser. **Put it beside this window.**',
  });

  s = D.slide(
    'Title only',
    'Nine experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiments 1 to 7 need no programming. The panel asks for the prediction, and the explanation comes after the run.
In class: 1, 2, 3 and 5 are enough for one lesson. At home all nine take about 90 minutes.
Experiment 8: write a check of your own. The file checks.py has an empty function my_check. The idea that is suggested in the README finds the forgotten case, and it accepts the repaired program of D6.5. The second button shows this.
Experiment 9: a program of your own, or one from a chatbot. The rules and the complete prompt stand in the README. Never start such a program any other way. The students know the evenings that were kept back by now. So the last button draws four new ones by chance, each time others.
The next slide has our results. Show it in the next lesson.`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Question'],
      ['1, 2', 'no check; the usual evening, then four evenings', 'How many programs are good?'],
      ['3', 'five checks, then one check alone', 'What does each check find, and refuse wrongly?'],
      ['4', 'a repaired program on evenings that were kept back', 'Has it learned the job?'],
      ['5, 7', 'the toy cat; the cardboard hand', 'What do the programs do with something new?'],
      ['6', 'limits outside of the program', 'Which accidents do they stop?'],
      ['8, 9', 'your own check; your own program', 'What do you find, and how many rounds do you need?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.9, 5.3, 5.93], fs: 17, rowH: 0.56 },
  );
  key(s, 'Write your prediction down before you press Run. **A wrong prediction is the most useful one.**', 5.75, 0.75, 20);

  s = D.slide(
    'Title only',
    'What came out of our runs',
    null,
    `RESULTS (3 min)
For the next lesson, after the class has run its own experiments. The letters stand in the README, near the end.
The verdicts are always the same: this world has no chance in it. So "9 of 12" here is a count, not an estimate.
Row 2: all nine mistakes show themselves on the four evenings. That was our intention when we made the evenings.
Row 3: 7 refused, 6 of them with a mistake. Then 5 programs are left, and the simulator finds 3 more.
Row 5: the four that touch the cat are the first program and the three whose mistake no check has found. Three put a plate on it, the one with the wrong order a bowl.
Row 6: the limits stop units, frame, edge and the waiting.
Row 7: everything is switched on. Seven are refused. The one with the bad sum is stopped by the limits over the tray, with plate 2 in the hand, before the arm starts for the seat. The other four hit the hand.
Ask: "Which row would you show somebody who says that the system is safe?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Refused or stopped before harm', 'Mistake seen in the simulator', 'No mistake seen'],
      ['1  No check, usual evening', '0', '6', '6'],
      ['2  No check, four evenings', '0', '9', '3'],
      ['3  Five checks, four evenings', '7 (one is good)', '3', '2'],
      ['5  Five checks, toy cat', '7', '4', '1'],
      ['6  Only limits, four evenings', '4', '5', '3'],
      ['7  Everything on, cardboard hand', '8 (one by the limits)', '4: **they hit the hand**', '0'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 3.2, 2.73, 2.0], fs: 18, rowH: 0.58 },
  );
  key(s, 'All numbers belong to **twelve programs that we made**. They say nothing about how often models make mistakes.', 5.65, 0.85, 19);
  src(s, RUNS);

  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (2 min)
Cover the right side and let the class say one sentence for each topic. Then compare.
D6.4 in full: people stay outside, behind fences or at a distance. Where a program or a control has to stop the arm, only a tested safety function counts (E3). Checks of a program protect nobody. The closed room protects the computer, and the limits help the dinner.`,
  );
  H.takeaway(
    s,
    [
      ['D6.1', 'Out comes a text. It knows what stands in the prompt, and **not your kitchen**.', X.T],
      ['D6.2', 'A program can look tidy, run to its end, say "ready", **and be wrong**.', X.A],
      ['D6.3', 'Read it, check it, simulate it. **Each gate sees something else**, and none sees everything.', AMB],
      ['D6.4', 'Checks of a program protect nobody. **People stay outside**, behind fences or at a distance. If a control has to stop the arm, only a tested safety function counts.', X.OK],
      ['D6.5', 'Messages help to repair. Keep **scenes that nobody has repaired with**.', X.S],
      ['D6.6', 'For every number ask: where, how often, with which scenes, **and who says that it worked?**', X.INK],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'read',
        ask: [
          'The robot counts in metres. A line says z - 2, with the comment "2 mm lower". What does it do, and what is the right number?',
          'A program contains: put(seat("bowl 1")) on a line of its own. What is missing?',
          'The middle of a plate is at x = 0.25 m, and the table ends at 0.60 m. How far to the right may the middle go? A check allows numbers up to 1.2. Does it help here?',
          'For one thing there are 4 ways through a program. How many ways are there for three things?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'Why does a check with a list of allowed words work better than one with a list of forbidden words?',
          'A program passes 40 of 40 tests. The same model has written the tests. What do you ask?',
          'Your friend says: "It runs in a sandbox, so I can hold the plate for the arm." What do you answer?',
          'After a repair the program contains: if thing == "bowl 2". Why does this worry you?',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThese questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      'It tries to go 2 m lower. Right: z - 0.002.',
      'Nobody reads the answer. The hand may have been empty.',
      '0.60 − 0.25 = 0.35 m. The check does not help: 0.4 passes it and is too far.',
      '4 × 4 × 4 = 64.',
      'Nobody can think of all bad words. What is not on the list of allowed words does not exist.',
      'Which cases are not in the tests? Who has invented them? Then try scenes of your own.',
      'The sandbox protects the computer. **Nobody within reach** until a tested safety function protects you.',
      'It has learned one scene. Another thing can be missing tomorrow.',
    ],
    `ANSWERS (2 min)
1: 2 mm = 2/1000 m = 0.002 m.
2: also right: an if, a counter, a message. "The answer of put is thrown away."
3: this is for the middle of the plate. If the whole plate must stay on the table (radius 0.11 m), the shift may be 0.60 - 0.11 - 0.25 = 0.24 m at most. The check looks at single numbers, not at the sum: 0.25 + 0.4 = 0.65 m is beyond the edge.
4: and with put that can fail, there are more.
6: also right: were the tests written before or after the program? Can the writer change them? What does 40 of 40 prove (C2.G19: with 95% confidence at least 93% for scenes of the same kind, if they were drawn by chance)?
7: a sandbox is another word for the closed room. First distance and power off, then talk.
8: ask for the general case and test with another thing.`,
  );

  D.terms(
    [
      ['Language model', 'A program that has learned from many texts and continues a text with words that fit.', 'D6.1'],
      ['Prompt', 'The text that goes into the model: job, skills, rules, scene.', 'D6.1'],
      ['Skill', 'A finished and tested ability of the robot, for example pick.', 'D6.1'],
      ['None', 'The word of Python for "nothing there". It must be asked for.', 'D6.1'],
      ['Frame', 'A zero point and directions, from which places are measured.', 'D6.2'],
      ['Invented skill', 'A name that the model has made up. It sounds right and does not exist.', 'D6.2'],
      ['Syntax tree', 'The program, taken apart into commands, questions and values.', 'D6.3'],
      ['Static check', 'It reads the program and does not start it.', 'D6.3'],
      ['False alarm', 'A complaint about something good.', 'D6.3'],
      ['Allowlist', 'A list of what is permitted. Everything else is refused.', 'D6.3'],
      ['Test scene', 'One arrangement of things on which the program is tried in the simulator.', 'D6.3'],
      ['exec', 'A command of Python that starts a text as a program, usually with your rights.', 'D6.4'],
      ['Interpreter', 'A program that carries out another program, part by part.', 'D6.4'],
      ['Sandbox', 'A closed room for a program. Built well, it protects the computer, but no person.', 'D6.4'],
      ['Safety function', 'A separate, tested function with one job that protects, for example: stop the arm in time.', 'D6.4'],
      ['Learned by heart', 'Good only on the known scenes (overfitting).', 'D6.5'],
      ['Scenes kept back', 'Scenes that are never used for a repair. They judge at the end.', 'D6.5'],
      ['Benchmark, preprint', 'Benchmark: a fixed set of tasks for comparisons. Preprint: a report that is public, but not yet published after a review.', 'D6.6'],
    ],
    `WORDS
For reading at home, no time in the lesson. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['liang2023', 'The paper that started it, with many examples'], ['hu2024roboeval', 'How to test such programs'], ['python_ast', 'The tree of a program, with examples']] },
      { head: 'Programs written by models', ids: ['singh2023progprompt', 'fu2026capx', 'lyu2026', 'shen2026', 'shi2026maestro', 'wang2023voyager', 'clopper1934'] },
      { head: 'Mistakes, repairs and tests', ids: ['olausson2024', 'zhong2026', 'konstantinou2026', 'spracklen2025', 'liu2023evalplus', 'knight1986', 'ron2026', 'claessen2000'] },
      { head: 'Checking programs', ids: ['kate2021', 'ore2017', 'turing1937', 'rice1953', 'hoare1969', 'meyer1992', 'obi2026', 'yang2025joint'] },
      { head: 'Closed rooms and monitors', ids: ['python_exec', 'pep578', 'edge2013', 'sha2001', 'greshake2023', 'wallace2024', 'debenedetti2025'] },
      { head: 'Safety and one lost probe', ids: ['iso10218-1-2025', 'iso10218-2-2025', 'iso13850-2015', 'osha1910_147', 'nasa_mco'] },
      {
        head: 'Pictures, numbers and tools',
        lines: ['Made for this course: source/D6 and webots_exercises/D6_dinner_for_two (Webots R2027a). The twelve programs come from a language model (Claude); the mistakes were put in on purpose.'],
      },
    ],
    `SOURCES
Opened as full text, and read in the parts that we use: Liang, Singh, Hu, Fu, Lyu, Shen, Shi, Olausson, Zhong, Konstantinou, Spracklen, Liu (EvalPlus), Knight, Ron, Kate, Ore, PEP 578, the pages of the Python handbook, the article of LWN.
Preprints in December 2026: Lyu, Shen, Konstantinou, Ron.
Used in other lectures and not opened again for this one: Mars Climate Orbiter report, the ISO standards (known from their public descriptions), Sha, Greshake, Debenedetti.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D6.G1', 'A checker walks the tree', 'The parts of a tree, and two ways to visit them'],
      ['D6.G2', 'Labels for frames and units', 'What happens after an if, when a value may have two labels'],
      ['D6.G3', 'No perfect checker', 'Turing\'s argument in four lines, and what follows from it'],
      ['D6.G4', 'More walls', 'Why taking words away is no wall, and which walls hold more'],
      ['D6.G5', 'Conditions before and after a skill', 'Contracts: who is to blame when something goes wrong'],
      ['D6.G6', 'How many scenes?', 'Rare mistakes, random scenes, and a formula'],
      ['D6.G7', 'Failing together', 'Programs and tests from the same source'],
      ['D6.G8', 'A monitor beside the program', 'It watches the order of the skills while they run'],
      ['D6.G9', 'A library of skills that grows', 'December 2026: programs that call their own older programs'],
      ['D6.G10', 'All ways through a program', '256 ways, and a question that covers all of them'],
      ['D6.G11', 'Text in the scene that gives orders', 'The problem, and a separation that helps'],
      ['D6.G12', 'Reading a benchmark', 'December 2026: one report, step by step'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. Needed: Python with functions, a little logic, and for D6.G6 and D6.G7 probabilities of independent events.
D6.G9 and D6.G12 carry a date and are read again every six months.`,
  );

  // ───────────── G1
  s = D.deep(
    'D6.G1',
    'Text left',
    'Parts, children, and two ways to visit them',
    [
      '//Here you see how a checker gets from the text to a complaint, and why the order of the visit matters.//',
      'Each part of the tree has a type (Call, If, Name) and **children**. ast.walk visits all parts, in no useful order.',
      'For "Is this word allowed?" the order does not matter. For labels it does: the line that gives a label must come before the line that uses it.',
      'So the check for frames sorts the parts by line and column first.',
    ],
    `A CHECKER WALKS THE TREE
ast.dump(ast.parse("x = pick(p)"), indent=2) prints the tree (indent needs Python 3.9 or newer).
The code on the slide is the check "answers" of the exercise. An ast.Expr is a command that consists of a value only: the value is calculated and thrown away. So "pick(p)" on a line of its own is an Expr with a Call in it. "held = pick(p)" is an Assign, and "if pick(p):" has the Call as its question.
What this check does not see: held = pick(p), and nobody ever looks at held. The next slide has more such holes.
ast.NodeVisitor is the other way: a class with a function for each type, visit_Call, visit_While, which decides itself whether it goes on to the children.
The module of Python changes a little from version to version. A tool for several versions has to be tested with each. Our interpreter has one line for Python 3.8.`,
  );
  D.code(
    s,
    `READ = ("pick", "put", "see", "free")

def called(part):
    if isinstance(part, ast.Call):
        return getattr(part.func, "id", "")
    return ""

def answers(tree):
    for part in ast.walk(tree):
        if isinstance(part, ast.Expr):  # not used
            name = called(part.value)
            if name in READ:
                yield part.lineno, name`,
    5.7,
    1.35,
    7.03,
    3.35,
    14,
  );
  D.table(
    s,
    [
      ['Line in the program', 'Type of the command', 'Complaint'],
      ['pick(place)', 'Expr', 'yes'],
      ['held = pick(place)', 'Assign', 'no'],
      ['if pick(place): ...', 'If', 'no'],
    ],
    { x: 5.7, y: 4.85, w: 7.03, colW: [3.0, 2.5, 1.53], fs: 16, rowH: 0.42 },
  );

  s = D.deep(
    'D6.G1',
    'Title only',
    'Each of our checks has a hole',
    null,
    `HOLES
Each of these little programs was tried: all five checks accept it, and the right column shows what the simulator says. p is the place of plate 1, in the frame of the table. In the row "numbers", x, y, z = p comes before. The dots stand for see("plate 1"), seat("plate 1") and put(seat(thing)).
words: every skill exists and is used in a wrong way. The check knows the words, not the job.
numbers: the check looks at numbers that stand in a calculation or in a place. Here 5 stands alone in the line above, and the calculation contains only names.
frames: after the if, the check knows only the label of the last line. It has a second hole: a place put together from two places (D6.G2).
answers: the answer gets a name, and nobody ever asks for this name. Tools for programmers call this an unused variable.
loops: there is no while, but 100 x 100 rounds. For this robot this is as good as for ever.
One can close each hole with some more lines, and then somebody finds the next one. This is no reason to throw the checks away. It is a reason not to stop after them.
A good exercise: take one hole and close it in checks.py.`,
  );
  D.table(
    s,
    [
      ['Check', 'Lines that it lets pass', 'What the simulator says'],
      ['words', 'if pick(p): done = put(seat("plate 2"))', 'the table is not set'],
      ['numbers', 'lower = 5, then held = pick((x, y, z - lower))', 'the hand is pressed into the table'],
      ['frames', 'p = see(...), then if p is None: p = seat(...), then held\u00a0=\u00a0pick(p)', 'the arm reaches for the bear'],
      ['answers', 'done = put(...), and nobody asks for done', '"ready", and it is not true'],
      ['loops', 'for n in range(100): for m in range(100): say(...)', 'still busy after 200 skills'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.6, 6.2, 4.33], fs: 18, rowH: 0.68 },
  );
  key(s, 'A green tick means: **this check has found nothing.** It does not mean that nothing is there.', 5.75, 0.8, 20);

  // ───────────── G2
  s = D.deep(
    'D6.G2',
    'Text left',
    'A small arithmetic of labels',
    [
      '//Here you see how a checker calculates with labels instead of numbers, and what it does when it does not know.//',
      'Each skill has a rule: which label goes in, which one comes out. Sums have rules, too.',
      'After an **if**, a value can come from two branches. If the labels are equal, nothing changes. If not, the result is **unknown**.',
      'Then the designer must choose: refuse the unknown (false alarms) or accept it (missed mistakes).',
    ],
    `LABELS
The idea has the name abstract interpretation: carry the program out with simpler values. Here a value is one of camera, table, unknown.
Our check "frames" is a very small one: it goes through the lines from top to bottom, ignores the branches, and accepts the unknown. So it can be tricked: if a later line gives the name a new label, only the last one counts. It is good enough for our twelve programs, and it is no proof.
Our check has holes, and they are easy to find. First: p = see("plate 1"), then if p is None: p = seat("plate 1"), then held = pick(p). The check does not join the two branches. It keeps the label of the last line, "table", and accepts. With the table on this slide the label would be "unknown". Second: places = [see("plate 1")], then for p in places:, then held = pick(p). The check gives labels only at an "=", so p has none, and the unknown passes. Both programs order a place beside the bear. Third: t = seat("plate 1"), then c = see("plate 1"), then held = pick((t[0], c[1], c[2])). The place is put together from two places in two frames. The check takes the first label that it finds, "table", and accepts. The arm runs into its upper end, because the height comes from the camera. So a guarantee needs right rules for EVERY operation, and not only for the if: also for parts of a place, for a new place from old parts, and for loops. A good exercise: close one of the holes.
Points and directions behave differently: point minus point is a direction, point plus direction is a point, point plus point makes no sense.
Programming languages can do this with types: a TablePlace and a CameraPlace cannot be mixed. Then the mistake is found before the program starts.`,
  );
  H.formula(s, 'D6_eq_g2_rule', null, 5.7, 1.35, 7.03, 1.0, { fs: 20 });
  D.table(
    s,
    [
      ['Left branch', 'Right branch', 'After the if'],
      ['table', 'table', 'table'],
      ['camera', 'camera', 'camera'],
      ['table', 'camera', '**unknown**'],
      ['table', 'no value yet', '**unknown**'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [2.34, 2.34, 2.35], fs: 18, rowH: 0.55 },
  );
  D.card(s, 5.7, 5.55, 7.03, 0.95);
  D.txt(s, 'With right rules for **every** operation, and "unknown" refused, no wrong frame gets through. **In return you get false alarms.**', { x: 5.95, y: 5.55, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });

  s = D.deep(
    'D6.G2',
    'Text left',
    'What such checkers found in real programs',
    [
      'PhysFrame (2021) reads robot programs and guesses the frame of each value from the names of functions and messages.',
      'In 180 projects it reported 190 places. **154 were real mistakes**, 36 were false alarms.',
      'An older study looked for units: 211 of 3,484 collections of programs had at least one place where they did not fit.',
      'Both can only report. They cannot say how many mistakes they have missed.',
    ],
    `REAL PROGRAMS
The share 154/190 = 81% is called precision: how many of the complaints are right. The other number, recall (how many of all mistakes are found), is unknown, because nobody knows all mistakes in 180 projects. A checker that reports only its precision has said half.
The programs were written in C++ for ROS, the common software of robots (A2).
Both studies are about programs by people. For programs by models we have found no study of the same size for frames (December 2026).
Units: some languages and libraries let you write 5 * mm, and the calculation is then done with units. This costs a little time, and it removes a whole class of mistakes.`,
  );
  await H.fig(s, P('topic2_people'), 'Two bars: units that do not fit together in 211 of 3,484 collections; frames: 154 real mistakes and 36 false alarms in 180 projects', {
    key: '154 of 190 complaints were right. **The missed ones are unknown.**',
    src: `${D.cite('ore2017')}; ${D.cite('kate2021')}`,
  });

  // ───────────── G3
  s = D.deep(
    'D6.G3',
    'Text left',
    'Why nobody can write the perfect checker',
    [
      '//Here you see a proof in four lines. It explains why each checker complains too much or finds too little.//',
      'Suppose somebody has written **ends(program)**, and it is always right: True if the program ends, False if it goes on for ever.',
      'Then we write **contrary**: it asks the checker about itself and does the opposite.',
      'Whatever the checker answers, it is wrong. So there is no such checker.',
    ],
    `HALTING PROBLEM
Turing published it in 1936/37, before there were computers as we know them. His machine has an endless tape. A real computer has finite memory, so in principle one could follow all its states; there are far too many for this to help.
"ends" must give an answer for every program, always, and always the right one. If one gives up one of the three demands, it is possible: a checker that sometimes says "I do not know"; or one that is right for a small language only.
Rice (1953) showed much more: every question about the RESULTS of programs (not about how they are written), if some programs have the property and others do not, has the same problem. Both proofs are about full programming languages.
Our interpreter cuts the knot: after 1,000 steps it stops the program. This answers another question: "Does it end within 1,000 steps?" This one is easy.`,
  );
  await H.fig(s, P('G3_halting'), 'The perfect checker with the question: does it ever end? Below, the program contrary: if ends(contrary) then go on for ever. Both possible answers of the checker are wrong', {
    key: '"Does it end **within 1,000 steps**?" is an easy question.',
    src: `${D.cite('turing1937')}; ${D.cite('rice1953')}`,
  });

  s = D.deep(
    'D6.G3',
    'Title only',
    'Four ways to live with it',
    null,
    `FOUR WAYS
Sound and complete are the words of the specialists. Careful: different books use them differently. Here: a checker is sound if it finds every mistake of its kind (no missed mistakes), and complete if it never complains about a good program (no false alarms). For interesting questions in a full programming language, no checker that always answers is both.
Smaller language: without while and without functions that call themselves, every program ends. With range over a given list, one can even calculate the largest number of steps. Industrial languages for controllers often choose this way.
Our exercise combines all four: the check "loops" (strict), the check "frames" (may miss something), the small language of the interpreter, and its limits for steps and skills.
Which way is right depends on the damage: strict for the arm, relaxed for a hint in an editor.`,
  );
  D.table(
    s,
    [
      ['Way', 'Example in our kitchen', 'What you pay'],
      ['Be strict: refuse everything that is not clearly good', 'the check "loops" refuses every while', 'false alarms: the good program with a counter goes back'],
      ['Be relaxed: complain only if it is clearly bad', 'the check "frames" lets unknown labels pass', 'missed mistakes'],
      ['Make the language smaller', 'only for with range or a list: then every program ends', 'some good programs cannot be written'],
      ['Stop it from outside', '1,000 steps, 200 skills', 'the job is not done, and the reason is not known'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 4.3, 3.83], fs: 18, rowH: 0.8 },
  );
  key(s, 'No checker gives you "always right". **You choose which kind of error you prefer.**', 5.75, 0.8, 20);

  // ───────────── G4
  s = D.deep(
    'D6.G4',
    'Text left',
    'Walls inside of Python, and walls outside',
    [
      '//Here you see which wall stops what, and why the important walls are not made of Python.//',
      'Inside of one Python process everything is connected. The makers of Python say that taking away names "is not a security mechanism".',
      'The operating system knows processes, users, memory and time. **Its walls do not depend on the program behind them.**',
      'Several walls help if they have different weaknesses.',
    ],
    `MORE WALLS
From the inside to the outside:
Small language: like our interpreter. It stops wrong words. It does not stop mistakes in the interpreter itself.
Process with limits: the operating system stops it after a given time and with a given memory (Linux and macOS: ulimit, resource; Windows: job objects). In our exercise this wall is missing, because it must run on three systems without extra packages. The README says so.
Container: a process that sees only its own files. It can be set up so that it has no network and few rights; this does not come by itself. It shares the core of the operating system with the others, so it is a good wall, not the strongest one. A virtual machine or a separate computer goes further.
History: a project called pysandbox tried for years to build the wall inside of Python. In 2013 its author gave up and recommended the walls outside. RestrictedPython, which is still used, says about itself that it is no sandbox.
How one gets through such walls is not a topic of this course.`,
  );
  await H.fig(s, P('G4_walls'), 'Four boxes inside each other around a program: small language in which only the skills exist; process with limits for time and memory; container without network and with its own user; a separate computer', {
    key: 'A mistake in one wall must not open **the next one**.',
    src: `${D.cite('python_exec')}; ${D.cite('edge2013')}`,
  });

  s = D.deep(
    'D6.G4',
    'Text left',
    'What still goes through the hatch',
    [
      'Behind all walls one opening remains: the seven skills. A program can do harm **with allowed words**.',
      'So the hatch needs rules of its own: which places, how often, how fast. They stand on the side of the arm.',
      'The answers go the other way. "Bowl 1 at (0.2, 0.1)" is harmless. A picture may show people.',
    ],
    `THE HATCH
The hatch is an interface with two directions.
Towards the arm: values can be wrong (units), too many (endless loop), or right and unwanted (plate on the cat).
Towards the program and perhaps the model: what does the robot tell? In many systems the pictures of the camera go to a company that runs the model. D5.3 has the rules for pictures of people; E6 the rules for messages.
A good hatch is small. Each new skill opens it a little further. "run_any_command(text)" as a skill makes all walls useless.
In the exercise the limits stand in table.py: the space of the arm and the first 100 skills. The program cannot reach them. The row about the full hand is a proposal. Our limits do not refuse such a grasp: the arm goes there, and the simulator counts an accident.`,
  );
  D.table(
    s,
    [
      ['What comes through', 'The rule on the other side'],
      ['a place outside of the space', 'hold still, report'],
      ['skill number 101', 'hold still, report'],
      ['None, or a text instead of a place', 'break off with a clear sentence'],
      ['a pick with a full hand', 'to add: refuse (D6.G8)'],
      ['a new skill "run any command"', '**does not get in**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.6, 3.43], fs: 18, rowH: 0.72 },
  );
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, 'The room is only as good as **the rules at its hatch**.', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 19, valign: 'middle' });

  // ───────────── G5
  s = D.deep(
    'D6.G5',
    'Text left',
    'A contract for each skill',
    [
      '//Here you see how to write down what a skill needs and what it promises, so that a mistake finds its owner.//',
      '**Before**: what must be true when the skill is called. **After**: what is true when it has finished.',
      'If "before" is broken, the program has a mistake. If "before" was true and "after" is not, the **skill** has one.',
      'The formula is from Hoare (1969): condition, program, condition.',
    ],
    `CONTRACTS
Hoare wrote {P} S {Q}: if P is true before S, and S ends, then Q is true after it. The words "and S ends" are important: this form says nothing about endless loops.
Meyer (1992) made a method of it, "design by contract", with the picture of a contract between two sides: each has duties and gets something for it.
C6_2 uses the same idea for a planner: conditions and effects of an action. There the planner reads them BEFORE. Here a checker compares them WHILE the program runs.
The contract is also the best text for the prompt. "pick(place): needs an empty hand and a place in the table frame inside of the table. True: the hand holds something. False: the hand is empty."
What "after" can promise depends on the sensors. The hand can measure whether it holds something. It cannot know WHICH thing it holds, or whether something was pushed aside. For this one needs the camera.`,
  );
  await H.fig(s, P('G5_contract'), 'Three boxes: before, pick(place), after. Before: hand empty, place inside of the space, not None. After: True, the hand holds something; False, the hand is empty', {});
  H.formula(s, 'D6_eq_g5_hoare', null, 5.7, 5.15, 7.03, 0.85, { fs: 18 });
  src(s, `${D.cite('hoare1969')}; ${D.cite('meyer1992')}`, 5.7, 6.15, 7.03);

  s = D.deep(
    'D6.G5',
    'Text left',
    'The contract as a wrapper around a skill',
    [
      'The checked version looks at the "before", calls the skill, and looks at the "after".',
      'The program does not know this. It calls pick as usual.',
      'The rule "a bowl belongs on a plate" can stand here as well: before put(seat of bowl 1), plate 1 must be there. Then the **wrong order** is refused before the bowl is put down.',
    ],
    `A WRAPPER
The code is a sketch, checked with Python 3.8. "hand_holds" stands for a measurement, for example the width of the fingers.
assert stops with an error if the condition is false. In a program for a real robot do not use assert for this, because Python leaves all asserts out when it is started with the option -O. Use an if and a clear message.
A contract with a rule about dinner finds the mistake that none of our five checks finds: the program with the bowls first. It costs one more line, and it is written by the person who knows what a set table is. The wish has become a rule.
Where is the limit? The rule finds what somebody has written down. Nobody has written "no cat".
New work combines such conditions with programs of models, for example SafeGate (2026, a preprint): the conditions are checked before the program is accepted and while it runs.`,
  );
  D.code(
    s,
    `def checked_pick(place):
    if hand_holds():
        raise BrokeOff("pick: hand not empty")
    if place is None or not inside(place):
        raise BrokeOff("pick: not on the table")
    answer = pick(place)
    if answer != hand_holds():
        raise BrokeOff("skill pick is broken")
    return answer`,
    5.7,
    1.35,
    7.03,
    3.2,
    16,
  );
  D.card(s, 5.7, 4.8, 7.03, 1.6);
  D.txt(s, ['Two messages for the **program**, one for the **maker of the skill**.', 'A good contract tells you whom to call.'], { x: 5.95, y: 4.85, w: 6.55, h: 1.5, fontSize: 19, valign: 'middle', paraSpaceAfter: 6 });
  src(s, `Conditions before and while it runs: ${D.cite('obi2026')}`, 5.7, 6.5, 7.03);

  // ───────────── G6
  s = D.deep(
    'D6.G6',
    'Text left',
    'How many random scenes show a rare mistake?',
    [
      '//Here you calculate how many evenings you need before a rare mistake shows itself.//',
      'In one evening the arm grasps four times. Each time the thing slips with a chance of 1%. The careless program then says something false.',
      'So it fails in 3.9% of all evenings. In four evenings we see this with a chance of 15%.',
      'For 95% we need **75 evenings**.',
    ],
    `HOW MANY SCENES
p = 1 - 0.99^4 = 0.0394. This assumes that the four grasps of an evening do not depend on each other. Not seen in n evenings: (1-p)^n. Seen at least once: 1 - (1-p)^n.
n = ln(0.05)/ln(1-p) = 74.5, so 75. For 99%: 115.
Tested with our simulator without Webots: the mistake was seen within 4 evenings in 15.0% of the cases, within 75 in 95.4% (4,000 repetitions each).
The other direction is the rule of three (C2.G19, D2.G23): no failure in n scenes means, with 95% confidence, a failure rate below about 3/n. 75 good evenings: below 4%.
The assumption is the weak point: independent evenings, drawn from the real mixture. The cat has no probability in our generator, so no number of evenings brings it.
Our four chosen scenes find the same mistake at once, because one of them contains a slip. Knowing beats counting, if one knows.`,
  );
  await H.fig(s, P('G6_scenes'), 'A curve: number of random scenes against the chance to see the mistake at least once; marked points: 4 scenes 15%, 75 scenes 95%', {});
  H.formula(s, 'D6_eq_g6_seen', null, 5.7, 5.4, 7.03, 0.95, { fs: 17 });

  s = D.deep(
    'D6.G6',
    'Title only',
    'Chosen scenes, random scenes, and a rule instead of an answer',
    null,
    `THREE KINDS OF TESTS
Chosen scenes: from the answers of the skills (D6.3), from accidents, from ideas of other people. Few, and each has a reason.
Random scenes: a program throws dice for places, slips and missing things. It finds combinations that nobody thought of: bowl 1 missing AND plate 2 slips.
For thousands of random scenes nobody can write down the right result. So one tests a RULE that must always be true: "If the robot says ready, then all four things are at their seats." The method is called property-based testing; QuickCheck (2000) made it known. Such tools can also make a scene with a failure smaller, until only the important part is left.
Our own numbers, 20,000 random evenings for each program (a grasp slips with 1%, a bowl is missing with 0.5%): the first program was good in 99.97%. In the rest a thing slipped twice in one evening. The program tried only twice and asked for help, and our rule counts this as not done. The program with the unread answer said something false in 3.95% of the evenings, the one with the forgotten case broke off in 1.1%. One good program was good in all 20,000 evenings: also this is no proof for evening 20,001.
Runs in the simulator are cheap: 48 runs in 2 to 3 thousandths of a second.`,
  );
  D.table(
    s,
    [
      ['', 'Chosen scenes', 'Random scenes'],
      ['Who makes them?', 'people, one by one', 'a program with dice'],
      ['How many?', '4 to 100', 'thousands'],
      ['What is the right result?', 'written down for each scene', 'a **rule** that must always hold'],
      ['Good at', 'cases that you know', 'surprising combinations'],
      ['Blind for', 'your own gaps', 'what the dice do not know: the cat'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.5, 4.73], fs: 18, rowH: 0.62 },
  );
  key(s, 'A rule for our kitchen: **if the robot says "ready", all four things are at their seats.**', 5.35, 0.8, 20);
  src(s, `Testing with rules: ${D.cite('claessen2000')}`);

  // ───────────── G7
  s = D.deep(
    'D6.G7',
    'Text left',
    'Three programs vote. Do they fail together?',
    [
      '//Here you see why three programs from similar sources are worth less than three independent ones.//',
      'The idea: let three programs answer, and take the majority. If each one fails rarely and **independently**, two failures at once are very rare.',
      'For a study of 1986, 27 students wrote the same program alone. They failed together far more often than chance allows.',
      'In 2026 the test was repeated with 48 programs written by AI agents.',
    ],
    `FAILING TOGETHER
Knight and Leveson (1986): 27 versions, 1,000,000 test inputs. The hypothesis of independence was clearly rejected. The reason: some inputs are difficult for everybody.
Ron and others (2026, a preprint): the same task for coding agents, 48 versions. On 429 inputs two or more versions failed; with independent failures 115 would be expected.
Voting still helped: the average number of failures of one program was 387 in a million inputs, of a majority of three 131. So the vote is useful, only less than the formula promises.
The formula with a failure rate f for each: 3f² - 2f³. For f = 387/1,000,000 it gives 0.45 failures in a million, about 860 times better than one program. Measured: 131, about three times better.
For our kitchen: three programs from the same model with the same prompt are not three opinions.`,
  );
  await H.fig(s, P('G7_together'), 'Bars: inputs on which two or more of 48 programs fail: 115 expected if independent, 429 counted. Average failures: one program 387, majority of three 131', {});
  H.formula(s, 'D6_eq_g7_two', null, 5.7, 5.15, 7.03, 0.8, { fs: 18 });
  src(s, `${D.cite('knight1986')}; preprint: ${D.cite('ron2026')}`, 5.7, 6.15, 7.03);

  s = D.deep(
    'D6.G7',
    'Title only',
    'More tests, other tests, tests from others',
    null,
    `TESTS FROM OTHERS
EvalPlus (2023): a well-known collection of small programming tasks had only a few tests for each task. The authors added 80 times as many. With one program for each task, up to 19% fewer programs passed. (If a model writes 100 programs for a task and one good one is enough, up to 29% fewer tasks were solved.) So many programs that had counted as right were wrong.
Konstantinou (July 2026, a preprint): tests that a model writes after it has seen a faulty program find 14% of the faults, tests written without it 25%. The faulty program has become part of the text that the model continues.
What makes a test independent? Another person, another model, another time (before the program), another source (the wish, not the program). Each of them helps a little, none makes it complete.
A practical order for students: 1. write three scenes yourself, 2. ask the model for ten more ideas, in a new conversation without the program, 3. then let it write the program.`,
  );
  cards(
    s,
    [
      ['More tests', ['80 times as many tests for the same small tasks:', 'up to **19%** fewer programs passed.', 'They had been wrong all the time.'], X.S],
      ['Tests before the program', ['Tests written after a faulty program found **14%** of the faults,', 'tests written without seeing it **25%**.'], X.A],
      ['Tests from others', ['People, accidents, last week\'s notebook.', 'A new conversation with the model that does not contain the program.'], X.OK],
    ],
    1.35,
    3.9,
    { line: true, f1: 22, f2: 19 },
  );
  key(s, 'First the scenes, **then** the program.', 5.5, 0.8, 22);
  src(s, `${D.cite('liu2023evalplus')}; preprint: ${D.cite('konstantinou2026')}`);

  // ───────────── G8
  s = D.deep(
    'D6.G8',
    'Text left',
    'A monitor watches the order of the skills',
    [
      '//Here you see a small second program that knows only three states and can stop the arm.//',
      'It does not read the program. It sees the calls of the skills and a few measured values.',
      'In each state only some calls are allowed. "put" with an empty hand is not. "ready" with a full hand is not.',
      'If something else comes, it holds the arm and calls a person.',
    ],
    `A MONITOR
The picture is a state machine (C6): three states, arrows with conditions. "20 s without news" is a watchdog timer (E6).
"Measured" is the important word: the monitor does not rely on what the program says. It reads the hand sensor itself, before each call.
The clock is a second small part: it must run on its own, also while the program does nothing.
Which of our nine mistakes would this monitor find? The unread answer (put with an empty hand), and with the clock the waiting program (for 20 s neither pick nor put). Not the frame, not the edge: for these it needs the limits of places. Not the order of plate and bowl: for this it needs a rule about dinner.
The general idea is the Simplex architecture (Sha, 2001): a simple, well-tested part watches a complicated one and takes over if necessary.`,
  );
  await H.fig(s, P('G8_monitor'), 'Three states: hand empty, hand full, stop and call. After pick the sensor says full, after put it says empty. From hand empty, put or 20 s without news lead to stop. From hand full, pick, ready or 20 s without news lead to stop', {
    key: 'It reads the **sensor in the hand**. What the program says does not count.',
    src: `A simple part watches a complicated one: ${D.cite('sha2001')}`,
  });

  s = D.deep(
    'D6.G8',
    'Text left',
    'The monitor in a few lines',
    [
      'The table **needs** is nearly the whole knowledge. One can check it with a finger.',
      'The program gets the watched skills instead of the real ones. The monitor looks **before** each call.',
      'The monitor needs its own way to stop the arm, and it needs a state in which stopping is harmless.',
      'It is still an ordinary program on an ordinary computer. **It protects no person** (E3).',
    ],
    `CODE
Tried with Python 3.8 and 3.13: pick (full), put, say "The table is ready." -> no alarm. pick (stays empty), put -> alarm before the hand opens. pick (full), pick -> alarm. pick (full), say "The table is ready." -> alarm, also with other capital letters. pick (full), say "I already have it." or "Not ready." -> no alarm.
READY is the sentence "The table is ready." same(a, b) compares two whole sentences: capital letters, points and spaces do not matter, every other word or number does. The judge of the exercise uses the same function (table.py). To look for the letters "ready" is not enough: "already" contains them.
hand_holds() is a measurement, for example the width of the fingers, and not the answer of the program.
The clock from the picture is NOT in these lines: a wrapper sleeps as long as nobody calls it. "20 s without news" needs a program of its own.
A real monitor would look for a special skill done() instead of a sentence.
What must happen after the alarm? "Hold still" is not harmless everywhere: an arm with a pan of hot soup, a flying robot, a car on a railway line. So the harmless state is designed first (E3: safe state).
In a safety function the same idea is built with two channels, self-tests and a stated performance level. The logic is just as short there. Everything else is different.`,
  );
  D.code(
    s,
    `class Alarm(Exception):
    pass

needs = {"pick": "empty", "put": "full"}

def watched(name, skill, value):
    # before each call: what does the sensor say?
    state = "full" if hand_holds() else "empty"
    if needs.get(name, state) != state:
        raise Alarm(name + " with the hand " + state)
    if name == "say" and same(value, READY):
        if state == "full":
            raise Alarm("ready, but hand is full")
    return skill(value)`,
    5.7,
    1.35,
    7.03,
    4.1,
    15,
  );
  D.card(s, 5.7, 5.7, 7.03, 0.8);
  D.txt(s, 'An empty hand and **put**: alarm. The answer that nobody read is noticed.', { x: 5.95, y: 5.7, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });

  // ───────────── G9
  s = D.deep(
    'D6.G9',
    'Text left',
    'December 2026: skills that call older skills',
    [
      '//Here you see how a robot can keep good programs and build new ones with them, and what this costs.//',
      'If a program works, it gets a name and goes into a **library**. Later programs call it like a finished skill.',
      'Voyager (2023) showed this in the game Minecraft: 3.3 times as many different things found as with other methods.',
      'For real arms, systems such as MAESTRO (2026) put many modules together and repair their own programs.',
    ],
    `A LIBRARY THAT GROWS (December 2026)
Voyager: a language model writes programs for a player in Minecraft; programs that work are stored and found again by their description. 3.3 times as many different items, 2.3 times the distance, and the steps of the tool tree up to 15.3 times faster than earlier methods. It is a game: a mistake costs a new start.
CaP-X (2026) collected helper functions from good programs; nine of them stayed.
MAESTRO (CoRL 2026), real arm: 8 tasks on a table, 5 settings each, so 40 trials for each of four methods; the best one on 6 of 8 tasks. In a smaller test on three tasks the average progress fell from 77 to 33 (0 = nothing, 100 = the whole task done) without its frame of modules and rules around the model. Progress is not the same as solved tasks.
Its monitor looks at pictures and judges each step. Of 372 judgements 90% were right. But when it said "the whole task is done", it was wrong in 22 of 55 cases. An average hides the case that matters most.
A growing library is a program that changes. All questions of D5 come back: versions, regression tests, a way back.`,
  );
  await H.fig(s, P('G9_library'), 'A library: the basic skills see, to_table, pick, put; above them serve(thing) and clear(seat); a new one waits at the entrance, which asks for a contract, tests from others, a version number and a person who has read it', {
    key: 'A new skill needs **more** care than a new program: many will use it.',
    src: `${D.cite('wang2023voyager')}; ${D.cite('shi2026maestro')}`,
  });

  s = D.deep(
    'D6.G9',
    'Title only',
    'December 2026: one wrong skill, many wrong programs',
    null,
    `WHAT IT COSTS (December 2026)
Example: serve(thing) was tested with bowls and plates. Somebody asks for a glass. serve presses the fingers as for a plate.
Row 1: a mistake in serve is a mistake in every program that calls it. The same as in D5.6, where one network went to ten canteens.
Row 2: names. "clear(seat)" sounds as if it threw away the rubbish, too. The model chooses skills by their name and their sentence, so the sentence must say what the skill does NOT do.
Row 3: the skill below has changed, and serve still counts as tested. So a new version of pick means: test everything above it again.
Row 4: a skill that nobody uses still costs a line in the prompt and can be chosen by mistake.
The entrance control of the last slide costs perhaps an hour for each skill. That is why a small library with twenty good skills can be worth more than a large one with a thousand.`,
  );
  D.table(
    s,
    [
      ['What happens', 'What helps'],
      ['A mistake in one skill goes into **every program** that calls it', 'tests from others before it gets in'],
      ['The name promises more than the skill does', 'a sentence that also says what it does **not** do'],
      ['A skill below gets a new version', 'test everything above it again'],
      ['The library grows until no person knows it any more', 'throw out what is not used'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.2, 5.93], fs: 20, rowH: 0.78 },
  );
  key(s, 'A library makes good programs shorter. **It also makes mistakes travel.**', 5.6, 0.8, 21);

  // ───────────── G10
  s = D.deep(
    'D6.G10',
    'Text left',
    'The program as a map of ways',
    [
      '//Here you see how to ask one question about all ways through a program at once.//',
      'Boxes are steps, arrows are what can come next. The question "Is it there?" has two arrows.',
      'The first program has 4 ways for one thing, so 4 × 4 × 4 × 4 = **256** for four. A loop that waits has endlessly many.',
      'So we do not try all ways. We look for one that must not exist.',
    ],
    `THE GRAPH
The specialists' name is control flow graph.
The picture shows a simple program with ONE try, so it has three ways for one thing. The first program has a second pick, so it has four.
The question for our kitchen: "Is there a way from pick to put that does not pass the question held?" In the picture the dashed arrow would be such a way. If it exists, somebody has forgotten to read the answer.
How to find it: take the box "held?" out of the map and look whether put can still be reached from pick. This is a search as in C5 (path planning), on a map with a dozen boxes. It takes a moment, whatever the number of ways is.
In words of the specialists: "held?" must lie on every way from pick to put. This is necessary, not sufficient: a program that asks and then takes the wrong branch passes this search. A second question finds it: "Can put be reached from the answer no, before the next pick?"
A preprint of 2025 checks programs of language models in this way: the program becomes such a map, a tool compares it with rules, and good programs are used for more training. In tests with robots the share of programs that kept the rules rose by about 30%.
Counted for the first program, with put always True: missing; first try good; second try good; both tries bad. 4 x 4 x 4 x 4 = 256.`,
  );
  await H.fig(s, P('G10_graph'), 'A map of a program with one try: see, None?, pick, held?, put, next, help. Help also leads to next. A dashed orange arrow from pick to put goes around the question held?', {
    key: 'Take "held?" out of the map. **Can put still be reached?** Then the program has a mistake.',
    src: `Programs of models as maps: ${D.cite('yang2025joint')}`,
  });

  // ───────────── G11
  s = D.deep(
    'D6.G11',
    'Text left',
    'When a note on the tray gives orders',
    [
      '//Here you see why text in the scene is a special problem for language models, and which separation helps.//',
      'For a language model everything is text: your wish, the menu on the table, a label, a web page.',
      'It has no reliable way to tell **orders** from **things to read**. So a text in the scene can change what the program does.',
      'The name of the problem is prompt injection.',
    ],
    `TEXT THAT GIVES ORDERS
We describe the problem and the protection. We do not show texts that do it, and we do not try it with systems of other people.
Greshake and others (2023) described the indirect form: the text does not come from the user but lies in something that the system reads. For a robot this can be a sign, a package, a page with instructions.
Training a model to prefer some sources (the instruction hierarchy, 2024) makes it rarer. It does not remove it. So a rule that depends on the model "noticing" is not a wall.
Harmless form, without any bad intention: a recipe says "first remove everything from the table", and the robot does it.
C6.G20 has the rights outside of the model, E6 the signed orders.`,
  );
  await H.fig(s, P('G11_orders'), 'Two boxes: orders from the person who may give them, and things to read such as labels, menus and web pages. The first box goes to the program as what to do, the second only as a value, never as an order', {
    key: 'Text from the scene is **data**. It must never become a line of the program.',
    src: `${D.cite('greshake2023')}; ${D.cite('wallace2024')}`,
  });

  s = D.deep(
    'D6.G11',
    'Title only',
    'Separation: write first, read later',
    null,
    `WRITE FIRST, READ LATER
The programs of this lecture have a useful property. The program is written from the wish and the list of skills BEFORE the robot reads anything in the scene. Then a text on the tray can only become a value in a variable. It cannot add a line to the program.
CaMeL (2025) built a system on this idea for assistants that read e-mails: one model writes the program and never sees the e-mails; another one reads them and may only return values; an interpreter keeps a record of where each value comes from and asks before a value from outside goes to somebody.
You know this last part: labels that travel (D6.3).
The price: a program that is written before the reading cannot react to surprises in the text. And a wrong value stays a wrong value: "the red bowl belongs to guest 2" may be a lie.
Repair loops open the door again a little: messages of the simulator go back to the model. So messages must not contain free text from the scene.`,
  );
  D.table(
    s,
    [
      ['Rule', 'In our kitchen'],
      ['The program is written **before** the robot reads the scene', 'the wish and the list of skills go in, no text from the tray'],
      ['What is read becomes a **value**, never a line', 'label = "bowl 2" can be compared, not carried out'],
      ['Rights stand outside of the model', 'limits, a person who says yes (C6.G20)'],
      ['Values from outside keep a label', 'before pick or say the check asks: where does it come from?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.2, 5.93], fs: 19, rowH: 0.78 },
  );
  key(s, 'This makes it much harder. **It does not make a wrong label true.**', 5.6, 0.8, 21);
  src(s, `A system built on this separation: ${D.cite('debenedetti2025')}`);

  // ───────────── G12
  s = D.deep(
    'D6.G12',
    'Title only',
    'December 2026: one report, step by step',
    null,
    `READING A BENCHMARK (December 2026)
We take the best system in CodeActionBench (September 2026, preprint). A headline could be: "AI solves 88% of robot tasks." True and misleading.
88%: 22 of 25 tasks were solved at least ONCE in three attempts.
73%: 55 of 75 attempts. This is the number that a user feels.
What would one attempt be worth? If the three attempts of a task were independent with the same chance q, "at least once" would be 1-(1-q)³. With q = 0.73 this is 98%, more than 88%. So the attempts of one task belong together: some tasks nearly always work, others never. This is important for a user: it depends on YOUR task.
The interval 62 to 83% (Clopper and Pearson) needs 75 attempts that are independent and have the same chance, for example one attempt at each of 75 tasks drawn by chance. 75 different tasks alone are not enough. Here there are 25 chosen tasks with 3 attempts each, so this simple interval does not fit.
The report also gives the attempts for each task. For the best system: 15 tasks were solved 3 of 3 times, 3 tasks twice, 4 tasks once, 3 tasks never. 15 x 3 + 3 x 2 + 4 = 55.
And the tasks were chosen by the authors. No interval covers that.`,
  );
  D.table(
    s,
    [
      ['Question', 'The answer for the best system', 'What follows'],
      ['What was counted?', '22 of 25 tasks solved **at least once** in three attempts: 88%', 'the largest number, good for a headline'],
      ['And for each attempt?', '55 of 75: 73%', 'this is what a user feels'],
      ['Are all tasks alike?', '15 tasks were solved 3 of 3 times, 3 tasks never', 'it depends on **your** task'],
      ['How sure is it?', '62 to 83% (95%) for 75 independent attempts', 'not right for 25 tasks, 3 times each'],
      ['Which scenes?', 'one fixed scene for each task', 'other places are an open question'],
      ['Who looked at it?', 'a separate program; no review yet (preprint)', 'look again after half a year'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 5.3, 4.13], fs: 17, rowH: 0.62 },
  );
  key(s, 'The same runs, two numbers: **88% and 73%.** Ask which one you are reading.', 5.85, 0.65, 20);
  src(s, `Preprint: ${D.cite('lyu2026')}; interval: ${D.cite('clopper1934')}`);

  s = D.deep(
    'D6.G12',
    'Text left',
    'December 2026: a page of your own',
    [
      'You have a robot, a few skills and a model. Then make your own small benchmark. One day is enough for a start.',
      'Write down **before** the first run: the tasks, the scenes, how often, what counts as done, and who looks.',
      'Compare two models with the **same** scenes, and count where they differ (D2.G23).',
    ],
    `YOUR OWN PAGE
Example for our kitchen: 10 wishes, 5 scenes each, 2 programs for each: 100 runs in the simulator for each model.
Same scenes for both: then only the runs count in which exactly one of the two was good (McNemar, D5.G6 and D2.G23).
What a mistake costs: make a column for accidents beside the column for successes. A model with 90% success and 5% accidents can be worse than one with 80% success that calls for help in the other 20%.
The example is a run without bowl 2: the program sets the rest and calls for help.
If a check refuses a program, it is not run. Then write "not run", and there is no sentence and no accident. "Refused by a check" is no failure of the same kind as an accident. Count it separately.
Versions of models change without notice in many services. Write the exact name and the date down. Do the same for your prompt, your skills and your simulator: a new sentence for one skill can change all results. After each change run the page again.
Do not publish pictures of people in your scenes without asking them (D5.3).`,
  );
  D.table(
    s,
    [
      ['Column', 'Example for one run'],
      ['wish, scene, date', 'dinner, no bowl 2, 27 December'],
      ['versions', 'of model, prompt, skills, simulator'],
      ['program', 'saved with a number; no check complained'],
      ['done (measured)', 'yes / no'],
      ['what it said', '"Please help me."'],
      ['accident', 'yes / no, and what'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.7, 4.33], fs: 17, rowH: 0.52 },
  );
  D.card(s, 5.7, 5.75, 7.03, 0.85);
  D.txt(s, 'Count **accidents** beside successes. They are not on the same scale.', { x: 5.95, y: 5.75, w: 6.55, h: 0.85, fontSize: 19, valign: 'middle' });

  await D.save(path.join(__dirname, '../decks/D6_Can_a_Robot_Write_Its_Own_Program.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
