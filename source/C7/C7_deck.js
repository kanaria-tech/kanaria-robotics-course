// Lecture C7 "Which movement is the best?", one deck.   node C7/C7_deck.js   ->  decks/C7_Which_Movement_Is_the_Best.pptx
// Order: opening, C7.1 to C7.6, exercise, wrap-up, Go deeper (C7.G1 to C7.G11).
// Numbers: C7/C7_numbers.py, C7/C7_numbers_deeper.py and C7/C7_webots_experiments.py. Pictures: see README.md in this folder.
const H = require('../lib/head.js')('C7', 'Which movement is the best?', 0, 'C7_title_picture.jpg');
const { D, X, A, G, tb, md, fa, src, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const RED = 'CB372B';
const P = (n) => A + 'C7_' + n + '.png';
const M = (n) => G + 'C7_' + n + '.gif';
const OWN = 'Own calculation, programs in source/C7.';
const RUNS = 'Own runs in Webots, 100 bowls for each case.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (mm|cm|m|s|ms|m\/s|m\/s²|points|numbers|bowls|of \d)(?![A-Za-z])/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
const _slide = D.slide,
  _deep = D.deep,
  _txt = D.txt;
D.slide = (layout, title, body, notes) => _slide(layout, title, nb(body), notes);
D.deep = (id, layout, title, body, notes) => _deep(id, layout, title, nb(body), notes);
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
const choices = (s, list, y = 2.6, h = 0.95, step = 1.1, x = 0.6, w = 12.13) =>
  list.forEach((t, i) => {
    D.card(s, x, y + i * step, w, h);
    D.dot(s, x + 0.25, y + i * step + (h - 0.6) / 2, 0.6, X.A, 'ABC'[i], { fs: 20 });
    D.txt(s, t, { x: x + 1.15, y: y + i * step, w: w - 1.4, h, fontSize: 19, valign: 'middle' });
  });

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Which movement is the best?',
    ['Introduction to Robotics, lecture C7'],
    `WELCOME (2 min)
The picture shows the whole lecture: a robot waiter with a full bowl of soup, many ways that it could take, and one that it has chosen, drawn only for the next moments.
First question to the class: "You carry a full bowl through a busy café. What do you pay attention to?" Collect: do not spill, do not touch anybody, do not let the guest wait, look where the others go. A robot gets the same wishes. Today we see how a machine turns them into a movement, and what it does when the world does not keep to the plan.
What is needed from before: speed and acceleration (A0), moving on wheels (B1), finding a way on a map (C5). Everything else is explained when it comes.

MINUTES
The minutes stand in the notes of each slide. Together they are about 165 minutes: three and a half lessons of 50 minutes, or four with time for questions.
Lesson 1: opening, C7.1, beginning of C7.2.
Lesson 2: rest of C7.2, C7.3.
Lesson 3: C7.4 and the first half of C7.5.
Lesson 4: rest of C7.5, C7.6, exercise and end.
The exercise is homework or a laboratory lesson. The slide with its results opens the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, C7.G1 to C7.G11) are for readers who want formulas and special cases. The main slides never need them.

90 MINUTES
Opening 6. C7.1 without "Two prices on a straight way". C7.2 only: motor and floor, stopping, the soup swings, the model. C7.3 only: a list of numbers, nudge, round after round, another valley. C7.4 complete without the map and the history. C7.5 only: promise, slippery floor, a plan needs time, plan B. C7.6 only: comparison and the table of methods.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud.
C7.1 and C7.2 say what is wanted and what is possible. C7.3 finds one good movement. C7.4 and C7.5 are the heart of the lecture: planning while the robot moves, and noticing that a plan is no longer good. C7.6 asks whether all this is needed.`,
  );
  H.roadmap(
    s,
    [
      ['C7.1', 'What does “best” mean, and who decides it?', 'Prices, wishes and limits', '23 min', X.INK],
      ['C7.2', 'What can the machine really do?', 'Motors, floor, soup, and a small model', '24 min', X.A],
      ['C7.3', 'How does a computer find a whole movement?', 'Fifty numbers that are improved together', '24 min', X.T],
      ['C7.4', 'Why plan again and again?', 'Plan a short piece, drive the first step', '24 min', X.S],
      ['C7.5', 'How does it notice that the plan is no longer good?', 'Promises, surprises, late plans, plan B', '25 min', RED],
      ['C7.6', 'When is a simple controller enough?', 'A fair comparison, and a table for choosing', '17 min', AMB],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: a full bowl, a guest, and a colleague who does not look',
    [
      'A robot waiter brings soup from the kitchen **around the counter** to a guest.',
      'The bowl is very full. If the soup tilts by more than **15°**, it runs over.',
      'A colleague rolls a trolley across the way and does not look.',
      'Somebody may have spilled water on the floor.',
    ],
    `THE JOB (2 min)
This café runs through the whole lecture, and it is also the exercise. The room is 8 m long and 5 m wide. The robot is a round machine on two wheels, 50 cm wide, like the ones of lecture B1.
The way is about 7 m long. The end of the counter hides nothing from the robot: it knows the map, its own place, and it is told where the trolley is. So we do not talk about seeing today (that is C3). We talk about moving.
The 15 degrees are our own number for a very full bowl: the water line is about 27 mm below the edge of a bowl that is 20 cm wide.
Let the class say what a good waiter would do. Keep the answers for the next topic.`,
  );
  await H.fig(s, P('opening_job'), 'The café from above: the waiter with the soup in the kitchen, the counter, the guest behind it, tables, and a trolley that rolls down across the way', {
    key: 'We know the map. **Which movement is a good one?**',
  });

  s = D.slide(
    'Text left',
    'The robot could move in a million ways',
    [
      'The picture shows **60 ways**. Each one brings the soup to the guest and touches nothing.',
      'On each of them the robot could also drive slowly, quickly, or first slowly and then quickly.',
      'So the number of possible movements has no end.',
      'Which one is good? And who says so?',
    ],
    `A MILLION WAYS (1 min)
The 60 ways come from a small program that bends one good way at random and keeps the bends that touch nothing.
Remind the class of two words from lecture C5: a path is only the line on the floor. A movement is the line together with the time: where is the robot at every moment? One path belongs to many movements.
Lecture C5 (part 2) makes a finished way smooth and quick. Today path and speed are found together, and this happens again and again while the robot drives.`,
  );
  await H.fig(s, P('opening_many'), 'Sixty thin lines in different colours lead from the kitchen around the counter to the guest', {
    key: 'A **path** is a line. A **movement** also has a time for each place.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Watch it think while it drives',
    [
      'The [[t|violet dots]] are the plan at this moment: where the robot wants to be during the next **2.5 seconds**.',
      'It drives only the first tenth of a second of it. Then it makes a **new plan**.',
      'It is told where the trolley is, but not what the trolley will do.',
      'Nobody wrote “go behind the trolley” into the program.',
    ],
    `WATCH IT (2 min)
Let the animation run twice. The first time look at the robot, the second time only at the violet dots.
Ask: "When does the plan change?" It changes when the trolley comes near the place where the robot wants to be.
Do not explain more now. By the end of C7.4 the students can explain every part of it.
The film comes from our small program without a simulator. The same program drives the robot in Webots in the exercise.`,
  );
  await H.fig(s, M('opening_run'), 'Animation: the waiter drives around the counter, a row of violet dots shows its plan; the trolley crosses, and the plan bends', {
    key: 'About **100 plans** on one trip. **Where do they come from?**',
  });

  D.courseMap(
    'C7',
    `COURSE MAP (1 min)
C7 stands after finding a way (C5) and deciding (C6). C5 found a way through a room that stands still. C6 chose between a few movements that somebody had written down. Today the machine makes up its own movement.
The same idea is used in many lectures: driving beside people (B1), walking (B1 part 2), whole-body motion (B4), planning with a learned model (D3 part 2).
Lecture A6 explains when a controller settles down. Lecture C8 asks what to do when the robot does not know its place. Lecture E3 speaks about the last line of defence: what stops the machine if the plan is wrong.`,
  );

  // ═════════════════════════════ C7.1
  D.section('C7.1  What does “best” mean?', 'C7.1');
  s = opener(
    'C7.1',
    'What does “best” mean, and who decides it?',
    ['Three people look at the same movement and disagree. A machine needs one number.'],
    'About 23 minutes',
    `TOPIC C7.1 (1 min)
The three sliders show three wishes. Nobody can have all of them completely. The quickest way spills, the safest way lets the soup get cold.
In this topic wishes become prices, and prices become one number: points. Few points are good. Lecture C6 (part 2) used the same idea for choosing between thirty drives.`,
  );
  await D.fit(s, P('topic1_opener'), 7.5, 0.95, 5.3, 5.5, 'Three sliders: the guest wants quick, the cook wants gentle, the owner wants that nothing is touched');

  s = D.slide(
    'Text left',
    'Predict first: which of these three movements is the best?',
    ['Three waiters, three movements. **One dot is half a second.** Where the dots lie far apart, the robot is quick.', '**A** needs 8 seconds.', '**B** needs 10 seconds.', '**C** needs 17 seconds.', 'Choose one, and write down **why**.'],
    `PREDICT (2 min)
Ask for hands: A, B or C? Then ask for the reasons, not for the winner.
Usually someone asks: "Does A spill?" That is the right question. In A the soup tilts by 20 degrees, so it runs over. In B it is 10 degrees, in C only 3. Do not say it before somebody asks.
The point is: the picture alone cannot decide. The answer depends on what we want.
The three movements were found by the program of this lecture with three different price lists. The trolley stays away.`,
  );
  await H.fig(s, P('topic1_three_movements'), 'Three movements around the counter: A and B close to its end, C in a wide bend; dots show the place every half second', {
    key: 'The picture is not enough. **What else must you know?**',
  });

  s = D.slide(
    'Title only',
    'Ask three people, get three answers',
    null,
    `THREE PEOPLE (2 min)
Let three students play the three people, one sentence each. Then ask: "Who is right?" All of them are.
A machine cannot argue. Somebody has to decide before it starts how much one second is worth against one degree of tilt. This decision belongs to people, not to the program. In a company it is a decision about the product.
Lecture E3 asks the harder version of this question: what may never be weighed against time?`,
  );
  cards(
    s,
    [
      ['The guest', ['“I am hungry. **Be quick.**”', 'Best is A: 8 seconds.'], AMB],
      ['The cook', ['“Half of it is on the tray! **Be gentle.**”', 'Best is C: the soup tilts by only 3°. In A it is 20°.'], X.A],
      ['The owner', ['“**Touch nothing**, and give people room.”', 'Best is C: it keeps 15 cm from the counter. A keeps 9 cm.'], X.S],
    ],
    1.4,
    3.2,
    { f2: 20 },
  );
  key(s, 'All three are right. **“Best” means nothing before somebody has decided what counts, and how much.**', 4.9, 1.1, 20);
  src(s, OWN);

  s = D.slide(
    'Title only',
    'The answer is a price list',
    null,
    `THE PRICE LIST (3 min)
Read the first line with an example: at the beginning the robot has about 7 m to go. So the first second costs about 7 points. Near the guest a second costs almost nothing. This makes the robot hurry at the beginning.
Second line: we call the acceleration "push" in this lecture, in metres per second squared. 1 m/s² means: after one second the robot is 1 m/s faster. Push squared means push times push: a push of 2 costs four times as much as a push of 1. So the program prefers several small pushes to one large one. Braking and the push to the side in a bend count as pushes, too.
Third line: a gap of 30 cm is 10 cm too small: 10 x 0.1 x 0.1 = 0.1 points per second. A gap of 10 cm costs 0.9.
The numbers 1, 3.5 and 10 are our decision. The other parts, metres and squares, are also our decision.
These are the three prices that the students can change. The program has some more lines that they cannot change: 0.01 x (change of the turning)², 200 x (speed above 1.5 m/s or below 0)², a lot for more push than the assumed grip gives, and 500 x (missing metres)² for a gap under 10 cm (C7.3). At a gap of 5 cm the last one alone costs 500 x 0.05 x 0.05 = 1.25 points per second. The tilt of the soup has no line: the program never calculates it.
In books this list is called the cost function. When more points are better, people call it reward (lecture D2).`,
  );
  D.table(
    s,
    [
      ['What costs points', 'Price for each second', 'Who asked for it'],
      ['**Waiting**', '**1** × metres still to go', 'the guest'],
      ['**Pushing:** speed up, brake, bend', '**3.5** × push × push', 'the cook'],
      ['**Being close:** a gap under 40 cm', '**10** × missing metres × missing metres', 'the owner'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.6, 4.9, 2.63], fs: 20, rowH: [0.65, 0.85, 0.85, 0.85] },
  );
  key(s, 'The program adds up all points of a movement. **Best means: fewest points.** The list is called the **cost function**.', 4.95, 1.0, 20);
  D.txt(s, '**Push** is our short word for acceleration: 1 m/s² makes the robot faster by 1 m/s in every second.', { x: 0.85, y: 6.05, w: 11.6, h: 0.5, fontSize: 16, color: X.G, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Count the points: B wins',
    null,
    `COUNT (2 min)
Calculate one line together: A has 22.2 points for waiting. Its pushes, squared and added up over the time, give 5.33. Times 3.5 that is 18.7. Together 40.9.
B waits longer (29.4), but its pushes cost only 3.5 x 2.31 = 8.1.
C is very gentle, 3.5 x 0.83 = 2.9 points for the pushes, but the guest waits: 48.5 points.
The points for being close are left out, so that the sums stay short. They are small here. The sums are taken at the beginning of each tenth of a second. The planner of C7.3 adds up at the end of each tenth. Then each sum is 0.7 points smaller, and B is still the best.
Someone may ask why the time of 8 s does not give 8 points. The price of a second depends on the metres still to go.`,
  );
  D.table(
    s,
    [
      ['Movement', 'Waiting', 'Pushing', 'Together'],
      ['**A**   8 s', '1 × 22.2 = 22.2', '3.5 × 5.33 = 18.7', '40.9'],
      ['**B**   10 s', '1 × 29.4 = 29.4', '3.5 × 2.31 = 8.1', '**37.5**'],
      ['**C**   17 s', '1 × 48.5 = 48.5', '3.5 × 0.83 = 2.9', '51.4'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.6, 3.4, 3.7, 2.43], fs: 20, rowH: [0.65, 0.85, 0.85, 0.85] },
  );
  key(s, 'A is quick, but it pushes hard. C is gentle, but the guest waits. **For this price list B is the best of the three.**', 4.95, 1.0, 20);
  src(s, OWN + ' The points for being close are small and left out.');

  s = D.slide(
    'Title only',
    'Another price list, another winner',
    null,
    `ANOTHER LIST (2 min)
Only the price of pushing changes. The three movements stay the same.
Price 1: A wins with 22.2 + 1 x 5.33 = 27.5. Price 20: C wins with 48.5 + 20 x 0.83 = 65.1.
Ask: "Which price would you choose for a robot that carries closed bottles?" A small one. "For hot soup beside children?" A high one, and then a limit, see the slide after the next one.
The points of two different lists must not be compared with each other. A with 27.5 points for dry bread is not "better" than B with 37.5 points for soup. Only movements under the same list can be compared.`,
  );
  D.table(
    s,
    [
      ['Price of pushing', 'A   8 s', 'B   10 s', 'C   17 s'],
      ['**1**: dry bread', '**27.5**', '31.7', '49.3'],
      ['**3.5**: soup, as delivered', '40.9', '**37.5**', '51.4'],
      ['**20**: soup for a photo', '128.8', '75.5', '**65.1**'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.3, 2.61, 2.61, 2.61], fs: 20, rowH: [0.65, 0.85, 0.85, 0.85] },
  );
  key(s, 'The movements did not change, only the list. **Who writes the prices decides which movement is “best”.**', 4.95, 1.0, 20);
  src(s, OWN);

  s = D.slide(
    'Text left',
    'You cannot be quickest and gentlest',
    [
      'Each point is the movement that our program finds for one price of pushing.',
      'To the left: quick, but the soup tilts. To the right: gentle, but slow.',
      'No point of the curve wins on both sides. This price only chooses **a place on the curve**.',
      'Our list with price 3.5 stays under 15° with some room.',
    ],
    `THE CURVE (2 min)
Point at the left end: 7 seconds and 21 degrees. The right end: 23 seconds and 2 degrees.
From 10 to 9 seconds the tilt grows from 10 to 15 degrees. From 23 to 17 seconds it grows by only one degree. So there is a region where a little patience helps a lot, and a region where more patience helps almost nothing.
A curve like this is the best way to talk to the person who decides. Do not ask "which price do you want?". Ask "which point do you want?".
A line of such points is called a Pareto front if nothing better exists: then one wish can get better only if another one gets worse. Our curve comes from changing one price, so it is only an estimate. With other settings (4 points per metre at the end of the plan, look ahead 1.5 s) our program found 8.6 s with 10.5 degrees. This lies below the curve. So a curve is a good basis for talking, and not a proof that nothing better is possible.`,
  );
  await H.fig(s, P('topic1_curve'), 'Curve: time until the soup is served against the largest tilt; it falls from 21 degrees at 7 seconds to 2 degrees at 23 seconds; above 15 degrees the soup runs over', {
    key: 'Show people **the curve**, and let them choose a point. Prices alone tell them nothing.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A wish has a price, a limit has none',
    [
      '**Wish:** “stay away from the counter”. A smaller gap costs more, but it is possible.',
      '**Limit:** “do not touch the counter”. No price makes it good. Such a movement is not allowed.',
      'Lecture C5 used the words **expensive** and **not allowed** for the same two things.',
      'Limits can come from people, or from the machine and the floor.',
    ],
    `WISH AND LIMIT (2 min)
This is the most important difference of the topic. A price can always be outvoted. If waiting is expensive enough, the program will accept any gap, also a gap of zero.
Test the class: "Do not drive over a foot." Limit. "Do not disturb a conversation." Wish. "Keep the soup in the bowl." Ask for reasons, both are possible. Our program has not even a price for the tilt. It has only a price for strong pushes, and strong pushes tilt the soup. That is why the soup can run over when this price is too small.
A limit has another problem: sometimes no movement at all keeps all limits. Then the program must say "no plan" (C7.5).
In books: wish = cost or soft constraint, limit = hard constraint.`,
  );
  await H.fig(s, P('topic1_wish_limit'), 'Left: points rise smoothly when the gap to the counter gets smaller. Right: a wall, on one side not allowed, on the other allowed', {
    key: 'A price can be outvoted by another price. **What must never happen needs a limit.**',
  });
  D.deeper(s, 'C7.G1', 'Cost and limits');

  s = D.slide(
    'Title only',
    'Predict first: somebody forgets the price of waiting',
    null,
    `PREDICT (1 min)
The price list has a mistake: the price of waiting is 0. The prices of pushing and of being close are as before.
Let the class discuss for half a minute. Many say "it will be very slow". That is close, but the program is stricter than that.`,
  );
  D.table(
    s,
    [
      ['Waiting', 'Pushing', 'Being close'],
      ['**0** × metres still to go', '3.5 × push × push', '10 × missing metres × missing metres'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 3.6, 4.63], fs: 19, rowH: [0.6, 0.8] },
  );
  choices(s, ['It drives as before, because it knows where the guest is', 'It drives very slowly', 'It does not drive at all'], 3.1, 0.85, 1.0);
  key(s, 'What does the robot do, and how many points does its plan cost?', 6.1, 0.6, 18);

  s = D.slide(
    'Text left',
    'The program obeys the list, not your thoughts',
    [
      'Standing still costs **0 points**. No movement can be cheaper.',
      'So the best plan is to stay in the kitchen for ever.',
      'The program made no mistake. The list did.',
      'Lecture D2 shows the same with learning robots: they find what brings points, also when nobody meant it.',
    ],
    `TO THE LETTER (2 min)
Answer: C. The plan has 0 points, and the robot does not move by one millimetre.
Our second test: a price of being close that is ten times higher (100 instead of 10). The way around the counter gets wider, the gap grows from 11 to 33 cm, and the soup comes 0.8 s later. A price that is a little wrong gives a movement that is a little strange. A missing price gives a movement that makes no sense.
Therefore: after every change of the list, look at the movement, not at the points.
Lecture D2 (part 1) has more examples of rewards that were obeyed to the letter.`,
  );
  await H.fig(s, P('topic1_stays'), 'The robot stands in the kitchen; its plan costs 0 points; the guest has no soup after one hour', {
    key: 'Few points mean: it fits **the list**. Does the list fit **you**?',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'With two prices on a straight way, you can calculate the best',
    [
      'Drive 4 m straight on, from rest to rest. Every second costs **1 point**, and pushing costs 1 × push × push.',
      'Quicker means: less waiting, more pushing. The sum has a **lowest place**.',
      'For our numbers it lies at [[p|4.9 s]].',
      'If pushing costs 16 times as much, the best time only doubles.',
    ],
    `ON PAPER (4 min)
The formula in words: take 36, times the price of pushing c, divided by the price of a second w, times the distance squared, and then the fourth root. With c = 1, w = 1, d = 4 m: 36 x 16 = 576. The fourth root of 576 is 4.9, because 4.9 x 4.9 = 24 and 24 x 24 = 576.
The fourth root means: take the square root twice.
The fourth root also says: a price that is a little wrong does not matter much. 16 times the price gives only 2 times the time.
In this small example every second costs the same, no matter how far it still is. On the real way the price of a second depends on the metres still to go. Then there is no short formula, and the computer has to search (C7.3).
Table for those who want to check the curve: 3 s: 10.1 points, 4 s: 7.0, 4.9 s: 6.5, 6 s: 6.9, 8 s: 8.4.
Where the formula comes from: C7.G1.`,
  );
  await H.fig(s, P('topic1_valley'), 'Points against the time for 4 m: waiting rises as a line, pushing falls steeply, their sum has its lowest place at 4.9 seconds');
  H.formula(s, 'C7_eq_straight', '[[p|T]]: best time.  [[a|c]]: price of pushing, 1.  [[p|w]]: price of a second, 1.  d: distance, 4 m', 5.7, 5.45, 7.03, 1.1, { fs: 24, split: 3.5, size: 14 });

  // ═════════════════════════════ C7.2
  D.section('C7.2  What the machine can do', 'C7.2');
  s = opener(
    'C7.2',
    'What can the machine really do?',
    ['A line on a map is patient. Motors, wheels, floor and soup are not.'],
    'About 24 minutes',
    `TOPIC C7.2 (1 min)
The bowl in the picture stands on a robot that pushes to the right. The soup climbs up at the back.
Everything in this topic answers one question: how strongly may the robot push, and who sets the limit: the motor, the floor or the soup?`,
  );
  await D.fit(s, P('topic2_opener'), 7.5, 0.95, 5.3, 5.5, 'A bowl whose soup is tilted, and an arrow for the push to the right');

  s = D.slide(
    'Text left',
    'One line, three movements',
    [
      'All three robots drive **the same 4 m**. One dot is half a second.',
      '[[s|8 s, even speed:]] its first dot would need a jump from 0 to 0.5 m/s. No motor can do that.',
      '[[t|4.9 s:]] it speeds up and brakes gently.',
      '[[a|4 s:]] full push in the first half, full brake in the second, up to 2 m/s.',
    ],
    `SAME LINE (2 min)
Let the class find the impossible one. The even dots look the most harmless, but the robot stands still before. If it drives at an even speed, it has to be quick from the first moment.
To change the speed one needs a push, and a push needs time. A speed that jumps would need an infinitely strong push.
In practice an even speed is good for the middle part, with a gentle start and end. Lecture A2 (part 2) calls this the speed trapezoid. Lecture C5 (part 2) adds it to a finished path.
The last dots of the 4.9 s lie closer together, because the last piece is shorter than half a second. For the 4 s nobody has limited the top speed; the next slide does.
The violet movement is the best one from the slide before: strongest push at the beginning, 1.0 m/s², highest speed 1.22 m/s in the middle.`,
  );
  await H.fig(s, P('topic2_same_line'), 'Three rows of dots on the same line: evenly spaced, gently growing gaps, and strongly growing gaps', {
    key: 'A path can look perfect, and still **no machine can drive it at this speed**.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The quickest movement is always at some limit',
    [
      'Our motors push with at most **2 m/s²**. In this example only 1 m/s² is allowed, and at most **1.5 m/s**.',
      'The [[a|quickest]] movement: full push, then top speed, then full brake.',
      'At every moment it uses one limit completely. A movement that keeps a reserve can be made quicker.',
      'The [[t|cheapest]] movement needs 0.7 s more and pushes evenly less.',
    ],
    `ALWAYS AT A LIMIT (3 min)
Go through the orange line: 1.5 s full push, 1.2 s at top speed, 1.5 s full brake. Together 4.17 s.
Why is there no quicker one? If at some moment neither the push nor the speed is at its limit, the robot could push a little more there and win time.
Engineers have a name for switching between full push and full brake: bang-bang.
The same is true for an arm that follows a given path: at every moment at least one joint is at its limit (Bobrow, 1985, lecture C5 part 2).
The price of being at the limit: no reserve. If the floor is a little more slippery than thought, or the battery is weak, the movement cannot be kept. C7.5 comes back to this.
The motor limits themselves come from lecture A4: current, heat and voltage.`,
  );
  await H.fig(s, P('topic2_quickest'), 'Speed and push over time: the quickest movement is a trapezoid of 4.2 seconds with push plus one, zero, minus one; the cheapest is a flat curve of 4.9 seconds', {
    key: 'Quickest means **no reserve**.',
    src: OWN + ' Limits: ' + H.cites('bobrow1985'),
  });

  s = D.slide(
    'Text left',
    'The motor turns the wheel, but the floor pushes the robot',
    [
      'The wheel pushes the floor back. The floor pushes the robot forwards.',
      'The floor can give only so much. If the wheel asks for more, it slips.',
      'On a dry floor (grip 0.6) the limit is **5.9 m/s²**, far more than our motor needs.',
      'On a wet, oily floor (grip 0.05) it is **0.5 m/s²**. Now the floor decides.',
    ],
    `THE FLOOR PUSHES (3 min)
A simple test for the class: stand up, and start to walk on ice. The legs are strong enough. The floor is not.
The grip μ (say "mu") is a number that depends on both surfaces. 9.81 m/s² is the pull of the earth, g. 0.6 x 9.81 = 5.9. 0.05 x 9.81 = 0.49.
The mass is missing in the formula: a heavier robot is held better, but it also needs more force. Both cancel out.
0.6 is a usual value for rubber on a dry smooth floor, 0.05 is close to ice. Both are assumptions of our café. Lectures A5 and B1 have more about friction.
Contact is the part of the world that a robot can only use by pushing against it: wheels, feet and fingers all have this limit (lectures B2, B3, B4).`,
  );
  await H.fig(s, P('topic2_floor_pushes'), 'Side view of the robot: the motor turns the wheel, the wheel pushes the floor back, the floor pushes the robot forwards');
  H.formula(s, 'C7_eq_grip', '[[a|a]]: push.  [[k|μ]]: grip.  g = 9.81 m/s²: pull of the earth', 5.7, 5.4, 7.03, 1.05, { fs: 28, split: 3.2, size: 15 });
  D.deeper(s, 'C7.G10', 'Planning through contact');

  s = D.slide(
    'Text left',
    'Braking and bending share one grip',
    [
      'The floor does not care in which direction it pushes. Only the length of the arrow counts.',
      'The orange arrow: a robot brakes with 2 m/s² in a bend that needs 1.2 m/s² to the side. Together **2.3 m/s²**.',
      'On the dry floor the arrow stays inside the circle.',
      'On the slippery floor it is far outside. The robot slides.',
    ],
    `ONE GRIP (2 min)
The two pushes are added like the sides of a rectangle: square root of (2 x 2 + 1.2 x 1.2) = 2.33 m/s².
The push to the side in a bend is speed times turning speed, or speed squared divided by the radius (lecture B1). 1 m/s in a bend with radius 1 m needs 1 m/s² to the side.
What follows for drivers of cars, too: brake before the bend, not in it.
The circle is an idealisation for one wheel. For the whole robot with a high mass, the front and back wheels carry different loads when it brakes (lecture A5).
In our price list the word "push" means the length of this arrow. So the program knows this circle.`,
  );
  await H.fig(s, P('topic2_grip_circle'), 'Two circles with the same orange arrow for braking in a bend: on the dry floor the arrow lies inside the large circle, on the slippery floor far outside the tiny one', {
    key: 'Who brakes hard has less grip left for the bend.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'On the slippery floor, stopping takes four times the distance',
    [
      'The robot drives at **1 m/s** and brakes as strongly as it can.',
      'Dry: the motor is the limit, 2 m/s². It stands after **0.25 m**.',
      'Slippery: the floor is the limit, 0.5 m/s². It needs **1.02 m** and 2 seconds.',
      'Whoever plans must know this distance before the bend, not in it.',
    ],
    `STOPPING (2 min)
Calculate together: 1 x 1 / (2 x 2) = 0.25 m. And 1 x 1 / (2 x 0.49) = 1.02 m.
Twice the speed needs four times the distance, because the speed is squared. The same formula stands in lectures B1, C5 and E3.
Keep the 1.02 m in mind. In C7.4 we choose how far the plan looks ahead. A plan that ends before the robot can stand still is dangerous.`,
  );
  await H.fig(s, P('topic2_stopping'), 'Side view: on the dry floor the robot stands after 0.25 m, on the slippery floor after 1.02 m');
  H.formula(s, 'C7_eq_stop', 's: distance.  v: speed.  [[a|a]]: the strongest push that motor **and** floor can give', 5.7, 4.95, 7.03, 1.3, { fs: 28, split: 2.7, size: 16 });

  s = D.slide(
    'Text left',
    'The soup has a limit, too',
    [
      'When the robot pushes, the surface of the soup tilts.',
      'With a steady push of 1 m/s² it tilts by **5.8°**. The rule of thumb: about 6° for each 1 m/s².',
      'At **15°** our bowl runs over. So a steady push may be at most 2.6 m/s².',
      'That is more than the motor can give. Is the soup safe, then?',
    ],
    `THE SOUP (2 min)
The surface stands at a right angle to what the soup "feels": its weight downwards (9.81) and the push backwards. The tangent of the tilt is push divided by 9.81. For 1: 5.8 degrees. For 2.63: 15 degrees.
The same is true for passengers in a bus: they lean backwards when it starts.
The last question on the slide prepares the next one. The answer is no, because the soup does not take its new position quietly. It swings.`,
  );
  await H.fig(s, P('topic2_bowl'), 'Two bowls: with a push of 1 m/s² the soup tilts by 5.8 degrees, with 2.6 m/s² by 15 degrees, up to the edge', {
    key: 'So far we have looked at a **steady** push. No waiter pushes steadily.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: sudden or slow, does it matter?',
    null,
    `PREDICT (1 min)
Both robots end with the same push of 1 m/s². One of them has it at once, the other one lets it grow for half a second.
If the class is unsure, ask: "Who has carried a full cup up the stairs? What was the dangerous moment?" Usually it is the start and the stop, not the walking.`,
  );
  cards(
    s,
    [
      ['Robot 1', 'The push jumps from 0 to **1 m/s²**.', RED],
      ['Robot 2', 'The push grows from 0 to **1 m/s²** in half a second.', X.OK],
    ],
    1.4,
    1.55,
    { f2: 19 },
  );
  choices(s, ['The soup tilts equally far, because the push is the same', 'With the sudden push it tilts nearly twice as far', 'With the slow push it tilts further, because the push lasts longer'], 3.2, 0.85, 1.0);

  s = D.slide(
    'Text left',
    'The soup swings, and a sudden push nearly doubles the tilt',
    [
      'Soup in a bowl swings like a pendulum, here about **twice per second**.',
      'Sudden push: it swings beyond its new place, up to **10.7°** instead of 5.8°.',
      'A push that grows for one swing, half a second: only **6.0°**.',
      'A sudden push of 1.5 m/s² is enough to spill.',
    ],
    `IT SWINGS (3 min)
Answer: B. The factor is 1.85. So 15 degrees are reached with a sudden push of a little more than 1.4 m/s².
The bowl is 20 cm wide and the soup is 6 cm deep. For such a bowl one calculates 1.9 swings per second. The formula is old, it was needed for the fuel in rockets (NASA, 1966). How quickly the swinging dies out is our own guess.
Why half a second? A push that grows during exactly one swing pushes the soup once at the right and once at the wrong moment. The two effects nearly cancel out. Lecture A2 (part 2) uses the same idea against trembling arms and calls it input shaping.
Robots that carry open liquids are a topic of research. In 2026 a group showed an arm that has to stop in an emergency with an open cylinder of water in its hand, 8 cm wide. When the stop was calculated with a model of the water, the tilt stayed near 5 degrees. When the same kind of stop was calculated without the water, it was between 8 and 27 degrees.
Our planner of today does not know the swinging. It only knows that strong pushes cost points. This is one of the things that its model leaves out.`,
  );
  await H.fig(s, M('topic2_soup_swings'), 'Animation: two bowls; after a sudden push the soup swings up to 10.7 degrees, with a push that grows for half a second it reaches 6 degrees', {
    key: 'Gentle means: **small pushes, and small changes of the push**.',
    src: 'Own calculation. Pendulum: ' + H.cites('abramson1966', 'hynninen2026'),
  });

  s = D.slide(
    'Text left',
    'A model says what happens next',
    [
      'To plan, the program must try movements **without moving**. For that it needs a **model**.',
      'It gets the place, the speed and a push. It gives back place and speed a tenth of a second later.',
      'Speed: 0.80 + 1.0 × 0.1 = **0.90 m/s**.',
      'Place: 1.00 + 0.85 × 0.1 = **1.085 m**. 0.85 is the middle speed.',
      'Used 25 times in a row, it shows 2.5 seconds.',
    ],
    `THE MODEL (3 min)
Calculate both lines on the board. The place uses the speed in the middle of the step: at the beginning 0.80, at the end 0.90, in the middle 0.85.
The model of the exercise has five numbers instead of two: x, y, heading, speed and turning speed. It is seven lines of Python. The function is called move() in planner.py.
Turning works in the same way: the robot turns with 0.40 rad/s and gets a turn of 2.0 rad/s². After 0.1 s it turns with 0.60 rad/s, and its heading has changed by 0.50 x 0.1 = 0.05 rad, about 3 degrees.
A model can also be a large simulator (lecture C2) or a network that has learned from examples (lecture D3, part 2). For planning, all of them do the same job: "if I do this, then that happens."
A word to keep apart: this is not a model in the sense of a small copy to look at. It is a calculation.`,
  );
  await H.fig(s, P('topic2_model'), 'A box called model: in go place 1.00 m, speed 0.80 m/s and a push of 1.0 m/s²; out come place 1.085 m and speed 0.90 m/s after 0.1 seconds', {
    key: 'The model is the place where the machine can **make mistakes without breaking a bowl**.',
  });

  s = D.slide(
    'Title only',
    'What our model leaves out',
    null,
    `LEFT OUT (2 min)
No model is complete. The question is whether the missing parts matter for this job.
The swinging: the planner asks for small pushes. In our runs the soup tilted by up to 13 degrees, although the planner never calculated a tilt.
The floor: the planner assumes one number for the grip everywhere. If it is wrong, the plan promises what the floor cannot keep. This is the main experiment of C7.5.
The motors: we assume that they deliver the push at once. Real motors need some milliseconds, and more with a weak battery (A4).
The trolley: the planner assumes that it goes on rolling as now. People do not do that.
Ask: "Which of the four would you add first?" There is no single right answer. It depends on where the robot works.`,
  );
  H.rows(
    s,
    [
      ['The soup swings', 'The program only knows that strong pushes cost points', X.A],
      ['The floor changes', 'It assumes one number for the grip, everywhere', X.S],
      ['Motors need time', 'It assumes that each push is there at once', AMB],
      ['People change their mind', 'It assumes that the trolley goes on rolling as now', X.T],
    ],
    0.6,
    1.4,
    12.13,
    0.9,
    0.13,
    3.9,
    { f1: 20, f2: 19 },
  );
  key(s, 'Every model leaves something out. **Write down what, because this is where the plan will fail first.**', 5.7, 0.9, 19);

  // ═════════════════════════════ C7.3
  D.section('C7.3  Finding a whole movement', 'C7.3');
  s = opener(
    'C7.3',
    'How does a computer find a whole movement?',
    ['It begins with a poor one and makes it better, many times, all parts at once.'],
    'About 24 minutes',
    `TOPIC C7.3 (1 min)
We have a price list (C7.1) and a model (C7.2). Now the search begins.
The picture: a movement as a row of numbers. To change the movement means to change these numbers. Lecture D0 asked the same question about the numbers inside a neural network: which one should change first?`,
  );
  await D.fit(s, P('topic3_opener'), 7.5, 0.95, 5.3, 5.5, 'A row of orange bars, first upwards, then downwards; one bar is white and an arrow lifts it');

  s = D.slide(
    'Text left',
    'A movement is a list of numbers',
    [
      'Cut the next 2.5 seconds into **25 steps** of a tenth of a second.',
      'Each step gets two numbers: how strongly to [[a|push]] (m/s²), and how strongly to [[t|turn]]: how quickly the turning changes (rad/s²).',
      '25 × 2 = **50 numbers**. They are the whole plan.',
      'Change one number, and you have another movement.',
    ],
    `A LIST (2 min)
The bars in the picture are a real plan of the robot at the start: push first, then less and less, and a short turn at the beginning.
In the exercise the steps that are still to come stand as bars at the top of the 3D view, and they change ten times per second.
"Push" is the acceleration in m/s². "Turn" is the angular acceleration in rad/s², left or right. They become speeds for the two wheels. The places follow from them.
Why not a list of places? That is possible, too, and it has advantages. See C7.G4 (collocation).`,
  );
  await H.fig(s, P('topic3_list'), 'Two rows of 25 bars: the pushes start large and get smaller, the turns go to the left first and then slightly to the right', {
    key: 'To look for a movement now means: **to look for 50 numbers**.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The model turns the list into places, and the price list into points',
    [
      'Start with the place where the robot is now.',
      'Use the model 25 times. That gives **25 places**.',
      'Ask the price list at every place, and add up. At the end, each metre that is left costs 1.5 points (more in C7.4).',
      'One list of numbers goes in, **one number** comes out: its points.',
      'This is called a **simulated movement**. The robot has not moved yet.',
    ],
    `FROM LIST TO POINTS (2 min)
This is the tool for everything that follows. Say it again in one sentence: pushes in, points out.
In the picture: the violet dots are the places after 0.1, 0.2, 0.3 s and so on. After one second the robot is at 1.11 m, after 2.5 seconds at 2.54 m.
An example that everybody can check: the robot stands still. It has 6.85 m to go during the whole plan. Waiting: 25 steps x 0.1 s x 6.85 = 17.1 points. End of the plan: 1.5 x 6.85 = 10.3 points. Together 27.4 points. The next slide begins with this plan.
One such calculation takes about 0.05 milliseconds on our laptop, so 20 of them fit into one millisecond. That is why the program can afford many of them.
The points of a movement depend on all 50 numbers. Nobody can draw this. But we can ask how the points change when one number changes.`,
  );
  await H.fig(s, P('topic3_run'), 'The robot below the counter, violet dots show the places of the plan after each tenth of a second, up to 2.5 seconds', {
    key: '**50 numbers in, one number out.** Which 50 numbers give the fewest points?',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Trying everything is hopeless',
    null,
    `HOPELESS (2 min)
Allow only ten values for each number. For 50 numbers this gives 10 x 10 x 10 ... fifty times: a 1 with 50 zeros.
A computer that tests one billion movements per second needs 10 to the power of 41 seconds. The universe is about 4 x 10 to the power of 17 seconds old.
So the program must do something smarter than trying. There are two ways, and both come now: follow the slope, or throw dice around a guess.`,
  );
  H.big(s, 0.6, 1.4, 3.9, '50 numbers', 'for the next 2.5 seconds', X.A, 1.5);
  H.big(s, 4.72, 1.4, 3.9, '10 values', 'for each number, very rough', X.T, 1.5);
  H.big(s, 8.83, 1.4, 3.9, '10⁵⁰ movements', 'a 1 with fifty zeros', RED, 1.5);
  D.card(s, 0.6, 3.2, 12.13, 1.7);
  D.txt(s, ['A computer that tests **a billion movements per second** would need 10⁴¹ seconds.', 'The universe is about 4 × 10¹⁷ seconds old.'], { x: 0.85, y: 3.25, w: 11.65, h: 1.6, fontSize: 21, valign: 'middle', paraSpaceAfter: 8 });
  key(s, 'So the program does not search everywhere. **It starts with one movement and asks: what makes it a little better?**', 5.15, 1.05, 20);

  s = D.slide(
    'Text left',
    'Nudge one number, and look at the points',
    [
      'The robot stands still, and its plan is 50 zeros. It costs **27.4 points**.',
      'Raise **one** push by 0.01 m/s². Simulate, and count again.',
      'The first push: the points fall by 0.0067. So it is worth pushing there.',
      'The last push: nearly nothing changes. There is no time left for it.',
      'Do this for all numbers. The answers are called **slopes**.',
    ],
    `NUDGE (3 min)
This is the slope of lecture D0: change a number a little and look how the result changes. The bars show the change divided by the nudge: −0.0067 / 0.01 = −0.67 points for each m/s².
This does not mean that a whole push of 1 m/s² saves 0.67. We tried it: it saves 0.32, because the price of a push grows with its square. A slope is true only for small changes. That is why the nudge is small. With a nudge of 0.1 the last bars would even show the wrong sign.
Why is an early push worth more? Whoever is quicker at the beginning is further ahead during the whole rest of the plan. A push in the last tenth of a second moves the robot by a few millimetres only.
With 50 numbers we need 51 simulated movements for all slopes: one as it is, and one for each nudge. There is a much cheaper way: one run forwards and one backwards. See C7.G2.`,
  );
  await H.fig(s, P('topic3_nudge'), 'Bars: change of the points for a little more push at each of the 25 steps; large savings at the beginning, nearly nothing at the end', {
    key: 'Early pushes count most, because **everything after them moves, too**.',
    src: OWN,
  });
  D.deeper(s, 'C7.G2', 'Slopes for two runs');

  s = D.slide(
    'Text left',
    'Change all 50 numbers, and repeat',
    [
      'The slopes say for each number: more or less, and how urgently.',
      'Change all numbers **at the same time**. Simulate again, ask for the slopes again.',
      'Here for the complete way of 9 seconds: 180 numbers.',
      'The rough first guess has [[t|65.0 points]]. After 1 round 54.9, after 8 rounds **38.2**.',
    ],
    `ROUND AFTER ROUND (3 min)
Let the animation run twice. The dashed line is the first guess: always drive in the direction in which the metres become fewer, and turn late. It takes the bend too wide.
Look at how the whole way moves at the same time. The program does not repair one corner after the other.
For the short piece of 2.5 s it is even quicker: from 27.4 to 25.2 points in the first round, 25.1 in the second, and after that nothing changes any more.
This procedure has several names: trajectory optimisation in general. The special method of our program is called iterative LQR. It uses not only the slopes, but also how the slopes themselves change. That is why it needs so few rounds. See C7.G6.`,
  );
  await H.fig(s, M('topic3_improve'), 'Animation: a dashed first guess around the counter; round after round the violet way becomes tighter and smoother, and the points fall from 65 to 38', {
    key: 'Each round improves **the movement as a whole**.',
    src: OWN,
  });
  D.deeper(s, 'C7.G6', 'The method, step by step');

  s = D.slide(
    'Text left',
    'If the whole change is too much, take a part',
    [
      'The slopes are true only **near** the present plan. Far away the world is curved.',
      'So the program tests the whole change first. Are there fewer points? Then it keeps it.',
      'If not, it takes 40% of the change, then 40% of that.',
      'If nothing helps, it stops. **The plan can only get better, never worse.**',
    ],
    `A PART OF IT (2 min)
The same problem as the learning rate in lecture D0: too small is slow, too large jumps over the valley.
Here we can afford to test. One simulated movement is cheap, so the program tries and compares.
This is called a line search. It has a practical advantage: whenever the program is stopped, it holds the best plan so far. That will be important in C7.5, when the time runs out.
The curve in the picture is a drawing.`,
  );
  await H.fig(s, P('topic3_part'), 'Curve of points against the size of the change: nothing changed is the old plan, a part of the change is better, all of it is worse', {
    key: 'It can be stopped after any round, and **it always has a plan in its hand**.',
  });

  s = D.slide(
    'Text left',
    'Another first guess can end in another valley',
    [
      'A table stands in the way. The robot can pass on the left or on the right.',
      'Two first guesses (dashed). The program improves each of them.',
      'Left ends with **13.7 points**, right with **12.0**.',
      'From “left” it does not find “right”. In between lies the table, and there everything is more expensive.',
    ],
    `TWO VALLEYS (2 min)
Known from lecture C5 (part 2): local minimum, the bottom of a valley.
The program is not wrong. But it stops when the last round won less than a thousandth of the points, when even a small part of the change does not help, or after 8 rounds. This is no proof that it has reached the bottom of its valley. The plan of 9 seconds from before has 38.19 points after 8 rounds, 38.11 after 9 and 37.37 after 30. And to reach the better way it would have to go through the table.
The picture shows two plans of 3.5 seconds. The rest of the way is paid with the price at the end.
A solver for such problems reports "success" at the end of both ways. It cannot know that there is a better valley (Kelly 2017 says so clearly in his tutorial).
Some problems have only one valley. There, whoever reaches the bottom has the best answer. These problems are called convex. The quadratic program of C7.G3 is the most important one.`,
  );
  await H.fig(s, P('topic3_two_valleys'), 'A robot in front of a table; an orange way passes on the left with 13.7 points, a violet way on the right with 12.0 points', {
    key: '“Finished” means only: **the search has stopped**. It does not mean “the best”.',
    src: OWN + ' ' + H.cites('kelly2017'),
  });
  D.deeper(s, 'C7.G3', 'When there is one valley');

  s = D.slide(
    'Text left',
    'Three first guesses, and the best one wins',
    [
      'Our robot improves three guesses for every plan:',
      '[[t|The old plan]], without the part that has been driven.',
      '[[s|Down the map]]: always towards fewer metres.',
      '[[a|Brake]], and stand still.',
      'It throws away plans that touch something. Of the rest, the one with the fewest points wins.',
    ],
    `THREE GUESSES (2 min)
The first plan of a trip has no old plan. It starts from the other two guesses.
On 20 trips with the trolley we counted all later plans: 1,972. The old plan won 859 times, the map 666 times, braking 447 times.
Why is braking so often the winner? At the end of the trip, when the robot arrives, and when the trolley is near. All three guesses are improved, so "brake" is only the beginning. It can turn into a movement that waits and then drives.
If all three improved plans touch something, the program also looks at the plans on the way, before each round. If one of them is free, it takes this one. Only if none is free, it brakes (C7.5).
Many more guesses are possible: one for the left and one for the right of every obstacle. Lecture C5 (part 2) used 24 guesses. The more guesses, the more time. This is one of the decisions of the engineer.`,
  );
  await H.fig(s, P('topic3_guesses'), 'Three first guesses from the same place at the end of the counter: the old plan straight on, one down the map around the counter, and a very short one for braking', {
    key: 'The guess decides **which valley** it finds.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'How do the limits get into the search?',
    null,
    `LIMITS (2 min)
Three ways, and our program uses all three.
Cut: the motor can give 2 m/s². If the search asks for 2.7, it gets 2.0. The search has to know this. (Tassa and others showed in 2014 that cutting alone is in general not efficient, and how to do it well. See C7.G6.)
A steep price: closer than 10 cm costs 500 points per second and square metre more. This is easy, but it is still a price. The plan may come a little too close.
In our program the grip of the floor and the top speed are also steep prices.
A check at the end: a finished plan that touches something is thrown away. The program looks at the places after each tenth of a second. Between two of them the robot could still touch a corner by about 1 cm. The steep price under 10 cm makes this unlikely, and a better program checks the way between the places, too.
Special programs, called solvers, treat limits as walls (C7.G3). Many of them may break a limit a little while they search. The finished answer keeps it, up to a small tolerance.`,
  );
  D.table(
    s,
    [
      ['Way', 'Example in our robot', 'Weak point'],
      ['**Cut** what is too large', 'push at most 2 m/s², turn at most 8 rad/s²', 'only for what the program chooses itself'],
      ['**A steep price** near the limit', 'a gap under 10 cm costs 500 × missing² more', 'it can still be outvoted a little'],
      ['**Check** the finished plan', 'each of the 25 places touches nothing, otherwise out', 'perhaps no plan is left'],
      ['**A wall** inside the search', 'done by special programs, called solvers', 'more work for every plan'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 4.93, 3.6], fs: 18, rowH: [0.6, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'For a wish, a price is right. **For a limit, somebody must check at the end, whatever the method was.**', 5.5, 0.95, 20);
  D.deeper(s, 'C7.G4', 'More ways to plan');

  s = D.slide(
    'Text left',
    'Another way: throw dice',
    [
      'Take the present plan. Change all 50 numbers **at random**, 300 times.',
      'Simulate each. The [[g|grey]] ones are expensive, the [[t|violet]] ones are the 30 best.',
      'The new plan is their average, number by number. **Cheap ones count more**.',
      'It needs no slopes, so the points may also jump: “touched” or “not touched”.',
    ],
    `DICE (3 min)
This is MPPI, model predictive path integral control. Lecture B1 (part 1) uses it for path following, and it is one of the standard controllers in the ROS 2 navigation system.
Compare on the same bowl, one plan, in the third second of the trip: iterative LQR needs three rounds, and they take as long as about 60 simulated movements. Dice with 500 movements per round come within half a percent of its result after two rounds, so after 1,000 movements.
But dice are easy to calculate at the same time on a graphics chip, they do not need a smooth price list, and they are easy to program. Slopes need a smooth model and careful calculation.
The spread of the dice matters a lot. In our test, four times the spread made the plan worse than the first guess. See C7.G7.`,
  );
  await H.fig(s, P('topic3_dice'), 'Many random movements from one place, most of them grey, the thirty best violet, and in orange the average', {
    key: '**Slopes:** few movements, smooth points. **Dice:** many, any points.',
    src: OWN + ' Method: ' + H.cites('williams2017'),
  });
  D.deeper(s, 'C7.G7', 'Dice against slopes');

  // ═════════════════════════════ C7.4
  D.section('C7.4  Plan again and again', 'C7.4');
  s = opener(
    'C7.4',
    'Why plan again and again?',
    ['The first plan is made before the world shows what it does. So the robot keeps only the first step.'],
    'About 24 minutes',
    `TOPIC C7.4 (1 min)
The picture shows the same robot at three moments. Each time it has a complete plan, and each time it uses only the beginning of it.
This sounds like a waste. The topic explains why it is a good deal.`,
  );
  await D.fit(s, P('topic4_opener'), 7.5, 0.95, 5.3, 5.5, 'The robot at three moments, each time with a new row of violet dots in front of it');

  s = D.slide(
    'Title only',
    'Predict first: one good plan, and never look again',
    null,
    `PREDICT (2 min)
The plan is the best one for the empty café: 10 seconds, nothing touched, the soup stays in the bowl. The robot carries it out exactly and never looks again. The colleague rolls the trolley across, starting at some moment in the first three seconds.
Ask for hands. Then ask the group with the best number for the reason. Usually somebody says: "It depends on when the trolley comes." Right. That is why we tried 1,000 moments.`,
  );
  D.card(s, 0.6, 1.4, 12.13, 1.45);
  D.txt(s, ['The robot calculates the best movement for the **empty** café. Then it drives this movement without looking.', 'The trolley crosses its way, each time at another moment.'], { x: 0.85, y: 1.45, w: 11.65, h: 1.35, fontSize: 20, valign: 'middle', paraSpaceAfter: 6 });
  choices(s, ['It meets the trolley in about **1 of 10** trips', 'in about **5 of 10** trips', 'in more than **8 of 10** trips'], 3.1, 0.85, 1.0);
  key(s, 'And if the trolley stays away: does the robot arrive at the right place?', 6.1, 0.6, 18);

  s = D.slide(
    'Title only',
    'Without looking, a good plan gets old quickly',
    null,
    `RESULT (2 min)
Answer: C, 838 of 1,000 trips. With a trolley that stops now and then it is 447 of 1,000.
Why so many? The best way and the trolley use the same narrow place at the end of the counter, and at about the same time.
The two small errors: if the robot stands wrongly by 2 degrees at the start, everything after it is turned by 2 degrees. After 3.4 m that is 12 cm. If the left wheel is 1% larger than the right one, the robot turns a little all the time. At the end it is 42 cm away from the place where it would have been. No motor and no floor is exact to 1%.
Lecture B1 calls this driving by counting the wheel turns, and shows how the error grows.
So there are two reasons to look again: other people, and your own small errors.`,
  );
  H.big(s, 0.6, 1.4, 3.9, '84 of 100', 'trips end at the trolley', RED, 1.6);
  H.big(s, 4.72, 1.4, 3.9, '12 cm', 'beside the planned end, if it stood wrongly by 2° at the start', AMB, 1.6);
  H.big(s, 8.83, 1.4, 3.9, '42 cm', 'beside the planned end, if the left wheel is 1% too large', AMB, 1.6);
  cards(
    s,
    [
      ['The world changes', ['The trolley comes. Nobody could know when.'], X.A],
      ['Small errors grow', ['Each one stays for the rest of the trip, and new ones are added.'], X.T],
    ],
    3.25,
    1.75,
    { f2: 20 },
  );
  key(s, 'The plan was the best one, **for the moment in which it was made**.', 5.25, 0.95, 20);
  src(s, OWN + ' 1,000 trips.');

  s = D.slide(
    'Text left',
    'Plan a piece, drive the first step, plan again',
    [
      '[[s|Measure:]] where am I, how quick, and where is the trolley?',
      '[[t|Plan:]] the best movement for the next 2.5 seconds.',
      '[[a|Drive]] only the first 0.1 second of it. Throw the rest away.',
      'Then begin again, from the place where the robot **really** is.',
      'This is **model predictive control**, in short **MPC**.',
    ],
    `THE LOOP (3 min)
The name, word by word: "model", because it calculates with a model. "Predictive", because it looks at what will happen. "Control", because the measurement comes back in every round.
The end of the plan moves forward together with the robot, like the horizon in front of a walker. An older name is therefore receding horizon control.
Compare with lecture A2: a controller such as PD looks at the error now. MPC looks at the error now and at the next 2.5 seconds, including the limits. Lecture A6 explains why feedback removes small errors: the loop closes at every measurement.
The numbers of our robot: 25 steps, 10 plans per second, one plan takes about 16 thousandths of a second on our laptop.`,
  );
  await H.fig(s, P('topic4_loop'), 'A circle of three boxes: measure, plan the next 2.5 seconds, drive only the first 0.1 second, ten times per second', {
    key: 'The rest of the plan is still useful: **it tells what the first step will lead to**.',
  });

  s = D.slide(
    'Title only',
    'Predict first: how far must it look ahead?',
    null,
    `PREDICT (1 min)
The trolley stays away, so the café is empty. Everything else is as delivered. Only the length of the plan changes.
Ask for a reason with every answer. Good questions for the class: "How far does the robot drive in one second?" "How long does it need to stop?"`,
  );
  cards(
    s,
    [
      ['Short sight', 'The plan is **0.5 s** long, then **1 s**.', RED],
      ['As delivered', 'The plan is **2.5 s** long.', X.T],
      ['Far sight', 'The plan is **4 s** long.', X.S],
    ],
    1.4,
    1.5,
    { f2: 19 },
  );
  choices(s, ['The length does not matter: it plans again ten times per second anyway', 'The shorter, the quicker: it wastes no time with thinking', 'With 0.5 s the soup does not arrive'], 3.15, 0.85, 1.0);

  s = D.slide(
    'Text left',
    'Too short, and the soup does not arrive',
    [
      '0.5 s: it starts slowly and takes the bend **1.3 m** too wide. After 40 seconds it is still far from the guest.',
      '1 s: it drives past the guest, and is not back after 40 seconds.',
      '1.5 s: 16 seconds. 2.5 s: **10 seconds**.',
      '4 s: 10.5 seconds. Looking further brings nothing more here, and each plan takes **twice as long** to calculate.',
    ],
    `RESULT (2 min)
Answer: C. All these are runs in the simulator Webots, without the trolley, one bowl each.
What we recorded: two seconds after the start the robot with the delivered plan drives 1.2 m/s, with a plan of 1 s 0.6 m/s, with a plan of 0.5 s only 0.25 m/s. Then the bend at the end of the counter: the delivered robot goes out to x = 4.6 m, the one with 0.5 s to 5.9 m. It sees the bend too late. It ends beside the table on the right, 4 cm away, and creeps back very slowly. The robot with 1 s comes past the guest twice, the second time at a distance of 16 cm. Served means closer than 15 cm and nearly at rest.
With 4 seconds the robot needs even a little more time than with 2.5. It sees the end of the trip earlier and brakes more gently.
With the trolley that stops now and then, the far sight is worth its price: of 100 bowls 82 arrive full with 1.5 s, 95 with 2.5 s and 100 with 4 s.
Time for one plan: 2.5 s: 16 ms, 4 s: 32 ms.
Why does a short plan make the robot so slow at the start? The next slide explains it.`,
  );
  await H.fig(s, P('topic4_look'), 'Time until the soup is served against the look ahead: 0.5 s and 1 s do not arrive within 40 seconds, 1.5 s 16.4 seconds, 2 s 11.3, 2.5 s 9.9, 3 s 10.1, 4 s 10.5 seconds', {
    key: 'The plan must reach far enough to see **what a push is good for**.',
    src: 'Own runs in Webots, empty café.',
  });

  s = D.slide(
    'Text left',
    'Why does a short plan make the robot slow?',
    [
      'A push **costs** points now. It **saves** points later, when the robot is nearer to the guest.',
      'If the plan ends before “later”, it sees mostly the costs.',
      'The curve: what **one** good start wins or loses, 1 m/s² for 1.2 seconds. It pays only when the plan is longer than about **2.2 seconds**.',
      'With a shorter plan only weaker pushes pay. So the robot starts slowly.',
    ],
    `IT DOES NOT PAY (2 min)
A comparison for the class: learning to swim costs a lot in the first week. Somebody who plans only one week ahead never learns it.
The start in the picture is one example, a push of 1 m/s² for 1.2 seconds. With a plan of 2.1 s it still loses a little, with 2.2 s it wins. The 2.2 s belong to this start only. A weaker push already pays in a shorter plan: with a plan of 0.5 s, 0.05 m/s² for the first tenth of a second makes the plan 0.003 points cheaper. So the robot does move with a short plan, but it starts slowly. This explains the start. The wide bend has another reason: the short plan sees the corner too late.
A typical mistake with such a controller: the robot hardly moves or stands still, all numbers look right, and the programmer looks for an error in the program. The plan is too short, or the price of waiting is too low.`,
  );
  await H.fig(s, P('topic4_pays'), 'Points won by one good start against the length of the plan: negative below 2.2 seconds, positive above', {
    key: 'If a robot with a planner hardly moves, ask first: **does its plan see the reward?**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'What comes after the end of the plan?',
    [
      'The trip takes 10 seconds, the plan only 2.5. What about the rest?',
      'A **map of the metres still to go** answers for every place. It knows the way around the counter.',
      'Where the plan ends, each metre that is left costs [[t|1.5 points]].',
      'So the plan ends at a place from which the rest is short.',
    ],
    `THE MAP (3 min)
The map is the wave of lecture C5 (part 1): it starts at the guest and runs through the whole room, around counter and tables. It is calculated once, before the start, and it takes no speeds into account.
The straight line from the kitchen to the guest is 3.4 m. The map says 6.9 m at the place on the lower left. It knows that the counter is in the way. Without the map, a plan of 2.5 seconds would drive towards the counter and get stuck there.
The price for the end is called terminal cost. The best possible number for it would be: the fewest points from this place to the goal. This is called the cost to go. Ours is a rough guess of it.
A higher price at the end makes a short plan braver. With 8 points per metre and only 1 s look ahead, the trip takes 9.3 s in our calculation without Webots instead of 25.4. (In Webots the delivered end price with 1 s is not there after 40 s.)
More in C7.G5 (cost to go) and C7.G8 (what a good end must guarantee).`,
  );
  await H.fig(s, P('topic4_map'), 'The café coloured by the metres still to go, with arrows that point along the shortest way around the counter; numbers from 6.9 m in the kitchen to 0.7 m near the guest', {
    key: 'A rough map for the far part, an exact plan for the near part.',
  });
  D.deeper(s, 'C7.G5', 'Cost to go');

  s = D.slide(
    'Text left',
    'The old plan is the best first guess',
    [
      'A tenth of a second later, the world is nearly the same. So is the best plan.',
      'Take the old plan, remove the step that has been driven, and add a zero at the end.',
      'In most cases it is finished **at once**. A guess from the map needs about 4 rounds.',
      'This is called a **warm start**.',
    ],
    `WARM START (2 min)
Measured on 20 trips with 1,972 plans (the first plan of each trip is not counted, it has no old plan): the old plan needed on average 0.15 rounds until it was within 1% of its best, the guess from the map 3.8 rounds. In time: 1.2 against 3.9 thousandths of a second.
This is the reason why planning ten times per second is possible at all. The robot does not solve ten new problems. It corrects one plan ten times.
Some programs go further: they do only one round for each measurement and never finish. While the robot drives, the plan becomes better. See C7.G11.
A warm start has a danger: it stays in its old valley. That is why our program always improves two other guesses, too.`,
  );
  await H.fig(s, P('topic4_warm'), 'The bars of the old plan, the first one is driven; the same bars moved by one step, with a zero at the end, are the first guess for the next plan', {
    key: 'It does not solve ten new problems per second. **It corrects one plan ten times.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A plan may change its mind',
    [
      'The colleague stops, goes on, and stops again.',
      'Watch the [[t|violet plan]]. First it is long. Then the trolley stands in the way, and the plan gets short: the robot **slows down**.',
      'After five seconds it finds the gap between counter and trolley.',
      'No line of the program says “wait” or “go now”. Both come from the price list, the model and a new measurement.',
    ],
    `IT CHANGES ITS MIND (2 min)
Let it run twice, and let the class say aloud when the plan changes. The speed falls from 1.2 m/s to 0.3 m/s, and then rises again.
Lecture C6 (part 1) builds such decisions as states: "drive", "wait", "go around". Here they appear without a name. This has a price: nobody can ask the robot "what are you doing?". Often one combines both: a program with names decides, and the planner carries it out (C7.6).
A new plan ten times per second can also be a problem: the robot can hesitate between two ways that cost nearly the same, left, right, left. The old plan as first guess helps against it.`,
  );
  await H.fig(s, M('topic4_mind'), 'Animation: the robot comes to the end of the counter; the trolley stops and goes on; the violet plan bends, gets short, and gets long again', {
    key: 'Slowing down is a movement, too. **The planner found it.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'How often must it plan?',
    [
      'The colleague stops now and then. The robot brings 100 bowls.',
      'Every 0.1 s: **95** arrive full. Every 0.5 s: 89. Every second: 66. Every 2 s: **35**.',
      'Between two plans the robot carries out the old one. It does not react.',
      'In one second the trolley rolls up to 1.1 m, and the robot drives about 1 m.',
      'Rule: plan again before the world has moved by the **room** that you keep.',
    ],
    `HOW OFTEN (2 min)
Ask first: "What limits how often it can plan?" The time for one plan. Ours takes 16 ms on average and up to 36 ms in these runs. So 0.1 s has some reserve.
The last bar: the robot makes one plan of 2.5 seconds. When it is used up, the robot brakes and stands. So no bowl arrives within 40 seconds. (This is not the experiment without looking from before: there the plan was made for the whole way.)
Why are not all 100 full with 0.1 s? In 5 trips the soup ran over, and in one of these the robot also touched the trolley. We recorded these five. It is the same story each time: the trolley stands still, the robot is already on its way through the gap, and then the colleague goes on. The robot has to brake with up to 2 m/s². With a look ahead of 4 s all 100 arrived full.
Our plans keep about 10 cm to the trolley. At 1 m/s that is a tenth of a second. The rule on the slide is rough, but it gives the right size.
If the trolley rolls evenly and never stops, planning once per second is enough in 97 of 100 trips. The need for new plans comes from the surprises.`,
  );
  await H.fig(s, P('topic4_often'), 'Bars: bowls served full, of 100, for plans every 0.1, 0.5, 1 and 2 seconds and for one plan only', {
    key: 'The speed of the **surprises** decides how often you must plan.',
    src: RUNS,
  });

  s = D.slide(
    'Title only',
    'It began where things move slowly',
    null,
    `WHERE IT BEGAN (2 min)
Qin and Badgwell write that the method was made for power plants and oil refineries. The first use that they report was in 1973, at Shell; the first description of applications came in 1976. In their survey of 2003 there were more than 4,600 applications, about two thirds of those that could be assigned to an industry were in refineries.
Why there? A refinery changes over minutes and hours. A computer of the 1970s had time to calculate. And the money is made close to the limits: the hotter the oven, the better, but never above the limit.
Walking robots need many new plans in every second. This became possible when computers got faster and people found better ways to calculate.
The rocket: SpaceX uses a program that calculates such problems on board in a very short time (Blackmore, 2016). It is a relative of our method: a movement with limits, calculated on the way. The source does not say that it is repeated many times per second, as here.
The years 2003, 2016 and 2018 are the years of the publications.
Ask: "What will be the next slow thing that becomes fast enough?"`,
  );
  H.rows(
    s,
    [
      ['1970s', 'Oil refineries and power plants. Everything changes slowly, and the profit lies close to the limits', AMB],
      ['2003', 'A survey counts more than **4,600** applications. Of those with a known industry, two thirds are in refineries', X.S],
      ['2016', 'Rockets that land again calculate their way on board', X.A],
      ['2018', 'The four-legged robot MIT Cheetah 3 plans the forces of its feet while it runs', X.T],
      ['Today', 'The humanoid Atlas, and one of the standard drivers in ROS 2 (Nav2)', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.78,
    0.1,
    1.7,
    { f1: 20, f2: 18 },
  );
  key(s, 'The idea stayed the same for fifty years. **The computers became quick enough for robots.**', 5.85, 0.7, 19);
  src(s, H.cites('qin2003', 'blackmore2016', 'dicarlo2018', 'atlas_mpc', 'nav2_mppi'));

  // ═════════════════════════════ C7.5
  D.section('C7.5  When the plan is no longer good', 'C7.5');
  s = opener(
    'C7.5',
    'How does it notice that the plan is no longer good?',
    ['A plan says where the robot will be. So the robot can check whether this comes true.'],
    'About 25 minutes',
    `TOPIC C7.5 (1 min)
This is the second half of the question of today. A robot that only makes good plans is dangerous on the day when its model is wrong. A robot that notices it can still brake.
Let the class say from the picture what could have happened between "promised" and "real". Slippery floor, a push from somebody, a wrong measurement, a weak motor.`,
  );
  await D.fit(s, P('topic5_opener'), 7.5, 0.95, 5.3, 5.5, 'A dashed line leads to the promised place of the robot, an orange line to its real place beside it');

  s = D.slide(
    'Text left',
    'A plan is a promise about the next seconds',
    [
      'The plan does not only say what to push. It also says **where the robot will be** after each tenth of a second.',
      'So the robot can compare: the [[t|promised place]] and the [[a|real place]].',
      'Here the floor is slippery, and the plan does not know it. One second later the robot is **27 cm** beside its promise.',
      'This distance is called the **miss**.',
    ],
    `A PROMISE (2 min)
This costs nothing. The numbers are in the plan already. Most beginners throw them away.
In the picture the robot wants to turn to the left around the counter, because the trolley is near. The floor cannot give the push to the side. The robot slides straight on, towards the trolley.
The miss has a direction, too. Here it points to the outside of the bend. This is a hint at the reason: the grip is smaller than assumed.
Lecture C3 (part 2) uses the same idea for measurements: compare what you expected with what you see, and be surprised when the difference is too large.`,
  );
  await H.fig(s, P('topic5_promise'), 'On the slippery patch at the end of the counter: the promised place of the robot, and its real place 27 cm further out, near the trolley', {
    key: 'If the promise comes true, the model is good enough. **If not, something has changed.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Three ways in which a plan goes bad',
    null,
    `THREE WAYS (2 min)
Go through them with one example from the class for each.
The world: the planner assumed that the trolley rolls on. Planning again helps, if it happens soon enough.
The model: the planner assumed a dry floor. Planning again does not help, because the next plan has the same wrong model. One has to change the model.
The clock: the plan was right for a robot that stood somewhere else, some tenths of a second ago.
This table is the plan of the topic: first the world, then the model, then the clock.
A fourth way belongs to lecture C8: the robot is wrong about its own place.`,
  );
  cards(
    s,
    [
      ['The world', ['The colleague stops, although the plan expected him to go on.', '**Answer:** plan again, soon.'], AMB],
      ['The model', ['The floor holds less than the plan assumes.', '**Answer:** change the assumption. A new plan alone does not help.'], RED],
      ['The clock', ['The plan was ready too late. The robot is no longer where the plan begins.', '**Answer:** plan from the place where it **will** be.'], X.T],
    ],
    1.4,
    3.35,
    { f2: 19 },
  );
  key(s, 'Three reasons need three different answers. **So the robot must also find out which reason it is.**', 5.05, 1.0, 20);

  s = D.slide(
    'Text left',
    'The world: the colleague stops',
    [
      'The planner knows where the trolley is and how quickly it rolls. It assumes: **it goes on like this**.',
      'Here it stops instead. In 2 seconds it is far from the expected place.',
      'The robot can compare this, too: the expected and the real place of the trolley.',
      'If the difference is large, the old plan was made for a world that no longer exists.',
    ],
    `THE COLLEAGUE STOPS (2 min)
"It goes on like this" is the simplest guess about others: constant speed. It is often good for one second, and often wrong for three.
Lecture C6 (part 2) has more about guessing what people will do: people react to the robot, and they can go left or right. Then one plan for one future is not enough.
In our exercise the trolley only rolls, stops and rolls on. Already this is enough to spoil 5 of 100 trips, although the robot plans ten times per second.`,
  );
  await H.fig(s, P('topic5_colleague'), 'The trolley was expected near the lower table, but it stopped beside the end of the counter; the plan of the robot still leads behind it', {
    key: 'Whoever plans beside people plans with **a guess about people**.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: the floor is slippery, and the plan does not know it',
    null,
    `PREDICT (2 min)
Many people choose A after topic C7.4, because planning again was the answer to everything there. Let them defend it.
Remind the class of the numbers: on this floor the robot can push, brake and bend with 0.5 m/s². The plan assumes 5.9.`,
  );
  D.card(s, 0.6, 1.4, 12.13, 1.45);
  D.txt(s, ['The planner assumes a grip of **0.6**. The real floor at the end of the counter has **0.05**, like ice.', 'The trolley crosses. The robot plans again **every tenth of a second**, always from its real place.'], { x: 0.85, y: 1.45, w: 11.65, h: 1.35, fontSize: 20, valign: 'middle', paraSpaceAfter: 6 });
  choices(s, ['Planning again saves it: nearly all bowls arrive', 'It helps a little: more than half of the trips still end at the trolley', 'It does not help at all: no bowl arrives'], 3.1, 0.85, 1.0);
  key(s, 'What would you change in the program?', 6.1, 0.6, 18);

  s = D.slide(
    'Text left',
    'A new plan with the old mistake is still wrong',
    [
      'Assumes 0.6: only **42 of 100** bowls arrive. 58 trips end at the trolley.',
      'Assumes 0.05: **93 of 100**. It slows down before the bend.',
      'Each new plan starts from the right place. But it promises again to brake with 2 m/s², and the floor gives 0.5.',
      'So every plan trusts a brake that the floor does not have, and starts to brake too late.',
    ],
    `RESULT (3 min)
Answer: B.
Watch the left robot: its plan looks perfect in every moment. That is the dangerous part. The picture of the plan does not show that it is impossible.
The right robot knows the floor. It drives slowly into the bend and needs 12.3 s instead of 11.0 s.
Why does the left one arrive in 42 trips? Because the trolley comes at a good moment, and the robot has enough room to slide.
Feedback repairs small errors of the model. It does not repair a limit that the model does not know.
Lecture D3 (part 2) showed the same with a learned model: a planner searches for the best place, and finds the places where the model is wrong.`,
  );
  await H.fig(s, M('topic5_slippery'), 'Animation, two cafés with a slippery patch: the robot that assumes grip 0.6 slides into the trolley, the one that assumes 0.05 slows down first', {
    key: 'Planning again repairs **small errors**. It does not repair a **limit** that the model does not know.',
    src: RUNS,
  });
  D.deeper(s, 'C7.G9', 'When the model is wrong');

  s = D.slide(
    'Text left',
    'The miss tells it after half a second',
    [
      'The robot follows **one** plan and measures how far it is from the promised place.',
      '[[k|Dry floor:]] less than 1 cm, for the whole time.',
      '[[a|Slippery floor:]] 7 cm after half a second. After 1.1 seconds it touches the trolley.',
      'So a simple alarm works: **more than 5 cm**.',
      'Who plans every 0.1 s hardly sees the miss. It is only a few millimetres each time.',
    ],
    `THE MISS (2 min)
Both curves come from the same situation: at the end of the counter, with the trolley near. The dashed part is only a calculation: the robot has already touched the trolley.
The exact numbers on the slippery floor: 4.5 cm after 0.4 s, 7 cm after 0.5 s, 27 cm after 1 s.
Where should the alarm be? It must be above the normal errors (here 1 cm) and below the room that the plans try to keep (10 cm). 5 cm lies in the middle. In a real robot one measures the normal misses for some days first.
The last line is important. A robot that plans again all the time starts each plan at its real place. The miss is set back to zero each time. To see the error, one must follow one plan for some tenths of a second. Or one starts the model at an old place and gives it the pushes that the robot has really made since then. Then the comparison is fair although the plans have changed.
Too sensitive: many false alarms. Too calm: the alarm comes too late. Lecture C6 (part 2) has the same question for a watchman that guards the brake.`,
  );
  await H.fig(s, P('topic5_miss'), 'Distance to the promised place against the age of the plan: on the dry floor under 1 cm; on the slippery floor 7 cm after half a second, the first value above the alarm at 5 cm, and 32 cm after 1.1 s, when the robot touches the trolley', {
    key: 'Keep an old plan for a moment, **to see whether it came true**.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'The watchman asks two questions, ten times per second',
    null,
    `THE WATCHMAN (3 min)
The first question is for the model: if the wheels did not hold, assume ice (grip 0.05) for the rest of the trip, and plan again. The second one is for the world: if the trolley is not where it was expected, plan again. The grip stays.
To see what the watchman is worth, the robot plans only once per second here, or every 2 seconds. Each trip begins with an assumed grip of 0.6. All rows: LUCK = 1, 100 bowls.
Look at the first two lines. On the same trip the watchman helps only a little on the slippery floor: 41 instead of 30. The reason stands on the slide before: the alarm comes after half a second, and then the robot already slides. If the robot keeps what it has learned for the next bowls, 76 of 100 arrive. (This is one series of 100 bowls, and it begins with the wrong assumption.)
A surprise by the trolley is different: there a new plan at once is a real help.
It is a small function of a few lines. The students write it in the exercise, so do not show the code now.
Our watchman jumps from 0.6 to 0.05, because we know that there are only two floors. A better one would estimate the grip from the miss. See C7.G9.
And when may it trust the floor again? On a dry floor too much care costs time. This is a good question for the exercise.`,
  );
  cards(
    s,
    [
      ['Is the robot where the plan promised?', ['If it is more than **5 cm** away: plan again at once, and assume **ice** (grip 0.05).'], X.T],
      ['Is the trolley where the plan expected it?', ['If it is more than **10 cm** away: plan again at once. The floor is not to blame.'], AMB],
    ],
    1.4,
    1.75,
    { f1: 20, f2: 19 },
  );
  D.table(
    s,
    [
      ['Bowls that arrive full, of 100', 'without watchman', 'with watchman'],
      ['Slippery floor, trolley crosses, a plan every second', '30', '41'],
      ['The same, and it remembers the floor for the next bowls', '30', '**76**'],
      ['Dry floor, trolley stops now and then, every second', '66', '**87**'],
      ['The same, every 2 seconds', '35', '**75**'],
    ],
    { x: 0.6, y: 3.3, w: 12.13, colW: [6.93, 2.6, 2.6], fs: 18, rowH: [0.5, 0.52, 0.52, 0.52, 0.52] },
  );
  key(s, 'Notice the unexpected, and plan at once. **What the robot learned about the floor helps most on the next trips.**', 6.03, 0.6, 18);
  src(s, RUNS);

  s = D.slide(
    'Text left',
    'The clock: a plan needs time to think',
    [
      'The robot measures its place, and then it calculates.',
      'While it calculates, it **drives on**.',
      'With 0.2 seconds and 1 m/s, it is already **20 cm** further when the plan is ready.',
      'The plan begins at a place where the robot no longer is.',
      'So does the plan for the trolley: it has rolled on, too.',
    ],
    `THINKING TAKES TIME (2 min)
In our exercise a plan takes about 16 ms, and the simulator waits for it. A real robot does not wait. Its computer has other work: camera, map, radio.
A plan that takes 0.2 s is not unusual for a machine with many joints.
20 cm is as much as the whole room that we keep to other things, twice.
Lecture D4 (part 1) is about computers and time. Lecture A6 shows what a delay does to a controller that only looks at the error: it begins to swing. The same happens here.`,
  );
  await H.fig(s, P('topic5_late'), 'A time line: the place is measured, then a block called thinking, and the plan starts when the robot has already moved by 20 cm', {
    key: 'An excellent plan for **the place where I was** can be worse than a rough plan for now.',
  });

  s = D.slide(
    'Text left',
    'Plan from the place where you will be',
    [
      'The robot knows what it will do while it thinks: the next steps of the **old plan**.',
      'So it can calculate where it **will be** when the new plan is ready, and start the plan there.',
      '0.2 s late: **11 of 100** bowls without this, **91 of 100** with it.',
      '0.4 s late: 0 of 100, and 84 of 100.',
    ],
    `PLAN AHEAD OF TIME (2 min)
This is a calculation with our program without Webots, 100 trips each, with the colleague who stops now and then. Without any delay 98 of 100 arrive full there.
The repair costs one more use of the model: a few steps from the measured place. This is the cheapest improvement of the whole lecture.
The trolley is moved forward by the same time, with its present speed.
Two conditions: one must know how long the calculation takes, and it must not vary much. If it does, stop the calculation after a fixed time and take the best plan so far. This works because the points of the plan only fall (C7.3). But it must still pass the check "touches nothing".
What it does not repair: a surprise in the 0.4 seconds is still seen 0.4 seconds later. That is why 84 is not 98.`,
  );
  await H.fig(s, P('topic5_late_bars'), 'Bars: bowls served full of 100 for plans that are 0, 0.1, 0.2, 0.3 and 0.4 seconds late, with and without calculating ahead', {
    key: 'Being late is bad. **Not knowing that you are late is worse.**',
    src: OWN + ' 100 trips for each case.',
  });
  D.deeper(s, 'C7.G11', 'Fast enough');

  s = D.slide(
    'Text left',
    'No plan at all? Then plan B must be ready',
    [
      'Sometimes the plan is not ready in time, or every plan would touch something.',
      '**Not ready:** drive the next step of the old plan, if it is still free after the new measurement.',
      '**Nothing allowed:** brake. In our program nobody checks whether this stops in time.',
      'Plan B is written **before** the robot starts, and it needs no search.',
    ],
    `PLAN B (2 min)
Ask: "What does the wheel do in the next tenth of a second if there is no answer?" There must always be one. A program that waits for an answer is the worst case: the last command stays, and the robot drives on.
Lecture A2 (part 2) has the same table for a planner that has no answer.
A plan that was good a moment ago can be bad now, because the trolley has moved. So check it with the new measurement before you use it.
In our exercise plan B is only a simple rule: brake as strongly as the assumed grip allows, and keep turning as before. In a bend a part of the grip is already used, so less is left for braking (C7.2). Nobody checks whether the robot stops in time, and the rule is part of the same program. This is good enough for soup. It is no protection for people.
Braking is a good plan B for a slow robot on the ground. It is not one for a drone, for a robot on two legs in the middle of a step, or for a car on the motorway. Each machine needs its own.
There is a stronger idea: accept a new plan only if a braking plan fits at its end. Then there is always a way out. See C7.G8.
And one more layer: a small, separate watchman that can brake although the planner has crashed (lecture E3).`,
  );
  await H.fig(s, P('topic5_plan_b'), 'A decision diagram: is the plan ready in time, does it touch nothing, then drive it; otherwise ask whether the old plan is still free and drive its next step, or brake', {
    key: 'The planner may fail. **The robot may not wait for it.**',
  });
  D.deeper(s, 'C7.G8', 'The end of the plan');

  s = D.slide(
    'Title only',
    'The best plan drives at the edge, so keep some room',
    null,
    `AT THE EDGE (2 min)
C7.2 said: the quickest movement is always at some limit. With prices a movement keeps some distance from the limits. But wherever it is worth it, the search goes up to the last bit of grip, room or time that the model allows. If the model promises a little too much, the plan fails there.
So one lets the plan assume a little less than one measures. This is called a margin.
Read the table: the careful assumption costs 1.7 seconds on the dry floor (12.0 instead of 10.3), and it saves half of the bowls on the slippery one. The times count only the bowls that were served. The brave robot on the slippery floor arrives in 11.0 s, but only in the 42 trips in which the trolley came at a good moment.
Which assumption is better for a café? If there is water on the floor once a year, or every day? This is again a question of C7.1: somebody must decide what a broken bowl is worth.
In our calculation an assumed grip between 0.04 and 0.06 is right for this floor. 0.08 already loses 22 of 100 bowls. So the margin must be on the safe side: assuming too little costs time, assuming too much costs bowls. But far too little (0.03) loses 12 bowls again, because the robot creeps through the crossing.`,
  );
  D.table(
    s,
    [
      ['The plan assumes', 'Dry floor, grip 0.6', 'Slippery floor, grip 0.05'],
      ['**grip 0.6** (brave)', '100 of 100 full, 10.3 s', '**42** of 100 full, 11.0 s'],
      ['**grip 0.05** (careful)', '99 of 100 full, **12.0 s**', '93 of 100 full, 12.3 s'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 20, rowH: [0.65, 0.95, 0.95] },
  );
  cards(
    s,
    [
      ['Too brave', ['The plan breaks its promise. It costs **bowls**.'], RED],
      ['Too careful', ['The robot is slower than it must be. It costs **time**.'], AMB],
    ],
    4.15,
    1.45,
    { f2: 19 },
  );
  key(s, 'A searching program finds every weak place of its model. **Leave a margin between the plan and the limit.**', 5.8, 0.75, 19);
  src(s, RUNS + ' The trolley crosses. Time: mean of the bowls that were served.');

  // ═════════════════════════════ C7.6
  D.section('C7.6  When is a simple controller enough?', 'C7.6');
  s = opener(
    'C7.6',
    'When is a simple controller enough?',
    ['Planning again and again is clever, and it is also expensive. First ask whether you need it.'],
    'About 17 minutes',
    `TOPIC C7.6 (1 min)
A lecture about a clever method should end with the question whether one needs it. We compare it with the best simple method that we could build, not with a bad one.`,
  );
  await D.fit(s, P('topic6_opener'), 7.5, 0.95, 5.3, 5.5, 'Two boxes: a fixed movement and a rule to wait; a new plan ten times per second');

  s = D.slide(
    'Text left',
    'The simple waiter: one fixed movement and one rule',
    [
      'The best movement for the empty café is calculated **once**, before the start.',
      'The robot follows it like a film. Ten times per second it chooses one of five speeds, from full speed to stop.',
      '**The rule:** take the quickest one with which the trolley **cannot** get in the way, even at its fastest.',
      'It never changes the way, and it tests only five possibilities.',
    ],
    `THE SIMPLE ONE (2 min)
Watch the left café: the robot brakes gently before the crossing and waits until the trolley has passed. On the right the planner slips through the gap.
The simple robot also looks ahead: 4.5 seconds, but only along its one line. It needs 0.3 ms for each decision, the planner about 16 ms. Its one movement is calculated before the start. This takes about one second.
We gave it all advantages: its movement comes from the same planner with the same price list, and it slows down gently, so that the soup stays calm.
The rule is careful. It does not guess what the colleague will do. It assumes the worst: the trolley may roll at up to 1.1 m/s at any moment.
If no speed is safe in this sense, it brakes. One exception: if the robot is already on the crossing, it drives on and leaves it, provided that the trolley at its present speed does not touch it during the next two seconds.
One detail made it good: it changes its push slowly, over about one swing of the soup (C7.2). Before we added this, it spilled 6 of 100 bowls.
Following a finished path is lecture B1 (part 1).`,
  );
  await H.fig(s, M('topic6_two_ways'), 'Animation, two cafés side by side: on the left the simple robot waits before the crossing, on the right the planning robot drives through the gap', {
    key: 'It does not guess what the colleague will do. **It assumes the worst.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: how much is the planner worth?',
    null,
    `PREDICT (1 min)
Three cafés: empty (one bowl, because nothing changes there), with a trolley that rolls evenly, and with a trolley that stops now and then (100 bowls each).
Let the class guess two numbers: the seconds and the full bowls of the simple robot.`,
  );
  cards(
    s,
    [
      ['The planner', ['A new plan ten times per second', '10 seconds in the empty café'], X.T],
      ['The simple robot', ['One fixed movement, and it waits if there is a doubt'], X.S],
    ],
    1.4,
    1.75,
    { f2: 19 },
  );
  choices(s, ['The simple robot is slower everywhere, and it spills more', 'It is equal in the empty café and slower with the trolley, and it spills **less**', 'Both are equal everywhere'], 3.4, 0.85, 1.0);

  s = D.slide(
    'Text left',
    'Here the simple robot is slower, and it loses no bowl',
    [
      'Empty café: both need 10 seconds. Planning again brings **nothing**.',
      'With the trolley the planner is **4 to 7 seconds** quicker.',
      'But in these 100 trips the simple robot spills nothing. The planner loses 5 when the colleague stops now and then.',
      'With a plan of 4 seconds, the planner also reaches 100.',
    ],
    `RESULT (3 min)
Answer: B.
The numbers: 14.1 s against 10.3 s with the trolley that rolls evenly, 17.1 s against 10.0 s with the trolley that stops now and then.
Ask: "Which robot would you buy?" For a café with ten trips per hour the simple one is enough. For a kitchen with 200 trips per hour, 5 seconds each time are 17 minutes per hour.
And the planner is not lost: with a look ahead of 4 seconds instead of 2.5, all 100 bowls arrive full, in 10.3 seconds. This costs twice the calculating time. So the settings of the planner matter as much as the choice of the method.
A fair comparison needs three things: the same job, the same starts, and care for both methods. In many papers the "simple method" was built in one afternoon. Look for this when you read them.`,
  );
  await H.fig(s, P('topic6_bars'), 'Bars: time of the simple robot and of the planner in the empty café, with the crossing trolley and with the trolley that stops now and then', {
    key: 'Before you build the clever one, **build the simple one well, and measure both**.',
    src: 'Own runs in Webots, 100 bowls for each case with a trolley, one bowl in the empty café.',
  });

  s = D.slide(
    'Title only',
    'What planning again and again costs',
    null,
    `THE COSTS (2 min)
Model: somebody must build it, measure its numbers and look after them. The brakes get old, the load changes.
Computing: 16 ms for our small robot with 50 numbers. A walking robot has many more joints and contacts, and needs a plan more often.
Testing: the simple robot has two behaviours, driving and waiting. The planner has as many as there are situations. In 5 of 100 trips the soup ran over, and we needed 100 trips to see it. Lecture C2 (part 2) says how many tests one needs.
Explaining: "Why did you drive to the left?" "Because the sum was 0.3 points lower." This is not a good answer after an accident (lecture E3).`,
  );
  cards(
    s,
    [
      ['A model', ['It must be right, and it must **stay** right: tyres, load, floor.'], X.A],
      ['Computing', ['A new plan 10 times per second, always **in time**.'], AMB],
      ['Testing', ['It does something new in each situation. So one needs **many** tests.'], X.S],
      ['Explaining', ['“The sum was lower” is a poor answer to “**why** did it do that?”'], X.T],
    ],
    1.4,
    2.9,
    { f2: 18 },
  );
  key(s, 'These costs are worth it when the best movement **changes all the time**, or when the machine works close to its limits.', 4.6, 1.05, 20);

  s = D.slide(
    'Text left',
    'Between both: one table for all cases',
    [
      'If the model is linear, the prices are squares and there are **no limits**, the best answer can be calculated in advance: **LQR**.',
      'Example: stop at a line. With the prices 1 × place² and 0.5 × push² the rule is about: push = −1.3 × place − 1.6 × speed.',
      'But LQR knows no limits. On the slippery floor [[a|it passes the line]] by **27 cm**.',
      'A plan that knows the floor: 12 cm. One that knows floor **and** line [[t|stops there]].',
    ],
    `LQR (3 min)
LQR means linear quadratic regulator: linear model, prices with squares. Lectures A2 (part 2) and A6 have used it. The prices are those of this small example, not of the café. The numbers 1.3 and 1.6 are called gains (units 1/s² and 1/s). They are rounded: our calculation uses 1.3002 and 1.6126. With the rounded ones the robot passes the line by 29 cm instead of 27 cm.
Read the rule: the robot is 1.7 m before the line (place = −1.7) and drives at 1.2 m/s. Push = 1.3 x 1.7 − 1.6 x 1.2 = 2.2 − 1.9 = +0.3. So at first it even speeds up a little. When it wants to brake strongly, the floor gives only 0.5 m/s², and that is too late.
The amber plan knows that it can only brake gently, and starts earlier. For it a place behind the line is only expensive, so it still goes 12 cm too far.
The violet plan has the line as a second limit. This is the difference between a wish and a limit from C7.1. The plan is 4 seconds long, and the robot starts 1.7 m before the line with 1.2 m/s.
The relation between both: LQR is the same calculation as our planner, for the case that never touches a limit. Far away from the limits, MPC with the right end price gives exactly the same pushes. See C7.G5.
So use LQR, or PD, where the limits are far away. It is cheaper, quicker and easier to understand.`,
  );
  await H.fig(s, P('G5_line'), 'Place over time while braking before a line on a slippery floor: LQR, cut at the limit, passes the line by 27 cm; a plan that knows the floor passes it by 12 cm; a plan that knows the floor and the line stops at the line', {
    key: 'Far from the limits both do the same. **Near a limit, looking ahead wins.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Which method for which job?',
    null,
    `CHOOSING (3 min)
The first question comes before the table: can somebody be hurt? Then a separate protection is needed, and it is chosen first, whatever method moves the robot (lecture E3). A fixed movement can hurt somebody, too.
Then read from top to bottom and stop at the first line that fits. This is the rule "take the simplest one that does the job" of lecture A2 (part 2).
The sentence below the table connects the methods. Each of them must weigh the next push against what comes later. LQR has a formula for "later", for a special model. MPC calculates the next seconds and estimates the rest. A learned controller has experience from many trials instead.
PD means: the correction grows with the error, and with the speed at which the error changes.
Fixed movement: robots in factories do this all day. The world around them was made to stay the same.
PD, LQR: hold a joint, balance, follow a path.
MPC: cars, walking robots, drones, chemical plants.
Learned controller: it was trained before, with very many trials in simulation, and answers at once, without a search. In 2023 such a controller won drone races against human champions. It also has limits: nobody can change its price list in the evening; a new job needs new training. Lecture D2 has more.
The methods can be combined: a learned model inside MPC (D3 part 2), or MPC that shows a network what to do.`,
  );
  D.table(
    s,
    [
      ['The situation', 'Take', 'Because'],
      ['The way and the world stay the same', 'a fixed movement, and a stop', 'calculated once, tested once'],
      ['Small errors around a known state', 'PD or LQR', 'two or three multiplications are enough'],
      ['Limits are near, and the world changes', '**MPC**', 'it looks ahead and knows the limits of its model'],
      ['The model is too hard to write or too slow', 'a learned controller', 'the search happened before, in many trials'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 3.6, 4.23], fs: 17.5, rowH: [0.55, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'All weigh the next push against what comes later: LQR by a formula, MPC by a plan, the learned one by experience.', { x: 0.85, y: 4.85, w: 11.65, h: 0.6, fontSize: 17, color: X.G, valign: 'middle' });
  key(s, '**First: can somebody be hurt?** Then add a separate protection (E3). After that, take the first line that fits.', 5.5, 0.95, 19);
  src(s, 'Learned controller: ' + H.cites('kaufmann2023'));

  s = D.slide(
    'Text left',
    'In a real robot, several planners work in layers',
    [
      '[[g|The way on the map]] covers the whole café. It changes rarely.',
      '[[t|The next piece]] is the planner of today: 2.5 seconds, ten times per second.',
      '[[a|The wheels]] follow the speeds, a hundred times per second or more.',
      'The far part may be rough. The near part must be exact.',
    ],
    `LAYERS (2 min)
The map of C7.4 is the upper layer: the metres still to go. The motor controllers of lecture A4 are the lowest one.
Each layer gives the next one a goal, and each one is quicker than the one above it. If the upper layer is late, the lower ones can go on for a while.
Lecture C6 adds a layer above: which guest first? And lecture B4 adds many joints below: how do whole body, arms and legs share the work?
This picture also answers the question of the beginning: how does a robot find a good movement among a million? It does not search among a million. It asks three smaller questions, one after the other, and asks them again and again.`,
  );
  await H.fig(s, P('topic6_layers'), 'Three layers: the way on the map for the whole café when something changes; the next piece of 2.5 s ten times per second; the wheels a hundred times per second', {
    key: '**Far and rough, near and exact.** Each layer is quicker than the one above.',
  });

  // ═════════════════════════════ EXERCISE AND END
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: the full bowl',
    [
      '**Guess first,** because the first run starts by itself. The robot and a trolley want to pass the same place. Does the robot wait, does it hurry, or does it change way and speed a little?',
      'Then open **full_bowl.wbt** in Webots. The control panel opens in your browser.',
      'Change the prices, the look ahead, the time between two plans, and the assumed grip. Choose an answer first, then press **Run**.',
      'The map shows the way and some of the plans, one for each half second. Below it you see the tilt of the soup.',
    ],
    `THE PANEL (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1, with the trolley. So collect the guesses first, also this one: does the bowl arrive full? Do not tell the result. The picture on this slide shows a run without the trolley.
Show it live if you can. Folder: webots_exercises/C7_full_bowl. You need Webots and Python, no other package.
The panel is the same as in the other exercises of the course: values, experiments with predictions, curves, results. The clock of the panel also counts the time before each trip in which the soup comes to rest: one second, after a collision a few seconds. The table shows the time of the trip only.
Ten bowls in a row take some minutes in real time. The button "Fast" at the top of the panel saves time.
The planner is about 270 lines of plain Python. The students can read it, but they do not have to.`,
  );
  await H.fig(s, P('exercise_panel'), 'Part of the control panel: the café from above with the way and the plans, and the tilt of the soup over time', {});

  s = D.slide(
    'Text left',
    'In the simulator you see what the robot thinks',
    [
      'The [[t|violet dots]] on the floor are the plan at this moment.',
      'The bars at the top are the same plan as **numbers**: the pushes and turns that are still to come.',
      'The orange dots are the way that was driven, one for each half second.',
      'Stop the simulation and look at one plan in peace.',
    ],
    `THE 3D VIEW (1 min)
Point out that the dots end somewhere before the guest: the plan is only 2.5 seconds long.
The bars are cut at 0.6 m/s² and 1.2 rad/s², so that the small ones can be seen.
Good moments to stop: at the end of the counter, when the trolley comes near, and shortly before the guest.
On the slippery floor compare the dots with the way of the robot.`,
  );
  await H.fig(s, A + 'C7_exercise_world.jpg', 'The café in the simulator: the waiter with the bowl, violet dots in front of it, the trolley, tables and counter', {});

  s = D.slide(
    'Title only',
    'Eight experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiments 1 to 6 need no programming. Each has a question with answers in the panel, and one more question after the run. One button drives one bowl in the experiments 1 to 3 and in the empty room of experiment 6, and ten bowls everywhere else.
Minimum for everybody: 1, 3 and 5. For people who program: 7.
In experiment 7 the students write the watchman of C7.5. They know the two questions, now they need the lines.
Before experiment 8 they put watch back to the delivered line. Experiment 8 is a small competition: whose price list brings ten full bowls in the shortest time? Measure our list first, with LUCK = 1 and with LUCK = 2. A list is better only if it is quicker with both, and all 20 bowls are full.
If the class does the exercise at home, stop before the next slide.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'What changes', 'Question'],
      ['1  As delivered', 'nothing', 'Who goes first, the robot or the trolley?'],
      ['2  Another price list', 'price of pushing: 0.5, 3.5, 12', 'What happens to way, time and soup?'],
      ['3, 4  How far, how often', 'look ahead; time between plans', 'Which plans bring the soup in time?'],
      ['5  Wrong about the floor', 'slippery floor, assumed grip 0.6 or 0.05', 'Does planning again save it?'],
      ['6  The simple way', 'fixed movement and a rule', 'How much slower is it?'],
      ['7, 8  Watchman; your prices', 'your function; your list', 'Does it notice in time?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.1, 4.13], fs: 17, rowH: 0.64 },
  );
  key(s, 'Write your prediction down. A wrong one shows you what to look at.', 6.05, 0.65, 18);

  s = D.slide(
    'Title only',
    'For the next lesson: what we measured',
    null,
    `RESULTS (4 min, in the next lesson)
Compare with the results of the class. The shortest and the longest times stand in the README of the exercise. A button of the panel drives one or ten bowls, our table counts 100. With ten bowls, two or three more or fewer are normal: in our 100 bowls with a plan every second, the ten groups of ten had between 4 and 9 full bowls. Lecture C2 (part 2) explains how much ten bowls can tell.
Experiment 1: the robot waits a little or not at all, it depends on the moment. The time lies between 9.7 and 13.6 s.
Experiment 2, empty café: price 0.5: 6.9 s, 25 degrees; 3.5: 9.9 s, 13 degrees; 12: 19.2 s, 5 degrees.
Experiment 3, empty café: 0.5 s and 1 s do not arrive within 40 seconds, 4 s: 10.5 s.
Experiment 7: our watchman, a plan every second, 5 cm and 10 cm. After an alarm of the wheels it assumes 0.05 until the end of the trip. Slippery floor: 41 instead of 30 of 100. Trolley that stops now and then, dry floor: 87 instead of 66.
The mean time counts only the bowls that were served, also those with spilled soup.
The 100 bowls were measured before the last small corrections of the program. Ten bowls of each line were driven again with the present one, and they agree: 10, 10, 3, 3, 9 and 10 full. So these are also the results that the buttons with ten bowls should show, give or take one or two.`,
  );
  D.table(
    s,
    [
      ['100 bowls each', 'Full', 'Served, but spilled / touched / too late', 'Mean time, served'],
      ['As delivered, the trolley crosses', '100', '0 / 0 / 0', '10.3 s'],
      ['It stops now and then', '95', '4 / 1 / 0', '10.0 s'],
      ['The same, a plan every 2 s', '35', '12 / 53 / 0', '16.5 s'],
      ['Slippery floor, assumes 0.6', '42', '0 / 58 / 0', '11.0 s'],
      ['Slippery floor, assumes 0.05', '93', '0 / 6 / 1', '12.3 s'],
      ['Simple way, it stops now and then', '100', '0 / 0 / 0', '17.1 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.13, 1.4, 3.3, 2.3], fs: 18, rowH: 0.62 },
  );
  key(s, 'Full: served, and the soup never tilted by more than 15°. The four numbers of a line give 100.', 5.85, 0.7, 17);
  src(s, 'Own runs in Webots, ' + 'programs in source/C7.');

  s = D.slide(
    'Title only',
    'What our café leaves out',
    null,
    `LEFT OUT (1 min)
A small world is useful because one can see everything in it. One must know its limits.
The third line is important for the time for one plan, too: Webots waits for our program. A real robot would drive on (C7.5, "a plan needs time to think").
The swinging is calculated for a bowl of 20 cm, filled 6 cm deep, to 2.7 cm below its edge. The bowl in the 3D view has 24 cm, so that one can see the soup.
The planner in the exercise uses steep prices and a check at the end. It gives no proof that a plan always exists. See C7.G8.`,
  );
  H.rows(
    s,
    [
      ['Seeing', 'The robot is told where it is and where the trolley is. A real one must find out, with errors (C3, C8)', X.S],
      ['People', 'The colleague only rolls and stops. He does not look, talk, or jump aside (E2)', AMB],
      ['Time', 'The simulator waits until the plan is ready. The world does not wait', X.T],
      ['The soup', 'It is one swinging number, not a liquid. The bowl in the picture is drawn a little too large', X.A],
      ['The floor', 'Two places with one grip each. Real floors change from step to step', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    2.2,
    { f1: 19, f2: 18 },
  );
  key(s, 'The numbers belong to this small world. **The kinds of mistakes are the same in the large one.**', 6.05, 0.62, 18);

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
      ['C7.1', '“Best” is a **price list**, and people write it. What must never happen is a limit, not a price.', X.INK],
      ['C7.2', 'Motor, floor and soup set the limits. A **model** says what a push will do.', X.A],
      ['C7.3', 'Start with a guess and improve all numbers together, **down into a valley**. Another start can end in another one.', X.T],
      ['C7.4', 'Plan a piece, drive the first step, plan again. **The plan must see what a push is good for.**', X.S],
      ['C7.5', 'A plan is a **promise**. Compare it with what happens, and have a plan B.', RED],
      ['C7.6', 'Build the simple one first. **Plan again where the world changes and limits are near.**', AMB],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'calculate',
        ask: [
          'A robot has 5 m to go. The price of waiting is 1 per second and metre, the price of pushing 3.5 per second. It pushes with 2 m/s². How many points per second does it pay at this moment?',
          'A robot drives at 1.5 m/s. The floor can give 0.5 m/s². How far does it need to stop?',
          'Place 2.00 m, speed 0.60 m/s, push −1.0 m/s². Where is the robot after 0.1 s, and how quick?',
          'A plan needs 0.3 s until it is ready. The robot drives at 0.8 m/s. How far is it then from the place where it measured?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'A robot with a planner stands still, and the program reports no error. Name two possible reasons.',
          'The search for a movement reports “finished”. Is this the best movement?',
          'Each new plan looks perfect, but in every bend the robot slides to the outside. Does it help to plan twice as often? What does?',
          'A robot carries closed boxes at night through an empty hall, always the same way. Which method do you take?',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThe last two questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      '5 × 1 + 3.5 × 2 × 2 = 5 + 14 = 19 points per second.',
      '1.5 × 1.5 / (2 × 0.5) = 2.25 m.',
      'Speed 0.60 − 0.10 = 0.50 m/s. Place 2.00 + 0.55 × 0.1 = 2.055 m.',
      '0.3 × 0.8 = 0.24 m, so 24 cm.',
      'The plan is too short to see what a push is good for. Or the price of waiting is missing or too small.',
      'Not always. It is the best plan that this search has found before it stopped. More rounds, or another first guess, can lead to a better one.',
      'It may help a little, but the next plan has the same mistake. Compare plan and reality, and lower the grip that the plan assumes.',
      'A fixed movement and a sensor that stops the robot. Nothing changes there, so planning again brings little.',
    ],
    `ANSWERS (2 min)
1: the push is squared: 2 x 2 = 4, times 3.5 = 14.
2: v x v / (2 x a). With the motor alone (2 m/s²) it would be 0.56 m.
3: the place uses the speed in the middle of the step, (0.60 + 0.50) / 2 = 0.55.
5: also right: the plan is never ready in time, every plan touches something and is thrown away, or the end price is missing.
7: our runs: 30 of 100 bowls with a plan every second, 42 with ten plans per second. Also right: drive more slowly, or keep more room in bends. Both are margins.
8: also right: following a path with PD. The important point is a separate stop for the day when somebody is in the hall.`,
  );

  D.terms(
    [
      ['Cost function', 'The price list: a rule that gives every movement one number. Fewer points are better.', 'C7.1'],
      ['Constraint', 'A limit that a movement must keep, whatever it costs. Also called hard constraint. A wish with a price is a soft constraint.', 'C7.1'],
      ['Pareto front', 'All best compromises between two wishes: on it, one gets better only if the other gets worse.', 'C7.1'],
      ['Push', 'Our short word for acceleration, in m/s². Braking and the push to the side in a bend count, too.', 'C7.1'],
      ['Grip', 'The coefficient of friction μ: how much push the floor can give, compared with the weight.', 'C7.2'],
      ['Model', 'A calculation that says what happens next when the robot does something.', 'C7.2'],
      ['Trajectory optimisation', 'The search for a whole movement: many numbers are improved together, round after round.', 'C7.3'],
      ['First guess', 'The movement with which the search begins. It decides which valley is found.', 'C7.3'],
      ['Local minimum', 'The bottom of a valley: no small change helps, but another valley may be deeper.', 'C7.3'],
      ['Solver', 'A finished program that searches for the lowest points and keeps limits.', 'C7.3'],
      ['Model predictive control', 'Plan a short piece with a model, do the first step, measure, plan again. In short MPC.', 'C7.4'],
      ['Horizon', 'How far the plan looks ahead, here 2.5 seconds.', 'C7.4'],
      ['Terminal cost, cost to go', 'Terminal cost: the price at the end of the plan for everything that comes later. Cost to go: the fewest points from a place to the goal.', 'C7.4'],
      ['Warm start', 'The old plan, moved by one step, is the first guess for the new one.', 'C7.4'],
      ['Miss', 'The distance between the place where the plan expects the robot (its promise) and the real place, in metres.', 'C7.5'],
      ['Plan B', 'What the robot does if there is no good plan in time. In books: fallback.', 'C7.5'],
      ['Margin', 'Room between the plan and the real limit, for the errors of the model.', 'C7.5'],
      ['LQR', 'The best rule for a linear model, squared prices and no limits: a few multiplications.', 'C7.6'],
    ],
    `WORDS
For reading at home, no time in the lesson. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'A good place to continue', ids: [['rawlings2022', 'Free to read online. Chapters 1 and 2'], ['kelly2017', 'How to build your own trajectory optimiser']] },
      { head: 'Planning again and again', ids: ['qin2003', 'mayne2000', 'diehl2005', 'dicarlo2018', 'blackmore2016', 'howell2022', 'atlas_mpc', 'nav2_mppi'] },
      { head: 'Finding a movement', ids: ['bellman1957', 'kalman1960control', 'bobrow1985', 'li2004', 'tassa2012', 'tassa2014', 'posa2014', 'williams2017', 'stellato2020', 'suh2022'] },
      { head: 'Soup, and a learned pilot', ids: ['abramson1966', 'hynninen2026', 'kaufmann2023'] },
      {
        head: 'Pictures, numbers and tools',
        lines: [
          'All pictures, animations and measured numbers were made for this course. Programs: source/C7 and webots_exercises/C7_full_bowl.',
          'The café is simulated. Its numbers belong to this small world, not to a product.',
        ],
      },
    ],
    `SOURCES
Opened as full text, and read in the parts that we use: Rawlings, Kelly, Qin, Li, Stellato, Howell, Hynninen, Abramson, Blackmore, Tassa (2012 and 2014, first pages), the page of Boston Dynamics.
Only the abstract or the page of the publisher: Mayne, Diehl.
Used in other lectures of the course and not opened again for this one: Bellman, Kalman, Bobrow, Posa, Suh, Williams, Di Carlo, Kaufmann, Nav2.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['C7.G1', '“Best” as a formula: cost, limits, the price of a limit', 'The optimal control problem, a solution on paper, multipliers'],
      ['C7.G2', 'Slopes of fifty numbers for the price of two runs', 'The adjoint, and why it is backpropagation'],
      ['C7.G3', 'The quadratic program', 'One valley, straight walls, and how a solver works'],
      ['C7.G4', 'Shooting, multiple shooting, collocation', 'Which numbers are unknown, and why it matters'],
      ['C7.G5', 'Cost to go, and LQR as planning without limits', 'Bellman, Riccati, the right end price'],
      ['C7.G6', 'Iterative LQR and differential dynamic programming', 'The planner of the exercise, step by step'],
      ['C7.G7', 'Dice against slopes', 'MPPI and CEM on the same bowl'],
      ['C7.G8', 'The end of the plan', 'Will there be a plan next time? Stability, soft limits'],
      ['C7.G9', 'When the model is wrong', 'Margins, lasting errors, learning the grip'],
      ['C7.G10', 'Planning through contact', 'Why slopes vanish, and four ways out'],
      ['C7.G11', 'Fast enough', 'One round per plan, solving time, solvers'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. Derivatives and matrices are needed here.`,
  );

  // ───────────── G1
  s = D.deep(
    'C7.G1',
    'Text top',
    'The whole lecture in one line',
    ['//Here you get the problem in the form in which books and solvers write it, so that you can read both.//'],
    `THE OPTIMAL CONTROL PROBLEM
Read it aloud: find the pushes u0 to u(N-1) that make the sum of all step costs plus the end cost as small as possible, so that the model holds between all steps and all limits are kept.
In our robot: x has 5 numbers (x, y, heading, speed, turning speed), u has 2 (push, turn), N = 25, Δt = 0.1 s.
The step cost l is waiting + pushing + closeness, with a little for turning (0.01 x turn²). The end cost l_N is 1.5 x the price of waiting for each metre still to go.
Motor limits are kept by cutting: push at most 2 m/s², turn at most 8 rad/s². Top speed, driving backwards, turning speed, the grip of the floor and the gap are steep prices in our program. "Touches nothing" is checked at the end, at the 25 places. The tilt of the soup is not in our plan at all: there is only a price for pushing.
The formula charges each step at its beginning, as most books do. Our program charges it at its end. Written with the formula: step cost = l(f(x, u), u) Δt. The first place costs nothing then, because nobody can change it.
MPC solves this problem again at every measurement: x0 is the measured state. That is the only thing that changes from one problem to the next, together with the forecast of the trolley.
Continuous time: the sum becomes an integral and the model a differential equation. The conditions for the best solution are then Pontryagin's principle. For computers one makes steps, as here.`,
  );
  H.formula(s, 'C7_eq_problem', null, 0.6, 2.25, 12.13, 1.45, { fs: 25 });
  D.table(
    s,
    [
      ['Sign', 'Name in books', 'In our robot'],
      ['x, u', 'state, control input', '5 numbers: place, heading, speeds. 2 numbers: push, turn'],
      ['ℓ, ℓ with index N', 'stage cost, terminal cost', 'the price list, and 1.5 points per metre left at the end'],
      ['f', 'dynamics', 'the model: 0.1 s further'],
      ['h ≤ 0', 'inequality constraints', 'motor: cut. Top speed, floor, gap: steep price. Touching: checked'],
    ],
    { x: 0.6, y: 3.9, w: 12.13, colW: [2.2, 3.6, 6.33], fs: 16, rowH: 0.52 },
  );

  s = D.deep(
    'C7.G1',
    'Text left',
    'Where the 36 comes from',
    [
      'Straight way of length d, from rest to rest in the time T. Which push over time costs least?',
      'The condition for the smallest ∫a² is that the **fourth derivative of the place is zero**. So the push is a straight line in time: from +6d/T² to −6d/T².',
      'Its cost is 12·c·d²/T³. Add w·T, set the slope to zero, and T follows.',
      'At the best time, pushing costs exactly **a third** of waiting.',
    ],
    `ON PAPER
Euler-Lagrange for the integral of (x'')²: x'''' = 0. With x(0) = 0, x'(0) = 0, x(T) = d, x'(T) = 0: x(t) = d (3 s² - 2 s³) with s = t/T.
Push: x'' = (6d/T²)(1 - 2s). Integral of its square: (36 d²/T⁴) x T x (integral of (1-2s)² = 1/3) = 12 d²/T³.
dJ/dT = w - 36 c d²/T⁴ = 0. So T⁴ = 36 c d²/w.
Then 12 c d²/T³ = w T/3: pushing costs one third of waiting. Check: 4.90 and 1.63 points.
Highest speed 1.5 d/T = 1.22 m/s, first push 6d/T² = 1.0 m/s².
If the change of the push (jerk) is priced instead, the sixth derivative is zero: the minimum jerk movement of lecture A2 (part 2).
In the running example of the main part, the price of a second depends on the metres still to go. Then T has no formula, but the structure stays the same.`,
  );
  H.formula(s, 'C7_eq_sum', null, 5.7, 1.35, 7.03, 1.5, { fs: 17 });
  D.table(
    s,
    [
      ['T', 'waiting', 'pushing', 'sum'],
      ['3 s', '3.00', '7.11', '10.11'],
      ['4 s', '4.00', '3.00', '7.00'],
      ['**4.9 s**', '4.90', '1.63', '**6.53**'],
      ['6 s', '6.00', '0.89', '6.89'],
      ['8 s', '8.00', '0.38', '8.38'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [1.6, 1.8, 1.8, 1.83], fs: 17, rowH: 0.5 },
  );
  src(s, OWN + ' w = 1, c = 1, d = 4 m.', 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G1',
    'Text left',
    'What does a limit cost?',
    [
      'The best movement begins with a push of 1.0 m/s². Now a motor allows only 0.8.',
      'The new best one pushes at the limit at first, then less and less, and brakes at the limit in the end. It costs only **0.02 points** more.',
      'A limit of 0.5 already costs 0.35 points.',
      'The **multiplier** says what the limit costs at this moment: 0.25 or 2.6 points for each m/s². A limit that is not touched has the multiplier zero.',
    ],
    `KARUSH-KUHN-TUCKER
The four conditions in the box: the slope of the cost and the push of the wall cancel out; the wall can only push, not pull; the limit is kept; a wall that is not touched does not push (either μ = 0 or h = 0).
Between the two pieces at the limit the push is a straight line in time, as without a limit. Three numbers describe the movement (time at the limit, slope of the line, whole time), and two conditions remove two of them. The best third one was searched for.
Limit, whole time, points, multiplier: none 4.90 s, 6.53, 0. 0.8: 5.01 s, 6.55, 0.25. 0.6: 5.42 s, 6.69, 1.4. 0.5: 5.81 s, 6.88, 2.6. 0.4: 6.41 s, 7.24, 4.9.
The right curve falls, so its slope is negative. The multiplier is this slope without the minus sign. Raise the limit from 0.50 to 0.51: the multiplier 2.6 says that the points fall by about 0.026. The exact answer is 0.0254.
A tempting mistake: keep the shape of the old movement and drive it more slowly, until its first push is 0.8. This gives 5.48 s and 6.65 points. It keeps the limit, but it is not the best movement. A new limit also changes the shape.
In economics this number is called a shadow price. For an engineer it answers: is a stronger motor worth its money?
Solvers use the conditions in two ways: active-set methods guess which walls are touched; interior-point methods replace the last condition by μ h = -small number and make it smaller step by step.
In this problem μ is a multiplier, not the grip.`,
  );
  await H.fig(s, P('G1_limit'), 'Left: the push over time without a limit is a straight line, with a limit it is flat at the beginning and at the end. Right: the points against the limit; they rise slowly at first and then quickly when the limit gets small', { src: OWN + ' w = 1, c = 1, d = 4 m.' });
  H.formula(s, 'C7_eq_kkt', null, 5.7, 5.45, 7.03, 0.95, { fs: 16 });

  // ───────────── G2
  s = D.deep(
    'C7.G2',
    'Text left',
    'One run forwards, one run backwards',
    [
      '//Here you see how a program gets all fifty slopes at the price of two and a half runs.//',
      'Nudging needs one run for each number: 51 runs.',
      'The other way asks at the **end** first: what would one centimetre here change in the points? Then it goes back step by step and carries the answer along.',
      'At each step the slope of that push can be read off.',
    ],
    `THE IDEA
A push at step k changes the state after step k. This change travels through all later steps. Nudging follows this influence forwards, once for each push. The backward run collects the influence of everything later in five numbers, and uses them for all pushes.
Time on our laptop, for 25 steps: one run 0.04 ms, one backward run 0.06 ms (1.5 times as long), nudging all 50 numbers 2.3 ms.
Both give the same slopes. In our program the largest difference is 0.0024, with a largest slope of 3.0. The reason is the map of the metres still to go: the program rounds its direction to the length 1. With the exact slope of the map the difference is 0.00000001.
The advantage grows with the number of unknowns: for the whole way with 180 numbers nudging would need 181 runs, the backward run stays at about one and a half.`,
  );
  await H.fig(s, P('G2_sweep'), 'A row of states x0 to the end, pushes go in from above; black arrows run forwards, violet arrows run back', {
    key: 'All 50 slopes cost **about two and a half runs**. For 5,000 numbers it is still a few runs.',
    src: OWN,
  });

  s = D.deep(
    'C7.G2',
    'Text top',
    'The backward run as a formula',
    ['**λ** (“lambda”) holds the answer to the question: how much do all later points change if the state x changes here a little? It is called the **adjoint** or co-state.'],
    `THE ADJOINT
A_k is the matrix of slopes of the model with respect to the state: how does the next state change if this state changes? B_k is the same for the pushes.
Start: lambda at the end is the slope of the end price. Here: the direction in which the metres grow, times 1.5.
Then backwards: what costs directly in this step, plus what comes through the next state. (If a program charges the step at its end, as ours does, the direct part of the state moves to the next lambda. The idea stays the same.)
Exactly the same calculation is called backpropagation in a neural network (lecture D0, D0.G4): states are the layers, pushes are the weights. Programs such as JAX or PyTorch do it automatically for any calculation. This is called reverse-mode automatic differentiation.
In a simulator with contacts these slopes exist, but they can be useless, see C7.G10.
Always test a hand-written backward run against nudging, with a few numbers. Signs and indices are easy to get wrong, and the search then only becomes slow or stops early, without any error message.`,
  );
  H.formula(s, 'C7_eq_adjoint', null, 0.6, 2.4, 12.13, 1.3, { fs: 24 });
  cards(
    s,
    [
      ['A, B', ['Slopes of the **model**: how does the next state change with the state (A) and with the push (B)?'], X.S],
      ['The same as', ['**Backpropagation** (D0.G4). States are the layers, pushes are the weights.'], X.T],
      ['Test it', ['Compare with nudging at a few places. A wrong sign gives no error message, only a poor search.'], X.A],
    ],
    3.95,
    2.3,
    { f2: 17 },
  );

  s = D.deep(
    'C7.G2',
    'Text left',
    'How the slopes change: the second slope for free',
    [
      'Slopes say in which direction. How **far** to go depends on how the slopes themselves change.',
      'If the points are a sum of squares, there is a good estimate that needs only first slopes: **Gauss-Newton**.',
      'It leaves out the bend of each part r. This is good when the r are small or nearly straight.',
      'It says how far to go. The planner of the exercise uses it.',
    ],
    `GAUSS-NEWTON
The matrix of second slopes is called the Hessian. The exact one has the additional part 2 x sum of r_i x second slope of r_i. It may have negative directions, so that the step would go uphill. The Gauss-Newton matrix never has, because it is a sum of squares.
Our step cost has squares for the pushes, for the gap and for the limits. The metres still to go are not squared. Their bend is left out completely (zero), which is allowed: the step then depends on the other terms and on the damping (C7.G6).
Rounds of iterative LQR: 27.41 points at the start, then 25.17, 25.11, 25.11.
The table counts the rounds until a plan is within a thousandth of the best one. Plain slopes means: new number = old number - step x slope, with the same step for all numbers and rounds (lecture D0). In the bend (second 3 of the trip) the four lines are 78, 11, never, 2.
So with a lucky step, plain slopes are not bad in this easy problem. The table counts rounds, not work. Our little program for plain slopes gets them by nudging and needs 101 simulated movements for each round (two for each number, and one for the points). With a backward run a round would cost about 2.5, and a round of iterative LQR costs about 20. But the good step is close to the one with which the points explode, and it is another one after each change of the prices or of the model. With step 0.02 it is 213 and 393 rounds.
The same idea gives the Gauss-Newton and Levenberg-Marquardt methods for maps in lecture C4 and for camera calibration in C3.`,
  );
  H.formula(s, 'C7_eq_gauss', null, 5.7, 1.35, 7.03, 1.45, { fs: 20 });
  D.table(
    s,
    [
      ['Method', 'Rounds to within 0.1%'],
      ['Plain slopes, step 0.1', '42'],
      ['Plain slopes, step 0.6', '6'],
      ['Plain slopes, step 1.0', 'never: it explodes'],
      ['**Iterative LQR**, with Gauss-Newton', '**2**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [4.4, 2.63], fs: 17, rowH: 0.46 },
  );
  D.card(s, 5.7, 5.4, 7.03, 1.05);
  D.txt(s, 'The table counts rounds. A round of iterative LQR is more work. **But nobody has to search for the right step.**', { x: 5.95, y: 5.4, w: 6.55, h: 1.05, fontSize: 18, valign: 'middle' });
  src(s, OWN, 5.7, 6.55, 7.03);

  // ───────────── G3
  s = D.deep(
    'C7.G3',
    'Text left',
    'One valley, straight walls',
    [
      '//Here you meet the problem that computers solve most quickly and most surely.//',
      'The points are a square of the unknowns, the model is linear, and all limits are straight walls. This is a **quadratic program**, in short **QP**.',
      'If H has no negative directions, there is **only one valley**, and its bottom is the best. Such a problem is called convex.',
      'The best allowed point often lies at a wall.',
    ],
    `QUADRATIC PROGRAM
u is the list of all unknown numbers. H says how the points bend, q how they fall at zero. C has one line for each limit, l and h are the lower and upper values. An equation is a limit with l = h.
"No negative directions": H is positive semidefinite. With H positive definite the bottom is one single point. If H is only semidefinite, there can be a flat bottom: then many answers are equally good.
Convex means: the straight line between two allowed points is allowed, and the points on it are never above the line between their costs.
Where a robot meets QPs: sharing the forces among feet and joints (B4, B4.G5), the small correction of a safety filter (E3), and as the inner step of methods for curved problems: one replaces the problem near the present plan by a QP, solves it, and repeats. This is called sequential quadratic programming.
MIT Cheetah 3 makes its model linear on purpose, so that every plan is one convex QP (Di Carlo and others, 2018).`,
  );
  await H.fig(s, P('G3_walls'), 'Oval lines of equal points around the cheapest place, which lies outside a green region with straight walls; the best allowed point lies on a wall', { fs: 16 });
  H.formula(s, 'C7_eq_qp', null, 5.7, 5.45, 7.03, 0.95, { fs: 19 });

  s = D.deep(
    'C7.G3',
    'Text left',
    'The 4 metres as a quadratic program',
    [
      'Time fixed at 4.9 s, 49 pushes. Points: push². The equations say: arrive after 4 m, and stand still.',
      '**Without limits** it costs 1.633, nearly the exact 1.632 from C7.G1.',
      '**With limits** (push 0.9, speed 1.15) it costs 1.670. The push stays at the wall at the beginning, and the speed stays at its wall in the middle.',
      'The rest of the movement becomes different, too.',
    ],
    `THE NUMBERS
Each push lasts 0.1 s. The place after the last step is a linear function of the pushes, so everything fits the form of the slide before.
We checked the result with a second, independent program (SciPy): 1.6698 against 1.6698.
Look at the speed: the violet line is higher than the grey one before second 2, although its limit is lower. What it cannot win in the middle, it must win before.
A cut version of the grey plan would be wrong: with every push cut at 0.9 and the speed at 1.15, the robot would not arrive at 4 m. So the limits belong into the search, not behind it.
A more general rule: a plan that is best without limits says little about the best plan with limits.`,
  );
  await H.fig(s, P('G3_profile'), 'Speed and push over time, without limits in grey and with limits in violet; the violet speed is flat at 1.15 m/s in the middle, its push flat at plus and minus 0.9', {
    key: 'A limit in one place changes the plan **everywhere**.',
    src: OWN,
  });

  s = D.deep(
    'C7.G3',
    'Text top',
    'How a solver finds the bottom, and how it says “impossible”',
    ['A widely used free solver, **OSQP**, repeats three easy steps. We wrote a small version of it in 40 lines of Python with numpy, to see it work.'],
    `ADMM
The method splits the problem. Step 1: forget the walls and solve a linear system of equations. As long as rho stays the same, the matrix stays the same and is factorised only once. After each change of rho this must be done again: in the three examples of the table the matrix was factorised twice, once and 14 times. During the rounds C u may lie a little outside the walls; only z is always inside. At the end both are nearly equal. Step 2: cut the values at the walls. Step 3: y remembers how much was cut and pushes harder next time. At the end y holds the multipliers of C7.G1, with a sign: positive at an upper wall, negative at a lower wall, and either of the two for an equation.
Our numbers: 31 rounds and 0.5 ms without limits, 212 rounds and 3 ms with limits. This is a simplified version: OSQP adds a small regularisation, so that the matrix can always be inverted, it scales the problem, and it changes rho while it runs. Without that our first version did not converge at all.
The old answer as the start (warm start) saved only 12 of 210 rounds here. For the curved problem of the main part it saves much more. So measure it for your own problem.
Impossible: with at most 0.8 m/s² and 1.1 m/s, the 4 m need 5.01 s. If 4.9 s are demanded, no answer exists. Our small version ran 20,000 rounds without an end. This proves nothing. OSQP looks for a real proof: a direction v with C'v = 0 and h'v+ + l'v- < 0, up to a small tolerance (v+ are the positive entries of v, v- the negative ones). If there is such a v, no u can keep all limits, and OSQP reports it. A robot must be prepared for this answer: C7.5, plan B.
Other families: active-set methods (very good with a warm start), interior-point methods (few, expensive rounds, very exact).`,
  );
  H.formula(s, 'C7_eq_admm', null, 0.6, 2.35, 12.13, 1.05, { fs: 20 });
  D.table(
    s,
    [
      ['Our 4 m', 'Rounds', 'Time', 'Answer'],
      ['without limits', '31', '0.5 ms', '1.633'],
      ['push 0.9 m/s², speed 1.15 m/s', '212', '3.1 ms', '1.670'],
      ['push 0.8 m/s², speed 1.1 m/s', '20,000, then stopped', '276 ms', 'none exists: it needs 5.01 s'],
    ],
    { x: 0.6, y: 3.6, w: 12.13, colW: [4.1, 2.8, 1.7, 3.53], fs: 17, rowH: 0.56 },
  );
  key(s, 'A good solver has three answers: **finished, not finished in time, impossible**. The robot needs a reaction to each.', 6.0, 0.62, 17);
  src(s, OWN + ' Method: ' + H.cites('stellato2020'));

  // ───────────── G4
  s = D.deep(
    'C7.G4',
    'Text left',
    'Which numbers are unknown?',
    [
      '//Here you see three ways to turn the same movement into a list of unknown numbers.//',
      '[[a|Shooting:]] only the pushes. The model gives the places. Few unknowns.',
      '[[t|Multiple shooting:]] pushes, and the state at the start of some pieces. In the beginning the pieces do not fit together.',
      '[[s|Collocation:]] pushes and all states. The model becomes a list of equations.',
    ],
    `THREE WAYS
The name shooting comes from cannons: choose the start, look where it lands, correct.
In the last two the plan may break the laws of the model during the search: there are gaps between the pieces. The solver closes them together with the improvement of the points. Only at the end is it a movement that the machine can drive.
Advantage: one can start with a guess of places ("around the left side of the table") without knowing pushes for it. Limits for places are simple limits on unknowns. Long and unstable movements become possible, see the next slide.
Disadvantage: many more unknowns, and one needs a solver for problems with equations. These problems are large, but most entries of the matrices are zero, and good solvers use this.
Our exercise uses shooting with the reaction gains of C7.G6. This is in between: the gains keep the plan stable while it is simulated.
Direct collocation of a double pendulum or a walking robot: see the tutorial of Kelly, with examples.`,
  );
  await H.fig(s, P('G4_three'), 'Three drawings of the same movement: one arc; four pieces with gaps between them; thirteen points on a curve');

  s = D.deep(
    'C7.G4',
    'Text left',
    'Why one long shot can miss',
    [
      'Let a light stick of 1 m with a weight at its top stand on its end. A small tilt becomes 11 times as large in one second, and **1,258 times** in 2.5 seconds.',
      'So the last places react wildly to the first pushes. The slopes become huge, and rounding errors, too.',
      'Cut into **5 pieces** of half a second, each piece grows only by 2.5.',
      'Our robot on wheels has no such growth. So shooting is fine for it.',
    ],
    `GROWTH
A light stick of length 1 m that stands on its end, with a weight at the top, falls with the rate sqrt(g/l) = 3.13 per second. A small angle, at rest at the start, grows like cosh(3.13 t): 11.5 times after 1 s, 1,258 times after 2.5 s. This is true as long as the angle is small.
For the 5 pieces of 0.5 s: 2.5 each. One after the other they grow as before. But the solver never has to multiply them, because it treats the start of each piece as an unknown of its own.
The same effect exists in very deep neural networks: exploding slopes (D0). And in learned models that are used many steps in a row (D3 part 2).
Another cure: simulate with feedback, so that the errors shrink. This is what iterative LQR does (C7.G6).`,
  );
  D.table(
    s,
    [
      ['Pieces', 'Length of one', 'Growth in one piece'],
      ['1', '2.5 s', '**1,258**'],
      ['5', '0.5 s', '2.5'],
      ['10', '0.25 s', '1.3'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.7, 2.4, 2.93], fs: 18, rowH: 0.65 },
  );
  D.card(s, 5.7, 4.25, 7.03, 1.5);
  D.txt(s, 'If the machine can fall over, **cut the way into pieces**, or let the plan include corrections.', { x: 5.95, y: 4.25, w: 6.55, h: 1.5, fontSize: 19, valign: 'middle' });
  src(s, 'Own calculation, angle of the stick, start at rest.', 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G4',
    'Text left',
    'Collocation: the model as an equation between neighbours',
    [
      'Two neighbours must fit: the change of the state is the **average of both slopes** times the step h. This is the trapezoid rule.',
      'The solver gets these equations for all neighbours, together with the limits.',
      'More pieces, better answer: with 25 pieces the 4 m cost 1.642. Exact is 1.632.',
      'Each equation touches only two neighbours. So nearly all entries of the matrix are zero.',
    ],
    `TRAPEZOID RULE
h is the length of a step, f the model as a rate of change (dx/dt = f(x, u)).
Between the points the push is a straight line and the place a curve of the second order. Hermite-Simpson uses one more point in the middle of each step and gets a much smaller error with the same number of steps.
The share of entries that are not zero: 10% with 10 pieces, 2.5% with 50. A solver that does not use this would waste nearly all of its time.
After the solution always simulate the plan with a more exact model and small steps, and look at the difference. A plan can satisfy the equations at all points and still cut a corner between them, for example touch a table between two points.
The tutorial of Kelly shows four complete examples with program code.`,
  );
  H.formula(s, 'C7_eq_trap', null, 5.7, 1.4, 7.03, 1.3, { fs: 22 });
  D.table(
    s,
    [
      ['Pieces', 'Unknowns', 'Not zero', 'Cost'],
      ['4', '15', '20%', '2.048'],
      ['10', '33', '11%', '1.695'],
      ['25', '78', '5%', '1.642'],
      ['50', '153', '2.5%', '1.635'],
      ['exact', '', '', '**1.632**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.7, 1.8, 1.8, 1.73], fs: 17, rowH: 0.54 },
  );
  src(s, OWN + ' ' + H.cites('kelly2017'), 5.7, 6.55, 7.03);

  // ───────────── G5
  s = D.deep(
    'C7.G5',
    'Text left',
    'Cost to go: the best from here to the end',
    [
      '//Here you see why a short plan can be as good as a long one, if its end price is right.//',
      '**V(x)** is the smallest number of points from the state x to the goal: the **cost to go**.',
      'Bellman: the best from here = the best first step + the best from there.',
      'With an exact V, a plan of **one step** would be enough.',
    ],
    `BELLMAN
Compare with lecture D2 (part 1): there the value is a sum of rewards, and more is better. Here it is a sum of costs. It is the same equation with "min" instead of "max".
And with lecture C5 (part 1): the wave that starts at the goal calculates V for a map, with metres as the price. Dijkstra's method is Bellman's equation on a graph.
Why not always calculate V? The table grows with the number of states. x, y, heading, speed and turning speed with 50 values each are 50^5 = 312 million places, and the trolley adds two more. Bellman called this the curse of dimensionality.
MPC is a compromise: exact for 25 steps, and after that an estimate of V. In our robot the estimate is 1.5 points per metre left. In modern systems the estimate can be a learned network (lecture D2, D3).
How good must it be? With an end price of 0, the delivered look ahead of 2.5 s needs 14.0 s for the trip instead of 10.0.
The table is calculated without Webots. In Webots the robot with 1 s and the delivered end price drives past the guest and is not back after 40 s, here it comes back after 25.4 s. A short plan near its limit reacts to small differences between the two worlds. The order of the lines is the message, not the tenths.`,
  );
  H.formula(s, 'C7_eq_bellman', null, 5.7, 1.4, 7.03, 1.3, { fs: 21 });
  D.table(
    s,
    [
      ['End price per metre', 'Look ahead 1 s', 'Look ahead 2.5 s'],
      ['0', 'not after 40 s', '14.0 s'],
      ['1.5, as delivered', '25.4 s', '**10.0 s**'],
      ['4', '14.3 s', '9.4 s, but it spills'],
      ['8', '**9.3 s**', '9.0 s, but it spills'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.83, 2.1, 2.1], fs: 17, rowH: 0.56 },
  );
  D.txt(s, 'Empty café. A higher end price makes a short plan braver, and a long one too brave.', { x: 5.7, y: 5.9, w: 7.03, h: 0.6, fontSize: 16, color: X.G, valign: 'top' });
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G5',
    'Text left',
    'No limits: Bellman gives a formula',
    [
      'Linear model x’ = A x + B u, squared prices Q and R, no limits. Then V is a square, too: V = xᵀ P x.',
      'P is calculated backwards, step by step. This is the **Riccati** equation.',
      'The best push is u = −K x. The table K does not depend on x.',
      'For a long plan, K stops changing. This is LQR.',
    ],
    `RICCATI
Put V(x) = x'Px into Bellman's equation and set the slope with respect to u to zero: this gives K, and then P one step earlier.
Example: the robot on a line, x = (place, speed), Δt = 0.1 s, prices 1 for the place and 0.5 for the push (per second). K = (1.30, 1.61) after about 40 steps. This is the rule of the main part, u = -K x: push = -1.3 place - 1.6 speed.
In the picture: with a plan of 0.5 s the first gains are 0.16 and 0.05. The robot hardly reacts, like the robot with a short plan in C7.4.
Lecture A6 (A6.G6) derives LQR in continuous time, shows its stability and how to choose Q and R. So here only the connection.
Condition: the pair A, B must be controllable (or at least stabilisable), and the price Q must see every direction that does not calm down by itself (detectable).`,
  );
  await H.fig(s, P('G5_gains'), 'The two gains of the first step against the length of the plan: they grow from zero and settle at 1.30 and 1.61 after about 4 seconds');
  H.formula(s, 'C7_eq_riccati', null, 5.7, 5.1, 7.03, 1.35, { fs: 20 });
  src(s, OWN + ' ' + H.cites('kalman1960control'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G5',
    'Title only',
    'MPC without limits is LQR, if the end price is right',
    null,
    `THE CONNECTION
Row 1 and 2: a plan of only 5 steps with no end price gives a weak controller. The same 5 steps with x'Px as end price give exactly the gains of the infinite plan. This is Bellman's principle: P contains everything that comes after the end.
Row 3: 25 steps without an end price are nearly right (1.27 instead of 1.30), because the rest has little influence.
Near a limit both differ. LQR that is cut at the limit does not know that its later pushes will be cut. In the main part it passed the line by 27 cm, because it hoped for a strong brake that the floor did not give. A plan that knows the limit of the floor passed it by 12 cm, and one that also has the line as a limit stopped there.
Consequence for practice: use the P of LQR as the end price of your MPC. Then it behaves like LQR near the goal, and it respects the limits further away. This is a standard recipe (Rawlings, Mayne and Diehl, chapter 2).
For linear models with limits the MPC law is piecewise linear. For small problems one can calculate all pieces in advance and store them. This is called explicit MPC.`,
  );
  D.table(
    s,
    [
      ['Plan', 'End price', 'Gain for the place (1/s²)', 'Gain for the speed (1/s)'],
      ['5 steps', 'none', '0.16', '0.05'],
      ['5 steps', 'cost to go of LQR', '**1.30**', '**1.61**'],
      ['25 steps', 'none', '1.27', '1.58'],
      ['LQR, endless', '', '1.30', '1.61'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.8, 3.73, 2.8, 2.8], fs: 18, rowH: 0.66 },
  );
  cards(
    s,
    [
      ['Far from limits', ['With a linear model, squared prices and this end price, MPC **is** LQR. Then take LQR, it is cheaper.'], X.OK],
      ['Near a limit', ['LQR hopes for pushes that will be cut. MPC knows it before.'], RED],
    ],
    4.95,
    1.5,
    { f2: 17 },
  );
  src(s, OWN + ' ' + H.cites('rawlings2022'));

  // ───────────── G6
  s = D.deep(
    'C7.G6',
    'Title only',
    'The planner of the exercise in four steps',
    null,
    `ITERATIVE LQR
What you get: the method that drives the robot in the exercise, so that you can read planner.py.
1 = drive(), 2 = backwards(), 3 and 4 = the loop in improve().
The sign: in C7.G5 the push is -K x. Here the minus sign is already inside K, as in most papers about iterative LQR.
Step 2 is LQR of C7.G5, but the matrices A, B, Q, R are different in every step, because they are the slopes at the places of the present plan. And the prices have a first slope as well, so besides the table K there is a fixed part k.
Step 3 is the reason for the good behaviour: the correction K δx brings the new simulation back towards the old plan, if it drifts away. So an unstable machine can be planned with shooting, too (C7.G4).
Li and Todorov described it in 2004 for arm movements. Tassa, Erez and Todorov used it in 2012 for planning again and again with a humanoid in simulation.
The gains K are useful after the planning as well: between two plans the robot can correct small errors with them. Our exercise does not do this, so that the plan and the driven movement stay easy to compare.`,
  );
  H.rows(
    s,
    [
      ['1  Simulate', 'Drive the present plan in the model. This gives 25 places', X.S],
      ['2  Go back', 'From the last step to the first: how should each push change, and how should it react to an error?', X.T],
      ['3  Simulate again', 'Use the changes and the reactions. If the points do not fall, take only a part of the change', X.A],
      ['4  Repeat', 'until a round wins less than a thousandth, or after 8 rounds', X.OK],
    ],
    0.6,
    1.95,
    12.13,
    0.86,
    0.12,
    2.9,
    { f1: 20, f2: 18 },
  );
  D.txt(s, '//Here you see the method that plans in the exercise. It is called iterative LQR.//', { x: 0.6, y: 1.3, w: 12.13, h: 0.5, fontSize: 18, valign: 'middle' });
  key(s, 'Each round is an LQR problem **around the present plan**. That is why so few rounds are enough.', 5.95, 0.62, 18);
  src(s, H.cites('li2004', 'tassa2012'));

  s = D.deep(
    'C7.G6',
    'Text left',
    'One step of the backward run',
    [
      'Q(x, u) means: the price of this step plus all later points, as a square around the present plan.',
      'Its lowest place gives the change of the push: a fixed part **k**, and a reaction **K** to an error δx.',
      'The grey term uses how the **model itself bends**. With it, the method is **differential dynamic programming** (DDP). Without it, iterative LQR.',
      'Our planner leaves it out.',
    ],
    `DDP AND iLQR
V'_x and V'_xx are slope and bend of the cost to go at the next step. f_u is the slope of the model with respect to the push, f_uu its bend.
DDP is a close relative of Newton's method that uses the order in time. Near the solution the number of exact digits can double in each round. This needs smooth functions, a good start, whole steps, and limits that do not change between touched and not touched. Iterative LQR is the Gauss-Newton version (C7.G2): it needs no second slopes of the model, and Q_uu is positive if pushing has a price that bends upwards and V bends nowhere downwards.
In our robot the grey term is zero, because the next state changes evenly with the push. The model does bend in other places: heading and speed are multiplied. Our model drives each step in the direction of its middle, heading + turning x Δt/2. So the next x bends with speed and heading together by -Δt sin(this direction). Both are states: this belongs to Q_xx. With push and heading together it is -Δt²/2 sin(this direction): this belongs to Q_ux. DDP uses both, our planner uses neither.
L is the whole price of the step, with Δt inside. Near the solution it is a little slower.
In our program the prices are not a pure sum of squares: the metres still to go have no bend in our formula, and the price for being close is bent. The function returns None if Q_uu is not positive, and the program then takes a more careful step.
After k and K the slope and the bend of V are calculated for this step, and the run goes one step back. Work: proportional to the number of steps, and to the cube of the number of states and pushes.
The name DDP is from about 1970, long before iterative LQR.`,
  );
  H.formula(s, 'C7_eq_step', null, 5.7, 1.4, 7.03, 1.3, { fs: 23 });
  H.formula(s, 'C7_eq_quu', null, 5.7, 2.85, 7.03, 1.3, { fs: 23 });
  D.table(
    s,
    [
      ['', 'Iterative LQR', 'DDP'],
      ['Second slopes of the model', 'no', 'yes'],
      ['Work for one round', 'less', 'more'],
      ['Near the best plan', 'quick', 'still quicker'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [3.23, 1.9, 1.9], fs: 17, rowH: 0.52 },
  );

  s = D.deep(
    'C7.G6',
    'Title only',
    'Three details that decide whether it works',
    null,
    `DETAILS
Damping: in books it is called regularisation, in the program it is the variable stiff. It is added to the diagonal of Q_uu. Large: the change becomes small and goes straight down the slope. Small: the full step. If a round fails, the program multiplies it by 30; after a success it divides by 5. This is the idea of Levenberg and Marquardt.
Motor limits: Tassa, Mansard and Todorov (2014) showed that cutting afterwards, or a price for the limit, does not work well in general. They solve a small box problem in every step of the backward run. With two numbers this can be done by hand. Try the free solution. If it breaks a limit, the best allowed place lies on one of the four edges of the box: calculate the lowest place on each edge and take the best one. A number at its limit gets no reaction (its row in K is zero). This is what our program does. It is not enough to fix the push first and then the turn: in some of our test cases this gave full braking where full push was right.
Limits for places: iterative LQR does not know them. We use steep prices and the check at the end. More exact ways add multipliers (augmented Lagrangian) or barriers. Then one is close to a general solver.
These three things cost more lines in planner.py than the method itself. This is typical.`,
  );
  cards(
    s,
    [
      ['Damping', ['The squares are true only near the plan. If a round fails, a number on the diagonal makes the next change **smaller and more careful**.'], X.S],
      ['Motor limits', ['They are kept **inside** the backward run: it looks at the four edges of what is allowed and takes the best place. A number at its limit does not react.'], X.A],
      ['Limits for places', ['The method knows none. We use **steep prices** and a **check** at the end. Special solvers can do it exactly.'], RED],
    ],
    1.4,
    3.5,
    { f2: 18 },
  );
  key(s, 'Cutting the pushes only afterwards is in general not efficient: the search never learns that they were cut.', 5.2, 0.95, 19);
  src(s, H.cites('tassa2014'));

  // ───────────── G7
  s = D.deep(
    'C7.G7',
    'Text left',
    'The same plan, found with slopes and with dice',
    [
      '//Here you see both families of methods on the same problem, counted in simulated movements.//',
      '[[t|Slopes:]] 14.24 points after 3 rounds. They take as long as about **60** movements.',
      '[[a|MPPI]]: 14.33 after one round of 500 movements, 14.25 after 12 rounds.',
      '[[s|CEM]]: 14.62 after 200 movements, 14.27 after 6,000.',
      'All three come to the same place. The way there costs very different amounts.',
    ],
    `ONE PLAN
Situation: second 3 of the trip, at the end of the counter, without the trolley, first guess "all pushes zero": the robot rolls on at 1.05 m/s (15.37 points).
Iterative LQR: one backward run with all its matrices takes as long as about 15 simulated movements. One, two and three rounds are about 20, 40 and 56 movements.
MPPI: each of the 500 movements gets the weight e^(-(points - best)/λ), and the new plan is the weighted average. λ (the temperature) says how much better a movement must be to count more. CEM, the cross-entropy method: take the best 20 of 200, and use their mean and their spread for the next throw.
Shaded: the lowest and the highest of ten repetitions.
A fair comparison: we tried 18 settings of MPPI and show the best one (λ = 0.1, spread 0.15 m/s² and 0.4 rad/s², neighbouring steps thrown similarly). The settings of CEM were not tuned as much.
Why 20 times: MPPI is within half a percent after 1,000 movements.
The counting is not the whole truth: on a graphics chip 500 movements can be simulated at the same time, the backward run cannot be divided like this.`,
  );
  await H.fig(s, P('G7_dice'), 'Points of the plan against the number of simulated movements, on a logarithmic scale: slopes fall to 14.24 within the work of 56 movements, MPPI reaches 14.25 after some thousand, CEM 14.27', {
    key: 'With a **smooth** price list and model, slopes need about **20 times** less work here.',
    src: OWN + ' ' + H.cites('williams2017'),
    fs: 17,
  });

  s = D.deep(
    'C7.G7',
    'Title only',
    'When do dice win?',
    null,
    `CHOOSING BETWEEN THEM
Spread of the dice: with four times the spread (0.6 m/s² and 1.5 rad/s²) and the same temperature, MPPI made the plan worse: 17.5 points after the last round, 15.4 at the start (mean of ten repetitions). The average of many wild movements is again a wild movement. So the settings belong to the method.
Limits: our MPPI cuts every throw at 2 m/s² and 8 rad/s². An average of allowed pushes is allowed, too. This does not work for places: the average of two free ways can go through a table.
Jumps: "touched, 1,000 points" has slope zero almost everywhere and a jump in one place. Slopes see nothing, dice see it.
Contacts: see C7.G10.
Several valleys: dice can jump over a small hill, but the average of "left" and "right" goes through the table. CEM usually decides for one side after some rounds.
Howell and others (2022) compare iterative LQG, gradient descent and a very simple sampler ("take the best of N") in the same program with robots in MuJoCo. The simplest one is surprisingly good, if the search always starts from the old plan.
A mixture is common: dice for a rough plan, slopes for the end.`,
  );
  D.table(
    s,
    [
      ['Question', 'Slopes (iterative LQR, QP)', 'Dice (MPPI, CEM)'],
      ['Price list may jump?', 'no', '**yes**'],
      ['Model may be a black box?', 'no, it needs slopes', '**yes**'],
      ['Limits of the motors?', '**yes**', '**yes**, by cutting each throw'],
      ['Limits for places?', '**yes**, with a suitable solver', 'a price, or throw plans away'],
      ['Many pushes or joints?', '**good**', 'needs many more movements'],
      ['Runs on a graphics chip?', 'partly', '**very well**'],
      ['What must be tuned?', 'damping, first guess', 'spread, temperature, number'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 4.3, 4.13], fs: 17.5, rowH: 0.62 },
  );
  key(s, 'Four times too much spread, and our MPPI plan got **worse** than the first guess. The settings are part of the method.', 5.95, 0.62, 17);
  src(s, OWN + ' ' + H.cites('howell2022'));

  // ───────────── G8
  s = D.deep(
    'C7.G8',
    'Text left',
    'Will there still be a plan next time?',
    [
      '//Here you see how a robot can plan itself into a corner, and how one avoids it.//',
      'At 1 m/s on the slippery floor, stopping takes 1.02 m and 2 seconds.',
      'A plan of 0.8 s first sees the wall when it is 0.8 m away. There is still a plan that touches nothing: brake, and be 16 cm before the wall.',
      'But then the robot still rolls at 0.6 m/s. Soon **no plan** is allowed any more.',
      'We want: if there is a plan now, there is one at the next step, too. This is called **recursive feasibility**.',
    ],
    `RECURSIVE FEASIBILITY
Braking with 0.49 m/s² for 0.8 s: 0.8 - 0.5 x 0.49 x 0.64 = 0.64 m, and the speed falls from 1 to 0.61 m/s. So the plan is allowed at this moment, although the robot can no longer stop in time.
Two repairs.
First: a longer plan. It must be longer than the time to stand still from the highest speed: here 1/0.49 = 2.04 s, and it must see the obstacle before 1.02 m. The lower robot in the picture plans 2.5 s.
Second, better: demand that each plan ends in a safe state, for example at rest, or where a known controller can go on for ever without breaking a limit. Such a set of states is called a terminal set. Then the old plan without its first step, plus "stay there", is always an allowed plan for the next time. So there is always one.
This proof holds only if the model is exact and nobody else changes the world. With errors one needs a margin (C7.G9).
For a car the safe end could be a complete stop at the side of the road: a plan is accepted only together with it.
Our exercise does not demand it. In 5 of 100 trips with the hesitating trolley it had to brake so hard that the soup ran over. Now you know why.`,
  );
  await H.fig(s, P('G8_too_late'), 'Two robots at 1 m/s on a slippery floor: with a plan of 0.8 s braking covers 0.64 m and the robot still rolls at 0.6 m/s; with a plan of 2.5 s it stands still after 1.02 m, before the wall', {
    key: 'Every plan should end with a **way out** that is possible.',
    src: OWN,
  });

  s = D.deep(
    'C7.G8',
    'Text left',
    'Does it reach the goal at all? A proof with the end price',
    [
      'A good plan now does not promise a good movement later.',
      'A condition that is enough: at the end, a rule κ makes the end price **fall at least by what the step costs**.',
      'If κ also keeps all limits there, and only standing at the goal costs nothing, the best points fall at every step: the robot comes nearer and nearer to the goal.',
      'The points are a Lyapunov function (A6).',
    ],
    `STABILITY OF MPC
Why a proof is needed: the robot drives only the first step of each plan and throws the end away.
The argument in one breath: take the best plan at this moment, remove its first step, and add one step with κ at the end. This is an allowed plan for the next moment. Its points are the old ones, minus the step that was driven, plus something that the condition makes zero or negative. The best plan for the next moment is at least as good. So the best points fall at least by the price of the driven step.
Conditions: there is an allowed plan at the start; the step price is zero only at the goal and larger everywhere else; the model is exact; the best plan is really found, or at least one that is better by a fixed part of the step price; the plan ends in a terminal set as on the slide before, and κ keeps the state inside it.
Without the second condition the proof says nothing: with all prices zero the inequality is true, and the robot may stay where it is.
The result is "it comes as near as you like", not "it is there after 10 seconds".
Way 1: the terminal condition x_N = goal. Simple, but the plan must be long enough to reach it.
Way 2: end price = P of LQR near the goal (C7.G5), and an end region in which LQR breaks no limit.
Way 3: no end condition, but a plan that is long enough. This also works under some conditions, and it is often used.
Mayne and others (2000) sorted all this. The book of Rawlings, Mayne and Diehl explains it from the beginning.
Our end price, 1.5 times the metres, fulfils no such condition. We have only tests.`,
  );
  H.formula(s, 'C7_eq_decrease', null, 5.7, 1.4, 7.03, 1.25, { fs: 21 });
  H.rows(
    s,
    [
      ['End at the goal', 'simple; the plan must be long', X.T],
      ['LQR price and region', 'short plans can do', X.S],
      ['A long plan, no condition', 'often used; it needs tests', X.A],
    ],
    5.7,
    2.85,
    7.03,
    0.85,
    0.12,
    3.3,
    { f1: 17, f2: 16 },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.68);
  D.txt(s, 'It needs an **exact model**. Reality needs a margin.', { x: 5.95, y: 5.8, w: 6.55, h: 0.68, fontSize: 17, valign: 'middle' });
  src(s, H.cites('mayne2000', 'rawlings2022'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G8',
    'Text left',
    'Soft limits: a broken wish instead of no answer',
    [
      '“Impossible” leaves the robot without a push. So one allows a limit to be broken by **s**, at a high price.',
      'If the limit can be kept, s should stay zero. A **linear** price does this, if it is larger than the multiplier of the limit (C7.G1).',
      'A square alone does not guarantee this. It usually lets the limit be broken a little.',
      'Motor limits stay hard. If hard limits contradict each other, there is still no answer.',
    ],
    `SLACK
s is called a slack variable. The formula shows one limit. With several limits each one gets its own s and its own price. If they share one s, ρ1 must be larger than the sum of the multipliers.
The linear part is an exact penalty: with ρ1 above the multiplier, the soft problem has the same solution as the hard one. This is a theorem for convex problems in which the hard problem has a solution; for curved problems it holds near a good minimum. The square part makes the solution smooth and spreads a violation over several steps.
A square alone: with one limit whose multiplier is above zero, the soft answer always breaks it a little. With several limits one cannot say which: make (x+y)²/2 + y²/2 - x - 5y small with x ≤ 0 and y ≤ 0. The answer is (0, 0), with the multipliers 1 and 5. With the prices x²/2 and y²/2 for the broken part it is (-1, 2): y breaks its limit, x does not.
What to soften: gaps, comfort, speed limits of the house, temperature. What not: motor torque (physics does it anyway), and grip (the floor does it anyway, and the plan must know it).
And touching a person is never a matter of price. If the soft plan breaks such a limit, the program must not drive it, but go to plan B.
Our exercise: closer than 10 cm costs 500 x missing² per second. This is a square without a linear part. That is why plans can come a little closer than 10 cm, and why there is a check at the end.
Log s in a real robot. If it is often above zero, either the limits or the model are wrong.`,
  );
  H.formula(s, 'C7_eq_soft', null, 5.7, 1.4, 7.03, 1.25, { fs: 20 });
  D.table(
    s,
    [
      ['Limit', 'Soft or hard?'],
      ['Motor push', 'hard: it cannot give more'],
      ['A gap of 40 cm to a table', 'soft: a wish'],
      ['Soup under 15°', 'soft with a high price, or hard'],
      ['Touching a person', 'hard, and a separate watchman'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.3, 3.73], fs: 17, rowH: 0.62 },
  );

  // ───────────── G9
  s = D.deep(
    'C7.G9',
    'Text left',
    'How wrong may the model be?',
    [
      '//Here you see what a wrong number in the model costs, and three ways to live with it.//',
      'The real grip is 0.05. We let the plan assume other values, 100 trips each.',
      'Between 0.04 and 0.06 all bowls arrive. At 0.08 only 78 do.',
      'From 0.1 on it is nearly the same how wrong it is: the plan is then sure that the floor holds.',
      'So the error matters **near the limit**, not everywhere.',
    ],
    `THE SAME MISTAKE, SMALL AND LARGE
Calculated without Webots, slippery floor, the trolley crosses. In Webots the same experiment gives 42 (assumed grip 0.6) and 93 (assumed grip 0.05) of 100. The real simulator is harder: its wheels slip in more complicated ways, and the soup swings differently.
At 0.03 only 88 arrive: the robot is so careful that it crawls through the crossing (14.7 s on average) and meets the trolley more often.
The trip takes 13.1 s with 0.04, 12.3 s with 0.05 and 11.4 s with 0.1.
Why is the curve flat above 0.1? The robot asks for at most 2 m/s² because of its motors and prices. It seldom asks for more than 1 m/s², which is grip 0.1. Above this, the assumed grip changes nothing in the plan.
A study of this kind is called a sensitivity analysis. Do it for every number of your model that you had to guess.`,
  );
  await H.fig(s, P('G9_belief'), 'Bowls served full of 100 against the grip that the plan assumes: 88 at 0.03, 100 between 0.04 and 0.06, 78 at 0.08, about 62 from 0.1 upwards', {
    key: 'Find out which numbers of the model matter. **Measure those.**',
    src: OWN,
  });

  s = D.deep(
    'C7.G9',
    'Text left',
    'Learn the lasting error, and plan with it',
    [
      'If a slope pushes all the time, a controller without memory of the error leaves an **offset**.',
      'Repair: add an unknown push **d** to the model. Correct it with each measurement, by a part L of the miss.',
      'The next plan works against d. If estimate and robot come to rest away from the limits, the offset goes to zero.',
      'It does the same job as the I in PID.',
    ],
    `OFFSET-FREE MPC
The hat over d in the formula means: estimated. The equation reads: next state = model + effect of the estimated disturbance; the estimate is corrected by L times (measured minus expected).
B_d says how d acts on the state. For a push on a line and a step of 0.1 s: d changes the place by 0.005 d and the speed by 0.1 d. This is a simple observer. A Kalman filter (lecture C3 part 2) chooses L from the noise.
Example: a floor that falls by 1% pulls the robot with 0.1 m/s². The plan without d assumes that it stands still with push zero. It drifts away, sees the error, corrects, and ends a little beside the goal, because the price of pushing and the price of the error come to a balance there. With d it knows that it must push 0.1 m/s² all the time.
The conditions (Rawlings, Mayne and Diehl, Lemma 1.10): d and the state can be told apart from the measurements; there are as many disturbances as measured values; the goal can be reached, and the plan aims at the push that holds the robot there (here minus 0.1 m/s²), not at push zero; the closed loop is stable, the measured values come to rest, and no limit is active there.
That the estimate settles is not automatic. For our example the error of d is multiplied in each step by 1 - L B_d. L = (0, 5) gives 0.5: it dies out. L = (0, 20) gives -1: it swings for ever. L = (0, 30) gives -2: it grows.
More disturbances than measured values cannot be learned.
Not every error is a push. A wrong grip is an error in a limit. The next slide treats it.
The learning may also be done by a network that predicts the rest that the model does not explain (lecture D3 part 2).`,
  );
  H.formula(s, 'C7_eq_offset', null, 5.7, 1.4, 7.03, 1.35, { fs: 17 });
  H.rows(
    s,
    [
      ['Margin', 'Plan with less grip and more room than you measured', X.OK],
      ['Tube', 'Calculate how far errors can carry the robot, and keep this distance from every limit', X.T],
      ['Learn it', 'Estimate the error while driving, and plan with it', X.A],
      ['Many worlds', 'Plan one movement that is good on several floors', X.S],
    ],
    5.7,
    2.95,
    7.03,
    0.78,
    0.1,
    1.75,
    { f1: 17, f2: 15 },
  );
  src(s, H.cites('rawlings2022'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G9',
    'Text left',
    'From the miss to the grip, on paper',
    [
      'The plan asked for **1.2 m/s²** to the side. After 0.4 s the robot is 5 cm too far out.',
      'Miss = ½ · missing push · t².',
      'So 0.05 = ½ · missing · 0.16. The missing push is **0.625 m/s²**.',
      'The floor gave 1.2 − 0.625 = 0.575 m/s²: a grip of **0.06**.',
      'This holds only if the wheels slipped to the side the whole time.',
    ],
    `ESTIMATE THE GRIP
0.575 / 9.81 = 0.0586. The numbers are an example, close to the situation of the main part.
It also needs the right speed at the start, and no braking or pushing at the same time. If the robot brakes and turns together, one needs the miss in both directions: missing push forwards and to the side, and the grip is the length of what the floor gave.
When is this allowed? Only if the wheels really slipped. If the robot asked for less than the floor can give, the miss is small and says only: the grip is at least as large as what was used. So one learns the limit only by touching it.
That is a dilemma: to know the grip, one must slip a little; to be safe, one must not. Cars use the small slip of the tyre before it slides; a robot can do a short brake test when it is alone.
And the estimate must be able to go up again. But "no miss" is no proof that the floor has become better. So the following is only a rule of thumb, and one has to test it. A simple rule: let the assumed grip rise slowly towards 0.6 while no miss is seen, for example by 0.01 per second. The next puddle brings it down at once. Quick down, slow up.
Lecture C8 treats the general question: when is it worth doing something only to learn?`,
  );
  H.big(s, 5.7, 1.4, 3.42, '1.2 m/s²', 'the plan asked for', X.T, 1.45);
  H.big(s, 9.31, 1.4, 3.42, '0.575 m/s²', 'the floor gave', RED, 1.45);
  D.table(
    s,
    [
      ['What it sees', 'What the next plan assumes'],
      ['a miss in a bend or while braking', 'the measured grip, less a margin'],
      ['no miss, small pushes', 'nothing new: no limit touched'],
      ['no miss for a long time', 'a little more (rule of thumb)'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [3.3, 3.73], fs: 16.5, rowH: 0.68 },
  );
  D.card(s, 5.7, 6.0, 7.03, 0.5);
  D.txt(s, 'Trust is lost **quickly** and comes back **slowly**.', { x: 5.95, y: 6.0, w: 6.55, h: 0.5, fontSize: 17, valign: 'middle' });
  src(s, OWN, 5.7, 6.55, 7.03);

  // ───────────── G10
  s = D.deep(
    'C7.G10',
    'Text left',
    'Without contact there is no slope',
    [
      '//Here you see why planning with contact is hard: feet, hands, and everything that is pushed.//',
      'A finger shall push a cup by 5 cm. The cup stands 10 cm away.',
      'The finger moves by 3 cm. The cup does not move. Slope: **zero**. The search stops, before anything has begun.',
      'If the contact is made **soft** in the model, a small force works already at a distance. Now there is a slope.',
    ],
    `CONTACT
The conditions in the box: φ is the gap between two bodies, λ the force between them. The gap cannot be negative. The force can only push. And one of the two is always zero: no gap, or no force. This is called complementarity. It is also used in simulators (lecture C2).
Numbers of our example, slope of the points (place of the cup minus 5 cm, squared): hard contact: 0 at 0, 5 and 8 cm. Soft contact with a width of 2 cm: -0.0007, -0.007, -0.024.
Price of softness: the plan assumes a force through the air. So one begins soft and makes the contact harder in every round.
Suh and others (2022) show that slopes of simulators with contact can lead to worse results than dice, although the slopes are exact.`,
  );
  await H.fig(s, P('G10_slope'), 'Points against the movement of the finger: hard contact is flat until 10 cm and then falls; soft contact falls from the beginning');
  H.formula(s, 'C7_eq_contact', '[[k|φ]]: gap.  [[a|λ]]: force', 5.7, 5.1, 7.03, 1.25, { fs: 21, split: 5.0, size: 16 });
  src(s, OWN + ' ' + H.cites('suh2022'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G10',
    'Title only',
    'Four ways to plan with contact',
    null,
    `FOUR WAYS
Fixed order: a person or a gait says which foot stands when. Then the remaining problem is smooth, often even a quadratic program for the forces of the feet. MIT Cheetah 3 works like this.
Complementarity inside the search: Posa, Cantu and Tedrake (2014). The search finds by itself when a foot touches. Powerful, but slow and sensitive to the first guess.
Soft contact: iterative LQR with the simulator MuJoCo, whose contacts are a little soft anyway (Tassa 2012).
Dice: need no slope at all.
Learning (D2) is a fifth way: the many trials are done before, and the order of contacts comes out of them.
In our café the only contact is between wheel and floor, and it never opens. So one circle of grip is enough (C7.2). The planning of steps and grasps is a topic of B2, B3 and B4.`,
  );
  D.table(
    s,
    [
      ['Way', 'Idea', 'Good for', 'Weak point'],
      ['**Fixed order**', 'a person says which foot stands when', 'walking on flat ground', 'nothing new can happen'],
      ['**Gap × force = 0**', 'the condition is part of the search', 'finding the order itself', 'slow, needs a good first guess'],
      ['**Soft contact**', 'a small force before the touch', 'slopes everywhere', 'assumes a force through air'],
      ['**Dice**', 'try many movements', 'any simulator', 'many joints need very many trials'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.6, 3.5, 2.83, 3.2], fs: 17, rowH: [0.55, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'The hard question of contact is not “how strongly?” but “**what touches when?**”', 5.5, 0.85, 19);
  src(s, H.cites('posa2014', 'dicarlo2018', 'tassa2012', 'howell2022'));

  // ───────────── G11
  s = D.deep(
    'C7.G11',
    'Text left',
    'One round per plan can be enough',
    [
      '//Here you see how a planner becomes quick enough for a moving machine.//',
      'With a warm start, the old plan is nearly right. So do only **one round** and drive.',
      'If a round is slow (fast machine, large model), the next measurement comes before a second round is finished. It often brings more.',
      'In 100 trips we see **no clear difference** between one round and eight.',
    ],
    `REAL-TIME ITERATION
The first plan of each trip is an ordinary one: two guesses, up to 8 rounds, and the check. After that only the old plan is the first guess, no map, no braking guess: 1 round: 94 of 100 bowls full, 2 rounds: 92, up to 8 rounds: 90. The difference is within the luck of 100 trips. Calculated without Webots, with the colleague who stops now and then. This robot also has no check for touching at the end. So the experiment says something about the number of rounds, not about the delivered program.
With the two other guesses and up to 8 rounds each the time per plan is about 16 ms in Webots.
Diehl, Bock and Schlöder (2005) call it real-time iteration. They also split each round: most of the work (slopes, matrices) is done before the measurement arrives. When it is there, only a small rest is left, so the answer comes almost at once.
The name says it: the iteration runs in real time together with the machine.
When it fails: after a large surprise the old plan is far from the new best one. Then one round is not enough. A good program notices that the points did not fall as expected, and uses more rounds or another guess.`,
  );
  await H.fig(s, P('G11_rounds'), 'Three cards: 1 round 94 of 100 bowls full in 0.8 ms per plan, 2 rounds 92, up to 8 rounds 90 of 100 in 1.3 ms', {
    key: 'A fresh, rough plan can beat an old, exact one.',
    src: OWN + ' ' + H.cites('diehl2005'),
  });

  s = D.deep(
    'C7.G11',
    'Text left',
    'What makes a plan expensive?',
    [
      'One round: twice as many **steps**, twice the work. Longer plans often need more rounds, too.',
      'With the **states** x it grows much faster: twice as many mean up to eight times the work.',
      'So a humanoid is hard, and a long plan is only slow.',
      'Coarse steps at the end help: 0.1 s for the near part, 0.5 s for the far part.',
    ],
    `SOLVING TIME
Measured on our laptop in plain Python, for 50 moments of one trip in the empty café. Each plan starts from three first guesses, as in the exercise, and the table counts the rounds of all three together. Each plan was made five times, and the shortest time counts. The longest of the 50 plans: 1.4, 3.5, 14, 47 and 105 ms.
In Webots the plan of 2.5 s takes 16 ms on average, because the simulator works at the same time.
Divide time by rounds and steps: always about 0.03 ms. So one round grows evenly with the length. The three guesses have at most 8 rounds each, so 24 is the end.
Why evenly? The backward run does the same small calculation for each step. A program that puts all steps into one full matrix would need up to 1,000 times the work for 10 times the length. So use a solver that knows the order in time.
Cube of the states: matrices of size n x n are multiplied and solved in each step.
A compiled language does the same calculation many times faster than plain Python. Our program is slow on purpose: everybody can read it.
Other means: fewer states (a walking robot as one body with four forces), several plans at the same time for several first guesses, fixed memory, code that a program writes for one special problem (CVXGEN on rockets, Blackmore 2016).`,
  );
  D.table(
    s,
    [
      ['Look ahead', 'Numbers', 'Rounds', 'Time for one plan'],
      ['0.5 s', '10', '7', '1.0 ms'],
      ['1 s', '20', '8', '2.3 ms'],
      ['2.5 s', '50', '13', '9.6 ms'],
      ['5 s', '100', '21', '34 ms'],
      ['10 s', '200', '24', '87 ms'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.7, 1.5, 1.4, 2.43], fs: 18, rowH: 0.62 },
  );
  D.card(s, 5.7, 5.3, 7.03, 1.15);
  D.txt(s, 'What counts for safety is the **longest** time, not the average one.', { x: 5.95, y: 5.3, w: 6.55, h: 1.15, fontSize: 19, valign: 'middle' });
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.deep(
    'C7.G11',
    'Title only',
    'Which program do I take for my own robot?',
    null,
    `TOOLS
December 2026. All of these can be used free of charge; look at the licence before you put one into a product.
OSQP: quadratic programs, many languages, warm start, says when a problem has no answer.
Nav2 MPPI: a ready controller for robots on wheels in ROS 2 (lecture B1). You only write or choose the prices. Its default: 1,000 movements of 2.8 seconds.
MuJoCo MPC, from the paper of Howell and others: several planners in one window, robots in the simulator, sliders for the prices. The best place to play with everything in this lecture.
Own iterative LQR: some hundred lines, as in our exercise. Good for learning, and for small systems.
Before you write anything, write down: the number of states and pushes, the limits, the time that you have for a plan, and what happens if there is none.
We have not tested these programs for this lecture, except our own.`,
  );
  D.table(
    s,
    [
      ['My problem', 'Look at', 'You bring'],
      ['Squares, linear model, limits', 'a QP solver, for example OSQP', 'matrices'],
      ['A robot on wheels in ROS 2', 'the MPPI controller of Nav2', 'prices and settings'],
      ['A robot in a simulator, to try things out', 'MuJoCo MPC', 'a robot model and prices'],
      ['Curved model, limits everywhere', 'collocation with a general solver', 'equations, a good first guess'],
      ['Small, and I want to understand it', 'your own iterative LQR', 'patience, and planner.py'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.6, 4.4, 3.13], fs: 17.5, rowH: 0.66 },
  );
  key(s, 'First write down: how many states, which limits, how much time, **and what happens if there is no plan**.', 5.7, 0.85, 18);
  src(s, 'December 2026. ' + H.cites('stellato2020', 'nav2_mppi', 'howell2022', 'kelly2017'));

  await D.save(require('path').join(__dirname, '../decks/C7_Which_Movement_Is_the_Best.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
