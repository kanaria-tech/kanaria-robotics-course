// Lecture C8 "How sure is sure enough?", one deck.   node C8/C8_deck.js   ->  decks/C8_How_Sure_Is_Sure_Enough.pptx
// Order: opening, C8.1 to C8.6, exercise, wrap-up, Go deeper (C8.G1 to C8.G12).
// Numbers: C8/C8_numbers.py, C8/C8_explore.py, C8/C8_webots_experiments.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('C8', 'How sure is sure enough?', 0, 'C8_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text
const RED = 'C5281C';
const P = (n) => A + 'C8_' + n + '.png';
const M = (n) => G + 'C8_' + n + '.gif';
const OWN = 'Own calculation, source/C8.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (s|m|cm|bits?|looks?|min)(?![a-z])/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
const _slide = D.slide,
  _txt = D.txt;
D.slide = (layout, title, body, notes) => _slide(layout, title, nb(body), notes);
D.txt = (s, t, o) => _txt(s, nb(t), o);

// picture on the right, one key sentence in a card below it (never higher than 1.2 in)
const fig = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    h = (7.03 * (m.pageHeight || m.height)) / m.width,
    y = 1.35 + h + 0.12,
    ch = Math.min(1.2, (o.src ? 6.45 : 6.6) - y);
  D.img(s, file, 5.7, 1.35, 7.03, h, alt);
  if (o.key && ch < 0.4) throw new Error(`picture too high for a key sentence: ${file}`);
  if (o.key) {
    D.card(s, 5.7, y, 7.03, ch);
    D.txt(s, o.key, { x: 5.95, y, w: 6.55, h: ch, fontSize: o.fs || (ch > 1 ? 20 : 18), valign: 'middle' });
  }
  if (o.src) src(s, o.src, 5.7, 6.55, 7.03);
};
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
    D.card(s, x, y, w, h);
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.18, w: w - 0.5, h: 0.45, fontSize: o.f1 || 21, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.75, w: w - 0.5, h: h - 0.9, fontSize: o.f2 || 17, paraSpaceAfter: 6 });
  });
};
// three possible answers for "Predict first"
const choices = (s, list, y = 2.75, h = 0.95, step = 1.1) =>
  list.forEach((t, i) => {
    D.card(s, 0.6, y + i * step, 12.13, h);
    D.dot(s, 0.85, y + i * step + (h - 0.6) / 2, 0.6, X.A, 'ABC'[i], { fs: 20 });
    D.txt(s, t, { x: 1.75, y: y + i * step, w: 10.7, h, fontSize: 19, valign: 'middle' });
  });
const ask = (s, t, y = 1.35, h = 1.2) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: 21, valign: 'middle' });
};

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    'How sure is sure enough?',
    ['Introduction to Robotics, lecture C8', 'Deciding under uncertainty'],
    `WELCOME (2 min)
The picture shows one robot twice. It stands in one of the two halls, but it does not know in which one. The violet columns are its belief.
First question to the class: "You leave the house. Did you lock the door? How sure must you be before you walk on?" Collect two answers. Usually somebody says: "It depends on what could happen." This is the whole lecture: how sure you must be depends on the price of the mistake and on the price of going back.
Lecture C3 answered "where am I, and how sure am I?". Today: what do I do with this answer?
Mathematics: percent, multiplication, and an average. Everything else is explained when it comes.

200 MINUTES (four hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 50 min: opening 9, C8.1 22, C8.2 up to "An unlikely case can decide" 19.
Hour 2, 48 min: rest of C8.2 5, C8.3 34, C8.4 up to "Three places to look from" 9.
Hour 3, 50 min: rest of C8.4 23, C8.5 up to "Your turn" 27.
Hour 4, 47 min: rest of C8.5 8, C8.6 26, exercise 4, end 9.
The exercise is homework or a laboratory lesson. The slide with its results opens the lesson after it.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, C8.G1 to C8.G12) are for readers who want the general methods with their formulas. The main slides never need them.

90 MINUTES
Opening 6: title, questions, job. C8.1 16: without the scan, the prediction and "Probably north". C8.2 16: without the prediction, the unlikely case and "Who chooses the prices?". C8.3 23: without the prediction, the fixed number, the bad camera and the bad evening. C8.4 9: opener, wall, bits, two explorers. C8.5 11: opener, list, tree, policy. C8.6 7: opener, asking, the same place. End 2: sentences to take home.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud.
C8.1 repeats the belief from C3 with the smallest possible example: two halls. C8.2 adds prices. C8.3 answers the question of the title. C8.4 asks where to look, C8.5 how such a plan is written down, and C8.6 when somebody else should help.`,
  );
  H.roadmap(
    s,
    [
      ['C8.1', 'Where am I, if two halls look the same?', 'A belief instead of a place', '22 min', X.T],
      ['C8.2', 'What does a mistake cost?', 'Prices, and the average over many evenings', '24 min', RED],
      ['C8.3', 'Is one more look worth its time?', 'When to look again, and when to stop', '34 min', X.S],
      ['C8.4', 'Where should it look?', 'Information, the next picture, an unknown building', '32 min', X.OK],
      ['C8.5', 'What does a plan with “if” look like?', 'Trees, and a rule for every belief', '35 min', X.A],
      ['C8.6', 'When should it ask, or give up?', 'Help, and beliefs that are too sure', '26 min', AMB],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: a box, and two halls that look the same',
    [
      'It is night in the museum of C4. A guard robot carries a box to the **workshop** in the west wing.',
      'It was switched off and on again. Now it stands in the **north hall** or in the **south hall**. To its laser both look the same.',
      'In the north the way is to the **right**, in the south to the **left**.',
      'The other side leads into the closed east wing: **alarm**.',
    ],
    `THE JOB (3 min)
This example runs through the whole lecture, and it is also the exercise. It is the museum of lecture C4, where "Two places that look alike" ended with the promise to come back to it.
Let two students play it: they stand opposite each other, both look at the table in the middle. "West" is the window side. One must point to the right, the other to the left. The same words "turn right" are correct for one and wrong for the other.
The robot faces the office wall in both cases. From the north hall the west wing is on its right, from the south hall on its left.
Only the exhibit behind the robot is different: a statue in the north, a vase in the south. To see it, the robot has to turn round and use its camera. This takes time, and the light is bad.
All numbers of this story are invented. They are chosen so that one can calculate everything exactly.`,
  );
  await fig(s, P('opening_job'), 'Plan of the museum: two halls north and south of an office; the workshop is in the west, the alarm in the east; west is on the right from the north hall and on the left from the south hall', {
    key: 'Same scan, same robot, but **opposite actions**. A wrong guess wakes up the guard.',
  });

  s = D.slide(
    'Text left',
    'From a belief to an action',
    [
      'A sensor gives an **answer**. It can be wrong.',
      'Lecture C3 turned answers into a **belief**: how sure is the robot of each possible place?',
      'A belief is still no decision. With 80% for the north, should it go? Look again? Ask somebody?',
      'For this step the robot needs one thing more: **prices**.',
    ],
    `THE STEP OF TODAY (2 min)
The first two boxes are lecture C3. Today is the third box and the arrow back.
Ask: "A weather forecast says 30% rain. Do you take an umbrella?" The forecast is the same for everybody, the decision is not. A person with a paper bag full of books decides differently from a person with a rain jacket.
The arrow back is the special thing about a robot: it can buy more information. A look is an action, too. It does not bring the box nearer to the workshop, and still it can be the best next action.`,
  );
  await fig(s, P('opening_loop'), 'Diagram: answer, belief, action; an arrow goes back from the action to a new look; prices of a look, a mistake and a question go into the action', {
    key: 'The robot can choose what to look at next: **looking is an action**.',
  });

  D.courseMap(
    'C8',
    `COURSE MAP (1 min)
Needed from before: the rule of Bayes and counting (C3 part 2), the museum with its two halls (C4 part 1), the price of a way (C5 part 1).
C6 decides what happens next when the robot knows enough. C7 finds the best motion. C8 decides when the robot does not know enough.
What comes after: self-driving cars (C9), which view next for a grasp (D1), learning a rule by trying (D2 part 1), when a robot asks a person (E2), and why safety is not decided by a belief alone (E3).`,
  );

  // ═════════════════════════════ C8.1
  D.section('C8.1  A belief instead of a place', 'C8.1');
  s = opener(
    'C8.1',
    'Where am I, if two halls look the same?',
    ['The robot does not choose one hall. It keeps both, each with a number.'],
    'About 22 minutes',
    `TOPIC C8.1 (1 min)
Goal: a belief is a list of possible places with numbers that add up to 100%. Each answer of the camera changes these numbers. For readers of C3 part 2 this is a repetition with a smaller example.`,
  );
  await D.fit(s, P('topic1_opener'), 7.5, 0.95, 5.3, 5.5, 'Plan of the museum with the robot in both halls, 50% each');

  s = D.slide(
    'Text left',
    'Two halls, one picture for the laser',
    [
      'The laser of the robot measures distances at the height of a knee.',
      'In both halls it finds the same walls, the same openings, and one exhibit on the same kind of **base**. The figure on the base is above the laser.',
      'The two scans differ only by the error of the laser, 5 cm.',
      'More scans from here bring nothing.',
    ],
    `ONE SCAN, TWO HALLS (2 min)
The two pictures are simulated scans in the map of lecture C4: 90 beams, up to 3.5 m, error 5 cm. For the pictures the robot faces the exhibit. We gave both exhibits the same base. Without the error of the laser the two scans would be equal.
Let the class look for a difference. The points differ a little, but in every new scan they differ in another way. This is noise.
In C4.3 the two bases had different shapes, and still the program gave only 58% to the true hall and 42% to the other one. Today they are equal, so we start with 50%.
If the robot drives on, the picture changes. This needs time as well, and it is one of the choices of C8.4.
Real buildings with this problem: hotels, hospitals, car parks, stores with equal shelves.`,
  );
  await fig(s, P('topic1_scan'), 'Two simulated laser scans, one from the north hall, one from the south hall; they differ only by the noise of the laser', {
    key: 'The laser cannot separate the halls. The **camera** can: statue or vase?',
    src: 'Simulated with the map of lecture C4, with equal bases for both exhibits.',
  });

  s = D.slide(
    'Text left',
    'The robot writes down both places',
    [
      'A program with one line “I am in the north hall” would be wrong on half of the evenings, and it would not notice.',
      'So the robot stores **every** possible place, and how much it believes in it.',
      'This list is its **belief**. The numbers always add up to 100%.',
      'Before the first look it has no idea: 50% and 50%.',
    ],
    `BELIEF (3 min)
Belief is a technical word here. The robot has no opinion and no feeling. It stores two numbers.
What does "50%" mean? Imagine 100 evenings on which the robot has seen exactly the same. On 50 of them it stands in the north hall. This is how all percentages of today can be read.
Where does the first belief come from? From counting earlier evenings, or from a good reason. "No idea" is also a choice, and it must be written down. In C8.3 a cleaner gives a hint, and the first belief is no longer 50%.
Never write 0% for a place that is possible (C3.2): with this calculation no later answer could bring it back.
In C3 the belief had many circles on a line, in C4 thousands of particles. Two halls are the smallest case. The method of today also works with more places, only the pictures become harder to draw. The short way with the lead on slide 12 is made for two.`,
  );
  await fig(s, P('topic1_start'), 'Two violet columns with 50% for the north hall and 50% for the south hall', {
    key: '**Belief:** every possible place, with a number for each.',
  });

  s = D.slide(
    'Title only',
    'Predict first: one look at the exhibit',
    null,
    `PREDICT (2 min)
Everybody writes down one letter, then hands up. Do not discuss the answer yet.
Expected: most choose B. A few say "it cannot be calculated", because the camera is sometimes wrong. The next slide counts.
80% is the number of the camera, measured before: 100 pictures of the statue and 100 of the vase in this bad light. In each group 80 answers were right.`,
  );
  ask(s, 'The robot has no idea where it is. The camera looks once and says **“statue”**. In this light it is right in **80 of 100** looks, in both halls. How sure can the robot be now that it stands in the **north hall**?');
  choices(s, ['50%. One look that can be wrong changes nothing', '80%', '100%. A statue is a statue']);
  key(s, 'Write one letter down before the next slide.', 6.05, 0.55, 17);

  s = D.slide(
    'Text left',
    'Count 100 evenings',
    [
      'Imagine 100 evenings. On 50 it stands in the north, on 50 in the south.',
      'In the north the camera says “statue” on **40** of the 50 evenings.',
      'In the south it says “statue”, too, by mistake: on **10** evenings.',
      'Now it has heard “statue”. This happens on 50 evenings, and on 40 of them it stands in the north: **80%**.',
    ],
    `COUNT INSTEAD OF A FORMULA (3 min)
Answer B. This is the rule of Bayes from C3.2, only with small squares: remove all evenings that do not fit the answer, and count what is left.
Dark squares: answer "statue". Light squares with a line: answer "vase".
Trap to discuss: the 80% of the camera and the 80% of the belief are equal here only because the robot started with 50 : 50. If it had started with 90% for the south, the same answer would give another belief. Let the class count: north 10 evenings, 8 times "statue"; south 90 evenings, 18 times "statue"; 8 of 26 = 31%. After the answer "statue" the south would still be more likely. The start matters.`,
  );
  await fig(s, P('topic1_count'), '100 small squares: 50 evenings in the north with 40 answers statue, 50 in the south with 10 answers statue; 40 of 50 is 80%', {
    key: 'Keep the evenings that fit the answer. Then **count**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'A second look: from 80% to 94%',
    [
      'It drives a little further and looks again, so that this look can make its **own** mistake. The camera says **“statue”** once more.',
      '50 evenings are left, 40 in the north and 10 in the south. Count again.',
      'North: “statue” on 80% of 40 evenings: **32**.',
      'South: “statue” on 20% of 10 evenings: **2**.',
      'Belief: 32 of 34 = **94%**.',
    ],
    `SECOND LOOK (3 min)
The old belief is the start of the new calculation. Nothing else has to be stored: not the pictures, not the number of looks.
Let the class do the third equal answer: north 32 x 0.8 = 25.6, south 2 x 0.2 = 0.4, together 26, belief 25.6 / 26 = 98.5%.
Look at the right column: 10, 2, 0.4. Each equal answer divides the evenings in the south by five, those in the north only by 1.25. So the relation north to south becomes four times as large each time: 1 : 1, 4 : 1, 16 : 1, 64 : 1.
"Its own mistake" is important. We multiply by 80% and 20% again. This is right only if, in a given hall, the second look is as often right as the first, whatever the first one said. Such looks are called independent. Moving alone does not prove it, but it helps. C8.6 shows what happens if the robot looks twice from the same place.`,
  );
  await fig(s, P('topic1_second'), 'Table with squares: no look 50 and 50, after the first answer 40 and 10, after the second 32 and 2; the belief grows from 50 to 80 to 94%', {
    key: 'Each answer starts from the belief **before** it.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Only the lead counts',
    [
      'What if the answers disagree: “statue”, “vase”? One answer pulls up, one pulls down. The belief is back at **50%**.',
      'So for two halls and equal looks there is a short way: count the answers.',
      '**Lead** = number of “statue” minus number of “vase”.',
      '7 against 5 and 2 against 0 give the same belief: 94%.',
    ],
    `THE LEAD (4 min)
Let the class check one pair by counting: after "statue" 40 and 10 are left. "vase" comes in the north on 20% of 40 = 8, in the south on 80% of 10 = 8. 8 of 16 = 50%.
Many students do not like that 7 : 5 is as good as 2 : 0. Let them discuss for a minute. Reason: the five pairs "statue + vase" cancel exactly, because in both halls such a pair has the same chance, 0.8 x 0.2.
Read the chart: from lead 0 to 1 the belief grows by 30 points, from 3 to 4 only by 1. It never reaches 100%.
The values: 50, 80, 94.1, 98.5, 99.6%. There is nothing between them. This will matter soon: a robot that wants "95% sure" always stops at 98.5%.
Specialists call it the logarithm of the odds. Then each answer adds or subtracts the same amount. Go deeper C8.G3 uses this.`,
  );
  await fig(s, P('topic1_lead'), 'Chart: belief in the north hall over the lead of the answers, from 0.4% at minus four over 50% at zero to 99.6% at plus four', {
    key: 'A lead of **three** gives 98.5%. The fourth answer more brings only one point.',
  });
  D.deeper(s, 'C8.G3', 'The lead as a formula');

  s = D.slide(
    'Text left',
    'One evening in the museum',
    [
      'The robot stands in the north hall. It does not know this.',
      'The first look is wrong: “vase”. The belief moves to the **wrong side**.',
      'Then four times “statue”. The belief comes back and passes 95%. Now it goes to the right.',
      'Five looks, and the box arrives.',
    ],
    `ONE EVENING (2 min)
Let the animation run twice. It is a recording of our exercise in Webots, played faster than real time. The two violet towers on the office are the belief.
Right and left are meant for a robot that faces the office, as at the start. So after its last look it first turns back to the office, and then to the right.
The numbers after each look: 20, 50, 80, 94.1, 98.5%.
Ask after the first look: "Is the program broken now?" No. With a camera that is wrong in 20% of the looks this happens on every fifth evening. A robot that stops after the first look goes into the alarm on such an evening.
The rule of this robot was "go when you are 95% sure". Is 95% a good number? This is the question for the next 50 minutes.`,
  );
  await fig(s, M('topic1_evening'), 'Animation from Webots: the robot in the north hall looks five times; the belief falls to 20%, comes back and reaches 98.5%; then it drives to the workshop', {});

  s = D.slide(
    'Text left',
    '“Probably north” is not enough',
    [
      'A simple program stores only the **most likely** place. The number behind it is lost.',
      'With 52% and with 98% it gives the same answer: “probably north”.',
      'But one robot ends in the alarm on 48 of 100 evenings, the other on 2.',
      'So the belief has to go **into the decision**, not only its best guess.',
    ],
    `DO NOT THROW THE NUMBER AWAY (2 min)
This is the link to all later topics. If the localisation hands over only one place, the planner has to treat it as true. The navigation programs of C4 give a place and its uncertainty. A planner that reads only the place loses the second part.
The left field: 52 light squares and 48 dark ones with a cross. The right: 98 and 2.
Question for the class: "Is a robot with 98% good enough?" Do not answer it. It depends on what the two bad evenings cost. Next topic.`,
  );
  await fig(s, P('topic1_same_answer'), 'Two fields of 100 evenings with the same answer probably north: with a belief of 52% 48 evenings end in the alarm, with 98% two', {
    key: 'Two beliefs, one word, and very different evenings.',
    fs: 17,
  });

  // ═════════════════════════════ C8.2
  D.section('C8.2  The price of a mistake', 'C8.2');
  s = opener(
    'C8.2',
    'What does a mistake cost?',
    ['The same belief can be good enough for one job and far too weak for another.'],
    'About 24 minutes',
    `TOPIC C8.2 (1 min)
Goal: multiply each possible result by its chance and add up. The action with the lowest sum wins. From this comes the answer to "how sure must I be?" for the first time as a number.`,
  );
  await D.fit(s, P('topic2_opener'), 7.5, 0.95, 5.3, 5.5, 'Four columns: a look costs 10 s, a question 90 s, giving up 240 s, the wrong side 600 s');

  s = D.slide(
    'Title only',
    'Four actions, one unit',
    null,
    `PRICES (3 min)
To compare a look with an alarm, both need the same unit. We take seconds, because the robot has to finish its work this night. Money or points work as well.
All four prices are invented. Ask the class what is inside the 600 s: the guard comes, looks for the reason, switches the alarm off, brings the robot back.
The right way costs 0 s in this list. The robot has to drive to the workshop in every case, so this time is the same for all rules and changes no decision. Only the extra time counts.
The price of the question: the robot calls, the guard has to stop another job, look at the camera picture and answer.
Giving up: the box stays where it is, and somebody carries it in the morning.`,
  );
  D.table(
    s,
    [
      ['Action', 'What happens', 'Price'],
      ['**Look once more**', 'turn to the exhibit, one picture, move on a little', { t: '**10 s**', color: X.S }],
      ['**Ask the guard**', 'he looks at the picture and tells the right side', { t: '**90 s**', color: AMB }],
      ['**Give up**', 'leave the box here, a person fetches it later', { t: '**240 s**', color: X.G }],
      ['**Go to one side**', 'right side: the box arrives', '**0 s**'],
      ['', 'wrong side: alarm, a search, everything again', { t: '**600 s**', color: RED }],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 6.93, 2.0], fs: 19, rowH: 0.7 },
  );
  key(s, 'Prices make different things **comparable**: time, damage, and the work of a person. These numbers are invented.', 5.8, 0.8, 18);

  s = D.slide(
    'Text left',
    'The expected price: an average over evenings',
    [
      'The belief is 80%. The robot goes at once. What does this cost?',
      'One evening costs 0 s or 600 s, never 120 s.',
      'But over 100 evenings with this belief, 20 end in the alarm. That is **120 s for each evening** on average.',
      'This average is the **expected price**. It makes two actions comparable.',
    ],
    `EXPECTED PRICE (3 min)
Write it on the board in one line: chance of the first result times its price, plus chance of the second result times its price. 0.80 x 0 + 0.20 x 600 = 120 s.
A short game: a die, 6 costs 600 points, every other number nothing. What would you pay to avoid one throw? 100 points on average.
"Expected" is a strange word: 120 s never happens. It is what one evening costs if one counts over many.
When is the average the wrong measure? If the mistake can happen only once and ends everything. C8.3 has a slide about bad evenings, and C8.G11 has other measures.
C6.G18 uses the same calculation for a car that does not know what a person at the roadside will do.`,
  );
  await fig(s, P('topic2_expected'), 'Field of 100 evenings with belief 80%: 80 arrive, 20 end in the alarm at 600 s each; together 12,000 s, 120 s for one evening', {
    key: '**Chance × price**, added up over all results.',
    fs: 17,
  });

  s = D.slide(
    'Title only',
    'Predict first: go now, or ask the guard?',
    null,
    `PREDICT (2 min)
Hands up for A, B, C. Then let one student of each group give a reason.
Going costs 0.20 x 600 = 120 s on average. Asking costs 90 s, always. So asking wins at 80%, although the robot is "quite sure". The next slide calculates the border.
Looking again is not allowed in this question. It comes in C8.3.`,
  );
  ask(s, 'Belief: **80% north**. The robot has only two choices left. **Go now**: 600 s if it is wrong. **Ask the guard**: 90 s, and the answer is right. What is cheaper on average?');
  choices(s, ['Go now. It is right in 80 of 100 cases', 'Ask, but only if it is less than 50% sure', 'Ask. It should go only above 85%']);
  key(s, 'Calculate both prices before the next slide.', 6.05, 0.55, 17);

  s = D.slide(
    'Text left',
    'The border lies where both prices are equal',
    [
      'Asking always costs 90 s: a flat line.',
      'Going becomes cheaper with every percent of belief: at 50% it costs 300 s, at 100% nothing.',
      'The lines cross where 600 s × doubt = 90 s. That is a **doubt of 15%**, or a belief of **85%**.',
      'Below the border it asks, above it goes.',
    ],
    `THE BORDER (4 min)
Answer C. Doubt = 100% minus the belief in the more likely hall: the chance that going now is wrong.
Now the first real answer to the title: sure enough means that the doubt times the price of the mistake is smaller than the price of the way out. 90 / 600 = 0.15.
Let the class do another one: asking costs 30 s. Border 30 / 600 = 5% doubt, 95% belief. If a question is cheap, the robot asks more often.
Read the grey line, too: giving up costs 240 s, border 240 / 600 = 40% doubt. As long as the guard is there, giving up is never the best choice.
Nobody has chosen 85% by feeling. It follows from two prices. If somebody shows you a robot with "confidence threshold 0.5", ask for the two prices behind it.
E2.3 has the same border for a cart that fetches books: a wrong book costs 60 s, a question 5 s, so 92%.`,
  );
  await fig(s, P('topic2_ask'), 'Chart: price of going now falls from 300 s at 50% belief to 0 s at 100%; asking costs 90 s; the lines cross at 85%', {
    key: '**Sure enough** = doubt × price of the mistake is below the price of the way out.',
    fs: 17,
  });

  s = D.slide(
    'Title only',
    'One belief, three jobs',
    null,
    `SAME BELIEF, OTHER JOB (3 min)
Belief 90%. The question to the guard costs 90 s in all three jobs.
Row 1: 10% x 120 s = 12 s. Going is cheaper. The border would be at 25% belief, so with two halls it never asks.
Row 2: 10% x 600 = 60 s, less than 90 s: go.
Row 3: 10% x 9,000 = 900 s, ten times the price of the question. Border: 90 / 9,000 = 1% doubt.
So the sentence "my robot is 90% sure" is only half of a statement. Ask always: sure of what, and what happens if it is wrong?
All three prices are invented.`,
  );
  D.table(
    s,
    [
      ['The box contains', 'Wrong side costs', 'Go with 90% belief', 'Sure enough from'],
      ['Old newspapers, alarm switched off', '120 s', { t: '12 s on average: **go**', color: X.A }, '25%: it never asks'],
      ['Tools for the workshop', '600 s', { t: '60 s on average: **go**', color: X.A }, '85%'],
      ['A borrowed painting', '9,000 s', { t: '900 s on average: **ask**', color: AMB }, '99%'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 2.4, 3.13, 2.2], fs: 18, rowH: [0.6, 0.95, 0.95, 0.95] },
  );
  D.card(s, 0.6, 5.1, 12.13, 1.45);
  D.txt(s, ['The belief is the same in all three rows, and so is the question to the guard (90 s). Only the price of the mistake is different.', '**There is no number that is “sure enough” for every job.**'], { x: 0.85, y: 5.1, w: 11.65, h: 1.45, fontSize: 19, valign: 'middle', paraSpaceAfter: 6 });

  s = D.slide(
    'Text left',
    'An unlikely case can decide',
    [
      'The robot drives through the hall. Is there a glass case ahead, or only a reflection? The belief in a case is **5%**.',
      'Most likely the way is free. A robot that acts on its best guess drives straight on.',
      'A broken case costs 2,000 s. So driving on costs **100 s** on average, a small detour **20 s**.',
      'The detour is right, although there is most likely nothing.',
    ],
    `THE UNLIKELY CASE (3 min)
Glass is hard for a laser: C4.4 shows how a glass case makes a "ghost" and a "hole" in the map.
The border: 20 / 2,000 = 1%. Above 1% belief the detour is cheaper.
Compare with C5 part 1: there the map gave dangerous places a higher price. Now we see where such a price can come from: chance of damage times its size.
People do this, too. You lock your bike although on most days nobody would take it.
If a person could stand there, we do not calculate like this. Two slides further on.`,
  );
  await fig(s, P('topic2_unlikely'), 'Drawing: straight on through a possible glass case with belief 5% costs 100 s on average, around it 20 s always; the border lies at 1%', {
    key: 'The best action does not have to fit the **most likely** case.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Who chooses the prices?',
    [
      'The robot calculates, but it does not know what an alarm is worth. **People write the prices down.**',
      'A wrong price gives a wrong behaviour, and the program contains no error.',
      'So test: does the decision change if a price is half as large, or twice as large?',
      'If it changes, talk to the people who pay for the mistake.',
    ],
    `WHO CHOOSES (3 min)
With 90 s for the question: mistake 300 s: border 70%. 600 s: 85%. 1,200 s: 92.5%.
The picture shows which beliefs are affected. A robot that is 95% sure goes in all three cases. With 80% the answer depends on the price: with 300 s it goes, with 600 s it asks.
Who should be at the table when the prices are written: the guard (he pays with his time), the people who own the exhibits, the company that wants the box in time. The programmer alone is the wrong person.
In learning robots this list of prices is called reward (D2.1), and the same problem appears: the robot does exactly what the list says, also where the list forgot something.`,
  );
  await fig(s, P('topic2_who'), 'Three bars: with a mistake of 300 s the robot asks below 70%, with 600 s below 85%, with 1,200 s below 92.5%', {
    key: 'Half or double the price: the border moves from 85% to **70%** or to **92.5%**.',
    fs: 18,
  });

  s = D.slide(
    'Title only',
    'Where this calculation has to stop: people',
    null,
    `PEOPLE (2 min)
Take one minute for this slide, even if time is short.
A person in the way is not a line in the list of prices. If the injury of a person gets a price, there is always a number of saved seconds that is "worth" it. No designer may let a program make this trade.
The order is: first the hard rules cross out actions (stop if the protective field is broken, limit the speed near people). Then the robot chooses among what is left, with prices.
C6.G18 shows this order for a car. Lecture E3 explains how the safety function is built: a separate part, tested, with a known rate of dangerous failures. A belief of 99.9% from a camera and a neural network does not replace it.
If the class asks "but the safety function can fail, too": right. E3 gives numbers for it, and they are proved for the whole part, not guessed by the robot in the moment.`,
  );
  cards(
    s,
    [
      ['1  Hard rules first', 'Protective stop, speed limit near people, forbidden areas. They work **without** the belief of the planner. Lecture E3 explains how they are built and tested.', RED],
      ['2  Then prices', 'Among the actions that are still allowed, the robot takes the one with the lowest expected price: time, energy, a scratch on a box.', X.A],
    ],
    1.35,
    2.7,
    { f1: 24, f2: 19 },
  );
  D.card(s, 0.6, 4.25, 12.13, 2.3);
  D.txt(
    s,
    ['**Why not a very high price for a person?**', 'Because every price can be paid. With enough saved seconds on the other side, the sum would choose the dangerous action.', 'And because the belief itself can be wrong. C8.6 shows a robot that says 98.5% and is right in only 90%.'],
    { x: 0.85, y: 4.25, w: 11.65, h: 2.3, fontSize: 19, valign: 'middle', paraSpaceAfter: 8 },
  );

  // ═════════════════════════════ C8.3
  D.section('C8.3  One more look', 'C8.3');
  s = opener(
    'C8.3',
    'Is one more look worth its time?',
    ['Too early costs alarms. Too late costs time. Between them lies the best moment to stop.'],
    'About 34 minutes',
    `TOPIC C8.3 (1 min)
The question of the title. Goal: a look is worth something only if it can change what the robot does later, and there is a best moment to stop. For our evening it can be calculated exactly.`,
  );
  await D.fit(s, P('topic3_opener'), 7.5, 0.95, 5.3, 5.5, 'The belief of one evening goes up and down between two dashed lines, go right and go left, until it reaches the upper one after five looks');

  s = D.slide(
    'Text left',
    'Look once, then go',
    [
      'No idea, 50 : 50. Going at once is a coin: half of the evenings end in the alarm. **300 s** on average.',
      'With one look the robot follows the answer. The camera is wrong in 20 of 100 looks, so 20 evenings end in the alarm.',
      'That is 120 s for the mistakes and 10 s for the look: **130 s**.',
      'For the moment the robot must choose a side: no guard, no giving up.',
    ],
    `ONE LOOK (3 min)
Let the class calculate both branches before you show the picture.
Go now: 0.50 x 600 = 300 s. Look once: 10 + 0.20 x 600 = 130 s.
It does not matter which answer comes: both answers leave a doubt of 20%.
Why "it must choose a side"? With the other actions the comparison would be another one. Giving up costs 240 s and would beat "go now" (300 s). With the guard (90 s) a robot that compares only "ask" with "look once and go" would call him at once, 90 against 130 s. In a few slides more than one look is allowed, and then looking wins again.`,
  );
  await fig(s, P('topic3_once'), 'Tree: go now costs 300 s on average; look once for 10 s, then follow the answer, costs 130 s', {
    key: 'The look costs 10 s and makes the evening **170 s** cheaper.',
  });

  s = D.slide(
    'Title only',
    'What is a look worth?',
    null,
    `VALUE OF INFORMATION (3 min)
The name in the literature is value of information (Howard, 1966).
The two numbers: decide now 300 s. Decide after one answer 120 s, without the price of the look. Difference 180 s. The look costs 10 s. So it is clearly worth its time.
This holds if the robot must choose a side. The worth of a look depends on what else it may do. If it may also give up (240 s), "decide now" costs only 240 s, and the look is worth 240 - 120 = 120 s. If it may also ask the guard, "decide now" costs 90 s, and after one look asking is still the cheapest (90 against 120 s). Then this one look alone is worth nothing. A plan with several looks is worth it (C8.3, a few slides further on).
Worth is never negative, because the robot can always ignore the answer. The price of the look is what can make it a bad idea.
Howard wrote in 1966 that a theory that uses only the probabilities, and not their consequences, cannot describe how important uncertainty is for a person who decides. This is the difference between C8.2 and a list of percentages.
Let the class find an example from their life: a second opinion of a doctor, trying on shoes, asking for the way.`,
  );
  cards(
    s,
    [
      ['Choose a side now', ['Belief 50%.', '0.50 × 600 s = **300 s**'], X.INK],
      ['Choose after the answer', ['Belief 80% for one hall.', '0.20 × 600 s = **120 s**'], X.S],
      ['The look is worth', ['300 s − 120 s = **180 s**.', 'Its price is only 10 s.'], X.OK],
    ],
    1.35,
    2.1,
    { f1: 22, f2: 18 },
  );
  D.card(s, 0.6, 3.6, 12.13, 2.95);
  D.txt(
    s,
    ['**Worth of a look** = price if it decides now − price if it decides after the answer', 'Buy the look if its worth is larger than its price.', 'It is never below zero, because the robot can ignore the answer. But it can be **exactly zero**.'],
    { x: 0.85, y: 3.6, w: 11.65, h: 2.95, fontSize: 21, valign: 'middle', paraSpaceAfter: 10 },
  );
  src(s, `The idea is known as value of information: ${D.cite('howard1966')}`, 0.6, 6.62);
  D.deeper(s, 'C8.G5', 'The value of a look');

  s = D.slide(
    'Text left',
    'A look that changes no later action is worth nothing',
    [
      'A cleaner says: “It was the north hall.” She is right on 98 of 100 evenings. So the belief starts at **98%**.',
      'Now the robot looks once. If the camera says “statue”: 99.5%, go right.',
      'If it says “vase”: 92.5%, still go right.',
      'The action is the same in both cases. The 10 s are lost.',
    ],
    `NOTHING CHANGES (3 min)
The calculation for "vase": north 98 evenings x 0.2 = 19.6; south 2 x 0.8 = 1.6; 19.6 / 21.2 = 92.5%.
With one look the robot still goes right on all 100 evenings, and 2 of them end in the alarm. So the mistakes cost 12 s on average with the look and without it. The worth of the look is 0. With its price the evening costs 22 s instead of 12.
A question for meetings: "Would we do something else if the test were negative?" If not, do not pay for the test.
A trap: the belief did change, from 98 to 99.5 or 92.5%. The robot has learned something. It is only not useful for this decision.
The exact calculation says that no other plan with looks helps here either: from 98% going at once is best, 12 s. With a hint of 95% the robot still looks (26.6 s instead of 30).`,
  );
  await fig(s, P('topic3_nothing'), 'Tree: belief 98%, one look, after statue 99.5% and after vase 92.5%; both branches go right', {
    key: 'Ask first: **what would I do differently** after each answer?',
  });

  s = D.slide(
    'Title only',
    'Predict first: one more look at 80%',
    null,
    `PREDICT (2 min)
Hands up. Most choose A, because the belief rises to 94%.
Let them calculate: what does the robot do after "vase"? The belief is back at 50%, it must go to some side, and it is wrong in half of these cases.
The answer is on the next slide.`,
  );
  ask(s, 'The robot has looked once: **80% north**. Going now costs 120 s on average. It may look **once more** (10 s), then it must go. What happens to the 120 s for mistakes?');
  choices(s, ['They become much smaller, because the belief rises to 94%', 'They stay at 120 s', 'They become larger']);
  key(s, 'Draw both answers of the camera before you decide.', 6.05, 0.55, 17);

  s = D.slide(
    'Text left',
    'One look brings nothing, several bring much',
    [
      '“Statue” (68 of 100 cases): belief 94%, 4 alarms. “Vase” (32 cases): belief 50%, 16 alarms.',
      'Together **20 alarms**, the same as without the look. Answer B.',
      'But “vase” does not have to be the end. The robot may look **again**.',
      'If it looks until one side leads by three, the evening costs **48 s** instead of 120 s.',
    ],
    `ONE AND SEVERAL (3 min)
68 cases: 0.8 x 0.8 + 0.2 x 0.2 = 0.68. Alarms in them: 0.2 x 0.2 = 4 of 100. 32 cases: alarms 16 of 100.
This surprises many people: one more look is worth nothing, and a plan with several looks is worth a lot. A robot that always thinks only one look ahead stops here and pays 120 s, or it calls the guard for 90 s.
Exact value from 80% with the best rule: 47.7 s, of this 38.5 s for looks (3.85 on average) and 9.2 s for mistakes.
In everyday words: a third person can settle a disagreement between two. A second person alone can only agree or create a tie.`,
  );
  await fig(s, P('topic3_three'), 'Bars at a belief of 80%: go now 120 s, one more look and then go 130 s, look until the lead is three 47.7 s', {
    key: 'Do not ask “what does the **next** look bring?” Ask what the **plan** brings.',
  });
  D.deeper(s, 'C8.G6', 'Shortcuts and their price');

  s = D.slide(
    'Text left',
    'Our evening: stop when one side leads by three',
    [
      'The rule “stop at a lead of …” has one number. Which one is best?',
      'Lead 1: one look, but alarm on 20% of the evenings.',
      'Lead 3: 4.85 looks on average, alarm on 1.54%: 4.85 × 10 + 0.0154 × 600 = **57.7 s**.',
      'Lead 5: almost no alarms, but 8.3 looks. The time for looking costs more than it saves.',
    ],
    `THE BEST MOMENT TO STOP (4 min)
This is the answer to the title for our evening: sure enough is 98.5%, a lead of three.
Red: mistakes, their share times 600 s. Teal: looks, 10 s each.
Check one column with the class: 4.85 x 10 = 48.5 for the looks, 0.0154 x 600 = 9.2 for the alarms, together 57.7. The mean number of looks comes from following all possible orders of the answers. The next slide shows 200 of them.
Lead 1: 130.0. 2: 64.7 (5.9% alarms, 2.9 looks). 3: 57.7 (1.5%, 4.8). 4: 68.5 (0.4%, 6.6). 5: 83.8 (0.1%, 8.3). 6: 100.1.
These numbers are calculated without chance (Go deeper C8.G3 has the formula). The exercise calculates them, too, and it plays 10,000 evenings. For a limit of 95% (a lead of three, at most 20 looks) they give 57.4 s, plus or minus 1.6 s; the calculated value is 57.8 s.
Is there any better rule, perhaps one that changes with the number of looks? No. C8.5 lets the computer search among all rules, and it finds exactly this one.
The guard with his 90 s is not needed on such an evening. That changes when the light is worse.`,
  );
  await fig(s, P('topic3_lead'), 'Chart: average price for stopping at a lead of 1 to 6: 130, 64.7, 57.7, 68.5, 83.8 and 100 s; red is the part of the mistakes, teal the part of the looks', {
    key: 'Too early you pay for **alarms**, too late for **looks**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    '200 evenings between two borders',
    [
      'Each line is one evening. All 200 robots stand in the **north** hall.',
      'An answer “statue” moves the line up, “vase” moves it down.',
      'At a lead of three the robot goes. Above: workshop. Below: alarm.',
      'Easy evenings end after three looks. Only the difficult ones take long.',
    ],
    `200 EVENINGS (3 min)
Let it run twice. In this run 198 robots arrive and 2 end in the alarm, the mean number of looks is 4.7, the longest evening has 17. The exact values are 1.5% and 4.85.
Watch the violet dots: after three looks half of them have already stopped (exactly 52%).
Nobody has told the robot how many looks it will take. The evidence decides.
The two bad evenings are no fault in the program. With this camera and this rule they belong to it. If they must become fewer, the border has to move outwards, and all other evenings become longer.`,
  );
  await fig(s, M('topic3_walks'), 'Animation: 200 lines start at zero lead and move up or down until they reach plus three or minus three; 198 end in the workshop, 2 in the alarm', {
    key: 'The robot stops when the **evidence** is strong, not when a plan is finished.',
  });

  s = D.slide(
    'Text left',
    'A fixed number of looks costs more',
    [
      'A simple program would say: “Look five times, then follow the majority.”',
      'For this program five is the best number. It costs **84.8 s**, almost half more than 57.7 s.',
      'After three equal answers it still looks twice more, for nothing.',
      'After 3 against 2 it has to go, although it is only 80% sure.',
    ],
    `FIXED NUMBER (3 min)
1 look: 130 s, 3: 92.4, 5: 84.8, 7: 90.0, 9: 101.8, 11: 117.0. Even numbers are not in the chart, because after a tie the majority says nothing.
If the robot may ask the guard after its fixed number of looks, four looks are best: 70.1 s. This is still more than 57.7 s.
84.8 / 57.7 = 1.47.
The best simple rule is the fair opponent. If we had compared with "one look", the difference would look larger, and it would say nothing.
The idea helps wherever every test costs something: in the 1940s Abraham Wald developed tests that stop by themselves. For the same share of mistakes they need clearly fewer looks on average (C8.G3).
Another view: 5 looks and a majority of 3 : 2 leave the robot with a belief of 80%, and it must go. The rule with the lead never does this.`,
  );
  await fig(s, P('topic3_fixed'), 'Chart: a fixed number of looks costs 130, 92, 84.8, 90, 102 and 117 s for 1 to 11 looks; the rule that stops at a lead of three costs 57.7 s', {
    key: 'A number of looks is a bad goal. A **belief** is a good one.',
    fs: 17,
    src: `Tests that stop by themselves: ${D.cite('wald1945')}`,
  });
  D.deeper(s, 'C8.G3', 'The test that stops itself');

  s = D.slide(
    'Text left',
    'A mistake 100 times as expensive: 7 looks more',
    [
      'What if the wrong side costs 6,000 s, or 60,000 s, and nobody can be asked?',
      'The best rule waits for a larger lead: 1, 3, 5, 6.',
      'The number of looks grows slowly. From 60 s to 6,000 s it goes from 1 to **8.3**.',
      'The reason: every answer more in the lead divides the doubt by about **four**.',
    ],
    `EXPENSIVE MISTAKES (3 min)
Leads and prices: 60 s: lead 1, 22.0 s. 600: lead 3, 57.7. 6,000: lead 5, 89.0. 60,000: lead 6, 114.6.
With the guard (90 s) the first three rows stay the same, 6,000 s only just: 89.0. At 60,000 s asking at once is cheaper than looking.
"Divides the doubt by about four": 20%, 5.9%, 1.5%, 0.39%, 0.10%. Exactly it is the relation of the two halls that changes by the factor four (0.8 / 0.2).
This is good news for engineers: much more safety against a mistake costs only a few looks, if the looks are independent. C8.6 shows what happens if they are not. Then this sentence is wrong, and more looks bring nothing.
Ask: "And if a mistake costs nothing?" Then the robot goes at once.`,
  );
  await fig(s, P('topic3_dear'), 'Bars: the best rule takes 1 look if a mistake costs 60 s, 4.8 looks at 600 s, 8.3 at 6,000 s and 10 at 60,000 s', {
    key: 'High safety against this mistake is **cheap**, as long as each look brings something new.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'With a bad camera, more looks are the wrong answer',
    [
      'It gets darker, and the camera is right less often. Should the robot look longer?',
      'At 60% it would need so many looks that the best rule without the guard costs **219 s**.',
      'Below about **73%** the robot should not look at all. It asks the guard at once.',
      'With 95% two or three looks are enough: 24 s.',
    ],
    `BAD CAMERA (3 min)
Teal line: the best rule for a robot that must choose a side in the end. 50%: 300 s (going at once, the look is a coin). 60%: 218.6. 70%: 107.8. 80%: 57.7. 90%: 31.7. 95%: 23.8.
The crossing lies at 72.7%.
Grey line: giving up, 240 s. If the guard is not there, looking is better than giving up from 58.5% on.
Many students expect: the worse the camera, the more looks. This is right between 95% and 75%. Then the picture turns over: the looks are so weak that another way is cheaper.
The practical conclusion for a designer: first measure how often the camera is right in the worst light. This one number decides more than the program.`,
  );
  await fig(s, P('topic3_camera'), 'Chart: price of the best rule that chooses a side falls from 300 s for a camera that is right in 50% to 16 s at 99%; asking at once costs 90 s, the lines cross at 73%; giving up costs 240 s', {
    key: 'A weak sensor is a reason to **ask**, not to look for ever.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'The average hides the bad evening',
    [
      'With the best rule most evenings are short: half of them cost 30 s.',
      'But 1.5% of the evenings cost more than 600 s. Nobody sees them in “57.7 s”.',
      'With a lead of five the average is higher, 83.8 s. The bad evening comes only on **0.1%**.',
      'Which robot do you want? The average cannot decide this alone.',
    ],
    `THE BAD EVENING (3 min)
Lead three: 52% of the evenings end after three looks. The bad ones: 630 s and more.
If the robot works 365 evenings a year, the best rule gives 5.6 alarms a year on average (365 x 0.0154). With a lead of five it is one alarm in about three years (365 x 0.00098 = 0.36 a year).
The guard may prefer the second robot, although it costs 26 s more for an average evening.
Two ways to write this into the calculation: give the alarm a higher price (then the guard was not asked well enough before), or set a hard limit, for example "at most 1% alarms". C8.G11 has the measures for this.`,
  );
  await fig(s, P('topic3_hidden'), 'Two charts of the price of single evenings: stopping at a lead of three gives 57.7 s on average with 1.5% bad evenings, a lead of five 83.8 s with 0.1%', {
    key: 'Look at the **bad evenings**, too.',
    fs: 17,
  });
  D.deeper(s, 'C8.G11', 'Measures of risk');

  // ═════════════════════════════ C8.4
  D.section('C8.4  Where to look', 'C8.4');
  s = opener(
    'C8.4',
    'Where should it look?',
    ['A robot can choose its next picture. The sharpest one is not always the best one.'],
    'About 32 minutes',
    `TOPIC C8.4 (1 min)
Until now every look was the same. Now the robot chooses: which place, which question, which way. Goal: compare looks by what they tell and by what they cost.`,
  );
  await D.fit(s, P('topic4_opener'), 7.5, 0.95, 5.3, 5.5, 'A robot with three directions to look: a wall, an exhibit far away, an exhibit nearby');

  s = D.slide(
    'Text left',
    'A sharp picture that tells nothing',
    [
      'The robot stands directly in front of the office wall. It gets a perfect picture of three paintings.',
      'But both halls have the **same** paintings. The answer is the same in the north and in the south.',
      'The exhibit is far away and in bad light. This picture is worse, and it helps.',
      'A look helps if the answers in the two halls are **different**.',
    ],
    `THE WALL (2 min)
This separates two things that students often mix: how good a picture is, and how much it tells about the question.
The rule for the choice of a look: write down the answer you expect in each possible place. If the lists are equal, do not look there.
Other examples: a second person who was not there cannot help; asking "is it night?" does not tell which hall.
In lecture C4.3 the lost robot had the same problem: driving through equal halls did not help, the first special exhibit did.`,
  );
  await fig(s, P('topic4_wall'), 'Four small pictures: the office wall looks the same from both halls, the exhibit is a statue in one and a vase in the other', {
    key: 'Ask: which picture would be **different** if I stood in the other hall?',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'How much does a look tell? Count in bits',
    [
      'One **bit** is what a perfect answer to a fair yes-or-no question tells.',
      '“North or south?” at 50 : 50 needs one bit.',
      'A camera that is right in 95% of the looks tells 0.71 bits, one with 80% only **0.28**, one with 60% almost nothing.',
      'A coin has 50%. It tells 0 bits.',
    ],
    `BITS (3 min)
The unit comes from Claude Shannon (1948), who asked how much a telephone line can carry.
Do not calculate the logarithm here. The curve is enough: it is flat at the left end and steep at the right end. From 50% to 60% a look gains almost nothing, from 90% to 99% a lot (0.53 to 0.92).
Compare with everyday words: "80% right" sounds like most of the information. It is a little more than a quarter.
The numbers are averages at a belief of 50 : 50. If the robot is already 98% sure, every look tells less, because there is less left to learn.
The word information is used in this exact sense from here on. The formula is in Go deeper C8.G4.`,
  );
  await fig(s, P('topic4_bits'), 'Curve: information of one look over the share of right answers: 0 bits at 50%, 0.03 at 60%, 0.28 at 80%, 0.71 at 95%, 1 at 100%', {
    key: 'Right in 80% of the looks means only **0.28 bits**.',
    fs: 17,
    src: `Bits as a measure of information: ${D.cite('shannon1948')}`,
  });
  D.deeper(s, 'C8.G4', 'Information in numbers');

  s = D.slide(
    'Title only',
    'Three places to look from',
    null,
    `THREE PLACES (3 min)
The robot may choose where it looks from. Each place has its own share of right answers and its own time. All six numbers are invented.
Last column: price of the evening if the robot always uses the same place and stops at the best moment. Calculated exactly.
The three prices are almost the same: 57.7, 55.0 and 56.0 s. A camera that is right in 99% does not win, because the way round the corner takes 50 s.
Bits for each second: from here 0.278 / 10 = 0.028. Near 0.714 / 25 = 0.029. Round the corner 0.919 / 50 = 0.018. The slowest look has the most bits and the fewest bits for each second.
Discuss before the next slide: must the robot always use the same place?`,
  );
  D.table(
    s,
    [
      ['Look', 'Right in, time', 'Information', 'Evening costs'],
      ['From here, bad light', '80%, 10 s', '0.28 bits', { t: '57.7 s', color: X.INK }],
      ['Near the exhibit', '95%, 25 s', '0.71 bits', { t: '**55.0 s**', color: X.OK }],
      ['Round the corner, with lamps', '99%, 50 s', '0.92 bits', { t: '56.0 s', color: X.INK }],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 2.6, 2.5, 2.43], fs: 19, rowH: [0.6, 0.8, 0.8, 0.8] },
  );
  D.card(s, 0.6, 4.65, 12.13, 1.9);
  D.txt(s, ['“Evening costs”: the robot always looks from the same place and stops at the best moment.', 'The best picture is not the best choice, and the fastest is not either. What counts is **information for the time**, and the mistake at the end.'], { x: 0.85, y: 4.65, w: 11.65, h: 1.9, fontSize: 20, valign: 'middle', paraSpaceAfter: 8 });

  s = D.slide(
    'Text left',
    'One quick look and one careful look',
    [
      'The robot may mix the places. We let the computer try all mixtures.',
      'The best one takes one **quick** look and one **careful** look.',
      'If both say the same, the belief is 98.7%, and it goes. If not, it looks near again.',
      'Price: **49.8 s** instead of 55.0 s.',
    ],
    `A MIXTURE (3 min)
Belief after "quick says statue, near says statue": relation 4 x 19 = 76 to 1, that is 98.7%.
If they disagree, the near look is the stronger one: 19 : 4, 82.6%. This is not sure enough, so it looks near again.
The third place, round the corner, is not used in the best mixture. For this evening it is too slow.
Does the order matter? Here it does not: quick first or careful first, both cost 49.8 s, because a look has the same price at any time and the weights only add up (C8.G3). Quick first is natural, because the robot is already here.
Ask: "After the first look, the robot does the same in both cases: it looks again. Was the first look useless?" No. It changes what the robot does after the second one.
The mixture was found with the method of C8.5, over all combinations of answers from the three places. If the prices change, the mixture changes.`,
  );
  await fig(s, P('topic4_mix'), 'Diagram: belief 50%, quick look, careful look; if both say the same go, if they disagree look near again; average price 49.8 s', {
    key: 'Two **different** looks can be cheaper than the best one alone.',
  });

  s = D.slide(
    'Text left',
    'The question that removes half',
    [
      'A visitor has lost her bag in one of **eight rooms**. She answers only yes or no.',
      '“Is it in room 1?” The answer is mostly no, and it removes one room.',
      '“Is it in the west half?” Each answer removes **four** rooms.',
      'With halves the robot needs always 3 questions, room by room 4.4 on average.',
    ],
    `HALVES (3 min)
Eight equal rooms are three bits: 2 x 2 x 2 = 8. Each fair yes-or-no question brings at most one bit, so three is the least on average.
Room by room: 1, 2, 3, 4, 5, 6, 7 and 7 questions, 35 / 8 = 4.375 on average. (After seven times "no" one knows the last room.)
Play it with the class: think of a number between 1 and 8.
This holds if all questions cost the same. If the robot must drive to a room to look inside, the way decides, not the bits. Then the nearest likely room comes first. C4.8 has such a search in a home, with hints: the bed is in the bedroom.
Four places with 40, 40, 10 and 10% show a trap: the question with the most bits first is there not the best start (C8.G4).`,
  );
  await fig(s, P('topic4_eight'), 'Eight rooms: asking for the half needs always three questions, asking room by room 4.4 on average', {
    key: 'A good question has an answer that you **cannot guess**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Much information, no help',
    [
      'The robot does not know either how far along the hall it stands.',
      'A laser scan along the hall finds the right one of eight places. That is **3 bits**, ten times as much as the camera tells.',
      'But “left or right” does not depend on it. Going then still costs 300 s on average.',
      'The camera tells only 0.28 bits, and going then costs 120 s.',
    ],
    `USEFUL INFORMATION (3 min)
This is the counterexample to "always take the look with the most information". Bits measure how much the belief becomes sharper. They do not know which decision has to be made.
300 s and 120 s are the prices for going after the look, without the price of the look itself.
When are bits a good guide? If the whole belief is needed later, for example for a map. Or if the decision is about the same question as the bits.
In a program: calculate the worth of a look in seconds (C8.3) if you can. Use bits if this is too slow, but only for the part of the belief that matters.
A person who tells you many true things that you do not need is the same case.`,
  );
  await fig(s, P('topic4_help'), 'Comparison: a laser scan along the hall gives 3 bits and the price stays 300 s; the camera gives 0.28 bits and the price falls to 120 s', {
    key: 'Information helps only if a **decision depends on it**.',
  });
  D.deeper(s, 'C8.G4', 'Information in numbers');

  s = D.slide(
    'Text left',
    'The way can be a look, too',
    [
      'The robot drives 10 m through an empty hall to a door in a glass wall. The laser cannot see glass well, so its place becomes less sure on the way.',
      'Straight on it touches the frame in **32%** of the drives.',
      'Past the statue the way is 35 cm longer. There the laser finds its place again: **4%**.',
      'So the **longer way** is the better one.',
    ],
    `A WAY THAT KEEPS THE ROBOT SURE (3 min)
Our own small simulation, 20,000 drives for each way, and the same numbers by calculation (31.7 and 4.0%).
Coloured band: where the robot could be, twice the usual error to each side. The usual error grows with the way: 20 cm after 10 m. The door leaves 20 cm on each side.
The robot drives 0.5 m/s. Straight: 20 s, and 60 s for a touch: 39 s on average. Past the statue: 20.7 s and 23.1 s. All numbers are invented.
If a touch costs only 2 s, the straight way is better. So again the price decides.
Ships often stay near a coast, because there sailors can tell where they are. The method has its name from this: coastal navigation. Roy and others used it for the robot guide Minerva in a museum in Washington.
A planner that only counts metres (C5) cannot find this way. It needs the belief inside the plan (C8.G10).`,
  );
  await fig(s, P('topic4_way'), 'Plan of a hall: the straight way to a door in a glass wall has a wide band of possible places and touches the frame in 32%; the way past a statue is 35 cm longer and touches in 4%', {
    key: 'Drive where you can **see something you know**.',
    fs: 17,
    src: `Coastal navigation: ${D.cite('roy1999')}. Numbers: own simulation.`,
  });
  D.deeper(s, 'C8.G10', 'Ways that keep it sure');

  s = D.slide(
    'Text left',
    'The next picture of a statue',
    [
      'The guard wants a complete 3D picture of the statue. One picture shows only the side in front.',
      'Where should the camera go next? If it moves a **little**, it sees almost the same again.',
      'If it moves a **third of the round**, most of the picture is new.',
      'Mean of 300 statues after three pictures: 89% of the outline. With small steps of 30° only 46%.',
    ],
    `NEXT BEST VIEW (3 min)
Next best view is the technical name (Connolly, 1985).
Own simulation with 300 random statues in the plane: outline seen from above, 24 possible places on a circle. The camera sees a point if nothing hides it and if it does not look at it too flatly (less than 15°). The picture shows one statue: 32, 66 and 87%. Mean of all 300: 29.6, 59.0 and 88.6%.
Small steps: 29.6, 38, 46%. They have a good side, too: neighbouring pictures must show some of the same points, so that they can be put together. A real scanner therefore needs a compromise.
A program that always calculates where most unknown outline should appear reaches 82% after three pictures and 97% after five. The simple rule "a third further" is as good here, because every statue is roughly round. With complicated objects, a shelf for example, the calculation should help more; we have not simulated this.
D1 part 1 shows what is missing if a camera sees a cup from one side only.`,
  );
  await fig(s, P('topic4_views'), 'A statue from above with three camera positions a third of the round apart; 32, 66 and 87% of the outline are known after each picture', {
    key: 'A good next picture shows what is **still missing**.',
    src: `The question is from ${D.cite('connolly1985')}. Picture: one of the 300 statues. Own simulation.`,
    fs: 18,
  });
  D.deeper(s, 'C8.G9', 'The next best view');

  s = D.slide(
    'Text left',
    'An unknown building: which edge first?',
    [
      'C4.8 had a simple rule for a building without a map: drive to the **nearest edge** between known and unknown.',
      'Another rule: choose an edge with **much unknown behind it**, if it is not too far.',
      'Watch both robots in the same building. At every moment both have driven about the same distance.',
      'Which one has the better map after 30 m? Which one is finished first?',
    ],
    `TWO EXPLORERS (3 min)
The distances in the two pictures differ by up to a metre, because the robots move in steps.
White: known floor. Grey: unknown. Teal circles: edges to choose from. Orange: way driven.
Let the class vote after the first run, then watch again.
In this building: after 29 m the left robot knows 32%, the right one 48%. At 142 m it is 86% against 95%. But the left one is finished after 184 m, the right one after 273 m.
What happens: the right robot first goes through the corridor and looks into many rooms. It leaves small corners behind and must come back for them. The left one finishes each room at once.
The laser reaches 5 m here, and the building is 26 x 18 m. Position and map are perfect in this simulation. With real errors the robot must also come back to known places from time to time (C8.G8).`,
  );
  await fig(s, M('topic4_explore'), 'Animation: two robots explore the same building; the one that goes to the nearest edge finishes after 184 m, the one that prefers much unknown knows more in the middle but finishes after 273 m', {});
  D.deeper(s, 'C8.G8', 'Exploring in detail');

  s = D.slide(
    'Text left',
    'Which rule is better depends on when you stop',
    [
      'We let both robots explore 100 random buildings.',
      'Until **90%** of the floor is known, “much behind it” is faster: 126 m against 154 m.',
      'Until **no edge is left**, it is slower: 316 m against 196 m.',
      'Neither rule is the best for every job. What do you need the map for?',
    ],
    `100 BUILDINGS (3 min)
Mean way. 50%: 42 against 64 m. 90%: 126 against 154 m. 95%: 157 against 172 m. Until no edge is left: 316 against 196 m.
The programs stop when no edge of at least three squares can be reached. Then at least 99.9% of the floor is known in every building; a few single squares in corners may be missing.
In how many of the 100 buildings was "much behind it" shorter? Until 50%: 88. Until 90%: 75. Until 95%: 79. Until no edge is left: 0.
A third rule, "most unknown, no matter how far", is worse than both from 90% on: 217 m.
So nearest edge, the oldest and simplest rule (Yamauchi, 1997), is a strong opponent. Julia and others (2012) compare more rules, for further reading.
How the second rule is calculated: unknown squares that a scan from there could show, multiplied by a factor that gets smaller with the distance. We chose this factor with 30 other buildings, not with these 100.`,
  );
  await fig(s, P('topic4_compare'), 'Bars for 100 buildings: until 90% of the floor is known 154 m for the nearest edge and 126 m for much behind it; until no edge is left 196 and 316 m', {
    key: 'A rescue team wants 90% **soon**. An architect wants **every room**.',
    fs: 18,
    src: `Nearest edge: ${D.cite('yamauchi1997')}. Numbers: own simulation.`,
  });

  s = D.slide(
    'Text left',
    'When is the map good enough?',
    [
      'The last corners are the most expensive ones.',
      'The last **10%** of the map take **21%** of the way, the last 5% still 12%.',
      'It is the same question as with the two halls: does the next look change what the robot does?',
      'For a way to the exit the map may be ready long ago. For an evacuation plan one missing room is too much.',
    ],
    `ENOUGH (2 min)
Curve: for each share of the floor the mean way (100% stands for "no edge is left") of the 100 buildings with the rule "nearest edge". The band contains 80 of 100.
21% = (196 - 154) / 196 m, 12% = (196 - 172) / 196 m.
Many exploration programs stop when no edge is left. This is easy to program, but it is a decision without a price. Another good end: stop when the way to the goal can no longer become shorter, whatever stands in the unknown part.
Connect to C8.3: a look that cannot change any later action is worth nothing. Now the look is a drive of 40 m.`,
  );
  await fig(s, P('topic4_enough'), 'Curve: known floor over the way for the nearest edge; 90% are reached after about 154 m, the end after 196 m', {
    key: 'Stop when the unknown rest **cannot change** what the map is used for.',
    fs: 17,
  });

  // ═════════════════════════════ C8.5
  D.section('C8.5  Plans with “if”', 'C8.5');
  s = opener(
    'C8.5',
    'What does a plan with “if” look like?',
    ['A list of actions is not enough. The next action depends on an answer that nobody knows yet.'],
    'About 35 minutes',
    `TOPIC C8.5 (1 min)
In C6 part 2 a plan was a list: do this, then this. Today the plan has branches. Goal: from a tree to a rule that has an action for every belief, and a short program that finds the best rule.`,
  );
  await D.fit(s, P('topic5_opener'), 7.5, 0.95, 5.3, 5.5, 'A tree: from the word if two branches, then four, eight and sixteen');

  s = D.slide(
    'Text left',
    'A list of actions, or a plan with “if”',
    [
      'A list says everything before the robot starts: look five times, then follow the majority. It costs 84.8 s.',
      'The plan with “if” reads each answer: **if** one side leads by three, go. If not, look once more.',
      'Both plans use the same camera and the same prices. The second one costs 57.7 s.',
      'The difference of 27 s comes only from the “if”.',
    ],
    `LIST AND LOOP (3 min)
The comparison is known from C8.3. Here it gets another meaning: planning means more than finding the best list.
Strictly, "follow the majority" is one "if" at the very end. A list without any "if" could only do one thing at once: ask (90 s), give up (240 s) or go to one side (300 s).
In C6 part 2 a planner made a list, and when something went wrong the robot planned again. This works well if surprises are rare and planning is fast. Here every answer is a kind of surprise, so the reaction belongs into the plan.
A second reason: a planner that makes lists never buys information. In a list without any "if" a look cannot change anything, so it would only cost time. The planner would remove all looks and do the cheapest thing at once.
Ask: "Do you know a plan with if from daily life?" A cooking recipe ("if the needle comes out clean, take the cake out"), a first-aid card, a train connection with an alternative.`,
  );
  await fig(s, P('topic5_list'), 'Above: a list of five looks, then go with the majority, 84.8 s. Below: a loop: look, lead of three? yes: go, no: look again, 57.7 s', {
    key: 'If nothing that follows depends on a look, the look is **useless**.',
  });

  s = D.slide(
    'Text left',
    'A plan as a tree',
    [
      'Another evening: a cleaner gives a hint, so the belief starts at 80%. The guard is near, a question costs only **50 s**.',
      'Look. “Vase”: the belief falls to 50%, **ask** the guard.',
      '“Statue”: look again. After a second “statue” **go**. After a “vase” it is 80% again: back to the start of the plan.',
      'The guard is needed on 38 of 100 evenings.',
    ],
    `A TREE (4 min)
Read the tree from left to right. Teal: the robot looks, and the world chooses the branch. The robot chooses only at the violet boxes.
Prices: asking at once 50 s. Never asking (stop at a lead of three, hint included) 47.7 s. The tree 44.8 s. So the best plan uses both, looking and asking, at the right moment.
Between the first look and the question lies the interesting point: the robot does not ask because the time is over. It asks because the hint and the camera say different things. Then many looks would be needed, and a person is quicker.
How is the price of a tree calculated? From right to left. At each end one knows the price. One step before: average over the answers, plus the price of the look. At a violet box: take the cheapest action.
The branch "north 80%, back to the start" is no mistake: the belief is the same as at the start, so the best plan from there is the same, too. It happens on 16 of 100 evenings. A robot that went right there would pay 120 s on average, and the whole plan would cost 56.8 s.
With the way back: V = 10 + 0.32 x 50 + 0.68 x 10 + 0.008 x 600 + 0.16 x V, so V = 44.8 s. It asks on 0.32 / 0.84 = 38% of the evenings.`,
  );
  await fig(s, P('topic5_tree'), 'Tree: belief 80%, look; statue: 94%, look again; statue: go right; vase: back to 80%; after a first vase the belief is 50%: ask for 50 s; on average 44.8 s', {
    key: 'The robot chooses the action, the world chooses the **answer**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'The tree grows fast',
    [
      'Every look has two possible answers. So every look doubles the number of branches.',
      'After 10 looks the tree has 1,024 ends, after 20 more than a **million**.',
      'With more places and more kinds of looks it grows even faster.',
      'A plan that lists every branch is possible only for a few steps.',
    ],
    `GROWTH (2 min)
Powers of two: 2, 4, 8, 16, 32 ... The class can count them aloud.
If the robot could choose between three places and each gives two answers, each step multiplies by six: 60 million branches after ten steps.
In general, finding the best plan with hidden states is one of the hard problems of computer science: for a limited number of steps it was shown to be PSPACE-complete by Papadimitriou and Tsitsiklis (1987). This means that no quick general method is known, and probably none exists. The next slide shows why our museum is easy.`,
  );
  await fig(s, P('topic5_grow'), 'A growing tree; 3 looks have 8 ends, 5 looks 32, 10 looks 1,024, 20 looks 1,048,576', {
    key: 'Two answers per look: 20 looks make **1,048,576** ends.',
    src: `How hard it is in general: ${D.cite('papadimitriou1987')}`,
  });
  D.deeper(s, 'C8.G7', 'Planning with samples');

  s = D.slide(
    'Text left',
    'Many branches meet again',
    [
      '“Statue, vase” and “vase, statue” lead to the same belief: 50%.',
      'What the robot should do now depends only on its belief. The order of the answers does not matter any more.',
      'So branches with the same belief are **one point**.',
      'In our evening seven beliefs are left, instead of millions of branches.',
    ],
    `BRANCHES MEET (3 min)
Count the points in one column: at most four are possible after a given number of looks, because the lead has to be even or odd.
The seven beliefs: 1.5, 6, 20, 50, 80, 94, 98.5%. The first and the last are the ends.
This is the most important idea of the topic. The belief contains everything from the past that matters for the future. One does not have to remember the answers. In C3 part 2 the same property made the filter simple.
When does it fail? If the looks are not independent, "belief" must contain more, for example "the camera is fooled here". C8.6 and C8.G12.
Compare with C5 part 1: many ways lead to the same crossing. From there on the best way is the same for all.`,
  );
  await fig(s, P('topic5_meet'), 'The branches form a net: seven levels of belief, 98.5, 94, 80, 50, 20, 6 and 1.5%; at the top and the bottom the robot goes', {
    key: 'The belief is a **summary of everything** the robot has seen.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'A rule for every belief',
    [
      'So the robot does not need a tree. It needs one table: which action belongs to which belief?',
      'Such a rule is called a **policy**.',
      'Our best policy fits on a line: look between 4.2% and 95.8%, else go.',
      'If a loud noise or a new hint changes the belief, the robot reads the new action. It does not plan again.',
    ],
    `POLICY (3 min)
The calculation gives the borders 4.17% and 95.83%. Exactly on a border both actions cost the same. With our camera only seven points on the line are reached, but the rule is defined for every belief, for example after a hint of 73%.
Two borders, one number each. All the thinking of the last hour is stored in two numbers.
The word policy comes back in D2: a robot that learns by trying learns exactly such a table, from states to actions. There it does not know the chances and the prices before. Here it does, so it can calculate.
In C5 part 2 (C5.G18) the wet floor had a rule for each square: which step from here. The same idea: there the state is a place, here it is a belief.`,
  );
  await fig(s, P('topic5_ruler'), 'A line of beliefs from 0 to 100%: go left below 4.2%, look once more in the middle, go right above 95.8%', {
    key: 'Plan: a list for one future. **Policy:** an action for every belief.',
  });
  D.deeper(s, 'C8.G2', 'POMDP: the general case');

  s = D.slide(
    'Text left',
    'The computer finds the borders by itself',
    [
      'Start: no look is allowed, and the robot must choose a side. This gives the dashed line.',
      'Round 1: one look is allowed. It helps in the middle, and the price falls to 130 s.',
      'Each round allows **one more look**. The price falls less and less.',
      'After about 40 rounds nothing changes any more: 57.7 s at 50%.',
    ],
    `VALUE ITERATION (4 min)
Name of the method: value iteration (Bellman, 1957). C5.G18 used it for the wet floor, and D2.G1 has it for learning. If the class knows these, say so. If not, the animation is enough.
Violet curve: price from here on, for each belief, if the robot acts in the best way. Teal bar: beliefs at which a look is the best action. It becomes wider from round to round.
Price at 50%: 300, 130, 130, 85.6, 85.6, 71.1, 71.1 after 0 to 6 rounds, 64.1 after 8, 57.7 after 40.
Ask: "Why does the second look bring nothing?" From 50% two looks give either two equal answers or a tie. That is the surprise of C8.3 again. The third look breaks the tie.
Nobody told the program that a lead of three is a good idea. It comes out.`,
  );
  await fig(s, M('topic5_borders'), 'Animation: the price for every belief falls round by round from a high dashed roof to a flat curve; the range in which the robot looks grows to 4 to 96%', {
    fs: 17,
    key: 'Violet: price from here on. Teal: here a look is the best action.',
  });

  s = D.slide(
    'Text left',
    'The program behind it',
    [
      '**b** is the belief for each lead from −20 to +20.',
      '**stop** is the cheapest way to end now: go, or ask the guard.',
      '**look** is 10 s plus the average over both answers. An answer moves the lead by one.',
      '**V** keeps the smaller one. After enough rounds V is the price of the best policy.',
      'The robot looks where V is smaller than stop.',
    ],
    `THE PROGRAM (3 min)
This program is complete. It runs as it stands here (source/C8/C8_code_on_slides.py) and prints 57.69.
Read only the two lines "yes" and "look" with the class. Everything else is preparation.
yes: chance that the next answer is "statue". If the belief is b, it is 0.8 b + 0.2 (1 - b).
i is the place in the list. Lead 0 has the number 20.
The rounds are not the same as in the animation, for two reasons: here the guard may be asked from the start (90 s instead of 300), and each new price is written into the list at once, so the next line already uses it. The end is the same.
Things to change: 0.8 and 0.2 (camera; then the 4 in the second line must become the relation of the two, 0.9 / 0.1 = 9), WRONG, ASK.
C5.G18 has the same loop with squares of a floor instead of leads. Only the list of states is different.`,
  );
  D.code(
    s,
    `LOOK, WRONG, ASK = 10, 600, 90
b = [4**k / (4**k + 1) for k in range(-20, 21)]
stop = [min(WRONG * min(p, 1 - p), ASK) for p in b]
V = stop[:]                # price from here on

for round in range(100):
    for i in range(1, 40):
        yes = 0.8 * b[i] + 0.2 * (1 - b[i])
        look = LOOK + yes * V[i+1] + (1-yes) * V[i-1]
        V[i] = min(stop[i], look)

print(V[20])               # lead 0: 57.69`,
    5.7,
    1.35,
    7.03,
    4.3,
    14,
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, '12 lines find the best rule for **every** lead at once.', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'C8.G1', 'Chance, but no hidden state');

  s = D.slide(
    'Text left',
    'Your turn: the short way may be closed',
    [
      'Two ways lead to the goal. The long one takes 100 s and is always open.',
      'The short one takes 40 s. A door stands in it after 30 s. On 3 of 10 evenings it is **closed**: 30 s back, then the long way.',
      'The robot can also ask the door by radio. This takes 5 s, and the answer is right.',
      'Calculate the average time of all three plans.',
    ],
    `YOUR TURN (4 min)
Three minutes in pairs with paper. Help: write down for each plan what happens on the 7 open and on the 3 closed evenings.
Do not show the next slide before most pairs have three numbers.
For quick pairs: how long may the question take before it is no longer worth it? (18 s.) And: from which share of closed evenings on is the long way better than trying the short one without asking? (40 + p x 120 = 100, so p = 0.5.)`,
  );
  await fig(s, P('topic5_closed'), 'Two ways from start to goal: a short one of 40 s with a door that is closed on 3 of 10 evenings, a long one of 100 s; a radio question costs 5 s', {
    key: 'Which plan is the fastest **on average**?',
  });

  s = D.slide(
    'Text left',
    'The answer: ask first, then choose',
    [
      'Always the long way: **100 s**.',
      'Try the short way: 40 s on seven evenings, 160 s on three. Average **76 s**.',
      'Ask first: 5 s, then 40 s or 100 s. Average **63 s**.',
      'Without the 5 s it would be 58 s. So the answer of the door is worth 76 − 58 = **18 s**.',
    ],
    `THE ANSWER (2 min)
0.7 x 40 + 0.3 x 160 = 28 + 48 = 76. 5 + 0.7 x 40 + 0.3 x 100 = 5 + 28 + 30 = 63.
The third plan is a small tree with one "if". It is better than both plans without "if".
In C5 the robot plans again when the way is blocked. Here it buys the information before it starts.
Many robots in buildings with electric doors can do this today: the door is asked over the network (C1).`,
  );
  await fig(s, P('topic5_closed_answer'), 'Bars: always the long way 100 s, short way and turn back if closed 76 s, ask first and then choose 63 s', {
    key: 'The answer is worth 18 s and costs 5 s. **Ask.**',
    fs: 18,
  });

  s = D.slide(
    'Title only',
    'Simple rules, and what they cost',
    null,
    `SHORTCUTS (4 min)
In a real robot the belief is much larger, and the best policy cannot be calculated. Then one takes a simple rule. In our museum we can see what each one loses, because the best rule is known.
All prices with the guard (90 s), calculated exactly, start at 50%.
Most likely hall: it goes at once, 300 s, also with a perfect camera, because it never looks.
One look ahead: it compares "look once and then stop" with "stop now". From 50% this is 130 against 90, so it calls the guard at once. With the good camera it misses that a second and a third look would pay.
Go at 95%: a fixed limit. With the camera of 80% it is as good as the best rule. With 60% it needs 37 looks on average and still has 3.8% mistakes. Let the class guess the reason: the limit does not know the price of a look. (In the exercise this rule stops after 20 looks and asks. Then it costs 254 s with the camera of 60%.)
The best rule asks at once with the bad camera: 90 s.
C8.G6 has one more shortcut that is often used, QMDP.`,
  );
  D.table(
    s,
    [
      ['Rule', 'What it does', 'Camera 80%', 'Camera 60%'],
      ['Most likely hall', 'takes its best guess as the truth and goes', { t: '300 s', color: RED }, { t: '300 s', color: RED }],
      ['One look ahead', 'looks only if the next look alone is worth it', { t: '90 s', color: AMB }, { t: '**90 s**', color: X.OK }],
      ['Go at 95%', 'looks until it is 95% sure, without a limit', { t: '**57.7 s**', color: X.OK }, { t: '392 s', color: RED }],
      ['Best rule', 'calculated with all prices, for every belief', { t: '**57.7 s**', color: X.OK }, { t: '**90 s**', color: X.OK }],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.53, 1.85, 1.85], fs: 19, rowH: 0.74 },
  );
  key(s, 'A simple rule can be as good as the best one. But only **where you have tested it**: a new camera, a new price, and it may fail.', 5.35, 1.15, 19);
  D.deeper(s, 'C8.G6', 'Shortcuts and their price');

  s = D.slide(
    'Text left',
    'The rule inside a robot program',
    [
      'C6 part 1 showed behaviour trees. Our policy fits into one.',
      'The conditions ask the **belief**. The actions are go, look and ask.',
      'If nothing else works, the last branch gives up in an orderly way.',
      'The numbers in the conditions, for example 96%, are **calculated** from the prices. Nobody guesses them.',
    ],
    `IN A PROGRAM (2 min)
Reading: the Fallback tries its children from left to right and takes the first that succeeds. A Sequence needs all its children.
After each look the tree is asked again from the start, with the new belief.
"Would a look still pay?" is the question of C8.3: worth against price. In a program it is a table that was calculated before.
If a price changes, one calculates the table again. The tree stays as it is.
For people who know C6.2: the first branch stands on the left because the best result is there, not because it is the most frequent.`,
  );
  await fig(s, P('topic5_bt'), 'Behaviour tree: a Fallback with three Sequences, belief above 96% then go, a look still pays then look, guard is there then ask, and a last branch give up and tell the guard', {});

  // ═════════════════════════════ C8.6
  D.section('C8.6  Ask, give up, and doubt the numbers', 'C8.6');
  s = opener(
    'C8.6',
    'When should it ask, or give up?',
    ['Help from a person has a price. And the belief itself can be wrong.'],
    'About 26 minutes',
    `TOPIC C8.6 (1 min)
Two parts. First: asking and giving up are actions like all others. Second, and more important: what if the numbers in the belief are not true? Everything until here depends on them.`,
  );
  await D.fit(s, P('topic6_opener'), 7.5, 0.95, 5.3, 5.5, 'The robot asks a person: Where am I? 90 seconds of a person');

  s = D.slide(
    'Text left',
    'Asking wins if the camera is weak or the question cheap',
    [
      'The best first action depends on two numbers: how good is the camera, and what does a question cost?',
      'Good camera, expensive question: the robot **looks**.',
      'Weak camera or cheap question: it **asks at once**.',
      'Both are bad: it **gives up**, and this is also a result.',
    ],
    `A MAP OF DECISIONS (3 min)
Each point in the chart is one pair of numbers. The colour is the best first action from 50 : 50, calculated with the program of C8.5. A look costs 10 s, a mistake 600 s, giving up 240 s.
The black point is our evening: camera 80%, question 90 s. It lies in the range "look", not far from the border. With a camera of 72% it would cross it (looking costs 93.9 s there, with 73% still 87.8 s), or with a question for 57 s or less.
Let the class move the point: guard asleep (the question becomes expensive, the point moves up), new lamps (to the right), a question by radio that takes 20 s (down).
E2.3 has the same choice, to ask or to guess, for a cart that hears a wish in a noisy library.`,
  );
  await fig(s, P('topic6_map'), 'Chart with three areas over camera quality and price of a question: ask at once for weak cameras or cheap questions, look for good cameras, give up in the corner of very weak cameras and expensive questions', {
    key: 'Asking is no failure of the robot. It is the **cheapest action** in the yellow area.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'A question takes the time of a person',
    [
      'One guard answers in 90 s on average. How many robots can share him?',
      'After each answer a robot works for 30 minutes on average until its next question. If two ask at the same time, one waits.',
      'With 10 robots an answer takes 148 s, with 20 robots already **340 s**.',
      'From 17 robots on, asking costs more than giving up.',
    ],
    `THE QUEUE (3 min)
Own calculation with the queue formula, checked with a simulation (the same within 1 s for up to 15 robots, within 2 s up to 30).
Values: 1 robot 90 s, 5: 110, 10: 148, 15: 215, 20: 340, 25: 569, 30: 923 s.
The model: a robot that waits asks nothing new. So with 10 robots a robot asks every 32 minutes on average, with 20 every 36 and with 30 every 45 minutes. If 20 robots really asked every 30 minutes, one guard would have no free second, and the queue would grow without end.
Working and answer times are random (exponential distribution). The guard has no other work in this model. In reality he has, and it is worse.
C6.7 and C6.G10 have the same effect with other numbers. It is one reason why "the robot can always ask" is no plan for a large fleet.
The price of a question therefore belongs to the fleet, not to the robot: if the guard is busy, the robots should look for themselves a little longer. They could read the length of the queue.`,
  );
  await fig(s, P('topic6_guard'), 'Bars: waiting and answer take 90 s with one robot, 110 s with 5, 148 with 10, 215 with 15, 340 with 20 and 569 with 25; giving up costs 240 s', {
    key: 'The price of a question **grows** with the number of robots that ask.',
    fs: 17,
  });
  
  s = D.slide(
    'Title only',
    'Giving up is an action, too',
    null,
    `GIVING UP (3 min)
Nobody is there to ask. Camera 55%: if the robot must choose a side in the end, the best rule costs 280 s. Giving up at once costs 240 s. One look first and then giving up would cost 250 s, because one answer of this camera changes nothing. So it gives up at once. Camera 60%: 219 s with looking. It looks, 8 times on average, and 23% of the evenings end in the alarm. This is the best it can do, and nobody will like it.
Ask: "What would you change here?" More light, a better camera, a sign on the wall. The best improvement is often not in the program.
How to give up well is a question of design. The list on the right shows what a robot should do. A robot that stops in a doorway and says "error 17" has given up badly.
Stopping is not always the safe action: a car on a motorway, a robot that holds a hot pan, a drone in the air. The wanted end is the safe state of lecture C6. It has to be chosen before the first drive (E3).`,
  );
  D.table(
    s,
    [
      ['Nobody to ask', 'Look, then choose a side', 'Give up at once', 'Decision'],
      ['Camera right in 55%', '280 s', '240 s', { t: '**give up at once**', color: X.G }],
      ['Camera right in 60%', '219 s', '240 s', { t: '**look**, 8 times on average', color: X.S }],
      ['Camera right in 80%', '57.7 s', '240 s', { t: '**look**, 4.8 times on average', color: X.S }],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.2, 2.1, 3.63], fs: 19, rowH: 0.62 },
  );
  cards(
    s,
    [
      ['Stop in a good place', 'Not in a doorway, not on the stairs. The box stays safe.', X.INK],
      ['Say what you know', '“North or south hall, 50 to 50. The light is too weak for my camera.”', X.T],
      ['Make it easy to help', 'Send the picture. One tap of the guard is enough to go on.', AMB],
    ],
    4.1,
    2.45,
    { f1: 20, f2: 18 },
  );

  s = D.slide(
    'Title only',
    'Predict first: is 98% really 98%?',
    null,
    `PREDICT (2 min)
Hands up. The robot is the one of C8.3 with the best rule. Its program has no error.
The reflection is new: on one evening in ten the light falls so that all looks from this place are wrong. The first look of an evening is still right in 80% of the evenings. (All pictures of all evenings together: 81.8%, because the bad evenings are short.)
If students ask whether the robot knows about the reflection: no. Its program believes that each look is new.`,
  );
  ask(s, 'The robot now **stays where it is** and looks again and again from the same place. On one evening in ten a reflection fools the camera there **every time**. It stops when it says **98.5% sure**. In how many of 100 cases is it right?', 1.35, 1.3);
  choices(s, ['In 98 or 99', 'In about 95', 'In about 90'], 2.85);
  key(s, 'The program contains no error. The rule of Bayes is applied correctly.', 6.1, 0.5, 17);

  s = D.slide(
    'Text left',
    'The same place repeats the same mistake',
    [
      'It is right in only **90%**, although it says 98.5%.',
      'On a bad evening all looks are wrong together. The robot becomes very sure of the wrong hall.',
      'Would more looks help? With a lead of five it says 99.9%, and it is still right in 90%.',
      'The program counts one mistake many times, as if each were new.',
    ],
    `EQUAL MISTAKES (3 min)
Answer C: calculated 89.8% (exercise, experiment 7). The evening costs 98.6 s instead of 57.7.
With a lead of four: says 99.6%, right 89.98%. Lead five: says 99.9%, right 90.0%. The 10% of the bad evenings cannot be removed by looking again.
A robot that knows about the reflection would calculate differently: after two equal answers 86.5%, and after eight equal answers only 77.8%. Too much agreement from one place is a hint that something is wrong (C8.G12). Its best rule is to ask at once (90 s). If nobody is there, it stops at a lead of two and pays 92.7 s.
What helps: move before each look, use another sensor, ask a person. In one word: independent looks.
The same trap: five websites that all copied from one source. Ten neural networks that were trained with the same photos. Two safety sensors that become blind in the same steam (E3 calls this a common cause).`,
  );
  await fig(s, P('topic6_same'), 'Bars: a robot that moves before each look says 98.5% and is right in 98.5%; one that looks again from the same place says 98.5% and is right in 89.8%', {
    key: 'Change something before you look again: **place, light or sensor**.',
    fs: 18,
  });
  D.deeper(s, 'C8.G12', 'Beliefs that are too sure');

  s = D.slide(
    'Text left',
    'Count how often it is right',
    [
      'Another silent mistake: the program believes that the camera is right in 80%, but the lamp is old and it is only **65%**.',
      'The robot still says 98.5%. It is right in 86.5%.',
      'The robot cannot notice this from its own belief. **We** have to count.',
      'Collect the cases with the same belief and look how many were right.',
    ],
    `CALIBRATION (4 min)
Each point is one lead, from 1 to 4: what the robot says then, and how often it is really right. On the dashed line both are equal. The belief is called calibrated if the points lie on this line.
Green: the number of the camera is true. Red: it is 65% in truth, the program uses 80%. It says 80, 94.1, 98.5, 99.6% and is right in 65, 77.5, 86.5, 92.2%.
How many evenings must one count? For 98.5% at least a few hundred: of 100 evenings 1 or 2 should be wrong, and 0 to 4 happen easily by chance. A robot that is right in 86.5% shows it much earlier.
D0.G8 does the same with the scores of a neural network. Guo and others (2017) found that large networks are often too sure.
Practical advice: write down belief and truth for every evening. It costs little here, because the alarm tells the truth, and it is the only test of the numbers that everything today depends on.`,
  );
  await fig(s, P('topic6_calibration'), 'Chart: how often it is right over what it says; green points on the diagonal, red points far below it: it says 98.5% and is right in 86.5%', {
    key: 'A belief is a promise. **Check it** with many cases.',
    fs: 17,
  });
  D.deeper(s, 'C8.G12', 'Beliefs that are too sure');

  s = D.slide(
    'Text left',
    'A real search with a wrong assumption',
    [
      'In 2009 an airliner crashed into the Atlantic. 228 people died. The wreck lay deep on the sea floor.',
      'Ships listened for the beacons of the flight recorders and heard nothing. This area seemed to be excluded.',
      'In 2011 a team calculated a new map of belief. It allowed that **both beacons had failed**.',
      'The wreck was found within a week, in the area that had been listened to.',
    ],
    `A REAL SEARCH (4 min)
Speak calmly here. People died in this accident, and the search was important for their families and for the safety of others.
Air France flight 447, June 1, 2009. Stone and others describe the calculation. All searches of two years, also those that found nothing, went into one map of belief.
"We heard nothing" can mean two things: the wreck is not here, or the beacons are silent. How strongly the silence counts depends on how surely a beacon works. The team used 80% for one beacon. If two beacons fail independently, at least one works in 96%. If the same crash destroys both, it is only 80%. The team counted with both cases, with a weight of 25% for "independent" and 75% for "together". A microphone can also miss a beacon that works, so the silence counted as a search that finds the beacons in 77% of the cases. Because of their doubts they also calculated the map for the case that both beacons had failed. The wreck lay in the likely area of this second map.
The wreck was found on April 3, 2011, after one week of undersea search in that year. Tests of one beacon showed that it was damaged. Probably both had failed.
The connection to our robot: two beacons in one crash are like two looks from the same place.
The drawing is ours, with invented numbers. It shows only the idea.`,
  );
  await fig(s, P('topic6_search'), 'Two maps of belief with invented numbers: if the beacon surely works, the searched box is empty and one searches outside; if it may be broken, the box stays the most likely place', {
    key: '“Nothing found” is also an answer. It can be **wrong**, like any other.',
    fs: 17,
    src: `${D.cite('stone2014')}. Drawing: invented numbers.`,
  });

  s = D.slide(
    'Title only',
    'The whole lecture on one page',
    null,
    `THE WHOLE RULE (3 min)
Go through the five lines with a new example from the class, for example a robot that brings medicine to one of two rooms, or a delivery robot in front of a wet road.
For each line ask: which number do we need, and who can give it to us?
Line 2 needs the share of right answers of the sensor, measured in the worst light. Line 3 needs prices from the people who pay. Line 5 needs time after the delivery.
If the class can fill in all five lines for a new robot, the goal of the lecture is reached.`,
  );
  H.rows(
    s,
    [
      ['1  Rules first', 'Actions that could hurt a person are crossed out. No belief can bring them back', RED],
      ['2  Belief', 'Keep every possible place with a number. Work each answer in', X.T],
      ['3  Prices', 'For every action: chance × price of each result, added up. Looking and asking are actions, too', X.INK],
      ['4  Choose', 'Take the cheapest action: go, look, ask or give up. Think more than one look ahead', X.A],
      ['5  Check', 'Count how often “98% sure” was right. Correct the numbers of the sensor', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.86,
    0.12,
    2.7,
    { f1: 21, f2: 19 },
  );
  key(s, '**Sure enough** means: going now costs less on average than every other plan.', 6.2, 0.55, 18);

  // ═════════════════════════════ EXERCISE
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Exercise: the guard robot in Webots',
    [
      '**Guess first,** because the first run starts by itself. A look is right with 80%, and the robot goes when it is 90% sure. On how many of 100 evenings does the alarm ring?',
      'Then open **left_or_right.wbt** in Webots. The control panel opens in the browser. Each experiment has a question: **predict first**, then press Run.',
      'You can change the camera, all prices, the hint of the cleaner and the rule.',
      'After the evening in the museum the panel shows the **average bill** of the same rule, calculated and from 10,000 played evenings.',
    ],
    `EXERCISE (1 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1: one evening in the museum, then the calculated averages of all evenings. So collect the guesses first, and do not tell the result.
Folder: webots_exercises/C8_left_or_right. Webots R2027a and Python 3. Nothing is downloaded. The exercise is not collected and not graded.
The panel is the same as in the other lectures: experiments on top, own values below, then the run and the results.
Show the first experiment if there is time.
The camera in this exercise is a random number that is right in 80% of the looks. The program does not recognise pictures.
The movement is an animation: the program puts the robot from place to place along ways that we have checked. It does not avoid collisions, and it has no protective stop. A real robot near people needs both (C8.2, E3).`,
  );
  await D.fit(s, A + 'C8_exercise_panel_predict.png', 5.7, 1.35, 7.03, 5.25, 'Control panel, experiment 3: the price of a mistake, with three answers to choose from and three buttons to run it');

  s = D.slide(
    'Title only',
    'What the panel shows',
    null,
    `THE PANEL (1 min)
Left: the museum from above with the way of the robot. The violet point on the scale is the belief: at the top sure of the north, at the bottom sure of the south.
Right: the belief over time and the two borders of the rule. If the belief reaches a border, the robot goes.
Thin grey lines: the run before, with the values as delivered.
In this run the numbers were own values (limit 97%, camera 78%), not the ones as delivered (90% and 80%). The first look was wrong.
Below the pictures the panel lists every run: the evening and its bill, then the calculated averages of the rule (bill, looks, alarms, how sure it says it is and how often it is right), the average of 10,000 played evenings with plus or minus, and the best bill for independent looks.`,
  );
  await D.fit(s, A + 'C8_exercise_panel_map.png', 0.6, 1.35, 6.0, 4.2, 'Panel: plan of the museum with the way of the robot to the workshop, and the belief on a scale beside it');
  await D.fit(s, A + 'C8_exercise_panel_curve.png', 6.75, 1.35, 5.98, 4.2, 'Panel: curve of the belief over time with the two borders of the rule');
  key(s, 'Left: the way, and the **belief** on a scale. Right: the belief over time, between the two **borders** of the rule. This run: limit 97%, camera 78%.', 5.75, 0.8, 18);

  s = D.slide(
    'Title only',
    'Eight experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiment 7 has a second evening worth watching: LUCK = 15 shows the reflection, and the robot becomes very sure of the wrong hall.
Experiments 1 to 7 need no programming. Minimum for everybody: 2, 4 and 7. For people who program: 8.
The numbers come two slides later. If the class does the exercise at home, stop before it.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'What changes', 'Question'],
      ['1  As delivered', 'nothing: it goes at 90%', 'On how many of 100 evenings does the alarm ring?'],
      ['2  How sure is sure enough?', 'limit 75, 95, 99, 99.99%', 'Which limit has the smallest bill?'],
      ['3  The price of a mistake', '60, 600, 6,000 s', '100 times as expensive: how many looks more?'],
      ['4  Dark and bright', 'camera 60% and 95%', 'What does the best rule do in the dark?'],
      ['5, 6  A hint; nobody there', 'first belief; no guard', 'When does it go, or give up, without a look?'],
      ['7, 8  Same place; your rule', 'no move; your function', 'Is 98.5% true? Is your rule cheaper than 60 s?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 3.2, 5.03], fs: 17, rowH: 0.66 },
  );
  key(s, 'Write your prediction down. A wrong one shows you what to look at.', 6.1, 0.6, 18);

  s = D.slide(
    'Text left',
    'Experiment 8: your own rule',
    [
      'The function gets the belief and the number of looks. It gives back one word: look, right, left, ask or leave.',
      'As delivered it goes at once: 300 s.',
      'Write a rule that costs **less than 60 s**.',
      'The second button takes a camera of 60%. Is your rule still good? What does it have to know?',
    ],
    `YOUR RULE (1 min)
Do not show a solution. One that works with the numbers as delivered: look while the expected price of a mistake is higher than the price of one look: min(belief, 1 - belief) x 600 > 10. It costs 57.7 s, as good as the best rule.
After that go right if belief >= 0.5, else left.
With a camera of 60% the same rule needs 53.6 looks on average and costs 543 s (calculated; the exercise stops every rule after 200 looks). Asking at once costs 90 s. The rule does not know that its looks are weak.
A better rule calculates the worth of several looks, or uses the function best_rule() of tools.py.
The buttons of experiment 8 set all other values as delivered. This matters: after experiment 7 the robot may still stand still, and then no rule can come below 90 s.
The same belief and the same number of looks must always get the same answer. A rule with a random number inside cannot be calculated.
The file is controllers/left_or_right/left_or_right.py.`,
  );
  D.code(
    s,
    `def my_rule(belief, looks):
    """Answer "look", "right", "left",
    "ask" or "leave"."""

    return "right" if belief >= 0.5 else "left"`,
    5.7,
    1.35,
    7.03,
    2.2,
    16,
  );
  D.card(s, 5.7, 3.75, 7.03, 2.85);
  D.txt(s, ['**How do you know that it is good?**', '- Compare the calculated average with the best bill.', '- Try it with a bad camera and with an expensive mistake.', '- Look at the alarms, too, not only at the average.'], { x: 5.95, y: 3.9, w: 6.55, h: 2.55, fontSize: 19, paraSpaceAfter: 8, valign: 'middle' });

  s = D.slide(
    'Title only',
    'For the next lesson: the results',
    null,
    `RESULTS (5 min, in the next lesson)
Bills, looks and alarms are calculated without chance. The panel also plays 10,000 evenings and prints how far such an average usually lies from the calculated one: experiment 1 62.7 plus or minus 2.8 s (calculated 64.7), the delivered my_rule 292.7 plus or minus 6.0 s (calculated 300). The expensive evenings are rare, so chance has a large influence.
The rule "go when sure enough" stops after 20 looks and asks (MOST_LOOKS). So 95% costs 57.8 s and not 57.7.
Experiment 2: 95% and 98% give the same rule, because the belief jumps from 94.1 to 98.5%. 75%: 130 s. 99%: 68.7 s. 99.99%: 119.4 s.
Experiment 3: 1, 4.8 and 8.3 looks.
Experiment 4: dark, it asks at once, 90 s. Bright: 2.2 looks, 23.8 s.
Experiment 5: hint of 80%: 47.7 s. Hint of 98%: it goes at once, 12 s.
Experiment 6: camera 55%: it gives up at once, 240 s. 60%: 8.1 looks, 22.9% alarms, 219 s. It goes when it is only 77.1% sure.
Experiment 7: it says 98.5% and is right in 89.8%.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Looks', 'Alarm', 'Average bill'],
      ['1  Goes at 90%', '2.9', '5.9%', '64.7 s'],
      ['2  Goes at 95%; at 99.99%', '4.8; 11.4', '1.5%; 0.01%', '**57.8 s**; 119.4 s'],
      ['3  Mistake 6,000 s, best rule', '8.3', '0.1%', '89.0 s'],
      ['4  Camera 60%, best rule', '0: it asks', '0%', '90.0 s'],
      ['5  Hint of 98%, best rule', '0: it goes', '2.0%', '12.0 s'],
      ['7  Same place, says 98.5%', '3.8', '**10.2%**', '98.6 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 2.3, 2.4, 2.73], fs: 18, rowH: 0.64 },
  );
  key(s, 'All numbers are calculated. 10,000 played evenings lie near them: experiment 1 gives 62.7 s, plus or minus 2.8 s.', 6.0, 0.65, 17);

  // ═════════════════════════════ WRAP-UP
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
      ['C8.1', 'Keep **every possible place** with a number. Work each answer into the numbers.', X.T],
      ['C8.2', 'Sure enough depends on the **price of the mistake**. No number fits every job.', RED],
      ['C8.3', 'A look is worth something only if it **can change what the robot does later**.', X.S],
      ['C8.4', 'Look where the answers would be **different**, and where they matter for the decision.', X.OK],
      ['C8.5', 'A **policy** has an action for every belief. A list has only one future.', X.A],
      ['C8.6', 'Asking and giving up have a price, too. And **count** how often “98%” is right.', AMB],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'calculate',
        ask: [
          'Belief 90% north. The wrong side costs 400 s, a question 30 s. Go or ask? Where is the border?',
          'The camera is right in 80% of the looks, in both halls. It says: statue, vase, statue, statue. How large is the lead, and what is the belief (start: 50%)?',
          'A robot is at 50 : 50, the wrong side costs 100 s. One look is right in 90% and costs 15 s. After it the robot must go. Is the look worth it?',
          'A lift is free on 8 of 10 evenings: 60 s. If it is taken, the robot loses time: 200 s in total. The ramp always takes 90 s. A radio question to the lift takes 4 s. What is best?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'Somebody says: “My robot is 95% sure, so it may go.” Which two questions do you ask?',
          'Give an example of a look that brings much information and still does not help.',
          'The robot stands still and takes ten pictures in one second. In the same light all ten are right, or all ten are wrong. All say “statue”. How sure may it be?',
          'On 40 evenings the robot said “98% sure”. It was right on 34 of them. What do you conclude, and what do you check first?',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThese questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      'Going costs 0.10 × 400 = 40 s, asking 30 s: ask. Border: 30 / 400 = 7.5% doubt, a belief of 92.5%.',
      '3 − 1: lead 2, belief 94%.',
      'Now 50 s, after the look 10 s. It is worth 40 s and costs 15 s: yes.',
      'Lift 88 s, ramp 90 s, ask first 4 + 48 + 18 = 70 s: ask first.',
      'What does a mistake cost? And who has counted that “95%” is right in 95 of 100 cases?',
      'The scan along the hall: 3 bits, but nothing about left or right.',
      '80%, as after one picture. The other nine can only repeat it.',
      'One mistake was expected, six came. Very probably 98% is wrong. First check the camera in this light.',
    ],
    `ANSWERS (2 min)
4: lift 0.8 x 60 + 0.2 x 200 = 48 + 40 = 88. Ask first: 4 + 0.8 x 60 + 0.2 x 90 = 4 + 48 + 18 = 70.
5: other good questions: sure of what? What else could it do, look again or ask?
7: the answer depends on how the mistakes belong together. Ten copies: 80%. Ten new looks with their own mistakes: over 99.99%. The reflection of C8.6 on one evening in ten: 73.5%, less than after one picture (C8.G12). Without such a statement there is no single right number.
8: with 98% one expects 0.8 mistakes on 40 evenings. If the evenings are independent of each other, six or more happen by chance in fewer than 1 of 5,000 such tests. Also right: check whether several looks came from the same place.`,
  );

  D.terms(
    [
      ['Belief', 'Every possible state of the world with a number for how sure the robot is. Together the numbers are 100%.', 'C8.1'],
      ['Lead', 'Number of answers for one side minus number for the other. For two halls and equal looks it gives the belief.', 'C8.1'],
      ['Expected price', 'Chance of each result times its price, added up. The average over many equal evenings.', 'C8.2'],
      ['Threshold', 'The belief at which two actions cost the same. On one side the robot acts, on the other it does not.', 'C8.2'],
      ['Value of information', 'How much cheaper a decision becomes on average, if the robot hears an answer before it decides.', 'C8.3'],
      ['Sequential test', 'A test that stops as soon as the evidence is strong enough. The number of looks is not fixed before.', 'C8.3'],
      ['Independent looks', 'Looks whose mistakes have nothing to do with each other. Only then may their answers be counted one by one.', 'C8.6'],
      ['Bit', 'Unit of information: what a perfect answer to a fair yes-or-no question tells.', 'C8.4'],
      ['Information gain', 'How many bits of uncertainty a look removes on average.', 'C8.4'],
      ['Next best view', 'The next place for a camera from which it probably learns most for its effort.', 'C8.4'],
      ['Frontier', 'The edge between known free floor and unknown floor in a map. Exploring robots drive there.', 'C8.4'],
      ['Contingency plan', 'A plan with “if”: what the robot does next depends on what it finds.', 'C8.5'],
      ['Policy', 'A rule that has an action for every state or every belief.', 'C8.5'],
      ['Value iteration', 'A calculation that improves the price from here on round by round, until nothing changes.', 'C8.5'],
      ['MDP', 'Markov decision process: states, actions, chances and prices. The robot always knows the state.', 'C8.G1'],
      ['POMDP', 'The same, but the state is hidden (partially observable). The robot has only its answers and its belief.', 'C8.G2'],
      ['Calibration', 'Of all cases with “90% sure”, 90% are right. One checks it by counting.', 'C8.6'],
    ],
    `WORDS
For reading at home, no time in the lesson. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'A good place to continue', ids: [['thrun2005', 'Chapters 14 to 17: decisions, hidden states, exploration'], ['kaelbling1998', 'The classic introduction to hidden states'], ['kurniawati2022', 'What works on robots today']] },
      { head: 'Deciding and looking', ids: ['wald1945', 'wald1948', 'pabbaraju2025', 'shannon1948', 'bellman1957', 'howard1966', 'puterman1994', 'altman1999', 'smallwood1973', 'papadimitriou1987'] },
      { head: 'Hidden states and samples', ids: ['littman1995', 'pineau2006', 'kurniawati2008', 'silver2010', 'ye2017', 'kaelbling2013', 'lauri2023'] },
      { head: 'Maps, views and ways', ids: ['connolly1985', 'yamauchi1997', 'roy1999', 'gonzalezbanos2002', 'burgard2005', 'prentice2009', 'julia2012', 'bircher2016', 'isler2016', 'placed2023', 'nemhauser1978'] },
      { head: 'Risk and checked beliefs', ids: ['brier1950', 'rockafellar2000', 'rockafellar2002', 'blackmore2011', 'stone2014', 'guo2017', 'majumdar2020'] },
      {
        head: 'Pictures and numbers',
        lines: [
          'Made for this course, with invented prices and random buildings. Programs: source/C8 and webots_exercises/C8_left_or_right.',
        ],
      },
    ],
    `SOURCES
What was read of each source is written in source/C8/C8_facts_and_sources.md.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['C8.G1', 'Decisions with chance: MDP', 'Three ways to the best rule, and a deadline'],
      ['C8.G2', 'Hidden states: POMDP', 'The belief as state, value lines, how hard it is'],
      ['C8.G3', 'The test that stops by itself', 'Two borders from two allowed shares of mistakes'],
      ['C8.G4', 'Information in numbers', 'Entropy, expected gain, and a trap'],
      ['C8.G5', 'The value of a look', 'Formula, upper limit, several looks'],
      ['C8.G6', 'Shortcuts and what they lose', 'Most likely state, QMDP, a few looks ahead'],
      ['C8.G7', 'Planning with samples', 'A search tree that grows from simulated evenings'],
      ['C8.G8', 'Exploring an unknown map', 'A score for edges, a guarantee, loops'],
      ['C8.G9', 'The next best view', 'Five ways to choose the next picture'],
      ['C8.G10', 'Ways that keep the robot sure', 'Planning with the width of the belief'],
      ['C8.G11', 'Risk: more than the average', 'Quantile, worst cases, a limit for the chance'],
      ['C8.G12', 'Beliefs that are too sure', 'Shared mistakes, wrong numbers, a score'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. Needed: sums, logarithms, and for G10 the normal distribution. The museum with its two halls stays the example wherever this is possible.`,
  );

  // ───────────── G1
  s = D.deep(
    'C8.G1',
    'Text left',
    'The robot knows where it is, but not what will happen',
    [
      '//Here you get the general form of a decision problem with chance, and see that C5.G18 was already one.//',
      '**States s**, **actions a**, **chances P(s′ | s, a)** and **prices c(s, a)**: together a Markov decision process, MDP.',
      '“Markov” means: the chances depend only on the state now, not on the way to it.',
      '**V(s)** is the price from here on, if the robot always acts in the best way.',
    ],
    `MDP
C5.G18: a robot crosses a wet floor beside stairs. States: 59 free squares. Actions: four directions. With 80% it goes where it wants, with 10% each it slides to one side. A step costs 1, a fall costs 100.
Bellman's equation says: the price from here on is the price of the next step plus the average price from the place where the step really ends. It is one equation for each state, and all belong together.
Q(s, a) is the price if the first action is a, and all later ones are the best. The policy takes the action with the smallest Q.
The literature on learning uses rewards and max instead of prices and min (D2.G1). The change is only a sign. If the task has no end, one also multiplies the future by a number a little below 1 (discount factor). Our tasks end by themselves, so we do not need it.
If the rule may use the number of steps that are left, the state must contain this number (two slides further on).`,
  );
  H.formula(s, 'C8_eq_g1_bell', null, 5.7, 1.35, 7.03, 1.15, { fs: 23 });
  H.formula(s, 'C8_eq_g1_q', null, 5.7, 2.65, 7.03, 1.0, { fs: 19 });
  D.table(
    s,
    [
      ['Part', 'Wet floor of C5.G18'],
      ['State s', 'one of 59 free squares'],
      ['Action a', 'one step in four directions'],
      ['Chances P', '80% as wanted, 10% each to the sides'],
      ['Price c', '1 for a step, 100 for a fall'],
    ],
    { x: 5.7, y: 3.85, w: 7.03, colW: [1.9, 5.13], fs: 16, rowH: 0.53 },
  );

  s = D.deep(
    'C8.G1',
    'Title only',
    'Three ways to the same rule',
    null,
    `THREE METHODS
All three were run on the wet floor of C5.G18 with our own programs. Price from the start in all cases 19.90 steps, the same as in C5.G18.
Value iteration: start with 0 everywhere, put the right side of Bellman's equation into the left side again and again. 109 rounds until nothing changes by more than a tiny number. (C5.G18 stops later and counts 150 rounds.)
Policy iteration: take any rule. Calculate its price exactly (a system of 59 linear equations). Improve the rule in every state. Repeat until it stays the same: 7 rounds here. Each round is more expensive.
Linear program: look for the largest V that is nowhere larger than price plus average of the following V. 59 unknowns, 236 conditions (59 x 4). A standard solver finds the same numbers. With a limit, for example "at most 1% falls", one turns the program around: the unknowns are then x(s, a), how often on average the robot takes action a in state s (Altman, 1999). In each square it leaves as often as it arrives, and at the start the beginning counts as one more arrival. The goal and a fall are ends and have no such line. The chance of a fall is the sum of x(s, a) times the chance that this step ends in a fall. C8.G11 has an example.
Puterman (1994) is the standard textbook for all three.
Which one? Small problems: any. Many states with few connections: value iteration, only where something changes. With a limit for an accident: linear program.`,
  );
  D.table(
    s,
    [
      ['Method', 'Idea', 'Work on the wet floor', 'Good if'],
      ['Value iteration', 'improve V round by round', '109 cheap rounds', 'there are many states'],
      ['Policy iteration', 'price of the rule, then a better rule', '7 rounds, each with 59 equations', 'rounds must be few'],
      ['Linear program', 'the largest V under these conditions', '59 unknowns, 236 conditions', 'there is a limit'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 3.9, 3.53, 2.3], fs: 17, rowH: [0.55, 0.75, 0.75, 0.75] },
  );
  H.formula(s, 'C8_eq_g1_lp', null, 0.6, 4.35, 12.13, 1.05, { fs: 24 });
  key(s, 'All three give the same price from the start: **19.9 steps**, as in C5.G18.', 5.6, 0.75, 19);
  src(s, `Textbook: ${D.cite('puterman1994')}. Numbers: own programs.`, 0.6, 6.55);

  s = D.deep(
    'C8.G1',
    'Text left',
    'With a deadline the best rule depends on the clock',
    [
      'Same wet floor, new question: how large is the best **chance** to arrive dry within n steps?',
      '**W** is this chance. For n steps it is calculated from W for n − 1 steps.',
      '11 to 13 steps left: go **above** the stairs, along the wall. 14 to 21: go **below**, where there is room beside the stairs. From 22 on: first one step **away** from them.',
      'So “time that is left” is part of the **state**.',
    ],
    `DEADLINE
Finite horizon: calculate backwards from the end. W0 is 1 at the goal and 0 everywhere else.
Values at the start: 10 steps 10.7%, 12: 27.0, 14: 39.9, 16: 55.5, 18: 68.5, 20: 77.8, 22: 84.8, 25: 93.3, 30: 99.0, 40: 100.0%.
With 10 steps only the shortest way is possible, and then nothing may go wrong: 0.8 to the power of 10 = 10.7%. Directly above and directly below the stairs the way has 10 steps, so both are equally good.
With 11 to 13 steps above is better: a slip against the wall costs one step only. Below there is room to keep two squares more away from the stairs; this way has 14 steps. From 22 steps on there is time to go away from the stairs first. There a slip to the side cannot end on the stairs. The rule with the smallest average begins with the same step.
This is also the answer to a frequent question: "Is the best way for the average also the best for being in time?" No. The rule with the smallest average needs 19.9 steps on average, and it does not look at the clock. In a hurry it is too careful.`,
  );
  await fig(s, P('G1_deadline'), 'Curve: best chance to arrive dry in time over the number of steps left: 11% with 10 steps, 40% with 14, 78% with 20, 99% with 30', { key: 'In a hurry a **risky** way can be the best one.', fs: 18 });
  H.formula(s, 'C8_eq_g1_dead', null, 5.7, 5.85, 7.03, 0.75, { fs: 17 });

  // ───────────── G2
  s = D.deep(
    'C8.G2',
    'Text left',
    'If the state is hidden, the belief becomes the state',
    [
      '//Here you get the general model behind the whole lecture, with its two equations.//',
      'A POMDP is an MDP whose state cannot be seen. It has two parts more: possible answers **z**, and the chance **O** of each answer in each state.',
      'After action a and answer z the belief is updated: first predict, then correct (C3.2).',
      'On beliefs, the problem is an MDP again.',
    ],
    `POMDP
Partially observable Markov decision process. Kaelbling, Littman and Cassandra (1998) is the classic introduction.
Our evening: 2 states (north, south) and an end. Actions: look, left, right, ask, give up. Answers: "statue", "vase". O: 80% right.
First equation: the sum in the numerator is the prediction (where can the action lead?), the factor O is the correction (how well does the answer fit?), the denominator makes the sum 1. In our evening a look does not move the state, so only the correction is left, and it is the counting of C8.1.
Second equation: price now, averaged over the belief, plus the average over the answers of the price from the new belief on.
Why is a look an action like all others here? It has a price, it does not change the state, but it changes the belief. The equation needs no extra rule for it: the value of information is inside.
With n states the belief has n numbers that add up to 1, so it is a point in a space with n - 1 dimensions. For two halls this is a line. For a map with 10,000 squares it has 9,999 dimensions.`,
  );
  H.formula(s, 'C8_eq_g2_update', null, 5.7, 1.35, 7.03, 1.35, { fs: 25 });
  H.formula(s, 'C8_eq_g2_bell', null, 5.7, 2.85, 7.03, 1.35, { fs: 23 });
  D.card(s, 5.7, 4.35, 7.03, 2.2);
  D.txt(s, ['Violet: the belief **b**. Teal: answers **z** and their chance **O**.', 'Orange: the action **a**. Green: price from here on **V**.', '**b′** is the belief after action a and answer z.', 'A look changes no state, only the belief. It needs no extra rule.'], { x: 5.95, y: 4.35, w: 6.55, h: 2.2, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });
  src(s, D.cite('kaelbling1998'), 5.7, 6.6, 7.03);

  s = D.deep(
    'C8.G2',
    'Text left',
    'The best price is the lowest of many lines',
    [
      'Take one fixed plan with “if”. In the north it costs α(north), in the south α(south).',
      'For a belief between them its price is the average: a **straight line**.',
      'The best price is the lowest line at each belief. So it always bends the same way.',
      'With up to 3 looks, 9 lines are left. All other plans are nowhere the cheapest.',
    ],
    `VALUE LINES
Smallwood and Sondik (1973): with a limited number of steps the best price is made of straight pieces. With rewards instead of prices one takes the highest line.
How a new line is made: take "look; after statue go right, after vase go left". In the north it costs 10 + 0.8 x 0 + 0.2 x 600 = 130 s, in the south the same. So this plan is a flat line at 130 s. Every pair of old plans gives one new plan in this way.
Number of lines that are needed for our evening, if the robot must choose a side in the end: 3, 5, 9, 13, 17, 23, 27 with up to 1, 2 ... 7 looks. The lists are cut after each round: plans that are nowhere the cheapest are thrown away.
The chart shows the 9 lines for up to three looks. The two steep ones are "go right" and "go left" at once. The flat one in the middle is "look until the lead is two, but at most three times": 85.6 s in both halls.
Why does it matter? The curve bends the same way everywhere, so sharp beliefs at both ends are cheap and the middle is expensive. This is why information has a value and never a negative one: a look replaces one belief by two beliefs whose average is the old one.
Exact methods work with these lines. Without cutting, the number of plans explodes: with A actions and Z answers, n plans become A x n to the power of Z in one round.`,
  );
  await fig(s, P('G2_lines'), 'Chart: price over the belief; grey lines are single plans, the violet line follows the lowest one at each belief', { key: 'Each grey line is one plan. The robot takes the **lowest** one.', fs: 18 });
  src(s, `${D.cite('smallwood1973')}. Numbers: own calculation.`, 5.7, 6.62, 7.03);

  s = D.deep(
    'C8.G2',
    'Title only',
    'Too hard to solve exactly, so four ideas help',
    null,
    `HOW HARD, AND WHAT HELPS
Papadimitriou and Tsitsiklis (1987): with hidden states and a limited number of steps the problem is PSPACE-complete. Two reasons are often named: the belief has many dimensions, and the number of possible histories grows with every step (Ye and others, 2017, call them the curse of dimensionality and the curse of history).
Row 1: Pineau and others (2006) improve V only at chosen beliefs. Row 2: SARSOP (Kurniawati and others, 2008) chooses the beliefs that good plans can really reach. In our museum these are only seven.
Row 3: POMCP (Silver and Veness, 2010) needs no formula for P and O, only a simulator. C8.G7 shows the idea with our evening.
Row 4: DESPOT (Ye and others, 2017) draws a fixed set of possible worlds once and looks for a plan that is good on average over them. It prefers small plans, because a large plan could fit only these examples by chance (compare with learning by heart in D0.6).
Kurniawati (2022) and Lauri and others (2023) review what is used in robots: localisation, search, driving, grasping, people.
Many robots plan with beliefs of a simple shape only, for example a normal distribution (C8.G10).`,
  );
  D.table(
    s,
    [
      ['Idea', 'Method', 'What is calculated'],
      ['Only some beliefs', `point-based value iteration, ${D.cite('pineau2006')}`, 'V at chosen beliefs; the lines fill the gaps'],
      ['Only beliefs that good plans reach', `SARSOP, ${D.cite('kurniawati2008')}`, 'the same, with a better choice of the set'],
      ['Only the next action, with samples', `POMCP, ${D.cite('silver2010')}`, 'a search tree that grows from simulated futures'],
      ['A fixed set of possible worlds', `DESPOT, ${D.cite('ye2017')}`, 'a small plan that is good on average over them'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 4.33, 4.2], fs: 17, rowH: [0.55, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'Even with a limited number of steps the problem is **PSPACE-complete**. Rows 1 and 2 calculate before the drive, rows 3 and 4 during it.', 5.4, 0.95, 18);
  src(s, `${H.cites('papadimitriou1987', 'kurniawati2022', 'lauri2023')}`, 0.6, 6.5);

  // ───────────── G3
  s = D.deep(
    'C8.G3',
    'Text left',
    'Answers add up if you take the logarithm',
    [
      '//Here you get the formula behind “only the lead counts”, also for looks of different quality.//',
      '**Odds** are the relation of two chances: 80% to 20% is 4 to 1.',
      'Each answer multiplies the odds. In logarithms it **adds** a fixed weight.',
      'A look that is right in 95% has more than twice the weight of a look with 80%.',
    ],
    `LOG ODDS
b0 is the belief before the first look, b the belief after a lead of k, e the share of right answers of the camera.
ln(0.8 / 0.2) = 1.386. ln(0.95 / 0.05) = 2.944. ln(0.99 / 0.01) = 4.595. ln(0.6 / 0.4) = 0.405.
Weights of the looks from C8.4: quick 1.39, near 2.94, round the corner 4.60. If quick and near agree: 4.33, that is 98.7%.
A hint of a person has the same unit: a cleaner who is right in 80% is worth one quick look.
If the camera makes different mistakes in the two halls (statue seen as vase in 20%, vase seen as statue in 5%), the two answers have different weights: "statue" adds ln(0.80 / 0.05) = 2.77 for the north, "vase" subtracts ln(0.95 / 0.20) = 1.56. Then counting the lead is not enough, but the sum with these two weights still is.
The occupancy grid of C4 adds the same kind of weights for each square.`,
  );
  H.formula(s, 'C8_eq_g3_lead', null, 5.7, 1.35, 7.03, 1.35, { fs: 27 });
  D.table(
    s,
    [
      ['Look', 'Right in', 'Weight', 'In quick looks'],
      ['Very dark', '60%', '0.41', '0.3'],
      ['Quick, from here', '80%', '1.39', '1'],
      ['Near', '95%', '2.94', '2.1'],
      ['Round the corner', '99%', '4.60', '3.3'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [2.5, 1.35, 1.35, 1.83], fs: 17, rowH: 0.55 },
  );
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, 'One near look tells as much as **two** quick looks that agree.', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });

  s = D.deep(
    'C8.G3',
    'Text left',
    'From the allowed mistakes to the border',
    [
      'Wald (1945): choose the share of mistakes **ε** that you allow. The border **K** for the lead follows from it.',
      'For ε = 1/65 = 1.54% and our camera: K = 3.',
      'Of all tests with the same mistakes, this one needs the **fewest looks** on average (Wald and Wolfowitz, 1948).',
      'A fixed number needs 11 looks where this test needs 4.8.',
    ],
    `SEQUENTIAL PROBABILITY RATIO TEST
The lead k moves between -K and +K; at one of the two borders the robot stops. With e = 1/65: ln(64) = 4.159, weight of one answer ln(4) = 1.386, K = 3. If the division gives no whole number, take the next larger one.
This form is for equal prices of both mistakes, a start at 50% and a camera that is better than a coin.
The two formulas in the lower card are exact for our symmetric case, because the lead moves by exactly one and hits the border exactly (gambler's ruin). r = 4. K = 3: wrong = 1 / (1 + 64) = 1.54%; looks = 3 / 0.6 x 63 / 65 = 4.85.
Pabbaraju and others (2025) prove for this case, a coin with two possible biases, that a fixed lead is the best test. The paper is free and short.
In general the evidence jumps over the border, and Wald's formula is an approximation.
Chart: average number of looks against the smallest fixed odd number that is at least as good. 5.9%: 2.9 against 5. 1.5%: 4.8 against 11. 0.4%: 6.6 against 17. 0.1%: 8.3 against 21. (Because of the steps the fixed number is a little better than needed, for example 1.17% with 11 looks.)
Two prices: if the wrong side costs 600 s in one direction and 6,000 s in the other, the borders are different. The best rule goes right at 98.5% and goes left only at 99.9% for the south. It costs 73.1 s.
The border from prices (C8.3) and the border from allowed mistakes are two views of the same rule: every price of a mistake belongs to one ε.`,
  );
  await fig(s, P('G3_wald'), 'Bars: for the same share of mistakes the test that stops by itself needs 2.9, 4.8, 6.6 and 8.3 looks, a fixed number 5, 11, 17 and 21', {});
  H.formula(s, 'C8_eq_g3_border', null, 5.7, 5.0, 3.0, 1.45, { fs: 18 });
  H.formula(s, 'C8_eq_g3_ruin', null, 8.85, 5.0, 3.88, 1.45, { fs: 18 });
  src(s, `${H.cites('wald1945', 'wald1948', 'pabbaraju2025')}. Numbers: own calculation.`, 5.7, 6.55, 7.03);

  // ───────────── G4
  s = D.deep(
    'C8.G4',
    'Text left',
    'Uncertainty in bits, and how much a look removes',
    [
      '//Here you get the formula for the bits of C8.4, and for the information gain that many robots use.//',
      '**H** is the entropy, the uncertainty in a belief: 1 bit at 50%, 0.72 at 80%, 0.12 at 98.5%.',
      '**I** is the information gain: uncertainty before, minus the average uncertainty after the answer.',
      'It is never negative, but a single answer can **raise** it.',
    ],
    `ENTROPY AND GAIN
Shannon (1948). With log to the base 2 the unit is the bit. 0 x log 0 counts as 0.
Belief 80%: H = -(0.8 log2 0.8 + 0.2 log2 0.2) = 0.722.
Gain of a look with our camera: at 50%: 0.278, at 80%: 0.182, at 94%: 0.065, at 98.5%: 0.018 bits.
Example for a single answer that raises the doubt: belief 80%, answer "vase": 50%. H goes from 0.72 to 1. On average over both answers the doubt still falls.
Curves: the gain of a camera that is right in 95%, 80% and 60%. The dashed curve is H itself, the most a look can remove.
Gain is the same as the mutual information between state and answer. For normal distributions it depends only on the width before and after, so a robot can calculate it before the measurement.
Why do robots use the gain so often, if C8.4 has shown its weakness? It needs no prices and no plan for the time after. For maps, where the later use is not known, that is a good reason.`,
  );
  await fig(s, P('G4_gain'), 'Chart: expected information of a look over the belief before it, for cameras that are right in 95, 80 and 60% of the looks; the dashed curve is the whole doubt', {});
  H.formula(s, 'C8_eq_g4_h', null, 5.7, 5.12, 3.4, 1.35, { fs: 20 });
  H.formula(s, 'C8_eq_g4_gain', null, 9.25, 5.12, 3.48, 1.35, { fs: 18 });
  src(s, D.cite('shannon1948'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G4',
    'Title only',
    'A trap: the most bits first is not always the fastest plan',
    null,
    `THE GREEDY TRAP
Four places with 40, 40, 10 and 10%. The doubt is 1.72 bits.
Question 1: "Is it in A?" The answer is yes in 40%: H(0.4) = 0.971 bits.
Question 2: "Is it in A or C?" Yes in 50%: 1 bit. It looks better.
Plan with question 1 first: A is found after 1 question (40%), B after 2 (40%), C and D after 3 (20%): 0.4 + 0.8 + 0.6 = 1.8 questions on average.
Plan with question 2 first: every place needs exactly 2 questions.
So the question with a little less information gives the shorter plan. The reason: its answers leave better questions for the next step.
The best plan of this kind is known as the Huffman code (1.8 questions, never below the 1.72 bits of the doubt). If each question costs the same and any grouping is allowed, it is found from the end: join the two least likely places again and again.
The rule "most bits first" is still good in most cases. C8.G8 has a guarantee for a related problem.`,
  );
  D.table(
    s,
    [
      ['First question', 'Information', 'Then', 'Questions on average'],
      ['“Is it in **A**?”', '0.97 bits', 'yes: ready. No: “in **B**?”, then C or D', { t: '0.4 × 1 + 0.4 × 2 + 0.2 × 3 = **1.8**', color: X.OK }],
      ['“Is it in **A or C**?”', '**1 bit**', 'always one more question', { t: '**2.0**', color: RED }],
    ],
    { x: 0.6, y: 2.75, w: 12.13, colW: [2.8, 1.8, 3.9, 3.63], fs: 18, rowH: [0.6, 0.95, 0.95] },
  );
  ask(s, 'A lost bag is in one of four places: **A 40%, B 40%, C 10%, D 10%**. Every question gets a yes or a no and costs the same.', 1.35, 1.15);
  key(s, 'One step ahead, 1 bit looks better than 0.97. But the plan as a whole is longer. **A good first question leaves good second questions.**', 5.5, 1.05, 19);

  // ───────────── G5
  s = D.deep(
    'C8.G5',
    'Title only',
    'The value of a look, in general',
    null,
    `VALUE OF INFORMATION
First formula: price of the best action with the belief of now, minus the average price of the best action after each answer. The price of the look itself is not inside.
It is never negative: after the answer the robot may still choose the old action, so the average minimum cannot be larger than the minimum of the average.
It is zero if the same action is best after every answer (C8.3, hint of 98%).
Second formula: the value of perfect information, if an answer without mistakes were possible. It is an upper limit for every look and every number of looks: nobody should pay more. If the robot must choose a side: 120 s at 80%, 12 s at 98%. With this number one can often stop thinking: if the price of one look is higher, do not look.
If the guard can be asked for 90 s, "decide now" is never more than 90 s, and so no look can be worth more than 90 s.
Howard (1966) is the classic paper on it. The abstract says that no theory that involves only the probabilities of outcomes, without their consequences, could be adequate in describing the importance of uncertainty to a decision maker.`,
  );
  D.txt(s, '//Here you get the formula of C8.3 for any number of states and actions, and an upper limit for what a look may cost.//', { x: 0.6, y: 1.25, w: 12.13, h: 0.4, fontSize: 17 });
  D.card(s, 0.6, 1.8, 12.13, 1.75);
  D.eq(s, 'C8_eq_g5_voi', 0.75, 1.8, { fs: 25, w: 11.8, h: 1.75 });
  H.formula(s, 'C8_eq_g5_perfect', '**Perfect information:** nobody should pay more than this, for any number of looks.\nAt 80% belief: 120 s, with the guard 90 s. At 98%: 12 s.', 0.6, 3.7, 12.13, 1.35, { fs: 24, split: 6.4, size: 18 });
  D.card(s, 0.6, 5.2, 12.13, 1.3);
  D.txt(s, ['**c(s, a)**: price of action a in state s. **b′**: belief after the answer z.', 'Zero means: after every answer the same action is the best.'], { x: 0.85, y: 5.2, w: 11.65, h: 1.3, fontSize: 18, valign: 'middle', paraSpaceAfter: 6 });
  src(s, D.cite('howard1966'), 0.6, 6.58);

  s = D.deep(
    'C8.G5',
    'Title only',
    'Two looks can be worth more than twice one look',
    null,
    `SEVERAL LOOKS
Belief 80%, no guard, no giving up. Worth of n looks that are bought together: 120 s minus 600 s times the share of mistakes after them.
n = 1: 20% mistakes, worth 0. n = 2: 10.4%, worth 57.6. n = 3: the same as 2. With a lead of one at the start, an odd number of further looks can end in a tie, and the last look then changes nothing. n = 4: 5.8%, worth 85.2.
Last row: it decides after every look (stop at a lead of three). 1.54% mistakes, 9.2 s, worth 110.8, 3.85 looks on average = 38.5 s.
The gain of a second look depends on the first one. One says: the value of information is not submodular here. Submodular means: every further piece brings less than the one before. Many quick methods rely on this, and they may fail if it is not true.
Practical rule: if one look is not worth its price, test two and four, before you decide that looking does not pay.`,
  );
  D.table(
    s,
    [
      ['From 80%, then it must go', 'Mistakes', 'Worth', 'Price of the looks'],
      ['1 look', '20%', { t: '0 s', color: RED }, '10 s'],
      ['2 looks', '10.4%', { t: '57.6 s', color: X.OK }, '20 s'],
      ['4 looks', '5.8%', { t: '85.2 s', color: X.OK }, '40 s'],
      ['Until the lead is three', '1.5%', { t: '**110.8 s**', color: X.OK }, '38.5 s on average'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 2.2, 2.6, 3.13], fs: 20, rowH: 0.68 },
  );
  cards(
    s,
    [
      ['Why?', 'One look can only confirm, or create a tie. The second one breaks the tie.', X.S],
      ['What follows?', 'A robot that tests only one look ahead stops too early. Test several, or solve the whole problem.', X.A],
    ],
    4.95,
    1.6,
    { f1: 20, f2: 17 },
  );

  // ───────────── G6
  s = D.deep(
    'C8.G6',
    'Text left',
    'QMDP: act as if the doubt ends after this step',
    [
      '//Here you see a shortcut that many robots use, and one case in which it looks far too long.//',
      'First solve the problem with a **visible** state. This gives Q for every state and action.',
      'Then average Q over the belief. Take the cheapest action.',
      'The trap: QMDP believes that one look will show everything. So one look always seems cheap.',
    ],
    `QMDP
Littman, Cassandra and Kaelbling (1995). Quick, because the MDP is small: no beliefs in it.
In our evening: if the state were visible, going costs 0. So Q(look) = 10 + 0 = 10 s in both halls. Q(right) = 0 in the north and 600 in the south. QMDP looks as long as doubt x 600 > 10, that is until the belief passes 98.33%.
With our camera this is a lead of three, the best rule by luck. With a camera of 60% it still wants 98.33%, needs very many looks, and the evening costs 544 s. Asking would cost 90 s. It never asks, because 90 is always more than 10.
In many other problems QMDP has the opposite fault: a look that needs several steps, for example to drive to a sign, is never chosen, because after the next step the doubt is gone anyway.
Both faults have the same reason: it does not know how much a look really tells.`,
  );
  H.formula(s, 'C8_eq_g6_qmdp', null, 5.7, 1.35, 7.03, 1.15, { fs: 25 });
  D.table(
    s,
    [
      ['Q, state visible', 'north', 'south', 'average at 80%'],
      ['look', '10', '10', { t: '**10 s**', color: X.OK }],
      ['go right', '0', '600', '120 s'],
      ['ask', '90', '90', '90 s'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.2, 1.35, 1.35, 2.13], fs: 18, rowH: 0.55 },
  );
  D.card(s, 5.7, 5.1, 7.03, 1.4);
  D.txt(s, 'It looks until the doubt is below 10 / 600 = 1.7%, **whatever the camera is worth**. At 60% this costs 544 s instead of 90 s.', { x: 5.95, y: 5.1, w: 6.55, h: 1.4, fontSize: 18, valign: 'middle' });
  src(s, D.cite('littman1995'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G6',
    'Title only',
    'Six rules, three cameras',
    null,
    `COMPARISON
All prices exact, start at 50%, the guard is there for 90 s.
Best rule: 90, 57.7, 23.8 s. One look ahead: it compares "stop now" with "one look, then stop". It is right with the bad and with the good camera, and too early in the middle. Two looks ahead find the best rule in all three cases, because a second look can break the tie.
Go at 95%: with the 95% camera the belief after one look is already 95%, so the rule goes: 10 + 0.05 x 600 = 40 s. The best rule waits for a lead of two and costs 23.8 s: 2.2 looks and 0.28% mistakes. The limit does not know how cheap a second look is here.
QMDP: excellent with good cameras, a disaster with the bad one.
The table shows why one tests a shortcut over the whole range of the numbers, not only at the usual place.`,
  );
  D.table(
    s,
    [
      ['Rule', 'Camera 60%', 'Camera 80%', 'Camera 95%'],
      ['Best rule', { t: '**90 s**', color: X.OK }, { t: '**57.7 s**', color: X.OK }, { t: '**23.8 s**', color: X.OK }],
      ['Most likely hall, at once', { t: '300 s', color: RED }, { t: '300 s', color: RED }, { t: '300 s', color: RED }],
      ['One look ahead', { t: '90 s', color: X.OK }, { t: '90 s', color: AMB }, { t: '23.8 s', color: X.OK }],
      ['Two looks ahead', { t: '90 s', color: X.OK }, { t: '57.7 s', color: X.OK }, { t: '23.8 s', color: X.OK }],
      ['QMDP', { t: '544 s', color: RED }, { t: '57.7 s', color: X.OK }, { t: '23.8 s', color: X.OK }],
      ['Go at 95%', { t: '392 s', color: RED }, { t: '57.7 s', color: X.OK }, { t: '40 s', color: AMB }],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.63, 2.5, 2.5, 2.5], fs: 19, rowH: 0.62 },
  );
  key(s, 'At 80% four of the rules look equally good. **Only the other cameras show the difference.**', 5.95, 0.65, 18);

  // ───────────── G7
  s = D.deep(
    'C8.G7',
    'Text left',
    'Play the evening many times before each step',
    [
      '//Here you see how a robot plans if it has only a simulator and no formulas.//',
      'Draw a hall from the belief. Play one evening to its end: look, go, pay. Write the price into a tree.',
      'Repeat. Good branches are played more often, the others from time to time.',
      'Then do the best **first** action, get the real answer, and start again.',
    ],
    `MONTE CARLO TREE SEARCH ON BELIEFS
The method is POMCP (Silver and Veness, 2010); our program is a small version of it. One difference: we use the exact belief at the start of each decision, POMCP uses particles as in C3.
The formula chooses the action inside the tree: average price so far, minus a bonus for actions that were tried seldom. N: visits of this node, n(a): how often a was tried, c: how large the bonus is. With prices one takes the minimum and subtracts the bonus.
Two strong points: it needs only a simulator, and it can stop at any time. The robot can think as long as it has time, and it thinks only about beliefs that can happen from here.
The weak point is on the next slide: rare and expensive results are seldom seen in a small number of samples.
After the real answer the matching branch of the tree can be used again.`,
  );
  H.formula(s, 'C8_eq_g7_ucb', null, 5.7, 1.35, 7.03, 1.35, { fs: 24 });
  H.rows(
    s,
    [
      ['1  Draw', 'a hall from the belief, for example north with 80%', X.T],
      ['2  Choose', 'in the tree: cheap so far, or tried seldom', X.A],
      ['3  Play', 'to the end, with simulated answers', X.S],
      ['4  Write', 'the price into all points on the way', X.OK],
    ],
    5.7,
    2.85,
    7.03,
    0.78,
    0.12,
    1.75,
    { f1: 18, f2: 17 },
  );
  src(s, `${D.cite('silver2010')}. Our program: source/C8/C8_numbers.py, part “search”.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G7',
    'Text left',
    'Rare alarms need many samples',
    [
      'The robot plays n evenings in its head before each decision.',
      'With 100 the real evening costs 131 s, worse than asking the guard. With 100,000 it costs 65 s. The best rule costs 57.7 s.',
      'It goes too early: an alarm that comes in 6 of 100 cases is seldom seen in a small sample.',
      'Here the exact table is faster **and** better. The search is for problems without a table.',
    ],
    `SAMPLES
Own program. For each number of samples the complete rule was measured: at each lead from -6 to 6 the search was repeated many times (4,000 times for 10 and 100 samples, then 1,000, 200 and 100 times), and the price of the resulting rule was calculated from the shares, for both halls. The two sides are measured separately, because this search does not treat them alike: with 10 samples it looks again in 38% of the cases at lead +1, but only in 33% at lead -1 (it tries "right" before "left"). Settings: bonus c = 300 s, at most 12 looks ahead, an action that was never tried comes first, and outside the tree the robot goes to the likelier hall.
10: 206 s. 100: 131. 1,000: 91. 10,000: 70. 100,000: 65 s. If the searches were repeated, these numbers would change by 1 or 2 s.
What goes wrong: at a lead of two the best action is another look, worth 7 s compared with going. To see a difference of 7 s when a single evening costs 0 or 600 s, one needs thousands of samples. At this lead the search looks in only about 25% of the cases, even with 100,000 samples.
The numbers belong to this small problem, to our settings and to a search without any tricks. They are no measurement of the published method.
Remedies: put the known average price at the leaves instead of playing to the end, sample rare events more often and correct the weight, or use DESPOT (C8.G2).`,
  );
  await fig(s, P('G7_samples'), 'Chart: price of the evening over the number of simulated evenings before each decision: 206, 131, 91, 70 and 65 s; the exact rule costs 57.7 s', {
    key: 'Planning with samples has the same enemy as every test: the **rare expensive** case.',
    src: OWN,
    fs: 18,
  });

  // ───────────── G8
  s = D.deep(
    'C8.G8',
    'Text left',
    'A score for every edge of the map',
    [
      '//Here you get the rule of the second explorer in C8.4, and see what its one number does.//',
      '**A** is the unknown floor that a scan from this edge could show. **d** is the way to it.',
      '**λ** makes far edges less attractive. Very large: always the nearest edge. Zero: always the largest area.',
    ],
    `SCORE
González-Baños and Latombe (2002) choose the next place by what it will probably show. The factor exp(-lambda x way) is common in planners that grow a tree of views.
Our A: from the edge, 180 beams of 5 m are drawn into the map; unknown squares are counted as if they were empty. This is too optimistic, because walls will come.
We chose lambda = 0.2 per metre with 30 separate buildings and then compared on 100 others.
Mean way until 50 / 90 / 95% are known, and to the end (no edge of three squares is left; at least 99.9% known). Nearest: 64, 154, 172, 196 m. Score: 42, 126, 157, 316 m. Largest area: 54, 217, 311, 698 m.
All three keep their goal as long as a scan there would show at least 12 unknown squares of 20 cm, and they check this after every 5 squares. When the robot was allowed to change its mind after every metre, "largest area" drove back and forth and became much worse. So: a comparison of scores needs a rule for keeping a decision.
Bircher and others (2016) let a flying robot plan a short tree of views, fly only the first step and plan again.
Other terms for the score: time instead of way, the chance to lose the own position, a hint what is behind the door (C4.8). Several robots must not choose the same edge (Burgard and others, 2005).`,
  );
  H.formula(s, 'C8_eq_g8_score', null, 5.7, 1.35, 7.03, 0.95, { fs: 28 });
  D.table(
    s,
    [
      ['Mean way of 100 buildings', '50%', '90%', 'the end'],
      ['Nearest edge', '64 m', '154 m', { t: '**196 m**', color: X.OK }],
      ['Score, λ = 0.2 per metre', { t: '**42 m**', color: X.OK }, { t: '**126 m**', color: X.OK }, '316 m'],
      ['Largest area', '54 m', '217 m', { t: '698 m', color: RED }],
    ],
    { x: 5.7, y: 2.5, w: 7.03, colW: [3.43, 1.2, 1.2, 1.2], fs: 17, rowH: 0.58 },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.45);
  D.txt(s, 'Somebody has to choose λ. We used 30 **other** buildings for it, and then never changed it.', { x: 5.95, y: 5.0, w: 6.55, h: 1.45, fontSize: 18, valign: 'middle' });
  src(s, `${H.cites('gonzalezbanos2002', 'bircher2016', 'burgard2005')}. Numbers: own simulation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G8',
    'Title only',
    'How bad can “always the best next view” be?',
    null,
    `A GUARANTEE FOR GREEDY CHOICES
Task: choose k views out of many, so that together they see as much as possible. Trying all combinations is impossible for large k.
Greedy: take the view that adds most, then the next, and so on.
Nemhauser, Wolsey and Fisher (1978): if f never gets smaller with more views, and every further view helps less the more one has already seen (submodular), then greedy reaches at least 1 - (1 - 1/k)^k of the best. For k = 1: 100%, 2: 75%, 3: 70%, for large k 63% (1 - 1/e).
Seen area has this property. Views in a map: yes, if the way to them does not count.
Where it does not hold: with travel time, and for the value of a decision (C8.G5: two looks can be worth more than twice one).
It is a guarantee for the worst case. In our 300 statues greedy with known outline ("knows the statue already") was only a little better than the simple rule "a third further" after three views: 90% against 89%.
One must also be able to calculate f before the view is taken. In an unknown building f is only an estimate, and the guarantee is about this estimate.`,
  );
  H.formula(s, 'C8_eq_g8_greedy', null, 0.6, 1.35, 12.13, 1.1, { fs: 27 });
  cards(
    s,
    [
      ['Greedy', 'Take the view that adds most. Then again the one that adds most. k times.', X.A],
      ['The condition', 'Every new view helps less, the more is already known. For **seen area** this is true.', X.S],
      ['Not covered', 'The time to drive there. And decisions: C8.G5 has two looks that are worth more than twice one.', RED],
    ],
    2.65,
    2.45,
    { f1: 21, f2: 18 },
  );
  key(s, 'With k views greedy sees at least **63%** of what the best k views would see: 75% for two views, 70% for three.', 5.3, 1.05, 19);
  src(s, D.cite('nemhauser1978'), 0.6, 6.5);

  s = D.deep(
    'C8.G8',
    'Text left',
    'Exploring with a robot that can get lost',
    [
      'In C8.4 the position was perfect. In reality the error grows as long as the robot sees only new places.',
      'If it closes a **loop**, it recognises an old place, and the whole map becomes better (C4.2).',
      'So a good explorer sometimes drives to a **known** place on purpose.',
      'This problem is called **active SLAM**: move so that map and position both become good.',
    ],
    `ACTIVE SLAM
Placed and others (2023) is a survey. The usual way: collect candidates (new edges, old places that could close a loop), estimate for each how sharp map and position will be after it, choose the best, drive, repeat.
Three things pull in different directions: new area, a sure position, and a short way. One can add them with weights, or say: "explore, as long as the error of the position stays below 0.5 m."
How is the sharpness measured? By one number from the covariance of position and map: its determinant (the larger, the larger the volume of the uncertainty), its largest eigenvalue (the worst direction) or its trace (sum). They can prefer different actions.
When does it stop? The answer of C8.3 fits here, too: when no further drive can change what the map is needed for.
The limit "0.5 m" in the notes is only an example.`,
  );
  H.rows(
    s,
    [
      ['New edge', 'brings area, the error grows', X.S],
      ['Known place', 'closes a loop, brings no new area', X.T],
      ['Goal of the job', 'brings the box home', X.A],
    ],
    5.7,
    1.35,
    7.03,
    0.95,
    0.15,
    2.4,
    { f1: 20, f2: 18 },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.7);
  D.txt(s, 'Three candidates, one decision. The price of a **bad map** has to stand on the same scale as the price of the way.', { x: 5.95, y: 4.75, w: 6.55, h: 1.7, fontSize: 19, valign: 'middle' });
  src(s, D.cite('placed2023'), 5.7, 6.55, 7.03);

  // ───────────── G9
  s = D.deep(
    'C8.G9',
    'Text left',
    'Five ways to choose the next picture',
    [
      '//Here you see how much a clever choice of the next view is worth, and when a simple one is enough.//',
      'Small steps: 9 pictures until 95% of the outline is seen. Random places: 7.',
      'A third of the round further: 4.8. Where most is unknown: 4.9.',
      'With the plan of the statue in the hand: 3.9. More is not possible for a one-step choice.',
    ],
    `NEXT BEST VIEW
Own simulation: 300 random star-shaped statues in the plane, 24 places on a circle, 15° apart. Until 95% are seen: 9.2, 7.1, 4.8, 4.9 and 3.9 pictures. Mean share of the outline after 3 pictures: 46, 67, 89, 82, 90%.
"Where most is unknown": the program draws into a grid which squares are empty, which are surface and which are unknown. For each place it counts the unknown squares that the beams of the camera would meet first. In 3D one uses a map of small boxes with probabilities (Isler and others, 2016).
Why is the simple rule so good? The statues are roughly round and stand free. The next view a third further has almost no overlap with the last. After three pictures the rule takes the places between them. For a shelf, a machine or a cave there is no such simple rule.
"Knows the statue already" takes the picture that adds most in truth, one step ahead (greedy). It is the measure for the others, and no real robot can do it.
Not in the model: the pictures must overlap to be put together, the time to move the camera, and places that the arm cannot reach.
The name next best view: Connolly (1985).`,
  );
  await fig(s, P('G9_views'), 'Chart: share of the outline seen after 1 to 8 pictures for five ways to choose the next view', {
    key: 'Compare a clever planner with a **good simple rule**, not with a random one.',
    src: `${H.cites('connolly1985', 'isler2016')}. Numbers: own simulation, 300 statues.`,
    fs: 18,
  });

  // ───────────── G10
  s = D.deep(
    'C8.G10',
    'Text left',
    'Put the width of the belief into the plan',
    [
      '//Here you see how the way past the statue in C8.4 was calculated.//',
      'Between known things the variance grows with every metre. A sighting of the statue makes it small again.',
      'The planner of C5 gets one number more: a state is **place and width**.',
      'The price at the end contains the chance to touch the frame.',
    ],
    `PLANNING WITH THE WIDTH
The belief across the way is a normal distribution with standard deviation sigma. q = 0.004 square metres per metre: after 10 m sigma = square root of 0.04 = 20 cm. A sighting has r = 4 cm, possible up to 1.5 m from the statue. The door leaves w = 20 cm on each side. Speed 0.5 m/s.
Touch: 2 x Phi(-0.20 / 0.20) = 31.7%. With sigma = 9.7 cm: 4.0%.
Search: Dijkstra as in C5 over 41 x 33 places and 60 steps of the variance. The price is time plus 60 s x chance of a touch at the door.
Trick: only the variance is planned, not the measured values. This works because each sighting has a known error r, its mistakes are independent, and it measures the place directly. Then the variance after it does not depend on what is seen, and the plan can be made before the drive. If the error depends on what is seen, this is no longer exact.
With a touch price of 2 s the best way is the straight one, from 5 s on it goes past the statue (tested for 2, 5, 20, 60 and 600 s).
The usual error is measured across the way. Along the way the robot has errors, too, but they do not matter at the door.`,
  );
  await fig(s, P('G10_width'), 'Chart: usual error over the way driven; straight on it grows to 20 cm at 10 m; past the statue it falls to 4 cm at 8.4 m and ends at 10 cm', {});
  H.formula(s, 'C8_eq_g10_grow', null, 5.7, 5.05, 4.3, 1.4, { fs: 16 });
  H.formula(s, 'C8_eq_g10_touch', null, 10.15, 5.05, 2.58, 1.4, { fs: 16 });
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G10',
    'Title only',
    'Planning in the space of beliefs',
    null,
    `BELIEF SPACE
Roy and others (1999) plan ways that take into account how much a place helps to localise, and how many people block the sensors there. The guide robot Minerva used it for two weeks in a museum in Washington.
Prentice and Roy (2009): the belief roadmap. For a linear system with normal noise the change of the covariance along one edge of the roadmap can be calculated once and then used again. So a search over many ways becomes quick. Our small example has one number instead of a covariance matrix.
Kaelbling and Lozano-Pérez (2013) plan tasks in this space: "know with 95% where the cup is" becomes a goal like "the cup is in the hand". Looking is an action that reaches the first goal.
Row 3 is the usual shortcut: assume that the most likely answer always comes. Then the future belief has no branches, and the plan is a normal one. If another answer comes, plan again. This is quick, but the plan contains no "if", and it does not prepare for surprises.
Limits: a normal distribution cannot describe "north hall or south hall". For two hills one needs branches again (C8.5) or particles.`,
  );
  D.table(
    s,
    [
      ['Idea', 'What the state contains', 'Source'],
      ['Coastal navigation', 'the place; it knows where the robot can localise', D.cite('roy1999')],
      ['Belief roadmap', 'place and covariance, one step for each edge', D.cite('prentice2009')],
      ['Most likely answer, then plan again', 'the belief without branches', 'common shortcut'],
      ['Tasks in belief space', 'facts such as “sure to 95% where the cup is”', D.cite('kaelbling2013')],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 4.9, 3.03], fs: 18, rowH: 0.7 },
  );
  key(s, 'One hill (a normal distribution) cannot say “north hall **or** south hall”. For two hills the plan needs branches again.', 5.2, 1.1, 19);

  // ───────────── G11
  s = D.deep(
    'C8.G11',
    'Text left',
    'Three numbers for the bad evenings',
    [
      '//Here you get measures for what the average hides, with the values of our rules.//',
      '**Quantile, 95%:** 95 of 100 evenings do not cost more.',
      '**CVaR, 95%:** the average of the worst 5 evenings of 100.',
      'For the average, lead 3 is best. For the worst 5% it is lead 5, almost equal to lead 4.',
    ],
    `MEASURES OF RISK
Lead: mean / 95% quantile / CVaR 95%, in seconds. 1: 130 / 610 / 610. 2: 64.7 / 620 / 631. 3: 57.7 / 110 / 295. 4: 68.5 / 140 / 206. 5: 83.8 / 150 / 205.
Quantile, also called value at risk: at lead 3 it is only 110 s, although 1.5% of the evenings cost more than 600 s. It says nothing about what lies behind it. This is its weakness.
CVaR, conditional value at risk: average of the worst part. Rockafellar and Uryasev (2000) gave the formula on the right; t is the quantile at the minimum. Because of the simple form one can optimise it. Our evenings have only a few possible prices. If the worst 5% cut a group of equal evenings in two, only the needed part of the group counts (Rockafellar and Uryasev, 2002).
At lead 3 the worst 5% contain all alarms (1.54%) and the longest of the good evenings.
Another way is the standard deviation: 240, 142, 78.5, 50.0, 42.5 s. It also punishes good surprises and treats all distances alike, so it is less useful here.
Majumdar and Pavone (2020) discuss which properties a measure of risk for a robot should have. One of them: if one rule is never more expensive than another, whatever happens, its risk must not be larger. Average plus variance can break this. The mean of the worst part keeps it.`,
  );
  await fig(s, P('G11_risk'), 'Chart for leads 1 to 5: the average is lowest at 3, the 95% quantile falls to 110 s at 3, the mean of the worst 5% falls to 295 s at 3 and to about 205 s at 4 and 5', {});
  H.formula(s, 'C8_eq_g11_cvar', null, 5.7, 5.15, 7.03, 1.3, { fs: 24 });
  src(s, `${H.cites('rockafellar2000', 'majumdar2020')}. Numbers: own calculation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G11',
    'Title only',
    'A limit for the chance, instead of a price',
    null,
    `CHANCE CONSTRAINT
C5.G18 promised this item. Sometimes nobody can say a price, but everybody can say a limit: "at most one alarm in 100 evenings."
Then: the smallest average price among the rules that keep the limit. The table compares only rules with one fixed lead: at most 5% alarms: lead 3 (1.54%), 57.7 s. At most 1%: lead 4 (0.39%), 68.5 s. At most 0.1%: lead 5 (0.098%), 83.8 s.
A rule with a coin is a little cheaper: lead 3 on 53% of the evenings and lead 4 on the others gives 0.998% alarms, just below the limit, and costs 62.8 s instead of 68.5. (A share of 53.15% would use the limit fully: 62.7 s.) For 0.1%: 83.6 s.
The wet floor of C5.G18 shows the same. With a price of 20 for a fall the cheapest rule falls in 13.2%. With the limit "at most 1% falls" the way becomes longer, 19.5 instead of 15.0 steps, and the robot needs a coin in exactly one square. Altman (1999): with one limit, one such place is enough. We found the rule with a linear program whose unknowns are "how often is action a taken in state s".
Limit and price belong together: every limit has a price of the mistake that gives the same rule. If the limit of 1% is chosen, the alarm has got a hidden price. Lead 4 becomes cheaper than lead 3 if the alarm costs more than about 1,540 s: it needs 1.77 looks more (17.7 s) and lowers the share of alarms by 1.15 percentage points; 17.7 / 0.0115 = 1,540.
For ways: Blackmore and others (2011) plan so that the chance of a collision on the whole way stays below a limit. The limit is divided over the walls and the times; a simple and safe rule is that the chance of "this or that" is at most the sum of both chances.
A limit does not see how bad the remaining cases are: 1% scratches and 1% broken statues look the same (Majumdar and Pavone, 2020). It fits events with yes or no.
The limit holds only in the model. If the noise is described wrongly, the real chance is another one (C8.G12). For the safety of people this is not enough (E3).`,
  );
  H.formula(s, 'C8_eq_g11_chance', '**C** is the price of an evening, **π** the rule, **δ** the limit that people choose.', 0.6, 1.35, 12.13, 1.1, { fs: 26, split: 7.0, size: 17 });
  D.table(
    s,
    [
      ['At most', 'Cheapest fixed lead', 'Alarms', 'Average'],
      ['5% alarms', 'lead 3', '1.54%', '57.7 s'],
      ['1% alarms', 'lead 4', '0.39%', '68.5 s'],
      ['0.1% alarms', 'lead 5', '0.098%', '83.8 s'],
    ],
    { x: 0.6, y: 2.65, w: 12.13, colW: [3.4, 3.0, 2.9, 2.83], fs: 19, rowH: 0.58 },
  );
  key(s, 'From 1% to 0.1% costs 15 s more on average. And the limit holds only **if the numbers of the camera are true**.', 5.2, 1.0, 19);
  src(s, `Limits in an MDP: ${D.cite('altman1999')}. For ways between obstacles: ${D.cite('blackmore2011')}. Numbers: own calculation.`, 0.6, 6.4);

  // ───────────── G12
  s = D.deep(
    'C8.G12',
    'Text left',
    'Ten equal answers can be a bad sign',
    [
      '//Here you see how a robot can include “perhaps I am fooled here” in its belief.//',
      'On a share **c** = 10% of the evenings all looks from one place are wrong together.',
      'Two equal answers: 86.5%. More equal answers from this place **lower** the belief.',
      'One different answer helps: 3 “statue”, 1 “vase” gives 98.5%. A fooled camera would never change its answer.',
    ],
    `SHARED MISTAKES
Model: with chance c the evening is bad and every look is wrong. On a good evening a look is right with chance g = 0.8 / 0.9 = 88.9%, so that the first look of an evening is still right in 80% of the evenings. (This works only if the camera is not better than 1 - c = 90%.)
Red: the simple calculation, each look new: 80, 94.1, 98.5, 99.6 ... Green: with the formula: 80, 86.5, 86.2, 84.9, 83.3, 81.6, 79.8, 77.8% after 1 to 8 equal answers, and 73.5% after ten.
Why does it fall? On a good evening the camera is wrong now and then, in 11% of the looks. Eight equal answers become unusual on a good evening (39%) and are certain on a bad one.
Mixed answers prove that the evening is good, and then the looks count fully: 2 : 1 gives 88.9%, 3 : 1 gives 98.5%, 4 : 1 gives 99.8%. The simple calculation says 80, 94.1 and 98.5%.
The state is now "hall and kind of evening". So the belief has four numbers, and the lead is not enough any more: the hidden cause belongs into the state.
Stone and others (2014) wrote afterwards that this would have been the better way for their two beacons: one belief about the place of the wreck and the beacons together. They had calculated two separate maps instead. In particle filters and in the graphs of C4 one often makes the noise larger instead. This is simpler, but it is not the same: it still becomes sure of the wrong thing, only more slowly.`,
  );
  await fig(s, P('G12_equal'), 'Chart: belief after 1 to 8 equal answers; the simple calculation rises to 100%, the one that knows about the reflection rises to 86.5% and falls to 77.8%', {});
  H.formula(s, 'C8_eq_g12_mix', null, 5.7, 5.05, 7.03, 1.4, { fs: 18 });
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.deep(
    'C8.G12',
    'Title only',
    'A score for beliefs, and three repairs',
    null,
    `BRIER SCORE AND REPAIRS
Brier (1950) for weather forecasts. p: the belief that was written down for the hall. y: 1 if it was the right hall, else 0. Mean of the squares, 0 is perfect, always saying 50% gives 0.25.
Three cases after five looks, exact: camera 80%, program uses 80%: 0.048. Camera 65%, program uses 80%: 0.182. Camera 65%, program uses 65%: 0.165.
The second and the third robot have seen the same pictures and choose the same hall. The third one only says a smaller number. For the choice between left and right there is no difference: a lead of three is the best rule for all cameras from 60 to 80%, so with this rule (another experiment than the five looks: 7.3 looks on average, 13.5% alarms) the evening costs 154 s on average in both cases. But with the true number the robot knows that asking (90 s) is cheaper. So the false number costs 64 s per evening on average. A single evening can be cheaper: three right answers cost only 30 s.
The score mixes two things: is the number true (calibration), and does it separate the cases (a robot that always says 50% can be perfectly calibrated and useless). So a low score alone is no proof of good calibration.
Repairs: measure the camera again in the real light. Put the hidden cause into the state. Correct the scores of a network with kept-back examples (temperature, D0.G8; Guo and others, 2017). A method with a guarantee for sets of answers is in E2.G8.`,
  );
  H.formula(s, 'C8_eq_g12_brier', '**p**: the belief that was written down.\n**y**: 1 if it was true, 0 if not. Zero is perfect.', 0.6, 1.35, 5.9, 1.55, { fs: 20, split: 3.1, size: 15 });
  D.table(
    s,
    [
      ['Camera right in; program uses', 'Score'],
      ['80%; 80%', { t: '0.048', color: X.OK }],
      ['65%; 80%', { t: '0.182', color: RED }],
      ['65%; 65%', { t: '0.165', color: AMB }],
      ['always says 50%', '0.25'],
    ],
    { x: 6.7, y: 1.35, w: 6.03, colW: [4.4, 1.63], fs: 17, rowH: 0.5 },
  );
  H.rows(
    s,
    [
      ['Measure again', 'the share of right answers in the light where the robot works', X.S],
      ['Name the cause', 'reflection, broken lamp, same training photos: as a part of the hidden state', X.T],
      ['Correct the scores', 'of a network with kept-back examples (D0.G8)', X.OK],
    ],
    0.6,
    4.05,
    12.13,
    0.66,
    0.1,
    3.1,
    { f1: 19, f2: 18 },
  );
  D.txt(s, 'With 65%, looking until the lead is three costs 154 s on average. A robot that knows the true number asks the guard: 90 s.', { x: 0.6, y: 6.3, w: 12.13, h: 0.3, fontSize: 15.5 });
  src(s, `${H.cites('brier1950', 'guo2017')}. Numbers: own calculation, five looks.`, 0.6, 6.65);

  await D.save(path.join(__dirname, '../decks/C8_How_Sure_Is_Sure_Enough.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
