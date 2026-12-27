// Lecture D5 "How does a robot keep learning at work?", one deck.   node D5/D5_deck.js   ->  decks/D5_How_Does_a_Robot_Keep_Learning_at_Work.pptx
// Order: opening, D5.1 to D5.6, exercise, wrap-up, Go deeper (D5.G1 to D5.G10).
// Numbers: D5/D5_numbers.py and D5/D5_exercise_many_years.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('D5', 'How does a robot keep learning at work?', 0, 'D5_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const P = (n) => A + 'D5_' + n + '.png';
const M = (n) => G + 'D5_' + n + '.gif';
const OWN = 'Own calculation with 30 robots, programs in source/D5.';
const RUNS = 'Own runs of the exercise program: 30 robots, one year each.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (mm|cm|m|s|cups|weeks|robots|canteens|numbers|steps|of \d)/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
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
    [{ text: 'How does a robot keep learning at work?', options: { fontSize: 38 } }],
    ['Introduction to Robotics, lecture D5'],
    `WELCOME (2 min)
The picture shows the problem of the whole lecture. This hand learned red cups on its first day and grasped 99 of 100. Now a blue cup stands on the counter. Nothing in the hand is broken, and not one number in its network has changed. It goes to the wrong place: here it stands about 11 cm beside the cup. The place was calculated by the network of the exercise.
First question to the class: "What was new in your kitchen, your bus or your street in the last twelve months?" Collect five answers. A robot that works there meets all of them.
Needed from before: D0 (examples, loss, network). Everything else is explained when it comes. Two later lectures go on from here: D4 (many small computers) and E4 (versions of a whole robot).

200 MINUTES (four hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 48 min: opening 8, D5.1 24, first part of D5.2 16 (up to the costs of the two mistakes).
Hour 2, 47 min: rest of D5.2 11, D5.3 28, first part of D5.4 8 (up to "shared numbers").
Hour 3, 48 min: rest of D5.4 20, first part of D5.5 28 (up to the comparison with 180,000 parcels).
Hour 4, 49 min: rest of D5.5 3, D5.6 28, exercise and end 18.
The exercise is homework or a laboratory lesson. The slide with its results opens the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, D5.G1 to D5.G10) are for readers who want formulas, tests and research. The main slides never need them.

90 MINUTES
Opening 6. D5.1 14: prediction, result, causes, slow change. D5.2 17: signals, two limits, the sum, the diagnosis. D5.3 15: the forty cups, own answers, people. D5.4 15: forgetting, mixing, the wrong old pictures. D5.5 13: repaired and broken, two exams, stairs. D5.6 10: ten canteens, what must never learn, the circle.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. They follow the calendar: something changes, somebody notices it, collects examples, teaches the robot, tests the new version, and sends it to the others.
Each question can be asked without knowing a method. If a student remembers only the order of the six, the lecture has done its work.`,
  );
  H.roadmap(
    s,
    [
      ['D5.1', 'What changes after the first day?', 'Light, camera, cups, wheels: sudden or slow', '24 min', X.S],
      ['D5.2', 'How does the robot notice that it has become worse?', 'Three signals, false alarms, missed changes', '27 min', AMB],
      ['D5.3', 'Which examples from work are worth keeping?', 'Which cups, who measures them, and the people in the pictures', '28 min', X.OK],
      ['D5.4', 'How does it learn the new without forgetting the old?', 'Old pictures, one number, and the right moment', '28 min', X.T],
      ['D5.5', 'May the new version go to work?', 'Exams, shadow mode, and a way back', '31 min', X.INK],
      ['D5.6', 'One learns, ten change: what can go wrong?', 'Mistakes that travel, first groups, and what never learns', '28 min', X.A],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: the cup hand goes to work',
    [
      'In D0 a robot hand learned to find a cup in **one row of 16 pixels**. It has 10 mm of room on each side.',
      'Now it works at the counter of a canteen, for 40 weeks. It has learned **red cups only**.',
      'Nine other canteens use the same robot with the same **401 numbers** in its network.',
      'If the hand misses, it closes on air. The guest takes the cup without help.',
    ],
    `THE JOB (2 min)
The whole lecture and the exercise use this one small world, so every number can be repeated.
A short repetition of D0: 16 pixels x 3 colours = 48 numbers go in, 8 neurons calculate, one number comes out: the place of the cup. Each neuron has 48 weights and one bias, and the last sum has 8 weights and one bias: 8 x 49 + 9 = 401 numbers. They were learned from 400 pictures of red cups.
THE PLACE AFTER A GRASP: the fingers close until they touch, and sensors in the joints of the fingers say where they stopped. So after a success the robot knows the place of the cup. This is an assumption about our hand; a cheap gripper that only feels "something is there" knows the place to 10 mm at best.
"Grasped" means two things together: the hand arrives at most 10 mm beside the middle of the cup, and the cup does not slip. Only wet cups slip. Shares like "99 of 100" in this lecture are always for dry cups. The missed cups of a week or a year at our counter contain the wet ones, too.
99 of 100 is the median: 30 robots learned with other dice, their results are put in order, and we take the one in the middle. The lowest has 96, the highest 100. Whenever the lecture shows ONE robot, the slide says so.
In our world the nine other canteens never change. That is not realistic, and it makes one thing easy to see: whatever becomes worse there was brought by an update.
A missed cup costs nothing here. Ask the class for jobs where a miss is expensive: medicine, glass, a hot pan.`,
  );
  await H.fig(s, P('opening_job'), 'A robot hand around a red cup at a counter with 16 pixels below it; 100 cups in a week, 40 weeks, 99 of 100 grasped on the first day; ten canteens as small houses', {
    key: 'One robot can become worse alone. **All ten can become worse together.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'One year at work, in ten seconds',
    [
      'For twelve weeks nothing happens. The hand misses 1 to 3 cups a week, and once 15, because the cups were wet.',
      'In week 13 the canteen buys **blue cups**. The hand misses 91 of 100.',
      'An alarm rings. A person measures some cups, and the robot **learns again**. This happens four times.',
      'From week 27 on, red cups come back. It still knows them.',
    ],
    `ONE YEAR (2 min)
Let the animation run twice. It is one real run of the exercise: robot number 1, alarm above 15 missed cups, 400 old pictures mixed in.
Weeks 13, 14 and 15: 91, 48 and 20 missed. In each of these weeks a person measured 40 cups. A fourth alarm came in week 19 with 16 missed cups. Together 160 cups, 40 minutes of work.
The bars are the measured numbers. The single hands and cups in the animation are drawings; they show no measured attempt.
Ask: "What had to happen after the first bad week?" Somebody noticed it. Somebody measured. The network learned. Somebody allowed the new version to work. These are the topics D5.2 to D5.5.
It does not become as good as on the first day: from week 16 on it misses 2 to 16 cups in a week, 6 on average, instead of about 2 in a dry week before. Blue and red together are a harder job for the same 401 numbers.`,
  );
  await H.fig(s, M('opening_year'), 'Animation: a counter with cups and the hand, below it 40 bars with the missed cups of each week; bars jump up in week 13, four triangles show learning, then the bars are low again', {
    key: 'Four times somebody noticed, measured, taught and allowed it. **Each step can go wrong.**',
    src: 'One run of the exercise: robot 1, alarm above 15.',
  });

  D.courseMap(
    'D5',
    `COURSE MAP (1 min)
D5 closes the circle that began with D0. There a network learned before the work. Here it learns during the work.
From before: examples and tests (D0.6), corrections by a person (D2.3), data sheets and permission for pictures (D2.5), new and old examples in one training (D3.3), fair comparisons (D2.9, D3.9).
After it: D4 puts the network on small computers and watches a thousand robots. E3 asks when a machine is safe enough. E4 treats versions of a whole robot, with parts and programs.`,
  );

  // ═════════════════════════════ D5.1
  D.section('D5.1  What changes', 'D5.1');
  s = opener(
    'D5.1',
    'What changes after the first day?',
    ['The network stays exactly as it was. We change one thing at the counter and look at the hand.'],
    'About 24 minutes',
    `TOPIC D5.1 (1 min)
Upper picture: the first day. Lower picture: a blue cup in week 13. The same pixels are lit, only their colour differs. A person sees at once where the cup is. The hand of robot 1 goes 84 mm to the left of it.
Remember from D0.5: the network learned "a lot of red means cup". It has no idea of a cup.`,
  );
  await D.fit(s, P('topic1_opener'), 7.5, 0.95, 5.3, 5.5, 'Above: the hand around a red cup on the first day. Below: a blue cup in week 13, and the hand stands beside it');

  s = D.slide(
    'Title only',
    'Predict first: which change stops the robot?',
    null,
    `PREDICT (3 min)
Give one minute alone, then hands. For each of the four: does the hand still grasp more than 90 of 100, or fewer than 50?
A: every pixel gets 20% less light. B: the camera has slipped 15 mm to the side on its holder, the picture looks completely normal. C: blue cups instead of red ones. D: a new tray, so all cups stand on the left half.
Write the votes on the board. Do not comment. Expect many votes for A or D.`,
  );
  await D.fit(s, P('topic1_four'), 0.6, 1.35, 12.13, 2.7, 'Four counters: A less light, B camera pushed by 15 mm, C blue cups, D cups only on the left; below each the row of pixels');
  D.txt(s, 'On the first day the hand grasped 99 of 100 cups. Then **one** thing changes, and the network stays as it is.', { x: 0.6, y: 4.2, w: 12.13, h: 0.6, fontSize: 20, valign: 'middle' });
  D.table(
    s,
    [
      ['How many of 100 cups does it still grasp?', 'A', 'B', 'C', 'D'],
      ['Your guess', '', '', '', ''],
    ],
    { x: 0.6, y: 4.95, w: 12.13, colW: [6.13, 1.5, 1.5, 1.5, 1.5], fs: 19, rowH: 0.65 },
  );

  s = D.slide(
    'Text left',
    'Two of the four stop it, and two hardly matter',
    [
      'Less light: 91 of 100. The cup is darker, and still the reddest thing in the row.',
      '**Camera pushed by 15 mm: 9 of 100.** The hand misses nearly every cup by nearly the same distance.',
      '**Blue cups: 6 of 100.** The network looks for red.',
      'Only on the left: 99 of 100. These places were in its examples.',
    ],
    `RESULT (3 min)
Compare with the votes on the board.
The bar is the middle value of 30 robots, the thin line goes from the lowest to the highest. For less light the line is long: 64 to 96. The same change hurts some robots far more than others, although all 30 were built in the same way.
B: 15 mm is more than the 10 mm of room. A push of 5 mm still gives 94, and 10 mm gives 52. So the step from "nothing happens" to "nothing works" is small.
D is worth a minute: the places became fewer, and nothing new came. The hand saw such cups on the first day.
Ask: "Which of the four would a guest notice first? Which would a technician find first?"`,
  );
  await H.fig(s, P('topic1_result'), 'Bars, grasped of 100 cups: first day 99, less light 91, camera pushed 9, blue cups 6, only on the left 99', {
    key: 'A large change can be harmless, and 15 mm that nobody sees can stop the work.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The same loss can have two different causes',
    [
      '9 and 6 of 100: the two numbers look the same. The errors do not.',
      'After the push, the hand stands about **14 mm to the left** of every cup. One shift explains nearly everything.',
      'With blue cups it stands **anywhere**. No shift can repair this. The network needs examples.',
      'So “it misses more” is the beginning of the search, not the answer.',
    ],
    `TWO CAUSES (3 min)
Each point is one of 100 cups, measured by a person. Green band: the 10 mm of room.
The points belong to robot 1 and 100 of its cups, so the numbers in the green band (15 and 9 here) differ from the medians of all thirty robots (9 and 6). A few blue points lie outside the picture.
Pushed camera: middle value 14 mm to the left, most points within 5 mm of it.
Blue cups: the points spread over the whole table and beyond, their standard deviation is about 100 mm.
This picture is the most useful tool of the lecture: before anybody trains anything, look at 20 errors.
Ask: "What would you see if a finger of the hand were bent?" All errors shifted to one side again, but the camera is innocent. A picture of errors shows the kind of the fault, not always the part.`,
  );
  await H.fig(s, P('topic1_errors'), 'Two rows of points: with a pushed camera nearly all errors lie about 14 mm to the left; with blue cups they are spread from minus 160 to plus 160 mm', {
    key: '**Look at twenty errors before you teach the robot anything.**',
    src: OWN,
  });
  D.deeper(s, 'D5.G1', 'Kinds of change');

  s = D.slide(
    'Title only',
    'The world, the robot or the job can change',
    null,
    `THREE PLACES (2 min)
Ask for more examples and let the class sort them. A vacuum cleaner with hair in its brush: the robot. A new carpet: the world. "From today on also in the evening": the job.
Why sorting helps: the three groups have different people. For the robot you call the technician. For the world you talk to the canteen. For the job you ask who ordered it.
Changes of the job are the ones that nobody reports, because nobody thinks of them as a change: "It can do cups, so let it do glasses, too."
The cloth: before anybody cleans, measures or repairs something at a robot, the arm lies on a support, the power is disconnected, and somebody has checked it. An emergency stop is not enough (A5.7).
The next slide takes one example from the middle card.`,
  );
  cards(
    s,
    [
      ['The world', ['- blue cups instead of red ones', '- a lamp gets weaker, the sun stands lower', '- a new floor, a new chair, a wet table', '- people walk another way'], X.S],
      ['The robot', ['- somebody pushes the camera', '- a wheel or a rubber finger wears down', '- dust on the lens', '- an old battery gives less voltage'], AMB],
      ['The job', ['- cups only on the left', '- “Take the glasses, too”', '- a second canteen', '- work in the evening'], X.T],
    ],
    1.35,
    3.7,
    { f1: 23, f2: 18, line: 1 },
  );
  key(s, 'Ask **what** has changed before you ask how to teach it. A person with a cloth is faster than any training.', 5.3, 1.1, 20);

  s = D.slide(
    'Text left',
    'The body changes, too: a worn wheel',
    [
      'A robot counts the turns of its wheels and multiplies by the size of the wheel.',
      'The rubber wears down: **100 mm become 98 mm**. This is 2%.',
      'After 50 m by its own count, the robot is at 49 m. The door is 1 m further.',
      'No network and no new examples are needed. **One number** in the program is old.',
    ],
    `WORN WHEEL (2 min)
Calculation: the robot believes in 100 mm. 50 m are 50 / (3.1416 x 0.100) = 159.2 turns. With 98 mm these turns give 159.2 x 3.1416 x 0.098 = 49.0 m.
Real robots do not drive 50 m by counting only: they look at walls or marks and correct the place (A3, B1). But the camera, the arm and the wheels all have such numbers: size, angle, offset. They are called calibration.
Who measures them again, and when? C2.G18 shows a robot that estimates such a number while it drives.
We come back to "one number" in D5.4.`,
  );
  await H.fig(s, P('topic1_wheel'), 'Two drives with the same number of turns: with new wheels of 100 mm the robot comes 50 m far, with worn wheels of 98 mm 49 m', {
    key: 'Some changes need examples. **Others need one new measurement.**',
    src: 'Own calculation: 2% of 50 m.',
  });

  s = D.slide(
    'Text left',
    'Sudden, slow, or coming back',
    [
      '**Sudden:** from one day to the next. It is easy to notice, and somebody usually knows the reason.',
      '**Slow:** each week looks like the week before.',
      '**Coming back:** winter, holidays, the evening shift. What the robot learned in the last winter would help again.',
      'So a robot that keeps only the newest examples forgets every summer how to work in winter.',
    ],
    `THREE SHAPES (2 min)
The curves are drawings of the idea, not measurements.
Ask for an example of each kind from the life of a delivery robot in a city: a new building site (sudden), trees that grow into the picture (slow), snow (coming back).
The word in the literature is drift, or concept drift. We use "change", because "drift" already means something else in this course (B3, C2: a value that wanders away).
Gama and others (2014) give a good overview with these shapes.`,
  );
  await H.fig(s, P('topic1_time'), 'Three curves over time: a sudden step down, a slow fall, and a value that falls and comes back twice', {
    key: 'The shape decides **how fast** you must look, and **what** you must keep.',
    src: `Drawing. The shapes: ${D.cite('gama2014')}`,
  });

  s = D.slide(
    'Text left',
    'A slow change hides in its first weeks',
    [
      'A lamp gets weaker. Every week it loses 2.5% of the light that it had on the first day.',
      'Missed cups in the first eight weeks: 1.5, 2, 3, 4, 5.5, 7.5, 10, 12.',
      'No single step is worth a phone call. After 20 weeks half of the light is gone, and the hand misses **more than 70 of 100**.',
      'A wet week has the same number of missed cups as week 20. So one number from one week cannot say what is going on.',
    ],
    `SLOW (3 min)
Each bar is the middle value of 30 robots. Wet weeks are left out of this picture, so real weeks jump more.
The light falls in equal steps, from 100% in week 12 to 50% in week 32, and then stays there. In week 32 the middle robot misses 72, in week 40 it misses 71.
Cover the right half of the picture with a paper and ask week by week: "Would you call somebody now?" Most people call when they see a number that is twice as large as the last one. Here this never happens after the first weeks.
A wet week: about 11 missed. Week 19 and 20 of the year: 10 and 12.
This is the reason for the next topic.`,
  );
  await H.fig(s, P('topic1_fading'), 'Bars of missed cups for 40 weeks: about 2 until week 12, then slowly more, 12 in week 20, 71 in week 40', {
    key: 'Every week is only a little worse than the last one. **Compared with the first day, it is a disaster.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'A change of the pictures is not always a loss',
    null,
    `TWO QUESTIONS (2 min)
Read the table line by line. Light 30% stronger: a camera program would say "the pictures are completely different", and the hand grasps 95.
Pushed camera: the average colour is the same as before, because the whole row is only shifted by less than one pixel. The hand fails. A cleverer look at the pictures could find it, for example "where do cups never stand?", but not the average.
So a detector that only watches the pictures cries at harmless changes and sleeps through dangerous ones. A detector that only counts missed cups finds what hurts, but late when it is rare.
The two questions at the bottom lead to D5.2.`,
  );
  D.table(
    s,
    [
      ['What changes', 'Do the pictures look different?', 'Grasped, of 100', 'Must somebody act?'],
      ['Light 30% stronger', 'yes, clearly', '95 (87 to 99)', 'soon, not today'],
      ['Cups only on the left', 'hardly', '99 (94 to 100)', 'no'],
      ['Light 20% weaker', 'yes, clearly', '91 (64 to 96)', 'it depends on the robot'],
      ['Camera pushed by 15 mm', '**no**', '**9** (4 to 29)', '**yes, today**'],
      ['Blue cups', 'yes, clearly', '**6** (4 to 7)', '**yes, today**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 3.5, 2.5, 2.73], fs: 19, rowH: 0.65 },
  );
  key(s, 'Two different questions: **Has something changed? Does it hurt?**', 5.5, 0.75, 21);
  src(s, OWN + ' Middle value, in brackets the lowest and the highest.');

  s = D.slide(
    'Title only',
    'Your turn: one year in this building',
    null,
    `CLASS TASK (3 min)
A delivery robot brings parcels to the rooms of this building. Groups of two, two minutes, three lines.
Possible answers: the lift gets a new door (sudden, the robot stands still), chairs stay in the corridor before exams (coming back, more waiting), the floor is waxed (sudden, wheels slip), the battery gets old (slow, it comes home later), posters on the glass door (sudden, it suddenly sees a door that was invisible).
The third column is the important one. If the answer is "nobody", you have found the subject of the next topic.`,
  );
  D.table(
    s,
    [
      ['What will change for a parcel robot?', 'Sudden, slow, or coming back?', 'Who or what would notice it first?'],
      ['The floor is waxed', 'sudden, and every summer', 'the wheels slip: the count does not fit the map'],
      ['', '', ''],
      ['', '', ''],
      ['', '', ''],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 3.6, 4.33], fs: 18, rowH: 0.72 },
  );
  key(s, 'Find three more, in pairs, in two minutes. If nobody would notice it, write **“nobody”**.', 5.4, 0.85, 20);

  // ═════════════════════════════ D5.2
  D.section('D5.2  Noticing it', 'D5.2');
  s = opener(
    'D5.2',
    'How does the robot notice that it has become worse?',
    ['A bad week can be chance. A slow change can look like chance. We need a rule for the alarm.'],
    'About 27 minutes',
    `TOPIC D5.2 (1 min)
The picture is one real year of the exercise until week 26, robot 1, with a lamp that gets weaker from week 13 on. The orange bars begin when the change begins. The robot does not have these colours.
Let each student write down one week number: "Here I would have called somebody." Collect five answers. They will differ by ten weeks.
Week 2 has 15 missed cups and is a wet week. Whoever calls at 15 calls in week 2 for nothing.`,
  );
  await D.fit(s, P('topic2_opener'), 7.5, 0.95, 5.3, 5.5, 'Bars of missed cups for 26 weeks: one high bar in week 2, low until week 12, then rising with ups and downs');

  s = D.slide(
    'Title only',
    'Three signals, and what they cost',
    null,
    `THREE SIGNALS (3 min)
The hand feels whether something is between the fingers: a switch, or the current of the motor (A3). So counting missed cups is free.
The average colour of all pixels of a week is free, too. It needs no right answer.
The third signal needs a person. Our assumption for the whole lecture: 15 seconds for one cup with a ruler. Ten cups are 2.5 minutes in a week.
At a real counter nobody reaches under a working arm with a ruler. Either the robot is made safe first (arm down on a support, power disconnected, checked; an emergency stop is not enough), or the place is measured from outside, for example with a second, fixed camera.
Only the third signal knows how far the hand was beside the cup, and to which side.
Real robots have more signals: how often a person takes over, how long a job takes, how large the difference between two sensors is. They all fall into these three groups: results, inputs, and checked samples.`,
  );
  cards(
    s,
    [
      ['Count the misses', ['After each grasp the hand feels: cup or air.', '**Costs nothing.** Says nothing about the reason.'], X.A],
      ['Compare the pictures', ['Average colour of all cups of the week, compared with the first day.', '**Costs nothing.** Does not know whether it hurts.'], X.S],
      ['Let a person measure', ['Ten cups each week, chosen by chance, with a ruler.', '**2.5 minutes a week.** Says how far, and to which side.'], X.OK],
    ],
    1.35,
    3.3,
    { f1: 22, f2: 19, line: 1 },
  );
  key(s, 'Each signal gets a limit. If the value of a week is above the limit, the robot calls a person: an **alarm**.', 4.9, 1.0, 20);
  src(s, 'Assumption in the whole lecture: a person needs 15 s to measure one cup.', 0.6, 6.1);

  s = D.slide(
    'Title only',
    'Predict first: which signal sees the pushed camera?',
    null,
    `PREDICT (2 min)
All three limits are set equally strictly: when nothing has changed, each of the three rings in 1 of 100 weeks. So the comparison is fair.
Ask for hands for A, B and C, then: "And which one sees that 5 of 100 cups are blue?"
Do not explain yet. The table on the next slide has both answers.`,
  );
  D.txt(s, 'The camera is pushed by 15 mm. The hand then misses 91 of 100 cups. Which signal rings **in the first week**?', { x: 0.6, y: 1.35, w: 12.13, h: 0.9, fontSize: 22, valign: 'middle' });
  choices(s, ['The count of **missed cups**', 'The average colour of the **pictures**', 'The **ten cups** that a person measures'], 2.45, 0.95, 1.1);
  key(s, 'Several answers can be right. And a harder one: which of them notices that **5 of 100** cups are blue?', 5.85, 0.8, 19);

  s = D.slide(
    'Title only',
    'No signal sees everything',
    null,
    `THE TABLE (4 min)
Give the class a minute to read it. Then ask three questions.
1. Which line shows a change that the pictures cannot see? The pushed camera: 1%, and 1% is the rate of false alarms. So it sees nothing at all.
2. Which signal rings although nothing is wrong? The pictures, when the light is 30% stronger: the hand grasps 95.
3. What is hardest to notice for all three? A few blue cups. Five of 100 are lost, week after week, and always the same guests: those with a blue cup. The average of all cups looks nearly normal.
How the three values are made: (1) the number of missed cups; (2) the average red, green and blue of the week, compared with the first day, and the largest of the three differences; (3) the average of ten signed errors, so left and right cancel. The limit of each signal comes from 200 quiet weeks of 30 robots (D5.G2 in the book).
The numbers are the chance to ring within the first week. Whoever waits has more chances.
"Grasps" is the middle value of 30 robots after the change.
A good system uses at least two signals: one that hurts, and one that explains.`,
  );
  await D.fit(s, P('topic2_table'), 0.6, 1.3, 12.13, 4.1, 'Table: six changes against three signals with the chance of an alarm in the first week. Blue cups 100, 100, 93%. Five of 100 blue 6, 44, 36%. Camera pushed 100, 1, 100%. Weaker light 32, 100, 16%. Stronger light 8, 100, 3%. Only left 1, 1, 1%');
  key(s, 'Chance of an alarm in the first week. **The average colour misses the pushed camera. Counting misses the few blue cups.**', 5.55, 0.75, 19);
  src(s, OWN + ' Each limit rings in 1 of 100 weeks in which nothing has changed.');

  s = D.slide(
    'Text left',
    'Low limit: false alarms. High limit: missed changes',
    [
      'A normal week has about 2 missed cups. A **wet week** has about 11. One week in six is wet.',
      'If 5 of 100 cups are blue, every week gets about five more misses.',
      'A **false alarm** rings although nothing has changed. A **missed change** stays silent although something has.',
      'The two hills overlap. No limit separates them.',
    ],
    `TWO HILLS (3 min)
The picture shows how probable each number of missed cups is. Upper picture: a healthy robot. The small second hill between 6 and 15 is the wet weeks. Lower picture: the same with five blue cups in 100.
Low limit, more than 5: rings in 17% of the healthy weeks and in 72% of the changed weeks. High limit, more than 15: 1% and 9%.
Let the class choose where to put the line. Everybody who moves it to the left buys false alarms, everybody who moves it to the right buys waiting.
The same two mistakes exist in every alarm: smoke detector, medical test, spam filter. C6.G9 and C2.G21 use the same words.`,
  );
  await H.fig(s, P('topic2_limits'), 'Two histograms of missed cups in one week. Nothing changed: rings in 17% above 5 and in 1% above 15. Five of 100 cups blue: 72% and 9%', {
    key: 'Moving the line exchanges one mistake for the other. **It removes neither.**',
    src: 'Own calculation: 2 of 100 missed, in one of six weeks 11; with blue cups 4.7 more.',
  });

  s = D.slide(
    'Text left',
    'What does a rule cost in a whole year?',
    [
      'Limit 5: it notices the blue cups after 1.4 weeks. But it also calls a person **seven times** in a year in which nothing happens.',
      'Limit 15: one false alarm in two years. It needs **almost 12 weeks**, and until then the hand misses 55 cups for nothing.',
      'People who are called seven times for nothing stop coming. Then the best alarm is useless.',
    ],
    `COSTS (3 min)
Each point is one limit, calculated exactly for a year of 40 weeks. Assumption: the weeks are independent of each other, and one in six is wet.
Waiting costs cups: about 4.7 more misses per week. Limit 5: 1.4 x 4.7 = 7 cups. Limit 10: 4.7 x 4.7 = 22. Limit 15: 11.7 x 4.7 = 55.
Which one is right? This depends on what an alarm costs and what a miss costs. If a miss breaks a glass of medicine, take limit 5 and pay for the visits. If a visit costs a day of travel, take 15.
The answer comes from the people who pay, not from a formula. A formula can show them the choice.
People and alarms that ring too often: E3.G9.
The green point is the next slide.`,
  );
  await H.fig(s, P('topic2_tradeoff'), 'Curve: false alarms in a quiet year against weeks until five blue cups in 100 are noticed. Limit 5: 7 and 1.4. Limit 10: 3.7 and 4.7. Limit 15: 0.5 and 11.7. A green point far below the curve: 0.4 and 3.8', {
    key: 'With one limit you can choose a point on this line. **A better rule lies below it.**',
    src: 'Own calculation, exact, for independent weeks.',
  });
  D.deeper(s, 'D5.G2', 'Tests for a change');

  s = D.slide(
    'Text left',
    'Add up the weeks: small signs become a large one',
    [
      'One week with 7 missed cups is not enough for an alarm. Three such weeks in a row are.',
      'So the robot keeps a **sum**. Each week adds its missed cups and takes away 4.',
      'A normal week pulls the sum down to zero. A wet week counts as 6 at most, so it cannot ring alone.',
      'Above 4 it rings: 0.4 false alarms in a year, and **3.8 weeks** instead of 11.7.',
    ],
    `THE SUM (4 min)
S is the sum, m is the number of missed cups of this week, min(m, 6) means: at most 6.
Calculate three weeks together. The sum is 0. Week with 6 missed: 0 + 6 - 4 = 2. Week with 9 missed: it counts as 6, so 2 + 6 - 4 = 4. Again 9: 6. Above 4, so it rings.
A normal week with 2 missed: 2 - 4 = -2, and the sum never goes below 0.
A wet week alone brings +2. Two wet weeks in a row bring 4 and do not ring yet.
This is the idea of Page from 1954, called CUSUM. He invented it for factories that watch their machines. The limit of 6 is our addition for the wet weeks. Without it the best sum needs 6.3 weeks.
Three weeks with 7, 7, 7: the sum is 2, 4, 6, and it rings in the third.
The large changes are noticed later: if all cups are blue, one limit rings in the first week, the sum only in the third, because every week counts as 6 at most. So one uses both together. Adding up helps against SMALL changes that stay.
In the animation: weeks drawn by chance with a typical ending.`,
  );
  await H.fig(s, M('topic2_sum'), 'Animation: above, missed cups per week with a limit of 15 that is never reached; below, a sum that stays near zero for 12 weeks and passes 4 in week 15', {});
  H.formula(s, 'D5_eq_sum', 'S: the sum\nm: missed this week', 5.7, 5.5, 7.03, 0.95, { fs: 22, split: 4.6, size: 15 });
  src(s, `Idea: ${D.cite('page1954')}. Own calculation, exact.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Compare with the first weeks, not with last month',
    [
      'The lamp gets weaker, now by only 1% of its first light each week.',
      'A rule that compares with **the first eight weeks** rings in all 30 canteens, in the middle in week 31.',
      'A rule that compares with **the last four weeks** rings in only 13 of 30 before the year ends. It gets used to the loss.',
      'So store the first weeks, and do not touch them.',
    ],
    `REFERENCE (3 min)
Both rules ring when the week has more than 10 missed cups above the average of their reference weeks. Only the reference is different.
At the end of the year the hand misses 26 of 100 (17 to 55).
With 2.5% each week both rules ring, in week 20 and in week 22. The slower the change, the worse the short memory.
Everyday example: you do not see your younger brother grow, your grandmother who comes once a year does.
The other side: if somebody has changed the job on purpose, the first weeks are no longer a fair comparison. Then one stores a new reference, by a decision of a person, with a date.`,
  );
  await H.fig(s, P('topic2_reference'), 'Bars of missed cups that rise slowly from 2 to 26; a green line in week 31 where the comparison with the first weeks rings', {
    key: 'A reference that moves with the robot **hides exactly the slow changes**.',
    src: 'Own calculation, 30 robots. It rings at more than 10 missed cups above the reference weeks.',
  });

  s = D.slide(
    'Title only',
    'An alarm means: come and look',
    null,
    `DIAGNOSIS (4 min)
An alarm says that something is wrong. It does not say what to do. A robot that starts a training after every alarm will learn from wet cups and from a pushed camera.
Do it as a game: you say the second column, the class says the cause and the repair.
Order matters: first look, then clean and measure, then teach. The first two take ten minutes.
SAFETY, say it aloud: before a hand goes near the robot, the arm lies on a support, the power is disconnected, and somebody has checked that nothing moves. An emergency stop is not enough, because the energy is still connected (A5.7). Looking from a distance and reading the list of errors need no hand at the robot. At a large robot only trained people do this work.
Line 4 is important: "nothing" is a good answer. Write the alarm and the reason into the list anyway. If "wet cups" stands there ten times, the canteen needs a towel.
C6.7 finds faults with the same thought: one symptom, several causes, look for the difference.`,
  );
  D.table(
    s,
    [
      ['The person sees', 'Probable cause', 'What helps'],
      ['all errors to the same side, about 14 mm', 'the camera or the hand has moved', 'turn it back, or **measure one number again**'],
      ['good for red cups, bad for blue ones', 'something new has come', '**new examples** of the new thing'],
      ['errors that grow from week to week', 'light, dust, wear', '**clean, repair, change the lamp**, then examples'],
      ['many errors in one week, then none', 'wet cups, a party', '**nothing**, but write it down'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 3.5, 4.23], fs: 18, rowH: 0.72 },
  );
  key(s, 'First **look**, then **repair**, then teach. **Before you touch the robot:** arm down on a support, power disconnected, checked. An emergency stop is not enough.', 5.25, 1.1, 20);

  // ═════════════════════════════ D5.3
  D.section('D5.3  Examples from work', 'D5.3');
  s = opener(
    'D5.3',
    'Which examples from work are worth keeping?',
    ['The robot sees 4,000 cups in a year. A person has time for a few of them. And there are people in the pictures.'],
    'About 28 minutes',
    `TOPIC D5.3 (1 min)
The picture shows 400 cups of four weeks. 20 of them are blue. The box below has room for 40.
Time: 15 s per cup. All 4,000 cups of a year are 16.7 hours with a ruler. 40 cups are 10 minutes.
Ask: "Which forty would you take?" Do not discuss it yet, the prediction comes in two slides.`,
  );
  await D.fit(s, P('topic3_opener'), 7.5, 0.95, 5.3, 5.5, '400 cups in rows, 20 of them blue, and an arrow to a box with 40 empty places');

  s = D.slide(
    'Text left',
    'Only a success brings its answer with it',
    [
      'A training example needs two things: a picture and the **right answer** (the label, D0.1).',
      'If the hand has grasped the cup, its **fingers feel** where the cup is. The label is free.',
      'If it has closed on air, it knows only “wrong”. It does not know **where the cup stood**.',
      'So the examples that it needs most are the ones that need a person.',
    ],
    `FREE ANSWERS (3 min)
Left: the hand came down at 171 mm, and the cup stands at 170 mm. The fingers have closed around it. Sensors in their joints say where they stopped: 170 mm, the place of the cup. So the label is what the fingers feel, and not the answer of the network. That the fingers are so exact is an assumption about our hand. A gripper that only feels "something is there" knows the place to 10 mm, and with such labels a network cannot become more exact than that.
A wet cup that slips is a failure, too, although the hand was at the right place. So "missed" does not always mean "wrong place".
Right: the hand has closed 11 cm beside the cup. It knows "not here". That is far less than "there".
This difference is general. A failure says that something was wrong. A correction says what would have been right.
Which failures should one record, then? All of them, with a picture: they are the exam of tomorrow and they ring the alarm. For the training, a failure counts only when a person adds the right answer, or when the robot shows how it came back from it (D2.3, D3.6).
Learning from "wrong" alone is possible: this is learning by trying (D2.1). It needs far more tries.`,
  );
  await H.fig(s, P('topic3_free'), 'Left: the hand came down at 171 mm around a red cup, and its fingers feel the place of the cup, 170 mm. Right: the hand beside a blue cup has closed on air and does not know the place', {
    key: 'A failure says **“wrong”**. A correction says **what would have been right**.',
  });

  s = D.slide(
    'Title only',
    'Predict first: which forty cups?',
    null,
    `PREDICT (2 min)
The situation: 5 of 100 cups are blue. The hand misses nearly all of them, and also a few red ones. (No wet cups in this calculation.)
In every case the robot learns the same way afterwards: 40 cups from work and 400 old pictures, 8,000 steps.
Ask for a reason with each vote. Good arguments: A gives a fair picture of the real work. B contains many blue cups. C needs no person at all.
Then ask: "How many blue cups will be in each group of forty?" For A everybody can calculate it: 5% of 40 are 2.
In A and B a person measures all forty, also the cups that the hand has held. So every place comes from the same ruler, and both ways cost the same ten minutes. If the robot took the places of the held cups from its fingers, A would cost less than a minute, and B about six. The exercise counts in the same way: every chosen cup, and every cup of an exam.`,
  );
  D.txt(s, 'Five of 100 cups are blue. In four weeks the robot has seen 400 cups, 20 of them blue. It may learn from **forty**.', { x: 0.6, y: 1.35, w: 12.13, h: 0.9, fontSize: 21, valign: 'middle' });
  choices(s, ['**Any forty**, by chance. A person measures them, 10 minutes', '**The missed ones first.** A person measures them, 10 minutes', '**Only grasped ones.** The hand knows the answers itself, 0 minutes'], 2.45, 0.95, 1.1);
  key(s, 'After which of the three does the hand grasp most **blue** cups? How many blue cups are in each forty?', 5.85, 0.8, 19);

  s = D.slide(
    'Text left',
    'Missed cups teach more than any cups',
    [
      'By chance: 2 blue cups in the forty. Afterwards the hand grasps 20 of 100 blue cups.',
      'Missed ones first: **19 blue cups**, and 57 of 100. The same ten minutes of work.',
      'Only grasped ones: hardly ever a blue cup, in the middle none. It knows blue cups as little as before.',
      'The red cups suffer a little: 99 before, 92 after “missed ones first”.',
    ],
    `RESULT (3 min)
In the first two cases a person worked for ten minutes. The difference is only the choice.
The thin lines are long: after "any forty" the 30 robots lie between 4 and 52. With two blue cups, luck decides which two.
The shares are medians: the 400 cups held between 9 and 36 blue ones, 20 in the middle. If fewer than 40 were missed (28 of 30 robots), the rest was filled by chance with grasped ones.
Choosing the examples that teach most is called active learning. Here the choice is easy, because the hand feels its misses. If a robot cannot feel them, it can ask itself: where do five networks disagree, or which picture is most unlike the old ones? Both ways find all 20 blue cups here (D5.G3).
The red cups: the network has one set of numbers for both colours. D5.4 deals with it.`,
  );
  await H.fig(s, P('topic3_forty'), 'Three rows of forty cups: any forty contain 2 blue ones and lead to 20 of 100 grasped blue cups, missed ones first 19 and 57, only grasped ones 0 and 5', {
    key: '**What the hand never grasps, it never learns from its successes.**',
    src: OWN,
  });
  D.deeper(s, 'D5.G3', 'Choosing examples');

  s = D.slide(
    'Text left',
    'Its own answers cannot teach it',
    [
      'The lamp gets weaker for 20 weeks. Each week the robot learns from 40 cups. Who gives the answers?',
      '**The robot itself:** it takes its own guess as the right answer. The result is the same as learning nothing.',
      '**Its hand:** only cups that it has grasped. This helps for a while, but the difficult cups are missing.',
      '**A person:** 84 of 100 at the end.',
    ],
    `WHO GIVES THE ANSWER (3 min)
If the robot uses its own guess as the label, the error is zero at that moment: guess minus guess. So there is nothing to learn from. D5.G8 shows it with one line. In our run the labels of older weeks and the 400 old pictures still move the numbers a little. We checked what they do alone: with old pictures only, and no cup from work, the result is 32, too.
Large systems do use their own answers for training, but only with something from outside that filters them: a second sensor, a later moment (the cup is nearer now), a person who checks a part.
"Only grasped" works better than one may think: 66 against 31, and no person needed. The success of the hand is a true signal from the world. But week after week the dark cups that it misses are not in its notebook.
The person: 40 cups per week, ten minutes each week, 200 minutes in total.`,
  );
  await H.fig(s, P('topic3_loop'), 'Four curves over 20 weeks of weaker light: with a person 84 of 100 at the end, only grasped cups 66, own answers 32, no learning 31', {
    key: 'The right answer must come **from outside the network**: from a person, or from the hand that feels the cup.',
    src: OWN,
  });
  D.deeper(s, 'D5.G8', 'When a robot teaches itself');

  s = D.slide(
    'Title only',
    'Two piles: one for learning, one for counting',
    null,
    `TWO PILES (2 min)
Ask: "In our forty cups, 19 are blue. How many of 100 guests bring a blue cup?" The class may say half of them. Wrong: the pile was chosen, it does not show the world. The truth is 5 of 100.
So a robot that keeps only its failures cannot say any more how good it is. It needs a second, small pile that is drawn by chance and never sorted.
Ten cups each week are 400 in a year. From 400 cups with 5% blue one can estimate the share as 3 to 8%.
How to draw ten by chance from a stream whose length nobody knows: D5.G3 has five lines of Python for it.
A pile for the exam of a new version is a third use. D5.5 comes to it.`,
  );
  cards(
    s,
    [
      ['Pile 1: for learning', ['The missed cups, and whatever looks new.', 'It is **chosen**: in our example every second cup is blue.', 'It says nothing about how often blue cups come.'], X.T],
      ['Pile 2: for counting', ['Ten cups a week, drawn **by chance**, before anybody looks at them.', 'Here 5 of 100 are blue, as at the counter.', 'It says how good the robot is today.'], X.OK],
    ],
    1.35,
    3.5,
    { f1: 23, f2: 20, line: 1 },
  );
  key(s, 'Never count with the pile that you have chosen for learning. **It would say that half of all guests bring blue cups.**', 5.1, 1.05, 20);

  s = D.slide(
    'Text left',
    'When a person takes over, three moments differ',
    [
      'Often a person watches a robot arm during its first months. If something goes wrong, the person takes over, and gives back.',
      'The steps of the person are the best examples: they start where the robot was in trouble.',
      'The seconds **before** the take-over are bad examples. Do not copy them.',
      'Corrections as a method: lecture D2, topic D2.3.',
    ],
    `TAKE-OVERS (3 min)
D2.3 explains why such corrections help: they show the way back from places that a perfect teacher never visits.
Here the question is what to do with the recording. A take-over is a label that costs nothing extra: the person had to help anyway.
How long is "just before"? People need time to notice and to react. In the study on the next slide about two seconds were cut out of the normal pile.
Normal work is recorded in large amounts. If you keep all of it, the few corrections drown. So one either throws some of it away or counts the corrections more often.
Ask: "What if the person takes over out of boredom?" Then the label is wrong. So one writes down who took over and why.`,
  );
  await H.fig(s, P('topic3_takeover'), 'A bar of one drive: the robot works, just before it failed, the person drives, the robot works again; below each part what it is worth for learning', {
    key: 'Three kinds of moments: keep some, throw away, **count more**.',
    src: `The idea: ${H.cites('kelly2019', 'liu2023sirius')}`,
  });
  D.deeper(s, 'D5.G5', 'Learning from take-overs');

  s = D.slide(
    'Title only',
    'A study: keep 500 recordings, and choose them well',
    null,
    `SIRIUS (3 min)
Sirius is a system from the University of Texas at Austin (2023). A robot arm works, a person watches and takes over when needed, and the robot learns again in rounds, on the job.
Four tasks: two in simulation (one is to put a ring over a peg, one to hang up a tool) and two real ones (push a gear onto a shaft, pack a coffee capsule).
The method that weights the moments was better than the best other method by 8% in simulation and by 27% on the real robots, as the authors report it.
The memory experiment was done with the two simulated tasks only: they limited the store to 500 recordings instead of more than 3,000 in the first task and more than 1,600 in the second. The result did not fall when the store kept the recordings with take-overs.
What to take from it: how you choose can matter more than how much you store. And: one laboratory, four tasks, few real trials.`,
  );
  D.table(
    s,
    [
      ['Sirius (2023): a robot arm learns on the job', 'What they found'],
      ['The steps of the person count as much as all other steps together', 'half of the training weight, for a small part of the steps'],
      ['The steps just before a take-over', 'count zero in the training'],
      ['Success, compared with the best other method', '**8%** better in simulation, **27%** on real robots'],
      ['In simulation: memory with 500 recordings instead of more than 1,600 or 3,000', '**as good as with all of them**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.4, 5.73], fs: 18, rowH: 0.75 },
  );
  key(s, 'How you choose can count more than how much you store.', 5.4, 0.7, 21);
  src(s, `${D.cite('liu2023sirius')} Four tasks, one laboratory.`);

  s = D.slide(
    'Text left',
    'What belongs to an example in the notebook',
    [
      'A picture and a number are not enough. In half a year somebody will ask: “Where does this one come from?”',
      '**Who said so** separates a ruler from the guess of a network.',
      '**Why it was kept** separates the two piles.',
      '**When** helps after a push of the camera: older examples are wrong then.',
      '**Until when** is a promise to people.',
    ],
    `THE NOTEBOOK (2 min)
Read the entry aloud and ask which line one could leave out. Then give a situation in which exactly this line is missed.
"Week 13, canteen 4": the camera of canteen 4 was pushed in week 20. All examples of canteen 4 before week 20 now show the old place. Without the line you cannot find them.
"By version 3": later you can ask whether version 7 would answer better.
"Until when": if a guest asks for deletion, somebody must find the entry.
The data sheet for a whole collection is in D2.5 and D2.G22. This here is the label on one single bottle.`,
  );
  await H.fig(s, P('topic3_entry'), 'A card for example 1,307: the picture, right answer 200 mm, measured by a person with a ruler, robot answered 116 mm by version 3, week 13, canteen 4, kept because missed, delete after 12 months', {
    key: 'An example without its story **cannot be corrected later**.',
  });

  s = D.slide(
    'Text left',
    'A robot at work also records people',
    [
      'A robot that learns at work collects pictures of a real place. Real places have guests, children, screens and letters.',
      'A face, a voice or a number plate belongs to a person. The rules of **data protection** apply, in the EU and in Türkiye (E3.4).',
      'Our hand needs 48 numbers and one place. It can cut them out itself and forget the rest at once.',
    ],
    `PEOPLE (3 min)
Left: what a camera above a counter could send away. Right: what this job needs. The row of pixels shows no person.
The best protection is not to collect. What was never stored cannot be stolen, sold or shown by mistake.
Law, in one sentence: whoever collects data about people needs a reason that the law accepts, must say what it is for, must not collect more than needed, and must delete it when it is no longer needed. GDPR, Article 5, and the Turkish law no. 6698, Article 4, use nearly the same principles. E3.4 has the details. This is no legal advice.
Ask: "What about a robot that has to learn to walk around people?" It needs people in the pictures. Then ask them, show a sign, blur faces in the robot, and keep the pictures for a short time.`,
  );
  await H.fig(s, P('topic3_people'), 'Left: three grey persons behind a red cup in a camera picture. Right: only the row of 16 pixels and the place 200 mm', {
    key: 'Decide **before the first picture** what leaves the robot, who sees it, and when it is deleted.',
    src: `Principles: ${H.cites('eu2016-679', 'kvkk6698')}`,
  });

  s = D.slide(
    'Title only',
    'Pictures from a test robot reached the internet',
    null,
    `A REAL CASE (3 min)
MIT Technology Review reported it on 19 December 2022 (Eileen Guo). In 2020, test versions of a vacuum robot recorded homes. The company confirmed that the pictures came from its robots.
The company said that the people who used the robots, paid helpers and employees, had signed an agreement. It did not show these agreements to the magazine. Whether everybody in the pictures had agreed, the report cannot say. The robots were special development versions, never sold, with a green label "video recording in progress", according to the company.
The pictures went to a service company that lets people draw boxes around furniture. From there some workers shared them in closed groups. The magazine saw 15 of these screenshots. One showed a woman in her bathroom.
Nobody attacked anything. The way was: robot, company, service company, worker, social network. The first four were part of the plan, because people had to mark the things in the pictures. The last one was forbidden and happened all the same.
Ask the class which of the five questions on the right would have stopped it. Most likely the second and the third.
Tell it soberly. The person in the picture is real.`,
  );
  D.card(s, 0.6, 1.35, 5.9, 4.3, { line: X.A, lw: 2 });
  D.txt(
    s,
    ['**What happened**', '- 2020: test versions of a vacuum robot record homes, to learn furniture.', '- Their users had signed an agreement, says the company.', '- Workers of another company mark the things in the pictures.', '- 2022: 15 pictures are found in closed groups on the internet. One shows a woman in her bathroom.'],
    { x: 0.85, y: 1.5, w: 5.4, h: 4.0, fontSize: 18, paraSpaceAfter: 8, valign: 'middle' },
  );
  D.card(s, 6.83, 1.35, 5.9, 4.3, { line: X.OK, lw: 2 });
  D.txt(
    s,
    ['**Questions before the first picture**', '- Can the robot learn it without a picture of people?', '- Can it cut them out before it sends anything?', '- Who will see the pictures, by name?', '- Do the people know this, and can they say no later?', '- When are they deleted, and who checks it?'],
    { x: 7.08, y: 1.5, w: 5.4, h: 4.0, fontSize: 18, paraSpaceAfter: 8, valign: 'middle' },
  );
  key(s, 'Every person who labels your pictures **looks at your pictures**.', 5.8, 0.62, 20);
  src(s, `${D.cite('guo2022roomba')} The company confirmed the source of the pictures.`);

  // ═════════════════════════════ D5.4
  D.section('D5.4  Learning again', 'D5.4');
  s = opener(
    'D5.4',
    'How does it learn the new without forgetting the old?',
    ['Forty blue cups are measured. Now the network trains again. Something unexpected happens to the red ones.'],
    'About 28 minutes',
    `TOPIC D5.4 (1 min)
The picture gives the result away, so cover it or go on quickly if you want the prediction first.
In D0 the network started from random numbers. Now it starts from the numbers of the first day. Everything it knows about red cups is in these 401 numbers, and in nothing else.`,
  );
  await D.fit(s, P('topic4_opener'), 7.5, 0.95, 5.3, 5.5, 'Bars before and after learning from blue cups only: red falls from 99 to 7, blue rises from 5 to 91');

  s = D.slide(
    'Text left',
    'It forgets red cups within ten steps',
    [
      'The network learns from 40 blue cups and from nothing else.',
      'After **10 steps** it grasps only 15 of 100 red cups, and it has not learned the blue ones yet.',
      'After 8,000 steps: 91 of 100 blue cups, and **7 of 100 red ones**.',
      'This is called **catastrophic forgetting**. A network has it, because a training makes the loss of its examples small, and of nothing else.',
    ],
    `FORGETTING (4 min)
Watch the red curve in the first second, then the blue one. The steps on the axis are not even: 0, 1, 2, ... then 10, 100, 1,000.
One step is one picture. Robot 1 jumps between 21 and 96 in the first four steps, because each single blue cup pulls the numbers in another direction. The middle of all 30 robots: 99 before, 3 after one single step, 15 after ten steps (3 to 47). It jumps, because one blue cup with a large error moves the whole hand.
The training did exactly what it was told: make the loss small for these 40 cups. Red cups are not in the loss.
The name comes from McCloskey and Cohen (1989), who trained a network on sums with 1 and then on sums with 2.
People forget, too, but not like this: whoever learns Spanish still speaks Turkish the next morning.
D3.3 shows the same with a simulated robot arm: its old robots fell from 98 to 21 of 100.`,
  );
  await H.fig(s, M('topic4_forget'), 'Animation: hands at a red and at a blue cup; the curve for red falls from 99 to near zero within ten steps, the curve for blue rises to 93 after 8,000 steps', {
    key: 'The old skill disappears **before** the new one is there.',
    src: `Animation: robot 1. Numbers: middle of 30 robots. The effect: ${D.cite('mccloskey1989')}`,
  });

  s = D.slide(
    'Text left',
    'Red and blue live in the same numbers',
    [
      'Look at the weights of three neurons. Upper block: after the first day. Lower block: after 40 blue cups.',
      'No weight is “the one for red”. Each neuron takes part in both jobs.',
      'The training on blue cups moved **all 401 numbers**.',
      'A computer that stores files can add one more file. Here the new one is written **over** the old one.',
    ],
    `SHARED NUMBERS (3 min)
Orange: positive weight, violet: negative weight, strong colour: large. Each neuron has 48 weights: 16 for the red values, 16 for green, 16 for blue. The three neurons are the ones with the strongest line to the answer.
Compare neuron 1 above and below: the pattern in the red block has nearly gone, a new one has appeared in the blue block and in the green block.
Why green? A blue cup has less green than the brown counter. That helps to find it.
All 401 numbers changed, some only a little.
The comparison with files is a comparison. It explains why "add a skill" is so easy for a program and so hard for one network.`,
  );
  await H.fig(s, P('topic4_shared'), 'The weights of three neurons for red, green and blue values as coloured squares, above after the first day, below after 40 blue cups; all patterns have changed', {
    key: 'A network has no drawer for red cups. **New examples write into the old numbers.**',
    src: 'Own calculation, robot 1.',
  });

  s = D.slide(
    'Text left',
    'Mix old pictures into the new training',
    [
      'The strongest remedy here is an old one: practise the old while you learn the new. It is called **rehearsal** or replay.',
      'Five old pictures already save half of the red cups. With 40 it is 84 of 100, with 400 it is 91.',
      'The blue cups lose: from 91 to about 70. One small network now has two jobs.',
      'More blue cups help: with 400 instead of 40 it grasps 92 blue and 93 red.',
    ],
    `REHEARSAL (3 min)
In every step the program takes with equal chance an old or a new picture.
The bars are middle values of 30 robots. With 400 old pictures red lies between 74 and 96, blue between 49 and 83.
Robins compared kinds of rehearsal in 1995. D3.3 does the same with a large robot model: old recordings are mixed into the training.
The practical point for a company: the 400 pictures of the first day must still exist, with their labels, and must still be allowed to be used. Ask on the first day who keeps them.
With 400 blue cups, 400 old pictures and 24,000 steps: red 93, blue 92 (middle values).`,
  );
  await H.fig(s, P('topic4_mix'), 'Bars for 0, 5, 10, 20, 40, 100 and 400 old pictures: red rises 7, 49, 64, 74, 84, 88, 91; blue falls 91, 75, 70, 70, 69, 69, 69', {
    key: 'Keep the examples of the first day. **Without them the robot can only choose what to forget.**',
    src: `${OWN} Rehearsal: ${D.cite('robins1995')}`,
  });
  D.deeper(s, 'D5.G4', 'Remedies against forgetting');

  s = D.slide(
    'Text left',
    'In the program, it is one line',
    [
      'This is the function of the exercise. It gets the network of today, the measured cups and the old pictures.',
      'It works on a **copy**. The version at the counter goes on working and stays as it is.',
      'In each of the 8,000 steps the dice choose: an old picture or a new one.',
      'version.learn is one step of D0: guess, compare, change each number a little.',
    ],
    `THE PROGRAM (2 min)
Read it line by line with the class.
network.copy(): the most important line for safety. If the new version is bad, the old one still exists. D5.5 depends on it.
dice.random() < 0.5: a coin. Half old, half new, although there are 400 old and only 40 new pictures. So each new picture is used ten times as often as an old one.
Question: "What happens with old = []?" Then only new pictures are used, and the red cups are lost.
What would change with 0.9 instead of 0.5? More old pictures: red better, blue slower. In a real project somebody tries a few values and uses kept-back examples for the choice (D0.6).`,
  );
  D.code(
    s,
    `def learn_again(network, new, old, dice):
    version = network.copy()

    for step in range(8000):
        if old and dice.random() < 0.5:
            cup = dice.choice(old)
        else:
            cup = dice.choice(new)
        version.learn(cup)

    return version`,
    5.7,
    1.35,
    7.03,
    3.6,
    17,
  );
  D.card(s, 5.7, 5.15, 7.03, 1.3);
  D.txt(s, 'Learning happens **beside** the work, on a copy. The robot at the counter never changes while a guest stands there.', { x: 5.95, y: 5.15, w: 6.55, h: 1.3, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Old pictures can also teach something wrong',
    [
      'After the push of the camera, the old pictures show the **old place** of the camera. Every one of them is now wrong by 15 mm.',
      'Mixed with new ones, they pull the hand back: 60 of 100, and between 25 and 92.',
      'Only new pictures: 97 of 100. Forgetting is right here.',
      'So “always mix” is as wrong as “never mix”.',
    ],
    `WRONG OLD PICTURES (3 min)
40 cups were measured after the push. All four bars belong to the same robots.
Mixed training gets two answers for the same picture: the old label and the new one, 15 mm apart. The best it can do is the middle between them, 7.5 mm beside both. That is just inside the 10 mm of room, and the noise decides. Therefore the long line.
The last bar changes only one number. It comes in two slides.
Blue cups: the old pictures are still true. Pushed camera: they are false. The date in the notebook tells you which ones.
For the nine other canteens the old pictures are still right: their cameras have not moved.`,
  );
  await H.fig(s, P('topic4_wrong'), 'Bars after the push of the camera: nothing done 9, new and old mixed 60 with a long range, only new pictures 97, one number changed 96', {
    key: 'New things came: old examples **stay true**. The camera moved: old examples **became false**.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'First find the cause, then choose the repair',
    null,
    `CAUSE AND REPAIR (3 min)
This table puts D5.1 to D5.4 together. Cover the third column and let the class say it.
Weaker light: old pictures are still true, because the lamp may be replaced tomorrow, and then the bright pictures come back.
Pushed camera: turning it back is the best repair. If this is not possible, one number is enough. Turning it back is work at the robot: arm down on a support, power disconnected, checked. An emergency stop is not enough. Before the robot starts again, somebody checks the calibration with a few cups.
The last line is the one that is forgotten most often. If winter comes back every year, the examples of the last winter are gold. If the notebook keeps only the newest 160 cups, as ours does, they are gone.`,
  );
  D.table(
    s,
    [
      ['What has changed', 'Are the old examples still true?', 'Repair'],
      ['Blue cups arrive', 'yes', 'new examples, **mixed** with old ones'],
      ['The light gets weaker', 'yes', 'a new lamp; or new examples, mixed'],
      ['The camera is pushed', '**no**, all are 15 mm wrong', 'turn it back; or change **one number**'],
      ['A wheel wears down', 'no, the size is wrong', 'measure the wheel again'],
      ['Winter comes back', 'yes, those of the last winter', 'have you **kept** them?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 4.0, 4.73], fs: 19, rowH: 0.65 },
  );
  key(s, 'Ask of every old example: **would a person give the same answer today?**', 5.5, 0.8, 21);

  s = D.slide(
    'Text left',
    'One number from five cups, by hand',
    [
      'After the push, a person measures five cups. The hand stands 13, 15, 12, 11 and 16 mm too far to the left.',
      'The average is **13.4 mm**. We move the last number of the network, its bias, by 13.4 mm. In the program this is +0.134, because it counts in units of 100 mm.',
      'The other 400 numbers stay. In the middle the hand now grasps **95 of 100** cups.',
      'The number belongs to this camera. The other canteens must not get it.',
    ],
    `BY HAND (3 min)
Calculate it on the board: 13 + 15 + 12 + 11 + 16 = 67, divided by 5 is 13.4.
THE UNIT: inside, this network counts in units of 100 mm from the middle of the counter, so that its numbers stay near 1. The program divides the average by 100 before it adds it (in learn_again, the lines for "one number"). Whoever forgets this moves the hand by more than a metre.
The push was 15 mm. Five cups give 13.4, because each single error scatters by about 5 mm.
How sure is it with five cups? In the middle 95 of 100, but the worst of 30 robots reached only 46: one of its five cups had a very large error. With 40 cups the worst robot reached 92. Taking the middle value of the five instead of the average protects against one bad cup (D5.G10).
Compare the work: 40 cups and 8,000 steps for all numbers, or five cups and one addition. If you know the cause, the repair is small.
The same idea in other lectures: the offset of a joint (A2), of a camera on an arm (D1), estimating while driving (C2.G18).`,
  );
  await H.fig(s, P('topic4_five'), 'Five arrows to the left of a line: minus 13, 15, 12, 11 and 16 mm; average minus 13.4, so add 13 mm', {
    key: 'Whoever knows the cause needs **five cups instead of forty**, and one number instead of 401.',
    src: OWN,
  });
  D.deeper(s, 'D5.G10', 'A small correction');

  s = D.slide(
    'Title only',
    'Predict first: when should it learn again?',
    null,
    `PREDICT (2 min)
Each training needs 40 measured cups: ten minutes of a person.
Every week: 40 trainings, 1,600 cups, 400 minutes, almost seven hours in a year. Every four weeks: 400 cups. After an alarm: it depends.
Ask for one vote for each situation: (1) from week 13 on all cups are blue, and from week 27 on about half of them are red again, (2) the lamp gets weaker, (3) five of 100 cups are blue.
The answer on the next slide has five rules: these three, with two limits for the alarm, and "never".
Expect many votes for "every week", because it learns most.`,
  );
  D.txt(s, 'Each training costs a person ten minutes for 40 cups. With which rule does the hand miss the fewest cups in the year?', { x: 0.6, y: 1.35, w: 12.13, h: 0.9, fontSize: 21, valign: 'middle' });
  choices(s, ['**Every week**, whether something happens or not', '**After an alarm**, when more than 15 are missed, or already above 5', '**Every four weeks**, like the bill for the electricity'], 2.45, 0.95, 1.1);
  key(s, 'Vote three times: **blue cups arrive** · **the light gets weaker** · **5 of 100 cups are blue**. Is one of them worse than **never**?', 5.85, 0.8, 19);

  s = D.slide(
    'Title only',
    'The best moment depends on the change',
    null,
    `RESULT (4 min)
Green: the best rule for this change. Each bar is the middle of 30 robots with the same cups for all rules.
Blue cups from week 13: here an alarm is about as good as learning every week, with 260 (limit 15) or 880 (limit 5) measured cups instead of 1,600. The medians lie between 420 and 470, and against "every week" the alarm above 15 was better in 16 of 30 robots, the alarm above 5 in 20. Every four weeks is bad: the change comes in week 13, and the robot waits until week 16.
What the picture does not show: the nine other canteens. There the alarm above 15 costs 1,322 missed cups in the year, learning every week 488. So "best" depends on what you count.
Weaker light: every week is best. In 30 of 30 robots it was better than the alarm above 15. Each week brings a slightly darker lamp, and the alarm waits until much is lost.
Few blue cups: every week or the low alarm. The high alarm (15) is even a little worse than never: in 21 of 30 robots it missed more cups than without any learning, in 4 fewer. It rings about three times in the year, learns from a few blue cups, and loses some red ones for it.
There is no rule that wins everywhere. In practice one combines them: an alarm for large changes, and a fixed date for the slow ones.
"Never" is always the comparison. If your method is not better than never, stop it.`,
  );
  await D.fit(s, P('topic4_when'), 0.6, 1.3, 12.13, 4.35, 'Missed cups in a year for five rules and three changes. Blue cups from week 13: never 2,061, every 4 weeks 898, every week 470, alarm above 15 446, above 5 420. Weaker light: 1,175, 333, 225, 343, 255. Few blue: 269, 237, 177, 292, 199');
  key(s, 'Large and sudden: wait for the **alarm**. Slow or rare: learn at a **fixed date**. Always compare with **never**.', 5.75, 0.75, 19);
  src(s, RUNS);

  // ═════════════════════════════ D5.5
  D.section('D5.5  A new version', 'D5.5');
  s = opener(
    'D5.5',
    'May the new version go to work?',
    ['The training has ended without an error message. This says nothing about the cups of tomorrow.'],
    'About 31 minutes',
    `TOPIC D5.5 (1 min)
Version 1 is the network of the first day. Version 2 has learned from 40 cups, most of them blue, and from the 400 old pictures.
Ask: "Which one do you send to work tomorrow?" If half of the cups are blue: 78 against 53 of 100, version 2. If all cups are red: 92 against 99, version 1. So nobody can answer without knowing the cups of tomorrow.
A version is a network with a number and a date that is not changed any more.`,
  );
  await D.fit(s, P('topic5_opener'), 7.5, 0.95, 5.3, 5.5, 'Two cards: version 1 grasps 99 of 100 red and 6 of 100 blue cups, version 2 grasps 92 and 63');

  s = D.slide(
    'Text left',
    'Better on average, and worse for some cups',
    [
      'The same 100 red and 100 blue cups for both versions. Now look at **each cup**.',
      'Version 2 **gains** 58 blue cups. It also **loses** 1 blue and **8 red ones** that version 1 could do.',
      'The average hides the losses: 53 becomes 78 of 100.',
      'A guest with a red cup sees only one thing: yesterday it worked.',
    ],
    `GAINED AND LOST (3 min)
Gained: the old version missed the cup, the new one grasps it. Lost: the other way round.
The circles belong to one robot, number 25. We took it because it is nearest to the middle of all thirty. Its about 500 red and 500 blue test cups are drawn as 100 and 100. The bars of the opener slide are medians of all thirty robots, so they can differ by a cup or two. Lost red cups: between 4 and 17 of 100, depending on the robot.
Two programs with the same average can fail on different cups. If people have got used to the old mistakes, new mistakes are worse than old ones: they know that the robot cannot do glasses, and they do not expect that it drops their red cup.
Research calls such cases negative flips (Yan and others, 2021).
So the report of a new version needs three numbers: the average, the gained ones, and the lost ones. And somebody looks at the pictures of the lost ones.`,
  );
  await H.fig(s, P('topic5_flips'), 'Two fields of 100 cups. Red cups: 1 gained, 8 lost. Blue cups: 58 gained, 1 lost', {
    key: 'Ask for **two** numbers: what does it gain, and what does it lose?',
    src: `Own calculation, robot 25, nearest to the middle of 30. Lost cups: ${D.cite('yan2021')}`,
  });

  s = D.slide(
    'Title only',
    'Two exams, two decisions',
    null,
    `TWO EXAMS (4 min)
Follow the arrows with the class.
Exam 1 asks about today, at this counter. The version must be better than the one that works now. If not, nobody gets it.
Exam 2 asks about the first day. The version may lose at most 2 of 100, compared with the version of the FIRST day, and not with the one before it. Otherwise ten versions could lose 2 points each, and together about 20 (D5.G6).
If it passes only exam 1, it is right for this canteen and wrong for the others. Then two versions are at work, and somebody must know this.
This is exactly what the switch "Two exams" in the exercise does.
The limits (50 cups, 200 cups, 2 of 100) are our choices. Each of them can be discussed, and must be written down BEFORE the result is known.`,
  );
  await D.fit(s, P('topic5_exams'), 0.6, 1.3, 12.13, 3.75, 'Flow chart: new version, exam 1 with 50 cups of this week, exam 2 with 200 cups of the first day, then all ten canteens; no after exam 1: nowhere; no after exam 2: only here');
  D.txt(s, ['- **Exam 1:** is it better here, today?', '- **Exam 2:** has it forgotten anything? Compared with the first day, not with last week.'], { x: 0.6, y: 5.1, w: 12.13, h: 0.85, fontSize: 18, paraSpaceAfter: 4, valign: 'middle' });
  key(s, 'The limits are written down **before** the exam. Afterwards everybody finds a reason why 3 of 100 are not so bad.', 6.0, 0.62, 18);

  s = D.slide(
    'Title only',
    'The old exam grows with every mistake',
    null,
    `THE EXAM GROWS (2 min)
In software this is called a regression test: every mistake that was repaired once becomes a test that runs before each new version.
Line 1: the pictures of the first exam, never used for learning.
Line 2: the blue cups that somebody has measured. They must be split first: some for learning, some for the exam. An example can be in one of the two only (D0.6).
Line 3: rare and dangerous situations. Perhaps there are only five pictures. They cannot give a percentage, but they can give a yes or no: "all five must be right".
Line 4: the control pile that is drawn by chance. It is the only part that says how good the robot is on a normal day.
The exam also gets old: if the camera has been moved on purpose, its old pictures are false. Then a person decides and writes the date.`,
  );
  H.rows(
    s,
    [
      ['Cups of the first day', '200 pictures that were never used for learning', X.S],
      ['Cups of every change', 'blue cups, weaker light: some of the measured ones are kept back for the exam', X.T],
      ['Rare and dangerous ones', 'a cup beside a child’s hand: few pictures, and **all** of them must be right', X.A],
      ['Cups drawn by chance', 'ten each week: they show the normal day', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.95,
    0.12,
    3.6,
    { f1: 20, f2: 19 },
  );
  key(s, 'An example is for learning **or** for the exam. A mistake that was repaired once must not come back.', 5.75, 0.75, 20);

  s = D.slide(
    'Title only',
    'Predict first: can fifty cups decide?',
    null,
    `PREDICT (2 min)
We know the truth, because we have built the example: over thousands of cups the old version grasps 95 of 100, the new one only 90. So the new one must not go to work.
The exam: 50 new cups for each version, other cups for each. (In the exercise both versions get the same 50 cups. That is sharper, see the next but one slide.) The version with more grasped cups wins.
Hands for A, B and C.
If the class is quick, ask also: "And how many cups do we need so that it nearly never happens?"`,
  );
  D.txt(s, 'In truth the old version grasps **95** of 100 cups and the new one **90**. Each version gets an exam with **50 cups of its own**. How often does the **worse** one win?', { x: 0.6, y: 1.35, w: 12.13, h: 0.95, fontSize: 21, valign: 'middle' });
  choices(s, ['In about 1 of 100 exams', 'In about 12 of 100 exams', 'In about 30 of 100 exams'], 2.5, 0.95, 1.1);
  key(s, 'And how many cups would you need until this nearly never happens?', 5.85, 0.8, 19);

  s = D.slide(
    'Text left',
    'A small exam points to the wrong one quite often',
    [
      'With 50 other cups for each version, the worse one wins in **12 of 100** exams. In 10 more there is a draw.',
      'With 200 cups it wins in 2 of 100, with 500 in 1 of 1,000.',
      'A difference of **5 points** needs hundreds of cups. A difference of 1 point needs thousands.',
      'So write the number of cups beside every percentage.',
    ],
    `THE SIZE OF AN EXAM (3 min)
The chance of a draw with 50 cups: 100 - 77.9 - 12.2 = 9.9.
Exact calculation: each cup is an independent try with 95% or 90%, and each version has its own cups. With the SAME cups the result depends on what the new version loses and gains. If it loses 5 of 100 and gains none, it can never win.
95 against 96 of 100: with 2,000 cups for each version the better one wins in 93 of 100 exams, with 50 cups in half of them.
Our exam 1 has only 50 cups. It is meant for large differences: 9 against 60 of 100. For small ones it is a coin that is a little bent. That is why the exercise sometimes keeps a version that is not really better.
How to calculate the uncertainty of a percentage: D2.9 and D3.9. All of that is still true here. New is only that a robot at work can collect many more cups than a laboratory, at no cost. This is the next slide.`,
  );
  await H.fig(s, P('topic5_size'), 'Bars: with 20 cups for each version the worse one wins in 17 of 100 exams, with 50 in 12, with 100 in 7, with 200 in 2, with 500 in 0.1', {
    key: 'An exam with few cups can stop a disaster. **It cannot find a small loss.**',
    src: 'Own calculation, exact, for independent cups.',
  });

  s = D.slide(
    'Text left',
    'Shadow mode: both answer, one moves',
    [
      'The new version gets the same pictures at the same time as the old one. It **calculates** its answer, and nothing moves.',
      'Guests notice nothing, and nothing can go wrong.',
      'Both versions see the **same** cups. So a difference between them comes from the versions, not from luck with the cups.',
      'It cannot show what happens **after** the hand has moved another way.',
    ],
    `SHADOW MODE (4 min)
Solid hand: the old version, it works. Dashed: the answer of the new one.
Stop the animation at a blue cup and ask which hand is right.
In this animation: 20 cups, both right 10, only the new one 5, only the old one 2, neither 3.
Who knows the right place? For cups that the old version grasped, its fingers have felt it. For the missed ones a person measures. In a car, the later course of events often tells: the car in front really braked.
The limit in the last line is important. For one grasp per picture shadow mode is nearly perfect. For a robot that drives, the new version would have turned left two seconds ago and would now see something else. Its answers to pictures that it would never have seen say little (compare copying errors in D2.3).
D4.6 uses shadow mode for a thousand robots.`,
  );
  await H.fig(s, M('topic5_shadow'), 'Animation: 20 cups; a solid hand of the old version moves, a dashed hand of the new version only calculates; a table counts both right 10, only new 5, only old 2, neither 3', {
    key: 'The new version works for weeks **without touching anything**.',
    src: 'Own calculation, robot 1.',
  });

  s = D.slide(
    'Title only',
    'Count only the cups on which they differ',
    null,
    `COUNT THE DIFFERENCES (3 min)
2,000 cups are 20 weeks in one canteen, or two weeks in ten canteens.
On 1,860 cups both versions do the same: both right or both wrong. These cups say nothing about which one is better.
140 are left: 100 gained, 40 lost. If both versions were equally good, this would be like 140 throws of a coin: 70 to 70, usually between 58 and 82. 100 is far outside. So the new version is better.
The same numbers as two separate percentages: the difference is 3 points. With pairs its uncertainty is about plus or minus 1.2 points (95%). With two separate groups of 2,000 cups it would be about 1.5, if the versions grasp 92 and 95 of 100.
D5.G6 calculates it, and shows how one may stop earlier.`,
  );
  D.table(
    s,
    [
      ['2,000 cups in shadow mode', 'New version right', 'New version wrong'],
      ['Old version right', 'both right: they say nothing', '**40 lost**'],
      ['Old version wrong', '**100 gained**', 'both wrong: they say nothing'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.13, 4.0, 4.0], fs: 20, rowH: 0.8 },
  );
  cards(
    s,
    [
      ['If both were equal', '140 differences would be like 140 throws of a coin: about 70 and 70, usually between 58 and 82.', X.G],
      ['What we see', '**100 and 40.** Chance hardly ever does this. The new version is better, and it still loses 40 cups.', X.OK],
    ],
    4.0,
    1.75,
    { f1: 20, f2: 18 },
  );
  key(s, 'The same cups for both versions: **fewer cups are enough, and nobody can say “it had easier ones”.**', 5.95, 0.65, 19);
  D.deeper(s, 'D5.G6', 'From version to version');

  s = D.slide(
    'Text left',
    'Yesterday’s successes are an unfair exam',
    [
      'It sounds cheap: take all grasped cups of the last month as the exam. Their right places are known.',
      'But the **old version chose them**. On these cups it has 100 of 100, always.',
      'The new version grasps others, and gets no points for it: 92.',
      'With all cups, the missed ones measured too, the result turns round: 71 against **83**.',
    ],
    `UNFAIR EXAM (3 min)
30 of 100 cups are blue here. The old version grasps 71 of 100 in total.
The recorded successes are the pictures of cups that the old version could do. A new version can only lose in this exam, never win.
This trap is common, because the free labels are the ones that lie around. Another form: "we test on last year's accidents". The new car avoids these and may have others.
Our two exams avoid it: the cups are drawn from all cups of the week, and a person measures them.
D5.G9 explains when old recordings can be used all the same.`,
  );
  await H.fig(s, P('topic5_recorded'), 'Exam with the recorded successes: old 100, new 92. Exam with all cups: old 71, new 83', {
    key: 'Free labels favour the version that has made them.',
    src: OWN,
  });
  D.deeper(s, 'D5.G9', 'Old recordings as an exam');

  s = D.slide(
    'Text left',
    'A real comparison with 180,000 parcels',
    [
      'In a sorting centre, robot arms pick parcels from a pile. A new, learned way chooses **where to grip**.',
      'The authors compared about 180,000 picks from the running work, drawn by chance.',
      'Failed picks: 50 of 1,000 with the old way, **38 of 1,000** with the new one.',
      'A gain of 1.2 points in 100. With 100 picks each, nobody would have seen it.',
    ],
    `A REAL TEST (3 min)
Li and others, Amazon, 2023. Baseline: 89,162 picks, 4,444 failed, 95.02% success. New: 90,127 picks, 3,427 failed, 96.20%.
Difference 1.18 points, with an uncertainty of about 0.19 (95%). Every fourth failure is gone (23.7% fewer).
How many are needed? About 5,000 picks for each way would show this gain in 80 of 100 comparisons (own calculation). 100 are far too few.
Is 1.2 points worth the effort? At millions of parcels a day it is.
If chance decides which version gets the next job, this is called an A/B test. The paper says that the picks were drawn by chance; for its other comparisons it uses the word A/B test. It is the last step and not the first: the new version really moves the arm.
The same paper reports that a model trained with newer data was better than one trained with older data. This is our subject.
One success count in Table II of the paper has a misprint (87,700 instead of 86,700). The failures and percentages fit together, and we use these.`,
  );
  await H.fig(s, P('topic5_amazon'), 'Two fields of 1,000 picks: 50 failed with the old way to choose, 38 with the new, learned way', {
    key: 'Large numbers make small gains visible. **They do not make a wrong comparison right.**',
    src: D.cite('li2023amazon'),
  });

  s = D.slide(
    'Title only',
    'Small steps out, one step back',
    null,
    `STAIRS (3 min)
Each step risks more and shows more. An exam costs an hour. Shadow mode costs a week or two and disturbs nobody. One canteen with a person near it shows what shadow mode cannot show. Then all.
The way back is the part that is forgotten. It must be ready before the first step: the old version is still on the robot, and somebody has tried the switch back. E4.6 shows two storage places for this, D4.6 does it for a thousand robots.
One thing goes back with difficulty: the examples that the robot has collected while the bad version was at work. Mark them with the version number.
COMPARE IN THE SAME WEEK: a wet week can make a good version look bad. So in step 3 chance decides for each cup which of the two versions moves, or two canteens change places every week. Monday against Tuesday is no comparison.
TEST CHANGES TOGETHER: we trained a version with blue cups in good light and with red cups in weak light (60%). It grasps 92 of 100 red, 69 blue, and 80 red in weak light. Blue cups in weak light: 24 (8 to 40). An exam with blue cups and another one with weak light would not have shown this, because nobody tested both changes at once. (Exam 2 of the exercise would have stopped 29 of these 30 versions for another reason: they lost about 6 of 100 cups of the first day.)
A TOUCHED GUEST: the robot stops at once and stays off until somebody has found the reason. The old version alone is no repair for that.
Ask: "Who decides at 6 o'clock in the morning whether to go back?" A name and a number of missed cups must stand on the paper.`,
  );
  await D.fit(s, P('topic5_stairs'), 0.6, 1.3, 12.13, 3.55, 'Four stairs: exam with stored cups, shadow mode, one canteen with a person near, all ten canteens; an arrow leads back from the top to the start');
  D.table(
    s,
    [
      ['Example for step 3', 'Written down before it begins'],
      ['It goes on, if', 'after two weeks it has missed fewer cups than the old version **in the same weeks**'],
      ['It goes back, if', 'more than 15 cups are missed in one week, or one guest is touched'],
    ],
    { x: 0.6, y: 4.95, w: 12.13, colW: [3.4, 8.73], fs: 17, rowH: 0.52 },
  );

  // ═════════════════════════════ D5.6
  D.section('D5.6  Many robots', 'D5.6');
  s = opener(
    'D5.6',
    'One learns, ten change: what can go wrong?',
    ['An update copies what one robot has learned. It copies its mistakes, too.'],
    'About 28 minutes',
    `TOPIC D5.6 (1 min)
The great strength of learning machines: what one has learned, all can have a minute later. No school for people can do this.
The same sentence is the danger. The canteen at the top left has blue cups. The nine others have red ones.
A group of robots with the same program is called a fleet.`,
  );
  await D.fit(s, P('topic6_opener'), 7.5, 0.95, 5.3, 5.5, 'One new version is sent to ten canteens; one of them has blue cups, nine have red ones');

  s = D.slide(
    'Title only',
    'Two cars, one mistake, a few minutes apart',
    null,
    `A REAL CASE (3 min)
Source: the text of Waymo's head of safety, 13 February 2024.
On 11 December 2023, in Phoenix, a tow truck pulled a pickup truck backwards, and the pickup stood at an angle across two lanes. A car without a driver touched it. The tow truck did not stop. A few minutes later another car of the same company touched the same pickup. Nobody was hurt.
The reason in the program: it expected the towed truck to move another way than it did, because of the unusual combination.
The company tested a repair and brought it to all its cars between 20 December 2023 and 12 January 2024. In February it reported the matter as a recall.
Ask: "Would two human drivers have made the same mistake?" Perhaps one. Two people have two heads. Two cars with the same version have one.
Good news in the same story: the repair also reaches all cars, and it took weeks, not years.`,
  );
  cards(
    s,
    [
      ['11 December 2023', ['Phoenix, USA. A tow truck pulls a pickup truck that stands at an angle on the road.', 'A car without a driver touches it. **Minutes later a second one touches the same truck.**'], X.A],
      ['The reason', ['Both cars had the same program.', 'It calculated the wrong path for a towed truck in this unusual position. Nobody was hurt.'], X.T],
      ['The repair', ['One new version for all cars, between 20 December and 12 January.', 'What spreads the mistake also **spreads the repair**.'], X.OK],
    ],
    1.35,
    3.75,
    { f1: 22, f2: 19, line: 1 },
  );
  key(s, 'People make different mistakes. **A fleet makes the same one, in many places at once.**', 5.35, 0.85, 21);
  src(s, D.cite('waymo2024towed'), 0.6, 6.35);

  s = D.slide(
    'Title only',
    'Predict first: one repair goes to all ten',
    null,
    `PREDICT (2 min)
Only our canteen has the pushed camera. After each alarm the robot learns all 401 numbers new, with old pictures mixed in, and the new version goes to all ten canteens. No exam.
The numbers in the table: before the push all ten grasp 99 of 100.
Ask first for the direction (better, the same, worse), then for a number.
A hint if needed: what did we find for "one number" in D5.4? That it belongs to one camera.`,
  );
  D.txt(s, 'In **one** canteen the camera was pushed by 15 mm. Its robot learns again after every alarm. Each new version goes to **all ten** canteens at once.', { x: 0.6, y: 1.35, w: 12.13, h: 0.95, fontSize: 21, valign: 'middle' });
  choices(s, ['The nine others stay at 99 of 100: their cameras are fine', 'The nine others become better: they get more knowledge', 'The nine others become worse, **although nothing has changed there**'], 2.5, 0.95, 1.1);
  key(s, 'Guess a number, too: how many of 100 cups do the nine others grasp at the end of the year?', 5.85, 0.8, 19);

  s = D.slide(
    'Text left',
    'Better here, worse in nine places',
    [
      'Our canteen is repaired: 95 of 100. In the nine others the new version grasps only **40 of 100** on average.',
      'In the year they miss 11,661 cups. Without any update they miss 340.',
      'With the two exams, only 7 of 336 versions go to all ten. The nine others stay at 99.',
      'In **our** canteen the exams change little: 555 missed cups in the year, without them 576.',
    ],
    `RESULT (3 min)
Middle values of 30 robots. "At the end" is the last version, tested with new dry cups: 900 like those of week 40 here, and 100 in each of the nine others. 40 is the average of the nine; from robot to robot this average lies between 11 and 90 of 100. In all 30 years the exams saved more than 5,000 cups there. In 25 of 30 years the nine others missed exactly as many cups as without any update, in 5 years up to 921 more: a version that passes may lose 2 of 100. The versions with exams, all 30 years together: 7 went to all ten, 128 only to our canteen, 201 nowhere.
What do the exams cost? A person measures 990 cups instead of 400, because every version needs 50 cups for the exam. That is two and a half hours more in a year.
Do the exams help our own canteen? 555 against 576 missed cups, fewer in 20 of 30 robots and more in 10. This is no clear answer: 20 to 10 can be chance. With 50 cups chance decides often (D5.5), and a version that helps a little is sometimes stopped. What the exams surely do in this world is to protect the nine others.
The nine others lose 9 x 4,000 = 36,000 cups at most. 11,661 is 32% of them. (In the program each of them sees the same 100 dry cups in every week, and no exam uses these cups.)
And one more result: "one number, only here" from D5.4 gives 328 missed cups here instead of 576, with 80 measured ones, and the others are never touched. Knowing the cause was better here than any exam.
Experiments 7 and 8 of the exercise show it.`,
  );
  await H.fig(s, P('topic6_fleet'), 'Ten canteens. Every new version goes to all ten: 95 of 100 here, 40 on average in the nine others. Two exams decide: 95 here, 99 on average in the others', {
    key: 'The exams cost two and a half hours in a year. The mistake costs **11,000 cups**.',
    src: RUNS,
  });

  s = D.slide(
    'Title only',
    'A repair for one place, or a version for all?',
    null,
    `LOCAL OR FOR ALL (3 min)
Go through the lines and let the class vote "only here" or "all".
Line 1: the camera belongs to one robot. Its number is local. If ten cameras get loose in one year, the holder is badly built: that is a message for the factory, not for the network.
Line 2: blue cups will come to other canteens, too. Learn it for all, with exam 2.
Line 3: a counter made of glass is here only. But the next customer may have one. The examples go into the store, with the place written on them.
Line 4: a dangerous situation is for all, at once, after the exam.
A fleet in which each robot has its own numbers is hard to look after: ten versions, ten exams. So local things are kept small, one number or one table, and the network is the same everywhere.`,
  );
  D.table(
    s,
    [
      ['What was found', 'Only here', 'For all', 'Because'],
      ['The camera is pushed', '**one number**', '', 'it belongs to one camera'],
      ['Blue cups', '', '**new version**', 'the others will meet them, too'],
      ['A counter made of glass', 'perhaps', 'store the examples', 'the next customer may have one'],
      ['A child reaches into the hand', '', '**at once, after the exam**', 'it can happen everywhere'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 2.2, 3.0, 3.43], fs: 18, rowH: 0.72 },
  );
  key(s, 'Keep local things **small**: one number, one table. Ten robots with ten different networks need ten exams.', 5.3, 0.9, 20);

  s = D.slide(
    'Text left',
    'Ten robots do not see everything',
    [
      'Now 1,000 robots. The new version goes to a **first group** of 10, drawn by chance. One week later: no complaint.',
      '20 of the 1,000 stand at a counter made of **glass**. Only 18 of 100 such groups contain at least one of them.',
      'To meet a glass counter with 95% certainty, the group needs **138 robots**.',
      'Better: put one of each known kind into the group **on purpose**.',
    ],
    `THE FIRST GROUP (3 min)
Calculation for 10 robots: the chance that a group contains none of the 20 is about 0.98 to the power of 10 = 0.82 (exactly 81.6%). So 18.4% contain at least one.
95%: 0.98 to the power of n below 0.05 gives n = 149 for an endless fleet; drawn without putting back from 1,000 it is 138.
The picture shows one of the 82 cases in which they do not meet.
Even a fault that hits every tenth robot is not seen by 35 of 100 such groups (0.9 to the power of 10).
If 100 of 1,000 are special, 29 robots are enough.
"Drawn by chance" is right for counting, because then the group resembles the fleet (D4.6). For finding rare problems add one of each kind that you know: glass, dark corner, outdoor.
And whoever volunteers for the first group is not typical: such people like new things and complain less.`,
  );
  await H.fig(s, P('topic6_ten'), '1,000 points; 20 orange squares are robots at a glass counter, 10 violet circles are the first group; they do not meet', {
    key: 'Ten silent robots prove little. **A fault in every tenth robot escapes them in 35 of 100 cases.**',
    src: 'Own calculation, exact.',
  });

  s = D.slide(
    'Text left',
    'All at once, or in steps',
    [
      'The new version stops at every glass counter. Somebody notices it after one week.',
      'All at once: **20 robots** stand still. In steps of 10, 50, 200 and all: usually **one**.',
      'On 19 July 2024 a faulty update for a protection program went out without steps. Microsoft estimates that **8.5 million** Windows computers were affected.',
      'The company’s own report: such updates “should be deployed in a staged rollout”.',
    ],
    `IN STEPS (3 min)
Middle value of 20,000 calculated cases: 1 robot, on average 2.2, in 4 of 100 cases more than 5. The assumption is that a robot that stands still is noticed within the week. If nobody watches, steps do not help.
Each step takes a week. So the steps cost three weeks for all others. For a dangerous mistake that is already at work this is too slow, and one goes faster and watches more.
The real case: CrowdStrike, 19 July 2024. Affected were Windows computers with version 7.11 or newer of the program that were online between 04:09 and 05:27 UTC (78 minutes) and received the file. At 05:27 it was taken back. The report does not say that every computer online got it, or how many stopped. Microsoft's estimate: 8.5 million devices, less than one per cent of all. Airlines and hospitals were hit. The computers did not learn, it was a data file for a protection program. The mechanism is the same: one file, everywhere, in the same hour.
The quotation is finding 6 in the company's report of 6 August 2024.`,
  );
  await H.fig(s, M('topic6_steps'), 'Animation: two fields of 1,000 robots. All at once: 20 stood still. In steps of 10, 50, 200, then all: 1 stood still', {
    key: 'Steps help only if somebody **looks** between them.',
    src: `Own calculation. Case: ${H.cites('crowdstrike2024', 'weston2024')}`,
  });

  s = D.slide(
    'Text left',
    'Learn together, and keep the pictures at home',
    [
      'Ten canteens, four colours of cups. Nobody wants to send pictures away.',
      'Each robot learns a little with its own cups. Then only the **401 numbers** travel. A computer takes their average and sends it back.',
      'After 200 such rounds the common network grasps **82 of 100**, as many as with all pictures in one place.',
      'Averaged only once, at the end: 12 of 100.',
    ],
    `TOGETHER (3 min)
This is called federated learning (McMahan and others, 2017).
Our example: four canteens with red cups, three with blue, two with white, one with green, 40 cups each. Before: 43 of 100 on average over the ten canteens. If each learns alone, it grasps 93 of its own cups and 9 of 100 in the other colours.
The 82 is an average over the ten canteens. Look at the single ones, too: red 87, white 84, blue 81, and green, which only one canteen has, 52. With all pictures in one place green reaches 65.
Why is one single average at the end useless? Ten networks that went ten different ways have nothing in common in the middle. The average of two good keys opens no door. Small steps and many rounds keep them together.
The price is traffic: 200 rounds x 401 numbers, up and down. For us nothing, for a network with a billion numbers a lot.
"The pictures stay at home" does not mean that nothing can be found out. From the changes of the numbers one can sometimes calculate the pictures back (Zhu and others, 2019). D5.G7 has more.`,
  );
  await H.fig(s, P('G7_scheme'), 'Ten canteens with cups of four colours send 401 changed numbers up to a computer that takes the average and sends it back down', {
    key: 'The numbers travel, the pictures stay. **They still carry traces of the pictures.**',
    src: `${OWN} Method: ${D.cite('mcmahan2017')}`,
  });
  D.deeper(s, 'D5.G7', 'Many robots, one network');

  s = D.slide(
    'Title only',
    'What must never learn at work',
    null,
    `WHAT NEVER LEARNS (3 min)
Ask before you show the right card: "What would you forbid the robot to change by itself?"
Left: things that may change, after an exam.
Right: things that are built and tested once, and then stay. A learning part can suggest a movement. The limits stand between it and the motors, and they do not learn (E3.6).
Why so strict? A robot that is praised for speed will find out that the limit of force slows it down. It does not want anything. The training follows the loss, and nothing else.
The alarm must not learn either. If the alarm adapts to the robot, it rings less and less while the robot gets worse: the slide with the first weeks in D5.2.
The forbidden list is our engineering rule, not a law. The EU has a rule that points the same way: Regulation 2023/1230 applies from 20 January 2027 on. A safety component, or a system in a machine, that ensures a safety function with "self-evolving behaviour using machine learning approaches" (Annex I, Part A, points 5 and 6) then needs a check by an independent body. E3.G10 has the text.`,
  );
  cards(
    s,
    [
      ['May change, after an exam', ['- where the cup is', '- which way is the quickest', '- which grip holds a wet cup', '- the numbers of wheel and camera, within limits'], X.T],
      ['Must not change by itself', ['- the emergency stop', '- the largest force and speed near people', '- the check that has the last word', '- **the alarm, the exam and the old version**'], X.A],
    ],
    1.35,
    3.6,
    { f1: 23, f2: 21, line: 1 },
  );
  key(s, 'A robot that may change its own exam **always passes**.', 5.2, 0.9, 23);
  src(s, 'A guard with the last word: lecture E3, topic E3.6.', 0.6, 6.25);

  s = D.slide(
    'Title only',
    'It has been done: robots that sort waste, for two years',
    null,
    `A LONG EXAMPLE (2 min)
Herzog and others (2023), Google. Mobile robots with an arm sort things that people have thrown into the wrong bin, in three office buildings.
The whole project took 24 months and collected 9,527 hours of experience. In the offices 23 robots worked at 30 waste stations for 14 months. The start was a simple program and a simulation. 20 robots in "robot classrooms" practised day and night, and every week the newest version was tried there.
The tests: 4,800 trials with 240 different arrangements of waste, done in the classrooms. The final version, with everything that the group had learned, sorted 84.35% of the misplaced things in the difficult test scenes. This number does not come from the offices.
What to look at: two years, many people, a fixed exam, and still 84 and not 99 of 100. Whoever sells you "it learns by itself, overnight" should show the exam.
Later results of other groups are in D2 and D3.`,
  );
  D.table(
    s,
    [
      ['Waste robots in offices (2023)', ''],
      ['Project, and work in the offices', '24 months; 23 robots, 3 buildings, 14 months'],
      ['Experience', '9,527 hours'],
      ['Practice beside the real work', '20 robots in “robot classrooms”, each week with the newest version'],
      ['Exams, in the classrooms', '4,800 trials with 240 arrangements of waste'],
      ['Final version, difficult scenes', '**84 of 100** misplaced things sorted'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.2, 6.93], fs: 19, rowH: 0.65 },
  );
  key(s, 'Learning at work is a **job for a team**, for years, with a fixed exam.', 5.55, 0.75, 21);
  src(s, D.cite('herzog2023'));

  s = D.slide(
    'Text left',
    'The whole circle',
    [
      'Seven steps, and then it begins again. The next change will come.',
      'The robot can do some of them alone: count, ring, store, train.',
      'People do the others: look for the cause, measure, set the limits of the exams, and decide.',
      'If one step is missing, the robot still changes, but perhaps **for the worse**.',
    ],
    `THE CIRCLE (2 min)
Let seven students each say one step and what happens without it.
Without "notice": it learns by the calendar, or never. Without "look": it learns the pushed camera. Without "collect": it learns from its own guesses. Without "test": the nine others lose 11,000 cups. Without "send out in steps": all at once.
Sculley and others (2015) describe from the software side how expensive this care is: the learning part is the smallest box in a large system.
Go back to the question from the beginning: how does a robot become better at work without becoming dangerous? By changing only a copy, by an exam that it cannot change, by small steps, and with a way back.`,
  );
  await H.fig(s, P('topic6_circle'), 'A circle of seven steps: work, notice, look, collect, learn, test, send out; in the middle: at every arrow somebody can say stop, the old version is kept', {});

  // ═════════════════════════════ EXERCISE AND END
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: one year at the counter',
    [
      '**Guess first,** because the first run starts by itself. From week 13 on all cups are blue, and from week 27 on about half of them are red again. This robot **never learns again**. How many of the 4,000 cups of the year does it miss?',
      'Then open a terminal in the folder of the exercise and type **python3 start.py**.',
      'Now choose what changes, when the robot learns again, and from which cups. Watch the whole year, the notebook, and the ten canteens.',
    ],
    `THE PANEL (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the program runs. It is experiment 2: blue cups, and the robot never learns. So collect the guesses first, and do not tell the result.
You need Python and a browser, no simulator and no other package.
Show it live if you can. Folder: webots_exercises/D5_first_year_at_work. On Windows: py start.py. The page looks like the panels of all exercises.
A year takes from about one second (it never learns) to about a minute (it learns every week).
"Slow, to watch" goes week by week. The marks in the row "The year": ! alarm, filled triangle: a new version for all ten canteens, empty triangle: only for this one, cross: for none.
In the picture: a run with weaker light. It belongs to no experiment, so it gives nothing away.`,
  );
  await H.fig(s, P('exercise_panel_year'), 'Part of the control panel: twelve cups of the week with the hand, below them the bars of 40 weeks with marks for alarms and new versions', {});

  s = D.slide(
    'Text left',
    'You write the alarm',
    [
      'The program calls your function **at the end of every week**. It gets a list: the missed cups of each week. The list begins again after every alarm and every training.',
      'It gives back True (call somebody) or False.',
      'As delivered it is the limit 15. You know its weakness.',
      'The program tests your rule in 200 quiet years, and 200 times in ten weeks with a few blue cups. These years are the same for every rule.',
    ],
    `YOUR ALARM (2 min)
The solution is the sum from D5.2. Do not show it. Hint: a for loop over the list, one variable, one max.
As delivered: 0.5 false alarms in a quiet year (97 in 200 years), and in 60 of 100 cases the blue cups are noticed within ten weeks. With the sum: 0.4 (77 in 200 years) and 100. These are results of 200 + 200 invented runs. The exact values for independent weeks are 0.53 and 59 for the limit, and 0.40 and nearly 100 for the sum. The text output also prints the average wait. It counts only the cases in which the alarm rang.
The list can have one number only: in the week after an alarm it is new. A rule that needs a longer list must first look at its length.
The file is controllers/first_year/my_alarm.py. Save it, choose experiment 9 and press Run.
Other good ideas: two weeks above 7, the average of the last four weeks, the middle value of five weeks (a wet week does not disturb it). Let the class compare their two numbers on the board. A rule is better only if BOTH numbers are at least as good.`,
  );
  D.code(
    s,
    `def my_alarm(missed):
    """Should somebody come and look?

    missed: for example [2, 1, 12, 3]
    The newest week is missed[-1]."""

    return missed[-1] > 15`,
    5.7,
    1.35,
    7.03,
    2.75,
    18,
  );
  D.card(s, 5.7, 4.3, 7.03, 2.25);
  D.txt(s, ['**Can you beat these two numbers at the same time?**', '- 0.5 false alarms in a quiet year', '- a few blue cups noticed within ten weeks in 60 of 100 cases'], { x: 5.95, y: 4.4, w: 6.55, h: 2.05, fontSize: 19, paraSpaceAfter: 8, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Nine experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiments 1 to 8 need no programming. Each has a question with answers in the panel, and the explanation comes after the run.
In class: 1, 3 and 8 are enough for one lesson. At home: all nine take about an hour.
The numbers come on the next slide. If the class does the exercise at home, stop before it.`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Question'],
      ['1, 2', 'a quiet year with two limits; blue cups', 'How often does the alarm ring, and when is it right?'],
      ['3, 4', 'learn with 0, 40 and 400 pictures of the first day', 'What happens when the red cups come back?'],
      ['5, 6', 'a few blue cups: when, and from which cups', 'Which rule misses the fewest? What does a person have to do?'],
      ['7, 8', 'the pushed camera: 401 numbers, one number, two exams', 'What do the nine other canteens get?'],
      ['9', 'your own alarm', 'Fewer false alarms and earlier: is this possible?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.9, 5.4, 5.83], fs: 18, rowH: 0.7 },
  );
  key(s, 'Write your prediction down before you press Run. **A wrong prediction is the most useful one.**', 5.75, 0.75, 20);

  s = D.slide(
    'Title only',
    'What came out: blue cups, with thirty robots',
    null,
    `RESULTS, FIRST PART (3 min)
For the next lesson, after the class has run its own experiments.
Middle value and, in brackets, lowest and highest of 30 robots (SEED = 1 to 30). Missed here: of 4,000 cups. Missed in the nine others: of 36,000.
"Missed here" counts wet cups that slipped, too. In the nine others no cup is wet.
Experiment 1: the limit 15 rings 0 times (0 to 2) in a quiet year, the limit 5 rings 7.5 times (2 to 20).
Experiment 2: 2,061 cups. This is the first line of the table. In week 13 alone the middle robot misses 95 of 100. From week 27 on about half of the cups are red again.
Experiment 3: without pictures of the first day the nine others lose their red cups for months. The robot can still get red cups again when they come back in week 27, because it misses them then and somebody measures them.
Look at experiment 5: the alarm above 15 is a little worse than never learning (292 against 269).
Experiment 6, "only grasped ones", costs no person any time and still misses a little less than never (252 against 269, better in 27 of 30 robots), because the red cups get better. The blue ones do not: 5 of 100. "Any forty": 214.
If somebody has other numbers: look at SEED, and at the brackets.`,
  );
  D.table(
    s,
    [
      ['Rule', 'Missed here', 'Missed in the nine others', 'Measured by a person'],
      ['2  Blue cups, it never learns', '2,061 (2,014 to 2,136)', '340 (40 to 1,640)', '0'],
      ['3  No pictures of the first day', '477 (403 to 604)', '**10,391** (4,688 to 13,295)', '320'],
      ['4  400 pictures of the first day', '**446** (319 to 577)', '1,322 (689 to 2,680)', '260'],
      ['5  Few blue cups, it never learns', '269 (207 to 391)', '340 (40 to 1,640)', '0'],
      ['5  Alarm above 15', '**292** (216 to 408)', '1,025 (160 to 2,118)', '120'],
      ['5  Alarm above 5', '**199** (137 to 299)', '491 (225 to 1,467)', '520'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.1, 2.7, 3.13, 2.2], fs: 17, rowH: 0.6 },
  );
  key(s, 'With a few blue cups, the high alarm was **worse than never learning** in 21 of 30 robots. The low alarm was better in all 30.', 5.75, 0.72, 19);
  src(s, RUNS);

  s = D.slide(
    'Title only',
    'What came out: the pushed camera',
    null,
    `RESULTS, SECOND PART (2 min)
Experiments 7 and 8. Middle value of 30 robots, lowest and highest in brackets.
Among the repairs, one number is best in every column: fewest missed cups here, nothing lost elsewhere, 20 minutes of work with the ruler in the whole year. It missed fewer cups here than "all numbers, no exams" in all 30 robots.
The two ways of experiment 7 are complete strategies: "one number" also chooses its cups in another way (any cups of the newest week). D5.G10 compares them with the same 40 cups: 96 against 97 of 100.
The two exams protect the nine others: fewer missed cups there in all 30 years. For our canteen the answer is not clear: 555 against 576, better in 20 of 30 robots, worse in 10. Chance can make such a difference.
Ask: "Which line would you buy, if you owned all ten canteens? And if you owned only this one?"`,
  );
  D.table(
    s,
    [
      ['Rule', 'Missed here', 'Missed in the nine others', 'Measured by a person'],
      ['It never learns', '2,562 (2,043 to 2,730)', '340 (40 to 1,640)', '0'],
      ['7  All 401 numbers, no exams', '576 (308 to 1,032)', '**11,661** (5,798 to 18,993)', '400'],
      ['8  All 401 numbers, two exams', '555 (343 to 720)', '440 (40 to 1,640)', '990'],
      ['7  One number, only here', '**328** (265 to 427)', '340 (40 to 1,640)', '**80**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.1, 2.7, 3.13, 2.2], fs: 18, rowH: 0.72 },
  );
  key(s, 'The exams kept nearly all damage away from the others. **Knowing the cause** avoids it, and needs the fewest measured cups.', 5.3, 0.85, 20);
  src(s, RUNS);

  s = D.slide(
    'Title only',
    'What our little world leaves out',
    null,
    `LEFT OUT (1 min)
Ask the class first: "What would be different in your real canteen?"
The last line is about our numbers. Forgetting is so strong here because the network is tiny and learns only new pictures. How much a large network forgets depends on the network and on the examples, so it must be tested (D3.3, D3.G9).
The kinds of mistakes stay the same: chance taken for a change, a repair for one place sent to all, an exam that favours the old version.
Two more simplifications: the person can still say where a cup of last week stood, and each of the nine other canteens sees the same 100 cups in every week.`,
  );
  H.rows(
    s,
    [
      ['One change, one date', 'Outside, several things change at once, and the date is often unknown', X.S],
      ['The perfect ruler', 'People who measure make mistakes, too, and different people measure differently', X.OK],
      ['No people in the row', 'Real pictures show guests. Then the rules of D5.3 decide what you may keep', AMB],
      ['The nine never change', 'In reality every place changes in its own way, and exam 2 needs cups from each of them', X.T],
      ['401 numbers', 'Large networks need far more work for each training, and nobody can look at all their numbers', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    3.5,
    { f1: 19, f2: 18 },
  );
  key(s, 'The numbers belong to this world. **The questions are the same everywhere.**', 6.12, 0.58, 19);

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
      ['D5.1', 'The network stays the same, the world does not. **Look at twenty errors** before you teach.', X.S],
      ['D5.2', 'Every alarm makes two mistakes: false alarms and missed changes. For small changes that stay, **adding up weeks** makes both rarer.', AMB],
      ['D5.3', 'Missed cups teach most, and they need a person for the answer. **Ask before you record people.**', X.OK],
      ['D5.4', 'New examples write over old skills. Mix old pictures in, **if they are still true**.', X.T],
      ['D5.5', 'Ask what a new version gains **and what it loses**. Keep the old version ready.', X.INK],
      ['D5.6', 'What one robot learns, all repeat. **Exam first, then a few, then all.**', X.A],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'calculate',
        ask: [
          'The sum starts at 0. Each week: add the missed cups, at most 6, take away 4, never below 0. The weeks bring 2, 9, 7, 3, 8. In which week is the sum above 4?',
          'After a push of the camera, five cups are measured. The hand stands 8, 11, 9, 12 and 10 mm too far to the right. By how many mm do you move the bias of the answer?',
          'In shadow mode, 1,000 cups: both right 900, only the new one 45, only the old one 25, neither 30. How many of 100 cups does each version grasp?',
          'A person needs 15 s for one cup. How long do 40 cups every week take in a year of 40 weeks?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'After an alarm you find: all cups are missed by 12 mm to the same side. What do you do first, and why no training?',
          'A colleague tests the new version with all cups that the old one has grasped. The old one wins. What is wrong with this exam?',
          'A robot learns every night from its successes of the day. Which things will it never learn?',
          'A new version is better in your canteen. Name two reasons why it should not go to all canteens tonight.',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThese questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      'Sums 0, 2, 4, 3, 5: in the fifth week.',
      'The average is 50 / 5 = 10 mm too far to the right. So move it by −10 mm.',
      'New: (900 + 45) / 1,000 = 94.5. Old: (900 + 25) / 1,000 = 92.5 of 100.',
      '40 × 15 s = 10 minutes a week, 400 minutes a year: 6 hours and 40 minutes.',
      'Look at the camera. **Make the robot safe**, then turn it back; or change one number. The old pictures are false now.',
      'The old version chose these cups itself. It has 100 of 100 by definition.',
      'Everything that it nearly always misses, for example blue cups. They hardly ever appear among its successes.',
      'It may have forgotten what the others need (exam 2), and a hidden mistake would stop all of them in the same hour.',
    ],
    `ANSWERS (2 min)
1: 2 counts as 2: 2 - 4 = -2, so 0. 9 counts as 6: +2, sum 2. 7 counts as 6: 4. 3: -1, sum 3. 8 counts as 6: 5. Above 4 for the first time.
2: 8 + 11 + 9 + 12 + 10 = 50. The hand is too far to the right, so the answer must become smaller. In the program: -0.10, in units of 100 mm.
3: 70 differences, 45 against 25. With equal versions 35 to 35 is expected, usually between 27 and 43. 45 lies outside, but not far. More cups would help.
5: the cups are the same as before, so there is nothing new to learn. Robot safe means: arm down on a support, power disconnected, checked. An emergency stop is not enough. Also right: the reason lies in the camera or in the hand, so check whether a screw is loose, otherwise it happens again next week.
8: also right: nobody has tried the way back; the exam was too small; the others have other cups; it is evening and nobody is there tomorrow morning.`,
  );

  D.terms(
    [
      ['Version', 'A network (or program) with a number and a date that is not changed any more.', 'D5.5'],
      ['Drift, distribution shift', 'What comes in at work is different from the examples of the training. In this lecture: a change.', 'D5.1'],
      ['Calibration', 'Numbers of the body, such as wheel size or camera angle, that are measured and must be measured again.', 'D5.1'],
      ['Alarm', 'A rule that calls a person when a value leaves its normal range.', 'D5.2'],
      ['False alarm, missed change', 'False alarm: it rings, and nothing has changed. Missed change: something has changed, and it stays silent.', 'D5.2'],
      ['Reference', 'The weeks or pictures with which today is compared. Ours are the first weeks.', 'D5.2'],
      ['Active learning', 'The program chooses which examples a person should label, for example the missed ones.', 'D5.3'],
      ['Correction, take-over', 'A person takes over from the robot, shows what is right, and gives back.', 'D5.3'],
      ['Data protection', 'Laws and habits that protect people whose data are collected.', 'D5.3'],
      ['Catastrophic forgetting', 'A network learns something new and loses the old, because both use the same numbers.', 'D5.4'],
      ['Rehearsal, replay', 'Old examples are mixed into the new training.', 'D5.4'],
      ['Regression test', 'An exam with old tasks before each new version: has it lost anything?', 'D5.5'],
      ['Shadow mode', 'The new version calculates beside the old one, with the same pictures, and moves nothing.', 'D5.5'],
      ['A/B test', 'Chance decides for each job which of two versions does it. Then the results are compared.', 'D5.5'],
      ['Rollback', 'The way back to the old version.', 'D5.5'],
      ['Fleet', 'Many robots with the same program.', 'D5.6'],
      ['Staged rollout', 'A new version goes to a small group first, then to more, then to all.', 'D5.6'],
      ['Federated learning', 'Many robots train one network together. Only its numbers travel, the pictures stay.', 'D5.6'],
    ],
    `WORDS
For reading at home, no time in the lesson. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['gama2014', 'Overview of changes and how to notice them'], ['settles2009', 'Overview of active learning, free to read'], ['sculley2015', 'Why the learning part is the small box']] },
      { head: 'Noticing a change', ids: ['page1954', 'lorden1971', 'moustakides1986', 'morenotorres2012', 'rabanser2019'] },
      { head: 'Examples and corrections', ids: ['seung1992', 'vitter1985', 'ross2011', 'kelly2019', 'mandlekar2020', 'liu2023sirius', 'arazo2020'] },
      { head: 'Learning again', ids: ['mccloskey1989', 'robins1995', 'kirkpatrick2017', 'chaudhry2019', 'ash2020', 'dohare2024'] },
      { head: 'Versions and fleets', ids: ['wald1945', 'mcnemar1947', 'yan2021', 'mcmahan2017', 'zhu2019', 'herzog2023', 'li2023amazon'] },
      { head: 'Cases and law', ids: ['guo2022roomba', 'waymo2024towed', 'crowdstrike2024', 'crowdstrike2024pir', 'weston2024', 'eu2016-679', 'eu2023-1230', 'kvkk6698', 'osha1910_147'] },
      {
        head: 'Pictures, numbers and tools',
        lines: [
          'Made for this course: source/D5 and webots_exercises/D5_first_year_at_work. All cups and canteens are calculated. The numbers describe no product.',
        ],
      },
    ],
    `SOURCES
Opened as full text, and read in the parts that we use: Liu (Sirius), Mandlekar, Herzog, Li, McMahan, Zhu, Yan, Chaudhry, Ash, Dohare (arXiv version), Rabanser, Sculley, Settles, the CrowdStrike report, and the pages of Waymo, Microsoft and MIT Technology Review.
Only the abstract or the page of the publisher: Gama, Moreno-Torres, Lorden, Moustakides, Seung, Vitter, Robins, Arazo.
Used in other lectures of the course and not opened again for this one: Page, Wald, McNemar, Ross, Kelly, McCloskey, Kirkpatrick, GDPR, the EU regulation on machinery, law no. 6698.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D5.G1', 'Kinds of change', 'Inputs, answers or the rule: which old examples stay true'],
      ['D5.G2', 'Tests for a change', 'False alarms and delay, calculated exactly for a limit and a sum'],
      ['D5.G3', 'Choosing examples', 'Committees, unusual pictures, and a fair sample from a stream'],
      ['D5.G4', 'Remedies against forgetting', 'Rehearsal, held numbers, averages, and starting again'],
      ['D5.G5', 'Learning from take-overs', 'How much each moment counts'],
      ['D5.G6', 'From version to version', 'Gained and lost cups, when to stop, and ten small losses'],
      ['D5.G7', 'Many robots, one network', 'Averages of numbers, and what they give away'],
      ['D5.G8', 'When a robot teaches itself', 'A robot that learns from its own answers and its own choices'],
      ['D5.G9', 'Old recordings as an exam', 'When the past can judge a new version'],
      ['D5.G10', 'A small correction', 'One number, nine, or 401: how much has to change'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. Needed: probability (independent events, conditional probability), the logarithm, sometimes matrices.`,
  );

  // ───────────── G1
  s = D.deep(
    'D5.G1',
    'Text left',
    'Three kinds of change, and the fate of old examples',
    [
      '//Here you see with one formula which old examples are still true after a change.//',
      'x is the picture, y the right answer. Their common probability can be split in two ways.',
      '**Input shift:** P(x) changes, P(y | x) stays. Many more dark pictures, or blue cups. In the chart: other places on the same line.',
      '**Label shift:** P(y) changes, P(x | y) stays. In a sorting job: more glass than before.',
      '**Concept shift:** P(y | x) changes. The camera was pushed.',
    ],
    `KINDS OF CHANGE
The names differ between authors; Moreno-Torres and others (2012) collected them. "Covariate shift" is another name for input shift.
Blue cups are an input shift with a catch: P(x) moves to a region where the first day had no examples at all. The rule P(y | x) is the same, a person would give the same answer as before. But the network was never asked there. So "the rule stays" does not mean "the network still works".
Only under a concept shift can old labels become false, here all of them by 15 mm. Then rehearsal harms (slide with the pushed camera in D5.4). In other cases the rule changes for some pictures only, and the rest of the old examples stays useful.
THE LEFT CHART, STRICTLY: with cups only on the left, the answers change, too: P(y) is another one, and the picture of a cup at a given place looks as before. So this is also a label shift. The rule P(y | x) stays nearly the same because the picture shows the place almost exactly; only at the edge of the new region it changes a little. Names of shifts are models, and one case can fit two of them.
D0.G8 introduces the three kinds. New here: what follows for the stored examples.
In a label shift the classifier can be corrected with a new prior: multiply each class probability by P_new(y)/P_old(y) and normalise. No training is needed.`,
  );
  await H.fig(s, P('G1_worlds'), 'Two charts of true place against place in the picture. Left: new points on the old line, only on the left half. Right: new points on a parallel line 15 mm higher', {});
  H.formula(s, 'D5_eq_g1_split', null, 5.7, 5.05, 7.03, 0.95, { fs: 20 });
  src(s, `Names: ${D.cite('morenotorres2012')}`, 5.7, 6.15, 7.03);

  s = D.deep(
    'D5.G1',
    'Text left',
    'Weighting old examples instead of collecting new ones',
    [
      'If only P(x) changes, old labels stay true. Each old example can count more or less.',
      'Its weight is the ratio of the two probabilities. A picture that is now twice as common counts twice.',
      'This works only where old examples **exist**. For blue cups the old probability is practically 0.',
      'Large weights on few examples make the result noisy.',
    ],
    `IMPORTANCE WEIGHTS
Derivation: E_now[l] = sum over x of P_now(x) l(x) = sum of P_first(x) (P_now(x)/P_first(x)) l(x).
The condition: P_first(x) > 0 wherever P_now(x) > 0. It is called common support, and it comes back in D5.G9.
The ratio can be estimated without knowing the two probabilities: train a classifier that separates old from new pictures. With p = probability "new" and equal numbers of both, the ratio is p/(1-p).
Effective number of examples: (sum of w)² / (sum of w²). With 400 examples and weights of 0.1 for 390 and 20 for 10 of them it is (39 + 200)² / (3.9 + 4,000) = 14.
The weight 2 for the left half is the ratio for the PLACES (100 mm instead of 200 mm). For the noisy pictures it is nearly the same, except at the edge.
Strictly, the noise of the camera gives every picture a tiny probability, also a blue one. With 400 examples this does not help.
For flexible networks that fit all examples perfectly, weights change little in the end. More data at the right place is better.`,
  );
  H.formula(s, 'D5_eq_g1_weight', null, 5.7, 1.35, 7.03, 1.2, { fs: 22 });
  D.table(
    s,
    [
      ['Change', 'Old labels', 'What to do with old examples'],
      ['Cups only on the left', 'true', 'nothing; or weight 2 on the left'],
      ['Weaker light', 'true', 'keep, and add new ones'],
      ['Blue cups', 'true, but no example', 'keep; new ones are needed'],
      ['Pushed camera', '**false**', 'throw away, or shift by 15 mm'],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [2.2, 1.9, 2.93], fs: 16, rowH: 0.6 },
  );
  D.txt(s, 'Shifting the old labels by 15 mm makes them true again.', { x: 5.7, y: 5.9, w: 7.03, h: 0.65, fontSize: 17, valign: 'middle' });

  // ───────────── G2
  s = D.deep(
    'D5.G2',
    'Text left',
    'Two numbers judge every alarm',
    [
      '//Here you calculate exactly how often an alarm is false and how long it waits.//',
      'The sum has few states: 0, 1, 2, 3, 4, and “alarm”. From week to week it jumps with known probabilities. This is a **Markov chain**.',
      'Q holds the probabilities between the states without alarm. Solving one small system of equations gives the average number of weeks to the alarm.',
      'Use it twice: with the healthy and with the changed robot.',
    ],
    `RUN LENGTHS
n_s is the average number of weeks to the alarm if the sum starts at s. After one week you are in some state, often the same one, or in the alarm: n_s = 1 + sum over t of Q_st n_t. In matrix form (I - Q) n = 1.
Weeks: healthy 5/6 Bin(100, 0.02) + 1/6 Bin(100, 0.11); with five blue cups 0.067 and 0.157.
Result for cap 6, minus 4, alarm above 4: 100.2 weeks if healthy (0.4 false alarms in 40 weeks) and 3.78 weeks after the change. In the literature these two are called average run length ARL0 and ARL1, or mean time between false alarms and mean delay.
The picture leaves out the jumps to the same state and very rare ones. The complete first line of Q for the healthy robot: from 0 to 0, 1, 2 with 0.793, 0.033, 0.175. From 4: to 0, 1, 2, 3, 4 with 0.111, 0.226, 0.228, 0.152, 0.076, and to the alarm with 0.207 (5 and 6 or more missed cups together).
The delay is calculated from the sum 0. If the change comes while the sum is at 2, it is shorter.
The time to a false alarm is spread like a geometric distribution: the standard deviation is about as large as the average. "On average 100 weeks" does not promise 50 quiet ones.`,
  );
  await H.fig(s, P('G2_chain'), 'Five states 0 to 4 and the alarm, with arrows up and down whose width shows the probability', {});
  H.formula(s, 'D5_eq_g2_chain', null, 5.7, 4.2, 7.03, 0.95, { fs: 20 });
  D.card(s, 5.7, 5.3, 7.03, 1.2);
  D.txt(s, 'A simple limit is the same calculation with one state. Limit 15: 75 weeks if healthy, 11.7 weeks after the change.', { x: 5.95, y: 5.3, w: 6.55, h: 1.2, fontSize: 17, valign: 'middle' });

  s = D.deep(
    'D5.G2',
    'Text left',
    'The whole curve: limit against sum',
    [
      'Every rule has settings. Each setting gives one point: false alarms and delay. The best points form a curve.',
      'With about half a false alarm in a year, one limit needs 11.7 weeks (0.53 alarms), the plain sum 6.3 (0.44), the sum with a cap **3.8** (0.40).',
      'On the right side the curves meet: whoever accepts seven false alarms a year needs no sum.',
      'For **large** changes the limit is faster: 1 week against 3.',
    ],
    `CURVES
The curves were calculated for reference values 3 to 8 and alarm heights 0 to 40, and only the best ones are drawn.
A limit is a whole number, so half a false alarm a year cannot be met exactly: limit 16 (0.30 per year) 14.9 weeks, limit 15 (0.53) 11.7 weeks; plain sum with reference 5 and height 16: 0.44 and 6.3 weeks; cap 6, reference 4, height 4: 0.40 and 3.8 weeks; cap 8: 0.42 and 4.4 weeks.
Both together: the alarm rings if one of the two rings. The false alarms then nearly add up: 0.4 + 0.5 per year.
Three signals with 1% each: 1 - 0.99³ = 3% of the weeks. A thousand robots with 0.4 false alarms a year: 400 visits a year, more than one each day. So the settings for a fleet must be stricter, or the fleet is watched as a group (D4.G18).
C2.G21 compares the same two rules for the slowly growing wear of a gear.`,
  );
  await H.fig(s, P('G2_curves'), 'Weeks until the alarm against false alarms in a quiet year, logarithmic: one limit lies highest, the sum of the weeks lower, the sum with a cap lowest', {});
  D.table(
    s,
    [
      ['Own calculation, exact', 'Limit 15', 'Sum with cap'],
      ['2 of 100 more missed', '26.8 weeks', '10.8 weeks'],
      ['5 blue cups in 100', '11.7', '3.8'],
      ['10 of 100 more', '3.7', '3.0'],
      ['90 of 100 more', '**1.0**', '3.0'],
    ],
    { x: 5.7, y: 4.98, w: 7.03, colW: [3.03, 2.0, 2.0], fs: 14, rowH: 0.29 },
  );

  s = D.deep(
    'D5.G2',
    'Text left',
    'The best weights, and why the cap works',
    [
      'Page’s sum becomes the best possible one if each week adds the **logarithm of a ratio**: how probable is this week after the change, divided by before.',
      'Seven missed cups are 10 times as probable with blue cups as without. **Thirteen only 1.4 times**: this is what a wet week looks like.',
      'The cap at 6 copies this roughly. The best sum needs 3.3 weeks, ours 3.8, both with one false alarm in 100 weeks.',
    ],
    `THE LIKELIHOOD RATIO
Weight of a week with m misses: ln(p1(m)/p0(m)). Values: m = 0: -4.9, 2: -2.4, 4: 0.1, 5: 1.3, 6: 2.1, 7: 2.3, 10: 1.0, 13: 0.3, 16: 1.2, 20: 2.8.
If p0 were a single binomial distribution, the weight would be a straight line in m, and a plain sum without a cap would be the best. The wet weeks bend it.
Calculated on a grid of 0.002 (a finer one changes the last digit only): height h = 3.41 gives 100.2 weeks if healthy and 3.25 weeks after the change. The simple sum: 100.2 and 3.78.
Moustakides (1986) proved that this sum is optimal in the sense of Lorden (1971): among all rules with the same average time to a false alarm it has the smallest worst-case delay. Condition: p0 and p1 are known and the weeks are independent.
In practice p1 is unknown. Then one takes the smallest change that one wants to notice, or the maximum over several (generalised likelihood ratio).`,
  );
  await H.fig(s, P('G2_weights'), 'Bars of the weight of a week over the missed cups: negative up to 3, highest near 7, almost zero at 13, rising again above', {});
  H.formula(s, 'D5_eq_g2_page', null, 5.7, 4.75, 7.03, 1.15, { fs: 19 });
  src(s, `${H.cites('page1954', 'lorden1971', 'moustakides1986')}`, 5.7, 6.1, 7.03);

  s = D.deep(
    'D5.G2',
    'Text left',
    'How fast can any alarm be? And with pictures?',
    [
      '**D** is the average weight of one week after the change (Kullback–Leibler divergence), here 1.25. For rare false alarms, the best rule needs about ln(weeks)/D: 3.7 weeks. Calculated: 3.3.',
      'Ten times fewer false alarms cost 1.8 weeks more.',
      'For pictures: compare each number, or train a **classifier** that separates old from new. If it cannot, it has found no change.',
    ],
    `THE FLOOR, AND MANY NUMBERS
ln(100)/1.25 = 3.7. The best sum has 3.25 at 100 weeks: the formula is a limit for very rare false alarms and has a constant beside it, so it is a rule of thumb here. ln(10)/1.25 = 1.8.
The formula tells what helps: a larger D. Ten measured cups in a week instead of zero, or a second signal, increase D. A cleverer rule with the same data does not go below the floor.
The first line of the table is the second signal of D5.2: the average red, green and blue over all 16 pixels and all cups of the week. It throws the places away. Whoever averages each of the 48 numbers alone keeps them: this finds the pushed camera in the first week in about half of the cases (48.5%) instead of 1%, again with 1% false alarms.
Many numbers: if each of the 48 values is tested with an error of 1%, 38 of 100 healthy weeks give at least one alarm (1 - 0.99^48). Bonferroni: use 1%/48 for each. The numbers are not independent, so this is a little too strict.
Rabanser and others (2019) compared methods for pictures. Good results came from testing the outputs of a trained classifier one by one, with Bonferroni. A classifier for "old or new" was helpful for showing WHICH pictures are unusual.
Such a test answers "has something changed?", never "does it hurt?".`,
  );
  H.formula(s, 'D5_eq_g2_bound', null, 5.7, 1.35, 7.03, 1.25, { fs: 17 });
  D.table(
    s,
    [
      ['Method for pictures', 'Sees', 'Does not see'],
      ['Average colour, all pixels together', 'light, colour', 'a pushed camera'],
      ['Outputs of the network', 'what the network uses', 'errors that look normal'],
      ['A classifier “old or new?”', 'nearly every difference', 'whether it hurts'],
      ['Ten measured cups a week', 'what hurts, and which side', 'rare things: 5 blue cups in 100'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [2.6, 2.1, 2.33], fs: 15, rowH: 0.62 },
  );
  src(s, `Comparison of methods: ${D.cite('rabanser2019')}`, 5.7, 6.2, 7.03);

  // ───────────── G3
  s = D.deep(
    'D5.G3',
    'Text left',
    'Ask where five networks disagree',
    [
      '//Here you get two ways to find useful examples without feeling a miss.//',
      '**A committee:** train five networks with other random starts. For known pictures they agree within 4 mm, for blue cups they differ by 10 mm or more.',
      '**Unusual pictures:** measure the distance to the most similar picture of the first day.',
      'Here both separate red and blue perfectly. Real pictures overlap.',
    ],
    `COMMITTEE AND DISTANCE
400 cups, 20 of them blue, robot 1. Vertical axis: standard deviation of the five answers, logarithmic. Horizontal: Euclidean distance in the 48 numbers to the nearest of 400 old pictures.
Red cups: at most 3.8 mm and at most 0.33. Blue cups: at least 10.2 mm and at least 1.15.
Seung and others (1992) introduced "query by committee". The networks see the same examples. They agree where the examples hold them, and go their own ways elsewhere.
One single network has no such sign. Its answer to a blue cup is a number like any other (see D0.6 and D2.3 for the same problem).
Weakness of the committee: all five can be wrong in the same way. After the push of the camera they agree perfectly, on a wrong place.
Weakness of the distance: a dirty lens makes every picture unusual, and nothing in it is worth a label.`,
  );
  await H.fig(s, P('G3_scores'), 'Scatter chart: red cups at a small distance and with small disagreement, blue cups far to the right and higher', { src: `Own calculation, robot 1. Idea: ${D.cite('seung1992')}` });
  H.formula(s, 'D5_eq_g3_spread', null, 5.7, 5.45, 7.03, 0.95, { fs: 20 });

  s = D.deep(
    'D5.G3',
    'Text left',
    'Five ways to choose forty cups',
    [
      'The same 400 cups, the same training afterwards. Only the choice differs.',
      'Three ways find nearly all blue cups. They need different things: a hand that feels, five networks, or a memory of old pictures.',
      'With all three, red cups fall from 99 to about 92.',
      '**New is not the same as useful.** The networks also disagree on a blurred picture, and even a person cannot label it.',
    ],
    `COMPARISON
Median (lowest to highest) of 30 robots. Training: 40 cups and 400 old pictures, 8,000 steps.
"Missed first": all missed cups by chance, then others. In these 400 cups 19 blue and 4 red ones were missed (medians; no wet cups in this calculation). So about 17 places were filled by chance with grasped cups. At a real counter wet cups would be among the missed ones and take places without teaching anything new.
A mixed rule is common in practice: a part chosen, a part by chance. The chosen part teaches, the part by chance protects against blind spots of the rule and gives a fair estimate.
Settles (2009) gives an overview. A known problem in all methods: the chosen forty resemble each other. Then one adds a rule for variety: no two that are too similar.
A cost that is easy to forget: "missed first" can only choose what the robot has tried.`,
  );
  D.table(
    s,
    [
      ['Choice', 'Blue in the 40', 'Blue grasped', 'Red grasped'],
      ['By chance', '2', '20 (4 to 52)', '98'],
      ['Missed first', '19', '57 (46 to 71)', '92'],
      ['Five networks disagree', '20', '60', '91'],
      ['Most unusual picture', '20', '60', '92'],
      ['Only grasped', '0', '5', '99'],
      ['No training', '', '5', '99'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.53, 1.4, 1.7, 1.4], fs: 17, rowH: 0.58 },
  );
  src(s, `${OWN} Overview: ${D.cite('settles2009')}`, 5.7, 5.6, 7.03);

  s = D.deep(
    'D5.G3',
    'Text left',
    'A fair sample from a stream without end',
    [
      'The robot wants ten cups by chance out of a week, and it does not know how many will come.',
      '**Reservoir sampling:** keep the first ten. The cup number n replaces one of the ten with the probability 10/n.',
      'At every moment each cup seen so far is in the store with the same probability.',
      'So this pile shows the world: 20 blue ones among 400 cups mean 3 to 8%.',
    ],
    `RESERVOIR SAMPLING
Proof by induction. After n cups each is in the store with probability k/n. Cup n+1 enters with k/(n+1). An old one stays if the new one does not enter, or enters and hits another place: 1 - k/(n+1) x 1/k = n/(n+1). So k/n x n/(n+1) = k/(n+1).
Vitter (1985) shows versions that skip many elements at once and are much faster for long streams.
With 20 of 400 blue: Wilson interval 3.3 to 7.6%.
If a pile was chosen with known probabilities, it can also be used for counting: weight each cup with 1/probability. With "missed first" the weights are extreme: a grasped cup has a small chance to be in the pile, or none at all if more than 40 were missed.
The same algorithm keeps a fair memory of old examples for rehearsal when the robot runs for years.`,
  );
  D.code(
    s,
    `store, n = [], 0
for cup in stream:
    n += 1
    if len(store) < 10:
        store.append(cup)
    elif random.random() < 10 / n:
        store[random.randrange(10)] = cup`,
    5.7,
    1.35,
    7.03,
    2.75,
    17,
  );
  D.card(s, 5.7, 4.3, 7.03, 1.9);
  D.txt(s, ['Cup 11 enters with 10/11, cup 100 with 1/10, cup 1,000 with 1/100.', 'Early cups are thrown out more often, late ones enter more rarely.'], { x: 5.95, y: 4.3, w: 6.55, h: 1.9, fontSize: 18, paraSpaceAfter: 8, valign: 'middle' });
  src(s, D.cite('vitter1985'), 5.7, 6.3, 7.03);

  // ───────────── G4
  s = D.deep(
    'D5.G4',
    'Text left',
    'Remedies against forgetting, in one map',
    [
      '//Here you compare four remedies with the same 40 blue cups.//',
      'The best corner is at the top right: old and new.',
      '**Rehearsal** moves far to the right with only five old pictures.',
      '**Holding the numbers** gains little here, and pays for every red cup with blue ones.',
      'The **average** of the old and the new network can do neither.',
      '**Starting again** with all examples is best, and needs three times as many steps.',
    ],
    `THE MAP
Each point is the middle of 30 robots. Rehearsal: 8,000 steps. Starting again: random numbers, 24,000 steps, 40 blue cups and 400 old pictures with equal chance.
Average of both skills: rehearsal with 400 old pictures 80, going on for 24,000 steps 83, starting again 88, holding the numbers at best about 52.
D3.G9 lists the same four remedies for a simulated arm. There rehearsal was best for the old jobs, too.
The average of two networks: halfway between them 13 red and 11 blue. The two sets of numbers lie in different valleys. After short and gentle training from a large common start an average can work very well; that is why federated learning uses many small rounds (D5.G7).
Our network has 8 neurons. So "holding does not help" is a result about this network. In large networks with free capacity it can help more.`,
  );
  await H.fig(s, P('G4_map'), 'Chart: red cups against blue cups. Rehearsal goes from 7 and 91 to 91 and 69; holding the numbers from 8 and 89 to 37 and 61; averages stay near the lower left; starting again reaches 94 and 81', { src: OWN });

  s = D.deep(
    'D5.G4',
    'Text left',
    'Hold the numbers that matter for the old job',
    [
      '**EWC** (elastic weight consolidation) adds a spring to every number. It pulls back to the old value.',
      'The spring is strong where the number matters for the old answers. F is the average squared slope of the answer (Fisher information).',
      'λ sets the strength. A strong spring needs small steps, otherwise the training explodes.',
      'It needs no old pictures. This is useful where they must be deleted.',
    ],
    `ELASTIC WEIGHT CONSOLIDATION
Kirkpatrick and others (2017). Idea: the old examples gave a probability distribution over the weights. Approximate its logarithm near the old optimum by a parabola with the diagonal of the Fisher matrix.
For a normal distribution of the errors with a fixed spread, the Fisher information of weight i is the average of (d answer / d w_i)², up to a constant that goes into lambda.
Stability: the spring adds the curvature lambda x F_i. With the learning rate 0.05 it needs lambda x F_i < 40. In our network the training explodes for lambda = 60, so for 30 and more we used 0.005 and 80,000 steps.
Why it fails here: a blue cup needs other values exactly in the numbers that matter for red. A diagonal parabola also ignores that weights work together.
For several jobs in a row one adds one spring per job, or one common spring that is updated.`,
  );
  H.formula(s, 'D5_eq_g4_ewc', null, 5.7, 1.35, 7.03, 1.35, { fs: 16 });
  D.table(
    s,
    [
      ['Strength λ', 'Red grasped', 'Blue grasped'],
      ['0 (nothing held)', '7', '91'],
      ['10', '19', '81'],
      ['30, small steps', '28', '80'],
      ['100, small steps', '31', '71'],
      ['300, small steps', '37', '61'],
      ['Rehearsal with 400 old pictures', '**91**', '69'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 17, rowH: 0.45 },
  );
  src(s, `${OWN} Method: ${D.cite('kirkpatrick2017')}`, 5.7, 6.25, 7.03);

  s = D.deep(
    'D5.G4',
    'Text left',
    'Go on, or start again?',
    [
      'Going on from the last version is cheap. Starting again from random numbers with **all** examples is cleaner.',
      'With 40 blue cups starting again is better, with 400 both are equal.',
      'In larger networks a “warm start” was as good on the training pictures and **worse** on new ones.',
    ],
    `WARM START
Our numbers: middle values, 24,000 steps each. Red and blue: starting again 94 and 81, going on 94 and 73. With 400 blue cups: starting again 93 and 95, going on 93 and 92.
Ash and Adams (2020): networks that were first trained on a half of the pictures and then on all of them were worse on new pictures than networks that started fresh, although both fitted the training equally well. Their remedy: shrink the old weights and add a little noise before going on.
Dohare and others (2024) went further: after hundreds of tasks in a row, usual networks learn new things worse than a fresh one or a linear method. They call it loss of plasticity. More and more neurons are silent for all inputs. Their remedy: reset a few rarely used neurons all the time.
Chaudhry and others (2019): even one old example per class in the memory helped, by 7 to 17% compared with methods without a memory.
For a large pretrained robot model starting again means: from the pretrained model with all examples, not from random numbers.`,
  );
  D.table(
    s,
    [
      ['24,000 steps, 400 old pictures', 'Red', 'Blue', 'Average'],
      ['40 blue cups, go on', '94', '73', '83'],
      ['40 blue cups, start again', '94', '81', '**88**'],
      ['400 blue cups, go on', '93', '92', '93'],
      ['400 blue cups, start again', '93', '95', '93'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.43, 1.1, 1.1, 1.4], fs: 17, rowH: 0.62 },
  );
  D.card(s, 5.7, 4.65, 7.03, 1.45);
  D.txt(s, 'A common habit: go on for the quick repair, and start again a few times a year. For this, **all examples must be kept**.', { x: 5.95, y: 4.65, w: 6.55, h: 1.45, fontSize: 18, valign: 'middle' });
  src(s, `Own calculation, 30 robots. Research: ${H.cites('ash2020', 'dohare2024')}`, 5.7, 6.2, 7.03);

  // ───────────── G5
  s = D.deep(
    'D5.G5',
    'Text left',
    'How much does each moment count?',
    [
      '//Here you turn “corrections are the best examples” into weights.//',
      'Four classes of moments: teacher at the start, robot alone, **just before** a take-over, person drives.',
      'P(c) is the share of class c in the store, P*(c) the share that we want. Their ratio is the weight of each step.',
      'Sirius wants half of the weight for the take-overs, and none for the seconds before.',
    ],
    `CLASS WEIGHTS
Example: 10,000 steps in the store: 1,000 teacher, 8,000 robot alone, 500 just before, 500 person. Target: person 0.5, just before 0, teacher unchanged 0.1, robot alone the rest 0.4.
Weights: person 0.5/0.05 = 10, just before 0, teacher 1, robot alone 0.4/0.8 = 0.5. So a step of the person counts twenty times as much as a normal one.
"Just before" in the paper: a fixed number of steps that belongs to a reaction time of about 2 s.
Compare D2.3: DAgger labels every state with the answer of the teacher. HG-DAgger (Kelly and others, 2019) records only the parts in which the person drives. Sirius keeps the robot's own good parts, too.
Danger of large weights: a mistake of the person also counts tenfold. And if the robot gets better, take-overs become rare and their weight grows.`,
  );
  H.formula(s, 'D5_eq_g5_weight', null, 5.7, 1.35, 7.03, 1.3, { fs: 17 });
  D.table(
    s,
    [
      ['Example with 10,000 steps', 'Share', 'Wanted', 'Weight'],
      ['Teacher at the start', '0.10', '0.10', '1'],
      ['Robot alone', '0.80', '0.40', '0.5'],
      ['Just before (about 2 s)', '0.05', '0', '**0**'],
      ['Person drives', '0.05', '0.50', '**10**'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.03, 1.2, 1.4, 1.4], fs: 17, rowH: 0.6 },
  );
  src(s, `Scheme: ${D.cite('liu2023sirius')} The example is our own.`, 5.7, 6.0, 7.03);

  s = D.deep(
    'D5.G5',
    'Text left',
    'Corrections or more demonstrations?',
    [
      'A fair comparison gives both methods the same number of samples from a person.',
      'Threading a small part, on a simulated arm: with corrections 87.3% success, with equally many samples from complete new demonstrations 76.7%.',
      'Why? Complete demonstrations repeat what the robot can do already. Corrections begin **where it fails**.',
      'They need a robot that fails often enough, and a person who watches.',
    ],
    `HOW GOOD ARE CORRECTIONS?
Mandlekar and others (2020), task Threading, one operator, three rounds of corrections; the weighted method (IWR) 87.3 ± 5.0, "full demos" 76.7 ± 2.3. A second task gave a similar order.
Equal samples are not equal time: watching and waiting between two corrections were not counted.
The watching person is expensive. One person for one robot is practice, not work. One person for ten robots needs the robot to call for help itself: that is the alarm of D5.2 inside one job, not over weeks.
When should the robot call? If the committee disagrees (D5.G3), if a guard stops it (E3.6), if a job takes too long (C6.7).
A bias in all correction data: people take over early when they are nervous, and late when they are bored. The same robot then looks worse with a nervous person. So compare versions with the same people, or with chance deciding who watches which version.`,
  );
  D.table(
    s,
    [
      ['Source of examples', 'Needs', 'Shows', 'Does not show'],
      ['Full demonstration', 'a person, all the time', 'the whole job', 'the way back from trouble'],
      ['Correction', 'a person who watches', 'the way back', 'what the robot never tries'],
      ['Own success', 'a sensor for success', 'what works already', 'what fails'],
      ['Own failure', 'a sensor for failure', 'where help is needed', 'the right answer'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.7, 1.8, 1.7, 1.83], fs: 15, rowH: 0.85 },
  );
  src(s, `Numbers: ${D.cite('mandlekar2020')}`, 5.7, 5.9, 7.03);

  // ───────────── G6
  s = D.deep(
    'D5.G6',
    'Text left',
    'Is it better? Only the differences count',
    [
      '//Here you decide between two versions, and learn when you may stop counting.//',
      'Count the **gained** and the **lost** cups. If both versions are equally good, each of them is a throw of a coin.',
      '**z** says how many standard deviations the difference lies away from zero. Above 1.96, chance alone would do this in fewer than 5 of 100 cases.',
      'This is McNemar’s test. For fewer than about 25 differences use the exact coin.',
    ],
    `McNEMAR
Under "no difference": n+ is binomial with n = n+ + n- and 0.5. Average n/2, variance n/4. z = (n+ - n/2) / sqrt(n/4) = (n+ - n-)/sqrt(n+ + n-).
100 and 40: 60 / 11.83 = 5.07.
Quiz question 3: 45 and 25: 20 / 8.37 = 2.39, above 1.96: exact two-sided probability 0.022.
D2.G23 introduces pairs for two robots that are tested on the same tasks. New here: hundreds of cups come for free every week, so one looks at the result again and again. That is the next slide.
The cups are not quite independent: wet cups come in one week. If differences come in groups, treat a whole week as one unit: draw 20 weeks by chance out of the 20, with putting back, add up their gains and losses, and repeat this 1,000 times (bootstrap, C3.G9). The spread of these sums is the right uncertainty.
And z says "different", not "much better". The size is (n+ - n-)/2,000 = 3 points of 100, between 1.8 and 4.2 (95%).`,
  );
  H.formula(s, 'D5_eq_g6_mcn', null, 5.7, 1.35, 7.03, 1.3, { fs: 21 });
  D.table(
    s,
    [
      ['Gained', 'Lost', 'z', 'Conclusion'],
      ['100', '40', '5.1', 'better'],
      ['45', '25', '2.4', 'better, probably'],
      ['12', '6', '1.4', 'cannot say'],
      ['3', '3', '0', 'cannot say, too few'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [1.5, 1.4, 1.2, 2.93], fs: 18, rowH: 0.58 },
  );
  src(s, `Test: ${D.cite('mcnemar1947')}`, 5.7, 6.0, 7.03);

  s = D.deep(
    'D5.G6',
    'Text left',
    'Stop as soon as it is clear, with the right rule',
    [
      'Look every day and stop at the first “better”: the new one of two **equal** versions is then called better in 11 of 100 cases instead of 2.',
      'Wald’s sequential test is made for looking all the time. Every gained cup lifts S, every lost one lowers it.',
      'It stops at the upper or the lower line.',
      'A better version needs 322 cups in the middle, instead of 2,000 fixed ones. A worse one is stopped after 104.',
    ],
    `SEQUENTIAL TEST
S = n+ ln(q1/0.5) + n- ln((1-q1)/0.5). q1 is the share of gained cups among the differences that we want to find, here 5/7. Each gained cup adds 0.36 (exactly 0.357), each lost one takes away 0.56.
Lines: ln((1 - beta)/alpha) = ln(0.9/0.05) = 2.89 and ln(beta/(1 - alpha)) = ln(0.1/0.95) = -2.25. Alpha: chance to call an equal version better, at most about 5%. Beta: chance to miss a truly better one, about 10%.
4,000 simulated comparisons, 5 gained and 2 lost per 100 cups: "better" in 91.9%, median 322 cups (27 to 1,989). Equal (3 and 3): "better" in 4.1%. Worse (2 and 5): never "better", stopped after 104 cups (13 to 710).
Looking every 20 cups, up to 2,000 cups, for equal versions: 11.1% "better", against 1.85% for one look at the end. The rule: exact sign test, two-sided, p < 0.05, and only "the new one is better" is counted. So one look alone gives fewer than 2.5%. With a one-sided test at 0.05 it is about 20% and 4%.
D2.G23 has the danger of looking too early. Modern relatives: always-valid confidence intervals, group sequential designs.`,
  );
  await H.fig(s, P('G6_path'), 'Zigzag lines of the sum S over the cups; three violet lines of a better version reach the upper limit, grey lines of an equal version reach the lower one or stay between', { src: `Own calculation. Test: ${D.cite('wald1945')}` });
  H.formula(s, 'D5_eq_g6_sprt', null, 5.7, 5.45, 7.03, 1.0, { fs: 14 });

  s = D.deep(
    'D5.G6',
    'Text left',
    '“Not worse” is harder to show than “better”',
    [
      'Exam 2 asks: has it lost at most 2 of 100? Such a question is called **non-inferiority**.',
      'With 200 cups, a version that has truly lost **5** points still passes in 15 of 100 cases.',
      'With 50 cups it passes in 35. With 1,000 cups in fewer than 1.',
      'A version that has lost nothing fails in 15 of 100 exams with 200 cups. Both mistakes have a price.',
    ],
    `NOT WORSE
Old version truly 95 of 100. Rule: pass if the new one grasps at most 2 of 100 cups fewer in an exam with other cups of the same size. Exact calculation with two binomial distributions.
In the exercise both versions see the SAME 200 cups. Then the exam is sharper, but one must know gains and losses. Example: a version that loses 5 of 100 and gains none passes in 2.6% instead of 15%. An equal version that gains 3 and loses 3 passes in 90% instead of 85%.
Passing this rule is not yet a statistical proof of "not worse".
A confidence interval says it better: pass only if the lower end of the interval for the difference lies above -2 points. Then small exams fail automatically, because their interval is wide.
"We found no significant difference" is no proof of "not worse". With 10 cups nobody finds a difference. This mistake stands in many reports.
Safety cases use the same logic in E3.G7: so many trials without a failure show only an upper limit for the rate.`,
  );
  D.table(
    s,
    [
      ['Cups in the exam', 'Equal version passes', 'Version with 5 points less passes'],
      ['50', '76%', '**35%**'],
      ['200', '85%', '**15%**'],
      ['1,000', '98%', '0.6%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.0, 2.3, 2.73], fs: 18, rowH: 0.72 },
  );
  D.card(s, 5.7, 4.5, 7.03, 1.6);
  D.txt(s, '“We found no difference” is weak if the exam was small. **Say how large a loss the exam would have found.**', { x: 5.95, y: 4.5, w: 6.55, h: 1.6, fontSize: 20, valign: 'middle' });
  src(s, 'Own calculation, exact, other cups for each version. Rule: at most 2 of 100 fewer than the old version.', 5.7, 6.2, 7.03);

  s = D.deep(
    'D5.G6',
    'Text left',
    'Ten small losses make a large one',
    [
      'Each new version may grasp 2 of 100 cups fewer than the one before it. Nobody protests: 2 cups are little.',
      'After ten versions **20 of 100 cups are gone**, and every single exam was passed.',
      'Compare with a **fixed** version, here the one of the first day. Then the whole path may lose 2 cups, once.',
      'The alarm that compares with last month makes the same mistake (D5.2).',
    ],
    `CREEPING LOSS
95 - 10 x 2 = 75. If each version may lose 2% of the RESULT before it (a rule that one also finds), it is 95 x 0.98^10 = 78, nearly the same.
This has a name in medicine, where a new drug may be "not much worse" than the last one: biocreep.
In the exercise exam 2 compares with first_result, the result of the first day. Look into first_year.py, function exams.
"The best version so far" has its own trap: among 20 versions the best exam result is partly luck. The next version then looks worse, although it is not. So compare with a fixed old version, on the same cups, in the same week.
A second trap: if the same 200 exam cups decide about 40 versions, the winner is the one that fits these 200 cups best. Draw new ones from time to time (D0.G8, leaks).`,
  );
  D.table(
    s,
    [
      ['Compared with', 'After 1 version', 'After 5', 'After 10'],
      ['the version before', '93', '85', '**75**'],
      ['the first day', '93', '93', '93'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.53, 1.6, 1.4, 1.5], fs: 18, rowH: 0.75 },
  );
  D.txt(s, 'Fewest grasped cups that the exams still allow, of 100. Start: 95.', { x: 5.7, y: 3.75, w: 7.03, h: 0.7, fontSize: 16, valign: 'middle' });
  D.code(
    s,
    `# in first_year.py
def exams(old, new, today):
    here = share(new, today) > share(old, today)
    there = (share(new, first_day_exam)
             >= first_result - MAY_LOSE)  # 2
    return here, here and there`,
    5.7,
    4.6,
    7.03,
    1.85,
    14,
  );

  // ───────────── G7
  s = D.deep(
    'D5.G7',
    'Text left',
    'Averages of numbers, round after round',
    [
      '//Here you see when ten robots can train one network without sharing pictures.//',
      '**Federated averaging:** each robot k starts from the common numbers, learns a few steps with its n examples, and sends its numbers back. The server takes the weighted average.',
      '200 rounds of 40 steps: 82 of 100, as with all pictures in one place. 20 rounds of 400 steps: only 20.',
      'So the robots must talk often **when their worlds differ**.',
    ],
    `FEDERATED AVERAGING
McMahan and others (2017). With pictures and texts they needed 10 to 100 times fewer rounds than a method that sends every single gradient.
Our case is a hard one: every canteen has only one colour (the examples are not alike, "non-IID"). While canteen 5 learns blue for 400 steps, it forgets red, as in D5.4. The average of ten networks that have forgotten different things is good for nothing.
All with 8,000 steps per robot. The pooled comparison uses 80,000 steps, the same total work: 82 (71 to 86). With 8,000 steps pooled training reaches 76.
Numbers: before 43. Alone: own cups 93, cups of other colours 9. Counted over all nine other canteens, of which some have the same colour, it is 28.
The single colours after 200 rounds: red 87, white 84, blue 81, green 52. Pooled: red 85, white 88, blue 80, green 65.
Fairness: the common network is an average over canteens. The one canteen with green cups counts one tenth. Look at the worst canteen, not only at the average.`,
  );
  await H.fig(s, P('G7_curve'), 'The common network over 200 rounds: it falls first from 43 to 13, then rises to 82, the level of training with all pictures in one place; averaged once at the end it is 12', { src: `${OWN} Method: ${D.cite('mcmahan2017')}` });
  H.formula(s, 'D5_eq_g7_avg', 'nₖ: examples of robot k\nn: examples of all', 5.7, 5.35, 7.03, 1.1, { fs: 20, split: 3.6, size: 15 });

  s = D.deep(
    'D5.G7',
    'Text left',
    'What the numbers give away',
    [
      'The change of the weights is calculated from the pictures, so it contains traces.',
      'Researchers **rebuilt training pictures** from a gradient: they changed an invented picture until its gradient was the same.',
      'Averages over many robots and added noise make this harder.',
      'So “the pictures stay at home” is only one protection.',
    ],
    `LEAKAGE
Zhu, Liu and Han (2019), "Deep leakage from gradients". They restored single pictures and batches of up to eight. In their test, noise with a variance of 10^-4 did not stop the attack; more than 10^-2 stopped it and began to hurt the training.
In our small network it is even easier: the gradient of the first layer for one example is (error x weight) x picture. Divide by the gradient of the bias, and you have the picture itself. This needs one example alone and a neuron of the first layer whose bias gradient is not zero. The bias gradient is 2 x error x outgoing weight. So the error is not zero, the neuron is not silent, and its weight to the answer is not zero either. After 40 steps with many pictures, as in our federated rounds, it is no longer a simple division, and one needs the search of Zhu and others.
Remedies: secure aggregation (the server sees only the sum), differential privacy (cut each contribution and add noise), and few people who may see single updates.
A second danger is the other direction: one robot with false examples, or an attacker, can push the common network. Remedies: limits for each contribution, a median instead of the average, and exams on data that nobody has sent in. E6 is about protecting a robot.
Under data protection law, numbers from which one can get back to a person are still data about this person.`,
  );
  D.table(
    s,
    [
      ['Protection', 'Helps against', 'Cost'],
      ['Pictures stay at home', 'copies of pictures on a server', 'many rounds of traffic'],
      ['Only the sum is visible', 'looking at one robot', 'more calculation'],
      ['Added noise', 'rebuilding single pictures', 'a less exact network'],
      ['Limits for each robot', 'false examples of one robot', 'rare kinds count less'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 2.7, 2.13], fs: 16, rowH: 0.75 },
  );
  D.card(s, 5.7, 5.3, 7.03, 0.95);
  D.txt(s, 'One picture, one neuron, bias gradient not zero: gradient of the weights / gradient of the bias **= the picture**.', { x: 5.95, y: 5.3, w: 6.55, h: 0.95, fontSize: 17, valign: 'middle' });
  src(s, D.cite('zhu2019'), 5.7, 6.35, 7.03);

  // ───────────── G8
  s = D.deep(
    'D5.G8',
    'Text left',
    'Why its own answers teach nothing',
    [
      '//Here you see one loop in a formula, and another one in a corridor.//',
      'If the label is the answer of the network itself, the loss is zero and so is every slope. The training stands still.',
      'With **yes or no** answers it is worse: a score of 0.6 becomes the label 1. The network gets surer, right or wrong. This is called **confirmation bias**.',
      'Ways out: use only labels that a second source has confirmed.',
    ],
    `SELF-TRAINING
Regression: y := f(x), loss (f(x) - y)² = 0, gradient 0. This holds for the moment in which the label is made. In the run of D5.3 the labels are stored and used for weeks, while the numbers move a little because of the old pictures; after one week the stored labels and the present answers differ by about a millimetre. So the curve is a measured result, and the formula explains why nothing better can be expected. The control: training with the old pictures alone gives 32 (19 to 42), too.
Classification with hard labels: the target moves to 0 or 1, so the weights grow and mistakes are fixed. Arazo and others (2020) describe confirmation bias and soften it with mixed pictures and a minimum number of true labels in each batch.
When self-training does work: if the network is already right in most cases, if only confident answers are used, and if the wrong ones do not all point to the same side. Then a new picture of a known kind helps a little.
Better for robots are labels from another moment or another sensor: the hand feels the cup; one second later the cup is nearer; the depth camera sees the edge. These are answers from the world.`,
  );
  H.formula(s, 'D5_eq_g8_self', null, 5.7, 1.35, 7.03, 1.15, { fs: 21 });
  D.table(
    s,
    [
      ['Who gives the label', 'After 20 weeks', 'From outside?'],
      ['the network itself', '32 (14 to 38)', 'no'],
      ['the hand, only successes', '66 (53 to 73)', 'yes, but with a hole'],
      ['a person, any 40 cups', '**84** (46 to 89)', 'yes'],
      ['no label, no learning', '31 (11 to 37)', ''],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [2.8, 2.1, 2.13], fs: 17, rowH: 0.62 },
  );
  src(s, `${OWN} Effect: ${D.cite('arazo2020')}`, 5.7, 6.1, 7.03);

  s = D.deep(
    'D5.G8',
    'Text left',
    'A robot that never looks again',
    [
      'A robot writes down how long each way took, and takes the one with the better average.',
      'One bad day on the short way, and it changes to the long one. There it never sees that the short one is free again.',
      '**Its choices decide what it can learn.** Its data will always say that it is right.',
      'With one trip in ten by chance, 11 of 100 robots end in this trap instead of 32.',
    ],
    `TWO CORRIDORS
500 trips, 2,000 robots. Short way 60 s, long way 75 s, both with a spread of 5 s. Each list begins with one invented trip of 60 s and one of 75 s. In one of 50 trips the short way is blocked, and this costs 300 s. So the short way takes 66 s on average.
Given up means: after 500 trips the robot's own list says that the long way is faster. "Always the best so far": 31.9% of the robots, average trip 68.8 s. One trip in ten by chance: 11.1%, 68.0 s. A robot that always takes the short way: 66 s.
Why still 11%? A tenth of the trips is split between two ways, so the short way is tried by chance only about 25 times in 500 trips. One early delay of 300 s stays in the average for a long time.
Better rules look more often where they know little, for example "optimism": average minus a bonus that shrinks with the number of trips. In D2.1 this is the question of exploring.
The same loop in the city: a cleaning robot that goes where dirt was found yesterday finds dirt there again. A map of dirt then shows the ways of the robot.
Test for such loops: leave a small part to chance, always, and write down which part it was.`,
  );
  await H.fig(s, P('G8_ways'), 'Two ways from a robot to a kitchen: short, 60 s but sometimes blocked, and long, 75 s; 32 of 100 robots give up the short one, 11 if one trip in ten is by chance', { key: 'Leave a small part to chance, **and write down which part it was**.', src: 'Own calculation: 2,000 robots, 500 trips each.' });

  // ───────────── G9
  s = D.deep(
    'D5.G9',
    'Text left',
    'Can the past judge a new version?',
    [
      '//Here you see when old recordings are enough, and when only a new test helps.//',
      'A recording shows what the **old** version caused. What would the new one have caused?',
      'If the old version sometimes acted by chance, with known probabilities, each recording gets a weight. V estimates the share of successes.',
      'About actions that the old version never took, the recordings say **nothing**.',
    ],
    `OFF-POLICY EVALUATION
The estimator is called inverse propensity scoring. a_i: action of the old version, r_i: 1 for success. pi(a | x): probability that a version takes the action a for the picture x.
Example: the old version always turned left. Then no recording shows what a right turn brings, and no weight can invent it.
The hat on V means: an estimate from n recordings. It is right on average if four things hold: pi_old(a | x) > 0 wherever pi_new(a | x) > 0 (support); the old probabilities are known and written down; the pictures of the recordings are typical for tomorrow; the same action for the same picture still succeeds as often as before. (If all recorded cups were dry and tomorrow all are wet, the first three hold, and the estimate is still wrong.) For movements, which are continuous, one needs probability densities and more care. Its spread is large if the two versions differ much: few recordings carry large weights.
Our hand has no chance in it. For a missed cup we know only that this attempt failed: the place was wrong, or the cup was wet and slipped. If the new version answers another place, nothing in the recording says whether it is right. If a PERSON has measured the cup, everything is known: then any version can be tested with it. That is why measured cups are so valuable.
For a whole drive the weights multiply over all steps and become useless after a few dozen. There one uses learned models or a simulation (D2.G9, D2.G13, D3.G22).
So: a recording with the full right answer judges every version. A recording with only "worked" or "failed" judges mostly the version that made it.`,
  );
  H.formula(s, 'D5_eq_g9_ips', null, 5.7, 1.35, 7.03, 1.3, { fs: 19 });
  D.table(
    s,
    [
      ['In the recording', 'Can it judge the new version?'],
      ['picture and measured place', '**yes**, any version'],
      ['picture, action, success', 'only if the new one acts the same way'],
      ['the same, and the old one sometimes tried by chance', 'yes, with weights and many recordings'],
      ['picture, action, failure', 'only if the new one does the same'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.6, 3.43], fs: 16, rowH: 0.62 },
  );

  // ───────────── G10
  s = D.deep(
    'D5.G10',
    'Text left',
    'One number: average or middle value?',
    [
      '//Here you see how few examples are enough when little has to change.//',
      'A single error scatters by σ ≈ 5 mm. The average of n errors scatters by σ/√n: with five cups about 2 mm.',
      'But sometimes one error is very large. One robot in 30 reached only 46 of 100 with five cups.',
      'The **middle value** is hardly moved by one bad cup. With five cups its worst cases are much better.',
    ],
    `THE OFFSET
Rule of thumb: with room of 10 mm and a spread of 5 mm, an error of 2 mm in the offset hardly matters.
Chart: 30 robots, one draw of cups each. 6,000 draws (30 robots x 200) give the table: one case in 20 lies below this value.
Seven or eight of 1,000 errors lie more than 30 mm away from the common shift: cups at the edge of the picture and very dark ones.
Middle value (median) of 5: 0.5% of the cases below 80 of 100, average of 5: 3.7%. Both rules get the same cups. With one cup they are the same rule.
With 20 and more cups the two are equally good.
The same idea against bad measurements: RANSAC in lecture C3, robust losses in D0.G2.
A test before you use it: are the remaining errors small and without a pattern? If not, a shift was the wrong repair (compare the two rows of points in D5.1).`,
  );
  await H.fig(s, P('G10_offset'), 'Grasped cups after correcting one number with 1, 2, 3, 5, 10, 20 and 40 measured cups: the middle is about 95 everywhere, the worst robot rises from 2 to 92', { src: OWN });
  D.table(
    s,
    [
      ['Measured cups', '1', '3', '5', '10', '20'],
      ['Average: worst 1 in 20', '49', '72', '85', '91', '92'],
      ['Middle value: worst 1 in 20', '49', '90', '92', '93', '93'],
    ],
    { x: 5.7, y: 5.0, w: 7.03, colW: [2.78, 0.85, 0.85, 0.85, 0.85, 0.85], fs: 15, rowH: 0.42 },
  );

  s = D.deep(
    'D5.G10',
    'Text left',
    'One number, nine, or all 401?',
    [
      'The pushed camera needs one number. All 401 bring 97 instead of 96, hardly a gain, and one number is easily taken back.',
      'For blue **and** red cups only the last of these three choices worked. The last layer alone can learn blue (72 of 100) and then loses red (5), or it learns both badly.',
      'Large models use the same idea: a small added part learns, the rest stands still (LoRA, D3.G9).',
    ],
    `HOW MUCH MAY CHANGE
40 measured cups, 8,000 steps, middle value of 30 robots, lowest and highest in brackets in the file D5_numbers.json (section parts).
Pushed camera: only new pictures. Blue cups: once with 400 old pictures mixed in, once with the blue ones alone. The signals of the first layer were made for red cups, and they still carry enough to place blue ones: the last layer reaches 72 of 100 (60 to 79). But in our training its 9 numbers did not serve both colours: with old pictures mixed in both become bad. With all 401 numbers the first layer can build new signals.
Three choices were tested, and this does not show that each of the 401 numbers is necessary. We held the 128 weights of the green values and let the other 273 learn: 93 of 100 red and 72 blue cups, as good as with all (91 and 69).
The pushed camera is the controlled comparison: the same robots, the same 40 cups, and only the number of free numbers differs. Experiment 7 of the exercise compares two whole strategies, which also choose their cups in other ways.
A second way: leave the network alone and add a small second model for the remaining error (residual). For robots: the known controller gives the main command, a small learned part adds at most a few per cent. If the small part fails, the limit keeps the damage small.
Rule: change the smallest part that can express the change. Fewer numbers need fewer examples and forget less. But the test decides, here with one line in the table for each choice.
Fast adaptation while moving (a leg on ice) uses the same thought: a few numbers are estimated several times per second, the network stays (D2.G11).`,
  );
  D.table(
    s,
    [
      ['What may change', 'Pushed camera', 'Blue cups', 'Red cups after learning blue'],
      ['1 number (bias)', '**96**', '5', '1'],
      ['9 numbers (last layer)', '95', '14', '12'],
      ['the same, only blue pictures', '', '72', '5'],
      ['401 numbers (all)', '97', '**69**', '**91**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 1.5, 1.33, 2.0], fs: 17, rowH: 0.64 },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.35);
  D.txt(s, 'Change the **smallest part that can express the change**. Then test whether it was enough.', { x: 5.95, y: 4.75, w: 6.55, h: 1.35, fontSize: 20, valign: 'middle' });
  src(s, OWN + ' Grasped, of 100 cups; 40 measured cups.', 5.7, 6.2, 7.03);

  await D.save(path.join(__dirname, '../decks/D5_How_Does_a_Robot_Keep_Learning_at_Work.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
