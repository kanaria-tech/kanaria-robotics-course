// Lecture B3 "What can the hand feel?", one deck.   node B3/B3_deck.js   ->  decks/B3_What_Can_the_Hand_Feel.pptx
// Order: opening, B3.1 to B3.6, exercise, wrap-up, Go deeper (B3.G1 to B3.G24, in B3_deck_go_deeper.js).
// Numbers: B3/B3_numbers.py -> B3_numbers.json. Measurements of the exercise: B3/B3_webots_experiments.py -> B3_webots_results.json.
const fs = require('fs'), path = require('path');
const H = require('../lib/head.js')('B3', 'What can the hand feel?', 0, 'B3_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener } = H;
const N = JSON.parse(fs.readFileSync(path.join(__dirname, 'B3_numbers.json')));
const R = JSON.parse(fs.readFileSync(path.join(__dirname, 'B3_webots_results.json')));
const AMB = 'B9770E'; // darker amber for text
const mean = (name, i = 0) => R[name].reduce((a, r) => a + r[i], 0) / R[name].length; // i: 0 in, 1 not found, 2 stuck, 4 time, 5 force
const secs = (k) => mean(k, 4).toFixed(1), side = (k) => mean(k, 5).toFixed(0); // time for each pin (s), largest side force in a set of 20 pins (N)
Object.assign(H, { N, R, mean, AMB, secs, side });
// numbers that stand in the text of slides
const [n0, n1] = ['none', 'spiral'], in0 = R[n0].map((r) => r[0]);
const stuck = (k) => (R[k] ? [mean(k).toFixed(0), mean(k, 2).toFixed(1), mean(k, 5).toFixed(0)] : ['?', '?', '?']);
Object.assign(H, { NONE: mean(n0).toFixed(1), NONER: `${Math.min(...in0)} to ${Math.max(...in0)}`, SPIRAL: mean(n1).toFixed(1), T10: stuck('tilt 4 stiff'), T40: stuck('tilt 4 stiff press 40') });

// one key sentence in a card over the whole width
const key = (s, t, y = 5.85, h = 0.8, fs_ = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs_, valign: 'middle' });
};
// a question with three or four possible answers on cards
const choose = (s, list, y = 2.6, h = 2.6) => {
  const n = list.length, w = (12.13 - 0.2 * (n - 1)) / n;
  list.forEach(([a, t], i) => {
    const x = 0.6 + i * (w + 0.2);
    D.card(s, x, y, w, h);
    D.dot(s, x + 0.25, y + 0.3, 0.7, X.T, a, { fs: 21 });
    D.txt(s, t, { x: x + 0.25, y: y + 1.2, w: w - 0.5, h: h - 1.35, fontSize: 20, bold: true });
  });
};
// measured points with a line: chart in the right column
const curve = (s, name, xs, keys, o) =>
  H.lines(s, xs, [[name, keys.map((k) => mean(k)), o.col || 'a']], 5.7, 1.35, 7.03, o.h || 3.95, { lo: 0, hi: 20, unit: 5, xf: '0', ...o });
Object.assign(H, { key, choose, curve });

(async () => {
  let s;
  // ═════════════════════════════ OPENING (10 min)
  D.section('Opening', '');

  D.slide(
    'Opening',
    'What can the hand feel?',
    ['Introduction to Robotics, lecture B3: touch and contact'],
    `WELCOME (2 min)
The picture shows a robot hand with a key in front of a lock. The camera sees the key and the lock. In the last millimetres its own fingers are in the way, and the slot is thinner than the error of the camera. From there on the hand has to feel.
Ask: "Who found the keyhole in the dark yesterday evening? How?" Take two or three answers. Most people say: "I moved the key around until it fell in." This is the lecture in one sentence.

150 MINUTES (three hours of 50 min; the minutes stand in the notes of each slide)
Hour 1: opening 10, B3.1 28, first part of B3.2 12.
Hour 2: rest of B3.2 10, B3.3 24, first part of B3.4 16.
Hour 3: rest of B3.4 6, B3.5 26, B3.6 12, exercise and end 6.
The exercise itself is not in this time. Give it as homework or plan a laboratory lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, B3.G1 to B3.G24) are for readers who want formulas and special cases. The main slides never need them.

90 MINUTES (slide numbers)
Opening 6: 1 to 4. B3.1 18: 7, 8, 10, 11, 12, 14, 16. B3.2 12: 20, 22, 23, 25, 27. B3.3 12: 31, 34, 36, 38. B3.4 14: 42 to 45, 50, 51. B3.5 18: 53, 54, 55, 57, 58, 59, 63, 64. B3.6 6: 67, 71, 72. End 4: 73, 79.

WHAT STUDENTS SHOULD KNOW: B2.3 (a soft hand, force = stiffness × error), D1 (where to hold a thing, friction). Everything else is repeated in one line where we need it.`,
  );

  s = D.slide(
    'Text left',
    'A key, a lock and no light',
    [
      'Take a pen and its cap. Close your eyes and put the cap on.',
      'It works, although you see nothing. You touch, slide, feel an edge, turn a little, and push.',
      'A camera gives a robot the place of a hole with an error of 2 or 3 millimetres. The slot for a key is narrower than that.',
      'The rest has to come from **touch**: from the forces at the place where two things meet.',
    ],
    `PEN AND CAP (2 min)
Let everybody do it, twice. The second time: "Watch your hand. What does it do in the last centimetre?"
What they report: the hand becomes slower and softer. The cap touches beside the pen first. Then it moves sideways until it drops. Then it turns until it is straight.
Exactly these steps are the topics of today.
Then ask: "What did you feel first: a place, a force, or a movement?" All three answers are right, and all three come back.

THE NUMBER "2 or 3 millimetres" is the typical camera error that we used in B2.4. Measure your own key: most are 2 to 3 mm thick, and the slot is only a little wider.`,
  );
  await H.fig(s, A + 'B3_opening_three_feelings.png', 'Three pictures of a key at a lock. Beside the lock: hard and smooth, nothing gives way. At the edge of the slot: the key catches on one side. In the slot: it sinks in, and the sides hold it', {
    key: 'In the dark, a hand tells three places apart by what it **feels**.',
  });

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. The small grey lines are for people who read the slides at home.
The order follows a pin on its way into a hole: it touches, it is pushed, it slips in the fingers, it jams, it finds the hole, and at the end the hand lets go.`,
  );
  H.roadmap(
    s,
    [
      ['B3.1', 'What changes when two things touch?', 'Stick, slide, roll, separate. The friction cone. A touch as a measurement', '28 min', X.INK],
      ['B3.2', 'Which way does it turn when I push?', 'The side is certain, the angle is not. Two fingers, a wall', '22 min', X.A],
      ['B3.3', 'How does a hand notice that something slips?', 'The edge gives way first. Three signs, false alarms', '24 min', X.S],
      ['B3.4', 'Why does it get stuck?', 'Two contacts, jammed and wedged, a wrist that turns about the tip', '22 min', X.A],
      ['B3.5', 'How do you find a hole that you cannot see?', 'Spiral search: distance, speed, force, stiffness', '26 min', X.S],
      ['B3.6', 'When do you let go and try again?', 'Order of letting go, a second attempt, a limit', '12 min', X.T],
    ],
    12.13,
    0.82,
    0.92,
    1.3,
  );

  s = D.slide(
    'Text left',
    'Our example: one pin, one hole, twenty times',
    [
      'The robot does the job of the key with something simpler: a round **pin** of 20 mm and a **hole** of 20.6 mm, 30 mm deep.',
      'The difference of the two diameters is the **play**: 0.6 mm. That is 0.3 mm on each side.',
      'The camera reports the hole, but it is typically **2 mm** wrong to the right and to the front.',
      'The hand is soft: 5,000 N/m sideways. It presses with 10 N.',
    ],
    `THE EXAMPLE (2 min)
These numbers stay the same in the whole lecture, in the exercise and in the chapter.
Play is the difference of the two diameters: 20.6 − 20.0 = 0.6 mm. If the pin stands in the middle, it has 0.3 mm of room on each side. The edge at the tip of the pin is rounded with 1 mm.
"Typically 2 mm": on average the camera is right, and its errors form a bell curve with a standard deviation of 2 mm in each of the two directions (lecture A3.3). Together this puts the hole more than 5 mm away in 4 of 100 cases.
SOFT HAND: remember B2.3: force = stiffness × error. A stiff factory arm has about 1,000,000 N/m, a light arm 20,000 N/m, a very soft hand 500 N/m. Our 5,000 N/m lie in between.
The picture comes from the exercise. The back half of the block is drawn, the front half is cut away, so that we see the hole. The orange lines on the pin show 10, 20 and 30 mm.`,
  );
  await H.fig(s, A + 'B3_exercise_scene.jpg', 'Picture from the simulator: two dark fingers with teal pads hold a grey pin with orange lines above a blue block that is cut open; a teal ring on the block shows where the camera believes the hole to be', {
    key: 'Without touch, how many of 20 pins will go in? Keep your guess.',
    src: 'Own simulation in Webots, the exercise of this lecture',
  });

  s = D.slide(
    'Title only',
    'What the robot knows, and what it has to feel',
    null,
    `KNOWN AND UNKNOWN (2 min)
Go through the rows. The left column is what a program can write down before the movement. The right column changes with every pin.
Ask: "Which of the unknown things could a better camera give us?" The place of the hole, partly. Friction, no. The pressure under the pin, no. How the pin sits in the fingers: only if the fingers do not hide it.
ABOUT 0.1 mm is how well a light arm comes back to a place where it has been before (its repeatability). Example: the arm in the experiment of Dong and others (2017, B3.3) has ±0.1 mm. This is not the error of its place in the room. An arm that is always 1 mm wrong in the same way still comes back to within 0.1 mm. How well it knows its place in the room depends on its calibration (A3.5).
In B2.3 and B2.4 the hand already pressed on a wall and stopped at a table. There one direction was unknown. Now two directions are unknown, and an angle.`,
  );
  D.table(
    s,
    [
      ['', 'Known before the movement', 'Known only from touch'],
      ['Place', 'Where the hand is. It comes back to the same place within about 0.1 mm (example)', 'Where the hole is, more exactly than 2 mm'],
      ['Height', 'About where the block begins', 'The moment when the pin meets it'],
      ['Friction', 'A value from a table, perhaps', 'Whether it sticks or slides now'],
      ['In the fingers', 'Where the pin was gripped', 'Whether it has turned or slipped'],
      ['Success', 'The depth of the hole: 30 mm', 'Whether the pin is really at the bottom'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.2, 4.7, 5.23], fs: 18, rowH: 0.68 },
  );
  key(s, 'A robot arm knows where **it** is. Touch tells it where the **world** is.');

  D.courseMap(
    'B3',
    `COURSE MAP (1 min)
We come from B2 (an arm that presses gently) and D1 (where to hold a thing). Today is the moment in between: the contact itself.
What comes later: in B4 a whole body moves and presses at the same time. In D2 a robot learns such movements from examples. In E3 the thing that is touched is a person, and there other limits hold.`,
  );

  // ═════════════════════════════ B3.1 (28 min)
  D.section('B3.1 When two things touch', 'B3.1');
  s = opener(
    'B3.1',
    'What changes when two things touch?',
    ['In free air a hand can go everywhere. When it touches something, it loses one direction and wins a source of information.'],
    'About 28 minutes',
    `OPENER (1 min)
A finger comes down to a table, touches it and slides. Ask: "Which number changes first when the finger touches: its place, its speed or its force?" The force, from zero to something. The speed follows, the place hardly changes at all.
Let everybody press one finger on the table, first gently, then harder, and then try to slide it. Harder pressing makes sliding harder. This is the friction cone, and we draw it in a moment.`,
  );
  await D.fit(s, G + 'B3_topic1_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: a robot finger comes down to a table, touches it and slides along it');

  s = D.slide(
    'Text left',
    'Touch changes the rules of movement',
    [
      '**In free air** the hand goes where the motors send it. Nothing pushes back.',
      '**In contact** the block pushes back. The pin cannot go down any more, however hard the hand presses.',
      'The push at a right angle to the surface is the **normal force**.',
      'Sideways the pin can still move, but **friction** works against it.',
      'One direction is blocked, and in it the hand now measures a force.',
    ],
    `FREE OR TOUCHING (2 min)
Two worlds with one border. A program that is written for free air (go to this place) can do damage in contact: B2.3 showed 10,000 N for a stiff arm with an error of 1 cm.
WORDS: "normal" means at a right angle, as in geometry. It has nothing to do with "usual".
SIGNS: as in B2.3, F is the force of the hand on its surroundings. The arrows in this picture are grey because they show the force of the block on the pin.
THE KEY FACT for programs: the block can only push. It never pulls. So the normal force is zero or positive, and it is positive only while the distance is zero. B3.G2 writes this as a formula, the same one that a simulator uses.`,
  );
  await H.fig(s, A + 'B3_topic1_free_or_touch.png', 'Two pictures. In free air: fingers with a pin move down freely. Touching: the block pushes back from below, and friction points against the sideways movement', {
    key: 'The place is limited, so the **force** becomes the interesting number.',
  });
  D.deeper(s, 'B3.G2', 'A contact in formulas');

  s = D.slide(
    'Text left',
    'A contact can do four things',
    [
      'It **sticks**: the two surfaces do not move against each other.',
      'It **slides**: they move, and friction holds back.',
      'It **rolls**: a round thing turns, and the place of contact wanders.',
      'It **separates**: there is a gap, and no force.',
      'A push, a slip, a search are always a chain of these four. A robot has to notice each change.',
    ],
    `FOUR STATES (2 min)
Do it with a pen on the table. Stick: press the pen down and pull gently. Slide: pull harder. Roll: lay it down and push it. Separate: lift it.
QUESTION: "When a car brakes, which state do you want between tyre and road?" Rolling. When the wheel locks, it slides, and the driver cannot steer any more (lecture A5.5).
In rolling, the two surfaces do not slide at the place of contact. It is a kind of sticking in which the contact wanders.
A block with two corners on the table has a state for each corner, and not all combinations are possible: B3.G1.`,
  );
  await H.fig(s, G + 'B3_topic1_four_states.gif', 'Animation in four parts: a block that is pushed gently sticks, a block that is pushed harder slides, a wheel rolls, a block that is lifted separates from the table', {
    key: 'The same pin in the same hand can change its state within **milliseconds**.',
  });
  D.deeper(s, 'B3.G1', 'Counting the states');

  s = D.slide(
    'Text left',
    'Predict first: which push makes the pin slide?',
    [
      'A light pin stands on the block. We push on it from above, not quite straight: 8°, 15° or 25° away from the vertical line.',
      'The force is the same in all three cases.',
      'The friction between pin and block is 0.3: the block can hold back sideways 30% of the force that presses down.',
      'Which pins stick, and which ones slide? Write down your guess.',
    ],
    `PREDICT (2 min)
Let them vote for each picture. Then ask: "What changes if we push twice as hard in the third picture?" Many say: then it sticks, because it is pressed down harder. Keep the answer open for one slide.
LIGHT means that we leave out the weight of the pin. A heavy thing is pressed down by its weight as well, and then a gentle push at 25° does not move it.
With a book and a finger you can show it: press on the book at different angles, and press firmly.
The number 0.3 is an example. Real pairs of materials lie between about 0.1 and 1; measure yours (D1.2). It has no unit, because it is a force divided by a force.`,
  );
  await H.fig(s, A + 'B3_topic1_cone_question.png', 'Three pictures: an orange arrow pushes on a block at 8, 15 and 25 degrees from the vertical line', {
    key: 'Stick or slide? And what if you push **twice as hard**?',
  });

  s = D.slide(
    'Text left',
    'Inside the cone it sticks, outside it slides',
    [
      'All directions in which friction can hold form a cone, the **friction cone** from D1.2.',
      'Friction 0.3 gives a cone of 17° on each side. So 8° and 15° stick, 25° slides.',
      'Pushing harder changes nothing: both parts of the force grow together. (The weight of the pin is left out.)',
    ],
    `THE CONE (3 min)
CALCULATE the third case with 10 N: sideways 10 × sin 25° = 4.2 N. Pressing down: 10 × cos 25° = 9.1 N. Friction can hold 0.3 × 9.1 = 2.7 N. 4.2 is more than 2.7, so it slides.
Now with 20 N: 8.5 N sideways, 5.4 N of friction. It still slides.
Second case: 10 × sin 15° = 2.6 N, 0.3 × 9.7 = 2.9 N. It sticks.
THE ANGLE: tan(angle) = friction. 0.2 gives 11°, 0.3 gives 17°, 0.5 gives 27°. These are the numbers of D1.2.
WHY DO WE NEED IT AGAIN? In D1 the cone told us where to put two fingers. Today it says what happens to a pin on a block, to a pushed box, to a drawer. It is the most useful drawing of the lecture.
CAREFUL: real friction is a little smaller when things already move. This small difference makes doors squeak: two slides later.`,
  );
  D.img(s, A + 'B3_topic1_cone_answer.png', 5.7, 1.35, 7.03, (7.03 * 560) / 1240, 'The same three pushes with the friction cone drawn: 8 and 15 degrees lie inside and stick, 25 degrees lies outside and slides');
  H.formula(s, 'B3_eq_cone', ['[[a|F side]]: force along the surface', 'μ (say “mu”): friction, here 0.3', '[[s|N]]: normal force, at a right angle'], 5.7, 4.75, 7.03, 1.5, { fs: 26, split: 3.3, size: 16 });
  D.deeper(s, 'B3.G2', 'A contact in formulas');

  s = D.slide(
    'Text left',
    'A soft hand stays behind its plan',
    [
      'The program moves its goal sideways. The hand follows like something that is pulled by a spring.',
      'The pin slides only when the spring pulls as hard as the friction holds. Until then it stays where it is.',
      'The normal force is 10 N, and the friction number is 0.31. So the friction force is 3.1 N.',
      'A spring of 5,000 N/m needs 0.6 mm for it, a soft one of 500 N/m needs 6.2 mm.',
    ],
    `THE LAG (3 min)
CALCULATE: 0.31 × 10 N = 3.1 N. 5,000 N/m are 5 N for each millimetre. 3.1 N / 5 N/mm = 0.6 mm. With 500 N/m it is ten times as much: 6.2 mm.
Why does it matter? In the exercise the hole is a target of 2 mm. A pin that hangs 6 mm behind its plan searches somewhere else.
And the lag has a direction: the pin is always behind. When the hand turns around, the pin first stands still while the spring goes from one side to the other. That is twice the lag: 1.2 mm of the plan are lost.
CONNECTION: B2.3 praised the soft hand, because its force stays small when the place is wrong. Here is the other side of the same formula.
FRICTION 0.31 is the mean value in our simulated exercise (B3.G24). The block in the pictures before had 0.3.
IN THE EXERCISE the pin is farther behind, about 1.6 mm at 20 mm/s: the program also brakes the hand (damping, B2.3), so that it does not swing. 0.6 mm of it come from friction.`,
  );
  D.img(s, A + 'B3_topic1_soft_hand.png', 5.7, 1.35, 7.03, (7.03 * 640) / 1240, 'Two pins pulled to the right: with 5,000 newtons per metre the pin is 0.6 mm behind the plan, with 500 newtons per metre it is 6.2 mm behind and the spring is visible');
  H.formula(s, 'B3_eq_lag', ['[[a|ℓ]]: how far the pin is behind', 'μ N: friction, here 3.1 N', '[[t|k]]: stiffness of the hand'], 5.7, 5.12, 7.03, 1.35, { fs: 24, split: 3.0, size: 16 });
  D.deeper(s, 'B3.G4', 'The pin cuts the curve');

  s = D.slide(
    'Text left',
    'Stick, jump, stick, jump',
    [
      'It takes more force to start a slide than to keep it going. Here: friction 0.40 at rest and 0.25 in motion.',
      'So a thing on a soft spring waits, breaks loose, jumps ahead, and stops again. This is called **stick-slip**.',
      'You hear it as squeaking chalk, a creaking door or a violin.',
      'The hand moves smoothly, and still the block jumps by 58 mm.',
    ],
    `STICK AND SLIP (2 min)
Show it: a book with a rubber band. Pull the rubber band slowly. The book jumps.
THE SIMULATION: 1 kg on a table, a spring of 60 N/m (as soft as a rubber band), pulled with 20 mm/s. The spring pulls until 0.40 × 9.81 N = 3.9 N. Then the block runs, and the friction falls to 2.5 N. It overshoots and stops when the spring pulls with only 1 N. The next jump comes 2.9 s later.
WHAT HELPS: a stiffer spring, a higher speed, or less difference between the two friction values. B3.G3 has the formula.
WHY A ROBOTICIST CARES: a slow and soft movement in contact can go in jumps, although every command is smooth.`,
  );
  await H.fig(s, G + 'B3_topic1_stick_slip.gif', 'Animation: a block is pulled by a soft spring; it stands still while the spring stretches, then jumps and stands still again. A chart below shows the force of the spring as a saw-tooth between 1 and 4 newtons', {
    key: 'Slow and soft can mean **jerky**, although the command is smooth.',
    src: 'Own calculation: 1 kg, spring 60 N/m, pulled with 20 mm/s',
  });
  D.deeper(s, 'B3.G3', 'How far does it jump?');

  s = D.slide(
    'Text left',
    'Move until you feel something',
    [
      'The program does not know the height of the block exactly. So it does not order a place. It orders a movement with an end:',
      '“Go down at 20 mm/s **until** the force is above 3 N.”',
      'Such a command is called a **guarded move**. The force watches over the movement.',
      'In the chart the height falls evenly. At the touch the force rises to a short peak and then stays at 10 N.',
    ],
    `GUARDED MOVE (3 min)
This is the most important command of the lecture. Compare it with "go to height 0.200 m": if the block is 1 mm higher, a stiff arm presses with its full force, and if it is 1 mm lower, the hand stands in the air and does not know it.
THE CHART: own simulation, the first pin of the exercise. The hand goes down with 20 mm/s. The force is that of the block on the pin.
WHAT CAN GO WRONG: a limit that is too low (0.2 N) stops in free air because of noise and because of the hand's own acceleration. A limit that is too high arrives late. 3 N is a third of the 10 N that we want afterwards.
AND: give every guarded move a second end: "...or until 10 mm below the expected place." Otherwise a missing block means that the hand goes down for ever.
THE PEAK in the chart (14 N) is the hand that has to be stopped: next slide. Each value is a mean over 20 ms, so the real peak is shorter and higher.
IN THE EXERCISE this is the function down_until_contact(). Its rule is a little different: the force is above half of the later pressing force, here 5 N, and the pin has nearly stopped. So the short peak alone does not count. It has two other ends: 2 mm below the bottom of the hole, and 5 seconds. In these cases it reports "no touch", and the program stops and says so.`,
  );
  await H.fig(s, A + 'B3_topic1_first_touch.png', 'Two charts over time. The height of the pin falls evenly from 6 mm to 0. The force of the block is zero, jumps to a short peak at the moment of touch, and then stays at 10 newtons', {
    key: 'Order **“until it touches”** and also a limit for the way.',
    src: 'Own simulation in Webots, 20 mm/s, pressing force 10 N',
  });

  s = D.slide(
    'Title only',
    'Slow down before you touch',
    null,
    `FIRST TOUCH (2 min)
We take the formula and the hand of B2.3 again: 5 kg behind the contact, and a hard surface that gives way by 1 mm for 50 N (50,000 N/m).
F = v × √(m × k) = 0.1 × √(5 × 50,000) = 0.1 × 500 = 50 N. The peak grows with the speed, one to one.
With 20 mm/s it is 10 N, the same as the pressing force that we want. That is why the hand of the exercise goes down with 20 mm/s.
The peak comes 16 ms after the touch (a quarter of a swing of 5 kg on this spring). Measuring and reacting take about 20 ms. So the program is too late, and the speed must be low BEFORE the touch.
So a robot goes fast to a place a few millimetres above the block, and slowly from there.
PEOPLE: how hard a robot may touch a person is a topic of E3, with other numbers.`,
  );
  [['0.02 m/s', '10 N', 'the weight of a litre of water', X.OK], ['0.1 m/s', '50 N', 'five litres of water', AMB], ['0.5 m/s', '250 N', 'a sack of 25 kg', X.A]].forEach(([v, f, t, c], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.45, 3.91, 2.55);
    D.txt(s, 'Touch at ' + v, { x: x + 0.25, y: 1.6, w: 3.4, h: 0.4, fontSize: 18, bold: true });
    D.txt(s, f, { x: x + 0.25, y: 2.05, w: 3.4, h: 0.95, fontSize: 48, bold: true, color: c, valign: 'middle' });
    D.txt(s, t, { x: x + 0.25, y: 3.15, w: 3.4, h: 0.6, fontSize: 16, color: X.G });
  });
  H.formula(s, 'B3_eq_touch', ['[[a|F]]: largest force of the first touch', 'v: speed of the hand', 'm: mass that has to be stopped, here 5 kg', '[[t|k]]: stiffness of the contact, here 50,000 N/m'], 0.6, 4.2, 12.13, 1.5, { fs: 26, split: 4.6, size: 16 });
  key(s, 'Go fast in free air. Go **slowly** in the last millimetres.', 5.9, 0.7);
  src(s, 'Own calculation with the hand and the formula of lecture B2.3');

  s = D.slide(
    'Text left',
    'A touch is a measurement',
    [
      'The arm knows where its hand is. If the hand touches, the surface must be there too.',
      'The error is small: the arm bends a little (0.15 mm at 3 N), and the hand moves on for 20 ms before the program reacts (0.4 mm).',
      'Together about **0.5 mm**. The camera was typically 3 mm wrong.',
      'But one touch measures only **one direction**. It tells the height, and nothing about left or right.',
    ],
    `TOUCH AS A RULER (2 min)
CALCULATE: 3 N / 20,000 N/m = 0.15 mm for a light arm. 20 mm/s × 0.020 s = 0.4 mm. Sum 0.55 mm.
If we go down with 5 mm/s, the second part falls to 0.1 mm. Slower is more exact.
We assume that the arm knows its own hand exactly. With a badly calibrated arm the error of the arm comes on top (lectures A3.5 and D1.4).
WHERE IT IS USED: machine tools measure their workpieces with a touching ball. Your 3D printer touches the bed before it prints.
QUESTION: "What does the hand learn if it touches nothing?" Also something: there is no block at this place, down to this depth. A touch that does not come is a measurement too.`,
  );
  await H.fig(s, A + 'B3_topic1_ruler.png', 'Left: a camera sees a surface as a cloud of points with an error of typically 3 mm in all directions. Right: a pin touches the surface, the error is about half a millimetre in one direction, the other direction is unknown', {
    key: 'A camera sees everything, roughly. A touch gives **one number**, well.',
    src: 'Own calculation: 3 N, light arm of 20,000 N/m, 20 mm/s, delay 20 ms',
  });
  D.deeper(s, 'B3.G5', 'How exact is a touch?');

  s = D.slide(
    'Text left',
    'Three touches give the place and the angle',
    [
      'A box stands somewhere on the table. We want to know where, and how it is turned.',
      'The first touch gives a point on one side.',
      'A second touch on the same side gives the line of this side, and with it the **angle**.',
      'A third touch on the next side gives the **place**.',
      'Condition: the size of the box is known, and it does not move when we touch it.',
    ],
    `THREE TOUCHES (2 min)
Let a student do it with closed eyes: a book on the table, one finger, three touches. "Now show me the corners."
WHY THREE? A flat thing on a table has three unknown numbers: two for the place, one for the angle. Each touch gives one equation. In A2.3 we counted the freedoms of a thing in the same way.
THE CONDITION "does not move": a light box is pushed away by the finger. Then the first touch is wrong before the second one is made. So robots touch gently, or something holds the box.
THE SECOND CONDITION: we must know which side we have touched. A camera can tell that, even with an error of 3 mm. Camera and touch work well together, and that is B3.5.`,
  );
  await H.fig(s, G + 'B3_topic1_three_touches.gif', 'Animation: a finger touches a hidden box twice on the lower side and once on the left side; after the second touch the direction of the side is known, after the third the whole box appears', {
    key: 'Three unknown numbers, three touches.',
  });

  s = D.slide(
    'Title only',
    'People work from touch to touch',
    null,
    `PEOPLE (2 min)
The article of Johansson and Flanagan describes lifting a thing as a chain of small steps. Each step ends with an event at a contact, and the skin of the fingers reports it. The brain compares the report with what it expected.
DO IT: lift your bottle very slowly. Say aloud when each event happens: "I touch - I grip - it leaves the table." Then put it down with closed eyes. You feel in the fingers that the bottom of the bottle meets the table, although no finger is there.
QUESTION: "What happens when a bottle that you believe to be full is empty?" It leaves the table too early, the arm flies up, and you correct it. The event came at the wrong time, and this is information too.`,
  );
  D.table(
    s,
    [
      ['Step', 'It ends when', 'If the event does not come'],
      ['Reach', 'the fingers touch the glass', 'the glass stands somewhere else'],
      ['Grip', 'the fingers press firmly enough', 'the glass gives way or slides'],
      ['Lift', 'the glass leaves the table', 'it is heavier than expected'],
      ['Put down', 'the glass meets the table', 'the table is lower than expected'],
      ['Let go', 'the fingers are free', 'something sticks'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.2, 5.0, 4.93], fs: 18, rowH: 0.68 },
  );
  key(s, 'Each step ends with a **feeling**, and a feeling that does not come is a message, too.');
  src(s, 'After ' + H.cites('johansson2009') + ', with our own last column');

  s = D.slide(
    'Text left',
    'The robot’s program goes from touch to touch, too',
    [
      'Each box in the picture is one step. Each teal dot is an **event** that the hand feels: something begins, ends or changes at a contact.',
      'The program does not wait for a time. It waits for the event.',
      'And for each step it knows a limit: this long, this far, this much force. If the limit comes first, something has gone wrong.',
      'You know such a chain of steps from B2.4: a state machine.',
    ],
    `EVENTS (2 min)
Compare the two rows. The person who lifts a glass and the robot that puts in a pin have the same structure.
Example of a published robot program: Romano and others (2011) let a gripper with pressure sensors in its fingertips go through six states: close, load, lift and hold, replace, unload, open. Events that the fingers feel drive the changes between the states. They took the idea from the measurements on people.
NOT EVERY CHANGE CAN COME FROM A FEELING. That the glass shall be put down now is a decision. A robot gets it as a command from the program above. The fingers then tell when it stands on the table.
WHY NOT USE TIMES? "After 1.2 seconds the pin is in" is true for one block and wrong for the next.
OUR SIX TOPICS are the events of the lower row: touching (now), slipping (B3.3), sinking (B3.5), being stuck (B3.4), being free (B3.6).`,
  );
  await H.fig(s, A + 'B3_topic1_events.png', 'Two rows. A person lifts a glass: reach, grip, lift, put down; between the steps stand touches, grip is firm, glass comes free, table is felt. The robot puts a pin in: go down, search, push in, let go; touches, pin sinks, bottom is felt, hand is free', {
    key: 'Do not program **when**. Program **what the hand should feel** next.',
    src: 'Published example: ' + H.cites('romano2011'),
  });

  // ═════════════════════════════ B3.2 (22 min)
  D.section('B3.2 Pushing', 'B3.2');
  s = opener(
    'B3.2',
    'Which way does it turn when I push?',
    ['You push a box over the table with one finger. It moves, and it also turns. Can a robot say in advance where it goes?'],
    'About 22 minutes',
    `OPENER (1 min)
Put a book on a table and push it with one finger, a little beside the middle. Ask before: "To which side will it turn?" Then push it again in the same way: "Will it turn by the same angle?"
Most groups are right about the side and wrong about the angle. This is the content of the topic.`,
  );
  await D.fit(s, G + 'B3_topic2_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: a finger pushes a box over a table, and the box turns');

  s = D.slide(
    'Text left',
    'Many things are moved without holding them',
    [
      'A key lies flat on the table. No finger fits under it.',
      'What do you do? You put one finger on it, slide it to the edge, and take it there.',
      'The table and its edge helped. Your hand alone could not do it.',
      'Robots with two plain fingers use the same idea. They push a thing against a wall, let it hang, or turn it with the help of the table.',
    ],
    `NOT ONLY GRIPPING (2 min)
Let a student take a coin or a card from a smooth table. Collect the methods: sliding it to the edge, tilting it with a fingernail, pressing on one side so that the other side comes up.
THE NAME in the literature is extrinsic dexterity: skill that comes from outside the hand, from gravity, from the table or from a fast movement. Dafle and others showed twelve such actions with simple grippers, in more than 1,200 trials.
WHEN DO ROBOTS PUSH? When a thing is too large or too heavy to be lifted, too flat to be gripped, or when a push is faster.`,
  );
  await H.fig(s, G + 'B3_topic2_key_to_edge.gif', 'Animation: a finger slides a flat key over the table to the edge; there two fingers grip the part that stands out and lift the key', {
    key: 'Table, wall and gravity are **tools** of the hand.',
    src: H.cites('dafle2014'),
  });

  s = D.slide(
    'Text left',
    'Predict first: where does the block turn?',
    [
      'You look at a wooden block from above. It is 120 mm long and 80 mm wide. The black dot is its middle.',
      'A finger pushes it straight ahead, by 60 mm:',
      '**A**  20 mm to the right of the middle',
      '**B**  10 mm to the left of the middle',
      '**C**  in the middle',
      'Does it turn left, turn right, or stay straight? And which of A and B turns more?',
    ],
    `PREDICT (2 min)
Write the three guesses on the board. Then let somebody do it with a book.
"Middle" means here the point under which the weight of the block is balanced (centre of mass). For a wooden block of one material it is the middle of the drawing.
The question "which one turns more" is a trap. We come back to it two slides later: the side is certain, the angle is not.`,
  );
  await H.fig(s, A + 'B3_topic2_which_way_question.png', 'Three blocks from above with a finger below that pushes upwards: A to the right of the middle, B to the left of it, C in the middle', {
    key: 'Say the **side** first. Then try to say the **angle**.',
  });

  s = D.slide(
    'Text left',
    'The block turns away from the push',
    [
      'The push drives one half of the block forward. The other half stays behind, because the friction of the table holds it.',
      '**A**: push on the right, it turns **left**.',
      '**B**: push on the left, it turns **right**.',
      '**C**: straight ahead. But the smallest error to one side starts a turn, and the turn then grows by itself.',
    ],
    `ANSWER (2 min)
Left and right mean: seen from above, looking in the direction of the push.
THE PICTURE is calculated for one block whose weight rests on three spots, the same in A, B and C. With other spots the angles are different, and the sides are the same.
A SENTENCE TO REMEMBER: the middle of the block stays behind the push. If you push on the right of the middle, the right side goes ahead.
CASE C is like a pencil that stands on its tip. In our calculation a push exactly through the middle does not turn the block. A push 1 mm beside it does, and the further it turns, the further the finger is from the middle line.
That is the difference between pushing and pulling: a trailer that is pulled comes into line by itself, a trailer that is pushed swings out.`,
  );
  await H.fig(s, A + 'B3_topic2_which_way_answer.png', 'Results: A turns left, B turns right, C goes straight', {
    key: 'Pushing in the middle is like balancing. **Pulling** is calm.',
    src: 'Own calculation: one block, its weight on three spots, friction finger to block 0.3',
  });

  s = D.slide(
    'Text left',
    'Three votes decide to which side it turns',
    [
      'If the finger pushes at an angle, look at three lines through the contact:',
      '**1** and **2**: the two edges of the friction cone',
      '**3**: the direction in which the finger moves',
      'Each line passes the middle on the left or on the right. That is one vote. Two of three votes win.',
      'More lines right of the middle: it turns left.',
    ],
    `THE RULE OF THE VOTES (3 min)
Matthew Mason found this rule in the 1980s. It is the reason why pushing can be planned at all.
IN THE PICTURE: lines 1 and 2 pass on the right side of the middle, line 3 on the left. 2 against 1: the block turns left, although the finger moves to the left of the middle.
DO A SECOND EXAMPLE ON THE BOARD: a very smooth finger. The cone is narrow, lines 1 and 2 are almost one line at a right angle to the side of the block. They nearly always vote together, and then the direction in which the finger moves plays no role. Only if the middle lies in the narrow gap between them does line 3 decide.
WE TESTED IT: 4,000 random pushes on blocks with random pressure below, calculated from the friction of each foot. The rule was right in 4,000 cases.
WHAT THE RULE DOES NOT NEED: the size of the friction of the table, the weight, and the pressure under the block. It needs the place of the middle, the contact, the friction of the finger and the direction in which the finger moves.
CONDITIONS: a slow push, one point of contact, and a table with the same friction everywhere (B3.G8).
What the rule does not say: how fast it turns.`,
  );
  await H.fig(s, A + 'B3_topic2_votes.png', 'A block from above with a finger at its lower side. Lines 1 and 2, the edges of the friction cone, pass to the right of the middle. Line 3, the direction of the push, passes to the left. Two against one: the block turns left', {
    key: 'The rule needs **no** weight and **no** friction of the table.',
    src: 'Rule: ' + H.cites('mason1986') + '. Own test: right in 4,000 of 4,000 random pushes',
  });
  D.deeper(s, 'B3.G8', 'Why the votes are right');

  s = D.slide(
    'Text left',
    'The same push, and three different turns',
    [
      'Three blocks look the same. The finger does the same: 20 mm beside the middle, 70 mm ahead.',
      'They end at 77°, 33° and 36°.',
      'The difference is hidden below: on which spots does the block press on the table? If it presses near its middle, it turns easily. If it presses at the corners, it is hard to turn.',
      'All three turn to the same side, as the votes say.',
    ],
    `THE HIDDEN PRESSURE (2 min)
The grey spots show where the weight rests. In reality nobody sees them.
A DINNER PLATE is the example in Mason's textbook: it can rest on its ring, or on any three bumps of it. A table is never quite flat and a block neither. Whoever pushes cannot know.
QUESTION: "Can we measure the pressure?" We could push a little, look how it turns, and calculate back. Robots do this: B3.G6 and the paper of Zhou and others (2016).
A push of the same block from the same place on another table can give another angle. In measurements on a real robot even the same push at the same spot gave different results; C2.1 has shown the data set with more than a million points (Yu and others, 2016).`,
  );
  await H.fig(s, G + 'B3_topic2_same_push.gif', 'Animation: three equal blocks are pushed in the same way, but the weight rests near the middle, at the corners, or at the front and the back. They turn by 77, 33 and 36 degrees', {
    key: 'You can know the **side**. You cannot know the **angle**.',
    src: 'Own calculation. Unknown pressure: ' + H.cites('mason2001'),
  });
  D.deeper(s, 'B3.G6', 'All forces of a flat thing');

  const hist = Array(11).fill(0);
  N['push 60 mm all'].forEach((v) => hist[Math.min(10, Math.max(0, Math.floor((v - 20) / 5)))]++);
  s = D.slide(
    'Text left',
    'Three hundred times the same push',
    [
      'We let the computer choose 300 different pressures under the block, and pushed it 60 mm each time, 20 mm beside the middle.',
      'It turned to the left **every** time.',
      'The angle was anything from **20°** to **71°**. Half of the results lie above 40°.',
      'A program that pushes 60 mm with closed eyes is wrong by up to 30°. So robots push a little, look, and push again.',
    ],
    `THREE HUNDRED PUSHES (2 min)
Read the chart together: how many blocks turned by 35° to 40°?
THE CALCULATION: block of 120 × 80 mm, weight on three random spots so that the middle stays the middle, friction finger to block 0.3, slow movement.
WHAT FOLLOWS FOR A PROGRAM
1. Use what is certain: the side.
2. Correct what is not certain: small pushes, a look after each one. This is feedback, the idea of A2.5.
3. Or choose a push that does not need to know it: the next three slides.
B3.G7 gives a formula for the angle if the pressure is known roughly.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Blocks', labels: hist.map((_, i) => `${20 + 5 * i}`), values: hist }], {
    x: 5.7, y: 1.35, w: 7.03, h: 3.95, barDir: 'col', barGapWidthPct: 12, chartColors: [X.A], ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 13, showLegend: false,
    showCatAxisTitle: true, catAxisTitle: 'Angle after the push, from this number of degrees on (steps of 5°)', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: 'Number of blocks, of 300', titleFontSize: 15, titleColor: X.INK,
    valAxisMinVal: 0, valGridLine: { color: 'D9E0E6', size: 0.75 }, altText: 'Bar chart: the angles of 300 equal pushes spread from 20 to 71 degrees, most of them between 30 and 50 degrees', objectName: 'Histogram of 300 pushes',
  });
  D.card(s, 5.7, 5.4, 7.03, 0.95);
  D.txt(s, 'Certain: the side. Uncertain: the angle. So **look again** after a short push.', { x: 5.95, y: 5.4, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation: 300 random pressures', 5.7, 6.47, 7.03);
  D.deeper(s, 'B3.G7', 'How fast does it turn?');

  s = D.slide(
    'Text left',
    'Two fingers make a push safe',
    [
      'Push with two fingers, one on each side of the middle. If the block begins to turn, it comes nearer to one finger and presses harder there. This finger turns it back.',
      'So the block stays at both fingers, whatever the pressure below is.',
      'One finger, 12 mm beside the middle: 51° after 80 mm.',
      'Two fingers: 0°.',
      'Curves work as well, if they are wide enough.',
    ],
    `TWO FINGERS (3 min)
A flat hand, a book end, a snow shovel, the blade of a bulldozer: all of them push along a line, not at a point.
THE NAME: stable push. Lynch and Mason (1996) calculated for which directions a pushed thing stays at the pusher. Then the pushed thing moves as if it were glued on, and a path can be planned as for a car: ahead and in curves, but not sideways.
HOW TIGHT A CURVE? For our block and two fingers 80 mm apart: a curve around a point on the line of the fingers, 200 mm beside their middle, worked with all 400 random pressures. At 100 mm it worked almost never. B3.G9 has the chart.
WHAT DOES NOT WORK: pulling back. The fingers can only push. To go back, the hand has to go around the block.`,
  );
  await H.fig(s, G + 'B3_topic2_two_fingers.gif', 'Animation: on the left one finger pushes a block 12 mm beside its middle, and it turns by 51 degrees. On the right two fingers push the same block, and it stays straight', {
    key: 'Two contacts instead of one: the block follows the hand.',
    src: 'Idea: ' + H.cites('lynch1996') + '. Own calculation',
  });
  D.deeper(s, 'B3.G9', 'How tight may the curve be?');

  s = D.slide(
    'Text left',
    'A wall takes away what you do not know',
    [
      'Three blocks lie at different angles, each with a long side roughly towards the wall. The robot does not know the angles.',
      'Two fingers push each block against a wall. At the end all three lie flat at the wall.',
      'No camera and no sensor was needed. The **contact** did the measuring and the correcting.',
      'You do it when you knock a stack of paper on the table.',
    ],
    `THE WALL (2 min)
Show it with a stack of paper or cards.
Erdmann and Mason called their article "An exploration of sensorless manipulation". Things slide in a tray that is tilted several times. After the right sequence the thing lies in a known corner, whatever its first position was. The planner found the sequence.
THE THOUGHT BEHIND IT: every movement makes the uncertainty larger or smaller. A free movement keeps it. A contact can make it smaller. So a good program goes on purpose to places where it touches something.
WHAT REMAINS OPEN: a block that is turned by 70° ends with its short side at the wall. So one push needs a rough idea of the angle, here better than about 45°, and a second operation (another wall, or a look with the camera) has to tell the rest.
THE ANIMATION is a drawing of the idea, not a calculation of forces.
OUR PIN DOES THE SAME: when it sits in the hole, the walls of the hole tell exactly where the hole is.`,
  );
  await H.fig(s, G + 'B3_topic2_wall.gif', 'Animation: three blocks that lie at 24, 17 and 10 degrees are pushed against a wall by two fingers; at the end all three lie at 0 degrees', {
    key: 'A contact can **reduce** the uncertainty without any sensor.',
    src: 'Idea: ' + H.cites('erdmann1988') + '. Own drawing',
  });

  s = D.slide(
    'Text left',
    'Closing the fingers is a push, too',
    [
      'A cup stands 16 mm beside the middle of the open fingers. The fingers close.',
      'One finger touches first and pushes the cup. The other one comes from the other side. At the end the cup stands in the middle.',
      'So a grip may start with an error, if there is enough room.',
      'It works only if the open fingers pass on both sides of the cup, and if the cup can slide.',
    ],
    `CLOSING FINGERS (2 min)
D1.2 asked where to hold a thing. This slide says why a grip works although the place was not exact.
"NOW 4 MM" and "NOW 0 MM" in the animation show how the error disappears while the fingers close.
FIRST CONDITION: the fingers must reach the two sides at all. In the animation the opening is 84 mm and the cup 40 mm, so there are 22 mm of room on each side. The cup of D1.2 has 80 mm and the gripper 85 mm: there a finger that is 7 mm wrong comes down on the rim.
SECOND CONDITION: the cup slides on the table and does not tip over. A tall and light bottle is pushed near its top and falls. Then grip lower, or close slowly.
AND THE OTHER SIDE: if the thing cannot move (a door handle), the first finger pushes with the whole stiffness of the arm. Then the arm must be soft, or the two fingers must close independently of each other.
B3.G22 shows programs that plan such pushes.`,
  );
  await H.fig(s, G + 'B3_topic2_closing_fingers.gif', 'Animation from above: two fingers close around a cup that stood 16 mm or 13 mm beside the middle; the first finger pushes the cup until it stands in the middle', {
    key: 'The hand did not become more exact. The **contact** put the cup right.',
    src: 'Own calculation',
  });
  D.deeper(s, 'B3.G22', 'Planning with contacts');

  s = D.slide(
    'Title only',
    'What a robot can know about a push',
    null,
    `SUMMARY OF B3.2 (1 min)
Let the class fill the right column before you show it.
The three rows at the bottom are three ways to live with the uncertain angle: look again, use two fingers, use a wall.`,
  );
  D.table(
    s,
    [
      ['Question', 'Answer', 'What you need for it'],
      ['To which side does it turn?', 'Certain: three votes', 'The middle, the contact, the friction and the direction of the finger'],
      ['By how much?', 'Uncertain: 20° to 71° in our example', 'The pressure below, which is hidden'],
      ['One finger, long way?', 'Push a little, look, push again', 'A camera'],
      ['Two fingers?', 'It follows the hand, in wide curves', 'Fingers on both sides of the middle'],
      ['Against a wall?', 'It ends flat at the wall', 'A wall, and room to slide'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [3.5, 4.5, 4.13], fs: 18, rowH: 0.7 },
  );
  key(s, 'You do not have to know everything. Choose a push for which it **does not matter**.', 5.95, 0.72);

  await require('./B3_deck_b.js')(H);
  await require('./B3_deck_go_deeper.js')(H);
  await D.save(path.join(__dirname, '../decks/B3_What_Can_the_Hand_Feel.pptx'));
})().catch((e) => { console.error(e); process.exit(1); });
