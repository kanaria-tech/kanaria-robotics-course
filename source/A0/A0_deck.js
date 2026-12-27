// Lecture A0 "How do you calculate with a robot?", one deck.   node A0/A0_deck.js   ->  decks/A0_How_Do_You_Calculate_with_a_Robot.pptx
// Order: opening with a short test, A0.1 to A0.6, exercise, wrap-up, Go deeper (A0.G1 to A0.G10).
// Numbers: A0/A0_numbers.py and A0/A0_deep_numbers.py. Programs on the slides: A0/programs. Pictures: see README.md in this folder.
const fs = require('fs'),
  path = require('path');
const H = require('../lib/head.js')('A0', 'How do you calculate with a robot?', 0, 'A0_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const E = 'A0_eq_';
const program = (name) => fs.readFileSync(path.join(__dirname, 'programs', name), 'utf8');

// (16, 27), 5 cm and 3 × 4 stay together at the end of a line
const nb = (t) =>
  t
    .replace(/\((−?[\d.]+), (−?[\d.]+)\)/g, '($1,\u00a0$2)')
    .replace(/(\d) (cm|mm|m|s|minutes|seconds)(?=[\s.,:;)*/]|$)/g, '$1\u00a0$2')
    .replace(/([\d²]) ([×+/=]) (?=[−\d])/g, '$1\u00a0$2\u00a0');
const slide = D.slide;
D.slide = (l, t, b, n) => slide(l, t, Array.isArray(b) ? b.map((q) => (typeof q === 'string' ? nb(q) : q)) : b, n);

// one key sentence in a card over the whole width
const key = (s, t, y = 5.85, h = 0.8, fs_ = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs_, valign: 'middle' });
};
// the formula of a slide with a picture on the right: a card at the bottom of the left column
const formula = (s, eq, y = 5.55, h = 1.05, fs_ = 22) => {
  D.card(s, 0.6, y, 4.75, h);
  D.eq(s, E + eq, 0.75, y, { fs: fs_, w: 4.45, h });
};
// "Paper and pencil": three small tasks at the end of a topic
const pause = (no, tasks, notes) => {
  const s = D.slide('Title only', `Paper and pencil: three small tasks for ${no}`, null, notes);
  tasks.forEach(([t, hint], i) => {
    const y = 1.35 + i * 1.62;
    D.card(s, 0.6, y, 12.13, 1.47);
    D.dot(s, 0.88, y + 0.41, 0.65, [X.T, X.A, X.S][i], 'abc'[i], { fs: 22 });
    D.txt(s, t, { x: 1.85, y: y + (hint ? 0.12 : 0), w: 10.6, h: hint ? 0.78 : 1.47, fontSize: 19, valign: 'middle' });
    if (hint) D.txt(s, hint, { x: 1.85, y: y + 0.92, w: 10.6, h: 0.42, fontSize: 15.5, color: X.G, valign: 'middle' });
  });
  D.txt(s, 'The answers stand on one slide after “Check yourself”.', { x: 0.6, y: 6.28, w: 12.13, h: 0.35, fontSize: 15, color: X.G });
  return s;
};

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    [{ text: 'How do you calculate with a robot?', options: { fontSize: 42 } }],
    ['Introduction to Robotics, lecture A0'],
    `WELCOME (2 min)
This lecture is the bridge for everybody whose school mathematics is long ago, and for everybody who has never written a program. It comes right after A1.
Say it aloud: having forgotten sine and cosine is normal. Most people have not needed them for years. If you stay for this lecture, you need no excuse.
The question of a newcomer that we answer today: "I have forgotten most of my school mathematics. What do I really need to understand robots?"
The answer is short: six tools. All six are shown on one small arm that holds a pencil. It is the arm in the picture.

HOW IT IS DIVIDED (200 minutes, four hours of 50 min; the minutes stand in the notes of each slide)
Opening 13, A0.1 28, A0.2 37, A0.3 26, A0.4 28, A0.5 27, A0.6 35, exercise and summary 4: together 198 minutes. The questions of “Check yourself” are homework. Good places for a break: after “Cosine and sine”, after “How to calculate it” and after “The same factor again and again”. The exercise is homework or a laboratory lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, A0.G1 to A0.G10) are for readers who want the general case. The main slides never need them.

90 MINUTES
For a class that did the short test well: show only the slides "Two links are two walks", "The usual mistake", "Calculators and programs count in radians", "A matrix is a table that moves every arrow in the same way", "One point, two sheets of paper", "Two kinds of error", "The mean of sixteen readings has a quarter of the spread", the slides of A0.6 and the exercise.

HOW TO TEACH IT
Every formula comes after a picture. Every idea has an example that can be done with a pencil. Let people calculate. Wait until most have a number on paper.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. The small grey lines are for people who read the slides at home.
Each question is answered with the same arm and the same numbers.`,
  );
  H.roadmap(
    s,
    [
      ['A0.1', 'How far, and in which direction?', 'Units, places, arrows', '28 min', X.INK],
      ['A0.2', 'How does an angle become a step?', 'Sine, cosine, radians', '37 min', X.T],
      ['A0.3', 'What does a table of numbers do?', 'Matrices, turned axes, the way back', '26 min', 'D93B2B'],
      ['A0.4', 'How fast is something changing?', 'Slopes, and adding up small steps', '28 min', X.A],
      ['A0.5', 'How wrong can the answer be?', 'Offset, spread, chance', '27 min', AMB],
      ['A0.6', 'How does a computer find an answer?', 'A loop that improves a guess, and first lines of Python', '35 min', X.S],
    ],
    12.13,
    0.8,
    0.89,
    1.32,
  );

  D.courseMap(
    'A0',
    `COURSE MAP (1 min)
A0 stands at the beginning of part A, but we read it after A1. Then you already know what a robot is, and why it needs numbers.
The next lecture in the reading order is C2 part 1, about simulators.`,
  );

  s = D.slide(
    'Title only',
    'Six tools, and who asks for them first',
    null,
    `WHAT THE COURSE NEEDS (2 min)
We searched the lectures of this course for the mathematics that they use, and in which lecture each tool is needed first. This lecture teaches exactly these tools, in this order. What the course never uses is not here.
The question for the class: "Which of these did you use in the last year, outside of a course?" Units and mean values are the usual answers. That is a good start: four of the six topics begin with them.
Nothing here has to be learned by heart. Come back to this lecture whenever a later one uses a word that you need again.`,
  );
  D.table(
    s,
    [
      ['Tool', 'What it answers', 'Needed first in'],
      ['**Units and arrows**', 'Where is it, and how far away?', 'C2 part 1, simulators'],
      ['[[t|Sine and cosine]]', 'Where is the hand now?', 'C2 part 1, A3 part 1'],
      ['[[x|Tables of numbers]]', 'Whose left, whose right?', 'A2 part 1, arms'],
      ['[[a|Slopes and small steps]]', 'How fast, and how far in the end?', 'C2 part 1, A3 part 1'],
      ['[[p|Spread and chance]]', 'How much can I trust this number?', 'A3 part 2, measuring'],
      ['[[s|Loops and Python]]', 'How does a program find the answer?', 'all exercises'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 5.13, 3.4], fs: 18, rowH: 0.6 },
  );
  key(s, 'Nothing here must be learned by heart. **Come back whenever you need a word again.**');

  s = D.slide(
    'Title only',
    'A short test: do you need this lecture?',
    null,
    `SHORT TEST (5 min)
Five minutes alone, with paper, without a calculator. Nobody collects it.
Say before: an empty line is not a failure. It tells you which part of today is for you.
Everybody who can do all eight may go on to C2 part 1 and use this lecture as a place to look things up.
The answers are on the next slide.`,
  );
  [
    'How many metres are 35 mm?',
    'You walk 4 m to the right and 3 m up. How far away is the start?',
    'An arm of 20 cm points up, at 90°. How far right and how far up is its end?',
    'The table with the rows (2, 0) and (0, 1) works on the arrow (3, 1). What comes out?',
    'A robot is at 0.4 m. Half a second later it is at 0.5 m. How fast is it?',
    'Mean and median of 2, 3, 3, 4, 18?',
    'Two steps each succeed 9 times out of 10, and they do not influence each other. How often do both succeed?',
    'Python: **n = 1**, then **for i in [1, 2, 3]: n = n * 2**. How large is n at the end?',
  ].forEach((t, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 1.31;
    D.card(s, x, y, 5.95, 1.18);
    D.dot(s, x + 0.18, y + 0.29, 0.6, X.DK, String(i + 1), { fs: 19 });
    D.txt(s, t, { x: x + 0.96, y, w: 4.85, h: 1.18, fontSize: 16.5, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'The answers, and where to look',
    null,
    `ANSWERS (1 min)
Do not explain them now. Each comes back at the place that is named on the right.
1: 1 m = 1,000 mm. 2: 16 + 9 = 25, and 5 x 5 = 25. 3: cosine of 90 degrees is 0, sine is 1. 4: the table makes the first number twice as large and keeps the second one. 5: 0.1 m in 0.5 s. 6: the sum is 30, divided by 5; the median is the third number in order. 7: 0.9 x 0.9, because the two steps do not influence each other. 8: 2, 4, 8.
Fewer than eight right? You are in the right room.`,
  );
  [
    [
      ['No.', 'Answer', 'If this was new'],
      ['**1**', '0.035 m', 'A0.1, units'],
      ['**2**', '5 m', 'A0.1, length of an arrow'],
      ['**3**', '0 right, 20 cm up', 'A0.2, cosine and sine'],
      ['**4**', '(6, 1)', 'A0.3, tables and arrows'],
    ],
    [
      ['No.', 'Answer', 'If this was new'],
      ['**5**', '0.2 m/s', 'A0.4, slopes'],
      ['**6**', 'mean 6, median 3', 'A0.5, mean and median'],
      ['**7**', '81 times out of 100', 'A0.5, chance'],
      ['**8**', '8', 'A0.6, loops'],
    ],
  ].forEach((t, i) => D.table(s, t, { x: 0.6 + i * 6.18, y: 1.45, w: 5.95, colW: [0.7, 2.35, 2.9], fs: 17, rowH: 0.78 }));
  key(s, 'All eight right? **Go on to C2 part 1.** This lecture stays a place where you can look things up.', 5.95, 0.75);

  s = D.slide(
    'Text left',
    'One arm goes with us through the whole lecture',
    [
      'An arm lies on a sheet of squared paper and holds a pencil.',
      'Its first part is **20 cm** long, the second one **15 cm**. The parts of an arm are called **links**.',
      'Two motors turn it: one in the **shoulder**, one in the **elbow**. The places where it turns are called **joints**.',
      'The program can only set the two angles. You care about the pencil. Today’s mathematics stands between these two.',
    ],
    `THE ARM (1 min)
The animation shows some postures. In the still picture the shoulder has turned by 37 degrees and the elbow by 53.
Question for the class: "The shoulder is at 37 degrees, the elbow at 53. At which point is the pencil?" Take guesses in centimetres and leave them on the board. We calculate it in A0.2, and the exercise asks the same.
The same arm draws a heart in the exercise of A2 part 1.`,
  );
  await H.fig(s, G + 'A0_opening_arm.gif', 'Animation: an arm with two links moves over squared paper and holds a pencil; the point of the pencil is asked', {
    key: 'Two angles go in. **At which point is the pencil?**',
  });

  // ═════════════════════════════ A0.1
  D.section('A0.1 Arrows and units', 'A0.1');
  opener('A0.1', 'How far, and in which direction?', ['A number needs a unit', 'A place needs two numbers', 'A walk is an arrow'], '28 min', `TOPIC A0.1 (1 min)
Three things that robots do all day: measure, say where something is, and say how to get there.`);

  s = D.slide(
    'Title only',
    'A number without a unit says nothing',
    null,
    `UNITS (4 min)
A FORCE pushes or pulls. One newton is the weight of about 100 g on Earth: 0.1 kg x 9.81 m/s2 = 0.98 N.
ENERGY and POWER: power says how fast energy flows. A lamp of 5 W that burns for 2 hours uses 10 Wh.
Question: "A robot needs 20 W and its battery holds 40 Wh. How long does it run?" Two hours.
THE STORY: in 1999 a spacecraft of NASA was lost at Mars. One program gave the pushes of the small engines in a unit from the English system, and the program that read them expected newtons and seconds. One pound-force is 4.45 newtons, so the numbers were wrong by this factor. The report of the board names this as the root cause. The numbers were there. The unit was missing.
RULE OF THIS COURSE: inside programs we use metres, seconds, kilograms and radians. Today the arm uses centimetres and degrees, because they fit on paper.`,
  );
  D.table(
    s,
    [
      ['What', 'Unit', 'How much is it?'],
      ['Length', 'm, metre', 'one long step'],
      ['Time', 's, second', 'about one heartbeat'],
      ['Mass', 'kg, kilogram', 'a litre of water'],
      ['**Force** pushes or pulls', 'N, newton', 'the weight of 100 g'],
      ['**Energy** is used up', 'Wh, watt-hour', 'a lamp of 1 W burns for one hour'],
      ['**Power** says how fast', 'W, watt', 'one watt-hour in each hour'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [4.0, 3.3, 4.83], fs: 18.5, rowH: 0.58 },
  );
  key(s, 'In 1999 a spacecraft was lost at Mars: one program wrote English units, the other one **read them as metric units**.', 5.6, 0.95);
  src(s, `Units: ${D.cite('bipm_si')}. Spacecraft: ${D.cite('nasa_mco')}`);

  s = D.slide(
    'Text left',
    'From one unit to another: small units give large numbers',
    [
      '**Kilo** means one thousand, **milli** one thousandth, **micro** one millionth.',
      'In a smaller unit the same length has a **larger number**: 0.25 m = 250 mm.',
      'Two units together change one after the other. A robot drives 0.5 m in a second. An hour has 3,600 seconds:',
      '0.5 × 3,600 = 1,800 m in an hour, so **1.8 km/h**.',
    ],
    `FROM UNIT TO UNIT (4 min)
Let everybody do one example: 7 mm in metres (0.007 m), 2.5 m in millimetres (2,500 mm).
A check that finds most mistakes: is the number larger when the unit is smaller?
Milliseconds work in the same way: 20 ms = 0.02 s. Most loops of this course run every few milliseconds.
Micro is written with the Greek letter mu: 5 µm.
Walking speed is about 5 km/h, that is 1.4 m/s.`,
  );
  await H.fig(s, A + 'A0_topic1_units.png', 'A line with micrometre, millimetre, metre and kilometre; each is a thousand of the one before', {
    key: 'Check: is the unit smaller? Then the number **must be larger**.',
  });

  s = D.slide(
    'Text left',
    'An arrow is a walk: so far to the right, so far up',
    [
      'We need a start and two directions: [[x|x]] to the right, [[y|y]] up. The start is called the **origin**.',
      'The robot goes 4 squares to the right and 3 up. We write **(4, 3)**, always x first.',
      'The two numbers mean a **place**: the point at (4, 3). They also mean a **way**: an arrow that goes 4 to the right and 3 up, from wherever you start.',
      'A walk written like this is called a **vector**.',
    ],
    `ARROWS (3 min)
Minus means the other direction: (-4, 3) goes to the left and up.
Place and way: the place (4, 3) needs the origin. The way (4, 3) can start anywhere.
In space there is a third number for the height, z, drawn in blue. The colours are the same in the whole course: x red, y green, z blue.
In a building "up" on the paper is usually a direction on the floor, for example north.`,
  );
  await H.fig(s, G + 'A0_topic1_walk.gif', 'Animation: a small robot goes four squares to the right and three up; the arrow from the start to the end is (4, 3)', {
    key: 'A vector says **how far and in which direction**, with one number for each axis.',
  });

  s = D.slide(
    'Text left',
    'Two walks, one after the other, make one walk',
    [
      'The first link of the arm is a walk from the shoulder to the elbow: **(16, 12)**.',
      'The second link is a walk from the elbow to the pencil: [[s|(0, 15)]].',
      'Add the numbers to the right, and add the numbers up. Never mix them.',
      '(16, 12) + (0, 15) = **(16, 27)**',
      'Every robot arm is calculated in this way: link after link, walk after walk.',
    ],
    `ADDING ARROWS (3 min)
Let the class do (4, 3) + (1, -2) = (5, 1).
The order of two walks does not change the end: first right then up, or first up then right. In A0.3 we meet something where the order does matter.
These numbers come back: they are the arm at 37 and 53 degrees.`,
  );
  await H.fig(s, A + 'A0_topic1_two_walks.png', 'The two links of the arm as arrows: (16, 12), then (0, 15), together (16, 27)', {
    key: 'x to x, y to y. **The end is the sum of the walks.**',
  });

  s = D.slide(
    'Text left',
    'How long is an arrow? Three squares tell it',
    [
      'The arrow goes 4 to the right and 3 up. How long is it?',
      'Draw a square on each side. The two smaller squares have [[x|16]] and [[y|9]] boxes.',
      'If the corner between them is a **right angle** (90°), the large square has exactly as many boxes as both together: [[t|25]].',
      'A square with 25 boxes has a side of 5. So the arrow is **5** long.',
    ],
    `LENGTH (3 min)
This is the theorem of Pythagoras. Here it is only counting boxes.
The builder's test: a string with marks at 3, 4 and 5 metres makes a right angle. It is still used on building sites.
Why is it not 4 + 3 = 7? Seven is the way around the corner. Five is the way straight across.
Where robots use it: a laser gives a point, and the robot wants its distance.`,
  );
  await H.fig(s, G + 'A0_topic1_length.gif', 'Animation: a square of 16 boxes and a square of 9 boxes together have as many boxes as the square on the long side: 25', {
    key: 'Around the corner it is 7 metres. **Straight across it is 5.**',
  });

  s = D.slide(
    'Title only',
    'The same in signs: your first formula',
    null,
    `READING A FORMULA (4 min)
Go slowly here. This is the first formula of the course, and the way to read it is the same every time.
1. Which letters are given, which one do we want?
2. Start from the inside: first the squares, then the sum, then the root.
3. Put in numbers with units.
THE ROOT: "Which number times itself gives this?" 25 -> 5. 625 -> 25. A calculator has a key for it.
Test at a limit: if y is 0, the arrow lies flat, and its length must be the size of x. (4, 0) gives the root of 16, which is 4. (-4, 0) gives 4, too: a length has no sign. This kind of test finds many mistakes.
The pencil at (20, 15) is where the arm of the exercise starts: shoulder 0 degrees, elbow 90 degrees.`,
  );
  H.formula(s, E + 'len', '**ℓ** is the length of the arrow. The small 2 means “times itself”. The hook is the **square root**: which number, times itself, gives this?', 0.6, 1.35, 12.13, 1.55, { fs: 34, split: 5.2, size: 18 });
  D.txt(s, 'Example: the pencil is at (20, 15) cm. How far is it from the shoulder?', { x: 0.6, y: 3.12, w: 12, h: 0.45, fontSize: 20, bold: true });
  [
    ['1', 'Squares', '20 × 20 = 400\n15 × 15 = 225', X.INK],
    ['2', 'Sum', '400 + 225 = 625', X.T],
    ['3', 'Root', '25 × 25 = 625\nso the length is 25 cm', X.A],
  ].forEach(([n, h, t, c], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 3.72, 3.91, 1.85);
    D.dot(s, x + 0.2, 3.9, 0.55, c, n, { fs: 18 });
    D.txt(s, h, { x: x + 0.92, y: 3.9, w: 2.9, h: 0.55, fontSize: 20, bold: true, color: c, valign: 'middle' });
    D.txt(s, t, { x: x + 0.25, y: 4.6, w: 3.5, h: 0.85, fontSize: 19 });
  });
  key(s, 'Read a formula from the inside to the outside, **and put numbers in at once**.', 5.8, 0.75);

  s = D.slide(
    'Text left',
    'Where I want to be, minus where I am',
    [
      'The pencil is **here**: (20, 15). It should go [[y|there: (10, 20)]].',
      'Which walk leads from here to there? **There minus here**, for each axis:',
      '10 − 20 = −10, so 10 to the left. 20 − 15 = 5, so 5 up.',
      'This arrow is called the [[a|error]]. Its length, 11.2 cm, says how far the pencil still has to go. We call it the **gap**. When it is zero, the robot has arrived.',
    ],
    `THE ERROR (3 min)
Length: 100 + 25 = 125, and the root of 125 is 11.18. Between 11 and 12, because 11 x 11 = 121.
Usual mistake: here minus there. Then the arrow points away from the goal, and the robot drives in the wrong direction. A quick check: the arrow must start where you are.
This small subtraction is part of almost every program for a robot in this course. A2 part 2 and A6 use nothing more often.`,
  );
  await H.fig(s, G + 'A0_topic1_from_here_to_there.gif', 'Animation: from the pencil at (20, 15) an arrow grows to the target at (10, 20); it is (−10, 5)', {
    key: 'Here plus the error is there: (20, 15) + (−10, 5) = **(10, 20)**.',
  });

  s = D.slide(
    'Title only',
    'Letters that you will meet often',
    null,
    `LETTERS (1 min)
Do not learn them today. This slide is a place to look things up.
Greek letters are only names. People ran out of Latin ones.
Mu is pronounced "mew", theta "thay-ta" or "thee-ta", tau rhymes with "how" or "saw". Both ways are used.
One letter can have two jobs. Sigma means the spread in A0.5 and in A3, the pressure inside a material in A5, and a singular value in Go deeper. The text always says which one.
A small number below a letter is only a name: q1 is the first angle, q2 the second one.
A letter with a dot on top means "how fast does it change", see A0.4.`,
  );
  D.table(
    s,
    [
      ['Sign', 'Say', 'In this course mostly'],
      ['[[t|θ, q]]', 'theta, q', 'an angle, the angle of a joint'],
      ['**ω**', 'omega', 'how fast something turns'],
      ['**Δ**', 'delta', 'a change: new minus old'],
      ['**σ**', 'sigma', 'the spread of a measurement'],
      ['**Σ**', 'large sigma', '“add all of them”'],
      ['**μ, τ**', 'mu, tau', 'friction, and turning force (torque)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.8, 3.2, 7.13], fs: 19, rowH: 0.6 },
  );
  key(s, 'A letter is a name for a number. A small number below is part of the name: **q₁** is the first angle, **q₂** the second.');

  pause(
    'A0.1',
    [
      ['The pencil is at (20, 15). The target is at (16, 27). Write the error as an arrow.', 'There minus here, for each axis.'],
      ['How long is this arrow?', 'You need not find the root exactly. Between which two whole numbers is it?'],
      ['A robot drives 0.2 m in one second. How many centimetres does it drive in 3 seconds?', 'Change the unit first or last. Both ways are right.'],
    ],
    `PAPER AND PENCIL (2 min)
a: (-4, 12). b: 16 + 144 = 160; 12 x 12 = 144 and 13 x 13 = 169, so between 12 and 13. The calculator says 12.6 cm. c: 0.6 m = 60 cm.
If somebody has (4, -12) for a: that is the way back, from there to here.`,
  );

  // ═════════════════════════════ A0.2
  D.section('A0.2 Angles', 'A0.2');
  opener('A0.2', 'How does an angle become a step?', ['A motor turns', 'The hand moves right and up', 'Two numbers connect them'], '37 min', `TOPIC A0.2 (1 min)
The two motors of our arm turn its joints. We care about places. Sine and cosine translate between the two.
They come back later for forces: how much of the weight pulls on a joint, how fast a pendulum falls.`);

  s = D.slide(
    'Text left',
    'An angle says how far something has turned',
    [
      'A full turn has **360 degrees**. A quarter turn is 90°.',
      'We start at the x axis, at 0°. **A turn to the left counts as plus**, a turn to the right as minus.',
      'Two names can mean the same direction: −90° and 270° point the same way.',
      'Angles of turns that follow each other are **added**: first 37° and then 53° is 90°.',
    ],
    `ANGLES (3 min)
"To the left" means against the clock, seen from above. This holds in the whole course.
Ask everybody to stand up, look at the board and turn by +90 degrees, then by -180. Where do they look now? To the right of the start: +90 - 180 = -90.
A compass counts the other way around, from north to the right. If a robot turns away from the goal, this is one of the first things to check.
Beware of the jump: a robot that turns on from 179 degrees reads -179 degrees next, a step of 2 degrees and not of 358.`,
  );
  await H.fig(s, G + 'A0_topic2_angles.gif', 'Animation: an arrow turns to the left up to 180 degrees and to the right down to minus 90 degrees', {
    key: 'Plus is a turn **to the left**, seen from above.',
  });

  s = D.slide(
    'Text left',
    'Cosine and sine: how much goes right, how much goes up',
    [
      'Take an arrow of length 1 and turn it by [[t|37°]].',
      'It now goes a part to the right and a part up. These two parts have names:',
      '[[x|Cosine]] of 37° is how much goes **to the right**: 0.8.',
      '[[y|Sine]] of 37° is how much goes **up**: 0.6.',
      'A calculator knows both for every angle. We write [[x|cos 37°]] and [[y|sin 37°]].',
    ],
    `COSINE AND SINE (4 min)
Think of a stick in the sun. The lamp above gives the shadow on the floor: the cosine. The lamp from the side gives the shadow on the wall: the sine.
0.8 and 0.6 are rounded: cos 37 = 0.799, sin 37 = 0.602. We use 37 and 53 degrees today because the numbers stay round.
Check with the squares: 0.64 + 0.36 = 1. The arrow still has the length 1. This holds for every angle.
Everybody types cos(37) into the calculator of the phone. Whoever gets 0.765 has a calculator that counts in radians: switch it to DEG. We come back to this.`,
  );
  await H.fig(s, A + 'A0_topic2_shadows.png', 'An arrow of length 1 at 37 degrees; its red part to the right is 0.8, its green part up is 0.6', {
    key: 'Cosine belongs to [[x|x]], sine belongs to [[y|y]]. **Both are parts of an arrow of length 1.**',
  });

  s = D.slide(
    'Title only',
    'A longer arrow: multiply both parts',
    null,
    `A LONGER ARROW (4 min)
The first link is 20 cm long. Everything is 20 times as large as with length 1.
Cover the last column and let the class fill it in.
Numbers worth knowing: 0 and 1 at 0 and 90 degrees, one half at 30 and 60 degrees. All others come from the calculator.
cos 30 = 0.866, cos 45 = sin 45 = 0.707.
At 45 degrees both parts are the same, 0.71. Not 0.5! The way across is shorter than the way around the corner.`,
  );
  H.formula(s, E + 'xy', '**ℓ** is the length, [[t|θ]] the angle. If the angle is 0°, everything goes to the right. If it is 90°, everything goes up.', 0.6, 1.35, 12.13, 1.3, { fs: 28, split: 6.2, size: 18 });
  D.table(
    s,
    [
      ['Angle', { t: 'Cosine' }, { t: 'Sine' }, 'A link of 20 cm ends at'],
      ['[[t|0°]]', '[[x|1]]', '[[y|0]]', '(20, 0)'],
      ['[[t|37°]]', '[[x|0.8]]', '[[y|0.6]]', '(16, 12)'],
      ['[[t|53°]]', '[[x|0.6]]', '[[y|0.8]]', '(12, 16)'],
      ['[[t|90°]]', '[[x|0]]', '[[y|1]]', '(0, 20)'],
      ['[[t|180°]]', '[[x|−1]]', '[[y|0]]', '(−20, 0)'],
    ],
    { x: 0.6, y: 2.85, w: 12.13, colW: [2.4, 2.6, 2.6, 4.53], fs: 19, rowH: 0.48 },
  );
  key(s, 'Example: 20 × 0.8 = **16 to the right**, 20 × 0.6 = **12 up**. The numbers for 37° and 53° are rounded.', 5.95, 0.75);

  s = D.slide(
    'Text left',
    'Once around: the two numbers go up and down',
    [
      'Let the arrow turn on. At 90° it has no part to the right any more: [[x|cosine]] is 0.',
      'Then it points to the left, and the cosine becomes **negative**. Below the axis the [[y|sine]] is negative, too.',
      'After 360° everything starts again. The two curves are **waves**.',
      'You will see these waves often: in motors, in walking legs, in sound and in radar.',
    ],
    `ONCE AROUND (3 min)
Stop at 180 degrees in your head: to the left, not up, not down. Cosine -1, sine 0.
The signs do useful work: they say left or right, up or down. You never have to think about "which corner am I in".
Question: "Where are both parts equally large?" At 45 degrees, and at 225 degrees with minus signs.
The word sine: it came from Sanskrit through Arabic into Latin. The translators of the 12th century wrote "sinus", the Latin word for a bay or a fold. They had probably misread the Arabic word.`,
  );
  await H.fig(s, G + 'A0_topic2_once_around.gif', 'Animation: an arrow turns once around; its parts to the right and up draw the cosine and the sine curve', {
    key: 'Always between −1 and 1. **The sign tells you the side.**',
    src: `History of the word sine: ${D.cite('miller_words')}`,
  });

  s = D.slide(
    'Text left',
    'Two links are two walks',
    [
      'Now we can answer the question from the beginning.',
      '**First link:** 20 cm at [[t|37°]]. It ends at (16, 12), the elbow.',
      '[[s|Second link:]] 15 cm. The elbow bends by [[a|53°]], and it starts from the direction of the first link. So the second link points at 37° + 53° = 90°, straight up: (0, 15).',
      'Add both walks: the pencil is at **(16, 27)**.',
    ],
    `TWO LINKS (4 min)
Compare with the guesses on the board.
Go through the four calculations on the right one by one. Then let the class do another posture: shoulder 90, elbow -90. First link (0, 20), second link points at 0 degrees: (15, 0). Together (15, 20).
With exact values the result is (15.97, 27.04). The rounded 0.8 and 0.6 are good enough: the difference is half a millimetre.
This calculation is called forward kinematics. A2 part 1 does it for real arms in space.`,
  );
  await H.fig(s, G + 'A0_topic2_two_links.gif', 'Animation: first the shoulder turns by 37 degrees, then the elbow by 53 degrees; the parts of both links are calculated and added to (16, 27)', {
    key: 'The angles **add up along the arm**. Then the walks add up, too.',
  });

  s = D.slide(
    'Text left',
    'The usual mistake: the second link does not start from zero',
    [
      'The elbow is mounted on the first link. If the shoulder turns, the elbow and everything behind it **turn with it**.',
      'Whoever forgets this uses only 53° for the second link and gets (25, 24). That is 9.5 cm beside the pencil.',
      'A check that finds it: turn the shoulder and keep the elbow at 0°. Then the arm must be straight.',
    ],
    `THE USUAL MISTAKE (3 min)
Almost everybody makes this mistake once. It is a good one: it shows that the elbow does not know where the table is.
Show it with your own arm. Keep the elbow bent at a right angle and move only the shoulder. The lower arm changes its direction, although the elbow does not move.
In the formula: q1 is the angle of the shoulder, q2 the angle of the elbow. The sum q1 + q2 stands in both lines.
Test the formula at a limit: q1 = 90 and q2 = 0 gives x = 0, y = 35. The arm is straight and points up. The wrong formula gives (15, 20), an arm with a bend.
The shoulder must not stand at 0 in such a test. With q1 = 0 the numbers q2 and q1 + q2 are the same, and the mistake stays hidden.`,
  );
  formula(s, 'fk', 5.25, 1.35, 19);
  await H.fig(s, A + 'A0_topic2_usual_mistake.png', 'Left the right posture with the pencil at (16, 27); right the wrong one, where the elbow angle was counted from the table, with the pencil at (25, 24)', {
    key: 'The direction of the second link is [[t|shoulder]] **plus** [[a|elbow]].',
  });

  s = D.slide(
    'Text left',
    'From the arrow back to the angle',
    [
      'A sensor says: the ball is 16 cm to the right and 12 cm up. By which angle must the robot turn?',
      'Up divided by right is 12 / 16 = 0.75. This quotient is the **tangent** of the angle. It says how steep the arrow is.',
      'But an arrow to the **other side** can be just as steep. So we need both numbers with their signs. The function **atan2** takes both.',
    ],
    `BACK TO THE ANGLE (4 min)
TANGENT: a ramp that goes up 1 m while you move 4 m forward, measured along the level floor, has the tangent 1/4 = 0.25. The angle is 14 degrees. C2 part 1 uses this for a box that slides on a ramp.
WHY atan2: on the calculator the key tan-1 gets only the quotient. (16, 12) gives 36.9 degrees. (-16, 12) gives -36.9 degrees, but the arrow points to 143.1 degrees.
Order: atan2(y, x), first up, then right. Every program library that we use has it in this order. Swapping the two is a classic mistake.
In Python the answer comes in radians, see the next slides: degrees(atan2(12, 16)) gives 36.9.
At a quarter turn "right" is zero. A quotient would then divide by zero. atan2 gives 90 degrees.`,
  );
  formula(s, 'atan', 5.75, 0.85, 22);
  await H.fig(s, A + 'A0_topic2_back_to_the_angle.png', 'Two arrows of the same steepness: (16, 12) at 37 degrees and (−16, 12) at 143 degrees', {
    key: 'In programs always **atan2(y, x)**: first up, then right.',
    src: `atan2 in Python: ${D.cite('python_math')}`,
  });

  s = D.slide(
    'Text left',
    'A radian is the angle of one radius along the rim',
    [
      'A wheel rolls. How far does it come?',
      'Mark a piece on the rim that is as long as the **radius**, the way from the centre to the rim. The angle of this piece is called one **radian**, about 57°.',
      'The wheel turns by one radian without slipping, and it has rolled exactly one radius. Four radians, four radii.',
      'So the calculation needs no other number.',
    ],
    `RADIANS (3 min)
Why not degrees? 360 is a number that people chose. The radian comes from the circle itself.
A full turn: the rim is 2 x pi times as long as the radius, 6.28. So 360 degrees are 6.28 rad.
Example with a wheel of 33 mm radius: one full turn rolls 6.28 x 33 = 207 mm.
b is the way along the rim, r the radius, theta the angle in radians.
The word is young: it appeared in print in 1873.`,
  );
  formula(s, 'rad', 5.75, 0.85, 26);
  await H.fig(s, G + 'A0_topic2_radian.gif', 'Animation: a wheel rolls over the floor; after an angle of four radians it has rolled four times its radius', {
    key: 'Way along the rim = radius × angle, **if the angle is in radians**.',
    src: `First printed use of the word radian: ${D.cite('miller_words')}`,
  });

  s = D.slide(
    'Title only',
    'Calculators and programs count in radians',
    null,
    `DEGREES AND RADIANS (3 min)
The rule: 180 degrees = pi = 3.14 radians. From degrees to radians divide by 57.3, back multiply by 57.3.
THE MISTAKE: cos(90) in Python is -0.448, because Python reads 90 radians. That is more than 14 full turns. round(..., 3) keeps three digits after the point. Correct: cos(radians(90)). The result is not exactly 0 but 0.00000000000000006, see A0.G8.
Turning speed omega is given in radians per second. A wheel with 33 mm radius that turns at 4 rad/s drives 4 x 33 = 132 mm per second.
Question: "How many radians is a right angle?" 1.57.`,
  );
  D.table(
    s,
    [
      ['Turn', 'Degrees', 'Radians'],
      ['full', '360°', '2π = 6.28'],
      ['half', '180°', 'π = 3.14'],
      ['quarter', '90°', '1.57'],
      ['', '57.3°', '**1**'],
      ['', '1°', '0.0175'],
    ],
    { x: 0.6, y: 1.35, w: 5.6, colW: [1.6, 1.8, 2.2], fs: 19, rowH: 0.62 },
  );
  D.code(s, `>>> from math import cos, radians\n>>> round(cos(90), 3)  # wrong: 90 radians\n-0.448\n>>> cos(radians(60))   # right\n0.5000000000000001`, 6.5, 1.35, 6.23, 2.3, 15);
  D.card(s, 6.5, 3.82, 6.23, 1.25);
  D.txt(s, 'A wheel with a radius of 33 mm turns at **4 radians per second**. It drives 4 × 33 = **132 mm in each second**.', { x: 6.75, y: 3.82, w: 5.75, h: 1.25, fontSize: 18, valign: 'middle' });
  key(s, 'If a robot does something strange, check this first: **degrees or radians?**', 5.4, 0.8);
  src(s, `Python: ${D.cite('python_math')}`, 0.6, 6.45);

  s = D.slide(
    'Text left',
    'One degree wrong: how far off?',
    [
      'A joint turns **one degree** too far. The hand is then beside its place, on a small piece of a circle.',
      'Its length is distance times angle, with 1° = 0.0175 radians.',
      'At one metre that is **17.5 mm**. For our pencil, 31.4 cm from the shoulder, it is 5.5 mm.',
      'The same degree in the elbow moves the pencil by only 2.6 mm: from the elbow to the pencil it is 15 cm.',
    ],
    `ONE DEGREE (3 min)
Rule of thumb for the whole course: 1 degree is 1.75 cm for each metre. A laser that looks 10 m far is 17.5 cm beside.
31.4 cm x 0.01745 = 5.48 mm. 15 cm x 0.01745 = 2.62 mm. Both are measured in the exercise, experiment 3.
Conclusion: what counts is the distance from the joint to the pencil, in the posture of the moment. When the arm reaches far out, the shoulder needs the most exact gear. A4 part 1 comes back to this.
It can be the other way round. Fold the arm: shoulder 0, elbow 180 degrees. Now the pencil is 5 cm from the shoulder and still 15 cm from the elbow. One degree in the shoulder moves it by 0.9 mm, one degree in the elbow by 2.6 mm.
Distance times angle is the length of the bow. For small angles the straight line is almost as long.
The picture is drawn nine times as steep as one degree. Otherwise you would see nothing.`,
  );
  await H.fig(s, A + 'A0_topic2_one_degree.png', 'A line that is one degree wrong: 5.5 mm beside at 31.4 cm, 10.5 mm at 60 cm, 17.5 mm at one metre', {
    key: '1° wrong is **1.75 cm for each metre** of distance.',
    src: 'Own calculation; the same numbers in the exercise, experiment 3.',
  });
  D.deeper(s, 'A0.G5', 'When small errors grow');

  pause(
    'A0.2',
    [
      ['The shoulder stands at 90°, the elbow at −90°. Where is the pencil?', 'Links 20 cm and 15 cm. In which direction does the second link point?'],
      ['Which two angles make a straight arm that points up? Where is the pencil then?', 'There is only one answer if both angles stay between −180° and 180°.'],
      ['The laser of a robot is mounted one degree wrong. How far off does it see a point on a wall at 4 m?', 'Use the rule from the last slide.'],
    ],
    `PAPER AND PENCIL (2 min)
a: first link (0, 20). The second link points at 90 - 90 = 0 degrees: (15, 0). Together (15, 20).
b: shoulder 90, elbow 0. The pencil is at (0, 35).
c: 4 x 1.75 cm = 7 cm.`,
  );

  // ═════════════════════════════ A0.3
  D.section('A0.3 Tables of numbers', 'A0.3');
  opener('A0.3', 'What does a table of numbers do?', ['An arrow goes in', 'Another arrow comes out', 'Turned axes, turned numbers'], '26 min', `TOPIC A0.3 (1 min)
The word matrix frightens many people. It is a table. We look at what it does before we calculate with it.`);

  s = D.slide(
    'Text left',
    'A matrix is a table that moves every arrow in the same way',
    [
      'Think of a machine. You put an arrow in, and another arrow comes out.',
      'The machine in the picture turns everything to the left, by 37°. The grey arrow (2, 1) becomes the violet arrow (1, 2).',
      'What the machine does is written in a small table of four numbers, a **matrix**.',
      'The **columns** are the key: the first column says where the [[x|red]] arrow (1, 0) goes, the second one where the [[y|green]] arrow (0, 1) goes.',
    ],
    `THE MACHINE (4 min)
Look at the paper, not at the numbers. All squares stay squares. They have only turned.
Column 1: red was (1, 0). Now it is at (0.8, 0.6), the two shadows from A0.2. Column 2: green was (0, 1). Now it is at (-0.6, 0.8).
Whoever knows where red and green go, knows where every arrow goes. The next slides show why.
The word matrix was used for such tables by James Joseph Sylvester in 1850.`,
  );
  await H.fig(s, G + 'A0_topic3_machine.gif', 'Animation: a matrix turns the squared paper; the arrow (2, 1) becomes (1, 2)', {
    key: 'Read it **column by column**: here goes red, here goes green.',
    src: `The word matrix: ${D.cite('miller_words')}`,
  });

  s = D.slide(
    'Text left',
    'Other numbers, another job',
    [
      '**Stretch:** red becomes twice as long, green stays.',
      '**Mirror:** red points to the other side.',
      '**Turn:** red goes where green was, green goes to the left. That is 90°.',
      '**Lean:** red stays, green leans over.',
      'Every table of four numbers does something like this. The straight lines stay straight, and the origin stays where it is.',
    ],
    `OTHER JOBS (3 min)
Cover the picture and read out a table. The class says what it does.
Which table does nothing? Columns (1, 0) and (0, 1). It is called the identity.
Where do they appear? Turn: every robot arm. Stretch: from pixels to millimetres. Mirror: a left hand from a right hand, or a mistake in the axes. Lean: the raw values of cheap sensors.
What a table cannot do: move everything 5 cm to the side. The origin always stays. For that we add an arrow. A2 part 1 puts both into one larger table.`,
  );
  await H.fig(s, G + 'A0_topic3_many_jobs.gif', 'Animation: four matrices work on a small house: stretch, mirror, turn, lean', {
    key: 'Look at the two columns, and you **see** what the machine does.',
  });
  D.deeper(s, 'A0.G1', 'Linear maps, determinant');

  s = D.slide(
    'Title only',
    'How to calculate it: two times red, one time green',
    null,
    `CALCULATE (4 min)
Two ways, the same result. The first shows why, the second is how people write it.
WAY 1, with columns: the arrow (2, 1) is "2 times red and 1 time green". The machine keeps this recipe. Only red and green are new.
WAY 2, with rows: first row times arrow gives the first number: 0.8 x 2 + (-0.6) x 1 = 1.0. Second row: 0.6 x 2 + 0.8 x 1 = 2.0.
Let the class do the table with the columns (2, 0) and (0, 1) with the arrow (3, 1). Result (6, 1). This was question 4 of the test.
A table with 6 columns needs an arrow with 6 numbers. The rule stays the same.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.6);
  D.eq(s, E + 'mv', 0.8, 1.35, { fs: 25, w: 11.7, h: 1.6 });
  [
    ['With columns: see it', ['The arrow (2, 1) means: **2 times red and 1 time green**.', 'The machine keeps this recipe. Only red and green are new.', '2 × (0.8, 0.6) + 1 × (−0.6, 0.8) = (1.0, 2.0)'], X.T],
    ['With rows: write it', ['First row times arrow gives the first number:', '0.8 × 2 + (−0.6) × 1 = **1.0**', 'Second row: 0.6 × 2 + 0.8 × 1 = **2.0**'], X.A],
  ].forEach(([h, t, c], i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 3.15, 5.95, 2.5);
    D.txt(s, h, { x: x + 0.3, y: 3.28, w: 5.4, h: 0.45, fontSize: 20, bold: true, color: c, valign: 'middle' });
    D.txt(s, t.map((q) => ({ t: q })), { x: x + 0.3, y: 3.82, w: 5.4, h: 1.75, fontSize: 17.5, paraSpaceAfter: 7 });
  });
  key(s, 'Both ways give **(1, 2)**. Programs do this for you: in Python with the package NumPy, **R @ v**.', 5.85, 0.75);

  s = D.slide(
    'Text left',
    'The table of a turn holds cosine and sine',
    [
      'Where does [[x|red]] go, if everything turns by an angle [[t|θ]]? To [[x|(cos θ, sin θ)]]. That is A0.2.',
      '[[y|Green]] stands a quarter turn further to the left. It goes to [[y|(−sin θ, cos θ)]].',
      'Write both as columns, and the table is ready. It is called a **rotation matrix**, often with the letter R.',
      'It turns everything and **changes no length**: 0.8² + 0.6² = 1.',
    ],
    `ROTATION MATRIX (3 min)
Do not learn it by heart. Draw red and green, turn them, read off the two columns.
Check at 0 degrees: the table that does nothing. Check at 90 degrees: the "turn" of the last but one slide.
Where is the minus sign? In the green column, at the top. Green moves to the left when everything turns to the left.
In space the table has three columns, red, green and blue. A2 part 1 works with it.`,
  );
  formula(s, 'rot', 5.45, 1.15, 20);
  await H.fig(s, A + 'A0_topic3_table_of_a_turn.png', 'The red and the green arrow before and after a turn by the angle theta; red ends at (cos θ, sin θ), green at (−sin θ, cos θ)', {
    key: 'For 37°: red goes to [[x|(0.8, 0.6)]], green goes to [[y|(−0.6, 0.8)]].',
  });

  s = D.slide(
    'Text left',
    'One point, two sheets of paper',
    [
      'The pencil does not move. We only turn the **axes** on the paper by 37°.',
      'Now the first link lies exactly on the red axis. The same point has other numbers: (29, 12) in place of (16, 27).',
      'Both are right. A camera on the hand, the hand itself and the table all have their **own axes**. The matrix R takes the numbers of the turned paper and gives those of the straight one.',
    ],
    `TWO SHEETS OF PAPER (4 min)
This is the slide that A2 part 1 needs most.
Calculate it: 0.8 x 29 - 0.6 x 12 = 23.2 - 7.2 = 16. 0.6 x 29 + 0.8 x 12 = 17.4 + 9.6 = 27.
Why 29? Along the first link: 20 cm, and the second link adds 15 x cos 53 = 9. Beside it: 15 x sin 53 = 12.
The same table has two readings: it TURNS an arrow by 37 degrees, or it TRANSLATES numbers from turned axes to straight ones. The calculation is the same.
Usual mistake: numbers of the camera used as if they were numbers of the arm. The arm then reaches to a wrong place, without any error message.
Axes that belong to a thing are called a frame.`,
  );
  await H.fig(s, G + 'A0_topic3_two_papers.gif', 'Animation: the axes turn by 37 degrees, the point stays; its numbers change from (16, 27) to (29, 12)', {
    key: 'Numbers are a place only together with **their axes**. Always say which ones.',
  });

  s = D.slide(
    'Text left',
    'Two machines: which one works first?',
    [
      'First turn, then stretch. Or first stretch, then turn. The results are different.',
      'Two walks may be swapped. **Two machines may not.**',
      'You know this from daily life: first socks, then shoes.',
      'In a formula the machine that works first stands **on the right**, next to the arrow: S R v means first R, then S. Multiplying the two tables gives one table that does both jobs.',
    ],
    `ORDER (3 min)
The house is 2 wide and 2 high. "Turn" is a quarter turn to the left, "stretch" makes everything twice as wide.
With numbers for the corner (2, 1): turn gives (-1, 2), then stretch gives (-2, 2). The other way: stretch gives (4, 1), then turn gives (-1, 4).
Show it with a book: turn it a quarter to the left and then tip it towards you. Then the other way around.
Multiplying tables: every column of the right table goes through the left machine.`,
  );
  await H.fig(s, G + 'A0_topic3_order.gif', 'Animation: a house is first turned and then stretched; next to it the same house is first stretched and then turned; the results differ', {
    key: 'Read from right to left: **the machine next to the arrow works first**.',
  });
  D.deeper(s, 'A0.G3', 'Do it again and again');

  s = D.slide(
    'Text left',
    'The way back, and when there is none',
    [
      'The machine turned by 37°. The machine that turns by −37° brings everything back. It is called the **inverse**.',
      'Often we need exactly this: the camera sees the cup, and the arm wants its own numbers.',
      'A machine that **flattens** has no inverse. Two dots have landed on the same place, and the information is lost.',
      'A robot meets this when an arm is stretched out straight.',
    ],
    `THE WAY BACK (2 min)
For a turn the inverse needs no work: swap rows and columns. The table is mirrored at its diagonal.
Flattening: the violet and the orange dot stand above each other, and so do the green and the amber one. After flattening nobody can say which was which.
A stretched arm is such a case: whatever the two motors do, for a moment the hand cannot move further out. A2.8 is about this.
A photo flattens the world, too. This is why one camera alone does not know distances, see C3.1.`,
  );
  await H.fig(s, G + 'A0_topic3_no_way_back.gif', 'Animation: on the left four dots are turned and can be turned back; on the right four dots are flattened to a line and two pairs coincide', {
    key: 'If a machine puts two different arrows on one place, **no machine can undo it**.',
  });
  D.deeper(s, 'A0.G2', 'One, many or no answer');

  pause(
    'A0.3',
    [
      ['A table has the columns (0, 1) and (−1, 0). It works on the arrow (3, 1). What comes out?', '3 times the first column plus 1 time the second one.'],
      ['What does this table do to a picture?', 'Look where red and green go.'],
      ['Write a table that makes everything half as large.', 'Where must red go? Where must green go?'],
    ],
    `PAPER AND PENCIL (2 min)
a: 3 x (0, 1) + 1 x (-1, 0) = (-1, 3).
b: red goes up, green goes to the left: a quarter turn to the left.
c: columns (0.5, 0) and (0, 0.5).`,
  );

  // ═════════════════════════════ A0.4
  D.section('A0.4 Slopes and small steps', 'A0.4');
  opener('A0.4', 'How fast is something changing?', ['A slope says how fast', 'Small steps add up to a way', 'Small steps lead down a hill'], '28 min', `TOPIC A0.4 (1 min)
At school this part is called calculus: derivatives and integrals. We need two ideas from it: how steep is it here, and how much is it all together.`);

  s = D.slide(
    'Text left',
    'Velocity is the slope of the place',
    [
      'Draw where the robot is, for every moment. The steeper this curve, the **faster** the robot.',
      'Take two moments. **Δp** is the change of the place, **Δt** the time in between. Example: 0.1 m in 0.5 s is 0.2 m/s.',
      'This slope is the **velocity** v. If the curve goes down, the robot drives back, and v has a minus.',
      'The **speed** is the size of v, without the sign: −0.2 m/s is a speed of 0.2 m/s.',
    ],
    `VELOCITY (3 min)
Say "delta p" and "delta t". Delta is not a number that is multiplied. It belongs to the letter: "the change of".
Go through the drive: it speeds up for one second, drives 0.2 m/s for three seconds, slows down for one second. It comes 0.8 m far.
VELOCITY AND SPEED: a slope has a sign. From 0.5 m back to 0.4 m in 0.5 s the slope is (0.4 - 0.5) / 0.5 = -0.2 m/s. With its sign, or in space with its direction, engineers call it velocity. The speed is its size, 0.2 m/s. In the drive of the picture the robot only goes forwards, and there the two are the same number.
The curve is level: the slope is zero, the robot stands still.
The quotient of two moments is a mean over the time between them. The next slides make this time shorter.
Trap: a high curve is not a fast robot. At 5 seconds the curve is highest, and the robot stands still.
The robots of this course measure their velocity in exactly this way: from two positions of a wheel.`,
  );
  formula(s, 'slope', 5.55, 1.05, 22);
  await H.fig(s, G + 'A0_topic4_slope.gif', 'Animation: a small robot drives 0.8 metres in five seconds; the slope of its curve of place over time is its velocity', {
    key: 'High is not fast. **Steep is fast.**',
  });

  s = D.slide(
    'Text left',
    'A straight line needs only two numbers',
    [
      'A robot starts at 0.5 m and drives steadily. Every second adds 0.2 m. Its curve is a straight line.',
      '[[s|Start value 0.5:]] here the line begins. [[a|Slope 0.2:]] so much is added for each step of 1 to the right.',
      'Where is it after 4 seconds? 0.5 + 0.2 × 4 = **1.3 m**.',
      'It also works backwards. Measure a few points, draw the line that fits, and read off both numbers.',
    ],
    `A STRAIGHT LINE (3 min)
Many rules of this course have this form: something at the start, plus something for each step.
Your turn: where is the robot after 10 seconds? 0.5 + 0.2 x 10 = 2.5 m. And a line that falls? Its slope is negative.
In many books the line is written y = w x + b. The w is the slope, the b is the start value. Lecture D0 uses these two letters. There a computer looks for both numbers itself, from examples: a pixel in the picture on one side, millimetres on the table on the other.
Two points are enough for a line. More points can lie on one line, too: (0, 1), (1, 3) and (2, 5) do. But every measurement is a little wrong, so usually no line meets all measured points exactly. A0.G6 finds the best one.`,
  );
  await H.fig(s, A + 'A0_topic4_straight_line.png', 'A straight line of place over time: it starts at 0.5 metres and rises by 0.2 metres in every second; after 4 seconds it is at 1.3 metres', {
    key: 'Two numbers: **where it begins, and how much each step adds**.',
  });

  s = D.slide(
    'Text left',
    'Make the step smaller, and the answer settles',
    [
      'How fast is the robot **exactly at 2 seconds**, while it speeds up?',
      'With a step of 1 second we get 0.5 m/s. That is a mean over the whole second, and it is too large.',
      'With 0.1 s we get 0.41, with 0.01 s 0.401. The number settles at **0.4 m/s**.',
      'This limit is called the **derivative**: the slope in one moment.',
    ],
    `SMALLER STEPS (2 min)
The place in this example is 0.1 x t x t metres. At 2 s: 0.4 m. At 3 s: 0.9 m. Step 1 s: (0.9 - 0.4) / 1 = 0.5. At 2.1 s: 0.441 m. (0.441 - 0.4) / 0.1 = 0.41.
We never need the rules for derivatives from school in the main part. The computer takes a small step and divides.
How small? On a real robot the measurement trembles. If the step is very small, you divide the trembling by a very small number, and the speed becomes useless. A3.3 and A2.6 show it.
A0.G8 shows that even in a computer the smallest step is not the best one.`,
  );
  await H.fig(s, G + 'A0_topic4_smaller_step.gif', 'Animation: the line through two points of a curve becomes the slope at one point while the step shrinks from 1 to 0.01 seconds', {
    key: 'A derivative is a quotient with **a very small step**.',
  });
  D.deeper(s, 'A0.G4', 'Gradient and chain rule');

  s = D.slide(
    'Text left',
    'The slope of the velocity has a name, too',
    [
      'When you press the pedal in a car, the velocity changes. How fast it changes is the **acceleration**.',
      'Here the velocity grows by 0.2 m/s in the first second: the acceleration is 0.2 metres per second, each second. We write **0.2 m/s²**.',
      'On a round track a car is accelerated, too, even at constant speed: the **direction** of its velocity changes.',
      'A dot on a letter means “how fast does it change”: **ẋ** is the velocity of x, **ẍ** its acceleration.',
    ],
    `ACCELERATION (2 min)
In a train that drives steadily at 200 km/h you can pour coffee. When it brakes, you cannot. You feel the acceleration, and motors must work for it.
Something that falls speeds up by 9.81 m/s in every second.
The three curves belong to the same drive. Each lower curve is the slope of the one above. Check it together at 0.5 s, at 3 s and at 4.5 s.
Minus 0.2 at the end does not mean that it drives backwards. It means that the velocity becomes smaller.
This drive is straight and forwards. Then velocity and speed are the same number, and one curve is enough. A robot that drives a circle with constant speed has a speed curve with the slope zero, but it is accelerated all the time, towards the middle of the circle. You feel this in a car.
Say "x dot" and "x double dot".`,
  );
  await H.fig(s, A + 'A0_topic4_three_curves.png', 'Three curves of one drive: place, velocity and acceleration over five seconds', {
    key: 'Each curve is **the slope of the one above it**.',
  });

  s = D.slide(
    'Text left',
    'Backwards: add up many small steps',
    [
      'The robot knows its speed in every moment. How far did it come?',
      'In each small piece of time: **speed × time = a small way**. Add all pieces.',
      'Here: 0.05 + 0.10 + 0.10 + 0.05 = **0.3 m**.',
      'With smaller pieces the bars follow a curve better and better. This sum is called the **integral**.',
      'Every simulator works in this way, step after step.',
    ],
    `ADDING UP (4 min)
The way is the area below the speed. Each coloured bar is high as the speed and wide as the time. Its area is the piece of the way with the same colour.
Let the class calculate: 0.3 m/s for 2 s and then 0.1 m/s for 5 s is 0.6 + 0.5 = 1.1 m.
Slope and sum are opposites. The slope takes apart, the sum puts together.
C2 part 1 is built on this one idea: a simulator adds up small steps, a thousand times per second. We do the same in Python in A0.6.`,
  );
  await H.fig(s, G + 'A0_topic4_adding_up.gif', 'Animation: four bars of speed times half a second become four pieces of a way, together 0.3 metres', {
    key: 'Speed × time, again and again. **The small ways add up to the whole way.**',
  });

  s = D.slide(
    'Text left',
    'Small errors add up, too',
    [
      'A sensor tells the robot how fast it turns. It is wrong by only **0.1 degrees per second**.',
      'In one second this is too small to notice. But the robot adds up:',
      '0.1° in each second, for 600 seconds, is **60°**.',
      'After ten minutes the robot has not moved, but it has calculated a turn of 60°.',
      'So everything that is added up needs a look at the world from time to time.',
    ],
    `ERRORS ADD UP (2 min)
The slope of the line in the chart is the error of the sensor. This is slope and sum in one picture.
A sensor for turning is called a gyroscope. A3 part 1 shows how large this error is for real ones, and what helps.
The same happens with your steps in the dark: every step is a little wrong, and the wall comes as a surprise.`,
  );
  H.lines(s, ['0', '2', '4', '6', '8', '10'], [['error', [0, 12, 24, 36, 48, 60], 'a']], 5.7, 1.35, 7.03, 4.4, { xu: 2, xf: '0', lo: 0, hi: 60, unit: 20, xt: 'Time (minutes)', title: 'Error of the angle (degrees)', leg: false });
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, 'A tiny constant error becomes large, **if you add it up long enough**.', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'The slope also says which way is down',
    [
      'You stand on a hill in fog and want to go down to the valley. You feel only the ground below your feet.',
      'It rises to the right? Go left. It falls to the right? Go right. **Always against the slope.**',
      'Steep ground: take a large step. Almost level: take a small one.',
      'With two directions, forward and sideways, the steepest way up is called the **gradient**.',
    ],
    `DOWNHILL (3 min)
The hill is a picture for "how wrong am I". The valley is the best answer. This idea carries a large part of the course: finding the angles of an arm, drawing maps, training neural networks.
In the animation every step is 0.9 times the slope. The steps become smaller by themselves.
SLOPE ZERO: this rule then stops, wherever it is. In a valley that is right. But the top of a hill, a pass between two hills and a level field have the slope zero, too. A0.6 shows an arm that stops at such a place.
There may also be a second, deeper valley behind the next hill. In the fog you cannot know. D0 comes back to this.`,
  );
  await H.fig(s, G + 'A0_topic4_downhill.gif', 'Animation: a ball on a hill moves against the slope in steps that become smaller, once from the right and once from the left', {
    key: 'Slope plus: go back. Slope minus: go on. **Slope zero: stop, and check where you are.**',
  });

  s = D.slide(
    'Text left',
    'The same factor again and again',
    [
      'Hot coffee: its **difference from the room** shrinks by the same **factor** in every minute. If a tenth is lost each time, 0.9 is left:',
      '1, 0.9, 0.81, 0.73 …',
      'We write 0.9ⁿ: n times the factor 0.9. After 7 rounds about one half is left, after 22 rounds one tenth.',
      'The curve falls fast, then slowly, and **never quite reaches zero**. In formulas it is written with the number **e**, about 2.718.',
    ],
    `THE SAME FACTOR (3 min)
More examples: a warm motor, the charge of a small electric store (capacitor), the error of a good controller.
0.9 to the power of 7 is 0.478. 0.9 to the power of 22 is 0.098.
Why e? It is the base for which the slope of the curve is as large as the curve itself. A0.G10 shows it. In the main part it is enough to know: "e to the minus something" is a curve that falls like this one.
e to the power of -1 is 0.37, to the power of -3 0.05. After three times the "usual time" 95% is done.`,
  );
  await H.fig(s, A + 'A0_topic4_same_factor.png', 'Bars that become smaller by the factor 0.9 in every round: half is left after about 7 rounds, one tenth after 22', {
    key: 'The same **factor** each round, not the same amount.',
  });
  D.deeper(s, 'A0.G10', 'Powers, e, logarithms');

  s = D.slide(
    'Text left',
    'A scale where every step is ten times more',
    [
      'How do you draw a millimetre and a metre in one picture? On the usual scale the millimetre disappears.',
      'On a scale in tens every step means **ten times more**: 1, 10, 100, 1,000.',
      'The number of the step is called the **logarithm**: 1,000 is ten times ten times ten, so its logarithm is 3.',
      'Before you read a chart, look at the axis: does a step add, or does it multiply?',
    ],
    `SCALE IN TENS (2 min)
The scale has no zero. From 1 you go to 0.1, 0.01 and so on, and never arrive at zero.
Where it appears: how long a search takes (C5 part 1), the speed of chips (D4), how often something fails (E4).
Trap: on such a scale two bars that look almost equal can differ by a factor of two.
Logarithms also turn multiplying into adding, see A0.G10.`,
  );
  await H.fig(s, A + 'A0_topic4_scale_in_tens.png', 'Two scales from 1 millimetre to 1 metre: the usual one, where small lengths coincide, and a scale in tens, where all are seen', {
    key: 'Same distance on the scale, **same factor** between the numbers.',
  });

  pause(
    'A0.4',
    [
      ['A robot is at 1.00 m, and 0.1 seconds later at 1.05 m. How fast is it?', 'Change of the place divided by the time.'],
      ['It drives 0.3 m/s for 2 seconds and then 0.1 m/s for 5 seconds. How far does it come?', 'Two bars, two small ways.'],
      ['A motor is 40° hotter than the room. In every minute the difference shrinks by one tenth. How large is it after two minutes?', 'What is left after one minute? And after one more?'],
    ],
    `PAPER AND PENCIL (3 min)
a: 0.05 m in 0.1 s = 0.5 m/s.
b: 0.6 m + 0.5 m = 1.1 m.
c: 40 -> 36 -> 32.4 degrees. Not 32: the second tenth is taken from 36.`,
  );

  // ═════════════════════════════ A0.5
  D.section('A0.5 Spread and chance', 'A0.5');
  opener('A0.5', 'How wrong can the answer be?', ['No measurement is exact', 'The error has a size', 'Chances multiply'], '27 min', `TOPIC A0.5 (1 min)
A robot that does not know how wrong it can be is dangerous. The good news: errors can be calculated, too.`);

  s = D.slide(
    'Text left',
    'Two kinds of error: always the same, or every time another',
    [
      'Measure the same thing twelve times. The dots show the results, the green point is the truth.',
      'An [[x|offset]] is an error that is **always the same**. All dots are shifted. Correct it once, and it is gone.',
      'The other kind is **different every time**, and so the dots [[t|spread]]. The next error cannot be predicted. The mean of many readings helps.',
      'Most real sensors have both.',
    ],
    `TWO KINDS OF ERROR (3 min)
Offset: a kitchen scale that shows 20 g when it is empty. Spread: the thermometer that shows 36.4, 36.6, 36.5.
Question: "Your ruler is worn off at the zero end. Which kind of error is that?" An offset.
The important sentence: the mean of a thousand readings does not remove an offset.
Other words that you will meet: bias for the offset, noise for the spread. A3 part 2 uses offset and spread, like here.
In the picture the twelve dots have the same pattern in all four cases. Only the size and the shift change.`,
  );
  await H.fig(s, A + 'A0_topic5_two_errors.png', 'Four targets: small and large spread, without and with offset', {
    key: 'Repeat the measurement: you **see the spread**. The offset you see only with a better instrument.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Mean and median: one wrong number shows the difference',
    [
      'Five times we measure how far to the right the pencil is, in millimetres.',
      '[[a|Mean:]] add all and divide by five. It is 160.',
      '[[s|Median:]] put them in order and take the **middle** one. It is also 160.',
      'Now somebody types 610 for 160. The mean jumps to 250. The median moves by 1 mm.',
      'A sensor sometimes gives such wild values, too. Then the median is safer.',
    ],
    `MEAN AND MEDIAN (4 min)
159 + 163 + 160 + 157 + 161 = 800, divided by 5 = 160. With the mistake: 1,250 / 5 = 250.
In order with the mistake: 157, 159, 161, 163, 610. The middle one is 161.
The mean is also called the average. Lecture D0 uses this word.
When is the mean better? If the errors look like a bell and there are no wild values, it uses all numbers and has the smaller spread. A3.3 compares both on a real kind of signal.
With an even number of values the median is the mean of the two in the middle.`,
  );
  await H.fig(s, G + 'A0_topic5_mean_median.gif', 'Animation: one of five values runs from 160 to 610; the mean follows to 250, the median stays at 161', {
    key: 'One wild value pulls the **mean** away. The **median** hardly notices it.',
  });

  s = D.slide(
    'Text left',
    'The spread gets a number: the standard deviation',
    [
      'How far are the readings from their mean, usually? Four steps:',
      '**1.** Differences from the mean: −1, 3, 0, −3, 1.',
      '**2.** Squares, so that minus and plus do not cancel: 1, 9, 0, 9, 1.',
      '**3.** Their mean: 20 / 5 = 4.',
      '**4.** The root: **2 mm**.',
      'This number is called the **standard deviation**, with the letter [[t|σ]] (sigma).',
    ],
    `STANDARD DEVIATION (4 min)
Let the class do the four steps with 2, 2, 6, 6. Mean 4, squares 4, 4, 4, 4, their mean 4, root 2.
Why squares? Without them the sum of the differences is always zero.
Why the root at the end? To get back from square millimetres to millimetres.
People who estimate the spread from few readings divide by 4 and not by 5 here, one less than the number of readings. Then it is 2.2 mm. A0.G7 shows why. For 30 readings and more the difference hardly matters.
We write 160 ± 2 mm. Always ask what the ± means: one sigma or two?`,
  );
  await H.fig(s, A + 'A0_topic5_distances.png', 'Five readings around the mean 160 with their differences −1, 3, 0, −3 and 1; a band of 2 millimetres on each side', {
    key: 'σ is the **usual distance from the mean**, in the same unit as the readings.',
  });

  s = D.slide(
    'Title only',
    'The same calculation in signs',
    null,
    `READ THE FORMULA (3 min)
Read it from the inside to the outside, as in A0.1. It says the same four steps as the last slide, nothing more.
The large sigma means "add all of them". Below it stands where to start, above it where to stop. i counts the readings: x1 is the first one, x2 the second one.
A program writes it as a loop. We do exactly this in A0.6.
The large and the small sigma are the same Greek letter. The large one is an instruction, the small one is a result.
x with a bar, say "x bar", is the mean.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.75);
  D.eq(s, E + 'sigma', 0.8, 1.35, { fs: 30, w: 11.7, h: 1.75 });
  [
    ['1', 'Difference', '**xᵢ − x̄**\nOne reading minus the mean. The small i says which reading.', X.INK],
    ['2', 'Square', '**( … )²**\nTimes itself. Now all are plus.', X.T],
    ['3', 'Mean of all', '**1/N and Σ**\nΣ means “add all of them”. N is how many there are.', X.A],
    ['4', 'Root', '**√**\nBack to millimetres.', X.S],
  ].forEach(([n, h, t, c], i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 3.3, 2.89, 2.35);
    D.dot(s, x + 0.18, 3.45, 0.52, c, n, { fs: 18 });
    D.txt(s, h, { x: x + 0.84, y: 3.45, w: 2.0, h: 0.52, fontSize: 18.5, bold: true, color: c, valign: 'middle' });
    D.txt(s, t.split('\n').map((q) => ({ t: q })), { x: x + 0.2, y: 4.1, w: 2.55, h: 1.5, fontSize: 16.5, paraSpaceAfter: 5 });
  });
  key(s, 'A long formula is **a list of small steps**. Find the innermost one and begin there.', 5.85, 0.75);
  D.deeper(s, 'A0.G6', 'Least squares');

  s = D.slide(
    'Text left',
    'Many small causes give a bell',
    [
      'One thousand readings, sorted into columns. Most are close to the mean, few are far away. The shape is called a **bell curve** or **normal distribution**.',
      'It often appears where many small causes add up: a little heat, a little play in the gears, a little electric noise.',
      'About **two of three** readings are closer to the mean than one σ. About **95 of 100** are closer than two σ.',
    ],
    `THE BELL (3 min)
These are invented readings from a computer: mean 160 mm, sigma 2 mm. 956 of the 1,000 lie between 156 and 164.
Exact: 68% within one sigma, 95% within two, 99.7% within three.
Use it at once: "How often is a reading 5 mm or more away from 160?" That is 2.5 sigma. It happens about once in 80 readings, half of the time above and half of the time below.
Not everything is a bell. A laser that sometimes hits a pane of glass gives wild values that a bell would never give. Then use the median and do not count on the 95%.`,
  );
  await H.fig(s, G + 'A0_topic5_bell.gif', 'Animation: a thousand readings pile up to a bell around 160 millimetres; 95 of 100 lie within two sigma', {
    key: 'Mean ± 2σ holds **about 95 of 100** readings of a bell.',
    src: 'Own calculation: 1,000 random numbers, mean 160 mm, σ = 2 mm. 956 of them lie within 2σ.',
  });
  D.deeper(s, 'A0.G7', 'How errors travel');

  s = D.slide(
    'Text left',
    'The mean of sixteen readings has a quarter of the spread',
    [
      'Each reading of an angle is usually wrong by 1°. We let the arm stop 200 times: the pencil makes a cloud of dots. Their usual distance from their mean is **6.0 mm**.',
      'Now the arm takes the mean of 16 readings each time. Some errors are plus, some minus, and they cancel in part: **1.5 mm**.',
      'A quarter of the spread needs sixteen readings: the **root** of 16 is 4. This holds if the errors are **independent**: one says nothing about the next.',
    ],
    `SIXTEEN READINGS (3 min)
In signs: sigma divided by the root of N. 6.0 / 4 = 1.5.
How many readings for a tenth of the spread? One hundred.
USUAL DISTANCE: the same four steps as for sigma, with the distances of the dots from their mean: square, mean, root. This is what the exercise calls spread.
The price is time. Sixteen readings take sixteen times as long, and a robot that moves cannot wait. A3 part 2 calculates this.
Condition: the errors must not depend on each other. Sixteen copies of one reading are no better than one. An offset is another matter: the spread still shrinks, but all means stay beside the truth by the same offset.
WHAT WE ASSUME: the errors are random numbers from a bell with sigma 1 degree, for each joint its own. Each joint ends exactly as wrong as the mean of its readings. We do not simulate a sensor or a motor. On a real arm that stands still, the readings change and the pencil does not move.
Look at the shape of the cloud: long in one direction, narrow in the other. The two errors, right and up, belong together. This is called covariance, see A0.G7.
The numbers come from our exercise, experiment 4, always with the same random numbers. In 12 runs with other random numbers we got 5.4 to 6.6 mm, and 1.5 to 1.7 mm with the means.`,
  );
  await H.fig(s, G + 'A0_topic5_sixteen.gif', 'Animation: 200 stops of the pencil as dots; with one reading their spread is 6.0 mm, with the mean of 16 readings 1.5 mm', {
    key: 'The mean of N **independent** readings has the spread **σ / √N**.',
    src: 'Own simulation, exercise A0, experiment 4. Usual distance: root of the mean of the squares.',
  });

  s = D.slide(
    'Text left',
    'Two things must both work: multiply',
    [
      'A **probability** says how often something happens, as a number from 0 (never) to 1 (always).',
      'A robot must see the cup and grip it. Each works 9 times out of 10. How often do **both** work?',
      'Of 100 cups it sees 90. Of these 90 it grips 81. So 0.9 × 0.9 = **0.81**, or 81%.',
      'We used that the two are **independent**: whether it saw the cup well says nothing about the grip.',
    ],
    `CHANCES (3 min)
Every small square is one of 100 attempts. Percent means "of a hundred": 81% are 81 of 100, and 100% are all.
Five steps with 0.9 each: 0.9 x 0.9 x 0.9 x 0.9 x 0.9 = 0.59. A1.3 said the same: a robot with many good steps can still fail often.
What if one of two tries is enough? Then calculate the bad luck: both fail with 0.1 x 0.1 = 0.01. So 99 of 100 succeed. Trying twice helps a lot, again only if the second try does not fail for the same reason.
NOT INDEPENDENT: in poor light the robot sees the cup badly. It then places it a little wrong, and the grip fails more often, too. One cause spoils both steps. Then take the second number only from the cases in which the first step has worked: 0.9 x (how often it grips the cups that it has seen). If it grips only 70% of them, the result is 0.9 x 0.7 = 0.63. This way is always right. If the two are independent, it is the same as 0.9 x 0.9.`,
  );
  await H.fig(s, A + 'A0_topic5_multiply.png', 'One hundred squares: in 81 both steps work, in 18 only one works, in 1 both fail', {
    key: '“This **and** that”: multiply the probabilities, if they are independent.',
  });

  s = D.slide(
    'Text left',
    'Two errors add like the sides of a right angle',
    [
      'The shoulder alone gives an error of 5.5 mm, the elbow alone one of 2.6 mm. And both together?',
      'Not 8.1 mm. The two errors are independent. Often one is large while the other one is small, or they cancel.',
      'Add the **squares** and take the root, like in A0.1. The result is **6.1 mm**.',
      'The small error hardly counts. So repair the largest one first.',
    ],
    `ERRORS ADD IN SQUARES (3 min)
5.48 and 2.62 with more digits: 30.0 + 6.9 = 36.9, root 6.07. On the slide we use the rounded values.
The simulation on the last slides said 6.0 mm. Theory and simulation agree.
What if we repair the elbow completely? 5.5 mm in place of 6.1. What if we halve the error of the shoulder? 2.7 and 2.6 give 3.8 mm.
An offset does not follow this rule. Two offsets add directly.
A3.5 makes such a list for a whole robot. It is called an error budget.`,
  );
  await H.fig(s, A + 'A0_topic5_right_angle.png', 'A triangle with a right angle: sides 5.5 and 2.6 millimetres, long side 6.1 millimetres', {
    key: 'Independent errors: **add the squares, take the root**.',
    src: 'Own calculation for the posture 37°, 53° with a spread of 1° in each joint.',
  });

  pause(
    'A0.5',
    [
      ['Five readings: 4, 5, 5, 6, 30. What are the mean and the median? Which one do you trust more?', 'The median is the middle one, when they stand in order.'],
      ['Four readings: 2, 2, 6, 6. How large is the standard deviation?', 'Four steps: difference, square, mean, root.'],
      ['Nine independent readings, each with a standard deviation of 6 mm. How large is the standard deviation of their mean?', 'The root of 9 is 3.'],
    ],
    `PAPER AND PENCIL (1 min, or homework)
a: mean 50 / 5 = 10, median 5. The 30 looks like a mistake, so the median. But first ask where the 30 comes from.
b: mean 4, differences -2, -2, 2, 2, squares 4, 4, 4, 4, mean 4, root 2.
c: 6 / 3 = 2 mm, because the nine errors are independent. Nine copies of one reading would still have 6 mm.`,
  );

  // ═════════════════════════════ A0.6
  D.section('A0.6 A loop that finds an answer', 'A0.6');
  opener('A0.6', 'How does a computer find an answer?', ['Guess', 'Look', 'Improve'], '35 min', `TOPIC A0.6 (1 min)
Everything from today comes together here: the gap, the angles, the slope. And you write your first lines of Python.`);

  s = D.slide(
    'Text left',
    'The question of a robot often runs backwards',
    [
      '**Forwards:** the angles are given, and we want the point. We have a formula for that.',
      '**Backwards:** the target is given, (10, 20), and we want the angles. Which numbers must the motors get?',
      'For this small arm there is a formula. For many other arms, and for most questions of this course, there is none.',
      'So the computer does what you would do: **guess, look, improve**.',
    ],
    `BACKWARDS (2 min)
Ask: "How would you do it with your own hand in the dark, on the other side of a door, looking for the light switch?" Try, feel, correct.
Other backward questions: which path leads to the goal? Where must I be, if I see this picture? Which numbers inside a neural network give the right answers?
A2.3 shows the formula for this arm, and what is done for arms without one.`,
  );
  await H.fig(s, A + 'A0_topic6_backwards.png', 'Left: angles given, point asked. Right: point (10, 20) given, two angles asked', {
    key: 'Forwards: **one calculation**. Backwards: **a search**.',
  });

  s = D.slide(
    'Text left',
    'Try a little: which small turn helps?',
    [
      'Start with a guess: shoulder 0°, elbow 90°. The pencil is 11.18 cm from the target.',
      'Turn the shoulder by **one degree more**, then by **one degree less**, and calculate the gap each time. Do the same with the elbow.',
      'Half of the difference is the [[a|slope]]: how many centimetres the gap changes for each degree. Minus means that more turning helps.',
    ],
    `FOUR TRIES (2 min)
Shoulder: (10.79 - 11.57) / 2 = -0.39. Elbow: (10.95 - 11.42) / 2 = -0.23 with more digits.
Nothing moves while the computer tries. It only calculates. This is why it can try thousands of times.
Compare with A0.4: standing on a hill in fog. The height of the hill is the gap. The two directions are the two angles. The computer feels the ground with four small steps.
Both slopes are negative, so both joints turn to the left. The shoulder helps more, so it turns more.`,
  );
  await H.fig(s, A + 'A0_topic6_four_tries.png', 'The arm at the first guess and a table with four tries: one degree more or less at the shoulder and at the elbow', {
    key: 'The formula forwards is enough. **No formula backwards is needed.**',
  });

  s = D.slide(
    'Title only',
    'One round of the loop, with numbers',
    null,
    `ONE ROUND (2 min)
Do the shoulder together, and let the class do the elbow alone.
Why minus? The slope says in which direction the gap grows. We want the other direction. Here both slopes are negative, and minus minus is plus: both joints turn to the left.
Why times the gap? Far from the target we may take large steps. Close to it we must be careful.
Why times a step? The slope alone does not know how far to go. We choose this number, here 3.
The program does not round. It keeps about 16 digits and rounds only what it prints. This matters: whoever rounds the angles to whole degrees in every round gets stuck at 22 and 102 degrees, 1.7 mm from the target.
The pencil is then at (14.1, 18.5). The gaps of the next rounds are 1.91, 0.88 and 0.42 cm.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 0.95);
  D.eq(s, E + 'improve', 0.8, 1.35, { fs: 24, w: 11.7, h: 0.95 });
  D.table(
    s,
    [
      ['', 'Shoulder', 'Elbow'],
      ['Angle now', '0°', '90°'],
      ['Slope, from the four tries', '−0.3902', '−0.2341'],
      ['Step × gap × slope', '3 × 11.18 × (−0.3902) = −13.09°', '3 × 11.18 × (−0.2341) = −7.85°'],
      ['New angle', '0 − (−13.09) = **13.09°**', '90 − (−7.85) = **97.85°**'],
    ],
    { x: 0.6, y: 2.5, w: 12.13, colW: [3.73, 4.2, 4.2], fs: 18, rowH: 0.54 },
  );
  D.txt(s, '**Minus:** against the slope. **Times the gap:** far away a large turn, close to the target a small one. **Times the step:** a number that you choose, here 3.', { x: 0.6, y: 5.32, w: 12.13, h: 0.62, fontSize: 16.5, valign: 'middle' });
  key(s, 'The gap falls from 11.18 to **4.37 cm**. Then the same again, from the new angles. The program keeps all digits.', 6.02, 0.68);

  s = D.slide(
    'Text left',
    'How far should one step go?',
    [
      'The **step size** is the number that **you** choose. Three arms look for the same target, with 0.3, 3 and 15:',
      '[[s|Small, 0.3:]] slow. Still 1.2 mm away after 100 rounds.',
      '[[k|Middle, 3:]] closer than 1 mm after **9 rounds**.',
      '[[x|Very large, 15:]] the arm jumps over the target, again and again. After 100 rounds it has not arrived.',
    ],
    `STEP SIZE (4 min)
The loop turns both joints in every round. It does not check whether the new gap is really smaller. With step size 15 the first gaps are 11.2, 17.1, 8.9, 5.8 and 6.7 cm.
We tried 395 step sizes from 0.3 to 20, with up to 400 rounds each. All up to 11.45 arrived, from 11.5 to 15.75 none did. Above that some arrive by luck, because a jump happens to end at the target: 15.8 after 80 rounds, 16.5 after 10. A0.G9 calculates the limit. Step size 0.3 needs 112 rounds.
With 15 we calculated 3,000 rounds. After some time the gap goes to and fro between 9.2 and 11.9 cm. This holds for this start. From shoulder -90, elbow 150 degrees the same step size arrives after 8 rounds.
In machine learning the step size is called the learning rate. D0 uses the same picture. Our round is one improvement. In D0 a round (epoch) is over when every example was used once, and it can hold many improvements.
On a real robot the calculation comes first. Then the path to the new angles is checked: people, things in the way, limits of the joints and of the speed. Only then the arm moves.`,
  );
  await H.fig(s, G + 'A0_topic6_three_steps.gif', 'Animation: three arms look for the same target with a small, a middle and a very large step; below the gap over the rounds', {
    key: 'Too small wastes time. **Too large jumps over the target.**',
    src: 'Own calculation, exercise A0, experiment 5. Start: shoulder 0°, elbow 90°.',
  });
  D.deeper(s, 'A0.G9', 'When does it arrive?');

  s = D.slide(
    'Text left',
    'When the loop does not arrive',
    [
      '**The target is too far away.** After 100 rounds the arm is nearly straight, and 4.1 cm are left. Less than 39.05 − 35 = 4.05 cm is not possible.',
      '**No turn of a single joint helps.** The arm is straight, and the target is at the elbow. The shoulder makes the gap larger, the elbow leaves it the same. Both slopes are zero, and the loop stays 15 cm away.',
      'So a program must **check at the end** how large the gap still is.',
    ],
    `STUCK (3 min)
Left: the target (30, 25) is 39.05 cm away (root of 30² + 25²), the arm is 35 cm long. So at least 4.05 cm are left, with the shoulder at 39.8 and the elbow at 0 degrees. Our loop is at 38.4 and 3.2 degrees when it stops, with 4.06 cm. It stops only because 100 rounds are over.
Right: the target is (20, 0), the arm lies at 0 and 0 degrees with the pencil at (35, 0). A turn of the shoulder by 1 degree, to either side, makes the gap 15.007 cm. A turn of the elbow moves the pencil on a circle around the target: still 15.000 cm.
Only both joints together help: shoulder -0.4 and elbow 1 degree give 14.9987 cm. Our loop tries one joint at a time and cannot see this. Start with the elbow at 1 degree, and it arrives after 86 rounds.
Remedies that people use: start from several guesses, or shake the first guess a little.
A loop that has stopped has not always found the answer. This holds for path planning, maps and neural networks, too.`,
  );
  await H.fig(s, A + 'A0_topic6_stuck.png', 'Left the arm is nearly straight and points to a target that is too far away; right the arm is straight: the shoulder makes the gap larger, the elbow leaves it the same', {
    key: '“The loop has stopped” does not mean **“the answer is right”**.',
    src: 'Own calculation, exercise A0, experiment 6.',
  });

  s = D.slide(
    'Text left',
    'Python: write a line, press Enter, read the answer',
    [
      '**Python** is a language for telling a computer what to do. It is free: python.org.',
      'Open the program **IDLE**. It shows **>>>** and waits.',
      'The star means “times”. Write 0.8 with a point.',
      'Sine and cosine lie in a drawer called **math**. Take them out first, with **import**.',
    ],
    `FIRST LINES (3 min)
Do it live, and let everybody with a computer type along.
IDLE comes with Python on Windows and on the Mac. On Linux it can be a package of its own (idle or python3-tk). Without IDLE: open a terminal and type python3, on Windows py.
0.5000000000000001 and not 0.5: a computer keeps about 16 digits, and the last one can be wrong. A0.G8 explains it. It does no harm.
Mistakes cost nothing here. The worst that happens is a red message.
Everything in this lecture works with Python alone, without any package.`,
  );
  D.code(s, program('1_shell.txt'), 5.7, 1.35, 7.03, 3.3, 19);
  D.card(s, 5.7, 4.85, 7.03, 1.75);
  D.txt(s, [{ t: 'After **>>>** stands what you type. The line below is the answer.' }, { t: 'A computer keeps about 16 digits. The last one can be wrong.' }], { x: 5.95, y: 4.95, w: 6.55, h: 1.25, fontSize: 17.5, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `${D.cite('python_idle')}; ${D.cite('python_float')}`, 5.95, 6.27, 6.5);
  D.deeper(s, 'A0.G8', 'Numbers in a computer');

  s = D.slide(
    'Text left',
    'A name for a number: variables',
    [
      'A **variable** is a name for a value. The name **link** now stands for 20.',
      'The sign **=** does not ask a question. It means: **calculate the right side, then give the result this name**.',
            'What follows a **#** is a note for people. Python skips it.',
      '**print** shows a value on the screen.',
    ],
    `VARIABLES (3 min)
From here on we write lines into a file and run all of them together: in IDLE File > New File, write, Run > Run Module (F5).
Good names are half of the work: "link" and "gap" say more than "a" and "b".
Units: Python does not know them. Write them into the note behind the #.
The test "are they equal?" has two signs: ==.
Numbers with a point (16.0) and without (25) are two kinds. In this lecture the difference does not matter.`,
  );
  D.code(s, program('2_names.py'), 5.7, 1.35, 7.03, 3.75, 16);
  D.card(s, 5.7, 5.3, 7.03, 1.3);
  D.txt(s, 'Read **=** from right to left: “link + 5, and call the result link again”. At school this would be wrong. Here it is an instruction.', { x: 5.95, y: 5.3, w: 6.55, h: 1.3, fontSize: 17.5, valign: 'middle' });

  s = D.slide(
    'Text left',
    'If: the program decides',
    [
      'Is the pencil close enough? A program can test it.',
      '**if** asks a question that is true or false. The lines below it run only if it is true. **else** is for the other case.',
      'Two things are often forgotten: the **colon** at the end, and the **space** in front of the next line.',
      'Four blanks show which lines belong together.',
    ],
    `IF (2 min)
Signs for questions: < smaller, > larger, <= smaller or equal, == equal.
Question: "What does the program print if the gap is 0.05?" good enough. "And with exactly 0.1?" go on, because 0.1 is not smaller than 0.1.
The rule of the small robot in A1 is an if: closer than half a metre, then turn, else drive on.
IDLE sets the four blanks for you when you press Enter after a colon.`,
  );
  D.code(s, program('3_if.py'), 5.7, 1.35, 7.03, 3.3, 17);
  D.card(s, 5.7, 4.85, 7.03, 1.75);
  D.txt(s, [{ t: 'Here the gap is 0.4, so the screen shows **go on**.' }, { t: 'The small robot of A1 has the same rule: if something is closer than half a metre, turn. Else drive on.' }], { x: 5.95, y: 4.85, w: 6.55, h: 1.75, fontSize: 17.5, valign: 'middle', paraSpaceAfter: 6 });

  s = D.slide(
    'Text left',
    'A list and a loop: the computer repeats, you do not',
    [
      'A **list** holds several values, in square brackets.',
      '**for v in speeds:** takes one value after the other, calls it v, and runs the lines with the space in front. This is a **loop**.',
      'The program adds up the small ways from A0.4. The orange line shows where Python is, the boxes show what it remembers.',
      'Short form: **way += v * 0.5** means the same as **way = way + v * 0.5**.',
    ],
    `LIST AND LOOP (4 min)
Play computer: one student is Python and reads line after line, one holds a paper with "v", one a paper with "way".
Predict before you run: what is way after the second round? 0.15.
round(way, 2) rounds to two digits after the point. The screen shows 0.3 and not 0.30: a number does not keep zeros at its end. Here the result is 0.3 without round, too. Often it is not, see A0.G8.
range(101) gives the numbers 0, 1, 2 ... up to 100, one in each round. The 101 is never in it. We use it on the slide after next.
After the last value Python goes on below the loop.
You will also see: for x, y in zip(a, b). It goes through two lists side by side, one pair in each round.
A loop with four rounds saves little. A robot runs the same loop a thousand times per second.`,
  );
  await H.fig(s, G + 'A0_topic6_loop_runs.gif', 'Animation: a Python program with a list and a loop runs line by line; the boxes show the values of v and way, at the end the screen shows 0.3', {
    key: 'A loop does the same lines **again and again, with new values**.',
  });

  s = D.slide(
    'Text left',
    'A function: write it once, use it often',
    [
      'A **function** is a small machine of your own. **def** gives it a name, **return** gives the result back.',
      'This one is the arm from A0.2: two angles in, one point out.',
      '**radians** changes degrees to radians.',
      'Test it with cases that you can check on paper. In one of them the shoulder must be **turned**.',
    ],
    `FUNCTIONS (3 min)
Compare line by line with the slide "Two links are two walks": first the walk of the first link, then the walk of the second link is added.
The program writes q1 + q2 in both lines of the second link. Whoever writes only q2 makes the usual mistake.
WHY TWO TESTS: with the shoulder at 0 degrees q2 and q1 + q2 are the same number. The first test gives (20, 15) even with the mistake. The second one finds it: (15, 20) is right, the wrong formula gives (0, 5).
x, y = pencil(...) takes the two results apart and gives each one a name. round is there because the computer has 15.000000000000002.
More test values: (0, 0) gives (35, 0). (90, 0) gives (0, 35), with a tiny number in place of 0.
In the exercise you write this function in the file my_pencil.py. There it also gets the two lengths: my_pencil(q1, q2, l1, l2).
In your own programs do not name a file math.py. Then Python finds your file and not the drawer.`,
  );
  D.code(s, program('5_function.py'), 5.7, 1.35, 7.03, 4.2, 15.5);
  D.card(s, 5.7, 5.72, 7.03, 0.9);
  D.txt(s, 'First the walk along the first link. Then **x = x + …** adds the walk along the second one.', { x: 5.95, y: 5.72, w: 6.55, h: 0.9, fontSize: 17.5, valign: 'middle' });

  s = D.slide(
    'Text left',
    'An error message is a letter with an address',
    [
      'Every program has mistakes at first. Python tells you where.',
      '**Read the last line first.** It says what is wrong: the name “lnik” does not exist.',
      '**Then the line number.** Line 2. Newer versions of Python also mark the place with **^^^^**.',
      'Is a sign missing? Look also **one line above**.',
          ],
    `ERROR MESSAGES (2 min)
Three messages that beginners meet most:
SyntaxError: a sign is missing, often a colon, a bracket or a quotation mark. IndentationError: the blanks at the beginning do not fit. NameError: a name is spelled wrong, or used before it got a value.
The most dangerous mistakes give no message at all: q2 in place of q1 + q2 runs without a complaint, and the pencil is 9.5 cm beside. Only a test with a known answer finds these, and in this test the shoulder must be turned.
Still lost? Copy the last line of the message into a search engine. Do not copy passwords or private data or an AI helper together with it.
The slide shows Python 3.11 or newer. Older versions print the same without the line with ^^^^. Some versions also make a suggestion at the end of the last line.`,
  );
  D.code(s, `link = 20\nprint(lnik * 0.8)`, 5.7, 1.35, 7.03, 1.15, 17);
  D.code(s, `Traceback (most recent call last):\n  File "first.py", line 2, in <module>\n    print(lnik * 0.8)\n          ^^^^\nNameError: name 'lnik' is not defined`, 5.7, 2.7, 7.03, 2.2, 15);
  D.card(s, 5.7, 5.1, 7.03, 1.5);
  D.txt(s, [{ t: 'Programs with an **error message** are the lucky case.' }, { t: 'A wrong formula gives a wrong number, without any message. **Test with a case that you know.**' }], { x: 5.95, y: 5.1, w: 6.55, h: 1.5, fontSize: 17.5, valign: 'middle', paraSpaceAfter: 5 });

  s = D.slide(
    'Title only',
    'The whole loop in Python: guess, look, improve',
    null,
    `THE WHOLE LOOP (3 min)
Every line uses something from today. Go through the numbers on the right.
gap: the formula from A0.2 and the length from A0.1. hypot(a, b) is the root of a squared plus b squared.
range(101): the first look and at most 100 improvements. In round 100 it looks once more and leaves. A loop that searches needs a limit, otherwise it may run for ever.
The program prints 11.18, 4.37, 1.91, 0.88 ... and stops in round 9 with the angles 22.2 and 102.2 degrees.
Two files belong to this lecture: this one is in source/A0/programs/7_whole_loop.py, the larger one is the exercise.
Do not type it now. Read it, and find the lines that you could explain to somebody.`,
  );
  D.code(s, program('7_whole_loop.py'), 0.6, 1.3, 7.9, 5.35, 14);
  [
    ['1', 'Forwards', 'How far is the pencil from the target?', X.INK, 1.3],
    ['2', 'First guess', 'Any allowed angles.', X.T, 2.4],
    ['3', 'Look', 'Close enough, or 100 rounds? Then leave.', X.S, 3.35],
    ['4', 'Try', 'One degree more, one less.', AMB, 4.42],
    ['5', 'Improve', 'Turn against the slope.', X.A, 5.5],
  ].forEach(([n, h, t, c, y]) => {
    D.dot(s, 8.75, y + 0.05, 0.5, c, n, { fs: 17 });
    D.txt(s, h, { x: 9.42, y, w: 3.3, h: 0.34, fontSize: 18, bold: true, color: c, valign: 'middle' });
    D.txt(s, t, { x: 9.42, y: y + 0.35, w: 3.3, h: 0.72, fontSize: 15.5 });
  });

  s = D.slide(
    'Title only',
    'The same loop comes back in the whole course',
    null,
    `THE LOOP COMES BACK (1 min)
This is why the lecture ends with this loop and not with another formula.
In every row: a few or very many numbers are turned a little, something becomes smaller, and somebody has chosen the step.
A large neural network turns billions of numbers. It cannot try each one alone. D0 shows how all slopes are calculated at once.
A6 looks at another loop: not a computer that looks for a number, but a robot that corrects itself while it moves.`,
  );
  D.table(
    s,
    [
      ['Lecture', 'What is turned a little?', 'What becomes smaller?'],
      ['**A2 part 1**, arms', 'the angles of the joints', 'gap between hand and target'],
      ['**A3 part 2**, measuring', 'the numbers that correct a sensor', 'gap to a better instrument'],
      ['**C3 part 2**, where am I?', 'all places where the robot was', 'gap to the measurements'],
      ['**D0**, how machines learn', 'the numbers inside a network', 'gap to the correct answer'],
      ['**C7**, the best movement', 'the points of a movement', 'its cost, for example time'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 4.4, 3.73], fs: 18, rowH: 0.68 },
  );
  key(s, 'Guess, look, improve. **The lectures differ in how they find the slopes.**');

  pause(
    'A0.6',
    [
      ['total = 0, then for n in [1, 2, 3]: total = total + n. How large is total at the end?', 'Play computer: write down n and total for every round.'],
      ['Python complains about this line: if gap < 0.1. What is missing?', 'It is a very small sign.'],
      ['The loop runs, but the gap becomes larger from round to round. What do you change first?', 'Think of the three arms with three steps.'],
    ],
    `PAPER AND PENCIL (1 min, or homework)
a: 1, 3, 6. The answer is 6.
b: the colon at the end.
c: make the step smaller. If that does not help, look for a wrong sign: maybe the joints turn with the slope and not against it.`,
  );

  // ═════════════════════════════ EXERCISE
  D.section('Exercise and wrap-up', '');

  s = D.slide(
    'Text left',
    'This week: where will the pencil stop?',
    [
      'The arm from this lecture waits in your browser. You need only **Python 3.8** or newer.',
      '**Guess first,** because the first run starts by itself: shoulder 0°, elbow 90°, links of 20 and 15 cm. At which point does the pencil stop?',
      'Open the file **start.py** in IDLE and press F5. The control panel opens in your browser.',
      'For every other run choose an experiment, choose your answer, press Run.',
      'Was your guess wrong? **Explain why.** Then you know which slide to read again.',
    ],
    `EXERCISE (1 min)
Folder: webots_exercises/A0_pencil_arm. The README has all steps. Webots is not needed, and nothing is installed or downloaded.
The first run starts by itself as soon as the program runs. So everybody writes down a point before start.py is opened. Do not tell the result. It is x = 20, y = 15.
With a terminal: python3 start.py, on Windows py start.py.
If the page does not open by itself, copy the address behind "Control panel:" into the browser. The page works only on this computer, and no data leave it.
To end the program: Ctrl+C in the terminal, or close the window IDLE Shell. Closing only the page in the browser does not end it.
Not collected, not graded.
Time: about 60 minutes, with experiment 7.`,
  );
  await H.fig(s, A + 'A0_exercise_panel_predict.png', 'The control panel with experiment 1: three possible points, an answer is chosen, the button Run waits', {
  });

  s = D.slide(
    'Text right',
    'Click on the paper before you press Run',
    [
      'The page shows the arm from above. One square is 5 cm.',
      '**Experiments 1, 2, 3 and 7:** click where you expect the pencil. Then press Run. The page tells you how far your guess was from the pencil.',
      '**Experiments 4, 5 and 6:** choose an answer. In 5 and 6 the curve of the gap appears below the paper.',
      'Below you find sliders for your own values and a table with all your runs.',
      'The program is short. You can read all of it, and change it: **pencil_arm.py**.',
    ],
    `THE PAGE (1 min)
The picture shows a run with own values: shoulder 90 degrees, elbow -45 degrees. This posture is in no experiment, so it gives no answer away. The violet cross is a guess for experiment 1.
Is it a good guess? Do not say it.
A click marks a place on the table. It stays there when the axes turn in experiment 2. Two numbers that you type count along the coloured axes, and in experiment 2 along the turned ones. A click is exact to about 1 mm. For experiment 3 look at the distance from the expected point, which the program gives in millimetres.
The buttons of the experiments always use the values of the delivered exercise. Run with these values uses the sliders.
Sliders are enough for experiments 1 to 6. Experiment 7 needs two short lines of Python.`,
  );
  await D.fit(s, A + 'A0_exercise_panel_paper.png', 0.6, 1.3, 7.05, 5.4, 'The card The paper: the arm after a run with own angles, the axes, and a violet cross for the guess at (25, 24)');

  s = D.slide(
    'Title only',
    'Seven experiments: what do you expect?',
    null,
    `PREDICT (1 min)
Collect predictions by a show of hands. Do NOT show the next slide before the experiments are done.
The buttons of the panel set everything. If you change the program pencil_arm.py by hand, set all other values back before each experiment. As delivered: ANGLES = (0, 90), AXES = 0, MISTAKE = (0, 0), TREMBLE = 0.0, READINGS = 1, TRIES = 1, SEARCH = False, TARGET = (10, 20), STEP = 3.0, WALK = "ours".
1: ANGLES = (37, 53).
2: ANGLES = (37, 53), AXES = 37.
3: ANGLES = (37, 53) with MISTAKE = (1, 0), then with MISTAKE = (0, 1). Then the stretched arm: ANGLES = (37, 0) with MISTAKE = (1, 0).
4: ANGLES = (37, 53), TREMBLE = 1.0, TRIES = 200. Then also READINGS = 16.
5: SEARCH = True with STEP = 0.3, 3.0 and 15.0. The start is (0, 90).
6: SEARCH = True, STEP = 3.0, TARGET = (30, 25). Then TARGET = (20, 0) with ANGLES = (0, 0).
7: ANGLES = (37, 53), WALK = "mine", SEARCH = False.
Hints, only if asked: 1 in which direction does the second link point? 4 what does the root of 16 say?`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Your guess'],
      ['**1**', 'Shoulder 37°, elbow 53°', 'Where does the pencil stop?'],
      ['**2**', 'The same, but the axes are turned by 37°', 'Which numbers does the point have now?'],
      ['**3**', 'One joint turns 1° too far', 'Shoulder or elbow: which is worse?'],
      ['**4**', 'Readings with errors, 200 stops', 'How much does a mean of 16 help?'],
      ['**5**', 'The loop searches, with step size 0.3, 3 and 15', 'What does a very large step size do?'],
      ['**6**', 'A target 39 cm away; one on the line of the straight arm', 'Does the loop arrive?'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [0.85, 6.0, 5.28], fs: 18, rowH: 0.545 },
  );
  D.txt(s, '**7**\u2003Then you write the function yourself. Two short additions are missing. Which ones?', { x: 0.75, y: 5.25, w: 11.9, h: 0.5, fontSize: 18, valign: 'middle' });
  key(s, 'The control panel has the same numbers. **Write down your guesses now.**', 5.9, 0.75);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (first 5 minutes of the next lesson)
Own runs of the program. The calculation is the same on every computer.
1: exact values 15.97 and 27.04.
2: the point stays, the numbers change. See "One point, two sheets of paper".
3: 5.5 mm, 2.6 mm. With a stretched arm 1 degree in the shoulder gives 6.1 mm, because the pencil is 35 cm away.
4: spread, the usual distance of the 200 dots from their mean. In 12 runs with other random numbers 5.4 to 6.6 mm and 1.5 to 1.7 mm.
5: small 1.2 mm after 100 rounds, middle 0.9 mm after 9 rounds, very large 9.2 cm after 100 rounds. Each run stops at 1 mm or after 100 rounds.
6: 40.6 mm short of the target after 100 rounds, 40.5 mm is the smallest possible gap; 150 mm.
7: as delivered the function stops at the elbow, 15 cm from the pencil. With q2 in place of q1 + q2 it is 9.5 cm. Two of the six checks use links of 12 and 9 cm. They find a function with the number 15 in place of l2.`,
  );
  D.table(
    s,
    [
      ['No.', 'Result', 'Why'],
      ['**1**', 'x = 16.0, y = 27.0 cm', 'the second link points at 37° + 53°'],
      ['**2**', 'x = 29.0, y = 12.0 cm', 'same point, other axes'],
      ['**3**', '5.5 mm, 2.6 mm; stretched 6.1 mm', 'shoulder, elbow: distance times angle'],
      ['**4**', 'spread 6.0 mm, with means of 16: 1.5 mm', 'independent errors, and the root of 16 is 4'],
      ['**5**', '1.2 mm left; 9 rounds; 9.2 cm left', 'too slow; arrived; jumps over the target'],
      ['**6**', '4.1 cm left; 15 cm left', 'too far; no single joint helps'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [0.85, 5.6, 5.68], fs: 18, rowH: 0.545 },
  );
  D.txt(s, '**7**\u2003As delivered it is 15 cm from the pencil: the second walk is missing. It is done when all six checks are right.', { x: 0.75, y: 5.25, w: 11.9, h: 0.5, fontSize: 18, valign: 'middle' });
  key(s, 'Which of your guesses was wrong? **Go back to that slide first.**', 5.9, 0.7);
  src(s, 'Own runs of the exercise A0_pencil_arm. Number 4 with random numbers from a fixed start.', 0.6, 6.66);

  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (1 min)
Let six students read one sentence each, and let them add an example.`,
  );
  H.takeaway(
    s,
    [
      ['A0.1', 'A walk is an arrow. The error is **there minus here**.', X.INK],
      ['A0.2', 'Cosine goes right, sine goes up. Angles **add up along the arm**.', X.T],
      ['A0.3', 'A matrix moves every arrow. Its columns say **where red and green go**.', 'D93B2B'],
      ['A0.4', 'A slope says how fast. **Small steps add up**, and so do small errors.', X.A],
      ['A0.5', 'An offset stays. The spread of a mean of **independent** readings shrinks with the **root of their number**.', AMB],
      ['A0.6', '**Guess, look, improve.** Choose the step, and check the end.', X.S],
    ],
    0.78,
    0.89,
  );

  const QUIZ = 'CHECK YOURSELF (for reading, or as homework)\nTry it alone with pencil and paper. The answers are on a slide after the questions.';
  H.quiz(
    [
      {
        notes: QUIZ,
        name: 'places, angles, tables',
        ask: [
          'The shoulder stands at 90°, the elbow also at 90°. Where is the pencil (links 20 and 15 cm), and how far is it from the shoulder?',
          'Why does the second link point at 37° + 53° and not at 53°?',
          'The same point has the numbers (16, 27) and (29, 12). Which ones are right?',
          'What do the two columns of a matrix tell you?',
        ],
      },
      {
        notes: QUIZ,
        name: 'change, chance, programs',
        ask: [
          'The curve of a robot’s place is high and level. How fast is the robot?',
          'The mean of the readings is 40, the median is 20. What do you suspect?',
          'A sensor always shows 3 mm too much. Does the mean of 100 readings help?',
          'The search loop jumps to and fro over the target. What do you change?',
        ],
      },
    ],
    [
      'At (−15, 20), 25 cm away.',
      'The elbow is mounted on the first link and turns with it.',
      'Both. They belong to different axes.',
      'Where the arrows (1, 0) and (0, 1) go.',
      'It stands still. The slope is zero.',
      'A few very large values, maybe wrong ones. Look at them.',
      'No. An offset stays. Correct it once.',
      'The size of the step: make it smaller.',
    ],
    `ANSWERS with the way to them (for reading, or as homework)
1: first link straight up: (0, 20). The second link points at 180 degrees: (-15, 0). Sum (-15, 20). 225 + 400 = 625, root 25.
2: turn your own shoulder with a bent elbow, and the lower arm changes its direction.
3: see "One point, two sheets of paper". A number needs its axes.
4: the first column is the new red arrow, the second one the new green arrow.
5: high means far from the start. The slope is the velocity, and here it is zero.
6: one or more wild values pull the mean up. The median hardly notices them.
7: every reading has the same 3 mm, and so has the mean.
8: smaller step size. In our example all step sizes from 0.3 to 11.45 arrived, some of them only after more than 100 rounds. Between 11.5 and 15.75 none arrived within 400 rounds.`,
  );

  s = D.slide(
    'Title only',
    'Paper and pencil: the answers',
    null,
    `ANSWERS TO THE SMALL TASKS (for reading at home)
The way to each answer stands in the notes of the slide with the tasks.`,
  );
  D.table(
    s,
    [
      ['Topic', 'a', 'b', 'c'],
      ['**A0.1**', '(−4, 12)', 'between 12 and 13: 12.6 cm', '60 cm'],
      ['**A0.2**', '(15, 20)', 'shoulder 90°, elbow 0°: (0, 35)', '7 cm'],
      ['**A0.3**', '(−1, 3)', 'a quarter turn to the left', 'columns (0.5, 0) and (0, 0.5)'],
      ['**A0.4**', '0.5 m/s', '0.6 + 0.5 = 1.1 m', '32.4°'],
      ['**A0.5**', 'mean 10, median 5', '2', '2 mm'],
      ['**A0.6**', '6', 'the colon at the end', 'make the step smaller'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.4, 3.0, 4.13, 3.6], fs: 17.5, rowH: 0.62 },
  );
  key(s, 'More to practise: the free school book **Precalculus** and the films of **3Blue1Brown**. Both are in the sources.', 6.02, 0.72);

  D.terms(
    [
      ['Vector', 'A walk or a place, written with one number for each axis: (4, 3).', 'A0.1'],
      ['Origin', 'The point where counting starts: (0, 0). In our arm it is the shoulder.', 'A0.1'],
      ['Error, gap', 'Error: the arrow from here to there, where I want to be minus where I am. Gap: its length.', 'A0.1'],
      ['Cosine, sine', 'How much of an arrow of length 1 goes to the right (cosine) and up (sine).', 'A0.2'],
      ['Tangent, atan2', 'Tangent: up divided by right. atan2 takes both numbers and gives the angle.', 'A0.2'],
      ['Radian', 'The angle whose piece of the rim is as long as the radius. About 57.3°.', 'A0.2'],
      ['Matrix', 'A table of numbers that moves every arrow in the same way. Its columns say where the axes go.', 'A0.3'],
      ['Rotation matrix', 'The matrix of a turn. It holds cosine and sine and changes no length.', 'A0.3'],
      ['Inverse', 'The machine that undoes another one. A machine that flattens has none.', 'A0.3'],
      ['Derivative', 'The slope in one moment: how fast something changes. Written with a dot: ẋ.', 'A0.4'],
      ['Acceleration', 'How fast the velocity (speed with its direction) changes, in m/s².', 'A0.4'],
      ['Integral', 'The sum of very many small pieces, for example speed times time.', 'A0.4'],
      ['Gradient', 'The slopes in all directions together. It points up the steepest way.', 'A0.4'],
      ['Logarithm', 'How often you multiply by ten (or by e) to reach a number. For 1,000 it is 3.', 'A0.4'],
      ['Offset', 'An error that is always the same. A mean does not remove it.', 'A0.5'],
      ['Mean, median', 'Mean: sum divided by the number. Median: the one in the middle.', 'A0.5'],
      ['Standard deviation σ', 'The usual distance of the readings from their mean.', 'A0.5'],
      ['Normal distribution', 'The bell curve. About 95 of 100 values lie within 2σ of the mean.', 'A0.5'],
      ['Independent', 'One result says nothing about the other one. Then the chance of both is the product.', 'A0.5'],
      ['Variable', 'A name for a value in a program.', 'A0.6'],
      ['Loop', 'Lines of a program that run again and again.', 'A0.6'],
      ['Function', 'A part of a program with a name. Values go in, a result comes out.', 'A0.6'],
      ['Step size', 'How far one improvement goes. Too small: slow. Too large: it jumps over the target and may never arrive.', 'A0.6'],
      ['Link, joint', 'Link: a stiff part of an arm. Joint: the place where it turns.', 'Opening'],
    ],
    `WORDS (for looking up)
Every word is explained at the place where it appears first. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Facts', ids: ['nasa_mco', ['bipm_si', 'Units and prefixes. Free'], ['miller_words', 'Sine, matrix, radian']] },
      { head: 'Python', ids: ['python_math', 'python_idle', 'python_float', ['python_tutorial', 'For people who know another programming language']] },
      { head: 'To practise, free', ids: ['abramson2021', ['sanderson2016', 'Short films with moving arrows and squares'], ['boyd2018', 'Free file from the authors'], ['deisenroth2020', 'Free file from the authors. Harder']] },
      { head: 'Go deeper', ids: ['trefethen1997', 'penrose1955', 'goldberg1991', 'nocedal2006', 'jcgm100-2008', 'buss2009'] },
      { head: 'Own work', lines: ['All pictures, animations, simulations and programs: made for this course. Rendered with MuJoCo and drawn with cairo and Matplotlib.', 'Numbers: scripts A0_numbers.py and A0_deep_numbers.py, and runs of the exercise.'] },
    ],
    `SOURCES
Each web page was opened on 26 or 27 December 2026; the date is in the list of the book. Books and papers were checked in the Crossref database.`,
  );

  // ═════════════════════════════ GO DEEPER
  await require('./A0_deck_go_deeper.js')(H, { formula, key, E });

  await D.save(path.join(__dirname, '../decks/A0_How_Do_You_Calculate_with_a_Robot.pptx'));
})();
